# PRL: nowy styl mebli (2026-12-27, zdjęcia od autora). Płaskie forniry na połysk, cienkie krawędzie, szczupłe nogi zwężane ku dołowi, cienkie poduchy.
# Kanciasta sylwetka i miękkie cieniowanie zostają. Mebel jest PUSTY: naczynia, książki i serwetki to osobne rzeczy na końcu pliku.
from B2 import *
MA='p-mahon'; OR='p-orzech'; JE='p-jesion'; BR='p-brzoza'; CC='p-czeczota'; NB='p-obicie-siwe'; ZI='p-zielen'; SK='p-skaj'; OL='p-oliwka'; WI='p-wino'; NA='p-narzuta'; CR='metal'; CZa=Q['czern']; KR=Q['krem']; PO=Q['porcelana']; SW='swiatlo'; SY='p-szyba'; TE='p-tek'; CY='p-cytryna'; AD='p-adamaszek'; OS='p-ostroluk'; PC='p-plecionka'; RD='p-rdza'; OC='p-orzech-c'; MO=Q['musztarda2']
SKY={AD:1.5}   # adamaszek: kafel 0,30 m szerokości i 0,45 m wysokości
def _pas(c):   # tkanina jak naprawdę skrojona: wzór rzutowany z sześciu stron w osiach poduszki, środek wzoru na środku każdej części
    P=np.array(c[0],float); q=P-P.mean(0); A=np.linalg.svd(q,full_matrices=False)[2]; ix=int(np.argmax(np.abs(A[:,0]))); X=np.array([1.,0,0]); w=np.ptp(P,axis=0)
    if w[0]<.16 and w[1]>.12: B=[np.array([0,1.,0]),np.array([0,0,1.])]   # bok: wzór stoi pionowo, a nie po przekątnej
    else: B=[A[i] for i in range(3) if i!=ix]; B=[b*np.sign(b[int(np.argmax(np.abs(b)))]) for b in B]
    c0=(P.min(0)+P.max(0))/2; S=uvm.KAFEL[c[2]]; Sy=S*SKY.get(c[2],1); U=[]
    if abs(B[0][1])>.5 and abs(B[0][1])<abs(B[1][1]): B=B[::-1]
    for f in c[1]:
        p=P[f]-c0; n=sum((np.cross(p[a]-p[0],p[(a+1)%len(f)]-p[0]) for a in range(len(f))),np.zeros(3)); d=[abs(n@X),abs(n@B[0]),abs(n@B[1])]; k=int(np.argmax(d)); h=[B[0],B[1]][int(abs(B[1][1])>abs(B[0][1]))] ; o=B[1] if h is B[0] else B[0]   # h: kierunek najbardziej pionowy, o: w głąb
        a,b=((o,h) if k==0 else (X,o if (k==1)==(h is B[0]) else h)); m=-1 if k==0 and n[0]<0 else 1; U.append([(.5+m*float(v@a)/S,.5+float(v@b)/Sy) for v in p])
    return (c[0],c[1],c[2],U,*c[4:])
def tkane(f):   # dekorator: wszystkie części z tkanin dostają prosty wzór
    def g(): n=len(CZ); f(); CZ[n:]=[_pas(c) if c[2] in(OL,WI,NB,ZI,SK,AD,OS,PC,RD,'p-zaslona') and c[3] is None else c for c in CZ[n:]]
    g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
def pl(x0,x1,y0,y1,z0,z1,mat,f=0,kolor=None):   # płyta meblowa: zwykła deska z ostrą krawędzią; ścięcie tylko wtedy, gdy ma być widać (od 5 mm), bo mniejsze ginie, a kosztuje czterokrotnie więcej trójkątów
    klocek(x0,x1,y0,y1,z0,z1,mat,kolor) if f<.005 else bryla(x0,x1,y0,y1,z0,z1,mat,f,f,kolor=kolor,kat=30,n=1)
def drzwi(x0,x1,y0,y1,z,mat,galka=None,g=.020): # gładkie skrzydło; galka=(x,y)
    pl(x0+.004,x1-.004,y0+.004,y1-.004,z-g,z+.004,mat,.007)
    if mat in uvm.DRZEWA and x1-x0>y1-y0>.25:   # fornir na froncie zawsze stoi pionowo, także na szerokich drzwiach
        P,F,m,_,*r=CZ[-1]; V=np.array(P,float); w=round(x0*7.3+y0*3.1,3)%1; CZ[-1]=(P,F,m,[(lambda k:[((v[(2,0,0)[k]]/1.2+w),v[(1,2,1)[k]]/1.2) for v in V[f]])(int(np.argmin(np.ptp(V[f],axis=0)))) for f in F],*r)
    if galka: mosiadz(*galka,z-g)
