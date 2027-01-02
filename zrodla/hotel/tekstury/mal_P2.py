# TEKSTURY PRL, druga runda (2026-12-27, uwagi i zdjęcia autora): forniry, tkaniny obiciowe, narzuty na całą szerokość łóżka, dywany, tapety, posadzki
from mal_P import *
class Mapa:   # numery barw układane z kształtów rysowanych od ręki; każdy kształt sam zawija się przez brzeg kafla
    def __init__(s,p,O=None): s.p=p; s.M=np.zeros((p.h,p.w),int) if O is None else O
    def k(s,i,P,drga=1.2): s.M[s.p.plama(P,None,1,.6,drga)>.5]=i; return s
    def lisc(s,i,x,y,f,l,w,g=0):   # liść: pękaty przy nasadzie, zgięty o g
        d=np.array([np.cos(f),np.sin(f)]); n=np.array([-d[1],d[0]]); T=np.linspace(0,1,8); o=lambda t:w*np.sin(pi*t**.75); L=lambda t:np.array([x,y])+d*l*t+n*g*l*t*t; return s.k(i,[L(t)+n*o(t) for t in T]+[L(t)-n*o(t) for t in T[::-1][1:-1]],.8)
    def kwiat(s,i,x,y,R,n,a=.24,f=0,m=None): return s.k(i,[(x+np.cos(t)*R*(1+a*np.cos(n*t+f)),y+np.sin(t)*R*(1+a*np.cos(n*t+f))) for t in np.linspace(0,2*pi,n*6 if m is None else m,endpoint=False)],.8)
    def kolo(s,i,x,y,R): return s.kwiat(i,x,y,R,1,0,0,14)
    def luk(s,i,P,w):   # taśma wzdłuż punktów
        from pedzle import _wygladz
        P=_wygladz(np.asarray(P,float),24); D=np.gradient(P,axis=0); D/=np.hypot(*D.T)[:,None]; N=np.c_[-D[:,1],D[:,0]]*w/2; return s.k(i,np.vstack([P+N,(P-N)[::-1]]),.6)
# ---------- FORNIRY ----------
def _pasma(n,B,C,J,z,ile,gr,fala=3,plomien=None,S=512,sila=1):   # fornir ćwiartkowy: proste, gęste pasma ciemne i jasne na zmianę
    p=Plotno(S,S,B[0],z); r=p.r; p.podmalowka(B,40,n=150,kat=pi/2,rozrzut=.02,kr=.5,luk=.01); w=p.szum(120)[:,0]*fala; X=np.arange(S)+.5
    for i in range(ile):
        x0=(i+r.uniform(.2,.8))*S/ile; g=r.uniform(*gr); d=((X[None]+w[:,None]*np.sin(x0)-x0+S/2)%S-S/2); A=np.exp(-(d/g)**2)*(.75+.35*p.szum(60,2)); k=C if i%2 else J; p.naloz(np.clip(A,0,1)*r.uniform(.35,.75)*sila,p.odcien(k,.05))
    for _ in range(420): x=r.uniform(0,S); y=r.uniform(0,S); l=r.uniform(60,300); p.pociagnij([(x+w[int(y+t*l)%S]*np.sin(x),y+t*l) for t in np.linspace(0,1,5)],r.uniform(1.1,2.4),p.odcien(C if r.random()<.65 else J,.05),kr=r.uniform(.18,.45),suche=.5,wlos=.3,docisk=(.2,1,.1))
    if plomien:   # poprzeczne, jedwabiste fale światła
        for _ in range(plomien): x,y=r.uniform(0,S,2); l=r.uniform(26,70); p.pociagnij([(x+t*l,y+4*np.sin(t*5+x*.05)) for t in np.linspace(0,1,5)],r.uniform(4,10),p.odcien(J if r.random()<.6 else C,.03),kr=r.uniform(.10,.24),suche=.3,wlos=.4,docisk=(.1,1,.1))
    p.ogranicz(.45); p.faktura(.018); p.zapisz(n)
def mahon(): _pasma('p-mahon',['#651710','#5c130e','#701d13'],'#310b0a','#9a2f1b',161,26,(4,13),sila=.62)
def tek(): _pasma('p-tek',['#a96428','#a15d24','#b26d30'],'#74401a','#cd8a44',162,44,(3,8),2)
def cytryna(): _pasma('p-cytryna',['#d8962f','#d08d2a','#dfa03c'],'#a9651c','#efbd62',163,14,(8,20),4,plomien=420)
def czeczota():   # arkusze składane parami: jasny, miodowy środek, brązowe cienie jak dym, pionowe skupiska oczek przy osi
    S=512; p=Plotno(S,S,'#b9782f',183); r=p.r; h=S//2; p.podmalowka(['#bb7a31','#b3722b','#c6863a'],60,kr=.5,rozrzut=.5,kat=pi/2)
    Y,X=np.mgrid[0:S,0:S].astype(float); dx,dy=p.chmury(46,2)*46,p.chmury(46,2)*30; q=np.sin((X+dx*1.5)*.055+p.chmury(70,2)*2.6)*.5+p.chmury(34,3)*.9
    p.naloz(gladko(q,.15,1.1)*.72,rgb('#6b3514')); p.naloz(gladko(-q,.2,1.2)*.60,rgb('#e2ab57'))
    for _ in range(700):   # włókna opływają cienie
        x=r.uniform(0,h); y=r.uniform(0,S); P=[(x,y)]; f=pi/2
        for _ in range(7): i,j=int(y)%S,int(x)%S; f=pi/2+1.5*(q[i,(j+3)%S]-q[i,j-3]); x+=np.cos(f)*11; y+=np.sin(f)*11; P.append((x,y))
        p.pociagnij(P,r.uniform(1.1,2.6),p.odcien('#7d4319' if r.random()<.6 else '#edbd70',.04),kr=r.uniform(.16,.38),suche=.4,wlos=.3,docisk=(.1,1,.1))
    for _ in range(11):   # gniazda oczek: rozrzucone, gęste w środku
        cx=h-abs(r.normal(0,26)) if r.random()<.55 else r.uniform(30,h-20); cy=r.uniform(0,S); a,b=r.uniform(9,17),r.uniform(26,60)
        for _ in range(int(a*b/13)): x,y=cx+r.normal(0,a*.6),cy+r.normal(0,b*.6); s=r.uniform(1.5,3.1); p.kreska(x,y,r.uniform(0,pi),s*1.4,s*1.3,p.odcien('#5a2c10',.06),kr=r.uniform(.5,.8),suche=0,docisk=(.8,1,.7)); p.kreska(x-.9,y-1.1,0,s*.8,s*.55,p.odcien('#efc27a'),kr=.5,suche=0)
    p.C=np.concatenate([p.C[:,:h],p.C[:,:h][:,::-1]],1)
    for a in (0,h): p.pociagnij([(a,y) for y in np.linspace(-9,S+9,7)],1.6,rgb('#5a2c10'),kr=.4,suche=.1,docisk=(1,1,1))
    p.ogranicz(.75); p.faktura(.02); p.zapisz('p-czeczota')
