# WNĘTRZA, KAWAŁY, PRĘTY, MEBLE -> bufory.pkl
from siatka import *
import time; t0=time.time()
SK=pickle.load(open('skora.pkl','rb')); LICA=pickle.load(open('lica.pkl','rb')); PASY=PAS
class Skora:   # głębokość lica elewacji (żebra, belki, pas) w punkcie
    def __init__(s,r): s.Q=SK.get(r,np.zeros((0,3,3))); s.r=r
    def __call__(s,c):
        Q=s.Q; m=(Q[:,:,0].min(1)<=c[0])&(Q[:,:,0].max(1)>=c[0])&(Q[:,:,1].min(1)<=c[1])&(Q[:,:,1].max(1)>=c[1]); q=Q[m]
        if not len(q): return 0.
        a,b,d=q[:,0,:2],q[:,1,:2],q[:,2,:2]; M=(b-a)[:,0]*(d-a)[:,1]-(b-a)[:,1]*(d-a)[:,0]; p=np.array(c)-a; u=(p[:,0]*(d-a)[:,1]-p[:,1]*(d-a)[:,0])/M; v=((b-a)[:,0]*p[:,1]-(b-a)[:,1]*p[:,0])/M; ok=(u>-1e-3)&(v>-1e-3)&(u+v<1.001); w=q[:,0,2]+u*(q[:,1,2]-q[:,0,2])+v*(q[:,2,2]-q[:,0,2]); w=w[ok&(w<.2)]
        return float(w.min()) if len(w) else 0.
SKO={r:Skora(r) for r in('fr','le','pr')}
ID=lambda V:W3(np.asarray(V,float))
PRETY=[]
def pret(p,k,l,op,tr=ID,r=.017):
    if r==.017 and LOS()<.35: return
    k=np.asarray(k,float); k/=np.linalg.norm(k); O=[np.asarray(p,float)]
    for i in range(2): u=k+np.array([(LOS()-.5)*.5,-op*(i+.4)*.6,(LOS()-.5)*.5]); u/=np.linalg.norm(u); O.append(O[-1]+u*l/2)
    O=tr(np.array(O)) 
    if O[:,1].min()<-1.5: return
    for a,b in zip(O,O[1:]):
        d=b-a; d/=np.linalg.norm(d); s=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); s/=np.linalg.norm(s); t=np.cross(d,s); C=[s*math.cos(i*2.094)*r+t*math.sin(i*2.094)*r for i in range(3)]
        for i in range(3): e,f=C[i],C[(i+1)%3]; dodaj('pret',[a+e,a+f,b+f,a+e,b+f,b+e],[(e+f)/r]*6,[[0,0]]*6,(.36,.19,.12),'p')
def brzegi(pol,ub,krok):   # punkty co krok na przełomie: miejsce i kierunek na zewnątrz
    u=ub.buffer(.02); O=[]
    for g in zl(pol):
        for R in [g.exterior]+list(g.interiors):
            L=R.length; s=LOS()*krok
            while s<L:
                a=np.array(R.interpolate(s).coords[0]); b=np.array(R.interpolate(min(s+.02,L)).coords[0]); d=b-a; n=np.array([d[1],-d[0]])/(np.hypot(*d)+1e-9); n=-n if g.contains(Point(a+n*.03)) else n
                if u.contains(Point(a+n*.03)): O.append((a,n))
                s+=krok*(.7+LOS()*.6)
    return O
