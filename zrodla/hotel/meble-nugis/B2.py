# część B, drugi przebieg: pokoje gości, łazienki, apartamenty VIP, dyżurka piętra, zaplecze pięter, masaże, sauna. W komentarzu przy rzeczy: jej cecha charakterystyczna
from stolarka import *
import W
Q=K; KL='kolory'; DR='drewno'
# ---------- narzędzia ----------
def ccw(P): a=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); return list(P) if a>0 else list(P)[::-1]
def bokd(obr,x,g,mat=DR,kolor=None,f=.010,kat=38): deska(obr,g,mat,kolor,f,lambda p:(x-p[2],p[1],p[0]),kat)   # deska o profilu bocznym [(z,y)]
def przod(obr,z,g,mat=DR,kolor=None,f=.008,kat=38): deska(obr,g,mat,kolor,f,lambda p:(p[0],p[1],p[2]+z),kat)   # deska o obrysie [(x,y)] w z
def plan(obr,y,g,mat=DR,kolor=None,f=.008,kat=38): deska(obr,g,mat,kolor,f,lambda p:(p[0],y+p[2],p[1]),kat)   # deska leżąca o obrysie [(x,z)]
def mocuj(f,M): n=len(CZ); f(); CZ[n:]=[(np.array([M(v) for v in c[0]]),*c[1:]) for c in CZ[n:]]   # to samo w innym miejscu (obrót albo przesunięcie)
def przes(dx=0,dy=0,dz=0,s=1): return lambda p:(p[0]*s+dx,p[1]*s+dy,p[2]*s+dz)
def okr(x,y,z): return lambda p:(x+p[0],y+p[2],z-p[1])   # toczone na licu z (oś w −z)
def okrx(x,y,z,s=1): return lambda p:(x+s*p[1],y+p[0],z-s*p[2])   # toczone wokół osi x
def ramka(O,sz,z0,g,mat=DR,kolor=None,szk=None,mz=None):   # rama w jednym kawałku: wypukłe lico zawija się do wnęki; w głębi szkło
    F=lambda p:(p[0],p[2],z0-p[1]); loft([(0,odsun(O,.004)),(g*.55,O),(g,odsun(O,min(.012,sz*.3))),(g,odsun(O,sz*.72)),(g*.42,odsun(O,sz))],mat,kolor,30,F,True,False)
    I=odsun(O,sz-.004); loft([(g*.38,I),(g*.44,I)],szk or KL,mz if szk is None else None,30,F,False)
def odblask(x,y,z,w,h):   # dwa skośne paski światła na lustrze
    for a,b in ((0,w),(w*1.5,w*.4)): klocek(x+a,x+a+b,y,y+h,z-.004,z,KL,Q['biel'],lambda p:(p[0]+(p[1]-y)*.45,p[1],p[2]))
def zawias(x,y,z,h=.05): walec((x,y-h/2,z),(x,y+h/2,z),.011,'metal',None,6)
def walec(p,q,r,mat=KL,kolor=None,n=8,kat=45): rurka([p,q],r,mat,kolor,n,True,kat)
def kolo(x,z,r=.055,y=None,g=.034,kolor=None):   # kółko w widełkach: piasta, dwie blaszki, trzpień; y: wysokość trzpienia
    y=y or r*2+.03; toczone([(r*.5,-g*.5),(r,-g*.36),(r,g*.36),(r*.5,g*.5)],KL,Q['czern'] if kolor is None else kolor,8,mac=okrx(x,r,z),kat=40)
    bokd([(z-.016,r*.8),(z+.016,r*.8),(z+.024,r*1.7),(z+.022,y),(z-.022,y),(z-.024,r*1.7)],x,g+.018,'metal',None,.004)
def tkanina(P,Y,n,am,gr=.018,mat=KL,kolor=None,kot=.5,kat=50):   # prawdziwy, pofałdowany kawałek tkaniny wzdłuż łamanej P [(x,z)]; Y: [(y, ściągnięcie wzdłuż, siła fałd, przesunięcie)]
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; T=L[-1]
    def pt(s):
        s=min(max(s,0),T); i=min(int(np.searchsorted(L,s,'right'))-1,len(P)-2); d=(P[i+1]-P[i])/(L[i+1]-L[i]); return P[i]+d*(s-L[i]),np.array([d[1],-d[0]])
    U=[((i+f)/n,w) for i in range(n) for f,w in ((.04,-1),(.40,-1),(.54,1),(.90,1))]; R=[]
    for y,sk,a,dx in Y:
        A=[];B=[]
        for k,(u,w) in enumerate(U): p,m=pt((kot+(u-kot)*sk)*T); w=w*am*a*(1+.25*sin(k*1.7)); p=p+[dx,0]; yy=y+(.006*sin(k*2.3) if (y,sk,a,dx)==Y[0] else 0); A.append((*(p+m*(w+gr/2)),yy)); B.append((*(p+m*(w-gr/2)),yy))
        R.append([(x,yy,z) for x,z,yy in A+B[::-1]])
    loft3(R,mat,kolor,kat)
def zegar(x,y,z,r=.09,kat=40,M=None):   # wskaźnik: kołnierz, obudowa, wklęsła tarcza, wskazówka na trzpieniu
    M=M or nic; F=lambda p:M(okr(x,y,z)(p)); toczone([(r*1.14,-.004),(r*1.14,.008),(r*1.0,.012),(r*.97,.034),(r*.84,.040),(r*.80,.022),(0,.022)],KL,Q['czern'],8,mac=F,kat=35); toczone([(r*.79,.020),(r*.78,.0245),(0,.0245)],KL,Q['porcelana'],8,mac=F)
    c,s=cos(math.radians(kat)),sin(math.radians(kat)); klocek(-r*.055,r*.055,-r*.18,r*.62,.027,.032,KL,Q['bordo2'],lambda p:M((x+p[0]*c+p[1]*s,y+p[1]*c-p[0]*s,z-p[2]))); toczone([(r*.13,.024),(r*.10,.038),(0,.039)],KL,Q['czern'],6,mac=F)
def kolnierz(x,z,y,r,h=.05,kolor=None,sr=True):   # kołnierz z dwóch talerzy skręconych śrubami
    k=Q['szary2'] if kolor is None else kolor; toczone([(r*.80,y-.008),(r-.012,y),(r,y+.012),(r,y+h-.012),(r-.012,y+h),(r*.80,y+h+.008)],KL,k,8,x,z,kat=35)
def kurek(x,y,z,k,M=nic,s=1):   # kurek: rozeta, trzpień, krzyżak, barwny czop
    F=lambda p:M((x+p[0]*s,y+p[1]*s,z+p[2]*s)); toczone([(.026,-.004),(.026,.007),(.012,.012),(.012,.030)],'metal',None,8,mac=F)
    for q in (.4,.4+pi/2): deska([(-.036,-.010),(.036,-.010),(.036,.010),(-.036,.010)],.017,'metal',None,.004,lambda p,q=q:F((p[0]*cos(q)-p[1]*sin(q),.037+p[2],p[0]*sin(q)+p[1]*cos(q))))
    toczone([(.014,.044),(.013,.053),(0,.056)],KL,Q[k],8,mac=F)
def bateria(M,s=1):   # dwa kurki na wspólnym korpusie i kanciasta wylewka w −z
    f=lambda p:M((p[0]*s,p[1]*s,p[2]*s))
    for u,c in ((-.10,'bordo2'),(.10,'niebieski')): toczone([(.030,-.008),(.030,.004),(.018,.010),(.018,.052)],'metal',None,8,mac=lambda p,u=u:f((u+p[0],p[1],p[2]))); kurek(u,.050,0,c,f)
    rurka([f(p) for p in ((-.10,.032,0),(-.03,.038,0),(.03,.038,0),(.10,.032,0))],[.014*s,.021*s,.021*s,.014*s],n=6); rurka([f(p) for p in ((0,.03,0),(0,.085,-.010),(0,.105,-.045),(0,.095,-.115),(0,.068,-.128))],[.019*s,.017*s,.016*s,.015*s,.018*s],n=6)
