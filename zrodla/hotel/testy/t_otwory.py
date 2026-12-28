# TESTY DRZWI, OKIEN I OTWORÓW -> d/o.json {pokój:[[B|U,test,opis,miejsce]]}: układ na planie i gotowe ściany z pokoj3d.js (d/sciany.json)
from wsp import *; from mathutils import Vector; from mathutils.bvhtree import BVHTree; from collections import Counter; import time; t0=time.time()
P=[r for g in json.load(open(S+'pok/pokoje.json')) for r in g[1]]; SC=json.load(open(S+'test/d/sciany.json')); W={}
N={'n':(0,1),'s':(0,-1),'w':(1,0),'e':(-1,0)}; OP=.075; NZ={'k':'przejście do wykusza','d':'drzwi','p':'przejście','o':'okno','b':'okno balkonowe'}; BR={}
import glob
for f in glob.glob(S+'test/d/b-*.pkl'): BR.update(pickle.load(open(f,'rb')))
def obr(a): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def nakl(A,B):   # wspólne pole dwóch trójkątów 2D (przycinanie)
    P=[tuple(p) for p in A]; ar=lambda t:(t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[2][0]-t[0][0])*(t[1][1]-t[0][1])
    B=B if ar(B)>0 else B[::-1]
    for i in range(3):
        a,b=B[i],B[(i+1)%3]; f=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]); Q=[]
        for k in range(len(P)):
            p,q=P[k],P[(k+1)%len(P)]; u,v=f(p),f(q)
            if u>=0: Q.append(p)
            if u*v<0: t=u/(u-v); Q.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
        P=Q
        if len(P)<3: return 0.
    return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
