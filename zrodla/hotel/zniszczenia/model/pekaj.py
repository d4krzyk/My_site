# PĘKANIE: płyty hotelu dzielone na kawały, pola zniszczeń, kontrola podparcia -> pek.pkl
# Układ hotelu. Płyta: punkt (u,v) + głębokość w od lica zewnętrznego (strop: od wierzchu) w głąb.
import pickle,math,sys,numpy as np
from shapely.geometry import Polygon,box,Point,LineString,MultiPolygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
import shapely
DD=pickle.load(open('dane.pkl','rb')); P=DD['P']; WYK=DD['WYK']; H=3.6; ST=.26
rng=np.random.default_rng(1974)
def szum(x,y,z,s=0):   # łagodny, nierówny szum w metrach świata (-1..1)
    a=np.sin(x*.83+1.9*np.sin(z*.47+s)+y*.31+s*2.1)*np.sin(z*.71+1.7*np.sin(x*.39+y*.53)+s*1.3); b=np.sin(x*2.1+z*1.7+y*1.9+s)*np.sin(z*2.6-x*1.3+y*1.1+s*3); return .68*a+.32*b
# --- pola zniszczeń (metry; >0 = wyrwane) ---
GX={1:4.4,2:7.3,3:8.0,4:6.6,5:5.9,6:4.1,7:2.5}; GZ={1:5.2,2:9.3,3:8.9,4:7.6,5:7.0,6:4.9,7:3.2}
RX={26:1.6,27:2.8,28:4.0,29:5.2,30:6.6,31:8.0,32:9.4,33:11.2,34:12.6}; RZ_={26:1.9,27:3.3,28:4.8,29:6.3,30:7.8,31:9.4,32:11.2,33:13.2,34:14.8}
def tab(T,y):   # przebieg ciągły po wysokości: wartość pośrodku piętra
    k=sorted(T); q=y/H-.5; return float(np.interp(q,k,[T[i] for i in k],left=-3 if q<k[0]-.7 else T[k[0]],right=-3 if q>k[-1]+.7 else T[k[-1]]))
def rog(dx,dz,X,Z,n):
    if X<=0: return -9.
    return (1-((max(dx,0)/X)**n+(max(dz,0)/Z)**n)**(1/n))*min(X,Z)
def pole(x,y,z,rodz):
    d=-9.
    if y<33 and x>10 and z<20:
        k=1.16 if rodz=='w' and y<14.6 else 1.; yy=y-(1.2 if rodz=='s' else 0); d=max(d,rog(25.2-x,z,tab(GX,yy)*k,tab(GZ,yy)*k,1.75)+(1.05 if rodz=='e' else .75)*szum(x,y*1.2,z,1))
    if y>88 and x<19 and z<22:
        yy=y if rodz!='s' else y+.4; d=max(d,rog(x,z,tab(RX,yy),tab(RZ_,yy),1.45)+(1.15 if rodz=='e' else .8)*szum(x,y*1.1,z,4))
    return d
PANELE=[('le',6.6,9.5,10),('le',14.0,17.2,14),('fr',18.0,21.6,12),('fr',3.6,7.2,15),('pr',5.8,8.7,11),('pr',24.075,27.15,17)]
FU=dict(fr=lambda p:[3.6,7.2,9.5,11.5,13.5,15.5,18,21.6] if 2<=p<18 else [3.6,7.2,18,21.6] if p<2 else [3.9,7.8,9.5,11.5,13.5,15.5,17.2,21.2],pr=lambda p:[2.9,5.8,8.7,11.775,14.85,17.925,21,24.075,27.15,30.225],le=lambda p:[3.3,6.6,9.5,12.7,14,17.2,20.1])
# --- płyty ---
PL=[]
def plyta(rodz,p,poly,mapa,t,strefa,**k): PL.append(dict(id=len(PL),r=rodz,p=p,poly=poly,mapa=mapa,t=t,s=strefa,**k)); return PL[-1]
# mapa: (rodzaj, parametry) -> punkt; patrz pkt()
def pkt(m,u,v,w):
    k=m[0]
    if k=='fr': return (u,v,w)
    if k=='le': return (w,v,u)
    if k=='pr': return (25.2-w,v,u)
    if k=='s': return (u,m[1]-w,v)
    if k=='x': return (u,v,m[1]+w)          # ściana wzdłuż x; w rośnie w głąb
    if k=='z': return (m[1]+w,v,u)
    if k=='f':                              # dowolna pionowa płaszczyzna: początek, kierunek u, normalna do środka
        _,ox,oz,ux,uz,nx,nz=m; return (ox+ux*u+nx*w,v,oz+uz*u+nz*w)
    if k=='wyk':                            # rozwinięty łuk wykusza
        L=m[1]; i=min(max(np.searchsorted(L[:,0],u)-1,0),len(L)-2); a,b=L[i],L[i+1]; q=(u-a[0])/(b[0]-a[0]); nx,nz=a[3]+(b[3]-a[3])*q,a[4]+(b[4]-a[4])*q; return (a[1]+(b[1]-a[1])*q+nx*w,v,a[2]+(b[2]-a[2])*q+nz*w)
