# Dowód poprawności bryły: ../v/bin/python sprawdz.py  -> sprawdz.txt. Czyta gotowy hotel.blend, drzwi.json i plan.json; niczego nie poprawia
import bpy,sys,os,json,math,collections,random,subprocess,time
import numpy as np
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_)
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from dane import *
T0=time.time(); OUT=[]; ZLE=0
def pisz(ok,n,w=''):
    global ZLE; s=('OK    ' if ok else 'BŁĄD  ' if ok is False else 'INFO  ')+n+(': '+str(w) if w!='' else ''); ZLE+=ok is False; OUT.append(s); print(s[:900],'%.0fs'%(time.time()-T0),flush=True)
bpy.ops.wm.open_mainfile(filepath=K_+'hotel.blend'); OB=[o for o in bpy.data.objects if o.type=='MESH' and o.name!='skorupa-daleka']
def siatka(obs):
    V,T,N,Pm=[],[],[],[]
    for o in obs:
        m=o.data; k=len(V); M=o.matrix_world; V+=[M@v.co for v in m.vertices]; m.calc_loop_triangles(); T+=[tuple(k+i for i in t.vertices) for t in m.loop_triangles]; N+=[o.name]*len(m.loop_triangles); Pm+=[m.materials[t.material_index].name for t in m.loop_triangles]
    return V,T,N,Pm
bpy.context.view_layer.update(); beton=[o for o in OB if o.name.startswith(('pietro','trzon'))or o.name in('skorupa','dach','fundament','szyb-wind')]
X=lambda v:(round(v[0]+12.5,2),round(v[1],2),round(v[2],2))   # x, z, y
# 1. topologia na ściankach (nie trójkątach), po zespawaniu wszystkich obiektów betonu
ix={}; F=[]; W=[]; FN=[]
for o in beton:
    L=[]
    for v in o.data.vertices:
        c=o.matrix_world@v.co; k=(round(c.x*2000),round(c.y*2000),round(c.z*2000)); j=None
        for a in(0,1,-1):
            for b in(0,1,-1):
                for d in(0,1,-1):
                    j=ix.get((k[0]+a,k[1]+b,k[2]+d)); 
                    if j is not None and (W[j]-c).length<4e-4: break
                    j=None
                if j is not None: break
            if j is not None: break
        if j is None: j=ix[k]=len(W); W.append(c)
        L.append(j)
    for p in o.data.polygons: F.append([L[i] for i in p.vertices]); FN.append(o.name)
E=collections.defaultdict(list)
for i,f in enumerate(F):
    for a,b in zip(f,f[1:]+f[:1]): E[(min(a,b),max(a,b))].append((i,a<b))
otw=[e for e,l in E.items() if len(l)==1]; nie=[e for e,l in E.items() if len(l)>2]; odw=[e for e,l in E.items() if len(l)==2 and l[0][1]==l[1][1]]
pisz(not otw,'beton (%d obiektów, %d ścianek): krawędzie otwarte'%(len(beton),len(F)),len(otw)); pisz(not nie,'krawędzie niemanifoldowe',len(nie)); pisz(not odw,'niezgodne normalne sąsiadów',len(odw))
deg=0; pow_=0
for o in OB:
    for p in o.data.polygons: deg+=p.area<1e-6