BASEN=Polygon([(13,5),(13,24),(40,24),(40,12.2),(22,12.2),(22,5)]).buffer(.3,join_style=2)
NIZEJ=lambda V:ID(np.asarray(V,float)-[0,.025,0])      # strop tuż pod płytkami tarasu, żeby się nie przebijały
US=None
exec(open('dziury_p.py').read().replace('if p==1: return US','if p==1: return box(.15,22.9,5,28.5)'))
# --- co zostało ---
for q in PL:
    if q['zos'].is_empty: continue
    r=q['r']; ub=q['ubyt']; dch=r=='s' and q['p']==34
    if dch: q['zos']=q['zos'].difference(BASEN)      # niecka basenu jest w modelu dachu
    wid=LICA.get(r) if r in('fr','le','pr') else None
    for g in zl(q['zos'],.02):
        # daleko za wyrwą wnętrza nie widać: nie rysujemy
        if q['s'] in 'GR' and len(g.exterior.coords)<400:
            c=[pole(*pkt(q['mapa'],u,v,q['t']/2),'x') for u,v in list(g.exterior.coords)[::3]+[g.centroid.coords[0]]]
            if max(c)<-6.5: continue
        if r in SKO: plytka(q,g,ub,ID,'z',skora=SKO[r])
        elif r=='wyk' or r=='szyb': plytka(q,g,ub,ID,'z',skora=lambda c:0.)
        else: plytka(q,g,ub,NIZEJ if dch else ID,'z')
    if r in('s','fr','le','pr','wyk','szyb') and not ub.is_empty:
        for a,n in brzegi(q['zos'],ub,.55 if r=='s' else .8):
            p=np.array(pkt(q['mapa'],*a,q['t']*(.3+.45*LOS()))); k=np.array(pkt(q['mapa'],*(a+n),q['t']*.5))-np.array(pkt(q['mapa'],*a,q['t']*.5)); pret(p,k,.25+rng.exponential(.38),.1+LOS()*1.1)
