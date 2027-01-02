# baza mebli świata Nugis. Mebel: @mebel def nazwa(): środek podstawy w (0,0,0), y w górę, PRZÓD w stronę -z, metry.
# from baza2 import *  ;  na końcu pliku: if __name__=='__main__': arkusz('PLIK')   (opcjonalnie nazwy mebli w argumentach; --tyl obraca o 180, --bok o 90)
import sys; _av=sys.argv; sys.argv=['x']; sys.path.insert(0,'/tmp/hotel/bl/meble')
import baza as _b; from baza import *; from baza import _rzut; sys.argv=_av
import os
KAT2='/tmp/hotel/meb2/'
K=dict(biel=24,piasek=25,piasek2=26,cegla=27,cegla2=28,granat=29,niebieski=30,blekit=31,musztarda=32,musztarda2=33,szalwia=34,butelka=35,szalwia2=36,krem=37,miod=38,czern=39,porcelana=40,szary1=41,szary2=42,szary3=43,bordo=44,bordo2=45,papier=46,szklo=47,lisc=16,lisc2=17,lisc3=18,ziemia=8)
MEBLE=_b.MEBLE
def nic(p): return p
def klocek(x0,x1,y0,y1,z0,z1,mat,kolor=None,mac=None): pud(x0,x1,y0,y1,z0,z1,mat,0,1,kolor,mac)   # 12 trójkątów: książki, deseczki, tyły
def plyta(obr,z0,z1,mat,kolor=None,f=.015,mac=None,kat=40):  # gruba płyta o dowolnym obrysie WYPUKŁYM [(x,y)] przeciwnie do zegara (patrząc od tyłu, z +z: x w prawo, y w górę); np. zagłówek z łukiem
    c=np.mean(np.array(obr,float),0); k=lambda o:[(c[0]+(x-c[0])*(1-o/abs(x-c[0]) if abs(x-c[0])>o else 1),c[1]+(y-c[1])*(1-o/abs(y-c[1]) if abs(y-c[1])>o else 1)) for x,y in obr]
    loft([(z0,k(f)),(z0+f,k(0)),(z1-f,k(0)),(z1,k(f))],mat,kolor,kat,lambda p:(lambda q:mac(q) if mac else q)((p[0],p[2],-p[1])))   # uwaga: grubość liczona w -z: od -z0 do -z1
KANT=lambda n:1 if n<3 else 2   # styl bohatera: kanciasta sylwetka, naroża ścięte jedną płaszczyzną (tylko misy i sedesy, n>=3, mają dwie)
def pierscien(hw,hd,r,n=2,cx=0,cz=0):   # obrys zaokrąglonego prostokąta, przeciwnie do zegara; 4*(n+1) punktów
    n=KANT(n); r=max(1e-4,min(r,hw-1e-4,hd-1e-4)); return [(cx+sx*(hw-r)+cos(f+q)*r,cz+sz*(hd-r)+sin(f+q)*r) for sx,sz,f in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for q in np.linspace(0,pi/2,n+1)]
def loft(R,mat,kolor=None,kat=38,mac=None,dol=True,gora=True):  # R: [(y,[(x,z)…])] od dołu do góry, równe liczby punktów
    m=len(R[0][1]); V=[(x,y,z) for y,P in R for x,z in P]; F=[[i*m+k,(i+1)*m+k,(i+1)*m+(k+1)%m,i*m+(k+1)%m] for i in range(len(R)-1) for k in range(m)]
    if dol: F.append(list(range(m)))
    if gora: F.append([(len(R)-1)*m+k for k in range(m)][::-1])
    if mac: V=[mac(v) for v in V]
    dodaj(V,F,mat,None,kat,kolor)