def zlicz(poly): return [g for g in (poly.geoms if hasattr(poly,'geoms') else [poly]) if g.geom_type=='Polygon' and g.area>1e-3]
STREFY=dict(G=dict(x=(9.0,25.2),z=(0,18.5),st=range(1,10),w=range(1,9)),R=dict(x=(0,25.2),z=(0,22.6),st=range(25,35),w=range(25,34)))
def dodaj_strefe(n,x,z,st,w):
    reg=box(x[0],z[0],x[1],z[1])
    for p in st:
        q=Polygon(P[p]['st']).intersection(reg)
        for o in P[p]['otw']: q=q.difference(Polygon([(a[0],a[1]) for a in o]))
        for g in zlicz(q): plyta('s',p,g,('s',p*H),ST if p<34 else .40,n)
    for p in w:
        for s in P[p]['W']:
            a0,b0=(x if s['o']=='x' else z); a,b=max(s['a'],a0),min(s['b'],b0)
            e=bool(s.get('e')); L='fr' if s['o']=='x' else ('le' if s['c']<9 else 'pr')
            if b-a<.05 or (not e and not((z if s['o']=='x' else x)[0]<=s['c']<=(z if s['o']=='x' else x)[1])) : continue
            if e and ((L=='fr' and (s['c']>9 or z[0]>.1)) or (L=='le' and x[0]>.1) or (L=='pr' and x[1]<25)): continue
            v1=H if e else min(s['v1'],3.34); q=box(a,p*H,b,p*H+v1)
            for h in s['h']: q=q.difference(box(h[0],p*H+h[2],h[1],p*H+min(h[3],v1+.01)))
            for g in zlicz(q):
                if e: plyta(L,p,g,(L,),.30 if L=='fr' else .40,n,e=1,h=s['h'])
                else: plyta('w',p,g,(s['o'],s['c']-s['t']/2),s['t'],n,o=s['o'],c=s['c'],h=s['h'],ab=(s['a'],s['b']))
for n,q in STREFY.items(): dodaj_strefe(n,q['x'],q['z'],q['st'],q['w'])
for i,(s,a,b,p) in enumerate(PANELE):
    m=(a+b)/2; dodaj_strefe('P%d'%i,(0 if s=='le' else m-6.5 if s=='fr' else 16.5, 8.7 if s=='le' else m+6.5 if s=='fr' else 25.2),(max(0,m-6.5) if s!='fr' else 0, m+6.5 if s!='fr' else 9.5),(p,p+1),(p,))
dodaj_strefe('W',(2,23),(0,10.5),(18,19,20,21),(18,19,20))
# wykusz od frontu: łuk rozwinięty na płasko, pasy betonu i szyby między nimi, podłogi salonów
LW=np.array(WYK['front'],float); s=0; L=[]
for i,(x,z) in enumerate(LW):
    a=LW[max(i-1,0)]; b=LW[min(i+1,len(LW)-1)]; t=(b-a)/np.hypot(*(b-a)); s+=0 if i==0 else float(np.hypot(*(LW[i]-LW[i-1]))); L.append((s,x,z,-t[1],t[0]))
