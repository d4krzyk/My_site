import bpy, bmesh, math, numpy as np, sys, json, os as _os, time
from math import pi, sin, cos, tan
KAT='/tmp/claude-0/s/111232509825/scratchpad/hol3/'; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
MAT=['piask','posadzka','deski','beton','drewno','obicie','dywan','listwa','lastryko','kolory','zegar','mozaika','metal','swiatlo','lisc','szklo','tapeta','boazeria','tynk','p-orzech','p-orzech-c','p-granat','p-skaj','p-szyba','p-jesion','s-boazeria-ciemna','s-lastryko-prl','p-jesion','s-boazeria-ciemna','p-panorama','p-ubrania']
SK={'piask':2.4,'posadzka':2.4,'deski':2.4,'beton':2.4,'drewno':1.2,'obicie':.8,'listwa':1.2,'lastryko':.8,'metal':1,'swiatlo':1,'szklo':1,'tapeta':1.2,'boazeria':1.2,'tynk':2.4,**{k:1.2 for k in ('p-orzech','p-orzech-c','p-granat','p-skaj','p-szyba','s-lastryko-prl')}}
sys.path.insert(0,KAT); from powierzchnie import uklad_kamieni,uv_kamienia,szukaj
_cw=_os.getcwd(); _a=sys.argv; sys.argv=['x']; sys.path.insert(0,'/tmp/claude-0/s/111232509825/scratchpad/meb2'); _os.chdir('/tmp/claude-0/s/111232509825/scratchpad/meb2'); import V2, P1, A2 as MA2, baza2 as _bz; from uvm import przygotuj as _prz; _os.chdir(_cw); sys.argv=_a; bpy.ops.wm.read_factory_settings(use_empty=True)
_PM={}
def wstaw(id,x,y,z,obr=0,prz=0,lustro=False):   # gotowy mebel w układzie z uklad.json; prz: przechylenie wokół osi z mebla, lustro: odbicie lewo-prawo
    if id not in _PM: _PM[id]=_prz(id,_bz.czesci(_bz.MEBLE[id]))
    c,s=cos(math.radians(obr)),sin(math.radians(obr)); a,b=cos(math.radians(prz)),sin(math.radians(prz))
    for P,F_,mat,uv,kat,kol in _PM[id]:
        P=np.array(P,float); P=np.stack([P[:,0]*a-P[:,1]*b,P[:,0]*b+P[:,1]*a,P[:,2]],1)
        if lustro: P[:,0]*=-1; F_=[f[::-1] for f in F_]; uv=None if uv is None else [u[::-1] for u in uv]
        m='metal' if mat in('metal','blacha') else mat if mat in MAT else 'kolory'
        if m in('kolory','metal','lisc','swiatlo'): uv=None; kol=kol if kol is not None else {'metal':22,'lisc':16}.get(m,24)
        CZ.append((np.stack([x+P[:,0]*c+P[:,2]*s,y+P[:,1],z-P[:,0]*s+P[:,2]*c],1),F_,m,uv,kat,kol))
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
def sciana(os,c,a,b,y0,y1,g,otw,mat,faza=.018,bez_g=True,ostre=(),plan=None,tnij=(),uvf=None,usun=None):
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
    for o,q,*zm in tnij: potnij(bm,o,q,[f for f in bm.faces if f.calc_center_bounds().z>zm[0]] if zm else None)
    if usun: bmesh.ops.delete(bm,geom=[f for f in bm.faces if usun(f.calc_center_bounds())],context='FACES')   # to, co siedzi w innej bryle: jego czerń przeciekała na widoczny brzeg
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
KTN=[(2,.285),(2,12.115),(2,12.735),(1,3.343,12.73),(1,3.383)]; UB=lambda c:c.y>(3.383 if c.z<12.735 else 3.343)   # cięcie pod stropem tylko w pasażu; w holu robiło czarną kreskę pod gzymsem
sciana('z',7.2,.3,22.725,0,3.46,.3,okL+paL,'piask',plan=strefy('z',XL),tnij=KTN,usun=UB); sciana('z',17.8,.3,22.6,0,3.46,.3,okP+paP,'piask',plan=strefy('z',XP),tnij=KTN+[(2,22.515)],usun=UB)
for c,l,p,q in ((7.2,XL,PZ,'gl'),(17.8,XP,PZ[:1],'gp')): sciana('z',c,.3,12.75,3.42,7.3,.3,[],'piask',plan=strefy('z',l,True),tnij=[(2,.285),(2,12.453),(1,3.6),(1,6.615)],usun=lambda c:c.z>12.453 or c.y<3.6)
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
sciana('x',.15,7.05,17.95,0,7.3,.3,[(10.9,14.1,0,3.15)],'deski',uvf=dsk,tnij=[(0,XL-.003),(0,XP+.003),(1,6.405)])
# ściana nad przejściem (mozaika) i przejście
sciana('x',12.6,7.05,17.95,3.34,7.3,.3,[],'deski',uvf=dsk,tnij=[(0,XL-.003),(0,XP+.003),(1,6.405),(1,3.6)],usun=lambda c:not XL-.003<c.x<XP+.003 or c.y<3.6); 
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
    for v in bm.verts: v.co=((x0+x1)/2+v.co.x*(x1-x0),1.435+v.co.y*2.99,12.425+v.co.z*.65)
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
        for i,t in enumerate((0,.045,.955,1)): pr.append((.132 if (0<i<n)==0 and 0<k*3+i<9 else .15,-w/2+w/3*(k+t)))   # płaski słup z dwoma cienkimi rowkami (dawne ostre żłobki wyglądały jak zasłona)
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
    for u,v in ({XL:[(.91,2.39),(5.26,6.94)],XP:[(1.11,3.09),(5.05,5.55),(11.45,11.95)]}.get(c,[]) if os_=='z' else []): R=[q for p in R for q in ((p[0],min(p[1],u)),(max(p[0],v),p[1])) if q[1]-q[0]>.05]
    for p in R: listwa_b(os_,c,s_,*p)
