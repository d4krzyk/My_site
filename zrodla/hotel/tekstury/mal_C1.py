# WŁASNE MALUNKI części C1 (kino, gry, kręgielnia, scena, dzieci…). python mal_C1.py [nazwa…]
from pedzle import *; import sys
def klep(p,x0,y0,x1,y1,k,ciem,jas,szp,pion=True,luz=1.2,koniec=True,roz=.085): # jedna klepka malowana osobno: podmalówka, własne słoje, wytarta krawędź, nierówna szczelina
    r=p.r; j=lambda:r.normal(0,luz*.5); P=[(x0+j(),y0+j()),(x1+j(),y0+j()),(x1+j(),(y0+y1)/2+j()),(x1+j(),y1+j()),(x0+j(),y1+j()),(x0+j(),(y0+y1)/2+j())]; b=p.odcien(k,roz,roz*.35); M=p.plama(P,b,1,1,1.1,14); w,h=x1-x0,y1-y0; f=pi/2 if pion else 0; L,W=(h,w) if pion else (w,h)
    with p.w_masce(M):
        for _ in range(int(3+L*W/900)): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),f+r.normal(0,.03),L*r.uniform(.4,1),W*r.uniform(.3,.6),p.odcien(b,.06),kr=.5,suche=.45,wlos=.7,luk=.015)
        typ=r.random(); c=r.uniform(.3,.7)
        for i in range(r.integers(3,7)):
            q=r.uniform(.08,.92); g=r.normal(0,.10)*W if typ<.6 else (q-c)*W*.5; a=r.uniform(-.1,.5); e=a+r.uniform(.35,.8); N=[(q*W+g*np.sin((t-a)/(e-a)*pi)+r.normal(0,.5),t*L) for t in np.linspace(a,e,5)]; N=[(x0+u,y0+v) if pion else (x0+v,y0+u) for u,v in N]
            p.pociagnij(N,r.uniform(1.6,3.8),p.odcien(ciem if r.random()<.65 else jas,.05),kr=r.uniform(.25,.55),suche=r.uniform(.2,.6),docisk=(.2,1,.1))
        if r.random()<.14: x,y=r.uniform(x0+W*.3,x1-W*.3),r.uniform(y0+W*.3,y1-W*.3); p.kreska(x,y,f,W*.22,W*.15,rgb(szp),kr=.55,suche=0); p.kreska(x-1,y-1,f,W*.12,1.6,rgb(jas),kr=.5)
        for s in ([(x0+2.2,y0,x0+2.2,y1)] if pion else [(x0,y0+2.2,x1,y0+2.2)]): p.pociagnij([(s[0]+j()*.6,s[1]),((s[0]+s[2])/2+j()*.6,(s[1]+s[3])/2+j()*.6),(s[2],s[3])],r.uniform(2,3.4),p.odcien(jas),kr=.4,suche=.6)
    for A,B in ([((x0,y0),(x0,y1)),((x0,y0),(x1,y0))]):
        if not koniec and ((A[1]==B[1])==pion): continue
        A,B=np.array(A,float),np.array(B,float); p.pociagnij([A+[j()*.5,j()*.5],A*.6+B*.4+[j()*.6,j()*.6],B+[j()*.5,j()*.5]],r.uniform(2.0,3.2),rgb(szp),kr=r.uniform(.55,.85),suche=.15,wlos=.2,docisk=(.8,1,.7))
def klepki(): # parkiet mozaikowy: 2×2 kwadraty po pięć osobnych klepek, na zmianę wzdłuż i w poprzek
    p=Plotno(512,512,'#a8653c',101); Z=['#bb7a45','#ad6a3a','#c68a50','#a66138','#b87243']
    for a in (0,1):
        for b in (0,1):
            t=np.linspace(0,256,6)+np.r_[0,p.r.normal(0,1.6,4),0]
            for i in range(5):
                k=Z[p.r.integers(5)]
                if (a+b)%2: klep(p,a*256+t[i],b*256,a*256+t[i+1],b*256+256,k,'#7d4326','#dba468','#542a20')
                else: klep(p,a*256,b*256+t[i],a*256+256,b*256+t[i+1],k,'#7d4326','#dba468','#542a20',False)
    p.laserunek('#7a3f5a',70,.08); p.ogranicz(.35); p.faktura(.05); p.zapisz('c1-klepki')
