# PNĄCZA: łodygi rosną po prawdziwej powierzchni (promienie), omijają okna, przewieszają się przez krawędzie; liście to złożone wzdłuż nerwu romby
import pickle,json,math,numpy as np
from siatka import glb,acc,PL,W3,H,pkt
from atlas_f import Swiatlo
import shapely
from shapely.geometry import Point
B=pickle.load(open('bufory.pkl','rb')); [B.pop(k,None) for k in('lisc','lodyga')]; rng=np.random.default_rng(424); L=rng.random
Q=[]; RO=[]      # RO: 0 elewacja, 1 reszta
for f in('elewacja','dach'):
    j,b=glb(f'wyn/hotel-{f}.bin')
    for m in j['meshes']:
        for p in m['primitives']:
            if j['materials'][p['material']]['name']=='woda': continue
            Q.append(acc(j,b,p['attributes']['POSITION']).astype(float)[acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3)])
for m,d in B.items():
    if m not in('pret','szyba','mebel','trawa','mech'): Q.append(d['v'].reshape(-1,3,3).astype(float))
T=np.concatenate(Q); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; SC=Swiatlo(T)
def prom(o,d,zas):
    h=SC.S.run(np.float32([o]),np.float32([d]),query='INTERSECT')[0]
    if h<0: return None
    n=N[h]; t=((T[h,0]-o)@n)/(d@n+1e-12)
    if not 0<=t<=zas: return None
    return o+d*t,(n if n@d<0 else -n)
LI=[[],[],[]]; LO=[[],[],[]]; BAR=np.array([[.335,.375,.150],[.395,.430,.175],[.465,.475,.205],[.290,.330,.135],[.540,.495,.245],[.455,.375,.195]]); suma=[0,0]
def lisc(p,n,s,ciem):
    """romb złożony na pół: nasada, dwa boki, czubek; czubek w dół i na zewnątrz"""
    g=np.array([0,-1,0])+n*(.25+.5*L())+(L(3)-.5)*.9; g/=np.linalg.norm(g); b=np.cross(g,n); l=np.linalg.norm(b)
    if l<.1: return
    b/=l; m=np.cross(b,g); k=BAR[rng.integers(len(BAR))]*(.60 if ciem else .92+.22*L()); A=p; C=p+g*s; E=p+g*s*.38+b*s*.46-m*s*.13; F=p+g*s*.38-b*s*.46-m*s*.13
    for t,j_ in(((A,E,C),1.07),((A,C,F),.90)):
        nn=np.cross(t[1]-t[0],t[2]-t[0]); nn/=np.linalg.norm(nn)+1e-9; nn=nn if nn@(m+n)>0 else -nn; nn=nn*.5+n*.5+np.array([0,.25,0]); nn/=np.linalg.norm(nn); LI[0].extend(t); LI[1].extend([nn]*3); LI[2].extend([k*j_*.86,k*j_,k*j_*(1.10 if t[2] is C else 1)])
    suma[0]+=2
def rurka(a,b,r0,r1):
    d=b-a; l=np.linalg.norm(d)
    if l<.02: return
    d/=l; s=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); s/=np.linalg.norm(s); t=np.cross(d,s); C=[s*math.cos(i*2.094)+t*math.sin(i*2.094) for i in range(3)]
    for i in range(3): e,f=C[i],C[(i+1)%3]; LO[0].extend([a+e*r0,a+f*r0,b+f*r1,a+e*r0,b+f*r1,b+e*r1]); LO[1].extend([(e+f)/np.linalg.norm(e+f)]*6); LO[2].extend([(.30,.245,.18)]*6)
    suma[1]+=6
