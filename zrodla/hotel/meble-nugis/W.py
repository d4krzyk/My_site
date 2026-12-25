# WZORCE świata Nugis, wersja „stolarska”: połączenia, szczeliny i własny kształt każdej rzeczy
from stolarka import *
def tapicerowane(hw,n,mat='obicie',kolor=None,ks=None):   # rodzina fotel–kanapa: hw pół szerokości, n poduszek
    px,pz=hw-.07,.33; rama(px,pz,.155,.235,a=.075,luk=.018,kop=.055)
    B=[(-.40,.225),(-.445,.30),(-.455,.52),(-.40,.605),(-.27,.615),(.04,.555),(.13,.60),(.235,.815),(.30,.865),(.40,.85),(.425,.79),(.385,.50),(.365,.225)]  # bok: podłokietnik przechodzi jednym ruchem w skrzydło oparcia
    for s in (-1,1): deska(B,.15,mat,kolor,.032,lambda p,s=s:(s*(hw-.075)-p[2]+s*.05*max(0,p[1]-.25),p[1],p[0]),60)
    iw=hw-.145
    warstwy(obrys(iw+.02,.33,.03),[(.225,.02),(.245,0),(.315,0)],mat,kolor,40)
    plyta([(-iw-.03,.24),(iw+.03,.24),(iw+.055,.62),(iw+.03,.86),(iw*.55,.925),(-iw*.55,.925),(-iw-.03,.86),(-iw-.055,.62)],-.385,-.205,mat,kolor,.05,lambda p:(p[0],p[1],p[2]+.20*max(0,p[1]-.36)),55)
    w=iw/n
    for i in range(n):
        cx=-iw+w*(2*i+1); M=lambda p,cx=cx:(p[0]+cx,p[1],p[2]-.095); siedzisko(obrys(w-.012,.315,.03,luk=(.02,0,.004)),.315,.455,mat,kolor,M,.035,ks=ks)
        G=lambda p,cx=cx:(p[0]+cx,.462+(p[2]+.18)*.98+p[1]*.0,.185-p[1]+.20*max(0,.475+(p[2]+.18)-.36)); siedzisko(obrys(w-.012,.18,.05,luk=(0,.02,0)),0,.075,mat,kolor,G,.03,ks=ks)
