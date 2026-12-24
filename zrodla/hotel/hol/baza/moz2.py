# MOZAIKA 2: rysunek z płaszczyzn (barwa + mapa obszarów), potem kafelki po konturach, przycinane na granicach obszarów; drobniejsze w szczegółach
import numpy as np, colorsys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt, label
W,H=1840,570; SK=200; CX,CY=4.6,.50   # 9,2 x 2,85 m, 200 px na metr
hx=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)])
A=np.zeros((H,W,3)); I=np.zeros((H,W),int); roz=np.full((H,W),11.5)   # barwa, obszary, bok kafelka
def gl(P,n=2):   # wygładzenie obrysu (Chaikin)
    P=np.array(P,float)
    for _ in range(n): Q=np.roll(P,-1,0); P=np.stack([.75*P+.25*Q,.25*P+.75*Q],1).reshape(-1,2)
    return P
def mk(P): m=Image.new('1',(W,H)); ImageDraw.Draw(m).polygon([(float(x)*SK,H-float(y)*SK) for x,y in P],fill=1); return np.asarray(m)
rys=np.zeros((H,W),bool)
def kl_(m,k): rys[m]=1; A[m]=hx(k); I[m]=int(k,16)+1000
def q(P,k,n=0,w=None):
    m=mk(gl(P,n) if n else P); m=m if w is None else m&w; kl_(m,k); return m
def drobne(x0,y0,x1,y1,t): roz[max(0,int(H-y1*SK)):max(0,int(H-y0*SK)),max(0,int(x0*SK)):int(x1*SK)]=t
yy,xx=np.mgrid[0:H,0:W]; Xm=xx/SK; Ym=(H-yy)/SK; X=Xm-CX; Y=Ym-CY; r=np.hypot(X,Y); a=np.degrees(np.arctan2(Y,X))
# NIEBO: promienie; co drugi promień ma progi barwy przesunięte
pr=np.floor(a/7.5).astype(int)%2; pal=[['d9c79c','c4aa79'],['bbb58f','a5a17a'],['93a39a','80948f'],['6e888a','5e7a80'],['52696b','475f62']]
ti=np.clip((r-.55)/.72,0,3.999); i_=ti.astype(int); fr=(ti-i_)[...,None]; PA=np.array([[hx(c) for c in w] for w in pal])   # barwa przechodzi płynnie z kafelka na kafelek
A[:]=PA[i_,pr]*(1-fr)+PA[i_+1,pr]*fr; I[:]=10+pr
# ŁĄKA: jedno pole; zagony łagodnie zbiegają się ku słońcu, przy horyzoncie bledną
hz=.50+.022*(Xm-CX)**2*np.where(Xm<CX,.62,.70); d=hz-Ym; laka=d>=0
u=X/(np.maximum(d,0)+.20); par=np.floor(u/.62+.5).astype(int)%2; k=np.clip(d/.45,0,1)[...,None]; bl=np.exp(-(X/1.7)**2-(d/.22)**2)[...,None]
A[laka]=((1-k)*hx('7d8050')+k*hx('5f663c')+np.where(par,1,-1)[...,None]*(2.5+4*k)*np.array([1,.95,.6])+bl*np.array([30,20,2]))[laka]; I[laka]=(30+par)[laka]
# ELEKTROWNIA
BO,BOd,BOj='7c3026','552019','9a4334'
def chlodnia(x,y,w,h):
    f=lambda t:w*(.5-.17*np.sin(np.pi*min(1,t*1.08)*.62)); T=np.linspace(0,1,14); L=lambda c:[(x+c*2*f(t),y+h*t) for t in T]
    for c0,c1,k in ((-.5,-.30,'dfd3b2'),(-.30,-.08,'cbbd98'),(-.08,.14,'ada488'),(.14,.33,'8f8a75'),(.33,.5,'75756a')): q(L(c0)+L(c1)[::-1],k)
    e=f(1); b=f(0)
    for i in range(7): c=-.46+i*.145; q([(x+c*2*b,y),(x+(c+.05)*2*b,y+.10),(x+(c+.10)*2*b,y)],'4a5048')   # skośne słupy u podstawy
    q([(x-e-.015,y+h+.02),(x+.2*2*e,y+h+.02),(x+.2*2*e,y+h-.075),(x-e-.015,y+h-.075)],BO); q([(x+.2*2*e,y+h+.02),(x+e+.015,y+h+.02),(x+e+.015,y+h-.075),(x+.2*2*e,y+h-.075)],BOd)