LW=np.array(L); WL=LW[-1,0]; WO=(LW[:,1]-12.5)
plyta('wyk',18,box(0,66.0,WL,69.35),('wyk',LW),.32,'W',e=1)
for p in (20,21): plyta('wyk',p,box(0,p*H-.05,WL,p*H+.95),('wyk',LW),.30,'W',e=1)
for p in (19,20,21): plyta('s',p,Polygon([(x,z) for _,x,z,_,_ in LW]+[(16.7,.3),(8.3,.3)]).buffer(-.28).union(box(8.35,-.3,16.65,.32)),('s',p*H),.5,'W',wyk=1)
# skorupa wind A: trzy ścianki; za nią ściana hotelu z drzwiami wind
OB=[(.1,22.6),(-3.9,22.6),(-4.6,23.3),(-4.6,25.75)]
for i in range(3):
    (x0,z0),(x1,z1)=OB[i],OB[i+1]; l=math.hypot(x1-x0,z1-z0); ux,uz=(x1-x0)/l,(z1-z0)/l; plyta('szyb',i,box(0,0,l,96),('f',x0,z0,ux,uz,-uz if (-uz)*(-2-x0)+ux*(26-z0)>0 else uz,ux if (-uz)*(-2-x0)+ux*(26-z0)>0 else -ux),.75,'S',e=1)
q=box(22.6,0,29.8,100)
for p in range(0,28):
    for a,b in((23.6,24.9),(27.5,28.8)): q=q.difference(box(a,p*H,b,p*H+2.25))
plyta('sz2',0,q,('z',.02),.3,'S')
# --- kawały ---
def komorki(q,roz,ani=(1,1)):
    x0,y0,x1,y1=q.bounds; dx,dy=roz*ani[0],roz*ani[1]; nx,ny=max(1,round((x1-x0)/dx)),max(1,round((y1-y0)/dy)); dx,dy=(x1-x0)/nx,(y1-y0)/ny
    pts=[((x0+(i+.5+(rng.random()-.5)*.86)*dx)/ani[0],(y0+(j+.5+(rng.random()-.5)*.86)*dy)/ani[1]) for i in range(-1,nx+1) for j in range(-1,ny+1)]
    V=shapely.voronoi_polygons(shapely.MultiPoint(pts),extend_to=box(x0/ani[0]-9,y0/ani[1]-9,x1/ani[0]+9,y1/ani[1]+9)); R=[]
    for c in V.geoms:
        c=shapely.affinity.scale(c,ani[0],ani[1],origin=(0,0)); R+=zlicz(c.intersection(q))
    return [c for c in R if c.area>.004]
import shapely.affinity
SZCZ=lambda x,y,z:None
def szczelina(x,y,z):   # rozerwana skorupa wind: para szła w górę szybu, najszerzej nad dolnymi piętrami
    T=90.; K=1.4; k=K*(1-.80*min(max((y-T*.45)/(T*.55),0),1))*(.88+.14*math.sin(y*.17+.5)); cz=23.1+.75*math.sin(y*.19)+.45*math.sin(y*.43+1); q=(z-cz)*(.72 if z>cz else 1.25)
    return min(k-math.hypot((x+4.25)*.62,q)+.38*szum(x,y*.7,z,2),min(y-3.2,T-y))