print('zostało',sum(len(b[0]) for v in B.values() for b in v)//3,round(time.time()-t0))
# --- za brakującym pasem: surowa ściana ---
for r,m in(('fr',('fr',)),('le',('le',))):
    for g in zl(PAS[r].buffer(.05)): V,T=troj(g); A=np.array([pkt(m,u,v,-.012) for u,v in V]); sciana(A,T,[0,0,-1] if r=='fr' else [-1,0,0],'s-beton',V/2.4,(.62,.60,.56),'z',ID)
    x0,y0,x1,y1=PAS[r].bounds; gd=-1.2 if r=='fr' else -.9      # przełom pasa z obu stron brakującego kawałka
    for g in zl(PAS[r]):
        R=gesto(np.array(g.exterior.coords)[:-1],.45)
        for a,b_ in zip(R,np.roll(R,-1,0)):
            if min(a[1],b_[1])<65.95 and max(a[1],b_[1])<66.1 or max(a[1],b_[1])>68.45 and min(a[1],b_[1])>68.3: continue
            s=(.16*LOS()+.03)*(-1 if a[0]<(x0+x1)/2 else 1); V=np.array([pkt(m,*a,gd),pkt(m,*b_,gd),pkt(m,b_[0]+s,b_[1],gd/2),pkt(m,a[0]+s,a[1],gd/2),pkt(m,*b_,0),pkt(m,*a,0)]); sciana(V,np.array([[0,1,2],[0,2,3],[3,2,4],[3,4,5]]),np.array(pkt(m,-s*9,0,0))-np.array(pkt(m,0,0,0)),'przelom',np.array([[a[1],gd],[b_[1],gd],[b_[1],gd/2],[a[1],gd/2],[b_[1],0],[a[1],0]])*.9,(.78,.76,.72),'z',ID)
    for s,zn in((x0+.25,1),(x1-.25,-1)):
        for yy in 66.3+rng.random(rng.integers(2,5))*1.9: pret(pkt(m,s,yy,-.15-.75*LOS()),np.array(pkt(m,1,0,0))-np.array(pkt(m,0,0,0)) if zn>0 else np.array(pkt(m,0,0,0))-np.array(pkt(m,1,0,0)),.15+LOS()**2*2.2,.1+LOS()*1.3,r=.02)
for r,m in(('fr',('fr',)),('le',('le',))):
    x0,y0,x1,y1=PAS[r].bounds
    for yc,zn,x0,x1 in((y1,-1,x0,x1),(y0,1,x0,x1))+(((66.,1,8.,17.2),) if r=='fr' else ()):
        us=np.arange(x0-.02,x1+.021,.07); G=np.array([min(SKO[r]((u,yc-zn*.06)),0.) for u in us])
        for i in range(len(us)-1):
            g=min(G[i],G[i+1]) if abs(G[i]-G[i+1])>.1 else (G[i]+G[i+1])/2
            if g>-.12: continue
            k=(.06+.16*abs(math.sin(us[i]*5.1)))*zn; V=np.array([pkt(m,us[i],yc,G[i] if G[i]<-.12 else g),pkt(m,us[i+1],yc,G[i+1] if G[i+1]<-.12 else g),pkt(m,us[i+1],yc+k,g/2),pkt(m,us[i],yc+k,g/2),pkt(m,us[i+1],yc,.02),pkt(m,us[i],yc,.02)])
            sciana(V,np.array([[0,1,2],[0,2,3],[3,2,4],[3,4,5]]),[0,zn,0],'przelom',np.array([[us[i],g],[us[i+1],g],[us[i+1],g/2],[us[i],g/2],[us[i+1],0],[us[i],0]])*.9,(.78,.76,.72),'z',ID)
            if LOS()<.07: pret(pkt(m,us[i],yc,g*.5),[0,zn,0],.3+LOS()*.7,.0,r=.02)
from siatka import UF,UL
for U_,m,(u0,u1),gb in((UF,('fr',),(7.09,17.91),-1.48),(UL,('le',),(6.3,20.4),-1.23)):      # przełom belki i murka na koronie dachu: pełny beton
    for g in zl(U_.buffer(.25,join_style=2).buffer(-.25,join_style=2).intersection(box(-.01,118,26,125)),.5):
        R=gesto(np.array(g.exterior.coords)[:-1],.4); R=R if g.exterior.is_ccw else R[::-1]
        for a,b_ in zip(R,np.roll(R,-1,0)):
            c_=(a+b_)/2; w_=b_-a; l_=np.hypot(*w_)
            if l_<.01 or c_[1]>123.78 or c_[0]<.8 or c_[1]<118.05: continue
            na=np.array([-w_[1],w_[0]])/l_       # w głąb wyrwy
            bel=u0-.05<c_[0]<u1+.05 and c_[1]>120.02; mur=122.4<c_[1]<123.52
            if not(bel or mur): continue
            g0,g1=(gb if bel else 0),(.25 if mur else 0); gm=(g0+g1)/2; s=na*(.05+.16*LOS())
            V=np.array([pkt(m,*a,g0),pkt(m,*b_,g0),pkt(m,*(b_+s),gm),pkt(m,*(a+s),gm),pkt(m,*b_,g1),pkt(m,*a,g1)]); uu=np.array([[a[1]+a[0],g0],[b_[1]+b_[0],g0],[b_[1]+b_[0],gm],[a[1]+a[0],gm],[b_[1]+b_[0],g1],[a[1]+a[0],g1]])*.9
            sciana(V,np.array([[0,1,2],[0,2,3],[3,2,4],[3,4,5]]),np.array(pkt(m,*(na*9),0))-np.array(pkt(m,0,0,0)),'przelom',uu,(.78,.76,.72),'z',ID)
            if LOS()<.35: pret(pkt(m,*c_,g0+(g1-g0)*(.2+.6*LOS())),np.array(pkt(m,*(na*1),0))-np.array(pkt(m,0,0,0)),.5+LOS()*.9,.3+LOS()*.8,r=.02)
for q in PL:      # ściana za oderwanym wykuszem: surowa od zewnątrz
    if q['s']=='W' and q['r']=='fr':
        for g in zl(q['zos'].intersection(box(7.85,66,17.15,76))): V,T=troj(g); A=np.array([pkt(q['mapa'],u,v,-.006) for u,v in V]); sciana(A,T,[0,0,-1],'s-beton',V/2.4,(.70,.68,.64),'z',ID)
# --- co wisi na zbrojeniu ---
NAW=[]
for i,b in D['WISI']:
    q=PL[i]; w=b['wisi']
    if w['kat']>.55 or q['r']=='s' and q['p'] in(32,33,34): continue      # kawał, który wisiałby pionowo, po 50 latach leży na dole
    c,os_,n,k=w['c'],w['os'],w['n'],w['kat']; C=pkt(q['mapa'],*c,0); t2=q['t']/2; zn=1 if q['r']=='s' else -1
    eu=np.array(pkt(q['mapa'],c[0]+1,c[1],0))-np.array(C) if q['r']!='wyk' else 0; ev=np.array(pkt(q['mapa'],c[0],c[1]+1,0))-np.array(C); ew=np.array(pkt(q['mapa'],c[0],c[1],1))-np.array(C); O=eu*os_[0]+ev*os_[1]; Nn=eu*n[0]+ev*n[1]; C2=np.array(C)+ew*t2
    def tr(A,C2=C2,O=O,Nn=Nn,ew=ew,k=k,zn=zn):
        r=np.asarray(A,float)-C2; a,bb,ww=r@O,r@Nn,r@ew; b2=bb*math.cos(k)-zn*ww*math.sin(k)+.05; w2=zn*bb*math.sin(k)+ww*math.cos(k); return W3(C2+a[:,None]*O+b2[:,None]*Nn+w2[:,None]*ew)
    plytka(q,b['g'],None,tr,'w',caly=True); NAW.append((q['r'],q['p']))
    for s_ in np.arange(-1.1,1.15,.37):   # pręty, na których kawał wisi
        a=c+os_*s_
        if b['g'].buffer(.25).contains(Point(a)): X0=np.array(pkt(q['mapa'],*(a-n*.25),t2)); pret(X0,np.array(pkt(q['mapa'],*(a+n),t2))-np.array(pkt(q['mapa'],*a,t2)),.75+LOS()*.3,.5,r=.022)
    for a,nn in brzegi(b['g'],Polygon(b['g'].buffer(3).exterior,[b['g'].exterior]),.9): pret(pkt(q['mapa'],*a,t2),np.array(pkt(q['mapa'],*(a+nn),t2))-np.array(pkt(q['mapa'],*a,t2)),.2+LOS()*.5,.3,tr)
# --- co spadło ---
def ruch(nr):
    if nr not in SYM: return None
    (x,y,z),(w,a,b,c)=SYM[nr]
    if abs(x)>45 or abs(y)>45 or z<-3: return None
    R=np.array([[1-2*(b*b+c*c),2*(a*b-c*w),2*(a*c+b*w)],[2*(a*b+c*w),1-2*(a*a+c*c),2*(b*c-a*w)],[2*(a*c-b*w),2*(b*c+a*w),1-2*(a*a+b*b)]])
    return lambda L:(lambda G:np.c_[G[:,0]+x,G[:,2]+z,-(G[:,1]+y)])(np.c_[L[:,0],L[:,2],L[:,1]]@R.T)
SCZ=[((12.5,-5.2),(9.6,-33.)),((12.5,-6.),(-53.6,-132.6))]      # ścieżka do wejścia zostaje wolna: kawały leżą po jej bokach
def obok(x,z,pr):   # o ile odsunąć na bok rzecz o promieniu pr
    for (ax,az),(bx,bz) in SCZ:
        d=np.array([bx-ax,bz-az]); l=np.hypot(*d); d/=l; r=np.array([x-ax,z-az]); t=r@d
        if -1<t<l:
            n=np.array([-d[1],d[0]]); o=r@n; br=1.55+pr
            if abs(o)<br: s=(br-abs(o)+LOS()*.5)*(1 if o>=0 else -1); return n*s
    return np.zeros(2)
KAW_=[]
class Kawal:      # zapamiętuje, które kawałki buforów należą do jednej rzeczy
    def __enter__(s): s.p={m:len(L) for m,L in B.items()}
    def __exit__(s,*a): KAW_.append([(m,i) for m,L in B.items() for i in range(s.p.get(m,0),len(L))])
LEZY=[]; zgub=0; mas=0; przes=0
for q in PL:
    for b in q.get('bryly',[]):
        if b['wisi'] or b.get('nr') is None: continue
        f=ruch(b['nr'])
        if f is None: zgub+=1; continue
        c=np.array(pkt(q['mapa'],*b['g'].centroid.coords[0],q['t']/2)); p=f(np.zeros((1,3)))[0]; od=obok(p[0]+12.5,-p[2],min(3.,b['g'].minimum_rotated_rectangle.length*.17)) if p[1]<1.2 and p[2]>4.5 else np.zeros(2); pr_=min(3.,b['g'].minimum_rotated_rectangle.length*.17); od=od+(obok(p[0]+12.5+od[0],-p[2]+od[1],pr_) if od.any() else 0)
        if obok(p[0]+12.5+od[0],-p[2]+od[1],pr_*.95).any(): od=np.array([12.5+(-2.9)*(-5.2+p[2])/27.8+1.7+pr_-(p[0]+12.5),0.])   # między ścieżkami za ciasno: na prawo od obu
        od3=np.array([od[0],0,-od[1]]); przes+=od.any(); tr=lambda A,c=c,f=f,od3=od3:f(np.asarray(A,float)-c)+od3
        kw_=Kawal(); kw_.__enter__(); plytka(q,b['g'],None,tr,'l',caly=True); p=p+od3; LEZY.append((p,b['g'].area*q['t'],q['s'])); mas+=b['g'].area*q['t']
        if b['g'].area>1.2 and q['r']!='w':
            for a,nn in brzegi(b['g'],Polygon(b['g'].buffer(3).exterior,[b['g'].exterior]),1.3): pret(pkt(q['mapa'],*a,q['t']/2),np.array(pkt(q['mapa'],*(a+nn),0))-np.array(pkt(q['mapa'],*a,0)),.2+rng.exponential(.3),.2,tr)
        kw_.__exit__()
print('leży',len(LEZY),'m3',round(mas),'zgubione',zgub,'odsunięte ze ścieżki',przes,round(time.time()-t0))
# --- drobny gruz: przy bryłach na ziemi i na stropach przy krawędzi ---
def gruda(p,s,k,mat='przelom'):
    V=np.array([[i,j,l] for i in(-1,1) for j in(-1,1) for l in(-1,1)],float)*(.6+.55*LOS((8,3)))*np.array([1,.55,.8])*s/2; a=LOS(3)*6.3; cx,sx,cy,sy=math.cos(a[0]*.25),math.sin(a[0]*.25),math.cos(a[1]),math.sin(a[1]); V=V@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])+p
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; T=np.array([t for f in F for t in((f[0],f[1],f[2]),(f[0],f[2],f[3]))]); q=V[T]; N=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; z=((q.mean(1)-p)*N).sum(1)<0; N[z]*=-1
    dodaj(mat,q.reshape(-1,3),np.repeat(N,3,0),(q.reshape(-1,3)[:,[0,2]]+q.reshape(-1,3)[:,[1,1]])*.9,np.array(k)*(.75+.35*LOS()),'d'); KAW_.append([(mat,len(B[mat])-1)])
