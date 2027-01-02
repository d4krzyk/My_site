# powierzchnie pozostałych pokoi hotelu; ta sama droga co w tex_hol.py: materiał w 1024 px, potem styl()
from tex_wspolne import *
import sys
N=1024; y,x=siatka(N); CO=sys.argv[1:]; ma=lambda n:not CO or n in CO
def fuga(out,d,w,b,sila=.8): return mix(out,c(b),sila*np.exp(-(np.maximum(d-w*.5,0)/(w*.45))**2))
def plytki(nazwa,jas,cie,fug,pw,ph,w,zyl=0,s0=0,poly=.05,rozrz=.35,bok=512):
    "glazura i gres na mijankę: każda płytka ma trochę inny odcień, miękko zaokrągloną krawędź i delikatne chmurki szkliwa"
    r,k,d,dx,dy=cegielka(N,pw,ph); q=np.random.default_rng(s0+5); T=q.uniform(-1,1,(64,64)); t=T[r,k]; ch=fbm(N,60,s0+1); out=mix(c(cie),c(jas),.55+rozrz*.5*t+.10*ch); out*=(1+.012*szum(N,1.6,s0+3))[...,None]
    e=np.exp(-((d-w*1.4)/(w*.8))**2); out*=(1+poly*e*np.where((dy>ph/2)|(dx<pw*.12),1,-.9))[...,None]; out=fuga(out,d,w,fug); zap(styl(out,bok,10,.45,.35,s0),nazwa)
if ma('plytki'): plytki('plytki','d9d3bf','c3bba4','8f8875',128,128,4.2,s0=10)
if ma('plytki-zielone'): plytki('plytki-zielone','5a7a68','3f5c4e','2c3a33',128,128,4.2,s0=30,rozrz=.6)
if ma('gres'): plytki('gres','7d7466','625a4e','3f3a33',128,128,3.6,s0=50,rozrz=.5,poly=.03)
if ma('lastryko-plyty'):
    # płyty lastrykowe 40 cm: drobny tłuczeń marmuru w cemencie, na przemian jaśniejsze i ciemniejsze
    r,k,d,_,_=cegielka(N,256,256); q=np.random.default_rng(3); M=2600; px,py=q.uniform(0,N,M),q.uniform(0,N,M); from scipy.spatial import cKDTree
    P=np.concatenate([np.stack([px+i*N,py+j*N],1) for i in (-1,0,1) for j in (-1,0,1)]); D,I=cKDTree(P).query(np.stack([x+szum(N,5,1)*1.6,y+szum(N,5,2)*1.6],-1),k=2); id_=I[...,0]%M; R=q.uniform(3.5,11,M)[id_]; ziarno=gl(0,1.6,np.minimum(R-D[...,0],(D[...,1]-D[...,0])*.8)); pal=np.array([c(h) for h in ('b9b3a0','8d897c','6f6d64','a89a84','54564f','7c4a43')]); kol=pal[q.choice(6,M,p=[.30,.25,.15,.17,.08,.05])]*q.uniform(.9,1.08,(M,1))
    for n,(a,b) in {'lastryko-plyty':('8a867a','757268')}.items():
        ce=np.where(((r+k)%2)[...,None]>0,c(a),c(b))*(1+.02*fbm(N,40,8))[...,None]; out=ce*(1-ziarno[...,None]*.85)+kol[id_]*ziarno[...,None]*.85*np.where(((r+k)%2)[...,None]>0,1.04,.92); zap(styl(fuga(out,d,3.6,'3d3c38'),512,11,.35,.30,8),n)
def sloje(s,nitka=1.0):
    w=G(np.random.default_rng(s).normal(size=(N,N)),(nitka,46)); w/=w.std(); g=G(np.random.default_rng(s+1).normal(size=(N,N)),(5,150)); g/=g.std(); p=G(np.random.default_rng(s+2).normal(size=(N,N)),(.8,7)); p/=p.std(); return .10*w+.13*g,gl(1.8,2.7,p)