for r in P:
    if r['o'].get('bezs'): continue   # taras: ściany są modelami, nie płaszczyznami pokoju
    U=[]; D=lambda b,t,o,m=None:U.append([b,t,o,m]); H=r['o']['h']; o=r['o']
    wn=lambda x,z:any(a<=x<=b and c<=z<=d for a,b,c,d in r['F']); GE=iter(SC[r['id']]); SK=[]
    for s in r['S']:
        g=None if s.get('ot') else next(GE); nx,nz=N[s['s']]; ns=s['s'] in 'ns'; pt=lambda e,d:(e,s['c']+nz*d) if ns else (s['c']+nx*d,e)
        # ---- UKŁAD
        HH=sorted(s['h'])
        for i,h in enumerate(HH):
            if h[4]=='k': continue   # otwarte przejście do wykusza
            a,b,y0,y1,t=h[:5]; w=b-a; z=NZ[t]; e=(a+b)/2; m=[round(v,2) for v in (pt(e,0)[0],(y0+y1)/2,pt(e,0)[1])]; gdz=f"{z} {w:.2f}×{y1-y0:.2f} m ({s['s']})"
            if t=='d':
                kab=w<.7
                if not kab and w<.93: D('B','wymiar otworu',gdz+': za wąskie, postać z rękami luźno ma 0,78 m',m)
                if 1.03<w<1.25: D('B','wymiar otworu',gdz+': za szerokie na jedno skrzydło (ma być 0,95 m w świetle)',m)
                if y1<2.08 and not kab: D('B','wymiar otworu',gdz+': za niskie',m)
                if y0>.02: D('B','wymiar otworu',gdz+': próg nad podłogą',m)
            if t in 'ob':
                if t=='b' and y0>.02: D('U','wymiar otworu',gdz+f': dół szyby na {y0:.2f} m, to okno do podłogi, a nie wyjście',m)
                if y1>H+.001: D('B','otwór przecina sufit',gdz+f': góra {y1:.2f} m, sufit {H:.2f} m',m)
            if H-y1<OP+.02 and t in 'dp': D('B','otwór przecina sufit',gdz+f': nad otworem {100*(H-y1):.0f} cm, opaska się nie mieści',m)
            kr=min(a-s['a'],s['b']-b); mi=.0 if t in 'ob' else OP
            if kr<mi+.02: D('B' if t in 'dp' else 'U','za blisko narożnika',gdz+f': {100*kr:.0f} cm do narożnika'+(', opaska wchodzi w ścianę obok' if kr<mi else ', nie widać kawałka muru'),m)
            if i and a-HH[i-1][1]<2*OP+.02 and min(y1,HH[i-1][3])>max(y0,HH[i-1][2]): D('B','otwory za blisko siebie',gdz+f': {100*(a-HH[i-1][1]):.0f} cm od sąsiedniego otworu',m)
            if t in 'dp' and y0<.1 and not all(wn(*pt(x,d)) for x in (a+.1,e,b-.1) for d in (.1,.5)): D('B','za drzwiami nie ma podłogi',gdz+': tuż przed nimi kończy się podłoga pokoju',m)
            if t in 'dp' and not any(abs(h2[0]-a)<.12 for h2 in []) : SK.append((s,h,pt,m,gdz))
            if t in 'ob' and o.get('l') and y0<o.get('lh',0)-.04<y1 and y0>.3: D('U','lamperia ucięta oknem',gdz+f": lamperia do {o['lh']:.2f} m, parapet na {y0:.2f} m",m)
            # rzeczy na ścianie nachodzące na opaskę albo szybę
            for q in r['m']:
                if q[0] not in BR or re.search('zaslon|kotara|firan',q[0]): continue
                V=BR[q[0]][0][:,:3]@obr(q[4]).T+np.array(q[1:4]); d=(V[:,2]-s['c'])*nz if ns else (V[:,0]-s['c'])*nx; V=V[(d<.05)&(d>-.25)]
                if len(V)<4: continue
                u=V[:,0] if ns else V[:,2]; x=min(u.max(),b+OP)-max(u.min(),a-OP); y=min(V[:,1].max(),y1+OP)-max(V[:,1].min(),y0-(OP if y0>.1 else 0))
                if q[0].startswith('p_okno_') and t in 'ob': continue   # firanka i zasłona wiszą przed swoim oknem
                if x>.01 and y>.02: D('B','mebel nachodzi na otwór',f'{q[0]} zachodzi na {gdz} o {100*x:.0f} cm',m)
        # ---- GOTOWA ŚCIANA
        if not g or not s['h']: continue
        T_=[];TX=[]
        for n,p,uv in g['m']: p=np.array(p).reshape(-1,3,3); T_.append(p); TX+=[n]*len(p)
        T_=np.concatenate(T_); nn=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); L=np.linalg.norm(nn,axis=1); ok=L>1e-7; T_=T_[ok]; TX=np.array(TX)[ok]; nn=nn[ok]/L[ok][:,None]
        nadp=lambda e:f"{NZ[e[4]]} {e[1]-e[0]:.2f} m ({s['s']})"
        def ktory(p):
            e=p[0] if ns else p[2]; return min(HH,key=lambda h:max(h[0]-e,e-h[1],0))
        ax=np.abs(nn).argmax(1); KUB=defaultdict(list); of=np.einsum('ij,ij->i',nn,T_[:,0])
        for i in range(len(T_)): KUB[ax[i],round(float(nn[i,ax[i]])),round(float(of[i])/.002)].append(i)
        zl=defaultdict(float); mj={}
        for (a_,zn,q),I in KUB.items():
            J=I+KUB.get((a_,zn,q+1),[]); ij=[k for k in range(3) if k!=a_]; lo=T_[J][:,:,ij].min(1); hi=T_[J][:,:,ij].max(1)
            for k,i in enumerate(I):
                if a_==1 and zn<0 and abs(of[i])<.003: continue   # spody listew na podłodze, nie do zobaczenia
                for l in np.nonzero((lo[k+1:]<hi[k]-1e-4).all(1)&(hi[k+1:]>lo[k]+1e-4).all(1))[0]+k+1:
                    v=J[l]
                    if abs(of[i]-of[v])>.0018: continue
                    p=nakl(T_[i][:,ij],T_[v][:,ij])
                    if p>1e-5: c=T_[i].mean(0); kk=(tuple(sorted((TX[i],TX[v]))),tuple(ktory(c)[:5])); zl[kk]+=p; mj[kk]=c
        for (tt,h),p in zl.items():
            if p>5e-4: D('B','nakładające się powierzchnie',f'{nadp(h)}: {tt[0]} i {tt[1]} leżą w jednej płaszczyźnie na {p*1e4:.0f} cm²',[round(float(v),2) for v in mj[tt,h]])
        BV=BVHTree.FromPolygons([tuple(map(float,v)) for v in T_.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(T_))]); kie=Vector((-nx,0,-nz))
        def gl(e,y,od=.5): x,z=pt(e,od); q=BV.ray_cast(Vector((x,y,z)),kie,3); return None if q[0] is None else od-q[3]   # odległość lica od ściany; None = pustka
        for h in HH:
            if h[4]=='k': continue
            a,b,y0,y1,t=h[:5]; e=(a+b)/2; m=[round(v,2) for v in (pt(e,0)[0],(y0+y1)/2,pt(e,0)[1])]; nd=nadp(h)
            ym=min(y1,H-.05)
            kraj=lambda y,zn:next((x for x in np.arange(.002,.2,.004) if (lambda g_:g_ is not None and g_>.006)(gl((b if zn>0 else a)+zn*x,y))),None)
            # opaska dookoła
            br=[k for k,q in (('z lewej',gl(a-.03,(y0+ym)/2)),('z prawej',gl(b+.03,(y0+ym)/2)),('u góry',gl(e+.013,min(H-.01,ym+.03)))) if (q is None or q<.006)]
            if br and t in 'dp': D('B','brak opaski',f"{nd}: bez obramowania {', '.join(br)}, tynk kończy się gołą krawędzią",m)
            # listwy dochodzą do opaski
            for nl,y in ([('listwa lamperii',o['lh'])] if o.get('l') and o.get('lt') and not(o.get('a') and o['a'].get(s['s'])) else [])+([('listwa przypodłogowa',(o.get('cw') or .1)/2)] if o.get('c') else []):
                if not(y0-.02<y<ym+.02) and not(y0-.12<y<=y0): continue
                for zn,st in ((-1,a-s['a']),(1,s['b']-b)):
                    if st<.12: continue
                    P_=[gl((b if zn>0 else a)+zn*x,y) for x in np.arange(.004,.14,.004)]; zas=[q is not None and q>.006 for q in P_]
                    if any(zas) and not all(zas[:zas.index(True)+1]) or not all(zas[zas.index(True):] if any(zas) else [0]):
                        prz=4*sum(not q for q in zas)/10
                        if any(zas): D('B','przerwa w listwie',f'{nd}: {nl} kończy się {prz:.1f} cm przed '+('opaską' if t in 'dp' else 'oknem'),m)
            if y0>.3 and t in 'dp' and (lambda q:q is not None and q>.006)(gl(a-OP/2,y0/2)): D('B','opaska do podłogi pod okienkiem',f'{nd}: boki opaski schodzą do podłogi, choć otwór zaczyna się na {y0:.2f} m',m)
            if t in 'dp' and y0>.3 and (lambda q:q is None or q<.01)(gl(e,y0-.02)): D('B','brak blatu w okienku',f'{nd}: okienko nie ma półki ani dolnej ramy',m)
            if t in 'dp' and y0<.1:
                x_,z_=pt(e+.013,-.03); q=BV.ray_cast(Vector((x_,.3,z_)),Vector((0,-1,0)),.6)
                if q[0] is None: D('B','brak progu',f'{nd}: pod skrzydłem jest jasna szpara, podłoga kończy się przy ścianie',m)
            if t=='d':
                pel=[(x,y) for x in np.arange(a+.04,b-.03,.02) for y in np.arange(.85,1.25,.02)]; G_=np.array([gl(x,y) if gl(x,y) is not None else -9 for x,y in pel]); lic=np.median(G_)
                wyst=[p for p,q in zip(pel,G_) if q>lic+.02]
                if len(wyst)<2: D('B','brak prawdziwej klamki',f'{nd}: klamka jest tylko namalowana na teksturze',m)
                else:
                    y=np.mean([p[1] for p in wyst]); x=np.mean([p[0] for p in wyst])
                    if not .98<=y<=1.12: D('B','klamka na złej wysokości',f'{nd}: {y:.2f} m, dłoń postaci sięga 1,05 m',m)
                x_,z_=pt(e+.21,lic+.001 if lic>-1 else 0); X=[np.array(q) for q in T_ if abs(np.cross(q[1]-q[0],q[2]-q[0])@np.array([nx,0,nz]))>.05 and abs(((q.mean(0)-np.array([pt(e,0)[0],0,pt(e,0)[1]]))@np.array([nx,0,nz]))-lic)<.08 and a<(q.mean(0)[0] if ns else q.mean(0)[2])<b]
                if len({round(float((q.mean(0)-np.array([pt(e,0)[0],0,pt(e,0)[1]]))@np.array([nx,0,nz])),3) for q in X})<2: D('B','drzwi bez grubości',f'{nd}: skrzydło to płaski obrazek, bez boków, zawiasów i szczeliny',m)
            if t=='p':
                q=gl(e+.013,(y0+ym)/2)
                if q is None: D('U','za otworem pustka',f'{nd}: przez przejście widać tło podglądu zamiast sąsiedniego pomieszczenia',m)
            if t in 'ob' and (gl(e+.17,(y0+ym)/2+.07) is None): D('B','za otworem pustka',f'{nd}: brak szyby',m)
    # skrzydła dwojga drzwi nie mogą się zderzać ani otwierać na siebie w przejściu
    def skrz(s,h,pt):
        a,b=h[:2]; w=(b-a)/(2 if b-a>1.25 else 1); X=[pt(a,0),pt(b,0),pt(a,w),pt(b,w)]; return min(q[0] for q in X),max(q[0] for q in X),min(q[1] for q in X),max(q[1] for q in X)
    K=[(skrz(s,h,pt),m,gd) for s,h,pt,m,gd in SK if h[4]=='d']
    for i,(A,m,gd) in enumerate(K):
        for B,m2,g2 in K[i+1:]:
            x=min(A[1],B[1])-max(A[0],B[0]); z=min(A[3],B[3])-max(A[2],B[2])
            if x>.12 and z>.12: D('U','skrzydła drzwi zderzają się',f'{gd} i {g2}: otwarte do środka zachodzą na siebie {100*min(x,z):.0f} cm, ustalić kierunki otwierania',m)
    W[r['id']]=U
json.dump(W,open(S+'test/d/o.json','w'),ensure_ascii=False); c=Counter((u[0],u[1]) for U in W.values() for u in U); print(len(W),'pokoi, czas',round(time.time()-t0,1)); print(*[f'{k[0]} {k[1]}: {v}' for k,v in c.most_common()],sep='\n')
