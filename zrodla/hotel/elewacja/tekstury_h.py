# Tekstury zewnętrza hotelu, wszystkie w jednej gęstości 1024/7,2 = 142,2 piksela na metr.  ../../v/bin/python tekstury_h.py [plyty|kafle|okna] -> t/*.png + pola.json
# Metoda i barwy z ../tekstury.py (projekt), rozjaśnione i kremowe jak w ../wejscie/hotel_tex.py (obowiązujący wygląd).
import sys,os,json; K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_+'..'); os.chdir(K_)
import numpy as np, importlib.util
# ZESTAW=krem (domyślnie) albo ZESTAW=surowa: te same pola i skale, barwy i funkcje rysujące z ../surowa/tekstury.py; wynik w zestawy/<nazwa>/
ZE=os.environ.get('ZESTAW','biala'); SU=ZE!='krem'; K=2 if SU else 1      # surowa: rysowana od razu w pikselach strony (71 na metr) i powielona 2x2, żeby po zmniejszeniu wróciła co do piksela
if SU: _q=importlib.util.spec_from_file_location('surowa',K_+'%s-tekstury/tekstury.py'%ZE); T=importlib.util.module_from_spec(_q); _q.loader.exec_module(T); os.chdir(K_)
else: import tekstury as T
os.makedirs('zestawy/'+ZE,exist_ok=True); x2=lambda a: a.repeat(K,0).repeat(K,1)
from PIL import Image
c,mix,gl,siatka,fbm,sz=T.c,T.mix,T.gl,T.siatka,T.fbm,T.sz
PPM=1024/7.2; px=lambda m:2*int(round(m*PPM/2))
def zap(a,p): Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save('zestawy/'+ZE+'/'+p+'.png',optimize=True); print(p,a.shape,'średnia',np.round(a.reshape(-1,3).mean(0),3))
KREM=np.array([.905,.880,.812])                  # średnia barwa jasnego betonu
def krem(a,sr=.50,cel=KREM,srednia=None):       # plamy słabsze o połowę, fugi i otwory zostają; średnia barwa wspólna dla wszystkich tekstur betonu
    s=srednia if srednia is not None else a.reshape(-1,3).mean(0); b=s+(a-s)*sr; ci=gl(.10,.26,s.mean()-a.mean(-1))[...,None]; b=b*(1-ci)+a*1.02*ci; return b*cel/s