for p,v,s in LEZY:
    if p[1]<2.2 and p[1]>-1.5:
        for _ in range(rng.poisson(1.7)):
            a=LOS()*6.283; r=.5+rng.exponential(1.1); x,z=p[0]+math.cos(a)*r,p[2]+math.sin(a)*r
            if z<.15 and -12.5<x<12.7 and z>-33.6 or obok(x+12.5,-z,.15).any(): continue
            gruda([x,-.6+LOS()*.12,z],.16+rng.exponential(.17),(.80,.78,.73) if LOS()<.86 else (.62,.36,.30))
for q in PL:
    if q['r']=='s' and not q['ubyt'].is_empty and q['p']<34:
        pas=zl(q['zos'].intersection(q['ubyt'].buffer(3.2)))
        for g in pas:
            x0,y0,x1,y1=g.bounds
            for _ in range(int(g.area*1.15)):
                u,v=x0+LOS()*(x1-x0),y0+LOS()*(y1-y0)
                if g.contains(Point(u,v)) and .5<u<24.7 and v>.45: gruda([u-12.5,q['p']*H+.02,-v],.10+rng.exponential(.11),(.78,.75,.69))
# --- meble ---
KOLY=[tuple(int(h[i:i+2],16)/255 for i in(0,2,4)) for h in re.search(r"KOL='([^']*)'",open(S+'chodh/www/mebel3d.js').read()).group(1).split()]; BARW=set('emalia lakier ceramika plastik blacha tkanina plusz skora papier lisc'.split()); MOD={}; OBR={}
for f in ['W','A2','B2','C1','C2','D2','V2','P1']: d=open(S+f'tek/kon/{f}.bin','rb').read(); MOD.update({k:(v,d) for k,v in json.load(open(S+f'tek/kon/{f}.json')).items()})
def obraz(m):
    if m not in OBR:
        f=S+f'tek/t/{m}.png'; OBR[m]=np.asarray(Image.open(f).convert('RGB').resize((8,8),Image.BOX),float)/255 if os.path.exists(f) else None
    return OBR[m]