def deski_toru(n,Z,C,J,S,z): # długie klepki toru: różna szerokość, łączenia nigdy obok siebie
    p=Plotno(512,512,Z[0],z); r=p.r; m=16; g=np.linspace(0,512,m+1); g[1:-1]+=r.normal(0,2,m-1); y=r.uniform(0,512)
    for i in range(m):
        y=(y+r.uniform(150,350))%512; l=r.uniform(.42,.58)*512
        for a,b in ((y,y+l),(y+l,y+512)): klep(p,g[i],a,g[i+1],b,Z[r.integers(len(Z))],C,J,S,True,1,True,.045)
    p.ogranicz(.4); p.faktura(.04); p.zapisz(n)
def tor(): deski_toru('c1-tor',['#d9aa70','#d3a269','#dfb27a','#d0a067'],'#a96f40','#f0d0a0','#83502f',102)
def rozbieg(): deski_toru('c1-rozbieg',['#b8733f','#b06c3a','#bf7d47','#ad683b'],'#7a4024','#dda167','#532a1e',103)
def aksamit(n,K,C,J,z): # aksamit kotary: włos kładziony długimi miękkimi pociągnięciami, miejscami pogłaskany pod włos
    p=Plotno(512,512,K,z); r=p.r; p.podmalowka([K,C,J],60,kat=pi/2,rozrzut=.10,kr=.35,suche=.2,wlos=.5); p.mokro(8,30)
    for _ in range(1500): p.kreska(r.uniform(0,512),r.uniform(0,512),pi/2+r.normal(0,.16),r.uniform(14,40),r.uniform(5,10),p.odcien([K,K,C,J][r.integers(4)],.05),kr=r.uniform(.12,.34),suche=.35,wlos=.7,luk=.06,docisk=(.5,1,.3))
    for _ in range(9): p.kreska(r.uniform(0,512),r.uniform(0,512),pi/2+r.normal(0,.5),r.uniform(50,120),r.uniform(24,46),p.odcien(J),kr=.22,suche=.6,wlos=.7,luk=.2)
    p.laserunek(C,60,.14); p.ogranicz(.45); p.faktura(.05); p.zapisz(n)
def aksamit_c(): aksamit('c1-aksamit','#96493a','#743343','#b8664d',104)
def aksamit_g(): aksamit('c1-aksamit-g','#3e4b70','#2d3557','#5b6b95',105)
def wykladzina(): # wykładzina sali: strzyżona wełna, gęste, krótkie dotknięcia w trzech tonach, czasem jaśniejszy kłaczek
    p=Plotno(512,512,'#5c7499',106); r=p.r
    for k,n,j in (('#566d93',2600,.6),('#6a82a8',2600,.55),('#7f97ba',1100,.45),('#4d6186',900,.45)):
        for _ in range(n): p.kreska(r.uniform(0,512),r.uniform(0,512),r.uniform(0,pi),r.uniform(6,12),r.uniform(4,7),p.odcien(k,.05),kr=j*r.uniform(.6,1),suche=.1,wlos=.35,luk=.3,docisk=(.8,1,.4))
    for _ in range(170): p.kreska(r.uniform(0,512),r.uniform(0,512),r.uniform(0,pi),r.uniform(6,10),r.uniform(3,5),p.odcien('#b7c3d4'),kr=.5,suche=.2,luk=.4)
    p.laserunek('#46597e',60,.22); p.laserunek('#8ba0c0',40,.16,.2); p.ogranicz(.5); p.faktura(.06); p.zapisz('c1-wykladzina')
