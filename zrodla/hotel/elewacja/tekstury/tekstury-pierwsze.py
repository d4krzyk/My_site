# Tekstury elewacji hotelu. Uruchom z S/bl/elewacja: ../v/bin/python tekstury.py [nazwa ...]  -> t/*.png
# Ta sama metoda i barwy co holu (../tex.py): miękkie szumy, mieszanie dwóch bliskich barw, rysowane fugi. Bez światła i cieni rzucanych.
import numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as G
os.makedirs('t',exist_ok=True)
c=lambda h:np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return np.array(a)*(1-t)+np.array(b)*t
def sz(h,w,sy,sx,seed):                       # szum bezszwowy, odchylenie 1
    a=G(np.random.default_rng(seed).normal(size=(h,w)),(sy,sx),mode='wrap'); return (a-a.mean())/a.std()
def fbm(h,w,sy,sx,seed): return sz(h,w,sy,sx,seed)*.6+sz(h,w,sy/2,sx/2,seed+1)*.32+sz(h,w,sy/4,sx/4,seed+2)*.18
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def zap(a,p): Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save('t/'+p+'.png',optimize=True); print(p,a.shape)
def siatka(h,w): return np.mgrid[0:h,0:w].astype(float)+.5
def pedzel(h,w,seed,ile,dl,gr,pion=False):    # szerokie, miękkie pociągnięcia pędzla; bezszwowe
    r=np.random.default_rng(seed); im=Image.new('L',(w*3,h*3),128); D=ImageDraw.Draw(im)
    for _ in range(ile):
        x,y=r.uniform(w,2*w),r.uniform(h,2*h); l=r.uniform(.4,1)*dl; g=max(1,int(r.uniform(.5,1)*gr)); v=int(128+r.normal()*46); k=r.normal()*.12
        d=(k*l,l) if pion else (l,k*l)
        for ox in (-w,0,w):
            for oy in (-h,0,h): D.line([(x+ox,y+oy),(x+ox+d[0]*.5,y+oy+d[1]*.5+r.normal()),(x+ox+d[0],y+oy+d[1])],fill=v,width=g)
    a=np.asarray(im,float)[h:2*h,w:2*w]; a=G(a,gr*.16,mode='wrap'); return (a-a.mean())/(a.std()+1e-6)

BC,BJ=c('8b887f'),c('c0bbad')                # beton: ciemniejszy i jaśniejszy koniec (hol: 8f8c80–aca897)
def betonowa(h,w,ppm,seed,pion=.5):           # wspólna faktura betonu; ppm = piksele na metr
    b=fbm(h,w,ppm*.62,ppm*.75,seed); m=fbm(h,w,ppm*.17,ppm*.21,seed+5); s=fbm(h,w,ppm*.9,ppm*.05,seed+9); p=pedzel(h,w,seed+11,int(h*w/ppm**2*9),ppm*1.1,ppm*.24); z=sz(h,w,.75,.75,seed+12)
    t=.54+.150*b+.062*m+.060*pion*s+.028*p; o=mix(BC,BJ,t)*(1+.014*z)[...,None]
    o*=np.stack([1+.006*m,1+.002*m,1-.007*m],-1)      # ciepłe i chłodne plamy
    r=np.random.default_rng(seed+20); im=Image.new('L',(w*4,h*4),0); D=ImageDraw.Draw(im)
    for _ in range(int(h*w/ppm**2*16)):               # pory po pęcherzykach powietrza, w luźnych gromadach
        x,y=r.uniform(0,w*4),r.uniform(0,h*4)
        if b[int(y/4)%h,int(x/4)%w]<r.uniform(-1.2,1.2): continue
        q=r.uniform(1.6,4.6); D.ellipse((x-q,y-q*.8,x+q,y+q*.8),fill=int(r.uniform(70,190)))
    o*=(1-.30*np.asarray(im.resize((w,h),Image.LANCZOS),float)/255)[...,None]; return o

