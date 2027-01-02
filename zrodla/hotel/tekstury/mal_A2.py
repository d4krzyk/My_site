# WŁASNE MALUNKI CZĘŚCI A2: tarcza zegara, dywan ze słońcem, sukno, płótno ekranu, lustro, zapisana kartka, ilustracje na okładkach. python mal_A2.py [nazwy]
from pedzle import *; import sys
def luk(p,cx,cy,r,a,b,n=14,dr=1.): return [(cx+np.cos(t)*r+p.r.normal(0,dr),cy+np.sin(t)*r+p.r.normal(0,dr)) for t in np.linspace(a,b,n)]
def zegar(): # gwasz na kremowym kartonie: kreski godzin stawiane płaskim pędzelkiem, wskazówki jednym pociągnięciem; bez cyfr
    S=256; c=S/2; p=Plotno(S,S,'#ece2cd',101); r=p.r; p.podmalowka(['#efe6d3','#e6dbc5','#f2eadb'],64,kr=.55,rozrzut=pi,wlos=.2); p.laserunek('#cdb99c',40,.28); p.kaluze('#c9b8a2',30,.2,.35)
    for _ in range(4): a=r.uniform(0,2*pi); p.pociagnij(luk(p,c,c,119,a,a+4.6,24,1.6),r.uniform(9,14),p.odcien('#b3a28f'),kr=.35,suche=.45,docisk=(.4,1,.2))
    for i in range(12):
        t=i*pi/6+r.normal(0,.014); d=i%3==0; u=np.array([np.cos(t),np.sin(t)]); q=np.array([-u[1],u[0]])*r.normal(0,1); r0,r1=(76 if d else 86)+r.normal(0,1.6),104+r.normal(0,1.6); p.pociagnij([c+u*r1,c+u*(r0+r1)/2+q,c+u*r0],(11 if d else 6.5)*r.uniform(.88,1.12),p.odcien('#35384a',.07),kr=.93,suche=.12,wlos=.35,docisk=(1,.92,.7))
    for t,l,w in ((-pi/2-.98,54,11),(-pi/2+.62,84,7.5)):
        u=np.array([np.cos(t),np.sin(t)]); q=np.array([-u[1],u[0]]); p.pociagnij([c-u*17,c+u*l*.4+q*1.2,c+u*l],w,p.odcien('#2f3142',.04),kr=.96,suche=.08,wlos=.3,docisk=(.8,1,.45)); p.pociagnij([c+u*6-q*1.6,c+u*l*.8-q*.8],2.2,rgb('#7b7f92'),kr=.45,suche=.5)
    p.faktura(.05); p.zapisz('a2-zegar')
def dywan(): # wełna: tysiące krótkich pętelek kładzionych w kierunku wzoru; granica barw powstaje z samych pętelek, więc lekko się strzępi
    S=512; c=S/2; p=Plotno(S,S,'#c0ab90',102); r=p.r; f1,f2=p.szum(22),p.szum(22); MI,KR,GR,BO=['#d08a4c','#c67d43','#d9985c'],['#ead6b2','#e2cba4','#f0dfc0'],['#3c486e','#344063','#465480'],['#6f2733','#642230','#7b303b']
    def barwa(x,y):
        i,j=int(y)%S,int(x)%S; dx,dy=x-c,y-c; d=np.hypot(dx,dy)/S+f1[i,j]*.0042; a=(np.arctan2(dy,dx)+f2[i,j]*.010/max(.1,d))%(pi/6); a=min(a,pi/6-a)
        if d<.100: return BO
        if d<.127: return KR
        if d<.160: return GR
        if .172<d<.372: return MI if a<.165+.18*(.27-d) else KR
        if d<.402: return KR
        if d<.437: return GR
        return KR
    p.podmalowka(['#c9b496','#b29a82'],60,kr=.5,rozrzut=pi)
    for w,n,j in ((8.5,9000,.95),(7,9000,.9),(5.5,3200,.55)):
        X=r.uniform(0,S,(n,2))
        for x,y in X:
            k=barwa(x,y); q=p.odcien(k[r.integers(3)],.075 if w>6 else .12); t=np.arctan2(y-c,x-c); p.kreska(x,y,t+r.normal(0,.42)+(pi/2 if not .165<np.hypot(x-c,y-c)/S<.375 else 0),r.uniform(9,14),w*r.uniform(.8,1.1),q if w>6 else np.clip(q*1.1,0,1),kr=j*r.uniform(.75,1),suche=.08,wlos=.35,luk=.22,docisk=(.8,1,.4))
    # rowki strzyżenia wzdłuż granic barw: urywane, miękkie
    for R_ in (.100,.127,.160,.402,.437):
        a=r.uniform(0,2*pi); e=a+2*pi
        while a<e: l=r.uniform(.25,.7); p.pociagnij(luk(p,c,c,R_*S,a,a+l,9,1.1),r.uniform(2.2,3.6),rgb('#5b4048'),kr=r.uniform(.16,.34),suche=.4,docisk=(.3,1,.2)); a+=l*r.uniform(.9,1.3)
    p.laserunek('#7a5868',60,.08); p.faktura(.06); p.zapisz('dywan')