def bryla(x0,x1,y0,y1,z0,z1,mat,r=.05,f=None,zw=0,pek=0,kolor=None,mac=None,n=None,kat=38,dol=True):
    # GŁÓWNE NARZĘDZIE: pękaty klocek. r promień naroży w planie, f fazka góra/dół, zw zwężenie ku górze (0.1 = 10%), pek wybrzuszenie boków w metrach
    n=n or (2 if r>.065 else 1); w,d,cx,cz=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2; f=min(r*.6,(y1-y0)*.45) if f is None else min(f,(y1-y0)*.49); h=y1-y0
    pek=min(pek,.012) if kat>=80 else min(pek*.4,.004)   # boki prawie płaskie: pękatość daje proporcja i duże ścięcia, nie beczka
    Y=[(y0,-f),(y0+f,0)]+([(y0+h*.5,pek)] if pek else [])+[(y1-f,0),(y1,-f)]
    R=[]
    for y,o in Y: k=1-zw*(y-y0)/h; R.append((y,pierscien(w*k+o,d*k+o,max(.002,r+o*.6),n,cx,cz)))
    loft(R,mat,kolor,kat,mac,dol)
def poduszka(x0,x1,y0,y1,z0,z1,mat='obicie',r=.09,kolor=None,mac=None,puch=.03): # miękka poduszka siedziska/oparcia
    bryla(x0,x1,y0,y1,z0,z1,mat,r,min((y1-y0)*.38,r*.8),.04,0,kolor,mac,2,85) if puch<=0 else pod_(x0,x1,y0,y1,z0,z1,mat,r,kolor,mac,puch)
def pod_(x0,x1,y0,y1,z0,z1,mat,r,kolor,mac,puch):
    w,d,cx,cz,h=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2,y1-y0; f=min(h*.36,r*.8)
    R=[(y0,-f),(y0+f,0),(y1-f,0),(y1-f*.25,-f*.7)]; loft([(y,pierscien(w+o,d+o,max(.004,r+o*.5),2,cx,cz)) for y,o in R]+[(y1+puch*.8,pierscien((w-f)*.55,(d-f)*.55,min(w,d)*.3,2,cx,cz))],mat,kolor,85,mac)
def toczone(prof,mat,kolor=None,n=8,cx=0,cz=0,y=0,mac=None,kat=42,splaszcz=1): # bryła obrotowa [(r,y)…]; promień 0 zamyka
    n=min(n,8); V=[];F=[];m=len(prof)
    for i in range(n):
        a=pi/n+2*pi*i/n
        for r,h in prof: V.append((cx+cos(a)*r,y+h,cz+sin(a)*r*splaszcz))
    for i in range(n):
        for j in range(m-1):
            a,b=i*m+j,((i+1)%n)*m+j; q=[a,a+1,b+1,b]
            if prof[j][0]<1e-6: q=[a,a+1,b+1]
            elif prof[j+1][0]<1e-6: q=[a,a+1,b]
            F.append(q)
    zam=prof[0]==prof[-1]   # profil zamknięty w pierścień (obręcz, rąbek): bez denek
    if prof[0][0]>1e-6 and not zam: F.append([i*m for i in range(n)])
    if prof[-1][0]>1e-6 and not zam: F.append([i*m+m-1 for i in range(n)][::-1])
    if mac: V=[mac(v) for v in V]
    dodaj(V,F,mat,None,kat,kolor)