# 1. PŁYTY 1024x1024: atlas 3 kolumny x 2 rzędy. Kolumny 384, 384, 256 px; rząd 512 px = 3,6 m. Fuga biegnie po każdej krawędzi pola.
KOLW=[(0,384,3.3),(384,768,3.3),(768,1024,2.2)]
def plyta(pw,ph,wm,hm,seed,otw,ton):
    o=betonowa(ph,pw,ph/hm,seed)*ton; y,x=siatka(ph,pw); X=x/pw*wm; Y=(ph-y)/ph*hm     # Y od dołu, metry
    dx=np.minimum(X,wm-X); dy=np.minimum(Y,hm-Y); d=np.minimum(dx,dy); fal=.012*sz(ph,pw,3,3,seed+40)
    o*=(1+.055*np.exp(-((d-.055-fal*.6)/.028)**2))[...,None]                             # wytarty, jaśniejszy brzeg płyty
    o*=(1-.030*np.exp(-((d-.13)/.12)**2)*(.6+1.1*sz(ph,pw,26,22,seed+41)).clip(0,2.6))[...,None]  # zaciek mleczka przy brzegu
    o*=(1-.50*np.exp(-(d/.019)**4))[...,None]                                            # fuga: po 2 cm z każdej strony
    o*=(1-.05*gl(.75,0,Y)+.03*gl(2.9,3.6,Y))[...,None]                                   # dół każdego podniesienia trochę ciemniejszy
    for hx,hy in otw:                                                                    # otwory po ściągach: stożek 5 cm, korek cofnięty
        q=np.hypot(X-hx,Y-hy); o*=(1-.44*np.exp(-(q/.026)**4)-.10*np.exp(-(q/.06)**2))[...,None]; o*=(1+.10*np.exp(-((q-.043)/.010)**2)*(Y<hy))[...,None]
        dl=.38+.3*((hx*7+hy*3+seed)%1); o*=(1-.075*np.exp(-((X-hx-.01*np.sin(Y*9))/.022)**2)*gl(hy-dl,hy,Y)*(Y<hy))[...,None]
    return o
def plyty():
    A=np.zeros((1024,1024,3)); pel=lambda w:[(a,b) for a in (w*.23,w*.77) for b in (.9,2.7)]; dol=lambda w:[(w*.23,.5),(w*.77,.5)]
    for r,otw in ((0,pel),(1,dol)):
        for k,(a,b,wm) in enumerate(KOLW): A[r*512:r*512+512,a:b]=plyta(b-a,512,wm,3.6,300+r*50+k*17,otw(wm),[[1.0,1.025,.985],[1.012,.99,1.015]][r][k])
    zap(A,'plyty')
# 2. BETON gładki, prefabrykat, 512 = 3,6 m; fuga robocza na v=0 (dolna i górna krawędź kafla)
def beton():
    n=512; o=betonowa(n,n,n/3.6,700,.8)*1.05; y,x=siatka(n,n); d=np.minimum(y,n-y)/n*3.6
    o*=(1-.46*np.exp(-(d/.013)**4)+.05*np.exp(-((d-.045)/.022)**2)-.05*np.exp(-((d-.14)/.10)**2))[...,None]; zap(o,'beton')
