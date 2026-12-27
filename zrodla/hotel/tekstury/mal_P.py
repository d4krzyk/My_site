# TEKSTURY PRL (2026-12-27): forniry na połysk, obicia i narzuty, dywan, tapety, linoleum, płytki. Wzory proste i duże, ale każdy malowany ręką
from pedzle import *; import sys; from mal_B2 import runo,pole,oblok
def fornir(n,B,C,J,z,S=512,fala=7,gest=1,plomien=0):   # jeden arkusz bez desek: spokojne, pionowe pasma i cienkie, urywane słoje
    p=Plotno(S,S,B[0],z); r=p.r; p.podmalowka(B,46,n=170,kat=pi/2,rozrzut=.03,kr=.55,luk=.02)
    w=p.szum(90)[:,0]*fala; pas=lambda x,y:x+w[int(y)%S]*np.sin(x*.012+1)
    for _ in range(int(34*gest)):   # szerokie, miękkie pasma
        x=r.uniform(0,S); y=r.uniform(0,S); l=r.uniform(260,480); p.pociagnij([(pas(x,y+t*l),y+t*l) for t in np.linspace(0,1,7)],r.uniform(9,24),p.odcien(C if r.random()<.6 else J,.04),kr=r.uniform(.16,.34),suche=.4,wlos=.7,docisk=(.3,1,.3))
    for _ in range(int(230*gest)):
        x=r.uniform(0,S); y=r.uniform(0,S); l=r.uniform(90,330); p.pociagnij([(pas(x,y+t*l)+r.normal(0,.3),y+t*l) for t in np.linspace(0,1,6)],r.uniform(1.3,3),p.odcien(C if r.random()<.72 else J,.05),kr=r.uniform(.22,.5),suche=r.uniform(.2,.7),wlos=.3,docisk=(.2,1,.1))
    for _ in range(plomien):   # rozlana czeczota: szerokie, wygięte języki
        cx,cy=r.uniform(0,S,2); m=r.uniform(26,44)
        for q in range(5):
            h=8+q*m*.32; t=q*r.uniform(22,30); P=[(cx-h*1.1,cy+70),(cx-h,cy-t*.2),(cx-h*.5,cy-t*.8-14),(cx+r.normal(0,2),cy-t-26),(cx+h*.55,cy-t*.8-12),(cx+h,cy-t*.1),(cx+h*1.1,cy+80)]; p.pociagnij(P,r.uniform(3,7),p.odcien(C if q%2 else J,.05),kr=.34,suche=.4,wlos=.5,docisk=(.1,1,.15))
    p.laserunek(J,60,.10,.1); p.ogranicz(.35); p.faktura(.025); p.zapisz(n)
def mahon(): fornir('p-mahon',['#7c3f28','#743923','#854630'],'#4f2119','#a35f3f',61)
def orzechp(): fornir('p-orzech',['#8a5a37','#815232','#94643f'],'#573220','#b58556',62,fala=10)
def jesion(): fornir('p-jesion',['#cf9450','#c88b47','#d79f5c'],'#a4652f','#e9bd80',63,fala=9,gest=.8,plomien=5)
def oliwka():   # obicie: splot, a na nim rzędy dużych, jasnych rozet w rombach
    S=512; p=Plotno(S,S,'#7a642e',64); m=S/4
    def F(X,Y):
        O=np.zeros(X.shape,int)
        for ox,oy in ((0,0),(.5,.5)):
            x=((X/m+ox)%1-.5)*2; y=((Y/m+oy)%1-.5)*2; R=np.hypot(x,y); t=np.arctan2(y,x); a=.40+.11*np.cos(4*t); O[(R<a)]=1; O[R<a-.13]=2; O[R<.13]=1
            O[np.abs(np.abs(x)+np.abs(y)-1)<.055]=np.where(O[np.abs(np.abs(x)+np.abs(y)-1)<.055]==0,2,O[np.abs(np.abs(x)+np.abs(y)-1)<.055])
        return O
    M=pole(p,F,2.6); runo(p,M,[['#7d672f','#856e35','#755f2a'],['#cbb274','#c3a868','#d5bf86'],['#5a4a26','#635229']],24000,(6,10),(3,4.6),kat=pi/4,roz=.12,kr=.8); p.laserunek('#4a2a40',60,.07); p.ogranicz(.3); p.faktura(.05); p.zapisz('p-oliwka')