def sukno(): # filc: gąbka i krótkie, ledwo widoczne zaczesania w jedną stronę; zieleń przygaszona szarością i oliwką
    S=512; p=Plotno(S,S,'#6d8069',103); r=p.r; p.podmalowka(['#6e8069','#697c67','#73846c'],70,kat=.25,rozrzut=.5,kr=.35,wlos=.2,suche=.15); p.mokro(16,30); p.gabka('#7d9176',7,.28,.15); p.gabka('#5a7060',6,.26,.2)
    for k,n,j in (('#627964',2600,.30),('#7f9478',2600,.28),('#8b9d80',700,.22)):
        for _ in range(n): p.kreska(r.uniform(0,S),r.uniform(0,S),.25+r.normal(0,.5),r.uniform(7,15),r.uniform(3.2,6),p.odcien(k,.05),kr=j*r.uniform(.5,1),suche=.35,wlos=.5,luk=.2,docisk=(.6,1,.2))
    p.laserunek('#8a8f6e',70,.14,.1); p.ogranicz(.35); p.faktura(.05); p.zapisz('a2-sukno')
def ekran(): # płótno projekcyjne: rozwodniona biel kładziona szerokim ławkowcem w poprzek, miękkie pionowe pofałdowanie od zwijania
    S=512; p=Plotno(S,S,'#e9e5dc',104); r=p.r; p.podmalowka(['#ece8df','#e4e0d8','#f1ede4'],120,kat=0,rozrzut=.06,kr=.45,suche=.25,wlos=.3); p.mokro(22,40)
    for _ in range(16): x=r.uniform(0,S); p.pociagnij([(x+r.normal(0,9),y) for y in np.linspace(-20,S+20,6)],r.uniform(26,60),p.odcien('#cbc7c6' if r.random()<.5 else '#f8f5ec',.02),kr=r.uniform(.16,.30),suche=.2,wlos=.15,docisk=(.8,1,.7))
    p.suchym('#faf7ef',30,30,0,.05,.3,6); p.laserunek('#c9c2cc',80,.14); p.laserunek('#f3e7d0',70,.16,.2); p.ogranicz(.6); p.faktura(.03); p.zapisz('a2-ekran')
def lustro(): # szkło ze srebrem: chłodna akwarela mokre w mokre i dwa szerokie, przetarte szmatką bliki
    S=512; p=Plotno(S,S,'#abc3ca',105); r=p.r; p.laserunek('#86a6b5',90,.5); p.laserunek('#cfdfe0',80,.5,.05); p.kaluze('#8fb0bd',70,.18,.3); p.mokro(24,46)
    for x,w,k in ((168,74,.34),(256,22,.30),(396,40,.24)):
        for _ in range(4): d=r.normal(0,w*.12); p.pociagnij([(x-128+d,560),(x-40+d+r.normal(0,5),350),(x+58+d+r.normal(0,5),150),(x+140+d,-50)],w*r.uniform(.55,1),p.odcien('#eaf3f1',.02),kr=k*r.uniform(.5,.9),suche=.2,wlos=.5,docisk=(.7,1,.8))
    p.mokro(5,16); p.faktura(.02); p.zapisz('a2-lustro')
