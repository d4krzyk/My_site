import bpy, bmesh, math, numpy as np, sys, json, os as _os, time
from math import pi, sin, cos, tan
KAT='/tmp/claude-0/s/111232509825/scratchpad/hol2/'; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
MAT=['piask','posadzka','deski','beton','drewno','obicie','dywan','listwa','lastryko','kolory','zegar','mozaika','metal','swiatlo','lisc','szklo','tapeta','boazeria','tynk']
SK={'piask':2.4,'posadzka':2.4,'deski':2.4,'beton':2.4,'drewno':1.2,'obicie':.8,'listwa':1.2,'lastryko':.8,'metal':1,'swiatlo':1,'szklo':1,'tapeta':1.2,'boazeria':1.2,'tynk':2.4}
sys.path.insert(0,KAT); from powierzchnie import uklad_kamieni,uv_kamienia,szukaj
CZ=[]  # części: (wierzchołki hotelowe x,y,z; ściany; materiał; uv albo None; kąt wygładzania)
def dodaj(V,F,mat,uv=None,kat=50,kolor=None): CZ.append((np.array(V,float),F,mat,uv,kat,kolor))
def z_bm(bm,mat,kat=50,kolor=None,uvf=None):
    bm.verts.ensure_lookup_table(); bm.verts.index_update(); dodaj([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],mat,None if uvf is None else [[uvf(v.co) for v in f.verts] for f in bm.faces],kat,kolor); bm.free()
def fazuj(bm,b,seg=1,kat=40):
    e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(kat)]
    if b>0: bmesh.ops.bevel(bm,geom=e,offset=b,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
def sciany(bm): bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
_sc=sciany
def sciany(bm):
    _sc(bm); bm.normal_update()
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
def pud(x0,x1,y0,y1,z0,z1,mat,b=.012,seg=1,kolor=None,mac=None,bez=()):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0))
    if bez:
        N={'d':(0,-1,0),'g':(0,1,0),'l':(-1,0,0),'p':(1,0,0),'f':(0,0,-1),'t':(0,0,1)}; bm.normal_update(); r=[f for f in bm.faces if any(sum(a*c for a,c in zip(f.normal,N[k]))>.9 for k in bez)]; bmesh.ops.delete(bm,geom=r,context='FACES')
    fazuj(bm,min(b,.45*min(x1-x0,y1-y0,z1-z0)),seg)
    if mac: 
        for v in bm.verts: v.co=mac(v.co)
    sciany(bm); z_bm(bm,mat,50,kolor)
# płyta z otworami: siatka po liniach cięcia, jedna zamknięta bryła; os: 'x' ściana wzdłuż x (stałe z), 'z' wzdłuż z (stałe x)
def sciana(os,c,a,b,y0,y1,g,otw,mat,faza=.018,bez_g=True,ostre=(),plan=None,tnij=(),uvf=None):
    y0=y0-.06 if y0==0 else y0; otw=[(o[0],o[1],y0 if o[2]==0 else o[2],o[3]) for o in otw]
    U=sorted({a,b,*[u for o in otw for u in o[:2]]}); V=sorted({y0,y1,*[v for o in otw for v in o[2:4]]}); pel=lambda i,j: 0<=i<len(U)-1 and 0<=j<len(V)-1 and not any(o[0]<=(U[i]+U[i+1])/2<=o[1] and o[2]<=(V[j]+V[j+1])/2<=o[3] for o in otw)
    P=(lambda u,v,w:(u,v,c+w)) if os=='x' else (lambda u,v,w:(c+w,v,u)); bm=bmesh.new(); W={}
    def w(i,j,k):
        if (i,j,k) not in W: W[i,j,k]=bm.verts.new(P(U[i],V[j],(-g/2,g/2)[k]))
        return W[i,j,k]
    for i in range(len(U)-1):
        for j in range(len(V)-1):
            if not pel(i,j): continue
            for k in (0,1): bm.faces.new([w(i,j,k),w(i+1,j,k),w(i+1,j+1,k),w(i,j+1,k)])
            for (di,dj,p,q) in ((-1,0,(i,j),(i,j+1)),(1,0,(i+1,j),(i+1,j+1)),(0,-1,(i,j),(i+1,j)),(0,1,(i,j+1),(i+1,j+1))):
                if not pel(i+di,j+dj): bm.faces.new([w(*p,0),w(*q,0),w(*q,1),w(*p,1)])
    sciany(bm); bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts,edges=bm.edges); i=0 if os=='x' else 2
    e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.7 and not any(all(abs(v.co[i]-q)<1e-5 for v in e.verts) for q in ostre)]
    if faza>0: bmesh.ops.bevel(bm,geom=e,offset=faza,segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    for o,q in tnij: potnij(bm,o,q)
    if plan: z_uv(bm,mat,plan(bm))
    elif uvf: bm.normal_update(); z_uv(bm,mat,[[uvf(f,v.co) for v in f.verts] for f in bm.faces])
    else: z_bm(bm,mat)
def potnij(bm,o,q,F=None):
    F=list(bm.faces) if F is None else F; g=list({*F,*[e for f in F for e in f.edges],*[v for f in F for v in f.verts]}); n=[0,0,0]; n[o]=1; p=[0,0,0]; p[o]=q; bmesh.ops.bisect_plane(bm,geom=g,plane_co=p,plane_no=n,dist=1e-5)
YR,YT=1.02,3.0      # góra boazerii; nad pasażem powyżej gzymsu ściana jest biała
def strefy(os,lico,gora=False):
    'ściana malowana: boazeria, tapeta, a na piętrze i w ościeżach biały tynk; zwraca (uv, materiał każdej ściany)'
    i=0 if os=='x' else 2; j=2-i
    def plan(bm):
        if not gora:
            potnij(bm,1,YR); potnij(bm,1,YT)
        bm.normal_update(); U=[];M=[]
        for f in bm.faces:
            c=f.calc_center_bounds(); m='tynk'; hh=[v.co.y for v in f.verts]
            if not gora and abs(f.normal.y)<.6 and (abs(f.normal[j])>.6 or max(hh)>2.9 or (max(hh)<=YR+.001 and c.z>22.4)): m='boazeria' if c.y<YR else 'tapeta' if c.y<YT or (c.z<12.7 or c.z>22.6) else 'tynk'
            q=SK[m]; U.append([((v.co[i] if abs(f.normal[j])>.6 else v.co[j])/q,(v.co.y if abs(f.normal.y)<.6 else v.co[j])/q+(.15 if m=='tapeta' else 0)) for v in f.verts]); M.append(m)
        return U,M
    return plan
def z_uv(bm,mat,U,kat=50):
    if isinstance(U,tuple):
        bm.verts.index_update(); U,M=U; V=[v.co[:] for v in bm.verts]; F=[[v.index for v in f.verts] for f in bm.faces]
        for m in dict.fromkeys(M):
            I=[k for k in range(len(F)) if M[k]==m]; uz=sorted({v for k in I for v in F[k]}); nr={v:q for q,v in enumerate(uz)}; dodaj([V[v] for v in uz],[[nr[v] for v in F[k]] for k in I],m,[U[k] for k in I],kat)
        bm.free(); return
    bm.verts.index_update(); dodaj([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],mat,U,kat); bm.free()
# układ kamieni na ścianie: W z uklad_kamieni, s=s0+zn*współrzędna, lico: współrzędna widocznej powierzchni
def kam(W,os,lico,s0=0,zn=1,dalej=()):
    i=0 if os=='x' else 2; j=2-i
    def plan(bm):
        for w in W[:-1]: potnij(bm,1,w[1])
        for q,w in enumerate(W):
            lo=-9 if q==0 else w[0]; hi=99 if q==len(W)-1 else w[1]
            for s in w[2][1:-1]: potnij(bm,i,(s-s0)/zn,[f for f in bm.faces if lo<f.calc_center_bounds().y<hi])
        bm.normal_update(); U=[]
        for f in bm.faces:
            n=f.normal; c=f.calc_center_bounds(); m=[abs(n[0]),abs(n[1]),abs(n[2])]; q=c.copy(); q-=n*.02; w,k=szukaj(W,s0+zn*q[i],q.y); u=[]; r=w[2]; d=.03*(r[k+1]-r[k])
            for v in f.verts:
                p=v.co; s,y=s0+zn*p[i],p.y; g=abs(p[j]-lico)
                if m[j]<.6:
                    if m[i]>m[1]: s+=zn*math.copysign(g,n[i])*(1 if any(abs(c[i]-q_)<.03 for q_ in dalej) else -1)         # ościeże: płyta zawija się w głąb otworu
                    else: y-=math.copysign(g,n[1])
                    s=min(max(s,r[k]+d),r[k+1]-d); y=min(max(y,w[0]+.03),w[1]-.03) if m[1]>m[i] else y
                u.append(uv_kamienia(w,k,s,y))
            U.append(u)
        return U
    return plan
# sufit kasetonowy: pole wysokości na siatce
def kaseton(X,Z,yb,ym,yp,szer,mb,mp,ZR=(.3,12.45)):  # X,Z: osie belek [(środek, szer, dolna krawędź)], yp: płyta
    xs=sorted({v for c,s,_ in X for v in (c-s/2,c+s/2)}); zs=sorted({v for c,s,_ in Z for v in (c-s/2,c+s/2)})
    def h(i,j):
        x,z=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2; return min([yp]+[q for c,s,q in X if abs(x-c)<s/2]+[q for c,s,q in Z if abs(z-c)<s/2])
    for mat,war in ((mp,lambda q:q>=yp-1e-6),(mb,lambda q:q<yp-1e-6)):
        bm=bmesh.new(); W={}
        def w(i,j,y):
            k=(i,j,round(y,4)); 
            if k not in W: W[k]=bm.verts.new((xs[i],y,zs[j])); 
            return W[k]
        nx,nz=len(xs)-1,len(zs)-1
        for i in range(nx):
            for j in range(nz):
                q=h(i,j)
                if war(q): bm.faces.new([w(i,j,q),w(i+1,j,q),w(i+1,j+1,q),w(i,j+1,q)])
                if mat==mb:
                    for di,dj,p,r in ((1,0,(i+1,j),(i+1,j+1)),(0,1,(i,j+1),(i+1,j+1))):
                        if i+di<nx and j+dj<nz:
                            q2=h(i+di,j+dj)
                            if abs(q-q2)>1e-6: bm.faces.new([w(*p,q),w(*r,q),w(*r,q2),w(*p,q2)])
        if mat==mb: 
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); 
            f=max(bm.faces,key=lambda f:-f.calc_center_median().y+abs(f.normal.y)*9)
            if f.normal.y>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
            fazuj(bm,.02)
        else:
            for f in bm.faces:
                f.normal_update()
                if f.normal.y>0: f.normal_flip()
        if mat!=mb: z_bm(bm,mat); continue
        for q in (ZR[0]-.015,ZR[1]+.015): potnij(bm,2,q)
        for q in (XL-.015,XP+.015): potnij(bm,0,q)
        bm.normal_update(); U=[]
        for f in bm.faces:
            n=f.normal; c=f.calc_center_bounds(); wz=[b for b in Z if abs(c.z-b[0])<=b[1]/2+1e-3]; wx=[b for b in X if abs(c.x-b[0])<=b[1]/2+1e-3]
            if abs(n.y)>.6: B=('z',)+min(wx,key=lambda b:b[2]) if wx and (not wz or min(b[2] for b in wx)<min(b[2] for b in wz)-1e-6) else ('x',)+min(wz,key=lambda b:b[2])
            else: B=('z',)+min(wx or [(c.x,.1,yp-.3)],key=lambda b:abs(b[0]-c.x)) if abs(n.x)>abs(n.z) else ('x',)+min(wz or [(c.z,.1,yp-.3)],key=lambda b:abs(b[0]-c.z))
            o,a,s,q=B; i,j=(2,0) if o=='z' else (0,2); hh=yp-q; nb=max(1,round(hh/.15)); lo,hi=a-s/2,a+s/2; g0,g1=(XL,XP) if o=='z' else ZR; lo,hi=max(lo,g0),min(hi,g1)
            nd=max(1,round((hi-lo)/.15)); r=(int(a*31)*5)%16; ov=(int(a*17)%7)/7
            U.append([(v.co[i]/2.4+ov,((v.co[j]-lo)/(hi-lo)*nd+r)/16 if abs(n.y)>.6 else ((v.co.y-q)/hh*nb+r+nd)/16) for v in f.verts])
        z_uv(bm,mat,U)
