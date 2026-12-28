# PRL: nowy styl mebli (2026-12-27, zdjęcia od autora). Płaskie forniry na połysk, cienkie krawędzie, szczupłe nogi zwężane ku dołowi, cienkie poduchy.
# Kanciasta sylwetka i miękkie cieniowanie zostają. Mebel jest PUSTY: naczynia, książki i serwetki to osobne rzeczy na końcu pliku.
from B2 import *
from math import radians
MA='p-mahon'; OR='p-orzech'; JE='p-jesion'; BR='p-brzoza'; CC='p-czeczota'; NB='p-obicie-siwe'; ZI='p-zielen'; SK='p-skaj'; OL='p-oliwka'; WI='p-wino'; NA='p-narzuta'; CR='metal'; CZa=Q['czern']; KR=Q['krem']; PO=Q['porcelana']; SW='swiatlo'; SY='p-szyba'; TE='p-tek'; CY='p-cytryna'; AD='p-adamaszek'; NG='p-granat'; OS='p-ostroluk'; PC='p-plecionka'; RD='p-rdza'; OC='p-orzech-c'; MO=Q['musztarda2']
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
    def g(): n=len(CZ); f(); CZ[n:]=[_pas(c) if c[2] in(OL,WI,NB,NG,ZI,SK,AD,OS,PC,RD,'p-zaslona') and c[3] is None else c for c in CZ[n:]]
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
def _fotel(ob,n=1):   # rama z boków: przednia noga prosta, tylna odchylona, płaski podłokietnik wystający przed nogę; cienkie poduchy; n: ile osób
    w=.285*n
    for s in (-1,1):
        x=s*(w+.030); bokd([(-.335,0),(-.300,0),(-.285,.575),(-.340,.575)],x,.030,OR,None,.005); bokd([(.355,0),(.385,0),(.300,.552),(.245,.552)],x,.030,OR,None,.005)
        bokd([(-.395,.578),(-.380,.562),(.330,.540),(.340,.552),(.335,.566),(-.390,.602)],s*(w+.034),.056,OR,None,.006)
        bokd([(-.300,.235),(.300,.175),(.318,.235),(-.300,.300)],s*(w+.016),.022,OR,None,.004)
    h=.012 if n==1 else .016
    for z,y in ((-.245,.235),(.215,.195)): pl(-w-.015,w+.015,y+.045,y+.086,z-h,z+h,OR)
    tilt=lambda a,oy,oz:(lambda p:(p[0],oy+(p[1])*cos(a)-(p[2])*sin(a),oz+(p[1])*sin(a)+(p[2])*cos(a)))
    for i in range(n):
        a,b=-w+.57*i+(.003 if i else 0),-w+.57*(i+1)-(.003 if i<n-1 else 0)
        pod_(a,b,0,.105,-.330,.265,ob,.030,None,tilt(.110,.292,-.020),.012); pod_(a,b,0,.105,-.020,.545,ob,.030,None,tilt(-1.255,.360,.235),.012)
@tkane
@mebel
def p_fotel(): _fotel(OL)
@tkane
@mebel
def p_fotel_o(): _fotel(OS)
def _fotel2(ob,n=1):   # kanciasty fotel klubowy: tapicerowana skrzynia, czarne lakierowane nakładki na podłokietnikach, krótkie skośne nóżki; n: ile osób
    w=.302*n; pl(-w-.013,w+.013,.170,.300,-.340,.330,ob,.012)
    for s in (-1,1):
        bokd([(-.375,.155),(.345,.155),(.375,.560),(-.355,.560)],s*(w+.043),.085,ob,None,.014); bokd([(-.405,.556),(.350,.556),(.345,.578),(-.395,.590),(-.410,.580)],s*(w+.043),.070,KL,CZa,.007)
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    for i in range(n):
        a,b=-w+.604*i+(.003 if i else 0),-w+.604*(i+1)-(.003 if i<n-1 else 0)
        pod_(a+.002,b-.002,0,.130,-.350,.240,ob,.035,None,t(.07,.296,-.020),.014); pod_(a,b,0,.120,-.080,.560,ob,.035,None,t(-1.32,.330,.265),.014)
    X=[-w+.002,w-.002]+([0] if n==3 else [])
    for x in X: sx=np.sign(x); nozka(x,-.300,.170,sx*.025,-.030,.020,.012); nozka(x,.290,.170,sx*.025,.045,.020,.012)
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
@tkane
@mebel
def p_puf_w(): _puf(WI)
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
def lozko(NX,zag='polka',m=MA,b=0):   # tapczan hotelowy: niska skrzynia na nóżkach, deska w nogach i zagłówek; kapa opada tylko po bokach, więc nie ma rogów do zaginania (pomysł autora); b poszerza z każdej strony
    W,V=.490+b,.450+b
    pl(-V,V,.120,.290,-.980,.970,m,.004); [nozka(sx*(.400+b),sz*.900-.01,.130,0,0,.022,.016,KL,0,CZa) for sx in (-1,1) for sz in (-1,1)]
    D=lambda h,z0,z1,c:przod([(-W,.115),(W,.115),(W,h-c),(W-c,h),(-W+c,h),(-W,h-c)],(z0+z1)/2,z1-z0,m,None,.005)   # deska ze ściętymi rogami
    if zag=='polka': pl(-W,W,.115,.880,.962,.988,m,.005); pl(-W+.010,W-.010,.700,.720,.845,.970,m,.003); pl(-W,W,.115,.525,-1.000,-.974,m,.005)
    if zag=='skos': D(.840,.962,.988,.070); D(.525,-1.000,-.974,.045)
    if zag=='niski': pl(-W,W,.115,.700,.962,.988,m,.005); pl(-W,W,.115,.525,-1.000,-.974,m,.005)
    if zag=='obity':
        pl(-W,W,.115,.850,.962,.988,m,.005); pl(-W,W,.115,.525,-1.000,-.974,m,.005)
        if b: [pod_(*sorted((s*.012,s*(W-.050))),.560,.810,.925,.968,ZI,.030,None,None,.008) for s in (-1,1)]
        else: pod_(-.440,.440,.560,.810,.925,.968,ZI,.030,None,None,.008)
    kapa(NX,b); [pod_(x-.330,x+.330,.470,.575,.560,.830,KL,.060,PO,None,.020) for x in ((-.39,.39) if b else (0,))]
@mebel
def p_lozko1(): lozko(NA)
@mebel
def p_lozko1_k(): lozko('p-kapa','skos')
@mebel
def p_lozko1_r(): lozko('p-krata','obity')
@mebel
def p_lozko1_z(): lozko('p-zygzak','niski',JE)
def _nocna(m):   # skrzynka na szczupłych nogach: szuflada i otwarta wnęka
    hw,hd=.215,.175
    for s in (-1,1): pl(s*hw-(.018 if s>0 else 0),s*hw+(0 if s>0 else .018),.215,.500,-hd,hd,m)
    pl(-hw+.004,hw-.004,.482,.4965,-hd+.003,hd-.003,m); pl(-hw+.004,hw-.004,.2185,.236,-hd+.003,hd-.003,m); pl(-hw+.010,hw-.010,.350,.364,-hd+.008,hd-.013,m); klocek(-hw+.006,hw-.006,.225,.49,hd-.018,hd-.008,m)
    drzwi(-hw+.017,hw-.017,.358,.483,-hd+.014,m,(0,.420),.016)
    for sx in (-1,1):
        for sz in (-1,1): nozka(sx*.165,sz*.130,.224,sx*.030,sz*.025,.017,.010)
@mebel
def p_nocna(): _nocna(MA)
@mebel
def p_nocna_j(): _nocna(JE)
@mebel
def p_lawa(): _lawa(MA)
def _lawa(MA):   # długa ława: blat o ściętych rogach, prostokątne nogi zwężane do dołu, pod spodem płytka półka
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
def _regal(m):   # regał biblioteczny: pusty, sześć równych półek, cienkie boki
    H,hw,hd,g=2.06,.50,.150,.022
    for s in (-1,1): pl(s*hw-(g if s>0 else 0),s*hw+(0 if s>0 else g),0,H,-hd,hd,m)
    for i,y in enumerate((.090,.420,.750,1.080,1.390,1.700,H-.0145)): pl(-hw+.006,hw-.006,y-.011,y+.011,-hd+.006,hd-.012,m)
    pl(-hw+.012,hw-.012,.003,.085,-hd+.022,-hd+.040,m); klocek(-hw+.008,hw-.008,.05,H-.01,hd-.016,hd-.006,m)
@mebel
def p_regal(): _regal(OR)
@mebel
def p_regal_j(): _regal(JE)
@mebel
def p_regal_m(): _regal(MA)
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
    toczone([(.135,0),(.135,.014),(.120,.026),(.022,.034),(0,.034)],KL,CZa,8,.0,.0); rurka([(0,.02,0),(0,1.36,0),(-.03,1.43,0),(-.10,1.455,0),(-.300,1.455,0)],.011,KL,CZa,6)
    abazur(-.300,0,1.205,1.415,.175,.120); rurka([(-.300,1.395,0),(-.300,1.460,0)],.013,KL,CZa,6); toczone([(.016,1.30),(.022,1.34),(0,1.40)],KL,CZa,6,-.300)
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
def _okno(hw,y0,zas='p-zaslona',G=2.990,zd=.030):   # karnisz z drewna, cienka firanka do parapetu i dwie zasłony do ziemi; hw: pół szerokości okna, y0: dół firanki; początek układu na podłodze, tył przy ścianie
    K=hw+.35; H=G; pl(-K,K,H-.005,H+.065,-.115,-.004,OR if zas=='p-ecru' else MA,.006)
    def fala(x0,x1,y0,z,a,n,mat,g=.010,roz=0):
        m=n*4; X=np.linspace(x0,x1,m+1); f=lambda i,k:z+a*np.sin(i/4*2*pi)*k; c=(x0+x1)/2
        R=[[(c+(x-c)*k,y,f(i,q)-g/2) for i,x in enumerate(X)]+[(c+(x-c)*k,y,f(i,q)+g/2) for i,x in list(enumerate(X))[::-1]] for y,k,q in ((y0,1+roz,1.15),(y0+.6*(H-y0),1+roz*.3,1),(H,1,.8))]; loft3(R,mat,None,70)
    fala(-hw-.05,hw+.05,y0,-.052,.012,max(3,round(hw*10.7)),'p-firanka',.004)
    for s in (-1,1): a,b=sorted((s*(hw-.03),s*(hw+.33))); fala(a,b,zd,-.085,.024,4,zas,.012,.05)
@mebel
def p_okno_zaslony(): _okno(.75,1.04)
@mebel
def p_okno_boczne(): _okno(.80,.99,G=3.262)   # okna w lewej ścianie: 1,6 m
@mebel
def p_okno_waskie(): _okno(.38,.16,G=3.262)   # wąskie, wysokie okna od frontu
@mebel
def p_okno_szerokie(): _okno(1.40,1.09,G=3.262)
@mebel
def p_okno_tylne(): _okno(1.05,1.04)   # okna w tylnej ścianie: 2,2 m
@mebel
def p_okno_loggia(): _okno(.98,.19,G=3.240)
@mebel
def p_okno_vip(): _okno(.80,.99,WI,3.262)
# ---------- ŁAZIENKA ----------
# warianty łazienek: płytki, ceramika, posadzka, zasłonka, deska, pasy ręcznika (ciemny, jasny). Cała łazienka jest w jednym wariancie: b biały, s szałwiowy, n błękitny, p piaskowy
LZ={'b':('s-plytki-prl',PO,'s-lastryko-prl','p-ceratka-b','bordo','bordo','piasek2'),'s':('s-plytki-szalwia',Q['szalwia2'],'s-lastryko-szalwia','p-ceratka-s','butelka','butelka','szalwia'),'n':('s-plytki-blekit',Q['blekit'],'s-lastryko-blekit','p-ceratka','granat','niebieski','blekit'),'p':('s-plytki-piasek',Q['krem'],'s-lastryko-piasek','p-ceratka-p','cegla','cegla','piasek2')}
def _zaslonka(v):   # zasłonka nad wanną: ceratka na kółkach, stalowy drążek od ściany do ściany, dół wpuszczony do wanny; początek układu jak w p_wanna
    H,z,a,n=1.950,-.232,.020,6; X=np.linspace(-.600,-.010,n*4+1); f=lambda i,k:z+a*np.sin(i/4*2*pi)*k
    R=[[(x,y,f(i,k)-.002) for i,x in enumerate(X)]+[(x,y,f(i,k)+.002) for i,x in list(enumerate(X))[::-1]] for y,k in ((.420,1.),(1.900,.8))]; loft3(R,LZ[v][3],None,70)
    rurka([(-.812,H,z),(.812,H,z)],.0115,CR,None,6)
    for s in (-1,1): rurka([(s*.8145,H,z),(s*.800,H,z)],[.032,.026],CR,None,8)
    for i in range(n+1): x=float(X[min(i*4,len(X)-1)]); x+=.012 if i==0 else -.012 if i==n else 0; rurka([(x,H+.013,z-.014),(x,H-.014,z-.019),(x,H-.062,z),(x,H-.014,z+.019),(x,H+.013,z+.014),(x,H+.021,z)],.0045,CR,None,4)
def lustro(f):   # to samo odbite w x (rzecz przy ścianie z drugiej strony)
    n=len(CZ); f(); CZ[n:]=[(np.asarray(c[0],float)*(-1,1,1),[list(q)[::-1] for q in c[1]],c[2],None if c[3] is None else [list(u)[::-1] for u in c[3]],*c[4:]) for c in CZ[n:]]
def _zaslonkad(v):   # ta sama zasłonka, a drążek sięga dalszej ściany (łazienka szersza od wanny o 10 cm)
    n=len(CZ); _zaslonka(v); q=len(CZ)
    for i in (n+1,n+2): c=CZ[i]; V=np.array(c[0],float); V[V[:,0]<-.7,0]-=.0955; CZ[i]=(V,*c[1:])
def _zaslonkan(v):   # zasłonka narożna: koniec wanny nie dochodzi do ściany, więc drążek skręca i kończy się na ścianie za wanną; ceratka osłania cały ten bok i zachodzi za róg
    H,z,xk,a,n=1.950,-.232,-.655,.017,9; r=.08; L=[(xk,.230),(xk,z+r),(xk+r,z),(-.235,z)]; D=[0]
    for p,q in zip(L,L[1:]): D.append(D[-1]+math.dist(p,q))
    def tor(d):   # punkt i kierunek na drążku
        i=min(max(int(np.searchsorted(D,d,'right'))-1,0),2); t=(d-D[i])/(D[i+1]-D[i]); p,q=L[i],L[i+1]; e=((q[0]-p[0])/(D[i+1]-D[i]),(q[1]-p[1])/(D[i+1]-D[i])); return p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,e
    m=n*4; X=[tor(D[-1]*i/m) for i in range(m+1)]
    def rz(y,k):
        o=lambda i,g:(lambda x,zz,e,w:(x-e[1]*w,y,zz+e[0]*w))(*X[i],a*np.sin(i/4*2*pi)*k+g)
        return [o(i,-.002) for i in range(m+1)]+[o(i,.002) for i in range(m,-1,-1)]
    loft3([rz(.430,1.),rz(1.900,.8)],LZ[v][3],None,70)
    rurka([(.812,H,z),(xk+r,H,z),(xk,H,z+r),(xk,H,.367)],.0115,CR,None,6); rurka([(.8145,H,z),(.800,H,z)],[.032,.026],CR,None,8); rurka([(xk,H,.3695),(xk,H,.355)],[.032,.026],CR,None,8)
    for i in range(n+1):
        x,zz,e=tor(min(max(D[-1]*i/n,.012),D[-1]-.012)); w=lambda s,y:(x-e[1]*s,H+y,zz+e[0]*s); rurka([w(-.014,.013),w(-.019,-.014),w(0,-.062),w(.019,-.014),w(.014,.013),w(0,.021)],.0045,CR,None,4)
def _zaslonkal(v): lustro(lambda:_zaslonkan(v))
def _wannal(v): lustro(lambda:_wanna(v))   # wanna odbita: kran zawsze przy tym końcu, który stoi przy ścianie
def _wanna(v):   # wanna w obudowie z białych płytek, u dołu cofnięty czarny cokół; bateria i słuchawka na ścianie z tyłu
    W,D,h=.805,.36,.555; PLT=LZ[v][0]; U=1.2
    def plk(x0,x1,z0,z1): # płytki liczone od rogu obudowy
        y0,y1=.075,h-.030; V=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; F=[[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[3,7,6,2],[0,1,5,4]]; uv=[]
        for f in F: p=np.array([V[i] for i in f]); k=int(np.argmax(np.abs(np.cross(p[1]-p[0],p[2]-p[0])))); uv.append([((q[0]+W if k!=0 else q[2]+D)/U,(q[1]-.075 if k!=1 else q[2]+D)/U) for q in p])
        dodaj(V,F,PLT,uv,30,None)
    plk(-W,W,-D,-D+.03); plk(-W+.03,W-.03,D-.03,D); plk(-W,-W+.03,-D+.03,D); plk(W-.03,W,-D+.03,D)
    pl(-W+.02,W-.02,0,.08,-D+.03,D-.004,LZ[v][2],.003)
    ob=lambda w,d,r,cx=0:[(x+cx,z) for x,z in obrys(w,d,r)]
    loft([(h-.42,ob(W-.16,D-.12,.10)),(h-.20,ob(W-.08,D-.06,.10)),(h-.045,ob(W-.05,D-.035,.06)),(h-.040,ob(W+.012,D+.012,.03)),(h-.006,ob(W+.012,D+.012,.03)),(h,ob(W+.004,D+.004,.03)),(h+.001,ob(W-.075,D-.060,.10)),(h-.03,ob(W-.095,D-.078,.10)),(h-.26,ob(W-.135,D-.105,.11,-.012)),(h-.385,ob(W-.19,D-.145,.11,-.02))],KL,LZ[v][1],50)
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
def _umywalka(v):   # umywalka na ścianie, pod nią widoczny chromowany syfon; y=0 to podłoga
    y=.84; O=lambda w,a,b,r:[(w-r,a),(w,a+r),(w*1.0,b),(-w,b),(-w,a+r),(-w+r,a)]
    loft([(y-.175,O(.17,-.21,-.004,.05)),(y-.115,O(.245,-.300,-.004,.08)),(y-.060,O(.285,-.360,-.004,.09)),(y-.008,O(.290,-.365,-.004,.09)),(y,O(.280,-.355,-.004,.088)),(y+.0005,O(.235,-.312,-.105,.075)),(y-.020,O(.222,-.298,-.115,.075)),(y-.105,O(.15,-.250,-.140,.05))],KL,LZ[v][1],50)
    pl(-.288,.288,y-.012,y+.075,-.040,-.008,KL,.010,LZ[v][1]); toczone([(.020,0),(.020,.004),(0,.005)],CR,None,8,0,-.195,y-.106)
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
def _wc(v):   # kompakt: niska spłuczka, okrągła miska i czarna deska
    O=lambda w,a,b:[(w*cos(t),(a+b)/2+(b-a)/2*sin(t)*(1 if sin(t)<0 else .92)) for t in np.arange(12)*2*pi/12]
    loft([(0,O(.115,-.13,.20)),(.03,O(.105,-.12,.19)),(.16,O(.085,-.10,.17)),(.29,O(.135,-.27,.17)),(.385,O(.178,-.345,.165)),(.400,O(.172,-.335,.160))],KL,LZ[v][1],60); loft([(.398,O(.185,-.352,.115)),(.424,O(.188,-.356,.115)),(.440,O(.172,-.335,.105))],KL,Q[LZ[v][4]],50)
    bryla(-.185,.185,.395,.755,.130,.325,KL,.03,.018,.03,kolor=LZ[v][1],n=1); bryla(-.195,.195,.752,.785,.120,.330,KL,.03,.010,kolor=LZ[v][1],n=1); pl(-.11,.11,.36,.42,.10,.30,KL,.01,LZ[v][1]); toczone([(.022,0),(.022,.010),(.016,.018),(0,.019)],CR,None,8,0,.225,.783)
@wisi
@mebel
def p_plafonik(): bryla(-.09,.09,-.15,.15,-.095,-.012,SW,.032,.032,n=1); pl(-.10,.10,-.16,.16,-.020,0,KL,.012,PO)
def _recznik(v):   # drążek i przewieszony ręcznik w szerokie pasy
    for s in (-1,1): rurka([(s*.26,0,-.002),(s*.26,0,-.070)],.008,CR,None,6); toczone([(.022,-.002),(.022,.006),(0,.008)],CR,None,8,mac=lambda p,s=s:(s*.26+p[0],p[2],-p[1]))
    rurka([(-.28,0,-.068),(.28,0,-.068)],.009,CR,None,6)
    for a,b,k in ((-.19,-.10,LZ[v][5]),(-.10,-.04,'krem'),(-.04,.08,LZ[v][6]),(.08,.13,'krem'),(.13,.19,LZ[v][5])): bokd([(-.082,-.50),(-.094,-.50),(-.092,-.02),(-.080,.016),(-.056,.016),(-.044,-.02),(-.040,-.36),(-.052,-.36),(-.056,-.02),(-.0615,.0045),(-.0745,.0045),(-.080,-.02)],(a+b)/2,b-a+.0005,KL,Q[k],0)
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
def p_dywan_kilim_m(): _dywan(.85,.565,'p-dywan-kilim')
@mebel
def p_dywan_krem_m(): _dywan(.85,.565,'p-dywan-krem')
@mebel
def p_dywan_kola_m(): _dywan(.85,.565,'p-dywan-kola')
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
def _stol_ok(m_):   # okrągły stół klubowy: fornir w gwiazdę, jasna obwódka, trzy szerokie nogi i półka pod blatem
    n=12; r=.46
    warstwy([(cos(a)*r,sin(a)*r) for a in np.arange(n)*2*pi/n],[(.666,.030),(.678,.002),(.700,.002)],BR,None,30)
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n; P=[(0,0),(cos(a)*(r-.010),sin(a)*(r-.010)),(cos(b)*(r-.010),sin(b)*(r-.010))]; m=(a+b)/2
        V=[(x,y,z) for y in (.6995,.7050) for x,z in P]; F=[[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[2,5,3,0]]; uv=[[((-V[i_][0]*sin(m)+V[i_][2]*cos(m))/1.2+i*.137,(V[i_][0]*cos(m)+V[i_][2]*sin(m)-V[i_][1])/1.2) for i_ in f] for f in F]; dodaj(V,F,m_,uv,30,None)
    for i in range(3): a=2*pi*i/3+pi/6; rurka([(cos(a)*.27,.678,sin(a)*.27),(cos(a)*.36,0,sin(a)*.36)],[.034,.020],m_,None,4,True,30)
    warstwy([(cos(a)*.312,sin(a)*.312) for a in np.arange(n)*2*pi/n],[(.225,.004),(.232,0),(.246,.004)],m_,None,30)
@mebel
def p_stol_ok(): _stol_ok(JE)
@mebel
def p_stol_ok_m(): _stol_ok(MA)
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
def _szafa(m):   # szafa hotelowa: dwoje drzwi w pionowym fornirze, u góry wąski pas z kratką, cofnięty cokół
    W,H=.45,2.16; z0,z1=-.29,.29; pl(-W+.03,W-.03,0,.092,z0+.05,z1-.02,KL,.003,CZa)
    for s in (-1,1): bok(s*(W-.010),.080,H,z0,z1-.004,m)
    for y in (.080,H-.022): pl(-W+.016,W-.016,y+.003,y+.019,z0+.004,z1-.006,m)
    klocek(-W+.010,W-.010,.09,H-.01,z1-.022,z1-.010,m); drzwi(-W+.012,0,.104,H-.024,z0+.004,m); drzwi(0,W-.012,.104,H-.024,z0+.004,m); [uchwyt(s*.052,1.05,z0-.016,.150,True,*MB) for s in (-1,1)]
@mebel
def p_szafa_h(): _szafa(MA)
@mebel
def p_szafa_j(): _szafa(JE)
def _blat(m):   # długi mebel pod ścianą, jeden na cały pokój: szuflady pod telewizorem, biurko, a na końcu niska półka na walizki
    z0,z1=-.24,.24; pl(-.730,1.436,.716,.748,z0-.006,z1,m,.007)
    bok(1.422,.344,.719,z0+.004,z1-.004,m); bok(.292,.344,.719,z0+.006,z1-.006,m)
    pl(.300,1.414,.352,.372,z0+.006,z1-.006,m); klocek(.298,1.416,.36,.72,z1-.024,z1-.012,m); [drzwi(x,y,.366,.716,z0+.011,m) for x,y in ((.301,.859),(.859,1.415))]; [uchwyt(x,.560,z0-.009,.120,False,*MB) for x in (.580,1.137)]
    pl(-.700,.286,.612,.632,z0+.010,z1-.018,m); bok(-.714,.374,.719,z0+.004,z1-.004,m); klocek(-.704,.288,.62,.72,z1-.024,z1-.012,m); drzwi(-.698,.283,.606,.716,z0+.008,m); uchwyt(-.207,.660,z0-.012,.120,False,*MB)
    for z in (-.215,.215): pl(-1.430,-.712,.381,.416,z-.014,z+.014,m)
    pl(-1.426,-1.400,.385,.412,-.204,.204,m); [pl(-1.418,-.716,.406,.430,z-.028,z+.028,OR,.006) for z in (-.184,-.092,0,.092,.184)]; pl(-1.430,-.706,.560,.640,.222,.240,OR,.005); [pl(x-.016,x+.016,.376,.600,.216,.232,OR,.004) for x in (-1.36,-.80)]
    for x in (-1.370,-.775): [nozka(x,z,.395,.0,z*.10,.024,.015,OR) for z in (-.185,.185)]
    for x in (.350,1.362): [nozka(x,z,.360,.0,z*.10,.024,.015,OR) for z in (-.185,.185)]
@mebel
def p_blat_h(): _blat(MA)
@mebel
def p_blat_j(): _blat(JE)
def _lustro(w,h,m,kol=None):   # lustro nad biurkiem: stojący prostokąt o ściętych rogach w orzechowej ramie; y=0 to dół ramy
    o=lambda w,a,b,k:[(-w+k,a),(w-k,a),(w,a+k),(w,b-k),(w-k,b),(-w+k,b),(-w,b-k),(-w,a+k)]; A,B=o(w,0,h,.060),o(w-.032,.032,h-.032,.050); n=8; V=[(x,y,z) for q,z in ((A,-.004),(A,-.026),(B,-.030),(B,-.012)) for x,y in q]; F=[]
    for i in range(n): j=(i+1)%n; F+=[[k*n+i,k*n+j,(k+1)%4*n+j,(k+1)%4*n+i] for k in range(4)]
    q=np.array(V); 
    if sum(q[f[0]]@np.cross(q[f[1]],q[f[2]])+q[f[0]]@np.cross(q[f[2]],q[f[3]]) for f in F)<0: F=[f[::-1] for f in F]
    dodaj(V,F,m,None,30,kol); G=o(w-.028,.028,h-.028,.050); g=[(x,y,-.016) for x,y in G]+[(x,y,-.006) for x,y in G]; dodaj(g,[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],'p-lustro',None,30,None)
@wisi
@mebel
def p_lustro_h(): _lustro(.300,.860,OR)
@wisi
@mebel
def p_lustro_d(): _lustro(.300,1.660,OR)   # duże lustro przy wejściu, ta sama rama
@wisi
@mebel
def p_lustro_dl(): _lustro(.300,1.660,KL,KR)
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
def p_barek_s(): _barek(OR)
def _barek(m):   # regał barowy na ścianę: lustro z tyłu, trzy półki na butelki z mosiężną poręczą, pod dolną listwy na kieliszki; y=0 to dół
    W,H,D=1.05,1.10,.22; lu=[(-W+.02,.062,-.022),(W-.02,.062,-.022),(W-.02,H-.02,-.022),(-W+.02,H-.02,-.022)]; V=lu+[(x,y,-.012) for x,y,_ in lu]; dodaj(V,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'p-lustro',None,30,None); klocek(-W+.010,W-.010,.045,H-.012,-.0135,-.002,m)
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
# ================= POKOJE GOŚCI (grupa 1 po przeglądzie starych mebli) =================
BL=(KL,KR); SZ=Q['szalwia']   # ciepła biel lakieru i szałwiowe fronty: komplet „Lakier i rurka”
@mebel
def p_lozko2(): lozko('p-kapa','skos',MA,.35)
@mebel
def p_lozko2_j(): lozko('p-zygzak','niski',JE,.35)
@mebel
def p_lozko2_o(): lozko(NA,'obity',OR,.35)
@mebel
def p_lozko1_j(): lozko('p-krata','skos',JE)
def lozkoR(NX,b=0):   # łóżko na rurce: jedna gięta rurka w głowach i jedna w nogach, między nimi białe deski; kapa bez rogów, jak w całym hotelu
    W=.490+b; r=.019; g=lambda z,h:rurka([(-W,0,z),(-W,h-.07,z),(-W+.07,h,z),(W-.07,h,z),(W,h-.07,z),(W,0,z)],r,CR,None,6,True,60)
    g(.990,.880); g(-1.000,.560); pl(-W+.012,W-.012,.520,.770,.978,1.000,KL,.006,PO); pl(-W+.012,W-.012,.215,.450,-1.012,-.988,KL,.006,PO)
    pl(-.450-b,.450+b,.190,.300,-.992,.985,KL,.004,PO); pl(-W+.006,W-.006,.205,.285,.978,1.000,KL,.004,PO)
    kapa(NX,b); [pod_(x-.330,x+.330,.470,.575,.560,.830,KL,.060,PO,None,.020) for x in ((-.39,.39) if b else (0,))]
@mebel
def p_lozko1_l(): lozkoR('p-kratka-r')
@mebel
def p_lozko2_l(): lozkoR('p-kratka-r',.35)
@mebel
def p_pietrowe():   # łóżko piętrowe: cztery słupy, pełne deski w głowach i nogach, na górze barierka z wejściem, drabinka przy nogach
    X,Z=.500,1.000; a=.026
    for sx in (-1,1):
        for sz in (-1,1): pl(sx*X-a,sx*X+a,0,1.640,sz*Z-a,sz*Z+a,JE,.006)
    for y in (.180,1.080):
        for s in (-1,1): pl(s*X-.012,s*X+.012,y,y+.120,-Z+a-.006,Z-a+.006,JE)
        pl(-X+.010,X-.010,y+.020,y+.100,-Z+.010,Z-.010,JE)
        for z,h in ((Z,.420),(-Z,.300)): pl(-X+a-.006,X-a+.006,y+.030,y+.120+h,z-.012,z+.012,JE,.004)
        n=len(CZ); kapa('p-kratka-r' if y>1 else 'p-krata'); pod_(-.320,.320,.470,.575,.590,.860,KL,.060,PO,None,.020); CZ[n:]=[(np.array(c[0],float)*[.965,1,.985]+[0,y-.160,0],*c[1:]) for c in CZ[n:]]
    pl(-X-.010,-X+.010,1.510,1.590,-Z+.010,Z-.010,JE,.004); pl(X-.010,X+.010,1.510,1.590,-.420,Z-.010,JE,.004); pl(X-.014,X+.014,1.190,1.592,-.446,-.418,JE)
    for z in (-.900,-.500): rurka([(X+.130,0,z),(X+.026,1.140,z),(X+.026,1.500,z)],.024,JE,None,4,True,30)
    for i in range(4): y=.26+.27*i; x=X+.130-.104*y/1.140; pl(x-.013,x+.013,y-.013,y+.013,-.900,-.500,JE)
@tkane
@mebel
def p_sofa2(): _fotel(OS,2)
@tkane
@mebel
def p_sofa3(): _fotel(OL,3)
@tkane
@mebel
def p_sofa2_k(): _fotel2(AD,2)
@tkane
@mebel
def p_sofa3_k(): _fotel2(WI,3)
def _fotelR(n):   # fotel na rurce: po bokach dwie zamknięte ramy, na nich deseczki pod ręce, siedzisko i oparcie to dwie proste poduchy
    w=.290*n; r=.017
    for s in (-1,1):
        x=s*(w+.024); P=[(x,.020,.300),(x,.020,-.300),(x,.070,-.345),(x,.500,-.345),(x,.545,-.300),(x,.545,.250),(x,.500,.300),(x,.070,.345)]; rurka([*P,P[0],P[1]],r,CR,None,6,False,60); pl(x-.026,x+.026,.556,.580,-.300,.240,JE,.006)
    for y,z in ((.300,-.250),(.264,.180),(.430,.316)): rurka([(-w-.026,y,z),(w+.026,y,z)],.014,CR,None,6)
    pl(-w,w,.272,.290,-.300,.230,KL,0,PO)
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    for i in range(n):
        a,b=-w+.58*i+(.003 if i else 0),-w+.58*(i+1)-(.003 if i<n-1 else 0)
        pod_(a+.003,b-.003,0,.140,-.345,.260,RD,.030,None,t(.07,.300,-.010),.012); pod_(a,b,0,.125,-.060,.500,RD,.030,None,t(-1.30,.390,.180),.012)
@tkane
@mebel
def p_fotel_l(): _fotelR(1)
@tkane
@mebel
def p_sofa2_l(): _fotelR(2)
@tkane
@mebel
def p_sofa3_l(): _fotelR(3)
@tkane
@mebel
def p_sofa_luk():   # sofa do wykusza: cztery proste siedziska ustawione po łuku, spięte jednym czarnym cokołem
    R=2.30; A=[radians(q) for q in (-27,-9,9,27)]; c0=(0,-R+.42); q=lambda r,a:(c0[0]+r*sin(a),c0[1]+r*cos(a)); h=radians(9)-.0014
    def kaw(a,r0,r1,o=0): return [q(r0,a-h+o),q(r0,a+h-o),q(r1,a+h-o),q(r1,a-h+o)]
    pasek([(q(1.93,a)[0],.050,q(1.93,a)[1]) for a in np.linspace(-radians(35),radians(35),9)],.100,.50,KL,CZa,.004)
    for a in A:
        warstwy(kaw(a,1.60,2.23),[(.096,.004),(.104,0),(.270,0),(.282,.008)],WI,None,60)
        warstwy(kaw(a,1.565,2.06,.0035),[(.276,.018),(.300,0),(.385,0),(.420,.020),(.434,.090)],WI,None,85)
        K0=[kaw(a,r0,r1,.007) for r0,r1 in ((2.02,2.20),(2.00,2.215),(2.045,2.245),(2.08,2.250),(2.10,2.235))]; loft([(y,k) for y,k in zip((.278,.330,.700,.800,.822),K0)],WI,None,85)
@mebel
def p_nocna_l():   # biała skrzynka na dwóch giętych rurkach, szałwiowa szuflada, u góry jasny blat
    for s in (-1,1): rurka([(s*.165,.245,-.120),(s*.165,.014,-.140),(s*.165,.014,.140),(s*.165,.245,.120)],.013,CR,None,6,True,60)
    pl(-.215,.215,.240,.480,-.165,.175,KL,.008,PO); pl(-.222,.222,.476,.500,-.180,.180,JE,.005); pl(-.190,.190,.268,.452,-.180,-.160,KL,.006,SZ); mosiadz(0,.360,-.180,.018)
def _skrzL(W,y0,y1,D,pola,nogi=.12):   # skrzynia kompletu „Lakier i rurka”: biały korpus na rurkach, jasny blat, fronty (x0,x1,y0,y1,galka)
    for s in (-1,1): x=s*(W-.13); rurka([(x,y0+.02,-D+.06),(x,.015,-D+.035),(x,.015,D-.035),(x,y0+.02,D-.06)],.0145,CR,None,6,True,60)
    pl(-W,W,y0,y1,-D+.02,D,KL,.008,PO); pl(-W-.008,W+.008,y1-.004,y1+.022,-D,D+.004,JE,.005)
    for x0,x1,a,b,g in pola: pl(x0,x1,a,b,-D,-D+.03,KL,.006,SZ); g and mosiadz(*g,-D,.019)
@mebel
def p_komoda_l(): _skrzL(.60,.150,.700,.205,[(-.570,-.045,.180,.670,(-.105,.480)),(.015,.570,.435,.670,(.2925,.5525)),(.015,.570,.180,.410,(.2925,.295))])
@mebel
def p_szafa_l():   # z lewej wąskie drzwi z lustrem, z prawej szerokie szałwiowe
    _skrzL(.475,.130,2.060,.290,[(-.080,.450,.160,2.030,(-.025,1.080))]); pl(-.450,-.105,.160,2.030,-.290,-.260,KL,.006,PO); pl(-.425,-.130,.200,1.990,-.2935,-.288,'p-lustro',0)
@mebel
def p_biurko_l():   # biurko: płytka biała skrzynia z dwiema szufladami, po bokach dwie bramki z grubej rurki
    for s in (-1,1): x=s*.500; rurka([(x,.640,-.200),(x,.075,-.200),(x,.018,-.160),(x,.018,.160),(x,.075,.200),(x,.640,.200)],.018,CR,None,6,True,60)
    pl(-.545,.545,.600,.722,-.225,.240,KL,.008,PO); pl(-.555,.555,.718,.748,-.245,.244,JE,.005)
    for s in (-1,1): a,b=sorted((s*.012,s*.515)); pl(a,b,.620,.704,-.243,-.215,KL,.005,SZ); mosiadz(s*.262,.662,-.243)
def _stolR(o,y,d,r):   # stół na czterech grubych rurach pod białym blatem z jasnym obrzeżem
    plan(o,y-.017,.034,JE,None,.006); plan(odsun(o,.030),y+.002,.006,KL,KR,.002)
    rurka([(-d,y-.060,-d),(d,y-.060,-d),(d,y-.060,d),(-d,y-.060,d),(-d,y-.060,-d),(d,y-.060,-d)],.013,CR,None,5,False)
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*d,y-.028,sz*d),(sx*d*r,0,sz*d*r)],[.021,.017],CR,None,6)
@mebel
def p_stol4_l(): _stolR(obrys(.425,.425,.10),.745,.310,1.12)
@mebel
def p_stol_ok_l(): _stolR([(cos(a)*.55,sin(a)*.55) for a in np.arange(12)*pi/6+pi/12],.745,.320,1.15)
@mebel
def p_stolik_l(): _stolR([(a,b) for a,b in osm(.39)],.440,.235,1.10)
@tkane
@mebel
def p_puf_l():   # ławeczka na rurkach, dwie płaskie poduchy
    for s in (-1,1): x=s*.400; rurka([(x,.300,-.135),(x,.060,-.135),(x,.017,-.095),(x,.017,.095),(x,.060,.135),(x,.300,.135)],.0155,CR,None,6,True,60)
    pl(-.445,.445,.290,.325,-.180,.180,KL,.006,PO); [pod_(*sorted((s*.004,s*.435)),.320,.405,-.170,.170,RD,.035,None,None,.012) for s in (-1,1)]