GOT={}; GOT2={}
KLASY=[(1,'drewno|orzech|jesion|mahon|^jasny|brzoza|czeczota|klep|parkiet|boazeria|p-tek|jodelka|korek|plecionka'),(6,'skor|skaj|ceratka|guma|linoleum|fliper|automat'),(2,'tkanina|plusz|obicie|firan|zaslon|ubran|ecru|granat|adamaszek|krata|juta|zygzak|kapa|narzut|dywan|aksamit|sukno|obrus|drelich|musz|oliwka|cytryna|wino|zielen|wykladzina|chodnik|pasy|gobelin|ostroluk|teatr|zwoj|siatka'),(3,'emalia|blacha|metal|rdza|listwa|stal|kratka'),(5,'papier|karton|obraz|plakat|rysun|kartk|zdjec|okladk|mapa|pismo|tablica|panorama|filmy|rulon'),(7,'lakier|plastik'),(4,'ceramika|lastryko|plytki|kafel|beton|tynk|lustro')]
def klasa(m): return next((k for k,w in KLASY if re.search(w,m)),0)
def mal(fc,s=1.): return np.repeat(np.c_[fc[:,:3]*s,fc[:,3]],3,0)
def uprosc(V,C,N,T,g):
    _,inv=np.unique(np.round(V/g).astype(int),axis=0,return_inverse=True); inv=inv.ravel(); m=np.bincount(inv); V2=np.stack([np.bincount(inv,V[:,i])/m for i in range(3)],1); t=inv[T]; ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]; fn=N[T[ok]].mean(1); fc=C[T[ok]].mean(1); _,pi=np.unique(np.sort(t,1),axis=0,return_index=True); t=t[pi]; fn=fn[pi]; fc=fc[pi]; q=V2[t]; nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); l=np.linalg.norm(nn,axis=1); ok=l>2e-4; q,nn,fn,fc=q[ok],nn[ok]/l[ok][:,None],fn[ok],fc[ok]; z=(nn*fn).sum(1)<0; nn[z]*=-1; return q,nn,fc