def wino():   # gładkie obicie pętelkowe w kolorze wina
    S=256; p=Plotno(S,S,'#5a2126',65); r=p.r
    for _ in range(3000): x,y=r.uniform(0,S,2); a=r.uniform(0,2*pi); q=r.uniform(3.4,5.6); p.pociagnij([(x+np.cos(t)*q*.6,y+np.sin(t)*q*.5) for t in np.linspace(a,a+pi*1.1,5)],q*.72,p.odcien(['#7f3436','#8b3d3d','#722c30'][r.integers(3)],.05,.015),kr=.75,suche=.1,wlos=.4,docisk=(.6,1,.6))
    p.laserunek('#7a4030',40,.12); p.ogranicz(.2); p.faktura(.05); p.zapisz('p-wino')
def narzuta():   # hotelowa narzuta: szerokie pasy brązu i ecru, na jasnych rząd obłych listków; tkana, nie drukowana
    S=512; p=Plotno(S,S,'#5a3626',66)
    def F(X,Y):
        x=X/S; O=np.zeros(X.shape,int); O[(x>.44)&(x<.94)]=1; O[((x>.395)&(x<.415))|((x>.965)&(x<.985))]=1; O[((x>.475)&(x<.495))|((x>.885)&(x<.905))]=2
        y=(Y/S*4)%1-.5; k=np.floor(Y/S*4)%2; u=(x-.69)/.115
        for s_ in (-1,1): t=(u*s_-.48); v=y*2.0-t*.9; O[((t/.50)**2+(v/.40)**2)<1]=2
        O[(np.abs(u)<.045)]=2
        q=(Y/S*8)%1-.5; O[(np.hypot((x-.19)/.030,q/.24*1.0)<1)]=3
        return O
    M=pole(p,F,2.4); runo(p,M,[['#5f3a29','#694432','#543224'],['#ddcaa6','#d3be98','#e6d7b8'],['#a5673c','#b0733f','#98592f'],['#c9a878','#bd9a69']],24000,(6,10),(3,4.8),kat=0,roz=.15,kr=.8); p.ogranicz(.6); p.faktura(.05); p.zapisz('p-narzuta')
def ekran():   # zgaszony kineskop: ciemna, zielonkawa szarość, miękkie odbicie okna w rogu
    S=256; p=Plotno(S,S,'#46524e',79); p.podmalowka(['#46524e','#3d4845','#505d58'],70,kr=.4); Y,X=np.mgrid[0:S,0:S]/S; p.naloz(np.exp(-((X-.32)/.16)**2-((Y-.3)/.13)**2)*.42,rgb('#b9cbc2')); p.naloz(np.clip(np.hypot(X-.5,Y-.5)-.32,0,1)*.9,rgb('#232a2a')); p.faktura(.02); p.zapisz('p-ekran')
def zygzak():   # szydełkowy koc: fale z grubych oczek
    S=512; p=Plotno(S,S,'#e8dcc4',67); r=p.r; T=[('#e9dfca',.20),('#b5552f',.10),('#e9dfca',.07),('#8f3b25',.13)]
    def F(X,Y):
        t=(X/S*4)%1; y=(Y/S+.085*np.abs(t*2-1)*1.15)%.5; c=0; O=np.zeros(X.shape,int)
        for i,(k,w) in enumerate(T): O[(y>=c)&(y<c+w)]=i; c+=w
        return O
    M=pole(p,F,2); runo(p,M,[[k] for k,_ in T],9000,(11,16),(7,10),kat=.5,roz=.25,kr=.85); p.ogranicz(.5); p.faktura(.06); p.zapisz('p-zygzak')
