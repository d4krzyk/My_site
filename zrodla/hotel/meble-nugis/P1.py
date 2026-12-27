# PRL: nowy styl mebli (2026-12-27, zdjęcia od autora). Płaskie forniry na połysk, cienkie krawędzie, szczupłe nogi zwężane ku dołowi, cienkie poduchy.
# Kanciasta sylwetka i miękkie cieniowanie zostają. Mebel jest PUSTY: naczynia, książki i serwetki to osobne rzeczy na końcu pliku.
from B2 import *
MA='p-mahon'; OR='p-orzech'; JE='p-jesion'; BR='p-brzoza'; CC='p-czeczota'; NB='p-obicie-siwe'; ZI='p-zielen'; SK='p-skaj'; OL='p-oliwka'; WI='p-wino'; NA='p-narzuta'; CR='metal'; CZa=Q['czern']; KR=Q['krem']; PO=Q['porcelana']; SW='swiatlo'; SY='p-szyba'
def _pas(c):   # tkanina rzutowana z sześciu stron w osiach poduszki: wzór leży prosto i zmienia się tylko na jej krawędziach
    P=np.array(c[0],float); q=P-P.mean(0); A=np.linalg.svd(q,full_matrices=False)[2]; ix=int(np.argmax(np.abs(A[:,0]))); X=np.array([1.,0,0]); B=[A[i] for i in range(3) if i!=ix]; B=[b*np.sign(b[int(np.argmax(np.abs(b)))]) for b in B]; S=uvm.KAFEL[c[2]]; U=[]
    for f in c[1]:
        p=q[f]; n=sum((np.cross(p[a]-p[0],p[(a+1)%len(f)]-p[0]) for a in range(len(f))),np.zeros(3)); k=int(np.argmax([abs(n@X),abs(n@B[0]),abs(n@B[1])])); a,b=((B[1],B[0]) if k==0 else (X,B[1]) if k==1 else (X,B[0])); U.append([(.5+float(v@a)/S,.5+float(v@b)/S) for v in p])
    return (c[0],c[1],c[2],U,*c[4:])
def tkane(f):   # dekorator: wszystkie części z tkanin dostają prosty wzór
    def g(): n=len(CZ); f(); CZ[n:]=[_pas(c) if c[2] in(OL,WI,NA,NB,ZI,SK,'p-zaslona') and c[3] is None else c for c in CZ[n:]]
    g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
def pl(x0,x1,y0,y1,z0,z1,mat,f=.003,kolor=None): bryla(x0,x1,y0,y1,z0,z1,mat,f,f,kolor=kolor,kat=30,n=1)   # płyta meblowa: cienka, z ledwo ściętą krawędzią
def drzwi(x0,x1,y0,y1,z,mat,galka=None,g=.020): # gładkie skrzydło; galka=(x,y)
    pl(x0+.003,x1-.003,y0+.003,y1-.003,z-g,z+.004,mat,.0035)
    if galka: mosiadz(*galka,z-g)