@tkane
@mebel
def p_krzeslo_lg(): _krzeslo_l(NG)
@tkane
@mebel
def p_krzeslo_l(): _krzeslo_l(RD)
def _krzeslo_l(ob):   # krzesło na jednej giętej rurce, bez tylnych nóg
    for s in (-1,1): x=s*.192; rurka([(x,.800,.238),(x,.462,.170),(x,.428,.115),(x,.428,-.155),(x,.390,-.212),(x,.070,-.232),(x,.0165,-.190),(x,.0165,.170)],.0165,CR,None,6,True,60)
    rurka([(-.200,.0170,.165),(.200,.0170,.165)],.0165,CR,None,6); rurka([(-.19,.424,-.02),(.19,.424,-.02)],.012,CR,None,6)
    pod_(-.205,.205,.436,.496,-.235,.155,ob,.050,None,None,.010); t=lambda p:(p[0],.690+p[1],.212+.18*p[1]+p[2]); pod_(-.215,.215,-.034,.030,-.105,.105,ob,.045,None,lambda p:t((p[0],p[2],-p[1])),.008)
@mebel
def p_regal_l():   # pusty regał z ośmiu białych skrzynek w dwóch słupkach, jedna skrzynka ma szałwiowe drzwiczki
    W,D,g=.50,.165,.022; H=[.084,.424,.804,1.184,1.558]
    pl(-W+.03,W-.03,0,.092,-D+.03,D-.02,KL,0,CZa); klocek(-W+.011,W-.011,.089,1.565,D-.018,D-.006,KL,PO)
    for x in (-W,-g/2,W-g): pl(x,x+g,.078,1.574,-D,D,KL,0,PO)
    for y in H: pl(-W+.006,W-.006,y,y+g,-D+.004,D-.012,KL,0,PO)
    pl(.006,W-g+.004,.440,.809,-D-.006,-D+.014,KL,.005,SZ); mosiadz(.060,.621,-D-.006)
@mebel
def p_stolik_tv():   # stolik pod telewizor na czterech kółkach: dwa blaty na chromowanych rurkach
    for y in (.170,.560): pl(-.340,.340,y,y+.028,-.215,.215,JE,.006)
    for sx in (-1,1):
        for sz in (-1,1): x,z=sx*.300,sz*.175; rurka([(x,.055,z),(x,.570,z)],.0145,CR,None,6); toczone([(.014,-.014),(.030,-.011),(.030,.011),(.014,.014)],KL,CZa,8,mac=okrx(x,.030,z),kat=40)
@mebel
def p_tv_l():   # mały, turystyczny telewizor z czarnego plastiku: kanciasta skorupa, składany uchwyt i jedno chromowane pokrętło
    F=lambda p:(p[0],p[2],-p[1]); Z=lambda w,h,r,cx=0,cy=.190:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
    loft([(-.180,Z(.130,.100,.030)),(-.080,Z(.210,.145,.030)),(.160,Z(.225,.158,.030)),(.172,Z(.215,.148,.026)),(.172,Z(.206,.139,.024)),(.158,Z(.202,.135,.024))],KL,CZa,30,F)
    loft([(.154,Z(.142,.116,.036,-.052)),(.172,Z(.130,.104,.034,-.052)),(.178,Z(.070,.056,.02,-.052))],'p-ekran',None,75,F)
    pl(.106,.192,.066,.314,-.168,-.150,KL,.004,Q['szary2']); toczone([(.032,-.004),(.032,.012),(.026,.030),(0,.032)],CR,None,8,mac=okr(.149,.262,-.166),kat=50); [klocek(.122,.176,y,y+.012,-.176,-.166,KL,CZa) for y in (.090,.118,.146,.174)]
    pasek([(-.120,.335,.0),(-.105,.378,.0),(.105,.378,.0),(.120,.335,.0)],.016,.034,CR,None,.004); [pl(s*.150-.030,s*.150+.030,0,.040,-.110,.120,KL,.003,CZa) for s in (-1,1)]
def _komoda2(m):   # komoda do sypialni: z lewej drzwi, z prawej trzy szuflady; skośne nóżki i mosiężne uchwyty jak w długim meblu
    W=.600; z0,z1=-.200,.200; pl(-W-.006,W+.006,.700,.730,z0-.008,z1,m,.006); [bok(s*(W-.010),.180,.704,z0+.004,z1-.004,m) for s in (-1,1)]; bok(-.020,.190,.704,z0+.010,z1-.0145,m)
    pl(-W+.004,W-.004,.184,.204,z0+.006,z1-.006,m); klocek(-W+.006,W-.006,.190,.704,z1-.022,z1-.010,m); drzwi(-W+.012,-.022,.198,.700,z0+.008,m); uchwyt(-.080,.480,z0-.012,.120,True,*MB)
    for i in range(3): a=.198+i*.1673; drzwi(-.018,W-.012,a,a+.1673,z0+.008,m); uchwyt(.285,a+.084,z0-.012,.120,False,*MB)
    for x in (-.520,.520): [nozka(x,z,.200,np.sign(x)*.02,z*.10,.024,.015,OR) for z in (-.150,.150)]
@mebel
def p_komoda_h(): _komoda2(MA)
@mebel
def p_komoda_j(): _komoda2(JE)
def _biurko(m):   # biurko z długiego mebla, tam gdzie telewizor stoi osobno: z lewej dwie szuflady, z prawej nogi
    z0,z1=-.24,.24; pl(-.550,.550,.716,.748,z0-.006,z1,m,.007); bok(-.536,.344,.719,z0+.004,z1-.004,m); bok(-.150,.344,.719,z0+.006,z1-.006,m); bok(.536,.560,.719,z0+.004,z1-.004,m)
    pl(-.534,-.152,.352,.372,z0+.006,z1-.006,m); klocek(-.536,-.150,.36,.72,z1-.024,z1-.012,m); [drzwi(-.527,-.151,y,y+.175,z0+.011,m) for y in (.366,.541)]; [uchwyt(-.339,y+.0875,z0-.009,.110,False,*MB) for y in (.366,.541)]
    pl(-.148,.534,.612,.632,z0+.010,z1-.018,m); klocek(-.146,.534,.62,.72,z1-.024,z1-.012,m); drzwi(-.140,.527,.606,.716,z0+.008,m); uchwyt(.194,.660,z0-.012,.120,False,*MB)
    for x in (-.490,-.200): [nozka(x,z,.360,0,z*.10,.024,.015,OR) for z in (-.185,.185)]
    for z in (-.185,.185): nozka(.519,z,.600,0,z*.10,.024,.015,OR)
@mebel
def p_biurko_h(): _biurko(MA)
@mebel
def p_biurko_j(): _biurko(JE)
def _stol4(m):   # stół dla czterech osób: kwadratowy blat z jasnego forniru, cztery rozchylone nogi
    pl(-.425,.425,.718,.745,-.425,.425,m,.007)
    for s in (-1,1): pl(-.330,.330,.650,.722,s*.330-.011,s*.330+.011,m); pl(s*.330-.011,s*.330+.011,.6505,.7215,-.325,.325,m); [nozka(s*.325,z*.325,.700,s*.050,z*.050,.026,.016,m) for z in (-1,1)]
@mebel
def p_stol4(): _stol4(MA)
@mebel
def p_stol4_j(): _stol4(JE)
@mebel
def p_stolik_n():   # stolik w kształcie nerki na trzech cienkich nogach z mosiężnymi końcówkami
    O=ccw([(x*1.05,z*1.15+.03) for x,z in ((-.385,.02),(-.36,-.16),(-.24,-.275),(-.05,-.285),(.13,-.235),(.29,-.24),(.385,-.12),(.385,.06),(.29,.215),(.12,.235),(-.02,.185),(-.16,.23),(-.31,.20))])
    plan(O,.455,.030,JE,None,.007)
    for x,z in ((-.225,-.16),(.255,-.15),(.02,.15)): l=np.hypot(x,z); X,Z=x+x/l*.075,z+z/l*.075; toczone([(.040,.426),(.040,.446),(0,.446)],KL,CZa,8,x,z); rurka([(x,.440,z),(x+(X-x)*.85,.066,z+(Z-z)*.85)],[.017,.0125],KL,CZa,6); rurka([(x+(X-x)*.84,.070,z+(Z-z)*.84),(X,0,Z)],[.0145,.0135],*MB,6)
def _stolik_m(m):   # mały trójkątny stolik na trzech nogach, pod lampkę
    O=[(cos(a+d)*.262,sin(a+d)*.262) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3) for d in (-.30,.30)]; plan(O,.487,.026,m,None,.006); plan(odsun(O,.055),.200,.018,m,None,.004)
    for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3): c,s=cos(a),sin(a); nozka(c*.160,s*.160,.480,c*.050,s*.050,.023,.014,m)
@mebel
def p_stolik_m(): _stolik_m(MA)
@mebel
def p_stolik_m_j(): _stolik_m(JE)
@mebel
def p_lampa_p():   # lampa stojąca z półeczką: słupek z orzecha przechodzi przez ośmiokątny blat, u góry klosz z rodziny lamp
    warstwy(osm(.170),[(0,.004),(.008,0),(.026,.002),(.036,.016)],OR,None,30); rurka([(0,.030,0),(0,1.230,0)],.018,OR,None,6); warstwy(osm(.190),[(.560,.010),(.568,0),(.586,0),(.590,.004)],OR,None,30)
    toczone([(.026,1.215),(.026,1.235),(.050,1.250),(.050,1.268),(0,1.270)],*MB,8); klosz(0,0,1.262,.170,.300)
@mebel
def p_lampa_l():   # trzy kapturki w trzech barwach na jednej rurce, każdy patrzy w inną stronę
    warstwy(osm(.165),[(0,.004),(.008,0),(.022,.002),(.030,.014)],KL,None,30); CZ[-1]=(*CZ[-1][:5],CZa); rurka([(0,.02,0),(0,1.560,0)],.0150,CR,None,6); toczone([(.018,1.550),(.022,1.562),(.016,1.584),(0,1.586)],KL,CZa,6)
    for y,a,k in ((1.45,.5,'krem'),(1.22,2.6,'szalwia'),(.99,4.7,'musztarda2')):
        c,s=cos(a),sin(a); rurka([(0,y,0),(c*.075,y+.035,s*.075),(c*.116,y+.012,s*.116)],.0105,CR,None,5); q,w=cos(.62),sin(.62)
        def M(p,c=c,s=s,y=y,q=q,w=w): u=p[2]*q-p[1]*w; h=p[1]*q+p[2]*w; u+=.118; return (c*u+s*p[0],y+.004+h,s*u-c*p[0])
        toczone([(.088,-.150),(.097,-.138),(.084,-.075),(.046,-.004),(.022,.014),(0,.020)],KL,Q[k],8,mac=M,kat=50); toczone([(0,-.156),(.078,-.154),(.086,-.144)],SW,None,8,mac=M)
@wisi
@mebel
def p_wieszak_l():   # dwa druty, na nich pięć dużych kolorowych kul; pod spodem kule, u góry małe zaczepy
    for y in (.060,.230): rurka([(-.440,y,-.040),(.440,y,-.040)],.0115,CR,None,6)
    for s in (-1,1): pl(s*.300-.030,s*.300+.030,.025,.265,-.026,-.002,KL,.006,CZa); [klocek(s*.300-.012,s*.300+.012,y-.012,y+.012,-.046,-.020,KL,CZa) for y in (.060,.230)]
    for x,k in ((-.40,'granat'),(-.20,'krem'),(0,'musztarda2'),(.20,'cegla'),(.40,'szalwia')):
        rurka([(x,.232,-.044),(x,.060,-.050),(x,.028,-.080),(x,.050,-.125)],.0095,CR,None,5); toczone([(0,-.040),(.029,-.030),(.042,0),(.029,.030),(0,.040)],KL,Q[k],8,mac=przes(x,.064,-.135),kat=70)
@wisi
@mebel
def p_plaszcz():   # płaszcz na wieszaku z haka: szerokie ramiona, dwa rękawy, z przodu zapięcie; y=0 to hak
    n=len(CZ); R=[(-1.080,.215,.050),(-.700,.200,.052),(-.300,.195,.050),(-.120,.205,.046),(-.062,.150,.036),(-.030,.060,.028)]
    loft([(y,[(w,-d*.5),(w*.55,-d),(-w*.55,-d),(-w,-d*.5),(-w,d*.5),(-w*.6,d*.7),(w*.6,d*.7),(w,d*.5)][::-1]) for y,w,d in R],KL,Q['szary3'],60)
    for s in (-1,1): rurka([(s*.180,-.105,0),(s*.235,-.330,-.004),(s*.238,-.660,-.018)],[.050,.052,.046],KL,Q['szary3'],6,True,70)
    for s in (-1,1): przod([(s*.010,-.300),(s*.085,-.110),(s*.055,-.052),(s*.012,-.110)][::s],-.050,.018,KL,Q['szary3'],.004)
    for y in (-.38,-.54,-.70): toczone([(.015,-.004),(.015,.008),(0,.010)],KL,CZa,6,mac=okr(.012,y,-.052))
    rurka([(0,-.040,0),(0,.010,0),(0,.022,.014),(0,.006,.024)],.0065,CR,None,5); CZ[n:]=[(np.array(c[0],float)+[0,0,-.085],*c[1:]) for c in CZ[n:]]
def lisc(x,z,a,y0,h,w,wych,k,g=.011):   # gruby, mieczowaty liść: czworokątny przekrój, środek szerszy, koniec tępo ścięty; wych: ile odchyla się na zewnątrz
    c,s=cos(a),sin(a); R=[]
    for q,m in ((0,.60),(.35,1),(.78,.82),(1,.18)): r=wych*q*q; X,Z=x+c*r,z+s*r; R.append([(X-s*w*m*u+c*g*v*m,y0+h*q,Z+c*w*m*u+s*g*v*m) for u,v in ((-1,0),(0,-1),(1,0),(0,1))])
    loft3(R,KL,Q[k],50)
@mebel
def p_kwiat_s():   # sansewieria w białej donicy na drewnianym stojaku
    for sx in (-1,1):
        for sz in (-1,1): nozka(sx*.165,sz*.165,.440,sx*.035,sz*.035,.022,.015,OR)
    for s in (-1,1): pl(-.170,.170,.265,.305,s*.165-.011,s*.165+.011,OR); pl(s*.165-.011,s*.165+.011,.2655,.3045,-.165,.165,OR)
    pl(-.160,.160,.268,.290,-.160,.160,OR); toczone([(.105,.288),(.150,.300),(.172,.470),(.186,.476),(.186,.510),(.160,.512),(.154,.480),(0,.484)],KL,PO,8,kat=40)
    for i in range(9): a=i*2.4; r=.02+.085*i/8; lisc(cos(a)*r,sin(a)*r,a,.470,.70-.36*i/8+.05*(i%2),.036,.05+.09*i/8,('lisc3','lisc2','lisc3')[i%3])
@mebel
def p_kwiat():   # fikus w donicy z lastryka: trzy pędy i trzynaście grubych, ciemnych liści
    toczone([(.150,0),(.165,.012),(.215,.340),(.236,.346),(.236,.395),(.205,.397),(.198,.350),(0,.354)],'s-lastryko-prl',None,8,kat=38)
    for i in range(3):
        a=.6+i*2.1; c,s=cos(a),sin(a); H=1.22-.16*i; P=[(c*.03,.340,s*.03),(c*.07,H*.62,s*.07),(c*.10,H-.10,s*.10)]; rurka(P,[.020,.017,.012],KL,8,5)
        for j in range(6):
            q=.34+.132*j; y=.340+(H-.44)*q; b=a+2.4*j+i; x,z=c*(.03+.07*q),s*(.03+.07*q); g=.27-.02*j; el=.50+.10*j; u=np.array([cos(b)*cos(el),sin(el),sin(b)*cos(el)]); v=np.array([-sin(b),0,cos(b)]); n_=np.cross(u,v); n_=n_ if n_[1]>0 else -n_
            S0=np.array([x,y,z]); R=[[tuple(S0+u*g*t-np.array([0,.25*g*t*t,0])+v*w*o+n_*(.008*d-.020*abs(o)*(w/.085))) for o,d in ((-1,0),(0,-1),(1,0),(0,1))] for t,w in ((0,.014),(.28,.074),(.62,.094),(.90,.056),(1.06,.006))]; loft3(R,KL,Q[('lisc3','lisc2')[j%2]],60)
@mebel
def p_kwietnik():   # kwietnik z rurki: trzy doniczki na trzech wysokościach
    warstwy(osm(.190),[(0,.004),(.008,0),(.022,.002),(.030,.014)],KL,None,30); CZ[-1]=(*CZ[-1][:5],CZa); rurka([(0,.02,0),(0,1.000,0)],.0170,CR,None,6)
    for y,a,d,r,k in ((.30,2.7,.170,.100,'musztarda2'),(.62,-.35,.170,.096,'porcelana'),(1.000,0,0,.112,'cegla')):
        x,z_=cos(a)*d,sin(a)*d
        if d: rurka([(0,y-.012,0),(x,y-.012,z_)],.013,CR,None,5)
        toczone([(.074,-.020),(.074,.002),(0,.002)],CR,None,8,x,z_,y); toczone([(r*.70,0),(r*.95,.120),(r*1.06,.122),(r*1.06,.150),(r*.90,.151),(r*.86,.132),(0,.134)],KL,Q[k],8,x,z_,y,kat=40)
        for i in range(6): b=i*1.05+y*3; lisc(x+cos(b)*r*.35,z_+sin(b)*r*.35,b,y+.130,.150+.05*(i%2)-(.05 if y<.9 else 0),.030,.120,('lisc3','lisc2')[i%2],.009)
def _dywanik(k): _dywan(.35,.225,'p-dywanik-'+k)
@mebel
def p_dywanik_a(): _dywanik('a')
@mebel
def p_dywanik_b(): _dywanik('b')
@mebel
def p_dywanik_c(): _dywanik('c')
def _prysznic(v):   # płaski brodzik w rogu; bateria na ścianie z tyłu, w dwóch pozostałych bokach zasłonka z tej samej ceraty co nad wanną; ściany kafelkuje pokój
    w=.450; O=lambda o:[(-w+o,-w+o),(w-o,-w+o),(w-o,w-o),(-w+o,w-o)]; loft([(0,O(.010)),(.120,O(.010)),(.150,O(.002)),(.158,O(.010)),(.158,O(.050)),(.095,O(.075))],KL,LZ[v][1],40); toczone([(.040,.090),(.040,.099),(.022,.101),(0,.098)],CR,None,8,.0,.05)
    H=1.950; q=.425; rurka([(-w+.002,H,-q),(q-.060,H,-q),(q,H,-q+.060),(q,H,w-.002)],.0115,CR,None,6); toczone([(.030,-.002),(.030,.012),(.016,.014)],CR,None,8,mac=okrx(-w+.002,H,-q)); toczone([(.030,-.002),(.030,.012),(.016,.014)],CR,None,8,mac=lambda p:(q+p[0],H+p[2],w-.002-p[1]))
    def fala(P,n): # P: punkty prostej od–do (x,z), fałdy w poprzek
        A,B=np.array(P[0],float),np.array(P[1],float); d=(B-A)/np.linalg.norm(B-A); e=np.array([d[1],-d[0]]); m=n*4; f=lambda i,k:.020*np.sin(i/4*2*pi)*k; T_=[A+(B-A)*i/m for i in range(m+1)]
        loft3([[(*(T_[i]+e*(f(i,k)-.002))[:1],y,(T_[i]+e*(f(i,k)-.002))[1]) for i in range(m+1)]+[(*(T_[i]+e*(f(i,k)+.002))[:1],y,(T_[i]+e*(f(i,k)+.002))[1]) for i in range(m,-1,-1)] for y,k in ((.175,1.),(1.900,.8))],LZ[v][3],None,70)
        for i in range(n+1): p=T_[min(i*4,m)]+d*(.014 if i==0 else -.014 if i==n else 0); rurka([(p[0],H+.013,p[1]),(p[0]+e[0]*.016,H-.004,p[1]+e[1]*.016),(p[0],H-.062,p[1]),(p[0]-e[0]*.016,H-.004,p[1]-e[1]*.016),(p[0],H+.013,p[1]),(p[0]+e[0]*.016,H-.004,p[1]+e[1]*.016)],.0045,CR,None,4,False)
    fala([(-.415,-q),(-.060,-q)],4); fala([(q,-.340),(q,.400)],7)
    [rurka([(s*.055,1.020,w-.002),(s*.055,1.020,w-.062)],[.034,.022],CR,None,6) for s in (-1,1)]; mocuj(lambda:kran([(0,.004,-.010),(0,-.010,-.075),(0,-.034,-.092)],False),przes(0,1.020,w-.064))
    rurka([(0,1.030,w-.064),(0,2.050,w-.064),(0,2.095,w-.110),(0,2.080,w-.230)],.014,CR,None,6,True,60); toczone([(0,-.032),(.088,-.030),(.088,-.016),(.034,.004),(.024,.024)],CR,None,8,0,w-.232,2.070); rurka([(0,1.760,w-.002),(0,1.760,w-.064)],[.024,.016],CR,None,6)
def wanna(W,D,h=.555):   # wanna w obudowie z białych płytek, u dołu cofnięty czarny cokół; na brzegu przy odpływie kran
    PLT='s-plytki-prl'; U=1.2
    def plk(x0,x1,z0,z1,y0,y1,b=.075):
        V=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; F=[[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[3,7,6,2],[0,1,5,4]]; uv=[]
        for f in F: p=np.array([V[i] for i in f]); k=int(np.argmax(np.abs(np.cross(p[1]-p[0],p[2]-p[0])))); uv.append([((q[0]+W if k!=0 else q[2]+D)/U,(q[1]-b if k!=1 else q[2]+D)/U) for q in p])
        dodaj(V,F,PLT,uv,30,None)
    plk(-W,W,-D,-D+.03,.075,h-.03); plk(-W+.03,W-.03,D-.03,D,.075,h-.03); plk(-W,-W+.03,-D+.03,D,.075,h-.03); plk(W-.03,W,-D+.03,D,.075,h-.03)
    pl(-W+.02,W-.02,0,.08,-D+.03,D-.004,'s-lastryko-prl',.003); return plk
@mebel
def p_wanna_v():   # wanna apartamentu: szersza, w płytkach, z płytkowanym stopniem do wchodzenia
    W,D,h=.900,.525,.555; plk=wanna(W,D); ob=lambda w,d,r,cx=0:[(x+cx,z) for x,z in obrys(w,d,r)]
    a,b=W-.03,D-.03; loft([(h-.44,ob(a-.19,b-.14,.14)),(h-.20,ob(a-.10,b-.09,.14)),(h-.045,ob(a-.02,b-.02,.06)),(h-.040,ob(W+.012,D+.012,.03)),(h-.006,ob(W+.012,D+.012,.03)),(h,ob(W+.004,D+.004,.03)),(h+.001,ob(W-.140,D-.110,.16)),(h-.03,ob(W-.160,D-.128,.16)),(h-.27,ob(W-.200,D-.160,.17,-.012)),(h-.405,ob(W-.26,D-.21,.17,-.02))],KL,PO,50)
    toczone([(.030,0),(.030,.006),(0,.007)],CR,None,8,.50,0,h-.407)
    X=W-.055; yk=h+.085; [rurka([(X,h-.004,s*.050),(X,yk,s*.050)],[.025,.020],CR,None,6) for s in (-1,1)]
    mocuj(lambda:kran([(0,.004,-.008),(0,.018,-.170),(0,-.026,-.215)]),lambda p:(X+p[2],yk+p[1],-p[0]))
    plk(-.45,.45,-D-.300,-D+.004,0,.150,0); pl(-.458,.458,.148,.172,-D-.308,-D+.002,'s-lastryko-prl',.004)
# --- apartament VIP ---
@mebel
def p_vip_biurko():   # biurko z kompletu mahoniowego: dwa słupki szuflad z listewką, blat z wpuszczoną czarną skórą
    W=.850; z0,z1=-.400,.400; m=MA; pl(-W,W,.720,.752,z0,z1,m,.006); pl(-W+.090,W-.090,.7505,.756,z0+.080,z1-.080,KL,.001,CZa)
    for s in (-1,1):
        a,b=sorted((s*.400,s*(W-.030))); [bok(x,.180,.722,z0+.030,z1-.030,m) for x in (a+.010,b-.010)]; pl(a+.004,b-.004,.184,.204,z0+.034,z1-.034,m); klocek(a+.006,b-.006,.190,.722,z1-.050,z1-.038,m)
        for i in range(2): y=.200+i*.260; drzwi(a+.012,b-.012,y,y+.260,z0+.036,m,((a+b)/2,y+.130)); ramka(a+.050,b-.050,y+.034,y+.226,z0+.016,.022,.014)
        [nogat(x,z,.186,m,.026) for x in (a+.050,b-.050) for z in (-.320,.320)]
    pl(-.402,.402,.630,.722,z0+.034,z0+.054,m); pl(-.402,.402,.300,.722,z1-.060,z1-.042,m)
@tkane
@mebel
def p_fotel_b():   # fotel do biurka: kanciasta skórzana łupina na jednej nodze i krzyżak z czterech łap
    for i in range(4): a=pi/4+i*pi/2; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); deska([(.02,.060),(.270,.030),(.285,.058),(.05,.115),(.02,.115)],.048,CR,None,.006,M); toczone([(.020,0),(.022,.032),(0,.034)],KL,CZa,6,c*.262,s*.262)
    toczone([(.040,.085),(.040,.200),(.028,.205),(.028,.350),(.130,.365),(.130,.385),(0,.385)],CR,None,8,kat=40); pl(-.235,.235,.378,.402,-.225,.225,KL,.004,CZa); pod_(-.250,.250,.398,.505,-.255,.240,SK,.045,None,None,.014)
    t=lambda p:(p[0],.500+p[2],.235+.16*p[2]-p[1]); pod_(-.245,.245,-.045,.050,-.030,.470,SK,.045,None,t,.012); pasek([(0,.385,.200),(0,.400,.290),(0,.560,.325)],.080,.022,CR,None,.004)
    for s in (-1,1): bokd([(-.170,.390),(-.130,.390),(-.120,.640),(.120,.640),(.150,.390),(.190,.390),(.165,.675),(-.165,.675)][::-1],s*.275,.026,KL,CZa,.005); pl(*sorted((s*.225,s*.265)),.384,.400,-.160,-.130,KL,0,CZa); pl(*sorted((s*.225,s*.265)),.384,.400,.150,.180,KL,0,CZa)
@mebel
def p_taboret_f():   # ławeczka do fortepianu: czarna, z siedziskiem ze skaju
    pl(-.300,.300,.400,.440,-.175,.175,KL,.005,CZa); pod_(-.285,.285,.436,.485,-.160,.160,SK,.030,None,None,.010); [nozka(sx*.260,sz*.135,.405,sx*.015,sz*.010,.026,.017,KL,0,CZa) for sx in (-1,1) for sz in (-1,1)]
@mebel
def p_fortepian():   # jeden fortepian w całym hotelu: skrzydło z wcięciem w prawym boku, uniesiona klapa, klawisze i szpary między nimi na teksturze
    P=ccw([(-.74,-.50),(.74,-.50),(.74,-.10),(.66,.16),(.44,.37),(.27,.62),(.10,.82),(-.14,.88),(-.46,.86),(-.74,.62)]); cz=CZa
    loft([(.490,odsun(P,.040)),(.525,P),(.780,P),(.780,odsun(P,.045)),(.700,odsun(P,.050))],KL,cz,40); plan(odsun(P,.047),.698,.016,'p-orzech-c',None,0)
    pl(-.700,.700,.500,.640,-.885,-.480,KL,.010,cz)
    for s in (-1,1): bokd([(-.900,.560),(-.900,.690),(-.790,.720),(-.680,.835),(-.470,.835),(-.470,.560)],s*.706,.086,KL,cz,.010,30)
    klocek(-.655,.655,.636,.688,-.865,-.600,'b2-klawisze'); V,F,mt,_,kt,kl=CZ[-1]; CZ[-1]=(V,F,mt,[[((V[v][0]+.655)/.655+(V[v][2]*1.0 if np.ptp([V[k][0] for k in f])<1e-6 else 0),(V[v][2]+V[v][1])/.655) for v in f] for f in F],kt,kl)
    for i in range(9):
        if i%7 not in(2,6): x=-.655+.131*(i+1); klocek(x-.030,x+.030,.684,.716,-.770,-.606,KL,cz)
    bokd([(-.612,.640),(-.590,.800),(-.560,.835),(-.470,.835),(-.470,.640)],0,1.330,KL,cz,.008,30)
    M=lambda p:(p[0],.822+p[1],-.430+p[2]+.38*p[1]); przes_=len(CZ); klocek(-.360,.360,0,.190,-.012,.012,KL,cz,M); pl(-.370,.370,.815,.842,-.500,-.400,KL,0,cz)
    L=[(-.750,-.42),(.750,-.42)]+[(x*1.016,z*1.012) for x,z in P if z>-.3]; an=radians(-20); L=ccw(L); hx=-.750; R=lambda p:(hx+(p[0]-hx)*cos(-an)-p[1]*sin(-an),.792+(p[0]-hx)*sin(-an)+p[1]*cos(-an),p[2]); plan(L,.012,.026,KL,cz,.006); c=CZ.pop(); CZ.append((np.array([R(v) for v in c[0]]),*c[1:]))
    rurka([(.640,.700,.02),(.555,1.274,.02)],[.017,.014],KL,cz,5)
    for x,z in ((-.58,-.40),(.58,-.40),(-.24,.58)): rurka([(x,.505,z),(x,.400,z),(x,.075,z)],[.066,.052,.030],KL,cz,4,True,30); toczone([(.030,0),(.034,.040),(.026,.085),(0,.086)],*MB,8,x,z)
    pl(-.120,.120,.090,.160,-.440,-.360,KL,.005,cz); [rurka([(s*.090,.510,-.380),(s*.070,.150,-.400)],.016,KL,cz,4) for s in (-1,1)]; [klocek(x-.022,x+.022,.105,.122,-.545,-.430,*MB) for x in (-.060,.060)]
@mebel
def p_luneta():   # luneta przy oknie: gruby, dwustopniowy tubus na kabłąku i trzy drewniane nogi
    for i in range(3): a=pi/2+i*2*pi/3; c,s=cos(a),sin(a); rurka([(c*.045,1.035,s*.045),(c*.330,0,s*.330)],[.026,.020],OR,None,4,True,30); rurka([(0,.440,0),(c*.212,.440,s*.212)],.013,KL,CZa,4)
    toczone([(.060,.990),(.082,1.000),(.082,1.040),(.030,1.055),(.030,1.150),(0,1.150)],KL,CZa,8,kat=40); pl(-.105,.105,1.110,1.135,-.022,.022,KL,.004,CZa); [pl(s*.105-.011,s*.105+.011,1.120,1.300,-.026,.026,KL,.004,CZa) for s in (-1,1)]
    rurka([(-.108,1.255,0),(.108,1.255,0)],.017,CR,None,6)
    an=.26; c,s=cos(an),sin(an); F=lambda p:(p[0],1.255+p[2]*c+p[1]*s,-p[1]*c+p[2]*s); T_=lambda P,m,k=None:toczone(P,m,k,8,mac=F,kat=40)
    T_([(.046,-.300),(.070,-.280),(.076,.300),(.090,.310),(.096,.500),(.084,.502),(.084,.440),(0,.440)],KL,PO); T_([(.080,-.060),(.0945,-.050),(.0945,.050),(.080,.060)],*MB); T_([(.024,-.390),(.040,-.386),(.036,-.290),(0,-.288)],KL,CZa)