def para(x,y,L):
    el=lambda cx,cy,a_,b_:[(cx+np.cos(f)*a_,cy+np.sin(f)*b_) for f in np.linspace(0,2*np.pi,24)]
    for k,s,ox,oy in (('a9aa9a',1,0,0),('c9c4ab',.84,-.035,.02),('e6ddc2',.60,-.075,.045)):
        for dx,dy,rr in L: q(el(x+dx+ox*rr/.2,y+dy+oy*rr/.2,rr*1.15*s,rr*.78*s),k)
drobne(7.2,.55,9.2,2.85,10)
para(7.78,2.0,[(-.05,.08,.13),(.06,.18,.17),(.24,.28,.20),(.42,.42,.23),(.66,.50,.25),(.92,.60,.22)]); para(8.72,1.82,[(-.04,.07,.12),(.07,.17,.16),(.24,.27,.19),(.42,.38,.20)])
chlodnia(8.72,.74,.84,1.10); chlodnia(7.78,.62,.96,1.40)
drobne(5.62,.46,7.28,2.30,8)
kx=7.10; w=lambda y:.095-.018*(y-.58)/1.6   # komin w pasy: jasna i ciemna połowa
for i in range(8):
    y0,y1=.58+i*.20,.78+i*.20; c=(('dccfab','a89b7c'),(BOj,'652a20'))[i%2]; q([(kx-w(y0),y0),(kx-w(y1),y1),(kx,y1),(kx,y0)],c[0]); q([(kx,y0),(kx,y1),(kx+w(y1),y1),(kx+w(y0),y0)],c[1])
rx,rw,ry=6.60,.31,1.30; ko=lambda t0,t1:[(rx+np.cos(t)*rw,ry+np.sin(t)*rw*.92) for t in np.linspace(t0,t1,10)]   # reaktor z kopułą
q([(rx-rw,.6),(rx-rw,ry),(rx+.02,ry),(rx+.02,.6)],'d9d0b4'); q([(rx+.02,.6),(rx+.02,ry),(rx+rw,ry),(rx+rw,.6)],'756f5b')
q([(rx+.02,ry)]+ko(np.pi/2,np.pi),'e4dcc2'); q([(rx+.02,ry)]+ko(np.pi/2,0),'8d866e')
q([(rx-rw-.02,ry+.01),(rx+.02,ry+.01),(rx+.02,ry-.085),(rx-rw-.02,ry-.085)],BOj); q([(rx+.02,ry+.01),(rx+rw+.02,ry+.01),(rx+rw+.02,ry-.085),(rx+.02,ry-.085)],'652a20')
q([(6.80,.54),(6.80,.86),(7.00,.86),(7.00,.54)],'a89b7c'); q([(7.00,.54),(7.00,.86),(7.24,.86),(7.24,.54)],'6f6a58')   # budynek pomocniczy
hb,ht=.51,1.00; q([(5.70,hb),(5.70,ht),(5.98,ht),(5.98,hb)],'e4dcc2'); q([(5.98,hb),(5.98,ht),(6.90,ht),(6.90,hb)],'b09a6e')   # hala turbin
q([(5.68,ht-.01),(5.68,ht+.085),(5.98,ht+.085),(5.98,ht-.01)],BOj); q([(5.98,ht-.01),(5.98,ht+.085),(6.92,ht+.085),(6.92,ht-.01)],'652a20')
q([(5.79,hb),(5.79,.76),(5.90,.76),(5.90,hb)],'34474d')
for i in range(5): x=6.055+i*.17; q([(x,.67),(x,.89),(x+.095,.89),(x+.095,.67)],'34474d'); q([(x,.80),(x,.89),(x+.095,.89),(x+.095,.80)],'7f979a')
# NASZ HOTEL pośrodku, przed blaskiem słońca; światło z lewej: trzy tony betonu, brudnoniebieskie szkło
B1,B2,B3,SZ,SZj='efe5c8','b9ab87','6d654f','34505a','7d9ea3'
drobne(4.24,.44,5.30,2.80,5.5); pr_=lambda x0,x1,y0,y1,k:q([(x0,y0),(x0,y1),(x1,y1),(x1,y0)],k)
pr_(4.315,4.375,.50,2.60,B3); pr_(4.29,4.42,2.56,2.75,B2); pr_(4.375,4.42,2.56,2.75,B3)   # węższa skorupa z tyłu i wieżyczka z ośmiokątnym otworem
q([(4.355+np.cos(t)*.034,2.675+np.sin(t)*.034) for t in np.arange(8)*np.pi/4+np.pi/8],SZ)
pr_(4.775,4.845,.50,1.95,B3); pr_(4.37,4.775,.49,2.60,B2); pr_(4.37,4.455,.49,2.60,B1)   # trzon
# nadwieszenie z prawej: żebra, skośny pas szkła, spód w cieniu
x0,x1=4.775,5.235; q([(x0,1.76),(x0,2.10),(x1,2.56),(x1,2.35),(4.93,2.00),(4.845,1.84),(4.845,1.76)],B3)
q([(x0,2.02),(x0,2.55),(x1,2.55),(x1,2.48)],SZ); sk=lambda x:2.02+(x-x0)
for i in range(7): x=x0+.012+i*.062; q([(x,sk(x)),(x,2.55),(x+.030,2.55),(x+.030,sk(x+.030))],B1 if i%2==0 else 'd6c9a5')
q([(x0,1.955),(x0,2.03),(x1,2.49),(x1,2.415)],SZj); q([(x0,1.915),(x0,1.96),(x1,2.42),(x1,2.375)],B2); pr_(x0,x1+.01,2.535,2.60,B1)
# okna po bokach
for i in range(9): y=.80+i*.092; pr_(4.398,4.438,y,y+.050,SZ); pr_(4.700,4.740,y,y+.050,SZ)
# żebra pod i nad wykuszami
for y0,y1,s in ((.86,1.66,.045),(2.12,2.54,0)):
    for i in range(4): x=4.490+i*.044; pr_(x,x+.024,y0+i*s,y1,B1); (pr_(x+.024,x+.044,y0+(i+1)*s,y1,SZ) if i<3 else pr_(x+.024,x+.040,y0+i*s,y1,B3))