def mosiadz(x,y,z,r=.011): toczone([(r*.6,-.003),(r*.6,.008),(r,.014),(r*.85,.022),(0,.024)],KL,Q['musztarda2'],6,mac=lambda p:(x+p[0],y+p[2],z-p[1]),kat=50)
def nozka(x,z,h,dx=0,dz=0,a=.020,b=.012,mat=OR,y0=0,kolor=None): rurka([(x,y0+h,z),(x+dx,y0,z+dz)],[a,b],mat,kolor,4,True,30)   # noga szczupła, zwężana; dx, dz: rozchylenie
# ---------- MEBLOŚCIANKA: moduły po 80 cm, wspólne linie podziału ----------
def segment(mod,mat=MA,wn=BR,H=2.16,D=.44,Dg=.32,wm=.80):   # dół głębszy (D) niż góra (Dg), blat na szwie; wnęki wyłożone jasną brzozą, tylko krawędzie w kolorze frontów; szafa ma pełną głębokość
    n=len(mod); W=n*wm; z0,z1=-D/2,D/2; zg=z1-Dg; g=.020; Y=(.085,.625,1.640); pel=lambda i:0<=i<n and mod[i]=='szafa'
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
        def dw(u,v,yg,zz): [drzwi(a-.007+(c-a+.007)*k,(c if k==0 else b+.007),u,v,zz+.002,mat,(c+(-.045 if k==0 else .045),yg)) for k in (0,1)]
        def polka(y,zz=0): pl(a-.005,b+.005,y-g/2,y+g/2,zf+.006,zf+.024,mat); klocek(a-.003,b+.003,y-g/2+.0025,y+g/2-.0025,zf+.018,z1-.0225,wn)
        def wneka(u,v):   # wyłożenie: plecy i dwa boki
            klocek(a-.003,b+.003,u-.004,v+.004,z1-.027,z1-.016,wn); [klocek(*q,u-.0045,v+.0045,zf+.022,z1-.020,wn) for q in ((a-.003,a+.003),(b-.003,b+.003))]
        pl(a-.005,b+.005,Y[2]-g/2,Y[2]+g/2,zf+.005,z1-.017,mat); dw(Y[2]+.004,H-.004,Y[2]+.055,zf)
        if m=='szafa': dw(Y[0]+.002,Y[2]-.004,.98,z0); continue
        dw(Y[0]+.002,Y[1]-.004,Y[1]-.055,z0)
        if m=='barek': wneka(.65,.895); wneka(1.335,1.63); polka(.905); polka(1.325); drzwi(a-.007,b+.007,.905,1.325,zf+.002,mat); mosiadz(c,1.285,zf-.018,.009)
        elif m=='szuflady':   # trzy małe szuflady, obok klapa
            wneka(.65,.895); wneka(1.335,1.63); polka(.905); polka(1.325); q=a+.27
            for k in range(3): drzwi(a-.007,q,.905+k*.14,1.045+k*.14,zf+.002,mat,((a+q)/2,.975+k*.14))
            drzwi(q,b+.007,.905,1.325,zf+.002,mat); mosiadz((q+b)/2,1.285,zf-.018,.009)
        elif m=='witryna':   # przesuwane szyby w dwóch rowkach, szklana półka
            wneka(.65,1.63); polka(1.185)
            for y in (.646,1.165): pl(a-.004,b+.004,y,y+.010,zf+.008,zf+.034,mat,.002)
            klocek(a+.004,c+.03,.652,1.168,zf+.024,zf+.028,SY); klocek(c-.03,b-.004,.652,1.168,zf+.013,zf+.017,SY); klocek(a-.002,b+.002,.905,.911,zf+.05,z1-.024,SY)
        elif m=='polki': wneka(.65,1.63); polka(.965); polka(1.305)
@mebel
def p_meblosc(): segment(['szuflady','witryna','szafa'])
@mebel
def p_segment(): segment(['szafa','barek'])
@mebel
def p_segment_j(): segment(['szafa','polki'],CC)
@mebel
def p_meblosc_c(): segment(['szafa','witryna','barek'],CC)
# ---------- SIEDZENIA ----------
@tkane
@mebel
def p_fotel():   # rama z boków: przednia noga prosta, tylna odchylona, płaski podłokietnik wystający przed nogę; dwie cienkie poduchy
    for s in (-1,1):
        x=s*.315; bokd([(-.335,0),(-.300,0),(-.285,.575),(-.340,.575)],x,.030,OR,None,.005); bokd([(.355,0),(.385,0),(.300,.552),(.245,.552)],x,.030,OR,None,.005)
        bokd([(-.395,.578),(-.380,.562),(.330,.540),(.340,.552),(.335,.566),(-.390,.602)],s*.319,.056,OR,None,.006)
        bokd([(-.300,.235),(.300,.175),(.318,.235),(-.300,.300)],s*.301,.022,OR,None,.004)
    for z,y in ((-.245,.235),(.215,.195)): pl(-.300,.300,y+.045,y+.086,z-.012,z+.012,OR)
    tilt=lambda a,oy,oz:(lambda p:(p[0],oy+(p[1])*cos(a)-(p[2])*sin(a),oz+(p[1])*sin(a)+(p[2])*cos(a)))
    pod_(-.285,.285,0,.105,-.330,.265,OL,.030,None,tilt(.110,.292,-.020),.012); pod_(-.285,.285,0,.105,-.020,.545,OL,.030,None,tilt(-1.255,.360,.235),.012)
@tkane
@mebel
def p_fotel2():   # kanciasty fotel klubowy: tapicerowana skrzynia, czarne lakierowane nakładki na podłokietnikach, krótkie skośne nóżki
    pl(-.315,.315,.170,.300,-.340,.330,WI,.012); 
    for s in (-1,1):
        bokd([(-.375,.155),(.345,.155),(.375,.560),(-.355,.560)],s*.345,.085,WI,None,.014); bokd([(-.405,.556),(.350,.556),(.345,.578),(-.395,.590),(-.410,.580)],s*.345,.070,KL,CZa,.007)
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-.300,.300,0,.130,-.350,.240,WI,.035,None,t(.07,.296,-.020),.014); pod_(-.302,.302,0,.120,-.080,.560,WI,.035,None,t(-1.32,.330,.265),.014)
    for sx in (-1,1): nozka(sx*.300,-.300,.170,sx*.025,-.030,.020,.012); nozka(sx*.300,.290,.170,sx*.025,.045,.020,.012)