# --- rzeczy gości: każda osobno ---
@mebel
def p_walizka(): _walizka(SK)
def _walizka(SK,kol=None):   # fibrowa walizka z lat 70.: prosty kanciasty prostopadłościan, metalowe naroża, dwa zamki i rączka; stoi na boku
    pl(-.340,.340,.012,.470,-.095,.095,SK,.010,kol); pl(-.346,.346,.006,.477,-.007,.007,KL,0,CZa)
    for sx in (-1,1):
        for y0,y1 in ((.001,.064),(.418,.483)): a,b=sorted((sx*.282,sx*.351)); pl(a,b,y0,y1,-.100,.100,CR,.005)
        pl(sx*.190-.030,sx*.190+.030,.440,.488,-.030,.030,CR,.004); None
    pasek([(-.085,.468,0),(-.075,.515,0),(.075,.515,0),(.085,.468,0)],.020,.028,KL,CZa,.005)
@mebel
def p_walizka_o():   # ta sama walizka otwarta i pusta; leży, wieko odchylone
    O=[(-.340,-.230),(.340,-.230),(.340,.230),(-.340,.230)]; O=ccw(O)
    sk=lambda M:loft([(0,odsun(O,.004)),(.008,O),(.095,O),(.095,odsun(O,.014)),(.014,odsun(O,.016))],SK,None,30,M)
    sk(lambda p:p); a=radians(104); c,s=cos(a),sin(a)
    sk(lambda p:(-p[0],.098+(.230-p[2])*s+(.095-p[1])*c,.232-(.230-p[2])*c+(.095-p[1])*s))
    n=len(CZ); klocek(-.322,.322,.010,.018,-.212,.212,KL,Q['piasek2'])
    for sx in (-1,1): pl(sx*.190-.030,sx*.190+.030,.060,.100,-.238,-.222,CR,.004); pl(sx*.200-.025,sx*.200+.025,.086,.112,.222,.240,CR,.003)
    pasek([(-.085,.050,-.222),(-.075,.050,-.268),(.075,.050,-.268),(.085,.050,-.222)],.026,.018,KL,CZa,.004)
def _ubr(k,w,d,h): warstwy(obrys(w,d,.018),[(0,.010),(.010,0),(h-.012,0),(h,.014)],KL,Q[k],70)
@mebel
def p_ubranie_a(): _ubr('granat',.125,.155,.060)
@mebel
def p_ubranie_b(): _ubr('krem',.115,.150,.045)
@mebel
def p_ubranie_c(): _ubr('szalwia2',.120,.145,.055)
@mebel
def p_okulary():   # okulary w grubych czarnych oprawkach, złożone na stole
    for s in (-1,1): rurka([(s*.036+a*.028,.022+b*.020,-.030) for a,b in [(cos(q),sin(q)) for q in np.arange(8)*pi/4+pi/8]+[(cos(pi/8),sin(pi/8)),(cos(3*pi/8),sin(3*pi/8))]],.0048,KL,CZa,4,False); rurka([(s*.066,.030,-.030),(s*.066,.030,.060),(s*.064,.004,.095)],.0045,KL,CZa,4)
    rurka([(-.010,.026,-.030),(.010,.026,-.030)],.0045,KL,CZa,4)
@mebel
def p_termos():   # termos w dwa pasy
    toczone([(.044,0),(.048,.008),(.048,.215),(.036,.238),(.036,.285),(0,.287)],KL,Q['bordo'],8,kat=40); [toczone([(.047,y),(.0510,y+.003),(.0510,y+.024),(.047,y+.027)],KL,KR,8) for y in (.055,.150)]; toczone([(.0355,.236),(.040,.240),(.040,.282),(.034,.290),(0,.291)],CR,None,8)
@mebel
def p_kubek(): toczone([(.032,0),(.038,.006),(.040,.080),(.034,.080),(.032,.052),(0,.052)],KL,KR,8); toczone([(.0335,.050),(.0335,.064),(0,.0645)],KL,Q['cegla2'],8); pasek([(.036,.064,0),(.062,.060,0),(.062,.026,0),(.036,.020,0)],.012,.012,KL,KR,.003)
@mebel
def p_pocztowki():   # plik kartek z widokiem na wierzchu
    pl(-.074,.074,0,.010,-.052,.052,KL,0,Q['papier']); a=.22; c,s=cos(a),sin(a); mocuj(lambda:klocek(-.074,.074,.0095,.0135,-.052,.052,KL,Q['papier']),lambda p:(p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c)); mocuj(lambda:klocek(-.066,.066,.0120,.0170,-.044,.044,'p-obraz'),lambda p:(p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c))
@mebel
def p_mis():   # siedzący miś z dużą głową: kilka kanciastych brył, jedno ucho niżej
    k=Q['miod']; b=Q['piasek2']; B=lambda x,y,z,rx,ry,rz,c:toczone([(0,-1),(.72,-.70),(1,0),(.72,.70),(0,1)],KL,c,8,mac=lambda p:(x+p[0]*rx,y+p[1]*ry,z+p[2]*rz),kat=80)
    toczone([(.055,0),(.085,.020),(.088,.075),(.060,.140),(0,.150)],KL,k,8,kat=75); B(0,.205,-.005,.086,.076,.080,k); B(0,.186,-.074,.036,.028,.030,b); B(0,.199,-.104,.013,.010,.009,CZa); [B(s*.036,.226,-.068,.0105,.0105,.010,CZa) for s in (-1,1)]
    B(-.064,.272,0,.032,.032,.018,k); B(.080,.250,0,.032,.026,.018,k)
    for s in (-1,1): rurka([(s*.052,.032,-.030),(s*.088,.038,-.140)],[.036,.031],KL,k,6,True,80); toczone([(.022,-.004),(.022,.004),(0,.006)],KL,b,8,mac=okr(s*.088,.040,-.140)); rurka([(s*.055,.125,-.005),(s*.104,.060,-.055)],[.028,.022],KL,k,6,True,80)
@mebel
def p_gitara():   # gitara; stoi prosto, plecami w +x, żeby dało się ją naprawdę oprzeć o ścianę albo mebel
    n=len(CZ); O=[(-.080,0),(.080,0),(.170,.060),(.185,.150),(.112,.265),(.130,.350),(.085,.430),(-.085,.430),(-.130,.350),(-.112,.265),(-.185,.150),(-.170,.060)]
    deska(O,.090,CY,None,.007,None,30); toczone([(.050,.0445),(.050,.0475),(0,.0475)],KL,CZa,8,mac=lambda p:(p[0],.275+p[2],-p[1])); klocek(-.055,.055,.105,.125,-.056,-.044,OC)
    pl(-.026,.026,.300,.780,-.060,-.036,OC); przod([(-.024,.765),(.024,.765),(.042,.800),(.036,.905),(-.036,.905),(-.042,.800)],-.048,.022,CY,None,.004); klocek(-.018,.018,.118,.790,-.064,-.0595,CR)
    for s in (-1,1): [klocek(*sorted((s*.034,s*.062)),y,y+.016,-.056,-.042,CR) for y in (.810,.840,.870)]
    CZ[n:]=[(np.array([(q[2],q[1],-q[0]) for q in np.asarray(c[0],float)]),*c[1:]) for c in CZ[n:]]
for v_ in 'bsnp':   # ten sam model w czterech wariantach; bez dopisku: biały
    for n_,f_,w_ in (('wanna',_wanna,0),('umywalka',_umywalka,1),('wc',_wc,0),('zaslonka',_zaslonka,1),('wannal',_wannal,0),('zaslonkad',_zaslonkad,1),('zaslonkan',_zaslonkan,1),('zaslonkal',_zaslonkal,1),('recznik',_recznik,1),('prysznic',_prysznic,0)):
        def f(f_=f_,v_=v_): f_(v_)
        f.__name__='p_'+n_+('' if v_=='b' else '_'+v_)
        if w_: f.wisi=1
        mebel(f)
@mebel
def p_dywanik_p(): _dywanik('p')

# ---------- HOL I RECEPCJA (2026-12-27): fornir z orzecha, ścięte rogi zamiast łuków, bordowy blat; wszystkie części lady mają ten sam przekrój ----------
LB=Q['bordo']
def po_torze(P,prof,mat,kolor=None,skos=True):   # przekrój [(odsunięcie do środka, y)] prowadzony po łamanej [(x,z)], w narożach ścięty pod kątem; końce proste
    P=[np.array(p,float) for p in P]; d=[(b-a)/np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; N=[np.array([-q[1],q[0]]) for q in d]; m=len(prof); V=[]; F=[]
    for i,p in enumerate(P):
        if i in(0,len(P)-1): n=N[min(i,len(N)-1)]
        else: n=N[i-1]+N[i]; n=n/(1+N[i-1]@N[i])
        V+=[(p[0]+n[0]*o,y,p[1]+n[1]*o) for o,y in prof]
    for i in range(len(P)-1): F+=[[i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j] for j in range(m)]
    F+=[list(range(m))[::-1],[(len(P)-1)*m+j for j in range(m)]]; V=np.array(V)
    vol=0
    for f in F:
        for a in range(1,len(f)-1): vol+=np.dot(V[f[0]],np.cross(V[f[a]],V[f[a+1]]))
    dodaj(V,F if vol>0 else [f[::-1] for f in F],mat,None,30,kolor)
def _lada(P,pola,fr=OR,ko=OC,bl=None):   # lada po łamanej P (lico, z lewej na prawą patrząc od gościa); pola: ile równych tafli forniru na każdym odcinku
    po_torze(P,[(.060,0),(.360,0),(.360,.1115),(.060,.1115)],KL,CZa)                          # cofnięty, czarny cokół
    po_torze(P,[(.016,.110),(.396,.110),(.396,1.050),(.016,1.050)],ko)                       # ciemny korpus, widać go tylko w szczelinach
    po_torze(P,[(-.032,1.056),(-.020,1.044),(.425,1.044),(.425,1.112),(-.020,1.112),(-.032,1.100)][::-1],KL,LB if bl is None else bl)   # gruby bordowy blat
    P=[np.array(p,float) for p in P]
    for a,b,n in zip(P,P[1:],pola):
        L=np.linalg.norm(b-a); d=(b-a)/L; q=np.array([-d[1],d[0]])
        for i in range(n):
            u,v=L*i/n+.007,L*(i+1)/n-.007; k=len(CZ); drzwi(u-.004,v+.004,.131,1.019,.016,fr); CZ[k:]=[(np.array([(a[0]+d[0]*w[0]+q[0]*w[2],w[1],a[1]+d[1]*w[0]+q[1]*w[2]) for w in np.asarray(c[0],float)]),*c[1:]) for c in CZ[k:]]
@mebel
def p_lada_r(): _lada([(-.95,-.20),(.95,-.20)],(4,))   # prosty odcinek 1,90 m; ten sam przy recepcji, w szatni i w wymianie walut
@mebel
def p_lada_k(): _lada([(-.50,-.20),(.50,-.20)],(2,))   # krótki odcinek 1,00 m
@mebel
def p_lada_n(): _lada([(-.275,.275),(-.275,.085),(.085,-.275),(.275,-.275)],(1,1,1))   # ścięty narożnik; lico zewnętrzne z lewej i z przodu, ramiona po 0,55 m
@mebel
def p_lada_b():   # bramka dla obsługi: podnoszony blat na zawiasach i niskie drzwiczki
    klocek(-.447,.447,1.050,1.108,-.226,.220,KL,LB); pl(-.440,.440,.150,1.000,-.176,-.140,OC); [drzwi(x,y,.146,1.004,-.176,OR) for x,y in ((-.442,0),(0,.442))]; mosiadz(.375,.900,-.196)
    for s in (-1,1): pl(*sorted((s*.375,s*.435)),.040,1.052,-.142,-.100,OC); pl(*sorted((s*.375,s*.435)),0,.046,-.146,-.096,KL,.003,CZa)
@mebel
def p_pulpit_r():   # stanowisko recepcjonisty za ladą: blat na wysokości siedzącego, z obu stron po trzy szuflady
    pl(-.948,.948,.722,.758,-.260,.260,OR,.007); klocek(-.930,.930,.300,.726,-.246,-.228,OC)
    for s in (-1,1):
        a,b=sorted((s*.500,s*.940)); pl(a,b,.070,.724,-.232,.236,OC); pl(a+.02,b-.02,0,.074,-.210,.205,KL,0,CZa)
        for y in (.090,.300,.510): k=len(CZ); drzwi(-b,-a,y,y+.205,-.234,OR,(-(a+b)/2,y+.140)); CZ[k:]=[(np.array([(-w[0],w[1],-w[2]) for w in np.asarray(c[0],float)]),*c[1:]) for c in CZ[k:]]
@mebel
def p_szafka_r():   # niska szafa za ladą, pod kluczami: czworo drzwi, bordowy blat jak na ladzie
    pl(-1.06,1.06,0,.085,-.120,.150,KL,.003,CZa); klocek(-1.10,1.10,.075,.800,-.158,.176,OC); pl(-1.120,1.120,.796,.848,-.186,.182,KL,.008,LB)
    for i in range(4): x=-1.10+.55*i; drzwi(x,x+.55,.082,.794,-.158,OR,(x+(.50 if i%2==0 else .05),.700))
KLU=(10,5,.216,.236)   # tablica kluczy: kolumny, rzędy, szerokość i wysokość przegródki
@wisi
@mebel
def p_tablica_k():   # prostokątna ścianka z przegródkami na klucze i listy; pusta, y=0 to dół
    n,m,a,b=KLU; W=n*a/2; H=m*b; g=.018
    klocek(-W,W,.030,.030+H,-.030,-.004,OC); pl(-W-.040,W+.040,0,.036,-.190,-.002,OR,.006); pl(-W-.040,W+.040,H+.024,H+.064,-.190,-.002,OR,.006)
    for s in (-1,1): pl(*sorted((s*(W-.004),s*(W+.034))),.030,H+.030,-.184,-.003,OR,.005)
    for j in range(1,m): klocek(-W,W,.030+j*b-g/2,.030+j*b+g/2,-.170,-.026,OR)
    for i in range(1,n):
        for j in range(m): klocek(-W+i*a-g/2,-W+i*a+g/2,.030+j*b+(g/2-.003 if j else .001),.030+(j+1)*b-(g/2-.003 if j<m-1 else .001),-.166,-.026,OR)
def _klucz(k):   # hotelowy klucz na haczyku: ciężka drewniana gruszka z mosiężną obrączką; y=0 to dół przegródki, tył haczyka przy plecach
    rurka([(0,.186,-.004),(0,.190,-.050),(0,.204,-.054)],.0065,*MB,5); rurka([(0,.194,-.040),(.014,.172,-.042),(0,.150,-.040),(-.014,.172,-.042),(0,.194,-.040)],.0040,*MB,4,False)
    toczone([(.016,.026),(.031,.034),(.038,.056),(.034,.088),(.021,.128),(.015,.150),(0,.156)],KL,k,8,0,-.044,kat=60); toczone([(.0385,.0495),(.0410,.0520),(.0405,.0660),(.0365,.0680)],*MB,8,0,-.044)
@wisi
@mebel
def p_klucz(): _klucz(Q['bordo'])
@wisi
@mebel
def p_klucz_g(): _klucz(Q['granat'])
# listy: pojedyncze koperty, dolna krawędź w x=0; stawia je i pochyla układ (oparte_listy w hol-nugis/uklad.py), więc każdy leży inaczej
@mebel
def p_list_a(): klocek(0,.010,0,.115,-.066,.066,KL,KR)
@mebel
def p_list_b(): klocek(0,.012,0,.090,-.062,.062,KL,Q['papier'])
@mebel
def p_list_c(): klocek(0,.012,0,.165,-.066,.066,KL,Q['piasek2'] if 'piasek2' in Q else Q['papier'])   # duża koperta z szarego papieru
@mebel
def p_ksiega():   # otwarta księga gości
    for s in (-1,1):
        pl(*sorted((s*.006,s*.250)),0,.012,-.165,.165,KL,0,LB); loft([(.010,ccw([(s*.004,-.150),(s*.238,-.150),(s*.238,.150),(s*.004,.150)])),(.040 if s<0 else .032,ccw([(s*.004,-.150),(s*.226,-.150),(s*.226,.150),(s*.004,.150)]))],KL,KR,30)
        for i in range(5): y=.040 if s<0 else .032; w=(.17,.15,.18,.12,.16)[i]; klocek(*sorted((s*.03 if s>0 else s*.21,(s*.03 if s>0 else s*.21)+(w if s<0 else w))),y-.001,y+.0030,.105-.048*i-.006,.105-.048*i+.006,KL,Q['szary2'])
    klocek(-.0055,.0055,0,.026,-.163,.163,KL,LB)
@mebel
def p_dlugopis(): rurka([(-.070,.008,0),(.052,.008,0),(.070,.007,0)],[.0078,.0078,.003],KL,Q['granat'],5); klocek(-.066,-.020,.0140,.0190,-.003,.003,CR)
@mebel
def p_dzwonek_r():   # dzwonek na ladę: czarna podstawka i mosiężna czasza z ośmiu ścianek
    warstwy(osm(.058),[(0,.004),(.006,0),(.016,.004)],KL,CZa,30); toczone([(.050,.014),(.053,.022),(.046,.046),(.026,.062),(0,.066)],*MB,8,kat=70); toczone([(.008,.060),(.008,.074),(.014,.078),(0,.082)],CR,None,6)
@mebel
def p_wozek_b():   # wózek bagażowy z rurek: platforma z gumowym odbojem, dwa pałąki o ściętych rogach, u góry drążek na wieszaki
    O=[(-.29,-.44),(-.21,-.52),(.21,-.52),(.29,-.44),(.29,.44),(.21,.52),(-.21,.52),(-.29,.44)]; plan(O,.186,.050,KL,CZa,.008); plan(odsun(ccw(O),.030),.214,.016,KL,LB,.005)
    for sx in (-1,1):
        for sz in (-1,1): x,z=sx*.200,sz*.385; toczone([(.034,-.020),(.062,-.013),(.062,.013),(.034,.020)],KL,CZa,8,mac=lambda p:(x+p[1],.062-p[0],z+p[2])); [pl(x+q*.0220-.004,x+q*.0220+.004,.050,.168,z-.018,z+.018,CR) for q in (-1,1)]
    for sz in (-1,1): z=sz*.42; rurka([(-.235,.205,z),(-.235,1.500,z),(-.120,1.660,z),(.120,1.660,z),(.235,1.500,z),(.235,.205,z)],.0190,CR,None,6,True,70)
    rurka([(0,1.662,-.42),(0,1.662,.42)],.0165,CR,None,6); rurka([(-.235,.760,-.42),(-.235,.760,.42)],.0145,CR,None,6)
@tkane
@mebel
def p_walizka_g(): _walizka(KL,Q['granat'])
@tkane
@mebel
def p_walizka_m(): n=len(CZ); _walizka(KL,Q['piasek2']); CZ[n:]=[(np.asarray(c[0],float)*[.78,.80,.86],*c[1:]) for c in CZ[n:]]   # mniejsza, z jasnej fibry
@mebel
def p_kosz_h():   # kosz do holu: ośmiokątna, bordowa tuba zwężana ku dołowi, stalowy kołnierz i prawdziwy otwór
    loft([(0,osm(.115)),(.030,osm(.125)),(.030,osm(.112)),(.050,osm(.112)),(.050,osm(.128)),(.560,osm(.158)),(.560,osm(.146)),(.300,osm(.128))],KL,LB,30); loft([(.545,osm(.166)),(.556,osm(.170)),(.590,osm(.170)),(.600,osm(.164)),(.600,osm(.138)),(.545,osm(.138)),(.545,osm(.166))],CR,None,30,None,False,False)
@mebel
def p_stojak_g():   # stojak na gazety: dwa proste boki z orzecha i cztery pochylone półki, każda z listwą
    for s in (-1,1): bokd([(-.200,0),(-.120,0),(-.105,.060),(.105,.060),(.120,0),(.200,0),(.200,1.300),(.080,1.300),(-.200,.260)],s*.400,.030,OR,None,.006)
    klocek(-.388,.388,.080,1.280,.170,.186,OC)
    for i in range(4):
        y=.130+i*.280; z=-.150+i*.070; T=lambda p,y=y,z=z:(p[0],y+p[1]*cos(.32)-p[2]*sin(.32)*0,z+p[2]+p[1]*sin(.32)); klocek(-.389,.389,0,.018,-.012,.190-z-.012,OR,None,lambda p,y=y,z=z:(p[0],y+p[1],z+p[2])); klocek(-.388,.388,.004,.062,-.020,-.002,OR,None,lambda p,y=y,z=z:(p[0],y+p[1],z+p[2]))
def _gazeta(k,o):   # złożona gazeta: pole tytułu, zdjęcie i dwie łamy druku, bez liter; stoi pionowo, przodem w −x, żeby dało się ją przechylić i naprawdę oprzeć (piąta liczba w układzie)
    n=len(CZ); pl(-.140,.140,0,.300,-.008,.008,KL,.003,KR); klocek(-.120,.120,.244,.280,-.0112,-.006,KL,k); klocek(*((-.120,.004) if o else (-.004,.120)),.110,.226,-.0112,-.006,KL,Q['szary2'])
    for i in range(4): klocek(*((.022,.120) if o else (-.120,-.022)),.208-.030*i,.222-.030*i,-.0106,-.006,KL,Q['szary1'])
    for i in range(3): klocek(-.120,.120 if i<2 else .050,.076-.028*i,.090-.028*i,-.0106,-.006,KL,Q['szary1'])
    CZ[n:]=[(np.array([(q[2],q[1],-q[0]) for q in np.asarray(c[0],float)]),*c[1:]) for c in CZ[n:]]
@mebel
def p_gazeta_a(): _gazeta(CZa,1)
@mebel
def p_gazeta_b(): _gazeta(LB,0)
@mebel
def p_gazeta_c(): _gazeta(Q['granat'],1)
@wisi
@mebel
def p_tablica_h():   # tablica informacyjna: rama z orzecha, granatowe pole i wsuwane listewki, z lewej piętro, z prawej opis
    import B2; O=[(-.420,0),(.420,0),(.420,.980),(-.420,.980)]; B2.ramka(ccw(O),.046,-.002,.036,OR,None,None,Q['granat'])
    klocek(-.330,.330,.846,.906,-.0235,-.012,KL,KR)
    for i,l in enumerate((.42,.30,.47,.36,.26,.44,.33)): y=.755-.105*i; klocek(.245,.330,y-.026,y+.026,-.0235,-.012,KL,Q['musztarda']); klocek(.200-l,.200,y-.020,y+.020,-.0225,-.012,KL,KR)
@mebel
def p_budka():   # budka telefoniczna w holu: plecy i boki z orzecha, w bokach szyby, półka na aparat, pod dachem lampa
    pl(-.470,.470,0,.070,-.420,.440,KL,.006,CZa); klocek(-.440,.440,.066,2.110,.390,.430,OR)
    for s in (-1,1):
        pl(*sorted((s*.420,s*.460)),.066,1.040,-.400,.392,OR,.005); pl(*sorted((s*.421,s*.459)),1.900,2.104,-.399,.391,OR); [pl(*sorted((s*.4215,s*.4585)),1.0385,1.9015,a,b,OR) for a,b in ((-.398,-.330),(.322,.390))]; klocek(*sorted((s*.435,s*.445)),1.034,1.906,-.334,.326,SY)
    pl(-.480,.480,2.100,2.190,-.440,.445,OR,.014); klocek(-.300,.300,2.076,2.104,-.200,.200,SW); pl(-.422,.422,.960,.996,.060,.394,OR,.006); klocek(-.422,.422,.860,.964,.340,.392,OC)
    pl(-.330,.330,1.180,1.980,.366,.394,KL,.006,KR)
def skala(f,k,kz=None): n=len(CZ); f(); CZ[n:]=[(np.asarray(c[0],float)*[k,k,kz or k],*c[1:]) for c in CZ[n:]]
@wisi
@mebel
def p_zegar_d(): skala(p_zegar_h,2.70,1.7)   # ten sam zegar, duży, nad recepcję
@wisi
@mebel
def p_plafon_d(): skala(p_plafon,1.90)   # ten sam plafon, duży, do holu na dwa piętra
@wisi
@mebel
def p_kinkiet_d(): skala(p_kinkiet,2.10)   # ten sam kinkiet, duży, na pilastry
@tkane
@mebel
def p_fotel2_g(): _fotel2(NG)
@tkane
@mebel
def p_sofa2_g(): _fotel2(NG,2)
@mebel
def p_lawa_o(): _lawa(OR)
# ---------- PARTER: szatnia, kiosk, biura, bar, kawiarnia, fryzjer, kuchnia (2026-12-28). Każdy mebel pusty, zawartość osobno ----------
K_=lambda n:Q[n]
@mebel
def p_lada_s():   # pod okienkiem szatni: niska półka z przegródkami na torby i parasole, otwarta od strony obsługi
    W=.66; pl(-W+.03,W-.03,0,.068,-.150,.165,KL,0,CZa); klocek(-W+.010,W-.010,.074,.885,.176,.190,OC)
    for s in (-1,1): bok(s*(W-.011),.054,.884,-.190,.196,OR,.022)
    for y in (.062,.470): pl(-W+.015,W-.015,y+.002,y+.024,-.186,.180,OR)
    pl(-W-.010,W+.010,.880,.912,-.200,.200,OR,.006); [bok(x,.084,.473,-.180,.182,OR,.020) for x in (-.215,.215)]; bok(0,.492,.884,-.180,.182,OR,.020)
@mebel
def p_stojak_p():   # stojak na płaszcze: dwie stalowe nogi w kształcie odwróconego T, drążek i półka na kapelusze z trzech rurek; pusty
    for s in (-1,1):
        x=s*.880; rurka([(x,.034,-.270),(x,.034,.270)],.020,CR,None,6); rurka([(x,.034,0),(x,1.860,0)],.018,CR,None,6); [toczone([(.024,0),(.026,.030),(.020,.040),(0,.040)],KL,CZa,6,x,z) for z in (-.255,.255)]
        rurka([(x,1.850,-.175),(x,1.850,.175)],.014,CR,None,6)
    klocek(-.874,.874,1.722,1.802,-.010,.010,OR); [klocek(-.740+i*.296-.030,-.740+i*.296+.030,1.738,1.786,*sorted((z*.0085,z*.0135)),KL,KR) for i in range(6) for z in (-1,1)]   # deska z numerkami
    rurka([(-.872,1.660,0),(.872,1.660,0)],.0155,CR,None,6); rurka([(-.872,.180,0),(.872,.180,0)],.0135,CR,None,6); [rurka([(-.905,1.860,z),(.905,1.860,z)],.0125,CR,None,6) for z in (-.160,0,.160)]
@wisi
@mebel
def p_tablica_n():   # tablica z numerkami do szatni: mosiężne haczyki, na nich ośmiokątne numerki; kilka wydanych; y=0 to dół
    pl(-.460,.460,0,.560,-.024,-.002,OR,.007)
    for j in range(4):
        for i in range(8):
            x,y=-.385+i*.110,.115+j*.125; klocek(x-.006,x+.006,y,y+.012,-.052,-.020,*MB)
            if (i*5+j*3)%7 in (1,4): continue
            przod([(x+a,y-.030+b) for a,b in osm(.032)],-.040,.010,KL,KR if (i+j)%5 else LB,.002)
@mebel
def p_pudelko_a(): pl(-.110,.110,0,.120,-.080,.080,KL,.004,K_('cegla2')); pl(-.115,.115,.085,.128,-.085,.085,KL,.004,K_('krem')); klocek(-.050,.050,.025,.070,-.0835,-.078,KL,K_('papier'))
@mebel
def p_pudelko_b(): pl(-.075,.075,0,.180,-.060,.060,KL,.004,K_('blekit')); klocek(-.0790,.0790,.055,.115,-.0640,.0640,KL,KR)
@mebel
def p_pudelko_c(): pl(-.140,.140,0,.075,-.100,.100,KL,.004,K_('musztarda')); klocek(-.1440,.1440,.020,.045,-.1040,.1040,KL,LB)
def _sloik(k): toczone([(.048,0),(.054,.008),(.054,.110),(.042,.128),(.042,.134),(0,.134)],KL,k,8); toczone([(.050,.128),(.050,.156),(.044,.162),(0,.162)],KL,LB,8); toczone([(.0565,.035),(.0565,.085)],KL,K_('papier'),8) if 0 else None   # słoik widać jako barwę cukierków, bo szkło tej wielkości i tak znikało
@mebel
def p_sloik_a(): _sloik(K_('cegla2'))
@mebel
def p_sloik_b(): _sloik(K_('musztarda'))
@mebel
def p_stos_g():   # równy stos gazet z wierzchnią lekko obróconą
    klocek(-.150,.150,0,.070,-.110,.110,KL,K_('papier')); mocuj(lambda:klocek(-.150,.150,.0695,.082,-.110,.110,KL,KR),lambda p:(p[0]*.990+p[2]*.140,p[1],-p[0]*.140+p[2]*.990)); mocuj(lambda:klocek(-.120,.020,.0810,.0860,-.020,.080,KL,K_('szary2')),lambda p:(p[0]*.990+p[2]*.140,p[1],-p[0]*.140+p[2]*.990))
# ---------- biura ----------
@mebel
def p_biurko_s():   # biurko kierownika: dwie skrzynki z szufladami, od strony gościa gładka tafla, na blacie bordowa podkładka
    pl(-.850,.850,.735,.773,-.390,.390,OR,.008); klocek(-.330,.330,.772,.777,-.330,.060,KL,LB); klocek(-.440,.440,.260,.737,.296,.314,OR)
    for s in (-1,1):
        a,b=sorted((s*.420,s*.820)); pl(a,b,.075,.737,-.340,.330,OC); pl(a+.02,b-.02,0,.080,-.310,.300,KL,0,CZa); [drzwi(a,b,y,y+.212,-.340,OR,((a+b)/2,y+.140)) for y in (.090,.304,.518)]; drzwi_t(a,b,.090,.730,.330,OR)
@mebel
def p_szafa_a():   # szafa na akta: na dole dwoje drzwi, w środku puste półki, u góry żaluzja na wpół zwinięta
    W,H=.47,1.96; z0,z1=-.200,.200; pl(-W+.03,W-.03,0,.082,z0+.04,z1-.02,KL,.003,CZa); klocek(-W+.010,W-.010,.08,H-.01,z1-.020,z1-.008,OC)
    for s in (-1,1): bok(s*(W-.011),.074,H-.004,z0,z1-.004,OR,.022)
    for y in (.074,.720,1.100,1.480): pl(-W+.018,W-.018,y+.003,y+.023,z0+.012,z1-.012,OR)
    pl(-W-.006,W+.006,H-.026,H,z0-.008,z1,OR,.006); drzwi(-W+.022,0,.090,.728,z0+.016,OR,(-.050,.560)); drzwi(0,W-.022,.090,.728,z0+.016,OR,(.050,.560))
    for i in range(6): y=1.560+i*.062; pl(-W+.018,W-.018,y+.002,y+.060,z0+.010,z0+.030,OR,.007)
    pl(-W+.018,W-.018,1.528,1.566,z0+.004,z0+.034,OC); uchwyt(0,1.547,z0+.004,.13,False,*MB)
def drzwi_t(x0,x1,y0,y1,z,mat):   # tafla forniru na tyle mebla (patrzy w +z)
    k=len(CZ); drzwi(-x1,-x0,y0,y1,-z,mat); CZ[k:]=[(np.array([(-w[0],w[1],-w[2]) for w in np.asarray(c[0],float)]),*c[1:]) for c in CZ[k:]]
def _segr(k): klocek(-.036,.036,0,.310,-.135,.135,KL,k); klocek(-.024,.024,.150,.250,-.1375,-.130,KL,K_('papier')); toczone([(.013,-.004),(.013,.003),(0,.004)],CR,None,6,mac=okr(0,.070,-.134))
@mebel
def p_segr_a(): _segr(K_('granat'))
@mebel
def p_segr_b(): _segr(LB)
@mebel
def p_segr_c(): _segr(K_('szary3'))
@mebel
def p_lampa_b():   # lampka biurowa: ośmiokątna podstawa, wygięte ramię i ścięty, metalowy klosz
    warstwy(osm(.085),[(0,.004),(.008,0),(.026,.006)],KL,LB,30); rurka([(0,.022,.030),(0,.260,.055),(0,.350,.020),(0,.372,-.060)],.010,CR,None,6,True,60)
    M=lambda p:(p[0],.330+p[1]*.94-p[2]*.34,-.095+p[1]*.34+p[2]*.94); loft([(-.062,osm(.105)),(-.055,osm(.110)),(.020,osm(.066)),(.056,osm(.030)),(.060,osm(.022))],KL,LB,45,M,False); loft([(-.056,osm(.100)),(-.050,osm(.100))],SW,None,30,M)
@mebel
def p_papiery():   # dokumenty w dwóch nierównych plikach
    klocek(-.105,.105,0,.016,-.148,.148,KL,K_('papier')); mocuj(lambda:klocek(-.105,.105,.0155,.026,-.148,.148,KL,PO),lambda p:(p[0]*.985+p[2]*.174,p[1],-p[0]*.174+p[2]*.985))
@mebel
def p_maszyna():   # maszyna do pisania: kanciasta skrzynka, wałek z pokrętłami, wkręcona kartka; klawisze w trzech rzędach
    bokd([(-.190,.010),(.170,.010),(.170,.110),(.130,.135),(-.010,.135),(-.060,.100),(-.190,.050)],0,.390,KL,K_('szalwia'),.010); [pl(x-.02,x+.02,0,.014,z-.02,z+.02,KL,0,CZa) for x in (-.16,.16) for z in (-.15,.13)]
    rurka([(-.205,.152,.070),(.205,.152,.070)],.026,KL,CZa,8); [toczone([(.020,0),(.032,.006),(.032,.030),(.024,.036),(0,.036)],KL,CZa,8,mac=okrx(s*.203,.152,.070,s)) for s in (-1,1)]
    klocek(-.105,.105,.145,.330,.094,.0975,KL,PO); a=.36
    for i in range(3): klocek(-.145+.008*i,.145-.008*i,.058+i*.0165,.074+i*.0165,-.176+i*.038,-.150+i*.038,KL,KR if i<3 else CZa)
    klocek(-.080,.080,.044,.060,-.200,-.180,KL,CZa); pl(-.130,.130,.130,.146,-.004,.036,KL,.004,CZa)
@mebel
def p_sejf():   # sejf: ciężka skrzynia na czterech klockach, wypukłe drzwi, dwa zawiasy, koło z trzema ramionami
    for sx in (-1,1): [pl(sx*.310-.055,sx*.310+.055,0,.075,z-.055,z+.055,KL,.004,CZa) for z in (-.205,.205)]
    pl(-.400,.400,.070,1.200,-.280,.280,KL,.022,K_('butelka')); pl(-.325,.325,.150,1.120,-.312,-.274,KL,.014,K_('butelka'))
    for y in (.360,.910): rurka([(-.345,y-.070,-.300),(-.345,y+.070,-.300)],.024,CR,None,6)
    toczone([(.052,-.004),(.052,.016),(.030,.026),(.030,.062),(0,.064)],CR,None,8,mac=okr(.030,.640,-.310)); toczone([(.045,-.004),(.045,.020),(.036,.034),(0,.034)],CR,None,8,mac=okr(.030,.940,-.310))
    for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3): rurka([(.030+cos(a)*.022,.640+sin(a)*.022,-.360),(.030+cos(a)*.150,.640+sin(a)*.150,-.362)],[.016,.013],CR,None,5)
    rurka([(.030+cos(a)*.150,.640+sin(a)*.150,-.362) for a in np.arange(10)*pi/4],.017,CR,None,6,False)