if ma('parkiet'):
    # mozaika parkietowa: kwadraty 20 cm z pięciu klepek, układane na przemian wzdłuż i w poprzek
    Q=128; K=Q/5; r=(y//Q).astype(int); k=(x//Q).astype(int); pion=(r+k)%2>0; w=np.where(pion,x%Q,y%Q); n=np.minimum(w//K,4).astype(int); q=np.random.default_rng(6); T=q.uniform(-1,1,(8,8,5))[r,k,n]; a,p=sloje(200); a2,p2=a.T,p.T; a=np.where(pion,a2,a); p=np.where(pion,p2,p)
    out=mix(c('6a452a'),c('976a42'),.50+.26*T+a); out*=(1-.14*p)[...,None]; d1=np.minimum(w%K,K-w%K); d2=np.minimum(np.minimum(x%Q,Q-x%Q),np.minimum(y%Q,Q-y%Q)); out*=(1-.30*np.exp(-(np.maximum(d1-.6,0)/1.2)**2)-.26*np.exp(-(np.maximum(d2-.8,0)/1.5)**2))[...,None]; zap(styl(out,512,11,.40,.30,9),'parkiet')
if ma('jodelka'):
    # klepka 8 x 40 cm w jodełkę: rząd w prawo, rząd w lewo; kafel 1,6 m = 8 słupków po 20 cm
    U=128; pas=N/20; k=(x//U).astype(int); xx=x%U; zn=np.where(k%2,1,-1); t=(y+zn*(xx-U/2))%N; n=(t//pas).astype(int); q=np.random.default_rng(16); T=q.uniform(-1,1,(8,21))[k,n]; f,p=sloje(260); wi=(t%N,xx*1.41); X=(xx*1.41+k*331+n*97)%N; Y=(t*1.0+k*53)%N; a=map_coordinates(f,[Y,X],order=1,mode='grid-wrap'); p=map_coordinates(p,[Y,X],order=1,mode='grid-wrap')
    out=mix(c('6a452a'),c('976a42'),.50+.24*T+a+.05*zn); out*=(1-.14*p)[...,None]; d1=np.minimum(t%pas,pas-t%pas)*.71; d2=np.minimum(xx,U-xx); d=np.minimum(d1,d2); out*=(1-.36*np.exp(-(np.maximum(d-.6,0)/1.3)**2))[...,None]; zap(styl(out,512,11,.40,.30,10),'jodelka')
if ma('deski-sosna'):
    # sauna i łaty: jasne świerkowe deski 10 cm na pióro, pionowo, z nielicznymi sękami
    K=N/12; k=(x//K).astype(int); xx=x%K; q=np.random.default_rng(26); T=q.uniform(-1,1,12)[k]; f,p=sloje(300,1.4); a=f.T; rng=fbm(N,170,310,2)*7; luk=((xx-K*q.uniform(.2,.8,12)[k])**2/60+rng+((y+q.uniform(0,N,12)[k])%N-N/2)**2/9000)%7/7; sl=np.where(luk<.8,(luk/.8)**2,(1-luk)/.2); se=np.zeros((N,N)); 
    for i in range(9): sx=(q.integers(12)+q.uniform(.3,.7))*K; sy=q.uniform(0,N); se+=np.exp(-((np.hypot(x-sx,((y-sy+N/2)%N-N/2)/1.5)/8)**2))
    out=mix(c('c6a476'),c('9a7449'),.34+.20*(sl-.4)+.14*T+a*.7+.55*se); d=np.minimum(xx,K-xx); out*=(1-.42*np.exp(-(np.maximum(d-1,0)/2)**2))[...,None]; zap(styl(out,512,11,.42,.35,11),'deski-sosna')
if ma('tapeta'):
    # bryt 60 cm: przygaszony geometryczny raport 20 cm z lat 70. (zaokrąglone romby), papierowa faktura; dwa bliskie odcienie, bez złota
    U=N/3; a=((x%U)/U-.5)*2; b=((y%U)/U-.5)*2; e=np.abs(a)**1.5+np.abs(b)**1.5; pi_=gl(-.05,.05,np.minimum(.94-e,e-.70)); sr=gl(-.05,.05,.30-e); na=((x+U/2)%U/U-.5)*2,((y+U/2)%U/U-.5)*2; e2=np.abs(na[0])**1.5+np.abs(na[1])**1.5; sr2=gl(-.05,.05,.24-e2)
    out=np.ones((N,N,3))*c('b8ad93'); out=mix(out,c('97957d'),pi_*.75); out=mix(out,c('8d7f68'),sr*.65); out=mix(out,c('a59c84'),sr2*.8); out*=(1+.018*szum(N,1.4,60,.4)+.015*fbm(N,120,61))[...,None]; d=np.minimum(x,N-x); out*=(1-.06*np.exp(-(d/2.5)**2))[...,None]; zap(styl(out,512,9,.40,.30,12),'tapeta')
if ma('tynk'):
    # gładki tynk malowany na ciepły biały: ślady pacy, bez spoin
    a=fbm(N,130,71,.8); b=szum(N,9,72,.35); out=mix(c('b9b2a0'),c('d3cdbb'),.55+.18*a+.05*b)*(1+.009*szum(N,1.5,73))[...,None]; zap(styl(out,512,9,.45,.40,13),'tynk')
if ma('wykladzina') or ma('wykladzina-gladka'):
    run=szum(N,1.7,80)*.55+szum(N,4,81)*.35+fbm(N,130,82)*.35
    zap(styl(mix(c('26352c'),c('3c5344'),.5+.17*run),512,9,.35,.25,14),'wykladzina-gladka')
    # korytarze i pokoje: raport 40 cm, na przemian ułożone łuki (wachlarze) w bordo
    U=N/4; r=np.floor(y/(U/2)).astype(int); a=((x+np.where(r%2,U/2,0))%U-U/2)/(U/2); b=1-(y%(U/2))/(U/2); d=np.hypot(a,b); a2=((x+np.where(r%2,0,U/2))%U-U/2)/(U/2); d2=np.hypot(a2,b+1); D=np.where(d<1,d,d2); kr=gl(-.03,.03,np.minimum(.97-D,D-.84))+gl(-.03,.03,np.minimum(.60-D,D-.50))+gl(-.03,.03,.22-D)
    out=mix(c('4a1b22'),c('5f282c'),.5+.17*run); out=mix(out,c('8c6d56')*(1+.05*run)[...,None],kr*.62); out=mix(out,c('2f3a33'),gl(-.03,.03,np.minimum(.40-D,D-.32))*.6); zap(styl(out,512,10,.35,.30,15),'wykladzina')
if ma('kaseton'):
    # sufit podwieszony: płyty 60 cm w białym rastrze, na mijankę, drobne wgłębienia akustyczne
    r,k,d,dx,dy=cegielka(N,512,512); q=np.random.default_rng(9); out=mix(c('b5b0a1'),c('cbc6b6'),.55+.10*fbm(N,90,91)); 
    for _ in range(1500): px,py=q.uniform(0,N,2); rr=q.uniform(1.4,3); yy0,xx0=int(py),int(px); s=np.s_[max(0,yy0-8):yy0+9,max(0,xx0-8):xx0+9]; dd=np.hypot(x[s]-px,y[s]-py); out[s]*=(1-.20*np.exp(-(dd/rr)**2))[...,None]
    out=fuga(out,d,7,'8d897c',.75); out*=(1+.05*np.exp(-((d-9)/3)**2))[...,None]; zap(styl(out,512,9,.45,.35,16),'kaseton')