# 3. DESKI: odcisk szalunku, 512 = 3,6 m, deski wzdłuż u, różnej szerokości; u=0 to przerwa robocza (wszystkie deski kończą się razem)
def deski():
    n=512; r=np.random.default_rng(21); w=r.uniform(.115,.175,40); w=w[:np.searchsorted(np.cumsum(w),3.6)]; w=w/w.sum()*n; k=np.r_[0,np.cumsum(w)]; y,x=siatka(n,n); o=np.zeros((n,n,3)); g=fbm(n,n,1.7,46,801); gr=sz(n,n,.8,20,805); b=fbm(n,n,70,90,811); st0=0
    for i in range(len(w)):
        m=(y>=k[i])&(y<k[i+1]); q=np.random.default_rng(900+i); e=(y-k[i]); f=(k[i+1]-y); of=int(q.integers(0,n)); G1=np.roll(g,of,1); t=q.normal()*.62
        st=(st0+q.uniform(.22,.62)*n)%n; st0=st; t2=np.where((x<st),0,q.normal()*.42); d=np.abs(x-st)
        sek=np.clip(.52+.105*G1+.030*np.roll(gr,of,1)+.115*np.clip(t+t2,-1.7,1.7)+.085*b,0,1); col=mix(c('827e73'),c('bab4a4'),sek)
        q0=q.uniform(.5,1); col=col*(1-.27*q0*np.exp(-(e/1.0)**2)+.13*np.exp(-((e-2.4)/1.1)**2)-.10*np.exp(-(f/1.4)**2)-.26*np.exp(-(d/1.0)**2)+.05*np.exp(-((d-2.6)/1.2)**2))[...,None]
        for _ in range(q.integers(0,3)):              # sęki: małe, miękkie oczka
            sx,sy=q.uniform(20,n-20),(k[i]+k[i+1])/2+q.normal()*2; rr=np.hypot((x-sx)/2.0,y-sy); col=col*(1-.12*np.exp(-(rr/1.7)**2)+.035*np.exp(-((rr-3.4)/1)**2))[...,None]
        o[m]=col[m]
    d=np.minimum(x,n-x)/n*3.6; o*=(1-.42*np.exp(-(d/.014)**4)+.05*np.exp(-((d-.05)/.025)**2)-.06*np.exp(-((d-.2)/.15)**2))[...,None]; zap(o,'deski')
# 4. KAMIEŃ przy wejściu: piaskowiec z holu, wypłukany deszczem; 512 = 3,6 m; płyty 1,2 x 0,9 m, co drugi rząd przesunięty o 0,6
def kamien():
    n=512; y,x=siatka(n,n); X=x/n*3.6; Y=(n-y)/n*3.6; o=np.zeros((n,n,3)); b=fbm(n,n,20,60,411); m2=fbm(n,n,9,14,417); zi=sz(n,n,.8,.9,415); fal=fbm(n,n,44,60,418)
    for r in range(4):
        for k in range(3):
            x0=k*1.2+(.6 if r%2 else 0); m=(np.floor(Y/.9)==r)&(((X-x0)%3.6)<1.2); q=np.random.default_rng(440+r*7+k); of,t=q.uniform(0,99),np.clip(q.normal()*.55,-.95,.95); sk=q.normal()*.10
            u=Y*11+X*sk*8+fal*1.0+of; war=np.sin(u*1.9)*.5+np.sin(u*.83+1.7+fal*1.3)*.6
            t0=np.clip(.52+.13*b+.055*m2+.075*war+.17*t,0,1); col=mix(c('94826a'),c('c9b798'),t0)*(1+.012*zi)[...,None]*(1+.006*t,1,1-.020*t); o[m]=col[m]
    rz=np.floor(Y/.9).astype(int); dy=np.minimum(Y%.9,.9-Y%.9); dx=(X-np.where(rz%2,.6,0))%1.2; dx=np.minimum(dx,1.2-dx); d=np.minimum(dx,dy)
    o*=(1-.40*np.exp(-(d/.0085)**4)-.055*np.exp(-(d/.05)**2)+.045*np.exp(-((d-.026)/.012)**2))[...,None]; zap(o,'kamien')