@mebel
def p_kasa():   # mechaniczna kasa sklepowa: szuflada, skośne pole klawiszy, okienko z cyframi, z boku korba, z lewej wystaje paragon
    pl(-.215,.215,0,.105,-.225,.205,KL,.005,CZa); pl(-.190,.190,.018,.090,-.240,-.220,KL,.005,K_('szary3')); uchwyt(0,.054,-.238,.10)
    P=[(-.205,.100),(.190,.100),(.190,.385),(.160,.415),(.055,.415),(.010,.290),(-.205,.165)]; bokd(P,0,.400,KL,KR,.012)
    a=math.atan2(.125,.215); M=lambda p:(p[0],.1650+.125*(p[2]/.249)+p[1]*cos(a),-.205+.215*(p[2]/.249)-p[1]*sin(a))
    mocuj(lambda:klocek(-.170,.170,-.002,.004,.018,.226,KL,K_('szary3')),M)
    for i in range(6): [mocuj(lambda:klocek(-.158+i*.055,-.118+i*.055,.003,.022,.028+j*.049,.062+j*.049,KL,LB if i==5 else CZa if i<4 else K_('szary1')),M) for j in range(4)]
    b=math.atan2(.045,.125); N=lambda p:(p[0],.290+p[1]*cos(b)-p[2]*0,.010+p[1]*sin(b)+p[2]); mocuj(lambda:klocek(-.150,.150,.030,.112,-.004,.012,KL,CZa),N); [mocuj(lambda:klocek(x,x+.046,.044,.098,-.0065,.002,KL,PO),N) for x in (-.128,-.070,-.012,.070)]
    toczone([(.030,-.004),(.030,.014),(0,.016)],CR,None,8,mac=okrx(.198,.250,.080)); rurka([(.205,.250,.080),(.232,.250,.080),(.236,.330,.020)],.011,CR,None,5); rurka([(.232,.330,.020),(.290,.330,.020)],[.016,.020],KL,CZa,6)
    klocek(-.170,-.115,.412,.480,.095,.0985,KL,PO)
# ---------- bar nocny ----------
@wisi
@mebel
def p_barek_m(): _barek(MA)
@tkane
@mebel
def p_sofa2_w(): _fotel2(WI,2)
@tkane
@mebel
def p_fotel2_w(): _fotel2(WI)
@mebel
def p_stolik_b():   # stolik barowy: ośmiokątny blat z mosiężnym brzegiem na jednej kolumnie i krzyżaku
    warstwy(osm(.310),[(.560,.012),(.572,0),(.590,0),(.598,.006)],MA,None,30); loft([(.566,osm(.306)),(.568,osm(.317)),(.588,osm(.317)),(.590,osm(.306))],*MB,30,None,False,False)
    toczone([(.036,.040),(.036,.100),(.026,.130),(.026,.520),(.070,.548),(.070,.564),(0,.564)],KL,CZa,8,kat=40)
    for i in range(4): a=pi/4+i*pi/2; c,s=cos(a),sin(a); deska([(.010,.020),(.235,.0),(.245,.026),(.040,.085),(.010,.085)],.050,KL,CZa,.006,lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]))
@mebel
def p_kiel(): toczone([(.028,0),(.028,.004),(.006,.010),(.006,.060),(.028,.080),(.034,.110),(.030,.140),(.027,.140),(.030,.110),(0,.076)],SY,None,8)
# ---------- kawiarnia ----------
@mebel
def p_lada_j(): _lada([(-.60,-.20),(.60,-.20)],(3,),JE,JE,KR); po_torze([(-.597,-.20),(.597,-.20)],[(-.039,1.066),(-.028,1.066),(-.028,1.094),(-.039,1.094)],CR)   # lada kawiarni: ten sam krój co w recepcji, jasny fornir i kremowy blat
@mebel
def p_szafka_j(): _szafkaz(JE,KR)
@mebel
def p_szafka_b(): _szafkaz(MA,LB)
def _szafkaz(JE,KR):   # niska szafka pod ścianą za ladą baru albo kawiarni
    pl(-.88,.88,0,.085,-.120,.150,KL,.003,CZa); klocek(-.92,.92,.075,.850,-.158,.216,JE); pl(-.940,.940,.846,.890,-.186,.222,KL,.008,KR)
    for i in range(4): x=-.92+.46*i; drzwi(x,x+.46,.082,.844,-.158,JE,(x+(.41 if i%2==0 else .05),.740))
@wisi
@mebel
def p_barek_j(): _barek(JE)
@mebel
def p_witryna():   # witryna na ciasta: skrzynia jak lada, nad nią proste skośne szyby w aluminiowych listwach i szklana półka; pusta
    W=.60; pl(-W+.010,W-.010,0,.112,-.140,.180,KL,0,CZa); klocek(-W+.002,W-.002,.110,.720,-.184,.196,JE); [drzwi(-W+.4*i+.003,-W+.4*(i+1)-.003,.131,.700,-.184,JE) for i in range(3)]
    pl(-W-.004,W+.004,.716,.760,-.232,.225,KL,.006,KR); F=[(-.215,.750),(.205,.750),(.205,1.330),(-.030,1.330)]
    for s in (-1,1):
        bokd(F,s*(W-.020),.008,SY,None,0); x=s*(W-.020); rurka([(x,.752,-.212),(x,1.326,-.026)],.012,CR,None,4); rurka([(x,.752,.200),(x,1.326,.200)],.012,CR,None,4)
    przod_s=lambda p:(p[0],.758+p[1]*.952,-.210+p[1]*.306+p[2]); mocuj(lambda:klocek(-W+.026,W-.026,0,.594,-.004,.004,SY),przod_s)
    pl(-W-.002,W+.002,1.318,1.350,-.050,.218,KL,.006,KR); klocek(-W+.026,W-.026,1.040,1.050,-.095,.196,SY); rurka([(-W+.012,1.045,-.098),(W-.012,1.045,-.098)],.009,CR,None,4)
def _ciasto(ks,r=.125,h=.095,st=0):   # tort bez jednego kawałka na talerzu: trzy warstwy, każda trochę szersza od poprzedniej
    toczone([(.075,0),(.150,.010),(.150,.016),(0,.016)],KL,PO,8); n=8; k0=lambda q:[(cos(a)*q,sin(a)*q) for a in [st+pi/8+i*pi/4 for i in range(n)]]
    O=lambda q:ccw(k0(q)[:7]+[k0(q)[6],(0.,0.)][1:]+[]); y=.015
    for k,q,g in ks: plan([(x*q/ r*r/r if 0 else x,z) for x,z in O(r*q)],y+g/2,g+.001,KL,k,0); y+=g
@mebel
def p_ciasto_a(): _ciasto([(K_('ziemia'),1,.032),(KR,.985,.012),(K_('ziemia'),1,.030),(K_('cegla2'),1.02,.014)],st=pi/2)
@mebel
def p_ciasto_b(): _ciasto([(K_('musztarda'),1,.026),(PO,1.02,.034),(K_('cegla'),.985,.010)],st=pi/2)
@mebel
def p_ciasto_c():   # sernik w bloku na blaszce, odkrojony róg
    pl(-.190,.190,0,.012,-.120,.120,CR,.003); O=ccw([(-.170,-.100),(.080,-.100),(.080,-.010),(.170,-.010),(.170,.100),(-.170,.100)]); plan(O,.022,.022,KL,K_('ziemia'),0); plan(O,.056,.048,KL,K_('musztarda'),0); plan(O,.084,.010,KL,K_('miod'),0)
@mebel
def p_paczki():   # pączki na talerzu
    toczone([(.075,0),(.150,.010),(.150,.016),(0,.016)],KL,PO,8)
    for i in range(5): a=i*2*pi/5; toczone([(.022,.014),(.044,.026),(.046,.044),(.030,.060),(0,.064)],KL,K_('miod'),6,cos(a)*.082,sin(a)*.082,kat=80)
@mebel
def p_ekspres():   # ekspres do kawy: kanciasty korpus z podcięciem na filiżanki, dwie wysokie dźwignie, okrągły manometr
    P=[(-.200,0),(-.200,.055),(-.020,.062),(.010,.090),(.010,.255),(-.140,.280),(-.165,.310),(-.140,.420),(.170,.420),(.195,.390),(.195,0)]; bokd(P,0,.560,KL,KR,.010)
    for s in (-1,1): bokd([(y*1.02-.0,z*1.01) for y,z in P],s*.288,.018,CR,None,.004)
    toczone([(.046,-.004),(.046,.010),(.038,.012),(0,.012)],CR,None,8,mac=okr(0,.355,-.152)); toczone([(.036,-.004),(.036,.003),(0,.004)],KL,PO,8,mac=okr(0,.355,-.163)); klocek(-.003,.003,.355,.383,-.169,-.165,KL,CZa)
    for s in (-1,1):
        x=s*.150; toczone([(.040,.195),(.048,.206),(.048,.290),(0,.291)],CR,None,8,x,-.085,kat=35); rurka([(x,.222,-.120),(x,.218,-.230)],[.012,.017],KL,CZa,6)
        toczone([(.032,.412),(.034,.420),(.034,.470),(.024,.486),(0,.486)],CR,None,8,x,-.060); rurka([(x,.468,-.070),(x,.520,-.130),(x,.560,-.180)],[.013,.012,.012],CR,None,5); rurka([(x,.553,-.171),(x,.612,-.246)],[.015,.021],KL,CZa,6)
    pl(-.255,.255,.418,.432,-.020,.180,CR,.003)
# ---------- fryzjer ----------
@wisi
@mebel
def p_konsola_f():   # stanowisko fryzjera wg zdjęć z epoki: wisząca szafka z dwiema szufladami, nad nią prostokątne lustro o ściętych rogach
    W=.55; pl(-W,W,.720,.762,-.200,.195,KL,.007,PO); klocek(-W+.020,W-.020,.560,.722,-.170,.185,JE); [drzwi(a,b,.562,.720,-.170,JE,((a+b)/2,.640)) for a,b in ((-W+.020,0),(0,W-.020))]
    for s in (-1,1): x=s*(W-.090); bokd([(.180,.300),(.180,.564),(-.130,.564),(-.130,.530)],x,.022,CR,None,.003); rurka([(x,.756,.165),(x,1.780,.165)],.015,CR,None,6)   # wisi na dwóch blachach przykręconych do ściany
    P=[(-.460,.900),(.460,.900),(.520,.960),(.520,1.800),(.460,1.860),(-.460,1.860),(-.520,1.800),(-.520,.960)]; przod(P,.142,.026,CR,None,.005); G=[(x*.965,1.38+(y-1.38)*.962) for x,y in P]
    V=[(x,y,.1255) for x,y in G]+[(x,y,.134) for x,y in G]; n=8; dodaj(V,[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],'p-lustro',None,30,None)
@tkane
@mebel
def p_fotel_fr():   # fotel fryzjerski: ciężka stopa, kolumna, kanciaste siedzisko i oparcie ze skaju, zagłówek, podnóżek na ramie
    warstwy(osm(.270),[(0,.006),(.010,0),(.026,0),(.044,.060)],CR,None,30); toczone([(.085,.030),(.060,.070),(.060,.200),(.046,.210),(.046,.360),(0,.361)],CR,None,8); pl(-.230,.230,.355,.395,-.215,.225,KL,.004,CZa)
    pod_(-.250,.250,.390,.510,-.260,.225,SK,.045,None,None,.014); t=lambda p:(p[0],.500+p[2],.215+.20*p[2]-p[1]); pod_(-.250,.250,-.045,.055,-.030,.450,SK,.045,None,t,.012)
    for s in (-1,1): rurka([(s*.070,.900,.295),(s*.070,1.000,.318)],.011,CR,None,5)
    pod_(-.130,.130,-.040,.045,.475,.600,SK,.035,None,t,.010)
    for s in (-1,1): bokd([(-.190,.375),(-.150,.375),(-.140,.650),(.110,.650),(.130,.375),(.170,.375),(.150,.690),(-.180,.690)][::-1],s*.282,.026,CR,None,.005); pl(*sorted((s*.262,s*.312)),.686,.716,-.215,.130,KL,.007,CZa); [pl(*sorted((s*.222,s*.275)),.376,.392,a,b,KL,0,CZa) for a,b in ((-.185,-.155),(.135,.165))]
    for s in (-1,1): rurka([(s*.120,.372,-.200),(s*.120,.340,-.290),(s*.120,.130,-.390)],.013,CR,None,5)
    pl(-.180,.180,.110,.136,-.450,-.350,KL,.005,CZa)
@mebel
def p_myjka():   # umywalka do mycia głowy: słupek i głęboka misa z wycięciem na kark od przodu, kran hotelowy
    y=.93; warstwy(osm(.150),[(0,.004),(.012,0),(.060,.012),(.120,.050),(.620,.055),(.760,.020)],KL,PO,45)
    O=lambda w,a,b,r:[(w-r,a),(w,a+r),(w,b),(-w,b),(-w,a+r),(-w+r,a)]; R=[(.700,O(.13,-.10,.12,.05),0),(.800,O(.22,-.22,.20,.08),0),(y-.02,O(.255,-.28,.22,.09),0),(y,O(.250,-.275,.215,.088),0),(y,O(.215,-.240,.120,.08),0),(y-.03,O(.205,-.230,.110,.078),0),(.790,O(.13,-.13,.05,.05),0)]
    n=len(CZ); loft([(a,b) for a,b,_ in R],KL,PO,50); P=np.array(CZ[-1][0],float); m=(P[:,1]>y-.05)&(P[:,2]<-.19)&(abs(P[:,0])<.18); P[m,1]-=.045; CZ[-1]=(P,*CZ[-1][1:])
    mocuj(lambda:kran([(0,.006,-.008),(0,.060,-.060),(0,.050,-.150),(0,.020,-.170)],False),przes(0,y+.060,.170)); rurka([(0,y-.006,.170),(0,y+.050,.170)],[.030,.022],CR,None,6)
@mebel
def p_suszarka():   # suszarka hełmowa na stojaku z ciężką stopą; fotel stoi osobno
    warstwy(osm(.230),[(0,.006),(.010,0),(.030,0),(.046,.050)],CR,None,30); rurka([(0,.040,0),(0,1.420,0),(0,1.500,-.050),(0,1.518,-.360)],.019,CR,None,6,True,60); toczone([(.034,.700),(.034,.760),(0,.761)],KL,CZa,8,y=0)
    M=lambda p:(p[0],p[1],p[2]-.420); r=lambda q,y,w:[(cos(a)*q,y+w*max(0,-sin(a)),sin(a)*q*1.06) for a in [pi/8+i*pi/4 for i in range(8)]]
    loft3([r(.120,1.400,0),r(.215,1.300,.03),r(.226,1.170,.06),r(.262,1.166,.06),r(.268,1.190,.06),r(.255,1.340,.02),r(.170,1.470,0),r(.060,1.520,0)],KL,PO,60,M); loft3([r(.262,1.180,.060),r(.276,1.186,.060),r(.276,1.222,.054),r(.262,1.228,.054)],KL,LB,40,M,False,False)
    loft3([r(.246,1.030,.10),r(.258,1.030,.10),r(.262,1.180,.060),r(.250,1.180,.060)],SY,None,50,M,False,False)   # przyłbica
@mebel
def p_flakon_a(): toczone([(.028,0),(.032,.006),(.032,.110),(.014,.130),(.014,.150),(0,.150)],KL,K_('szalwia2'),8); toczone([(.018,.146),(.018,.178),(0,.180)],KL,CZa,8)
@mebel
def p_flakon_b(): pl(-.030,.030,0,.100,-.020,.020,KL,.006,K_('cegla2')); toczone([(.010,.098),(.010,.112),(.017,.114),(.017,.140),(0,.142)],*MB,6)
# ---------- kuchnia kawiarni ----------
@mebel
def p_kuchnia():   # kuchnia gastronomiczna: emaliowana skrzynia, żeliwny blat z sześcioma płytami, dwa piekarniki
    W=.90; pl(-W+.03,W-.03,0,.110,-.300,.330,KL,0,CZa); pl(-W,W,.105,.840,-.350,.360,KL,.010,PO); pl(-W-.010,W+.010,.836,.880,-.375,.370,KL,.010,K_('szary3'))
    for i in range(3): [toczone([(.125,.876),(.125,.892),(.112,.898),(0,.898)],KL,CZa,8,-.58+.58*i,z) for z in (-.180,.170)]
    for s in (-1,1): a,b=sorted((s*.030,s*(W-.040))); pl(a,b,.150,.660,-.372,-.345,KL,.010,PO); klocek(a+.180,b-.180,.270,.470,-.3755,-.368,KL,CZa); uchwyt((a+b)/2,.585,-.372,.46)
    for i in range(6): toczone([(.030,-.004),(.030,.012),(.022,.034),(0,.036)],KL,CZa,6,mac=okr(-.70+.28*i,.755,-.350))
@wisi
@mebel
def p_okap():   # okap z blachy: szeroki dzwon i komin do sufitu; y=0 to dolna krawędź
    q=lambda w,d,z=0:[(-w,-d+z),(w,-d+z),(w,d+z),(-w,d+z)]; loft([(.040,q(.960,.420)),(0,q(.965,.425)),(0,q(1.000,.460)),(.110,q(1.000,.460)),(.380,q(.420,.260,.200)),(.460,q(.260,.180,.280)),(1.290,q(.260,.180,.280))],CR,None,30)
    loft([(.036,q(1.004,.464)),(.040,q(1.012,.472)),(.074,q(1.012,.472)),(.078,q(1.004,.464))],CR,None,30,None,False,False); [klocek(s*.45-.22,s*.45+.22,.022,.046,-.070,.070,SW) for s in (-1,1)]
@mebel
def p_garnek():   # emaliowany garnek z pokrywką
    toczone([(.125,0),(.135,.010),(.135,.165),(.142,.170),(.142,.180),(.120,.192),(.030,.208),(0,.208)],KL,K_('niebieski'),8); toczone([(.014,.204),(.012,.220),(.026,.232),(.026,.244),(0,.246)],KL,CZa,8); [rurka([(s*.112,.120,-.045),(s*.172,.124,-.036),(s*.172,.124,.036),(s*.112,.120,.045)],.010,KL,CZa,5) for s in (-1,1)]
@mebel
def p_garnek_b():   # niski rondel z długą rączką, pusty
    toczone([(.105,0),(.115,.010),(.115,.095),(.121,.100),(.108,.100),(.104,.014),(0,.014)],KL,LB,8); rurka([(.098,.077,0),(.170,.086,0),(.320,.098,0)],[.012,.013,.015],KL,CZa,5)
@mebel
def p_stol_r():   # stół roboczy ze stalowym blatem, rantem z tyłu i półką; pusty
    pl(-.750,.750,.830,.875,-.300,.300,CR,.006); pl(-.750,.750,.870,.960,.280,.300,CR,.003); pl(-.700,.700,.215,.240,-.255,.255,CR,.003)
    for sx in (-1,1): [rurka([(sx*.705,.835,z),(sx*.705,.030,z)],.020,CR,None,6) or toczone([(.024,0),(.026,.034),(0,.036)],KL,CZa,6,sx*.705,z) for z in (-.250,.250)]
@mebel
def p_zlew():   # zlew gastronomiczny: dwie prawdziwe komory, rant, kran na ścianie z tyłu
    q=lambda w,a,b,x:[(x-w,a),(x+w,a),(x+w,b),(x-w,b)]
    for s in (-1,1): x=s*.350; loft([(.560,q(.300,-.230,.200,x)),(.830,q(.320,-.250,.215,x)),(.836,q(.350,-.300,.300,x)),(.875,q(.350,-.300,.300,x)),(.875,q(.300,-.235,.200,x)),(.580,q(.280,-.215,.180,x))],CR,None,30); toczone([(.030,.578),(.030,.584),(0,.584)],KL,CZa,8,x,0)
    pl(-.696,.696,.866,1.020,.276,.295,CR,.003); mocuj(lambda:kran([(0,.006,-.008),(0,.050,-.090),(0,.040,-.200),(0,.005,-.235)],False),przes(-.350,1.110,.235)); rurka([(-.350,1.108,.250),(-.350,.990,.288)],.022,CR,None,6)
    for sx in (-1,1): [rurka([(sx*.655,.845,z),(sx*.655,.030,z)],.020,CR,None,6) or toczone([(.024,0),(.026,.034),(0,.036)],KL,CZa,6,sx*.655,z) for z in (-.265,.265)]
    for z in (-.265,.265): rurka([(-.655,.180,z),(.655,.180,z)],.014,CR,None,6)
def _lodowka(k):   # lodówka z emaliowanej blachy: prosta skrzynia o ściętych krawędziach, wypukłe drzwi, gruba stalowa klamka z rozetą
    pl(-.290,.290,0,.070,-.230,.280,KL,0,CZa); pl(-.310,.310,.065,1.480,-.250,.300,KL,.022,k); loft3([[(x,y,z) for x,y in odsun(O,o)] for O in ([(-.306,.085),(.306,.085),(.306,1.462),(-.306,1.462)],) for z,o in ((-.262,0),(-.300,0),(-.328,.045))][::-1],KL,k,30) if 0 else pl(-.306,.306,.085,1.462,-.325,-.256,KL,.034,k)
    klocek(-.300,.300,.092,1.455,-.262,-.246,KL,CZa); pl(.205,.275,.860,1.020,-.342,-.318,CR,.006); rurka([(.240,.985,-.336),(.240,.975,-.378),(.240,.780,-.374)],[.014,.017,.020],CR,None,5,True,60); pl(-.250,-.130,1.330,1.365,-.331,-.320,CR,.003)
@mebel
def p_lodowka(): _lodowka(PO)
@mebel
def p_lodowka_b(): _lodowka(K_('szalwia2'))
@mebel
def p_skrzynka():   # pusta skrzynka z desek
    for sx in (-1,1): [pl(sx*.225-.018,sx*.225+.018,0,.280,z-.018,z+.018,DR_) for z in (-.145,.145)]
    for i in range(3): y=.020+i*.090; [klocek(-.260,.260,y,y+.070,*sorted((s*.162,s*.178)),DR_) for s in (-1,1)]; [klocek(*sorted((s*.242,s*.258)),y,y+.070,-.163,.163,DR_) for s in (-1,1)]
    klocek(-.206,.206,.012,.026,-.166,.166,DR_)
DR_=JE
@mebel
def p_ziemniaki():   # warstwa ziemniaków do skrzynki albo garnka; dół płaski
    pl(-.200,.200,0,.050,-.120,.120,KL,.010,K_('ziemia')); R=[(-.15,-.08),(-.05,-.075),(.06,-.08),(.15,-.07),(-.155,.02),(-.06,.03),(.045,.025),(.145,.03),(-.10,.085),(.01,.09),(.11,.09)]
    for i,(x,z) in enumerate(R): a=.045+.006*(i%3); toczone([(0,.020),(.8*a,.030),(a,.060),(.75*a,.088),(0,.096)],KL,K_('miod') if i%4 else K_('piasek2'),6,x,z,kat=80,splaszcz=.8)
@mebel
def p_deska():   # deska do krojenia z uchwytem
    plan(ccw([(-.200,-.120),(.150,-.120),(.170,-.040),(.250,-.035),(.250,.035),(.170,.040),(.150,.120),(-.200,.120)]),.011,.022,JE,None,.004)
@mebel
def p_kosz_k():   # kosz kuchenny z pokrywą i pedałem
    toczone([(.150,0),(.160,.012),(.165,.560),(0,.561)],KL,PO,8); toczone([(.172,.556),(.176,.566),(.176,.600),(.130,.640),(0,.650)],CR,None,8); pl(-.045,.045,.018,.036,-.235,-.140,KL,.003,CZa)
# ---------- toalety ----------
@wisi
@mebel
def p_pisuar():   # pisuar: ceramiczna muszla na ścianie, zagłębienie prawdziwe, nad nią rurka z zaworem; y=0 to podłoga
    O=lambda w,a,b,y,z:[(x,y,q+z) for x,q in [(-w+.05,a),(w-.05,a),(w,a+.06),(w,b),(-w,b),(-w,a+.06)]]
    loft3([O(.110,-.150,-.004,.430,0),O(.175,-.290,-.004,.560,0),O(.180,-.300,-.004,.640,0),O(.140,-.265,-.090,.640,0),O(.110,-.200,-.085,.520,0)],KL,PO,45); pl(-.160,.160,.628,1.060,-.080,-.010,KL,.014,PO)
    rurka([(0,1.050,-.045),(0,1.300,-.045),(0,1.300,-.004)],.013,CR,None,6); toczone([(.024,1.150),(.026,1.165),(.026,1.195),(0,1.200)],CR,None,8,0,-.045)
@mebel
def p_kabina_n(): _kabina('niebieski')
@mebel
def p_kabina_p(): _kabina('cegla2')
def _kabina(kk):   # moduł kabiny: ścianka z drzwiami i jeden bok, na stalowych nóżkach; x=0 to środek drzwi, tył przy ścianie (z=1.50)
    W=.410; k=K_(kk); pl(-W+.020,-.300,.150,2.000,-.016,.016,KL,.003,PO); pl(.300,W,.150,2.000,-.016,.016,KL,.003,PO); pl(-W+.020,W+.010,1.996,2.050,-.020,.020,CR,.003)
    pl(-.297,.297,.170,1.980,-.013,.013,KL,.004,k); toczone([(.020,-.006),(.020,.012),(.028,.020),(.028,.034),(0,.036)],CR,None,8,mac=okr(.235,1.020,-.012)); [pl(-.312,-.280,y,y+.070,-.022,.000,CR,.002) for y in (.400,1.650)]
    pl(W-.016,W+.016,.150,2.000,.014,1.500,KL,.003,PO); [rurka([(x,.156,z),(x,0,z)],.016,CR,None,6) for x,z in ((-.355,0),(.355,0),(W,1.200))]
# ---------- wg zdjęć z epoki od autora (2026-12-28): kiosk, biura, sklep ----------
@mebel
def p_regal_g():   # stojak z okładkami: dwa stalowe słupki, cztery skośne półki z listwą, na dole jasna szafka, u góry daszek
    klocek(-.585,.585,.070,.440,-.165,.195,JE); pl(-.560,.560,0,.075,-.130,.180,KL,0,CZa); pl(-.600,.600,.436,.470,-.195,.200,JE,.005); [drzwi(a,b,.078,.434,-.165,JE,(q,.350)) for a,b,q in ((-.585,0,-.050),(0,.585,.050))]
    for s in (-1,1): pl(*sorted((s*.560,s*.596)),.466,2.020,.150,.186,CR,.003)
    for i in range(4):
        T=lambda p,y=.560+i*.345:(p[0],y+p[1]*.966-(p[2])*.259*0,p[2]+p[1]*.259+.045); klocek(-.556,.556,.002,.290,-.003,.011,KL,KR,T); klocek(-.562,.562,-.014,.004,-.062,.030,KL,KR,T); klocek(-.557,.557,-.004,.034,-.068,-.056,CR,None,T)
        [klocek(*sorted((s*.540,s*.568)),y0:=.560+i*.345-.030,y0+.180,.045,.175,CR) for s in (-1,1)]
    pl(-.600,.600,1.950,2.110,-.200,.200,JE,.006)
def _okladka(t,k,m):   # książeczka albo folder: okładka z jednym prostym rysunkiem, bez liter; przodem w −x (jak gazety), y=0 to dół
    n=len(CZ); klocek(-.078,.078,0,.215,-.006,.006,KL,t); klocek(-.060,.060,.170,.196,-.0092,-.004,KL,k)
    O={0:[(-.062,.030),(.062,.030),(.040,.085),(.012,.060),(-.020,.125)],1:[(-.030,.025),(.030,.025),(.030,.135),(-.030,.135)],2:[(cos(a)*.044,.085+sin(a)*.044) for a in np.arange(8)*pi/4+pi/8]}[m]; przod(O,-.0045,.009,KL,k,0)
    CZ[n:]=[(np.array([(q[2],q[1],-q[0]) for q in np.asarray(c[0],float)]),*c[1:]) for c in CZ[n:]]
@mebel
def p_okl_a(): _okladka(K_('niebieski'),PO,0)
@mebel
def p_okl_b(): _okladka(K_('krem'),K_('bordo'),1)
@mebel
def p_okl_c(): _okladka(K_('szalwia'),K_('granat'),2)
@mebel
def p_okl_d(): _okladka(K_('cegla'),K_('krem'),0)
@mebel
def p_polka_k():   # ciemny regał sklepowy: sześć pól na rzędy towaru, na dole szafka; pusty
    W,H=.600,2.080; pl(-W+.02,W-.02,0,.070,-.130,.150,KL,0,CZa); klocek(-W+.008,W-.008,.066,H-.010,.150,.166,OC); [bok(s*(W-.010),.064,H-.006,-.170,.168,OC,.020) for s in (-1,1)]
    for i in range(6): y=.440+i*.318; pl(-W+.016,W-.016,y,y+.024,-.164,.154,OC,.004); klocek(-W+.018,W-.018,y+.003,y+.021,-.1705,-.160,CR)
    drzwi(-W+.018,0,.074,.447,-.160,OC,(-.050,.350)); drzwi(0,W-.018,.074,.447,-.164,OC,(.050,.350)); klocek(-W+.012,W-.012,.056,.082,-.150,.147,OC); pl(-W-.004,W+.004,H-.030,H,-.176,.170,OC,.005)
def _rzad(n,w,h,d,g,k,k2,okr_=False):   # równy rząd jednakowych paczek albo puszek, jak na półce sklepowej; ostatnie sztuki już sprzedane
    for i in range(n):
        x=(i-(n-1)/2)*(w+g)
        if okr_: toczone([(w/2-.002,0),(w/2,.004),(w/2,h-.004),(w/2-.004,h),(0,h)],KL,k,8,x,0); toczone([(w/2+.0025,h*.28),(w/2+.0025,h*.72),(w/2-.004,h*.72),(w/2-.004,h*.28),(w/2+.0025,h*.28)],KL,k2,8,x,0)
        else: pl(x-w/2,x+w/2,0,h,-d/2,d/2,KL,.003,k); klocek(x-w/2+.008,x+w/2-.008,h*.30,h*.74,-d/2-.0025,-d/2+.004,KL,k2)
@mebel
def p_rzad_a(): _rzad(7,.062,.105,.180,.005,K_('bordo'),K_('krem'))
@mebel
def p_rzad_b(): _rzad(5,.092,.150,.170,.004,K_('musztarda2'),K_('bordo'))
@mebel
def p_rzad_c(): _rzad(5,.086,.125,.090,.006,K_('szalwia2'),PO,True)
@mebel
def p_rzad_d(): _rzad(4,.116,.075,.190,.005,K_('blekit'),K_('granat'))
@mebel
def p_rzad_e(): _rzad(6,.070,.180,.150,.005,K_('krem'),K_('butelka'))
@wisi
@mebel
def p_polkola():   # trzy półkoliste blendy nad ladą kiosku, wiszą na dwóch prętach; y=0 to sufit
    for i,k in enumerate(('cegla','musztarda2','cegla')):
        x=(i-1)*.470; O=[(x-.225,-.260),(x+.225,-.260)]+[(x+.225*cos(a),-.260-.225*sin(a)) for a in np.linspace(0,pi,9)[1:-1]]; przod(ccw(O),0,.030,KL,K_(k),.003)
    klocek(-.700,.700,-.275,-.245,-.022,.022,OC); [rurka([(s*.560,0,0),(s*.560,-.250,0)],.009,CR,None,5) for s in (-1,1)]
@wisi
@mebel
def p_kalendarz():   # zdzierany kalendarz: tekturka i gruby bloczek kartek; y=0 to dół
    klocek(-.085,.085,0,.290,-.008,-.002,KL,K_('bordo')); pl(-.052,.052,.030,.165,-.032,-.006,KL,.002,PO); [klocek(x-.014,x+.014,.060,.125,-.0345,-.028,KL,CZa) for x in (-.020,.020)]; przod([(-.045,.190),(.045,.190),(.045,.262),(-.045,.262)],-.009,.007,KL,K_('niebieski'),0)
@mebel
def p_liczydlo():   # liczydło: drewniana rama, na każdym pręcie dwie grupy koralików
    [klocek(-.170,.170,0,.026,*sorted((s*.105,s*.123)),JE) for s in (-1,1)]; [klocek(*sorted((s*.152,s*.170)),.002,.024,-.110,.110,JE) for s in (-1,1)]
    for i in range(8):
        z=-.084+i*.024; rurka([(-.156,.014,z),(.156,.014,z)],.0022,CR,None,4); a=(3,5,2,6,4,7,3,5)[i]
        for x0,n in ((-.148,a),(.148-(10-a)*.020,10-a)): rurka([(x0,.014,z),(x0+n*.020,.014,z)],.0095,KL,K_('bordo') if i%3==1 else K_('ziemia'),6)
@mebel
def p_waga():   # waga sklepowa: niebieska obudowa z tarczą w kształcie wachlarza, z przodu szalka
    pl(-.150,.150,0,.090,-.150,.140,KL,.014,K_('niebieski')); toczone([(.120,.118),(.150,.128),(.150,.134),(0,.126)],CR,None,8,0,-.060); rurka([(0,.080,-.060),(0,.122,-.060)],.030,CR,None,6)
    O=[(-.070,.080),(.070,.080),(.090,.330),(.200,.430),(.170,.520),(.090,.565),(-.090,.565),(-.170,.520),(-.200,.430),(-.090,.330)]; przod(O,.095,.070,KL,K_('niebieski'),.008); przod([(-.050,.350),(.050,.350),(.155,.440),(.135,.498),(.075,.530),(-.075,.530),(-.135,.498),(-.155,.440)],.0575,.008,KL,PO,0); przod([(-.006,.360),(.006,.360),(.050,.500),(.043,.503)],.0525,.006,KL,K_('bordo'),0)
@wisi
@mebel
def p_kula():   # lampa z kulą z mlecznego szkła na pręcie; y=0 to sufit
    toczone([(.055,-.030),(.050,0),(0,0)],*MB,8); rurka([(0,-.020,0),(0,-.460,0)],.008,*MB,5); toczone([(.040,-.500),(.044,-.450),(0,-.444)],*MB,8)
    toczone([(0,-.760),(.080,-.742),(.138,-.680),(.150,-.622),(.138,-.565),(.085,-.505),(.036,-.490),(0,-.490)],SW,None,8,kat=80)
@mebel
def p_talerze():   # stos talerzy, wierzchni osobno zagłębiony
    toczone([(.070,0),(.122,.014),(.122,.020),(.114,.024),(.122,.034),(.122,.040),(.114,.044),(.122,.054),(.122,.060),(.114,.064),(.124,.078),(.122,.084),(.076,.070),(0,.070)],KL,PO,8)
@mebel
def p_miska():   # emaliowana miska z granatowym brzegiem
    toczone([(.090,0),(.165,.100),(.172,.104),(.166,.112),(.156,.104),(.084,.012),(0,.012)],KL,PO,8); toczone([(.1655,.1005),(.1760,.1045),(.1675,.1150),(.1550,.1075)],KL,K_('granat'),8) if 0 else None