def pnacze(p,n,kier,dl,r,gest,lis,wis=False,g=0):
    """p, n: punkt i normalna ściany; kier: kierunek wzrostu; wis: pęd opada"""
    p=np.array(p,float); n=np.array(n,float); h=np.array(kier,float); h/=np.linalg.norm(h); st=.34 if lis<.3 else .5; ile=int(dl/st); luz=0; odch=0; slad=[p[1]]; zs=0; wolny=False
    for i in range(ile):
        t=i/ile; odch=odch*.82+(L()-.5)*.5; cel=np.array([0,-1. if wis else 1.,0]); bok=np.cross(n,cel); lb=np.linalg.norm(bok); bok=bok/lb if lb>.2 else np.array([1,0,0]); h=h*.62+cel*(.34 if not wis else .5)+bok*odch; 
        if not luz: h-=n*(h@n)
        h/=np.linalg.norm(h)+1e-9; ok=None
        for kat in () if wolny else((0,.55,-.55,1.05,-1.05,1.5,-1.5) if not wis else (0,)):
            hh=h*math.cos(kat)+np.cross(n,h)*math.sin(kat); pr=prom(p+n*.10,hh,st+.06)
            if wis and pr and pr[1][1]<-.5: pr=None
            if pr and not luz:      # przeszkoda na wprost: wchodzimy na nią
                ok=(pr[0]+pr[1]*.035,pr[1],n*.8+hh*.1+np.array([0,.3 if not wis else -.3,0])); break
            q=p+hh*st+n*.35; pr=prom(q,-n,.75 if not wis else .47) if not(wis and n[1]<-.5) else None
            if pr and not(wis and pr[1][1]<-.5): ok=(pr[0]+pr[1]*.035,pr[1],hh); break
        if ok is None:
            if not wis:
                if g==0 and i>6: pass
                break
            wolny=wis; luz+=1; q=p+h*st*.6+np.array([0,-st*.55,0])+(L(3)-.5)*.10; h=np.array([0,-1.,0])+.25*h
            if luz>1 and t>.3+.7*L(): break
            ok=(q,n,h)
        else: luz=0
        slad.append(ok[0][1])
        if wis and ok[1][1]<.5 and len(slad)>3 and slad[-4]-slad[-1]<.45 and zs>2: break      # pęd zwisa, nie pełznie w bok
        zs+=ok[1][1]<.5
        q,n2,h=ok; r0,r1=r*(1-.75*t),r*(1-.75*(i+1)/ile); rurka(p,q,max(r0,.007),max(r1,.006)); gg=gest*(1.15-.75*t)*(.45+1.1*(math.sin(i*.9+p[0]*3+p[2]*2)>-.45))
        for _ in range(rng.poisson(gg*st*(1.9 if g==0 else 1.5))):
            u=L(); b_=np.cross(n2,h); b_/=np.linalg.norm(b_)+1e-9; roz=lis*(1.35-.6*t); w=(L()+L()-1)*roz*1.5; cm=L()<.33; x=p+(q-p)*u+b_*w+n2*(.03 if cm else .05+.14*L()); lisc(x,n2,lis*(.7+.55*L())*(1-.3*t),cm)
        if g<2 and L()<(.085 if not wis else .05)*(1-.4*t) and i>3: s=1 if L()<.5 else -1; pnacze(q,n2,h*.6+np.cross(n2,h)*s*(.6+.5*L()),(dl-i*st)*(.3+.4*L()),max(r0*.65,.01),gest*.9,lis*.92,wis,g+1)
        p,n=q,n2
W=lambda x,y,z:np.array([x-12.5,y,-z])
def ze(o,d,zas=3.):      # start: promień w ścianę
    return prom(np.array(o,float),np.array(d,float),zas)
def scianka(s,u,y):
    d={'f':(W(u,y,-3.2) if y>5 else W(u,y,-1.5),[0,0,-1]),'l':(W(-3,y,u),[1,0,0]),'p':(W(28,y,u),[-1,0,0]),'t':(W(u,y,36.5),[0,0,1])}[s]; return ze(*d,zas=6)
# wspinają się od ziemi: grube u nasady, w paru miejscach, nie wszędzie
for s,u,dl,r,gs in(('f',.7,25,.055,15),('f',1.5,17,.045,15),('f',2.6,9,.035,13),('f',5.4,5.5,.03,12),('f',6.9,5.,.03,12),('l',1.0,28,.05,9),('l',2.3,17,.04,9),('l',9.4,34,.055,8),('l',14.0,48,.06,7),('l',19.4,26,.05,8),('p',28.5,24,.05,7),('p',32.2,38,.06,7),('t',2.4,40,.06,6),('t',8.6,20,.05,6),('t',20.4,46,.06,6)):
    a=scianka(s,u,-.35)
    if a: pnacze(a[0],a[1],[0,1,0],dl,r,gs,.24 if s=='f' else .34)