DRC=np.random.default_rng(3).normal(size=(500,3)); DRC/=np.linalg.norm(DRC,axis=1)[:,None]; DRC[:,1]=np.abs(DRC[:,1])
def dziurawy(q,nn):      # jaka część promieni z zewnątrz trafia w tył ścianki
    from embreex import rtcore_scene as r_; from embreex.mesh_construction import TriangleMesh as T_
    SC=r_.EmbreeScene(); T_(SC,q.astype(np.float32)); r=np.linalg.norm(np.ptp(q.reshape(-1,3),axis=0))+.2; a=q.mean(1)[(np.arange(500)*7919)%len(q)]; h=SC.run((a+DRC*r).astype(np.float32),(-DRC).astype(np.float32),output=1); k=h['primID']; ok=k>=0; return float(((nn[k[ok]]*DRC[ok]).sum(1)<-.05).mean()) if ok.any() else 1.
def model2(n,siat):
    k=(n,siat)
    if k not in GOT2: z=GOT.pop(n,None); GOT2[k]=model(n,siat); GOT.pop(n,None); GOT.update({n:z} if z else {})
    return GOT2[k]
def model(n,siat):
    if n in GOT: return GOT[n]
    (sk,bb,tris,G,_),d=MOD[n]; Vs=[];Cs=[];Ts=[];Ns=[];o=0
    for m,ci,vo,nv,io,ni,us in G:
        a=np.frombuffer(d,np.uint8,nv*20,vo).reshape(nv,20); pos=np.ascontiguousarray(a[:,:6]).view(np.int16).astype(float)*sk; nr=np.ascontiguousarray(a[:,8:11]).view(np.int8)/127.; uv=np.ascontiguousarray(a[:,12:16]).view(np.uint16)*us/1.; ix=np.frombuffer(d,np.uint16 if nv<65536 else np.uint32,ni,io).astype(int); ob=obraz(m)
        k=np.full((nv,3),.62) if ob is None else ob[(np.floor(uv[:,1]*8)%8).astype(int),(np.floor(uv[:,0]*8)%8).astype(int)]
        if ci>=0: k=k*np.array(KOLY[ci])/(.6 if m in BARW else 1)
        km_=float(klasa(m))
        if ci>=0 and KOLY[ci][1]>1.12*KOLY[ci][0] and KOLY[ci][1]>1.2*KOLY[ci][2] and re.search('kwiat|donica|palma|skrz_sans|regal_ksiazki',n): km_=0.; c_=pos.mean(0); k=k/(k.mean(0)+1e-6)*np.array([(.52,.44,.26),(.43,.42,.21),(.58,.50,.31)][ci%3])*(.8+.35*np.random.default_rng(ci).random((nv,1)))      # liście: uschnięte, nigdy metal
        Vs.append(pos);Cs.append(np.c_[k,np.full(nv,km_)]);Ns.append(nr);Ts.append(ix.reshape(-1,3)+o); o+=nv
    V=np.concatenate(Vs);C=np.concatenate(Cs);N=np.concatenate(Ns);T=np.concatenate(Ts)
    wm=np.array(bb[3:])-np.array(bb[:3]); g0=max(siat,wm.max()/17); tol=.05 if siat<.12 else .14; wz=None
    for g in(g0,g0*.6,g0*.36,g0*.2,.008):      # upraszczam tylko tak mocno, żeby w bryle nie było dziur
        q,nn,fc=uprosc(V,C,N,T,g); d_=dziurawy(q,nn) if len(q) else 1.
        if d_<.04: break
        if wz is None: u_=uprosc(V,C,N,T,.008); wz=dziurawy(u_[0],u_[1]) if len(u_[0]) else 1.
        if d_<=wz+tol or len(q)>900: break
    GOT[n]=(q,nn,np.c_[np.clip(fc[:,:3],0,1),np.round(fc[:,3])]); return GOT[n]