# ---------- czwarta część zdjęć: recepcja, szatnia, kawiarnia ----------
@wisi
@mebel
def p_panorama():   # podłużny widok okolicy w ramie z orzecha, wisi nad tablicą kluczy; y=0 to dół ramy
    W,H=1.120,.500; pl(-W,W,0,.036,-.034,-.002,OR,.006); pl(-W,W,H-.036,H,-.034,-.002,OR,.006)
    for s in (-1,1): pl(*sorted((s*(W-.036),s*(W-.0005))),.032,H-.032,-.032,-.004,OR,.005)
    a,b,c,e=W-.032,.032,H-.032,-.016; V=[(-a,b,e),(a,b,e),(a,c,e),(-a,c,e),(-a,b,-.006),(a,b,-.006),(a,c,-.006),(-a,c,-.006)]; F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]; dodaj(V,F,'p-panorama',[[(.5-V[i][0]/a/2,(V[i][1]-b)/(c-b)) for i in f] for f in F],30,None)
@wisi
@mebel
def p_polka_t():   # półka na torby pod okienkiem: deska z orzecha na trzech stalowych kątownikach; y=0 to podłoga
    pl(-.700,.700,.500,.536,-.262,-.010,OR,.008)
    for x in (-.52,0,.52): bokd([(-.004,.250),(-.004,.502),(-.225,.502),(-.225,.476),(-.030,.300),(-.030,.250)],x,.026,CR,None,.003)
@wisi
@mebel
def p_drazki():   # wieszak na gazety na drążkach: dwa boki z orzecha z czterema wycięciami, u góry deska; pusty; y=0 to dół
    for s in (-1,1):
        P=[(-.002,0),(-.002,.860),(-.060,.860)]
        for i in range(4): z,y=-.060-i*.055,.800-i*.180; P+=[(z,y),(z-.034,y),(z-.034,y+.030),(z-.055,y+.030)] if i<3 else [(z,y),(z-.034,y),(z-.034,y+.030),(z-.056,y+.030),(z-.056,y-.060)]
        bokd(P+[(-.060,0)],s*.355,.026,OR,None,0)
    klocek(-.344,.344,.700,.840,-.022,-.004,OR); klocek(-.344,.344,.030,.110,-.022,-.004,OR)
def _drazek(k,o):   # gazeta na drewnianym drążku: drążek leży w wycięciach, płachta zwisa złożona na pół; y=0 to oś drążka
    rurka([(-.470,0,0),(.395,0,0)],.0135,JE,None,6); toczone([(.013,-.024),(.022,-.014),(.022,.014),(.013,.024)],JE,None,6,mac=mac_x(-.480))
    przod([(-.255,-.400),(.255,-.392),(.255,.016),(-.255,.016)],.0,.030,KL,KR,.003); klocek(-.225,.225,-.062,-.016,-.0185,-.012,KL,k); klocek(*((-.225,-.015) if o else (.015,.225)),-.215,-.085,-.0185,-.012,KL,Q['szary2'])
    for i in range(5): klocek(*((.015,.225) if o else (-.225,-.015)),-.106-i*.030,-.090-i*.030,-.0180,-.012,KL,Q['szary1'])
    for i in range(4): klocek(-.225,.225 if i<3 else .080,-.256-i*.030,-.240-i*.030,-.0180,-.012,KL,Q['szary1'])
def mac_x(x0): return lambda p:(x0+p[1],-p[0],p[2])
@wisi
@mebel
def p_drazek_a(): _drazek(CZa,1)
@wisi
@mebel
def p_drazek_b(): _drazek(LB,0)
@wisi
@mebel
def p_cennik():   # tablica z cenami: czarna, w ramie z jesionu, wsuwane jasne listewki: z lewej nazwa, z prawej cena; y=0 to dół
    import B2; O=[(-.560,0),(.560,0),(.560,.680),(-.560,.680)]; B2.ramka(ccw(O),.042,-.002,.034,JE,None,None,CZa); klocek(-.230,.230,.560,.606,-.0235,-.012,KL,KR)
    for i,(l,c) in enumerate(((.40,.12),(.30,.10),(.46,.12),(.26,.10),(.36,.12))): y=.448-i*.088; klocek(.470-l*.98,.470,y,y+.034,-.0230,-.012,KL,PO); klocek(-.470,-.470+c,y,y+.034,-.0230,-.012,KL,K_('musztarda') if i==2 else PO)
@mebel
def p_gablotka():   # oszklona szafka na ladę: rama z jesionu, dwie szklane półki, tył od strony obsługi otwarty; pusta
    W,D,H=.290,.150,.560; pl(-W,W,0,.034,-D,D,JE,.005); pl(-W,W,H-.034,H,-D,D,JE,.005)
    for s in (-1,1):
        for z in (-D+.013,D-.013): klocek(*sorted((s*(W-.003),s*(W-.029))),.032,H-.032,z-.012,z+.012,JE)
        klocek(*sorted((s*(W-.012),s*(W-.018))),.032,H-.032,-D+.024,D-.024,SY)
    klocek(-W+.028,W-.028,.032,H-.032,-D+.010,-D+.016,SY); [klocek(-W+.017,W-.017,y,y+.010,-D+.015,D-.016,SY) for y in (.205,.385)]
@wisi
@mebel
def p_listwa_k():   # stalowa listwa z hakami na chochle; pusta; y=0 to oś haków
    klocek(-.420,.420,.012,.052,-.016,-.002,CR)
    for i in range(6): x=-.350+i*.140; rurka([(x,.030,-.012),(x,.004,-.024),(x,-.008,-.036),(x,.006,-.048)],.0060,CR,None,5)
def _raczka(): rurka([(0,-.060,0),(0,.008,0)],.0105,KL,PO,6); rurka([(0,-.300,0),(0,-.056,0)],.0068,CR,None,5); rurka([(0,.004,0),(-.013,.016,0),(0,.030,0),(.013,.016,0),(0,.004,0)],.0050,CR,None,4,False)
@wisi
@mebel
def p_chochla(): _raczka(); toczone([(.010,-.366),(.044,-.350),(.056,-.312),(.056,-.300),(.048,-.300),(.040,-.340),(0,-.352)],CR,None,8,0,-.050)
@wisi
@mebel
def p_lopatka(): _raczka(); przod([(-.016,-.290),(-.044,-.316),(-.044,-.410),(.044,-.410),(.044,-.316),(.016,-.290)],0,.009,CR,None,.002)
@wisi
@mebel
def p_widelec(): _raczka(); przod([(-.012,-.280),(-.034,-.306),(-.034,-.330),(.034,-.330),(.034,-.306),(.012,-.280)],0,.012,CR,None,.002); [klocek(x-.007,x+.007,-.420,-.326,-.005,.005,CR) for x in (-.026,0,.026)]
# ---------- szatnia: różne kroje, nie tylko barwy (uwaga autora) ----------
# Bryła jest prosta (barki opadają, rękawy leżą przy bokach, dół układa się w fałdy), a klapy, guziki, kieszenie, paski i wzór tkaniny są na teksturze p-ubrania (mal_N.ubrania): komórka 160×128 px = przód, tył i rękaw z kołnierzem.
UB='abcdefghijklmno'; _UX=(1,.72,.36,0,-.36,-.72,-1,-.72,-.36,0,.36,.72); _UZ=(0,.72,.96,1,.96,.72,0,.72,.96,1,.96,.72)
def _pier(y,w,d,f=0,cx=0,cz=0,n=12): return [(cx+w*a,y,cz+(1 if 0<k<6 else -1)*(d*b+f*(0,1,-1,1,-1,1)[k%6]*(k%6>0))) for k,(a,b) in enumerate(zip(_UX,_UZ))]
def _tkan(lit,R,pole,sk=(1,1,1),dol=True,gora=True):   # siatka z pierścieni od dołu do góry; UV z długości po obwodzie, więc wzór nie jest rozciągnięty
    c=UB.index(lit); ox,oy=c%3*160,c//3*128; m=len(R[0]); V=[tuple(np.array(q)*sk) for r in R for q in r]; F=[]; U=[]; PX=106.; uv=lambda x,y:((ox+x)/480,1-(oy+y)/640)
    def luk(r,sr,ks): 
        o={sr:0.}
        for kier in (1,-1):
            a=0.; k=sr
            while k+kier in ks: q,z=np.array(r[k%m]),np.array(r[(k+kier)%m]); a+=np.hypot(q[0]-z[0],q[2]-z[2]); k+=kier; o[k]=a*kier
        return o
    for i in range(len(R)-1):
        for k in range(m):
            F.append([i*m+k,(i+1)*m+k,(i+1)*m+(k+1)%m,i*m+(k+1)%m]); u=[]
            for r,kk in ((i,k),(i+1,k),(i+1,k+1),(i,k+1)):
                y=R[r][kk%m][1]
                if pole=='tulow': L=luk(R[r],3 if k<6 else 9,range(0,7) if k<6 else range(6,13)); u.append(uv((96 if k<6 else 32)+max(-31,min(31,-L[kk]*PX)),4-y*105))
                else: L=luk(R[r],0,range(0,m+1)); u.append(uv(129+min(30,L[kk]*PX),(4-y*105) if pole=='rekaw' else 84+(-.045-y)*105))
            U.append(u)
    for ok,i in ((dol,0),(gora,len(R)-1)):
        if ok: f=[i*m+k for k in range(m)]; f=f if i==0 else f[::-1]; F.append(f); U.append([uv(140,(120 if i==0 else 20 if pole=='rekaw' else 78)) for _ in f])
    dodaj(V,F,'p-ubrania',U,75,None)
def _ubranie(lit,dl,dol=.215,talia=.178,gr=1.,koln=1.,rek=.60,sk=(1,1,1),kaptur=False,szal=None,rekg=1.):   # dl długość, dol pół szerokości u dołu, gr grubość tkaniny
    n0=len(CZ); b=[(-dl,dol,.052,.011),(-dl+.02,dol+.002,.055,.012)]; 
    if dl>.9: b+=[(-.76,dol*.55+talia*.45,.053,.008)]
    b+=[(-.52,talia+.004,.050,.004),(-.42,talia,.048,.001),(-.300,.180,.048,0),(-.190,.186,.045,0),(-.138,.176,.041,0),(-.100,.118,.037,0),(-.074,.058,.030,0)]
    _tkan(lit,[_pier(y,w,d*gr,f) for y,w,d,f in b],'tulow',sk)
    for q in (-1,1):
        P=[(-rek,.223,-.024,.038,.027),(-rek+.03,.223,-.022,.041,.030),(-.42,.222,-.012,.043,.031),(-.27,.206,-.004,.046,.033),(-.165,.176,0,.040,.031),(-.122,.150,0,.022,.018)]
        _tkan(lit,[[(q*x+w*rekg*cos(a),y,z+d*rekg*sin(a)) for a in [(k+.5)*pi/3 for k in range(6)]] for y,x,z,w,d in P],'rekaw',sk)
    K=[(-.150,.098*koln,.050*koln),(-.132,.108*koln,.056*koln),(-.066,.076*koln**.5,.047*koln**.5),(-.052,.066,.040),(-.062,.052,.028)]; _tkan(lit,[_pier(y,w,d) for y,w,d in K],'kolnierz',sk)
    if kaptur: _tkan(lit,[_pier(y,w,d,0,0,z) for y,w,d,z in ((-.345,.030,.010,.054),(-.300,.092,.024,.058),(-.180,.112,.034,.056),(-.088,.086,.026,.044))],'kolnierz',sk)
    if szal:
        for q,h in ((-1,-.60),(1,-.49)): przod([(q*.018,h),(q*.066,h+.01),(q*.074,-.145),(q*.034,-.145)][::q],-.0560,.030,KL,szal,.003)
    rurka([(0,-.080,0),(.004,-.046,0),(.024,-.018,0),(.022,.012,0),(0,.0245,0),(-.022,.010,0)],.0065,CR,None,5)
@wisi
@mebel
def p_palto_a(): _ubranie('a',1.08)
@wisi
@mebel
def p_palto_b(): _ubranie('b',1.04,.212,.180)
@wisi
@mebel
def p_palto_c(): _ubranie('c',1.06,.226,.166)
@wisi
@mebel
def p_palto_d(): _ubranie('d',.78,.200,.186)
@wisi
@mebel
def p_palto_e(): _ubranie('e',.80,.204,.184)
@wisi
@mebel
def p_palto_f(): _ubranie('f',.84,.214,.192,1.18,1.18,.58,rekg=1.12)
@wisi
@mebel
def p_palto_g(): _ubranie('g',1.12,.226,.158)
@wisi
@mebel
def p_palto_h(): _ubranie('h',.98,.232,.200,1.16,1.50,.58,rekg=1.26)
@wisi
@mebel
def p_palto_i(): _ubranie('i',.76,.200,.184)
@wisi
@mebel
def p_palto_j(): _ubranie('j',1.02,.262,.164,szal=K_('cegla2'))
@wisi
@mebel
def p_palto_k(): _ubranie('k',.90,.224,.190,kaptur=True)
@wisi
@mebel
def p_palto_l(): _ubranie('l',.98,.254,.162)
@wisi
@mebel
def p_palto_m(): _ubranie('m',.70,.192,.186)
@wisi
@mebel
def p_palto_n(): _ubranie('n',.84,.216,.186,sk=(.74,.76,.86),kaptur=True)
@wisi
@mebel
def p_palto_o(): _ubranie('o',.92,.216,.192,1.18,1.18,.60,rekg=1.12)
@wisi
@mebel
def p_ramiaczko():   # puste ramiączko z orzecha
    przod([(-.205,-.150),(-.198,-.166),(0,-.112),(.198,-.166),(.205,-.150),(.030,-.070),(-.030,-.070)],0,.018,OR,None,.003); rurka([(0,-.080,0),(.004,-.046,0),(.024,-.018,0),(.022,.012,0),(0,.0245,0),(-.022,.010,0)],.0065,CR,None,5)
@mebel
def p_beret(): toczone([(.070,0),(.082,.010),(.118,.030),(.112,.050),(.050,.062),(.010,.064),(.008,.076),(0,.077)],KL,K_('granat'),8)
@mebel
def p_uszanka():   # futrzana czapka z klapkami związanymi na górze
    loft([(0,[(x*.100,z*.118) for x,z in osm(1)]),(.012,[(x*.108,z*.126) for x,z in osm(1)]),(.080,[(x*.110,z*.128) for x,z in osm(1)]),(.092,[(x*.094,z*.112) for x,z in osm(1)]),(.135,[(x*.082,z*.100) for x,z in osm(1)]),(.150,[(x*.050,z*.066) for x,z in osm(1)])],KL,K_('ziemia'),50)
@mebel
def p_szalik():   # złożony szalik w dwa pasy
    pl(-.110,.110,0,.034,-.080,.080,KL,.008,K_('cegla2')); pl(-.106,.106,.030,.062,-.0765,.0765,KL,.008,K_('cegla2')); [klocek(x-.012,x+.012,.003,.0645,-.0825,.0825,KL,KR) for x in (-.050,.050)]

# ================= PARTER, ZAPLECZE (2026-12-28): bagażownia, sprzątanie, korytarz i przyjęcie dostaw, spiżarnia, schody, windy, przedsionek toalet =================
JU='p-juta'; KT='p-karton'; GU='p-guma'
def _regal_b(w,ys,k,g=.250):   # metalowy regał z kątowników: cztery nogi, półki z rantem; pusty
    for sx in (-1,1):
        for z in (-g+.018,g-.018): klocek(*sorted((sx*w,sx*(w-.036))),0,1.900,z-.018,z+.018,KL,k)
    for y in ys: pl(-w+.012,w-.012,y-.034,y,-g+.010,g-.010,KL,.005,k)
@mebel
def p_regal_b(): _regal_b(.900,(.140,.760,1.380,1.870),K_('szary2'))
@mebel
def p_regal_t(): _regal_b(.780,(.140,.600,1.060,1.520,1.870),K_('szary2'),.220)
@mebel
def p_regal_po(): _regal_b(.700,(.140,.500,.860,1.220,1.580,1.870),PO,.230)
@mebel
def p_kufer():   # podróżny kufer: ciemna fibra, drewniane listwy, blaszane narożniki i zamek
    pl(-.440,.440,.020,.460,-.250,.250,KL,.014,K_('butelka')); pl(-.446,.446,.330,.352,-.256,.256,KL,0,CZa)
    for x in (-.240,.240): klocek(x-.026,x+.026,.012,.476,-.264,.264,OR)
    for sx in (-1,1):
        for sz in (-1,1): [klocek(*sorted((sx*.372,sx*.452)),y0,y1,*sorted((sz*.192,sz*.262)),*MB) for y0,y1 in ((.010,.078),(.402,.470))]
    pl(-.050,.050,.270,.400,-.276,-.250,*MB[:1],.004,MB[1]); [rurka([(s*.440,.250,-.080),(s*.480,.235,-.060),(s*.480,.235,.060),(s*.440,.250,.080)],.013,KL,CZa,5) for s in (-1,1)]
@mebel
def p_zsyp():   # szyb na pościel od podłogi do sufitu: prawdziwy, ciemny otwór i uchylna klapa na dolnym zawiasie; y=0 to podłoga
    W,D,H=.350,.480,3.330; k=PO; pl(-W,W,0,.860,-D,-.004,KL,.008,k); pl(-W,W,1.480,H,-D,-.004,KL,.008,k)
    for s in (-1,1): klocek(*sorted((s*W,s*.270)),.856,1.484,-D+.001,-.004,KL,k)
    klocek(-.272,.272,.856,1.484,-.060,-.012,'s-czern')
    for a in ((-.300,.300,.826,.866),(-.300,.300,1.474,1.514),(-.300,-.262,.866,1.474),(.262,.300,.866,1.474)): klocek(*a,-D-.014,-D+.010,CR)
    def kl(): pl(-.255,.255,0,.585,-.024,0,CR,.005); uchwyt(0,.500,-.024,.20,False,*MB)
    c,s=cos(radians(22)),sin(radians(22)); mocuj(kl,lambda p:(p[0],.872+p[1]*c+p[2]*s,-D+.004-p[1]*s+p[2]*c))
@mebel
def p_zlew_g():   # niski zlew gospodarczy na wiadro: emaliowana niecka na dwóch murkach, kran wysoko na ścianie
    q=lambda w,a,b:[(-w,a),(w,a),(w,b),(-w,b)]
    for s in (-1,1): klocek(*sorted((s*.225,s*.160)),0,.310,-.400,-.030,'s-plytki-blekit')
    loft([(.290,q(.250,-.440,-.012)),(.500,q(.285,-.480,-.004)),(.520,q(.285,-.480,-.004)),(.520,q(.240,-.435,-.050)),(.330,q(.205,-.395,-.080))],KL,PO,30); toczone([(.030,.326),(.030,.334),(0,.334)],CR,None,8,0,-.240)
    mocuj(lambda:kran([(0,.006,-.008),(0,.050,-.090),(0,.040,-.190),(0,.005,-.220)],False),przes(0,.900,-.038)); rurka([(0,.880,-.014),(0,.500,-.026)],.020,CR,None,6)
@mebel
def p_wiadro():   # ocynkowane wiadro z pałąkiem
    toczone([(.095,0),(.105,.006),(.140,.270),(.152,.274),(.152,.286),(.132,.286),(.098,.030),(0,.030)],CR,None,8); rurka([(-.146,.262,0),(-.150,.330,.055),(-.080,.395,.085),(.080,.395,.085),(.150,.330,.055),(.146,.262,0)],.009,CR,None,5)
def _kij(k,h=1.180): rurka([(0,0,0),(0,-h,0)],.0140,JE,None,6); toczone([(.0140,-.032),(.021,-.024),(.021,.010),(0,.014)],KL,k,6)
@wisi
@mebel
def p_szczotka():   # szczotka ulicówka, wisi na listwie; y=0 to góra kija
    _kij(LB); pl(-.170,.170,-1.235,-1.170,-.032,.032,OR,.006); loft([(-1.310,[(-.180,-.040),(.180,-.040),(.180,.040),(-.180,.040)]),(-1.230,[(-.158,-.024),(.158,-.024),(.158,.024),(-.158,.024)])],KL,K_('ziemia'),30)
@wisi
@mebel
def p_mop():   # sznurkowy mop: gruby pęk z kilku pasm
    _kij(K_('granat')); toczone([(.030,-1.190),(.036,-1.180),(.036,-1.130),(0,-1.125)],CR,None,6)
    O=[(cos(a)*r,sin(a)*r) for a,r in zip(np.arange(12)*pi/6,[1,.72]*6)]; loft([(-1.420,[(x*.095,z*.060) for x,z in O]),(-1.300,[(x*.080,z*.056) for x,z in O]),(-1.182,[(x*.030,z*.030) for x,z in O])],KL,K_('piasek'),60)
@wisi
@mebel
def p_listwa_s():   # listwa na szczotki: deska i pięć gumowych zacisków; y=0 to oś zacisków
    pl(-.560,.560,-.045,.045,-.026,-.002,OR,.006)
    for i in range(4): x=-.420+i*.280; [klocek(*sorted((x+s*.016,x+s*.034)),-.020,.020,-.066,-.024,KL,CZa) for s in (-1,1)]
@mebel
def p_wozek_s():   # wózek do sprzątania: rama z rurek, dwie półki, płócienny worek z boku; wiadro i reszta osobno
    for z in (-.220,.220): rurka([(-.420,.110,z),(-.420,.920,z)],.016,CR,None,6); rurka([(.160,.110,z),(.160,.860,z)],.016,CR,None,6)
    rurka([(-.420,.900,-.220),(-.490,.955,-.220),(-.490,.955,.220),(-.420,.900,.220)],.018,KL,CZa,6)
    for y in (.150,.610): pl(-.436,.176,y-.026,y,-.226,.226,KL,.006,K_('niebieski'))
    rurka([(.160,.850,-.220),(.500,.850,-.220),(.500,.850,.220),(.160,.850,.220)],.015,CR,None,6); q=lambda a,b,c:[(a,-c),(b,-c),(b,c),(a,c)]; loft([(.200,q(.215,.445,.150)),(.240,q(.195,.470,.180)),(.846,q(.178,.492,.212)),(.866,q(.178,.492,.212)),(.866,q(.206,.462,.182)),(.420,q(.215,.450,.165))],JU,None,35)
    for x in (-.420,.160):
        for z in (-.220,.220): toczone([(.030,-.016),(.052,-.010),(.052,.010),(.030,.016)],KL,CZa,8,mac=lambda p,x=x,z=z:(x+p[0],.052-p[2],z+p[1])); klocek(x-.012,x+.012,.050,.124,z-.026,z+.026,CR)
@mebel
def p_kosz_b():   # płócienny kosz na bieliznę na kółkach; pusty
    q=lambda w,d:[(-w,-d),(w,-d),(w,d),(-w,d)]; loft([(.130,q(.280,.190)),(.180,q(.310,.215)),(.760,q(.345,.245)),(.760,q(.318,.218)),(.190,q(.285,.190))],JU,None,30)
    rurka([(sx*.350,.765,sz*.250) for sx,sz in ((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1),(1,-1))],.017,CR,None,6,False)
    for sx in (-1,1):
        for sz in (-1,1): x,z=sx*.300,sz*.200; rurka([(sx*.350,.765,sz*.250),(x,.110,z)],.014,CR,None,6); toczone([(.030,-.016),(.054,-.010),(.054,.010),(.030,.016)],KL,CZa,8,mac=lambda p,x=x,z=z:(x+p[0],.054-p[2],z+p[1])); klocek(x-.012,x+.012,.050,.126,z-.026,z+.026,CR)
@mebel
def p_bielizna():   # zmięta pościel do kosza; dół płaski
    O=[(cos(a)*r,sin(a)*r) for a,r in zip(np.arange(10)*pi/5,(1,.86,1.05,.9,1,.94,1.06,.88,1.02,.92))]; loft([(0,[(x*.255,z*.165) for x,z in O]),(.090,[(x*.268,z*.176) for x,z in O]),(.160,[(x*.200,z*.130) for x,z in O]),(.196,[(x*.090-.03,z*.060) for x,z in O])],KL,PO,70)
def _stos(L,w,d):   # równo złożone rzeczy: każda sztuka to jeden pękaty klocek, z przodu widać zagięcie
    y=0
    for i,(h,k) in enumerate(L): e=(.006,-.004,.003,-.007,.004)[i%5]; pl(-w+e,w+e,y-.006*(i>0),y+h,-d,d,KL,.014,k); y+=h
@mebel
def p_posciel_a(): _stos([(.056,PO),(.056,PO),(.050,K_('blekit')),(.050,K_('blekit'))],.200,.155)
@mebel
def p_posciel_b(): _stos([(.064,PO),(.064,PO),(.064,PO)],.200,.155)
@mebel
def p_posciel_c(): _stos([(.072,K_('cegla2')),(.072,K_('musztarda2')),(.072,K_('butelka'))],.210,.160)   # koce
@mebel
def p_reczniki(): _stos([(.040,PO),(.040,K_('szalwia2')),(.040,PO),(.040,K_('szalwia2')),(.040,PO)],.140,.110)
@mebel
def p_rolka(): toczone([(.052,0),(.056,.004),(.056,.092),(.052,.096),(.020,.096),(.020,.060),(0,.060)],KL,K_('szary1'),8)   # szary papier
@mebel
def p_drobne():   # talerzyk na drobne
    toczone([(.050,0),(.055,.004),(.088,.016),(.088,.022),(.050,.012),(0,.012)],KL,PO,8); [toczone([(.013,.011),(.013,.016),(0,.016)],m,k,6,x,z) for x,z,(m,k) in ((-.02,.01,MB),(.024,-.012,(CR,None)),(.006,.034,(CR,None)),(-.012,-.028,MB))]
@wisi
@mebel
def p_znak_m(): przod([(-.095,.165),(.095,.165),(0,0)],-.012,.020,*MB,.003)   # trójkąt: toaleta męska
@wisi
@mebel
def p_znak_k(): przod([(cos(a)*.088,.088+sin(a)*.088) for a in np.arange(12)*pi/6],-.012,.020,*MB,.003)   # kółko: toaleta damska
@mebel
def p_odkurzacz():   # odkurzacz z epoki: stalowa kiełbasa na dwóch płozach, gruby wąż i rura ssąca na podłodze
    mocuj(lambda:toczone([(0,-.290),(.070,-.286),(.112,-.240),(.116,-.120),(.116,.150),(.100,.215),(.050,.236),(0,.236)],KL,K_('butelka'),8),lambda p:(p[1],.160+p[2],p[0])); mocuj(lambda:toczone([(.119,-.130),(.121,-.124),(.121,-.096),(.119,-.090)],CR,None,8),lambda p:(p[1],.160+p[2],p[0]))
    for z in (-.075,.075): rurka([(-.250,.030,z),(-.215,.014,z),(.170,.014,z),(.205,.030,z)],.012,CR,None,6); [klocek(x-.016,x+.016,.008,.080,z-.018,z+.018,CR) for x in (-.150,.110)]
    rurka([(-.120,.268,0),(-.090,.318,0),(.040,.318,0),(.070,.268,0)],.014,KL,CZa,6)
    rurka([(.225,.160,0),(.330,.170,.010),(.400,.120,-.060),(.380,.045,-.180),(.250,.030,-.270),(.060,.030,-.300)],.026,KL,CZa,7); rurka([(.070,.030,-.300),(-.420,.030,-.300)],.017,CR,None,6); pl(-.500,-.415,.004,.050,-.420,-.180,KL,.006,CZa)
@wisi
@mebel
def p_gasnica():   # gaśnica proszkowa na uchwycie; y=0 to dno butli
    toczone([(.066,0),(.074,.008),(.074,.400),(.055,.452),(.024,.470),(.024,.500),(0,.500)],KL,K_('bordo2'),8,0,-.086); pl(-.030,.030,.496,.540,-.116,-.056,KL,.004,CZa); pl(-.020,.020,.540,.560,-.190,-.060,KL,.003,CZa)
    rurka([(.026,.520,-.086),(.092,.500,-.092),(.104,.400,-.096),(.098,.190,-.096)],[.012,.012,.012,.018],KL,CZa,6); pl(-.055,.055,.170,.290,-.1640,-.1450,KL,0,K_('papier')); [klocek(-.040,.040,y,y+.040,-.030,-.001,CR) for y in (.100,.360)]
@wisi
@mebel
def p_hydrant():   # szafka hydrantowa z białą literą H i małą szybką
    pl(-.330,.330,0,.660,-.200,-.002,KL,.010,K_('bordo2')); pl(-.296,.296,.034,.626,-.214,-.196,KL,.005,K_('bordo2')); [klocek(x-.030,x+.030,.200,.480,-.2220,-.2130,KL,PO) for x in (-.095,.095)]; klocek(-.066,.066,.310,.370,-.2215,-.2130,KL,PO); uchwyt(.240,.330,-.214,.10,True)
@wisi
@mebel
def p_tablica_o():   # korkowa tablica ogłoszeń: grafik, kartki różnej wielkości, każda na pinezce
    pl(-.500,.500,0,.700,-.018,-.002,'s-korek'); [pl(*a,-.034,-.001,OR,.004) for a in ((-.530,.530,-.030,.004),(-.530,.530,.696,.730),(-.530,-.496,.004,.696),(.496,.530,.004,.696))]
    for i,(x0,x1,y0,y1,k) in enumerate(((-.420,-.070,.330,.600,'papier'),(-.380,-.210,.070,.290,'krem'),(-.150,.020,.100,.300,'papier'),(.040,.230,.380,.620,'krem'),(.280,.430,.440,.650,'papier'),(.100,.400,.120,.330,'papier'))):
        klocek(x0,x1,y0,y1,-.0250,-.0175,KL,K_(k)); [klocek(x0+.024,x1-.024-(j%2)*.03,y1-.050-j*.040,y1-.038-j*.040,-.0275,-.0245,KL,K_('szary3')) for j in range(3)]; klocek((x0+x1)/2-.009,(x0+x1)/2+.009,y1-.022,y1-.004,-.034,-.024,KL,LB if i%2 else K_('niebieski'))
@wisi
@mebel
def p_zegar_k():   # zegar kontrolny do odbijania kart pracy: orzechowa skrzynka, tarcza i szczelina na kartę
    pl(-.180,.180,0,.560,-.150,-.002,OR,.010); przod([(a,.390+b) for a,b in osm(.128)],-.157,.020,*MB,.003); przod([(a,.390+b) for a,b in osm(.108)],-.167,.010,KL,PO,0)
    for a,l,g in ((radians(52),.060,.010),(radians(-60),.088,.007)): d=(sin(a),cos(a)); przod([(d[0]*l-d[1]*g/1.5,.390+d[1]*l+d[0]*g/1.5),(d[0]*l+d[1]*g/1.5,.390+d[1]*l-d[0]*g/1.5),(d[1]*g,.390-d[0]*g),(-d[1]*g,.390+d[0]*g)],-.174,.006,KL,CZa,0)
    pl(-.080,.080,.120,.200,-.200,-.146,CR,.006); klocek(-.050,.050,.190,.2045,-.186,-.166,KL,CZa); pl(-.110,.110,.030,.070,-.158,-.146,*MB[:1],0,MB[1])
@wisi
@mebel
def p_karty():   # kieszonki na karty pracy: dwie kolumny, w większości jest karta, każda wystaje inaczej
    pl(-.180,.180,0,.720,-.030,-.002,OR,.006)
    for i in range(2):
        for j in range(7):
            x,y=-.084+i*.168,.040+j*.096; pl(x-.066,x+.066,y,y+.054,-.056,-.028,CR,.003)
            if (i*3+j*2)%7 not in (3,): klocek(x-.050,x+.050,y+.020,y+.076+((i*5+j*3)%4)*.004,-.050,-.038,KL,K_('krem' if (i+j)%3 else 'papier'))
@mebel
def p_kanka():   # bańka na mleko
    toczone([(.140,0),(.150,.010),(.150,.340),(.100,.430),(.090,.480),(.112,.500),(.112,.520),(.060,.545),(0,.548)],CR,None,8); [rurka([(s*.112,.350,-.046),(s*.190,.400,-.040),(s*.190,.400,.040),(s*.112,.350,.046)],.012,CR,None,5) for s in (-1,1)]; rurka([(-.045,.535,0),(-.040,.580,0),(.040,.580,0),(.045,.535,0)],.010,CR,None,5)
@mebel
def p_mleko(): toczone([(.036,0),(.040,.006),(.040,.120),(.018,.180),(.018,.205)],KL,PO,7); toczone([(.023,.200),(.024,.224),(0,.226)],CR,None,7)   # butelka mleka z kapslem z folii
@mebel
def p_mata(): plan([(-.450,-.300),(.450,-.300),(.450,.300),(-.450,.300)],.007,.014,GU,None,.004)
@mebel
def p_chlodnia():   # chłodnia: komora z emaliowanych płyt, grube drzwi na wielkich zawiasach, dźwignia i termometr
    W,D,H=1.180,1.120,2.300; pl(-W,W,.060,H,-D,D,KL,.012,PO); klocek(-W+.03,W-.03,0,.070,-D+.03,D-.03,KL,CZa); [klocek(x-.010,x+.010,.080,H-.03,-D-.006,-D+.004,CR) for x in (-.760,.760)]
    pl(-.560,.560,.090,2.130,-D-.030,-D+.010,CR,.006); pl(-.500,.500,.150,2.070,-D-.120,-D-.024,KL,.020,PO)
    for y in (.450,1.720): pl(-.640,-.280,y-.045,y+.045,-D-.146,-D-.110,CR,.006); rurka([(-.600,y-.075,-D-.096),(-.600,y+.075,-D-.096)],.032,CR,None,6)
    pl(.330,.450,1.020,1.180,-D-.140,-D-.112,CR,.005); rurka([(.390,1.100,-D-.125),(.390,1.100,-D-.205),(.200,1.040,-D-.215),(.120,1.010,-D-.215)],.022,KL,CZa,6)
    toczone([(.075,-.004),(.075,.022),(.060,.028),(0,.028)],CR,None,8,mac=okr(.660,1.620,-D)); przod([(.660+a,1.620+b) for a,b in osm(.056)],-D-.030,.006,KL,PO,0); przod([(.655,1.616),(.664,1.612),(.690,1.655)],-D-.035,.006,KL,LB,0)
@mebel
def p_worek():   # stojący worek z juty, związany u góry
    O=lambda w,d:[(-w,-d*.55),(-w*.6,-d),(w*.6,-d),(w,-d*.55),(w,d*.55),(w*.6,d),(-w*.6,d),(-w,d*.55)]; loft([(0,O(.190,.140)),(.080,O(.232,.172)),(.340,O(.225,.165)),(.520,O(.165,.120)),(.590,O(.056,.044)),(.612,O(.050,.040)),(.680,O(.110,.060))],JU,None,60); toczone([(.052,.586),(.062,.590),(.062,.612),(.052,.616)],KL,LB,8,splaszcz=.82)
@mebel
def p_worek_l():   # pełny worek leżący, do układania w stos
    O=lambda w,d:[(-w,-d*.6),(-w*.8,-d),(w*.8,-d),(w,-d*.6),(w,d*.6),(w*.8,d),(-w*.8,d),(-w,d*.6)]; loft([(0,O(.330,.200)),(.070,O(.370,.235)),(.120,O(.345,.215)),(.150,O(.270,.150))],JU,None,60)