def dywan():   # 2.4 x 1.6 m, cały dywan na jednym obrazie: szlak, dwa paski i pole z medalionem; kształty schodkowe jak w tkaniu
    W,H=768,512; p=Plotno(W,H,'#6b2430',68)
    q=4
    def okt(x,y,a,b,s): return np.maximum(np.maximum(np.abs(x)/a,np.abs(y)/b),(np.abs(x)/a+np.abs(y)/b)/s)
    def F(X,Y):
        X=np.floor(X/q)*q+q/2; Y=np.floor(Y/q)*q+q/2; x=X-W/2; y=Y-H/2; d=np.minimum(W/2-np.abs(x),H/2-np.abs(y)); O=np.zeros(X.shape,int)
        O[d<76]=1; O[d<14]=2; O[(d>=14)&(d<22)]=3; O[(d>=68)&(d<76)]=2; O[(d>=76)&(d<82)]=1
        g=(d>=26)&(d<66)   # szlak: na przemian ośmiokąt i mały kwadrat
        def szl(u,v,n,L): k=(u/L*n)%1-.5; j=np.floor(u/L*n)%2; e=okt(k*L/n,v,21,17,1.45); return np.where(j==0,np.where(e<.42,3,np.where(e<1,2,-1)),np.where(okt(k*L/n,v,9,9,1.2)<1,4,-1))
        gora=(H/2-np.abs(y))<=(W/2-np.abs(x)); a=szl(X,(H/2-np.abs(y))-46,16,W); b=szl(Y,(W/2-np.abs(x))-46,10.667,H); c=np.where(gora,a,b); O=np.where(g&(c>=0),c,O)
        P=d>=82; e=okt(x,y,188,122,1.38)
        for g_,k in ((1,2),(.955,1),(.80,2),(.765,4),(.60,2),(.565,0),(.36,2),(.32,3),(.16,1)): O[P&(e<g_)]=k
        for sx in (-1,1):   # rogi i mniejsze rozety po bokach
            for sy in (-1,1): f=okt(x-sx*300,y-sy*172,104,92,1.30); O[P&(f<1)]=2; O[P&(f<.94)]=1; O[P&(f<.46)]=2; O[P&(f<.40)]=4
            f=okt(x-sx*238,y,30,38,1.4); O[P&(f<1)]=2; O[P&(f<.78)]=3; O[P&(f<.36)]=0
            for sy in (-1,1): f=okt(x-sx*96,y-sy*136,22,20,1.4); O[P&(f<1)]=2; O[P&(f<.6)]=4
        return O
    M=pole(p,F,1.6); runo(p,M,[['#7a3434','#702d2e','#843d3a'],['#3a3b4e','#333446','#434457'],['#d9c6a0','#cfba92','#e2d2b0'],['#b9813f','#ad7638','#c58f4e'],['#8f7a5a','#9a8462']],30000,(5,8),(3,4.4),roz=.3,kr=.85); p.laserunek('#6a4a40',80,.10); p.faktura(.05); p.zapisz('p-dywan')
def tapeta_paski():   # jasna tapeta: grupy cienkich pasków ołówkowej szarości i starego złota
    S=512; p=Plotno(S,S,'#ece3cf',69); r=p.r; p.podmalowka(['#ede4d1','#e9dfca'],70,kr=.25,kat=pi/2,rozrzut=.1); f=p.szum(80)[:,0]*1.2
    for c,w,k,kr in ((40,30,'#dccfae',.55),(64,4,'#9aa7a8',.7),(76,3,'#b09455',.6),(128,12,'#c9d0c8',.6),(150,3,'#b09455',.5),(210,34,'#dccfae',.5),(236,4,'#9aa7a8',.7),(296,8,'#c9d0c8',.6),(310,3,'#9aa7a8',.6),(366,26,'#dccfae',.5),(390,3,'#b09455',.6),(402,4,'#9aa7a8',.7),(462,14,'#c9d0c8',.55),(482,3,'#b09455',.5)):
        X=np.arange(S)[None]+.5; d=np.abs(X-c-f[:,None])-w/2*(1+.08*p.szum(30)[:,:1]); p.naloz((1-gladko(d,-.8,.8))*kr*(.82+.18*p.pap),p.odcien(k,.02))
    p.ogranicz(.5); p.faktura(.025); p.zapisz('s-tapeta-prl-paski')