pr_(4.465,4.675,2.52,2.635,B1); pr_(4.615,4.675,2.52,2.635,B2); pr_(4.465,4.675,2.505,2.525,B3)
# osiem zaokrąglonych wykuszy
for i in range(8):
    y=1.69+i*.060; pr_(4.480,4.660,y,y+.060,SZ); pr_(4.480,4.535,y,y+.060,SZj)
    q([(4.468,y-.002),(4.468,y+.026),(4.610,y+.026),(4.610,y-.010),(4.50,y-.010)],B1); q([(4.610,y-.010),(4.610,y+.026),(4.674,y+.026),(4.674,y-.002),(4.65,y-.010)],B3)
pr_(4.345,4.775,1.605,1.672,B1); pr_(4.775,4.865,1.605,1.672,B3); pr_(4.36,4.775,1.588,1.606,B3)   # pas obiegający budynek
# portal
pr_(4.475,4.665,.49,.70,B3); pr_(4.535,4.605,.49,.65,BO); pr_(4.475,4.500,.49,.70,B1); pr_(4.640,4.665,.49,.70,B2); pr_(4.450,4.690,.69,.735,B1); pr_(4.44,4.70,.468,.495,B2)
# ZBOŻE: proste, kanciaste kłosy
def klos(x,y,h,kat,s=1):
    t=np.radians(kat); x1,y1=x+np.sin(t)*h,y+np.cos(t)*h
    q([(x-.014,y),(x1-.012,y1),(x1+.012,y1),(x+.014,y)],'a08447'); g=lambda L:[(x1+(a*np.cos(t)+b*np.sin(t))*s,y1+(-a*np.sin(t)+b*np.cos(t))*s) for a,b in L]
    for a_,b_ in ((-.13,.52),(0,.58),(.13,.52)): q(g([(a_*.3-.010,.28),(a_,b_),(a_*.3+.012,.28)]),'d3b56a')
    for i in range(4):   # ziarna odstają na boki, więc brzeg kłosa jest ząbkowany
        o=i*.082; z=1-.10*i
        for zn,k in ((-1,('b88f42','9f7a36')),(1,('ecd592','cfae60'))): q(g([(0,o-.03),(zn*.070*z,o+.025),(zn*.108*z,o+.125),(zn*.040*z,o+.085),(0,o+.065)]),k[i%2])
    q(g([(0,.29),(-.034,.35),(0,.43)]),'b88f42'); q(g([(0,.29),(.034,.35),(0,.43)]),'ecd592')