def rurka(P,r,mat='metal',kolor=None,n=6,kon=True,kat=50):   # gruba rura po punktach; r liczba albo lista
    P=[np.array(p,float) for p in P]
    if not kon and len(P)>4 and np.allclose(P[0],P[-2]) and np.allclose(P[1],P[-1]):   # zamknięta pętla (lamówka): jedna szczelna obręcz
        P=P[:-2]; P=[p for i,p in enumerate(P) if np.linalg.norm(p-P[i-1])>1e-4]; m=len(P); c=sum(P)/m; N=sum((np.cross(P[i-1]-c,P[i]-c) for i in range(m)),np.zeros(3)); N/=np.linalg.norm(N); V=[]
        for i,p in enumerate(P):
            d=P[(i+1)%m]-P[i-1]; u=np.cross(N,d); u/=np.linalg.norm(u); d=np.cross(u,N); V+=[p+(u*cos(a)+N*sin(a))*r for a in (np.arange(n)+.5)*2*pi/n]
        return dodaj(V,[[i*n+k,i*n+(k+1)%n,(i+1)%m*n+(k+1)%n,(i+1)%m*n+k] for i in range(m) for k in range(n)],mat,None,kat,kolor)
    R=r if hasattr(r,'__len__') else [r]*len(P); V=[];F=[];u=None
    for i,p in enumerate(P):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d)
        if u is None: u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0])
        u=u-d*np.dot(u,d); u/=np.linalg.norm(u); v=np.cross(d,u); V+=[p+(u*cos(a)+v*sin(a))*R[i] for a in (np.arange(n)+.5)*2*pi/n]
    F=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(len(P)-1) for k in range(n)]
    if kon: F+=[list(range(n))[::-1],[(len(P)-1)*n+k for k in range(n)]]
    dodaj(V,F,mat,None,kat,kolor)
def bok(x,g,obr,mat='obicie',kolor=None,f=.03,kat=60,zb=0):   # KANCIASTY PODŁOKIETNIK / BOK: wypukły profil boczny [(z,y)…] wyciągnięty na grubość g wokół x; zb: pochylenie na zewnątrz
    P=obr if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(obr,obr[1:]+obr[:1]))>0 else obr[::-1]; s=1 if x>=0 else -1
    plyta(P,-g/2,g/2,mat,kolor,f,lambda p:(x-p[2]+s*zb*(p[1]-P[0][1]),p[1],p[0]),kat)
def noga(x,z,h,mat='drewno',g=.05,d=.03,rozchyl=.05,kolor=None,n=4,y0=0):  # gruba, zwężana i rozchylona; h: wysokość, u góry w (x,z)
    l=math.hypot(x,z) or 1; rurka([(x,y0+h,z),(x+x/l*rozchyl,y0,z+z/l*rozchyl)],[g*1.18,d*1.18] if n==4 else [g,d],mat,kolor,n)
def nogi(px,pz,h,**k): [noga(sx*px,sz*pz,h,**k) for sx in (-1,1) for sz in (-1,1)]
def galka(x,y,z,r=.03,mat='metal',kolor=None,os_='z'):  # duża okrągła gałka na froncie (wystaje w -z)
    M=(lambda p:(x+p[0],y+p[2],z-p[1])) if os_=='z' else (lambda p:(x+p[0],y+p[1],z+p[2])); toczone([(r*.55,-.004),(r*.55,r*.5),(r,r*.8),(r*.9,r*1.4),(0,r*1.65)],mat,kolor,8,mac=M,kat=80)
def uchwyt(x,y,z,l=.14,r=.014,mat='metal',kolor=None,pion=False): # gruby uchwyt w kształcie U
    P=[(-l/2,0),(-l/2+.01,.035),(l/2-.01,.035),(l/2,0)]; rurka([(x+(0 if pion else a),y+(a if pion else 0),z-b) for a,b in P],r,mat,kolor,6,False)