# sufity
kaseton([(XL+.05,.3,6.60),*[(x+.1,.24,6.60) for x in (9.31,11.37,13.43,15.49)],(XP-.05,.3,6.60)],[(.42,.3,6.39),*[(2.41+i*2.15,.34,6.19 if i in (1,3) else 6.39) for i in range(5)],(12.35,.3,6.39)],0,0,YS,0,'deski','beton')
kaseton([(XL+.05,.3,3.09),*[(x+.1,.22,3.09) for x in (9.31,11.37,13.43,15.49)],(XP-.05,.3,3.09)],[(12.85,.3,2.94),*[(14.567+i*1.667,.32,2.94) for i in range(5)],(22.45,.3,2.94)],0,0,3.34,0,'deski','beton',(12.75,22.6))
dodaj([(.4,3.34,22.6),(17.7,3.34,22.6),(17.7,3.34,29.7),(.4,3.34,29.7)],[[0,1,2,3]],'beton')
dodaj([(7.2,2.94,22.6),(17.7,2.94,22.6),(17.7,3.34,22.6),(7.2,3.34,22.6)],[[0,1,2,3]],'deski',[[(a/2.4,b/16) for a,b in ((7.2,6),(17.7,6),(17.7,9),(7.2,9))]])  # bok ostatniej belki od strony korytarza (była dziura)
# lampy: płaskie, mleczne klosze w metalowej obręczy
LAMPY=[]
def lampa(x,z,y,r,e=1):
    wstaw('p_plafon_d',x,y,z); LAMPY.append((x,y-.42,z,r,e*(1 if y>5 else 1.25))); return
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
    p(a-f,a,0,h+f,g-.02,g+.032,'drewno',.010,None,2); p(b,b+f,0,h+f,g-.02,g+.032,'drewno',.010,None,2); p(a-.013,b+.013,h,h+f-.004,g-.02,g+.027,'drewno',.010,None,2)   # nadproże wchodzi w stojaki i jest odrobinę cofnięte, więc fazy nie robią rowka
    p(a-.03,a,0,h,-g,g-.006,'drewno',.0); p(b,b+.03,0,h,-g,g-.006,'drewno',.0); p(a-.03,b+.03,h,h+.03,-g,g-.006,'drewno',.0)
    m=(a+b)/2; S=[(a-.002,b+.002)] if b-a<1.2 else [(a-.002,m-.002),(m+.002,b+.002)]; w1=min(.055,g-.02)
    if len(S)>1: p(m-.012,m+.012,.006,h,w1-.03,w1+.008,'drewno',.004)            # listwa przymykowa zamiast ciemnej szczeliny
    for k,(u0,u1) in enumerate(S):
        # drzwi z kompletu recepcji: gładkie skrzydło, na nim tafle forniru z ciemną fugą jak na ladzie i mosiężny pas na dole
        p(u0,u1,.004,h+.002,w1-.030,w1-.012,'p-orzech-c',0); um=(u1-.27 if k==0 else u0+.27) if u1-u0>.8 else None   # jedna fuga bliżej klamki; pośrodku drzwi wyglądałyby na dwuskrzydłowe
        for q0,q1 in ([(u0,um-.007),(um+.007,u1)] if um else [(u0,u1)]): p(q0,q1,.004,h+.002,w1-.014,w1,'drewno',.006)
        p(u0+.05,u1-.05,.05,.21,w1-.004,w1+.006,'metal',.004,P1.Q['musztarda2'])
        kl=u1-.062 if k==0 else u0+.062; dk=-1 if k==0 else 1; ku=(1 if strona>0 else -1) if os=='z' else (-1 if strona>0 else 1); X_,Y_,Z_=P(kl,1.04,w1); wstaw('p_klamka',X_,Y_,Z_,(270 if strona>0 else 90) if os=='z' else (180 if strona>0 else 0),0,ku*dk<0)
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
    G=x-s*wn[0]; x0,x1=sorted((G,x-s*.15)); V=[(x0,0,za),(x1,0,za),(x1,0,zb),(x0,0,zb),(x0,3.34,za),(x1,3.34,za),(x1,3.34,zb),(x0,3.34,zb)]   # pudło prawdziwego pokoju za ścianą; meble i rzeczy są z pokoje.json (dokłada je uklad.py)
    m=wn[1]; dodaj(V,[[0,1,2,3]],'beton',None,20); dodaj(V,[[4,7,6,5]],'tynk',None,20); dodaj(V,[[0,4,5,1],[3,2,6,7],([0,3,7,4] if s>0 else [1,5,6,2])],m,None,20)