# LUDZIE: rzuty manekinów 3D z t2/lud3.py (prawdziwa budowa ciała, płaski cień w 3 tonach)
from scipy.ndimage import uniform_filter
LU=np.load('t2/ludzie.npz')
def ludzik(kod,i,x,y):
    B=LU[f'{kod}{i}']; k=float(LU[f'k{i}']); h,w=B.shape; u=((Xm-x)/k+.75)*400; v=h-((Ym-y)/k+.2)*400; ok=(u>=0)&(u<w-1)&(v>=0)&(v<h-1); K=np.zeros((H,W),int); K[ok]=B[v[ok].astype(int),u[ok].astype(int)]
    ys,xs=np.where(K>0); s=(slice(max(0,ys.min()-3),ys.max()+4),slice(max(0,xs.min()-3),xs.max()+4)); Q=K[s]; un=np.unique(Q)   # wygładzenie: barwa większości w oknie 3x3; oko, brew i usta zostają
    m=np.argmax([uniform_filter((Q==c).astype(float),3) for c in un],0); gl_=np.isin(Q,[int(c,16) for c in ('2b2924','9c4f3b')]); K[s]=np.where(gl_,Q,un[m]); m=K>0; rys[m]=1; I[m]=K[m]+1000; A[m]=np.stack([K>>16&255,K>>8&255,K&255],-1)[m]
drobne(.0,.0,3.7,2.85,7.5); LX=((.55,.09,1.15),(1.25,.11,1.07),(2.02,.07,1.20),(2.74,.10,1.04))
for (x,y,k),(hx_,hy) in zip(LX,((.20,1.64),(.08,1.58),(.08,1.62),(.08,1.60))): drobne(x+(hx_-.24)*k,y+(hy-.17)*k,x+(hx_+.12)*k,y+(hy+.17)*k,5.2)
x,y,k=LX[2]; drobne(x+.20*k,y+1.80*k,x+.50*k,y+2.12*k,5.2); x,y,k=LX[3]; drobne(x+.38*k,y+1.50*k,x+.75*k,y+1.90*k,5.2)
for i,(x,y,k) in enumerate(LX):
    ludzik('a',i,x,y)
    if i==1:   # naręcze zboża: przed tułowiem, za bliższą ręką
        drobne(x+.05,y+.6,x+.75,y+1.85,6)
        for a_ in range(4): q([(x+.165+a_*.03,y+1.10),(x+.195+a_*.03,y+1.10),(x+.125+a_*.05,y+.74+.02*(a_%2)),(x+.085+a_*.05,y+.74+.02*(a_%2))],('a08447','d6b96c')[a_%2])
        for xk,h,kt in ((.19,.33,6),(.225,.30,24),(.25,.23,46)): klos(x+xk,y+1.08,h,kt,.80)
        ludzik('r',i,x,y)
# zboże na pierwszym planie w prawym rogu i niżej po lewej
drobne(7.95,0,9.2,1.5,6.5)
for x,h,kt,s in ((8.96,.74,5,1.15),(8.58,.70,-5,1.1),(8.24,.46,-10,1.05),(8.77,.52,2,1.15),(9.12,.42,6,1.15),(8.42,.34,-5,1.1),(8.62,.22,-2,1.15),(8.92,.20,4,1.15),(8.13,.12,-10,1.0)): klos(x,-.02,h,kt,s)
drobne(0,0,.40,.95,6.5)
for x,h,kt,s in ((.07,.36,-3,1.05),(.21,.20,5,1.0),(.08,.04,-3,1.0)): klos(x,-.02,h,kt,s)
# KAFELKI
roz[edt(~rys)>9]=11.5
Image.fromarray(np.clip(A,0,255).astype('uint8')).save('t2/moz-rys.png')
img=A; reg=np.unique(I,return_inverse=True)[1].reshape(H,W); e=np.zeros((H,W),bool); e[:,1:]|=reg[:,1:]!=reg[:,:-1]; e[1:]|=reg[1:]!=reg[:-1]
dist=edt(~e); gy,gx=np.gradient(G(dist,2.5)); kat=.5*np.arctan2(G(2*gx*gy,4),G(gx*gx-gy*gy,4))
rng=np.random.default_rng(3); P=[]
for T in np.unique(roz):
    nx,ny=int(W/T),int(H/T); p=np.stack(np.meshgrid((np.arange(nx)+.5)*W/nx,(np.arange(ny)+.5)*H/ny),-1).reshape(-1,2); p+=rng.uniform(-.2,.2,p.shape)*T; c=np.clip(p.astype(int),0,[W-1,H-1]); P.append(p[roz[c[:,1],c[:,0]]==T])