def tapeta_kwiat():   # wzór ton w ton: pulchne, wielopłatkowe rozety w ochrze, na mijankę
    S=512; p=Plotno(S,S,'#c9a263',70); r=p.r; p.podmalowka(['#caa364','#c69f5f'],80,kr=.25); m=256
    for cx,cy in ((128,128),(384,384)):
        for q,(R,n,k,k2) in enumerate(((104,9,'#b2864a','#dcbd84'),(72,7,'#ba9052','#e3c791'),(42,5,'#a97c42','#e3c791'))):
            for i in range(n):
                a=2*pi*i/n+q*.35+r.normal(0,.05); d=np.array([np.cos(a),np.sin(a)]); s=np.array([-d[1],d[0]]); c=np.array([cx,cy]); w=R*.40
                P=[c+d*R*.25-s*w*.35,c+d*R*.62-s*w*.95,c+d*R*.93-s*w*.55,c+d*R*1.0,c+d*R*.93+s*w*.55,c+d*R*.62+s*w*.95,c+d*R*.25+s*w*.35]; p.plama(P,p.odcien(k,.03),.75,1.4,2.4); p.pociagnij(P[1:6],3.4,p.odcien(k2,.03),kr=.75,suche=.3,wlos=.3,docisk=(.3,1,.3)); p.kreska(*(c+d*R*.62),a,R*.4,3,p.odcien(k2),kr=.3,suche=.6)
        p.plama([(cx+np.cos(t)*13,cy+np.sin(t)*13) for t in np.arange(9)*2*pi/9],'#dcbd84',.8,1.4,2)
    for cx,cy in ((384,128),(128,384)):
        for a in (.5,pi-.5,pi+.6,-.6):
            d=np.array([np.cos(a),np.sin(a)]); s=np.array([-d[1],d[0]]); c=np.array([cx,cy])+d*20; P=[c,c+d*34-s*20,c+d*72-s*12,c+d*94,c+d*70+s*14,c+d*32+s*18]; p.plama(P,p.odcien('#b88d50',.03),.6,1.4,2.4); p.pociagnij([c+d*6,c+d*45,c+d*84],2.8,p.odcien('#dcbd84'),kr=.6,suche=.3)
    p.laserunek('#a8703a',60,.08); p.ogranicz(.4); p.faktura(.03); p.zapisz('s-tapeta-prl-kwiat')
def linoleum():   # ciepła wykładzina PCV: gęste, rozmazane cętki
    S=512; p=Plotno(S,S,'#b0793f',71); r=p.r; p.podmalowka(['#b27b41','#a97239','#b98449'],50,kr=.5); 
    for _ in range(5200): p.kreska(r.uniform(0,S),r.uniform(0,S),r.normal(.3,.6),r.uniform(4,11),r.uniform(2,4.5),p.odcien(['#8c5629','#cf9c5e','#a56d36','#dcb47c'][r.integers(4)],.05),kr=r.uniform(.25,.6),suche=.2,wlos=.3)
    p.ogranicz(.25); p.faktura(.03); p.zapisz('s-linoleum')
def _pl(p,x0,y0,s,k,g=1.6):
    r=p.r; j=lambda:r.normal(0,.5); P=[(x0+g+j(),y0+g+j()),(x0+s-g+j(),y0+g+j()),(x0+s-g+j(),y0+s-g+j()),(x0+g+j(),y0+s-g+j())]; M=p.plama(P,k,1,.9,.5); return M
def plytki():   # białe płytki 15 cm, każda trochę inna, szkliwo zebrane przy brzegu; kafel 1.2 m
    S=512; p=Plotno(S,S,'#c3beb4',72); r=p.r; s=S/8
    for i in range(8):
        for j in range(8):
            M=_pl(p,i*s,j*s,s,p.odcien('#f3f0e8',.018,.006),1.5)
            with p.w_masce(M): p.kreska(i*s+s*.35,j*s+s*.3,-.6+r.normal(0,.2),s*.8,s*.35,'#fdfcf8' and rgb('#fdfcf8'),kr=.35,suche=.5); p.kreska(i*s+s*.55,j*s+s-5,r.normal(0,.03),s*.8,5,rgb('#dcd8d0'),kr=.35,suche=.3); p.kreska(i*s+s-5,j*s+s*.5,pi/2,s*.8,4,rgb('#dfdbd3'),kr=.3,suche=.3)
    p.faktura(.012); p.zapisz('s-plytki-prl')