def ekran(): # płótno ekranu: perłowa farba wtarta wilgotną gąbką, prawie bez kontrastu
    p=Plotno(512,512,'#eeeae4',107); p.laserunek('#dedce2',70,.35); p.laserunek('#f8f2e6',50,.4,.1); p.gabka('#e0dee4',4,.30,.2); p.gabka('#faf6ee',6,.35,.15); p.mokro(10,30)
    for _ in range(60): p.kreska(p.r.uniform(0,512),p.r.uniform(0,512),pi/2+p.r.normal(0,.05),p.r.uniform(120,300),p.r.uniform(10,26),p.odcien('#f6f2ea' if p.r.random()<.6 else '#dfdde2',.02),kr=.16,suche=.8,wlos=.8,luk=.02,docisk=(.2,1,.1))
    p.ogranicz(.35); p.faktura(.05); p.zapisz('c1-ekran')
def maskownica(): # tkanina głośnika: gruba, luźna plecionka, każda nitka osobno, w dziurkach ciemno
    p=Plotno(256,256,'#4a3631',108); r=p.r; m=18; d=256/m
    for j in range(m):
        for i in range(m):
            x,y=(i+.5)*d+r.normal(0,.7),(j+.5)*d+r.normal(0,.7); f=(0 if (i+j)%2 else pi/2)+r.normal(0,.10); k=p.odcien('#c4a67a' if r.random()<.8 else '#a9855f',.07,.03); p.kreska(x,y,f,d*r.uniform(1.15,1.45),d*r.uniform(.56,.78),k,kr=.92,suche=.12,wlos=.7,docisk=(.55,1,.55)); p.kreska(x-.8,y-1.2,f,d*.7,2,p.odcien('#e6cfa6'),kr=.45,suche=.4)
    p.laserunek('#7a4a55',50,.10); p.ogranicz(.2); p.faktura(.05); p.zapisz('c1-maskownica')
def siatka(): # druciana kulka mikrofonu: dwa ukosy drutu, każdy przeplot osobnym dotknięciem
    p=Plotno(256,256,'#55525c',112); r=p.r; m=14; d=256/m
    for j in range(m):
        for i in range(m):
            for a,b,f in ((0,0,pi/4),(.5,.5,-pi/4)): x,y=(i+a)*d+r.normal(0,.6),(j+b)*d+r.normal(0,.6); p.kreska(x,y,f+r.normal(0,.09),d*r.uniform(1.0,1.25),d*r.uniform(.34,.46),p.odcien('#c9c8cc',.06),kr=.92,suche=.1,wlos=.5,docisk=(.6,1,.6)); p.kreska(x-.6,y-1,f,d*.6,1.8,p.odcien('#f3f0ea'),kr=.55,suche=.4)
    p.ogranicz(.2); p.faktura(.04); p.zapisz('c1-siatka')
def luk(cx,cy,R,a,b,n=9,e=1,dr=0,r=None): return [(cx+np.cos(t)*R*(1+(r.normal(0,dr) if r is not None else 0)),cy+np.sin(t)*R*e*(1+(r.normal(0,dr) if r is not None else 0))) for t in np.linspace(a,b,n)]
def plyta(): # płyta gramofonowa: rowki malowane łukami od ręki, dwa rozmazane odblaski
    p=Plotno(256,256,'#2c2226',109); r=p.r; p.podmalowka(['#2f2529','#272027'],60,kr=.6,rozrzut=pi)
    for R in np.arange(26,126,4.2):
        for _ in range(3): a=r.uniform(0,2*pi); p.pociagnij(luk(128,128,R+r.normal(0,.7),a,a+r.uniform(1.2,2.8),12,1,.006,r),r.uniform(1.5,3),p.odcien('#61525b' if r.random()<.6 else '#1c151b',.08),kr=r.uniform(.35,.7),suche=.4,docisk=(.3,1,.2))
    for a in (.6,.6+pi):
        for R in range(34,120,11): p.pociagnij(luk(128,128,R,a-.22+r.normal(0,.05),a+.22+r.normal(0,.05),6),11,rgb('#a3959e'),kr=.26,suche=.5,wlos=.8,docisk=(.2,1,.2))
    p.faktura(.05); p.zapisz('c1-plyta')