P=np.concatenate(P); M=len(P)
def licz(P):
    D=np.full((H,W),1e9); L=np.zeros((H,W),int); ci=np.clip(P.round().astype(int),0,[W-1,H-1]); th=kat[ci[:,1],ci[:,0]]; t=roz[ci[:,1],ci[:,0]]
    for i in range(M):
        K=int(t[i]*1.05)+2; cx,cy=ci[i]; y0,y1,x0,x1=max(0,cy-K),min(H,cy+K+1),max(0,cx-K),min(W,cx+K+1); X=np.arange(x0,x1)[None]-P[i,0]; Y=np.arange(y0,y1)[:,None]-P[i,1]; c,s=np.cos(th[i]),np.sin(th[i]); d=np.maximum(abs(X*c+Y*s),abs(-X*s+Y*c))/t[i]; S=D[y0:y1,x0:x1]; m=d<S; S[m]=d[m]; L[y0:y1,x0:x1][m]=i
    return L
w=np.where(dist<1.6,.03,1.0)
for it in range(9): L=licz(P); n=np.bincount(L.ravel(),w.ravel(),M)+1e-6; P=np.stack([np.bincount(L.ravel(),(w*xx).ravel(),M)/n,np.bincount(L.ravel(),(w*yy).ravel(),M)/n],1)
L=licz(P)
# przycięcie do obszarów; okruchy wchłania sąsiad z tego samego obszaru
NR=reg.max()+1; ids,S=np.unique(L*NR+reg,return_inverse=True); S=S.reshape(H,W); ar=np.bincount(S.ravel()); tw=roz[np.clip(P[ids//NR,1].astype(int),0,H-1),np.clip(P[ids//NR,0].astype(int),0,W-1)]**2
zle=ar<.35*tw; out=S.copy()
for R in range(NR):
    m=reg==R; lb,n=label(m); ok=m&~zle[S]; ma=np.zeros(n+1,bool); ma[np.unique(lb[ok])]=1
    if ok.any(): ix=edt(~ok,return_distances=False,return_indices=True); z=m&~ok&ma[lb]; out[z]=S[ix[0][z],ix[1][z]]
S=np.unique(out,return_inverse=True)[1].reshape(H,W); n=np.bincount(S.ravel()); N=len(n)
kol=np.stack([np.bincount(S.ravel(),img[...,k].ravel())/n for k in range(3)],1); sila=np.where(np.bincount(S.ravel(),roz.ravel())/n<10.5,.6,1)[:,None]
roza=np.zeros(N,bool)
kol=kol*(1+rng.normal(0,.065,(N,1))*sila)*(1+rng.normal(0,.018,(N,1))*np.array([1,.25,-1])*sila)
def bez_fioletu(C,m):   # poza różową dłonią żadnych odcieni 230–345 stopni
    z=(C[...,2]>C[...,1])&(C[...,0]>C[...,1]-1)&~m; C=C.copy(); C[...,2]=np.where(z,C[...,1]*.97,C[...,2]); return C
kol=bez_fioletu(kol,roza); o=kol[S]
br=np.zeros((H,W),bool); br[:,1:]|=S[:,1:]!=S[:,:-1]; br[1:]|=S[1:]!=S[:-1]; f=edt(~br); sz=np.where(roz<10.5,roz/16,roz/13); fg=np.clip((f-.6*sz)/(1.5*sz),0,1)[...,None]; gora=np.roll(f,-2,0)-np.roll(f,2,0)
o=o*(1+.05*np.clip(gora,-1.5,1.5)[...,None]); mi=np.where(roz<10.5,.55,.3)[...,None]; fu=np.array([74,70,60])*(1-mi)+mi*o; o=o*fg+fu*(1-fg)
wy=lambda A:np.asarray(Image.fromarray(np.clip(A,0,255).astype('uint8')).resize((1024,320),Image.LANCZOS)).astype(float)
o=wy(o); mr=wy(np.repeat(roza[S][...,None]*255.,3,2))[...,0]>20; o=bez_fioletu(o,mr); Image.fromarray(np.clip(o,0,255).astype('uint8')).save('t2/mozaika.png')
hs=np.array([colorsys.rgb_to_hsv(*c) for c in (o.reshape(-1,3)/255)]); v=(hs[:,0]*360>230)&(hs[:,0]*360<345)&(hs[:,1]>.05); print(N,'fiolet poza dłonią:',int((v&~mr.ravel()).sum()),'dłoń px:',int(v.sum()))
a=Image.open('t2/mozaika.png'); a.resize((480,150),Image.LANCZOS).save('t2/_480.png'); a.crop((20,60,390,315)).resize((1480,1020),Image.LANCZOS).save('t2/_l2.png'); a.crop((0,0,420,320)).resize((1260,960),Image.LANCZOS).save('t2/_l.png'); a.crop((410,0,690,300)).resize((1120,1200),Image.LANCZOS).save('t2/_h.png'); a.crop((600,20,1024,320)).resize((1272,900),Image.LANCZOS).save('t2/_p.png')