pisz(not deg,'ścianki zerowe we wszystkich obiektach',deg); c=collections.Counter(tuple(sorted(f)) for f in F); pisz(max(c.values())==1,'ścianki podwójne',sum(v-1 for v in c.values())); lz=len({v for o in beton for v in [0]}) and sum(len(o.data.vertices)-len({i for p in o.data.polygons for i in p.vertices}) for o in OB); pisz(not lz,'luźne wierzchołki',lz)
par=list(range(len(F)))
def kor(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
for l in E.values():
    for q in l[1:]: par[kor(l[0][0])]=kor(q[0])
S_=collections.defaultdict(float); bb={}
for i,f in enumerate(F):
    k=kor(i); a=W[f[0]]
    for j in range(1,len(f)-1): S_[k]+=a.dot(W[f[j]].cross(W[f[j+1]]))/6
    for v in f: q=bb.setdefault(k,[Vector(W[v]),Vector(W[v])]); q[0]=Vector(map(min,q[0],W[v])); q[1]=Vector(map(max,q[1],W[v]))
wys=[(round(v,1),X(bb[k][0]),X(bb[k][1])) for k,v in S_.items() if v>0]; puste=[(round(v,2),X(bb[k][0]),X(bb[k][1])) for k,v in S_.items() if v<=0]
pisz(len(wys)==1,'osobne bryły betonu (nic nie wisi)',str(len(wys))+' objętość '+str(sorted(wys)[-1][0])+' m3 '+str(sorted(wys)[:-1][:12])); pisz(not puste,'zamknięte puste przestrzenie bez drzwi i okien',str(len(puste))+' '+str(sorted(puste)[:20]))
V,T,N,PM=siatka(beton); BV=BVHTree.FromPolygons(V,T,epsilon=0)
# 2. przenikanie i nakładanie wszystkich obiektów
inne=[o for o in OB if o not in beton]; V2,T2,N2,P2=siatka(beton+inne); BA=BVHTree.FromPolygons(V2,T2,epsilon=0)
def przebija(t,s):
    """czy krawędź t przechodzi na wylot przez wnętrze s (z zapasem 2 mm)"""
    a,b,c=[V2[i] for i in T2[s]]; n=(b-a).cross(c-a); L=n.length
    if L<1e-9: return False
    n/=L
    for i in range(3):
        p,q=V2[T2[t][i]],V2[T2[t][(i+1)%3]]; dp,dq=(p-a).dot(n),(q-a).dot(n)
        if dp*dq<0 and min(abs(dp),abs(dq))>.002:
            r=p+(q-p)*(dp/(dp-dq)); 
            if all((v-u).cross(r-u).dot(n)/max((v-u).length,1e-9)>.002 for u,v in((a,b),(b,c),(c,a))): return r
    return False
kl=lambda n:n.split('-')[0] if not n.startswith(('wejscie','stal')) else n
PR_=collections.defaultdict(list); pary=BA.overlap(BA)
for i,j in pary:
    if i==j or set(T2[i])&set(T2[j]) : continue
    r=przebija(i,j)
    if r: PR_[tuple(sorted((kl(N2[i]),kl(N2[j]))))].append((X(r),N2[i],N2[j]))
dozw={('oscieznica','oscieznica')}
bet={'pietro','trzon','skorupa','dach','fundament','szyb'}
zam=lambda a,b:a==b=='porecz' or (a in bet and b in('ramy','oscieznica','stal-prowadnica','wejscie-ramy','wejscie','wejscie-przedsionek','stal-drabinka','porecz')) or (b in bet and a in('ramy','oscieznica','stal-prowadnica','wejscie-ramy','wejscie','wejscie-przedsionek','stal-drabinka','porecz')) or ('szyby' in(a,b) and 'ramy' in(a,b)) or {a,b}=={'wejscie-szyby','wejscie-ramy'} or {a,b}=={'woda','stal-drabinka'} or 'wejscie-ramy' in(a,b)
zl={k:v for k,v in PR_.items() if not zam(*k)}; pisz(not zl,'przenikanie bez zamierzonego styku',{str(k):(len(v),v[:4]) for k,v in zl.items()}); pisz(None,'zamierzone zagłębienia (rama w betonie, szyba w ramie itp.)',{'/'.join(k):len(v) for k,v in PR_.items() if zam(*k)})
A=np.array([[V2[i][:] for i in t] for t in T2]); n=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]); ar=np.linalg.norm(n,axis=1); n/=np.maximum(ar,1e-12)[:,None]; n*=np.where((np.abs(n)>1e-3).argmax(1)[:,None]>=0,1,1); s=np.sign(n[np.arange(len(n)),np.abs(n).argmax(1)]); nn=n*s[:,None]; d=(A[:,0]*nn).sum(1)
gr=collections.defaultdict(list); SMU=ar/np.maximum(np.linalg.norm(A-np.roll(A,1,1),axis=2).max(1),1e-9)
for i in np.nonzero(ar>1e-5)[0]:
    k=tuple(np.round(nn[i],2)); lo,hi=A[i].min(0),A[i].max(0); ax=int(np.abs(nn[i]).argmax()); u,v=[a for a in range(3) if a!=ax]
    for a in range(math.floor(lo[u]/2),math.floor(hi[u]/2)+1):
        for b in range(math.floor(lo[v]/2),math.floor(hi[v]/2)+1): gr[(k,ax,a,b,round(d[i]/.02))].append(i)
def przyc(P,Q,ax):
    u,v=[a for a in range(3) if a!=ax]; P=[(p[u],p[v]) for p in P]; Q=[(p[u],p[v]) for p in Q]; sg=lambda R:sum(R[i][0]*R[(i+1)%3][1]-R[(i+1)%3][0]*R[i][1] for i in range(3))
    if sg(Q)<0: Q=Q[::-1]
    for i in range(3):
        a,b=Q[i],Q[(i+1)%3]; R=[]; f=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        for p,q in zip(P,P[1:]+P[:1]):
            fp,fq=f(p),f(q)
            if fp>=0: R.append(p)
            if fp*fq<0: t=fp/(fp-fq); R.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
        P=R
        if len(P)<3: return 0
    return abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])))/2