# ---- PŁYTY 2048 x 1024: dwa rzędy po 3,6 m, każde pole ma swoją prawdziwą szerokość; fuga na każdej krawędzi pola
RZ=[[('a39',3.9,'P'),('a36',3.6,'P'),('b36',3.6,'W'),('a33',3.3,'W')],[('a30',2.99,'W'),('b30',2.99,'W'),('a24',2.4,'P'),('a21',2.1,'W'),('a17',1.7,'P'),('a13',1.3,'-')]]
def otwory(n,w,t): x=.62 if w>3.5 else .46 if w>2.95 else .50 if w>1.9 else .42; return [] if t=='-' else [(u,v) for u in (x,w-x) for v in ((.5,3.1) if t=='P' else (.5,))]
def plyty():
    A=np.ones((1024,2048,3))*.8; P={}
    for r,L in enumerate(RZ):
        x=0
        for k,(n,w,t) in enumerate(L):
            W=px(w); O=otwory(n,w,t); A[r*512:r*512+512,x:x+W]=x2(T.plyta(W//K,512//K,W/PPM,3.6,1300+r*70+k*19,() if SU else O,1. if not SU else 1+.02*((k%3)-1))); P[n]=dict(x=x,y=r*512,w=W,h=512,szer=W/PPM,typ=t,otw=O); x+=W
        print('rząd',x); assert x<=2048
    J['plyty']=P
    if SU: zap(A,'plyty'); return
    m=np.ones(A.shape[:2],bool); m[512:,x:]=False; s=A[m].mean(0); A=krem(A,.36,srednia=s); A[512:,x:]=KREM; zap(A,'plyty'); J['plyty']=P
# ---- KAFLE 512 = 3,6 m
def kafle():
    for q in ('wejscie-metal','wejscie-szyba'): Image.open('../surowa/t/%s.png'%q).save('zestawy/%s/%s.png'%(ZE,q))
    if not SU: [Image.open('surowa-tekstury/t/%s.png'%q).convert('RGB').save('zestawy/krem/%s.png'%q) for q in ('kamien-w','deski-w','stopnie')]
    if SU:      # kafle projektanta wprost; wielka szyba bezszwowa w obie strony (w jego pliku dolna połowa to pola wykusza)
        for q in ('beton','gladki','deski','taras','basen','kamien-w','deski-w','stopnie'): Image.open('%s-tekstury/t/%s.png'%(ZE,q)).convert('RGB').save('zestawy/%s/%s.png'%(ZE,q))
        zap(mix(c('343f43') if 0 else T.c0('312923'),T.c0('918373'),(.36+.05*fbm(256,256,30,60,50))),'szklo'); return
    n=512; y,x=siatka(n,n); o=T.betonowa(n,n,PPM,700,.8); s=o.reshape(-1,3).mean(0); g=krem(o,.40,srednia=s); zap(g,'gladki')
    d=np.minimum(y,n-y)/n*3.6; zap(g*(1-.46*np.exp(-(d/.013)**4)+.04*np.exp(-((d-.045)/.022)**2)-.03*np.exp(-((d-.14)/.10)**2))[...,None],'beton')
    T.zap=lambda a,p: R.__setitem__(p,np.clip(a,0,1)); R={}; T.deski(); T.taras(); T.basen()
    D=R['deski']; zap(krem(D,.72,cel=KREM*np.array([.90,.895,.895])),'deski')
    q=R['taras']; s=q.reshape(-1,3).mean(0); zap((s+(q-s)*.8)*1.16*np.array([1.02,1.0,.95]),'taras')
    # basen: płytki 10 cm, 256 = 1,8 m
    n=256; y,x=siatka(n,n); p=n/18; r=np.random.default_rng(91); L=r.normal(size=(18,18)); i=(x//p).astype(int); j=(y//p).astype(int); o=mix(c('7fa9a9'),c('b6d0c8'),.55+.13*L[j,i]+.06*fbm(n,n,30,30,92)); d=np.minimum(np.minimum(x%p,p-x%p),np.minimum(y%p,p-y%p)); m=np.exp(-(d/.75)**4)[...,None]; zap(o*(1-m*.8)+c('d8ddd2')*m*.8,'basen')
    # szklo: wielkie szyby (nadwieszenie, okna końcowe), bezszwowe w obie strony: ciemne wnętrze i miękkie odbicie chmur
    n=512; a=fbm(n,n,46,80,50); b=fbm(n,n,20,44,57); zap(mix(c('343f43'),c('93a2a2'),.36+.075*a+.03*b),'szklo')
# ---- OKNA 2048 x 2048: każde okno w prawdziwym rozmiarze; rama, szyba, zasłony
KS,ZB,BO='ebe3d0','3f5a4b','7a3238'; 
if SU: KS,ZB,BO=T.KS,T.ZB,T.BO
T.KS,T.ZB,T.BO=KS,ZB,BO
def cieplo(h,w,seed):    # rozświetlony pokój: miękka łuna lampy, bez kształtów i postaci
    if SU: return T.cieplo(h,w,seed)
    y,x=siatka(h,w); r=np.random.default_rng(seed); cx=r.uniform(.3,.7); d=((x/w-cx)/.55)**2+((y/h-.42)/.5)**2; return mix(c('80664c'),c('ecd9b4'),np.clip(.14+.78*np.exp(-d)+.05*fbm(h,w,h*.2,w*.4,seed),0,1))
def zas(o,a,b,barwa,seed,fald=.12,kr=.86): h,w=o.shape[:2]; return T.zaslona(o,w*a,w*b,0,h,barwa,seed,fald,kr,PPM/K)
def fir(o,s): return zas(o,0,1,KS,s,.10,.60)
def boki(o,s,B=KS,a=.18): return zas(zas(o,0,a,B,s,.09,.93),1-a,1,B,s+1,.09,.93)
def boki_f(o,s,B): return boki(zas(o,.1,.9,KS,s+5,.12,.45),s,B,.17)
def zaluzja(o,s):
    h,w=o.shape[:2]; y,x=siatka(h,w); y=y*K; h=h*K; q=y%7.0; L=c('cfcbbb')*(.82+.24*gl(0,4.5,q)-.34*np.exp(-((q-6.3)/.8)**2))[...,None]; k=h*.46; m=gl(k+1,k-1,y)[...,None]*.92; L=np.where(((y>k-4)&(y<k))[...,None],c('9b988c'),L); return o*(1-m)+L*m
def pol(o,s): return zas(zas(o,.45,1,KS,s,.13,.55),0,.16,KS,s+1,.09,.93)
def nic(o,s): return o
SW={}  # nazwa -> czy świeci
OK_=[('n0',1.5,1.9,fir,0),('n1',1.5,1.9,lambda o,s:boki_f(o,s,ZB),0),('n2',1.5,1.9,zaluzja,0),('n3',1.5,1.9,lambda o,s:boki(o,s),1),('n5',1.5,1.9,fir,1),
 ('m0',1.6,2.3,fir,0),('m1',1.6,2.3,lambda o,s:boki_f(o,s,BO),0),('m2',1.6,2.3,lambda o,s:boki(o,s),1),
 ('w0',2.2,1.9,lambda o,s:boki_f(o,s,BO),0),('w1',2.2,1.9,lambda o,s:boki(o,s,KS,.14),0),('w2',2.2,1.9,pol,0),('w3',2.2,1.9,lambda o,s:boki(o,s,KS,.14),1),
 ('s0',3.2,2.25,lambda o,s:boki_f(o,s,BO),0),('s1',3.2,2.25,lambda o,s:boki(o,s,KS,.13),1),('s2',3.2,2.25,pol,0),
 ('b0',2.07,3.05,pol,0),('b1',2.07,3.05,lambda o,s:boki(o,s,KS,.14),1),('b2',2.07,3.05,lambda o,s:boki_f(o,s,ZB),0),
 ('z0',.76,3.13,fir,0),('z1',.76,3.13,nic,0),('z2',.76,3.13,fir,1),('k0',1.3,3.34,nic,0),('t0',1.0,2.9,nic,0),
 ('d0',2.7,1.9,'plask',0),('d1',2.7,1.3,'plask',0),('d2',2.7,1.0,'plask',0)]
def okna():
    N=2048; ZAM={'b3b6b1':'8f7c67','4f7a48':'5d6f47','6f9a58':'7c8a58','466152':'574435','3c6440':'4b5c3d','8b8f8a':'8f7c67','6b706e':'66523f','2f3b3e':'312923','97a5a3':'918373','4b3d32':'4b3d32'} if SU else {}; c0_=T.c; c=lambda h:c0_(ZAM.get(h,h)) if h not in ZAM else T.c0(ZAM[h])
    A=np.zeros((N,N,3)); E=np.zeros((N,N,3)); P={}; kol=[]
    LK=json.load(open('luki.json')) if os.path.exists('luki.json') else [3.3]
    for i,l in enumerate(LK): kol+=[('q%d%d'%(i,k),l,2.05,k) for k in ((1,3) if i==0 else (1,3) if i==1 else (0,2,1)[1:])]
    kol+=[(n,w,h,(n,w,h,f,s)) for n,w,h,f,s in OK_]+[('kr0',2.2,.88,'kr'),('kr1',2.2,2.0,'kr'),('dr0',.98,2.22,'dr'),('dr1',1.54,2.28,'dw')]
    kol+=[('kol-'+n,.11,.11,'#'+h) for n,h in (('grafit','4a4e4e'),('stal','b3b6b1'),('zielen','4f7a48'),('zielen2','6f9a58'),('ziemia','4b3d32'),('drzwi','466152'),('ziel3','3c6440'))]
    kol.sort(key=lambda q:-q[2]); SKY=[0]*(N//2); wys=0
    for n,wm,hm,f in kol:
        w,h=px(wm),px(hm); g=2          # 1 px odstępu powielonego z brzegu
        W2=(w+2*g+1)//2; best=min((max(SKY[i:i+W2]),i) for i in range(0,N//2-W2+1)); wys=max(wys,best[0]+h+2*g); assert best[0]+h+2*g<=N,('atlas pełny',n); SKY[best[1]:best[1]+W2]=[best[0]+h+2*g]*W2; x0,y0=best[1]*2+g,best[0]+g; sw=0; s=sum(map(ord,n))*3; w0,h0=w,h; w,h=w//K,h//K; yy,xx=siatka(h,w)
        if isinstance(f,tuple):
            fn,sw=f[3],f[4]
            if fn=='plask':            # brzegi z zasłoną po 0,9 m, środek stały w poziomie: okna różnej szerokości bez rozciągania
                v=1-yy/h; o=mix(c('2f3b3e'),c('97a5a3'),.14+.50*gl(.15,1.05,v)); o=zas(zas(o,0,.13,KS,s,.09,.93),.87,1,KS,s+3,.09,.93); o=ram(o,wm,hm)
            else: o=cieplo(h,w,s) if sw else (T._szyba(h,w,s,1.) if SU else T.szyba(h,w,s,1.12)); o=ram(fn(o,s),wm,hm,.40 if n[0]=='b' else None)
        elif isinstance(f,int):        # ćwiartka szyby wykusza, od słupka do słupka, bez ramy bocznej; dół i góra z cienką ramą
            sw=f in(1,); o=cieplo(h,w,s) if sw else (T._szyba(h,w,s,1.) if SU else T.szyba(h,w,s,1.12)); o=(lambda o:boki(o,s,KS,.13)) (o) if f in(0,1) else pol(o,s) if f==2 else zas(o,.8,1,KS,s,.10,.93); d=np.minimum(yy,h-yy)/PPM*K; m=gl(.045,.033,d)[...,None]; o=(o*.86+c('a3afac')*.14*(1-yy/h)[...,None]+o*.06)*(1-m)+c('4a4e4e')*m
        elif f=='kr':
            yy,xx=yy*K,xx*K; w,h=w0,h0; q=(yy-10)%16.0; L=c('8b8f8a')*(.55+.60*gl(1,10,q)-.60*gl(11,13.5,q))[...,None]; d=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy)); m=gl(10,9,d)[...,None]; o=L*(1-m)+m*c('6b706e')*(1-.3*np.exp(-(d/1.6)**2)-.35*np.exp(-((d-9.5)/1.4)**2))[...,None]
        elif f in('dr','dw'):
            yy,xx=yy*K,xx*K; o=np.ones((h,w,3))*(T.BET if ZE=='biala' else c('466152'))*(1+.02*sz(h,w,20,30,3)[...,None]); w,h=w0,h0
            for a,e in ((.08,.46),(.54,.92)): p=np.minimum(np.minimum(xx-w*.14,w*.86-xx),np.minimum(yy-h*a,h*e-yy)); o*=(1-.22*np.exp(-(p/1.5)**2)+.10*np.exp(-((p-3)/1.4)**2))[...,None]
        elif n=='kol-drzwi' and ZE=='biala': o=np.ones((h,w,3))*T.BET
        else: o=np.ones((h,w,3))*c(f[1:])
        w,h=w0,h0; o=x2(o); A[y0:y0+h,x0:x0+w]=o; SW[n]=sw
        if sw: e=np.clip((o[...,0]-o[...,2])*1.9,0,1)[...,None]; E[y0:y0+h,x0:x0+w]=o*e
        for B in (A,E): B[y0-g:y0,x0:x0+w]=B[y0,x0:x0+w]; B[y0+h:y0+h+g,x0:x0+w]=B[y0+h-1,x0:x0+w]; B[y0-g:y0+h+g,x0-g:x0]=B[y0-g:y0+h+g,x0:x0+1]; B[y0-g:y0+h+g,x0+w:x0+w+g]=B[y0-g:y0+h+g,x0+w-1:x0+w]
        P[n]=dict(x=x0,y=y0,w=w,h=h,szer=wm,wys=hm,sw=int(sw))
    print('atlas okien zajęty do',wys); zap(A,'okna'); zap(E.reshape(N//2,2,N//2,2,3).mean((1,3)),'okna-swiatlo'); J['okna']=P; J['okna-wys']=N
def ram(o,wm,hm,slup=None): h,w=o.shape[:2]; return T.rama(o,wm,.062,(slup,) if slup else ())
if __name__=='__main__':
    J=json.load(open('pola.json')) if os.path.exists('pola.json') else {}
    for f in (plyty,kafle,okna):
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
    json.dump(J,open('pola.json','w'),indent=0)