def pismo(): # kartka zapisana piórem: falujące, nieczytelne linijki różnej długości, atrament raz gęsty, raz rozwodniony
    S=256; p=Plotno(S,S,'#efe8d9',106); r=p.r; p.podmalowka(['#f2ecdf','#eae2d2','#f5f0e5'],70,kr=.5,rozrzut=pi,wlos=.15); p.gabka('#dccfb9',9,.18,.3); p.laserunek('#dccbaf',50,.2,.2)
    def slowo(x,y,l,h,k,w):
        n=max(4,int(l/3.4)); P=[(x+l*i/(n-1)+r.normal(0,.7),y+(-1)**i*h*r.uniform(.35,1)*(1.7 if r.random()<.13 else 1)) for i in range(n)]; p.pociagnij(P,w*r.uniform(.85,1.2),p.odcien(k,.08),kr=r.uniform(.62,.9),suche=.15,wlos=.2,docisk=(.7,1,.6))
    x=34
    for l in (44,58): slowo(x,32,l,5.2,'#3c4668',3.4); x+=l+11
    y=58
    for ak in ((4,150),(5,120),(3,84)):
        for i in range(ak[0]):
            x=30+(12 if i==0 else 0)+r.normal(0,1.5); kon=ak[1]+30 if i==ak[0]-1 else 224+r.normal(0,5); w=r.normal(0,.015)
            while x<kon-9: l=min(r.uniform(13,40),kon-x); slowo(x,y+(x-30)*w+r.normal(0,.6),l,3.0,'#4a5474',2.3); x+=l+r.uniform(5,9)
            y+=13.2+r.normal(0,.6)
        y+=6
    p.pociagnij([(150,y+6),(163,y-6),(170,y+8),(181,y-2),(194,y+4),(218,y-3)],2.8,rgb('#3c4668'),kr=.85,suche=.2)
    p.faktura(.05); p.zapisz('a2-pismo')