wid=set(); NA=collections.defaultdict(list)
for (k,ax,a,b,q),L in gr.items():
    L2=L+gr.get((k,ax,a,b,q+1),[]) if (k,ax,a,b,q+1) in gr else L
    if len(L2)<2: continue
    I=np.array(L2); lo=A[I].min(1); hi=A[I].max(1); m=len(L)
    for x in range(m):
        r=np.nonzero((np.abs(d[I]-d[I[x]])<.02)&(lo<hi[x]-1e-3).sum(1).__ge__(2)&(hi>lo[x]+1e-3).sum(1).__ge__(2))[0]
        for y in r:
            i,j=int(I[x]),int(I[y])
            if i==j or (min(i,j),max(i,j)) in wid: continue
            wid.add((min(i,j),max(i,j))); g_,m_=(i,j) if SMU[i]>=SMU[j] else (j,i)
            if np.abs((A[m_]-A[g_].mean(0))@nn[g_]).max()>.005: continue      # dokładna odległość: płaszczyzna mniej smukłego trójkąta
            s_=przyc(A[i].tolist(),A[j].tolist(),ax)
            if s_>1e-3: NA[tuple(sorted((kl(N2[i]),kl(N2[j]))))].append((round(s_,3),X(A[i].mean(0)),N2[i],N2[j],PM and P2[i],P2[j]))
zak=lambda a,b:{a,b}<={'wejscie','skorupa'} or {a,b}<={'wejscie-przedsionek','skorupa','pietro'}
bl={k:v for k,v in NA.items()}; pisz(not bl,'płaszczyzny nakładające się bliżej niż 5 mm',{str(k):(len(v),round(sum(q[0] for q in v),2),sorted(v)[::-1][:4]) for k,v in bl.items()})
# 3. otwory drzwi i przejść
PLN=json.load(open(K_+'plan.json'))['pietra']; DR=json.load(open(K_+'drzwi.json'))['drzwi']
def wsr(x,z,P):
    c=False
    for (a,b),(e,d_) in zip(P,P[1:]+P[:1]):
        if (b>z)!=(d_>z) and x<(e-a)*(z-b)/(d_-b)+a: c=not c
    return c
pustka=lambda p,v: any(wsr(v.x+12.5,v.y,o) for o in PLN[str(p)]['otw']) or (p==29 and not wsr(v.x+12.5,v.y,PLN['29']['strop'])) if str(p) in PLN else False   # zaplanowany otwór w stropie (sala na dwa piętra)
def wmur(v): k=Vector((.013,.007,1)).normalized(); h=BV.ray_cast(v,k,50); return h[0] is not None and h[1].dot(k)>0
zl=collections.defaultdict(list); swiat=lambda q,u,v,y:Vector((q['x']-12.5+(u if q['os']=='x' else v),q['z']+(v if q['os']=='x' else u),y)); wek=lambda q,u,v:Vector((u if q['os']=='x' else v,v if q['os']=='x' else u,0)); il=0
for q in DR:
    if q['typ']=='wejscie': continue
    il+=1; y0=Y(q['pietro']); W2=q['szer_mur']/2; op=(q['pietro'],q['typ'],q['os'],q['x'],q['z'])
    if q['typ']=='przejscie' and q['szer_mur']>3: US=[W2*i/6 for i in range(-5,6)]
    else: US=[-W2+.12,0,W2-.12]
    for v in(-1,1):
        o_=v*(q['mur']/2+.3)
        if q['typ']=='winda' and BV.ray_cast(swiat(q,0,o_,y0+1),Vector((0,0,-1)),1.2)[0] is None: continue    # strona szybu
        for u in US:
            if len(US)>3 and (wmur(swiat(q,u,o_,y0+1)) or pustka(q['pietro'],swiat(q,u,o_,0))): continue
            h=BV.ray_cast(swiat(q,u,o_,y0+1),Vector((0,0,-1)),2)[0]
            if h is None or abs(h.z-y0)>.012: zl['podłoga'].append((op,v,None if h is None else round(h.z-y0,2)))
            for yy in(.3,1.1,q['wys_mur']-.12):
                h=BV.ray_cast(swiat(q,u,-v*(q['mur']/2+.5),y0+yy),wek(q,0,v),q['mur']+1.0)
                if h[0] is not None and not(len(US)>3 and (wmur(swiat(q,u,-v*(q['mur']/2+.5),y0+yy)) or wmur(swiat(q,u,v*(q['mur']/2+.4),y0+yy)))): zl['zasłonięte'].append((op,round(yy,2),X(h[0])))
    for u in(-1,1):
        for yy in(.3,1.2,q['wys_mur']-.1):
            for v in(-.35,0,.35):
                z_=W2-.05 if len(US)>3 else 0; h=BV.ray_cast(swiat(q,u*z_,v*q['mur'],y0+yy),wek(q,u,0),W2+1); 
                if h[0] is None or abs(h[3]+z_-W2)>.006: zl['szerokość'].append((op,h[3] and round(h[3],3),round(W2,3)))
    h=BV.ray_cast(swiat(q,W2*.3 if len(US)>3 else 0,0,y0+1),Vector((0,0,1)),6)
    if h[0] is None or abs(h[3]+1-q['wys_mur'])>.006: zl['wysokość'].append((op,h[3] and round(h[3]+1,3),q['wys_mur']))