@tkane
@mebel
def p_puf():   # kwadratowy puf na krótkich nóżkach
    pod_(-.235,.235,.110,.400,-.235,.235,NB,.040,None,None,.018); [nozka(sx*.185,sz*.185,.125,sx*.012,sz*.012,.018,.012) for sx in (-1,1) for sz in (-1,1)]
@tkane
@mebel
def p_wersalka():   # wersalka: skrzynia z forniru, siedzisko i oparcie tej samej długości, boki jak deski, wałek
    W=.96; pl(-W+.006,W-.006,.115,.255,-.395,.340,MA,.004)
    for s in (-1,1): bokd([(-.420,.085),(.400,.085),(.465,.560),(.440,.580),(-.320,.500),(-.420,.470)],s*(W+.002),.030,MA,None,.006); [nozka(s*(W-.13),z,.120,0,0,.020,.015,KL,0,CZa) for z in (-.33,.28)]
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-W+.008,W-.008,0,.185,-.420,.300,OL,.045,None,t(.05,.250,-.020),.014); pod_(-W+.008,W-.008,0,.150,-.06,.520,OL,.045,None,t(-1.32,.330,.315),.014)
@mebel
def p_krzeslo_g():   # krzesło gięte: okrągławe siedzisko ze sklejki, tylne nogi przechodzą w oparcie, pięć szczebli i obręcz pod siedziskiem
    warstwy(obrys(.205,.200,.075,.180),[(.438,.008),(.446,0),(.462,0),(.468,.010)],JE,None,40)
    for s in (-1,1):
        rurka([(s*.198,0,.255),(s*.150,.440,.152),(s*.168,.640,.200),(s*.190,.800,.262)],[.013,.018,.016,.014],JE,None,6); nozka(s*.150,-.150,.445,s*.035,-.035,.018,.012,JE)
    P=lambda y,z,k:[(x,y,z+k*(1-(x/.2)**2)) for x in np.linspace(-.196,.196,7)]
    pasek(P(.795,.262,.030),.070,.020,JE,None,.006); pasek(P(.560,.190,.020),.024,.016,JE,None,.005)
    for x in (-.11,-.055,0,.055,.11): q=1-(x/.2)**2; rurka([(x,.556,.190+.020*q),(x,.775,.256+.030*q)],.0075,JE,None,5)
    rurka([(cos(a)*.240,.250,sin(a)*.245+.012) for a in np.arange(14)*2*pi/12],.0095,JE,None,5,False)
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
@tkane
@mebel
def p_lozko1():   # tapczan hotelowy: niska skrzynia na nóżkach, materac pod narzutą, wałek i niski zagłówek z półeczką
    pl(-.450,.450,.120,.290,-.985,.965,MA,.004); [nozka(sx*.400,sz*.900-.01,.130,0,0,.022,.016,KL,0,CZa) for sx in (-1,1) for sz in (-1,1)]
    pl(-.462,.462,.115,.880,.965,.988,MA,.004); pl(-.458,.458,.700,.720,.845,.970,MA,.003)
    # narzuta przykrywa materac i schodzi na boki nierówną krawędzią
    R=[]; 
    for y,o in ((.185,.030),(.300,.024),(.430,.018),(.468,.002),(.482,-.030)): R.append((y,odsun(obrys(.450,.935,.05),-o)))
    P=[]; 
    for k,(y,ob) in enumerate(R): P.append([(x,y+(.012*np.sin(z*9+x*4) if k==0 else 0),z-.035) for x,z in ob])
    loft3(P,NA,None,60)
    pod_(-.330,.330,.470,.575,.560,.830,KL,.060,PO,None,.020)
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
    pl(-.478,.478,.198,.214,-.165,.165,MA)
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
@mebel
def p_tv():   # drewniana skrzynka na cienkich, rozchylonych nogach: jasny front, wypukły kineskop w czarnej ramce, z prawej suwak i dwa klawisze
    y0,y1,hw,hd=.500,.925,.315,.190
    pl(-hw,hw,y0,y1,-hd,hd-.02,JE,.006); pl(-hw+.012,hw-.012,y0+.012,y1-.012,-hd-.010,-hd+.02,KL,.004,KR); bryla(-.20,.20,y0+.05,y1-.06,hd-.03,hd+.075,KL,.05,.03,kolor=CZa)
    cx,cy=-.050,.735; O=lambda w,h:[(cx+a,cy+b) for a,b in ((w,-h*.55),(w*1.02,0),(w,h*.55),(w*.88,h*.94),(w*.5,h*1.02),(-w*.5,h*1.02),(-w*.88,h*.94),(-w,h*.55),(-w*1.02,0),(-w,-h*.55),(-w*.88,-h*.94),(-w*.5,-h*1.02),(w*.5,-h*1.02),(w*.88,-h*.94))]
    F=lambda p:(p[0],p[2],-p[1]); loft([(hd-.005,O(.232,.172)),(hd+.018,O(.228,.168)),(hd+.022,O(.212,.152)),(hd+.003,O(.204,.146))],KL,CZa,30,F); loft([(hd-.002,O(.206,.148)),(hd+.014,O(.200,.142)),(hd+.022,O(.12,.085))],'p-ekran',None,75,F)
    klocek(.232,.244,.640,.890,-hd-.0125,-hd,KL,CZa); klocek(.226,.250,.790,.806,-hd-.019,-hd,CR); [klocek(.228,.248,y,y+.016,-hd-.018,-hd,KL,k) for y,k in ((.586,Q['cegla']),(.560,PO))]
    klocek(-.26,.29,.527,.541,-hd-.013,-hd,KL,CZa)
    for sx in (-1,1): 
        for sz in (-1,1): nozka(sx*.235,sz*.120-.01,.510,sx*.060,sz*.055,.012,.008,KL,0,CZa)
    for sz in (-1,1): pl(-.255,.255,.476,.4945,sz*.120-.030,sz*.120-.002,KL,.003,CZa)