exec(open('meble_r.py').read())
from embreex import rtcore_scene as rs0_; from embreex.mesh_construction import TriangleMesh as TM0_
SCG=rs0_.EmbreeScene(); TM0_(SCG,np.concatenate([B[m_][i_][0].reshape(-1,3,3) for K_ in KAW_ for m_,i_ in K_ if m_!='pret']).astype(np.float32)); DREWN=[]
il=[0,0,0]; ROSL=[]
for m in D['MEB']:
    if m['nr'] is None and m.get('d',-9)<(-4.2 if m['d']>-8.9 else -99): continue
    bb=MOD[m['n']][0][1]; duz=max(np.array(bb[3:])-np.array(bb[:3]))
    if m['n']=='d_filtr_basen' or m['nr'] is None and m['n'] in('d_pompa','d_wymiennik') and m['x']<4: continue      # zbiorniki_m.py
    wm_=np.sort(np.array(bb[3:])-np.array(bb[:3]))
    if wm_[0]<.14 and wm_[2]<1.7: continue      # obrazki i drobiazgi ze ścian po uproszczeniu dają przypadkowe znaki
    if m['nr'] is None and duz<.55: continue
    if re.search('kwiat|donica|palma|skrz_sans',m['n']) and m['nr'] is None: ROSL.append((m['n'],m['x'],m['y'],m['z']))
    q,nn,fc=model(m['n'],.075) if m.get('y',m.get('c',[0,0])[1] if 'c' in m else 0)<33 else model2(m['n'],.15); co,si=math.cos(math.radians(m['ob'])),math.sin(math.radians(m['ob'])); dre=czy_drewniany(q,fc)
    if dre and m['nr'] is None and LD()<.6: q,nn,fc=zgnile_nogi(q,nn,fc)
    A=q.reshape(-1,3); N=np.repeat(nn,3,0)
    if m['nr'] is None:
        f=lambda L:np.c_[co*L[:,0]+si*L[:,2],L[:,1],-(-si*L[:,0]+co*L[:,2])]; X=f(A)+np.array([m['x']-12.5,m['y']+.01,-m['z']]); N2=f(N); cz=.80; h=np.array([[m['x'],m['y']+.5,m['z']]])
    else:
        f=ruch(m['nr'])
        if f is None: continue
        X=f(A-m['lc']); N2=f(N)-f(np.zeros((1,3))); cz=.62; h=None
    if dre:
        gn=gniot(X,SCG); DREWN.append(gn)
        if gn>.22 or m['nr'] is not None and LD()<.75:      # przygniecione albo spadło z wysokości
            w_=np.array(bb[3:])-np.array(bb[:3]); u_=np.zeros((2,3)); u_[1,int(np.argmax(w_))]=1; u_=f(u_); os_=u_[1]-u_[0]; kd=fc[drewno(fc)].mean(0); cs=(.72+.28*(sadza(*h.T)[0] if h is not None else 1))*cz; X3=X.reshape(-1,3,3); W_=zlam(X3,N2[::3],fc,os_,.30+.55*min(1,gn*1.6)+.15*LD()); cc_=X3.mean((0,1)); y_=X3[...,1].min()
            for Q_,M_,F_ in W_+drzazgi(cc_,1.1*w_.max()**.5,kd,2+int(4*LD()),y_):
                kw_=Kawal(); kw_.__enter__(); dodaj('mebel',Q_.reshape(-1,3),np.repeat(M_,3,0),np.zeros((len(Q_)*3,2)),mal(F_,cs),'m'); kw_.__exit__(); il[1]+=len(Q_)
            il[0]+=1; il[2]+=m['nr'] is not None; continue
    k=mal(fc,cz*(.72+.28*(sadza(*h.T)[0] if h is not None else 1))); kw_=Kawal(); kw_.__enter__(); dodaj('mebel',X,N2,np.zeros((len(X),2)),k,'m'); m['nr'] is not None and kw_.__exit__(); il[0]+=1; il[1]+=len(q); il[2]+=m['nr'] is not None