def skala(id,wz,sx=1,sy_=1,sz=1,**z): return jak(id,wz,sk=(sx,sy_,sz),**z)
def reczniki(x0,x1,y,z0,z1,n,kolory,h=.075):   # złożone na pół: z przodu okrągły grzbiet zagięcia, z tyłu dwa brzegi ze szczeliną
    for i in range(n):
        d=.007*((i*7)%3-1); a=y+i*h; P=[(z0+.012+d,a+.004),(z0+d,a+h*.30),(z0+d,a+h*.70),(z0+.012+d,a+h-.002),(z1-.006+d,a+h-.004),(z1+d,a+h*.72),(z1-.004+d,a+h*.56),(z1-.03+d,a+h*.50),(z1-.004+d,a+h*.44),(z1+d,a+h*.24),(z1-.006+d,a+.002)]
        c=(x0+x1)/2+d; w=(x1-x0)/2; loft3([[(c+q,a+h/2+(yy-a-h/2)*k,zz) for zz,yy in P] for q,k in ((-w,.80),(-w+.018,1),(w-.018,1),(w,.80))],KL,kolory[i%len(kolory)],40)
def paczka(x,y,z,w,h,d,k,et=True):   # karton z pokrywą i etykietą, jak w w_regal
    warstwy([(a+x,b+z) for a,b in obrys(w,d,.015)],[(y,.006),(y+.008,0),(y+h*.84,0)],KL,k); warstwy([(a+x,b+z) for a,b in obrys(w+.008,d+.008,.018)],[(y+h*.80,0),(y+h-.006,0),(y+h,.010)],KL,k)
    if et: klocek(x-.04,x+.04,y+h*.30,y+h*.52,z-d-.004,z-d+.002,KL,Q['papier'])
def ksiazka(x,y,w,h,g,c,st=0,z=0):
    M=lambda p:(x+p[0]*cos(st)+p[1]*sin(st),y+p[1]*cos(st),z+p[2]); deska([(0,0),(w,0),(w,h),(0,h)],g,KL,Q[c],.008,lambda p:M((p[0],p[1],p[2]-.02))); klocek(.007,w-.007,h-.004,h+.001,-g/2-.008,g/2-.03,KL,Q['papier'],M)
def butelka(x,y,z,h,k,r=.045,typ=0):   # trzy sylwetki: ramiączka, stożek, brzuszek; szyjka z pierścieniem i korek
    P=[[(r*.86,0),(r,h*.04),(r,h*.52),(r*.80,h*.62),(r*.36,h*.70),(r*.34,h*.90)],[(r*1.05,0),(r*1.1,h*.05),(r*.95,h*.35),(r*.42,h*.68),(r*.36,h*.90)],[(r*.6,0),(r*1.05,h*.12),(r*1.15,h*.30),(r*.95,h*.46),(r*.38,h*.58),(r*.36,h*.90)]][typ]; toczone(P,KL,Q[k],8,x,z,y,kat=40)
    toczone([(r*.34,h*.84),(r*.48,h*.86),(r*.48,h*.91),(r*.34,h*.92),(r*.30,h),(0,h)],KL,Q['piasek'],8,x,z,y,kat=35)
def garnek(x,z,y,r,h,k=None):   # garnek z rantem, uszami i pokrywką siedzącą w rancie
    m=(KL,Q[k]) if k else ('metal',None); toczone([(r*.90,0),(r*.98,.014),(r,h*.9),(r*1.06,h*.94),(r*1.06,h),(r*.99,h)],*m,8,x,z,y,kat=38); toczone([(r*1.0,h-.004),(r*.98,h+.012),(r*.55,h+.036),(r*.16,h+.044)],*m,8,x,z,y,kat=35); toczone([(.012,h+.04),(.012,h+.055),(.028,h+.062),(.024,h+.080),(0,h+.082)],KL,Q['czern'],8,x,z,y,kat=40)
    for s in (-1,1): pasek([(x+s*r*.96,y+h*.66,z-.055),(x+s*(r+.035),y+h*.70,z-.035),(x+s*(r+.035),y+h*.70,z+.035),(x+s*r*.96,y+h*.66,z+.055)],.022,.016,KL,Q['czern'],.004)
def sy(k):   # dekorator: cała rzecz niższa/wyższa o k
    def d(f):
        def g(): n=len(CZ); f(); CZ[n:]=[(np.array(c[0],float)*[1,k,1],*c[1:]) for c in CZ[n:]]
        g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
    return d
# ---------- sypialnia ----------
@mebel
def b_lozko1(): W.lozko(.47,1,glow=1.0)
@mebel
def b_lozko2(): W.lozko(.85,2,glow=1.03)
@mebel
def b_lozkoV():   # cecha: tapicerowany zagłówek w trzech polach, środkowe wyższe, z bocznymi skrzydłami
    hw=.95; W.lozko(hw,2,Q['granat'],glow=1.08); w=.272
    for i in (-1,0,1):
        t=.62 if i==0 else .57; siedzisko([(-w,.0),(w,.0),(w,t-(.05 if i>0 else .0)-(.0)),(w-(.10 if i>0 else .05),t),(-w+(.10 if i<0 else .05),t),(-w,t-(.05 if i<0 else 0))],0,.062,'obicie-g',None,lambda p,i=i:(i*.552+p[0],.52+p[1]*0+p[2],.972-p[1]),.024)
    for s in (-1,1): bokd([(.945,.40),(.945,1.06),(.89,1.03),(.80,.86),(.79,.56),(.83,.40)],s*.905,.06,'obicie-g',None,.02,60)
    X=hw+.018; loft3([[(x,y+.004*sin(3*z*9+x*5),z) for x,y in ((-X-.012,.22),(-X-.008,.50),(-X+.045,.580),(-X*.4,.604),(X*.4,.604),(X-.045,.580),(X+.008,.50),(X+.012,.22),(X-.012,.22),(X-.04,.49),(-X+.04,.49),(-X+.012,.22))][::-1] for z in (-.86,-.845,-.555,-.54)],KL,Q['piasek2'],50)   # narzuta przewieszona w nogach
@mebel
def b_nocny(): W.komoda(.185,.165,.53,2,1)
skala('b_lampka','w_lampka'); skala('b_telefon','w_telefon',.86,.92,.88); jak('b_szafa','w_szafa'); jak('b_krzeslo','w_krzeslo')
@mebel
def b_biurko():   # cecha: podwieszona skrzynka szuflad i podniesiona z tyłu listwa z półeczką na listy
    rama(.515,.215,.60,.685,a=.062,luk=.022,kop=.05,boki='tlr'); D=[(-.42,-.05,.455,.55),(-.42,-.05,.57,.665)]
    skrzynia(-.448,-.022,.43,.682,-.225,.20,D,r=.02); [szuflada(*d,-.225) for d in D]; deska([(-.03,.685),(-.03,.605),(.10,.63),(.36,.63),(.46,.605),(.46,.685)],.026,DR,None,.006,lambda p:(p[0],p[1],p[2]-.198))
    pasek([(-.49,.20,.21),(0,.20,.21),(.49,.20,.21)],.05,.026); blat(obrys(.55,.255,.05,luk=(.018,0,0)),.675,.745)
    przod([(-.52,.735),(.52,.735),(.52,.775),(.44,.835),(-.05,.835),(-.13,.80),(-.44,.80),(-.52,.775)],.232,.028); blat([(x+.20,z+.165) for x,z in obrys(.24,.075,.02)],.795,.818); klocek(-.032,-.012,.74,.80,.10,.225,DR); klocek(.412,.432,.74,.80,.10,.225,DR)