@mebel
def p_beczka():   # beczka na kapustę: klepki i trzy obręcze, na wierzchu denko z kamieniem
    toczone([(.225,0),(.245,.010),(.292,.300),(.292,.500),(.250,.790),(.250,.800),(.222,.800),(.222,.745),(0,.745)],OR,None,10); [toczone([(r-.024,y-.026),(r+.010,y-.024),(r1+.010,y+.024),(r1-.024,y+.026)],CR,None,10) for r,r1,y in ((.257,.264,.140),(.298,.298,.400),(.262,.256,.690))]
    toczone([(.070,.744),(.096,.764),(.088,.810),(.040,.830),(0,.830)],KL,K_('szary2'),6,.02,-.01)
@mebel
def p_sloik_d():   # duży słój ogórków
    toczone([(.085,0),(.092,.008),(.092,.220),(.066,.262),(.066,.272),(0,.272)],KL,K_('szalwia'),8); toczone([(.072,.268),(.074,.274),(.074,.300),(.068,.306),(0,.306)],CR,None,8); klocek(-.048,.048,.080,.160,-.0905,-.076,KL,K_('papier'))
@mebel
def p_waga_m():   # waga dziesiętna: niska platforma, słup, belka z przesuwanym ciężarkiem
    pl(-.260,.260,.040,.130,-.360,.200,KL,.010,K_('butelka')); pl(-.236,.236,.128,.146,-.340,.170,GU); [toczone([(.045,0),(.050,.006),(.050,.036),(0,.044)],KL,CZa,6,x,z) for x in (-.190,.190) for z in (-.290,.140)]
    pl(-.120,.120,.046,.120,.180,.310,KL,.008,K_('butelka')); pl(-.055,.055,.100,1.060,.190,.290,KL,.010,K_('butelka')); pl(-.300,.300,1.056,1.090,.180,.300,KL,.006,K_('butelka')); klocek(-.310,.310,1.150,1.180,.226,.254,*MB); [klocek(x-.014,x+.014,1.085,1.155+.02*(x<0),.222,.258,CR) for x in (-.180,.180)]; pl(.040,.100,1.128,1.202,.212,.268,CR,.004); toczone([(.036,1.090),(.040,1.094),(.040,1.146),(.030,1.152)],CR,None,8,-.262,.240)
@mebel
def p_wozek_t():   # platforma na towar: deski w stalowej ramie, pałąk do pchania
    pl(-.330,.330,.190,.220,-.520,.520,CR,.005); [klocek(-.312+i*.210,-.312+i*.210+.204,.218,.240,-.506,.506,JE) for i in range(3)]; rurka([(-.290,.200,.500),(-.290,.920,.560),(-.220,.985,.565),(.220,.985,.565),(.290,.920,.560),(.290,.200,.500)],.018,CR,None,6)
    for x in (-.240,.240):
        for z in (-.390,.390): toczone([(.045,-.024),(.080,-.016),(.080,.016),(.045,.024)],KL,CZa,8,mac=lambda p,x=x,z=z:(x+p[1],.080-p[0],z+p[2])); [klocek(x+q*.032-.005,x+q*.032+.005,.070,.196,z-.024,z+.024,CR) for q in (-1,1)]; rurka([(x-.040,.080,z),(x+.040,.080,z)],.047,CR,None,8)
@mebel
def p_wozek_r():   # taczka magazynowa stojąca na łopatce
    for s in (-1,1): rurka([(s*.170,.006,.056),(s*.170,1.050,.100),(s*.170,1.130,.190)],.017,CR,None,6); rurka([(s*.170,1.100,.158),(s*.170,1.150,.214)],.022,KL,CZa,6); toczone([(.050,-.026),(.110,-.020),(.110,.020),(.050,.026)],KL,CZa,8,mac=lambda p,s=s:(s*.236+p[1],.110-p[0],.130+p[2]))
    pl(-.200,.200,0,.014,-.200,.070,CR,.003); rurka([(-.236,.110,.130),(.236,.110,.130)],.014,CR,None,6); [klocek(-.166,.166,y,y+.040,.046+y*.040,.066+y*.040,CR) for y in (.200,.480,.760)]; [klocek(s*.170-.009,s*.170+.009,.085,.135,.056,.139,CR) for s in (-1,1)]
def _karton(w,h,d): pl(-w,w,0,h,-d,d,KT,.004); klocek(-.028,.028,h*.72,h+.0025,-d-.0025,d+.0025,KL,K_('piasek2')); klocek(-w*.72,-w*.18,h*.22,h*.52,-d-.0030,-d+.004,KL,K_('papier'))
@mebel
def p_karton_a(): _karton(.225,.300,.165)
@mebel
def p_karton_b(): _karton(.165,.210,.140)
@mebel
def p_schody():   # klatka schodowa: z parteru w górę (dwa biegi po 10 stopni) i w dół do piwnicy; środek w duszy schodów, z=0 to pierwszy stopień, y=0 to parter
    LS='s-lastryko-prl'; h,g=.180,.300; G=.165
    def bieg(x0,x1,y0,kier,z0):   # kier=1: w głąb (+z); przekrój schodkowy z płytą pod spodem
        P=[(z0,y0)]; z,y=z0,y0
        for i in range(10):
            y+=h; P.append((z,y))
            if i<9: z+=kier*g; P.append((z,y))
        P+=[(z+.030,y-.012),(z+.030,y-h-G),(z0+.120,y0-.004)] if y0==0 else [(z-.012,y),(z-.012,y-h-G),(z0,y0-G),(z0+.040,y0-.100),(z0+.040,y0-.012),(z0,y0-.012)]; P=P if y0==0 else P[1:]
        bokd(P,(x0+x1)/2,x1-x0,LS,None,0)
    E=.100; L=-1.668; R=1.672; bieg(L,-E,0,1,0); bieg(E,R,1.800,-1,2.708); bieg(E,R-.040,-1.800,-1,2.708)
    pl(L-.006,R+.006,1.600,1.800,2.712,4.890,LS); pl(L,R-.040,-2.000,-1.800,2.712,4.855,LS)
    klocek(-E-.030,R+.004,-1.990,-.002,4.845,4.893,'beton'); klocek(R-.030,R+.002,-1.990,-.002,.020,4.865,'beton'); klocek(-E-.030,-E,-1.990,-.002,.020,2.720,'beton')
    klocek(L-.004,L+.030,-1.990,-.020,2.730,4.840,'beton')   # ściana piwnicy przy dolnym spoczniku
    def por(x,y0,z0,y1,z1,sl):   # balustrada: jesionowa poręcz, czarne pręty co stopień, co drugi falisty; sl: słupki sięgające stopni (z, y stopnia)
        Y=lambda z:y0+(y1-y0)*(z-z0)/(z1-z0); B=(KL,CZa); rurka([(x,y0+.920,z0),(x,y1+.920,z1)],.031,JE,None,6); [rurka([(x,y0+q,z0),(x,y1+q,z1)],.0165,*B,4) for q in (.860,.130)]
        n=int(round(abs(z1-z0)/.150)); 
        for i in range(1,n):
            z=z0+(z1-z0)*i/n; a,b=Y(z)+.125,Y(z)+.865
            if i%4==2: rurka([(x,a+(b-a)*t,z+.030*w) for t,w in ((0,0),(.2,1),(.4,-1),(.6,1),(.8,-1),(1,0))],.0105,*B,4)
            else: klocek(x-.0075,x+.0075,a,b,z-.007,z+.007,*B)
        for z,y in sl: klocek(x-.014,x+.014,y-.012,Y(z)+.900,z-.016,z+.016,*B)
    q=E+.050; N=(.120,1.335,2.580); st=lambda y0,z:y0+h*(int(z/g)+1)
    por(-q,.120,.060,1.750,2.780,[(z,st(0,z)) for z in N]); por(q,1.920,2.650,3.540,-.050,[(2.7-z,st(1.8,z)) for z in N]); por(q,-1.680,2.650,-.060,-.050,[(2.7-z,st(-1.8,z)) for z in N])
AL=('metal',None)
def _panel(n,ost):   # wąska stalowa tablica: u góry dzwonek i stop, niżej piętra w dwóch kolumnach, śruby w rogach
    H=.300+(ost+1)//2*.052+.0; pl(-.075,.075,0,H,-.012,-.002,CR,.003); g=lambda x,y,k:przod([(x+a,y+b) for a,b in osm(.0165)],-.018,.018,KL,k,0)
    for i in range(n): g((-.030,.030)[i%2],.060+(i//2)*.052,KR)
    g(0,H-.055,K_('musztarda')); g(0,H-.115,K_('bordo2'))
@wisi
@mebel
def p_panel_a(): _panel(18,18)
@wisi
@mebel
def p_panel_b(): _panel(18,18)
@wisi
@mebel
def p_lustro_w():   # małe, proste lustro na tylnej ścianie, wpuszczone w okleinę, w aluminiowym kancie
    pl(-.260,.260,0,.560,-.014,-.002,CR,.003); klocek(-.246,.246,.014,.546,-.0175,-.010,'p-lustro')
@wisi
@mebel
def p_instrukcja():   # kartka z przepisami dźwigu za szybką: nagłówek i wiersze
    klocek(-.090,.090,0,.250,-.008,-.002,KL,K_('papier')); klocek(-.060,.060,.212,.230,-.0105,-.006,KL,K_('bordo')); [klocek(-.070,.070-(i%3)*.018,.030+i*.028,.038+i*.028,-.0105,-.006,KL,K_('szary3')) for i in range(6)]
@mebel
def p_lampa_w():   # lampa windowa: czarny kołnierz, mleczny klosz i gruby druciany kosz; y=0 to sufit
    toczone([(.085,0),(.110,-.006),(.110,-.050),(0,-.050)][::-1],KL,CZa,8); toczone([(0,-.150),(.045,-.144),(.086,-.110),(.092,-.040),(0,-.040)],SW,None,8)
    for a in (0,pi/2): c,s=cos(a),sin(a); rurka([(r*c,y,r*s) for r,y in ((-.106,-.030),(-.104,-.110),(-.055,-.166),(.055,-.166),(.104,-.110),(.106,-.030))],.0085,CR,None,5)
@mebel
def p_winda_n():   # ścięty narożnik kabiny: pas okleiny między dwiema aluminiowymi listwami, u dołu i u góry listwa; róg ściany w (0,0,0), pomieszczenie w stronę −x, −z
    a=.230; H=2.356; plan([(-a,-.002),(-.002,-a),(-.002,-.002)],H/2,H,'p-winda',None,0); d=.7071
    for t in (.115,.885): x,z=-a+(a-.002)*t,-.002-(a-.002)*t; plan([(x-.024*d-.010*d,z+.024*d-.010*d),(x+.024*d-.010*d,z-.024*d-.010*d),(x+.024*d+.012*d,z-.024*d+.012*d),(x-.024*d+.012*d,z+.024*d+.012*d)],H/2,H-.008,CR,None,.002)
    for y in (.034,H-.038): plan([(-a+.030-.014*d,-.030-.014*d),(-.030-.014*d,-a+.030-.014*d),(-.012,-a+.036),(-a+.036,-.012)],y,.060,CR,None,.002)
@mebel
def p_winda_d():   # drzwi windy od środka: dwuskrzydłowe, malowane na żółtawo, w każdym wąska, ciemna szyba; aluminiowa ościeżnica i próg
    k=K_('piasek'); [klocek(*sorted((s*.700,s*.640)),0,2.200,-.055,-.002,CR) for s in (-1,1)]
    for s in (-1,1):
        kl=lambda a,b,y0,y1:klocek(*sorted((s*a,s*b)),y0,y1,-.036,-.012,KL,k); kl(.004,.250,.012,2.190); kl(.390,.642,.012,2.190); kl(.250,.390,.012,.700); kl(.250,.390,1.780,2.190); klocek(*sorted((s*.248,s*.392)),.695,1.785,-.024,-.018,KL,CZa); [klocek(*a,-.040,-.030,CR) for a in ((*sorted((s*.236,s*.404)),.686,.704),(*sorted((s*.236,s*.404)),1.776,1.794))]
    klocek(-.700,.700,2.196,2.290,-.055,-.002,CR); klocek(-.640,.640,0,.012,-.055,-.002,CR)
@wisi
@mebel
def p_wezwanie():   # czarna tabliczka z jednym stalowym guzikiem przy drzwiach windy na korytarzu
    pl(-.060,.060,0,.190,-.016,-.002,KL,.004,CZa); toczone([(.026,-.004),(.026,.008),(.018,.016),(0,.016)],CR,None,8,mac=okr(0,.095,-.016)); [klocek(x-.006,x+.006,y-.006,y+.006,-.0185,-.014,CR) for x in (-.045,.045) for y in (.016,.174)]
def _cyfra(t):   # numer piętra malowany na drzwiach: grube cyfry z prostych pasków
    P={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}; w,h,g=.045,.150,.022; S_=dict(a=(-w+.002,w-.002,h-g,h-.002),g=(-w+.002,w-.002,h/2-g/2,h/2+g/2),d=(-w+.002,w-.002,.002,g-.002),f=(-w,-w+g,h/2,h),e=(-w,-w+g,0,h/2),b=(w-g,w,h/2,h),c=(w-g,w,0,h/2))
    for i,c in enumerate(t): o=(i-(len(t)-1)/2)*.130; [klocek(o+S_[q][0],o+S_[q][1],S_[q][2],S_[q][3],-.006-.0006*j,-.001,KL,CZa) for j,q in enumerate(P[c])]
@wisi
@mebel
def p_numer_0(): _cyfra('0')
@wisi
@mebel
def p_numer_1(): _cyfra('1')

# ================= PIERWSZE PIĘTRO (2026-12-28), część rzeczy według zdjęć autora =================
@mebel
def p_zyrandol_s():   # żyrandol z epoki: metalowy pierścień i trzy gęste rzędy grubych szklanych sopli, w środku światło; y=0 to sufit
    toczone([(0,-.004),(.050,-.004),(.050,-.030),(.014,-.036),(.014,-.200),(0,-.200)][::-1],CR,None,8); toczone([(0,-.226),(.300,-.226),(.300,-.196),(0,-.188)],CR,None,14); toczone([(0,-.470),(.100,-.460),(.130,-.420),(.130,-.222),(0,-.222)],SW,None,8)
    for R_,n,y1,o in ((.272,17,-.480,0),(.206,13,-.580,.2),(.142,8,-.680,.4)):
        for i in range(n): a=o+2*pi*i/n; x,z=cos(a)*R_,sin(a)*R_; e=.030*((i%3)-1); toczone([(0,y1+e),(.030,y1+.045+e),(.036,y1+.130+e),(.026,-.215),(0,-.215)],'p-sople',None,4,x,z)
def _plakat(k):   # plakat za szkłem w wąskiej aluminiowej ramce; rysunek tylko na teksturze: cztery w rzędzie
    W,H=.300,.450; [klocek(*a,-.030,-.002,CR) for a in ((-W,W,0,.022),(-W,W,2*H-.022,2*H),(-W,-W+.022,.022,2*H-.022),(W-.022,W,.022,2*H-.022))]
    x,y0,y1=W-.018,.018,2*H-.018; V=[(-x,y0,-.018),(x,y0,-.018),(x,y1,-.018),(-x,y1,-.018)]; V=V+[(a,b,-.008) for a,b,_ in V]; u=lambda a,b:((k+.5-a/(2*x)*.96)/4*1.0,(b-y0)/(y1-y0)); F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
    dodaj(V,F,'p-plakaty',[[u(V[i][0],V[i][1]) for i in f] for f in F],30,None)
@wisi
@mebel
def p_plakat_a(): _plakat(0)
@wisi
@mebel
def p_plakat_b(): _plakat(1)
@wisi
@mebel
def p_plakat_c(): _plakat(2)
@wisi
@mebel
def p_plakat_d(): _plakat(3)
@wisi
@mebel
def p_stojak_k():   # stojak na kije: dwie deski na ścianie, dolna z wgłębieniami, górna z wycięciami; pusty; y=0 to podłoga
    [klocek(-.036,.036,y,y+.080,-.012,.064,OR) for y in (.400,1.020)]; pl(-.040,.040,.270,1.140,-.022,-.004,OR,.004); pl(-.330,.330,.260,.300,-.110,-.004,OR,.006); pl(-.330,.330,.300,.350,-.110,-.094,OR,.004); pl(-.330,.330,1.120,1.150,-.030,-.004,OR,.004)
    for i in range(7): x=-.318+i*.106; klocek(x-.012,x+.012,1.112,1.158,-.074,-.026,OR)
@wisi
@mebel
def p_tablica_w():   # tablica wyników: dwa druty z przesuwanymi krążkami, bordowe i kremowe
    pl(-.450,.450,0,.420,-.030,-.002,OR,.008); klocek(-.410,.410,.040,.380,-.036,-.026,KL,K_('butelka'))
    for y,k,n in ((.280,LB,4),(.140,KR,7)):
        rurka([(-.400,y,-.056),(.400,y,-.056)],.007,CR,None,5); [klocek(s*.400-.012,s*.400+.012,y-.012,y+.012,-.064,-.030,CR) for s in (-1,1)]
        for i in range(10): x=-.350+i*.042+(.26 if i>=n else 0); toczone([(0,-.0145),(.026,-.0145),(.026,.0145),(0,.0145)],KL,k,8,mac=lambda p,x=x,y=y:(x+p[1],y-p[0],-.056+p[2]))
@mebel
def p_karty_t():   # talia kart i rozdanie na stole: równa talia, cztery wachlarze koszulką do góry, dwie karty odkryte
    pl(-.032,.032,0,.022,-.045,.045,KL,.002,K_('bordo2'))
    for i,a in enumerate((0,90,180,270)):
        for j in range(3):
            r=radians(a); b=radians(a+(j-1)*16); cx,cz=sin(r)*-.250,cos(r)*-.250; c,s=cos(b),sin(b); y=j*.0022
            plan([(cx+u*c+v*s,cz-u*s+v*c) for u,v in ((-.030,-.044),(.030,-.044),(.030,.044),(-.030,.044))],y+.0016,.0032,KL,K_('bordo2'),0)
@mebel
def p_globus():   # globus na drewnianej stopce: morza szałwiowe, lądy z grubych plam, mosiężna obręcz
    toczone([(.090,0),(.095,.008),(.070,.030),(.018,.040),(.018,.075),(0,.075)],OR,None,8); toczone([(0,.070),(.075,.092),(.125,.150),(.140,.215),(.125,.280),(.075,.338),(0,.360)],KL,K_('blekit'),10)
    P=[(-.152*sin(a),.215-.158*cos(a)) for a in np.linspace(0,pi,9)]; rurka([(x,y,0) for x,y in P],.007,*MB,5)
    for a,b,w,h in ((-.5,.35,.42,.40),(.5,.05,.34,.50),(1.6,.40,.60,.34),(2.5,-.30,.30,.30),(-1.7,-.05,.36,.46)):
        V=[]; 
        for R_ in (.120,.1465): V+=[(R_*cos(b+dv*h)*sin(a+du*w),.215+R_*1.02*sin(b+dv*h),-R_*cos(b+dv*h)*cos(a+du*w)) for du,dv in ((-1,-.4),(-.2,-1),(.7,-.6),(1,.3),(.1,1),(-.8,.6))]
        dodaj(V,[list(range(6)),list(range(6,12))[::-1]]+[[i+6,(i+1)%6+6,(i+1)%6,i] for i in range(6)],KL,None,30,K_('miod'))
@mebel
def p_podium():   # podest prezydium: fornirowana skrzynia z zaokrągloną listwą na brzegu i stopniem z boku
    pl(-3.200,3.200,0,.130,-.950,.950,OR,.004); pl(-3.225,3.225,.120,.160,-.975,.950,JE,.010); pl(3.190,3.560,0,.080,-.600,.200,JE,.008)
@wisi
@mebel
def p_ekran_s():   # zwijany ekran: metalowa kaseta pod sufitem, białe płótno z czarnym brzegiem i listwą z uchwytem
    pl(-1.280,1.280,1.560,1.640,-.110,-.006,KL,.008,K_('szary1')); [klocek(s*1.180-.030,s*1.180+.030,1.600,1.690,-.080,-.002,CR) for s in (-1,1)]; klocek(-1.200,1.200,.030,1.570,-.066,-.054,KL,CZa); klocek(-1.150,1.150,.080,1.565,-.071,-.060,KL,PO); pl(-1.210,1.210,0,.036,-.076,-.044,KL,.005,CZa); rurka([(-.070,.006,-.060),(-.050,-.050,-.060),(.050,-.050,-.060),(.070,.006,-.060)],.008,CR,None,5)
@mebel
def p_stol_pz():   # stół prezydialny nakryty ciężkim, zielonym suknem do ziemi; brzeg sukna w równych, szerokich fałdach
    w,d=1.600,.360; n=lambda s,L,k:[(-L+2*L*i/k) for i in range(k)]
    def O(e,f):
        P=[]; 
        for i in range(22): P.append((-w-e+2*(w+e)*i/22,-d-e-(f if i%2 else 0)))
        for i in range(6): P.append((w+e+(f if i%2 else 0),-d-e+2*(d+e)*i/6))
        for i in range(22): P.append((w+e-2*(w+e)*i/22,d+e+(f if i%2 else 0)))
        for i in range(6): P.append((-w-e-(f if i%2 else 0),d+e-2*(d+e)*i/6))
        return P
    loft([(0,O(.024,.028)),(.420,O(.014,.018)),(.720,O(.004,.002)),(.752,O(-.004,0))],'p-zielen',None,50)
@mebel
def p_mownica():   # mównica: zwężany korpus z orzecha, pochylony pulpit z rantem, z przodu jaśniejszy pas
    loft([(0,[(-.250,-.200),(.250,-.200),(.250,.200),(-.250,.200)]),(1.040,[(-.300,-.220),(.300,-.220),(.300,.180),(-.300,.180)])],OR,None,30); pl(-.120,.120,.120,.960,-.226,-.170,OC,.004)
    bokd([(-.250,1.030),(.235,1.030),(.235,1.070),(-.250,1.190)],0,.680,OR,None,.004); bokd([(.215,1.060),(.250,1.060),(.250,1.105),(.215,1.110)],0,.660,OR,None,0)
@mebel
def p_mikrofon_s():   # mikrofon na giętkiej szyjce i ciężkiej stopce
    toczone([(.055,0),(.060,.006),(.052,.024),(0,.028)],KL,CZa,8); rurka([(0,.020,0),(0,.130,0),(0,.210,-.030),(0,.250,-.080)],.008,CR,None,6); rurka([(0,.244,-.072),(0,.262,-.112)],[.018,.022],KL,CZa,7)
@mebel
def p_rzutnik():   # rzutnik do przezroczy: szara skrzynka, tubus z obiektywem, okrągły magazynek na slajdy na wierzchu
    pl(-.170,.170,.018,.170,-.150,.150,KL,.012,K_('szary1')); [klocek(sx*.130-.018,sx*.130+.018,0,.022,sz*.110-.018,sz*.110+.018,KL,CZa) for sx in (-1,1) for sz in (-1,1)]
    toczone([(.044,-.010),(.044,.060),(.052,.064),(.052,.090),(.036,.090),(.036,.070),(0,.070)],KL,CZa,8,mac=okr(.070,.095,-.146)); toczone([(.126,.164),(.130,.170),(.130,.214),(.122,.220),(.052,.220),(.052,.204),(0,.204)],KL,CZa,12)
    for i in range(12): a=i*pi/6; x,z=cos(a)*.092,sin(a)*.092; toczone([(.012,.214),(.012,.228),(0,.228)],KL,PO,4,x,z)
    [klocek(x-.012,x+.012,.060,.084,-.158,-.144,KL,k) for x,k in ((-.110,LB),(-.070,KR),(-.030,KR))]
@mebel
def p_karafka():   # karafka z wodą przykryta szklanką
    toczone([(.048,0),(.055,.008),(.058,.080),(.030,.150),(.026,.190),(0,.190)],KL,K_('blekit'),8); toczone([(.030,.186),(.034,.190),(.030,.250),(0,.252)],KL,K_('szklo'),8)
@mebel
def p_katalog():   # szafka z katalogiem kartkowym: 4 x 5 małych szufladek z mosiężną ramką na literę i gałką
    W,D=.480,.240; pl(-W+.03,W-.03,0,.360,-D+.03,D-.02,OR,.004) if 0 else None
    for sx in (-1,1):
        for z in (-D+.030,D-.030): klocek(*sorted((sx*(W-.008),sx*(W-.052))),0,.420,z-.020,z+.020,OR)
    pl(-W,W,.400,1.180,-D,D-.004,OR,.006); pl(-W-.012,W+.012,1.170,1.200,-D-.016,D,OR,.006)
    for i in range(4):
        for j in range(5): x,y=-W+.030+i*.2325,.424+j*.148; pl(x,x+.2225,y,y+.138,-D-.014,-D+.010,OC,.003); klocek(x+.070,x+.152,y+.076,y+.112,-D-.020,-D-.010,*MB); klocek(x+.078,x+.144,y+.082,y+.106,-D-.0225,-D-.016,KL,K_('papier')); pl(x+.099,x+.123,y+.026,y+.050,-D-.034,-D-.008,*MB[:1],.004,MB[1])
@mebel
def p_kozetka():   # kozetka lekarska: gruby, zielonkawy materac ze skaju, podniesiony zagłówek, białe rurki
    pl(-.950,.360,.470,.560,-.310,.310,SK,.018,None); bokd2=[(.340,.470),(.950,.650),(.950,.740),(.340,.560)]
    przod(bokd2,0,.620,SK,None,.016)
    for z in (-.270,.270):
        rurka([(-.930,.445,z),(.930,.445,z)],.018,KL,PO,6); rurka([(.880,.450,z),(.880,.640,z)],.014,KL,PO,6)
        for x in (-.800,.720): rurka([(x,.440,z),(x,.010,z)],.0165,KL,PO,6); toczone([(.022,0),(.024,.030),(0,.032)],KL,CZa,6,x,z)
    for x in (-.930,.930): rurka([(x,.445,-.270),(x,.445,.270)],.018,KL,PO,6)
@mebel
def p_przescierad():   # papierowe prześcieradło na kozetkę: płaski pas z zagięciem przy brzegu
    pl(-.930,.350,0,.012,-.270,.270,KL,.002,PO)
@mebel
def p_waga_l():   # waga lekarska ze wzrostomierzem: platforma na szerokie buty, słup, belka z ciężarkami, miarka
    pl(-.250,.250,.030,.110,-.300,.260,KL,.010,PO); pl(-.225,.225,.108,.122,-.280,.170,'p-guma'); [toczone([(.035,0),(.040,.006),(.040,.034),(0,.036)],KL,CZa,6,x,z) for x in (-.200,.200) for z in (-.250,.210)]
    pl(-.050,.050,.100,1.300,.180,.240,KL,.008,PO); pl(-.230,.230,1.290,1.340,.170,.250,KL,.006,PO); [klocek(-.240,.240,y,y+.022,.150,.166,*MB) for y in (1.360,1.400)]; [klocek(s*.215-.012,s*.215+.012,1.330,1.430,.160,.200,CR) for s in (-1,1)]
    pl(-.110,-.060,1.348,1.394,.134,.182,CR,.004); pl(.040,.076,1.392,1.432,.134,.182,CR,.003); klocek(-.018,.018,1.330,2.020,.196,.216,*MB); klocek(-.022,.022,1.870,1.900,-.100,.196,CR); klocek(-.110,.110,1.860,1.876,-.120,-.060,CR)
@mebel
def p_szafka_lek():   # szafka lekarska: biała skrzynia na nogach, przeszklone drzwi i półki; pusta
    W,D=.400,.190; [klocek(*sorted((sx*(W-.004),sx*(W-.036))),0,.200,z-.016,z+.016,KL,PO) for sx in (-1,1) for z in (-D+.020,D-.020)]
    for a in ((-W,W,.180,.215),(-W,W,1.640,1.675),(-W,W,.640,.665)): pl(*a,-D,D,KL,.004,PO)
    for s in (-1,1): klocek(*sorted((s*(W-.004),s*(W-.024))),.200,1.650,-D+.006,D-.006,KL,PO)
    klocek(-W+.014,W-.014,.200,1.650,D-.022,D-.010,KL,PO); [klocek(-W+.023,W-.023,y,y+.012,-D+.030,D-.018,'p-szyba') for y in (.980,1.310)]
    for s in (-1,1): pl(*sorted((s*.004,s*(W-.026))),.206,.648,-D-.012,-D+.008,KL,.004,PO); uchwyt(s*.050,.560,-D-.012,.09,True)
    for s in (-1,1):
        x0,x1=sorted((s*.004,s*(W-.026))); [klocek(*a,-D-.012,-D+.008,KL,PO) for a in ((x0,x1,.655,.706),(x0,x1,1.600,1.650),(x0,x0+.030,.706,1.600),(x1-.030,x1,.706,1.600))]; klocek(x0+.028,x1-.028,.704,1.602,-D-.004,-D+.002,'p-szyba'); uchwyt(s*.019,1.120,-D-.012,.09,True)
@mebel
def p_stolik_zab():   # stolik zabiegowy na kółkach: dwa stalowe blaty z rantem na rurkach
    for y in (.300,.820): pl(-.296,.296,y,y+.016,-.196,.196,CR,.002); [klocek(*a,CR) for a in ((-.300,.300,y+.012,y+.040,-.200,-.190),(-.300,.300,y+.012,y+.040,.190,.200),(-.300,-.290,y+.012,y+.040,-.191,.191),(.290,.300,y+.012,y+.040,-.191,.191))]
    for x in (-.278,.278):
        for z in (-.178,.178): rurka([(x,.090,z),(x,.850,z)],.012,CR,None,6); toczone([(0,-.012),(.040,-.010),(.040,.010),(0,.012)],KL,CZa,8,mac=lambda p,x=x,z=z:(x+p[0],.040-p[2],z+p[1])); klocek(x-.010,x+.010,.030,.100,z-.018,z+.018,CR)
@mebel
def p_parawan():   # parawan lekarski: trzy ramy z białych rurek, ustawione w zygzak, płótno w szałwiowym kolorze
    P=[(-.780,.120),(-.260,-.120),(.260,.120),(.780,-.120)]
    for x,z in P: rurka([(x,.012,z),(x,1.700,z)],.017,KL,PO,6); rurka([(x,.020,z-.130),(x,.020,z+.130)],.015,KL,PO,5)
    for (a,b),(c,d) in zip(P,P[1:]):
        [rurka([(a,y,b),(c,y,d)],.012,KL,PO,5) for y in (.240,1.670)]; dx,dz=c-a,d-b; L=(dx*dx+dz*dz)**.5; ux,uz=dx/L,dz/L; nx,nz=-uz*.005,ux*.005
        plan([(a+ux*.012+nx,b+uz*.012+nz),(c-ux*.012+nx,d-uz*.012+nz),(c-ux*.012-nx,d-uz*.012-nz),(a+ux*.012-nx,b+uz*.012-nz)],.955,1.424,KL,K_('szalwia2'),0)
@wisi
@mebel
def p_tablica_oczu():   # tablica do badania wzroku: rzędy coraz mniejszych liter z klocków w podświetlanej skrzynce
    pl(-.190,.190,0,.760,-.060,-.002,KL,.006,PO); y=.690
    for n,h in ((1,.110),(2,.076),(3,.052),(4,.036),(5,.026)):
        for i in range(n): x=(i-(n-1)/2)*(h*1.45); w=h*.42; [klocek(*a,-.0635,-.056,KL,CZa) for a in ((x-w,x-w+h*.24,y-h,y),(x-w+h*.2,x+w,y-h*.24,y),(x-w+h*.2,x+w,y-h,y-h*.76))[:3 if (i+n)%2 else 2]]
        y-=h+.050
@mebel
def p_nerka():   # miska nerkowa z emalii
    O=[(cos(a)*.115,sin(a)*.058+.030*cos(a)**2) for a in np.arange(10)*pi/5]; q=lambda k:[(x*k,z*k) for x,z in O]; loft([(0,q(.80)),(.036,q(1)),(.036,q(.90)),(.008,q(.72))],KL,PO,40)
@mebel
def p_butelka_l(): toczone([(.036,0),(.040,.006),(.040,.110),(.016,.138),(.016,.156),(.022,.158),(.022,.178),(0,.180)],KL,K_('miod'),7); klocek(-.028,.028,.030,.080,-.0415,-.030,KL,K_('papier'))
@mebel
def p_wata():   # słój z watą
    toczone([(.055,0),(.060,.006),(.060,.120),(.050,.130),(0,.130)],KL,PO,8); toczone([(.062,.124),(.062,.144),(.016,.152),(.016,.168),(0,.170)],CR,None,8)
@mebel
def p_deska_p():   # deska do prasowania: szpiczasty blat w pokrowcu na skrzyżowanych rurkach
    plan([(-.620,-.110),(-.500,-.190),(.560,-.190),(.560,.190),(-.500,.190),(-.620,.110)],.845,.036,KL,K_('blekit'),.010)
    for z,s in ((-.110,1),(.110,-1)): rurka([(-s*.480,.014,z),(s*.360,.830,z)],.014,CR,None,6); [rurka([(-s*.480,.014,-.190),(-s*.480,.014,.190)],.015,KL,CZa,6)]
    rurka([(-.060,.422,-.120),(-.060,.422,.120)],.012,CR,None,6); pl(.420,.640,.850,.868,-.150,.150,CR,.003)
@mebel
def p_zelazko():   # żelazko: stalowa stopa, bordowa obudowa, czarna rączka
    O=lambda k,z0=0:[(x*k,z*k+z0) for x,z in ((0,-.135),(.042,-.070),(.052,.010),(.050,.100),(-.050,.100),(-.052,.010),(-.042,-.070))]; loft([(0,O(1)),(.014,O(1))],CR,None,30); loft([(.013,O(.92)),(.050,O(.86)),(.066,O(.62))],KL,LB,40); rurka([(0,.056,.060),(0,.120,.066),(0,.124,-.030),(0,.060,-.050)],.014,KL,CZa,6)
@mebel
def p_stos_k():   # pięć jednakowych krzeseł na rurkach wstawionych jedno w drugie; dolne stoi, każde następne wyżej i trochę do przodu
    for x in (-.200,.200):
        rurka([(x,.012,-.200),(x,.430,-.170)],.016,CR,None,6); rurka([(x,.012,.215),(x,.432,.180)],.0155,CR,None,6); rurka([(x,.424,-.180),(x,.424,.185)],.0145,CR,None,6); [toczone([(.020,0),(.022,.024),(0,.026)],KL,CZa,6,x,z) for z in (-.200,.215)]
        for i in range(5): y=.075*i; z=-.026*i; rurka([(x,.430+y,.165+z),(x,.810+y,.225+z)],.013,CR,None,5); (i and rurka([(x,.436+y,-.190+z),(x,.436+y-.066,-.196+z)],.013,CR,None,5))
    for i in range(5): y=.075*i; z=-.026*i; pl(-.215,.215,.428+y,.500+y-.022,-.205+z,.185+z,KL,.010,K_('cegla2')); bokd([(.190+z,.600+y),(.222+z,.600+y),(.250+z,.808+y),(.218+z,.808+y)],0,.440,KL,K_('cegla2'),.008)
@mebel
def p_stol_sk():   # składany stół oparty na boku: blat ze złożonymi pod spodem nogami; dolny brzeg w y=0
    pl(-.030,0,0,.700,-.800,.800,JE,.005); [rurka([(.012,.060,s*.700),(.012,.640,s*.700)],.016,CR,None,6) for s in (-1,1)]; [rurka([(.012,y,s*.700),(.012,y,s*.080)],.014,CR,None,6) for s in (-1,1) for y in (.100,.600)]
@mebel
def p_gazetnik():   # druciany stojak na książki i czasopisma: trzy pochyłe półki w czarnej ramie; pusty
    for s in (-1,1): rurka([(s*.360,.014,-.220),(s*.360,.060,.200),(s*.360,1.420,.200)],.013,KL,CZa,6); rurka([(s*.360,.014,-.220),(s*.360,1.420,.190)],.015,KL,CZa,5)
    for y,z in ((.300,-.132),(.680,-.026),(1.060,.080)):
        rurka([(-.370,y,z),(.370,y,z)],.010,KL,CZa,5); rurka([(-.370,y+.045,z-.050),(.370,y+.045,z-.050)],.008,KL,CZa,5); [rurka([(x,y+.045,z-.050),(x,y,z),(x,y+.270,z+.076)],.006,KL,CZa,4) for x in (-.300,-.180,-.060,.060,.180,.300)]; rurka([(-.370,y+.270,z+.076),(.370,y+.270,z+.076)],.008,KL,CZa,5)
        for s in (-1,1): rurka([(s*.338,y+.045,z-.050),(s*.338,y,z),(s*.338,y+.270,z+.076)],.007,KL,CZa,4)
    rurka([(-.360,.060,.200),(.360,.060,.200)],.012,KL,CZa,5); rurka([(-.360,1.410,.200),(.360,1.410,.200)],.012,KL,CZa,5)
# ================= DACH: basen i taras =================
LT='s-lastryko-prl'; PT='s-plytki-blekit'; BT='beton'; BI=(KL,PO)
def pierw(Pz,Pw,y0,y1,mat,kol=None):   # zamknięty mur dookoła: obrys zewnętrzny i wewnętrzny o tej samej liczbie narożników
    n=len(Pz); V=[(x,y,z) for P in (Pz,Pw) for y in (y0,y1) for x,z in P]; a,b,c,d=0,n,2*n,3*n; s=1 if sum(Pz[i][0]*Pz[(i+1)%n][1]-Pz[(i+1)%n][0]*Pz[i][1] for i in range(n))>0 else -1; F=[]
    for i in range(n): j=(i+1)%n; F+=[[a+i,b+i,b+j,a+j],[c+i,c+j,d+j,d+i],[b+i,d+i,d+j,b+j],[a+i,a+j,c+j,c+i]]
    dodaj(V,F if s>0 else [f[::-1] for f in F],mat,None,30,kol)
BAS=[(13,5),(22,5),(22,12.2),(40,12.2),(40,24),(13,24)]
def odsB(o): return [(13-o,5-o),(22+o,5-o),(22+o,12.2-o),(40+o,12.2-o),(40+o,24+o),(13-o,24+o)]
@mebel
def p_basen():   # basen w kształcie L w układzie dachu (x, z z planu): mur wyłożony płytkami, brzeg z lastryka do siadania, płytka część dla dzieci i szerokie stopnie; y=0 to spód niecki, taras jest na 1,95
    Y=1.95; pierw(odsB(.30),BAS,Y-1.9,Y+.280,PT); pierw(odsB(.330),odsB(-.030),Y+.268,Y+.350,LT)
    klocek(12.97,40.03,Y-1.95,Y-1.80,12.17,24.03,PT); klocek(12.98,22.02,Y-1.93,Y-.75,4.98,12.21,PT)
    for i in range(3): klocek(12.985-i*.004,22.0+i*.005,Y-1.92+i*.01,Y-1.01-i*.26,12.19+i*.003,12.75+i*.55,PT)
    for z in (15.9,18.1,20.3): klocek(14.9,39.0,Y-1.81,Y-1.792,z-.10,z+.10,KL,K_('granat'))   # ciemne pasy torów na dnie
@mebel
def p_woda_b():   # lustro wody w kształcie L
    a,b,c,d,e,f=odsB(.012); P=[a,b,c,d,e,(c[0],e[1]),f,(a[0],c[1])]; V=[(x,y,z) for y in (.080,.110) for x,z in P]; D=[[0,1,2,7],[7,2,5,6],[2,3,4,5]]; n=8
    dodaj(V,D+[[i+n for i in q[::-1]] for q in D]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)],'p-woda',None,30)