print('mebli',il,'drewnianych',len(DREWN),'połamanych',ILD[1],'ze zgniłą nogą',ILD[0],'bez przekroju',ILD[2])
# --- szyb: prowadnice, wsporniki, kabina, która runęła na dno ---
def kosc(x0,x1,y0,y1,z0,z1,mat,k,obr=0,sk=0):
    V=np.array([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],float); c=V.mean(0); V-=c; V=V@np.array([[math.cos(obr),math.sin(obr),0],[-math.sin(obr),math.cos(obr),0],[0,0,1]]); V[:,1]+=V[:,2]*sk; V=W3(V+c)
    for f,n in(((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((0,2,6,4),(0,0,1)),((1,5,7,3),(0,0,-1))):
        q=V[list(f)]; t=q[[0,1,2,0,2,3]]; nn=np.cross(t[1]-t[0],t[2]-t[0]); nn/=np.linalg.norm(nn); nn=nn if nn@np.array(n)>0 else -nn; dodaj(mat,t,[nn]*6,[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]],k,'z')
RD=(.40,.27,.20)
for z in(23.50,):
    for a,b in((0,30),(33.5,96)): kosc(-2.35,-2.2,a,b,z-.07,z+.07,'pret',RD)
for p in range(1,27): kosc(-2.33,-2.22,p*H-.12,p*H-.02,23.22,23.5,'pret',RD)
exec(open('ksztalt.py').read())
exec(open('dach_r.py').read())
exec(open('zbiorniki_m.py').read())
exec(open('okna_m.py').read())
exec(open('wejscie_r.py').read())
exec(open('parter_r.py').read())
exec(open('szyb_r.py').read())
exec(open('donice_r.py').read())
exec(open('osiadanie.py').read())
OUT={}
for m,L in B.items(): OUT[m]=dict(v=np.concatenate([b[0] for b in L]),n=np.concatenate([b[1] for b in L]),u=np.concatenate([b[2] for b in L]),k=np.concatenate([b[3] for b in L]),g=np.concatenate([np.full(len(b[0]),'zwldpmno'.index(b[4]),np.uint8) for b in L]))
from nakl import czysc
ELE=[]
for f_ in('elewacja','dach'):
    j_,b_=glb(f'wyn/hotel-{f_}.bin')
    for m_ in j_['meshes']:
        for p_ in m_['primitives']: ELE.append(acc(j_,b_,p_['attributes']['POSITION']).astype(float)[acc(j_,b_,p_['indices'])[:,0].astype(int).reshape(-1,3)])
from nakl import rozsun
exec(open('dowiaz.py').read()); dowiaz(OUT,np.concatenate(ELE)); rozsun(OUT,np.concatenate(ELE)); czysc(OUT,np.concatenate(ELE)); dowiaz(OUT,np.concatenate(ELE),4)
print({m:len(v['v'])//3 for m,v in OUT.items()}); g=np.concatenate([v['g'] for v in OUT.values()]); print('razem',len(g)//3,dict(zip('zwldpmno',np.bincount(g,minlength=8)//3)),'wiszą',NAW,round(time.time()-t0)); pickle.dump(OUT,open('bufory.pkl','wb')); json.dump(HOL_T,open('hol_t.json','w'))