def front(x0,x1,y0,y1,z,mat='drewno',g=.022,r=.03,kolor=None):   # wypukła płycina drzwiczek/szuflady na licu z (wystaje w -z)
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; loft([(q,pierscien(w-o,h-o,r,1,cx,cy)) for q,o in ((-.006,0),(g*.45,0),(g,g*.7))],mat,kolor,40,lambda p:(p[0],p[2],z-p[1]),False)
def klosz(y0,y1,r0,r1,cx=0,cz=0,n=10): toczone([(r0*.94,y0+.01),(r0,y0),(r0*.97,y0+(y1-y0)*.12),(r1,y1),(r1*.9,y1+.004),(r1*.3,y1-.02)],'swiatlo',None,n,cx,cz,kat=70)
def lisc_duzy(p,a,el,l,sz,kk=16):    # jeden szeroki liść z załamaniem: punkt nasady, kierunek w planie, uniesienie, długość, szerokość
    p=np.array(p,float); d=np.array([cos(a)*cos(el),sin(el),sin(a)*cos(el)]); b=np.array([-sin(a),0,cos(a)]); u=np.cross(d,b); u=u if u[1]>0 else -u; dn=lambda q:np.array([0,-.30*l*q*q,0]); S_=[p,p+d*l*.34+dn(.34),p+d*l*.7+dn(.7),p+d*l*1.04+dn(1.04)]
    for s,k in ((1,kk+1),(-1,kk)): L1=S_[1]+b*s*sz*.92+u*.07*l; L2=S_[2]+b*s*sz*.86+u*.05*l; dodaj([*S_,L1,L2],[[0,1,4],[1,2,5,4],[2,3,5]] if s>0 else [[0,4,1],[1,4,5,2],[2,5,3]],'lisc',None,60,k)
def obrot_y(st,x=0,y=0,z=0): c,s=cos(math.radians(st)),sin(math.radians(st)); return lambda p:(x+p[0]*c+p[2]*s,y+p[1],z-p[0]*s+p[2]*c)
def pochyl(k,y0=0): return lambda p:(p[0],p[1],p[2]+k*max(0,p[1]-y0)) # odchylenie do tyłu
def wstaw(id,x=0,y=0,z=0,st=0,sk=1):   # wstawia inny gotowy mebel (np. telefon na biurku)
    M=obrot_y(st,x,y,z); St=list(CZ); CZ.clear(); MEBLE[id](); N=list(CZ); CZ.clear(); CZ.extend(St)
    for P,F,m,uv,kat,kol in N: CZ.append((np.array([M(np.array(v)*sk) for v in P]),F,m,uv,kat,kol))
# ---------- siatka z własnym kątem wygładzania części i normalnymi ważonymi polem ----------
_mt={}
def material(m):
    if m in _mt: return _mt[m]
    M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.45 if m=='metal' else .8; p=KAT2+'t/'+m+'.png'; p=p if os.path.exists(p) else KAT2+'t/kolory.png'
    if m=='swiatlo': b.inputs['Base Color'].default_value=(1,.86,.62,1); b.inputs['Emission Color'].default_value=(1,.82,.55,1); b.inputs['Emission Strength'].default_value=.75
    elif m=='szklo': b.inputs['Base Color'].default_value=(.45,.62,.68,1); b.inputs['Roughness'].default_value=.2
    else: t=M.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p); M.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
    _mt[m]=M; return M