def obrot(prof,cx,cz,n,mat,kolor=None,kat=40,y=0,f0=0,mac=None): # profil [(r,y)]
    n=8; kat=50 if mat!='metal' else 40; f0=f0 or pi/8
    V=[];F=[]; m=len(prof)
    for i in range(n):
        a=f0+2*pi*i/n
        for r,h in prof: V.append((cx+cos(a)*r,y+h,cz+sin(a)*r))
    for i in range(n):
        for j in range(m-1):
            a,b=i*m+j,((i+1)%n)*m+j; q=[a,a+1,b+1,b]
            if prof[j][0]<1e-6: q=[a,a+1,b+1]
            elif prof[j+1][0]<1e-6: q=[a,a+1,b]
            F.append(q)
    if mac: V=[mac(v) for v in V]
    dodaj(V,F,mat,None,kat,kolor)
def rura(P,r,n,mat,kolor=None,kon=True):
    n=4 if n<7 else 5
    P=[np.array(p,float) for p in P]; V=[];F=[]; R=r if hasattr(r,'__len__') else [r]*len(P); u=None
    for i,p in enumerate(P):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); 
        if u is None: u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0])
        u=u-d*np.dot(u,d); u/=np.linalg.norm(u); v=np.cross(d,u)
        for k in range(n): a=2*pi*k/n; V.append(p+(u*cos(a)+v*sin(a))*R[i])
    for i in range(len(P)-1):
        for k in range(n): a,b=i*n+k,i*n+(k+1)%n; F.append([a,b,b+n,a+n])
    if kon: F.append(list(range(n))[::-1]); F.append([(len(P)-1)*n+k for k in range(n)])
    dodaj(V,F,mat,None,50,kolor)
def wyciag(P,y0,y1,mat,b=.01,seg=1,gora=True,dol=False,kolor=None): # wielokąt (x,z) w górę
    bm=bmesh.new(); A=[bm.verts.new((x,y0,z)) for x,z in P]; B=[bm.verts.new((x,y1,z)) for x,z in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
    bm.faces.new(B); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,b,seg,35); 
    if not dol:
        bm.normal_update(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y<-.95],context='FACES')
    z_bm(bm,mat,50,kolor)
# miękka poduszka: sześcian z siatką, zaokrąglony i lekko napompowany
def poducha(x0,x1,y0,y1,z0,z1,mat,r=.06,pomp=.02,n=4,mac=None,kolor=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); d=min(x1-x0,y1-y0,z1-z0)
    for v in bm.verts:
        g=v.co.y>0; k=.94 if g else 1.0; v.co=((x0+x1)/2+v.co.x*(x1-x0)*k,(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)*k)
    bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r*.85,d*.36),segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    if mac:
        for v in bm.verts: v.co=mac(v.co)
    sciany(bm); z_bm(bm,mat,50,kolor)
# ================= ARCHITEKTURA =================
H=3.6; YS=6.94; XL,XP=7.35,17.65; DX=.0
# posadzka: środek z ciemnego kamienia, przy ścianach czerwonobrązowa listwa
ZX,ZZ=12.5,1.3
def podl(x0,x1,z0,z1,m='posadzka'):
    POD.append((x0,x1,z0,z1,m))
POD=[]
A0,A1=7.7,17.3
podl(A0,A1,.7,22.125); podl(A0,10.7,.3,.7,'listwa'); podl(14.3,A1,.3,.7,'listwa'); podl(10.7,14.3,.3,.7)
podl(10.7,14.3,-.02,.3,'listwa')                                   # próg w portalu
podl(XL-.3,A0,.3,22.725,'listwa'); podl(A1,XP+.3,.3,22.125,'listwa')
podl(14.3,XP+.3,22.125,22.6,'listwa'); podl(A0,14.3,22.125,22.725)
podl(.22,A0,22.725,23.075,'listwa'); podl(A0,13.7,22.725,23.075); podl(.22,1.1,23.075,29.86,'listwa'); podl(13.7,14.43,22.725,26.93,'listwa'); podl(10.1,13.7,26.3,26.93,'listwa'); podl(1.1,13.7,23.075,26.3); podl(1.1,10.1,26.3,29.3); podl(10.1,10.7,26.93,29.86,'listwa'); podl(1.1,10.1,29.3,29.86,'listwa')
ROG={(q[i],q[j]) for q in POD for i in (0,1) for j in (2,3)}
for x0,x1,z0,z1,m in POD:
    P=[(x,0,z_) for x,z_ in sorted([r for r in ROG if r[1]==z0 and x0<=r[0]<x1])+sorted([r for r in ROG if r[0]==x1 and z0<=r[1]<z1],key=lambda r:r[1])+sorted([r for r in ROG if r[1]==z1 and x0<r[0]<=x1],reverse=True)+sorted([r for r in ROG if r[0]==x0 and z0<r[1]<=z1],key=lambda r:-r[1])]
    if m=='posadzka': u=[((x-ZX)/2.4,(q-ZZ)/2.4) for x,_,q in P]
    else: u=[((q-ZZ)/1.2,.13+(x-x0)/1.2) if z1-z0>x1-x0 else ((x-ZX)/1.2,.13+(q-z0)/1.2) for x,_,q in P]
    dodaj(P,[list(range(len(P)))],m,[u])