def mozaika():   # podłoga łazienki: kostka 5 cm, kremowa, z rzadkimi czarnymi w szachownicę
    S=512; p=Plotno(S,S,'#a49c90',73); r=p.r; n=16; s=S/n
    for i in range(n):
        for j in range(n): a,b=i%4,j%4; c=(a,b) in((0,0),(1,1),(1,0),(0,1)) and (a+b)%2==0 or (a,b)==(2,2) and 0; _pl(p,i*s,j*s,s,p.odcien('#3a3338' if c else ['#e2d6c2','#d9cbb5','#e8dfce'][r.integers(3)],.04),1.2)
    p.laserunek('#8a6a5a',60,.06); p.faktura(.02); p.zapisz('s-mozaika-prl')
def czern():   # czarna listwa ceramiczna
    S=256; p=Plotno(S,S,'#2a2529',74); p.podmalowka(['#2b262a','#241f24','#352f34'],40,kr=.5); p.suchym('#57505a',10,14,0,.05,.3,6); p.faktura(.02); p.zapisz('s-czern')
def drzwi():   # gładkie skrzydło, biała farba olejna, włosie wzdłuż
    S=512; p=Plotno(S,S,'#eee7d8',75); p.podmalowka(['#eee7d8','#ebe3d3'],44,n=120,kat=pi/2,rozrzut=.03,kr=.25,luk=.02); p.suchym('#fbf7ee',16,30,pi/2,.03,.35,7,luk=.02); p.suchym('#d8ccb8',9,16,pi/2,.03,.25,7,luk=.02); p.ogranicz(.4); p.faktura(.025); p.zapisz('s-olejna-biala')
def szyba():   # szkło witryny: prawie przezroczyste, dwa ukośne odblaski
    S=256; p=Plotno(S,S,'#b9c9c8',76); [p.kreska(x,128,-1.05,300,w,rgb('#eef5f3'),kr=.5,suche=.2,wlos=.3,luk=.01) for x,w in ((90,34),(150,12))]; p.zapisz('p-szyba')
def firanka():   # tiul: gęste, pionowe marszczenia i dolny szlak robi się modelem
    S=256; p=Plotno(S,S,'#f2ede0',77); r=p.r; [p.kreska(r.uniform(0,S),r.uniform(0,S),pi/2+r.normal(0,.02),r.uniform(90,240),r.uniform(4,14),p.odcien(['#fbf8ef','#ddd6c6'][r.integers(2)],.02),kr=.35,suche=.3,wlos=.6,luk=.01) for _ in range(120)]; p.ogranicz(.5); p.zapisz('p-firanka')
def zaslona():   # hotelowa zasłona: gęsty len w kolorze starego złota, szerokie, spokojne pasy ton w ton
    S=512; p=Plotno(S,S,'#b98f45',78); r=p.r
    for x,w,k in ((64,70,'#a87d38'),(170,26,'#d0ab64'),(256,60,'#a87d38'),(330,16,'#8a5a30'),(400,90,'#c69d54')): X=np.arange(S)[None]+.5; p.naloz((1-gladko(np.abs(X-x)-w/2+p.szum(12)*1.2,-1.5,1.5))*.6,rgb(k))
    for _ in range(4200): p.kreska(r.uniform(0,S),r.uniform(0,S),(0 if r.random()<.5 else pi/2)+r.normal(0,.05),r.uniform(12,34),r.uniform(1.4,2.6),p.odcien(['#d9b873','#8f6830'][r.integers(2)],.04),kr=.2,suche=.3)
    p.ogranicz(.6); p.faktura(.05); p.zapisz('p-zaslona')