@mebel
def p_lina_b():   # lina z pływakami: oddziela część dla dzieci; y=0 to lustro wody
    rurka([(-4.49,.01,0),(4.49,.01,0)],.011,KL,PO,4,True)
    for i in range(17): x=-4.24+i*.53; toczone([(0,-.10),(.045,-.075),(.060,0),(.045,.075),(0,.10)],KL,(PO,LB)[i%2],6,mac=lambda p,x=x:(x+p[1],.01+p[2],p[0]),kat=60)
@mebel
def p_drabinka():   # drabinka: dwie grube rury przez brzeg do wody i cztery stopnie; woda od strony −z, y=0 to dolny koniec, taras jest na 1,05
    for s in (-1,1): rurka([(s*.26,1.056,.40),(s*.26,1.87,.40),(s*.26,2.07,.28),(s*.26,2.07,-.10),(s*.26,1.89,-.22),(s*.26,0,-.22)],.022,CR,None,6); toczone([(.050,1.05),(.050,1.07),(.024,1.08),(0,1.08)],CR,None,6,cx=s*.26,cz=.40)
    for i in range(4): klocek(-.255,.255,.10+i*.30,.14+i*.30,-.262,-.182,KL,PO)
@mebel
def p_lezak():   # leżak: biała drewniana rama i siedem szerokich listew, oparcie podniesione; nogi leżącego w stronę −z
    for s in (-1,1):
        bokd([(-.950,.250),(-.950,.320),(.225,.320),(.800,.745),(.842,.690),(.250,.250)],s*.300,.045,*BI); bokd([(-.800,0),(-.725,0),(-.700,.262),(-.790,.262)],s*.300,.040,*BI); bokd([(.330,0),(.405,0),(.480,.460),(.385,.390)],s*.300,.040,*BI)
    for i in range(6): z=-.915+i*.190; klocek(-.281,.281,.292,.326,z,z+.145,*BI)
    for i in range(4):
        t=.10+i*.165; dz,dy=.804,.594; z,y=.225+dz*t,.320+dy*t; a,b=z+dz*.125,y+dy*.125; bokd([(z,y),(a,b),(a+.0200,b-.0270),(z+.0200,y-.0270)][::-1],0,.562,*BI)
def _materac(a,b,n=5):
    P=[(-.930,.328),(-.930,.392),(.196,.392),(.768,.814),(.806,.762),(.222,.328)]; w=.560/n
    for i in range(n): bokd(P,-.280+w*(i+.5),w,KL,(a,b)[i%2])
@mebel
def p_materac_a(): _materac(K_('granat'),PO)   # materac na leżak: szerokie pasy z grubego płótna; kładzie się go osobno
@mebel
def p_materac_b(): _materac(LB,PO)
@mebel
def p_recznik_l():   # ręcznik przewieszony przez oparcie leżaka, w trzy pasy
    P=[(.470,.545),(.462,.556),(.806,.812),(.842,.806),(.868,.520),(.854,.519),(.829,.782),(.805,.794)]
    for x,w,k in ((-.150,.10,PO),(-.050,.10,K_('niebieski')),(.050,.10,PO),(.150,.10,K_('niebieski'))): bokd(P,x,w,KL,k)
@mebel
def p_stolik_d():   # stolik przy leżaku: gruby blat z lastryka na betonowej nodze
    loft([(0,osm(.160)),(.040,osm(.160)),(.075,osm(.075)),(.345,osm(.075))],BT,None,30); loft([(.340,osm(.205)),(.395,osm(.215)),(.410,osm(.205))],LT,None,30)
@mebel
def p_stol_d():   # stół tarasowy, ta sama rodzina
    loft([(0,osm(.300)),(.050,osm(.300)),(.100,osm(.110)),(.660,osm(.110)),(.690,osm(.200))],BT,None,30); loft([(.682,osm(.440)),(.735,osm(.455)),(.752,osm(.440))],LT,None,30)
@mebel
def p_krzeslo_d():   # krzesło ogrodowe: biała gięta rurka, trzy listwy siedziska i dwie oparcia
    for s in (-1,1): rurka([(s*.225,.016,.250),(s*.225,.016,-.215),(s*.225,.420,-.215),(s*.225,.440,.150),(s*.215,.840,.265)],.016,*BI,5)
    rurka([(-.225,.016,.245),(.225,.016,.245)],.0145,*BI,5); rurka([(-.225,.425,.120),(.225,.425,.120)],.0125,*BI,5)
    for i in range(3): z=-.215+i*.125; klocek(-.246,.246,.430+i*.004,.462+i*.004,z,z+.100,JE)
    for y in (.600,.735): z=.150+(y-.440)*.2875; bokd([(z-.006,y),(z-.034,y+.004),(z-.006,y+.104),(z+.023,y+.100)][::-1],0,.486,JE)
@mebel
def p_hoker_d():   # hoker przy barze na dachu: biała rurka i granatowe siedzisko
    loft([(.715,osm(.150)),(.728,osm(.178)),(.775,osm(.182)),(.795,osm(.160))],KL,K_('granat'),60)
    for a in np.arange(4)*pi/2+pi/4: rurka([(cos(a)*.115,.722,sin(a)*.115),(cos(a)*.225,0,sin(a)*.225)],.0165,*BI,5)
    rurka([(cos(a)*.180,.300,sin(a)*.180) for a in np.arange(10)*2*pi/8+pi/8],.0125,*BI,5,False)
@mebel
def p_lawka_d():   # ławka: dwa betonowe klocki i trzy grube listwy
    for s in (-1,1): bokd([(-.190,0),(-.190,.385),(.190,.385),(.190,0)],s*.80,.22,BT)
    for z in (-.150,0,.150): pl(-1.10,1.10,.380,.440,z-.062,z+.062,JE,.008)
@mebel
def p_natrysk_d():   # natrysk na tarasie: słup w błękitnych płytkach na płycie z lastryka, rura z szerokim sitkiem i jeden kurek; przód w stronę −z
    pl(-.500,.500,0,.060,-.700,.300,LT,.010); klocek(-.150,.150,.055,2.180,.020,.250,PT); pl(-.180,.180,2.170,2.250,-.010,.280,LT,.010)
    rurka([(0,1.000,-.012),(0,2.020,-.012),(0,2.100,-.100),(0,2.100,-.330),(0,2.040,-.380)],.017,CR,None,6); toczone([(0,1.985),(.110,1.985),(.110,2.005),(.030,2.055),(0,2.055)],CR,None,8,cz=-.380)
    toczone([(0,0),(.055,0),(.055,.030),(.020,.040),(.020,.062),(0,.062)],CR,None,8,mac=lambda p:(p[0],1.060+p[2],.022-p[1])); toczone([(0,0),(.050,0),(.050,.032),(0,.036)],KL,K_('niebieski'),6,mac=lambda p:(p[0],1.060+p[2],-.036-p[1]))
@mebel
def p_brodzik():   # brodzik do opłukania stóp: niski rant z lastryka, na dnie płytki
    o=lambda a,b:[(-a,-b),(a,-b),(a,b),(-a,b)]; pierw(o(.850,1.300),o(.700,1.150),0,.120,LT); klocek(-.710,.710,.004,.024,-1.160,1.160,PT)
@mebel
def p_woda_n(): klocek(-.706,.706,.060,.074,-1.156,1.156,'p-woda')
@mebel
def p_pergola():   # pergola: dziesięć słupów, dwie belki i siedemnaście betonowych żeber; x i z z planu, środek w (32,3; 30)
    for i in range(5):
        for s in (-1,1): x=-8.74+i*4.4; klocek(x-.16,x+.16,0,2.610,s*2.95-.16,s*2.95+.16,BT)
    for s in (-1,1): pl(-9.30,9.30,2.600,2.950,s*2.95-.18,s*2.95+.18,BT,.020)
    for i in range(17): x=-8.92+i*1.1; klocek(x-.08,x+.08,2.900,3.200,-3.500,3.300,BT)
@mebel
def p_ratownik():   # wysokie krzesło ratownika: cztery proste nogi rozstawione ku dołowi, drabina z przodu, siedzisko i oparcie z listew
    for s in (-1,1):
        for zd,zg in ((-.450,-.260),(.420,.300)): przod([(s*.400-.032,0),(s*.400+.032,0),(s*.300+.032,1.420),(s*.300-.032,1.420)],0,.064,*BI) if 0 else bokd([(zd-.034,0),(zd+.034,0),(zg+.034,1.420),(zg-.034,1.420)][::-1],s*.330,.056,*BI)
        bokd([(-.300,1.400),(-.300,1.465),(.380,1.465),(.380,1.400)],s*.330,.075,*BI); bokd([(.300,1.200),(.368,1.200),(.450,1.920),(.390,1.920)][::-1],s*.330,.044,*BI)
    for y in (.260,.560,.860): t=y/1.42; z=-.450+.190*t; klocek(-.325,.325,y,y+.055,z-.026,z+.026,JE)
    for y in (.420,.800): t=y/1.42; z=.420-.120*t; klocek(-.325,.325,y,y+.055,z-.020,z+.020,*BI)
    for s in (-1,1): bokd([(-.330,1.110),(-.330,1.170),(.370,1.170),(.370,1.110)],s*.332,.046,*BI)
    for i in range(4): z=-.330+i*.160; klocek(-.352,.352,1.160,1.198,z,z+.130,JE)
    for y in (1.520,1.720): z=.330+(y-1.2)*.120; bokd([(z,y),(z-.030,y),(z-.012,y+.130),(z+.018,y+.130)],0,.640,JE)
@mebel
def p_bar_d():   # moduł baru na dachu: murowana lada w błękitnych płytkach, gruby blat z lastryka, od strony barmana dwie półki; goście od −z
    klocek(-1.100,1.100,.080,1.060,-.180,-.080,PT); klocek(-1.100,1.100,0,.085,-.140,.260,BT); [klocek(x-.030,x+.030,.076,1.066,-.090,.250,*BI) for x in (-1.064,0,1.064)]
    [klocek(a,b,y,y+.030,-.085,.240,*BI) for a,b in ((-1.045,-.025),(.025,1.045)) for y in (.400,.740)]; pl(-1.100,1.100,1.055,1.120,-.340,.300,LT,.010)
@mebel
def p_regal_d():   # regał za barem: szafka z czworgiem białych drzwiczek, nad nią dwie półki pod daszkiem; pusty
    pl(-1.100,1.100,0,.900,-.200,.200,JE,.005); klocek(-1.080,1.080,.080,.860,-.214,-.190,JE); [pl(-1.070+i*.537,-1.070+i*.537+.527,.095,.845,-.232,-.205,KL,.006,PO) for i in range(4)]; [uchwyt(-1.070+i*.537+(.460 if i%2==0 else .067),.560,-.232,.120,True) for i in range(4)]
    pl(-1.098,1.098,.890,.940,-.240,.205,LT,.008); [klocek(x-.022,x+.022,.930,1.860,-.080,.182,JE) for x in (-1.075,0,1.075)]; klocek(-1.090,1.090,.930,1.850,.176,.198,*BI)
    [klocek(a,b,1.360,1.392,-.080,.180,JE) for a,b in ((-1.056,-.020),(.020,1.056))]; pl(-1.100,1.100,1.850,1.900,-.260,.210,KL,.008,K_('granat'))
@mebel
def p_parasol_d():   # parasol: ośmiokątna czasza w szerokie kliny, gruby maszt, betonowa stopa
    loft([(0,osm(.250)),(.080,osm(.250)),(.110,osm(.200))],BT,None,30); rurka([(0,.100,0),(0,2.380,0)],.024,JE,None,6); R,h=1.250,.360
    for i in range(8):
        a,b=(i-.5)*pi/4,(i+.5)*pi/4; p=lambda a,r,y:(cos(a)*r,y,sin(a)*r); V=[(0,2.340,0),p(a,R,2.340-h),p(b,R,2.340-h),(0,2.318,0),p(a,R,2.318-h),p(b,R,2.318-h),p(a,R,2.200-h),p(b,R,2.200-h),p(a,R-.016,2.200-h),p(b,R-.016,2.200-h)]
        dodaj(V,[[0,2,1],[3,8,9],[1,2,7,6],[6,7,9,8],[0,1,6,8,3],[0,3,9,7,2]],KL,None,25,(PO,K_('granat'))[i%2])
    toczone([(0,2.330),(.045,2.330),(.045,2.400),(0,2.440)],KL,PO,6)
@mebel
def p_lampa_d():   # latarenka tarasowa: biały słupek na betonowej stopie i mleczna kula
    loft([(0,osm(.170)),(.090,osm(.170)),(.120,osm(.110))],BT,None,30); rurka([(0,.110,0),(0,2.200,0)],[.038,.030],*BI,6); toczone([(0,2.180),(.080,2.180),(.080,2.225),(0,2.235)],KL,CZa,8)
    toczone([(0,2.215),(.090,2.225),(.158,2.300),(.176,2.385),(.158,2.470),(.090,2.545),(0,2.558)],SW,None,8,kat=80)
@wisi
@mebel
def p_kolo_r():   # koło ratunkowe na drewnianej desce: osiem kawałków na zmianę białych i bordowych
    n,m,R,r=16,6,.270,.072; A=[(cos(2*pi*i/n)*(R+r*cos(2*pi*j/m)),.360+sin(2*pi*i/n)*(R+r*cos(2*pi*j/m)),-.085-r*.8*sin(2*pi*j/m)) for i in range(n) for j in range(m)]
    G=[(i,[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j]) for i in range(n) for j in range(m)]
    for q in (0,1): dodaj(A,[f for i,f in G if (i%4==0)==bool(q)],KL,None,60,(PO,LB)[q])
    pl(-.060,.060,-.020,.720,-.034,-.002,JE,.006); klocek(-.030,.030,.560,.600,-.130,-.030,JE)
@mebel
def p_kolo_p():   # dziecięce koło do pływania, leży płasko
    n,m,R,r=12,6,.270,.085; A=[(cos(2*pi*i/n)*(R+r*cos(2*pi*j/m+pi/6)),r*.866+r*sin(2*pi*j/m+pi/6)*.866/.866*.866,sin(2*pi*i/n)*(R+r*cos(2*pi*j/m+pi/6))) for i in range(n) for j in range(m)]; lo=min(a[1] for a in A); A=[(x,y-lo,z) for x,y,z in A]
    G=[(i,[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j]) for i in range(n) for j in range(m)]
    for q in range(2): dodaj(A,[f for i,f in G if (i//2)%2==q],KL,None,60,(K_('musztarda'),PO)[q])
@mebel
def p_pilka_p():   # piłka plażowa w sześć klinów
    r=.170; H=[(0,-1),(.62,-.78),(1,0),(.62,.78),(0,1)]; n=12
    for q in range(3):
        for s in (0,1):
            k0=q*2+s*6; V=[(0,0,0),(0,2*r,0)]; 
            V+=[(cos((k0+d)*2*pi/n)*r*a,r+r*b,sin((k0+d)*2*pi/n)*r*a) for d in range(3) for a,b in H[1:4]]; F=[]
            for d in range(2): p,o=2+d*3,5+d*3; F+=[[0,p,o],[p,p+1,o+1,o],[p+1,p+2,o+2,o+1],[p+2,1,o+2]]
            dodaj(V,F,KL,None,70,(PO,K_('niebieski'),LB)[q])
@mebel
def p_klapki():   # para klapek: gruba podeszwa i jeden szeroki pasek
    for s,a in ((-1,.10),(1,-.16)):
        c,k=cos(a),sin(a); O=[(-.045,-.130),(.045,-.130),(.050,-.040),(.040,.135),(-.036,.135),(-.045,.020)]; plan([(s*.070+x*c-z*k,x*k+z*c) for x,z in O][::-1],.012,.024,KL,K_('granat'),0)
        for d in (0,): przod([(s*.070-.056,.004),(s*.070-.050,.050),(s*.070-.020,.072),(s*.070+.020,.072),(s*.070+.054,.050),(s*.070+.060,.004),(s*.070+.052,.004),(s*.070+.044,.044),(s*.070+.018,.062),(s*.070-.018,.062),(s*.070-.042,.044),(s*.070-.048,.004)][::-1],-.050,.070,KL,PO,0)
def _krzak(L,seed,w,h):   # gęsty krzew w donicy: krzyżujące się, grube liście z ziemi; długi, więc cały rząd to jedna bryła obok drugiej
    R=np.random.default_rng(seed); n=int(L/.095)
    for i in range(n): x=-L/2+(i+.5)*L/n; z=R.uniform(-w,w)*.45; lisc(x,z,R.uniform(0,2*pi),0,h*R.uniform(.62,1.05),R.uniform(.055,.095),R.uniform(.08,.26),('lisc3','lisc2','lisc')[i%3],.014)
@mebel
def p_zielen_a(): _krzak(1.90,3,.60,.62)   # kępa mieczowatych liści do długiej donicy
@mebel
def p_zielen_b(): _krzak(1.10,8,.26,.52)
@mebel
def p_donice_d():   # betonowe donice na dachu w układzie planu (z ziemią) i biały murek oddzielający suchą część od basenu
    klocek(.255,9.905,0,2.100,21.900,22.200,'s-tynk'); klocek(.255,9.930,2.090,2.170,21.870,22.230,KL,LB)
    for a,b,c,e,h in ((9.900,10.300,21.880,23.400,.60),(9.900,10.670,26.200,27.290,.60),(8.400,16.800,.255,1.100,.55),(4.700,5.600,3.000,5.000,.55),(4.700,5.600,9.400,11.400,.55),(4.700,5.600,15.800,17.800,.55)):
        o=lambda q:[(a+q,c+q),(b-q,c+q),(b-q,e-q),(a+q,e-q)]; pierw(o(0),o(.080),0,h,BT); klocek(a+.070,b-.070,.010,h-.070,c+.070,e-.070,KL,K_('ziemia'))
def _otw(x0,x1,z0,z1,h,D,mat='s-tynk'):   # pełny blok pawilonu, na nim drzwi: D=[(ściana n/w/e, od, do)]
    klocek(x0,x1,0,h,z0,z1,mat)
    for k,a,b in D:
        f=(lambda u0,u1,y0,y1,g0,g1,m,c=None:klocek(u0,u1,y0,y1,z0-g1,z0+.01-g0,m,c)) if k=='n' else (lambda u0,u1,y0,y1,g0,g1,m,c=None:klocek(x0-g1,x0+.01-g0,y0,y1,u0,u1,m,c)) if k=='w' else (lambda u0,u1,y0,y1,g0,g1,m,c=None:klocek(x1-.01+g0,x1+g1,y0,y1,u0,u1,m,c))
        f(a-.070,b+.070,.003,2.310,0,.018,KL,K_('szary2')); f(a,b,.012,2.250,0,.034,KL,PO); f(b-.140,b-.060,1.000,1.240,.02,.050,'metal')
def _murek(L): klocek(-L/2,L/2,0,1.060,0,.250,'s-tynk'); klocek(-L/2,L/2,1.052,1.120,-.030,.280,LT)
@mebel
def p_murek_a(): _murek(8.400)   # murek dookoła dachu w odcinkach: biały tynk, na wierzchu lastryko; od strony tarasu z=0, na zewnątrz +z
@mebel
def p_murek_b(): _murek(7.3333)
@mebel
def p_windy_d():   # ściana wind na dachu: dwoje stalowych drzwi, bordowy daszek
    klocek(-1.90,.350,0,3.100,22.700,29.700,'s-tynk'); klocek(-1.95,.420,3.090,3.300,22.640,29.760,KL,LB)
    for z in (24.25,28.15): klocek(.340,.362,.003,2.290,z-.740,z+.740,KL,K_('szary2')); [klocek(.345,.374,.010,2.200,a,b,'metal') for a,b in ((z-.650,z-.004),(z+.004,z+.650))]
@mebel
def p_pawilon_d():   # pawilon: schody, toalety, ręczniki, przedsionek windy towarowej
    _otw(7.600,10.695,30.000,33.360,2.420,[('n',8.400,9.410)]); _otw(10.675,14.525,27.300,33.361,2.421,[('w',27.550,28.560)]); _otw(17.700,22.400,27.300,33.362,2.420,[('n',18.200,19.210),('n',20.600,21.610)])
    klocek(14.500,17.710,0,2.422,33.345,33.363,'s-tynk'); klocek(15.230,16.970,.003,2.260,33.320,33.350,KL,K_('szary2')); [klocek(a,b,.012,2.200,33.302,33.330,KL,PO) for a,b in ((15.300,16.096),(16.104,16.900))]
    klocek(7.500,10.500,2.410,2.650,29.800,33.600,KL,LB); klocek(10.480,22.600,2.411,2.651,27.100,33.601,KL,LB)
@mebel
def p_bar_daszek():   # daszek baru na czterech betonowych słupach; środek w (44,55; 22,75), y=0 to taras
    for x in (-1.81,2.09):
        for z in (-3.61,3.59): klocek(x-.14,x+.14,0,2.720,z-.14,z+.14,BT)
    pl(-2.350,2.350,2.700,2.950,-4.150,4.150,KL,.020,LB)
# ================= POPRAWKI: BOAZERIA NA KLATCE SCHODOWEJ =================
def _boaz_sch(dw):   # boazeria i jej listwa biegną na ukos równo ze stopniami, a deski stoją pionowo jak na zwykłej ścianie; ten sam układ co p_schody. Lico ściany jest w x = ±1,675 i z = -1,375. dw: drzwi w prawej ścianie
    B='s-boazeria-sosna'; X=1.6745; Z0=-1.3745; ZD=-.112
    def pion(f):
        n=len(CZ); f()
        for k in range(n,len(CZ)):
            P,F,m,_,*r=CZ[k]; V=np.array(P,float); CZ[k]=(P,F,m,[(lambda a:[((v[2] if a!=2 else v[0]+.9)/2.2,(v[1] if a!=1 else v[0])/2.2) for v in V[f]])(int(np.argmin(np.ptp(V[f],axis=0)))) for f in F],*r)
    def sciana():
        bokd([(Z0,0),(Z0,1.0),(-.10,1.0),(2.75,2.80),(4.876,2.80),(4.876,1.803),(2.70,1.803),(0,0)],-X+.009,.018,B,None,0)
        bokd([(4.876,1.803),(4.876,2.80),(2.85,2.80),(.02,4.58),(.02,3.52),(2.72,1.803)],X-.009,.018,B,None,0)
        bokd([(ZD,0),(ZD,1.0),(-.05,1.0),(1.45,.10),(1.45,0)] if dw else [(Z0,0),(Z0,1.0),(-.05,1.0),(1.45,.10),(1.45,0)],X-.009,.018,B,None,0)
        klocek(-X+.019,X-.019,1.803,2.80,4.878,4.897,B)
    pion(sciana)
    def li(P,s): bokd([*P,*[(z,y+.026) for z,y in P[::-1]]],s*(X-.030),.060,JE,None,0)   # listwa-półeczka: jedna łamana belka
    li([(Z0,.998),(-.10,.998),(2.75,2.798),(4.897,2.798)],-1); li([(4.897,2.798),(2.85,2.798),(.02,4.572)],1); li([(ZD if dw else Z0,.998),(-.05,.998),(1.47,.086)],1); klocek(-X+.060,X-.060,2.798,2.824,4.838,4.897,JE)
    for s in ((-1,) if dw else (-1,1)): klocek(*sorted((s*(X-.032),s*(X-.0175))),0,.10,Z0+.012,-.004,JE)
@mebel
def p_boaz_sch(): _boaz_sch(True)
@mebel
def p_boaz_sch1(): _boaz_sch(False)   # pierwsze piętro: w prawej ścianie nie ma drzwi
# ================= KLATKA SCHODOWA DO CHODZENIA (2026-12-28): osobne części, z których składa się najniższa, środkowa i najwyższa klatka; układ jak w p_schody =================
def _sch_n():   # narzędzia: bieg po 10 stopni i balustrada
    LS='s-lastryko-prl'; h,g=.180,.300; G=.165; E=.100
    def bieg(x0,x1,y0,kier,z0):
        P=[(z0,y0)]; z,y=z0,y0
        for i in range(10):
            y+=h; P.append((z,y))
            if i<9: z+=kier*g; P.append((z,y))
        P+=[(z+.030,y-.012),(z+.030,y-h-G),(z0+.120,y0-.004)] if y0==0 else [(z-.012,y),(z-.012,y-h-G),(z0,y0-G),(z0+.040,y0-.100),(z0+.040,y0-.012),(z0,y0-.012)]; P=P if y0==0 else P[1:]
        bokd(P,(x0+x1)/2,x1-x0,LS,None,0)
    def por(x,y0,z0,y1,z1,sl):
        Y=lambda z:y0+(y1-y0)*(z-z0)/(z1-z0); B=(KL,CZa); rurka([(x,y0+.920,z0),(x,y1+.920,z1)],.031,JE,None,6); [rurka([(x,y0+q,z0),(x,y1+q,z1)],.0165,*B,4) for q in (.860,.130)]
        n=int(round(abs(z1-z0)/.150))
        for i in range(1,n):
            z=z0+(z1-z0)*i/n; a,b=Y(z)+.125,Y(z)+.865
            if i%4==2: rurka([(x,a+(b-a)*t,z+.030*w) for t,w in ((0,0),(.2,1),(.4,-1),(.6,1),(.8,-1),(1,0))],.0105,*B,4)
            else: klocek(x-.0075,x+.0075,a,b,z-.007,z+.007,*B)
        for z,y in sl: klocek(x-.014,x+.014,y-.012,Y(z)+.900,z-.016,z+.016,*B)
    return LS,h,g,E,bieg,por,lambda y0,z:y0+h*(int(z/g)+1),(.120,1.335,2.580)
SB='s-boazeria-sosna'; SX=1.6745; SZ0=-1.3745; SZD=-.112
def _pion(f):   # deski boazerii zawsze stoją pionowo
    n=len(CZ); f()
    for k in range(n,len(CZ)):
        P,F,m,_,*r=CZ[k]; V=np.array(P,float); CZ[k]=(P,F,m,[(lambda a:[((v[2] if a!=2 else v[0]+.9)/2.2,(v[1] if a!=1 else v[0])/2.2) for v in V[f]])(int(np.argmin(np.ptp(V[f],axis=0)))) for f in F],*r)
def _bz(P,s): _pion(lambda:bokd(P,s*(SX-.009),.018,SB,None,0))
def _bl(P,s): bokd([*P,*[(z,y+.026) for z,y in P[::-1]]],s*(SX-.030),.060,JE,None,0)
def _bn(z0,z1,s): klocek(*sorted((s*(SX-.032),s*(SX-.0175))),.002,.10,z0,z1,JE)
def _sch_gora(tyl):   # bieg w górę po lewej i półpiętro na całą szerokość; tyl: boazeria także na tylnej ścianie (gdy nie ma w niej okna)
    LS,h,g,E,bieg,por,st,N=_sch_n(); L,R=-1.668,1.672; bieg(L,-E,0,1,0); pl(L-.006,R+.006,1.600,1.800,2.712,4.890,LS); por(-(E+.050),.120,.060,1.750,2.780,[(z,st(0,z)) for z in N])
    _bz([(SZ0,0),(SZ0,1.0),(-.10,1.0),(2.75,2.80),(4.876,2.80),(4.876,1.803),(2.70,1.803),(0,0)],-1); _bl([(SZ0,.998),(-.10,.998),(2.75,2.798),(4.897,2.798)],-1); _bn(SZ0+.012,-.004,-1)
    if tyl: _pion(lambda:klocek(-SX+.019,SX-.019,1.803,2.80,4.878,4.897,SB)); klocek(-SX+.060,SX-.060,2.798,2.824,4.838,4.897,JE)
@mebel
def p_schody_u(): _sch_gora(True)
@mebel
def p_schody_uo(): _sch_gora(False)
@mebel
def p_schody_g():   # drugi bieg, z półpiętra dalej w górę: dwa pierwsze stopnie, dalej przecięty równo jak ściany
    LS,h,g,E,bieg,por,st,N=_sch_n(); q=E+.050; bokd([(2.708,1.788),(2.700,1.800),(2.700,1.980),(2.400,1.980),(2.400,2.160),(2.100,2.160),(2.100,1.940),(2.708,1.590)],(E+1.672)/2,1.672-E,LS,None,0); por(q,1.835,2.650,2.195,2.110,[(2.580,1.980),(2.190,2.160)])
    _bz([(4.876,1.803),(4.876,2.80),(2.85,2.80),(2.10,3.272),(2.10,2.163),(2.72,1.803)],1); _bl([(4.897,2.798),(2.85,2.798),(2.10,3.270)],1)
@mebel
def p_schody_d():   # bieg w dół po prawej i niższe półpiętro w szybie z betonu
    LS,h,g,E,bieg,por,st,N=_sch_n(); L,R=-1.668,1.672; bieg(E,R-.013,-1.800,-1,2.708); pl(L,R-.013,-2.000,-1.800,2.712,4.855,LS)
    klocek(-E-.030,R+.004,-1.990,-.002,4.845,4.893,'beton'); klocek(R+.004,R+.030,-1.990,-.002,.020,4.865,'beton'); klocek(-E-.030,-E,-1.990,-.002,.020,2.720,'beton'); klocek(L-.004,L+.030,-1.990,-.020,2.730,4.840,'beton')
    por(E+.050,-1.680,2.650,-.060,-.050,[(2.7-z,st(-1.8,z)) for z in N])
    _bz([(SZ0,0),(SZ0,1.0),(.05,1.0),(2.75,-.80),(4.826,-.80),(4.826,-1.797),(2.70,-1.797),(0,0)],1); _bl([(SZ0,.998),(.05,.998),(2.75,-.802),(4.845,-.802)],1); _pion(lambda:klocek(-E+.004,SX-.019,-1.797,-.80,4.827,4.846,SB)); klocek(-E+.004,SX-.060,-.802,-.776,4.787,4.846,JE)   # boazeria idzie na ukos razem z biegiem aż do niższego półpiętra i tam się prostuje; _bn(SZ0+.012,-.004,1)
@mebel
def p_schody_p():   # najniższa klatka: nie ma zejścia, pod półpiętrem zwykła ściana, bok biegu zamknięty tynkiem
    E=.100; klocek(-E-.030,1.660,-.004,1.602,2.742,2.790,'s-tynk'); bokd([(.150,0),(2.760,0),(2.760,1.600),(2.700,1.470)],-E-.020,.036,'s-tynk',None,0)
    _bz([(SZD,0),(SZD,1.0),(2.740,1.0),(2.740,0)],1); _bl([(SZD,.998),(2.740,.998)],1); _pion(lambda:klocek(-E+.004,SX-.019,0,1.0,2.724,2.744,SB)); klocek(-E+.004,SX-.060,.998,1.024,2.684,2.744,JE); _bn(SZD+.004,2.722,1); klocek(-E+.004,SX-.034,.002,.10,2.710,2.7245,JE)
@mebel
def p_schody_s():   # najwyższa klatka: nie ma wejścia, po lewej podłoga do tylnej ściany i balustrada nad szybem; w lewej ścianie drzwi na dach
    LS,h,g,E,bieg,por,st,N=_sch_n(); q=E+.050; pl(-1.668,-E,-.200,-.004,-.004,4.890,LS); por(-q,0,.060,0,4.860,[(z,0) for z in (.090,1.260,2.440,3.640,4.830)])
    _bz([(.250,0),(.250,1.0),(4.876,1.0),(4.876,0)],-1); _bl([(.250,.998),(4.897,.998)],-1); _bn(.250,4.870,-1); _pion(lambda:klocek(-SX+.019,-E,0,1.0,4.878,4.897,SB)); klocek(-SX+.060,-E,.998,1.024,4.838,4.897,JE)
# ================= RESTAURACJA I BARY (2026-12-28) =================
EC='p-ecru'; MU_='p-musz'; OB='p-obrus'; KA='p-kafle'; zK=lambda n:(KL,Q[n])
def tkane2(f):   # jak tkane, także dla nowych obić
    def g(): n=len(CZ); f(); CZ[n:]=[_pas(c) if c[2] in(EC,MU_,OL,WI,NG,RD) and c[3] is None else c for c in CZ[n:]]
    g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
def _giete(M):   # krzesło z giętego drewna: okrągłe siedzisko z plecionki, oparcie z dwóch łuków
    plan([(cos(a)*.212,sin(a)*.205-.005) for a in np.arange(12)*pi/6],.452,.040,M,None,.010); toczone([(.158,.470),(.164,.476),(0,.479)],PC,None,8,0,-.005)
    for s in (-1,1): rurka([(s*.140,.440,-.130),(s*.176,0,-.196)],[.020,.014],M,None,4,True,30)
    rurka([(-.190,0,.262),(-.148,.440,.152),(-.186,.690,.218),(-.150,.850,.258),(-.060,.915,.274),(.060,.915,.274),(.150,.850,.258),(.186,.690,.218),(.148,.440,.152),(.190,0,.262)],[.015,.020,.018,.017,.017,.017,.017,.018,.020,.015],M,None,5,True,50)
    rurka([(-.080,.455,.172),(-.098,.640,.208),(-.070,.780,.240),(0,.822,.250),(.070,.780,.240),(.098,.640,.208),(.080,.455,.172)],.013,M,None,5,True,50)
    rurka([(cos(a)*.236,.235,sin(a)*.236+.018) for a in np.arange(14)*2*pi/12],.011,M,None,4,False)
@tkane
@mebel
def p_krzeslo_gi(): _giete(JE)
@tkane
@mebel
def p_krzeslo_go(): _giete(OR)
@tkane2
@mebel
def p_krzeslo_e():   # krzesło restauracyjne: jasna rama, kremowe siedzisko i wysokie, lekko wygięte oparcie z szeroką górą
    for s in (-1,1):
        bokd([(-.206,0),(-.176,0),(-.168,.420),(-.218,.420)],s*.196,.034,JE,None,.005); bokd([(.196,0),(.228,0),(.212,.430),(.318,.945),(.284,.945),(.168,.430)],s*.203,.032,JE,None,.005); pl(s*.196-.012,s*.196+.012,.372,.428,-.180,.190,JE)
    for z in (-.194,.186): pl(-.190,.190,.372,.428,z-.012,z+.012,JE)
    pod_(-.232,.232,.422,.492,-.236,.188,EC,.050,None,None,.014); t=lambda p:(p[0],p[1],p[2]+.186+(p[1]-.430)*.205); pasek([(x,.930,.288+.018*(1-(x/.23)**2)) for x in (-.225,-.11,0,.11,.225)],.062,.036,JE,None,.008); pod_(-.187,.187,.545,.906,-.024,.030,EC,.030,None,t,.012)
# ---- stoły z obrusem: falowana biel do połowy nóg, na wierzchu mniejszy obrus na skos
def _obrus(hx,hz,y1,dl,n=5,e=.010,rog=.045):   # obrys z falą na bokach; w rogach materiał odstaje i zwisa niżej
    P=[]; 
    for (ax,az),(bx,bz) in (((hx,-hz),(hx,hz)),((hx,hz),(-hx,hz)),((-hx,hz),(-hx,-hz)),((-hx,-hz),(hx,-hz))):
        L=math.hypot(bx-ax,bz-az); m=max(3,int(L/.16)); nx,nz=(bz-az)/L,-(bx-ax)/L
        for i in range(m): t=i/m; r=i==0; P.append((ax+(bx-ax)*t,az+(bz-az)*t,nx,nz,r,(1 if i%2 else -1)))
    def ring(y,k,dy):
        R=[]
        for x,z,nx,nz,r,f in P:
            if r: s=1/math.sqrt(2); R.append((x+math.copysign(s,x)*rog*k,y-dy,z+math.copysign(s,z)*rog*k))
            else: R.append((x+nx*(.004+f*e)*k+0,y,z+nz*(.004+f*e)*k))
        return R
    R=[ring(y1-dl,1.35,.055),ring(y1-dl*.45,.80,.012),ring(y1-.016,.18,0),[(x*(1-.006/hx),y1,z*(1-.006/hz)) for x,z,*_ in P]]; loft3(R,OB,None,55)
def _skos(h,d,y,mat):   # drugi obrus, obrócony o 45 stopni: na blacie ośmiokąt, z każdego boku zwisa trójkąt
    k=d-h; plan([(h,-k),(h,k),(k,h),(-k,h),(-h,k),(-h,-k),(-k,-h),(k,-h)],y+.001,.008,mat,None,0); z=dict(f=0)
    for a in range(4):
        c,s=[(1,0),(0,1),(-1,0),(0,-1)][a]; M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); mocuj(lambda:przod([(-k-.004,y+.004),(-k*.30,y-k*.74),(0,y-k*.96),(k*.30,y-k*.74),(k+.004,y+.004)],-h-.006,.012,mat,None,0),M)
def _nogi4(hx,hz,M=OR,h=.70): [nozka(sx*hx,sz*hz,h,sx*.030,sz*.030,.030,.018,M) for sx in (-1,1) for sz in (-1,1)]; pl(-hx-.02,hx+.02,h-.075,h+.030,-hz-.02,hz+.02,M)
@mebel
def p_stol_o4(): _nogi4(.33,.33); _obrus(.440,.440,.752,.270); _skos(.445,.655,.754,MU_)
@mebel
def p_stol_o2(): _nogi4(.24,.24); _obrus(.345,.345,.752,.270); _skos(.350,.520,.754,MU_)
@mebel
def p_stol_o8(): _nogi4(1.02,.38); [nozka(0,s*.38,.70,0,s*.03,.030,.018,OR) for s in (-1,1)]; _obrus(1.200,.500,.752,.270); klocek(-.92,.92,.748,.760,-.17,.17,MU_)
@mebel
def p_stol_o6():   # okrągły stół na jednej grubej kolumnie, obrus w głębokich fałdach
    toczone([(.300,0),(.300,.030),(.110,.075),(.070,.160),(.070,.560),(.180,.700),(0,.700)],OR,None,8,kat=40); n=28; R=[]
    for y,r,a in ((.400,.735,.030),(.590,.700,.018),(.736,.682,.003),(.752,.670,0)): R.append([(cos(2*pi*i/n)*(r+(a if i%2 else -a)),y,sin(2*pi*i/n)*(r+(a if i%2 else -a))) for i in range(n)][::-1])
    loft3([q[::-1] for q in R],OB,None,60); plan([(cos(a)*.60,sin(a)*.60) for a in np.arange(8)*pi/4+pi/8],.753,.008,MU_,None,0)
@mebel
def p_nakrycie():   # talerz, a obok widelec i nóż; środek to środek talerza, gość siedzi po stronie −z
    toczone([(.066,0),(.128,.014),(.128,.020),(.119,.0185)],*zK('butelka'),8); toczone([(.050,.0045),(.117,.0165),(.119,.0186),(.082,.012),(0,.012)],KL,PO,8)
    pl(.166,.178,0,.008,-.100,.020,CR); pl(.160,.180,.001,.009,.012,.110,CR,.0) ; pl(-.178,-.166,0,.008,-.100,.040,CR); [klocek(-.172+i*.010-.0032,-.172+i*.010+.0032,.0015,.0075,.055,.112,CR) for i in (-1,0,1)]; pl(-.186,-.158,.001,.008,.032,.062,CR)
@mebel
def p_serwetka(): toczone([(.052,0),(.054,.006),(.030,.105),(.006,.178),(0,.180)],KL,PO,6,kat=30); 
@mebel
def p_przyprawy():   # sól i pieprz w metalowym stojaku z uchwytem
    pl(-.062,.062,0,.012,-.036,.036,CR,.0); rurka([(0,.010,0),(0,.125,0)],.007,CR,None,5); toczone([(0,.118),(.014,.130),(0,.142)],CR,None,6)
    for s,k in ((-1,'porcelana'),(1,'szary3')): toczone([(.021,.010),(.024,.050),(.018,.062),(.018,.066)],*zK(k),6,s*.036,0); toczone([(.021,.064),(.021,.078),(.010,.088),(0,.088)],CR,None,6,s*.036,0)
@mebel
def p_menu():   # stojąca karta dań, zgięta na pół
    for s in (-1,1): mocuj(lambda:klocek(-.070,.070,0,.200,-.004,.004,*zK('butelka')),lambda p,s=s:(p[0],p[1]*.985,p[2]+s*(.040-.19*p[1])))
    mocuj(lambda:klocek(-.052,.052,.045,.150,-.0095,0,*zK('papier')),lambda p:(p[0],p[1]*.985,p[2]-(.040-.19*p[1])))
# ---- loże z tralkami, lampa z frędzlami, zieleń
@tkane2
@mebel
def p_loza_r():   # ława loży na dwie osoby: siedzisko i wysokie oparcie z szerokich, pionowych wałków, boki z orzecha
    pl(-.72,.72,0,.090,-.200,.250,KL,.0,CZa); pl(-.735,.735,.085,.330,-.245,.275,OR,.0)
    for s in (-1,1): bokd([(-.290,.060),(.300,.060),(.300,1.130),(.215,1.130),(.130,.640),(-.290,.560)],s*.752,.036,OR,None,.008)
    pod_(-.732,.732,.322,.468,-.285,.180,OL,.050,None,None,.014); t=lambda p:(p[0],p[1],p[2]+.150+(p[1]-.46)*.115)
    pl(-.735,.735,.330,1.120,.262,.292,OR)
    for i in range(6): a=-.732+i*.244; pod_(a+.002,a+.242,.440,1.105,-.030,.070,OL,.045,None,t,.012)
@mebel
def p_tralki():   # przegroda między lożami: orzechowa skrzynia, na niej toczone tralki i gruba poręcz
    pl(-.790,.790,0,.090,-.055,.055,KL,.0,CZa); pl(-.800,.800,.085,.800,-.050,.050,OR); pl(-.812,.812,.795,.835,-.066,.066,OR,.008); pl(-.812,.812,1.215,1.265,-.062,.062,OR,.010)
    for i in range(3): x=-.52+i*.52; pl(x-.235,x+.235,.160,.725,-.058,.058,OC,.006)
    for s in (-1,1): pl(s*.775-.030,s*.775+.030,.830,1.220,-.036,.036,OR)
    for i in range(9): toczone([(.022,.828),(.022,.870),(.014,.885),(.032,.950),(.034,.990),(.016,1.050),(.026,1.110),(.026,1.130),(.015,1.150),(.022,1.180),(.022,1.222)],OR,None,6,-.640+i*.160,0,kat=45)
@mebel
def p_lampa_fr():   # lampa nad stołem loży: kremowy klosz z rdzawymi frędzlami na mosiężnym przewodzie; y=0 to dół frędzli
    loft([(.075,[(a*1.0,b*1.0) for a,b in osm(.205)]),(.190,[(a,b) for a,b in osm(.165)]),(.275,[(a,b) for a,b in osm(.085)])],SW,None,40); toczone([(.030,.270),(.030,.300),(0,.300)],*MB,8); rurka([(0,.295,0),(0,1.700,0)],.007,KL,CZa,4); toczone([(.055,1.690),(.050,1.720),(0,1.720)],*MB,8)
    loft([(.066,osm(.211)),(.092,osm(.209))],*zK('cegla'),30); n=24; pt=lambda i,r:(lambda q:(q[0],q[1]))((lambda O,u:((O[int(u)%8][0]*(1-u%1)+O[(int(u)+1)%8][0]*(u%1)),(O[int(u)%8][1]*(1-u%1)+O[(int(u)+1)%8][1]*(u%1))))(osm(r),i*8/n))
    loft3([[(*pt(i,.200)[:1],0 if i%2 else .030,pt(i,.200)[1]) for i in range(n)]+[],[(pt(i,.207)[0],.070,pt(i,.207)[1]) for i in range(n)]],*zK('cegla2'),45,None,True,True)
@mebel
def p_skrz_sans():   # skrzynia z sansewierią: orzech na czarnych nóżkach, w środku ziemia i sztywne, pionowe liście
    for s in (-1,1):
        for z in (-.110,.110): nozka(s*.520,z,.120,s*.020,0,.018,.012,KL,0,CZa)
    o=lambda q:[(-.600+q,-.160+q),(.600-q,-.160+q),(.600-q,.160-q),(-.600+q,.160-q)]; pierw(o(0),o(.022),.110,.500,OR); klocek(-.585,.585,.120,.450,-.145,.145,*zK('ziemia')); R=np.random.default_rng(8)
    for i in range(15): x=-.52+i*.0743; lisc(x,R.uniform(-.07,.07),R.uniform(0,6.28),.440,R.uniform(.42,.68),R.uniform(.028,.040),R.uniform(.01,.06),('lisc3','butelka')[i%2],.010)
@mebel
def p_palma():   # duża palma w donicy z lastryka: krótki pień i dziewięć łukowatych pióropuszy
    toczone([(.200,0),(.220,.015),(.285,.420),(.310,.428),(.310,.490),(.270,.492),(.262,.440),(0,.445)],'s-lastryko-prl',None,8,kat=38); toczone([(.095,.430),(.080,.560),(.098,.580),(.076,.740),(.092,.760),(.060,.930),(0,.960)],*zK('drewno3') if 'drewno3' in Q else (KL,Q['miod']),7,kat=30)
    for j in range(9):
        a=j*2.4; c,s=cos(a),sin(a); L=.98-.05*(j%3); h=.98-.085*j; T=np.linspace(0,1,6); P=[(c*L*t*.86,.900+h*1.08*t-h*(.75+.05*j)*t*t,s*L*t*.86) for t in T]; rurka(P,[.017,.014,.012,.010,.008,.006],*zK('lisc3'),4,True,40)
        for i in range(8):
            t=.24+.095*i; k=min(4,int(t*5)); f=t*5-k; p=np.array(P[k])*(1-f)+np.array(P[k+1])*f; d=np.array(P[k+1])-np.array(P[k]); d/=np.linalg.norm(d); w=.340*(1-.55*abs(t-.45))
            for q in (-1,1):
                b=np.array([-s,0,c])*q; e=p+(b*.80+d*.55)*w+np.array([0,-.10*w,0]); m=(p+e)/2+np.array([0,.022,0]); n_=np.cross(d,b); r=d*.034; dodaj([p-r*.5,p+r*.5,m+r,m-r,e]+[v-np.array([0,.007,0]) for v in (m+r*.2,)],[f[::-q] for f in ([0,1,2,3],[3,2,4],[1,0,5],[2,1,5],[0,3,5],[4,2,5],[3,4,5])],KL,None,40,Q[('butelka','lisc3')[(i+j)%2]])
@mebel
def p_kula_d():   # wielka okrągła lampa z mlecznego szkła na krótkim pręcie; y=0 to sufit
    toczone([(.090,-.040),(.080,0),(0,0)],*MB,8); rurka([(0,-.030,0),(0,-.300,0)],.012,*MB,5); toczone([(.080,-.330),(.090,-.285),(0,-.275)],*MB,8); toczone([(0,-.790),(.130,-.765),(.232,-.670),(.262,-.560),(.232,-.440),(.130,-.345),(.070,-.322),(0,-.320)],SW,None,8,kat=80)
@mebel
def p_wentylator():   # wentylator pod sufitem: trzy szerokie, białe łopaty; y=0 to sufit
    toczone([(.075,-.055),(.060,0),(0,0)],KL,PO,8); rurka([(0,-.040,0),(0,-.330,0)],.014,KL,PO,6); toczone([(0,-.470),(.070,-.460),(.110,-.420),(.110,-.360),(.060,-.325),(0,-.325)],KL,PO,8)
    for k in range(3): a=k*2*pi/3; c,s=cos(a),sin(a); mocuj(lambda:(pl(.080,.230,-.412,-.398,-.022,.022,CR),plan([(.200,-.045),(.660,-.070),(.690,-.050),(.690,.050),(.660,.070),(.200,.045)],-.392,.014,KL,PO,0)),lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]))