@mebel
def p_lampa():   # lampa stojąca na wysięgniku: ciężka stopa, cienka rurka, marszczony abażur z ciemną lamówką
    toczone([(.135,0),(.135,.014),(.120,.026),(.022,.034),(0,.034)],KL,CZa,8,.0,.0); rurka([(0,.02,0),(0,1.36,0),(-.03,1.43,0),(-.10,1.455,0),(-.300,1.455,0)],.0085,KL,Q['musztarda2'],6)
    abazur(-.300,0,1.205,1.415,.175,.120); rurka([(-.300,1.395,0),(-.300,1.460,0)],.012,KL,Q['musztarda2'],6); toczone([(.016,1.30),(.022,1.34),(0,1.40)],KL,CZa,6,-.300)
def abazur(cx,cz,y0,y1,r0,r1,n=16):   # fałdy: co drugi punkt cofnięty; dwie lamówki
    V=lambda r,y,k:(y,[(cx+cos(2*pi*i/n)*r*(1-.055*(i%2))*k,cz+sin(2*pi*i/n)*r*(1-.055*(i%2))*k) for i in range(n)]); loft([V(r0,y0+.012,.93),V(r0,y0,1),V(r1,y1,1),V(r1,y1-.010,.90)],SW,None,24)
    for r,y in ((r0,y0),(r1,y1)): rurka([(cx+cos(2*pi*i/n)*r*(1-.055*(i%2))*1.004,y,cz+sin(2*pi*i/n)*r*(1-.055*(i%2))*1.004) for i in range(n+2)],.0055,KL,Q['cegla'],4,False)
@wisi
@mebel
def p_zyrandol():   # pięć mlecznych kul na mosiężnych ramionach; y=0 to sufit
    M=Q['musztarda2']; toczone([(.055,-.030),(.050,-.004),(0,0)],KL,M,8); rurka([(0,-.02,0),(0,-.62,0)],.008,KL,M,6); toczone([(0,-.74),(.030,-.71),(.045,-.67),(.022,-.60),(0,-.58)],KL,M,8)
    for i in range(5):
        a=2*pi*i/5; c,s=cos(a),sin(a); rurka([(c*.02,-.66,s*.02),(c*.14,-.70,s*.14),(c*.25,-.665,s*.25),(c*.265,-.61,s*.265)],.008,KL,M,6); toczone([(.018,-.615),(.036,-.590),(.036,-.580),(0,-.578)],KL,M,8,c*.265,s*.265)
        toczone([(.030,-.585),(.062,-.555),(.074,-.510),(.060,-.462),(.026,-.440),(0,-.438)],SW,None,8,c*.265,s*.265)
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
    n=9; w=.062
    for i in range(n):
        x=(i-(n-1)/2)*w; bryla(x-w*.42,x+w*.42,.075,.640,-.058,.058,KL,.018,.022,kolor=KR,n=1)
    for y in (.125,.585): rurka([(-n*w/2+.03,y,0),(n*w/2-.03,y,0)],.026,KL,KR,8)
    for s in (-1,1): pl(s*.186-.014,s*.186+.014,0,.10,-.040,.040,KL,.004,KR)
    x=n*w/2+.05; rurka([(n*w/2-.04,.125,0),(x,.125,0),(x,0,0)],.013,KL,KR,6); toczone([(.022,0),(.022,.03),(.014,.036),(0,.036)],KL,CZa,8,x,0,.122)