okienko(7.2,1,1.0,2.3,(6.8,'tynk'),.30,4.325); okienko(7.2,1,5.35,6.85,(4.5,'s-boazeria-ciemna'),4.475,7.325); okienko(17.8,-1,1.2,3,(3.7,'tynk'),.30,5.625)
# wejścia do baru i kawiarni: uskok i ciepły mrok za nim
# kinkiety na pilastrach: mleczny kielich w stalowej obręczy, świeci w górę i w dół
def kinkiet(x,z,s,y=2.12):
    wstaw('p_kinkiet_d',x+s*.152,y,z,270 if s>0 else 90); LAMPY.append((x+s*.56,y-.02,z,.14,1.9)); return
    cx=x+s*.27; obrot([(.0,-.20),(.055,-.17),(.12,-.02),(.15,.10),(.135,.10)],cx,z,8,'swiatlo',None,50,y); obrot([(.128,-.02),(.142,.0),(.142,.03),(.136,.045)],cx,z,8,'metal',None,40,y); obrot([(0,-.25),(.03,-.24),(.06,-.17)],cx,z,8,'metal',None,40,y); x0,x1=sorted((x+s*.12,x+s*.20)); pud(x0,x1,y-.24,y+.06,z-.05,z+.05,'metal',.01,1)
    LAMPY.append((cx+s*.02,y+.26,z,.09,1.1)); LAMPY.append((cx+s*.16,y-.22,z,.09,.45))