# ściany boczne: dół z otworami, góra pełna
YD=[0,.725,1.45,2.175,2.9,3.625]; YG=[3.62+.745*i for i in range(6)]; PZ=(4.56,8.86)
HD,FD=2.25,.065; dz=lambda a,b:(a-.03,b+.03,0,HD+.03)      # drzwi w świetle -> dziura w murze
DL=[(3.065,4.015),(9.55,10.5)]; DP=[(6.565,7.515),(10.085,11.035)]; DS=[(18.85,19.8)]; D2=[(11.95,13.25)]; DT=[(4.4,5.7),(9,9.95)]; DB=[(24.6,25.55)]
okL=[(1.0,2.3,1,2.4),dz(*DL[0]),(5.35,6.85,1,2.4),dz(*DL[1])]; paL=[(14,16.8,0,2.6),dz(*DS[0])]
okP=[(1.2,3,1,2.4),dz(*DP[0]),dz(*DP[1])]; paP=[(14,16.8,0,2.6)]
def ob(o,pil=()): m=lambda c,d:.24 if d>2.5 else .1 if c>0 else FD-.03; return [(a-m(c,d),b+m(c,d),c,2.9 if d>2.5 else d+(.09 if c>0 else FD-.03)) for a,b,c,d in o]+[(z-.31,z+.31,0,9) for z in pil]
def uk(a,b,o,pil=(),nar=(),ys=YD,q=''): return uklad_kamieni(a,b,ys,1.2,ob(o,pil),nar,q)
def dwa(W1,W2): return [(a[0],a[1],a[2]+b[2],a[3]+[0]+b[3]) for a,b in zip(W1,W2)] # dwa układy na jednej ścianie: przed portalem i za nim
WL=dwa(uk(.3,12.1,okL,PZ,q='L'),uk(12.75,22.725+6.95,paL,(17.9,),(22.725,),q='l'))
WP=dwa(uk(.3,12.1,okP,PZ[:1],q='P'),uk(12.75,22.5,paP,(17.9,),q='p'))
KTN=[(2,.285),(2,12.115),(2,12.735),(1,3.343)]
sciana('z',7.2,.3,22.725,0,3.42,.3,okL+paL,'piask',plan=strefy('z',XL),tnij=KTN); sciana('z',17.8,.3,22.6,0,3.42,.3,okP+paP,'piask',plan=strefy('z',XP),tnij=KTN+[(2,22.515)])
for c,l,p,q in ((7.2,XL,PZ,'gl'),(17.8,XP,PZ[:1],'gp')): sciana('z',c,.3,12.75,3.42,7.3,.3,[],'piask',plan=strefy('z',l,True),tnij=[(2,.285),(2,12.465),(1,3.6),(1,6.615)])
# gzyms między piętrami na bocznych ścianach
for x0,x1,O in ((XL-.02,XL+.10,[.28,*PZ,12.47]),(XP-.10,XP+.02,[.28,PZ[0],12.47])):
    for a,b in zip(O,O[1:]): pud(x0,x1,3.38,3.62,a+(.225 if a in PZ else 0),b-(.225 if b in PZ else 0),'beton',.03,2)
pud(XL+.06,XP-.06,3.352,3.62,12.0,12.47,'beton',.03,2)
for x0,x1 in ((XL-.02,XL+.08),(XP-.08,XP+.02)):          # w pasażu ten sam gzyms, niżej, pod belką stropu
    for a,b in ((12.73,17.9-.225),(17.9+.225,22.56)): pud(x0,x1,2.88,3.12,a,b,'beton',.03,2)
# deski szalunku: jedno zero wysokości (posadzka) i styki desek z dala od narożników
def dsk(f,p): 
    n=f.normal; return ((p.z if abs(n.x)>.6 else p.x-DX)/2.4,(p.z if abs(n.y)>.6 else p.y)/2.4)
# front: portal od środka
sciana('x',.15,7.05,17.95,0,7.3,.3,[(10.9,14.1,0,3.15)],'deski',uvf=dsk,tnij=[(0,XL-.015),(0,XP+.015),(1,6.405)])
# ściana nad przejściem (mozaika) i przejście
sciana('x',12.6,7.05,17.95,3.34,7.3,.3,[],'deski',uvf=dsk,tnij=[(0,XL-.015),(0,XP+.015),(1,6.405),(1,3.6)]); 
MX0,MX1,MY0,MY1=9.0,16.0,3.95,6.14; zM=12.44
dodaj([(MX0,MY0,zM),(MX1,MY0,zM),(MX1,MY1,zM),(MX0,MY1,zM)],[[0,1,2,3]],'mozaika',[[(0,0),(1,0),(1,1),(0,1)]])
for a,b,c,d in ((MX0-.12,MX1+.12,MY0-.12,MY0),(MX0-.12,MX1+.12,MY1,MY1+.12),(MX0-.12,MX0,MY0,MY1),(MX1,MX1+.12,MY0,MY1)): pud(a,b,c,d,12.36,12.5,'listwa',.02,2)
# SŁOŃCE z betonu: dwie półkoliste tarcze i ostre promienie
SY=MY0+.50*(MY1-MY0)/2.85
def tarcza(r,z0,z1,n=9,b=.05):
    bm=bmesh.new(); P=[(12.5+cos(pi*i/n)*r,SY+sin(pi*i/n)*r) for i in range(n+1)]; A=[bm.verts.new((x,y,z0)) for x,y in P]; B=[bm.verts.new((x,y,z1)) for x,y in P]; m=len(P)
    for i in range(m): bm.faces.new([A[i],A[(i+1)%m],B[(i+1)%m],B[i]])
    bm.faces.new(A); bm.faces.new(B[::-1]); sciany(bm); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if all(abs(v.co.z-z0)<1e-5 for v in e.verts)],offset=b,segments=2,profile=.5,affect='EDGES'); z_bm(bm,'beton',40)
# belka nad przejściem i uskoki portalu do pasażu
def filar(x,s):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); x0,x1=sorted((x-s*.05,x+s*.62))
    for v in bm.verts: v.co=((x0+x1)/2+v.co.x*(x1-x0),1.42+v.co.y*2.96,12.425+v.co.z*.65)
    fazuj(bm,.02); sciany(bm); potnij(bm,0,x); W=[]
    for y in YD[1:4]: potnij(bm,1,y)
    # taśma: czoło 0-.62, bok .62-1.27, tył 1.27-1.89; parzyste warstwy: spoina w połowie czoła i tyłu, nieparzyste: w połowie boku
    for i,(y0,y1) in enumerate(zip(YD[:4],YD[1:5])):
        J=[0,.31,1.58,1.89] if i%2==0 else [0,.945,1.89]; W.append((y0,y1,J,[(5*i+3*k+(1 if s>0 else 4))%12 for k in range(len(J)-1)])); F=lambda:[f for f in bm.faces if y0<f.calc_center_bounds().y<y1]
        if i%2==0: potnij(bm,0,x+s*.31,F())
        else: potnij(bm,2,12.425,F())
    W[0]=(0,)+W[0][1:]; bm.normal_update(); U=[]
    for f in bm.faces:
        n=f.normal; q_=lambda p:(abs(p.x-x) if n.z<-.6 else (.62+p.z-12.1 if abs(n.x)>.6 else 1.89-abs(p.x-x))); c=f.calc_center_bounds(); w,k=szukaj(W,q_(c),c.y); U.append([uv_kamienia(w,k,q_(v.co),v.co.y) for v in f.verts])
    z_uv(bm,'piask',U)
filar(XL,1); filar(XP,-1)
def belka():
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=(12.5+v.co.x*10.4,3.13+v.co.y*.46,12.425+v.co.z*.65)
    fazuj(bm,.02); sciany(bm); X=[XL+10.3*i/9 for i in range(10)]
    for x in X+[XL+.62,XP-.62]: potnij(bm,0,x)
    bm.normal_update(); W=(2.9,3.625,X,[0,8,3,7,5,9,2,10,1]); U=[]
    for f in bm.faces:
        n=f.normal; k=min(8,max(0,int((f.calc_center_bounds().x-XL)/(10.3/9)))); u=[]
        for v in f.verts:
            y=v.co.y-2.9; h=v.co.z-12.1; q=h if n.y<-.6 else (.46+h if n.y>.6 else y); u.append(uv_kamienia(W,k,v.co.x,2.9+.07+min(q,.62)))
        U.append(u)
    z_uv(bm,'piask',U)