# 5. TARAS: płyty z płukanego kruszywa 60x60 cm, 512 = 3,6 m; schody, podest wejścia, dach, rampa
def taras():
    n=512; y,x=siatka(n,n); X=x/n*3.6; Y=(n-y)/n*3.6; r=np.random.default_rng(51); b=fbm(n,n,40,50,511); i=(X//.6).astype(int); j=(Y//.6).astype(int); T=r.normal(size=(6,6)); o=mix(c('6f6e68'),c('928f85'),.5+.12*b+.13*np.clip(T[j,i],-1.6,1.6))
    im=Image.new('RGBA',(n*3,n*3),(0,0,0,0)); D=ImageDraw.Draw(im); K=['a9a598','57585a','b9b3a2','7b7266','4a4c4e','8e8a80','a39a88']
    for _ in range(11000):
        a,e=r.uniform(0,n*3,2); s=r.uniform(1.6,4.4); f0=r.uniform(0,6.3); P=[(a+np.cos(f)*s*r.uniform(.65,1),e+np.sin(f)*s*r.uniform(.65,1)) for f in f0+np.linspace(0,6.28,6)[:-1]]; h=K[r.integers(0,7)]
        for ox in (-n*3,0,n*3):
            for oy in (-n*3,0,n*3):
                if -9<a+ox<n*3+9 and -9<e+oy<n*3+9: D.polygon([(p+ox,q+oy) for p,q in P],fill=tuple(int(h[z:z+2],16) for z in (0,2,4))+(170,))
    a=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255; o=o*(1-a[...,3:]*.62)+a[...,:3]*a[...,3:]*.62
    d=np.minimum(np.minimum(X%.6,.6-X%.6),np.minimum(Y%.6,.6-Y%.6)); o*=(1-.42*np.exp(-(d/.010)**4)+.05*np.exp(-((d-.026)/.012)**2)-.05*np.exp(-(d/.06)**2))[...,None]; zap(o,'taras')
# 6. ZMIENNOŚĆ 512x512: kafel 28,8 x 57,6 m. R: odcienie, G: ślady deszczu, B: pole progowe dla przyszłych zniszczeń. 0,5 = bez zmian
def zmiennosc():
    n=512; y,x=siatka(n,n); a=fbm(n,n,34,58,601)*.75+fbm(n,n,11,20,611)*.45; R=.5+.17*a+.03*sz(n,n,2,3,617)
    s=fbm(n,n,70,3.4,621)*.62+fbm(n,n,26,1.5,631)*.42; w=gl(-.9,1.4,fbm(n,n,38,48,641)); g=.52-.30*np.clip(s,-.5,2.4)*w+.05*sz(n,n,60,2,651); B=.5+.2*(fbm(n,n,16,18,661)*.7+fbm(n,n,4,5,671)*.5)
    zap(np.stack([R,np.clip(g,.24,.70),B],-1),'zmiennosc')
# 7. OKNA 1024x1024: gotowe skrzydła z ramą, szybą i zasłonami; bez podziałów (tylko drzwi balkonowe mają słupek przy skrzydle)
RAMA=c('4a4e4e')
def szyba(h,w,seed,jas=1.0):                  # szkło: ciemne wnętrze, u góry odbite kremowe niebo; szerokie, miękkie smugi chmur
    y,x=siatka(h,w); v=1-y/h; a=fbm(h,w,h*.16,w*.45,seed); t=.12+.50*gl(.15,1.05,v+.10*a)+.07*a; o=mix(c('2b3436'),c('8d9a98'),t*jas); p=(x/w+(1-v)*.55); o+= (.030*gl(.42,.50,p)*gl(.80,.70,p)+.018*gl(.88,.92,p)*gl(1.06,1.0,p))[...,None]; return o
def zaslona(o,x0,x1,y0,y1,barwa,seed,fald=.11,kr=.86,ppm=170,skos=0,fala=1.):  # materiał z fałdami za szybą, od x0 do x1 (piksele), y od góry
    h,w=o.shape[:2]; y,x=siatka(h,w); r=np.random.default_rng(seed); xb=x1+skos*(y/h)**1.5; fb=fala*(1.8*np.sin(y/h*4+seed)+.8*np.sin(y/h*9+seed*2)); m=(gl(x0-1.5,x0+1.5,x+fb) if x0>8 else 1.)*(gl(xb+1.5,xb-1.5,x+fb) if x1<w-8 else 1.)*gl(y0-1,y0+1,y)*gl(y1+1,y1-1,y); f=(x-x0)/max(8,xb.mean()-x0) if 0 else x/(ppm*fald)
    f=f+.35*sz(h,w,h*.6,w*.05,seed)+.2*np.sin(y/h*2+seed); s=np.sin(f*6.283); t=.52+.22*s+.13*np.sin(f*2.7*6.283+1)+.05*sz(h,w,h*.4,2,seed+3); B=mix(c(barwa)*.62,c(barwa)*1.10,t); B=B*(1-.22*gl(0,h*.12,h*.12-y))[...,None]
    q=(m*kr)[...,None]; return o*(1-q)+(B*.88+o*.16)*q
def rama(o,wm,gr=.068,slup=()):               # rama na brzegu; słupki [ułamek szerokości]
    h,w=o.shape[:2]; y,x=siatka(h,w); X=x/w*wm; Y=y/h*(wm*h/w); H=wm*h/w; d=np.minimum(np.minimum(X,wm-X),np.minimum(Y,H-Y))
    for s in slup: d=np.minimum(d,np.abs(X-s*wm)-.0) if 0 else d
    m=gl(gr+.006,gr-.006,d)
    for s in slup: m=np.maximum(m,gl(.040,.030,np.abs(X-s*wm)))
    R=RAMA*(1+.02*sz(h,w,14,14,5)[...,None]); R=R*(1-.35*np.exp(-(d/.010)**2)+.24*np.exp(-((d-gr*.55)/.009)**2))[...,None]
    rr=(.05+.27*gl(.25,1.05,1-y/h+.13*fbm(h,w,h*.14,w*.4,77+h+w)))[...,None]; o=o*(1-rr)+c('a3afac')*rr*.92
    cien=1-.30*np.exp(-(np.clip(d-gr,0,9)/.030)**2)*(1-m); return o*cien[...,None]*(1-m[...,None])+R*m[...,None]
KS,ZB,BO='d2ccb9','3a4d43','5c2e31'           # kość słoniowa, zieleń butelkowa, bordo (z palety holu)
OKNA={ # nazwa: (x,y,w,h) w pikselach od lewego górnego rogu
 'n0':(0,0,256,320),'n1':(256,0,256,320),'n2':(512,0,256,320),'n3':(768,0,256,320),
 's0':(0,320,341,272),'s1':(341,320,342,272),'s2':(683,320,341,272),
 'z0':(0,592,104,432),'z1':(104,592,104,432),'b0':(208,592,324,432),'b1':(532,592,324,432),'k0':(856,592,168,432)}
def okna():
    A=np.zeros((1024,1024,3))
    def daj(k,wm,f,slup=()):
        x,y,w,h=OKNA[k]; o=szyba(h,w,sum(map(ord,k))*3); A[y:y+h,x:x+w]=rama(f(o,w,h),wm,slup=slup)
    daj('n0',1.5,lambda o,w,h:zaslona(o,0,w,0,h,KS,11,.10,.62))
    daj('n1',1.5,lambda o,w,h:zaslona(zaslona(zaslona(o,w*.2,w*.8,0,h,KS,12,.09,.34),0,w*.27,0,h,ZB,13,.085,.95),w*.75,w,0,h,ZB,14,.085,.95))
    def zal(o,w,h):                           # żaluzja opuszczona do 45%
        y,x=siatka(h,w); s=y%8.0; L=c('b9b6a8')*(.80+.28*gl(0,5,s)-.40*np.exp(-((s-7.2)/.8)**2))[...,None]; m=gl(h*.46+1,h*.46-1,y)*.92; L=np.where(((y>h*.445)&(y<h*.46))[...,None],c('8f8d82'),L); return o*(1-m[...,None])+L*m[...,None]
    daj('n2',1.5,zal)
    daj('n3',1.5,lambda o,w,h:zaslona(zaslona(o,0,w*.20,0,h,KS,16,.07,.86),w*.86,w,0,h,KS,17,.07,.86))
    daj('s0',3.0,lambda o,w,h:zaslona(zaslona(zaslona(o,0,w,0,h,KS,21,.17,.52,113),0,w*.13,0,h,BO,22,.10,.95,113),w*.87,w,0,h,BO,23,.10,.95,113))
    daj('s1',3.0,lambda o,w,h:zaslona(zaslona(o,0,w*.15,0,h,KS,24,.10,.86,113),w*.80,w,0,h,KS,25,.10,.86,113))
    daj('s2',3.0,lambda o,w,h:zaslona(zaslona(o,w*.42,w,0,h,KS,26,.17,.55,113),0,w*.17,0,h,ZB,27,.10,.95,113))
    daj('z0',.76,lambda o,w,h:zaslona(o,0,w,0,h,KS,31,.13,.58,138)); daj('z1',.76,lambda o,w,h:zaslona(o,0,w*.36,0,h,ZB,32,.10,.95,138))
    daj('b0',2.35,lambda o,w,h:zaslona(zaslona(o,w*.42,w,0,h,KS,33,.14,.55,138),w*.86,w,0,h,BO,34,.10,.95,138),slup=(.40,)); daj('b1',2.35,lambda o,w,h:zaslona(zaslona(o,0,w*.15,0,h,KS,35,.10,.86,138),w*.85,w,0,h,KS,36,.10,.86,138),slup=(.40,))
    daj('k0',1.3,lambda o,w,h:o); zap(A,'okna')
# 8. SZKŁO 512x512, bezszwowe w u. Górna połowa: wielkie, gładkie szyby (wysunięcie, przedsionek); dolna: szyba wykusza, 4 pola po 128 px, każde od słupka do słupka. Bez ram.
def szklo():
    A=np.zeros((512,512,3)); y,x=siatka(256,512)
    for k in (0,1):
        a=fbm(256,512,34,80,50+k*9); v=1-y/256; o=mix(c('2c3638'),c('93a09d'),(.14+.50*gl(.05,1.05,v+.14*a)+.06*a))
        if k:
            for x0,w,b,kr in ((0,30,KS,.84),(224,32,KS,.84),(258,124,KS,.42),(256,24,ZB,.95),(384,24,KS,.84),(488,24,KS,.84)): o=zaslona(o,x0,x0+w,0,256,b,int(70+x0),.24,kr,51,fala=.45)
            rr=(.05+.22*gl(.25,1.05,1-y/256+.10*a))[...,None]; o=o*(1-rr)+c('a3afac')*rr*.92
        A[k*256:k*256+256]=o
    zap(A,'szklo')
# 9. DETALE 512x512: 4 pola 256: kratka, drzwi techniczne, wrota dostaw, metale
def detale():
    A=np.zeros((512,512,3)); y,x=siatka(256,256); q=lambda s:1+.03*sz(256,256,20,30,s)[...,None]+.012*sz(256,256,.8,3,s+1)[...,None]
    s=(y-12)%23.2; L=c('6b6f6d')*(.52+.62*gl(1,14,s)-.62*gl(15.5,18.5,s))[...,None]; d=np.minimum(np.minimum(x,256-x),np.minimum(y,256-y)); m=gl(13,12,d)[...,None]; A[:256,:256]=L*(1-m)*q(1)+m*c('5b605f')*(1-.3*np.exp(-(d/1.6)**2)-.35*np.exp(-((d-12)/1.4)**2))[...,None]
    def skrz(o,x0,x1,y0,y1,b):                # skrzydło drzwi: płaskie, z rantem i dwoma przetłoczeniami
        dd=np.minimum(np.minimum(x-x0,x1-x),np.minimum(y-y0,y1-y)); m=(dd>0)[...,None]; F=c(b)*q(3)*(1-.40*np.exp(-(dd/1.4)**2)+.10*np.exp(-((dd-3.4)/1.3)**2))[...,None]
        for a,e in ((.10,.44),(.53,.90)):
            yy0,yy1=y0+(y1-y0)*a,y0+(y1-y0)*e; p=np.minimum(np.minimum(x-x0-(x1-x0)*.16,x1-(x1-x0)*.16-x),np.minimum(y-yy0,yy1-y)); F*=(1-.22*np.exp(-(p/1.5)**2)+.09*np.exp(-((p-3)/1.4)**2))[...,None]
        return np.where(m,F,o)
    z=np.ones((256,256,3))*c('4a4e4e')*(1-.3*np.exp(-(d/2)**2))[...,None]
    o=skrz(z,14,242,9,256,'3f5146'); k=np.exp(-(np.hypot((x-216)/3,(y-134)/12))**4)[...,None]; A[:256,256:]=o*(1-k)+c('a9aca8')*k
    o=skrz(skrz(z,10,127,8,256,'3f5146'),129,246,8,256,'3f5146'); 
    for kx in (116,140): k=np.exp(-(np.hypot((x-kx)/2.6,(y-134)/18))**4)[...,None]; o=o*(1-k)+c('a9aca8')*k
    m=gl(222,224,y)[...,None]; A[256:,:256]=o*(1-m)+m*c('8e918d')*(1-.25*np.exp(-((y-223)/1.4)**2))[...,None]*q(9)
    for i,b in enumerate(['4a4e4e','a3a6a2','3f5146','8b2f33']): yy,xx=divmod(i,2); A[256+yy*128:384+yy*128,256+xx*128:384+xx*128]=(c(b)*q(12+i))[:128,:128]
    A[384:,384:]=(c('c9c4b4')*q(18))[:128,:128]; zap(A,'detale')
# 10. BASEN: płytki 10 cm, 256 = 1,2 m
def basen():
    n=256; y,x=siatka(n,n); p=n/12; r=np.random.default_rng(91); T=r.normal(size=(12,12)); i=(x//p).astype(int); j=(y//p).astype(int); o=mix(c('76999a'),c('adc4be'),.55+.13*T[j,i]+.06*fbm(n,n,30,30,92)); d=np.minimum(np.minimum(x%p,p-x%p),np.minimum(y%p,p-y%p)); o*=(1+.05*np.exp(-((d-3)/1.2)**2))[...,None]; m=np.exp(-(d/.95)**4)[...,None]; zap(o*(1-m)+c('ccd2c8')*m,'basen')
# 11. ZACIEKI 512x256: nakładki mnożone (biel = nic). Góra: pas 7,2 x 1,8 m pod gzymsy, bezszwowy w u. Dół: 3 pola pod parapety, ok. 1,0 m w dół
def zacieki():
    A=np.ones((256,512)); y,x=siatka(128,512); r=np.random.default_rng(95); s=np.zeros((128,512))
    for _ in range(46):
        x0,w,l,k=r.uniform(0,512),r.uniform(1.5,8),r.uniform(20,118),r.uniform(.05,.17); d=(x-x0+256)%512-256+1.2*np.sin(y/19+x0); s=np.maximum(s,k*np.exp(-(d/w)**2)*(1-gl(l*.25,l,y)))
    A[:128]=1-s*(1+.25*sz(128,512,3,2,96))-.05*np.exp(-(y/9)**2)
    for k in range(3):
        w=170; y2,x2=siatka(128,w); s=np.zeros((128,w)); q=np.random.default_rng(97+k)
        P=[(10+q.uniform(0,5),q.uniform(3,5),q.uniform(80,118),.20),(w-11-q.uniform(0,5),q.uniform(3,5),q.uniform(70,112),.18)]+[(q.uniform(18,w-18),q.uniform(1.5,7),q.uniform(25,80),q.uniform(.04,.10)) for _ in range(8)]
        for x0,g,l,a in P: s=np.maximum(s,a*np.exp(-((x2-x0-1.1*np.sin(y2/17+x0))/g)**2)*(1-gl(l*.2,l,y2)))
        s+=.04*np.exp(-(y2/6)**2)*gl(3,9,np.minimum(x2,w-x2)); s*=gl(0,5,np.minimum(x2,w-x2)); A[128:,1+k*170:1+k*170+w]=1-s*(1+.2*sz(128,w,3,2,98+k))
    A[118:129]=np.maximum(A[118:129],gl(116,124,np.arange(118,129))[:,None]*1.0) ; A[-6:]=1; a=np.clip(A,0,1)[...,None]; zap(np.concatenate([1-(1-a)*.90,1-(1-a)*.95,a],-1),'zacieki')
F=[plyty,beton,deski,kamien,taras,zmiennosc,okna,szklo,detale,basen,zacieki]
if __name__=='__main__':
    for f in F:
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