@mebel
def b_stolik_m():   # cecha: trójkątny blat z zaokrągleniami ściętymi i trzy nogi (PRL „patyczak”)
    T=[(cos(a+b)*r,-sin(a+b)*r) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3) for b,r in ((-.62,.205),(-.24,.262),(.24,.262),(.62,.205))]; T=[(x,z+.025) for x,z in T][::-1]
    blat(T,.435,.50); plan([(x*.62,(z-.025)*.62+.025) for x,z in T],.415,.045,DR,None,.008); plan([(x*.60,(z-.025)*.60+.025) for x,z in T],.165,.022,DR,None,.005)
    for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3):
        c,s=cos(a),-sin(a); q=lambda r,y,w,h:[(c*(r+u*h)-s*v*w,y,s*(r+u*h)+c*v*w+.025) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([q(.225,.0,.015,.015),q(.215,.045,.017,.017)],'listwa',None,30); loft3([q(.215,.045,.016,.016),q(.165,.20,.021,.022),q(.125,.435,.026,.030)],DR,None,30)
@mebel
def b_szafka_tv():   # cecha: otwarta, skośnie ścięta wnęka na gazety nad szufladą
    rama(.215,.19,.135,.18,a=.055,luk=.012,kop=.045,cof=.004)
    for s in (-1,1): bokd([(-.205,.18),(-.205,.42),(-.15,.52),(-.165,.665),(.20,.665),(.20,.18)],s*.222,.03,DR,None,.006)
    klocek(-.21,.21,.18,.665,.175,.195,DR); D=[(-.187,.187,.205,.395)]; skrzynia(-.208,.208,.182,.42,-.195,.17,D,r=.006); szuflada(*D[0],-.195)
    blat(obrys(.265,.225,.045,luk=(.014,0,0)),.655,.72)
    for i,(k,st) in enumerate((('niebieski',.10),('piasek',-.06),('cegla2',.03))): deska([(-.13,-.10),(.13,-.10),(.13,.10),(-.13,.10)],.030,KL,Q[k],.004,lambda p,i=i,st=st:(-.02+p[0]*cos(st)-p[1]*sin(st),.437+i*.030+p[2],-.01+p[0]*sin(st)+p[1]*cos(st))); klocek(-.115,.125,.424+i*.030,.448+i*.030,-.112,-.107,KL,Q['papier'])
@mebel
def b_tv():   # w_telewizor w mniejszej, stołowej wersji: na dwóch płozach, z rozłożoną niską anteną
    n=len(CZ); MEBLE['w_telewizor'](); C=CZ[n+12:]; del CZ[n:]; k=.80
    for c in C:
        P=np.array(c[0],float); y=(P[:,1]-.235)*k+.040; g=(.70-.235)*k+.040; P=np.stack([P[:,0]*k*np.where(y>g+.02,1.05,1),np.where(y>g,g+(y-g)*.44,y),P[:,2]*k],1); CZ.append((P,*c[1:]))
    for s in (-1,1): bokd([(-.115,0),(.115,0),(.10,.030),(.075,.050),(-.075,.050),(-.10,.030)],s*.17,.035,'listwa',None,.006)
@mebel
def b_komoda(): W.komoda(.56,.175,.72,2,2)
@mebel
def b_wieszak():   # cecha: dwa wygięte wsporniki obejmujące półkę na kapelusze z trzech prętów
    przod([(-.33,.05),(-.20,.0),(-.07,.035),(.07,.035),(.20,.0),(.33,.05),(.345,.17),(.30,.215),(-.30,.215),(-.345,.17)],.082,.030,DR,None,.009)
    for s in (-1,1): bokd([(.075,.09),(.075,.31),(-.085,.31),(-.105,.33),(-.105,.285),(-.08,.265),(.0,.235),(.035,.17),(.045,.09)],s*.245,.034,DR,None,.007)
    for z in (-.075,-.01,.055): walec((-.335,.318,z),(.335,.318,z),.017,DR,None,6)
    for i,x in enumerate((-.265,-.10,.10,.265)):
        y=.115+(.0 if abs(x)>.2 else .015); T=lambda p,x=x,y=y:(x+p[0],y+p[2]+.25*p[1],.070-p[1]); toczone([(.027,-.004),(.027,.006),(.013,.012),(.012,.075),(.024,.092),(.027,.108),(.018,.120),(0,.122)],'listwa',None,8,mac=T,kat=40)
# ---------- łazienka ----------
@mebel
def b_wanna():   # popisowa; cecha: żeliwna wanna z jednym końcem podniesionym i odchylonym jak oparcie, na czterech łapach
    O=obrys(.765,.325,.19,luk=(.025,.025,.040)); u=lambda x:min(max((-x-.12)/.62,0),1)**1.4; R=[]
    for y,o,w in ((.115,.170,0),(.135,.135,0),(.20,.095,.05),(.36,.050,.45),(.475,.034,.85),(.485,.010,.95),(.500,.0,1),(.525,.0,1),(.540,.012,1),(.540,.034,1),(.522,.050,1),(.37,.075,.45),(.22,.130,.05),(.185,.20,0)): R.append([(x-.035*w*u(x),y+.125*w*u(x),z) for x,z in odsun(O,o)])
    loft3(R,KL,Q['porcelana'],55)
    for sx in (-1,1):
        for sz in (-1,1): loft3([[(sx*(.47+a*p+o*.6),y,sz*(.165+a*q+o)) for p,q in ((1,1),(-1,1),(-1,-1),(1,-1))] for y,a,o in ((0,.050,.075),(.025,.052,.072),(.05,.030,.050),(.11,.036,.020),(.21,.060,.0))],KL,Q['szary2'],30)
    bateria(lambda p:(.752+p[2],.542+p[1],-p[0]),.86); toczone([(.036,.186),(.036,.192),(.020,.194),(0,.190)],'metal',None,8,.40,0); toczone([(.034,-.004),(.034,.006),(0,.010)],'metal',None,8,mac=lambda p:(.700-p[1],.44+p[0],p[2]))
@mebel
def b_wannaV():   # cecha: wybrzuszony front z lastryka z dopasowanym stopniem; obła wanna z poduszką pod głowę
    c=lambda O,dz:[(x,z+dz) for x,z in O]; B=obrys(.915,.41,.15,luk=(.10,0,.012)); warstwy(c(odsun(B,.05),.115),[(0,0),(.07,0)],KL,SZ); warstwy(c(B,.115),[(.055,.02),(.075,0),(.42,0),(.44,.02)],'lastryko',None,35)
    T=obrys(.665,.262,.165,luk=(.02,.02,.025)); rr=lambda O,I,t:[(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t) for a,b in zip(O,I)]
    G=odsun(B,-.028); loft([(.425,c(odsun(G,.024),.115)),(.445,c(G,.115)),(.485,c(G,.115)),(.505,c(odsun(G,.014),.115)),(.505,c(odsun(T,-.030),.115)),(.40,c(odsun(T,-.030),.115))],'lastryko',None,30)
    loft([(.28,c(odsun(T,-.022),.115)),(.505,c(odsun(T,-.022),.115)),(.525,c(odsun(T,-.030),.115)),(.545,c(odsun(T,-.022),.115)),(.550,c(odsun(T,.004),.115)),(.535,c(odsun(T,.020),.115)),(.36,c(odsun(T,.045),.115)),(.31,c(odsun(T,.09),.115))],KL,Q['porcelana'],50)
    warstwy(c(odsun(T,.022),.115),[(.40,0),(.480,0)],KL,Q['blekit'],30)
    for x,z,r in ((-.02,.20,.10),(-.16,.05,.14),(.02,-.01,.08),(-.30,.20,.12)): toczone([(r,0),(r*.95,r*.35),(r*.55,r*.70),(0,r*.78)],KL,Q['biel'],8,x,z+.05,.470,kat=70)
    S=obrys(.50,.12,.055,.54,(.03,0,0)); warstwy(c(odsun(S,.03),-.435),[(0,0),(.05,0)],KL,SZ); warstwy(c(S,-.435),[(.04,.012),(.055,0),(.185,0),(.205,.016)],'lastryko',None,30)
    siedzisko(obrys(.075,.15,.03,luk=(0,0,.01)),0,.055,KL,Q['niebieski'],lambda p:(-.560+p[0]*.85-p[1]*.0,.548+p[1]-p[0]*.42,.115+p[2]),.022,ks=Q['biel'])
    bateria(lambda p:(.790+p[2],.503+p[1],.115-p[0]),1.0)
jak('b_wc','w_wc'); skala('b_umywalka','w_umywalka',1,.915,1)
@mebel
def b_lustro():   # cecha: rama węższa u dołu, z uszami, które trzymają szklaną półkę; mleczna lampa w oprawkach
    O=[(.185,.105),(.232,.150),(.262,.52),(.235,.655),(.150,.705),(-.150,.705),(-.235,.655),(-.262,.52),(-.232,.150),(-.185,.105)]; ramka(O,.042,.062,.052,DR,None,None,Q['szklo']); odblask(-.13,.32,.0385,.055,.27)
    for s in (-1,1): bokd([(.06,.0),(.06,.13),(.03,.125),(.018,.06),(-.045,.045),(-.052,.012),(-.01,.0)],s*.185,.026,DR,None,.006)
    plan(obrys(.255,.052,.025,luk=(.014,0,0)),.048,.022,KL,Q['porcelana'],.005); toczone([(.028,0),(.036,.012),(.040,.085),(.034,.088),(.026,.02),(0,.02)],KL,Q['blekit'],8,.10,-.008,.058,kat=38)
    bokd([(.062,.66),(.062,.82),(.02,.82),(.005,.785),(.02,.74),(.035,.66)],0,.07,'metal',None,.005); walec((-.165,.775,-.012),(.165,.775,-.012),.036,'swiatlo',None,8,70); [toczone([(.030,-.012),(.041,-.008),(.041,.012),(.030,.030),(0,.032)],'metal',None,8,mac=okrx(s*.160,.775,-.012,s),kat=40) for s in (-1,1)]
@mebel
def b_recznik():   # cecha: jedna gięta rurka (spinacz) wchodząca w cztery rozety; ręcznik z krótszym tyłem
    for s in (-1,1):
        for y in (.034,.52): toczone([(.034,-.010),(.034,.004),(.020,.012)],'metal',None,8,mac=okr(s*.275,y,.052))
    rurka([(-.275,.034,.052),(-.275,.034,.010),(-.26,.041,-.012),(.26,.041,-.012),(.275,.034,.010),(.275,.034,.052)],.015,n=6); rurka([(-.275,.52,.052),(-.28,.535,.010),(-.25,.575,-.018),(.25,.575,-.018),(.28,.535,.010),(.275,.52,.052)],.017,n=6)
    P=[(-.040,.0),(-.046,.20),(-.043,.555),(-.030,.592),(-.006,.592),(.008,.555),(.010,.26),(-.004,.26),(-.007,.545),(-.018,.556),(-.029,.545),(-.030,.0)]; R=[]
    for i,(x,w,b) in enumerate(((-.205,.0,.135),(-.195,.004,.13),(-.10,-.006,.145),(.02,.005,.128),(.13,-.004,.142),(.158,.002,.135),(.166,0,.138))): R.append([(x,y if y>.01 else b,z+w*(y<.3)) for z,y in P])
    loft3(R,KL,Q['biel'],60); deska([(-.206,.20),(.167,.20),(.167,.245),(-.206,.245)],.016,KL,Q['niebieski'],.003,lambda p:(p[0],p[1],p[2]-.047))
@mebel
def b_prysznic():   # cecha: brodzik ze ściętymi narożami i szyna biegnąca jego obrysem, na niej prawdziwa zasłona
    P=[(.45,.45),(-.45,.45),(-.45,-.17),(-.18,-.45),(.18,-.45),(.45,-.17)]; loft([(0,odsun(P,.035)),(.05,odsun(P,.035)),(.055,odsun(P,.008)),(.075,P),(.135,P),(.150,odsun(P,.012)),(.150,odsun(P,.050)),(.135,odsun(P,.062)),(.085,odsun(P,.085))],KL,Q['porcelana'],38)
    toczone([(.045,.083),(.045,.090),(.025,.091),(0,.088)],'metal',None,8,0,-.05)
    przod([(-.435,.13),(.435,.13),(.435,1.95),(.36,2.07),(-.36,2.07),(-.435,1.95)],.425,.045,KL,Q['biel'],.010)
    for y in (.52,.90,1.28,1.66): klocek(-.428,.428,y,y+.014,.3985,.404,KL,Q['blekit'])
    for x in (-.145,.145): klocek(x-.007,x+.007,.16,2.05,.3990,.404,KL,Q['blekit'])
    S=[(-.415,.405),(-.415,-.155),(-.165,-.415),(.165,-.415),(.415,-.155),(.415,.405)]; rurka([(x,2.0,z) for x,z in S],.017,n=6); [toczone([(.040,-.004),(.040,.008),(.022,.018)],'metal',None,8,mac=okr(s*.415,2.0,.404)) for s in (-1,1)]
    tkanina([(-.415,.36),(-.415,-.155),(-.165,-.415),(.03,-.415)],[(.175,1.0,1.15,0),(.9,1,1,0),(1.75,1,.85,0),(2.015,1,.55,0),(2.035,1,.45,0)],6,.026,.016,KL,Q['niebieski'],0)
    rurka([(0,1.02,.352),(0,1.86,.352),(0,1.95,.31),(0,1.955,.13),(0,1.92,.07)],[.017,.017,.017,.017,.020],n=6); [bokd([(.405,y-.022),(.405,y+.022),(.36,y+.028),(.332,y+.014),(.332,y-.014),(.36,y-.028)],0,.034,'metal',None,.005) for y in (1.40,1.78)]
    M=lambda p:(p[0],1.90+p[1]*.94+p[2]*.34,.065+p[2]*.94-p[1]*.34); toczone([(.022,.03),(.045,.012),(.125,-.012),(.132,-.022),(.132,-.032),(.120,-.036),(0,-.034)],'metal',None,8,mac=M,kat=38)
    pasek([(-.13,1.02,.355),(-.04,1.02,.345),(.04,1.02,.345),(.13,1.02,.355)],.052,.05,'metal',None,.012,H=[.04,.06,.06,.04]); [klocek(s*.10-.014,s*.10+.014,1.008,1.032,.35,.41,'metal') for s in (-1,1)]
    for s,k in ((-1,'bordo2'),(1,'niebieski')): kurek(0,0,0,k,lambda p,s=s:(s*.135+s*p[1],1.02-s*p[0],.355+p[2]))
    plan(obrys(.085,.045,.02),1.22,.018,KL,Q['porcelana'],.004); warstwy([(x*.6-.0,z*.55) for x,z in obrys(.085,.045,.02)],[(1.228,.004),(1.235,0),(1.252,.006)],KL,Q['musztarda']); CZ[-2:]=[(np.array(c[0])+[.22,0,.36],*c[1:]) for c in CZ[-2:]]
# ---------- tkaniny ----------
def dywan(O,pasy,h=.026):   # O: obrys; pasy: [(wcięcie, kolor)] na jednej powierzchni, brzeg obszyty wałeczkiem
    loft([(0,odsun(O,.008)),(h*.5,O),(h*.92,odsun(O,.004)),(h,odsun(O,.014))],KL,pasy[0][1],60,None,True,False)
    for (i,k),q in zip(pasy,pasy[1:]+[None]):
        A=odsun(O,max(i,.014)); loft([(h-.0004,A),(h,A)],KL,k,20,None,False,True) if q is None else loft([(h,A),(h,odsun(O,q[0]))],KL,k,20,None,False,False)
@mebel
def b_dywan():   # cecha: grube frędzle na krótszych bokach
    dywan(obrys(.84,.44,.07,luk=(.010,.010,.0)),[(0,Q['granat']),(.06,Q['piasek']),(.13,Q['niebieski']),(.25,Q['piasek'])])
    for s in (-1,1):
        for i in range(6): z=-.33+i*.132; d=.010*sin(i*2.3); plan([(s*.825,z-.040),(s*.825,z+.040),(s*.875,z+.046+d),(s*(.905+d*.6),z+d),(s*.875,z-.046+d)],.009,.016,KL,Q['piasek'],.003)
@mebel
def b_dywanD():   # cecha: wielki ośmiokąt z „tunelem” z lat 70., którego środek ucieka w jeden róg
    O=obrys(1.57,1.16,.52,1.57,(.04,.04,.03)); h=.028; loft([(0,odsun(O,.01)),(h*.5,O),(h*.92,odsun(O,.004)),(h,odsun(O,.016))],KL,Q['granat'],60,None,True,False)
    F=lambda i:[(x+.62*max(0,i-.09)*.5,z+.40*max(0,i-.09)*.5) for x,z in odsun(O,max(i,.016))]; P=[(0,'granat'),(.09,'piasek'),(.24,'cegla2'),(.44,'piasek'),(.58,'musztarda'),(.78,'piasek')]
    for (i,k),q in zip(P,P[1:]+[None]): loft([(h-.0004,F(i)),(h,F(i))],KL,Q[k],20,None,False,True) if q is None else loft([(h,F(i)),(h,F(q[0]))],KL,Q[k],20,None,False,False)
@mebel
def b_dywanik():   # cecha: puchaty, pikowany w poprzek w pięć wałków
    Z=[]; n=5
    for i in range(n): a=-.215+i*.086; Z+=[(a+.003,.014),(a+.018,.038),(a+.043,.046),(a+.068,.038),(a+.083,.014)]
    R=[[(x,max(.0,y*k),z*q) for z,y in Z]+[(x,.001,.222*q),(x,0,.10),(x,0,-.10),(x,.001,-.222*q)] for x,k,q in ((-.345,.30,.93),(-.325,.85,.985),(-.12,1,1.01),(.12,1,1.0),(.325,.85,.985),(.345,.30,.93))]; loft3(R,KL,Q['blekit'],50)
@mebel
def b_chodnik():   # cecha: gładki pas z jedną jasną linią, na końcach dociśnięty metalową listwą
    dywan(obrys(.545,1.985,.02),[(0,Q['bordo']),(.075,Q['piasek2']),(.115,Q['bordo'])],.022)
    for s in (-1,1): deska([(-.553,-.022),(.553,-.022),(.553,.022),(-.553,.022)],.014,'metal',None,.005,lambda p,s=s:(p[0],.021+p[2],s*1.965+p[1]))
@mebel
def b_zaslona():   # cecha: prawdziwe fałdy ściągnięte szarfą ku ścianie, luźny brzuch materiału nad nią
    tkanina([(-.168,0),(.168,0)],[(.012,1.0,1.15,0),(.50,.88,1.1,-.018),(.98,.52,.9,-.055),(1.10,.44,.8,-.065),(1.20,.52,.95,-.055),(1.42,.98,1.25,0),(1.9,1,1.1,0),(3.0,1,.9,0),(3.115,1,.60,0)],5,.034,.02,KL,Q['cegla2'])
    loft3([[(-.065+x*k,y,z*k) for x,z in obrys(.098,.052,.03)] for y,k in ((1.055,.96),(1.065,1.04),(1.135,1.04),(1.145,.96))],KL,Q['piasek'],35)
    walec((-.175,3.09,0),(.175,3.09,0),.019,DR,None,8); [toczone([(.026,-.008),(.031,0),(.026,.022),(0,.028)],'listwa',None,8,mac=okrx(s*.170,3.09,0,s),kat=40) for s in (-1,1)]; bokd([(.08,3.04),(.08,3.19),(.05,3.19),(-.03,3.145),(-.03,3.11),(.03,3.10)],.0,.03,DR,None,.006)
# ---------- światła ----------
@wisi
@mebel
def b_plafon():   # cecha: gruby klosz z trzech stopni trzymany trzema blaszanymi łapkami
    toczone([(0,.0),(.055,.004),(.115,.022),(.120,.034),(.172,.048),(.178,.062),(.208,.080),(.208,.118)],'swiatlo',None,8,kat=35); toczone([(.150,.112),(.222,.112),(.232,.120),(.232,.138),(.215,.150),(.17,.160)],DR,None,8,kat=32)
    for i in range(3): a=2*pi*i/3+pi/8*3; c,s=cos(a),sin(a); deska([(.196,.066),(.214,.066),(.232,.085),(.240,.146),(.226,.146),(.216,.092),(.196,.078)],.042,'metal',None,.003,lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]))