belka()
# żłobkowane pilastry w parach, pod belkami, na dwa piętra i w pasażu
def pilaster(x,zc,h,strona):
    P=[]; w=.52; g=.17; n=3
    pr=[(0,-w/2-.05),(.05,-w/2-.05),(.05,-w/2)]
    for k in range(3):
        for i in range(n+1): t=i/n; pr.append((.05+.10*(0<i<n),-w/2+w/3*(k+t)))
    pr+=[(.05,w/2),(.05,w/2+.05),(0,w/2+.05)]; V=[];F=[]; m=len(pr)
    ys=[.32]+[y for y in YD[1:5]+([] if h<4 else YG) if y<h-.17]+[h-.05]; al=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(pr),axis=0).T))]; al/=al[-1]
    for k,(y0,y1) in enumerate(zip(ys,ys[1:])):
        V=[(x+strona*a,y,zc+b) for y in (y0,y1) for a,b in pr]; F=[[i,i+1,i+1+m,i+m] for i in range(m-1)]; wr=(y1-.725 if k==0 else y0,y0+.735 if k==len(ys)-2 else y1,[0,1],[(k*5+int(zc*7)+(3 if strona<0 else 0))%12]); U=[[uv_kamienia(wr,0,.12+.76*al[j%m],ys[k+j//m]) for j in f] for f in F]
        if strona>0: F=[f[::-1] for f in F]; U=[u[::-1] for u in U]
        dodaj(V,F,'tynk',[[(al[j%m]*.36,ys[k+j//m]/2.4) for j in f] for f in F],20)
    a,b=sorted((x-strona*.02,x+strona*.22)); pud(a,b,0,.34,zc-w/2-.08,zc+w/2+.08,'listwa',.02,2); a,b=sorted((x-strona*.02,x+strona*.20)); pud(a,b,h-.16,h,zc-w/2-.07,zc+w/2+.07,'beton',.02,2)
for z in PZ:
    pilaster(XL,z,6.44,1); 
    if z<5: pilaster(XP,z,6.44,-1)
for z in (17.9,): pilaster(XL,z,2.98,1); pilaster(XP,z,2.98,-1)
# cokoły
COK=[]
def cok(os,c,s,a,b,g=.035):
    x0,x1=sorted((c-s*.02,c+s*g))
    (pud(x0,x1,-.02,.22,a,b,'listwa',.01) if os=='z' else pud(a,b,-.02,.22,x0,x1,'listwa',.01)); i,ze=(2,ZZ) if os=='z' else (0,ZX); P,Fs,m,_,k,q=CZ.pop(); bm=bmesh.new(); vv=[bm.verts.new(p) for p in P]; [bm.faces.new([vv[j] for j in f]) for f in Fs]
    for j in range(-12,30):
        if a+.05<ze+1.2*j<b-.05: potnij(bm,i,ze+1.2*j)
    bm.normal_update(); z_uv(bm,'listwa',[[((v.co[i]-ze)/1.2 if abs(f.normal[i])<.8 else .3+(v.co[2-i]-c)/1.2,.13+(v.co.y+abs(v.co[2-i]-c)*(abs(f.normal.y)>.5))/1.2) for v in f.verts] for f in bm.faces])
for q in (('z',XL,1,.3,3.0),('z',XL,1,4.08,9.485),('z',XL,1,10.565,12.12),('z',XP,-1,.3,6.5),('z',XP,-1,7.58,10.02),('z',XP,-1,11.1,12.12),('z',XL,1,12.73,13.77),('z',XP,-1,12.73,13.77),('z',XL,1,17.03,18.785),('z',XP,-1,17.03,22.5),('z',XL,1,19.865,22.713),
  ('x',.3,1,XL,10.7),('x',.3,1,14.3,XP),('x',12.1,-1,XL,XL+.655),('x',12.1,-1,XP-.655,XP),('z',XL+.62,1,12.112,12.738),('z',XP-.62,-1,12.112,12.738),('x',12.75,1,XL,XL+.655),('x',12.75,1,XP-.655,XP),
  ('z',10.7,-1,.3,3.388),('z',14.3,1,.3,3.388),('z',10.9,1,.45,3.388),('z',14.1,-1,.45,3.388),('x',3.4,1,10.665,10.935),('x',3.4,1,14.065,14.335),
  ('x',22.5,-1,14.265,XP),('z',14.3,-1,22.512,24.535),('z',14.3,-1,25.615,26.8),('x',22.725,1,.4,XL+.035),('x',26.775,-1,10.64,11.885),('x',26.775,-1,13.315,14.3),('z',10.675,-1,26.787,29.7),('x',29.7,-1,.4,4.335),('x',29.7,-1,5.765,8.935),('x',29.7,-1,10.015,10.675),('z',.4,1,22.725,23.21),('z',.4,1,25.29,27.11),('z',.4,1,29.19,29.7)): COK.append(q); cok(*q)
def listwa_b(os,c,s_,a,b):
    x0,x1=sorted((c-s_*.02,c+s_*.045)); (pud(x0,x1,YR-.045,YR+.045,a,b,'drewno',.014,2) if os=='z' else pud(a,b,YR-.045,YR+.045,x0,x1,'drewno',.014,2))
for os_,c,s_,a,b in COK:
    if not ((os_=='z' and (c in (XL,XP,10.675,.4) or (c==14.3 and a>20))) or (os_=='x' and c in (22.5,22.725,26.775,29.7))): continue
    R=[(a,b)]
    for u,v in ({XL:[(.91,2.39),(5.26,6.94)],XP:[(1.11,3.09)]}.get(c,[]) if os_=='z' else []): R=[q for p in R for q in ((p[0],min(p[1],u)),(max(p[0],v),p[1])) if q[1]-q[0]>.05]
    for p in R: listwa_b(os_,c,s_,*p)
# sufity
kaseton([(XL+.05,.3,6.60),*[(x+.1,.24,6.60) for x in (9.31,11.37,13.43,15.49)],(XP-.05,.3,6.60)],[(.42,.3,6.39),*[(2.41+i*2.15,.34,6.19 if i in (1,3) else 6.39) for i in range(5)],(12.35,.3,6.39)],0,0,YS,0,'deski','beton')
kaseton([(XL+.05,.3,3.09),*[(x+.1,.22,3.09) for x in (9.31,11.37,13.43,15.49)],(XP-.05,.3,3.09)],[(12.85,.3,2.94),*[(14.567+i*1.667,.32,2.94) for i in range(5)],(22.45,.3,2.94)],0,0,3.34,0,'deski','beton',(12.75,22.6))
dodaj([(.4,3.34,22.6),(17.7,3.34,22.6),(17.7,3.34,29.7),(.4,3.34,29.7)],[[0,1,2,3]],'beton')
dodaj([(7.2,2.94,22.6),(17.7,2.94,22.6),(17.7,3.34,22.6),(7.2,3.34,22.6)],[[0,1,2,3]],'deski',[[(a/2.4,b/16) for a,b in ((7.2,6),(17.7,6),(17.7,9),(7.2,9))]])  # bok ostatniej belki od strony korytarza (była dziura)
# lampy: płaskie, mleczne klosze w metalowej obręczy
LAMPY=[]
def lampa(x,z,y,r,e=1):
    obrot([(r*.20,0),(r*.20,-.10),(r*.96,-.12),(r*1.06,-.13),(r*1.06,-.27),(r*.96,-.28)],x,z,16,'metal',12,40,y); obrot([(r*.96,-.27),(r*.90,-.31),(r*.55,-.35),(0,-.365)],x,z,16,'swiatlo',None,60,y); LAMPY.append((x,y-.42,z,r,e))
for i in range(5):
    for j,z in enumerate((3.485,7.785,10.0+.0)): 
        pass
KX=[8.48,10.44,12.5,14.56,16.52]
for z in (1.38+.0,3.485,5.635,7.785,9.935): 
    for i,x in enumerate(KX):
        if (i in (0,4,2)) == (z in (3.485,7.785)) : lampa(x,z,YS,.34)
for z in (13.72,17.07,20.4): lampa(12.5,z,3.34,.26)
for z in (15.4,18.73): lampa(9.4,z,3.34,.22); lampa(15.6,z,3.34,.22)
for x in (3,7.5,12.5): lampa(x,26 if x>4 else 25.2,3.34,.26,1.5)
# koniec osi: schody i windy
s1=22.725+7.35                                   # za narożnikiem (7.35, 22.725) ta sama taśma płyt biegnie dalej w lewo
sciana('x',22.6,.3,7.068,0,3.42,.25,[],'piask',ostre=(7.068,),plan=strefy('x',22.725),tnij=[(0,.385),(1,3.343)])
W1=uk(0,2.925+3.625,[(2.925+D2[0][0]-.03-10.675,2.925+D2[0][1]+.03-10.675,0,HD+.03)],(),(2.925,),q='a'); s2=2.925-10.675
sciana('x',26.9,10.675,17.8,0,3.42,.25,[dz(*D2[0])],'piask',plan=strefy('x',26.775),tnij=[(0,14.315),(1,3.343)])
sciana('z',10.8,27.007,29.9,0,3.42,.25,[],'piask',ostre=(27.007,),plan=strefy('z',10.675),tnij=[(2,29.715),(1,3.343)])
W2=uk(0,4.275+3.35,[(26.775-DB[0][1]-.03,26.775-DB[0][0]+.03,0,HD+.03)],(),(4.275,),q='b')
sciana('z',14.4,22.5,26.9,0,3.42,.2,[dz(*DB[0])],'piask',plan=strefy('z',14.3),tnij=[(2,26.79),(1,3.343)])
sciana('x',22.6,14.5-.018,17.9,0,3.42,.2,[],'piask',ostre=(14.482,),plan=strefy('x',22.5),tnij=[(0,XP+.015),(1,3.343)])
sciana('x',29.8,.3,10.9,0,3.42,.2,[dz(*DT[0]),dz(*DT[1])],'piask',plan=strefy('x',29.7),tnij=[(0,.385),(0,10.69),(1,3.343)])
sciana('z',.2,22.5,29.8,0,3.42,.4,[(23.6,24.9,0,2.2),(27.5,28.8,0,2.2)],'piask',plan=strefy('z',.4),tnij=[(2,22.71),(2,29.715),(1,3.343)])
# ================= DRZWI =================
def skrzydlo(P,u0,u1,y0,y1,w1,k):
    """jedna ciągła powierzchnia, bez szczelin: rama i zagłębione płyciny ze skosem. Dwie wysokie płyciny i krótsze pod nimi (wąskie skrzydło drzwi podwójnych: po jednej).
    Każda płycina i każdy ramiak leżą w całości na jednej desce tekstury (deska = 30 cm), więc styk desek nie robi na nich kresek"""
    m=u1-u0; f=.125 if m>.8 else .115; s=.10; pas=.10*min(1,2.1/y1); X=[u0,u0+f,(u0+u1-s)/2,(u0+u1+s)/2,u1-f,u1] if m>.8 else [u0,u0+f,u1-f,u1]; Y=[y0,.24,.72,.72+pas+.03,y1-.125,y1]
    V=[];F=[];U=[]; ix={}
    def pole(Q,W,poz):       # Q: narożniki (u,y), W: głębokości
        f_=[]                 # wspólne wierzchołki: całe skrzydło to jedna wyspa mapy światła (osobne pola miały plamy)
        for (u,y),w in zip(Q,W):
            q=(round(u,4),round(y,4),round(w,4))
            if q not in ix: ix[q]=len(V); V.append(P(u,y,w))
            f_.append(ix[q])
        F.append(f_); U.append(None)
        a0,a1=(min(q[poz] for q in Q),max(q[poz] for q in Q)); return a0,a1
    def tex(Q,a0,a1,poz,d): sk=max(1,(a1-a0+.012)/.30); return [((.30*d+.006+(q[poz]-a0)/sk)/1.2,(q[1-poz]/sk+.17*d)/1.2) for q in Q]
    for a in range(len(X)-1):
        for b in range(len(Y)-1):
            x0,x1,z0,z1=X[a],X[a+1],Y[b],Y[b+1]; Q=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
            if a%2==0: pole(Q,[w1]*4,0); U[-1]=tex(Q,x0,x1,0,(a//2+k)%4)                                    # ramiaki pionowe na całą wysokość
            elif b%2==0: pole(Q,[w1]*4,0); U[-1]=tex(Q,z0,z1,1,(b//2+k+1)%4)                              # poprzeczki: słoje w poprzek
            else:
                g=.016; R=[(x0+g,z0+g),(x1-g,z0+g),(x1-g,z1-g),(x0+g,z1-g)]; d=(a//2+2*(b//2)+k+2)%4; pole(R,[w1-.014]*4,0); U[-1]=tex(R,x0,x1,0,d)
                for i in range(4): q=[Q[i],Q[(i+1)%4],R[(i+1)%4],R[i]]; pole(q,[w1,w1,w1-.014,w1-.014],0); U[-1]=tex(q,x0,x1,0,d)
    dodaj(V,F,'drewno',U,10)
def drzwi(os,c,a,b,h,strona,grub=.3,okno=False):
    "a..b i h: światło po wykończeniu; futryna 6,5 cm widoczna, wchodzi 3 cm na mur"
    P=(lambda u,y,w:(c+strona*w,y,u)) if os=='z' else (lambda u,y,w:(u,y,c+strona*w))
    def p(u0,u1,y0,y1,w0,w1,mat,bev=.008,kol=None,seg=1):
        A,B=P(u0,y0,w0),P(u1,y1,w1); x0,x1=sorted((A[0],B[0])); z0,z1=sorted((A[2],B[2])); pud(x0,x1,y0,y1,z0,z1,mat,bev,seg,kol)
    g=grub/2; f=FD
    p(a-f,a,0,h+f,g-.02,g+.032,'drewno',.010,None,2); p(b,b+f,0,h+f,g-.02,g+.032,'drewno',.010,None,2); p(a,b,h,h+f,g-.02,g+.032,'drewno',.010,None,2)
    p(a-.03,a,0,h,-g,g-.006,'drewno',.0); p(b,b+.03,0,h,-g,g-.006,'drewno',.0); p(a-.03,b+.03,h,h+.03,-g,g-.006,'drewno',.0)
    m=(a+b)/2; S=[(a-.002,b+.002)] if b-a<1.2 else [(a-.002,m-.002),(m+.002,b+.002)]; w1=min(.055,g-.02)
    if len(S)>1: p(m-.012,m+.012,.006,h,w1-.03,w1+.008,'drewno',.004)            # listwa przymykowa zamiast ciemnej szczeliny
    for k,(u0,u1) in enumerate(S):
        skrzydlo(P,u0,u1,.004,h+.002,w1,k+int(a*7)%4)
        kl=u1-.062 if k==0 else u0+.062; dk=-1 if k==0 else 1; rura([P(kl,1.04,w1),P(kl,1.04,w1+.045),P(kl+dk*.02,1.04,w1+.06),P(kl+dk*.12,1.035,w1+.06)],.010,6,'metal'); p(kl-.018,kl+.018,.95,1.12,w1-.002,w1+.006,'metal',.002)
for a,b in DL+DS: drzwi('z',7.2,a,b,HD,1)
for a,b in DP: drzwi('z',17.8,a,b,HD,-1)
drzwi('x',26.9,*D2[0],HD,-1,.25)
for a,b in DT: drzwi('x',29.8,a,b,HD,-1,.2)
drzwi('z',14.4,*DB[0],HD,-1,.2)
for s in (-1,1): drzwi('x',4.4,5.7,6.65,2.1,s,.15)          # kiosk: wejście obsługi z szatni, widoczne tylko przez okienka
for a,b in ((23.6,24.9),(27.5,28.8)): # windy: stal w trzech uskokach
    for i,g in enumerate((.20,.13,.06)):
        q=.13*(i+1); pud(.4,.4+g,0,2.2+q,a-q,a-q+.14,'metal',.012,1,12); pud(.4,.4+g,0,2.2+q,b+q-.14,b+q,'metal',.012,1,12); pud(.4,.4+g,2.2+q-.14,2.2+q,a-q+.14,b+q-.14,'metal',.012,1,12)
    m=(a+b)/2; pud(.24,.30,0,2.2,a,m-.004,'metal',.006,1,6); pud(.24,.30,0,2.2,m+.004,b,'metal',.006,1,6)
# okienka szatni, kiosku i wymiany walut: drewniana rama, blat, ciemne wnętrze z półkami
def okienko(x,s,a,b,wn,za=None,zb=None):
    za=a-1 if za is None else za; zb=b+1 if zb is None else zb
    for z0,z1,y0,y1 in ((a-.002,a+.02,1.0,2.38),(b-.02,b+.002,1.0,2.38),(a-.002,b+.002,2.38,2.402)): x0,x1=sorted((x-s*.155,x+s*.14)); pud(x0,x1,y0,y1,z0,z1,'drewno',0)
    for z0,z1,y0,y1 in ((a-.09,a+.02,.96,2.49),(b-.02,b+.09,.96,2.49),(a+.02,b-.02,2.38,2.49)): x0,x1=sorted((x+s*.13,x+s*.185)); pud(x0,x1,y0,y1,z0,z1,'drewno',.012,2)
    x0,x1=sorted((x-s*.36,x+s*.30)); pud(x0,x1,.95,1.01,a-.12,b+.12,'listwa',.015,2)
    G=x-s*2.2; x0,x1=sorted((G,x-s*.15)); V=[(x0,0,za),(x1,0,za),(x1,0,zb),(x0,0,zb),(x0,3,za),(x1,3,za),(x1,3,zb),(x0,3,zb)]; dodaj(V,[[0,1,2,3],[4,7,6,5],[0,4,5,1],[3,2,6,7],([0,3,7,4] if s>0 else [1,5,6,2])],'beton',None,20)
    if wn=='wieszaki':
        for zz in (a-.4,b+.4): rura([(x-s*1.5,0,zz),(x-s*1.5,1.75,zz)],.02,6,'metal')
        rura([(x-s*1.5,1.72,a-.45),(x-s*1.5,1.72,b+.45)],.02,6,'metal')
        for i in range(9):
            z=a-.3+i*(b-a+.6)/8; k=[2,4,5,22,1,4,6,8,2][i]; 
            if i in (3,): continue
            V=[(x-s*1.5+dx,y,z+dz) for y,wx,wz in ((1.60,.05,.03),(1.52,.22,.05),(1.0,.24,.07),(.62,.27,.08)) for dx,dz in ((-wx,-wz),(wx,-wz),(wx,wz),(-wx,wz))]; dodaj(V,[[r*4+q,r*4+(q+1)%4,(r+1)*4+(q+1)%4,(r+1)*4+q] for r in range(3) for q in range(4)],'kolory',None,80,k)
    else:
        for y in (1.15,1.5,1.85,2.2): x0,x1=sorted((G,G+s*.32)); pud(x0,x1,y,y+.03,max(a-.6,za+.05),min(b+.6,zb-.05),'drewno',.004)
        r=np.random.default_rng(int(a*10))
        for y in (1.18,1.53,1.88):
            z=max(a-.5,za+.1)
            while z<min(b+.5,zb-.25):
                w=r.uniform(.07,.2); h_=r.uniform(.12,.28); x0,x1=sorted((G+s*.05,G+s*.27)); pud(x0,x1,y,y+h_,z,z+w*.94,'kolory',.004,1,int(r.choice([0,1,4,5,6,7,8,11,13,19,20]))); z+=w+r.uniform(0,.05)
okienko(7.2,1,1.0,2.3,'wieszaki',.35,4.37); okienko(7.2,1,5.35,6.85,'polki',4.43,7.3); okienko(17.8,-1,1.2,3,'polki')
# wejścia do baru i kawiarni: uskok i ciepły mrok za nim
# kinkiety na pilastrach: mleczny kielich w stalowej obręczy, świeci w górę i w dół
def kinkiet(x,z,s,y=2.42):
    cx=x+s*.27; obrot([(.0,-.20),(.055,-.17),(.12,-.02),(.15,.10),(.135,.10)],cx,z,8,'swiatlo',None,50,y); obrot([(.128,-.02),(.142,.0),(.142,.03),(.136,.045)],cx,z,8,'metal',None,40,y); obrot([(0,-.25),(.03,-.24),(.06,-.17)],cx,z,8,'metal',None,40,y); x0,x1=sorted((x+s*.12,x+s*.20)); pud(x0,x1,y-.24,y+.06,z-.05,z+.05,'metal',.01,1)
    LAMPY.append((cx+s*.02,y+.26,z,.09,1.1)); LAMPY.append((cx+s*.16,y-.22,z,.09,.45))
for z in PZ: kinkiet(XL,z,1); 
kinkiet(XP,PZ[0],-1)
for z in (17.9,): kinkiet(XL,z,1,2.05); kinkiet(XP,z,-1,2.05)
# listwa z lampami nad mozaiką
pud(9.2,15.8,6.27,6.33,11.92,12.0,'metal',.012,1)
for x in (9.6,12.5,15.4): pud(x-.02,x+.02,6.285,6.315,12.0,12.46,'metal',.005,1)
for x,s in ((7.2,1),(17.8,-1)):
    for i in range(2): 
        g=.07-.03*i; q=.12*(i+1); x0,x1=sorted((x+s*.13,x+s*(.15+g))); 
        for z0,z1 in ((14-q,14-q+.12),(16.8+q-.12,16.8+q)): pud(x0,x1,0,2.6+q+.06*i,z0,z1,'listwa',.012,1)
        pud(x0,x1,2.6+q-.12,2.6+q+.06*i,14-q+.12,16.8+q-.12,'listwa',.012,1)
    x0,x1=sorted((x-s*3.4,x-s*.15)); V=[(x0,0,13),(x1,0,13),(x1,0,18),(x0,0,18),(x0,3.3,13),(x1,3.3,13),(x1,3.3,18),(x0,3.3,18)]; dodaj(V,[[0,1,2,3],[4,7,6,5],[0,4,5,1],[3,2,6,7],([0,3,7,4] if s>0 else [1,5,6,2])],'drewno',None,20)
    LAMPY.append((x-s*1.6,2.6,15.4,.15,.55))
# ================= PRZEDSIONEK =================
for z in (3.30,.42):
    for i in range(5): x=10.9+i*.8; pud(x-.03,x+.03,0,3.15,z-.03,z+.03,'metal',.008,1,2)
    pud(10.9,14.1,2.22,2.30,z-.03,z+.03,'metal',.008,1,2); pud(10.9,14.1,3.04,3.16,z-.03,z+.03,'metal',.008,1,2)
    for x in (12.44,12.56): rura([(x,.75,z+.035),(x,.75,z+.075),(x,1.35,z+.075),(x,1.35,z+.035)],.012,6,'metal',None)
for x in (10.8,14.2): sciana('z',x,.28,3.4,0,3.4,.2,[(.5,3,.5,3.2)],'piask',plan=kam([(0,.725,[.28,1.32,2.36,3.62],[2,6,4])]+[(a,b,[.28,1.75,3.62],[i%6,(i+3)%6+6]) for i,(a,b) in enumerate(zip(YD[1:],YD[2:]))],'z',x-.1 if x<12 else x+.1),tnij=[(2,.3)])
sciana('x',1.87,10.6,14.4,3.15,3.6,3.18,[],'deski',.02,uvf=lambda f,p:((p.z if abs(f.normal.x)>.6 else p.x-DX)/2.4,((p.z-.31) if abs(f.normal.y)>.6 else p.y)/2.4),tnij=[(2,.3)])
# ================= RECEPCJA =================
def tor(o):  # zewnętrzny obrys lady odsunięty o o; gęsto próbkowany
    R=1.2+o; P=[(17.64,5.8-o),(16.4,5.8-o)]+[(16.4-sin(t)*R,7-cos(t)*R) for t in np.linspace(0,pi/2,4)[1:]]; Q=[(x,17.6-z) for x,z in P][::-1]; Q[-1]=(16.7,11.8+o); return np.array(P+Q)
def probki(P,n):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])],1),d[-1]
def pas(P,Y,mat,kat=50): # profil: lista (odsunięcie toru, y)
    pass
A,L=probki(tor(0),1000); nz=int(L/.17); K=nz*4+1; A,_=probki(tor(0),K); t=np.gradient(A,axis=0); t/=np.hypot(*t.T)[:,None]; n=np.stack([t[:,1],-t[:,0]],1); 
if np.dot(n[K//2],[-1,0])<0: n=-n
fal=np.array([[-.012,.022,.022,-.012][i%4] for i in range(K)]); V=[];F=[]
for y in (.16,1.02): V+=[(a[0],y,a[1]) for a in A+n*fal[:,None]]
F=[[i,i+1,i+1+K,i+K] for i in range(K-1)]; dodaj(V,F,'drewno',[[(i*.17/4/1.2,.1),((i+1)*.17/4/1.2,.1),((i+1)*.17/4/1.2,.85),(i*.17/4/1.2,.85)] for i in range(K-1)],18)
def wstega(prof,mat,m=60,kat=50):  # przekrój ciągnięty po torze: [(odsunięcie na zewnątrz, y)]
    A=tor(0); m=len(A); t=np.gradient(A,axis=0); d_=np.diff(A,axis=0); d_/=np.hypot(*d_.T)[:,None]; t=np.vstack([d_[:1],d_[:-1]+d_[1:],d_[-1:]]); t/=np.hypot(*t.T)[:,None]; sk=1/np.maximum(.5,np.r_[1,(t[1:-1]*d_[1:]).sum(1),1]); n=np.stack([t[:,1],-t[:,0]],1)*sk[:,None]; n=n if np.dot(n[m//2],[-1,0])>0 else -n; PR_=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(prof,prof[1:])])]/1.2; DL_=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]/1.2; V=[(a[0]+q[0]*o,y,a[1]+q[1]*o) for o,y in prof for a,q in zip(A,n)]; k=len(prof); dodaj(V,[[j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i] for j in range(k-1) for i in range(m-1)],mat,None if mat!='listwa' else [[(.08+PR_[b],DL_[a]) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for j in range(k-1) for i in range(m-1)],28)
    for e in (0,m-1): dodaj([V[j*m+e] for j in range(k)],[list(range(k))],mat,None,20)
wstega([(-.06,0),(-.06,.16)],'kolory',40); wstega([(-.02,.13),(.045,.135),(.045,.20),(-.01,.21)],'kolory',50); 
wstega([(-.63,1.03),(-.63,1.115),(-.615,1.13),(.06,1.13),(.10,1.095),(.10,1.05),(.07,1.025),(-.02,1.02)],'listwa',50,45); wstega([(-.60,1.03),(-.60,.74),(-.60,0)],'drewno',40)
# ścianka na klucze
kz0,kz1=7.89,9.71
pud(17.56,17.66,1.15,2.95,kz0-.08,kz1+.08,'drewno',.015,2); 
for i in range(8): z=kz0+i*(kz1-kz0)/7; pud(17.36,17.57,1.22,2.88,z-.018,z+.018,'drewno',.004)
for i in range(6): y=1.22+i*.324; pud(17.36,17.57,y-.018,y+.018,kz0,kz1,'drewno',.004)
pud(17.30,17.60,2.92,3.02,kz0-.11,kz1+.11,'drewno',.02,2); r=np.random.default_rng(5)
for i in range(7):
    for j in range(5):
        z=kz0+(i+.5)*.26; y=1.24+j*.324
        if r.random()<.72: rura([(17.42,y+.225,z),(17.42,y+.12,z)],.006,4,'metal',None,False); pud(17.405,17.43,y+.04,y+.14,z-.036,z+.036,'kolory',.004,1,4)
        if r.random()<.22: pud(17.42,17.55,y+.012,y+.16,z-.075,z-.055,'kolory',.002,1,10)
for z in (7.4,10.2): pass
# zegar nad kluczami (na gzymsie wyżej)
def zegar(x,y,z,r):
    n=12; V=[(x,y,z)]+[(x,y+sin(2*pi*i/n)*r,z+cos(2*pi*i/n)*r) for i in range(n)]; F=[[0,1+(i+1)%n,1+i] for i in range(n)]; uv=[[(.5,.5),(.5-cos(2*pi*(i+1)/n)*.485,.5+sin(2*pi*(i+1)/n)*.485),(.5-cos(2*pi*i/n)*.485,.5+sin(2*pi*i/n)*.485)] for i in range(n)]
    dodaj(V,F,'zegar',uv); rura([(x+.02,y+sin(2*pi*i/n)*r,z+cos(2*pi*i/n)*r) for i in range(n+1)],.028,6,'metal',None,False)
zegar(17.56,4.75,8.8,.42); obrot([(.0,0),(.42,0)],0,0,3,'metal') if 0 else None
# na ladzie: telefon, dzwonek, księga, lampa
def telefon(x,y,z,o):
    M=lambda p:(x+cos(o)*p[0]-sin(o)*p[2],y+p[1],z+sin(o)*p[0]+cos(o)*p[2]); V=[(-.11,0,-.09),(.11,0,-.09),(.11,0,.09),(-.11,0,.09),(-.11,.035,-.09),(.11,.035,-.09),(.11,.035,.09),(-.11,.035,.09),(-.085,.095,.0),(.085,.095,.0),(.085,.095,.07),(-.085,.095,.07)]; dodaj([M(p) for p in V],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,9,8],[5,6,10,9],[6,7,11,10],[7,4,8,11],[8,9,10,11]],'kolory',None,35,3)
    obrot([(.05,.0),(.048,.012),(0,.014)],0,0,12,'kolory',0,40,0,0,lambda p:M((p[0],.062+p[1]+.60*(p[2]+.0),p[2]*.85-.047))); rura([M(p) for p in ((-.125,.115,.035),(-.10,.135,.035),(-.05,.145,.035),(.05,.145,.035),(.10,.135,.035),(.125,.115,.035))],[.026,.024,.014,.014,.024,.026],8,'kolory',3)
obrot([(.055,0),(.055,.012),(.045,.018),(.043,.035),(.03,.055),(.008,.062),(.006,.075),(0,.076)],15.32,8.8,14,'metal',None,60,1.13)
# lampa z kloszem
def lampka(x,y,z,h,r,stoj=False):
    b=.17 if stoj else .085; obrot([(b,0),(b,.03),(b*.55,.06),(.024,.09),(.024,h)],x,z,14,'metal',10,50,y); obrot([(r*1.08,h-.10),(r*1.0,h+.02),(r*.60,h+.17),(0,h+.19)],x,z,18,'swiatlo',None,60,y); LAMPY.append((x,y+h+.02,z,.08,.42)); LAMPY.append((x,y+h+.34,z,.08,.12))
lampka(15.52,1.13,7.15,.36,.17); lampka(15.52,1.13,10.45,.36,.17)
# ================= SALONIK =================
CXs,CZs=10.4,8.8
n=28; R=1.75; V=[(CXs,.012,CZs)]+[(CXs+cos(2*pi*i/n)*R,.012,CZs+sin(2*pi*i/n)*R) for i in range(n)]+[(CXs+cos(2*pi*i/n)*(R+.012),0,CZs+sin(2*pi*i/n)*(R+.012)) for i in range(n)]
dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i] for i in range(n)],'dywan',[[(.5,.5),*[(.5+cos(2*pi*j/n)*.465,.5+sin(2*pi*j/n)*.465) for j in ((i+1)%n,i)]] for i in range(n)]+[[(.5+cos(2*pi*j/n)*.455,.5+sin(2*pi*j/n)*.455) for j in (i,(i+1)%n,(i+1)%n,i)] for i in range(n)])
def mpod(x0,x1,y0,y1,z0,z1,r,mac):   # gruba poduszka: duże ścięcia, cieniowanie bez kantów
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: k=.93 if v.co.y>0 else 1; v.co=((x0+x1)/2+v.co.x*(x1-x0)*k,(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)*k)
    bmesh.ops.bevel(bm,geom=list(bm.edges),offset=r,segments=2,profile=.5,affect='EDGES',clamp_overlap=True)
    for v in bm.verts: v.co=mac(v.co)
    sciany(bm); z_bm(bm,'obicie',80)
def fotel(x,z,o):  # klubowy, pękaty: przód w stronę -z lokalnie, obrót o
    M=lambda p:(x+cos(o)*p[0]-sin(o)*p[2],p[1],z+sin(o)*p[0]+cos(o)*p[2])
    od=lambda p:M((p[0],p[1],p[2]+.24*max(0,p[1]-.36)))
    mpod(-.28,.28,.27,.47,-.43,.22,.07,M); mpod(-.36,.36,.26,.86,.17,.39,.095,od)
    for s in (-1,1): mpod(s*.36-.095,s*.36+.095,.19,.62,-.42,.34,.08,lambda p,s=s:M((p[0]+s*.05*max(0,p[1]-.3),p[1]-.04*p[2],p[2])))
    for sx in (-1,1):
        for sz in (-1,1): a=M((sx*.29,.23,sz*.27)); b=M((sx*.35,0,sz*.35)); rura([a,b],[.042,.024],8,'drewno')
FO=[(9.3,7.75),(11.5,7.75),(9.3,9.85),(11.5,9.85)]; CZ_=len(CZ)
for fx,fz in FO:
    a=math.atan2(CXs-fx,-(CZs-fz)); fotel(fx,fz,a+{0:.10,1:-.08,2:.04,3:-.12}[FO.index((fx,fz))])
# stolik: zaokrąglony blat, półka, skośne nogi
def blat(cx,cz,a,y0,y1,mat,r=.14):
    P=[(cx+sx*(a-r)+cos(f+q)*r,cz+sz*(a-r)+sin(f+q)*r) for sx,sz,f in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)) for q in np.linspace(0,pi/2,2)]; wyciag(P,y0,y1,mat,.012,2,True,True)
blat(CXs,CZs,.40,.40,.435,'drewno'); blat(CXs,CZs,.28,.19,.205,'drewno',.1)
for sx in (-1,1):
    for sz in (-1,1): rura([(CXs+sx*.26,.40,CZs+sz*.26),(CXs+sx*.36,0,CZs+sz*.36)],[.038,.022],8,'drewno')
for i,(k,o) in enumerate(((10,.3),(4,.55))): c,s=cos(o),sin(o); pud(-.10,.10,.436+i*.007,.442+i*.007,-.14,.14,'kolory',.0015,1,k,lambda p,c=c,s=s:(CXs-.13+p[0]*c-p[2]*s,p[1],CZs+.10+p[0]*s+p[2]*c))
lampka(8.42,0,8.8,1.45,.24,True)
# donica i fikus
def roslina(cx,cz,sc,seed,ile=16):
    r=np.random.default_rng(seed); w=.25*sc; h0=.46*sc
    obrot([(w*.74,0),(w*.80,.03),(w*1.02,h0*.86),(w*1.12,h0*.88),(w*1.12,h0),(w*.94,h0),(w*.94,h0-.05)],cx,cz,8,'lastryko',None,50); obrot([(w*.95,h0-.05),(0,h0-.03)],cx,cz,8,'kolory',8)
    for k in range(4):
        f=k*1.6+r.uniform(0,.5); h=(.95,1.3,.62,.40)[k]*sc; P=[np.array([cx+cos(f)*.05+cos(f)*.16*t*t*sc,h0-.05+h*t,cz+sin(f)*.05+sin(f)*.16*t*t*sc]) for t in np.linspace(0,1,4)]; rura(P,[.026,.022,.018,.010],5,'kolory',9)
        m=(7,8,5,4)[k]
        for i in range(m):
            t=.22+.78*i/(m-1); j=min(2,int(t*3)); p=P[j]+(P[j+1]-P[j])*(t*3-j); a=i*2.4+k*1.3+seed+r.uniform(-.2,.2); el=.35+.75*t+r.uniform(-.1,.1); l=r.uniform(.46,.56)*sc*(1-.15*t); d=np.array([cos(a)*cos(el),sin(el),sin(a)*cos(el)]); b=np.array([-sin(a),0,cos(a)]); u=np.cross(d,b); u=u if u[1]>0 else -u; dol=lambda q:np.array([0,-.30*l*q*q,0]); sz=l*.34
            S=[p,p+d*l*.34+dol(.34),p+d*l*.7+dol(.7),p+d*l*1.04+dol(1.04)]; kk=int(r.choice([15,16,16]))
            for s_,ko in ((1,kk+1),(-1,kk)): L1=S[1]+b*s_*sz*.92+u*.07*l; L2=S[2]+b*s_*sz*.86+u*.05*l; dodaj([*S,L1,L2],[[0,1,4],[1,2,5,4],[2,3,5]] if s_>0 else [[0,4,1],[1,4,5,2],[2,5,3]],'lisc',None,60,ko)
roslina(7.8,11.65,1.05,3); roslina(17.2,5.15,.95,8); roslina(7.76,.62,.92,5); roslina(17.24,.62,.92,6); roslina(17.3,20.42,.8,9); roslina(15.35,12.2-.45,.9,12,27) if 0 else None
# tablica pięter przy przejściu? zostaje pusta ściana. Wycieraczka z kokosu
pud(11.3,13.7,0,.014,3.7,4.9,'kolory',.005,1,4)
NM=len(CZ)
# ================= MEBLE Z KATALOGU A =================
_a=sys.argv; sys.argv=['A']; sys.path.insert(0,'/tmp/claude-0/s/111232509825/scratchpad/bl/meble'); import A as MA, baza as _bz; sys.argv=_a
def wstaw(id,x,z,y=0,obr=0):
    c,s=cos(math.radians(obr)),sin(math.radians(obr))
    for P,F_,mat,uv,kat,kol in _bz.czesci(_bz.MEBLE[id]): P=np.asarray(P,float)*([.8,1,1] if id=='a_szafka_recepcji' else [1,1,1]); CZ.append((np.stack([x+P[:,0]*c+P[:,2]*s,y+P[:,1],z-P[:,0]*s+P[:,2]*c],1),F_,mat,uv,kat,kol))
for q in (('a_pulpit_recepcji',16.055,8.8,0,270),('a_krzeslo_obrotowe',16.62,7.9,0,80),('a_krzeslo_obrotowe',16.60,9.7,0,104),('a_szafka_recepcji',17.475,8.8,0,90),('a_ksiega',15.42,8.1,1.13,90),('a_telefon',15.4,9.6,1.13,90),('a_telefon',16,7.35,.76,270),('a_kartoteka',16,8.6,.76,270),('a_telefon',16,10.2,.76,270),
  ('a_pulpit_portiera',10.2,3.95,0,270),('a_wozek_bagazowy',9.1,.95,0,180),('a_wozek_bagazowy',9.95,.95,0,180),('a_lawka',15.55,.62,0,180),('a_stojak_gazety',7.58,7.85,0,270),('a_lawka',17.34,19.25,0,90),('a_lawka',17.34,21.58,0,90),('a_lawka',7.66,21.3,0,270)): wstaw(*q)
# ================= SIATKA =================
print('części',len(CZ),NM,round(time.time()-T0,1))
X0=12.5; OTW=[]; V=[];F=[];FM=[];UV=[];NR=[]; KOL=[]; off=0
def wzdluz(P,v,nn,mat):
    lo,hi=P.min(0),P.max(0); d=hi-lo; L=int(np.argmax(d)); I=[i for i in (0,1,2) if i!=L]; k=int(np.argmax(np.abs(nn))); f=.5 if mat=='listwa' or d[I].max()>=.3 else .375; w=lambda i:(v[i]-(lo[i]+hi[i])/2)/1.2+f
    if k==L: u,q=w(I[0]),v[I[1]]/1.2
    else: u,q=w(I[0] if k!=I[0] else I[1]),v[L]/1.2
    return (min(.97,max(.03,u)) if mat=='listwa' else u,q)
def rzut(v,nn,mat):
    k=np.argmax(np.abs(nn)); s=SK.get(mat,1); return [(v[2]/s,v[1]/s),(v[0]/s,v[2]/s),(v[0]/s,v[1]/s)][k]
for ic,(P,Fs,mat,uv,kat,kol) in enumerate(CZ):
    P=np.asarray(P); fn=[];fa=[]
    for f in Fs:
        q=P[f]; n_=np.zeros(3)
        for i in range(len(f)): n_+=np.cross(q[i],q[(i+1)%len(f)])
        a=np.linalg.norm(n_); fa.append(a/2); fn.append(n_/a if a>1e-12 else np.array([0,1.,0]))
    prz={}; key=[tuple(np.round(p,4)) for p in P]
    for i,f in enumerate(Fs):
        for v in f: prz.setdefault(key[v],[]).append(i)
    cs=cos(math.radians(kat)); kr={}
    for f in Fs:
        for i in range(len(f)): e=tuple(sorted((key[f[i]],key[f[(i+1)%len(f)]]))); kr[e]=kr.get(e,0)+1
    otw=any(v==1 for v in kr.values())
    for i,f in enumerate(Fs):
        if fa[i]<1e-9: continue
        nn=[]; 
        for v in f:
            s=sum((fn[j]*fa[j] for j in set(prz[key[v]]) if np.dot(fn[j],fn[i])>cs),np.zeros(3)); nn.append(s/(np.linalg.norm(s)+1e-12))
        F.append([off+v for v in f]); FM.append(MAT.index(mat)); NR.append(nn); OTW.append(otw)
        if kol is not None and mat in('kolory','lisc','metal'): u=((kol%8+.5)/8,1-(kol//8+.5)/8); UV.append([u]*len(f)); 
        elif mat=='kolory': UV.append([((3.5)/8,1-.5/8)]*len(f))
        elif mat=='metal': UV.append([((22%8+.5)/8,1-(22//8+.5)/8)]*len(f))
        elif uv is not None: UV.append(uv[i])
        elif mat=='listwa' or (mat=='drewno' and ic<NM and np.ptp(P,axis=0).max()<4): UV.append([wzdluz(P,P[v],fn[i],mat) for v in f])
        else: UV.append([rzut(P[v],fn[i],mat) for v in f])
    V+=[(p[0]-X0,p[2],p[1]) for p in P]; off+=len(P)
# hotel (x prawo, y góra, z w głąb) -> Blender (x, y w głąb, z góra): zmiana skrętności, więc odwracamy kolejność; normalne liczone z kolejności obiektów sprawdzamy niżej
F=[f[::-1] for f in F]; NR=[n[::-1] for n in NR]; UV=[list(u)[::-1] for u in UV]
from mathutils.bvhtree import BVHTree; from mathutils import Vector as Wk
B=BVHTree.FromPolygons([tuple(v) for v in V],F); rg=np.random.default_rng(1); OCZ=[]
for (x0,x1,y0,y1,z0,z1,n_) in ((7.6,17.4,.3,6.3,.7,12,70),(10.95,14.05,.3,3,.5,3.2,14),(7.6,17.4,.3,2.8,12.8,22.3,40),(.7,17.4,.3,3,22.9,26.6,26),(.7,10.4,.3,3,26.9,29.5,8),(5.2,6.9,.3,2.6,.8,3.4,8),(5.2,6.9,.3,2.6,4.7,6.4,8),(18.1,19.8,.3,2.6,.8,3.4,8),(4,6.9,.3,2.9,13.4,17.4,8),(18.1,21,.3,2.9,13.4,17.4,8),(15.95,17.2,.1,1,6.7,10.9,14),(9.4,10.7,.05,.17,8.1,9.5,8),(9.4,10.7,.23,.38,8.1,9.5,8)):
    for _ in range(n_): p=rg.uniform([x0,y0,z0],[x1,y1,z1]); OCZ.append(Wk((p[0]-X0,p[2],p[1])))
def widac(P,n,ile=1):
    k=0
    for q in P:
        q=q+n*.004
        for o in OCZ:
            d=o-q
            if d.dot(n)<=0: continue
            l=d.length
            if B.ray_cast(q,d/l,l)[0] is None:
                k+=1
                if k>=ile: return k
    return k
ok=[];odw=0
for i,f in enumerate(F):
    P=[Wk(V[v]) for v in f]; c=sum(P,Wk())/len(P); m=sum((np.array(n) for n in NR[i]),np.zeros(3)); n=Wk((m[0],m[2],m[1])).normalized(); S_=[c]+[c.lerp(p,.8) for p in P]+([c.lerp(p,.4) for p in P] if max((p-c).length for p in P)>.7 else [])+([c.lerp(p,.95) for p in P]+[P[j].lerp(P[j-1],.5).lerp(c,.1) for j in range(len(P))] if FM[i]<5 else [])
    a_,b_=(widac(S_,n,400),widac(S_,-n,400)) if OTW[i] else (widac(S_,n),0)
    if a_ and a_>=b_: ok.append(i)
    elif b_: F[i]=f[::-1]; NR[i]=[-q for q in NR[i]][::-1]; UV[i]=UV[i][::-1]; ok.append(i); odw+=1
print({m:sum(1 for i in ok if FM[i]==MAT.index(m)) for m in ('obicie','listwa')},'widoczne',len(ok),'z',len(F),'odwrócone',odw,round(time.time()-T0,1)); F=[F[i] for i in ok]; FM=[FM[i] for i in ok]; NR=[NR[i] for i in ok]; UV=[UV[i] for i in ok]
me=bpy.data.meshes.new('hol'); me.from_pydata(V,[],F); 
mats=[]
for m in MAT:
    M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; p=KAT+'t/'+m+'.png'; nt=M.node_tree
    if _os.path.exists(p) or m in('metal','lisc'):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p if _os.path.exists(p) else KAT+'t/kolory.png'); nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
    if m=='swiatlo': b.inputs['Emission Color'].default_value=(1,.86,.66,1); b.inputs['Emission Strength'].default_value=1.2
    me.materials.append(M)
me.polygons.foreach_set('material_index',FM); uvl=me.uv_layers.new(name='uv'); uvl.data.foreach_set('uv',np.array([c for f in UV for c in f],float).ravel())
me.polygons.foreach_set('use_smooth',[True]*len(F)); ob=bpy.data.objects.new('hol',me); bpy.context.scene.collection.objects.link(ob); me.update()
json.dump({'lampy':LAMPY},open(KAT+'lampy.json','w'))
np.savez(KAT+'norm.npz',n=np.array([c for f in NR for c in f]))
print('ściany',len(F),'trójkąty',sum(len(f)-2 for f in F),round(time.time()-T0,1)); bpy.ops.wm.save_as_mainfile(filepath=KAT+'hol0.blend')