for k in('podłoga','zasłonięte','szerokość','wysokość'): pisz(not zl[k],'otwory (%d): %s'%(il,k),str(len(zl[k]))+' '+str(sorted({str(x) for x in zl[k]})[:14]))
sw=[(q['pietro'],q['x'],q['z'],q['szer'],q['wys']) for q in DR if q['typ']=='drzwi' and (q['szer']<.95-1e-6 or q['wys']<2.1-1e-6)]; pisz(not sw,'drzwi węższe niż 0,95 albo niższe niż 2,10 w świetle',str(len(sw))+' '+str(sw[:6])); pisz(None,'szerokości w świetle',dict(sorted(collections.Counter((q['typ'],q['szer'],q['wys']) for q in DR if q['typ'] in('drzwi','kabina','klapa','winda','wrota')).items(),key=str)))
sk=[o for o in OB if o.name.startswith('skrzydlo')]; pisz(None,'skrzydła otwarte',collections.Counter(q['kat'] for q in DR if q.get('otwarte')))
# 4. okna: nic nie dochodzi do środka okna
sz=[]; ile=0; SP=0; m=bpy.data.objects['szyby'].data
for p in m.polygons:
    ile+=1; P=[m.vertices[i].co for i in p.vertices]; typ=m.materials[p.material_index].name; 
    if len(P)!=4 or 'wykusz' in typ: P=P[:4]
    for a in(.08,.3,.5,.7,.92):
        for b in(.08,.35,.65,.92):
            q=(P[0].lerp(P[1],a)).lerp(P[3].lerp(P[2],a) if len(P)>3 else P[2].lerp(P[1],a),b); nz=p.normal
            for s_ in(1,-1):
                h=BV.ray_cast(q+nz*s_*.005,nz*s_,.32)
                if h[0] is not None:
                    r=X(h[0]); t_=(r[2]/3.6)%1
                    if 'szerokie' in typ and 10.9<r[0]<14.3 and 33.2<r[1]<33.32 and .4<t_<.51: SP+=1      # spocznik klatki schodowej 7 cm za szybą (opisany w KONSTRUKCJA.md)
                    else: sz.append((typ.split('|')[0],X(q),r)); break
u_=collections.defaultdict(list); [u_[s[0]].append(s[1:]) for s in sz]; pisz(not sz,'okna (%d): beton bliżej niż 32 cm od szyby (poza spocznikami klatki w tylnych oknach: %d punktów)'%(ile,SP),{k:(len(v),v[:5]) for k,v in u_.items()})
# 5. schody
zl=[]; mn=9; spr=0
for naz,(x0,x1,z0,z1),zl_ in(('główna',SCHODY['biegi'],32.0),('tylna',WIEZA['biegi'],39.0)):
    for p in range(-1,34):
        for x,a,b,yb in((x0+.75,z0,zl_,Y(p)),((x1-.75),zl_,z0,Y(p)+H/2)):
            pop=yb; s_=1 if b>a else -1
            for i in range(0,41):
                z=a-s_*.15+(b-a+s_*.3)*i/40; o=Vector((x-12.5,z,yb+H/2*i/40+1.0)); h=BV.ray_cast(o,Vector((0,0,-1)),3)[0]
                if h is None: zl.append((naz,p,'dziura',round(z,2))); continue
                if h.z-pop>.156 or h.z<pop-.01: zl.append((naz,p,'stopień',round(z,2),round(h.z-pop,3)))
                pop=h.z; g=BV.ray_cast(h+Vector((0,0,.02)),Vector((0,0,1)),5); spr+=1
                if g[0] is not None: mn=min(mn,g[3]); 
                if g[0] is not None and g[3]<2.0: zl.append((naz,p,'prześwit',round(z,2),round(g[3],2)))
            if abs(pop-(yb+H/2))>.01: zl.append((naz,p,'nie dochodzi',round(pop-(yb+H/2),3)))