@wisi
@mebel
def p_okno_zaslony():   # karnisz z drewna, cienka firanka do parapetu i dwie zasłony do ziemi; początek układu na podłodze, tył przy ścianie
    pl(-1.10,1.10,2.985,3.055,-.115,-.004,MA,.006); H=2.990
    def fala(x0,x1,y0,z,a,n,mat,g=.010,roz=0):
        m=n*4; X=np.linspace(x0,x1,m+1); f=lambda i,k:z+a*np.sin(i/4*2*pi)*k; c=(x0+x1)/2
        R=[[(c+(x-c)*k,y,f(i,q)-g/2) for i,x in enumerate(X)]+[(c+(x-c)*k,y,f(i,q)+g/2) for i,x in list(enumerate(X))[::-1]] for y,k,q in ((y0,1+roz,1.15),(y0+.6*(H-y0),1+roz*.3,1),(H,1,.8))]; loft3(R,mat,None,70)
    fala(-.80,.80,1.04,-.052,.010,13,'p-firanka',.004)
    for s in (-1,1): a,b=sorted((s*.72,s*1.08)); fala(a,b,.030,-.085,.020,5,'p-zaslona',.012,.05)
# ---------- ŁAZIENKA ----------
@mebel
def p_wanna():   # wanna w obudowie z białych płytek, u dołu cofnięty czarny cokół; bateria i słuchawka na ścianie z tyłu
    W,D,h=.805,.36,.555; PLT='s-plytki-prl'; U=1.2
    def plk(x0,x1,z0,z1): # płytki liczone od rogu obudowy
        y0,y1=.075,h-.030; V=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; F=[[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[3,7,6,2],[0,1,5,4]]; uv=[]
        for f in F: p=np.array([V[i] for i in f]); k=int(np.argmax(np.abs(np.cross(p[1]-p[0],p[2]-p[0])))); uv.append([((q[0]+W if k!=0 else q[2]+D)/U,(q[1]-.075 if k!=1 else q[2]+D)/U) for q in p])
        dodaj(V,F,PLT,uv,30,None)
    plk(-W,W,-D,-D+.03); plk(-W+.03,W-.03,D-.03,D); plk(-W,-W+.03,-D+.03,D); plk(W-.03,W,-D+.03,D)
    pl(-W+.02,W-.02,0,.08,-D+.03,D-.004,'s-czern',.003)
    ob=lambda w,d,r,cx=0:[(x+cx,z) for x,z in obrys(w,d,r)]
    loft([(h-.42,ob(W-.16,D-.12,.10)),(h-.20,ob(W-.08,D-.06,.10)),(h-.045,ob(W-.05,D-.035,.06)),(h-.040,ob(W+.012,D+.012,.03)),(h-.006,ob(W+.012,D+.012,.03)),(h,ob(W+.004,D+.004,.03)),(h+.001,ob(W-.075,D-.060,.10)),(h-.03,ob(W-.095,D-.078,.10)),(h-.26,ob(W-.135,D-.105,.11,-.012)),(h-.385,ob(W-.19,D-.145,.11,-.02))],KL,PO,50)
    toczone([(.028,0),(.028,.006),(0,.007)],CR,None,8,.50,0,h-.387)
@wisi
@mebel
def p_bateria():   # bateria ścienna: dwa krzyżaki, wylewka i słuchawka na wężu
    rurka([(-.075,0,-.055),(.075,0,-.055)],.018,CR,None,8)
    for s in (-1,1):
        rurka([(s*.075,0,.0),(s*.075,0,-.060)],.013,CR,None,6); toczone([(.030,-.004),(.030,.006),(0,.008)],CR,None,8,mac=lambda p,s=s:(s*.075+p[0],p[2],-p[1]))
        for a in (0,pi/2): rurka([(s*.105,-.034*cos(a),-.055-.034*sin(a)),(s*.105,.034*cos(a),-.055+.034*sin(a))],.008,CR,None,6)
        rurka([(s*.07,0,-.055),(s*.112,0,-.055)],.010,CR,None,6)
    rurka([(0,0,-.055),(0,-.010,-.105),(0,-.014,-.190),(0,-.045,-.205)],.011,CR,None,6)
    rurka([(0,.005,-.055),(0,.075,-.055)],.010,CR,None,6); rurka([(-.050,.078,-.055),(.050,.078,-.055)],.012,KL,CZa,6); rurka([(-.045,.078,-.055),(-.085,.082,-.055),(-.112,.070,-.055)],[.010,.012,.018],CR,None,8); rurka([(-.106,.080,-.055),(-.128,.046,-.055)],[.030,.036],CR,None,8)
    rurka([(.045,.078,-.055),(.080,.070,-.058),(.100,.0,-.090),(.085,-.120,-.095),(.040,-.160,-.090),(.008,-.110,-.080),(.004,-.010,-.062)],.0065,CR,None,6)
@wisi
@mebel
def p_umywalka():   # umywalka na ścianie, pod nią widoczny chromowany syfon; y=0 to podłoga
    y=.84; O=lambda w,a,b,r:[(w-r,a),(w,a+r),(w*1.0,b),(-w,b),(-w,a+r),(-w+r,a)]
    loft([(y-.175,O(.17,-.21,-.004,.05)),(y-.115,O(.245,-.300,-.004,.08)),(y-.060,O(.285,-.360,-.004,.09)),(y-.008,O(.290,-.365,-.004,.09)),(y,O(.280,-.355,-.004,.088)),(y+.0005,O(.235,-.312,-.105,.075)),(y-.020,O(.222,-.298,-.115,.075)),(y-.105,O(.15,-.250,-.140,.05))],KL,PO,50)
    pl(-.288,.288,y-.012,y+.075,-.040,-.008,KL,.010,PO); toczone([(.020,0),(.020,.004),(0,.005)],CR,None,8,0,-.195,y-.106)
    rurka([(0,y-.17,-.170),(0,y-.30,-.170)],.016,CR,None,8); toczone([(.032,0),(.036,.02),(.036,.075),(.026,.09),(0,.09)],CR,None,8,0,-.170,y-.385); rurka([(0,y-.335,-.16),(0,y-.335,-.003)],.014,CR,None,8); toczone([(.036,-.002),(.036,.008),(0,.010)],CR,None,8,mac=lambda p:(p[0],y-.335+p[2],-p[1]))
    # kran na ścianie nad misą
    rurka([(-.055,y+.17,-.045),(.055,y+.17,-.045)],.014,CR,None,8); rurka([(0,y+.17,-.002),(0,y+.17,-.05)],.016,CR,None,8); rurka([(0,y+.17,-.045),(0,y+.235,-.08),(0,y+.245,-.14),(0,y+.215,-.195),(0,y+.185,-.20)],.010,CR,None,6)
    for s in (-1,1): [rurka([(s*.072,y+.17-.026*cos(a),-.045-.026*sin(a)),(s*.072,y+.17+.026*cos(a),-.045+.026*sin(a))],.0075,KL,PO,6) for a in (0,pi/2)]; rurka([(s*.05,y+.17,-.045),(s*.080,y+.17,-.045)],.008,CR,None,6)
@wisi
@mebel
def p_lustro():   # trapezowe lustro w cienkiej chromowanej ramce i szklana półeczka na dwóch wspornikach; y=0 to półka
    P=[(-.235,.090),(.235,.090),(.300,.620),(-.300,.620)]; przod(P[::1],-.010,.018,CR,None,.004); G=[(-.221,.103),(.221,.103),(.284,.607),(-.284,.607)]; V=[(x,y,-.0225) for x,y in G]+[(x,y,-.010) for x,y in G]
    dodaj(V,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'a2-lustro',None,30,None)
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
def ks(w,h,g,k):   # książka stojąca grzbietem do przodu: dwie okładki, grzbiet i blok kartek schowany w środku
    for t in (-1,1): pl(t*g/2-(.0045 if t>0 else 0),t*g/2+(0 if t>0 else .0045),0,h,-w/2+.002,w/2,KL,.001,Q[k])
    pl(-g/2+.0025,g/2-.0025,.0025,h-.0025,-w/2-.001,-w/2+.005,KL,.002,Q[k]); klocek(-g/2+.0032,g/2-.0032,.004,h-.006,-w/2+.003,w/2-.006,KL,Q['papier'])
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
@mebel
def p_dywan():   # 2.4 x 1.6: jeden cały obraz, bez powtarzania; frędzle na krótszych bokach
    W,D,h=1.20,.80,.011; V=[(-W,0,-D),(W,0,-D),(W,0,D),(-W,0,D),(-W+.004,h,-D+.004),(W-.004,h,-D+.004),(W-.004,h,D-.004),(-W+.004,h,D-.004)]; F=[[4,7,6,5],[0,1,2,3],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]
    uv=[[((V[i][0]+W)/(2*W)*.996+.002,(V[i][2]+D)/(2*D)*.996+.002) for i in f] for f in F]; uv=[[(a,b) for a,b in q] if i<2 else [(a*.999,b*.999+.0009*k) for k,(a,b) in enumerate(q)] for i,q in enumerate(uv)]; dodaj(V,F,'p-dywan',uv,30,None)
if __name__=='__main__': arkusz('P1')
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
            c=lambda y,a:[(sx*.56+u*a,y,z+v*a) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([c(.055,.048),c(.60,.078)],JE,None,30); toczone([(0,0),(.050,0),(.050,.022),(.030,.030),(.026,.060),(0,.060)],KL,CZa,8,sx*.56,z)
    # łoże z suknem: jedna płyta z wycięciami na łuzy, więc bila naprawdę ma gdzie wpaść
    X,Z,cx,cz,q=W-.075,L-.075,.614,1.254,.051; N=[]; luk=lambda x,z,a,b,n=6:[(x+q*cos(t),z+q*sin(t)) for t in np.linspace(a,b,n)]
    cwi=lambda sx,sz:[(sx*X,sz*(cz-q))]+[(sx*x,sz*z) for x,z in luk(cx,cz,-pi/2,-pi,5)]+[(sx*(cx-q),sz*Z)]
    N=cwi(1,1)+cwi(-1,1)[::-1]+[(-X,q)]+[(-x,z) for x,z in luk(cx,0,pi/2,3*pi/2,7)]+[(-X,-q)]+cwi(-1,-1)+cwi(1,-1)[::-1]+[(X,-q)]+[(x,z) for x,z in luk(cx,0,3*pi/2,pi/2,7)]+[(X,q)]
    n=len(N); V=[(x,.700,z) for x,z in N]+[(x,.745,z) for x,z in N]; tr=troj_plan(N); F=[[a,b,c] for a,b,c in tr]+[[c+n,b+n,a+n] for a,b,c in tr]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]
    dodaj(V,F,SU,None,30,None); pl(-W+.061,W-.061,.445,.465,-L+.061,L-.061,JE)
    for s in (-1,1):   # skrzynia i banda: jedna deska na bok, narożniki na styk
        pl(s*(W-.030)-.030,s*(W-.030)+.030,.43,.735,-L,L,JE,.006); pl(-W+.0605,W-.0605,.43,.735,s*(L-.030)-.030,s*(L-.030)+.030,JE,.006)
        pl(s*(W-.035)-.055,s*(W-.035)+.055,.735,.800,-L-.02,L+.02,OR,.010); pl(-W+.0905,W-.0905,.735,.800,s*(L-.035)-.055,s*(L-.035)+.055,OR,.010)
        # gumowe bandy obite suknem, przerwane przy łuzach
        for z in (-1,1): bryla(*sorted((s*(W-.125),s*(W-.088))),.742,.786,*sorted((z*.075,z*(L-.205))),SU,.010,.010,n=1)
        bryla(-W+.205,W-.205,.742,.786,*sorted((s*(L-.125),s*(L-.088))),SU,.010,.010,n=1)
        for z in (-1,0,1): toczone([(0,.600),(.055,.600),(.055,.8035),(.047,.8065),(.045,.614),(0,.614)],KL,CZa,8,s*.614,z*1.254)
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
        V=[(x,y,z) for y in (.6995,.7050) for x,z in P]; F=[[0,1,2],[3,5,4],[0,3,4,1],[1,4,5,2],[2,5,3,0]]; uv=[[((-V[i_][0]*sin(m)+V[i_][2]*cos(m))/1.2+i*.137,(V[i_][0]*cos(m)+V[i_][2]*sin(m))/1.2) for i_ in f] for f in F]; dodaj(V,F,JE,uv,30,None)
    for i in range(3): a=2*pi*i/3+pi/6; rurka([(cos(a)*.27,.678,sin(a)*.27),(cos(a)*.36,0,sin(a)*.36)],[.034,.020],JE,None,4,True,30)
    warstwy([(cos(a)*.312,sin(a)*.312) for a in np.arange(n)*2*pi/n],[(.225,.004),(.232,0),(.246,.004)],JE,None,30)
@tkane
@mebel
def p_fotel3():   # lekki fotel klubowy: miękka muszla siedziska i oparcia, drewniane nogi połączone podłokietnikiem jak odwrócone V
    t=lambda a,oy,oz:(lambda p:(p[0],oy+p[1]*cos(a)-p[2]*sin(a),oz+p[1]*sin(a)+p[2]*cos(a)))
    pod_(-.265,.265,0,.115,-.290,.260,ZI,.040,None,t(.10,.315,-.030),.014); pod_(-.260,.260,0,.095,-.040,.440,ZI,.045,None,t(-1.24,.390,.215),.014)
    pl(-.290,.290,.300,.345,-.258,-.226,OR,.004); pl(-.290,.290,.265,.310,.256,.286,OR,.004)
    for s in (-1,1):
        bokd([(-.330,0),(-.302,0),(-.150,.585),(-.225,.585)],s*.300,.034,OR,None,.006); bokd([(.375,0),(.402,0),(.190,.585),(.115,.585)],s*.300,.034,OR,None,.006)
        bokd([(-.350,.580),(.250,.560),(.262,.575),(.240,.592),(-.330,.616),(-.356,.604)],s*.304,.062,OR,None,.007); bokd([(-.262,.285),(.255,.240),(.262,.285),(-.250,.335)],s*.298,.022,OR,None,.004)
@mebel
def p_kredens():   # witryna klubowa na smukłych nogach: przesuwane szyby u góry, otwarta wnęka, dwoje drzwiczek; ścianki lekko rozchylone
    W,D=.62,.19; z0,z1=-D,D
    for s in (-1,1): deska([(s*(W-.02),.296),(s*W,.296),(s*(W+.03),1.340),(s*(W+.01),1.340)][::s],2*D,MA,None,.004); [nozka(s*(W-.09),z,.310,s*.035,z*.12,.018,.011,MA) for z in (-.14,.14)]
    pl(-W+.004,W-.004,.302,.322,z0+.004,z1-.003,MA); pl(-W-.022,W+.022,1.322,1.348,z0-.012,z1-.002,MA); pl(-W-.002,W+.002,.690,.710,z0+.003,z1-.013,MA); pl(-W-.010,W+.010,.950,.970,z0+.005,z1-.013,MA)
    klocek(-W-.004,W+.004,.312,1.332,z1-.018,z1-.008,BR); drzwi(-W+.006,0,.322,.690,z0+.006,MA,(-.05,.62)); drzwi(0,W-.006,.322,.690,z0+.006,MA,(.05,.62))
    for y in (.966,1.310): pl(-W-.008,W+.008,y,y+.014,z0+.012,z0+.038,MA,.002)
    klocek(-W+.004,.03,.972,1.318,z0+.027,z0+.031,SY); klocek(-.03,W-.004,.972,1.318,z0+.016,z0+.020,SY)
@mebel
def p_lada():   # moduł baru 1,20 m: front z pikowanego skaju w drewnianej ramie, gruby blat, z tyłu półka dla barmana, mosiężny podnóżek
    W,D=.60,.28
    pl(-W,W,1.045,1.090,-D-.10,D,MA,.008)
    for s in (-1,1): pl(s*(W-.012)-.012,s*(W-.012)+.012,0,1.048,-D,D-.02,MA)
    pl(-W+.022,W-.022,.930,1.047,-D+.004,-D+.030,MA); pl(-W+.022,W-.022,0,.110,-D+.026,-D+.056,KL,.003,CZa); pl(-W+.022,W-.022,.100,.150,-D+.004,-D+.030,MA)
    pl(-W+.022,W-.022,.080,1.040,-D+.036,-D+.052,MA); pikowane(-W+.024,W-.024,.149,.931,-D+.030,6,4,SK)
    pl(-W+.020,W-.020,.560,.580,-D+.050,D-.03,BR); pl(-W+.020,W-.020,.120,.140,-D+.050,D-.03,BR)
    rurka([(-W+.03,.200,-D-.090),(W-.03,.200,-D-.090)],.016,KL,Q['musztarda2'],8); [rurka([(s*.46,.200,-D-.090),(s*.46,.128,-D+.010)],.010,KL,Q['musztarda2'],6) for s in (-1,1)]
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