def fliper(): # pole gry; 427 px = 1 m, dół obrazu = strona gracza; środek pola (256, …)
    p=Plotno(512,512,'#e6d5b8',110); r=p.r; X=lambda x:256-x*427; Y=lambda z:512-(z+.70)*427; pk=lambda L:[(X(a),Y(b)) for a,b in L]
    p.podmalowka(['#ead9bd','#e0cdae','#efe1c8'],60,kr=.6,rozrzut=.6,kat=1.2); p.gabka('#d3bb98',12,.25,.3)
    M=p.plama(pk([(-.36,.496),(.36,.496),(.36,.02),(.25,-.10),(.15,-.03),(.05,-.16),(-.07,-.05),(-.18,-.19),(-.27,-.04),(-.36,-.12)]),'#5a78a4',1,1.6,3,16)   # niebo z falą
    with p.w_masce(M):
        p.podmalowka(['#5f80ad','#527099','#6e8eb8'],44,kr=.6,kat=.3,rozrzut=.5,wlos=.6); p.kaluze('#47628c',30,.3,.3)
        for z0 in (.06,.13,.40): p.pociagnij([(X(x),Y(z0+.035*np.sin(x*9+z0*20))) for x in np.linspace(-.34,.34,9)],15,p.odcien('#8fabd0'),kr=.55,suche=.5,wlos=.7,docisk=(.3,1,.2))
    for i in range(2): p.pociagnij([(X(a),Y(b)) for a,b in ((-.36,-.115),(-.27,-.04),(-.18,-.19),(-.07,-.05),(.05,-.16),(.15,-.03),(.25,-.10),(.36,.02))],(11,4)[i],p.odcien(('#f3ead6','#fffaf0')[i]),kr=(.95,.5)[i],suche=.12,docisk=(1,1,.9))
    for x,z,k,q in ((-.17,.30,'#b45a45','#d58266'),(.07,.32,'#b45a45','#d58266'),(-.05,.13,'#b45a45','#d58266')):   # kręgi pod grzybkami
        n=11; f=r.uniform(0,1); p.plama([(X(x)+np.cos(t+f)*44*r.uniform(.94,1.06),Y(z)+np.sin(t+f)*44*r.uniform(.94,1.06)) for t in np.linspace(0,2*pi,n,False)],'#f0e4cd',1,1.3,2.5,9)
        M=p.plama([(X(x)+np.cos(t+f)*36*r.uniform(.94,1.06),Y(z)+np.sin(t+f)*36*r.uniform(.94,1.06)) for t in np.linspace(0,2*pi,n,False)],k,1,1.3,2.5,9)
        with p.w_masce(M): [p.pociagnij(luk(X(x),Y(z),R,a,a+r.uniform(1.4,2.6),8),8,p.odcien(q),kr=.5,suche=.5,wlos=.7) for R in (20,30) for a in r.uniform(0,6,3)]
    for i,k in enumerate(('#c96d4f','#d9a24f','#6f8db5','#d9a24f','#c96d4f')):   # wachlarz pięciu pól nad łapkami, każde innym ruchem
        a=(i-2)*.36; c,s=np.cos(a),np.sin(a); P=[(X(u*c+w*s),Y(-.44+w*c-u*s)) for u,w in ((-.028,.085),(.028,.085),(.047,.185),(0,.215),(-.047,.185))]; M=p.plama(P,k,1,1.2,2.2,8)
        with p.w_masce(M): [p.kreska(r.uniform(min(q[0] for q in P),max(q[0] for q in P)),r.uniform(min(q[1] for q in P),max(q[1] for q in P)),pi/2-a+r.normal(0,.2),40,9,p.odcien(np.clip(rgb(k)*1.16,0,1)),kr=.5,suche=.5,wlos=.8) for _ in range(5)]
        p.pociagnij(P+P[:1],2.6,p.odcien('#6a3a3a'),kr=.7,suche=.3)
    for s in (-1,1): # boczne tory: trzy klinowe strzałki
        for i in range(3): z=-.36+i*.085; p.pociagnij(pk([(s*.235-.034,z),(s*.235,z+.040),(s*.235+.034,z)]),14-i,p.odcien('#3e4d74'),kr=.85,suche=.2,docisk=(.8,1,.6))
    p.laserunek('#c08a66',60,.10); p.faktura(.05); p.zapisz('c1-fliper')