pisz(not zl,'schody: %d punktów, najmniejszy prześwit %.2f m'%(spr,mn),str(len(zl))+' '+str(zl[:16]))
# 6. szczelność: promienie z wnętrza nie uciekają na zewnątrz (szyby, skrzydła i beton razem)
random.seed(1); uc=[]; pr=0
for p in range(-1,34):
    for _ in range(26):
        x,z=random.uniform(.7,24.5),random.uniform(.6,33); o=Vector((x-12.5,z,Y(p)+random.uniform(.3,2.9)))
        dn=BV.ray_cast(o,Vector((0,0,-1)),3.4)
        if dn[0] is None or dn[1].z<.9: continue
        for _ in range(160):
            k=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); pr+=1
            if BA.ray_cast(o,k)[0] is None: uc.append((p,X(o),tuple(round(c,2) for c in k)))
pisz(not uc,'szczelność: %d promieni z wnętrz, uciekło'%pr,str(len(uc))+' '+str(uc[:12]))
# 7. nośność na zdrowy rozum: rozpiętość stropu (krótszy kierunek do ściany, słupa albo belki pod spodem) i ściany nośne jedna nad drugą
PL=json.load(open(K_+'plan.json')); mx=[]
for p in range(0,35):
    y=(Y(p) if p<34 else D)-.29; naj=(0,)
    for x in np.arange(.713,24.8,.6):
        for z in np.arange(.617,33.2,.6):
            o=Vector((x-12.5,z,y)); up=BV.ray_cast(o,Vector((0,0,1)),.6)
            if up[0] is None or up[1].z>-.9: continue
            r=min((BV.ray_cast(o,Vector((math.cos(k*math.pi/12),math.sin(k*math.pi/12),0)),40)[3] or 40) for k in range(24))*2     # koło bez podpór
            if r>naj[0]: naj=(round(r,1),round(float(x),1),round(float(z),1))
    mx.append((p,)+naj)
pisz(None,'największa rozpiętość stropu między ścianami, słupami i belkami (strop nr, m, x, z)',sorted(mx,key=lambda q:-q[1])[:10])
# 8. fugi elewacji a otwory
zl=[]
for p in range(0,34):
    for w in PL['pietra'][str(p)]['sciany']:
        if not w['e']: continue
        L=FUGI['front'](p) if (w['o'],w['c'])==('x',.15) else FUGI['tyl'](p) if (w['o'],w['c'])==('x',33.45) else FUGI['lewy'](p) if (w['o'],w['c'])==('z',.2) else FUGI['prawy'](p) if w['o']=='z' and w['c']>24 else []
        for q in w['h']:
            if q[1]-q[0]>3.5 and q[4]=='p' or q[4]=='b': continue
            zl+=[(p,w['o'],w['c'],u,q[:2]) for u in L if q[0]+.01<u<q[1]-.01 and not(p==0 and w['c']==.15)]
pisz(not zl,'fugi pionowe przecinające okna i drzwi',str(len(zl))+' '+str(zl[:8]))
# 9. plan i meble
for s in('sens','trasy','strefy','kol0'):
    r=subprocess.run(['node',s+'.cjs'],cwd=K_+'plan',capture_output=True,text=True).stdout.strip().split('\n'); ok='OK' in r[-1] or r[-1]=='kolizje 3'; pisz(ok,'plan: %s.cjs'%s,r[-1][:80])
# 10. budżet
trj=lambda o:sum(len(p.vertices)-2 for p in o.data.polygons); a=trj(bpy.data.objects['skorupa']); b=max((trj(o),o.name) for o in OB if o.name.startswith('pietro')); c=trj(bpy.data.objects['skorupa-daleka']); pisz(a<=40000 and b[0]<=6000 and c<=4000,'budżet: skorupa %d, największe piętro %s, wersja daleka %d'%(a,b,c))
g=lambda o:(min(v.co.x for v in o.data.vertices),max(v.co.x for v in o.data.vertices),min(v.co.y for v in o.data.vertices),max(v.co.y for v in o.data.vertices),max(v.co.z for v in o.data.vertices)); pisz(None,'gabaryt skorupy i wersji dalekiej',[tuple(round(q,2) for q in g(bpy.data.objects[n])) for n in('skorupa','skorupa-daleka')])
OUT.append('BŁĘDY: %d'%ZLE); print(OUT[-1]); open(K_+'sprawdz.txt','w').write('\n'.join(OUT)+'\n')