for z in PZ: kinkiet(XL,z,1); 
kinkiet(XP,PZ[0],-1)
for z in (17.9,): kinkiet(XL,z,1,1.95); kinkiet(XP,z,-1,1.95)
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
# ================= SALONIK =================
CXs,CZs=9.9,8.4
n=28; R=1.75; V=[(CXs,.012,CZs)]+[(CXs+cos(2*pi*i/n)*R,.012,CZs+sin(2*pi*i/n)*R) for i in range(n)]+[(CXs+cos(2*pi*i/n)*(R+.012),0,CZs+sin(2*pi*i/n)*(R+.012)) for i in range(n)]
dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i] for i in range(n)],'dywan',[[(.5,.5),*[(.5+cos(2*pi*j/n)*.465,.5+sin(2*pi*j/n)*.465) for j in ((i+1)%n,i)]] for i in range(n)]+[[(.5+cos(2*pi*j/n)*.455,.5+sin(2*pi*j/n)*.455) for j in (i,(i+1)%n,(i+1)%n,i)] for i in range(n)])
pud(11.3,13.7,0,.014,3.7,4.9,'kolory',.005,1,8)
NM=len(CZ)
# ================= MEBLE z uklad.json =================
for q in json.load(open(KAT+'uklad.json')):
    if q[0]=='a_dywan_okragly': continue   # dywan ma własną siatkę wyżej
    wstaw(q[0],q[1],q[2],q[3],q[4],q[5] if len(q)>5 else 0)
    if q[0]=='p_lampka_h': LAMPY.append((q[1],q[2]+.235,q[3],.06,.8))
    if q[0]=='p_lampa_p': LAMPY.append((q[1],q[2]+1.42,q[3],.08,1.1))
    if q[0]=='p_plafon': LAMPY.append((q[1],q[2]-.42,q[3],.21,2.8 if 3<q[1]<4 else 1.7))   # lampy w pokojach za okienkami
    if q[0]=='p_budka': LAMPY.append((q[1],2.0,q[3],.08,.30))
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
for (x0,x1,y0,y1,z0,z1,n_) in ((7.6,17.4,.3,6.3,.7,12,70),(10.95,14.05,.3,3,.5,3.2,14),(7.6,17.4,.3,2.8,12.8,22.3,40),(.7,17.4,.3,3,22.9,26.6,26),(.7,10.4,.3,3,26.9,29.5,8),(5.2,6.9,.3,2.6,.8,3.4,8),(5.2,6.9,.3,2.6,4.7,6.4,8),(18.1,19.8,.3,2.6,.8,3.4,8),(4,6.9,.3,2.9,13.4,17.4,8),(18.1,21,.3,2.9,13.4,17.4,8),(15.75,17.2,.1,1,5.6,11.4,24),(16.9,17.2,1.2,2.6,7,10.6,10),(9.3,10.5,.04,.17,7.9,8.9,10),(9.3,10.5,.23,.44,7.9,8.9,10),(8.9,10.9,.03,.16,7.0,9.8,16),(16.8,17.4,.2,1.9,19,19.6,8)):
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
    if not a_ and not b_ and not OTW[i] and sum(((P[j]-P[0]).cross(P[j-1]-P[0])).length for j in range(2,len(P)))/2>.12: a_=1   # duża ściana zamkniętej bryły zostaje, nawet gdy próbki trafiły w zasłonięte miejsca (plecy tablicy na klucze)
    if a_ and a_>=b_: ok.append(i)
    elif b_: F[i]=f[::-1]; NR[i]=[-q for q in NR[i]][::-1]; UV[i]=UV[i][::-1]; ok.append(i); odw+=1
print({m:sum(1 for i in ok if FM[i]==MAT.index(m)) for m in ('obicie','listwa')},'widoczne',len(ok),'z',len(F),'odwrócone',odw,round(time.time()-T0,1)); F=[F[i] for i in ok]; FM=[FM[i] for i in ok]; NR=[NR[i] for i in ok]; UV=[UV[i] for i in ok]
me=bpy.data.meshes.new('hol'); me.from_pydata(V,[],F); 
mats=[]
for m in MAT:
    M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; p=KAT+'t/'+m+'.png'; nt=M.node_tree
    if _os.path.exists(p) or m in('metal','lisc'):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p if _os.path.exists(p) else KAT+'t/kolory.png'); nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
    if m=='swiatlo':
        mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); lp=nt.nodes.new('ShaderNodeLightPath'); o_=nt.nodes['Material Output']; nt.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o_.inputs['Surface'])
    if m=='p-szyba': tr=nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(tr.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
    if m=='swiatlo': b.inputs['Emission Color'].default_value=(1,.86,.66,1); b.inputs['Emission Strength'].default_value=1.2
    me.materials.append(M)
me.polygons.foreach_set('material_index',FM); uvl=me.uv_layers.new(name='uv'); uvl.data.foreach_set('uv',np.array([c for f in UV for c in f],float).ravel())
me.polygons.foreach_set('use_smooth',[True]*len(F)); ob=bpy.data.objects.new('hol',me); bpy.context.scene.collection.objects.link(ob); me.update()
json.dump({'lampy':LAMPY},open(KAT+'lampy.json','w'))
np.savez(KAT+'norm.npz',n=np.array([c for f in NR for c in f]))
print('ściany',len(F),'trójkąty',sum(len(f)-2 for f in F),round(time.time()-T0,1)); bpy.ops.wm.save_as_mainfile(filepath=KAT+'hol0.blend')