# ---------- OBICIA ----------
def _tkaj(p,M,PAL,n,z=16000,dl=(5,9),g=(2.4,3.8),kat=0,roz=.12,f=.05): runo(p,M,PAL,z,dl,g,kat=kat,roz=roz,kr=.8); p.faktura(f); p.zapisz(n)
def brokat():   # gobelin w jesienne kwiaty: gęsto, na srebrzystym tle; główki w dwóch wielkościach, pierzaste liście wypełniają przerwy
    S=512; p=Plotno(S,S,'#cfc7b2',164); r=p.r; m=Mapa(p); G=[((i+.5*(j%2)+.25)*S/4+r.normal(0,6),(j+.5)*S/6+r.normal(0,5),1 if (i+j)%2 else .72) for j in range(6) for i in range(4)]
    for x,y,q in G:   # pierzaste gałązki
        for f in (r.uniform(-.6,.2),r.uniform(2.6,3.5)):
            g=r.choice([-1,1]); L=[(x+np.cos(f+g*t*.5)*(18+62*t),y+np.sin(f+g*t*.5)*(18+62*t)) for t in (0,.33,.66,1)]; m.luk(2,L,3)
            for t in range(1,4): a,b=L[t]; [m.lisc(2 if t%2 else 1,a,b,f+g*t*.17+e*.85,20-t*2,4.6,e*.2) for e in (-1,1)]
            m.lisc(2,*L[3],f+g*.5,17,4.6)
    for x,y,q in G:
        a=r.uniform(0,6); R=31*q; m.kwiat(2,x,y,R+2.5,7,.11,a); m.kwiat(3,x,y,R,7,.11,a); m.kwiat(1,x,y,R*.78,7,.14,a+.9); m.kwiat(3,x,y,R*.56,6,.16,a); m.kwiat(4,x,y,R*.30,5,.15,a); m.kolo(1,x,y,R*.12)
    _tkaj(p,m.M,[['#d3cbb6','#c8c0aa','#dad3c1'],['#d3bd92','#cbb283','#dcc9a2'],['#9a9376','#8b8468','#a8a187'],['#b58f58','#ab844d','#bf9a65'],['#86684a','#7b5e41']],'p-brokat',26000,(4,7),(2,3.2),kat=pi/4)
def adamaszek():   # aksamit adamaszkowy w głębokim winie: rozłożyste palmety z postrzępionych liści, owoc granatu i grona; wzór wypełnia prawie całe tło
    S=512; p=Plotno(S,S,'#47121b',165); m=Mapa(p)
    def akant(x,y,f,l,w,g,s):   # liść akantu: oś i zachodzące, tępe płaty po obu stronach
        d=lambda t:f+g*t; P=[np.array([x,y],float)]
        for t in np.linspace(0,1,7)[1:]: P.append(P[-1]+np.array([np.cos(d(t)),np.sin(d(t))])*l/6)
        for i in range(1,6): [m.lisc(1,*P[i-1],d(i/6)+e*.62,w*(1.25-.12*i),w*.30,-e*.25) for e in (-1,1)]
        m.lisc(1,*P[4],d(1),l*.42,w*.34); m.luk(0,P[:6],3)
    for cx,cy in ((128,128),(128,384),(384,0),(384,256)):
        for s in (-1,1):
            F=lambda f:f if s>0 else pi-f
            akant(cx+s*10,cy-34,F(-1.05),104,40,s*.55,s); akant(cx+s*20,cy+14,F(-.25),92,42,s*.50,s); akant(cx+s*14,cy+58,F(.42),64,32,s*.75,s)
            m.luk(1,[(cx+s*6,cy-52),(cx+s*20,cy-90),(cx+s*12,cy-122)],9)
        m.lisc(1,cx,cy-46,-pi/2,86,15)
        o=lambda k:[(cx+np.sin(t)*k*(1-.12*np.cos(t)),cy+16-np.cos(t)*k*1.42) for t in np.linspace(0,2*pi,20,endpoint=False)]; m.k(0,o(38)); m.k(1,o(33)); m.k(0,o(26)); 
        for a in range(-3,4):
            for b in range(-4,5):
                x,y=(a+.5*(b%2))*11,b*9
                if (x/21)**2+(y/32)**2<1: m.kolo(1,cx+x,cy+16+y,4)
        for q in range(-3,4): x,y=cx+q*14,cy+116-abs(q)*8; m.luk(1,[(cx+q*3,cy+66),(cx+q*9,cy+90),(x,y)],3); m.kolo(1,x,y,7)
    p.podmalowka(['#47121b','#4e151f'],40,kr=.5); r=p.r; A=gaussian_filter((m.M==1).astype(float),1.1,mode='wrap'); p.naloz(A,rgb('#842532')); E=np.roll(A,2,0)-np.roll(A,-2,0)
    with p.w_masce(A):
        for _ in range(5200): p.kreska(r.uniform(0,S),r.uniform(0,S),pi/2+r.normal(0,.3),r.uniform(6,14),r.uniform(3,6),p.odcien(['#96303b','#741d29','#a43d48'][r.integers(3)],.05),kr=r.uniform(.25,.5),suche=.2)
    p.naloz(np.clip(-E,0,1)*.45,rgb('#b9525b')); p.naloz(np.clip(E,0,1)*.6,rgb('#33090f'))
    for y in range(0,S,4): p.C[y:y+1]*=1-.10*(1-A[y:y+1,:,None])
    p.faktura(.04); p.zapisz('p-adamaszek')
def ostroluk():   # żakard w ostrołuki: lniane tło, oliwkowe wstęgi, przygaszona czerwień tylko w drobiazgach
    S=512; p=Plotno(S,S,'#cbb893',166); mw,mh=S/2,S/2*1.0
    def F(X,Y):
        O=np.zeros(X.shape,int)
        for ox,oy in ((0,0),(.5,.5)):
            x=np.abs((X/mw+ox)%1-.5); y=(Y/S+oy)%1-.5; w=.25*(1+np.sign(np.cos(2*pi*y))*np.abs(np.cos(2*pi*y))**.8); d=x-w; O[(np.abs(d)<.050)]=1; O[(np.abs(d)<.012)]=3
        return O
    m=Mapa(p,pole(p,F,1.8))
    for cx,cy in ((128,256),(384,256),(0,0),(256,0)):
        m.luk(1,[(cx,cy+92),(cx,cy+20),(cx,cy-60)],6)
        for s in (-1,1): m.lisc(1,cx,cy+74,-pi/2+s*.62,74,10,-s*.30); m.lisc(1,cx,cy+36,-pi/2+s*.95,58,9,-s*.35); m.kwiat(2,cx+s*42,cy-28,14,6,.2); m.kolo(0,cx+s*42,cy-28,5); m.kolo(2,cx+s*24,cy+58,6)
        m.kwiat(2,cx,cy-74,20,8,.16); m.kwiat(0,cx,cy-74,10,5,.3); m.lisc(2,cx,cy+10,-pi/2,44,10); m.kolo(2,cx,cy+104,7)
    _tkaj(p,m.M,[['#cfbd99','#c5b28c','#d8c8a7'],['#8b8259','#7e764f','#988f66'],['#a4493c','#97402f','#b05548'],['#5f5a3b','#6a6443']],'p-ostroluk',24000,(4,8),(2.2,3.4),kat=pi/3)