for q in PL:
    r=q['r']; q['K']=[]
    if r=='sz2': q['K']=[dict(g=q['poly'],d=-9.)]; continue
    C=[]
    if r in('fr','le','pr'):
        # najpierw płyty prefabrykowane, dopiero one pękają
        F=[-1]+[f for f in FU[r](q['p'])]+[99]; 
        for a,b in zip(F,F[1:]):
            for g in zlicz(q['poly'].intersection(box(a,-1,b,999))):
                cx=pkt(q['mapa'],*g.centroid.coords[0],.1); blisko=max(pole(*cx,'e'),-9)
                C+=[(c,(a,b)) for c in komorki(g,.95)]
    elif r=='szyb': C=[(c,None) for c in komorki(q['poly'],.8,(1,1.9))]
    elif r=='wyk': C=[(c,None) for c in komorki(q['poly'],.95)]
    elif r=='s': C=[(c,None) for c in komorki(q['poly'],1.45 if q['s']=='R' else 1.2)]
    else: C=[(c,None) for c in komorki(q['poly'],1.25 if q['s']=='R' else .95)]
    for g,pan in C:
        u,v=g.centroid.coords[0]; x,y,z=pkt(q['mapa'],u,v,q['t']/2); d=-9.
        if q['s'] in 'GR': d=pole(x,y,z,'s' if r=='s' else 'w' if r=='w' else 'e')
        elif r=='szyb': d=szczelina(x,y,z)
        elif q['s']=='W' and (r=='wyk' or q.get('wyk')): d=min(4.3-abs(x-15.0+(y-71)*.22),5.1-abs(y-70.9))+.75*szum(x*1.3,y,z,3) if z<.35 else -9
        q['K'].append(dict(g=g,d=d,pan=pan))
for i,(s_,a,b,p) in enumerate(PANELE):
    for q in PL:
        if q['s']=='P%d'%i and q['r']==s_ and q['p']==p:
            for k in q['K']:
                if k['pan'][0]>=a-.01 and k['pan'][1]<=b+.01: k['d']=5.
                else:
                    c=k['g'].distance(box(a,-1,b,999)); u,v=k['g'].centroid.coords[0]; k['d']=.28-c-.25*abs(szum(u*1.7,v,i)) if c<.05 and k['g'].area<.55 else -1
# płyta elewacji: albo spadła cała, albo została, albo pękła
for q in PL:
    if q['r'] in('fr','le','pr') and q['s'] in 'GR':
        G={}
        for k in q['K']: G.setdefault(k['pan'],[]).append(k)
        for L in G.values():
            A=sum(k['g'].area for k in L); u=sum(k['g'].area for k in L if k['d']>0)/A
            if u>.84:
                for k in L: k['d']=max(k['d'],.01)
            elif u<.13:
                for k in L: k['d']=min(k['d'],-.01)
for q in PL:
    for k in q['K']: k['na']=k['d']<=0
# --- podparcie: kawał zostaje tylko wtedy, gdy ma na czym wisieć albo stać ---
for q in PL:
    K=q['K']; T=STRtree([k['g'] for k in K]); q['sas']=[[] for _ in K]
    for i,k in enumerate(K):
        for j in T.query(k['g'].buffer(.01)):
            if j>i:
                l=k['g'].buffer(.006).intersection(K[j]['g'].buffer(.006)).area/.012
                if l>.12: q['sas'][i].append((j,l)); q['sas'][j].append((i,l))
def zasieg(q,start,maks,waga=None):   # odległość po zachowanych kawałach od podpartych
    import heapq
    K=q['K']; D=[9e9]*len(K); h=[]
    for i in start: D[i]=0; h.append((0,i))
    heapq.heapify(h)
    while h:
        d,i=heapq.heappop(h)
        if d>D[i]: continue
        for j,l in q['sas'][i]:
            if K[j]['na'] and l>.18:
                a,b=K[i]['g'].centroid,K[j]['g'].centroid; e=d+a.distance(b)
                if e<D[j]: D[j]=e; heapq.heappush(h,(e,j))
    return [d<=maks for d in D]
idx={}
for q in PL: idx.setdefault((q['s'],q['r'] if q['r'] in('s','w') else 'e',q['p']),[]).append(q)
def slad(q,pod):   # rzut zachowanej ściany na strop (pod=True: jej wierzch, inaczej spód)
    R=[]
    for k in q['K']:
        if not k['na']: continue
        x0,y0,x1,y1=k['g'].bounds; y=q['p']*H
        if (pod and y1>y+3.1) or (not pod and y0<y+.25):
            a=pkt(q['mapa'],x0,y0,0); b=pkt(q['mapa'],x1,y0,q['t']); R.append(box(min(a[0],b[0]),min(a[2],b[2]),max(a[0],b[0]),max(a[2],b[2])))
    return R
