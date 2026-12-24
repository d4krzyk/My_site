# BIAŁA: beton malowany złamaną bielą; żwirek i odcisk desek tylko reliefem, bez różnic barwy.
# KOPIA ../../surowa/tekstury.py z poprawkami (2026-12-24): spokojniejszy piaskowiec, deski jak beton, żwirek z zaokrąglonych kamyków. Oryginał projektanta bez zmian.
# „Surowa” elewacja: trzy materiały (ciepły szary beton, brąz anodowany, piaskowiec przy wejściu), styl wczesnego PS2 i Dreamcasta:
# małe tekstury, mało odcieni, miękkie malowane plamy, czytelne kształty. Nazwy i układ atlasów (UV 0–1) jak w ../t, tylko mniej pikseli.
# ../../v/bin/python tekstury.py [nazwa ...] -> t/*.png. Funkcje mają te same nazwy i argumenty co w ../tekstury.py (plyta, betonowa, szyba, zaslona, rama), więc można podmienić import.
import os,sys; KS_=os.path.dirname(os.path.abspath(__file__))+'/'
import importlib.util,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G
_cw=os.getcwd(); os.chdir(KS_); _sp=importlib.util.spec_from_file_location('tekstury_baza',KS_+'../../tekstury.py'); T=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(T); os.chdir(_cw)
mix,sz,fbm,gl,siatka=T.mix,T.sz,T.fbm,T.gl,T.siatka; c0=T.c
def zap(a,p): Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(KS_+'t/'+p+'.png',optimize=True); q=a.reshape(-1,a.shape[-1]); print(p,a.shape,(q.mean(0)*255).round(),'odch.',(q.std(0)*255).round(1))
def mniej(a,k): h,w=a.shape[:2]; return a.reshape(h//k,k,w//k,k,-1).mean((1,3))
BET=np.array([230,228,222])/255; ZWIR=np.array([223,221,215])/255; BRAZ='4a392c'
def plamy(h,w,ppm,seed,sila=.03,n=4):  # malowane, szerokie plamy w kilku bliskich odcieniach o miękkich brzegach
    b=fbm(h,w,ppm*.45,ppm*.6,seed); return 1+sila*(np.round(b*n/3)/n*3*.6+b*.4)
def betonowa(h,w,ppm,seed,pion=.5): return BET*plamy(h,w,ppm,seed,.022)[...,None]
KAM=[('887d72',4),('978c80',5),('a99e91',5),('b8ad9f',4),('a08d78',2)]
def zwir(h,w,ppm,seed,zawin=True):    # płukany beton: drobne, zaokrąglone kamyki ok. 4–5 cm (3–4 piksele), ułożone równo obok siebie, każdy z miękkim brzegiem; mały kontrast, żeby z daleka był spokojny
    S=4; r=np.random.default_rng(seed); H,W=h*S,w*S; o=np.full((H,W),-.95); b=np.full((H,W),9.); PT=[]; kom={}; dm=2.75      # losowo, ale nigdy bliżej niż 2,75 piksela: bez siatki i bez zlepionych plamek
    for _ in range(int(w*h*1.1)):
        X,Y=r.uniform(0,w),r.uniform(0,h); i,j=int(X/3),int(Y/3); nx,ny=int(np.ceil(w/3)),int(np.ceil(h/3))
        if all(min(abs(X-u),w-abs(X-u))**2+min(abs(Y-v),h-abs(Y-v))**2>=dm*dm for a in (-1,0,1,-2,2) for c in (-1,0,1,-2,2) for u,v in kom.get(((i+a)%nx,(j+c)%ny),())): kom.setdefault((i,j),[]).append((X,Y)); PT.append((X*S,Y*S))
    if 1:
        for X,Y in PT:
            a=r.uniform(1.15,2.05)*S; e=r.uniform(.72,1.); f=r.uniform(0,3.14); t=r.choice([-.55,-.15,.2,.55,.9]); c_,s_=np.cos(f),np.sin(f); R_=int(a+3)
            ys=(np.arange(int(Y)-R_,int(Y)+R_+1))%H; xs=(np.arange(int(X)-R_,int(X)+R_+1))%W; dy,dx=np.mgrid[-R_:R_+1,-R_:R_+1]; d=np.hypot(dx*c_+dy*s_,(dy*c_-dx*s_)/e)/a; I=np.ix_(ys,xs); m=d<np.minimum(1,b[I]); v=t+.35*(1-d*d)-.15; o[I]=np.where(m,v,o[I]); b[I]=np.where(m,d,b[I])
    q=o.reshape(h,S,w,S).mean((1,3)); q=q-q.mean(); q=q-G(q,7,mode='wrap'); return ZWIR*(1+.040*q)[...,None]*plamy(h,w,ppm,seed+3,.012)[...,None]
RAMKA=.10
def plyta(pw,ph,wm,hm,seed,otw=(),ton=1.):    # żwirek w gładkiej ramce 10 cm przy fudze; bez otworów po ściągach
    y,x=siatka(ph,pw); p=ph/hm; X=x/pw*wm; Y=(ph-y)/ph*hm; d=np.minimum(np.minimum(X,wm-X),np.minimum(Y,hm-Y)); m=gl(RAMKA-.5/p,RAMKA+.5/p,d)[...,None]
    o=BET*1.035*plamy(ph,pw,p,seed,.015)[...,None]*(1-m)+zwir(ph,pw,p,seed+1,False)*m; o=o*(1-.12*np.exp(-((d-RAMKA)*p/.8)**2))[...,None]
    return o*(1-.30*np.exp(-(d*p/1.05)**4)+.04*np.exp(-((d*p-2.4)/1.)**2))[...,None]*(1+(ton-1)*.6)
def plyty():       # 512: rząd 256 px = 3,6 m; kolumny jak w ../t
    A=np.zeros((512,512,3))
    for r in (0,1):
        for k,(a,b,wm) in enumerate(T.KOLW): A[r*256:r*256+256,a//2:b//2]=plyta((b-a)//2,256,wm,3.6,1300+r*50+k*17,(),[[1.0,1.02,.985],[1.01,.99,1.012]][r][k])
    zap(A,'plyty')
def odcisk(w,h,ppm,seed,szer=.12,styki=0):    # odcisk desek (poziomo, wzdłuż u): każda deska to jeden spokojny odcień z miękką plamą, ciemna linia styku i jasny grzbiet
    N=round(h/ppm/szer); k=np.linspace(0,h,N+1); y,x=siatka(h,w); r=np.random.default_rng(seed); t=r.choice([-1.2,-.5,0,.5,1.1],N); o=np.ones((h,w)); g=sz(h,w,1.2,ppm*.30,seed+2)
    for j in range(N):
        M=(y>=np.floor(k[j]+.5))&(y<np.floor(k[j+1]+.5)); e=y-np.floor(k[j]+.5); v=1+.0095*t[j]+.005*np.round(np.roll(g,int(r.integers(0,w)),1)*1.5)/1.5
        if styki and j%styki==0: s0=r.uniform(.15,.85)*w; v=np.where(x>s0,v+.007*r.choice([-1,1]),v)*(1-.07*(np.abs(x-s0)<.6))
        v=v*np.where(e<1,.930,np.where(e<2,1.012,1.)); 
        if r.random()<.35: sx=r.uniform(8,w-8); v=v*(1-.028*np.exp(-(((x-sx)/1.7)**2+((y-(k[j]+k[j+1])/2)/1.2)**2)))
        o[M]=v[M]
    return BET*(o*plamy(h,w,ppm,seed+7,.018))[...,None]
def _fuga(o,d,p): return o*(1-.28*np.exp(-(d*p/1.05)**4)+.035*np.exp(-((d*p-2.4)/1.)**2))[...,None]
def beton():       # żebra, pasy, belki, wykusze: deski WZDŁUŻ v, fuga na v = 0; gladki = to samo bez fugi
    n=256; p=n/3.6; y,x=siatka(n,n); o=np.transpose(odcisk(n,n,p,700),(1,0,2))*1.03; zap(o,'gladki'); zap(_fuga(o,np.minimum(y,n-y)/p,p),'beton')
def deski():       # szyb, belki nadwieszenia: deski WZDŁUŻ u, przerwa robocza na u = 0; deski-w: do wejścia, bez przerwy, 2,4 x 1,2 m
    n=256; p=n/3.6; y,x=siatka(n,n); zap(_fuga(odcisk(n,n,p,820,styki=3),np.minimum(x,n-x)/p,p),'deski'); zap(odcisk(256,128,256/2.4,860,styki=2)*1.02,'deski-w')
def _plytki(o,d,p): return o*(1-.34*np.exp(-(d*p/.9)**4))[...,None]
def taras():
    n=256; p=n/3.6; y,x=siatka(n,n); X=x/p; Y=(n-y)/p; q=np.random.default_rng(51).normal(size=(6,6)).clip(-1.5,1.5); o=zwir(n,n,p,52)*np.array([.76,.755,.745])*(1+.03*q[(Y//.6).astype(int)%6,(X//.6).astype(int)%6])[...,None]; zap(_plytki(o,np.minimum(np.minimum(X%.6,.6-X%.6),np.minimum(Y%.6,.6-Y%.6)),p),'taras')
_BIEL=BET
def stopnie():     # układ jak ../wejscie/t/stopnie.png (UV bez zmian): podest 2 x (0,9x0,9), stopnice 2 x (0,9x0,36) z noskiem u dołu pola, podstopnice 2 x (0,9x0,15)
    n=256; p=n/1.8; y,x=siatka(n,n); X=x/p; o=zwir(n,n,p,61)*np.array([.80,.785,.755]); dx=np.minimum(X%.9,.9-X%.9); g=BET*np.array([.82,.805,.775])*plamy(n,n,p,63,.02)[...,None]
    for a,b,k in ((0,128,0),(128,179,1),(179,200.5,2),(200.5,256,3)):
        M=(y>=a)&(y<b); e,f=(y-a)/p,(b-y)/p
        if k==0: q=_plytki(o,np.minimum(dx,np.minimum(e,f)),p)
        elif k==1: q=np.where((f<.056)[...,None],g*1.04,o); q=q*np.where((f>.050)&(f<.060),.82,1)[...,None]; q=_plytki(q,dx,p)
        elif k==2: q=_plytki(g*.94,dx,p)*np.where(f*p<1,.86,1)[...,None]
        else: q=g
        o=np.where(M[...,None],q,o)
    zap(o,'stopnie')
def kamien():      # piaskowiec z holu: ta sama średnia barwa co ../wnetrza/t/piask.png; każda płyta ma jeden odcień i kilka miękkich warstw
    cel=np.asarray(Image.open(KS_+'../../../wnetrza/t/piask.png').convert('RGB'),float).reshape(-1,3).mean(0)/255
    sz_=cel.mean(); cel=np.array([206,197,180])/255      # jasny, spokojny piaskowiec, ledwo ciepły
    def rob(n,L,pw,ph,mij,seed):
        p=n/L; y,x=siatka(n,n); X=x/p; Y=(n-y)/p; rz=np.floor(Y/ph+1e-9).astype(int); XX=X-(pw/2)*(rz%2)*mij; ko=np.floor(XX/pw+1e-9).astype(int)%round(L/pw); r=np.random.default_rng(seed); t=r.choice([-1.2,-.5,.1,.6,1.2],(40,20))[rz,ko]; fa=r.uniform(0,40,(40,20))[rz,ko]; fal=fbm(n,n,p*.12,p*.35,seed+1)
        w=np.sin(Y*15+fal*1.1+fa); o=cel*(1+.032*t+.020*np.round(w*1.5)/1.5+.010*fal)[...,None]*np.stack([1+.006*t,np.ones_like(t),1-.012*t],-1); dx=np.minimum(XX%pw,pw-XX%pw); dy=np.minimum(Y%ph,ph-Y%ph); d=np.minimum(dx,dy)*p
        return o*(1-.30*np.exp(-(d/.9)**4)+.05*np.exp(-((d-2.1)/.9)**2))[...,None]
    zap(rob(256,3.6,1.2,.9,1,440),'kamien'); zap(rob(256,1.8,.9,.45,0,470),'kamien-w')
# ---- okna i szkło: brązowe, matowe ramy, lekko przydymione szyby (namalowany prosty gradient), stonowane zasłony
def cieplo(h,w,seed): y,x=siatka(h,w); return mix(c0('6d533c'),c0('d9bc90'),np.clip(1.05-1.0*np.hypot((x/w-.5)/.9,(y/h-.38)/.8),0,1))
SWIECI={sum(map(ord,k))*3 for k in ('n1','s2')}
def _szyba(h,w,seed,jas=1.): y,x=siatka(h,w); v=1-y/h; p=x/w+(1-v)*.55; return mix(c0('312923'),c0('918373'),(.10+.62*v)*jas+.07*gl(.40,.42,p)*gl(.72,.70,p))
def szyba(h,w,seed,jas=1.): return cieplo(h,w,seed) if seed in SWIECI else _szyba(h,w,seed,jas)
KS,ZB,BO='c6baa7','77705f','70504a'; RAMA=c0(BRAZ)
def zaslona(o,x0,x1,y0,y1,barwa,seed,fald=.11,kr=.86,ppm=170,skos=0,fala=1.): return T.zaslona(o,x0,x1,y0,y1,barwa,seed,max(fald*1.6,.16),kr,ppm,0,.4)      # szersze, prostsze fałdy
def rama(o,wm,gr=.068,slup=()):
    h,w=o.shape[:2]; y,x=siatka(h,w); X,H=x/w*wm,wm*h/w; Y=y/h*H; d=np.minimum(np.minimum(X,wm-X),np.minimum(Y,H-Y)); gr=max(gr,.075); m=gl(gr+.006,gr-.006,d)
    for s in slup: m=np.maximum(m,gl(.045,.033,np.abs(X-s*wm)))
    R=np.ones((h,w,3))*RAMA*(1-.35*gl(.022,.010,d)+.28*gl(.030,.036,d)*gl(.058,.050,d))[...,None]; rr=(.04+.16*(1-y/h))[...,None]; o=o*(1-rr)+c0('a89d90')*rr; ci=1-.28*gl(gr+.05,gr,d)*(1-m); return o*ci[...,None]*(1-m[...,None])+R*m[...,None]
_ZAM={'4a4e4e':BRAZ,'5b605f':'574435','6b6f6d':'66523f','3f5146':'5c4d3f','a9aca8':'a58e75','a3a6a2':'8f7c67','8b2f33':'70504a','8e918d':'8d857b','c9c4b4':'c6baa7','2c3638':'312923','93a09d':'918373','a3afac':'a89d90'}
def c(h): return c0(_ZAM.get(h,h))
def _baza(f):       # atlas według tego samego układu co ../t, ale z moimi barwami, szybami i ramami
    n=('c','szyba','rama','RAMA','KS','ZB','BO','zap','zaslona'); st=[getattr(T,k) for k in n]; org=T.zaslona; R={}
    def zs(*a,**k):
        T.zaslona=org; a=list(a); a[6:]=[a[6],max((a[7] if len(a)>7 else .11)*1.6,.16),*(a[8:] if len(a)>8 else [.86])]; q=org(*a); T.zaslona=zs; return q
    for k,v in zip(n,(c,szyba,rama,RAMA,KS,ZB,BO,lambda a,p:R.__setitem__(p,np.clip(a,0,1)),zs)): setattr(T,k,v)
    f(); [setattr(T,k,v) for k,v in zip(n,st)]; return R
OKNA=T.OKNA
def okna():        # 512
    A=_baza(T.okna)['okna']; zap(mniej(A,2),'okna'); E=np.zeros_like(A)
    for k,(x,y,w,h) in OKNA.items():
        if sum(map(ord,k))*3 in SWIECI: yy,xx=siatka(h,w); wm=3.0 if k[0]=='s' else 1.5; d=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy))/w*wm; E[y:y+h,x:x+w]=A[y:y+h,x:x+w]*gl(.075,.085,d)[...,None]
    zap(mniej(E,4),'okna-swiatlo')
def szklo():       # 256: v 0,5–1 wielka szyba, v 0–0,5 cztery pola wykusza; prosty, namalowany gradient bez chmur, u bezszwowe
    A=np.zeros((512,512,3)); y,x=siatka(256,512); v=1-y/256
    for k in (0,1):
        o=mix(c0('312923'),c0('918373'),.10+.62*v)
        if k:
            for x0,w,b,kr in ((0,30,KS,.84),(224,32,KS,.84),(258,124,KS,.5),(256,24,ZB,.95),(384,24,KS,.84),(488,24,KS,.84)): o=T.zaslona(o,x0,x0+w,0,256,b,70+x0,.32,kr,51,0,.3)
        A[k*256:k*256+256]=o
    zap(mniej(A,2),'szklo')
def detale(): zap(mniej(_baza(T.detale)['detale'],2),'detale')
def reszta():
    for m,k in (('basen',2),('zmiennosc',2),('zacieki',2)): zap(mniej(np.asarray(Image.open(KS_+('../../wejscie/hotel/t/' if m!='basen' else '../../t/')+m+'.png').convert('RGB'),float)/255,k),m)
W=[plyty,beton,deski,taras,stopnie,kamien,okna,szklo,detale,reszta]
if __name__=='__main__':
    for f in W:
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