def plecionka():   # musztardowe obicie z grubej plecionki: dwie nitki górą, dwie dołem
    S=256; p=Plotno(S,S,'#7f6220',167); r=p.r; n=16; s=S/n
    for i in range(n):
        for j in range(n):
            for q in (-.24,.24):
                h=(i+j)%2; x,y=(i+.5)*s,(j+.5)*s; p.kreska(x+(0 if h else q*s),y+(q*s if h else 0),0 if h else pi/2,s*1.12,s*.46,p.odcien(['#c39a3a','#b88d30','#cfa94c'][r.integers(3)],.06),kr=.95,suche=.05,wlos=.35,luk=.04,docisk=(.6,1,.6))
    p.faktura(.05); p.zapisz('p-plecionka')
# ---------- NARZUTY: jeden obraz na całą szerokość (1,50 m z opadającymi bokami), w długości powtarza się co 1 m ----------
NW,NH=768,512
def _nar(n,PAL,F,rys=None,z=0,ziarno=170,dl=(5,9),g=(2.6,4.2),**k):
    p=Plotno(NW,NH,PAL[0][0],ziarno); m=Mapa(p,pole(p,lambda X,Y:F((X/NW-.5)*1.5,Y/NH),1.8))
    if rys: rys(m,lambda x:(x/1.5+.5)*NW,lambda y:y*NH,NW/1.5)
    _tkaj(p,m.M,PAL,n,z or 34000,dl,g,**k)
def narzuta():   # brązowe i jasne pasy, na jasnych pary listków; wzór dokładnie na osi łóżka
    def F(x,y):
        a=np.abs(x); O=np.zeros(x.shape,int); O[a<.135]=1; O[(a>.155)&(a<.165)]=1; O[(a>.29)&(a<.30)]=3; O[(a>.33)&(a<.56)]=1; O[(a>.58)&(a<.59)]=1; O[((a>.115)&(a<.122))|((a>.343)&(a<.350))|((a>.540)&(a<.547))]=2; q=(y*8)%1-.5; O[np.hypot((a-.228)/.016,q/.26)<1]=3; return O
    def R(m,X,Y,s):
        for c in (0,-.445,.445):
            m.luk(2,[(X(c),-20),(X(c),150),(X(c),NH-150),(X(c),NH+20)],4)
            for j in range(5):
                for e in (-1,1): m.lisc(2,X(c)+e*2,Y(j/5+.14),-pi/2+e*.80,.105*s,.022*s,-e*.18)
    _nar('p-narzuta',[['#5f3a29','#694432','#543224'],['#ddcaa6','#d3be98','#e6d7b8'],['#a5673c','#b0733f','#98592f'],['#c9a878','#bd9a69']],F,R,ziarno=171)
def kapa():   # kapa żakardowa: kremowe, wielkie kwiaty i liście na czekoladowym tle, szlak przy brzegu
    def F(x,y): a=np.abs(x); O=np.zeros(x.shape,int); O[(a>.535)&(a<.548)]=1; O[(a>.675)&(a<.695)]=1; O[a>.705]=2; return O
    def R(m,X,Y,s):
        def kw(cx,cy,R):
            for f in (-2.5,-.64,.64,2.5): [m.lisc(1,cx+np.cos(f)*R*.8,cy+np.sin(f)*R*.8,f+e*.45,R*1.0,R*.26,e*.45) for e in (-1,0,1)]
            for q in range(5): f=q*2*pi/5-pi/2; x,y=cx+np.cos(f)*R*.56,cy+np.sin(f)*R*.56; m.kolo(0,x,y,R*.56); m.kolo(1,x,y,R*.48); m.luk(2,[(cx+np.cos(f)*R*.3,cy+np.sin(f)*R*.3),(cx+np.cos(f)*R*.80,cy+np.sin(f)*R*.80)],4)
            m.kolo(0,cx,cy,R*.34); m.kolo(2,cx,cy,R*.27); m.kolo(1,cx,cy,R*.10)
        for cx,cy in ((0,.25),(-.375,.25),(.375,.25),(-.19,.75),(.19,.75)): kw(X(cx),Y(cy),.095*s)
        for cx,cy in ((-.19,.25),(.19,.25),(0,.75),(-.40,.75),(.40,.75)):
            for e in (-1,1): m.luk(1,[(X(cx),Y(cy)+e*62),(X(cx)+e*14,Y(cy)+e*34),(X(cx),Y(cy)),(X(cx)-e*3,Y(cy)-4)],4); [m.lisc(1,X(cx)+e*8,Y(cy)+e*q,(pi/2 if e>0 else -pi/2)+v*1.05,34,8,v*.3) for q,v in ((12,1),(24,-1),(40,1))]; m.lisc(1,X(cx),Y(cy)+e*58,e*pi/2,26,7)
            m.kwiat(2,X(cx),Y(cy),13,6,.15)
        for e in (-1,1):
            for j in range(10): m.lisc(1,X(e*.560),Y((j+.5)/10),(0 if e>0 else pi)-.35*e,.110*s,.021*s,e*.4); m.kolo(2,X(e*.575),Y(j/10),.010*s)
    _nar('p-kapa',[['#4b2c22','#54342a','#42261d'],['#dcc9a5','#d1bc95','#e6d6b8'],['#a87a4a','#b4865a']],F,R,ziarno=172,kat=.4)
def krata():   # gruby koc w kratę: oliwka, musztarda, brąz i ecru, splot skośny
    B=[(0,.055,2),(.055,.075,3),(.12,.135,1),(.17,.215,1),(.235,.245,3)]
    def F(x,y):
        a=np.abs((x+.25)%.5-.25); b=np.abs(y%.5-.25); P=np.zeros(x.shape,int); Q=P.copy()
        for u,v,k in B: P[(a>=u)&(a<v)]=k; Q[(b>=u)&(b<v)]=k
        t=(np.floor((x*512+y*512)/5)%2)==0; return np.where(t,P,Q)
    _nar('p-krata',[['#6b6a3a','#747244','#605f32'],['#c0923c','#b3862f'],['#4c3325','#573b2b'],['#dccdaa','#d2c199']],F,ziarno=173,kat=pi/4,g=(2.4,3.6))
def zygzakn():   # szydełkowy koc: ceglane i kremowe fale, trochę brązu
    T=[(3,.085),(0,.055),(1,.030),(0,.055),(2,.025)]
    def F(x,y):
        t=np.abs((x/.25)%1*2-1); v=(y+.085*t)%.25; O=np.zeros(x.shape,int); c=0
        for k,w in T: O[(v>=c)&(v<c+w)]=k; c+=w
        return O
    _nar('p-zygzak',[['#e8dcc4','#ded0b4','#f0e6d2'],['#b5552f','#a94c28'],['#5e3a2a','#6a4432'],['#a8482b','#b5552f','#9b3f25']],F,z=22000,ziarno=174,dl=(8,12),g=(5,7.5),kat=.4,roz=.3,f=.07)