# ---- arkusz 4×4 małych obrazków po 128 px: odbitki z ciemni, obraz ze sztalugi, okładki, ekran automatu, strona z nutami ----
class Kom: # okienko arkusza: własny układ 0..128, y w dół; wszystko maluje tylko w swoim polu
    def __init__(s,p,i): s.p,s.x,s.y=p,(i%4)*128,(i//4)*128; M=np.zeros((512,512)); M[s.y:s.y+128,s.x:s.x+128]=1; s.M=M
    def __enter__(s): s.w=s.p.w_masce(s.M); s.w.__enter__(); return s
    def __exit__(s,*a): s.w.__exit__()
    def pk(s,L): return [(s.x+a,s.y+b) for a,b in L]
    def tlo(s,K,sz=40,kat=0,roz=.3,n=26,**o):
        s.p.naloz(np.ones((512,512)),rgb(K[0])); [s.p.kreska(s.x+s.p.r.uniform(0,128),s.y+s.p.r.uniform(0,128),kat+s.p.r.normal(0,roz),sz*2,sz*s.p.r.uniform(.5,1),s.p.odcien(K[s.p.r.integers(len(K))]),kr=.6,**{**dict(suche=.3,wlos=.6),**o}) for _ in range(n)]
    def pl(s,L,k,kr=1,j=None,kat=0,sz=9): # kształt i kilka jaśniejszych pociągnięć w środku
        P=s.pk(L); M=s.p.plama(P,s.p.odcien(k,.03),kr,1,1.6,8); A=np.array(P); a,b=A.min(0),A.max(0)
        with s.p.w_masce(M): [s.p.kreska(s.p.r.uniform(a[0],b[0]),s.p.r.uniform(a[1],b[1]),kat+s.p.r.normal(0,.25),max(16,(b-a).max()*.6),sz*s.p.r.uniform(.6,1.2),s.p.odcien(j or np.clip(rgb(k)*1.12,0,1),.06),kr=.45,suche=.5,wlos=.7) for _ in range(6)]
    def kolo(s,x,y,R,k,j=None,e=1): f=s.p.r.uniform(0,1); s.pl([(x+np.cos(t+f)*R*s.p.r.uniform(.93,1.07),y+np.sin(t+f)*R*e*s.p.r.uniform(.93,1.07)) for t in np.linspace(0,2*pi,11,False)],k,1,j)
    def l(s,L,sz,k,kr=.8,**o): s.p.pociagnij(s.pk(L),sz,s.p.odcien(k),kr=kr,**{**dict(suche=.25),**o})
def obrazki():
    p=Plotno(512,512,'#d8c9b8',111); r=p.r
    with Kom(p,0) as c: # odbitka: jezioro i góry w szarych błękitach
        c.tlo(['#c9d1d6','#bcc6ce','#d8dcdb']); c.pl([(-5,70),(18,44),(34,58),(58,26),(84,60),(100,48),(134,74),(134,90),(-5,90)],'#7d8b9c'); c.pl([(50,36),(58,26),(68,38),(60,44)],'#e6e8e6'); c.pl([(-5,84),(134,80),(134,134),(-5,134)],'#5b6b7f',kat=0); [c.l([(r.uniform(5,50),y),(r.uniform(70,120),y+r.normal(0,2))],3,'#a7b4c0',.6) for y in range(92,126,8)]; c.pl([(-5,96),(26,90),(40,104),(22,134),(-5,134)],'#36414f')
    with Kom(p,1) as c: # odbitka: słońce nad morzem w sepii
        c.tlo(['#d8c2a2','#cdb391','#e3d0b2']); c.kolo(66,48,17,'#f2e6cd'); c.pl([(-5,74),(134,70),(134,134),(-5,134)],'#8a6c58',kat=0); [c.l([(r.uniform(2,50),y),(r.uniform(74,126),y+r.normal(0,2))],3.4,'#c9a988',.6) for y in range(80,126,8)]; [c.l([(58+r.normal(0,5),y),(76+r.normal(0,5),y+1)],4,'#f0e0c4',.8) for y in (80,90,101,113)]
    with Kom(p,2) as c: # odbitka: samotne drzewo na pagórku
        c.tlo(['#d2cfc8','#c4c1be','#dedad0']); c.pl([(-5,98),(40,84),(90,86),(134,102),(134,134),(-5,134)],'#6d6a6e'); c.l([(66,96),(64,76),(67,52)],7,'#3e3a40',.95,docisk=(1,.8,.5)); [c.kolo(x,y,q,'#514d54','#7f7b80') for x,y,q in ((52,48,17),(78,46,19),(66,32,18))]
    with Kom(p,3) as c: # obraz na sztaludze: wzgórza i słońce
        c.tlo(['#a9bcd2','#b9c9da','#9db2cb'],36,.1); c.kolo(94,34,14,'#dcae5c','#efc983'); c.l([(16,30),(34,25),(54,31)],10,'#eef0ee',.8); c.l([(28,37),(46,35)],7,'#eef0ee',.7); c.pl([(-5,82),(24,60),(58,76),(86,62),(134,80),(134,134),(-5,134)],'#8c9d7c',kat=.4); c.pl([(-5,104),(40,88),(92,100),(134,90),(134,134),(-5,134)],'#6f845f',kat=-.2); c.l([(64,134),(58,116),(72,104),(66,93)],7,'#ddc79c',.85,docisk=(1,.7,.4)); c.pl([(22,84),(22,72),(31,64),(40,72),(40,85)],'#eadcc4')
    with Kom(p,4) as c: c.tlo(['#dccfbd','#d4c4b0','#e5dacb']); c.kolo(64,64,44,'#a35540','#bf7159'); c.kolo(70,60,24,'#e3d6c3'); c.kolo(73,58,10,'#3c4869')   # okładki płyt
    with Kom(p,5) as c: c.tlo(['#6d86ac','#6179a0','#7b94b8']); [c.l([(-4,y),(30,y-14),(64,y+4),(98,y-12),(132,y+2)],10,k,.9,docisk=(1,1,.9)) for y,k in ((38,'#ece2cf'),(62,'#d9a955'),(86,'#ece2cf'),(108,'#3f4d74'))]
    with Kom(p,6) as c: c.tlo(['#9a5540','#8d4a3a','#aa644c']); c.kolo(64,58,30,'#e2d4bf'); c.pl([(20,134),(50,88),(78,88),(110,134)],'#3c4869')   # okładki gazet
    with Kom(p,7) as c: c.tlo(['#7189ae','#647da3','#8098ba']); c.pl([(18,106),(64,26),(110,106)],'#dcae5c'); c.pl([(44,106),(64,68),(86,106)],'#e8dcc8')
    with Kom(p,8) as c: c.tlo(['#d8ab5c','#cd9f50','#e2b96f']); c.pl([(16,96),(24,56),(100,40),(114,92)],'#3f4d74'); c.kolo(44,84,15,'#e8dcc8'); c.kolo(88,80,15,'#e8dcc8')
    with Kom(p,9) as c: c.tlo(['#414e75','#384468','#4c5a84']); c.kolo(82,42,20,'#e6d9c5'); c.pl([(-5,134),(-5,92),(40,66),(74,94),(134,74),(134,134)],'#6d86ac')
    with Kom(p,10) as c: c.tlo(['#6d86ac','#6179a0','#7b94b8']); [c.pl([(x,112),(x+2,y),(x+20,y-5),(x+21,112)],k,1,None,pi/2) for x,y,k in ((18,72,'#e8dcc8'),(48,44,'#d9a955'),(80,60,'#e8dcc8'))]
    with Kom(p,11) as c: c.tlo(['#9a5540','#8d4a3a','#aa644c']); [c.l(luk(64,104,R,-pi,0,9,1,.02,r),13,k,.92,docisk=(1,1,.9)) for R,k in ((62,'#d9a955'),(42,'#e8dcc8'),(22,'#5f79a3'))]
    with Kom(p,12) as c: # ekran automatu: granatowa noc, wzgórza i droga, żadnych liter
        c.tlo(['#26304e','#2d3859','#212a45'],40,0,.15); c.kolo(98,34,11,'#e6dcc6'); c.pl([(-5,88),(30,70),(62,86),(96,66),(134,84),(134,134),(-5,134)],'#3f5d86'); c.pl([(-5,108),(44,96),(134,106),(134,134),(-5,134)],'#4d7a7f'); [c.l([(x,y),(x+2.5,y+.6)],2.8,'#d8dfe6',.8,suche=0) for x,y in r.uniform((6,8),(122,60),(16,2))]
    with Kom(p,13) as c: # strona z nutami: pięciolinie od ręki i kropki
        c.tlo(['#f1ebdc','#e9e2d2','#f6f1e6'])
        for y0 in (36,78):
            for i in range(4): c.l([(8,y0+i*5+r.normal(0,.5)),(64,y0+i*5+r.normal(0,.8)),(120,y0+i*5+r.normal(0,.5))],1.5,'#6d6a78',.6)
            for x in np.arange(18,116,13)+r.normal(0,2,8): y=y0+r.uniform(0,15); c.l([(x,y),(x+4,y-1.5)],5,'#38385a',.9,suche=0); c.l([(x+4.5,y-1),(x+4.8,y-13)],1.6,'#38385a',.8,suche=0)
    with Kom(p,14) as c: # karta wyników: krzywa tabelka ołówkiem, w okienkach krzyżyki i ptaszki, żadnych cyfr
        c.tlo(['#f1ebdc','#ebe4d5','#f6f1e6'],50,.2,.3,18)
        for i in range(5): y=20+i*22; c.l([(9,y+r.normal(0,1)),(60,y+r.normal(0,1.2)),(119,y+r.normal(0,1))],2.4,'#5f7599',.8)
        for i in range(6): x=(9,42,61,80,99,118)[i]; c.l([(x+r.normal(0,1),20),(x+r.normal(0,1.2),64),(x+r.normal(0,1),108)],2.2,'#5f7599',.75)
        for i in range(4):
            y=31+i*22; c.l([(15,y+r.normal(0,1)),(24,y-2),(35,y+r.normal(0,2))],4,('#a5533f','#3f4d74','#c0924a','#6a7f9f')[i],.8)
            for j in range(4):
                x=51.5+j*19; q=r.random()
                if q<.45: c.l([(x-4,y-5),(x+4,y+5)],2.6,'#4a4860',.85); c.l([(x+4,y-5),(x-4,y+5)],2.6,'#4a4860',.85)
                elif q<.8: c.l([(x-5,y),(x-1,y+5),(x+5,y-6)],2.6,'#a5533f',.85)
    with Kom(p,15) as c: c.tlo(['#e6dcc8','#dccfb9','#efe7d8'])
    p.faktura(.05); p.zapisz('c1-obrazki')
W=dict(siatka=siatka,klepki=klepki,tor=tor,rozbieg=rozbieg,aksamit=aksamit_c,aksamitg=aksamit_g,wykladzina=wykladzina,ekran=ekran,maskownica=maskownica,plyta=plyta,fliper=fliper,obrazki=obrazki)
if __name__=='__main__':
    for n in sys.argv[1:] or W: W[n]()