MB=('blacha',Q['musztarda2'])   # mosiądz jako metal, nie farba
def mosiadz(x,y,z,r=.016): r=max(r,.016); toczone([(r*.62,-.003),(r*1.10,.016),(r*.80,.030),(0,.034)],*MB,6,mac=lambda p:(x+p[0],y+p[2],z-p[1]),kat=60)   # jedna pękata, kanciasta gałka, jak guzik na kurtce postaci
def nozka(x,z,h,dx=0,dz=0,a=.020,b=.012,mat=OR,y0=0,kolor=None): rurka([(x,y0+h,z),(x+dx,y0,z+dz)],[a,b],mat,kolor,4,True,30)   # noga szczupła, zwężana; dx, dz: rozchylenie
# ---------- MEBLOŚCIANKA: moduły po 80 cm, wspólne linie podziału ----------
def segment(mod,mat=MA,wn=BR,H=2.16,D=.44,Dg=.32,wm=.80,fr=None):   # dół głębszy (D) niż góra (Dg), blat na szwie; wnęki wyłożone jasną brzozą, tylko krawędzie w kolorze frontów; szafa ma pełną głębokość
    fr=fr or mat; n0=len(CZ); n=len(mod); W=n*wm; z0,z1=-D/2,D/2; zg=z1-Dg; g=.020; Y=(.085,.625,1.640); pel=lambda i:0<=i<n and mod[i]=='szafa'
    pl(-W/2+.03,W/2-.03,0,.09,z0+.045,z1-.02,KL,.003,CZa)
    for i in range(n+1):   # boki
        x=-W/2+i*wm; a,b=max(-W/2,x-g/2),min(W/2,x+g/2); zf=z0 if pel(i) or pel(i-1) else zg
        if zf==z0: pl(a,b,Y[0]+.002*(i%2),H-.003*(i%2),z0,z1-.004,mat)
        else: pl(a,b,Y[0]+.002*(i%2),Y[1]+.004,z0,z1-.004,mat); pl(a,b,Y[1]-.004,H-.003*(i%2),zg,z1-.0075,mat)
    klocek(-W/2+.006,W/2-.006,Y[0]+.012,H-.030,z1-.022,z1-.012,mat); pl(-W/2+.004,W/2-.004,Y[0]+.0045,Y[0]+.022,z0+.003,z1-.009,mat)
    i=0
    while i<n:   # wieńce i blat ciągną się przez sąsiednie moduły tej samej głębokości
        j=i
        while j<n and pel(j)==pel(i): j+=1
        a,b=-W/2+i*wm+.004,-W/2+j*wm-.004; zf=z0 if pel(i) else zg; pl(a,b,H-.024,H-.008,zf+.003,z1-.009,mat)
        if not pel(i): pl(a-.001,b+.001,Y[1]-.002,Y[1]+.020,z0-.006,z1-.009,mat)
        i=j
    for i,m in enumerate(mod):
        a,b=-W/2+i*wm+g/2,-W/2+(i+1)*wm-g/2; c=(a+b)/2; zf=z0 if m=='szafa' else zg
        def dw(u,v,yg,zz): [drzwi(a-.007+(c-a+.007)*k,(c if k==0 else b+.007),u,v,zz+.002,fr,(c+(-.045 if k==0 else .045),yg)) for k in (0,1)]
        def polka(y,zz=0): pl(a-.005,b+.005,y-g/2,y+g/2,zf+.006,zf+.024,mat); klocek(a-.003,b+.003,y-g/2+.0025,y+g/2-.0025,zf+.018,z1-.0225,wn)
        def wneka(u,v):   # wyłożenie: plecy i dwa boki
            klocek(a-.003,b+.003,u-.004,v+.004,z1-.027,z1-.016,wn); [klocek(*q,u-.0045,v+.0045,zf+.022,z1-.020,wn) for q in ((a-.003,a+.003),(b-.003,b+.003))]
        pl(a-.005,b+.005,Y[2]-g/2,Y[2]+g/2,zf+.005,z1-.017,mat); dw(Y[2]+.004,H-.004,Y[2]+.055,zf)
        if m=='szafa': dw(Y[0]+.002,Y[2]-.004,.98,z0); continue
        dw(Y[0]+.002,Y[1]-.004,Y[1]-.055,z0)
        if m in('barek','szuflady'): klocek(a-.004,b+.004,.912,1.318,zf+.003,zf+.016,mat)   # za frontami: w szparach widać ciemne drewno, a nie jasne wnętrze
        if m=='barek': wneka(.65,.895); wneka(1.335,1.63); polka(.905); polka(1.325); drzwi(a-.007,b+.007,.905,1.325,zf+.002,fr); mosiadz(c,1.285,zf-.018,.009)
        elif m=='szuflady':   # trzy małe szuflady, obok klapa
            wneka(.65,.895); wneka(1.335,1.63); polka(.905); polka(1.325); q=a+.27
            for k in range(3): drzwi(a-.007,q,.905+k*.14,1.045+k*.14,zf+.002,fr,((a+q)/2,.975+k*.14))
            drzwi(q,b+.007,.905,1.325,zf+.002,fr); mosiadz((q+b)/2,1.285,zf-.018,.009)
        elif m=='witryna':   # przesuwane szyby w dwóch rowkach, szklana półka
            wneka(.65,1.63); polka(1.185)
            for y in (.646,1.165): pl(a-.004,b+.004,y,y+.010,zf+.008,zf+.034,mat,.002)
            klocek(a+.004,c+.03,.652,1.168,zf+.024,zf+.028,SY); klocek(c-.03,b-.004,.652,1.168,zf+.013,zf+.017,SY); klocek(a-.002,b+.002,.905,.911,zf+.05,z1-.024,SY)
        elif m=='polki': wneka(.65,1.63); polka(.965); polka(1.305)
    if fr==CC:   # czeczota: arkusze zbite lustrzanie na osi każdej pary drzwi
        for q in range(n0,len(CZ)):
            P,F,m,uv,*r=CZ[q]
            if m!=CC: continue
            P=np.array(P,float); x=P[:,0].mean(); c=-W/2+(int((x+W/2)//wm)+.5)*wm; U=[]
            for f in F:
                p=P[f]; k=int(np.argmin(np.ptp(p,axis=0))); a,b=((2,1),(0,2),(0,1))[k]; U.append([((v[a]-(c if a==0 else 0))/1.2,(v[b]+(.17 if mod[int((x+W/2)//wm)]=='szafa' else .52))/1.2) for v in p])
            CZ[q]=(CZ[q][0],F,m,U,*r)
@mebel
def p_meblosc(): segment(['szuflady','witryna','szafa'])
@mebel
def p_segment(): segment(['szafa','barek'])
@mebel
def p_segment_j(): segment(['szafa','polki'],OR,fr=CC)
@mebel
def p_meblosc_c(): segment(['szafa','witryna','barek'],OR,fr=CC)
# ---------- SIEDZENIA ----------
def _fotel(ob):   # rama z boków: przednia noga prosta, tylna odchylona, płaski podłokietnik wystający przed nogę; dwie cienkie poduchy
    for s in (-1,1):
        x=s*.315; bokd([(-.335,0),(-.300,0),(-.285,.575),(-.340,.575)],x,.030,OR,None,.005); bokd([(.355,0),(.385,0),(.300,.552),(.245,.552)],x,.030,OR,None,.005)
        bokd([(-.395,.578),(-.380,.562),(.330,.540),(.340,.552),(.335,.566),(-.390,.602)],s*.319,.056,OR,None,.006)
        bokd([(-.300,.235),(.300,.175),(.318,.235),(-.300,.300)],s*.301,.022,OR,None,.004)
    for z,y in ((-.245,.235),(.215,.195)): pl(-.300,.300,y+.045,y+.086,z-.012,z+.012,OR)
    tilt=lambda a,oy,oz:(lambda p:(p[0],oy+(p[1])*cos(a)-(p[2])*sin(a),oz+(p[1])*sin(a)+(p[2])*cos(a)))
    pod_(-.285,.285,0,.105,-.330,.265,ob,.030,None,tilt(.110,.292,-.020),.012); pod_(-.285,.285,0,.105,-.020,.545,ob,.030,None,tilt(-1.255,.360,.235),.012)
@tkane
@mebel
def p_fotel(): _fotel(OL)
@tkane
@mebel
def p_fotel_o(): _fotel(OS)
def _fotel2(ob):   # kanciasty fotel klubowy: tapicerowana skrzynia, czarne lakierowane nakładki na podłokietnikach, krótkie skośne nóżki
    pl(-.315,.315,.170,.300,-.340,.330,ob,.012); 
    for s in (-1,1):
        bokd([(-.375,.155),(.345,.155),(.375,.560),(-.355,.560)],s*.345,.085,ob,None,.014); bokd([(-.405,.556),(.350,.556),(.345,.578),(-.395,.590),(-.410,.580)],s*.345,.070,KL,CZa,.007)
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-.300,.300,0,.130,-.350,.240,ob,.035,None,t(.07,.296,-.020),.014); pod_(-.302,.302,0,.120,-.080,.560,ob,.035,None,t(-1.32,.330,.265),.014)
    for sx in (-1,1): nozka(sx*.300,-.300,.170,sx*.025,-.030,.020,.012); nozka(sx*.300,.290,.170,sx*.025,.045,.020,.012)
@tkane
@mebel
def p_fotel2(): _fotel2(WI)
@tkane
@mebel
def p_fotel2_a(): _fotel2(AD)
def _puf(ob):   # kwadratowy puf na krótkich nóżkach
    pod_(-.235,.235,.110,.400,-.235,.235,ob,.040,None,None,.018); [nozka(sx*.185,sz*.185,.125,sx*.012,sz*.012,.018,.012) for sx in (-1,1) for sz in (-1,1)]
@tkane
@mebel
def p_puf(): _puf(NB)
@tkane
@mebel
def p_puf_p(): _puf(PC)
def _wersalka(ob):   # wersalka: skrzynia z forniru, siedzisko i oparcie tej samej długości, boki jak deski, wałek
    W=.96; pl(-W+.006,W-.006,.115,.255,-.395,.340,MA,.004)
    for s in (-1,1): bokd([(-.420,.085),(.400,.085),(.465,.560),(.440,.580),(-.320,.500),(-.420,.470)],s*(W+.002),.030,MA,None,.006); [nozka(s*(W-.13),z,.120,0,0,.020,.015,KL,0,CZa) for z in (-.33,.28)]
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-W+.008,W-.008,0,.185,-.420,.300,ob,.045,None,t(.05,.250,-.020),.014); pod_(-W+.008,W-.008,0,.150,-.06,.520,ob,.045,None,t(-1.32,.330,.315),.014)
@tkane
@mebel
def p_wersalka(): _wersalka(OL)
@tkane
@mebel
def p_wersalka_a(): _wersalka(AD)
@mebel
def p_krzeslo_g():   # krzesło do czytelni: grube, kanciaste siedzisko, tylne nogi przechodzą w oparcie, cztery szerokie szczebelki i poprzeczki w kształcie H
    plan([(-.180,-.215),(.180,-.215),(.222,-.150),(.196,.150),(.160,.186),(-.160,.186),(-.196,.150),(-.222,-.150)],.449,.038,JE,None,.010)
    for s in (-1,1):
        rurka([(s*.200,0,.262),(s*.158,.440,.150),(s*.186,.800,.262)],[.019,.028,.022],JE,None,4,True,30); nozka(s*.150,-.145,.440,s*.040,-.045,.027,.018,JE)
        rurka([(s*.169,.215,-.166),(s*.179,.215,.205)],.015,JE,None,4,True,30)
    rurka([(-.172,.215,.02),(.172,.215,.02)],.014,JE,None,4,True,30)
    P=[(x,.800,.262+.028*(1-(x/.2)**2)) for x in (-.212,-.10,0,.10,.212)]; pasek(P,.098,.030,JE,None,.008)
    for x in (-.105,-.035,.035,.105): q=.028*(1-(x/.2)**2); mocuj(lambda:klocek(x-.021,x+.021,0,1,-.008,.008,JE),lambda p:(p[0]*(1+.10*p[1]),.455+.325*p[1],.150+(.104+q)*p[1]+p[2]))
@mebel
def p_nadstawka():   # półki nad tapczanem na dwóch bokach stojących za łóżkiem: szafka, otwarte przegródki i długa półka na radio
    W,H,D=1.00,1.80,.26; z0,z1=-D/2,D/2; g=.020
    for s in (-1,1): pl(s*W-(g if s>0 else 0),s*W+(0 if s>0 else g),0,H,z0,z1,JE)
    for y in (1.015,1.300,H-.0135): pl(-W+.006,W-.006,y-g/2,y+g/2,z0+.004,z1-.014,JE)
    klocek(-W+.008,W-.008,1.010,H-.010,z1-.016,z1-.006,JE); klocek(-W+.010,W-.010,.420,1.006,z1-.030,z1-.0195,'b2-plecionka')
    for x in (-.36,.32): pl(x-g/2,x+g/2,1.305,H-.018,z0+.006,z1-.0145,JE)
    pl(-.355,W-.014,1.540,1.558,z0+.010,z1-.0150,JE); drzwi(-W+.015,-.352,1.304,H-.016,z0+.004,JE,(-.40,1.36))
@tkane
@mebel
def p_krzeslo():   # gięta sklejka w obiciu: siedzisko i osobne, wygięte oparcie na dwóch smukłych słupkach
    pod_(-.215,.215,.415,.470,-.215,.205,WI,.050,None,None,.010)
    for s in (-1,1): nozka(s*.165,-.165,.420,s*.030,-.030,.018,.011); rurka([(s*.205,0,.262),(s*.180,.430,.190),(s*.165,.800,.262)],[.011,.018,.012],OR,None,4,True,30)
    for z in (-.160,.182): pl(-.165,.165,.368,.412,z-.010,z+.010,OR)
    for s in (-1,1): pl(s*.170-.010,s*.170+.010,.372,.408,-.155,.180,OR)
    R=[]
    for y,w,q in ((.600,.170,0),(.612,.190,.008),(.700,.203,.014),(.805,.200,.012),(.822,.182,0)):
        zz=.200+(y-.60)*.20; R.append((y,[(x,zz-.020-q+.55*x*x) for x in np.linspace(w,-w,5)][::-1]+[(x,zz+.012+q*.5+.55*x*x) for x in np.linspace(w,-w,5)]))
    loft3([[(x,y,z) for x,z in P] for y,P in R],WI,None,60)
def kapa(NX,b=0):   # kapa opada tylko po bokach, bez rogów do zaginania; b poszerza łóżko z każdej strony
    B=[(.480,.185),(.474,.300),(.468,.430),(.450,.470),(.415,.484)]; B=[(x+b,y) for x,y in B]; P=B+[(-x,y) for x,y in B[::-1]]; n=len(P)
    L=[0]; [L.append(L[-1]+np.hypot(P[k+1][0]-P[k][0],P[k+1][1]-P[k][1])) for k in range(n-1)]; ZZ=(-.978,.966)   # długość materiału w poprzek łóżka: wzór schodzi z góry na boki bez przerwy
    V=[(x,y,z) for z in ZZ for x,y in P]; F=[[k,n+k,n+k+1,k+1] for k in range(n-1)]+[[n-1,2*n-1,n,0],list(range(n)),list(range(n,2*n))[::-1]]
    uv=lambda i:(.5+(L[-1]/2-L[i%n])/(1.5+2*b),.35+ZZ[i//n]*1.5/(1.5+2*b)); W=np.array(V)
    f=F[1]; q=W[f]; 
    if np.cross(q[1]-q[0],q[2]-q[0])[0]<0: F=[g[::-1] for g in F]
    CZ.append((W,F,NX,[[uv(i) for i in g] for g in F],60,None))
def lozko(NX,zag='polka',m=MA):   # tapczan hotelowy: niska skrzynia na nóżkach, deska w nogach i zagłówek z półeczką; kapa opada tylko po bokach, więc nie ma rogów do zaginania (pomysł autora)
    pl(-.450,.450,.120,.290,-.980,.970,m,.004); [nozka(sx*.400,sz*.900-.01,.130,0,0,.022,.016,KL,0,CZa) for sx in (-1,1) for sz in (-1,1)]
    D=lambda h,z0,z1,c:przod([(-.490,.115),(.490,.115),(.490,h-c),(.490-c,h),(-.490+c,h),(-.490,h-c)],(z0+z1)/2,z1-z0,m,None,.005)   # deska ze ściętymi rogami
    if zag=='polka': pl(-.490,.490,.115,.880,.962,.988,m,.005); pl(-.480,.480,.700,.720,.845,.970,m,.003); pl(-.490,.490,.115,.525,-1.000,-.974,m,.005)
    if zag=='skos': D(.840,.962,.988,.070); D(.525,-1.000,-.974,.045)
    if zag=='niski': pl(-.490,.490,.115,.700,.962,.988,m,.005); pl(-.490,.490,.115,.525,-1.000,-.974,m,.005)
    if zag=='obity': pl(-.490,.490,.115,.850,.962,.988,m,.005); pl(-.490,.490,.115,.525,-1.000,-.974,m,.005); pod_(-.440,.440,.560,.810,.925,.968,ZI,.030,None,None,.008)
    kapa(NX)
    pod_(-.330,.330,.470,.575,.560,.830,KL,.060,PO,None,.020)
@mebel
def p_lozko1(): lozko(NA)
@mebel
def p_lozko1_k(): lozko('p-kapa','skos')
@mebel
def p_lozko1_r(): lozko('p-krata','obity')
@mebel
def p_lozko1_z(): lozko('p-zygzak','niski',JE)
@mebel
def p_nocna():   # skrzynka na szczupłych nogach: szuflada i otwarta wnęka
    hw,hd=.215,.175; m=MA
    for s in (-1,1): pl(s*hw-(.018 if s>0 else 0),s*hw+(0 if s>0 else .018),.215,.500,-hd,hd,m)
    pl(-hw+.004,hw-.004,.482,.4965,-hd+.003,hd-.003,m); pl(-hw+.004,hw-.004,.2185,.236,-hd+.003,hd-.003,m); pl(-hw+.010,hw-.010,.350,.364,-hd+.008,hd-.013,m); klocek(-hw+.006,hw-.006,.225,.49,hd-.018,hd-.008,m)
    drzwi(-hw+.017,hw-.017,.358,.483,-hd+.014,m,(0,.420),.016)
    for sx in (-1,1):
        for sz in (-1,1): nozka(sx*.165,sz*.130,.224,sx*.030,sz*.025,.017,.010)
@mebel
def p_lawa():   # długa ława: blat o ściętych rogach, prostokątne nogi zwężane do dołu, pod spodem płytka półka
    plan([(-.60,-.21),(-.53,-.27),(.53,-.27),(.60,-.21),(.60,.21),(.53,.27),(-.53,.27),(-.60,.21)],.487,.026,MA,None,.006)
    for sx in (-1,1):
        for sz in (-1,1): bokd([(sz*.205-.014,0),(sz*.205+.014,0),(sz*.195+.026,.476),(sz*.195-.026,.476)],sx*.470,.034,OR,None,.004)
        pl(sx*.470-.011,sx*.470+.011,.420,.474,-.190,.190,OR); pl(sx*.470-.009,sx*.470+.009,.165,.205,-.195,.195,OR)
    pl(-.472,.472,.194,.214,-.165,.165,MA)
@mebel
def p_stol():   # stolik pod oknem: kwadratowy blat, cztery rozchylone nogi
    plan(obrys(.40,.30,.035)[::-1] if 0 else obrys(.40,.30,.035),.734,.026,JE,None,.007)
    for sx in (-1,1):
        for sz in (-1,1): nozka(sx*.315,sz*.215,.724,sx*.050,sz*.050,.024,.013,JE)
    for s in (-1,1): pl(-.315,.315,.655,.720,s*.222-.009,s*.222+.009,JE); pl(s*.322-.009,s*.322+.009,.657,.718,-.222,.222,JE)
@mebel
def p_stol_c():   # stół do czytelni dla czterech osób: ta sama budowa co stolik, dłuższy blat i rozpórka na środku
    plan(obrys(.80,.42,.04),.732,.030,OR,None,.008)
    for sx in (-1,1):
        for sz in (-1,1): nozka(sx*.690,sz*.320,.720,sx*.055,sz*.050,.028,.015,OR)
    for s in (-1,1): pl(-.690,.690,.640,.718,s*.328-.010,s*.328+.010,OR); pl(s*.698-.010,s*.698+.010,.643,.716,-.328,.328,OR)
@mebel
def p_regal():   # regał biblioteczny: pusty, sześć równych półek, cienkie boki
    H,hw,hd,g=2.06,.50,.150,.022
    for s in (-1,1): pl(s*hw-(g if s>0 else 0),s*hw+(0 if s>0 else g),0,H,-hd,hd,OR)
    for i,y in enumerate((.090,.420,.750,1.080,1.390,1.700,H-.0145)): pl(-hw+.006,hw-.006,y-.011,y+.011,-hd+.006,hd-.012,OR)
    pl(-hw+.012,hw-.012,.003,.085,-hd+.022,-hd+.040,OR); klocek(-hw+.008,hw-.008,.05,H-.01,hd-.016,hd-.006,OR)
# ---------- SPRZĘTY ----------
def tv(m,nogi=True):   # drewniana skrzynka na cienkich, rozchylonych nogach: jasny front, wypukły kineskop w czarnej ramce, z prawej suwak i dwa klawisze
    y0,y1,hw,hd=.500,.925,.315,.190
    pl(-hw,hw,y0,y1,-hd,hd-.02,m,.006); pl(-hw+.012,hw-.012,y0+.012,y1-.012,-hd-.010,-hd+.02,KL,.004,KR); bryla(-.20,.20,y0+.05,y1-.06,hd-.03,hd+.075,KL,.05,.03,kolor=CZa)
    cx,cy=-.050,.735; O=lambda w,h:[(cx+a,cy+b) for a,b in ((w,-h*.55),(w*1.02,0),(w,h*.55),(w*.88,h*.94),(w*.5,h*1.02),(-w*.5,h*1.02),(-w*.88,h*.94),(-w,h*.55),(-w*1.02,0),(-w,-h*.55),(-w*.88,-h*.94),(-w*.5,-h*1.02),(w*.5,-h*1.02),(w*.88,-h*.94))]
    F=lambda p:(p[0],p[2],-p[1]); loft([(hd-.005,O(.232,.172)),(hd+.018,O(.228,.168)),(hd+.022,O(.212,.152)),(hd+.003,O(.204,.146))],KL,CZa,30,F); loft([(hd-.002,O(.206,.148)),(hd+.014,O(.200,.142)),(hd+.022,O(.12,.085))],'p-ekran',None,75,F)
    klocek(.232,.244,.640,.890,-hd-.0125,-hd,KL,CZa); klocek(.226,.250,.790,.806,-hd-.019,-hd,CR); [klocek(.228,.248,y,y+.016,-hd-.018,-hd,KL,k) for y,k in ((.586,Q['cegla']),(.560,PO))]
    klocek(-.26,.29,.527,.541,-hd-.013,-hd,KL,CZa)
    if not nogi: return
    for sx in (-1,1): 
        for sz in (-1,1): nozka(sx*.235,sz*.120-.01,.510,sx*.060,sz*.055,.012,.008,KL,0,CZa)
    for sz in (-1,1): pl(-.255,.255,.476,.4945,sz*.120-.030,sz*.120-.002,KL,.003,CZa)
@mebel
def p_tv(): tv(JE)
@mebel
def p_tv_m(): tv(MA)
@mebel
def p_tv_o(): tv(OR)
@mebel
def p_tv_s():   # ten sam odbiornik bez nóg, na blat; y=0 to spód skrzynki
    n=len(CZ); tv(MA,False); CZ[n:]=[(np.array(c[0],float)-[0,.488,0],*c[1:]) for c in CZ[n:]]; [pl(s*.24-.03,s*.24+.03,0,.014,-.13,.13,KL,.003,CZa) for s in (-1,1)]
p_tv_s.wisi=1
@mebel
def p_lampa():   # lampa stojąca na wysięgniku: ciężka stopa, cienka rurka, marszczony abażur z ciemną lamówką
    toczone([(.135,0),(.135,.014),(.120,.026),(.022,.034),(0,.034)],KL,CZa,8,.0,.0); rurka([(0,.02,0),(0,1.36,0),(-.03,1.43,0),(-.10,1.455,0),(-.300,1.455,0)],.0085,KL,Q['musztarda2'],6)
    abazur(-.300,0,1.205,1.415,.175,.120); rurka([(-.300,1.395,0),(-.300,1.460,0)],.012,KL,Q['musztarda2'],6); toczone([(.016,1.30),(.022,1.34),(0,1.40)],KL,CZa,6,-.300)
def abazur(cx,cz,y0,y1,r0,r1,n=16):   # fałdy: co drugi punkt cofnięty; dwie lamówki
    V=lambda r,y,k:(y,[(cx+cos(2*pi*i/n)*r*(1-.055*(i%2))*k,cz+sin(2*pi*i/n)*r*(1-.055*(i%2))*k) for i in range(n)]); loft([V(r0,y0+.012,.93),V(r0,y0,1),V(r1,y1,1),V(r1,y1-.010,.90)],SW,None,24)
    for r,y in ((r0,y0),(r1,y1)): rurka([(cx+cos(2*pi*i/n)*r*(1-.055*(i%2))*1.004,y,cz+sin(2*pi*i/n)*r*(1-.055*(i%2))*1.004) for i in range(n+2)],.0055,KL,Q['cegla'],4,False)
@wisi
@mebel
def p_zyrandol():   # cztery grube, kanciaste ramiona z orzecha i duże mleczne klosze; każdy klosz jest odrobinę inny i lekko przechylony, jak wszystko u postaci; y=0 to sufit
    toczone([(.085,-.060),(.070,-.004),(0,0)],OR,None,6); rurka([(0,-.05,0),(0,-.56,0)],.017,*MB,5); toczone([(0,-.745),(.045,-.715),(.080,-.640),(.050,-.555),(0,-.550)],OR,None,6,kat=50)
    for i,(k,p,q) in enumerate(((1.,.10,-.05),(.90,-.07,.09),(1.08,.05,.08),(.95,-.09,-.06))):
        a=pi/2*i+.32; c,s=cos(a),sin(a); R=.315+.012*(-1)**i; L=lambda r,y:(c*r,y,s*r)
        rurka([L(.03,-.660),L(.20,-.705),L(R,-.640),L(R,-.585)],[.027,.025,.022,.030],OR,None,4,True,40)
        def klosz(k=k): toczone([(.036,0),(.088,.040),(.106,.120),(.070,.185),(0,.192)],SW,None,6,kat=60)
        mocuj(klosz,lambda v,k=k,p=p,q=q:(c*R+k*(v[0]+p*v[1]),-.592+k*(v[1]-p*v[0]-q*v[2]),s*R+k*(v[2]+q*v[1])))
@wisi
@mebel
def p_lampka(): toczone([(.062,0),(.062,.010),(.050,.020),(.014,.030),(.012,.110),(.024,.130),(.012,.155),(.010,.200),(0,.200)],KL,Q['musztarda2'],8); abazur(0,0,.165,.300,.105,.062,14)
@mebel
def p_radio():   # skrzynka na połysk, jasny głośnik z tkaniny, długa skala i dwa pokrętła
    pl(-.270,.270,.012,.250,-.095,.095,MA,.012); pl(-.250,.250,.092,.236,-.101,-.08,'p-firanka',.003); pl(-.250,.250,.028,.084,-.103,-.08,KL,.003,CZa); klocek(-.165,.165,.046,.066,-.1055,-.10,KL,KR); klocek(.055,.059,.040,.072,-.1085,-.10,KL,Q['cegla'])
    for s in (-1,1): toczone([(.020,-.003),(.020,.012),(.015,.020),(0,.021)],KL,KR,8,mac=lambda p,s=s:(s*.208+p[0],.056+p[2],-.103-p[1]))
    for s in (-1,1): pl(-.23,.23,0,.016,s*.06-.012,s*.06+.012,KL,.003,CZa)
@mebel
def p_kaloryfer():   # żeliwny, żeberko przy żeberku, na dwóch stopkach, zawór i rura do podłogi
    n=7; w=.080
    for i in range(n):
        x=(i-(n-1)/2)*w; bryla(x-w*.42,x+w*.42,.075,.640,-.058,.058,KL,.018,.022,kolor=KR,n=1)
    for y in (.125,.585): rurka([(-n*w/2+.03,y,0),(n*w/2-.03,y,0)],.030,KL,KR,6)
    for s in (-1,1): pl(s*.186-.014,s*.186+.014,0,.10,-.040,.040,KL,.004,KR)
    x=n*w/2+.05; rurka([(n*w/2-.04,.125,0),(x,.125,0),(x,0,0)],.013,KL,KR,6); toczone([(.022,0),(.022,.03),(.014,.036),(0,.036)],KL,CZa,6,x,0,.122)
@wisi
@mebel
def p_okno_zaslony():   # karnisz z drewna, cienka firanka do parapetu i dwie zasłony do ziemi; początek układu na podłodze, tył przy ścianie
    pl(-1.10,1.10,2.985,3.055,-.115,-.004,MA,.006); H=2.990
    def fala(x0,x1,y0,z,a,n,mat,g=.010,roz=0):
        m=n*4; X=np.linspace(x0,x1,m+1); f=lambda i,k:z+a*np.sin(i/4*2*pi)*k; c=(x0+x1)/2
        R=[[(c+(x-c)*k,y,f(i,q)-g/2) for i,x in enumerate(X)]+[(c+(x-c)*k,y,f(i,q)+g/2) for i,x in list(enumerate(X))[::-1]] for y,k,q in ((y0,1+roz,1.15),(y0+.6*(H-y0),1+roz*.3,1),(H,1,.8))]; loft3(R,mat,None,70)
    fala(-.80,.80,1.04,-.052,.012,8,'p-firanka',.004)
    for s in (-1,1): a,b=sorted((s*.72,s*1.08)); fala(a,b,.030,-.085,.024,4,'p-zaslona',.012,.05)
# ---------- ŁAZIENKA ----------
@wisi
@mebel
def p_zaslonka():   # zasłonka nad wanną: ceratka na kółkach, stalowy drążek od ściany do ściany, dół wpuszczony do wanny; początek układu jak w p_wanna
    H,z,a,n=1.950,-.232,.020,6; X=np.linspace(-.600,-.010,n*4+1); f=lambda i,k:z+a*np.sin(i/4*2*pi)*k
    R=[[(x,y,f(i,k)-.002) for i,x in enumerate(X)]+[(x,y,f(i,k)+.002) for i,x in list(enumerate(X))[::-1]] for y,k in ((.420,1.),(1.900,.8))]; loft3(R,'p-ceratka',None,70)
    rurka([(-.812,H,z),(.812,H,z)],.0115,CR,None,6)
    for s in (-1,1): rurka([(s*.8145,H,z),(s*.800,H,z)],[.032,.026],CR,None,8)
    for i in range(n+1): x=float(X[min(i*4,len(X)-1)]); x+=.012 if i==0 else -.012 if i==n else 0; rurka([(x,H+.013,z-.014),(x,H-.014,z-.019),(x,H-.062,z),(x,H-.014,z+.019),(x,H+.013,z+.014),(x,H+.021,z)],.0045,CR,None,4)
@mebel
def p_wanna():   # wanna w obudowie z białych płytek, u dołu cofnięty czarny cokół; bateria i słuchawka na ścianie z tyłu
    W,D,h=.805,.36,.555; PLT='s-plytki-prl'; U=1.2
    def plk(x0,x1,z0,z1): # płytki liczone od rogu obudowy
        y0,y1=.075,h-.030; V=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; F=[[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[3,7,6,2],[0,1,5,4]]; uv=[]
        for f in F: p=np.array([V[i] for i in f]); k=int(np.argmax(np.abs(np.cross(p[1]-p[0],p[2]-p[0])))); uv.append([((q[0]+W if k!=0 else q[2]+D)/U,(q[1]-.075 if k!=1 else q[2]+D)/U) for q in p])
        dodaj(V,F,PLT,uv,30,None)
    plk(-W,W,-D,-D+.03); plk(-W+.03,W-.03,D-.03,D); plk(-W,-W+.03,-D+.03,D); plk(W-.03,W,-D+.03,D)
    pl(-W+.02,W-.02,0,.08,-D+.03,D-.004,'s-lastryko-prl',.003)
    ob=lambda w,d,r,cx=0:[(x+cx,z) for x,z in obrys(w,d,r)]
    loft([(h-.42,ob(W-.16,D-.12,.10)),(h-.20,ob(W-.08,D-.06,.10)),(h-.045,ob(W-.05,D-.035,.06)),(h-.040,ob(W+.012,D+.012,.03)),(h-.006,ob(W+.012,D+.012,.03)),(h,ob(W+.004,D+.004,.03)),(h+.001,ob(W-.075,D-.060,.10)),(h-.03,ob(W-.095,D-.078,.10)),(h-.26,ob(W-.135,D-.105,.11,-.012)),(h-.385,ob(W-.19,D-.145,.11,-.02))],KL,PO,50)
    toczone([(.028,0),(.028,.006),(0,.007)],CR,None,8,.50,0,h-.387)
    # na brzegu przy odpływie ten sam kran co na ścianie, na dwóch grubych słupkach
    X=W-.028; yk=h+.085; [rurka([(X,h-.004,s*.050),(X,yk,s*.050)],[.025,.020],CR,None,6) for s in (-1,1)]
    mocuj(lambda:kran([(0,.004,-.008),(0,.016,-.130),(0,-.028,-.172)]),lambda p:(X+p[2],yk+p[1],-p[0]))
def kran(wyl,sl=True,sk=0):   # jeden kran w całym hotelu: gruby korpus, dwa kanciaste kurki po bokach, wylewka; do wanny jeszcze słuchawka na grubym wężu. Korpus wzdłuż x, front w -z, środek w (0,0,0)
    rurka([(-.080,0,0),(.080,0,0)],.027,CR,None,6,True,60)
    for s in (-1,1):
        M=lambda p,s=s:(s*p[1],-s*p[0],p[2]); toczone([(.017,.078),(.035,.086),(.038,.112),(.024,.126),(0,.127)],CR,None,6,mac=M,kat=60); toczone([(.015,.124),(.013,.131),(0,.132)],KL,Q['bordo' if s<0 else 'granat'],6,mac=M)
    rurka(wyl,[.021]+[.018]*(len(wyl)-2)+[.020],CR,None,6,True,60)
    if not sl: return
    rurka([(0,.012,0),(0,.096,0)],[.015,.020],CR,None,6); rurka([(-.066,.106,0),(.074,.106,0)],[.019,.016],KL,CZa,6)
    rurka([(-.052,.107,0),(-.112,.108,-.006),(-.138,.076,-.012)],[.012,.027,.043],CR,None,6,True,60)
    rurka([(.066,.106,-.002),(.108,.088,-.036),(.112,-.020,-.060),(.062,-.060,-.052),(.026,-.012,-.012)],.0095,CR,None,5,True,70)
@wisi
@mebel
def p_bateria():   # bateria ścienna: dwa grube przyłącza ze ściany, dalej wspólny kran
    [rurka([(s*.055,0,0),(s*.055,0,-.060)],[.034,.022],CR,None,6) for s in (-1,1)]
    mocuj(lambda:kran([(0,-.004,-.010),(0,-.014,-.110),(0,-.050,-.140)]),przes(0,0,-.062))
@wisi
@mebel
def p_umywalka():   # umywalka na ścianie, pod nią widoczny chromowany syfon; y=0 to podłoga
    y=.84; O=lambda w,a,b,r:[(w-r,a),(w,a+r),(w*1.0,b),(-w,b),(-w,a+r),(-w+r,a)]
    loft([(y-.175,O(.17,-.21,-.004,.05)),(y-.115,O(.245,-.300,-.004,.08)),(y-.060,O(.285,-.360,-.004,.09)),(y-.008,O(.290,-.365,-.004,.09)),(y,O(.280,-.355,-.004,.088)),(y+.0005,O(.235,-.312,-.105,.075)),(y-.020,O(.222,-.298,-.115,.075)),(y-.105,O(.15,-.250,-.140,.05))],KL,PO,50)
    pl(-.288,.288,y-.012,y+.075,-.040,-.008,KL,.010,PO); toczone([(.020,0),(.020,.004),(0,.005)],CR,None,8,0,-.195,y-.106)
    rurka([(0,y-.17,-.170),(0,y-.30,-.170)],.016,CR,None,8); toczone([(.032,0),(.036,.02),(.036,.075),(.026,.09),(0,.09)],CR,None,8,0,-.170,y-.385); rurka([(0,y-.335,-.16),(0,y-.335,-.003)],.014,CR,None,8); toczone([(.036,-.002),(.036,.008),(0,.010)],CR,None,8,mac=lambda p:(p[0],y-.335+p[2],-p[1]))
    # ten sam kran na ścianie nad misą, bez słuchawki
    rurka([(0,y+.17,-.002),(0,y+.17,-.058)],[.036,.024],CR,None,6); mocuj(lambda:kran([(0,.006,-.008),(0,.028,-.100),(0,-.012,-.146)],False),przes(0,y+.17,-.060))
@wisi
@mebel
def p_lustro():   # trapezowe lustro w cienkiej chromowanej ramce i szklana półeczka na dwóch wspornikach; y=0 to półka
    P=[(-.235,.090),(.235,.090),(.300,.620),(-.300,.620)]; przod(P[::1],-.010,.018,CR,None,.004); G=[(-.221,.103),(.221,.103),(.284,.607),(-.284,.607)]; V=[(x,y,-.0225) for x,y in G]+[(x,y,-.010) for x,y in G]
    dodaj(V,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'p-lustro',None,30,None)
    plan([(-.27,-.125),(.27,-.125),(.27,-.003),(-.27,-.003)],.004,.008,SY,None,.002); rurka([(-.27,.026,-.120),(.27,.026,-.120)],.004,CR,None,6)
    for s in (-1,1): pl(s*.23-.008,s*.23+.008,-.022,.001,-.09,-.001,CR); rurka([(s*.262,.004,-.120),(s*.262,.030,-.120)],.005,CR,None,6)
@mebel
def p_wc():   # kompakt: niska spłuczka, okrągła miska i czarna deska
    O=lambda w,a,b:[(w*cos(t),(a+b)/2+(b-a)/2*sin(t)*(1 if sin(t)<0 else .92)) for t in np.arange(12)*2*pi/12]
    loft([(0,O(.115,-.13,.20)),(.03,O(.105,-.12,.19)),(.16,O(.085,-.10,.17)),(.29,O(.135,-.27,.17)),(.385,O(.178,-.345,.165)),(.400,O(.172,-.335,.160))],KL,PO,60); loft([(.398,O(.185,-.352,.115)),(.424,O(.188,-.356,.115)),(.440,O(.172,-.335,.105))],KL,CZa,50)
    bryla(-.185,.185,.395,.755,.130,.325,KL,.03,.018,.03,kolor=PO,n=1); bryla(-.195,.195,.752,.785,.120,.330,KL,.03,.010,kolor=PO,n=1); pl(-.11,.11,.36,.42,.10,.30,KL,.01,PO); toczone([(.022,0),(.022,.010),(.016,.018),(0,.019)],CR,None,8,0,.225,.783)
@wisi
@mebel
def p_plafonik(): bryla(-.09,.09,-.15,.15,-.095,-.012,SW,.032,.032,n=1); pl(-.10,.10,-.16,.16,-.020,0,KL,.012,PO)
@wisi
@mebel
def p_recznik():   # drążek i przewieszony ręcznik w szerokie pasy
    for s in (-1,1): rurka([(s*.26,0,-.002),(s*.26,0,-.070)],.008,CR,None,6); toczone([(.022,-.002),(.022,.006),(0,.008)],CR,None,8,mac=lambda p,s=s:(s*.26+p[0],p[2],-p[1]))
    rurka([(-.28,0,-.068),(.28,0,-.068)],.009,CR,None,6)
    for a,b,k in ((-.19,-.10,'niebieski'),(-.10,-.04,'krem'),(-.04,.08,'blekit'),(.08,.13,'krem'),(.13,.19,'niebieski')): bokd([(-.082,-.50),(-.094,-.50),(-.092,-.02),(-.080,.016),(-.056,.016),(-.044,-.02),(-.040,-.36),(-.052,-.36),(-.056,-.02),(-.0615,.0045),(-.0745,.0045),(-.080,-.02)],(a+b)/2,b-a+.0005,KL,Q[k],0)
# ---------- DROBIAZGI (osobne, układane w pokojach) ----------
def ks(w,h,g,k):   # książka stojąca grzbietem do przodu: okładka z grzbietem to jedna bryła w kształcie U, w środku blok kartek
    G,Z,c=g/2,w/2,.0052; plan([(-G,-Z),(G,-Z),(G,Z),(G-c,Z),(G-c,-Z+.010),(-G+c,-Z+.010),(-G+c,Z),(-G,Z)],h/2,h,KL,Q[k],0); klocek(-G+.0030,G-.0030,.005,h-.006,-Z+.006,Z-.006,KL,Q['papier'])
for i,(w,h,g,k) in enumerate(((.150,.215,.030,'bordo'),(.140,.200,.022,'krem'),(.165,.240,.038,'granat'),(.135,.195,.018,'musztarda2'),(.155,.225,.045,'cegla2'),(.140,.205,.026,'butelka'),(.160,.230,.020,'piasek2'))):
    def f(w=w,h=h,g=g,k=k): ks(w,h,g,k)
    f.__name__=f'p_ks{i+1}'; f.wisi=1; mebel(f)
@wisi
@mebel
def p_dzbanek(): toczone([(.042,0),(.046,.010),(.062,.055),(.050,.125),(.036,.160),(.040,.172),(0,.180)],KL,Q['musztarda'],8); toczone([(.010,.176),(.014,.188),(0,.198)],KL,Q['czern'],6); rurka([(.055,.060,0),(.095,.105,0),(.105,.150,0)],[.013,.009,.007],KL,Q['musztarda'],6); rurka([(-.042,.140,0),(-.088,.130,0),(-.090,.080,0),(-.058,.055,0)],.007,KL,Q['musztarda'],6)
@wisi
@mebel
def p_filizanka(): toczone([(.030,0),(.058,.007),(.064,.013),(.060,.015),(.026,.008),(0,.008)],KL,PO,8); toczone([(.018,.006),(.034,.030),(.038,.055),(.033,.055),(.028,.022),(0,.020)],KL,Q['musztarda'],8); rurka([(.034,.045,0),(.056,.042,0),(.050,.022,0),(.030,.026,0)],.004,KL,Q['musztarda'],5)
@wisi
@mebel
def p_wazon(): toczone([(.034,0),(.038,.008),(.058,.060),(.050,.120),(.022,.170),(.030,.215),(.024,.215),(.016,.170),(0,.165)],KL,Q['cegla'],8)
@wisi
@mebel
def p_patera(): toczone([(.050,0),(.050,.006),(.014,.018),(.012,.060),(.050,.075),(.120,.110),(.115,.114),(.045,.084),(0,.080)],SY,None,8)
@wisi
@mebel
def p_zegar():   # zegar na półkę: romb z forniru
    przod([(-.170,.085),(-.02,.004),(.02,.004),(.170,.085),(.02,.166),(-.02,.166)],0,.040,JE,None,.006); toczone([(.058,-.004),(.058,.004),(0,.0045)],'zegar',None,12,mac=lambda p:(p[0],.085+p[2],-.020-p[1])) if 0 else None
    toczone([(.056,-.004),(.056,.004),(0,.0045)],KL,KR,12,mac=lambda p:(p[0],.085+p[2],-.020-p[1])); klocek(-.002,.002,.085,.125,-.0275,-.023,KL,CZa); klocek(-.001,.030,.083,.0865,-.0270,-.0232,KL,CZa); pl(-.05,.05,0,.012,-.022,.022,JE)
@wisi
@mebel
def p_obraz():   # pejzaż w cienkiej ramie; y=0 to dół ramy, tył przy ścianie
    for a,b,c,d in ((-.36,.36,0,.030),(-.36,.36,.470,.500)): pl(a,b,c,d,-.030,-.002,OR,.005)
    for s in (-1,1): pl(s*.345-.0145,s*.345+.0145,.026,.474,-.0275,-.004,OR,.005)
    V=[(-.335,.025,-.018),(.335,.025,-.018),(.335,.475,-.018),(-.335,.475,-.018),(-.335,.025,-.006),(.335,.025,-.006),(.335,.475,-.006),(-.335,.475,-.006)]; dodaj(V,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'p-obraz',[[(1.0-(V[i][0]+.335)/.67*1.0,(V[i][1]-.025)/.45) for i in f] for f in ([0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7])],30,None)
@wisi
@mebel
def p_serweta(): n=16; loft([(0,[(cos(2*pi*i/n)*.15*(1-.10*(i%2)),sin(2*pi*i/n)*.15*(1-.10*(i%2))) for i in range(n)]),(.0025,[(cos(2*pi*i/n)*.147*(1-.10*(i%2)),sin(2*pi*i/n)*.147*(1-.10*(i%2))) for i in range(n)])],KL,Q['papier'],30)
# ---------- MEBLE ZE ZDJĘĆ (druga runda) ----------
def nogat(x,z,h,mat=MA,r=.024):   # toczona noga: pierścień u góry, zwężany trzon, mosiężna stopka
    toczone([(r*.55,.036),(r*.95,h-.085),(r*1.35,h-.050),(r*1.0,h-.018),(r*1.0,h+.004)],mat,None,8,x,z); toczone([(r*.48,0),(r*.58,.006),(r*.62,.040)],*MB,8,x,z)
def ramka(x0,x1,y0,y1,z,n=.030,w=.016):   # mosiężna listewka na froncie, szeroka na 1,6 cm i ze ściętymi rogami: jedna wyraźna kreska zamiast cienkiej żyłki
    P=lambda o,k:(lambda a,b,c,d:[(a+k,c),(b-k,c),(b,c+k),(b,d-k),(b-k,d),(a+k,d),(a,d-k),(a,c+k)])(x0+o,x1-o,y0+o,y1-o)
    A,B=P(0,n),P(w,n*.75); m=8; V=[(x,y,z-.006) for x,y in A+B]+[(x,y,z+.003) for x,y in A+B]; F=[]
    for i in range(m): j=(i+1)%m; F+=[[i,m+i,m+j,j],[2*m+j,3*m+j,3*m+i,2*m+i],[i,j,2*m+j,2*m+i],[m+j,m+i,3*m+i,3*m+j]]
    dodaj(V,F,*MB[:1],None,20,MB[1])
def bok(x,y0,y1,z0,z1,mat,g=.020): pl(x-g/2,x+g/2,y0,y1,z0,z1,mat)
@mebel
def p_kredens_m():   # mahoniowy kredens z mosiężną żyłką: dół z drzwiami i szufladami, góra z klapą, przeszkloną witryną i szafką, toczone nogi
    W=.95; z0,z1=-.22,.22; zg=-.12; m=MA; xa,xb=-.33,.31
    for sx in (-1,1): [nogat(sx*(W-.12),z,.205) for z in (-.15,.15)]
    pl(-W+.004,W-.004,.200,.222,z0+.003,z1-.004,m); [bok(s*(W-.010),.196,.664,z0,z1-.002,m) for s in (-1,1)]; bok(xb,.205,.660,z0+.006,z1-.0145,m); pl(-W-.006,W+.006,.660,.684,z0-.010,z1-.001,m)
    klocek(-W+.006,W-.006,.210,1.300,z1-.018,z1-.008,m)
    c=(-W+.020+xb-.010)/2
    for a,b,k in ((-W+.012,c,c-.045),(c,xb-.002,c+.045)): drzwi(a,b,.216,.666,z0+.006,m,(k,.600)); ramka(a+.072,b-.072,.266,.616,z0-.014)
    for i in range(3): y=.224+i*.1446; drzwi(xb+.002,W-.012,y,y+.1446,z0+.006,m,((xb+W)/2,y+.072))
    # góra
    [bok(s*(W-.010),.682,1.312,zg,z1-.002,m) for s in (-1,1)]; [bok(x,.680,1.300,zg+.006,z1-.0145,m) for x in (xa,xb)]; pl(-W+.004,W-.004,1.296,1.318,zg+.003,z1-.004,m)
    pl(-W+.012,xa+.004,1.070,1.090,zg+.004,z1-.012,m); drzwi(-W+.012,xa-.002,.678,1.078,zg+.006,m,((xa-W)/2,1.035)); ramka(-W+.058,xa-.048,.724,1.010,zg-.014)
    drzwi(xb+.002,W-.012,.678,1.302,zg+.006,m,(xb+.045,.990)); ramka(xb+.080,W-.050,.728,1.252,zg-.014)
    pl(xa+.004,xb-.004,.840,.862,zg+.004,z1-.012,m); pl(xa+.006,xb-.006,1.080,1.086,zg+.050,z1-.014,SY)
    for y in (.858,1.284): pl(xa+.006,xb-.006,y,y+.016,zg+.010,zg+.036,m,.002)
    q=(xa+xb)/2; klocek(xa+.008,q+.03,.866,1.290,zg+.025,zg+.029,SY); klocek(q-.03,xb-.008,.866,1.290,zg+.014,zg+.018,SY)
@mebel
def p_vip_sciana():   # meblościanka do apartamentu, z tej samej rodziny co kredens: po bokach szafy, pośrodku szuflady, barek i witryna; mosiężna listewka tylko na frontach
    W=1.24; z0,z1=-.22,.22; m=MA; xa=.42; H=2.12
    [nogat(x,z,.205,m,.030) for x in (-W+.12,W-.12) for z in (-.14,.14)]; [nogat(x,-.14,.205,m,.030) for x in (-xa,xa)]
    pl(-W+.004,W-.004,.200,.222,z0+.003,z1-.004,m); [bok(s*(W-.010),.196,H,z0,z1-.002,m) for s in (-1,1)]; [bok(s*xa,.205,H-.004,z0+.006,z1-.0145,m) for s in (-1,1)]
    pl(-W-.014,W+.014,H-.006,H+.040,z0-.016,z1-.001,m,.010); klocek(-W+.006,W-.006,.210,H-.002,z1-.018,z1-.008,m)
    for a,b in ((-W+.012,-xa-.002),(xa+.002,W-.012)):
        c=(a+b)/2
        for u,v,k in ((a,c,c-.040),(c,b,c+.040)): drzwi(u,v,.216,H-.002,z0+.006,m,(k,1.050)); ramka(u+.068,v-.068,.300,H-.090,z0-.014)
    for i in range(2): y=.216+i*.224; drzwi(-xa+.002,xa-.002,y,y+.224,z0+.006,m); [mosiadz(x,y+.112,z0-.014) for x in (-.22,.22)]
    pl(-xa+.004,xa-.004,.660,.684,z0-.010,z1-.012,m); drzwi(-xa+.002,xa-.002,.682,1.090,z0+.006,m,(0,1.050)); ramka(-xa+.060,xa-.060,.728,1.012,z0-.014)
    pl(-xa+.004,xa-.004,1.086,1.110,z0+.004,z1-.012,m); pl(-xa+.006,xa-.006,1.585,1.592,z0+.060,z1-.014,SY)
    for y in (1.106,H-.024): pl(-xa+.006,xa-.006,y,y+.016,z0+.010,z0+.036,m)
    klocek(-xa+.008,.03,1.114,H-.018,z0+.025,z0+.029,SY); klocek(-.03,xa-.008,1.114,H-.018,z0+.014,z0+.018,SY)
@mebel
def p_vip_lozko():   # podwójne łóżko z kompletu: skrzynia na toczonych nogach, dwie listewki na zagłówku i dwie na desce w nogach
    m=MA; pl(-.900,.900,.150,.300,-.985,.970,m); [nogat(sx*.80,sz*.86,.155,m,.030) for sx in (-1,1) for sz in (-1,1)]
    D=lambda h,z0,z1,c:przod([(-.980,.140),(.980,.140),(.980,h-c),(.980-c,h),(-.980+c,h),(-.980,h-c)],(z0+z1)/2,z1-z0,m,None,.008)
    D(1.060,.962,.996,.080); D(.560,-1.010,-.976,.050)
    for a,b in ((-.900,-.030),(.030,.900)): ramka(a,b,.650,.985,.9605); ramka(a,b,.215,.500,-1.0115)
    kapa('p-kapa-j',.445); [pod_(x-.360,x+.360,.470,.580,.540,.840,KL,.060,PO,None,.020) for x in (-.42,.42)]
@mebel
def p_vip_nocna():   # szafka nocna z kompletu: szuflada z listewką, pod nią otwarta wnęka
    W=.250; z0,z1=-.190,.190; m=MA; [nogat(sx*(W-.045),z,.185,m,.022) for sx in (-1,1) for z in (-.145,.145)]
    [bok(s*(W-.010),.174,.530,z0,z1-.002,m) for s in (-1,1)]; pl(-W+.004,W-.004,.180,.202,z0+.003,z1-.004,m); pl(-W-.008,W+.008,.526,.552,z0-.012,z1-.001,m,.006); klocek(-W+.006,W-.006,.19,.530,z1-.018,z1-.008,m)
    pl(-W+.012,W-.012,.330,.350,z0+.008,z1-.012,m); drzwi(-W+.012,W-.012,.338,.532,z0+.006,m,(0,.435)); ramka(-W+.050,W-.050,.366,.504,z0-.014,.024,.014)
@mebel
def p_vip_rtv():   # niski mebel pod telewizor: dwie szafki z listewką, pośrodku dwie szuflady
    W=.780; z0,z1=-.22,.22; xa=.26; m=MA; [nogat(sx*(W-.10),z,.205) for sx in (-1,1) for z in (-.15,.15)]
    pl(-W+.004,W-.004,.200,.222,z0+.003,z1-.004,m); [bok(s*(W-.010),.196,.604,z0,z1-.002,m) for s in (-1,1)]; [bok(s*xa,.205,.600,z0+.006,z1-.0145,m) for s in (-1,1)]; pl(-W-.010,W+.010,.600,.628,z0-.012,z1-.001,m,.006); klocek(-W+.006,W-.006,.210,.602,z1-.018,z1-.008,m)
    for s in (-1,1): a,b=sorted((s*(xa+.002),s*(W-.012))); drzwi(a,b,.216,.606,z0+.006,m,(s*(xa+.045),.411)); ramka(*((a+.080,b-.055) if s>0 else (a+.055,b-.080)),.262,.560,z0-.014)
    for i in range(2): y=.216+i*.195; drzwi(-xa+.002,xa-.002,y,y+.195,z0+.006,m,(0,y+.0975))
@mebel
def p_vip_lawa():   # ława z kompletu: gruby blat o ściętych rogach na toczonych nogach
    plan([(-.62,-.24),(-.55,-.31),(.55,-.31),(.62,-.24),(.62,.24),(.55,.31),(-.55,.31),(-.62,.24)],.500,.036,MA,None,.010)
    for s in (-1,1): pl(-.480,.480,.415,.486,s*.225-.012,s*.225+.012,MA); pl(s*.480-.012,s*.480+.012,.4155,.4855,-.225,.225,MA); [nogat(s*.480,z*.225,.445,MA,.032) for z in (-1,1)]
@mebel
def p_stol_m():   # rozkładany stół na wysoki połysk, toczone nogi z mosiężnymi stopkami
    pl(-.65,-.001,.722,.746,-.400,.400,MA,.006); pl(.001,.65,.722,.746,-.400,.400,MA,.006); pl(-.630,.630,.700,.724,-.380,.380,MA,.004)
    for s in (-1,1): pl(-.560,.560,.625,.704,s*.325-.011,s*.325+.011,MA); pl(s*.560-.011,s*.560+.011,.6255,.7035,-.320,.320,MA); [nogat(s*.560,z*.325,.660,MA,.032) for z in (-1,1)]
@tkane
@mebel
def p_krzeslo_m():   # krzesło do kompletu: gobelinowe siedzisko, w wygiętej ramie oparcia taki sam wkład
    for s in (-1,1):
        nogat(s*.190,-.185,.430,MA,.021); bokd([(.165,0),(.192,0),(.222,.440),(.290,.900),(.262,.900),(.188,.440)],s*.205,.030,MA,None,.005); pl(s*.196-.011,s*.196+.011,.385,.432,-.190,.200,MA)
    for z in (-.200,.196): pl(-.200,.200,.384,.431,z-.011,z+.011,MA)
    pod_(-.222,.222,.426,.488,-.225,.190,AD,.050,None,None,.012)
    t=lambda p:(p[0],p[1],p[2]+.205+(p[1]-.440)*.150)
    bryla(-.200,.200,.846,.898,-.002,.022,MA,.005,.005,mac=t,kat=30,n=1); bryla(-.195,.195,.545,.580,0,.020,MA,.004,.004,mac=t,kat=30,n=1); pod_(-.186,.186,.574,.852,-.020,.024,AD,.026,None,t,.008)
@mebel
def p_meblosc_b():   # jasna meblościanka: fornir falisty na połysk, przesuwane drzwi i wąskie pole z ciemnego orzecha
    W=.90; z0,z1=-.21,.21; m=CY; xa=.26; H=1.56
    pl(-W+.03,W-.03,0,.082,z0+.045,z1-.02,KL,.003,CZa)
    [deska([(s*(W-.020),.075),(s*W,.075),(s*(W+.012),H+.030),(s*(W-.010),H+.030)][::s],z1-z0,m,None,.004) for s in (-1,1)]; bok(xa,.085,H-.004,z0+.006,z1-.0145,m)
    pl(-W-.002,W+.002,.078,.100,z0+.004,z1-.004,m); pl(-W-.006,W+.006,H-.012,H+.010,z0+.004,z1-.004,m); klocek(-W-.002,W+.002,.090,H,z1-.018,z1-.008,m)
    for y in (.690,1.060): pl(-W-.002,xa-.004,y,y+.022,z0+.005,z1-.012,m)
    q=(-W+xa)/2; klocek(-W+.014,q+.02,.096,.693,z0+.030,z0+.042,OC); klocek(q-.02,xa-.006,.096,.693,z0+.012,z0+.024,OC); pl(-W+.13,xa-.13,.694,.708,z0-.010,z0+.012,OC,.004)
    drzwi(-W+.004,-.10,1.078,H-.008,z0+.006,m,(-.145,1.17)); drzwi(-.10,xa-.002,1.078,H-.008,z0+.006,m,(-.055,1.17))
    klocek(-W+.012,q+.02,.708,1.064,z0+.028,z0+.032,SY); klocek(q-.02,xa-.012,.708,1.064,z0+.016,z0+.020,SY)
    klocek(xa+.006,xa+.302,.096,H-.010,z0+.014,z0+.026,OC); drzwi(xa+.300,W-.004,.094,H-.014,z0+.006,m,(xa+.340,.84))
def uchwyt(x,y,z,l=.09,pion=False,mat=CR,kol=None):   # gruby, pękaty pałąk
    P=[(-l/2,.004),(-l*.36,-.026),(l*.36,-.026),(l/2,.004)]; rurka([(x+(0 if pion else a),y+(a if pion else 0),z+c) for a,c in P],[.009,.0115,.0115,.009],mat,kol,5)
@mebel
def p_kredens_t():   # tekowy kredens z nadstawką: szuflady i przesuwane drzwi na dole, u góry skrytka, szyba i klapa barku
    W=.95; z0,z1=-.21,.21; zg=-.09; m=TE; a,b=-.40,.27
    for sx in (-1,1): [nozka(sx*(W-.16),z,.250,sx*.015,z*.10,.026,.017,m) for z in (-.15,.15)]
    pl(-W+.10,W-.10,.215,.250,z0+.050,z0+.072,m); pl(-W+.004,W-.004,.245,.267,z0+.003,z1-.004,m); [bok(s*(W-.010),.240,.744,z0,z1-.002,m) for s in (-1,1)]; bok(-.46,.250,.740,z0+.006,z1-.0145,m); pl(-W-.004,W+.004,.740,.764,z0-.008,z1-.001,m); klocek(-W+.006,W-.006,.255,1.540,z1-.018,z1-.008,m)
    for i in range(3): y=.269+i*.1565; drzwi(-W+.012,-.462,y,y+.1565,z0+.006,m); uchwyt((-W-.45)/2,y+.082,z0-.014)
    q=(-.452+W)/2; pl(-.452,q+.02,.270,.738,z0+.032,z0+.048,m,.003); pl(q-.02,W-.018,.270,.738,z0+.008,z0+.024,m,.003); uchwyt(-.405,.500,z0+.032,.11,True); uchwyt(W-.065,.500,z0+.008,.11,True)
    [bok(s*(W-.012),.762,1.560,zg,z1-.002,m) for s in (-1,1)]; bok(b,.762,1.540,zg+.006,z1-.0145,m); pl(-W+.006,W-.006,1.534,1.556,zg+.003,z1-.004,m)
    pl(-W+.020,a+.02,.780,1.528,zg+.012,zg+.028,m,.003); uchwyt(-W+.065,1.13,zg+.012,.11,True)
    for y in (1.02,1.28): pl(-W+.014,b-.004,y,y+.016,zg+.046,z1-.012,m)
    for y in (.762,1.520): pl(-W+.014,b-.006,y,y+.016,zg+.006,zg+.044,m,.002)
    klocek(a-.02,b-.008,.780,1.518,zg+.034,zg+.038,SY)
    pl(b+.004,W-.016,.980,1.000,zg+.004,z1-.012,m); pl(b+.004,W-.016,1.330,1.350,zg+.004,z1-.012,m); drzwi(b+.003,W-.015,.995,1.335,zg+.006,m,((b+W)/2,1.295))
def _dywan(W,D,t):   # cały dywan to jeden obraz, bez powtarzania
    h=.011; V=[(-W,0,-D),(W,0,-D),(W,0,D),(-W,0,D),(-W+.004,h,-D+.004),(W-.004,h,-D+.004),(W-.004,h,D-.004),(-W+.004,h,D-.004)]; F=[[4,7,6,5],[0,1,2,3],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]
    uv=[[((V[i][0]+W)/(2*W)*.996+.002,(V[i][2]+D)/(2*D)*.996+.002) for i in f] for f in F]; uv=[q if i<2 else [(a*.999,b*.999+.0009*k) for k,(a,b) in enumerate(q)] for i,q in enumerate(uv)]; dodaj(V,F,t,uv,30,None)
@mebel
def p_dywan_krem(): _dywan(1.20,.80,'p-dywan-krem')
@mebel
def p_dywan_braz(): _dywan(1.20,.80,'p-dywan-braz')
@mebel
def p_dywan_bordo(): _dywan(1.20,.80,'p-dywan-bordo')
@mebel
def p_dywan_wino(): _dywan(1.20,.80,'p-dywan-wino')
@mebel
def p_dywan_schodki(): _dywan(1.20,.80,'p-dywan-schodki')
@mebel
def p_dywan_kilim(): _dywan(1.20,.80,'p-dywan-kilim')
@mebel
def p_dywan_kola(): _dywan(1.20,.80,'p-dywan-kola')
@mebel
def p_dywan_ramka(): _dywan(1.20,.80,'p-dywan-ramka')
@mebel
def p_dywan_braz_m(): _dywan(.85,.565,'p-dywan-braz')
@mebel
def p_chodnik(): _dywan(1.45,.453,'p-chodnik')
# ---------- KLUB: bilard, bar, fotele ----------
SU='a2-sukno'
def pikowane(x0,x1,y0,y1,z,nx,ny,mat,h=.030,plecy=.012):   # pikowana płyta: skrzyżowania wciśnięte, środki rombów wypchnięte ku -z; zamknięta bryła
    V=[]; F=[]; X=np.linspace(x0,x1,nx+1); Y=np.linspace(y0,y1,ny+1); n=nx+1
    for j in range(ny+1):
        for i in range(nx+1): V.append((X[i],Y[j],z-(h if (i+j)%2 and 0<i<nx and 0<j<ny else 0)))
    m=len(V); V+=[(X[i],Y[j],z+plecy) for j in range(ny+1) for i in range(nx+1)]; I=lambda i,j,k=0:k*m+j*n+i
    for j in range(ny):
        for i in range(nx):
            a,b,c,d=I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1); F+=[[a,c,b],[a,d,c]] if (i+j)%2==0 else [[a,d,b],[b,d,c]]; F.append([I(i,j,1),I(i+1,j,1),I(i+1,j+1,1),I(i,j+1,1)])
    for i in range(nx): F+=[[I(i,0),I(i+1,0),I(i+1,0,1),I(i,0,1)],[I(i+1,ny),I(i,ny),I(i,ny,1),I(i+1,ny,1)]]
    for j in range(ny): F+=[[I(0,j+1),I(0,j),I(0,j,1),I(0,j+1,1)],[I(nx,j),I(nx,j+1),I(nx,j+1,1),I(nx,j,1)]]
    u=lambda i_:((V[i_][0]-x0)/(x1-x0)*nx/4,(V[i_][1]-y0)/(y1-y0)*ny/8); dodaj(V,F,'d-skaj',[[u(i_) for i_ in f] if min(V[i_][2] for i_ in f)<=z+1e-6 and max(V[i_][2] for i_ in f)<=z+1e-6 else [(.12+V[i_][0]*.3,.06+V[i_][1]*.1+V[i_][2]) for i_ in f] for f in F],35,None)   # szwy i guziki z malowanego skaju, ta sama siatka
    for j in range(1,ny):
        for i in range(1,nx):
            if (i+j)%2==0: toczone([(.011,-.006),(.011,.003),(.006,.006),(0,.006)],mat,None,6,mac=lambda p,x=X[i],y=Y[j]:(x+p[0],y+p[2],z-p[1]))
def troj_plan(N):   # trójkąty obrysu z wycięciami (x,z), zwrócone w dół
    import manifold3d as m3; T=[]
    for t in m3.triangulate([np.array(N,float)]):
        a,b,c=(N[i] for i in t); s=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); t=[int(q) for q in t]; T.append(t if s>0 else t[::-1])
    return T
@mebel
def p_bilard():   # pełna skrzynia z jasnego drewna na sześciu ciężkich, zwężanych nogach z czarnymi stopkami. Stół pusty, bile osobno
    W,L=.76,1.40
    for sx in (-1,1):
        for z in (-1.10,0,1.10):
            c=lambda y,a:[(sx*.56+u*a,y,z+v*a) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([c(.055,.048),c(.60,.078)],JE,None,30); toczone([(0,0),(.050,0),(.050,.030),(.030,.060),(0,.060)],KL,CZa,6,sx*.56,z)
    # łoże z suknem: jedna płyta z wycięciami na łuzy, więc bila naprawdę ma gdzie wpaść
    X,Z,cx,cz,q=W-.075,L-.075,.614,1.254,.051; N=[]; luk=lambda x,z,a,b,n=6:[(x+q*cos(t),z+q*sin(t)) for t in np.linspace(a,b,n)]
    cwi=lambda sx,sz:[(sx*X,sz*(cz-q))]+[(sx*x,sz*z) for x,z in luk(cx,cz,-pi/2,-pi,5)]+[(sx*(cx-q),sz*Z)]
    N=cwi(1,1)+cwi(-1,1)[::-1]+[(-X,q)]+[(-x,z) for x,z in luk(cx,0,pi/2,3*pi/2,7)]+[(-X,-q)]+cwi(-1,-1)+cwi(1,-1)[::-1]+[(X,-q)]+[(x,z) for x,z in luk(cx,0,3*pi/2,pi/2,7)]+[(X,q)]
    n=len(N); V=[(x,.700,z) for x,z in N]+[(x,.745,z) for x,z in N]; tr=troj_plan(N); F=[[a,b,c] for a,b,c in tr]+[[c+n,b+n,a+n] for a,b,c in tr]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]
    dodaj(V,F,SU,None,30,None); pl(-W+.050,W-.050,.445,.465,-L+.050,L-.050,JE)
    for s in (-1,1):   # skrzynia i banda: jedna deska na bok, narożniki na styk
        pl(s*(W-.030)-.030,s*(W-.030)+.030,.43,.742,-L,L,JE,.006); pl(-W+.0605,W-.0605,.43,.741,s*(L-.030)-.030,s*(L-.030)+.030,JE,.006)
        pl(s*(W-.035)-.055,s*(W-.035)+.055,.735,.800,-L-.02,L+.02,OR,.010); pl(-W+.0905,W-.0905,.735,.800,s*(L-.035)-.055,s*(L-.035)+.055,OR,.010)
        # gumowe bandy obite suknem, przerwane przy łuzach
        for z in (-1,1): bryla(*sorted((s*(W-.125),s*(W-.088))),.742,.786,*sorted((z*.075,z*(L-.205))),SU,.010,.010,n=1)
        bryla(-W+.205,W-.205,.742,.786,*sorted((s*(L-.125),s*(L-.088))),SU,.010,.010,n=1)
        for z in (-1,0,1): toczone([(0,.660),(.057,.660),(.057,.806),(.045,.806),(.043,.674),(0,.674)],KL,CZa,8,s*.614,z*1.254)
@mebel
def p_trojkat():   # drewniany trójkąt do ustawiania bil
    V=[]; F=[]
    for k,y in ((1,0),(1,.036),(.84,.036),(.84,0)): V+=[(k*.225*sin(a),y,k*.225*cos(a)) for a in (0,2*pi/3,4*pi/3)]
    for i in range(3):
        for q in range(4): F.append([q*3+i,((q+1)%4)*3+i,((q+1)%4)*3+(i+1)%3,q*3+(i+1)%3])
    if sum(np.dot(V[f[0]],np.cross(V[f[1]],V[f[2]]))+np.dot(V[f[0]],np.cross(V[f[2]],V[f[3]])) for f in F)<0: F=[f[::-1] for f in F]
    dodaj(V,F,OR,None,30,None)
def _bila(k): r=.0285; toczone([(0,0),(r*.6,r*.2),(r*.95,r*.68),(r*.95,r*1.32),(r*.6,r*1.8),(0,r*2)],KL,Q[k],8,kat=85)
@mebel
def p_bila_biala(): _bila('porcelana')
@mebel
def p_bila_bordo(): _bila('bordo')
@mebel
def p_bila_granat(): _bila('granat')
@mebel
def p_bila_zolta(): _bila('musztarda2')
@mebel
def p_kij(): rurka([(0,0,0),(0,.03,0),(0,.42,0),(0,1.40,0),(0,1.425,0)],[.013,.015,.013,.0065,.006],JE,None,6)
@wisi
@mebel
def p_lampa_bil():   # dwa zielone stożkowe klosze na metalowej belce, na dwóch linkach; y=0 to dół kloszy
    rurka([(0,.300,-.62),(0,.300,.62)],.014,CR,None,6)
    for z in (-.42,.42): toczone([(0,.026),(.176,.026),(.188,0),(.196,0),(.196,.012),(.040,.205),(.034,.312),(0,.312)],KL,Q['butelka'],8,0,z,kat=40); toczone([(0,.012),(.120,.012),(.120,.030),(0,.030)],SW,None,8,0,z)
    for z in (-.56,.56): rurka([(0,.300,z),(0,1.60,z*.55)],.004,CR,None,4)
    pl(-.05,.05,1.590,1.615,-.36,.36,KL,.006,CZa)
@mebel
def p_stol_ok():   # okrągły stół klubowy: fornir w gwiazdę, jasna obwódka, trzy szerokie nogi i półka pod blatem
    n=12; r=.46
    warstwy([(cos(a)*r,sin(a)*r) for a in np.arange(n)*2*pi/n],[(.666,.030),(.678,.002),(.700,.002)],BR,None,30)
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n; P=[(0,0),(cos(a)*(r-.010),sin(a)*(r-.010)),(cos(b)*(r-.010),sin(b)*(r-.010))]; m=(a+b)/2
        V=[(x,y,z) for y in (.6995,.7050) for x,z in P]; F=[[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[2,5,3,0]]; uv=[[((-V[i_][0]*sin(m)+V[i_][2]*cos(m))/1.2+i*.137,(V[i_][0]*cos(m)+V[i_][2]*sin(m)-V[i_][1])/1.2) for i_ in f] for f in F]; dodaj(V,F,JE,uv,30,None)
    for i in range(3): a=2*pi*i/3+pi/6; rurka([(cos(a)*.27,.678,sin(a)*.27),(cos(a)*.36,0,sin(a)*.36)],[.034,.020],JE,None,4,True,30)
    warstwy([(cos(a)*.312,sin(a)*.312) for a in np.arange(n)*2*pi/n],[(.225,.004),(.232,0),(.246,.004)],JE,None,30)
def _fotel3(ZI):   # lekki fotel klubowy: miękka muszla siedziska i oparcia, drewniane nogi połączone podłokietnikiem jak odwrócone V
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-.265,.265,0,.115,-.290,.260,ZI,.040,None,t(.10,.315,-.030),.014); pod_(-.260,.260,0,.095,-.040,.440,ZI,.045,None,t(-1.24,.390,.215),.014)
    pl(-.290,.290,.300,.345,-.258,-.226,OR,.004); pl(-.290,.290,.265,.310,.256,.286,OR,.004)
    for s in (-1,1):
        bokd([(-.330,0),(-.302,0),(-.150,.585),(-.225,.585)],s*.300,.034,OR,None,.006); bokd([(.375,0),(.402,0),(.190,.585),(.115,.585)],s*.300,.034,OR,None,.006)
        bokd([(-.350,.580),(.250,.560),(.262,.575),(.240,.592),(-.330,.616),(-.356,.604)],s*.304,.062,OR,None,.007); bokd([(-.262,.285),(.255,.240),(.262,.285),(-.250,.335)],s*.298,.022,OR,None,.004)
@tkane
@mebel
def p_fotel3(): _fotel3(ZI)
@tkane
@mebel
def p_fotel3_r(): _fotel3(RD)
@mebel
def p_kredens():   # witryna klubowa na smukłych nogach: przesuwane szyby u góry, otwarta wnęka, dwoje drzwiczek; ścianki lekko rozchylone
    W,D=.62,.19; z0,z1=-D,D
    for s in (-1,1): deska([(s*(W-.02),.296),(s*W,.296),(s*(W+.03),1.340),(s*(W+.01),1.340)][::s],2*D,MA,None,.004); [nozka(s*(W-.09),z,.310,s*.035,z*.12,.018,.011,MA) for z in (-.14,.14)]
    pl(-W+.004,W-.004,.302,.322,z0+.004,z1-.003,MA); pl(-W-.022,W+.022,1.322,1.348,z0-.012,z1-.002,MA); pl(-W-.002,W+.002,.690,.710,z0+.003,z1-.013,MA); pl(-W-.010,W+.010,.950,.970,z0+.005,z1-.013,MA)
    klocek(-W-.004,W+.004,.312,1.332,z1-.018,z1-.008,BR); drzwi(-W+.006,0,.322,.690,z0+.006,MA,(-.05,.62)); drzwi(0,W-.006,.322,.690,z0+.006,MA,(.05,.62))
    for y in (.966,1.310): pl(-W-.008,W+.008,y,y+.014,z0+.012,z0+.038,MA,.002)
    klocek(-W+.004,.03,.972,1.318,z0+.027,z0+.031,SY); klocek(-.03,W-.004,.972,1.318,z0+.016,z0+.020,SY)
def lada(MA):   # moduł baru 1,20 m: front z pikowanego skaju w drewnianej ramie, gruby blat, z tyłu półka dla barmana, mosiężny podnóżek
    W,D=.60,.28
    pl(-W,W,1.045,1.090,-D-.10,D,MA,.008)
    for s in (-1,1): pl(s*(W-.012)-.012,s*(W-.012)+.012,0,1.048,-D,D-.02,MA)
    pl(-W+.022,W-.022,.930,1.047,-D+.004,-D+.030,MA); pl(-W+.022,W-.022,0,.110,-D+.026,-D+.056,KL,.003,CZa); pl(-W+.022,W-.022,.100,.150,-D+.004,-D+.030,MA)
    pl(-W+.022,W-.022,.080,1.040,-D+.036,-D+.052,MA); pikowane(-W+.024,W-.024,.149,.931,-D+.030,6,4,SK)
    pl(-W+.020,W-.020,.560,.580,-D+.050,D-.03,BR); pl(-W+.020,W-.020,.120,.140,-D+.050,D-.03,BR)
    rurka([(-W+.03,.200,-D-.090),(W-.03,.200,-D-.090)],.016,KL,Q['musztarda2'],8); [rurka([(s*.46,.200,-D-.090),(s*.46,.128,-D+.010)],.010,KL,Q['musztarda2'],6) for s in (-1,1)]
@mebel
def p_lada(): lada(MA)
@mebel
def p_lada_o(): lada(OR)
@tkane
@mebel
def p_hoker():   # stołek barowy: okrągłe siedzisko ze skaju, cztery rozchylone nogi i obręcz
    loft([(y,[(cos(a)*r,sin(a)*r) for a in np.arange(10)*2*pi/10]) for y,r in ((.700,.165),(.712,.182),(.752,.186),(.778,.168),(.788,.110))],SK,None,60)
    for a in np.arange(4)*pi/2+pi/4: rurka([(cos(a)*.115,.706,sin(a)*.115),(cos(a)*.205,0,sin(a)*.205)],[.017,.011],OR,None,4,True,30)
    rurka([(cos(a)*.172,.265,sin(a)*.172) for a in np.arange(14)*2*pi/12],.009,CR,None,6,False)
@wisi
@mebel
def p_stojak():   # listwy na kije: dolna z gniazdami, górna z zaczepami; pusty, kije osobno; y=0 to dół dolnej listwy
    pl(-.36,.36,0,.045,-.075,-.002,OR,.006); pl(-.36,.36,.900,.960,-.030,-.002,OR,.006)
    for x in np.linspace(-.30,.30,6): toczone([(.021,.043),(.021,.049),(.016,.049),(.016,.0475),(0,.0475)],KL,CZa,8,x,-.045); [pl(x+s*.016-.004,x+s*.016+.004,.915,.945,-.066,-.028,OR,.002) for s in (-1,1)]
# ---------- TRZECIA RUNDA: rzeczy hotelowe (jedna rodzina w całym budynku) ----------
def osm(r,k=.42): return [(r*a,r*b) for a,b in ((1,-k),(1,k),(k,1),(-k,1),(-1,k),(-1,-k),(-k,-1),(k,-1))]   # ośmiokąt z wyraźnymi ściętymi rogami: wspólny kształt lamp, zegarów i rozet
def klosz(cx,cz,y0,r,h,mac=None): loft([(y0,[(cx+a*.62,cz+b*.62) for a,b in osm(r)]),(y0+h*.16,[(cx+a*.98,cz+b*.98) for a,b in osm(r)]),(y0+h*.62,[(cx+a,cz+b) for a,b in osm(r)]),(y0+h*.90,[(cx+a*.80,cz+b*.80) for a,b in osm(r)]),(y0+h,[(cx+a*.42,cz+b*.42) for a,b in osm(r)])],SW,None,62,mac)   # mleczne szkło, pękate jak but postaci
@wisi
@mebel
def p_klamka():   # klamka hotelowa: długi szyld o ściętych rogach i gruba dźwignia pęczniejąca ku końcowi; środek osi w (0,0,0), dźwignia w +x
    P=[(-.018,-.150),(.018,-.150),(.030,-.132),(.030,.062),(.018,.080),(-.018,.080),(-.030,.062),(-.030,-.132)]; przod(P,-.007,.016,CR,None,.0055)
    toczone([(.021,.010),(.021,.022),(.014,.030),(.014,.052)],CR,None,8,mac=lambda p:(p[0],p[2],-p[1]),kat=60)
    rurka([(-.008,0,-.056),(.004,0,-.062),(.034,-.001,-.065),(.074,-.002,-.064),(.108,-.001,-.061),(.128,.001,-.057),(.137,.002,-.054)],[.009,.0165,.0165,.0175,.0205,.0195,.011],CR,None,8,True,70)
    toczone([(.0065,.010),(.0065,.0165),(0,.0165)],KL,CZa,6,mac=lambda p:(p[0],-.098+p[2],-p[1])); klocek(-.0035,.0035,-.122,-.100,-.0185,-.012,KL,CZa)
def kinkiet(m,kol=None):   # kinkiet: ośmiokątna deseczka z orzecha, mosiężne ramię i klosz z mlecznego szkła; y=0 to spód klosza
    przod([(a,b*1.35+.085) for a,b in osm(.050)],-.010,.020,m,kol,.006)
    rurka([(0,.040,-.012),(0,.038,-.060),(0,.030,-.098),(0,.004,-.100)][:3]+[(0,.026,-.108)],[.010,.0095,.011,.012],*MB,8); toczone([(.020,-.004),(.036,.004),(.036,.022),(.026,.030),(0,.030)],*MB,8,0,-.108)
    klosz(0,-.108,.026,.066,.150)
@wisi
@mebel
def p_kinkiet(): kinkiet(OR)
@wisi
@mebel
def p_kinkiet_b(): kinkiet(KL,PO)   # do łazienki: deseczka z białej porcelany
@wisi
@mebel
def p_lampka_h():   # lampka z tej samej rodziny: podstawa z orzecha, krótka mosiężna szyjka, duży klosz
    warstwy(osm(.066),[(0,.004),(.008,0),(.024,.002),(.032,.012)],OR,None,30); toczone([(.018,.030),(.013,.044),(.013,.104),(.024,.112),(.044,.122),(.044,.136),(0,.140)],*MB,8); klosz(0,0,.132,.094,.180)
@wisi
@mebel
def p_plafon():   # plafon: talerz z orzecha i niski, mleczny klosz; y=0 to sufit
    warstwy(osm(.205),[(-.030,.014),(-.018,0),(0,0)],OR,None,30); loft([(-.120,osm(.075)),(-.105,osm(.130)),(-.062,osm(.176)),(-.028,osm(.170))],SW,None,62)
@wisi
@mebel
def p_zegar_h():   # zegar ścienny: ośmiokąt z orzecha, kremowa tarcza, dwanaście grubych kresek; y=0 to dół
    M=lambda q,z:[(a,b+.150) for a,b in q]; przod(M(osm(.150),0),-.022,.040,OR,None,.010); przod(M(osm(.122),0),-.0425,.006,KL,KR,.002)
    for i in range(12):
        a=i*pi/6; r=.098 if i%3 else .092; l=.010 if i%3 else .018; c,s=sin(a),cos(a); przod([(c*r-s*.0035-c*l,.15+s*r+c*.0035-s*l),(c*r+s*.0035-c*l,.15+s*r-c*.0035-s*l),(c*r+s*.0035+c*l*.4,.15+s*r-c*.0035+s*l*.4),(c*r-s*.0035+c*l*.4,.15+s*r+c*.0035+s*l*.4)][::-1],-.0465,.003,KL,CZa,.0005)
    for a,l,w,z in ((-.95,.052,.0055,-.0490),(1.10,.078,.0042,-.0520)): c,s=sin(a),cos(a); przod([(-c*.016-s*w,.15-s*.016+c*w),(-c*.016+s*w,.15-s*.016-c*w),(c*l+s*w*.5,.15+s*l-c*w*.5),(c*l-s*w*.5,.15+s*l+c*w*.5)][::-1],z,.0028,KL,CZa,.0005)
    toczone([(.010,.043),(.010,.057),(0,.058)],*MB,8,mac=lambda p:(p[0],.15+p[2],-p[1]))
@wisi
@mebel
def p_wieszak_h():   # wieszak przy drzwiach: deska z orzecha, pięć pękatych haków, nad nimi półka na kapelusze z trzech rurek; y=0 to dół deski
    pl(-.450,.450,0,.150,-.022,-.002,OR,.006)
    for x in (-.36,-.18,0,.18,.36): rurka([(x,.062,-.016),(x,.040,-.050),(x,.052,-.080),(x,.082,-.088)],[.009,.0095,.0105,.013],*MB,5,True,70); toczone([(.018,.018),(.018,.027),(0,.029)],*MB,6,mac=lambda p,x=x:(x+p[0],.062+p[2],-p[1]))
    for s in (-1,1): rurka([(s*.40,.120,-.014),(s*.40,.170,-.030),(s*.40,.180,-.080),(s*.40,.180,-.235)],.011,*MB,5)
    for z in (-.090,-.155,-.222): rurka([(-.440,.196,z),(.440,.196,z)],.0115,*MB,6)
@mebel
def p_lawka_h():   # wąska ławka przy wejściu, do zakładania butów
    pod_(-.390,.390,.390,.450,-.135,.135,WI,.040,None,None,.010); pl(-.380,.380,.355,.394,-.125,.125,OR,.004)
    for sx in (-1,1): [nozka(sx*.330,sz*.085,.362,sx*.025,sz*.022,.020,.013) for sz in (-1,1)]
@mebel
def p_szafa_h():   # szafa hotelowa: dwoje drzwi w pionowym fornirze, u góry wąski pas z kratką, cofnięty cokół
    W,H=.45,2.16; z0,z1=-.29,.29; m=MA; pl(-W+.03,W-.03,0,.092,z0+.05,z1-.02,KL,.003,CZa)
    for s in (-1,1): bok(s*(W-.010),.080,H,z0,z1-.004,m)
    for y in (.080,H-.022): pl(-W+.016,W-.016,y+.003,y+.019,z0+.004,z1-.006,m)
    klocek(-W+.010,W-.010,.09,H-.01,z1-.022,z1-.010,m); drzwi(-W+.012,0,.104,H-.024,z0+.004,m); drzwi(0,W-.012,.104,H-.024,z0+.004,m); [uchwyt(s*.052,1.05,z0-.016,.150,True,*MB) for s in (-1,1)]
@mebel
def p_blat_h():   # długi mebel pod ścianą, jeden na cały pokój: szuflady pod telewizorem, biurko, a na końcu niska półka na walizki
    z0,z1=-.24,.24; m=MA; pl(-.730,1.436,.716,.748,z0-.006,z1,m,.007)
    bok(1.422,.344,.719,z0+.004,z1-.004,m); bok(.292,.344,.719,z0+.006,z1-.006,m)
    pl(.300,1.414,.352,.372,z0+.006,z1-.006,m); klocek(.298,1.416,.36,.72,z1-.024,z1-.012,m); [drzwi(x,y,.366,.716,z0+.011,m) for x,y in ((.301,.859),(.859,1.415))]; [uchwyt(x,.560,z0-.009,.120,False,*MB) for x in (.580,1.137)]
    pl(-.700,.286,.612,.632,z0+.010,z1-.018,m); bok(-.714,.374,.719,z0+.004,z1-.004,m); klocek(-.704,.288,.62,.72,z1-.024,z1-.012,m); drzwi(-.698,.283,.606,.716,z0+.008,m); uchwyt(-.207,.660,z0-.012,.120,False,*MB)
    for z in (-.215,.215): pl(-1.430,-.712,.381,.416,z-.014,z+.014,m)
    pl(-1.426,-1.400,.385,.412,-.204,.204,m); [pl(-1.418,-.716,.406,.430,z-.028,z+.028,OR,.006) for z in (-.184,-.092,0,.092,.184)]; pl(-1.430,-.706,.560,.640,.222,.240,OR,.005); [pl(x-.016,x+.016,.376,.600,.216,.232,OR,.004) for x in (-1.36,-.80)]
    for x in (-1.370,-.775): [nozka(x,z,.395,.0,z*.10,.024,.015,OR) for z in (-.185,.185)]
    for x in (.350,1.362): [nozka(x,z,.360,.0,z*.10,.024,.015,OR) for z in (-.185,.185)]
@wisi
@mebel
def p_lustro_h():   # lustro nad biurkiem: stojący prostokąt o ściętych rogach w orzechowej ramie; y=0 to dół ramy
    o=lambda w,a,b,k:[(-w+k,a),(w-k,a),(w,a+k),(w,b-k),(w-k,b),(-w+k,b),(-w,b-k),(-w,a+k)]; A,B=o(.300,0,.860,.060),o(.268,.032,.828,.050); n=8; V=[(x,y,z) for q,z in ((A,-.004),(A,-.026),(B,-.030),(B,-.012)) for x,y in q]; F=[]
    for i in range(n): j=(i+1)%n; F+=[[k*n+i,k*n+j,(k+1)%4*n+j,(k+1)%4*n+i] for k in range(4)]
    q=np.array(V); 
    if sum(q[f[0]]@np.cross(q[f[1]],q[f[2]])+q[f[0]]@np.cross(q[f[2]],q[f[3]]) for f in F)<0: F=[f[::-1] for f in F]
    dodaj(V,F,OR,None,30,None); G=o(.272,.028,.832,.050); g=[(x,y,-.016) for x,y in G]+[(x,y,-.006) for x,y in G]; dodaj(g,[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],'p-lustro',None,30,None)
@wisi
@mebel
def p_telefon():   # aparat z tarczą: pochylona skrzynka, słuchawka na widełkach
    k=Q['krem']; O=lambda w,a,b,r=.020:[(w,a+r),(w,b-r),(w-r,b),(-w+r,b),(-w,b-r),(-w,a+r),(-w+r,a),(w-r,a)]
    loft([(.004,O(.098,-.102,.090)),(.020,O(.106,-.110,.096)),(.046,O(.102,-.100,.092)),(.092,O(.072,-.026,.076)),(.100,O(.064,-.014,.068))],KL,k,45); [pl(sx*.075-.012,sx*.075+.012,0,.010,sz*.07-.012,sz*.07+.012,KL,.002,CZa) for sx in (-1,1) for sz in (-1,1)]
    n=np.array([0,.849,-.529]); t=np.array([0,.529,.849]); c=np.array([0,.070,-.064]); T=lambda p:tuple(c+np.array([1.,0,0])*p[0]+n*p[1]+t*p[2]); toczone([(.050,-.006),(.050,.008),(.044,.012),(0,.012)],KL,CZa,8,mac=T); toczone([(.022,.010),(.022,.016),(0,.0165)],KL,k,8,mac=T)
    for i in range(10): a=-.6+i*.52; toczone([(.0070,.0105),(.0070,.0150),(0,.0150)],KL,KR,6,mac=lambda p,a=a:T((p[0]+cos(a)*.033,p[1],p[2]+sin(a)*.033))) 
    for s in (-1,1): pl(s*.046-.010,s*.046+.010,.094,.140,.012,.044,KL,.005,k); toczone([(.024,.108),(.034,.114),(.036,.132),(.028,.148),(0,.150)],KL,k,8,s*.088,.028)
    rurka([(-.088,.140,.028),(-.050,.150,.028),(0,.154,.028),(.050,.150,.028),(.088,.140,.028)],[.017,.0165,.0155,.0165,.017],KL,k,8,True,70)
@wisi
@mebel
def p_glosnik():   # głośnik hotelowy na szafce nocnej: jeden program, jedno pokrętło
    pl(-.110,.110,.010,.150,-.045,.045,OR,.010); pl(-.098,.040,.024,.138,-.050,-.03,'p-plecionka',.003); mosiadz(.075,.080,-.044,.017); [pl(-.09,.09,0,.014,z-.010,z+.010,KL,.002,CZa) for z in (-.03,.03)]
@wisi
@mebel
def p_ceramika():   # trzy grube ceramiczne płyty, każda trochę inna; słońce, gałąź i fale są namalowane szkliwem na jednej wspólnej teksturze; y=0 to dół
    for x,a,b,k in ((-.300,.045,.480,.004),(0,0,.525,-.005),(.300,.030,.475,.007)):
        n=len(CZ); przod([(x-.136,a+.030),(x-.108,a+k),(x+.112,a),(x+.135,a+.026),(x+.133,b-.030),(x+.108,b+k),(x-.112,b),(x-.135,b-.026)],-.021,.038,'p-plakieta',None,.011); V,F,m,_,*r=CZ[n]
        CZ[n]=(V,F,m,[[(lambda t:(.5-(V[i][0]+(x-V[i][0])*t)/.90,(V[i][1]+(.26-V[i][1])*t*.5+.01)/.545))((V[i][2]+.040)*7) for i in g] for g in F],*r)
@wisi
@mebel
def p_gobelin():   # tkanina artystyczna na drewnianym drążku, u dołu frędzle z grubej wełny; y=0 to dół tkaniny
    V=[(x,y,z) for z in (-.022,-.010) for x,y in ((-.85,0),(.85,0),(.85,1.15),(-.85,1.15))]; F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]; dodaj(V,F,'p-gobelin',[[(1-(V[i][0]+.85)/1.7+(V[i][2]+.022)*.6,V[i][1]/1.15*.99+.001+(V[i][2]+.022)*.7) for i in f] for f in F],30,None)
    rurka([(-.93,1.165,-.018),(.93,1.165,-.018)],.018,OR,None,8); [rurka([(s*.915,1.165,-.018),(s*.928,1.165,-.018),(s*.950,1.165,-.018),(s*.966,1.165,-.018)],[.024,.031,.031,.018],OR,None,8) for s in (-1,1)]
    for i in range(9): x=-.76+i*.19; rurka([(x,.004,-.016),(x,-.030,-.016),(x+.004*(-1)**i,-.095,-.016)],[.020,.016,.027],KL,Q['cegla2' if i%2 else 'piasek2'],4,True,30)
def ryba(cx,cy,s,obr=0):   # jedna gruba sylwetka; wgniecenia, skrzele i cień brzucha są tylko na teksturze
    P=[(-.27,-.005),(-.20,-.075),(-.05,-.115),(.10,-.075),(.175,-.030),(.32,-.125),(.285,-.005),(.33,.110),(.170,.034),(.09,.088),(.045,.150),(-.06,.120),(-.19,.082)]
    n=len(CZ); c,q=cos(obr),sin(obr); przod([(cx+(a*c-b*q)*s,cy+(a*q+b*c)*s) for a,b in P],-.034,.026,'p-ryba',None,.008,55); V,F,m,_,*r=CZ[n]; U=[((x-cx)/s*(1-(z+.047)*5),(y-cy)/s*(1-(z+.047)*5)) for x,y,z in V]
    CZ[n]=(V,F,m,[[(.5-((U[i][0]*c+U[i][1]*q)-.03)/.64,.5+((-U[i][0]*q+U[i][1]*c)-.012)/.32) for i in g] for g in F],*r)
@wisi
@mebel
def p_ryby():   # metaloplastyka: trzy ryby z grubej miedzianej blachy na dwóch wygiętych prętach; y=0 to dół
    for y in (.20,.48): rurka([(-1.02,y+.03,-.012),(-.30,y-.03,-.012),(.35,y+.03,-.012),(1.02,y-.03,-.012)],.014,*MB,4,True,30)
    for x in (-.80,.80): rurka([(x,.02,-.0185),(x,.70,-.0185)],.0185,*MB,4,True,30)
    ryba(-.53,.24,1.02,.06); ryba(.10,.45,1.28,-.05); ryba(.66,.21,.86,.09)
@mebel
def p_komoda():   # długa, niska komoda klubowa: środkiem żaluzjowe drzwi z listewek, po bokach gładkie, smukłe nogi na płozie
    W=.90; z0,z1=-.21,.21; m=OR
    for s in (-1,1): bok(s*(W-.011),.244,.782,z0,z1-.003,m,.022); [nozka(s*(W-.16),z,.262,s*.045,z*.12,.024,.014,m) for z in (-.15,.15)]
    pl(-W-.004,W+.004,.778,.804,z0-.010,z1,m,.007); pl(-W+.012,W-.012,.250,.272,z0+.004,z1-.004,m); klocek(-W+.012,W-.012,.255,.79,z1-.020,z1-.010,m); [bok(x,.262,.786,z0+.008,z1-.012,m) for x in (-.36,.36)]
    drzwi(-W+.022,-.352,.272,.780,z0+.006,m,(-.41,.56)); drzwi(.352,W-.022,.272,.780,z0+.006,m,(.41,.56)); pl(-.352,.352,.274,.776,z0+.020,z0+.034,OC,.002)
    for i in range(9): x=-.308+i*.077; pl(x-.030,x+.030,.278,.772,z0+.002,z0+.024,JE,.008)
@mebel
def p_radiola():   # szafka grająca: na górze klapa gramofonu, z przodu tkanina głośnika i skala, na dole przegródki na płyty
    W=.46; z0,z1=-.20,.20; m=OR
    for sx in (-1,1): bok(sx*(W-.011),.274,.900,z0,z1-.003,m,.022); [nozka(sx*(W-.07),z,.292,sx*.040,z*.14,.022,.013,m) for z in (-.145,.145)]
    pl(-W-.004,W+.004,.896,.936,z0-.010,z1,m,.010); pl(-.10,.10,.908,.920,z0-.018,z0-.004,*MB[:1],.003,MB[1])
    for y in (.282,.560): pl(-W+.014,W-.014,y,y+.020,z0+.005,z1-.0135,m)
    klocek(-W+.014,W-.014,.285,.90,z1-.018,z1-.008,m); pl(-W+.018,W-.018,.576,.900,z0+.012,z0+.034,m,.003); pl(-W+.050,W-.050,.600,.780,z0+.004,z0+.02,'p-plecionka',.005)
    pl(-.27,.27,.806,.872,z0+.004,z0+.02,KL,.004,CZa); klocek(-.25,.25,.826,.852,z0+.001,z0+.012,KL,KR); klocek(.085,.090,.818,.860,z0-.002,z0+.008,KL,Q['cegla']); [mosiadz(s*.345,.838,z0+.013,.020) for s in (-1,1)]
    for x in (-.225,0,.225): bok(x,.298,.564,z0+.020,z1-.014,m,.014)
@wisi
@mebel
def p_barek_s():   # regał barowy na ścianę: lustro z tyłu, trzy półki na butelki z mosiężną poręczą, pod dolną listwy na kieliszki; y=0 to dół
    W,H,D=1.05,1.10,.22; m=OR; lu=[(-W+.02,.062,-.022),(W-.02,.062,-.022),(W-.02,H-.02,-.022),(-W+.02,H-.02,-.022)]; V=lu+[(x,y,-.012) for x,y,_ in lu]; dodaj(V,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'p-lustro',None,30,None); klocek(-W+.010,W-.010,.045,H-.012,-.0135,-.002,m)
    for s in (-1,1): bokd([(-.002,.0),(-.002,H),(-.150,H),(-D,.76),(-D,.050),(-.180,0)],s*(W-.012),.024,m,None,.006)
    for y,d in ((.050,D-.012),(.385,D-.012),(.720,.196)): pl(-W+.018,W-.018,y,y+.022,-d,-.0145,m,.004); rurka([(-W+.022,y+.070,-d+.012),(W-.022,y+.070,-d+.012)],.0075,*MB,8)
    pl(-W+.018,W-.018,H-.024,H-.003,-.146,-.0045,m,.004); [pl(x-.018,x+.018,.026,.054,-.195,-.030,m,.004) for x in np.linspace(-.85,.85,11)]
def butla(P,k,kor=CZa,et=None):   # butelka: korpus, szyjka, korek i jednobarwna naklejka bez napisów
    toczone(P,KL,Q[k],8,kat=50); r,y=P[-2][0],P[-1][1]; toczone([(r*1.25,y-.006),(r*1.25,y+.022),(0,y+.024)],KL,kor,8)
    if et: R=max(p[0] for p in P)+.003; toczone([(R-.006,et[0]),(R,et[0]),(R,et[1]),(R-.006,et[1])],KL,Q['papier'],8,kat=50)
@wisi
@mebel
def p_but1(): butla([(.034,0),(.038,.006),(.038,.165),(.030,.195),(.014,.215),(.013,.270),(0,.270)],'butelka',Q['bordo'],(.060,.130))
@wisi
@mebel
def p_but2(): butla([(.040,0),(.044,.006),(.044,.120),(.036,.145),(.015,.158),(.014,.205),(0,.205)],'cegla',Q['czern'],(.035,.090))
@wisi
@mebel
def p_but3(): butla([(.030,0),(.034,.006),(.032,.130),(.018,.215),(.012,.240),(.012,.285),(0,.285)],'krem',Q['cegla'],(.045,.100))
@wisi
@mebel
def p_szkl(): toczone([(.026,0),(.030,.004),(.034,.088),(.031,.088),(.027,.012),(0,.012)],SY,None,8)