# ---------- DYWANY: cały dywan na jednym obrazie ----------
def _dyw(n,PAL,F,rys=None,W=768,H=512,ziarno=180,krok=0,z=0):
    p=Plotno(W,H,PAL[0][0],ziarno)
    def G(X,Y):
        if krok: X=np.floor(X/krok)*krok+krok/2; Y=np.floor(Y/krok)*krok+krok/2
        return F(X-W/2,Y-H/2,np.minimum(W/2-np.abs(X-W/2),H/2-np.abs(Y-H/2)))
    m=Mapa(p,pole(p,G,1.6))
    if rys: rys(m,W/2,H/2)
    runo(p,m.M,PAL,z or int(W*H*.075),(5,8),(3,4.4),roz=.35,kr=.85); p.laserunek(PAL[0][0],90,.10); p.faktura(.055); p.zapisz(n)
def kilim():   # kilim jak z Cepelii: poprzeczne pasy, schodkowe romby i grzebienie
    U=[(0,62,0),(62,70,2),(70,88,3),(88,96,2),(96,176,1),(176,184,2),(184,196,4),(196,204,2),(204,284,0),(284,292,2),(292,312,3),(312,320,2),(320,384,1)]
    def F(x,y,d):
        a=np.abs(x); O=np.zeros(x.shape,int)
        for u,v,k in U: O[(a>=u)&(a<v)]=k
        def romb(c,per,R,K):
            t=np.abs((y+per/2)%per-per/2); e=np.abs(a-c)+t
            for r_,k in zip(R,K): O[(e<r_)&(np.abs(a-c)<40)]=k
        t=np.abs((y+64)%128-64); e=a+t
        for r_,k in ((58,2),(50,1),(34,4),(18,0)): O[(e<r_)&(a<62)]=k
        romb(136,85.4,(38,28,14),(0,2,3)); romb(244,128,(40,32,20,8),(2,3,0,2)); z=((y//12)%2==0); O[(a>=184)&(a<196)&z]=0; O[(a>=70)&(a<88)&(((y+a)//12)%2==0)]=4; O[(a>=296)&(a<308)&z]=1; q=np.abs((y+32)%64-32); O[(a>=330)&(a<374)&(np.abs(a-352)+q<20)]=0; O[(a>=330)&(a<374)&(np.abs(a-352)+q<9)]=2; return O
    _dyw('p-dywan-kilim',[['#e0cfab','#d5c299','#e9dbbd'],['#a94a2a','#b55633','#9c4124'],['#3c2a26','#473330'],['#c18a3a','#b57e30','#cd9848'],['#6d7050','#787b5a']],F,ziarno=181,krok=4)
def dywan_kola():   # lata siedemdziesiąte: wielkie zaokrąglone kwadraty jeden w drugim
    def F(x,y,d):
        O=np.zeros(x.shape,int); s=236
        for i in (-1,0,1):
            for j in (-.5,.5):
                X,Y=np.abs(x-i*s),np.abs(y-j*s); e=(X**3.2+Y**3.2)**(1/3.2); K=((108,1),(88,2),(66,3),(46,0),(26,1)) if (i+int(j+.5))%2 else ((108,3),(88,0),(66,1),(46,2),(26,3))
                for r_,k in K: O[e<r_]=k
        return O
    _dyw('p-dywan-kola',[['#4a2c20','#54342a','#412619'],['#c0602a','#b55723','#cc6e36'],['#e0c794','#d6bb84','#ead4a8'],['#8a4a26','#96542e']],F,ziarno=182)
def dywan_ramka():   # miodowe pole, dwie ciemne ramki, w rogach gałązki, pośrodku wieniec
    def F(x,y,d): O=np.zeros(x.shape,int); O[d<20]=1; O[(d>=46)&(d<56)]=1; O[(d>=66)&(d<70)]=2; return O
    def R(m,cx,cy):
        for sx in (-1,1):
            for sy in (-1,1):
                x,y=cx+sx*292,cy+sy*164; b=np.arctan2(-sy,-sx)
                for q in (-.95,-.48,0,.48,.95): m.lisc(1,x+np.cos(b+q)*12,y+np.sin(b+q)*12,b+q,88-abs(q)*20,13)
                for q in (-.72,-.24,.24,.72): m.kolo(2,x+np.cos(b+q)*76,y+np.sin(b+q)*76,6)
                m.kwiat(2,x,y,17,5,.2); m.kolo(1,x,y,7)
        for q in range(12): f=q*pi/6; m.lisc(1,cx+np.cos(f)*52,cy+np.sin(f)*44,f,58,12); m.kolo(2,cx+np.cos(f+pi/12)*100,cy+np.sin(f+pi/12)*88,6)
        m.kwiat(1,cx,cy,42,8,.16); m.kwiat(2,cx,cy,31,8,.18); m.kwiat(1,cx,cy,14,6,.2)
    _dyw('p-dywan-ramka',[['#b98434','#c08c3c','#ae7a2c'],['#43291f','#4d3126'],['#dfc48c','#d4b67a']],F,R,ziarno=184)
def dywan_pikas():   # nowoczesny dywan z lat sześćdziesiątych: nieregularne płaszczyzny szarości i jedna musztardowa, czarne linie
    def F(x,y,d): return np.zeros(x.shape,int)
    def R(m,cx,cy):
        P=lambda L:[(cx+a,cy+b) for a,b in L]
        m.k(1,P([(-384,-256),(-150,-256),(-96,-60),(-210,70),(-384,20)])); m.k(3,P([(-96,-60),(-150,-256),(70,-256),(120,-120),(20,-10)])); m.k(2,P([(20,-10),(120,-120),(250,-60),(230,90),(90,130),(-20,80)])); m.k(1,P([(230,90),(250,-60),(384,-110),(384,256),(190,256)])); m.k(4,P([(-210,70),(-96,-60),(-20,80),(-70,256),(-260,256)]))
        for L in ([(-150,-262),(-96,-60),(-20,80),(-70,262)],[(-390,20),(-210,70),(-96,-60),(20,-10),(120,-120),(70,-262)],[(-20,80),(90,130),(230,90),(190,262)],[(120,-120),(250,-60),(390,-110)],[(230,90),(250,-60)]):
            for a,b in zip(L[:-1],L[1:]): a,b=np.array(a),np.array(b); n=np.array([-(b-a)[1],(b-a)[0]])/np.hypot(*(b-a))*3.2; e=(b-a)/np.hypot(*(b-a))*3; m.k(5,P([a+n-e,b+n+e,b-n+e,a-n-e]))
    _dyw('p-dywan-pikas',[['#d9ccb1','#cfc0a2'],['#8d8579','#99917f','#827a6e'],['#c49636','#b88a2c'],['#5c5550','#66605a'],['#b3a68f','#a99b82'],['#2c2726','#352f2d']],F,R,ziarno=185)
# --- dywany „perskie” z fabryki (zdjęcia autora 2026-12-27): wzór rysowany w jednej ćwiartce i odbity, na siatce węzłów co 3 px ---
class Pers:
    def __init__(s,n,PAL,ziarno,W=1152,H=768): s.n,s.PAL,s.W,s.H=n,PAL,W,H; s.p=Plotno(W,H,PAL[0][0],ziarno); s.m=Mapa(s.p); Y,X=np.mgrid[0:H,0:W]+.5; s.x,s.y=np.abs(X-W/2),np.abs(Y-H/2); s.d=np.minimum(W/2-s.x,H/2-s.y); s.t=np.arctan2(s.y,s.x)
    def pas(s,a,b,k): s.m.M[(s.d>=a)&(s.d<b)]=k
    def ziarnka(s,a,b,k,per=18,w=5):   # wąski szlaczek z małych rombów
        L=np.where(s.W/2-s.x<s.H/2-s.y,s.y,s.x); e=np.abs((L+per/2)%per-per/2)+np.abs(s.d-(a+b)/2); s.m.M[(s.d>=a)&(s.d<b)&(e<w)]=k
    def fala(s,a,b,n,g,pot=.7): return np.hypot(s.x/a,s.y/b)/(1-g*(1-np.abs(np.cos(n*s.t))**pot))   # obrys z wypukłych łuków; <1 w środku
    def P(s,dx,dy): return s.W/2-dx,s.H/2-dy   # punkt liczony od środka dywanu, w lewo i w górę
    def roz(s,x,y,R,K,n=8,a=.12): [s.m.kwiat(k,x,y,R*(1-i*.23),n,a) for i,k in enumerate(K)]
    def palm(s,x,y,f,R,K):   # palmeta: wachlarz płatków z nasadą
        for j,k in enumerate(K): q=1-j*.27; [s.m.lisc(k,x-np.cos(f)*R*.25,y-np.sin(f)*R*.25,f+a,R*1.25*q*(1-abs(a)*.18),R*.26*q,0) for a in (-1.15,-.6,0,.6,1.15)]
    def gal(s,x,y,f,l,k,kk,g=.6):   # zgięta gałązka z listkami, na końcu kwiatek
        L=[(x+np.cos(f+g*t)*l*t,y+np.sin(f+g*t)*l*t) for t in (0,.35,.7,1)]; s.m.luk(k,L,4)
        for i in (1,2): [s.m.lisc(k,*L[i],f+g*i*.45+e*.9,l*.30,l*.085) for e in (-1,1)]
        s.roz(*L[3],l*.17,kk,6,.18)
    def szlak(s,c,nx,ny,A,B):   # środek szlaku w odległości c od brzegu; motywy na przemian, w narożniku zawsze pierwszy
        for i in range(nx+1): (A if i%2==0 else B)(c+i*(s.W/2-c)/nx,c,-pi/2)
        for i in range(1,ny+1): (A if i%2==0 else B)(c,c+i*(s.H/2-c)/ny,pi)
    def wypelnij(s,tlo,k,kk,odst=30,prob=1500):   # drobne kwiaty i listki w wolnych miejscach pola, gęsto jak na prawdziwym dywanie
        g=np.random.default_rng(77); M=s.m.M; B=[]; h=int(odst*.62)
        for _ in range(prob):
            x,y=int(g.integers(104,s.W//2-6)),int(g.integers(104,s.H//2-6))
            if (M[max(y-h,0):y+h,max(x-h,0):x+h]!=tlo).any() or any((x-a)**2+(y-b)**2<odst**2 for a,b in B): continue
            B.append((x,y)); f=g.uniform(0,2*pi); j=len(B)
            if j%3: [s.m.lisc(k,x,y,f+e,odst*.52,odst*.13,0) for e in (0,2.3,3.9)]; s.roz(x,y,odst*.27,kk[j%len(kk)],6,.2)
            else: s.gal(x-np.cos(f)*odst*.4,y-np.sin(f)*odst*.4,f,odst*.8,k,kk[0],.5)
    def koniec(s,q=3):
        M=s.m.M; w,h=s.W//2,s.H//2; M[:,w:]=M[:,:w][:,::-1]; M[h:]=M[:h][::-1]; M=np.kron(M[q//2::q,q//2::q],np.ones((q,q),int))[:s.H,:s.W]
        runo(s.p,M,s.PAL,int(s.W*s.H*.088),(4,6.5),(2.6,3.8),roz=.35,kr=.9); s.p.laserunek(s.PAL[0][0],120,.07); s.p.faktura(.05); s.p.zapisz(s.n)
def dywan_krem():   # kremowe, falowane pole, granatowe narożniki, medalion w winie i granacie, szlak z kwadratów i rozet
    z=Pers('p-dywan-krem',[['#e6dac0','#dccfb2','#efe5cf'],['#28304a','#2f3854','#222940'],['#d8c6a0','#cdb98f'],['#a98257','#9d774c','#b48e64'],['#6b2730','#762f38','#5f2029'],['#4c5138','#565b41']],201); m=z.m; M=m.M
    M[:]=1; e=z.fala(452,286,6,.12); M[e<1.05]=3; M[e<1.0]=2; M[e<.955]=3; M[e<.915]=0
    for t in np.arange(6)*pi/12+pi/24: x,y=z.P(np.cos(t)*372,np.sin(t)*236); z.gal(x,y,t+pi/2+.5,58,3,(3,4),.7); z.gal(x,y,t-pi/2-.5+pi,44,5,(3,2),-.6) if 0 else None
    for dx,dy in ((440,262),(392,300),(470,206)): z.roz(*z.P(dx,dy),27,(2,3,4),7)
    for dx,dy,f in ((470,300,.3),(420,268,2.4),(330,322,.1),(486,150,1.7)): z.gal(*z.P(dx,dy),f,50,2,(2,3))
    g=z.fala(176,128,5,.13); M[g<1.06]=2; M[g<1]=1; M[g<.90]=4; M[g<.66]=3; M[g<.58]=4; h=z.fala(76,58,4,.2); M[h<1.12]=2; M[h<1]=1; M[h<.62]=3; M[h<.36]=2
    for q in (0,1): f=pi if q==0 else -pi/2; a=(188,0) if q==0 else (0,136); x,y=z.P(*a); z.palm(x,y,f,44,(4,3)); z.gal(*z.P(*((214,24) if q==0 else (30,160))),f+.5,52,5,(4,3))
    for t in (.45,.85,1.15): x,y=z.P(np.cos(t)*192,np.sin(t)*142); z.gal(x,y,pi+t,58,3,(4,3))
    z.pas(0,10,2); z.pas(10,24,5); z.ziarnka(10,24,2); z.pas(24,88,2); z.pas(88,102,1); z.ziarnka(88,102,2)
    A=lambda x,y,f:(m.k(1,[(x-27,y-27),(x+27,y-27),(x+27,y+27),(x-27,y+27)]),z.roz(x,y,24,(3,4,2),8,.16)); B=lambda x,y,f:z.roz(x,y,21,(3,2,5),6,.2); z.szlak(56,8,6,A,B); z.wypelnij(1,2,((3,4),(2,3)),30); z.wypelnij(0,3,((4,3),(5,3)),46); z.koniec()
def dywan_braz():   # rdzawe pole w miodowej, falowanej ramie, czarne narożniki, rozłożysty medalion
    z=Pers('p-dywan-braz',[['#7c3a22','#86432a','#71331d'],['#2a201d','#332825','#231a18'],['#e2cfa3','#d7c193','#eadbb8'],['#c08b47','#b57f3c','#cb9854'],['#a5562c','#b06236'],['#8a6a3e','#967548']],202); m=z.m; M=m.M
    M[:]=1; e=z.fala(456,290,4,.17,.6); M[e<1.05]=2; M[e<1.02]=3; M[e<.915]=2; M[e<.89]=0
    for dx,dy,R in ((448,262,30),(384,304,20),(486,192,20)): z.palm(*z.P(dx,dy),pi*.75 if R>20 else pi/4,R+8,(3,2,4))
    for dx,dy,f in ((330,318,.2),(420,296,2.6),(480,232,1.4),(488,140,1.8)): z.gal(*z.P(dx,dy),f,48,3,(2,4))
    E=np.abs(z.x)/262+np.abs(z.y)/176; r=1-.10*np.abs(np.sin((z.x/262-z.y/176)*9)); g=E/r; M[g<1.0]=2; M[g<.90]=3; M[g<.70]=1; M[g<.64]=3; h=z.fala(98,74,4,.18); M[h<1.10]=2; M[h<1.0]=4; M[h<.72]=1; M[h<.44]=3; M[h<.24]=2
    for a,f in (((272,0),pi),((0,184),-pi/2)): x,y=z.P(*a); z.palm(x,y,f,40,(2,3,1))
    for dx,dy,f in ((300,70,3.4),(236,150,3.9),(120,190,4.3),(340,30,2.7)): z.gal(*z.P(dx,dy),f,62,3,(2,4))
    for dx,dy in ((176,0),(0,118)): z.roz(*z.P(dx,dy),24,(2,4,3),6,.2)
    z.pas(0,12,0); z.pas(12,24,1); z.ziarnka(12,24,2,14,4); z.pas(24,86,3); z.pas(86,98,1); z.ziarnka(86,98,2,14,4); z.pas(98,102,2)
    A=lambda x,y,f:z.roz(x,y,29,(1,2,3,4),8,.13); B=lambda x,y,f:([m.k(0,[(x+a-7,y+b),(x+a,y+b-7),(x+a+7,y+b),(x+a,y+b+7)]) for a,b in ((-11,0),(11,0),(0,-11),(0,11))],z.gal(x+(0 if abs(f+pi/2)<.1 else 0),y,f+pi/2,30,1,(1,2),.3)); z.szlak(55,6,4,A,B); z.wypelnij(1,3,((2,4),(4,2)),30); z.wypelnij(0,3,((2,1),(1,2)),44); z.koniec()
def _lak(z,K):   # pole w kwiaty bez medalionu: rozety, palmety i pnącza rozłożone na siatce
    for (dx,dy,f) in ((0,0,0),(196,0,pi),(392,0,pi),(0,150,-pi/2),(196,214,-pi/2),(392,170,pi*.8),(98,82,pi*1.2),(294,96,pi*.9)):
        for g,l in ((f+.9,86),(f-1.0,86)): z.gal(*z.P(dx,dy),g,l,K[3],(K[1],K[2]),.8 if g>f else -.8)
    for i,(dx,dy,R) in enumerate(((0,0,42),(196,0,38),(392,0,38),(0,150,38),(196,214,34),(392,170,40),(98,82,24),(294,96,28),(98,232,22),(294,232,24),(460,90,22),(460,240,24),(98,160,16),(294,24,14))):
        x,y=z.P(dx,dy)
        if i in (1,3,5): z.palm(x,y,(pi if i==1 else -pi/2 if i==3 else pi*.8),R,(K[1],K[2],K[4]))
        else: z.roz(x,y,R,(K[1],K[2],K[4],K[1]) if R>30 else (K[1],K[5],K[2]),8 if R>30 else 6,.15)
def dywan_bordo():   # wiśniowe pole w kwiaty, miodowy szlak z granatowymi rozetami
    z=Pers('p-dywan-bordo',[['#69192b','#742033','#5d1424'],['#e0cfa8','#d4c197'],['#bb8438','#af782f','#c79146'],['#23263a','#2b2f46'],['#8a3a34','#96443c'],['#c9a566','#bd9857']],203); m=z.m; z.m.M[:]=0; _lak(z,(0,1,2,3,3,5))
    z.pas(0,14,0); z.pas(14,28,1); z.ziarnka(14,28,3,16,5); z.pas(28,96,2); z.pas(96,110,1); z.ziarnka(96,110,0,16,5); z.pas(110,114,3)
    A=lambda x,y,f:z.roz(x,y,29,(3,1,2,3),9,.16); B=lambda x,y,f:(z.palm(x,y,f+pi,26,(3,4)),[z.gal(x+(e*22 if abs(f+pi/2)<.1 else 0),y+(0 if abs(f+pi/2)<.1 else e*22),f+(0 if e<0 else pi),22,3,(1,0),.4) for e in (-1,1)]); z.szlak(62,6,4,A,B); z.wypelnij(0,3,((2,1),(1,4)),36); z.koniec()
def dywan_wino():   # ciemnoczerwone pole z pnączami, kremowy szlak
    z=Pers('p-dywan-wino',[['#5e151c','#681b22','#541016'],['#ddcdab','#d1bf9a'],['#b48a6c','#a87d5f'],['#8e4a3e','#9a5548'],['#5c5f52','#676a5c'],['#c2ab84','#b69f77']],204); m=z.m; m.M[:]=0; _lak(z,(0,1,2,3,4,5))
    z.pas(0,14,0); z.pas(14,26,5); z.ziarnka(14,26,3,16,5); z.pas(26,98,1); z.pas(98,110,5); z.ziarnka(98,110,0,16,5)
    A=lambda x,y,f:(z.palm(x,y,f,31,(4,3,1))); B=lambda x,y,f:z.roz(x,y,18,(3,5,4),6,.2); z.szlak(62,8,6,A,B)
    for i in range(8): z.gal(62+(i+.5)*(z.W/2-62)/8,62+(12 if i%2 else -12),pi if i%2 else 0,20,4,(3,2),.5)
    z.wypelnij(0,3,((1,2),(5,4)),36); z.koniec()
def dywan_schodki():   # układ schodkowy: czerwone pole, kremowe narożniki, granatowy medalion o ząbkowanym brzegu
    z=Pers('p-dywan-schodki',[['#8a2029','#942931','#7d1a23'],['#262a38','#2f3444'],['#e4dac4','#d9ceb4'],['#c98663','#bd7a57'],['#4f7690','#5b829b'],['#d6b684','#c9a873']],205); m=z.m; M=m.M; sch=lambda v,q:np.floor(v/q)*q
    M[:]=0; e=sch(z.x,26)/440+sch(z.y,20)/300; M[(e>1.17)]=1; M[(e>1.22)]=2; M[(z.x>404)&(z.y>214)]=4; M[(z.x>424)&(z.y>232)]=0
    for dx,dy,f in ((350,262,1.2),(300,286,.2),(448,150,1.4),(400,196,2.2)): z.gal(*z.P(dx,dy),f,46,1,(3,0))
    e=sch(z.x,22)/300+sch(z.y,17)/196; M[(e<1.0)&(z.y<150)&(z.x<246)]=5; M[(e<.965)&(z.y<142)&(z.x<238)]=1; o=np.maximum(np.maximum(z.x/150,z.y/98),(z.x/150+z.y/98)/1.32); M[o<1.05]=5; M[o<1]=0; M[o<.42]=1; M[o<.33]=4; M[o<.22]=5; M[o<.12]=0
    for dx,dy,f in ((88,0,pi),(0,62,-pi/2)): z.palm(*z.P(dx,dy),f,30,(3,2))
    for dx,dy,f in ((66,44,3.9),): z.gal(*z.P(dx,dy),f,42,4,(3,2))
    for dx,dy in ((196,0),(196,62),(120,116),(50,124)): z.roz(*z.P(dx,dy),15,(3,2,0),6,.18)
    z.m.luk(4,[z.P(246,0),z.P(330,0)],5); z.palm(*z.P(346,0),pi,36,(1,5,4))
    for dx,dy,f in ((300,70,3.5),(270,128,4.0),(180,176,4.4),(400,60,2.9),(80,190,4.6)): z.gal(*z.P(dx,dy),f,52,5 if dx%20 else 2,(3,4))
    z.pas(0,16,0); z.pas(16,30,2); z.ziarnka(16,30,0,16,5); z.pas(30,88,1); z.pas(88,102,2); z.ziarnka(88,102,0,16,5); z.pas(102,106,1)
    A=lambda x,y,f:z.roz(x,y,24,(3,2,0,5),8,.16); B=lambda x,y,f:z.gal(x+(-20 if abs(f+pi/2)<.1 else 0),y+(0 if abs(f+pi/2)<.1 else -20),0 if abs(f+pi/2)<.1 else pi/2,40,3,(4,2),.3); z.szlak(59,10,6,A,B); z.wypelnij(0,5,((2,1),(3,2),(4,2)),40); z.wypelnij(2,4,((0,5),(3,1)),32); z.koniec()
def chodnik():   # czerwony chodnik na korytarz 0,9 x 2,9 m: rząd medalionów i szlak
    def okt(x,y,a,b,s): return np.maximum(np.maximum(np.abs(x)/a,np.abs(y)/b),(np.abs(x)/a+np.abs(y)/b)/s)
    def F(x,y,d):
        O=np.zeros(x.shape,int); O[d<52]=1; O[d<10]=2; O[(d>=16)&(d<20)]=2; O[(d>=46)&(d<52)]=2; g=(d>=22)&(d<44); L=np.where(160-np.abs(y)<=512-np.abs(x),x,y); v=d-33; k=(L+20)%40-20; e=okt(k,v,12,9,1.3); O[g&(e<1)]=3; O[g&(e<.45)]=1
        c=(x+85.3)%170.6-85.3; e=okt(c,y,78,90,1.25); P=d>=52
        for r_,k_ in ((1,2),(.94,1),(.72,2),(.66,0),(.42,3),(.34,2),(.2,1)): O[P&(e<r_)]=k_
        c2=x%170.6-85.3; e=okt(c2,np.abs(y)-86,26,24,1.2); O[P&(e<1)&(okt(c,y,78,90,1.25)>1.05)]=2; O[P&(e<.7)&(okt(c,y,78,90,1.25)>1.05)]=3; return O
    _dyw('p-chodnik',[['#6e2028','#782630','#641a22'],['#2f2a38','#393344'],['#d6c29c','#cbb58c'],['#a9713c','#b57d46']],F,W=1024,H=320,ziarno=186,krok=4)
# ---------- TAPETY ----------
def tapeta_paski():   # pasy ozdobne ton w ton: dwie wstążki plotą rząd owali, w każdym kwiat z liśćmi; między pasami drobny prążek
    S=512; p=Plotno(S,S,'#e6dbc2',169); r=p.r; p.podmalowka(['#e7dcc4','#e2d6bb'],70,kr=.25,kat=pi/2,rozrzut=.1); f=p.szum(90)[:,0]*1.0; X=np.arange(S)[None]+.5
    pas=lambda c,w,k,kr:p.naloz((1-gladko(np.abs((X-c-f[:,None]+S/2)%S-S/2)-w/2,-.8,.8))*kr*(.85+.15*p.pap),p.odcien(k,.01))
    for c,b,A,B in ((128,'#dccfaa','#ad8f55','#c5ab74'),(384,'#d6d5c4','#8d988c','#a9b1a4')):
        pas(c,120,b,.75); [pas(c+s*66,3.4,'#a98d52',.75) for s in (-1,1)]; [pas(c+s*74,2,'#8f9a93',.7) for s in (-1,1)]; m=Mapa(p); n=3; q=S/n
        for s in (-1,1): Y=np.linspace(0,S,37); m.luk(1,[(c+s*40*np.sin(pi*y/q),y) for y in Y[:19]],5.5); m.luk(1,[(c+s*40*np.sin(pi*y/q),y) for y in Y[18:]],5.5)
        for j in range(n):
            y=(j+.5)*q; m.kwiat(1,c,y-6,19,8,.12); m.kwiat(0,c,y-6,13,8,.12); m.kwiat(2,c,y-6,9,5,.2); m.luk(2,[(c,y+14),(c+2,y+34),(c,y+54)],3)
            for s in (-1,1): m.lisc(2,c,y+40,-pi/2+s*1.0,28,6,-s*.3); m.lisc(2,c+s*2,y-26,-pi/2+s*.5,26,5,s*.2); m.lisc(1,c+s*44,y+2,-pi/2-s*.2,26,5,s*.4); m.lisc(1,c+s*44,y-2,pi/2+s*.2,26,5,-s*.4)
            m.kwiat(1,c,j*q,9,4,.2); m.kolo(0,c,j*q,3.4)
        for i,k in ((1,A),(2,B)): p.naloz(gaussian_filter((m.M==i).astype(float),.8,mode='wrap')*.8,rgb(k))
    for c in (0,256): [pas(c+d,1.8,'#c6b78f',.6) for d in (-36,-24,-12,0,12,24,36)]
    p.ogranicz(.6); p.faktura(.03); p.zapisz('s-tapeta-prl-paski')
def tapeta_galazki():   # ciepła tapeta w drobne, stojące gałązki, rzędy na mijankę
    S=512; p=Plotno(S,S,'#dfc39a',168); r=p.r; p.podmalowka(['#e0c59d','#d9bb90'],70,kr=.3); m=Mapa(p); n=4
    for i in range(n):
        for j in range(4):
            x,y=(i+.5+.5*(j%2))*S/n,(j+.62)*S/4; e=1 if (i+j)%2 else -1; m.luk(1,[(x,y+44),(x+e*4,y+10),(x-e*3,y-34)],3.2)
            for q,t in ((-1,32),(1,20),(-1,4),(1,-8)): m.lisc(1,x,y+t,-pi/2+q*.85,30,6.5,-q*.3)
            for dx,dy,R in ((-e*3,-44,13),(e*18,-24,9),(-e*20,-14,8)): m.kwiat(2,x+dx,y+dy,R,5,.24,r.uniform(0,6)); m.kolo(3,x+dx,y+dy,R*.32)
    for i,k in ((1,'#a9763f'),(2,'#b5583a'),(3,'#f0dcb6')): p.naloz(gaussian_filter((m.M==i).astype(float),.7,mode='wrap')*(.82+.12*p.pap),rgb(k))
    p.faktura(.035); p.zapisz('s-tapeta-prl-galazki')
def skos():   # boazeria w jodełkę: deski na ukos, zbiegają się pod cienką listwą; kafel 2,2 m, dwa pola po 1,1 m
    S=1024; h=S//2; N=16; pv=S/N; p=Plotno(S,S,'#6d4430',193); r=p.r; B=['#6d4430','#774b33','#623b2a','#7c5138']
    for pol,sg in ((0,-1),(1,1)):
        x0=pol*h; H=np.zeros((S,S)); H[:,x0:x0+h]=1; ya=lambda y,x:y+sg*(x-x0)   # wznosi się ku środkowej listwie
        with p.w_masce(H):
            for i in range(N):
                y=i*pv; k=p.odcien(B[r.integers(4)],.07,.012); M=p.plama([(x0-4,ya(y+1.6,x0-4)),(x0+h+4,ya(y+1.6,x0+h+4)),(x0+h+4,ya(y+pv-1.6,x0+h+4)),(x0-4,ya(y+pv-1.6,x0-4))],k,1,.9,.4)
                with p.w_masce(M):
                    for _ in range(26): t=r.uniform(-60,h); l=r.uniform(120,380); q=y+r.uniform(3,pv-3); p.pociagnij([(x0+t+u*l,ya(q+1.5*np.sin(u*5),x0+t+u*l)) for u in np.linspace(0,1,6)],r.uniform(1.4,7),p.odcien('#442519' if r.random()<.62 else '#9a6a49',.05),kr=r.uniform(.18,.42),suche=.4,wlos=.5,docisk=(.2,1,.1))
                for d,c,q,g in ((0,'#24130d',.95,4),(4.5,'#9a6a49',.4,2.6)): p.pociagnij([(x0+t,ya(y+d,x0+t)) for t in np.linspace(-6,h+6,8)],g,rgb(c),kr=q,suche=.05,wlos=.1,docisk=(1,1,1))
    for x in (0,h):
        p.plama([(x-11,-20),(x+11,-20),(x+11,S+20),(x-11,S+20)],p.odcien('#6a412d',.02),1,1,.5); [p.pociagnij([(x+d,y) for y in np.linspace(-10,S+10,9)],g,rgb(c),kr=q,suche=.1,docisk=(1,1,1)) for d,c,q,g in ((-11,'#24130d',.8,3),(11,'#24130d',.9,4),(-6,'#a1704e',.5,4),(3,'#4a2a1c',.35,4))]
    p.faktura(.025); p.zapisz('s-boazeria-skos')
# ---------- POSADZKI ----------
def _plyta(p,P,k,szkl,zm):   # jedna płytka: podstawa, ciemniejszy skraj, miękki błysk szkliwa
    M=p.plama(P,k,1,.9,.5); P=np.array(P); c=P.mean(0); R=np.ptp(P,axis=0).max(); r=p.r
    with p.w_masce(M):
        for _ in range(3): p.kreska(*(c+r.normal(0,R*.2,2)),r.uniform(0,pi),R*.9,R*.4,np.clip(k*r.uniform(1-zm,1+zm),0,1),kr=.35,suche=.3,wlos=.4)
        p.kreska(c[0]-R*.12,c[1]-R*.2,-.5+r.normal(0,.2),R*.6,R*.16,rgb(szkl),kr=.28,suche=.5); p.kreska(c[0],P[:,1].max()-2,0,R,3.4,k*.8,kr=.45,suche=.2,luk=.01); p.kreska(P[:,0].max()-2,c[1],pi/2,R,3,k*.85,kr=.35,suche=.2,luk=.01)
def terakota():   # ośmiokąty 10 cm z małymi, ciemnymi kwadratami na ukos: najzwyklejsza posadzka łazienki i kuchni; kafel 0,8 m
    S=1024; p=Plotno(S,S,'#8f877a',190); r=p.r; n=8; s=S/n; c=s*.25; g=2.6
    for i in range(n):
        for j in range(n):
            x,y=i*s,j*s; a=g; b=s-g; P=[(x+c,y+a),(x+s-c,y+a),(x+b,y+c),(x+b,y+s-c),(x+s-c,y+b),(x+c,y+b),(x+a,y+s-c),(x+a,y+c)]; _plyta(p,P,p.odcien(['#ddd2bd','#d6cab3','#e3d9c6','#d9ccb4'][r.integers(4)],.025,.004),'#f6f0e2',.03)
            q=c-g*1.6; _plyta(p,[(x,y-q),(x+q,y),(x,y+q),(x-q,y)],p.odcien('#3b3338',.05),'#8a7f86',.06)
    p.laserunek('#a88a66',120,.06); p.faktura(.02); p.zapisz('s-terakota')
def szachownica():   # terakota 10 cm w dwóch brązach, na zaplecza i kuchnie; kafel 0,8 m
    S=768; p=Plotno(S,S,'#6d6056',191); r=p.r; n=8; s=S/n; g=2
    for i in range(n):
        for j in range(n): _plyta(p,[(i*s+g,j*s+g),(i*s+s-g,j*s+g),(i*s+s-g,j*s+s-g),(i*s+g,j*s+s-g)],p.odcien(['#cdb58f','#c5ab83'][r.integers(2)] if (i+j)%2 else ['#7b4331','#723c2b'][r.integers(2)],.035),'#e8d6b8' if (i+j)%2 else '#a76a52',.04)
    p.faktura(.02); p.zapisz('s-szachownica')
def pcv():   # wykładzina PCV w plecionkę: jasne, korkowe prostokąty w gęstych, brązowych listwach; moduł 16 cm, kafel 1,28 m
    S=1024; p=Plotno(S,S,'#a77a45',192); r=p.r; p.podmalowka(['#a87b46','#a07340','#b0834d'],60,kr=.4); m=S/8; Mj=np.zeros((S,S))
    pr=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for i in range(8):
        for j in range(8):
            x,y=i*m,j*m; h=(i+j)%2; k=lambda c:p.odcien(c,.03)
            for q,(u,v) in enumerate(((0,.27),(.27,.73),(.73,1))):
                P=pr(x+1,y+u*m+1,x+m-1,y+v*m-1) if h else pr(x+u*m+1,y+1,x+v*m-1,y+m-1); K=k('#d2ae72' if q==1 else ['#a5763f','#9c6e39','#ad7f49'][r.integers(3)]); M=p.plama(P,K,.95,1,.6)
                if q==1: Mj=np.maximum(Mj,M)
                else:
                    with p.w_masce(M): [p.kreska(x+m*r.uniform(.1,.9),y+m*r.uniform(.1,.9),0 if h else pi/2,m*.8,r.uniform(1.6,3.4),k('#855a2c' if r.random()<.6 else '#c19458'),kr=.4,suche=.5,luk=.01) for _ in range(12)]
    with p.w_masce(Mj):
        for _ in range(9000): p.kreska(r.uniform(0,S),r.uniform(0,S),r.uniform(0,pi),r.uniform(3,7),r.uniform(2,3.6),p.odcien(['#b58c50','#e3c48e','#a67c42'][r.integers(3)],.04),kr=r.uniform(.3,.65),suche=0)
    p.ogranicz(.5); p.faktura(.02); p.zapisz('s-pcv-plecionka')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