@wisi
@mebel
def b_zyrandol():   # cecha: „pająk” z pięciu wygiętych ramion ze sklejki wsuniętych w toczony trzon
    toczone([(0,.045),(.022,.050),(.040,.085),(.034,.115),(.052,.135),(.052,.215),(.034,.232),(.020,.30),(.014,.32)],DR,None,8,kat=35); toczone([(.012,.30),(.012,.735)],'metal',None,6); toczone([(.016,.70),(.060,.735),(.078,.775),(.078,.80),(0,.80)],DR,None,8,kat=35)
    for i in range(5):
        a=i*2*pi/5+pi/2; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); deska([(.040,.140),(.13,.082),(.225,.072),(.320,.110),(.348,.180),(.312,.185),(.290,.148),(.215,.122),(.14,.134),(.040,.205)],.030,DR,None,.006,M)
        x,z=c*.330,s*.330; toczone([(.020,.170),(.050,.182),(.058,.200),(.052,.214),(.040,.216)],'listwa',None,8,x,z,kat=35); toczone([(.042,.210),(.085,.245),(.106,.305),(.092,.365),(.052,.400),(.046,.412),(.036,.412),(.032,.395)],'swiatlo',None,8,x,z,kat=60)
@wisi
@mebel
def b_kinkiet():   # cecha: wygięta deseczka jak kabłąk, klosz-tulipan w metalowej miseczce
    przod([(-.030,.0),(.030,.0),(.050,.045),(.042,.20),(.026,.235),(-.026,.235),(-.042,.20),(-.050,.045)],.068,.022,DR,None,.006); bokd([(.062,.075),(.062,.030),(.0,.018),(-.055,.050),(-.058,.090),(-.030,.092),(-.022,.066),(.005,.055)],0,.028,DR,None,.005)
    toczone([(.018,.082),(.036,.090),(.044,.110),(.038,.122)],'metal',None,8,0,-.044,kat=35); toczone([(.036,.112),(.052,.150),(.058,.200),(.092,.290),(.098,.302),(.088,.302),(.050,.205),(.036,.155),(0,.150)],'swiatlo',None,8,0,-.044,kat=50)