def okladki(): # dziewięć małych obrazków na czasopisma i foldery, każdy z kilku plam gwaszu; używane jest pole 170×134 pośrodku kratki
    S=513; p=Plotno(S,S,'#e9dfca',107); r=p.r; g=S/3; O=np.array
    def tlo(i,j,K,kat=0): 
        M=p.plama([(j*g-3,i*g-3),(j*g+g+3,i*g-3),(j*g+g+3,i*g+g+3),(j*g-3,i*g+g+3)],None,1,.8,.6)
        return M
    def pole(i,j,K,F,kat=0):
        M=tlo(i,j,K); x0,y0=j*g,i*g
        with p.w_masce(M):
            for _ in range(26): p.kreska(x0+r.uniform(0,g),y0+r.uniform(0,g),kat+r.normal(0,.2),r.uniform(70,150),r.uniform(26,44),p.odcien(K[r.integers(len(K))],.05),kr=.75,suche=.15,wlos=.35)
            F(lambda P:[(x0+a,y0+b) for a,b in P],lambda x,y,f,l,w,k,kr=.85,**o:p.kreska(x0+x,y0+y,f,l,w,p.odcien(k,.05),kr=kr,**{**dict(suche=.25,wlos=.4),**o}))
    pl=lambda Q,P,k,kr=.95: p.plama(Q(P),p.odcien(k,.04),kr,1.3,2.4,8)
    def malpl(Q,P,k,j,n=9,kat=0,w=13): # plama i kilka pociągnięć innego odcienia w środku
        M=pl(Q,P,k); q=O(Q(P)); a,b=q.min(0),q.max(0)
        with p.w_masce(M):
            for _ in range(n): p.kreska(r.uniform(a[0],b[0]),r.uniform(a[1],b[1]),kat+r.normal(0,.25),r.uniform(20,54),w*r.uniform(.6,1.2),p.odcien(j,.05),kr=.5,suche=.5,wlos=.6)
    def kolo(x,y,q,n=11): return [(x+np.cos(t)*q*r.uniform(.94,1.05),y+np.sin(t)*q*r.uniform(.94,1.05)) for t in np.linspace(0,2*pi,n,endpoint=False)]
    def gory(Q,K): malpl(Q,[(-5,104),(38,60),(66,88),(104,42),(150,92),(176,78),(176,176),(-5,176)],'#6f8cae','#89a5c2',10,-.7); malpl(Q,[(84,64),(104,42),(124,65),(112,61),(104,69),(95,60)],'#f0eadc','#ffffff',3,.4,6); malpl(Q,[(-5,122),(50,104),(110,124),(176,106),(176,176),(-5,176)],'#45587e','#5a6f96',10,.2)
    def morze(Q,K): malpl(Q,kolo(88,76,26),'#d9824d','#e59a62',6,.2,12); malpl(Q,[(-5,96),(176,94),(176,176),(-5,176)],'#4f749c','#7296b8',12,0,8); [K(88+r.normal(0,10+3*i),102+i*9,0,46-i*4,4.5,'#e8b583',.8) for i in range(5)]
    def wieza(Q,K): malpl(Q,[(62,34),(104,32),(106,140),(60,140)],'#efe7d6','#ded3c0',8,pi/2,9); [K(x+r.normal(0,1),y+r.normal(0,1),pi/2,12,7,'#4d5f86',.9) for x in (74,92) for y in (48,66,84,102,120)]; malpl(Q,[(-5,136),(60,128),(120,130),(176,138),(176,176),(-5,176)],'#8f9a6c','#a5ae7e',9,.1)
    def filiz(Q,K): malpl(Q,[(46,74),(122,74),(114,112),(98,126),(70,126),(54,112)],'#f1ead9','#dccfba',7,0,11); K(84,76,0,68,9,'#5d3a2c',.9); p.pociagnij(Q([(119,82),(138,80),(138,100),(114,106)]),7,p.odcien('#efe6d3'),kr=.92,suche=.15); K(84,133,0,98,8,'#efe6d3'); [p.pociagnij(Q([(x,62),(x+6,52),(x-4,42),(x+4,30)]),5,p.odcien('#f3e7d2'),kr=.55,suche=.5,docisk=(.6,1,.2)) for x in (70,94)]
    def lodz(Q,K): malpl(Q,[(84,30),(86,104),(42,104)],'#f2ebdc','#e0d6c4',6,-1,10); malpl(Q,[(94,42),(128,102),(95,104)],'#c96a4b','#d98463',5,1,9); malpl(Q,[(40,112),(134,110),(118,130),(56,130)],'#7a4a34','#956043',5,0,7); [K(r.uniform(10,160),132+i*4,0,r.uniform(30,60),4.5,'#e4eef0',.6) for i in range(8)]
    def luki(Q,K):
        for q,k in ((84,'#8a3a3c'),(64,'#d08a4c'),(45,'#ead6b2'),(27,'#4f6c94')): 
            for _ in range(2): p.pociagnij(Q([(26+np.cos(t)*q*1.18+r.normal(0,.8),146-np.sin(t)*q*1.18+r.normal(0,.8)) for t in np.linspace(-.25,1.85,12)]),21,p.odcien(k,.05),kr=.88,suche=.15,wlos=.4,docisk=(1,1,.95))
    def drzewo(Q,K): K(86,122,pi/2,52,9,'#6b4632'); malpl(Q,kolo(86,72,38,13),'#c98a4a','#dca565',14,.6,12); [K(r.uniform(58,112),r.uniform(48,96),r.uniform(0,pi),12,8,'#b06f3c',.7) for _ in range(9)]; malpl(Q,[(-5,142),(90,134),(176,144),(176,176),(-5,176)],'#8d9567','#a3aa7a',7,0,9)
    def ryba(Q,K): malpl(Q,[(34,86),(58,66),(92,64),(116,82),(140,64),(136,88),(142,112),(116,94),(90,110),(56,106)],'#d08a4c','#e2a769',9,.1,9); K(54,82,0,6,6,'#2f3142',.95,suche=0); [K(76+i*13,87,1.4+r.normal(0,.1),30-i*3,4.5,'#a35f35',.7) for i in range(3)]; [p.pociagnij(Q([(x,170),(x+6,150),(x-5,134),(x+3,118)]),6,p.odcien('#8fae9d'),kr=.8,suche=.3,docisk=(1,.9,.2)) for x in (24,40,146)]
    def lampa(Q,K): malpl(Q,[(62,40),(108,40),(128,86),(42,86)],'#f0c987','#f8ddab',8,pi/2,11); K(85,108,pi/2,42,7,'#6b4632'); malpl(Q,[(62,128),(108,128),(114,140),(56,140)],'#7a3037','#8e4148',4,0,6)
    pole(0,0,['#cfdfe6','#bfd3de','#dce8ea'],gory); pole(0,1,['#eec79a','#e9b98a','#f3d7b2'],morze); pole(0,2,['#a9c4d8','#9ab8d0','#bcd2df'],wieza)
    pole(1,0,['#7d95b4','#7089aa','#8ba2be'],filiz); pole(1,1,['#8fb3c8','#81a7bf','#a0c0d0'],lodz); pole(1,2,['#efe3c8','#e8d9ba','#f4ead4'],luki)
    pole(2,0,['#dfe3d2','#d3dac8','#e8eadb'],drzewo); pole(2,1,['#5f8a9c','#547f92','#6f98a8'],ryba); pole(2,2,['#4f5f86','#465579','#5b6b92'],lampa)
    p.faktura(.05); p.zapisz('a2-okladki')
if __name__=='__main__':
    for n in sys.argv[1:] or 'zegar dywan sukno ekran lustro pismo okladki'.split(): globals()[n]()
