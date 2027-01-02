# Własne malunki części C2 (kuchnia, restauracja, gry, sale). $P mal_C2.py [nazwa…]
from pedzle import *; import sys
def punkty(P,n=1): return [(x*n,y*n) for x,y in P]
def lamana(p,P,sz,k,kr=.8,drga=1.6,**o):   # linia od ręki: ciąg krótkich pociągnięć o różnej grubości, z przerwami na nabranie farby
    P=[np.array(q,float) for q in P]
    for a,b in zip(P[:-1],P[1:]):
        L=np.linalg.norm(b-a); m=max(1,int(L/p.r.uniform(60,95))); t=np.linspace(0,1,m+1)
        for u,v in zip(t[:-1],t[1:]):
            u2=u-.05; v2=v+.05; n=np.array([-(b-a)[1],(b-a)[0]])/max(L,1e-6); Q=[a+(b-a)*w+n*p.r.normal(0,drga) for w in np.linspace(u2,v2,4)]; p.pociagnij(Q,sz*p.r.uniform(.75,1.2),p.odcien(k,.05),kr=kr*p.r.uniform(.8,1),**{**dict(suche=.3,wlos=.4,docisk=(.8,1,.6)),**o})
def pole(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def szachownica(S=512):   # intarsja: każde pole z osobnego kawałka drewna, inny kierunek słoja; kolor kładziony dwoma pędzlami
    p=Plotno(S,S,'#8a4a34',201); r=p.r; p.podmalowka(['#8d4d36','#7e4230'],60,kr=.6,rozrzut=.2); c=S/9; o=c/2
    for i in range(8):
        for j in range(8):
            jas=(i+j)%2==0; K=['#e6d2ae','#dec59c','#eddcbc','#e2cba2'] if jas else ['#9a5338','#8b4730','#a55c3e','#93492f']; k=K[r.integers(4)]; x,y=o+i*c,o+j*c; e=lambda:r.normal(.4,1.0)
            M=p.plama([(x+e(),y+e()),(x+c-e(),y+e()),(x+c-e(),y+c-e()),(x+e(),y+c-e())],p.odcien(k,.04),1,.9,1.1,7); f=(0 if r.random()<.5 else pi/2)+r.normal(0,.05)
            with p.w_masce(M):
                for _ in range(5): p.kreska(x+r.uniform(0,c),y+r.uniform(0,c),f,c*r.uniform(.8,1.6),r.uniform(9,20),p.odcien(k,.07),kr=.55,wlos=.7,suche=.4)
                for _ in range(r.integers(4,8)): p.kreska(x+r.uniform(0,c),y+r.uniform(0,c),f+r.normal(0,.04),c*r.uniform(.4,1.2),r.uniform(1.6,3.2),p.odcien('#b98f5f' if jas else '#5f2d22'),kr=r.uniform(.25,.55),suche=.5,luk=.06)
                if r.random()<.5: p.kreska(x+c*.4,y+c*.3,f,c*.7,5,p.odcien('#fbf0d6' if jas else '#c07a55'),kr=.35,suche=.7)
    a=o-7; b=S-o+7; lamana(p,[(a,a),(b,a),(b,b),(a,b),(a,a)],6,'#e3c99b',.8,.8); p.faktura(.05); p.zapisz('c2-szachownica')
def dywan(S=512):   # tkany dywan 3,0 × 2,2 m: runo z krótkich dotknięć, w środku miękkie, pełne łuki z lat 70., każdy trochę inny
    p=Plotno(S,S,'#37415f',202); r=p.r; pm=S/3.0; X0,X1=0,S; H=2.2*pm; Y0=(S-H)/2; Y1=S-Y0; ramy=[(0,'#37425f'),(.13,'#ddcdb4'),(.20,'#a9603f'),(.42,'#ddcdb4'),(.48,'#37425f')]; bar=np.zeros((S,S,3))
    for d,k in ramy:
        q=d*pm; f=max(4,(.26-d*.3)*pm); O=[(q+f,Y0+q),(S-q-f,Y0+q),(S-q,Y0+q+f),(S-q,Y1-q-f),(S-q-f,Y1-q),(q+f,Y1-q),(q,Y1-q-f),(q,Y0+q+f)]
        if d==0: O=pole(-20,-20,S+20,S+20); p.naloz(np.ones((S,S)),rgb(k)); continue
        p.plama(O,p.odcien(k,.02),1,1.4,1.8,11)
    q=.54*pm; M=p.plama([(q+8,Y0+q),(S-q-8,Y0+q),(S-q,Y0+q+8),(S-q,Y1-q-8),(S-q-8,Y1-q),(q+8,Y1-q),(q,Y1-q-8),(q,Y0+q+8)],None,1,1.2,1.5,9)
    with p.w_masce(M):   # rząd wachlarzy: łuk w łuku, na mijankę
        w=(S-2*q)/4; h=(H-2*q)/2.0
        for j in range(4,-1,-1):
            for i in range(-1,5):
                cx=q+w*(i+(.5 if j%2==0 else 1.0))+r.normal(0,1.5); cy=Y0+q+h*((3-j)*.66+.44)+r.normal(0,1.5)
                for R,k in ((.52,'#ddcdb4'),(.44,'#37425f'),(.33,'#b06a45'),(.20,'#ddcdb4'),(.10,'#5d76a0')):
                    a=np.linspace(pi,2*pi,11); P=[(cx+np.cos(t)*w*R*r.normal(1,.02),cy+np.sin(t)*w*R*1.12*r.normal(1,.025)) for t in a]; p.plama(P+[(cx+w*R,cy+h),(cx-w*R,cy+h)],p.odcien(k,.03),1,1,1.2,8)
    B=p.C.copy()
    for _ in range(15000):   # runo: barwa z wzoru pod spodem, pędzel przenosi ją o włos dalej
        x,y=r.uniform(0,S,2); xx,yy=int(x+r.normal(0,1.2))%S,int(y+r.normal(0,1.2))%S; p.kreska(x,y,pi/2+r.normal(0,.35),r.uniform(5,9),r.uniform(2.6,4.4),p.odcien(B[yy,xx],.09,.02),kr=r.uniform(.45,.9),suche=.1,wlos=.2,luk=.2,docisk=(.8,1,.3))
    p.laserunek('#6b4a5a',60,.10); p.faktura(.05); p.zapisz('c2-dywan')
def obrus(S=512,nazwa='c2-obrus',A=('#ece6da','#efe9dd','#e7e1d6','#f2ede2','#dfd8d0','#d8d1c9','#f8f4ea','#ddd6cc','#f6f2e8'),B=('#6d86ac','#5f78a0','#7f97ba'),z=203,Y=((470,17),(494,6))):   # len 1 m: osnowa i wątek ledwo widoczne, przy brzegu tkane niebieskie pasy (tylko jeden kawałek wysokości, reszta czysta)
    p=Plotno(S,S,A[0],z); r=p.r; p.podmalowka([A[1],A[2],A[3]],80,kr=.22,rozrzut=pi,wlos=.2); p.gabka(A[4],26,.25,.2)
    for k,f,n in ((A[5],0,900),(A[6],pi/2,900),(A[7],pi/2,700),(A[8],0,600)):
        for _ in range(n): p.kreska(r.uniform(0,S),r.uniform(0,S),f+r.normal(0,.04),r.uniform(12,34),r.uniform(1.8,3.4),p.odcien(k,.03),kr=r.uniform(.2,.5),suche=.5,wlos=.4,luk=.03)
    for y,h in Y:   # y od góry obrazu; pasy z krótkich, nierównych ściegów
        x=0
        while x<S: w=r.uniform(5,10); p.kreska(x,y+r.normal(0,.9),pi/2+r.normal(0,.09),h*r.uniform(.9,1.15),w*1.15,p.odcien(B[r.integers(3)],.05),kr=r.uniform(.6,.95),suche=.2,wlos=.5); x+=w*.8
    p.faktura(.05); p.zapisz(nazwa)
def obrus_n(): obrus(512,'c2-obrus-n',('#a5b9d1','#a9bdd4','#9db2cc','#b1c4d8','#93a9c5','#8ea5c3','#bccbdc','#98aeca','#b9c9db'),('#eee7da','#e4ddd0','#f5efe3'),211,((452,12),))
def plecionka(S=256): # wiklina 0,32 m: grube witki przeplatane na mijankę, każda pociągnięta osobno, pod nimi ciemne prześwity
    p=Plotno(S,S,'#6e4326',204); r=p.r; p.podmalowka(['#74482a','#5f3820'],40,kr=.6); n,m=10,8; dy,dx=S/n,S/m
    for i in range(m): x=i*dx+dx/2; [p.pociagnij([(x+r.normal(0,1),y0-6),(x+r.normal(0,1.4),y0+32),(x+r.normal(0,1),y0+70)],9,p.odcien('#a87440'),kr=.9,suche=.1,wlos=.6) for y0 in range(0,S,64)]
    for j in range(n):
        for i in range(m//2):
            x=(2*i+(j%2))*dx+dx/2; y=j*dy+dy/2+r.normal(0,.9); k=p.odcien(['#c9975a','#d6a86a','#bd8748','#cfa061'][r.integers(4)],.07); g=r.normal(-2.4,.8); P=[(x-dx*1.02,y+3.5),(x-dx*.5,y+g*.2),(x,y+g),(x+dx*.5,y+g*.2),(x+dx*1.02,y+3.5)]
            p.pociagnij(P,dy*r.uniform(.98,1.14),k,kr=.95,suche=.1,wlos=.6,docisk=(.62,1,.6)); p.pociagnij([(a,b+dy*.27) for a,b in P[1:4]],3.6,p.odcien('#7d4e2a'),kr=.45,suche=.4); p.pociagnij([(a+1,b-dy*.2) for a,b in P[1:4]],3.4,p.odcien('#f0cd92'),kr=.55,suche=.6,docisk=(.3,1,.2))
    p.faktura(.05); p.zapisz('c2-plecionka')
def plomien(S=256): # v=0 u dołu: żółtawa biel rdzenia, wyżej miód i pomarańcz, czubek ceglasty; mokra farba ciągnięta w górę
    p=Plotno(S,S,'#f3b552',205); r=p.r; Y=np.arange(S)[:,None]/S; T=1-Y  # wysokość
    G=[(0,'#fff0c4'),(.25,'#ffdf92'),(.5,'#f8b74e'),(.75,'#e98436'),(1,'#c9552c')]; kol=lambda t:np.array([np.interp(t,[g[0] for g in G],[rgb(g[1])[c] for g in G]) for c in range(3)])
    p.C=np.stack([np.interp(np.clip(T[:,0],0,1),[g[0] for g in G],[rgb(g[1])[c] for g in G]) for c in range(3)],1)[:,None].repeat(S,1)
    for _ in range(420):
        y=r.uniform(20,S-20); l=r.uniform(26,58); y0,y1=min(S-3,y+l/2),max(3,y-l/2); x=r.uniform(0,S); t=1-y/S; b=r.normal(0,4); p.pociagnij([(x,y0),(x+b,y),(x+b*.3+r.normal(0,2),y1)],r.uniform(8,20),p.odcien(kol(np.clip(t+r.normal(-.03,.13),0,1)),.03),kr=r.uniform(.4,.8),suche=.3,wlos=.5,docisk=(.7,1,.15))
    for _ in range(16): x=r.uniform(0,S); y=r.uniform(130,225); p.pociagnij([(x,min(S-3,y+26)),(x+r.normal(0,4),y),(x+r.normal(0,5),y-44)],r.uniform(4,8),rgb('#fff8dc'),kr=.6,suche=.5,docisk=(.6,1,.1))
    p.faktura(.03); p.zapisz('c2-plomien')
def tablica(S=512): # tablica 1,8 m: butelkowa zieleń malowana wałkiem, na niej starte ścierką łuki kredy
    p=Plotno(S,S,'#40574a',206); r=p.r; p.podmalowka(['#435b4d','#3a5045','#4a6354'],90,kr=.6,kat=0,rozrzut=.15,wlos=.3); p.laserunek('#33463f',70,.4)
    for _ in range(26): x,y=r.uniform(0,S),r.uniform(0,S); R=r.uniform(50,95); a=r.uniform(0,.8); P=[(x+np.cos(a+t)*R,y-np.sin(a+t)*R*.7) for t in np.linspace(0,1.7,6)]; p.pociagnij(P,r.uniform(26,46),p.odcien('#8fa496'),kr=r.uniform(.10,.24),suche=.8,wlos=.9,brzeg=.4,docisk=(.6,1,.5))
    p.gabka('#5d7567',7,.18,.35); p.ogranicz(.7)
    # widoczna część: x 20–490, y 226–480. Plan sali narysowany z ręki: ściany, stoły z krzesłami, strzałki kelnera, jeden stół starty i przerysowany obok
    KR='#e9e4d3'
    def kreda(P,sz=4.2,k=KR,kr=.85):   # kreda sypie się na fakturze i raz mocniej, raz słabiej dociska; część linii poprawiona drugi raz
        P=np.array(P,float)+r.normal(0,.9,(len(P),2)); o=dict(suche=.55,wlos=.8,brzeg=.35,docisk=(.9,1,.7)); p.pociagnij(P,sz*r.uniform(.85,1.15),p.odcien(k,.04),kr=kr*r.uniform(.85,1.05),**o)
        if r.random()<.4: p.pociagnij(P[:max(2,len(P)*2//3)]+r.normal(0,1.3,2),sz*.7,p.odcien(k,.04),kr=kr*.6,**o)
    def stol(x,y,R,krz=5,f0=0,kr=.85):   # koło nie domyka się i jest trochę jajowate, krzesła to krótkie kreski
        a0=r.uniform(0,6); e=r.uniform(.84,.96); q=r.uniform(-.3,.3); kreda([(x+np.cos(a0+t)*R*(1+.02*t),y+np.sin(a0+t+q*.2)*R*e*(1+.02*t)) for t in np.linspace(0,2*pi+.35,13)],kr=kr)
        for i in range(krz): t=f0+2*pi*i/krz+r.normal(0,.12); d=R+9+r.normal(0,1.5); c=np.array([x+np.cos(t)*d,y+np.sin(t)*d*e]); n=np.array([-np.sin(t),np.cos(t)])*r.uniform(4.5,7); kreda([c-n,c+r.normal(0,1,2),c+n],5,kr=kr)
    def strzala(P,k='#e0b765'):
        kreda(P,4.4,k,.9); a,b=np.array(P[-2],float),np.array(P[-1],float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])
        for s in (-1,1): kreda([b,b-d*r.uniform(11,15)+n*s*r.uniform(7,10)],4.4,k,.9)
    kreda([(52,262),(150,257),(262,260),(372,253),(455,258)]); kreda([(456,256),(460,330),(455,392),(458,452)]); kreda([(459,451),(350,455),(250,450),(176,455)]); kreda([(112,453),(80,455),(49,450)]); kreda([(50,452),(54,380),(48,318),(53,260)])   # ściany z przerwą na drzwi
    kreda([(112,452),(118,432),(134,416),(150,409)],3.4,kr=.6)   # skrzydło drzwi
    kreda([(410,284),(436,283),(438,352),(434,422),(408,424),(411,350),(409,286)]); [kreda([(396+r.normal(0,1.5),y),(397+r.normal(0,1.5),y+11)],5) for y in (298,328,361,394)]   # długi stół przy ścianie
    stol(112,308,21,5,.3); stol(206,296,19,4,.7); stol(318,302,22,6,.1); stol(338,398,21,5,.9)
    stol(232,384,20,5,.2,.55)   # ten stół starty rękawem: zostaje ślad i smuga pyłu
    for _ in range(9): x=232+r.normal(0,9); y=384+r.normal(0,10); p.pociagnij([(x-44,y+12),(x-8,y-5+r.normal(0,3)),(x+42,y-9)],r.uniform(17,27),p.odcien(['#496252','#6f8879'][r.integers(2)],.03),kr=r.uniform(.35,.6),suche=.7,wlos=.8,brzeg=.4)
    strzala([(146,440),(158,398),(156,352),(172,328),(180,318)]); strzala([(160,366),(206,344),(256,338),(284,322)]); strzala([(268,346),(330,346),(368,352),(388,350)])
    p.faktura(.06); p.zapisz('c2-tablica')
def ciasto(S=256):  # wypieczony biszkopt 0,25 m: złota skórka, gąbką brązowe przypieczenia, dziurki po bąbelkach
    p=Plotno(S,S,'#d79a52',207); r=p.r; p.podmalowka(['#dba25b','#cf8f48','#e2ae69'],44,kr=.6,rozrzut=pi,wlos=.3); p.gabka('#b06f34',20,.6,.2); p.gabka('#efc98a',11,.5,.25); p.gabka('#9a5a2a',7,.35,.45)
    for _ in range(90): x,y=r.uniform(0,S,2); q=r.uniform(2.4,6.5); f=r.uniform(-.5,.5); p.kreska(x,y,f,q*1.7,q,p.odcien('#a66832'),kr=.6,suche=0,docisk=(.5,1,.4)); p.kreska(x+.6,y+q*.55,f,q*1.6,1.7,p.odcien('#f6d9a0'),kr=.6,suche=.2)
    p.suchym('#f2cf92',16,14,0,.6,.35,2); p.ogranicz(.6); p.faktura(.07); p.zapisz('c2-ciasto')
def karty(S=256): # lewa połowa: tył karty (niebieskie romby od ręki), prawa: lico z jednym dużym bordowym karo; karta 128×185 px u dołu obrazu
    p=Plotno(S,S,'#efe8da',208); r=p.r; p.podmalowka(['#f1ebdd','#e9e1d3'],50,kr=.5,rozrzut=pi,wlos=.2); y0=S-185
    M=p.plama(pole(11,y0+11,117,S-11),p.odcien('#5f7aa6'),1,1,1.0,8)
    with p.w_masce(M):
        p.suchym('#7f98be',22,16,.6,.4,.5,2)
        for i in range(-1,5):
            for j in range(-1,8): x=11+i*26.5+(13 if j%2 else 0)+r.normal(0,1); y=y0+14+j*26+r.normal(0,1); a,b=8*r.uniform(.85,1.1),11*r.uniform(.85,1.1); p.plama([(x-a,y),(x,y-b),(x+a,y),(x,y+b)],p.odcien('#e6e2d8'),.85,1,1,5); p.kreska(x,y,pi/2,6,4,p.odcien('#3f5480'),kr=.8,suche=0)
    x,y=192,y0+92; M=p.plama([(x-25,y+1),(x-11,y-21),(x+1,y-41),(x+12,y-19),(x+26,y-1),(x+12,y+20),(x,y+42),(x-13,y+19)],p.odcien('#8a3038'),.95,1.1,1.4,7)
    with p.w_masce(M): p.suchym('#b0555a',14,9,1.1,.3,.6,2); p.kaluze('#6a2028',16,.4)
    for q,w in ((-1,-1),(1,1)): a,b=x+q*46,y+w*74; p.plama([(a-6,b),(a,b-9),(a+6,b),(a,b+9)],p.odcien('#8a3038'),.9,.9,.8,5)
    p.faktura(.05); p.zapisz('c2-karty')
def rysunki(S=512): # dwa dziecięce obrazki po 360×253: u góry hotel, słońce i pagórek (gęsta farba), niżej ryba w wodzie (akwarela); reszta to czysty papier
    p=Plotno(S,S,'#f3eddf',209); r=p.r; p.gabka('#e4dccf',7,.35,.2); H=253
    with p.w_masce(p.plama(pole(10,9,350,H-10),None,1,1.4,3,9)):
        for _ in range(26): p.kreska(r.uniform(0,360),r.uniform(0,150),r.normal(0,.15),r.uniform(70,150),r.uniform(12,24),p.odcien('#9dbbd8',.06),kr=.75,suche=.6,wlos=.8)
        p.plama([(0,190),(70,166),(160,158),(250,172),(362,150),(362,260),(0,260)],p.odcien('#8fa765'),1,1.5,3,12)
        for _ in range(40): x=r.uniform(0,360); p.kreska(x,r.uniform(180,245),pi/2+r.normal(0,.4),r.uniform(18,34),r.uniform(5,10),p.odcien(['#7d9655','#a4bb77'][r.integers(2)],.06),kr=.6,suche=.4)
        M=p.plama([(142,196),(146,48),(196,40),(204,62),(246,60),(250,198)],p.odcien('#f4eee0'),1,1.3,2.4,10)
        with p.w_masce(M): p.suchym('#ddd2c4',18,7,pi/2,.1,.5,4)
        for x,y in ((163,70),(186,69),(163,102),(188,100),(164,133),(187,134),(222,88),(224,120),(223,151)): p.kreska(x+r.normal(0,2),y+r.normal(0,2),pi/2,15,12*r.uniform(.8,1.1),p.odcien('#5d79a6',.07),kr=.9,suche=.2,docisk=(1,1,.8))
        p.kreska(176,176,pi/2,34,17,p.odcien('#9a4a36'),kr=.95,suche=.1,docisk=(1,1,1))
        for t in np.linspace(0,2*pi,11): p.kreska(300,60,t,20+r.uniform(0,10),20,p.odcien('#eab24c'),kr=.9,suche=.1)
        for t in np.arange(9)*2*pi/9+.2: q=r.uniform(38,46); p.kreska(300+np.cos(t)*q,60+np.sin(t)*q,t,r.uniform(15,22),6.5,p.odcien('#e09a3c'),kr=.9,suche=.3)
    o=259
    with p.w_masce(p.plama(pole(12,o+9,348,o+H-10),None,1,2.4,4,9)):
        p.C=p.C*1; 
        for _ in range(24): p.kreska(r.uniform(0,360),o+r.uniform(0,H),r.normal(0,.2),r.uniform(90,170),r.uniform(22,40),p.odcien('#a9c8d6',.05),kr=.5,suche=.2,wlos=.2,mokry=.4)
        p.kaluze('#6f9fb8',34,.45)
        for y in (60,120,196): p.pociagnij([(x,o+y+np.sin(x*.07+y)*7) for x in range(10,360,30)],5,p.odcien('#5f8fae'),kr=.6,suche=.5)
        F=p.plama([(86,o+128),(118,o+84),(182,o+70),(236,o+92),(262,o+118),(302,o+82),(306,o+172),(262,o+136),(232,o+166),(172,o+184),(116,o+168)],p.odcien('#d9803f'),1,1.6,3,10)
        with p.w_masce(F):
            for x in (146,186,226): p.pociagnij([(x+4,o+66),(x-7,o+124),(x+3,o+188)],15,p.odcien('#f0c77c'),kr=.85,suche=.4)
            p.suchym('#b8602c',14,10,0,.3,.5,3)
        p.kreska(116,o+118,0,13,12,rgb('#f7f2e4'),suche=0); p.kreska(114,o+119,0,6,6,rgb('#2f3350'),suche=0)
        for x,y,q in ((66,96,9),(50,70,7),(62,48,5)): [p.kreska(x+np.cos(t)*q,o+y+np.sin(t)*q,t+pi/2,q*.95,3,p.odcien('#f4f6ee'),kr=.8,suche=.2) for t in np.linspace(0,5.4,7)]
    p.faktura(.07); p.zapisz('c2-rysunki')
def sukno(S=256): # sukno stołu do kart: suchy, okrągły pędzel w jedną stronę, włos ledwo widoczny
    p=Plotno(S,S,'#90a184',210); r=p.r; p.podmalowka(['#94a588','#8b9c7f','#9aab8d'],60,kr=.5,kat=.4,rozrzut=.25,wlos=.3)
    for _ in range(1500): p.kreska(r.uniform(0,S),r.uniform(0,S),.4+r.normal(0,.3),r.uniform(6,13),r.uniform(2.2,4),p.odcien(['#a5b598','#7f9074','#98a98b'][r.integers(3)],.04),kr=r.uniform(.2,.5),suche=.5,wlos=.4)
    p.laserunek('#6f8471',46,.18); p.ogranicz(.5); p.faktura(.05); p.zapisz('c2-sukno')
W='obrus_n szachownica dywan obrus plecionka plomien tablica ciasto karty rysunki sukno'.split()
if __name__=='__main__':
    for n in sys.argv[1:] or W: globals()[n]()
    podglad(['c2-'+n.replace('_','-') for n in W],'C2-tekstury',1,360,5)