# ---------- sofy ----------
@sy(.965)
@mebel
def b_sofa2(): W.tapicerowane(.81,2)
@sy(.965)
@mebel
def b_sofa3(): W.tapicerowane(1.10,3,'obicie-g')
@mebel
def b_sofaL():   # cecha: jedno nieprzerwane oparcie biegnące łukiem, najwyższe pośrodku i opadające ku końcom, z głębokimi szwami
    mt='obicie-g'; rm=1.40; z0=-1.20; T=math.radians(50); G=lambda p:(sin(p[0])*(rm+p[2]),p[1],cos(p[0])*(rm+p[2])+z0)
    def luk(prof,A,mat,kat=60,h=lambda a:1,ins=lambda a:0): loft3([[G((a,(y if y<.30 else .30+(y-.30)*h(a)-ins(a)*(y>.5)),r+ins(a)*(1 if r<.20 else -1))) for r,y in prof] for a in A],mat,None,kat)
    hh=lambda a:1-.30*max(0,(abs(a)/T-.40)/.60)**1.3; J=[-T,-T*.5,0,T*.5,T]; A=[]
    for a,b in zip(J,J[1:]): A+=[a+.004,a+.035,(a+b)/2,b-.035,b-.004]
    ins=lambda a:.020 if min(abs(a-j) for j in J)<.01 else 0
    luk([(.10,.22),(.075,.46),(.13,.70),(.18,.83),(.24,.862),(.32,.835),(.345,.75),(.30,.40),(.285,.22)],A,mt,62,hh,ins)
    B=np.linspace(-T*.985,T*.985,9); luk([(-.37,.225),(-.385,.255),(-.385,.31),(.15,.31),(.15,.225)],B,mt,50); luk([(-.345,.165),(-.345,.238),(.255,.238),(.255,.165)],np.linspace(-T*.965,T*.965,9),DR,30)
    for a,b in zip(J,J[1:]):
        e=.075/rm; a2=a+(e if a==-T else .009); b2=b-(e if b==T else .009); m=(a2+b2)/2; w=(b2-a2)/2; siedzisko([(-w*rm,-.41),(0,-.425),(w*rm,-.41),(w*rm,.10),(0,.115),(-w*rm,.10)],.305,.445,mt,None,lambda p,m=m:G((m+p[0]/rm,p[1],p[2])),.038)
    for s in (-1,1): deska([(-.395,.225),(-.43,.30),(-.435,.50),(-.39,.570),(-.27,.575),(.0,.550),(.12,.60),(.20,.66),(.31,.63),(.32,.40),(.29,.225)],.13,mt,None,.032,lambda p,s=s:G((s*(T-.040)+p[2]/rm,p[1],p[0])),60)
    for a in (-T*.86,0,T*.86):
        for r0,r1 in ((-.29,-.345),(.20,.255)): q=lambda r,y,w:[G((a+u*w/rm,y,r+v*w)) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([q(r1,0,.017),q(r1*.98,.045,.020)],'listwa',None,30); loft3([q(r1*.98,.044,.019),q(r0*1.04,.12,.028),q(r0,.20,.034)],DR,None,30)
@mebel
def b_fotel_ob():   # popisowy; cecha: jajo z „uszami”: wysoki tył, obniżone boki, zawinięta warga, kielich zamiast nóg
    A=[pi/2+2*pi*i/12 for i in range(12)]; YR=[.985,.955,.80,.615,.545,.470,.440,.470,.545,.615,.80,.955]; RR=[.30,.335,.385,.400,.395,.385,.385,.385,.395,.400,.385,.335]; ZT=[.075,.07,.045,.02,0,-.01,-.02,-.01,0,.02,.045,.07]
    def ring(t,k): return [(cos(A[i])*RR[i]*k,.215+(YR[i]-.215)*t,sin(A[i])*RR[i]*k+ZT[i]*t) for i in range(12)]
    loft3([ring(0,.34),ring(.06,.62),ring(.24,.93),ring(.55,1.045),ring(.85,1.02),ring(.965,.985),ring(1,.955),ring(.985,.905)],KL,Q['porcelana'],55,None,True,False)
    loft3([ring(.985,.908),ring(.93,.900),ring(.80,.930),ring(.52,.935),ring(.36,.86),ring(.30,.60)],'obicie',None,62,None,False,True); lamowka(ring(.985,.912),.013,'obicie')
    siedzisko([(x,z-.055) for x,z in obrys(.255,.245,.12,.225,(.03,.01,.03))],.375,.475,'obicie',None,None,.035)
    M=lambda p:(p[0],.715+p[2]*.96,.350-p[1]+p[2]*.10); siedzisko(obrys(.155,.095,.04,.135,(0,.02,.01)),0,.065,'obicie',None,M,.028)
    toczone([(.285,0),(.290,.012),(.270,.024),(.10,.050),(.055,.080),(.042,.12),(.042,.165),(.060,.185),(.125,.212),(.150,.235)],'metal',None,8,kat=35)
@mebel
def b_szezlong():   # cecha: dwie gięte płozy z jednego pasa drewna, które unoszą się w podporę pleców; materac przeszyty w wałki
    for s in (-1,1): pasek([(s*.275,.012,-.60),(s*.285,.10,-.655),(s*.285,.215,-.62),(s*.285,.275,-.42),(s*.285,.270,-.05),(s*.285,.315,.22),(s*.285,.50,.48),(s*.285,.695,.715),(s*.285,.72,.775)],.055,.046,DR,None,.010,H=[.045,.055,.062,.062,.062,.062,.06,.052,.045]); pasek([(s*.275,.022,.62),(s*.285,.14,.545),(s*.285,.285,.36),(s*.285,.40,.335)],.055,.046,DR,None,.010,H=[.045,.056,.062,.05])
    for z,y in ((-.655,.10),(.548,.135),(.60,.60)): walec((-.29,y,z),(.29,y,z),.019,DR,None,6)
    C=[(-.80,.375),(-.60,.395),(-.40,.392),(-.20,.375),(0,.372),(.18,.405),(.34,.505),(.49,.635),(.64,.755),(.775,.815)]; g=.060; U=[];D=[]
    for i,(z,y) in enumerate(C):
        a=np.array(C[min(i+1,9)])-np.array(C[max(i-1,0)]); a=a/np.linalg.norm(a); nn=np.array([-a[1],a[0]]); q=np.array((z,y)); U.append(q+nn*(g*.62)); D.append(q-nn*g)
        if i<9: m=(q+np.array(C[i+1]))/2; U.append(m+nn*(g*1.08))
    P=[tuple(q) for q in U]+[(.825,.80)]+[tuple(q) for q in D[::-1]]+[(-.835,.36)]; loft3([[(x,c[1]+(y-c[1])*k,c[0]+(z-c[0])*k) for z,y in P for c in [min(C,key=lambda c:(c[0]-z)**2+(c[1]-y)**2)]] for x,k in ((-.345,.72),(-.318,1),(0,1.03),(.318,1),(.345,.72))],'obicie',None,50)
    toczone([(0,-.285),(.045,-.285),(.066,-.262),(.070,-.12),(.066,0),(.070,.12),(.066,.262),(.045,.285),(0,.285)],KL,Q['piasek'],8,mac=okrx(0,.862,.60),kat=45)
# ---------- salon VIP ----------
@mebel
def b_luneta():   # popisowa; cecha: tubus grubiejący ku osłonie obiektywu, na kabłąku; trójnóg z rozpórką-talerzykiem
    for i in range(3):
        a=-pi/2+i*2*pi/3; c,s=cos(a),sin(a); q=lambda r,y,w,h,c=c,s=s:[(c*(r+u*h)-s*v*w,y,s*(r+u*h)+c*v*w) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([q(.385,0,.020,.018),q(.372,.05,.022,.020)],'listwa',None,30); loft3([q(.372,.049,.021,.019),q(.235,.50,.034,.026),q(.075,1.0,.026,.026)],DR,None,30)
    toczone([(.0,.445),(.205,.445),(.222,.456),(.205,.470),(0,.470)],DR,None,6)
    toczone([(.060,.955),(.118,.965),(.126,.985),(.118,1.03),(.060,1.05),(.046,1.075),(.046,1.115)],KL,Q['granat'],8,kat=35)
    for s in (-1,1): bokd([(-.030,1.105),(.030,1.105),(.044,1.22),(.030,1.295),(-.030,1.295),(-.044,1.22)],s*.118,.024,KL,Q['granat'],.005); toczone([(.030,-.004),(.036,.004),(.036,.022),(.022,.030),(0,.030)],'metal',None,8,mac=okrx(s*.130,1.25,0,s),kat=35)
    klocek(-.128,.128,1.095,1.125,-.034,.034,KL,Q['granat']); an=.30; c,s=cos(an),sin(an); F=lambda p:(p[0],1.25+p[1]*s+p[2]*c*0+(-p[2])*(-c)*1.0,-p[1]*c+p[2]*s)
    T=lambda P,m,k=None,kt=35,**z: toczone(P,m,k,8,mac=F,kat=kt,**z)
    T([(.055,-.30),(.070,-.285),(.078,.0),(.094,.34)],KL,Q['porcelana']); T([(.090,.30),(.112,.315),(.124,.47),(.130,.545),(.122,.560),(.104,.560),(.098,.50)],KL,Q['granat']); T([(.104,.505),(.0,.505)],'szklo')
    T([(.080,-.055),(.098,-.045),(.098,.045),(.080,.055)],KL,Q['granat']); T([(.074,-.31),(.074,-.275),(.040,-.262)][::1],KL,Q['granat']); T([(0,-.455),(.040,-.455),(.062,-.440),(.050,-.395),(.034,-.380),(.034,-.30)],KL,Q['czern'])
@mebel
def b_kwiat():   # cecha: ścięta donica z lastryka na trzech krótkich nogach i wachlarz wielkich liści
    for i in range(3): a=pi/2+i*2*pi/3; walec((cos(a)*.17,.0,sin(a)*.17),(cos(a)*.13,.10,sin(a)*.13),.028,DR,None,6)
    toczone([(0,.075),(.165,.075),(.190,.095),(.262,.36),(.286,.375),(.288,.435),(.272,.450),(.240,.450),(.232,.395)],'lastryko',None,8,kat=35); toczone([(.236,.400),(.15,.415),(0,.425)],KL,8,8)
    for i in range(11):
        a=i*2.4+.5; t=i/10; h=.52+.50*t; r=.10-.07*t; q=(cos(a)*r,h,sin(a)*r); rurka([(cos(a)*.04,.40,sin(a)*.04),(cos(a)*r*.7,h*.75+.1,sin(a)*r*.7),q],[.020,.016,.012],KL,18,5); lisc_duzy(q,a,.55+.75*t,.27+.07*t,.115,16)
@mebel
def b_fortepian():   # popisowy; cecha: skrzydło z głębokim wcięciem w prawym boku, uniesiona klapa o tym samym obrysie, rzeźbione policzki klawiatury
    cz=Q['czern']; P=[(-.74,-.50),(.74,-.50),(.74,-.14),(.715,.06),(.60,.24),(.44,.37),(.31,.52),(.235,.70),(.10,.83),(-.14,.89),(-.42,.87),(-.64,.78),(-.74,.60)]; P=ccw(P)
    loft([(.485,odsun(P,.05)),(.50,odsun(P,.012)),(.525,P),(.77,P),(.785,odsun(P,.012)),(.785,odsun(P,.045)),(.70,odsun(P,.05))],KL,cz,40); loft([(.68,odsun(P,.046)),(.70,odsun(P,.046))],DR,None,30)
    for i in range(5): x=-.52+i*.19; klocek(x-.009,x+.009,.695,.709,-.22,.64-.10*i,KL,Q['krem'])
    plan([(-.69,-.16),(.68,-.16),(.68,-.10),(-.69,-.10)],.715,.03,KL,Q['cegla2'])
    warstwy([(x,z-.675) for x,z in obrys(.73,.215,.03,luk=(.012,0,0))],[(.50,.03),(.52,.004),(.55,0),(.635,0),(.645,.006)],KL,cz,35)
    for s in (-1,1): bokd([(-.885,.55),(-.905,.62),(-.88,.70),(-.80,.725),(-.74,.80),(-.65,.835),(-.46,.835),(-.46,.55)],s*.70,.085,KL,cz,.014,30)
    klocek(-.655,.655,.64,.688,-.865,-.60,KL,Q['porcelana']); [klocek(-.655+i*.131-.004,-.655+i*.131+.004,.684,.6905,-.868,-.60,KL,Q['szary2']) for i in range(1,10)]
    for i in range(9):
        if i%7 not in(2,6): x=-.655+.131*(i+1); deska([(-.775,.685),(-.765,.722),(-.61,.726),(-.61,.685)],.062,KL,cz,.006,lambda p,x=x:(x-p[2],p[1],p[0]))
    bokd([(-.625,.64),(-.60,.79),(-.57,.835),(-.46,.835),(-.46,.64)],0,1.36,KL,cz,.012,30)
    M=lambda p:(p[0],.80+p[1],-.40+p[2]+.38*p[1]); deska([(-.40,-.02),(.40,-.02),(.43,.10),(.34,.165),(0,.185),(-.34,.165),(-.43,.10)],.026,KL,cz,.006,M); klocek(-.42,.42,.0,.022,-.055,.0,KL,cz,M); [klocek(s*.125-.11,s*.125+.11,.022,.165,-.030,-.018,KL,Q['biel'],M) for s in (-1,1)]
    L=[(x,z) for x,z in P if z>-.3]; L=ccw([(-.752,-.36),(.752,-.36)]+[(x*1.016,z*1.010) for x,z in L]); an=math.radians(9.0); R=lambda p:(-.752+(p[0]+.752)*cos(an)-p[1]*sin(an),.800+(p[0]+.752)*sin(an)+p[1]*cos(an),p[2]); loft([(0,odsun(L,.012)),(.012,L),(.026,L),(.038,odsun(L,.014))],KL,cz,30,R)
    rurka([(.66,.74,.02),(.565,1.012,.02)],[.020,.015],DR,n=4)
    for x,z in ((-.58,-.42),(.58,-.42),(-.26,.60)): loft3([[(x+a*r,y,z+b*r) for a,b in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,r in ((.075,.030),(.12,.036),(.36,.056),(.41,.072),(.44,.058),(.50,.075))],KL,cz,30); toczone([(.012,-.024),(.045,-.018),(.045,.018),(.012,.024)],'metal',None,8,mac=okrx(x,.045,z),kat=40)
    for s in (-1,1): pasek([(s*.075,.52,-.33),(s*.052,.28,-.37),(s*.095,.085,-.41)],.035,.03,KL,cz,.006)
    klocek(-.135,.135,.045,.125,-.47,-.36,KL,cz); [plan([(x-.022,-.45),(x+.022,-.45),(x+.028,-.58),(x-.028,-.58)],.075,.016,'metal',None,.004) for x in (-.075,.075)]
@mebel
def b_taboret_f():   # cecha: niskie, toczone jak przy fortepianie nogi i pikowana ławeczka z przegięciem w talii
    rama(.255,.135,.345,.405,a=.052,luk=.016,kop=.02,mat=KL,kolor=Q['czern'],stopka='metal'); siedzisko([(-.29,-.165),(0,-.150),(.29,-.165),(.30,-.13),(.30,.13),(.29,.165),(0,.150),(-.29,.165),(-.30,.13),(-.30,-.13)],.395,.46,'obicie',puch=.024)
@mebel
def b_stol6():   # cecha: blat-łódka i dwie pary nóg w kształcie odwróconego V spięte belką
    O=obrys(.93,.47,.12,.80,(.045,.045,.02)); blat(O,.68,.745); warstwy(odsun(O,.09),[(.615,.02),(.63,0),(.685,0)],DR)
    for s in (-1,1): 
        for z in (-1,1): loft3([[(x+a*u,y,zz+b*v) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,zz,a,b in ((0,s*.70,z*.365,.022,.026),(.055,s*.69,z*.35,.024,.029))],'listwa',None,30); loft3([[(x+a*u,y,zz+b*v) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,zz,a,b in ((.054,s*.69,z*.35,.023,.028),(.33,s*.64,z*.25,.028,.040),(.625,s*.58,z*.14,.034,.060))],DR,None,30)
        bokd([(-.27,.30),(.27,.30),(.245,.375),(.08,.355),(-.08,.355),(-.245,.375)],s*.642,.034,DR,None,.007)
    przod([(-.65,.30),(.65,.30),(.65,.355),(.40,.338),(-.40,.338),(-.65,.355)],0,.05,DR,None,.008)
@mebel
def b_stol_ok():   # cecha: jedna noga, która rozchodzi się u dołu w cztery płaskie łapy
    A=[pi/12*(2*i) for i in range(12)]; O=[(.555*cos(a),.555*sin(a)) for a in A]; blat(O,.685,.75); toczone([(.30,.635),(.36,.65),(.36,.69)],DR,None,8,kat=30)
    toczone([(.075,.20),(.088,.24),(.066,.33),(.052,.45),(.066,.56),(.15,.625),(.22,.640)],DR,None,8,kat=35)
    for i in range(4): a=pi/4+i*pi/2; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); deska([(.03,.17),(.18,.135),(.32,.030),(.44,.030),(.44,.055),(.36,.115),(.22,.225),(.10,.315),(.03,.33)],.062,DR,None,.010,M); deska([(.335,.0),(.435,.0),(.452,.022),(.442,.060),(.335,.040)],.068,'listwa',None,.006,M)
@mebel
def b_stol4(): rama(.352,.352,.585,.69,a=.075,luk=.03,kop=.045); blat(obrys(.42,.42,.10,luk=(.02,.02,.02)),.68,.75)   # rodzina stołów
@mebel
def b_barek():   # cecha: wybrzuszony, żłobkowany front i nadstawka z łukiem, za którą stoją butelki
    X=[-.55+i*.1 for i in range(12)]; R=lambda x:-.150-.050*(1-(x/.55)**2); F=[]
    for a,b in zip(X,X[1:]): F+=[(a+.012,R(a)),(a+.024,R(a)-.018),(b-.024,R(b)-.018),(b-.012,R(b))]
    O=ccw([(-.55,-.13)]+F+[(.55,-.13),(.55,.175),(-.55,.175)]); warstwy(odsun(obrys(.55,.165,.03,luk=(.03,0,0)),.02),[(0,0),(.075,0)],'listwa'); loft([(.07,O),(.86,O)],DR,None,30)
    blat([(x,z-.0) for x,z in obrys(.595,.19,.05,luk=(.045,0,0))],.85,.915,KL,Q['bordo'])
    for s in (-1,1): bokd([(-.03,.91),(-.06,1.0),(-.02,1.12),(.16,1.12),(.17,.91)],s*.545,.036,DR,None,.007)
    przod([(-.53,.91),(.53,.91),(.53,1.10),(.30,1.135),(-.30,1.135),(-.53,1.10)],.158,.026); plan([(-.53,-.035),(.53,-.035),(.53,.15),(-.53,.15)],1.0,.024)
    for x,h,k,r,t in ((-.40,.27,'granat',.042,0),(-.27,.22,'cegla2',.05,2),(.30,.29,'bordo',.038,1),(.42,.23,'krem',.046,0)): butelka(x,.06,1.012,h*.72,k,r,t)
    for x in (-.05,.08): toczone([(.028,.0),(.036,.008),(.042,.085),(.034,.085),(.028,.02),(0,.02)],KL,Q['blekit'],8,x,-.06,.914,kat=35)
@mebel
def b_biurkoD():   # cecha: masywne biurko dyrektora: dwie szafki cofnięte pod wygięty blat, wklęsła płyta frontu
    for s in (-1,1):
        x0,x1=(s*.80,s*.42) if s<0 else (.42,.80); D=[(x0+.03,x1-.03,a,b) for a,b in ((.50,.655),(.31,.48),(.12,.29))]; warstwy([(x+(x0+x1)/2,z) for x,z in obrys(.165,.34,.02)],[(0,.01),(.09,0)],'listwa'); skrzynia(x0,x1,.085,.685,-.375,.375,D,r=.03); [szuflada(*d,-.375) for d in D]
    D=(-.385,.385,.585,.665); skrzynia(-.43,.43,.565,.685,-.345,.20,[D],r=.004); szuflada(*D,-.345); przod([(-.43,.20),(.43,.20),(.43,.68),(-.43,.68)],.24,.03); blat(obrys(.85,.42,.09,luk=(.03,.02,0)),.675,.755); warstwy([(x,z-.10) for x,z in obrys(.32,.20,.03)],[(.75,0),(.757,0),(.761,.004)],KL,Q['bordo'],30)
@mebel
def b_fotel_biur():   # cecha: skórzana łupina z uszami na jednej nodze, gwiazda z pięciu łap
    for i in range(5):
        a=pi/2+i*2*pi/5; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); deska([(.02,.085),(.16,.080),(.275,.058),(.285,.085),(.17,.120),(.02,.145)],.045,DR,None,.007,M); toczone([(.012,-.018),(.031,-.013),(.031,.013),(.012,.018)],KL,Q['czern'],8,mac=lambda p,c=c,s=s:(c*.262-s*p[1]+c*p[0],.031-p[2],s*.262+c*p[1]+s*p[0]),kat=40)
    toczone([(.055,.08),(.060,.15),(.036,.165),(.036,.29),(.052,.30),(.052,.345),(.15,.375),(.17,.39)],'metal',None,8,kat=35)
    warstwy([(x,z) for x,z in obrys(.245,.235,.07,.225,(.02,.01,0))],[(.375,.03),(.39,0),(.425,0)],DR); siedzisko(obrys(.25,.245,.07,.225,(.025,.01,0)),.42,.505,'obicie',puch=.03)
    M=lambda p:(p[0],.535+p[1],.215+.20*p[1]+p[2]+ .9*p[0]*p[0]*-1.0); siedzisko([(-.20,.0),(.20,.0),(.255,.16),(.245,.36),(.19,.445),(-.19,.445),(-.245,.36),(-.255,.16)][::1],0,.075,'obicie',None,lambda p:M((p[0],p[2],.075-p[1])),.022); pasek([(0,.385,.18),(0,.40,.275),(0,.56,.325),(0,.72,.352)],.07,.026,'metal',None,.006)
    for s in (-1,1): pasek([(s*.235,.405,.05),(s*.292,.46,.05),(s*.300,.645,.03)],.05,.024,DR,None,.006); bokd([(-.17,.635),(-.185,.665),(-.12,.690),(.10,.690),(.16,.660),(.13,.640)],s*.288,.056,DR,None,.010)
@mebel
def b_regal():   # cecha: jak regał z holu, ale z dolną szafką na dwie pary drzwiczek i pochyloną półką na gazety
    for s in (-1,1): bokd([(-.165,0),(-.165,.62),(-.135,.68),(-.135,1.93),(-.09,2.03),(.165,2.03),(.165,0),(.10,0),(.06,.04),(-.06,.04),(-.10,0)],s*.465,.045,DR,None,.007)
    klocek(-.445,.445,.08,2.02,.14,.16,DR); przod([(-.445,.10),(-.445,.02),(-.36,.02),(-.30,.05),(.30,.05),(.36,.02),(.445,.02),(.445,.10)],-.135,.022,'listwa',None,.005); blat([(x,z+.018) for x,z in obrys(.50,.152,.03,luk=(.012,0,0))],2.02,2.08)
    D=[(-.42,-.012,.125,.59),(.012,.42,.125,.59)]; skrzynia(-.443,.443,.09,.625,-.150,.14,D,r=.004); szuflada(*D[0],-.150,uch='pion'); szuflada(*D[1],-.150,uch='pionl')
    PO=(.625,1.07,1.52)
    for y in PO: klocek(-.445,.445,y,y+.03,-.118,.142,DR); przod([(-.445,y-.006),(.445,y-.006),(.445,y+.036),(-.445,y+.036)],-.124,.016,DR,None,.005)
    KS=((-.40,.24,'bordo'),(-.325,.29,'krem'),(-.245,.26,'niebieski'),(-.165,.30,'cegla')),((.10,.27,'granat'),(.18,.24,'piasek'),(.255,.29,'szalwia'),(.335,.26,'bordo'),(.405,.28,'krem')),((-.40,.30,'cegla'),(-.32,.26,'granat'),(-.24,.28,'piasek'))
    for y,L in zip(PO,KS): [ksiazka(x-.036,y+.03,.072,h,.19,c,0,.03) for x,h,c in L]
    ksiazka(-.120,.657,.065,.26,.19,'granat',.24,.03); paczka(.20,.655,.02,.17,.17,.10,Q['piasek2'],0); toczone([(.046,0),(.052,.012),(.080,.06),(.082,.10),(.05,.155),(.032,.175),(.046,.20),(.038,.20),(.026,.178)],KL,Q['blekit'],8,-.22,.02,1.10,kat=50); paczka(.18,1.55,.02,.20,.16,.10,Q['blekit'],0)
@mebel
def b_lustro_d():   # cecha: wysoka rama rozszerzająca się ku górze, ze ściętą „koroną” i szeroką stopą
    O=[(-.23,.04),(.23,.04),(.285,.10),(.325,1.30),(.29,1.52),(.15,1.655),(-.15,1.655),(-.29,1.52),(-.325,1.30),(-.285,.10)]; ramka(O,.050,.030,.050,DR,None,None,Q['szklo']); odblask(-.16,.80,.0095,.09,.52)
    przod([(-.335,.0),(.335,.0),(.30,.07),(.20,.092),(-.20,.092),(-.30,.07)],-.003,.074,DR,None,.012)
@mebel
def b_puf():   # cecha: szeroki, ośmiokątny puf „kapsel” z zapadniętym guzikiem i falbaną z drewna
    O=obrys(.44,.215,.14,luk=(.02,.02,.012)); rama(.335,.125,.085,.13,a=.055,luk=.0,kop=.03); warstwy(odsun(O,.045),[(.10,.01),(.115,0),(.165,0)],DR)
    loft([(.155,odsun(O,.03)),(.18,odsun(O,.006)),(.28,O),(.35,odsun(O,.004)),(.395,odsun(O,.045)),(.41,odsun(O,.10)),(.392,odsun(O,.175))],'obicie-g',None,60); lamowka([(x,.345,z) for x,z in odsun(O,-.002)],.012,'obicie-g')
@mebel
def b_konsola():   # cecha: dwie przednie, wygięte w S nogi i blat z falującym brzegiem
    O=[(-.50,.165),(-.50,-.06),(-.42,-.125),(-.22,-.135),(0,-.168),(.22,-.135),(.42,-.125),(.50,-.06),(.50,.165)]; blat(ccw(O),.715,.775)
    for s in (-1,1):
        loft3([[(s*x+a*u,y,z+a*v) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z,a in ((0,.435,-.085,.017),(.05,.420,-.075,.017))],'listwa',None,30); loft3([[(s*x+a*u,y,z+a*v) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z,a in ((.049,.420,-.075,.016),(.24,.375,-.045,.022),(.46,.400,-.070,.030),(.60,.420,-.085,.036),(.72,.420,-.085,.036))],DR,None,30); noga2(s*.45,.145,.72,.055,.02)
    D=(-.20,.20,.605,.695); skrzynia(-.40,.40,.585,.722,-.098,.135,[D],r=.004); szuflada(*D,-.098); pasek([(-.40,.20,.115),(0,.20,.115),(.40,.20,.115)],.045,.024)
@mebel
def b_popiel():   # mały kosz na korytarz; cecha: ścięty wrzut w pochylonym daszku
    warstwy(obrys(.105,.105,.03),[(0,.0),(.055,.0)],'listwa'); warstwy(obrys(.14,.14,.045),[(.045,.014),(.062,.004),(.40,0),(.415,.006)],DR)
    O=obrys(.146,.146,.047); loft([(.405,O),(.425,odsun(O,-.004)),(.445,O)],'metal',None,30); bokd([(-.142,.44),(-.128,.52),(-.02,.605),(.10,.605),(.142,.56),(.142,.44)],0,.284,KL,Q['bordo'],.02,30); klocek(-.085,.085,-.034,.034,-.004,.006,KL,SZ,lambda p:(p[0],.560+p[1]*.62+p[2]*.62*-1,-.0745+p[1]*.79+p[2]*.62)); 
if __name__=='__main__': braki('B'); arkusz('B2',sam=5)
