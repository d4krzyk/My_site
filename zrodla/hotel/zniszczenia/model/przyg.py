# PRZYGOTOWANIE UPADKU: kawały łączą się w większe bryły, część zostaje na prętach, meble nad wyrwą też spadają -> spad.pkl
import pickle,math,numpy as np,shapely,re
import mapbox_earcut as ear
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union
from pekaj_f import pkt,pole,H
D=pickle.load(open('pek.pkl','rb')); PL=D['PL']; DD=pickle.load(open('dane.pkl','rb')); WYM=DD['WYM']; rng=np.random.default_rng(77); LOS=rng.random
def zl(g): return [a for a in (g.geoms if hasattr(g,'geoms') else [g]) if a.geom_type=='Polygon' and a.area>1e-3]
def troj(P):
    R=[np.array(P.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in P.interiors]; V=np.concatenate(R); return V,ear.triangulate_float64(V,np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3)
def bryla(q,P):   # zamknięta bryła do zderzeń
    V,T=troj(P); n=len(V); A=[pkt(q['mapa'],u,v,0) for u,v in V]+[pkt(q['mapa'],u,v,q['t']) for u,v in V]; F=[tuple(t) for t in T]+[tuple(t[::-1]+n) for t in T]; k=0
    for r in [P.exterior]+list(P.interiors):
        m=len(r.coords)-1; F+=[(k+i,k+(i+1)%m,n+k+(i+1)%m) for i in range(m)]+[(k+i,n+k+(i+1)%m,n+k+i) for i in range(m)]; k+=m
    return np.array(A),F
def okno(q):   # naroża i styki nie mogą na siebie zachodzić, bo bryły by się rozstrzeliły
    r=q['r']; L=q['poly'].bounds[2]
    if r=='s': return q['poly'].buffer(-.12).intersection(box(0,-9,99,-.05)) if q.get('wyk') else box(.43,.33,24.77,40)
    if r=='fr': return box(.43,-9,24.77,999)
    if r in('le','pr'): return box(.33,-9,99,999)
    if r=='szyb': return {0:box(.5,-9,L-.36,999),1:box(.36,-9,L-.36,999),2:box(.36,-9,99,999)}[q['p']] if q['p']!=1 else box(.3,-9,L-.3,999)
    if r=='w': a,b=q['ab'][0]+.22,q['ab'][1]-.22; lo,hi=(.45,24.75) if q['o']=='x' else (.35,40); return box(max(a,lo),-9,max(min(b,hi),max(a,lo)+.01),999)
    return box(-99,-99,99,999)
STAT=[]; DYN=[]; WISI=[]
SIM=lambda q:'G' if q['s'] in('G','P2','P4') else 'S' if q['s'] in('S','P5') else 'R'
for q in PL:
    K=q['K']; zos=unary_union([k['g'].buffer(.002,join_style=2) for k in K if k['na']]); q['zos']=zos=Polygon() if zos.is_empty else zos.buffer(-.002,join_style=2)
    for g in zl(zos.intersection(okno(q)).buffer(-.01)): STAT.append((SIM(q),q['id'],*bryla(q,g)))
    wyp=[i for i,k in enumerate(K) if not k['na']]; q['ubyt']=unary_union([K[i]['g'] for i in wyp]) if wyp else Polygon()
    if not wyp: continue
    # łączenie w większe kawały
    cel=dict(s=(2.2,3.2),fr=(2.0,3.0),le=(2.0,3.0),pr=(2.0,3.0),w=(1.3,1.8),szyb=(1.9,2.2),wyk=(1.5,1.5)).get(q['r'],(1,1)); wolne=set(wyp); q['bryly']=[]
    while wolne:
        i=min(wolne,key=lambda j:LOS()); wolne.discard(i); g=K[i]['g']; ile=min(7.5,cel[0]*.35+rng.exponential(cel[1]*.75))
        while g.area<ile:
            S=[(j,g.buffer(.01).intersection(K[j]['g']).area) for j in wolne if g.distance(K[j]['g'])<.005 and K[j]['pan']==K[i]['pan']]; S=[(j,a) for j,a in S if a>.003]
            if not S: break
            b=None
            for j,a in sorted(S,key=lambda t:-t[1]):
                h=unary_union([g.buffer(.002,join_style=2),K[j]['g'].buffer(.002,join_style=2)]).buffer(-.002,join_style=2)
                if h.geom_type=='Polygon' and h.area/h.convex_hull.area>.945: b=(j,h); break
            if not b: break
            g=b[1]; wolne.discard(b[0])
        g=g.simplify(.012); q['bryly'].append(dict(g=Polygon(g.exterior),wisi=None))
    # kawały, które zostały na zbrojeniu
    if q['r'] in('s','szyb') and q['s'] in 'GRWS' and not zos.is_empty:
        kand=[]
        for b in q['bryly']:
            w=b['g'].buffer(.03).intersection(zos)
            if w.is_empty or b['g'].area<.9: continue
            pts=np.concatenate([np.array(p.exterior.coords) for p in zl(w)] or [np.zeros((0,2))])
            if len(pts)<4: continue
            c=pts.mean(0); _,s,Vt=np.linalg.svd(pts-c); dl=np.ptp((pts-c)@Vt[0]); od=np.abs((pts-c)@Vt[1]).max(); n=Vt[1]; cc=np.array(b['g'].centroid.coords[0])-c; n=n if n@cc>0 else -n
            zas=((np.array(b['g'].exterior.coords)-c)@n).max()
            if dl>(.9 if q['r']=='s' else .7) and od<.33 and .8<zas<3.1: kand.append((LOS()-zas*.3,b,c,Vt[0],n,zas))
        kand.sort(key=lambda t:t[0]); ile=(2 if q['r']=='s' else 5); uz=[]
        for _,b,c,k_,n,zas in kand:
            if len(uz)>=ile or any(np.hypot(*(c-u))<2.6 for u in uz): continue
            if q['r']=='szyb' and abs(k_[1])<.75: continue
            uz.append(c); b['wisi']=dict(c=c,os=k_,n=n,kat=math.radians((26+LOS()*52) if q['r']=='s' else (14+LOS()*30)),zas=zas)
    for b in q['bryly']:
        if b['wisi']: WISI.append((q['id'],b)); continue
        u,v=b['g'].centroid.coords[0]; c=np.array(pkt(q['mapa'],u,v,q['t']/2)); A=[]
        wn=okno(q)
        hh=b['g'].intersection(wn).convex_hull.buffer(-.035,join_style=2); hh=hh if hh.geom_type=='Polygon' and not hh.is_empty and hh.area>.02 else None
        if hh is None: b['nr']=None; continue
        L_=q['poly'].bounds[2]; z2={0:(0,L_-.36),1:(.36,L_-.36),2:(.36,L_)}.get(q['p'],(0,99)) if q['r']=='szyb' else (-99,99)
        for a in np.array(hh.exterior.coords)[:-1]: A+=[pkt(q['mapa'],*a,.03),pkt(q['mapa'],min(max(a[0],z2[0]),z2[1]),a[1],q['t']-.03)]
        # pęd: podmuch gazu z bufetu na drugim piętrze, para w szybie, reszta tylko się osuwa na zewnątrz
        zew=np.array(pkt(q['mapa'],u,v,-1))-np.array(pkt(q['mapa'],u,v,0)) if q['r'] in('fr','le','pr','szyb','wyk') else np.zeros(3); V=np.zeros(3); E=np.array([22.9,8.6,3.6])
        if q['s']=='G':
            r=c-E; l=np.linalg.norm(r); V+=r/l*13/(1+(l/3.1)**2)*(1 if c[1]<15 else .25); V[1]*=.45; V+=zew*(.5+LOS()*.9)
        elif q['s']=='S': V+=zew*(2.2+LOS()*3.2)*(1.15-c[1]/110)
        elif q['s']=='R': V+=zew*(.6+LOS()*1.3)+(np.array([-.9,0,-1.1])*LOS() if q['r']!='fr' else 0)
        else: V+=zew*(.5+LOS()*.7)
        b['nr']=len(DYN); DYN.append(dict(sim=SIM(q),c=c,A=np.array(A)-c,m=b['g'].area*q['t']*2300,v=V,pl=q['id']))
print('bryły',len(DYN),'wiszące',len(WISI),'statyczne',len(STAT))
# --- meble ---
SZ={}
for q in PL:
    if q['r']=='s': SZ.setdefault((q['s'],q['p']),[]).append(q)
MEB=[]; ile=[0,0,0]
def dodaj(strefa,p,reg,ruch):
    for a in DD['P'][p]['M']:
        n,x,y,z,ob=a[:5]
        if not reg(x,z) or n not in WYM: continue
        B=WYM[n][1]; wm=np.array(B[3:])-np.array(B[:3])
        if re.search('zaslon|firan|zaluz|roleta|kotara|dywanik|maly|klucz|list|gazet|ksiaz|g_',n) and wm.max()<1.2: continue
        if wm.max()<.42 or re.search('zaslon|firan|lampa_w|sznur|karnisz',n): continue
        co,si=math.cos(math.radians(ob)),math.sin(math.radians(ob)); lc=(np.array(B[3:])+np.array(B[:3]))/2; C=np.array([x+co*lc[0]+si*lc[2],p*H+y+lc[1],z-si*lc[0]+co*lc[2]])
        ng=[q for q in SZ.get((strefa,p),[])]; stoi=any(q['zos'].contains(Point(C[0],C[2])) for q in ng); d=pole(*C,'w')
        sp=ruch and (not stoi or d>-.9 and y<2.6)
        if y>1.3 and d>-1.2 and ruch and not sp: continue
        if not stoi and not ruch: continue
        if d<-8.5 and strefa in 'GR': continue
        if sp:
            A=np.array([[i*wm[0]/2,j*wm[1]/2,k*wm[2]/2] for i in(-1,1) for j in(-1,1) for k in(-1,1)])*.86; V=np.zeros(3)
            if strefa=='G': r=C-np.array([22.9,8.6,3.6]); l=np.linalg.norm(r); V=r/l*7/(1+(l/3)**2)
            MEB.append(dict(n=n,lc=lc,ob=ob,nr=len(DYN))); DYN.append(dict(sim=strefa,c=C+np.array([0,.03+.07*wm[1],0]),A=A,m=max(160,wm.prod()*200),v=V,pl=-1,ob=ob)); ile[1]+=1
        else: MEB.append(dict(n=n,x=x,y=p*H+y,z=z,ob=ob,pr=a[5] if len(a)>5 else 0,nr=None,d=d)); ile[0]+=1
for p in D['STREFY']['G']['w']: dodaj('G',p,lambda x,z:x>10.5 and z<17.5,True)
for p in D['STREFY']['R']['w']: dodaj('R',p,lambda x,z:x<21 and z<20,True)
for i,(s,a,b,p) in enumerate(D['PANELE']):
    m=(a+b)/2; dodaj('P%d'%i,p,(lambda x,z,m=m,s=s:(x<7 if s=='le' else x>18) and abs(z-m)<5) if s!='fr' else (lambda x,z,m=m:z<8 and abs(x-m)<5),False)
for p in(18,19,20): dodaj('W',p,lambda x,z:5<x<21 and z<8,True)
print('meble stoją/spadają',ile[:2])
pickle.dump(dict(PL=PL,DYN=DYN,WISI=WISI,MEB=MEB,LW=D['LW'],PANELE=D['PANELE'],STREFY=D['STREFY']),open('spad.pkl','wb'))
pickle.dump(dict(STAT=[(s,i,A.tolist(),[tuple(int(x) for x in f) for f in F]) for s,i,A,F in STAT],DYN=[dict(sim=d['sim'],c=d['c'].tolist(),A=d['A'].tolist(),m=float(d['m']),v=d['v'].tolist(),ob=d.get('ob',0)) for d in DYN]),open('sym_we.pkl','wb'))