def z_polki(x,z,y,na,dl,gs,lis,r=.022):      # pęd leży na półce, przechodzi przez krawędź i zwisa
    a=ze(W(x,y+.6,z),[0,-1,0],1.2)
    if a and a[1][1]>.7 and abs(a[0][1]-y)<.5: pnacze(a[0],a[1],na,dl,r,gs,lis,True); return True
# daszek wejścia: gęściej z lewej, parę pędów z prawej, nad drzwiami jeden krótki
for x,dl,gs in((8.0,3.6,16),(8.5,2.7,15),(9.2,4.0,16),(9.9,2.1,13),(13.5,1.5,9),(16.1,2.4,13),(16.9,3.7,16)): z_polki(x,-3.1,4.5,[.1*(L()-.5),0,1],dl+2.2,gs,.24)
for x,dl in((.6,8),(1.3,4.5),(3.9,3.),(5.2,6.5),(24.6,7),(25.0,4)): z_polki(x,-.75,68.4,[0,0,1],dl+2.,8,.36)
for z,dl in((1.1,6),(3.,3.),(11.2,9),(12.,5),(13.1,3.2),(17.8,7),(18.6,11),(21.,4)): z_polki(-.7,z,68.4,[-1,0,0],dl+2.,8,.36)
# brzegi stropów w wyrwach i krawędź wysunięcia
import siatka2_br as S2
for q in PL:
    if q['r']=='s' and q['s'] in 'RG' and not q['ubyt'].is_empty:
        for a,nn in S2.brzegi(q['zos'],q['ubyt'],4.6 if q['s']=='R' else 6.5,L):
            p=np.array(pkt(q['mapa'],*(a-nn*.9),0)); 
            if L()<.75: z_polki(p[0],p[2],p[1],[nn[0],0,-nn[1]],1.4+rng.exponential(2.6),7,.32)
for x in(28.2,29.1,33.,34.2,35.,39.6,43.1,44.,46.4):
    a=ze(W(x,88.4+25*(x-25.2)/22+3.,8.2),[0,-1,0],6.) or ze(W(x,88.4+25*(x-25.2)/22+1.,4.),[0,0,-1],6.)
    if a: pnacze(a[0],a[1],[0,-.3,1],2.5+rng.exponential(4.),.03,6,.42,True)
for z in(10.,14.5,22.,29.):
    a=ze(W(50,115.2,z),[-1,0,0],5.)
    if a: pnacze(a[0],a[1],[1,-.3,0],3+rng.exponential(4.),.03,6,.42,True)
for m,X in(('lisc',LI),('lodyga',LO)): n=len(X[0]); B[m]=dict(v=np.float32(X[0]),n=np.float32(X[1]),u=np.zeros((n,2),np.float32),k=np.float32(X[2]),g=np.full(n,5,np.uint8))
pickle.dump(B,open('bufory.pkl','wb')); print('liście',suma[0],'łodygi',suma[1])
# --- kępy trawy: tylko tam, gdzie naprawdę jest półka ---
K=[]
def kep(x,y,z,s,tol=.35):
    a=ze(W(x,y+.5,z),[0,-1,0],1.)
    if a and a[1][1]>.8 and abs(a[0][1]-y)<tol: K.append([round(float(v),2) for v in(a[0][0]+12.5,a[0][1],-a[0][2],s)])
for c in range(16): u,t=L()*25,L(); [kep(u+(L()-.5)*1.5,68.4,-.15-L()*.5,.16+.24*L()) if t<.5 else kep(-.15-L()*.5,68.4,u*.86+(L()-.5)*1.5,.16+.24*L()) for _ in range(5)]
for c in range(9): u=8+L()*9; [kep(u+(L()-.5)*1.3,4.5,-.3-L()*2.8,.14+.2*L()) for _ in range(6)]
for q in PL:
    if q['r']=='s' and q['s'] in 'RG' and not q['ubyt'].is_empty:
        for a,nn in S2.brzegi(q['zos'],q['ubyt'],2.6,L):
            if L()<.55: p=pkt(q['mapa'],*(a-nn*(.25+.5*L())),0); kep(p[0],p[1],p[2],.16+.22*L())
json.dump(K,open('kepy.json','w')); print('kępy',len(K))
