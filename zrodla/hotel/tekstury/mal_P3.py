# TEKSTURY PRL, trzecia runda (2026-12-27, uwagi autora): tkaniny i dywany z widocznym splotem (jeden piksel to jeden węzeł albo nitka),
# tapety i PCV jak słaby druk (mało pikseli, ale wygładzone), posadzki bez malowanych odblasków, nowe skrzydła drzwi i szkła
import mal_P2 as A2, mal_P as A1; from mal_P2 import *; from PIL import Image
KAT='/tmp/hotel/tek/t/'
def zapisz(n,C): Image.fromarray((np.clip(C,0,1)*255+.5).astype('uint8')).save(KAT+n+'.png')
def tryb(M,gw,gh,ile):   # na każdy węzeł przypada barwa, której jest pod nim najwięcej; cienkie linie nie giną, bo rzadsza barwa ma lekkie pierwszeństwo
    h,w=M.shape; T=[]
    for i in range(ile):
        A=np.asarray(Image.fromarray((M==i).astype(np.float32)).resize((gw,gh),Image.BOX)); T.append(A*(1+.35*(1-(M==i).mean())))
    return np.argmax(np.array(T),0)
def splot(n,G,PAL,styl,z,c=4,rozrzut=.035):   # G: mapa barw na siatce węzłów; c: piksele tekstury na węzeł; styl: jak układa się nitka
    r=np.random.default_rng(z); h,w=G.shape; K=np.zeros((h,w,3)); wyb=r.random((h,w))
    for i,k in enumerate(PAL):   # trzy odcienie włóczki: przeważa pierwszy, inne tworzą drobne nierówności
        P=np.array([rgb(q) for q in k]); j=np.where(wyb<.60,0,np.where(wyb<.82,1%len(k),(len(k)-1))); m=G==i; K[m]=P[j[m]]
    K*=1+r.normal(0,rozrzut,(h,w,1)); fala=gaussian_filter(r.normal(0,1,(h,w)),(1,9),mode='wrap'); K*=1+.10*(fala/fala.std()*.35)[...,None]
    Y,X=np.mgrid[0:h,0:w]; O=np.kron(K,np.ones((c,c,1))); g=np.ones((h*c,w*c)); yy,xx=np.mgrid[0:h*c,0:w*c]; u,v=xx%c,yy%c; I,J=yy//c,xx//c
    if styl=='wezel': g=np.where(v==c-1,.80,np.where(v==0,1.07,1.)); g=g*np.where(u==c-1,.88,1)      # strzyżone węzły w rzędach
    elif styl=='plotno': gora=(I+J)%2==0; g=np.where(gora,np.where(v==c-1,.80,np.where(v==0,1.08,1.)),np.where(u==c-1,.80,np.where(u==0,1.06,.97)))   # nitka górą, nitka dołem
    elif styl=='skos': q=(xx+yy)%(2*c); g=np.where(q<2,.84,np.where(q<4,1.06,1.))   # splot skośny koca
    elif styl=='petla': s=(I%2)*(c//2); u2=(xx+s)%c; g=np.where((v==c-1)|(u2==c-1),.74,np.where((v==0)&(u2<c-2),1.12,1.))   # bukla
    zapisz(n,O*g[...,None])
class Stop(Exception): pass
def zlap(f,nazwy=('_tkaj','runo')):   # stary rysunek wzoru zostaje, zmienia się tylko sposób utkania: bierzemy z niego gotową mapę barw
    W={}
    def t(p,M,PAL,*a,**k): W['M'],W['PAL']=M.copy(),PAL; raise Stop
    st={q:getattr(A2,q) for q in (*nazwy,'pole')}; [setattr(A2,q,t) for q in nazwy]; A2.pole=lambda p,F,*a:F(*(np.mgrid[0:p.h,0:p.w][::-1].astype(float)+.5))   # nitka biegnie prosto, więc pasy też
    try: f()
    except Stop: pass
    finally: [setattr(A2,q,v) for q,v in st.items()]
    return W['M'],W['PAL']
def tkanina(f,n,gw,gh,styl,z,c=4,PAL=None,M=None):
    if M is None: M,P=zlap(f); PAL=PAL or P
    splot(n,tryb(M,gw,gh,len(PAL)),PAL,styl,z,c)
# ---------- DYWANY: węzeł ok. 1 cm ----------
def _d(k): tkanina(getattr(A2,'dywan_'+k,None) or A2.kilim,'p-dywan-'+k,240,160,'wezel',len(k)*7+ord(k[0]),5)
for _k in ('krem','braz','bordo','wino','schodki','kilim','kola','ramka'): globals()['dywan_'+_k]=(lambda k:lambda:_d(k))(_k)
def chodnik(): tkanina(A2.chodnik,'p-chodnik',288,90,'wezel',61,5)
# ---------- OBICIA I NARZUTY: nitka 4–6 mm ----------
def ostroluk(): tkanina(A2.ostroluk,'p-ostroluk',128,128,'plotno',62)
def narzuta(): tkanina(A2.narzuta,'p-narzuta',228,152,'plotno',63)
def kapa(): tkanina(A2.kapa,'p-kapa',228,152,'plotno',64)
def krata(): tkanina(A2.krata,'p-krata',228,152,'skos',65)
def zygzakn(): tkanina(A2.zygzakn,'p-zygzak',180,120,'petla',66,5)
def oliwka():
    m=512/4; W={}
    def t(p,M,PAL,*a,**k): W['M'],W['PAL']=M,PAL; raise Stop
    st=A1.runo; A1.runo=t
    try: A1.oliwka()
    except Stop: pass
    A1.runo=st; tkanina(0,'p-oliwka',112,112,'plotno',67,PAL=W['PAL'],M=W['M'])
def brokat():   # gobelin w jesienne kwiaty na ciemnym, brązowym tle: rudości i ochry wychodzą z mroku, a drewno ramy przestaje się z nim zlewać
    M,_=zlap(A2.brokat); tkanina(0,'p-brokat',128,128,'plotno',68,M=M,PAL=[['#43302a','#4b372f','#3a2924'],['#a58a48','#af9452','#98803f'],['#6a6a42','#686644','#535133'],['#b0683a','#bb7343','#a15c31'],['#d9a951','#e2b662','#cc9a43']])
def adamaszek():   # wzór rozpisany od razu na nitki, 64 x 96: ostrołuki z liści, w każdym wysoki kwiat granatu na łodydze; na meblu mały (kafel 0,30 x 0,45 m)
    W,H=64,96; K=4; Y,X=np.mgrid[0:H*K,0:W*K]/K+.5/K; A=np.zeros(X.shape,bool); L=[A.copy() for _ in range(2)]
    def lisc(O,x,y,f,l,w,g=0):
        for ox in (-W,0,W):
            for oy in (-H,0,H):
                u=(X-x-ox)*np.cos(f)+(Y-y-oy)*np.sin(f); v=-(X-x-ox)*np.sin(f)+(Y-y-oy)*np.cos(f)-g*u*u/l; t=np.clip(u/l,0,1); O|=(u>=0)&(u<=l)&(np.abs(v)<w*np.sin(pi*t**.7))
    for cx,cy in ((32,48),(0,0)):
        for s in (-1,1):
            F=lambda f:f if s>0 else pi-f
            for t in np.linspace(.04,.96,9):   # rama z listków wzdłuż ostrołuku
                y=cy-48+96*t; x=cx+s*16*(1-np.cos(2*pi*t)); d=np.arctan2(96,s*32*pi*np.sin(2*pi*t)); lisc(L[0],x,y,d,9,1.7); 
                if 1: lisc(L[0],x,y,d-s*.95,7.5,1.7)
            lisc(L[0],cx+s*2,cy+26,F(-.55),17,3.6,-s*.35); lisc(L[0],cx+s*2,cy+36,F(-.75),12,2.6,-s*.3)          # liście przy łodydze
            lisc(L[0],cx+s*1.5,cy+8,F(-.80),20,3.6,s*.30); lisc(L[0],cx+s*1,cy+4,F(-1.20),23,3.4,s*.18)                # płatki
        lisc(L[0],cx,cy+4,-pi/2,28,4.2); lisc(L[0],cx,cy+42,-pi/2,30,1.3)
        L[0]|=((X-cx)/7.5)**2+((Y-cy-7)/8.5)**2<1; L[1]|=((X-cx)/5.2)**2+((Y-cy-7)/6.2)**2<1
    ziar=((np.floor(X)+np.floor(Y))%4<1)&L[1]; P=L[0]&~(L[1]&~ziar); G=np.asarray(Image.fromarray(P.astype(np.float32)).resize((W,H),Image.BOX))>.45; Z=np.zeros((H,W),int); Z[G]=1; Z[G&~np.roll(G,1,0)]=2; Z[~G&np.roll(G,1,0)]=3
    splot('p-adamaszek',Z,[['#4a131d','#52171f','#431119'],['#8a2836','#93303d','#7f2230'],['#ab4650','#b4505a'],['#350a11','#3b0d14']],'plotno',69,6)
def _gladka(n,B,z,g=112,styl='petla',c=4,pas=None):   # jednobarwna tkanina: tylko nitki w trzech odcieniach
    r=np.random.default_rng(z); G=np.zeros((g,g),int)
    if pas is not None: G=pas(g)
    splot(n,G,B,styl,z,c,.05)
def wino(): _gladka('p-wino',[['#7f3436','#8b3d3d','#6f2a2e']],70,80)
def zielen(): _gladka('p-zielen',[['#7f8a3a','#8b9646','#6f7a30']],71,80)
def siwe(): _gladka('p-obicie-siwe',[['#a08a7e','#ad988b','#907b70']],72,80)
def rdza(): _gladka('p-rdza',[['#b8602c','#c46c37','#a65324']],73,80)
def zaslona():   # zasłona: szerokie pasy ton w ton, splot płócienny
    def pas(g):
        G=np.zeros((g,g),int)
        for a,b,k in ((8,26,1),(38,45,2),(54,70,1),(80,84,3),(90,112,2)): G[:,int(a/112*g):int(b/112*g)]=k
        return G
    _gladka('p-zaslona',[['#b98f45','#c0964c','#af8640'],['#a87d38','#a27733'],['#cca658','#c69d54'],['#8a5a30','#93633a']],74,144,'plotno',4,pas)
def plecionka():   # gruba plecionka: dwie nitki górą, dwie dołem; każda nitka to rząd pikseli
    n=64; r=np.random.default_rng(75); c=4; Y,X=np.mgrid[0:n,0:n]; b=((X//4+Y//4)%2==0); wz=np.where(b,X%4,Y%4); po=np.where(b,Y%2,X%2); PAL=np.array([rgb(q) for q in ('#cda544','#bb9134','#d8b456','#a67d2a')])
    j=np.where(po==0,2,0)+0; K=PAL[np.where(po==0,2,1)]*(1+r.normal(0,.05,(n,n,1))); K[wz==0]*=.72; K[wz==3]*=.86; zapisz('p-plecionka',np.kron(K,np.ones((c,c,1))))
def sukno_gobelin(): pass
def gobelin():   # tkanina artystyczna do biblioteki, 1,70 x 1,15 m: słońce nad pagórkami i rząd drzew, wielkie, proste płaszczyzny wełny
    W,H=204,138; Y,X=np.mgrid[0:H,0:W]; r=np.random.default_rng(76); G=np.zeros((H,W),int); dr=gaussian_filter(r.normal(0,1,(H,W)),(3,9)); dr=dr/dr.std()*1.3
    d=np.hypot(X-138,Y-48+dr*.6)
    for R,k in ((44,1),(35,2),(25,3)): G[d<R]=k
    for q,(b,a,l,f,k) in enumerate(((70,9,150,.4,4),(84,11,120,2.2,5),(100,8,170,4.0,6),(116,7,140,1.0,7))):
        y=b+a*np.sin(X/l*2*pi+f)+dr; G[Y>y]=k; G[(Y>y)&(Y<y+3)]=[2,4,5,3][q]
    for x,h,w in ((22,54,9),(43,66,11),(64,46,8)):   # trzy wysokie drzewa z klinów
        y0=112; t=(y0-Y)/h; e=(np.abs(X-x+dr*.5)<w*np.clip(1.05-t,0,1)**.7*np.clip(t*5,0,1)); G[(t>0)&(t<1)&e]=8; G[(t>0)&(t<1)&e&(X-x>w*.15)]=9; G[(np.abs(X-x)<1.5)&(Y>=y0-6)&(Y<y0+7)]=10
    G[:4]=10; G[-4:]=10; splot('p-gobelin',G,[['#d9c7a0','#d1bd94','#e0d0ac'],['#d8a24e','#cf9844'],['#c9772f','#c06d28'],['#a8452a','#9f3e25'],['#8a9470','#808a66'],['#5f7560','#566b57'],['#8a5a30','#81532b'],['#5a3626','#523021'],['#33513f','#2c4838'],['#24392e','#294034'],['#3a2822','#33221d']],'wezel',77,5)
# ---------- SŁABY DRUK: tapety, PCV ----------
def druk(f,n,px,barw=0,wyj=2,rozjazd=0):   # malunek przeniesiony na małą matrycę: niewiele pikseli, wygładzony, farba odrobinę rozjechana
    f(); I=Image.open(KAT+n+'.png').convert('RGB'); I=I.resize((px,px*I.height//I.width),Image.BOX)
    if barw: I=I.quantize(barw,dither=Image.Dither.NONE).convert('RGB')
    a=np.asarray(I,float)/255; a=gaussian_filter(a,(.45,.45,0),mode='wrap')
    if rozjazd: a[...,2]=np.roll(a[...,2],rozjazd,1)*.5+a[...,2]*.5
    q=np.pad(a,((3,3),(3,3),(0,0)),mode='wrap'); q=np.asarray(Image.fromarray((np.clip(q,0,1)*255).astype('uint8')).resize((q.shape[1]*wyj,q.shape[0]*wyj),Image.BICUBIC),float)/255; zapisz(n,q[3*wyj:-3*wyj,3*wyj:-3*wyj])
def tapeta_paski(): druk(A2.tapeta_paski,'s-tapeta-prl-paski',128,14,2,1)
def tapeta_galazki(): druk(A2.tapeta_galazki,'s-tapeta-prl-galazki',128,12,2,1)
def tapeta_kola(): druk(A1.tapeta_kola,'s-tapeta-prl-kola',112,10,2,1)
def tapeta_kwiat(): druk(A1.tapeta_kwiat,'s-tapeta-prl-kwiat',112,10,2,1)
def pcv(): druk(A2.pcv,'s-pcv-plecionka',176,14,2,0)
def linoleum(): druk(A1.linoleum,'s-linoleum',128,12,2,0)
def tapeta_bez():   # spokojna, beżowa tapeta pokoi: wytłaczany len, bez wzoru; ma być tłem, a nie ozdobą
    def f():
        S=512; p=Plotno(S,S,'#ddd0ba',78); r=p.r; p.podmalowka(['#ded2bd','#d9cbb4','#e2d7c4'],60,kr=.35)
        for _ in range(2600): p.kreska(r.uniform(0,S),r.uniform(0,S),(0 if r.random()<.45 else pi/2)+r.normal(0,.03),r.uniform(26,80),r.uniform(3,6),p.odcien(['#cfbfa5','#e9dfce'][r.integers(2)],.02),kr=.34,suche=.3)
        p.ogranicz(.5); p.zapisz('s-tapeta-prl-bez')
    druk(f,'s-tapeta-prl-bez',144,0,2,0)
# ---------- POSADZKI: bez malowanego światła, połysk robi scena ----------
def _bez(f):
    st=A2._plyta
    def pl(p,P,k,szkl,zm):
        M=p.plama(P,k,1,.9,.5); P=np.array(P); c=P.mean(0); R=np.ptp(P,axis=0).max(); r=p.r
        with p.w_masce(M):
            for _ in range(5): p.kreska(*(c+r.normal(0,R*.25,2)),r.uniform(0,pi),R*.8,R*.4,np.clip(k*r.uniform(1-zm*.8,1+zm*.8),0,1),kr=.35,suche=.35,wlos=.4)
            p.kreska(c[0],P[:,1].max()-1.5,0,R,2.6,k*.84,kr=.4,suche=.2,luk=.01); p.kreska(P[:,0].max()-1.5,c[1],pi/2,R,2.4,k*.88,kr=.3,suche=.2,luk=.01)
    A2._plyta=pl
    try: f()
    finally: A2._plyta=st
def szachownica(): _bez(A2.szachownica)
def terakota(): _bez(A2.terakota)
def plytki():   # białe płytki 15 cm: różnią się odcieniem i drobną nierównością, szkliwo błyszczy dopiero w scenie
    S=512; p=Plotno(S,S,'#c3beb4',72); r=p.r; s=S/8
    for i in range(8):
        for j in range(8):
            M=A1._pl(p,i*s,j*s,s,p.odcien('#f1eee6',.022,.006),1.5)
            with p.w_masce(M): p.kreska(i*s+s*.5,j*s+s-4,r.normal(0,.03),s*.85,4,rgb('#dcd8d0'),kr=.35,suche=.3); p.kreska(i*s+s-4,j*s+s*.5,pi/2,s*.85,3.5,rgb('#e0dcd4'),kr=.3,suche=.3)
    p.faktura(.012); p.zapisz('s-plytki-prl')
def ekran():   # zgaszony kineskop bez namalowanego okna: odbicie daje scena
    S=256; p=Plotno(S,S,'#46524e',79); p.podmalowka(['#46524e','#3f4b47','#4d5a55'],70,kr=.4); Y,X=np.mgrid[0:S,0:S]/S; p.naloz(np.clip(np.hypot(X-.5,Y-.5)-.28,0,1)*.9,rgb('#232a2a')); p.zapisz('p-ekran')
def szyba(): S=128; p=Plotno(S,S,'#b9c9c8',76); p.zapisz('p-szyba')
def lastryko():   # lane lastryko łazienki: szare tło, tępe okruchy marmuru w trzech wielkościach; kafel 1,0 m
    S=512; p=Plotno(S,S,'#b9b1a5',80); r=p.r; p.podmalowka(['#bab2a6','#b0a89c','#c3bbaf'],60,kr=.4)
    for n,a,b in ((520,2.2,4),(300,4,7),(90,7,11)):
        for _ in range(n):
            x,y=r.uniform(0,S,2); R=r.uniform(a,b); m=int(r.integers(4,7)); f=r.uniform(0,6); p.plama([(x+np.cos(f+t)*R*r.uniform(.7,1.1),y+np.sin(f+t)*R*r.uniform(.6,1)) for t in np.arange(m)*2*pi/m],p.odcien(['#e6dfd2','#d6cec0','#8f877e','#6f6862','#a48d7c','#efeae0'][r.integers(6)],.04),.9,.8,.4)
    p.faktura(.015); p.zapisz('s-lastryko-prl')
def olejna():   # farba olejna nad płytkami: blady, szary błękit z zielenią, poziome ślady wałka
    S=512; p=Plotno(S,S,'#c3cbc2',81); p.podmalowka(['#c3cbc2','#bcc5bb','#cad1c9'],60,kr=.35); p.suchym('#d2d9d0',14,30,0,.06,.22,6,luk=.03); p.ogranicz(.16); p.faktura(.012); p.zapisz('s-olejna-prl')
# ---------- DREWNO ----------
def orzechc(): A1.fornir('p-orzech-c',['#4c2f20','#45291c','#553626'],'#2c1911','#76503a',83,fala=9)
# ---------- SKRZYDŁA DRZWI (szyba, listwy i klamka są bryłą, nie malunkiem) i SZKŁA ----------
def _farba(n,B,J,C,z,rys=None):
    def f(p,r,W,H):
        p.podmalowka(B,60,kat=pi/2,rozrzut=.02,kr=.13,brzeg=0,wlos=.2)
        for _ in range(50): x,y=r.uniform(0,W),r.uniform(0,H); p.pociagnij([(x+r.normal(0,.4),y+t) for t in (0,140,280,420)],r.uniform(3,9),p.odcien(J if r.random()<.5 else C,.008,.003),kr=.11,suche=.4,wlos=.5,docisk=(.3,1,.3))
        if rys: rys(p,r,W,H)
    A1._skrz(n,B[0],z,f)
def d_biale(): _farba('d-biale',['#ece6d9','#e9e3d6','#eee9dd'],'#f3eee3','#e0d8c9',84)
def d_biale_o():   # łazienkowe: rząd okrągłych otworów nawiewu przy podłodze
    def o(p,r,W,H):
        for i in range(5):
            x,y=W/2+(i-2)*52,H-62
            for R,k in ((15,'#cfc7b8'),(12.5,'#3a3531')): p.plama([(x+np.cos(t)*R,y+np.sin(t)*R*1.05) for t in np.arange(14)*2*pi/14],k,1,.9,.4)
            p.pociagnij([(x+np.cos(t)*12,y+np.sin(t)*12.5) for t in (.5,1.1,1.8,2.5)],2.4,rgb('#f8f4ea'),kr=.7,suche=0)
    _farba('d-lazienka',['#ece6d9','#e9e3d6','#eee9dd'],'#f3eee3','#e0d8c9',85,o)
def _forn(n,B,C,J,z,sila=1,pasy=None):
    def f(p,r,W,H):
        w=p.szum(110)[:,0]*7; p.podmalowka(B,34,n=120,kat=pi/2,rozrzut=.02,kr=.28,luk=.01)
        if pasy:   # arkusze o różnym rysunku obok siebie, symetrycznie: spokojny, ciemne smugi, spokojny
            X=np.arange(W)[None]+.5; [p.naloz((1-gladko(np.abs(X-c*W-w[:,None]*.3)-g,-3,5))*k,rgb(C)) for c,g,k in pasy]
        for _ in range(260): x=r.uniform(0,W); y=r.uniform(0,H); l=r.uniform(120,460); p.pociagnij([(x+w[int(y+t*l)%H]*np.sin(x*.012+1),y+t*l) for t in np.linspace(0,1,7)],r.uniform(1.4,5),p.odcien(C if r.random()<.65 else J,.05),kr=r.uniform(.16,.38)*sila,suche=.4,wlos=.5,docisk=(.2,1,.1))
    A1._skrz(n,B[0],z,f)
def d_jesion(): _forn('d-jesion',['#d3a566','#cd9d5c','#dab075'],'#ab7440','#ecc98f',86,.8)
def d_pasy(): _forn('d-pasy',['#a25f33','#9a582e','#ab693b'],'#5a2d18','#c98a55',87,.8,[(.16,7,.55),(.22,4,.7),(.27,9,.45),(.50,8,.5),(.455,3,.65),(.545,3,.65),(.73,9,.45),(.78,4,.7),(.84,7,.55)])
def d_sosna():   # deski na wpust, bursztynowy lakier: dziewięć desek na skrzydło
    def f(p,r,W,H):
        N=9; w=W/N
        for i in range(N):
            k=p.odcien(['#c67f34','#bc742d','#d08b40','#c27a31'][r.integers(4)],.045,.01); M=np.zeros((H,W)); X=np.arange(W)+.5; M[:,(X>i*w+1.6)&(X<(i+1)*w-1.6)]=1; p.naloz(M,k)
            with p.w_masce(M):
                for _ in range(14): x=i*w+r.uniform(3,w-3); y=r.uniform(0,H); l=r.uniform(200,560); p.pociagnij([(x+1.5*np.sin(t*4+i),y+t*l) for t in np.linspace(0,1,9)],r.uniform(1.4,3.4),p.odcien('#8f5120' if r.random()<.7 else '#e4ad62',.05),kr=r.uniform(.22,.45),suche=.4,docisk=(.2,1,.2))
                for _ in range(int(r.integers(1,4))): x,y=i*w+w*r.uniform(.3,.7),r.uniform(0,H); q=r.uniform(4,6.5); p.kreska(x,y,pi/2,q*2.4,q*1.8,p.odcien('#8f4c1d',.05),kr=.8,suche=0); p.kreska(x,y,pi/2,q*1.1,q,p.odcien('#552710',.05),kr=.85,suche=0)
            for x,c,q,g in ((i*w,'#5c2e13',.95,3.6),(i*w+3.8,'#e6b26a',.45,2.4)): p.pociagnij([(x,y) for y in np.linspace(-9,H+9,8)],g,rgb(c),kr=q,suche=.05,docisk=(1,1,1))
    A1._skrz('d-sosna','#c67f34',88,f)
def _szklo(n,S,px,F,wyj=3):   # szkło wzorzyste: mała matryca z wypukłością -> jasność; F zwraca (wysokość 0..1) na siatce px
    Y,X=np.mgrid[0:px,0:px]+.5; h=F(X/px,Y/px); e=np.roll(h,1,0)-np.roll(h,-1,0)+.6*(np.roll(h,1,1)-np.roll(h,-1,1)); e=e/max(1e-6,np.abs(e).max()); C=S[0]+(S[1]-S[0])*np.clip(h,0,1)[...,None]; C=C*(1+.20*e[...,None]); zapisz(n,np.kron(C,np.ones((wyj,wyj,1))))
def szkla():
    K=lambda a,b:(rgb(a),rgb(b)); tr=lambda v:1-np.abs(v*2%2-1)
    _szklo('s-szklo-kratka',K('#8a9ea2','#c2d0cf'),96,lambda x,y:np.minimum(tr(x*12),tr(y*12))**.6)
    r=np.random.default_rng(89); b=gaussian_filter(r.normal(0,1,(96,96)),(9,.9),mode='wrap'); _szklo('s-szklo-prazki',K('#7f9397','#c4d0ce'),96,lambda x,y:np.clip(.5+b/b.std()*.28,0,1))
    def luska(x,y):   # zachodzące łuski: górny rząd leży na dolnym, więc widać u dołu każdej okrągły brzeg
        O=np.zeros_like(x); n=8
        for j in range(2*n+2,-3,-1):
            for i in range(-1,n+1): cx=(i+.5*(j%2)+.5)/n; cy=j/(2*n); dx,dy=(x-cx)*n,(y-cy)*n; d=np.hypot(dx,np.maximum(dy,0)); m=(d<.52)&(dy>-.62); O=np.where(m,np.clip(1.05-(d/.52)**3,.05,1)*np.clip(1+dy*.5,.6,1.1),O)
        return O
    _szklo('s-szklo-luska',K('#7d3a17','#d0812f'),128,luska)
    pt=r.uniform(0,1,(110,2))
    def kora(x,y): D=np.sort([np.hypot((x-a+.5)%1-.5,((y-b+.5)%1-.5)*1.25) for a,b in pt],0); return np.clip((D[1]-D[0])*16,.25,1)**.7*np.clip(1.1-D[0]*5,.5,1)   # kamyki: komórki rozdzielone ciemnym rowkiem
    _szklo('s-szklo-kora',K('#5e2c12','#c27a30'),112,kora)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