@mebel
def w_fotel(): tapicerowane(.45,1)
@mebel
def w_kanapa(): tapicerowane(.98,2)
@mebel
def w_krzeslo():
    # tylna noga i słupek oparcia to jeden gięty kawałek drewna
    for s in (-1,1):
        loft3([[(s*x-s*0+a*sx,y,z+b*sz) for sx,sz in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z,a,b in ((0,.205,.262,.017,.018),(.20,.198,.222,.021,.022),(.43,.190,.195,.024,.026),(.62,.188,.222,.021,.022),(.80,.182,.275,.016,.016))],'drewno',None,30)
        noga2(s*.215,-.205,.425,.052,.03)
    deska([(-.165,.425),(-.165,.355),(-.08,.375),(.08,.375),(.165,.355),(.165,.425)],.024,'drewno',None,.005,lambda p:(p[0],p[1],p[2]-.185))
    for s in (-1,1): deska([(-.17,.425),(-.17,.36),(-.05,.38),(.05,.38),(.185,.36),(.185,.425)],.022,'drewno',None,.005,lambda p,s=s:(-p[2]+s*.196,p[1],p[0]))
    pasek([(-.19,.20,.0),(.19,.20,.0)],.03,.022) ; [pasek([(s*.200,.20,-.185),(s*.195,.20,.215)],.03,.022) for s in (-1,1)]
    O=obrys(.235,.215,.045,.205,(.018,0,0)); blat(O,.415,.452); siedzisko(odsun(O,.022),.445,.478,puch=.022,szew=False)
    # oparcie: wygięta deska wpuszczona między słupki, z profilowaną górą
    pasek([(-.187,.755,.262),(-.10,.765,.292),(0,.77,.302),(.10,.765,.292),(.187,.755,.262)],.15,.026,H=[.115,.15,.165,.15,.115]); pasek([(-.187,.575,.213),(0,.58,.243),(.187,.575,.213)],.045,.02)
@mebel
def w_stolik():
    rama(.29,.29,.30,.375,a=.06,luk=.02,kop=.09); blat(obrys(.385,.385,.13,luk=(.022,.022,.022)),.365,.43)
    blat(obrys(.262,.262,.05),.145,.17); [pasek([(s*.265,.150,-.275),(s*.265,.150,.275)],.035,.022) for s in (-1,1)]
@mebel
def w_stol(): rama(.365,.365,.585,.69,a=.075,luk=.03,kop=.045); blat(obrys(.44,.44,.10,luk=(.02,.02,.02)),.68,.75)
@mebel
def w_biurko():
    skrzynia(-.655,-.255,.10,.675,-.31,.31,[(-.625,-.285,.475,.65),(-.625,-.285,.29,.455),(-.625,-.285,.125,.27)])
    for a,b in ((.475,.65),(.29,.455),(.125,.27)): szuflada(-.625,-.285,a,b,-.31)
    warstwy([(x-.455,z) for x,z in obrys(.18,.27,.02)],[(0,.01),(.105,0)],'listwa')
    for z in (-.285,.285): noga2(.645,z,.675,.07,.04)
    pasek([(.61,.22,-.25),(.61,.22,.25)],.05,.028); deska([(-.24,.671),(-.24,.56),(.02,.585),(.38,.585),(.60,.56),(.60,.671)],.026,'drewno',None,.006,lambda p:(p[0],p[1],p[2]-.264))
    deska([(-.27,.675),(-.27,.34),(.60,.34),(.60,.675)],.024,'drewno',None,.006,lambda p:(p[0],p[1],p[2]+.25)); deska([(-.23,.675),(-.23,.57),(.0,.59),(.0,.59),(.23,.57),(.23,.675)],.026,'drewno',None,.006,lambda p:(-p[2]+.612,p[1],p[0]))
    blat(obrys(.70,.345,.07,luk=(.022,0,0)),.665,.75)
@mebel
def w_szafa():
    rama(.45,.255,.165,.235,a=.075,luk=.02,kop=.045,cof=.004); D=[(-.425,-.008,.585,1.955),(.008,.425,.585,1.955),(-.425,-.008,.275,.555),(.008,.425,.275,.555)]
    skrzynia(-.465,.465,.235,1.985,-.27,.27,D,r=.035)
    for i,(a,b,c,d) in enumerate(D):
        szuflada(a,b,c,d,-.27,uch=None if i<2 else 'pol')
        if i<2:   # drzwi ramowo-płycinowe: płycina w środku ramiaka, ścięta u góry
            e=.055; h=.10; deska([(a+e,c+e),(b-e,c+e),(b-e,d-e-h),(b-e-h*.8,d-e),(a+e+h*.8,d-e),(a+e,d-e-h)],.018,'drewno',None,.008,lambda p:(p[0],p[1],p[2]-.281))
    for s in (-1,1): listewka(s*.036,1.16,-.280,.11)
    blat(obrys(.505,.30,.06,luk=(.018,0,0)),1.975,2.05)
def komoda(hw,hd,y,rz,kol,uch='pol',nog=.155,r=.03):  # rodzina: komoda, nocna, szafka; rz rzędy, kol kolumny szuflad
    rama(hw-.02,hd-.015,nog,nog+.05,a=.06,luk=.014,kop=.045,cof=.004); y0,y1=nog+.05,y-.055; g=.028; W_=(2*hw-g*(kol+1))/kol; H_=(y1-y0-g*(rz+1))/rz
    D=[(-hw+g+i*(W_+g),-hw+g+i*(W_+g)+W_,y0+g+j*(H_+g),y0+g+j*(H_+g)+H_) for i in range(kol) for j in range(rz)]; skrzynia(-hw,hw,y0,y1,-hd,hd,D,r=r)
    for d in D: szuflada(*d,-hd,uch=uch)
    blat(obrys(hw+.035,hd+.03,.05,luk=(.015,0,0)),y-.065,y)
@mebel
def w_komoda(): komoda(.56,.18,.73,2,2)
@mebel
def w_nocna(): komoda(.185,.17,.53,2,1)
def lozko(hw,npod=1,kol=None,glow=1.02): # rodzina łóżek; hw pół szerokości ramy
    kol=K['niebieski'] if kol is None else kol; B=K['biel']
    for s in (-1,1):
        noga2(s*hw,-1.0,.337,.085,.03); loft3([[(s*(hw-.04)+a*sx,y,.99+a*sz) for sx,sz in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,a in ((0,.03),(.20,.04),(glow-.05,.04),(glow-.03,.030))],'drewno',None,30)
        pasek([(s*(hw-.02),.265,-.95),(s*(hw-.02),.265,.96)],.13,.035)
    deska([(-hw+.07,.33),(-hw+.07,.20),(-hw*.5,.225),(hw*.5,.225),(hw-.07,.20),(hw-.07,.33)],.04,'drewno',None,.008,lambda p:(p[0],p[1],p[2]-.975))
    T=glow-.13; deska([(-hw+.07,.28),(hw-.07,.28),(hw-.07,T),(hw*.55,T+.07),(0,T+.10),(-hw*.55,T+.07),(-hw+.07,T)],.045,'drewno',None,.012,lambda p:(p[0],p[1],p[2]+.99))
    n=max(3,round(hw/.11)); e=.055; iw=hw-.07-e   # trzy płyciny w zagłówku
    for i in range(n): a=-iw+2*iw*i/n+.012; b=-iw+2*iw*(i+1)/n-.012; t=lambda x:T-.035+.09*(1-(x/hw)**2); deska([(a,.60),(b,.60),(b,t(b)),(a,t(a))],.014,'drewno',None,.005,lambda p:(p[0],p[1],p[2]+.966))
    warstwy(obrys(hw-.045,.955,.06),[(.28,.01),(.31,0),(.475,0),(.505,.025)],'kolory',B,60)
    # kołdra: opada na boki, dolny brzeg lekko faluje, przy głowie wywinięta
    zp,zt=-1.005,.30; X=hw+.012; N=8; L=[(X,zp+.09+(zt-zp-.09)*i/N) for i in range(N+1)]; O=[*L,*[(-x,z) for x,z in L[::-1]],(-X+.08,zp),(-X*.35,zp-.012),(X*.35,zp-.012),(X-.08,zp)]; m=len(O); fal=lambda i:.022*math.sin(i*2.1)+.012*math.sin(i*.9)
    U=[(x*(1-.035/X),-.35+(z+.35)*.95) for x,z in O]; C=[(x*.62,-.35+(z+.35)*.72) for x,z in O]; loft3([[(x,.245+fal(i),z) for i,(x,z) in enumerate(O)],[(x*.996,.40,z*.998) for x,z in O],[(x,.51,z) for x,z in odsun(O,.012)],[(x,.555,z) for x,z in U],[(x,.578+.006*math.sin(i*1.7),z) for i,(x,z) in enumerate(C)]],'kolory',kol,70)
    pasek([(-X-.004,.40,.355),(-X+.012,.535,.355),(-X+.07,.585,.355),(-X*.4,.603,.355),(X*.4,.603,.355),(X-.07,.585,.355),(X-.012,.535,.355),(X+.004,.40,.355)][::1],.0,.0,'kolory',B) if 0 else loft3([[(x,y,z) for x,y in ((-X-.006,.36),(-X-.004,.50),(-X+.045,.572),(-X*.4,.596),(X*.4,.596),(X-.045,.572),(X+.004,.50),(X+.006,.36),(X-.012,.36),(X-.04,.49),(-X+.04,.49),(-X+.012,.36))][::-1] for z in (.235,.25,.40,.418)],'kolory',B,50)
    p=(hw-.07)/npod
    for i in range(npod): cx=-(hw-.07)+p*(2*i+1); q=.6*(-1)**i; siedzisko(obrys(p-.035,.19,.045,luk=(-.018,-.018,-.02)),0,.075,'kolory',B,lambda v,cx=cx,q=q:(cx+v[0]*cos(.05*q)-v[2]*sin(.05*q),.488+v[1]+.20*(v[2]+.19),.70+v[2]+v[0]*.05*q),.055,ks=K['blekit'])
@mebel
def w_lozko(): lozko(.47)
def abazur(y0,y1,r0,r1,n=8,cx=0,cz=0): # klosz z rąbkiem u góry i u dołu, na widocznej obręczy
    toczone([(r0*.93,y0+.012),(r0*.985,y0+.012),(r1*.985,y1-.010),(r1*.90,y1-.010),(r1*.25,y1-.034)],'swiatlo',None,n,cx,cz,kat=60)
    for r,y in ((r0+.003,y0),(r1+.003,y1-.022)): toczone([(r*.93,y+.002),(r,y),(r-.002,y+.022),(r*.93,y+.02),(r*.93,y+.002)],'kolory',K['piasek'],n,cx,cz,kat=45)
    toczone([(.012,y1-.035),(.012,y1+.008),(.022,y1+.016),(.018,y1+.034),(0,y1+.038)],'listwa',None,6,cx,cz)
@wisi
@mebel
def w_lampka():
    toczone([(.078,0),(.082,.016),(.05,.03),(.034,.045),(.062,.095),(.068,.13),(.05,.175),(.022,.195),(.022,.215)],'kolory',K['porcelana'],8,kat=50); toczone([(.030,.193),(.030,.207),(.016,.212),(.016,.26)],'listwa',None,8); abazur(.235,.42,.15,.095)
    rurka([(.010,.252,0),(.06,.252,-.017),(.07,.24,-.02),(.07,.17,-.02)],.004,'metal',n=4); toczone([(0,-.012),(.011,0),(0,.012)],'metal',None,6,.07,-.02,.165)
@mebel
def w_lampa():
    for k in range(3): a=2*pi*k/3+.5; c,s=cos(a),sin(a); loft3([[(c*r-s*b*q,y+h*t,s*r+c*b*q) for q,t in ((1,0),(1,1),(-1,1),(-1,0))] for r,y,b,h in ((.215,0,.013,.028),(.15,.065,.017,.036),(.035,.17,.02,.06))],'drewno',None,30)
    toczone([(.036,.14),(.042,.16),(.042,.25),(.024,.275),(.020,.70),(.028,.715),(.028,.755),(.019,.77),(.017,1.18)],'drewno',None,8); toczone([(.030,.712),(.034,.722),(.034,.748),(.030,.758)],'listwa',None,8); abazur(1.16,1.52,.235,.15)
    rurka([(.012,1.172,0),(.09,1.172,-.045),(.10,1.16,-.05),(.10,1.04,-.05)],.005,'metal',n=4); toczone([(0,-.014),(.013,0),(0,.014)],'metal',None,6,.10,-.05,1.035)
@wisi
@mebel
def w_telefon():
    kb=K['czern']; P=[(-.105,0),(-.112,.014),(-.092,.036),(-.03,.082),(.012,.108),(.062,.108),(.082,.085),(.092,.02),(.088,0)]   # profil boczny odlany w jednym kawałku: skos z tarczą i podniesione widełki
    def M(p): t=p[1]/.108; k=1-.30*t; return (-p[2]*k,p[1],p[0])
    deska(P,.235,'kolory',kb,.016,M,35)
    n=np.array([0,.80,-.60]); u=np.array([1,0,0]); v=np.cross(u,n); C=np.array([0,.055,-.066]); T=lambda p:tuple(C+u*p[0]+v*p[2]+n*(p[1]-.002)); toczone([(.052,-.004),(.052,.008),(.046,.014),(0,.014)],'kolory',K['porcelana'],8,mac=T)
    for k in range(7): a=.9+k*.75; toczone([(.0075,.013),(.0075,.0165),(0,.0168)],'kolory',kb,6,cos(a)*.033,sin(a)*.033,mac=T)
    toczone([(.018,.013),(.016,.020),(0,.021)],'kolory',K['bordo2'],8,mac=T)
    for s in (-1,1): deska([(-.030,.0),(.034,0),(.040,.034),(.024,.034),(.014,.014),(-.010,.014),(-.020,.034),(-.036,.034)],.018,'kolory',kb,.004,lambda p,s=s:(s*.052-p[2],.100+p[1],.037+p[0]))   # widełki z wcięciem na słuchawkę
    pasek([(-.125,.128,.037),(-.085,.142,.037),(-.04,.148,.037),(.04,.148,.037),(.085,.142,.037),(.125,.128,.037)],.026,.030,'kolory',kb,.007,H=[.034,.028,.024,.024,.028,.034])
    for s in (-1,1): toczone([(.030,-.022),(.034,-.010),(.026,.012),(.014,.022)],'kolory',kb,8,mac=lambda p,s=s:(s*.122+p[0],.112+p[1]+s*0,.037+p[2]),kat=45)
    rurka([(-.128,.095,.04),(-.150,.05,.02),(-.150,.012,.0),(-.128,.009,.045),(-.095,.012,.07)],.0065,'kolory',kb,5)
@mebel
def w_telewizor():
    rama(.255,.135,.205,.252,a=.045,luk=.008,kop=.06,cof=.004)
    Q=lambda w,h,cx,cy,r:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
    F=lambda p:(p[0],p[2],-p[1])   # pierścienie wzdłuż osi przód–tył: skorupa z jednego kawałka, przód zawija się do wnęki ekranu
    E=lambda w,h,r:Q(w,h,-.075,.455,r)
    loft([(-.17,Q(.235,.165,0,.44,.05)),(-.05,Q(.30,.215,0,.452,.045)),(.17,Q(.325,.225,0,.460,.04)),(.205,Q(.315,.215,0,.460,.04)),(.205,Q(.300,.200,0,.460,.035)),(.185,Q(.290,.190,0,.460,.03))],'drewno',None,32,F)
    loft([(.180,Q(.296,.196,0,.460,.03)),(.192,Q(.296,.196,0,.460,.03)),(.192,E(.200,.176,.05)),(.200,E(.193,.169,.05)),(.182,E(.165,.141,.045))],'kolory',K['krem'],30,F,False,False)
    loft([(.178,E(.170,.146,.045)),(.190,E(.140,.116,.05)),(.196,E(.07,.055,.03))],'szklo',None,80,F,False)
    for y,r in ((.575,.038),(.475,.030)): toczone([(r*1.2,-.004),(r*1.2,.004),(r,.007),(r*.88,.030),(0,.032)],'kolory',K['miod'],8,mac=lambda p,y=y:(.212+p[0],y+p[2],-.186-p[1]),kat=35); klocek(.2085,.2155,y+.006,y+r*.8,-.222,-.215,'kolory',K['krem'])
    for i in range(4): klocek(.165,.262,.300+i*.028,.313+i*.028,-.1965,-.184,'kolory',SZ)
    loft([(-.235,Q(.12,.09,0,.43,.03)),(-.165,Q(.20,.135,0,.435,.04))],'kolory',SZ,32,F); [klocek(-.09,.09,.375+i*.045,.388+i*.045,.232,.239,'kolory',K['szary3']) for i in range(3)]
    toczone([(.055,.655),(.058,.688),(.035,.706),(.018,.716),(0,.718)],'kolory',SZ,8,kat=45)
    for s in (-1,1): rurka([(s*.012,.708,.0),(s*.20,.985,.03)],[.008,.005],n=5); toczone([(0,-.015),(.014,0),(0,.015)],'metal',None,6,s*.20,.03,.988)
@mebel
def w_umywalka():
    k=K['porcelana']; loft([(y,odsun(obrys(a,b,a*.42,c),0)) for y,a,b,c in ((0,.135,.12,.12),(.045,.128,.113,.112),(.07,.098,.09,.085),(.40,.075,.07,.07),(.56,.092,.085,.10),(.66,.125,.11,.13))],'kolory',k,45,lambda p:(p[0],p[1],p[2]+.075))
    O=obrys(.275,.225,.085,.245,(.03,0,.012)); S=lambda o,s=1:[(x,z*s) for x,z in odsun(O,o)]; loft([(.60,S(.135)),(.70,S(.055)),(.775,S(.012)),(.80,S(0)),(.835,S(0)),(.845,S(.010)),(.845,S(.035)),(.82,S(.052)),(.74,S(.10)),(.715,S(.165))],'kolory',k,50)
    warstwy(obrys(.245,.045,.02,luk=(0,0,0)),[(.82,0),(.865,0),(.905,.0),(.915,.010)],'kolory',k,38,lambda p:(p[0],p[1],p[2]+.185))
    toczone([(.030,.0),(.030,.010),(.018,.016)],'metal',None,8,0,.185,.912); rurka([(0,.915,.185),(0,.985,.185),(0,1.02,.165),(0,1.02,.10),(0,.99,.075)],[.017,.016,.016,.015,.017],n=6)
    for s,c in ((-1,K['bordo2']),(1,K['niebieski'])): toczone([(.026,0),(.026,.008),(.012,.012),(.012,.03)],'metal',None,8,s*.135,.185,.912); [deska([(-.034,-.009),(.034,-.009),(.034,.009),(-.034,.009)],.016,'metal',None,.004,lambda p,q=q,s=s:(s*.135+p[0]*cos(q)-p[1]*sin(q),.949+p[2],.185+p[0]*sin(q)+p[1]*cos(q))) for q in (.4,.4+pi/2)]; toczone([(.012,.045),(.012,.052),(0,.055)],'kolory',c,8,s*.135,.185,.910)
    toczone([(.020,.708),(.020,.720),(0,.720)],'metal',None,8,0,0)
@mebel
def w_wc():
    k=K['porcelana']; G=lambda w,p,t,r,cz:[(x,z+cz) for x,z in obrys(w*.80,(p+t)/2,r,w*.86,(w*.16,0,w*.18))]
    loft([(0,G(.125,.19,.19,.045,.03)),(.035,G(.122,.185,.185,.045,.03)),(.06,G(.10,.16,.17,.04,.04)),(.17,G(.10,.15,.17,.04,.03)),(.27,G(.15,.22,.19,.06,-.02)),(.355,G(.192,.25,.21,.075,-.045)),(.385,G(.196,.255,.21,.075,-.045))],'kolory',k,50)
    loft([(.384,G(.195,.255,.20,.075,-.05)),(.394,G(.205,.262,.20,.08,-.05)),(.408,G(.205,.262,.20,.08,-.05)),(.412,G(.198,.255,.195,.08,-.05))],'drewno',None,30); loft([(.414,G(.198,.255,.195,.08,-.05)),(.418,G(.205,.262,.20,.08,-.05)),(.434,G(.203,.26,.20,.08,-.05)),(.444,G(.175,.23,.17,.07,-.05))],'drewno',None,30)
    for s in (-1,1): rurka([(s*.07-.03,.425,.155),(s*.07+.03,.425,.155)],.016,n=6)
    warstwy([(x,z+.235) for x,z in obrys(.165,.075,.02,.16)],[(.36,.02),(.385,0),(.43,0)],'kolory',k); loft([(y,[(x,z+.235) for x,z in obrys(w,.085,.03,w,(.012,0,0))]) for y,w in ((.42,.178),(.44,.186),(.755,.204))],'kolory',k,38); blat([(x,z+.235) for x,z in obrys(.218,.098,.035,luk=(.014,0,0))],.748,.80,'kolory',k); galka2(0,0,0,.022) ; Pk=CZ.pop(); CZ.append((np.array([(x,.80-z,y+.235) for x,y,z in Pk[0]]),*Pk[1:]))
@mebel
def w_regal():
    for s in (-1,1): deska([(-.165,0),(-.165,1.74),(-.11,1.86),(.165,1.86),(.165,0),(.10,0),(.06,.045),(-.06,.045),(-.10,0)],.045,'drewno',None,.007,lambda p,s=s:(s*.465-p[2],p[1],p[0]))   # boki z wycięciem na dole i ściętą górą
    klocek(-.445,.445,.08,1.85,.14,.16,'drewno'); deska([(-.445,.095),(-.445,.02),(-.36,.02),(-.30,.05),(.30,.05),(.36,.02),(.445,.02),(.445,.095)],.022,'listwa',None,.005,lambda p:(p[0],p[1],p[2]-.135)); blat(obrys(.50,.165,.03,luk=(.012,0,0)),1.85,1.91,mac=lambda p:(p[0],p[1],p[2]+.012))
    PO=(.09,.53,.97,1.41)
    for y in PO: klocek(-.445,.445,y,y+.032,-.142,.142,'drewno'); deska([(-.445,-.022),(.445,-.022),(.445,.022),(-.445,.022)],.016,'drewno',None,.005,lambda p,y=y:(p[0],y+.014+p[1],p[2]-.150))
    rn=np.random.default_rng(4); B=[K[q] for q in ('bordo','niebieski','piasek','cegla','granat','szalwia','krem')]
    def ks(x,y,w,h,g,c,st=0):  # książka: okładka, wsunięty blok kartek, pasek na grzbiecie
        M=lambda p:(x+p[0]*cos(st)+p[1]*sin(st),y+p[1]*cos(st)-p[0]*sin(st)*0+max(0,p[0])*0,p[2]); deska([(0,0),(w,0),(w,h),(0,h)],g,'kolory',c,.008,lambda p:M((p[0],p[1],p[2]-.02))); klocek(.007,w-.007,h-.004,h+.004,-g/2-.008,g/2-.03,'kolory',K['papier'],lambda p:M(p)); klocek(.0,w,h*.72,h*.80,-g/2-.0235,-g/2-.012,'kolory',K['krem'] if c not in(K['krem'],K['piasek']) else K['bordo'],lambda p:M(p))
    for q,y in enumerate(PO[1:]):
        x=-.435; kon=(.20,.05,.30)[q]
        while x<kon: w=rn.uniform(.05,.085); ks(x,y+.032,w-.004,rn.uniform(.24,.325),rn.uniform(.19,.215),B[int(rn.integers(7))]); x+=w
        ks(x+.004,y+.028,.055,.27,.20,B[(q*3+1)%7],.26)
    for x,w,h,c in ((-.24,.19,.24,'piasek2'),(.20,.17,.19,'blekit')): warstwy([(a+x,b) for a,b in obrys(w,.12,.015)],[(.122,.006),(.13,0),(.122+h,0)],'kolory',K[c]); warstwy([(a+x,b) for a,b in obrys(w+.008,.128,.018)],[(.10+h,0),(.15+h,0),(.156+h,.01)],'kolory',K[c]); klocek(x-.045,x+.045,.17,.215,-.1235,-.118,'kolory',K['papier'])
    toczone([(.046,0),(.052,.012),(.080,.06),(.082,.10),(.05,.155),(.032,.175),(.046,.20),(.038,.20),(.026,.178)],'kolory',K['blekit'],8,.27,-.01,PO[2]+.032,kat=50); [rurka([(.27,PO[2]+.2,-.01),(.27+a,PO[2]+.33,-.01+b)],.005,'kolory',18,4) for a,b in ((-.05,.0),(.03,.03),(.04,-.04))]
@mebel
def w_lodowka():
    k=K['biel']
    Q=lambda w,y0,y1,r,cx=0:[(cx+w,y0+r*.5),(cx+w*1.0,(y0+y1)/2),(cx+w,y1-r),(cx+w-r*.45,y1-r*.3),(cx+w-r*1.3,y1),(cx,y1+.012*(r>.06)),(cx-w+r*1.3,y1),(cx-w+r*.45,y1-r*.3),(cx-w,y1-r),(cx-w,(y0+y1)/2),(cx-w,y0+r*.5),(cx-w+r*.5,y0),(cx+w-r*.5,y0)]; F=lambda p:(p[0],p[2],-p[1])
    loft([(-.31,odsun(Q(.30,.10,1.47,.11),.03)),(-.28,Q(.30,.10,1.47,.11)),(.215,Q(.30,.10,1.47,.11)),(.222,odsun(Q(.30,.10,1.47,.11),.008))],'kolory',k,40,F)
    loft([(.218,odsun(Q(.30,.10,1.47,.11),.02)),(.238,odsun(Q(.30,.10,1.47,.11),.02))],'kolory',SZ,40,F,False)      # uszczelka: ciemna szczelina dookoła drzwi
    R=lambda y0,y1,r:[(.298,y0+.02),(.298,(y0+y1)/2),(.298,y1-r),(.298-r*.45,y1-r*.3),(.298-r*1.3,y1),(0,y1+.012*(r>.06)),(-.298+r*1.3,y1),(-.298+r*.45,y1-r*.3),(-.298,y1-r),(-.298,(y0+y1)/2),(-.298,y0+.02),(-.278,y0),(.278,y0)]
    for y0,y1,r in ((1.035,1.468,.11),(.105,1.02,.022)): D=R(y0,y1,r); loft([(.236,odsun(D,.004)),(.244,D),(.275,D),(.300,odsun(D,.022)),(.312,odsun(D,.075))],'kolory',k,45,F,False)
    for y,l in ((1.14,.075),(.86,.12)):   # klamka: dźwignia na podstawie
        deska([(-.02,-l),(.02,-l),(.024,0),(.02,l),(-.02,l),(-.024,0)],.014,'metal',None,.005,lambda p,y=y:(.225+p[0],y+p[1],p[2]-.312)); pasek([(.225,y+l*.75,-.312),(.225,y+l*.6,-.352),(.222,y-l*.6,-.352),(.222,y-l*.95,-.340)][::-1],.026,.018,'metal',None,.005)
    deska([(-.07,-.016),(.07,-.016),(.078,.016),(-.062,.016)],.010,'kolory',K['granat'],.003,lambda p:(-.13+p[0],1.33+p[1],p[2]-.314)); warstwy(obrys(.265,.24,.03),[(.03,.01),(.105,0)],'kolory',SZ); [toczone([(.026,0),(.03,.008),(.022,.04)],'metal',None,8,sx*.23,sz*.21) for sx in (-1,1) for sz in (-1,1)]
    for y in (.17,.92,1.10,1.36): klocek(-.306,-.282,y,y+.05,-.262,-.225,'metal')
@mebel
def w_kuchenka():
    k=K['biel']; warstwy(obrys(.27,.25,.02),[(0,.01),(.075,0)],'kolory',SZ); skrzynia(-.295,.295,.07,.845,-.265,.28,[(-.262,.262,.235,.665),(-.262,.262,.095,.215)],'kolory',k,r=.022)
    szuflada(-.262,.262,.095,.215,-.265,'kolory',k,None); szuflada(-.262,.262,.235,.665,-.265,'kolory',k,None,wyp=.022); muszla(0,.165,-.274,.10,K['szary3'])
    G=lambda o,r=.03:odsun([(.165,.30+r),(.165,.51-r),(.165-r,.51),(-.165+r,.51),(-.165,.51-r),(-.165,.30+r),(-.165+r,.30),(.165-r,.30)],o); Fz=lambda p:(p[0],p[2],-.285-p[1]); loft([(-.004,G(-.022)),(.006,G(-.02)),(.006,G(0)),(-.002,G(.006))],'metal',None,30,Fz,False,False); loft([(.006,G(.0)),(.0085,G(.05,))],'szklo',None,60,Fz,False)
    for s in (-1,1): klocek(s*.185-.012,s*.185+.012,.585,.615,-.325,-.284,'metal')
    rurka([(-.215,.60,-.325),(.215,.60,-.325)],.014,n=6)
    # pulpit z pokrętłami pochylony do nas
    deska([(-.262,.70),(-.300,.715),(-.300,.735),(-.272,.835),(-.20,.835),(-.20,.70)],.565,'kolory',k,.006,lambda p:(-p[2],p[1],p[0]))
    n=np.array([0,.27,-.963]); v=np.array([0,.963,.27])
    for i in range(5): c=np.array([-.21+i*.105,.782,-.2855]); T=lambda p,c=c:tuple(c+np.array([1,0,0])*p[0]+v*p[2]+n*p[1]); toczone([(.032,-.003),(.032,.004),(.026,.007),(.022,.026),(0,.028)],'kolory',K['bordo'] if i!=2 else SZ,8,mac=T,kat=35); klocek(-.004,.004,.026,.031,.0,.021,'kolory',K['krem'],T)
    blat(obrys(.302,.285,.03),.832,.868,'kolory',k,lambda p:(p[0],p[1],p[2]+.005)); deska([(-.29,.86),(.29,.86),(.29,.985),(.255,1.02),(-.255,1.02),(-.29,.985)],.035,'kolory',k,.009,lambda p:(p[0],p[1],p[2]+.265))
    for sx in (-1,1):
        for z,r in ((-.115,.092),(.115,.076)):
            toczone([(r+.016,.0),(r+.016,.005),(r+.002,.007)],'metal',None,8,sx*.145,z,.866,kat=30); toczone([(r,0),(r,.014),(r*.86,.02),(r*.42,.02),(r*.36,.014),(0,.014)],'kolory',SZ,8,sx*.145,z,.866,kat=35)
@mebel
def w_kosz():
    k=K['szalwia']; toczone([(.100,0),(.106,.014),(.104,.03),(.128,.33),(.150,.345),(.152,.368),(.142,.376),(.128,.362),(.104,.06),(0,.055)],'kolory',k,8,kat=38); toczone([(.1215,.235),(.127,.240),(.1285,.262),(.1235,.267)],'kolory',K['krem'],8,kat=38)
    klocek(-.045,.045,.02,.026,-.135,-.09,'metal'); toczone([(.07,.05),(.088,.12),(.06,.19),(0,.20)],'kolory',K['papier'],6,.015,.01,.10,kat=30)
@mebel
def w_roslina():
    toczone([(.140,.007),(.148,.018),(.168,.20),(.192,.31),(.214,.32),(.220,.395),(.206,.405),(.190,.395),(.186,.355),(0,.372)],'kolory',K['cegla2'],8,kat=38); toczone([(.1775,.235),(.186,.241),(.1905,.272),(.187,.279)],'kolory',K['krem'],8,kat=38); toczone([(.188,.350),(.12,.372),(0,.378)],'kolory',8,8,kat=60)
    toczone([(.19,-.0),(.205,.014),(.198,.022)],'kolory',K['cegla'],8,kat=38)
    rn=np.random.default_rng(3)
    for i in range(12): a=i*2.4+rn.uniform(-.2,.2); t=i/11; h=.12+.46*t; r0=.045; r1=.17-.08*t; P=[(cos(a)*r0*(1-t*.5),.36,sin(a)*r0*(1-t*.5)),(cos(a)*r1*.35,.36+h*.6,sin(a)*r1*.35),(cos(a)*r1,.36+h,sin(a)*r1)]; rurka(P,[.013,.011,.008],'kolory',18,5); lisc_duzy(P[2],a,.18+.75*t+rn.uniform(-.08,.08),rn.uniform(.36,.45)-.08*t,.145,16)
if __name__=='__main__': arkusz('W')