# UKŁAD SŁOJÓW: drewno zawsze biegnie wzdłuż części (nogi, listwy, krawędzie blatu), a deski na dużych płaszczyznach leżą symetrycznie; żadnych szwów w poprzek wąskich krawędzi
def slojeuv(P,F,mat):
    if mat not in('drewno','listwa','orzech','jasny','p-mahon','p-orzech','p-jesion','p-brzoza','p-czeczota'): return None
    P=np.asarray(P,float); s=SK.get(mat,1.2); w=np.ptp(P,axis=0); o=np.argsort(-w); D=[np.eye(3)[k] for k in o]; c=(P.max(0)+P.min(0))/2
    if w[o[1]]<.45*w[o[0]] or len(P)<=24 and min(w[:2].max(),w[2])<.2*w[1]:
        q=P-P.mean(0); d=np.linalg.svd(q,full_matrices=False)[2][0]
        if abs(d[o[0]])>.8: D[0]=d*np.sign(d[o[0]])
    G={}; N=[]
    for i,f in enumerate(F):
        q=P[f]; n=sum((np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0]) for a in range(len(f))),np.zeros(3)); n=n/max(1e-12,np.linalg.norm(n)); N.append(n); G.setdefault((*np.round(n*8).astype(int),round(float(n@q[0])*80)),[]).append(i)
    O=[None]*len(F); ziar=int(abs(c@[37.1,91.7,53.3])*100)
    for I in G.values():
        n=N[I[0]]; g=None
        for d in D:
            g=d-n*(d@n)
            if np.linalg.norm(g)>.5: break
        X=np.concatenate([P[F[i]] for i in I]); B_=max(I,key=lambda i:max(np.linalg.norm(P[F[i][k]]-P[F[i][k-1]]) for k in range(len(F[i])))); e=max((P[F[B_][k]]-P[F[B_][k-1]] for k in range(len(F[B_]))),key=np.linalg.norm); l=np.linalg.norm(e)
        if l>1e-6 and np.ptp(X@np.cross(e/l,n))<.105 and np.ptp(X@g)<.05+.5*abs(e@g): g=e if e@g>=0 else -e   # wąska ścianka: słój wzdłuż jej najdłuższej krawędzi
        g=g/max(1e-9,np.linalg.norm(g)); a=np.cross(g,n); xa=X@a; W=np.ptp(xa); m=(xa.max()+xa.min())/2; dl=np.ptp(X@g); pl=s/4; v0=(ziar%7)/7
        if W>pl*1.41:   # szeroka płaszczyzna: deski od środka, parzyście albo nieparzyście
            k=max(2,round(W/pl)); sk=W/k if k<5 else pl; sr=.125 if k%2 else .25
            u=lambda p:sr+(p@a-m)/sk*.25
        elif W>.105 and dl<3.2*W+.4: u=lambda p:.625+(p@a-m)/max(W*1.06,pl*.7)*.25   # jeden piękny słój pośrodku
        else: u=lambda p:.375+.5*(ziar%2)+(p@a-m)/max(s,W*4.4)
        seg=dl<.6*np.ptp(P@g); vm=c@g if seg else (X@g).mean(); vf=1 if seg else 1/min(1.45,max(.7,W*1.06/pl)); vv=(lambda p:.5+(p@g-vm)/s*vf) if .105<W<=pl*1.41 else (lambda p:v0+(p@g)/s)
        for i in I: O[i]=[(float(u(P[v])),float(vv(P[v]))) for v in F[i]]
    return O