# ---- bufet
@mebel
def p_bufet_s():   # stół bufetowy: biały obrus i plisowana falbana do samej ziemi
    hx,hz,n=.900,.400,.050; P=[]
    for (ax,az),(bx,bz) in (((hx,-hz),(hx,hz)),((hx,hz),(-hx,hz)),((-hx,hz),(-hx,-hz)),((-hx,-hz),(hx,-hz))):
        L=math.hypot(bx-ax,bz-az); m=int(round(L/n/2))*2; nx,nz=(bz-az)/L,-(bx-ax)/L
        for i in range(m): f=.014 if i%2 else -.008; f=0 if i==0 else f; P.append((ax+(bx-ax)*i/m,az+(bz-az)*i/m,nx*f,nz*f))
    loft3([[(x+a*1.5,.004,z+b*1.5) for x,z,a,b in P],[(x+a,.780,z+b) for x,z,a,b in P]],EC,None,30); pl(-hx-.022,hx+.022,.740,.812,-hz-.022,hz+.022,OB,.010)
@mebel
def p_polmisek():   # owalny półmisek z ułożonymi plastrami wędliny i sera
    n=12; e=lambda r,q=.62:[(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r*q) for i in range(n)]; loft([(0,e(.170)),(.018,e(.225)),(.024,e(.225)),(.014,e(.180))],CR,None,40)
    for i in range(9): x=-.150+i*.0375; mocuj(lambda:toczone([(.062-.012*abs(i-4)/4,0),(.062-.012*abs(i-4)/4,.009),(0,.009)],*zK(('cegla2','cegla2','krem')[i%3]),8),lambda p,x=x:(x+p[0]*.82-p[1]*.5,.030+p[0]*.42+p[1]*.8,p[2]))
@mebel
def p_salatka():   # szklana misa sałatki jarzynowej z plasterkami jajka na wierzchu
    toczone([(.060,0),(.075,.006),(.135,.085),(.142,.088),(.128,.088),(.066,.018),(0,.018)],SY,None,8); toczone([(.062,.012),(.118,.078),(.100,.108),(.050,.128),(0,.132)],*zK('krem'),8,kat=60)
    for a in range(4): x,z=cos(a*pi/2+.4)*.058,sin(a*pi/2+.4)*.058; toczone([(.026,.112),(.026,.128),(0,.129)],*zK('porcelana'),6,x,z); toczone([(.012,.124),(.012,.133),(0,.134)],*zK('musztarda'),5,x,z)
@mebel
def p_bemar():   # podgrzewacz do ciepłych dań: metalowa kuweta na nóżkach z zaokrągloną pokrywą
    for x in (-.24,.24):
        for z in (-.13,.13): klocek(x-.012,x+.012,0,.110,z-.012,z+.012,CR)
    pl(-.285,.285,.100,.175,-.175,.175,CR,.012); bokd([(-.165,.172),(-.165,.200),(-.125,.262),(-.050,.292),(.050,.292),(.125,.262),(.165,.200),(.165,.172)],0,.550,CR,None,.006); rurka([(-.070,.285,0),(-.055,.325,0),(.055,.325,0),(.070,.285,0)],.010,KL,CZa,5)
@mebel
def p_samowar():   # samowar: pękaty mosiężny brzuch, kurek, dwa ucha i czajniczek na koronie
    klocek(-.090,.090,0,.022,-.090,.090,*MB); toczone([(.040,.018),(.035,.055),(.095,.090),(.150,.170),(.155,.270),(.120,.340),(.070,.355),(.070,.385),(.090,.395),(0,.395)],*MB,8,kat=45)
    for s in (-1,1): rurka([(s*.140,.200,0),(s*.200,.205,0),(s*.205,.275,0),(s*.135,.290,0)],.012,KL,CZa,5)
    rurka([(0,.115,-.085),(0,.115,-.190),(0,.090,-.200)],.013,*MB,5); klocek(-.022,.022,.128,.142,-.172,-.160,*MB); klocek(-.005,.005,.112,.132,-.171,-.161,*MB); toczone([(.045,.392),(.072,.425),(.066,.470),(.030,.490),(.012,.495),(.012,.510),(0,.512)],KL,PO,8); rurka([(.060,.425,0),(.100,.450,0),(.112,.480,0)],[.013,.009,.007],KL,PO,5); rurka([(-.058,.470,0),(-.100,.465,0),(-.095,.420,0),(-.062,.420,0)],.007,KL,PO,5)
@mebel
def p_koszyk_p():   # wiklinowy koszyk z serwetką
    n=10; e=lambda r:[(cos(2*pi*i/n)*r,sin(2*pi*i/n)*r*.70) for i in range(n)]; loft([(0,e(.120)),(.075,e(.165)),(.082,e(.168)),(.082,e(.150)),(.022,e(.112))],PC,None,40)
@mebel
def p_bulki():   # sześć kajzerek ułożonych w koszyku
    for i,(x,z,y) in enumerate(((-.062,-.030,.022),(.012,-.042,.022),(.072,-.010,.022),(-.030,.036,.022),(.044,.040,.022),(.004,.000,.062))): toczone([(.030,0),(.046,.016),(.042,.036),(.018,.048),(0,.044)],*zK(('miod','musztarda2')[i%2]),7,x,z,y-.022,kat=60)
@mebel
def p_pomocnik():   # szafka kelnerska z orzecha: niski rant na blacie, dwie szuflady na sztućce, otwarta półka na talerze, u dołu drzwiczki
    D0,D1=-.200,.200; [nozka(s*.420,z,.130,s*.015,0,.022,.014,OR) for s in (-1,1) for z in (-.150,.150)]
    for x0,x1 in ((-.480,-.460),(.460,.480)): pl(x0,x1,.115,.930,D0,D1,OR)
    for y in (.115,.470,.735): pl(-.465,.465,y,y+.020,D0+.008,D1-.004,OR)
    pl(-.495,.495,.925,.950,D0-.015,D1+.005,OR,.006); klocek(-.462,.462,.125,.930,D1-.022,D1-.009,BR); pl(-.495,.495,.945,.990,D1-.018,D1+.004,OR); [pl(s*.486-.009,s*.486+.009,.945,.990,D0-.010,D1-.010,OR) for s in (-1,1)]
    for s in (-1,1): a,b=sorted((s*.002,s*.462)); drzwi(a,b,.738,.922,D0+.006,OR,((a+b)/2,.842)); drzwi(a,b,.119,.482,D0+.006,OR,(s*.050,.410))
# ---- bar, winiarnia, kuchenna winda
@mebel
def p_szafka_o(): _szafkaz(OR,CZa)
@mebel
def p_regal_w():   # regał na wino: gruba skrzynia z orzecha i krata przegródek na leżące butelki
    W,H,D=.620,1.900,.170; pl(-W+.02,W-.02,0,.090,-D+.03,D-.01,KL,.0,CZa)
    for s in (-1,1): pl(*sorted((s*W,s*(W-.026))),.085,H,-D,D,OR)
    for y in (.085,H-.026): pl(-W+.020,W-.020,y,y+.026,-D+.003,D-.003,OR)
    klocek(-W+.024,W-.024,.109,H-.024,D-.020,D-.008,OC); nx,ny=6,9
    for i in range(1,ny): y=.111+(H-.137)*i/ny; klocek(-W+.022,W-.022,y-.008,y+.008,-D+.014,D-.012,OR)
    for i in range(1,nx): x=-W+.026+(2*W-.052)*i/nx; klocek(x-.008,x+.008,.100,H-.015,-D+.017,D-.012,OR)
@mebel
def p_wiadro_l():   # wiaderko z lodem i butelką
    toczone([(.075,0),(.080,.008),(.102,.185),(.110,.190),(.110,.200),(.095,.200),(.092,.165),(0,.165)],CR,None,8,kat=40); [rurka([(s*.088,.130,0),(s*.128,.135,0),(s*.128,.165,0),(s*.092,.170,0)],.007,CR,None,4) for s in (-1,1)]
    for i in range(5): a=i*1.3; klocek(cos(a)*.055-.018,cos(a)*.055+.018,.158,.186,sin(a)*.055-.018,sin(a)*.055+.018,SY)
    rurka([(0,.060,0),(.018,.250,.010)],.036,*zK('butelka'),7,True,50); rurka([(.018,.246,.010),(.026,.360,.015)],[.028,.013],*zK('butelka'),7,True,50); rurka([(.024,.335,.014),(.028,.392,.016)],.019,*MB,7)
@mebel
def p_winda_k():   # winda na potrawy: szyb obudowany w całości blachą, w nim prawdziwa wnęka z półką kabiny, nad nią podniesiona żaluzja
    W,H,D=.450,2.300,.270; k=zK('szary2'); pl(-W,W,0,.780,-D,D,CR); pl(-W,W,1.480,H,-D,D,CR); [pl(*sorted((s*W,s*.330)),.775,1.485,-D,D,CR) for s in (-1,1)]; pl(-.335,.335,.775,1.485,.180,D-.001,CR)
    pl(-.345,.345,.770,.795,-D-.045,-D+.020,CR,.006); klocek(-.328,.328,.800,.822,-D+.020,.192,CR); [klocek(-.333,.333,1.290+i*.047,1.334+i*.047,-D+.012+.004*(i%2),-D+.030,CR) for i in range(4)]; klocek(-.333,.333,1.270,1.292,-D+.006,-D+.036,KL,CZa)
    pl(.355,.425,1.050,1.260,-D-.014,-D+.004,CR,.0); [przod([(.390+a,y+b) for a,b in osm(.0165)],-D-.018,.016,KL,kk,0) for y,kk in ((1.205,Q['bordo2']),(1.155,KR),(1.105,KR))]
@wisi
@mebel
def p_tablica_m():   # tablica z kartą dań: orzechowa rama, daszek i trzy kartki
    pl(-.300,.300,0,.780,-.024,-.002,OR,.0); klocek(-.262,.262,.040,.690,-.028,-.020,'s-korek'); pl(-.315,.315,.735,.795,-.045,-.008,OR,.006)
    for x,y,w,h in ((-.130,.385,.095,.270),(.125,.385,.095,.270),(-.010,.075,.150,.260)):
        klocek(x-w,x+w,y,y+h,-.032,-.026,*zK('papier')); klocek(x-w*.6,x+w*.6,y+h-.050,y+h-.032,-.0345,-.030,*zK('bordo')); [klocek(x-w*.75,x+w*(.75-.2*(i%3)),y+.030+i*.034,y+.039+i*.034,-.0345,-.030,*zK('szary3')) for i in range(5)]
@wisi
@mebel
def p_filar_k():   # filar między łukami sali obłożony butelkowymi kaflami; zachodzi za naroża, więc widać go jako cały słup
    klocek(-.445,.445,0,3.335,-.055,-.001,KA); [klocek(*sorted((s*.400,s*.432)),0,2.990,-.010,.190,KA) for s in (-1,1)]
def _okno_w(zas,hw=1.43): _okno(hw,1.0,zas,G=2.990)
@tkane2
@mebel
def p_okno_wielkie(): _okno_w(EC)
@mebel
def p_balustr():   # balustrada antresoli: ta sama rodzina co na schodach: jesionowa poręcz, czarne pręty, co drugi falisty; moduł 1,50 m
    B=(KL,CZa); pl(-.7615,.7615,.955,1.005,-.040,.040,JE,.008); klocek(-.7615,.7615,.900,.925,-.014,.014,*B); klocek(-.7615,.7615,.090,.115,-.014,.014,*B); [klocek(x-.016,x+.016,0,.960,-.018,.018,*B) for x in (-.735,.735)]
    for i in range(1,12):
        x=-.734+i*1.468/12
        if i%3==2: rurka([(x+.026*w,.110+.795*t,0) for t,w in ((0,0),(.2,1),(.4,-1),(.6,1),(.8,-1),(1,0))],.0105,*B,4)
        else: klocek(x-.0075,x+.0075,.110,.905,-.0075,.0075,*B)
# ---- skośny koniec wysunięcia: wysoki na dwa piętra, szyba od pół metra nad podłogą; x=0 to miejsce, gdzie skos dotyka podłogi restauracji, z=0 to oś sali
XS=lambda y:.88*y
def _widok(P,N,u0):
    P=P if np.dot(np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0])),N)<0 else [P[1],P[0],P[3],P[2]]
    #   # szyba z widokiem: jeden czworokąt z obrazem nieba, wzór w metrach
    dodaj([*P,*[tuple(np.array(p)+np.array(N)*.02) for p in P]],[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]],'s-widok',[[((p[u0]+20)/9,max(.01,min(.99,p[1]/7.1)))for p in (P[i%4] for i in f)] for f in ([0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0])],30)
@mebel
def p_skos_r():
    T='s-tynk'; w=12.25; pas=lambda a,b,z0,z1,g=.26,m=T,k=None:przod([(XS(a),a),(XS(a)+g,a),(XS(b)+g,b),(XS(b),b)],(z0+z1)/2,(z1-z0),m,k,0); pas(0,.57,-w,w); pas(4.70,5.0,-w,w); klocek(4.40,4.66,5.0,7.1,-w,w,T); Z=[(9.65,14.4),(15.3,20.55),(21.45,26.7),(27.6,32.35)]; q=[-w]+[v-21 for z in Z for v in z]+[w]
    for i in range(0,10,2): pas(.57,4.70,q[i],q[i+1])
    for z0,z1 in Z:
        z0-=21; z1-=21; pas(.575,.63,z0,z1,.10,KL,PO); pas(4.64,4.695,z0,z1,.10,KL,PO); [pas(.60,4.68,*sorted((a,b)),.12,KL,PO) for a,b in ((z0,z0+.06),(z1-.06,z1))]
        x=lambda y:XS(y)+.12; _widok([(x(.57),.57,z0),(x(.57),.57,z1),(x(4.7),4.7,z1),(x(4.7),4.7,z0)],(.6,-.7,0),2)
def _bok(P,okna,s):   # ściana boczna z części; s=−1 przód (z=8,75), s=1 tył; x liczone od 42,45
    for p in P: przod([(x-42.45,y) for x,y in p],s*.13,.26,'s-tynk',None,0)
    for p in okna:
        q=[(x-42.45,y,s*.14) for x,y in p]; _widok(q,(0,0,s),0); n=len(q)
        for i in range(n):
            a,b=np.array(q[i][:2]),np.array(q[(i+1)%n][:2]); d=(b-a)/np.linalg.norm(b-a); m=np.array([-d[1],d[0]]); c=np.mean([k[:2] for k in q],0); m=m if (c-a)@m>0 else -m; przod([tuple(a),tuple(b),tuple(b+m*.06),tuple(a+m*.06)],s*(.09+i%2*.012),.08,KL,PO,0)
@mebel
def p_skos_n(): x=lambda y:42.45+.88*y; _bok([[(38,0),(x(0),0),(x(.35),.35),(38,.35)],[(38,.35),(38.11,.35),(40.794,3.4),(38,3.4)],[(40.4,3.4),(40.794,3.4),(43.83,6.85),(40.4,6.85)],[(41.01,.35),(x(.35),.35),(46.85,5.0),(46.85,6.85),(46.73,6.85)],[(40.4,6.85),(46.85,6.85),(46.85,7.1),(40.4,7.1)]],[[(38.11,.35),(41.01,.35),(46.73,6.85),(43.83,6.85)]],-1)
@mebel
def p_skos_s(): x=lambda y:42.45+.88*y; _bok([[(37,0),(x(0),0),(x(1),1),(37,1)],[(37,1),(37.2,1),(37.2,2.9),(37,2.9)],[(41.83,1),(x(1),1),(x(2.9),2.9),(43.5,2.9)],[(37,2.9),(x(2.9),2.9),(x(3.4),3.4),(37,3.4)],[(40.4,3.4),(x(3.4),3.4),(x(4.6),4.6),(40.4,4.6)],[(40.4,4.6),(40.8,4.6),(40.8,6.5),(40.4,6.5)],[(45.0,4.6),(x(4.6),4.6),(46.85,5.0),(46.85,6.5),(45.7,6.5)],[(40.4,6.5),(46.85,6.5),(46.85,7.1),(40.4,7.1)]],[[(37.2,1),(41.83,1),(43.5,2.9),(37.2,2.9)],[(40.8,4.6),(45.0,4.6),(45.7,6.5),(40.8,6.5)]],1)
@tkane2
@mebel
def p_sofa2_m(): _fotel2(MU_,2)
@tkane2
@mebel
def p_fotel2_m(): _fotel2(MU_)
@tkane2
@mebel
def p_puf_m(): _puf(MU_)
@tkane
@mebel
def p_sofa3_g(): _fotel2(NG,3)
@tkane
@mebel
def p_hoker_m(): n=len(CZ); MEBLE['p_hoker'](); CZ[n:]=[(c[0],c[1],MU_ if c[2]==SK else OR if c[2] in(MA,JE) else c[2],None if c[2]==SK else c[3],*c[4:]) for c in CZ[n:]]
@tkane2
@mebel
def p_okno_waskie_e(): _okno(.38,.16,EC,3.262)
@tkane2
@mebel
def p_okno_boczne_e(): _okno(.80,.99,EC,3.262)
@tkane2
@mebel
def p_okno_zaslony_e(): _okno(.75,1.04,EC)
@tkane2
@mebel
def p_okno_tylne_e(): _okno(1.05,1.04,EC)
@tkane2
@mebel
def p_okno_kon(): _okno(2.0,.52,EC,3.10)
def _wino_l(k,f): toczone([(.036,-.145),(.038,-.135),(.038,.030),(.015,.085),(.0145,.118),(0,.118)],*zK(k),7,mac=lambda p:(p[0],.0355+p[2],-p[1]),kat=45); toczone([(.0175,.085),(.0175,.128),(0,.129)],*zK(f),7,mac=lambda p:(p[0],.0355+p[2],-p[1]),kat=45)
@mebel
def p_wino_l(): _wino_l('butelka','bordo2')
@mebel
def p_wino_c(): _wino_l('czern','musztarda2')
@mebel
def p_pomocnik_j(): n=len(CZ); MEBLE['p_pomocnik'](); CZ[n:]=[(c[0],c[1],JE if c[2]==OR else c[2],*c[3:]) for c in CZ[n:]]
@tkane2
@mebel
def p_okno_loza(): _okno(.38,1.32,EC,3.262,1.32)
@tkane2
@mebel
def p_okno_loza_s(): _okno(1.43,1.32,EC,2.990,1.32)
def _zam(id,Z): n=len(CZ); MEBLE[id](); CZ[n:]=[(c[0],c[1],Z.get(c[2],c[2]),*c[3:]) for c in CZ[n:]]
@mebel
def p_stol_m_o(): _zam('p_stol_m',{MA:OR})
@mebel
def p_stolik_b_o(): _zam('p_stolik_b',{MA:OR})