for it in range(12):
    zm=0
    for q in PL:
        if q['r']=='s' and q['s'] in 'GR':
            SC=[g for t in('w','e') for w in idx.get((q['s'],t,q['p']-1),[]) for g in slad(w,True)]; U=unary_union(SC).buffer(.12) if SC else Polygon()
            x0,z0,x1,z1=q['poly'].bounds; S_=STREFY[q['s']]; kraw=box(S_['x'][0]-1,S_['z'][0]-1,S_['x'][1]+1,S_['z'][1]+1)
            st=[i for i,k in enumerate(q['K']) if k['na'] and (k['d']<-2.4 or q['p']==S_['st'][0] or k['g'].intersection(U).area>.05 or k['g'].bounds[3]>S_['z'][1]-.3 or (q['s']=='G' and k['g'].bounds[0]<S_['x'][0]+.3) or (q['s']=='R' and k['g'].bounds[2]>24.5))]
            ok=zasieg(q,st,2.9)
        elif q['r']=='w' and q['s'] in 'GR':
            SL=[k['g'] for s_ in idx.get((q['s'],'s',q['p']),[]) for k in s_['K'] if k['na']]; U=unary_union(SL).buffer(.05)
            st=[i for i,k in enumerate(q['K']) if k['na'] and k['g'].bounds[1]<q['p']*H+.2 and LineString([pkt(q['mapa'],k['g'].bounds[0],0,q['t']/2)[::2],pkt(q['mapa'],k['g'].bounds[2],0,q['t']/2)[::2]]).intersection(U).length>.5*(k['g'].bounds[2]-k['g'].bounds[0])]; ok=zasieg(q,st,4.2)
        elif q['r'] in('fr','le','pr') and q['s'] in 'GR':
            # trzyma ją strop u dołu, strop u góry albo sąsiednia płyta
            U=[unary_union([k['g'] for s_ in idx.get((q['s'],'s',q['p']+d),[]) for k in s_['K'] if k['na']]+[Polygon()]).buffer(.5) for d in(0,1)]; st=[]
            for i,k in enumerate(q['K']):
                if not k['na']: continue
                b=k['g'].bounds; c=k['g'].centroid; X=pkt(q['mapa'],c.x,0,q['t']/2)[::2]
                if (b[1]<q['p']*H+.3 and U[0].contains(Point(X))) or (b[3]>q['p']*H+3.3 and U[1].contains(Point(X))) or q['p']==STREFY[q['s']]['w'][0] and b[1]<q['p']*H+.3: st.append(i)
            ok=zasieg(q,st,2.6)
        elif q['r']=='szyb': ok=zasieg(q,[i for i,k in enumerate(q['K']) if k['na'] and (k['g'].bounds[1]<1 or k['g'].bounds[3]>95 or (q['p']==0 and k['g'].bounds[0]<.2) or (q['p']==2 and k['g'].bounds[2]>2.3))],999)
        else: continue
        for i,k in enumerate(q['K']):
            if k['na'] and not ok[i]: k['na']=False; k['spad']=1; zm+=1
    print('przebieg',it,'bez podparcia',zm)
    if not zm: break
# strzępy: pojedyncze kawały trzymające się jednym krótkim bokiem odpadają, wypełniają się też samotne dziurki
for q in PL:
    if q['r']=='sz2': continue
    for i,k in enumerate(q['K']):
        if k['na'] and q['sas'][i] and sum(l for j,l in q['sas'][i] if q['K'][j]['na'])<.3 and any(not q['K'][j]['na'] for j,_ in q['sas'][i]): k['na']=False
for q in PL: del q['sas']
import collections
C=collections.Counter(); A=collections.Counter()
for q in PL:
    for k in q['K']:
        if not k['na']: C[q['s'],q['r']]+=1; A[q['s']]+=k['g'].area*q['t']
print(len(PL),dict(C)); print('m3 gruzu',{k:round(v,1) for k,v in A.items()},'wszystkich',sum(C.values()))
pickle.dump(dict(PL=PL,LW=LW,STREFY=STREFY,PANELE=PANELE),open('pek.pkl','wb'))