def siatka2(cz,nazwa,dx=0,dz=0):
    V=[];F=[];FM=[];UV=[];OS=set();off=0; ml=[]
    for P,Fs,mat,uv,kat,kol in cz:
        P=np.asarray(P,float); E={}; uv=slojeuv(P,Fs,mat) if uv is None else uv
        if mat not in ml: ml.append(mat)
        for i,f in enumerate(Fs):
            q=P[f]; nn=sum((np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0]) for a in range(len(f))),np.zeros(3)); l=np.linalg.norm(nn)
            if l<1e-10: continue
            nn=nn/l
            if mat in('kolory','lisc','metal'): c=kol if kol is not None else {'kolory':24,'lisc':16,'metal':22}[mat]; u=[((c%8+.5)/8,1-(c//8+.5)/8)]*len(f)
            elif uv is not None: u=list(uv[i])
            else: u=[_rzut(P[v],nn,mat) for v in f]
            F.append([off+v for v in f][::-1]); UV+=u[::-1]; FM.append(ml.index(mat))
            for a in range(len(f)): E.setdefault(tuple(sorted((off+f[a],off+f[(a+1)%len(f)]))),[]).append(nn)
        c=cos(math.radians(kat)); OS|={e for e,N in E.items() if len(N)!=2 or np.dot(*N)<c}
        V+=[(p[0]+dx,p[2]+dz,p[1]) for p in P]; off+=len(P)
    me=bpy.data.meshes.new(nazwa); me.from_pydata(V,[],F)
    for m in ml: me.materials.append(material(m))
    me.polygons.foreach_set('material_index',FM); me.uv_layers.new(name='uv').data.foreach_set('uv',np.array(UV,float).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(F))
    for e in me.edges:
        if tuple(sorted(e.vertices)) in OS: e.use_edge_sharp=True
    me.update(); o=bpy.data.objects.new(nazwa,me); bpy.context.scene.collection.objects.link(o); w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True; w.mode='FACE_AREA'; return o
def sprawdz(n):   # ostrzeżenia: brak styku z podłogą, dziury, za dużo trójkątów, odwrócone bryły, poza WYMIARY
    c=czesci(MEBLE[n]); P=np.concatenate([q[0] for q in c]); a,b=P.min(0),P.max(0); w=b-a; tr=sum(len(f)-2 for q in c for f in q[1]); U=[]
    if n in WYM:
        W=WYM[n]
        for i,k in enumerate('whd'):
            if k in W and w[i]>W[k]+(.10 if k=='h' else max(.07,.06*W[k])): U.append(f'{k} {w[i]:.2f}>{W[k]}')
    if abs(a[1])>.012 and not getattr(MEBLE[n],'wisi',0): U.append(f'dół y={a[1]:.3f}')
    for j,(Q,F,m,*_) in enumerate(c):
        Q=np.asarray(Q,float); E={}
        for f in F:
            for i in range(len(f)): e=(f[i],f[(i+1)%len(f)]); E[e]=E.get(e,0)+1
        zam=all((y,x) in E for x,y in E); vol=sum(np.dot(Q[f[0]],np.cross(Q[f[i]],Q[f[i+1]]))/6 for f in F for i in range(1,len(f)-1))
        if zam and vol<-1e-9 and m!='lisc': U.append(f'część {j} ({m}) wywrócona')
    o_=__import__('scal').scal(c)[1]
    if o_['otwarte']: U.append(f"NIESZCZELNE CZĘŚCI (indeks, materiał): {o_['otwarte'][:6]}")
    if o_['bryly']>1: U.append(f"{o_['bryly']} OSOBNYCH BRYŁ, reszty nie dotykają (cm³, środek): {o_['luzne'][:4]}")
    if m0:=__import__('nakladki').nakladki(c): U.append('NAKŁADAJĄ SIĘ: '+'; '.join(f'{s:.0f} cm² części {i}/{j} przy {p}' for s,i,j,p in m0[:3])+(f' i {len(m0)-3} innych' if len(m0)>3 else ''))
    return {'w':round(float(w[0]),2),'h':round(float(b[1]),2),'d':round(float(w[2]),2),'tr':tr},U
WYM=json.load(open(KAT2+'wymiary.json'))  # id: {'w':,'h':,'d':} największe dozwolone wymiary (z planu hotelu)
def wisi(f): f.wisi=1; return f   # dekorator dla rzeczy na ścianie/suficie/na blacie
def arkusz(plik,szer=6.6,sam=10):
    from mathutils import Vector
    A=sys.argv[1:]; st=180 if '--tyl' in A else 90 if '--bok' in A else 0; kr=0 if '--prosto' in A else 20; nz=[a for a in A if a in MEBLE] or [n for n in MEBLE if MEBLE[n].__module__=='__main__']; op={}; Sc=bpy.context.scene; x=0; rz=[[]]
    for n in nz:
        op[n],U=sprawdz(n); print(n,op[n],'  !!! '+'; '.join(U) if U else '')
        M=obrot_y(st+kr); c=[(np.array([M(v) for v in q[0]]),*q[1:]) for q in czesci(MEBLE[n])]; P=np.concatenate([q[0] for q in c]); a,b=P.min(0),P.max(0)
        if x+b[0]-a[0]>szer and x: rz.append([]); x=0
        rz[-1].append((n,c,a,b,x)); x+=b[0]-a[0]+.35
    if len(nz)>1 and not st: json.dump(op,open(KAT2+plik+'.json','w'),indent=0)
    z=0; mx=max(r[-1][4]+r[-1][3][0]-r[-1][2][0] for r in rz); top=0
    for r in rz[::-1]:   # pierwszy rząd z tyłu; odstęp zależny od wysokości rzędu przed nim
        d=max(q[3][2]-q[2][2] for q in r); H=max(q[3][1] for q in r)
        for n,c,a,b,x in r: siatka2(c,n,x-a[0],z-a[2])
        top=z+d; hz=H; z+=d+.35+H*1.15
    bpy.ops.mesh.primitive_plane_add(size=90); g=bpy.context.object; g.location.z=-.001; M=bpy.data.materials.new('p'); M.use_nodes=True; M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.52,.49,.47,1); g.data.materials.append(M)
    Sc.render.engine='CYCLES'; Sc.cycles.samples=sam; Sc.cycles.use_denoising=True; Sc.render.threads_mode='FIXED'; Sc.render.threads=1 if os.environ.get('W1') else 2; W=bpy.data.worlds.new('w'); Sc.world=W; W.use_nodes=True; B=W.node_tree.nodes['Background']; B.inputs[0].default_value=(.86,.84,1,1); B.inputs[1].default_value=.7; Sc.view_settings.view_transform='Standard'
    s=bpy.data.lights.new('s','SUN'); s.energy=2.3; s.angle=.2; s.color=(1,.93,.82); so=bpy.data.objects.new('s',s); so.rotation_euler=(.7,-.5,0); Sc.collection.objects.link(so)
    k=bpy.data.cameras.new('c'); k.type='ORTHO'; el=math.radians(32); hv=top*sin(el)+hz*cos(el)+.5; wv=mx+.5; X=1300; Y=int(X*hv/wv); 
    if Y>1400: X=int(X*1400/Y); Y=1400
    Sc.render.resolution_x,Sc.render.resolution_y=X,Y; k.ortho_scale=max(wv,hv); co=bpy.data.objects.new('c',k); C=Vector((mx/2,top/2,hz*.5*0+ .5*hz)); D=Vector((0,-cos(el),sin(el))); C=Vector((mx/2,top/2,hz/2)); co.location=C+D*60; co.rotation_euler=(-D).to_track_quat('-Z','Y').to_euler(); Sc.collection.objects.link(co); Sc.camera=co
    Sc.render.filepath=KAT2+'z/'+plik+('-tyl' if st==180 else '-bok' if st==90 else '')+'.png'; bpy.ops.render.render(write_still=True); print('->',Sc.render.filepath)

def jak(id,wz,st=0,sk=(1,1,1),**zmiana):   # sk: lekkie rozciągnięcie (x,y,z) do wymiarów; id ma ten sam model co wzorzec wz; zmiana: K=numer koloru zamiast innego, np. jak('b_x','w_lozko',k30=29) zamienia barwę 30 na 29
    zm={int(a[1:]):v for a,v in zmiana.items()}
    def f():
        M=obrot_y(st); St=list(CZ); CZ.clear(); MEBLE[wz](); N=list(CZ); CZ.clear(); CZ.extend(St)
        for P,F,m,uv,kat,kol in N: CZ.append((np.array([M(np.array(v)*sk) for v in P]),F,m,uv,kat,zm.get(kol,kol)))
    f.__name__=id; f.__module__='__main__'; f.wisi=getattr(MEBLE[wz],'wisi',0); MEBLE[id]=f; return f
def braki(cz):   # czego jeszcze nie ma z listy podzial.json[cz]
    L=json.load(open(KAT2+'podzial.json'))[cz]; b=[k for k in L if k not in MEBLE]; print(f'{cz}: zrobione {len(L)-len(b)}/{len(L)}; brakuje:',' '.join(b)); return b