def obraz():   # olejny pejzaż do pokoju: pola, rząd topoli i jezioro, szeroki pędzel
    S=512; p=Plotno(S,S,'#c9b98f',80); r=p.r
    for y0,y1,K in ((0,200,['#cfc09a','#dccfae','#b8b295']),(190,265,['#8b9168','#79835d','#9a9c70']),(255,330,['#a9b0a0','#c4c4ae','#8f9c93']),(320,512,['#a8843f','#bd9a4e','#8c7238','#6f6a3a'])):
        for _ in range(int((y1-y0)*2.2)): p.kreska(r.uniform(0,S),r.uniform(y0,y1),r.normal(0,.10),r.uniform(50,120),r.uniform(12,24),p.odcien(K[r.integers(len(K))],.05),kr=.75,suche=.3,wlos=.6)
    for x in (70,104,141,170,384,421): h=r.uniform(120,170); [p.kreska(x+r.normal(0,5),240-t*h,pi/2+r.normal(0,.25),r.uniform(22,40),r.uniform(9,16),p.odcien(['#4d5a3a','#5f6b42','#3f4a33'][r.integers(3)],.05),kr=.85,suche=.3) for t in np.linspace(0,1,16)]
    p.plama([(262,236),(330,236),(330,205),(296,182),(262,205)],'#8c5a3c',.9,1.5,2); p.plama([(268,238),(324,238),(324,210),(268,210)],'#e0d3b8',.9,1.5,2); p.faktura(.08); p.zapisz('p-obraz')
def brzoza(): fornir('p-brzoza',['#dcb679','#d6ae70','#e2bf86'],'#c0935a','#efd3a2',81,fala=6,gest=.45)
def siwe(): globals()['wino_'](['#a08a7e','#ab968a','#947e73'],'#7c685f','p-obicie-siwe')
def wino_(K,T,n):
    S=256; p=Plotno(S,S,T,82); r=p.r
    for _ in range(3000): x,y=r.uniform(0,S,2); a=r.uniform(0,2*pi); q=r.uniform(3.4,5.6); p.pociagnij([(x+np.cos(t)*q*.6,y+np.sin(t)*q*.5) for t in np.linspace(a,a+pi*1.1,5)],q*.72,p.odcien(K[r.integers(3)],.05,.015),kr=.75,suche=.1,wlos=.4,docisk=(.6,1,.6))
    p.ogranicz(.2); p.faktura(.05); p.zapisz(n)
def czeczota():   # czeczota: miodowe obłoki i skupiska drobnych oczek; arkusze składane parami jak w książce
    S=512; p=Plotno(S,S,'#c9832f',83); r=p.r; p.podmalowka(['#c98431','#bd7728','#d5933f'],50,kr=.5,rozrzut=pi)
    for _ in range(150): x,y=r.uniform(0,S,2); a=r.uniform(0,2*pi); q=r.uniform(14,44); p.pociagnij([(x+np.cos(t)*q,y+np.sin(t)*q*.7) for t in np.linspace(a,a+r.uniform(1,3.6),6)],r.uniform(4,12),p.odcien(['#e3ab55','#a45f20','#dd9c45'][r.integers(3)],.05),kr=r.uniform(.2,.45),suche=.4,wlos=.6,docisk=(.3,1,.3))
    for _ in range(26):
        cx,cy=r.uniform(0,S,2); R=r.uniform(16,46)
        for _ in range(int(R*1.1)): f=r.uniform(0,2*pi); d=R*np.sqrt(r.random()); x,y=cx+np.cos(f)*d,cy+np.sin(f)*d*.8; q=r.uniform(2.2,5.2); p.kreska(x,y,f,q*1.4,q*1.2,p.odcien('#8a4a18',.06),kr=r.uniform(.45,.75),suche=0,docisk=(.7,1,.6)); p.kreska(x-.8,y-1,f,q*.7,q*.5,p.odcien('#e0a656'),kr=.45,suche=0)
    p.C=np.concatenate([p.C[:,:S//2],p.C[:,:S//2][:,::-1]],1); p.laserunek('#a85a20',70,.10); p.ogranicz(.4); p.faktura(.03); p.zapisz('p-czeczota')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
