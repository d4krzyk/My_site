# część B: pokoje gości, łazienki, apartamenty VIP, dyżurka piętra, zaplecze pięter, masaże, sauna
from baza2 import *
import W
Q=K; KL='kolory'
# ---------- narzędzia ----------
def ccw(P): a=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); return list(P) if a>0 else list(P)[::-1]
def odsun(P,o):   # obrys zwężony o o wzdłuż dwusiecznych; działa też dla wklęsłych
    n=len(P); P=np.array(P,float); R=[]
    for i in range(n):
        a=P[i]-P[i-1]; b=P[(i+1)%n]-P[i]; a/=np.linalg.norm(a); b/=np.linalg.norm(b); m=np.array([-a[1],a[0]])+np.array([-b[1],b[0]]); m/=np.linalg.norm(m); c=max(.55,np.dot(m,[-a[1],a[0]])); R.append(tuple(P[i]+m*o/c))
    return R
def wyciag(P,y0,y1,mat,kolor=None,f=.02,kat=45,mac=None,dol=True):   # bryła o dowolnym obrysie [(x,z)] od y0 do y1
    P=ccw(P); loft([(y0,odsun(P,f)),(y0+f,P),(y1-f,P),(y1,odsun(P,f))],mat,kolor,kat,mac,dol)
def wprzod(P,z0,z1,mat,kolor=None,f=.02,kat=45,mac=None): wyciag(P,-z1,-z0,mat,kolor,f,kat,lambda p:(lambda q:mac(q) if mac else q)((p[0],p[2],-p[1])))   # obrys [(x,y)], grubość w z
def wbok(P,x0,x1,mat,kolor=None,f=.02,kat=45,mac=None): wyciag(P,x0,x1,mat,kolor,f,kat,lambda p:(lambda q:mac(q) if mac else q)((p[1],p[2],p[0])))   # profil [(z,y)], grubość w x
def misa(R,mat,kolor=None,n=3,cx=0,cz=0,kat=80): loft([(y,pierscien(a,b,c,n,cx,cz)) for y,a,b,c in R],mat,kolor,kat)   # [(y,pół szer.,pół głęb.,promień)] na zewnątrz w górę, potem do środka w dół
def tafla(x0,x1,y0,y1,z,g,mat,kolor=None,r=.04,n=2,f=.01,dol=False,kat=40):   # zaokrąglona płytka na licu z, wystaje w −z
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; loft([(-.006,pierscien(w,h,r,n,cx,cy)),(g-f,pierscien(w,h,r,n,cx,cy)),(g,pierscien(w-f,h-f,max(.003,r-f*.4),n,cx,cy))],mat,kolor,kat,lambda p:(p[0],p[2],z-p[1]),dol)
def lustro(x0,x1,y0,y1,z,r=.05):
    tafla(x0,x1,y0,y1,z,.008,KL,Q['szklo'],r,2,.003); w,h=x1-x0,y1-y0
    for a,b in ((.16,.13),(.36,.05)): klocek(x0+w*a,x0+w*(a+b),y0+h*.42,y0+h*.84,z-.013,z-.007,KL,Q['biel'],mac=lambda p:(p[0]+(p[1]-y0-h*.42)*.45,p[1],p[2]))
def walec(p,q,r,mat=KL,kolor=None,n=10,kat=50): rurka([p,q],r,mat,kolor,n,True,kat)
def kolko(x,y,z,r=.05,g=.035,kolor=None): walec((x-g/2,y,z),(x+g/2,y,z),r,KL,Q['czern'] if kolor is None else kolor,10)
def tarcza(x,y,z,prof,mat,kolor=None,n=12,kat=40): toczone(prof,mat,kolor,n,mac=lambda p:(x+p[0],y+p[2],z-p[1]),kat=kat)   # krążek na licu z: [(promień, wysunięcie w −z)]
def zegar(x,y,z,r=.09,kat=40):   # duży, okrągły wskaźnik z jedną grubą wskazówką
    tarcza(x,y,z,[(r,-.006),(r,.03),(r*.86,.036),(r*.80,.024),(0,.024)],KL,Q['czern']); tarcza(x,y,z,[(r*.80,.02),(r*.78,.0265),(0,.0265)],KL,Q['porcelana'])
    c,s=cos(math.radians(kat)),sin(math.radians(kat)); klocek(-r*.09,r*.09,-r*.15,r*.68,z-.034,z-.024,KL,Q['bordo2'],lambda p:(x+p[0]*c+p[1]*s,y+p[1]*c-p[0]*s,p[2]))
def kolnierz(x,z,y,r,h=.05,mat=KL,kolor=None): toczone([(r-.012,0),(r,.01),(r,h-.01),(r-.012,h)],mat,Q['szary2'] if kolor is None else kolor,10,x,z,y)
def rura_p(x,z,r,y0,y1,kolor,mat=KL): toczone([(r,y0),(r,y1)],mat,kolor,10,x,z)
def zlobki(x0,x1,z0,z1,y0,y1,mat='drewno',kolor=None,s=.13,g=.028,mac=None):   # korpus z pionowymi, zaokrąglonymi żłobkami od przodu (−z), jak na ladzie w holu
    n=max(2,round((x1-x0)/s)); w=(x1-x0)/n; P=[(x1,z1),(x0,z1)]
    for i in range(n): P+=[(x0+i*w+.002*(i==0),z0),(x0+(i+.22)*w,z0-g),(x0+(i+.78)*w,z0-g)]
    P.append((x1,z0)); loft([(y0,P),(y1,P)],mat,kolor,50,mac)
def fald(x0,x1,z,n,gr,am,S,mat=KL,kolor=None,mac=None):   # gruba zasłona w n dużych fałdach; S: [(y, skala szerokości, skala grubości)]
    R=[]; w=(x1-x0)/n; cx=(x0+x1)/2
    for y,s,t in S:
        T=[]
        for i in range(n):
            for u,d in ((0,0),(.18,.8),(.5,1),(.82,.8)): T.append((x0+(i+u)*w,-(gr/2+am*d)))
        T.append((x1,-gr/2)); B=[(x,gr/2+(am*.6 if j%4 in(1,2,3) else 0)) for j,(x,_) in enumerate(T)][::-1]
        R.append((y,[(cx+(x-cx)*s,z+q*t) for x,q in B+T]))
    loft(R,mat,kolor,80,mac)
def stos(x0,x1,y,z0,z1,n,kolory,h=.07):   # złożone ręczniki albo pościel: n grubych warstw
    for i in range(n): d=.006*(i%2); P=lambda o:pierscien((x1-x0)/2-d-o,(z1-z0)/2-d-o,.035,1,(x0+x1)/2,(z0+z1)/2); a,b=y+i*h-.003,y+(i+1)*h; loft([(a,P(.013)),(a+h*.5,P(0)),(b,P(.014))],KL,kolory[i%len(kolory)],50,None,i==0)
def butelka(x,y,z,h,kolor,r=.042,mat=KL): toczone([(r*.9,0),(r,h*.05),(r,h*.55),(r*.42,h*.76),(r*.42,h*.97),(0,h)],mat,kolor,8,x,z,y,kat=60)
def szklanka(x,y,z): toczone([(.03,0),(.038,.10),(.030,.10),(.024,.02),(0,.02)],'szklo',None,8,x,z,y)
def cokol(x0,x1,z0,z1,h=.09,mat=KL,kolor=None): bryla(x0,x1,0,h,z0,z1,mat,.03,.004,kolor=Q['czern'] if kolor is None and mat==KL else kolor)
def drzwiczki(x0,x1,y0,y1,z,n,mat='drewno',kolor=None,um='metal',ukol=None,l=.16,yu=None,g=.026):
    w=(x1-x0)/n
    for i in range(n): a=x0+i*w; front(a+.008,a+w-.008,y0,y1,z,mat,g,.035,kolor); uchwyt(a+w-.065 if (i%2==0) else a+.065,yu or (y0+y1)/2,z-g+.004,l,.015,um,ukol,True)
def sy(k):   # dekorator: cała rzecz niższa/wyższa o k
    def d(f):
        def g(): n=len(CZ); f(); CZ[n:]=[(np.array(c[0],float)*[1,k,1],*c[1:]) for c in CZ[n:]]
        g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
    return d
def dz(a,k=1):   # dekorator: głębokość ×k i przesunięcie w z (dopasowanie do miejsca w planie)
    def d(f):
        def g(): n=len(CZ); f(); CZ[n:]=[(np.array(c[0],float)*[1,1,k]+[0,0,a],*c[1:]) for c in CZ[n:]]
        g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
    return d
# ---------- sypialnia ----------
def lozko(a,h,kol,np_,vip=False):   # a: połowa ramy; te same proporcje co w_lozko, zaokrąglenia nierozciągnięte
    for sx in (-1,1):
        for z in (-.92,.92): noga(sx*(a-.09),z,.2,g=.05,d=.036,rozchyl=.03)
    bryla(-a,a,.16,.33,-1.03,1.0,'drewno',.09,.03)
    P=lambda a,h,y0:[(-a,y0),(a,y0),(a,h-.16),(a-.05,h-.07),(a-.22,h-.02),(0,h),(-a+.22,h-.02),(-a+.05,h-.07),(-a,h-.16)]
    plyta(P(a,h,.12),-1.06,-.95,'drewno',f=.03)
    if vip:
        for i in (-1,0,1): w=(a-.05)/3; pod_(i*2*w-w+.006,i*2*w+w-.006,-.0,.085,.46,h-(.075 if i==0 else .115),'obicie-g',.09,None,lambda p:(p[0],p[2],.97-p[1]),.02)
    bryla(-a+.03,a-.03,.29,.52,-.98,.92,KL,.10,.05,kolor=Q['biel'],kat=85)
    pod_(-a+.005,a-.005,.27,.57,-1.0,.36,KL,.12,kol,None,.02); bryla(-a-.002,a+.002,.50,.60,.28,.46,KL,.05,.04,kolor=Q['biel'],kat=85)
    w=(a-.05)/np_
    for i in range(np_):
        c=(2*i-np_+1)*w; m=min(.40,w-.02); pod_(c-m,c+m,.51,.66,.50,.88,KL,.11,Q['biel'],lambda p:(p[0],p[1]+.12*(p[2]-.5),p[2]),.05)
    if vip: pod_(-a-.012,a+.012,.30,.592,-.86,-.52,KL,.05,Q['piasek2'],None,.012)
@mebel
def b_lozko1(): lozko(.47,1.02,Q['niebieski'],1)
@mebel
def b_lozko2(): lozko(.85,1.06,Q['niebieski'],2)
@mebel
def b_lozkoV(): lozko(.95,1.20,Q['granat'],2,True)
jak('b_nocny','w_nocna',sk=(1,1,.96)); jak('b_lampka','w_lampka',sk=(.94,.98,.94)); jak('b_telefon','w_telefon',sk=(.85,.9,.9)); jak('b_szafa','w_szafa'); jak('b_krzeslo','w_krzeslo'); jak('b_komoda','w_komoda')
MEBLE['b_szafa'].wisi=0
@mebel
def b_biurko():   # młodsze rodzeństwo w_biurko: jeden słupek szuflad i dwie nogi
    bryla(-.52,-.16,.08,.68,-.22,.22,'drewno',.05,.02,0,.008); bryla(-.49,-.19,0,.09,-.18,.18,'listwa',.03,.004)
    for z in (-.17,.17): noga(.45,z,.69,g=.048,d=.034,rozchyl=.045)
    bryla(-.18,.50,.52,.68,.13,.18,'drewno',.012,.006,n=1); bryla(-.56,.56,.67,.75,-.26,.26,'drewno',.10,.026)
    for a,b in ((.46,.65),(.26,.44),(.10,.24)): front(-.49,-.19,a,b,-.228); galka(-.34,(a+b)/2,-.246,.027)
@mebel
def b_stolik_m():
    nogi(.13,.13,.43,g=.045,d=.03,rozchyl=.08); bryla(-.235,.235,.42,.50,-.235,.235,'drewno',.13,.024,n=3)
@mebel
def b_szafka_tv():   # wnęka na gazety u góry, szuflada i drzwiczki niżej
    nogi(.17,.13,.17,g=.045,d=.03,rozchyl=.04)
    bryla(-.24,.24,.14,.46,-.20,.20,'drewno',.05,.024); bryla(-.21,.21,.44,.68,.12,.19,'drewno',.02,.006,n=1)
    for s in (-1,1): bryla(s*.205-.035,s*.205+.035,.44,.68,-.20,.20,'drewno',.02,.006,n=1)
    bryla(-.27,.27,.66,.74,-.22,.22,'drewno',.08,.024); front(-.20,.20,.18,.42,-.198); uchwyt(0,.355,-.216,.16,.015)
    bryla(-.14,.12,.45,.50,-.15,.10,KL,.012,.006,kolor=Q['niebieski'],n=1); bryla(-.12,.13,.495,.54,-.14,.09,KL,.012,.006,kolor=Q['cegla2'],n=1)
@mebel
def b_tv():   # w_telewizor bez nóg, stoi na szafce
    for sx in (-1,1): bryla(sx*.16-.03,sx*.16+.03,0,.035,-.14,.04,KL,.012,.004,kolor=Q['czern'],n=1)
    bryla(-.26,.26,.025,.40,-.17,.08,'drewno',.06,.035,0,.01); bryla(-.17,.17,.08,.34,.06,.19,KL,.07,.04,.05,kolor=Q['czern'])
    fr=lambda p:(p[0],p[2],-.175-p[1]); loft([(q,pierscien(.165-o,.148-o,.055,2,-.06,.213)) for q,o in ((-.01,0),(.018,0),(.025,.01),(.01,.025))],KL,Q['krem'],40,fr,False,False)
    loft([(q,pierscien(.142-o,.125-o,.045,2,-.06,.213)) for q,o in ((0,0),(.015,.025),(.022,.075))],'szklo',None,85,fr,False)
    for y in (.30,.21): galka(.18,y,-.180,.031,KL,Q['krem'])
    for i in range(2): bryla(.145,.215,.085+i*.036,.103+i*.036,-.192,-.17,KL,.004,.003,kolor=Q['czern'],n=1)
    for s in (-1,1): rurka([(s*.015,.40,0),(s*.12,.50,.01)],[.010,.008],n=5); toczone([(0,-.016),(.016,0),(0,.016)],'metal',None,6,s*.12,.01,.503)
    bryla(-.045,.045,.39,.42,-.035,.035,KL,.025,.012,kolor=Q['czern'])
@mebel
def b_wieszak():   # deska, półka na kapelusze i cztery grube kołki
    tafla(-.35,.35,0,.27,.10,.05,'drewno',None,.07,2,.014,True); bryla(-.33,.33,.28,.34,-.07,.10,'drewno',.05,.02)
    for s in (-1,1): bryla(s*.24-.025,s*.24+.025,.22,.30,-.03,.09,'drewno',.012,.01,n=1)
    for i in range(4): x=-.24+i*.16; rurka([(x,.10,.06),(x,.115,-.06)],[.022,.018],KL,Q['bordo2'],8); toczone([(0,-.034),(.03,-.02),(.036,0),(.03,.02),(0,.034)],KL,Q['bordo2'],8,x,-.07,.118,kat=80)
# ---------- łazienka ----------
def kran(x,y,z,s=1,st=0,r=.024):   # gruba wylewka i dwa kurki (czerwony i niebieski); wylewka w −z, st obraca
    M=obrot_y(st,x,y,z); g=lambda p:M(tuple(s*q for q in p)); rurka([g(p) for p in ((0,-.01,0),(0,.11,0),(0,.15,-.045),(0,.13,-.13))],[r*1.1*s,r*s,r*.95*s,r*.95*s],n=8)
    for u,c in ((-.13,'bordo2'),(.13,'niebieski')): toczone([(.018,0),(.018,.03),(.036,.036),(.034,.062),(0,.068)],KL,Q[c],8,mac=lambda p:g((p[0]+u,p[1]-.004,p[2])))
@sy(.89)
@mebel
def b_wanna():   # pękata, stoi na wąskim cokole; gruby wywinięty brzeg
    misa([(0,.60,.22,.18),(.05,.60,.22,.18),(.08,.66,.26,.22),(.25,.74,.31,.28),(.48,.765,.325,.30),(.50,.80,.36,.33),(.535,.82,.375,.345),(.575,.81,.365,.335),(.585,.77,.325,.30),(.555,.72,.275,.255),(.30,.66,.225,.21),(.17,.55,.15,.145)],KL,Q['porcelana'])
    kran(.76,.58,0,.85,90); toczone([(.04,0),(.036,.012),(0,.012)],'metal',None,8,.42,0,.168)
@sy(.89)
@mebel
def b_wannaV():   # wanna z pianą w obudowie z lastryka, z szerokim stopniem
    bryla(-.93,.93,0,.52,-.33,.53,'lastryko',.16,.01,n=3); misa([(.50,.95,.45,.18),(.52,.97,.47,.20),(.60,.97,.47,.20),(.625,.945,.445,.18),(.625,.72,.30,.24),(.59,.70,.28,.22),(.50,.68,.26,.20)],'lastryko',None,3,0,.09,50)
    misa([(.40,.715,.295,.235),(.66,.72,.30,.24),(.675,.70,.28,.225),(.66,.67,.25,.2),(.45,.64,.22,.18)],KL,Q['porcelana'],3,0,.09)
    bryla(-.69,.69,.54,.60,-.18,.36,KL,.2,.004,kolor=Q['blekit'],n=3)
    for x,z,r in ((-.44,.06,.17),(-.26,.17,.14),(-.30,-.04,.13),(-.52,.20,.11)): toczone([(r,0),(r*.92,r*.35),(r*.5,r*.62),(0,r*.68)],KL,Q['biel'],9,x,z,.585,kat=85)
    bryla(-.55,.55,0,.20,-.57,-.30,'lastryko',.07,.02); kran(.84,.62,.09,.95,90)
jak('b_wc','w_wc'); jak('b_umywalka','w_umywalka',sk=(1,.9,1))
@mebel
def b_lustro():   # zaokrąglone lustro, półeczka, mleczna lampa nad nim
    tafla(-.26,.26,.10,.70,.06,.045,'drewno',None,.12,3,.014,True); lustro(-.215,.215,.145,.655,.012,.09)
    bryla(-.26,.26,0,.05,-.07,.06,KL,.04,.016,kolor=Q['porcelana']); bryla(-.10,.10,.02,.14,.03,.06,KL,.012,.004,kolor=Q['porcelana'],n=1); toczone([(.032,0),(.038,.10),(.030,.10),(.026,.03),(0,.03)],KL,Q['blekit'],8,.15,-.01,.045)
    bryla(-.17,.17,.74,.83,-.07,.03,'swiatlo',.04,.03,kat=80); bryla(-.07,.07,.68,.79,.02,.06,'metal',.02,.006)
@mebel
def b_recznik():   # stalowy wieszak rurkowy i duży ręcznik przewieszony przez górną rurkę
    for s in (-1,1): rurka([(s*.28,.0,.03),(s*.28,.585,.03)],.021,n=8); bryla(s*.28-.03,s*.28+.03,.50,.55,.03,.06,'metal',.01,.004,n=1)
    for y in (.06,.56): rurka([(-.285,y,.03),(.285,y,.03)],.018,n=8)
    wbok([(-.015,.16),(-.045,.16),(-.05,.56),(-.03,.60),(.03,.61),(.056,.58),(.056,.30),(.04,.30),(.034,.555),(-.01,.555)],-.21,.17,KL,Q['biel'],.008,80); bryla(-.213,.173,.22,.29,-.056,-.02,KL,.01,.006,kolor=Q['niebieski'],n=1)
@mebel
def b_prysznic():   # wysoki brodzik, ściana z płytek, gruba rura z deszczownicą, zasłona na szynie
    misa([(0,.42,.42,.08),(.02,.45,.45,.10),(.13,.45,.45,.10),(.155,.43,.43,.085),(.15,.38,.38,.07),(.09,.36,.36,.06)],KL,Q['porcelana'],2)
    bryla(-.44,.44,.13,2.06,.40,.46,KL,.03,.02,kolor=Q['biel'],n=1)
    for y in (.60,1.07,1.54): bryla(-.435,.435,y,y+.03,.392,.41,KL,.004,.003,kolor=Q['blekit'],n=1)
    rurka([(0,.98,.36),(0,1.90,.36),(0,1.99,.29),(0,2.0,.10),(0,1.95,.04)],[.024]*5,n=8); toczone([(.03,.07),(.05,.05),(.135,.025),(.135,0),(0,0)][::-1],'metal',None,12,0,.03,1.885)
    bryla(-.13,.13,.96,1.05,.31,.42,'metal',.03,.02); [galka(s*.085,1.005,.315,.035,KL,Q[c]) for s,c in ((-1,'bordo2'),(1,'niebieski'))]
    rurka([(-.42,2.05,.42),(-.42,2.05,-.33),(-.34,2.05,-.42),(.42,2.05,-.42)],.02,n=8); rurka([(.42,.14,-.42),(.42,2.07,-.42)],.026,n=8); rurka([(.42,2.05,-.42),(.42,2.05,.42)],.02,n=8)
    S=[(.19,1.04,1.1),(.5,1,1),(1.8,.96,.9),(2.04,.96,.75)]; fald(-.40,-.02,-.42,3,.03,.035,S,KL,Q['niebieski']); fald(-.36,.36,0,5,.03,.035,S,KL,Q['niebieski'],obrot_y(90,-.42,0,0))
# ---------- tkaniny ----------
def dywan(w,d,r,pasy,h=.026,n=3):   # pasy: [(wcięcie od brzegu, kolor)]; pola leżą obok siebie na jednej powierzchni
    P=lambda i:pierscien(w/2-i,d/2-i,max(.03,r-i),n); loft([(0,P(.006)),(h*.55,P(0)),(h,P(.008))],KL,pasy[0][1],70,None,True,False)
    for (i,k),q in zip(pasy,pasy[1:]+[None]):
        if q is None: loft([(h-.0005,P(max(i,.008))),(h,P(max(i,.008)))],KL,k,20,None,False,True)
        else: loft([(h,P(max(i,.008))),(h,P(q[0]))],KL,k,20,None,False,False)
@mebel
def b_dywan(): dywan(1.8,.9,.30,[(0,Q['granat']),(.06,Q['piasek']),(.15,Q['niebieski']),(.27,Q['piasek']),(.36,Q['cegla2'])])
@mebel
def b_dywanD(): dywan(3.2,2.4,.75,[(0,Q['granat']),(.10,Q['piasek']),(.28,Q['cegla2']),(.52,Q['piasek']),(.70,Q['musztarda']),(.92,Q['piasek'])],.03,4)
@mebel
def b_dywanik(): dywan(.7,.45,.12,[(0,Q['biel']),(.055,Q['blekit'])],.035)
@mebel
def b_chodnik(): dywan(1.1,4.0,.06,[(0,Q['bordo']),(.10,Q['piasek2']),(.15,Q['bordo'])],.024,2)
@mebel
def b_zaslona():   # trzy grube fałdy, przewiązana na wysokości parapetu
    fald(-.18,.18,0,3,.05,.045,[(0,1.02,1.05),(.55,.95,1),(1.02,.66,.8),(1.20,.66,.8),(1.55,.92,1),(3.10,1,.95)],KL,Q['cegla2'])
    bryla(-.135,.135,1.05,1.17,-.085,.07,KL,.05,.02,kolor=Q['piasek']); bryla(-.20,.20,3.06,3.20,-.09,.08,'drewno',.03,.02)
# ---------- światła ----------
@wisi
@mebel
def b_plafon(): toczone([(.10,0),(.19,.03),(.225,.09),(.20,.12)],'swiatlo',None,14,kat=80); toczone([(.21,.085),(.245,.095),(.245,.14),(.21,.16)],'drewno',None,14)
@wisi
@mebel
def b_zyrandol():   # pięć mlecznych kul na grubych ramionach
    toczone([(0,.05),(.05,.07),(.085,.14),(.05,.21),(.024,.24),(.024,.74)],'drewno',None,10,kat=70); toczone([(.05,.72),(.10,.75),(.11,.80)],'drewno',None,10)
    for i in range(5):
        a=i*2*pi/5+pi/2; c,s=cos(a),sin(a); rurka([(c*.05,.14,s*.05),(c*.20,.12,s*.20),(c*.325,.17,s*.325),(c*.335,.23,s*.335)],.02,'metal',n=6); toczone([(.05,.21),(.06,.25)],'metal',None,8,c*.335,s*.335)
        toczone([(.05,.24),(.105,.29),(.12,.36),(.10,.43),(.05,.47),(0,.48)],'swiatlo',None,9,c*.335,s*.335,kat=80)
@wisi
@mebel
def b_kinkiet():
    tafla(-.06,.06,.0,.20,.08,.035,'drewno',None,.045,2,.01,True); rurka([(0,.09,.05),(0,.08,-.02),(0,.12,-.035)],.02,'metal',n=6)
    toczone([(.045,.11),(.055,.14),(.105,.30),(.092,.30),(.04,.17),(0,.17)],'swiatlo',None,10,0,-.035,kat=70)
# ---------- sofy ----------
def sofa(a,n,mat,kol=None):   # jak w_kanapa; a: odległość środka boczka
    od=pochyl(.22,.36)
    for x in (-a+.10,a-.10):
        for z in (-.27,.27): noga(x,z,.22,g=.05,d=.034,rozchyl=.05)
    bryla(-a-.02,a+.02,.17,.30,-.36,.34,mat,.12,.04,kolor=kol,kat=85); w=(a-.07)/n
    for i in range(n): c=(2*i-n+1)*w; poduszka(c-w+.004,c+w-.004,.28,.47,-.41,.20,mat,.10,kol,puch=.03)
    plyta([(-a+.02,.22),(a-.02,.22),(a,.66),(a-.11,.86),(-a+.11,.86),(-a,.66)],-.36,-.13,mat,kol,f=.06,mac=od,kat=60)
    for s in (-1,1): bok(s*(a+.005),.18,[(-.42,.21),(-.44,.50),(-.38,.62),(.16,.55),(.36,.46),(.36,.21)],mat,kol,f=.045,zb=.06)
@mebel
def b_sofa2(): sofa(.72,2,'obicie')
@mebel
def b_sofa3(): sofa(1.02,3,'obicie-g')
@mebel
def b_sofaL():   # łukowa, wklęsłą stroną i siedziskiem ku −z; cztery kliny
    T=math.radians(52); rm=1.36; z0=-1.16; mt='obicie-g'
    G=lambda p:(sin(p[0]/rm)*(rm+p[2]),p[1],cos(p[0]/rm)*(rm+p[2])+z0); od=pochyl(.16,.36)
    L=T*rm; S=L-.17; w=S/2
    A=np.linspace(-T*.95,T*.95,9); wyciag([(sin(q)*(rm+.33),cos(q)*(rm+.33)+z0) for q in A]+[(sin(q)*(rm-.37),cos(q)*(rm-.37)+z0) for q in A[::-1]],.17,.31,mt,None,.03,80)
    for i in range(4):
        c=(2*i-3)*w/2; pod_(c-w/2+.004,c+w/2-.004,.28,.47,-.43,.19,mt,.09,None,G,.03); wprzod([(c-w/2,.24),(c+w/2,.24),(c+w/2+.0,.70),(c+w/2-(.10 if i==3 else .05),.85),(c-w/2+(.10 if i==0 else .05),.85),(c-w/2,.70)],.12,.34,mt,None,.05,60,lambda p:G(od(p)))
    for s in (-1,1): wbok([(-.42,.21),(-.44,.50),(-.38,.62),(.14,.55),(.32,.46),(.32,.21)],s*(L-.09)-.09,s*(L-.09)+.09,mt,None,.045,60,G)
    for x in (-L*.88,0,L*.88):
        for z in (-.27,.24): a=G((x,.2,z)); b=G((x,0,z*1.12)); rurka([a,b],[.058,.04],'drewno',n=4)
@mebel
def b_fotel_ob():   # obrotowe jajo: biała skorupa, miękkie wnętrze
    n=8; A=[2*pi*(i+.5)/n for i in range(n)]; q=lambda a:((1+sin(a))/2)**1.4
    R=lambda f:[f(a) for a in A]; o=lambda r,y,z=0:(lambda a:(cos(a)*r,y,sin(a)*r+z))
    top=lambda a:.56+.36*q(a); O=[R(o(.10,.17)),R(o(.27,.21)),R(o(.38,.36)),R(lambda a:(cos(a)*.42,(.36+top(a))*.52,sin(a)*.42)),R(lambda a:(cos(a)*.40,top(a)-.03,sin(a)*.40+.0*q(a))),R(lambda a:(cos(a)*.375,top(a),sin(a)*.375)),R(lambda a:(cos(a)*.34,top(a)-.03,sin(a)*.34)),R(lambda a:(cos(a)*.35,(.36+top(a))*.5,sin(a)*.35)),R(o(.30,.34))]
    def pow(P,mat,kol): m=n; V=[p for r in P for p in r]; dodaj(V,[[i*m+k,(i+1)*m+k,(i+1)*m+(k+1)%m,i*m+(k+1)%m] for i in range(len(P)-1) for k in range(m)]+([list(range(m))] if mat==KL else [[(len(P)-1)*m+k for k in range(m)][::-1]]),mat,None,62,kol)
    pow(O[:6],KL,Q['porcelana']); pow(O[5:],'obicie',None)
    toczone([(.27,.32),(.30,.38),(.29,.45),(.20,.49),(0,.50)],'obicie',None,12,0,-.02,kat=85); pod_(-.17,.17,-.02,.10,.50,.76,'obicie',.08,None,lambda p:(p[0],p[2],.33-p[1]+.1*(p[2]-.5)),.03)
    toczone([(.25,0),(.26,.02),(.10,.05),(.045,.08),(.045,.19)],'metal',None,12)
@mebel
def b_szezlong():   # leżanka-fala na drewnianym stelażu, wałek pod głowę przy +z
    P=[(-.80,.33),(-.76,.42),(-.45,.46),(-.05,.43),(.20,.47),(.45,.62),(.66,.79),(.76,.83),(.83,.77),(.78,.65),(.55,.44),(.25,.30),(-.1,.27),(-.70,.28)]
    wbok(P,-.36,.36,'obicie',None,.045,85); wbok([(-.66,.21),(.40,.21),(.52,.30),(.52,.40),(.25,.31),(-.1,.28),(-.66,.29)],-.26,.26,'drewno',None,.012)
    for sx in (-1,1):
        for z in (-.55,.34): noga(sx*.20,z,.24,g=.048,d=.034,rozchyl=.07)
    rurka([(-.31,.81,.60),(-.27,.81,.60),(.27,.81,.60),(.31,.81,.60)],[.045,.075,.075,.045],KL,Q['piasek'],10)
# ---------- salon, gabinet, jadalnia ----------
@mebel
def b_luneta():   # gruba luneta na drewnianym trójnogu, okular przy +z, obiektyw w górę ku −z
    for i in range(3): a=-pi/2+i*2*pi/3; rurka([(cos(a)*.05,1.06,sin(a)*.05),(cos(a)*.37,.013,sin(a)*.37)],[.038,.045],'drewno',n=4)
    toczone([(.05,.98),(.10,1.02),(.10,1.08),(.045,1.10),(.045,1.20)],KL,Q['czern'])
    d=np.array([0,.32,-.947]); c=np.array([0,1.26,0]); T=lambda a,b,r0,r1,m,k=None:rurka([c+d*a,c+d*b],[r0,r1],m,k,8)
    T(-.26,.34,.075,.09,KL,Q['porcelana']); T(.30,.50,.115,.125,KL,Q['granat']); T(.492,.506,.095,.095,'szklo'); T(-.02,.05,.10,.10,KL,Q['granat']); T(-.35,-.24,.045,.045,KL,Q['granat']); T(-.42,-.33,.065,.05,KL,Q['czern'])
@mebel
def b_kwiat():   # wysoka roślina w kanciastej donicy z lastryka
    bryla(-.27,.27,.03,.375,-.27,.27,'lastryko',.12,.02,-.14); bryla(-.18,.18,0,.05,-.18,.18,KL,.06,.004,kolor=Q['czern']); misa([(.36,.30,.30,.13),(.42,.31,.31,.13),(.42,.245,.245,.10),(.37,.23,.23,.09)],'lastryko',None,1,kat=40); bryla(-.235,.235,.37,.395,-.235,.235,KL,.09,.01,kolor=8)
    for i in range(13):
        a=i*2.4+.5; t=i/12; h=.44+.56*t; r=.09-.05*t; q=(cos(a)*r,h,sin(a)*r); rurka([(cos(a)*.05,.37,sin(a)*.05),q],[.018,.012],KL,18,5); lisc_duzy(q,a,.55+.75*t,.27+.07*t,.115,16)
@mebel
def b_fortepian():   # klawiatura w −z, prosty bok po lewej, klapa lekko podparta
    P=[(-.74,-.62),(.74,-.62),(.74,-.10),(.68,.14),(.50,.34),(.34,.50),(.22,.70),(.05,.85),(-.20,.90),(-.48,.86),(-.74,.66)]; P=ccw(P); cz=Q['czern']
    loft([(.50,odsun(P,.05)),(.55,P),(.78,P),(.79,odsun(P,.012)),(.79,odsun(P,.05)),(.70,odsun(P,.055))],KL,cz,45); wyciag(odsun(P,.05),.69,.715,'drewno',None,.004)
    for i in range(6): x=-.55+i*.17; klocek(x-.008,x+.008,.713,.722,-.30,.66-.09*i,KL,Q['krem'])
    bryla(-.70,.70,.712,.735,-.02,.04,KL,.006,.004,kolor=Q['cegla'],n=1)
    bryla(-.74,.74,.50,.66,-.88,-.58,KL,.05,.03,kolor=cz)   # półka klawiatury
    for s in (-1,1): bok(s*.69,.11,[(-.88,.52),(-.88,.68),(-.80,.79),(-.58,.79),(-.58,.52)],KL,cz,.018,40)
    klocek(-.63,.63,.65,.692,-.855,-.60,KL,Q['porcelana'])
    for i in range(1,9): x=-.63+i*.14; klocek(x-.004,x+.004,.688,.6945,-.857,-.62,KL,Q['szary2']) 
    for i in range(9):
        if i%3!=2: x=-.63+.14*(i+1)-.0; klocek(x-.030,x+.030,.688,.722,-.77,-.60,KL,cz)
    bryla(-.72,.72,.69,.80,-.64,-.42,KL,.02,.012,kolor=cz,n=1)
    M=lambda p:(p[0],p[1]+.79,p[2]-.50+.35*p[1]); plyta([(-.34,0),(.34,0),(.34,.12),(.26,.19),(-.26,.19),(-.34,.12)],-.012,.012,KL,cz,.006,M); [klocek(s*.13-.115,s*.13+.115,.02,.165,-.022,-.010,KL,Q['biel'],M) for s in (-1,1)]
    L=[(x,z) for x,z in P if z>-.3]; L=ccw([(-.745,-.40),(.745,-.40)]+[(x*1.007,z*1.007) for x,z in L]); an=math.radians(9.9); R=lambda p:(-.745+(p[0]+.745)*cos(an)-p[1]*sin(an),.80+(p[0]+.745)*sin(an)+p[1]*cos(an),p[2])
    wyciag(L,0,.035,KL,cz,.01,40,R); rurka([(.60,.76,.02),(.52,1.022,.02)],.016,'drewno',n=4)
    for x,z in ((-.60,-.52),(.60,-.52),(-.24,.62)): noga(x,z,.55,KL,.075,.045,.03,cz)
    rurka([(0,.54,-.34),(0,.10,-.40)],.035,KL,cz,4); bryla(-.13,.13,.05,.13,-.46,-.34,KL,.02,.012,kolor=cz,n=1); [bryla(x-.024,x+.024,.045,.075,-.58,-.42,'metal',.01,.006,n=1) for x in (-.08,0,.08)]
@mebel
def b_taboret_f(): nogi(.22,.11,.36,g=.045,d=.032,rozchyl=.05); bryla(-.28,.28,.34,.41,-.16,.16,'drewno',.06,.018); poduszka(-.30,.30,.40,.49,-.175,.175,'obicie',.07,puch=.02)
@mebel
def b_stol6():
    for sx in (-1,1):
        for sz in (-1,1): noga(sx*.70,sz*.32,.68,g=.06,d=.04,rozchyl=.06)
    bryla(-.76,.76,.59,.68,-.36,.36,'drewno',.05,.01); bryla(-.96,.96,.67,.755,-.51,.51,'drewno',.20,.028)
@mebel
def b_stol_ok():   # okrągły blat na żłobkowanym trzonie i bordowej stopie
    toczone([(.50,.665),(.56,.69),(.56,.725),(.535,.75)],'drewno',None,8)
    P=[(cos(a)*r,sin(a)*r) for i in range(8) for a,r in ((2*pi*i/8,.125),(2*pi*(i+.18)/8,.155),(2*pi*(i+.82)/8,.155))]; loft([(.07,P),(.55,P),(.67,[(x*1.7,z*1.7) for x,z in P])],'drewno',None,45)
    toczone([(.33,0),(.34,.03),(.18,.085),(.15,.09)],KL,Q['bordo'],8)
jak('b_stol4','w_stol')
@mebel
def b_barek():   # szafka ze żłobkowanym frontem, nad nią wnęka z lustrem i dużymi butelkami
    nogi(.46,.12,.15,g=.052,d=.036,rozchyl=.05); bryla(-.58,.58,.12,.62,-.17,.19,'drewno',.05,.024); 
    for s in (-1,1): zlobki(min(s*.02,s*.53),max(s*.02,s*.53),-.175,-.14,.17,.58,s=.13,g=.022); uchwyt(s*.075,.40,-.192,.16,.015,pion=True)
    bryla(-.61,.61,.61,.69,-.21,.21,'listwa',.07,.022); bryla(-.54,.54,.67,1.10,.14,.19,'drewno',.012,.006,n=1); lustro(-.49,.49,.71,1.05,.143,.02)
    for s in (-1,1): plyta([(-.06,.67),(.19,.67),(.19,1.10),(.02,1.10)],-.035,.035,'drewno',None,.01,lambda p,s=s:(s*.54-p[2],p[1],p[0]))
    bryla(-.61,.61,1.09,1.17,-.02,.21,'drewno',.05,.022)
    for x,k,h in ((-.42,'butelka',.34),(-.29,'cegla',.28),(-.16,'granat',.36),(-.03,'musztarda2',.26)): butelka(x,.685,.045,h,Q[k],.05)
    for x,z in ((.18,.03),(.31,.06),(.25,-.08)): szklanka(x,.685,z)
@mebel
def b_biurkoD():   # biurko gospodarza: −z to strona siedzącego (szuflady), gość widzi żłobki
    for s in (-1,1):
        bryla(s*.58-.23,s*.58+.23,.08,.68,-.36,.33,'drewno',.05,.02); cokol(s*.58-.20,s*.58+.20,-.31,.30,.09,'listwa')
        for a,b in ((.44,.65),(.11,.41)): front(s*.58-.19,s*.58+.19,a,b,-.368,g=.026); uchwyt(s*.58,(a+b)/2,-.390,.18,.016)
    zlobki(-.78,.78,-.355,-.30,.09,.68,s=.142,g=.03,mac=obrot_y(180)); front(-.32,.32,.52,.65,-.30); bryla(-.36,.36,.52,.68,-.29,.31,'drewno',.01,.006,n=1); galka(0,.585,-.318,.026)
    bryla(-.87,.87,.67,.76,-.44,.44,'drewno',.13,.028); bryla(-.42,.42,.755,.772,-.34,.10,KL,.05,.005,kolor=Q['granat'])
@mebel
def b_fotel_biur():
    for i in range(5): a=2*pi*i/5+pi/2; rurka([(0,.15,0),(cos(a)*.29,.085,sin(a)*.29)],[.04,.026],'metal',n=4); walec((cos(a)*.27-.02*sin(a),.042,sin(a)*.27+.02*cos(a)),(cos(a)*.27+.02*sin(a),.042,sin(a)*.27-.02*cos(a)),.042,KL,Q['czern'],8)
    rurka([(0,.10,0),(0,.40,0)],[.055,.045],KL,Q['czern'],8); bryla(-.23,.23,.37,.43,-.22,.22,KL,.08,.02,kolor=Q['czern']); poduszka(-.28,.28,.41,.54,-.30,.22,'obicie',.09,puch=.025)
    bryla(-.05,.05,.38,.72,.20,.26,KL,.012,.006,kolor=Q['czern'],n=1,mac=pochyl(.18,.42)); plyta([(-.20,.52),(.20,.52),(.27,.80),(.20,1.04),(-.20,1.04),(-.27,.80)],-.27,-.14,'obicie',None,.035,pochyl(.18,.45),60)
    for s in (-1,1): rurka([(s*.22,.41,.05),(s*.30,.45,.05),(s*.30,.65,.02)],.022,KL,Q['czern'],4); bok(s*.30,.075,[(-.20,.64),(-.20,.69),(-.14,.715),(.18,.70),(.18,.645)],'drewno',None,.014,40)
@mebel
def b_regal():   # w_regal z drzwiczkami u dołu
    for s in (-1,1): bryla(s*.46-.035,s*.46+.035,0,1.98,-.16,.17,'drewno',.03,.012)
    bryla(-.50,.50,1.96,2.04,-.17,.18,'drewno',.05,.024); bryla(-.44,.44,.05,1.98,.135,.165,'drewno',.004,.002,n=1); bryla(-.44,.44,0,.10,-.13,-.09,'listwa',.004,.002,n=1); bryla(-.44,.44,.08,.60,-.14,.14,'drewno',.004,.002,n=1); drzwiczki(-.44,.44,.11,.58,-.14,2,um='listwa',l=.18)
    for y in (1.05,1.50): klocek(-.44,.44,y,y+.05,-.15,.14,'drewno')
    B=['granat','krem','cegla','niebieski','piasek','szalwia']; rn=np.random.default_rng(7)
    for y,x,do in ((.60,-.42,.10),(1.10,-.10,.40),(1.55,-.42,.40)):
        i=int(y*10)
        while x<do-.05: w=rn.uniform(.085,.125); h=rn.uniform(.26,.34); w=min(w,do-x); klocek(x,x+w-.004,y-.002,y+h,-.12,.08,KL,Q[B[i%6]]); x+=w; i+=1
    bryla(.14,.41,.595,.78,-.11,.10,KL,.03,.02,kolor=Q['piasek2']); toczone([(.05,0),(.09,.07),(.095,.13),(.045,.21),(.06,.25),(.03,.245)],KL,Q['blekit'],8,-.27,-.02,1.098,kat=80)
@mebel
def b_lustro_d():   # duże lustro w grubej ramie, oparte tyłem o ścianę
    plyta([(-.33,0),(.33,0),(.36,.10),(.36,1.52),(.24,1.70),(-.24,1.70),(-.36,1.52),(-.36,.10)],-.055,.055,'drewno',None,.018); L=[(-.255,.085),(.255,.085),(.285,.15),(.285,1.50),(.20,1.625),(-.20,1.625),(-.285,1.50),(-.285,.15)]
    plyta(L,.045,.062,KL,Q['szklo'],.004)
    for a,w in ((-.17,.10),(0,.04)): klocek(a,a+w,.80,1.42,-.067,-.060,KL,Q['biel'],lambda p:(p[0]+(p[1]-1.1)*.3,p[1],p[2]))
@mebel
def b_puf():
    nogi(.34,.13,.18,g=.05,d=.034,rozchyl=.05); bryla(-.43,.43,.16,.25,-.20,.20,'drewno',.06,.02)
    for s in (-1,1): poduszka(s*.228-.224,s*.228+.224,.24,.43,-.235,.235,'obicie-g',.09,puch=.03)
@mebel
def b_konsola():
    nogi(.40,.10,.60,g=.048,d=.034,rozchyl=.055); bryla(-.46,.46,.52,.71,-.14,.15,'drewno',.04,.018); bryla(-.52,.52,.70,.78,-.19,.19,'listwa',.08,.024)
    for s in (-1,1): front(min(s*.012,s*.43),max(s*.012,s*.43),.545,.69,-.142); galka(s*.22,.617,-.16,.028)
    bryla(-.42,.42,.17,.225,-.13,.13,'drewno',.05,.014)
jak('b_popiel','w_kosz',K34=Q['niebieski'])
# ---------- dyżurka piętra, kuchenka, zaplecze ----------
@mebel
def b_lada_et():   # jak lada w holu: żłobki, bordowy blat i cokół; od strony etażowej (+z) półki
    cokol(-.69,.69,-.27,.28,.10,'listwa'); zlobki(-.72,.72,-.29,-.22,.09,.99,s=.144,g=.032)
    for s in (-1,1): bryla(s*.69-.04,s*.69+.04,.09,.99,-.25,.31,'drewno',.02,.006,n=1)
    for y in (.09,.52): bryla(-.67,.67,y,y+.06,-.24,.27,'drewno',.01,.006,n=1)
    bryla(-.78,.78,.98,1.07,-.37,.37,'listwa',.13,.028); stos(-.55,-.20,.578,-.12,.20,3,[Q['biel'],Q['blekit']],.075); bryla(.05,.52,.575,.80,-.12,.20,KL,.04,.02,kolor=Q['piasek2']); bryla(-.50,.10,.145,.38,-.12,.20,KL,.04,.02,kolor=Q['niebieski'])
@wisi
@mebel
def b_tablica():   # tablica przywoławcza: osiem okienek, dwa świecą, obok dzwonek
    tafla(-.55,.55,0,.80,.05,.08,'drewno',None,.09,2,.02,True); tafla(-.48,.24,.08,.72,-.025,.018,KL,Q['czern'],.05,1,.006)
    for j in range(4):
        for i in range(2): x=-.30+i*.36; y=.095+j*.155; on=(j,i) in ((2,0),(0,1)); tafla(x-.155,x+.155,y,y+.135,-.040,.022,'swiatlo' if on else KL,None if on else Q['piasek'],.03,1,.008)
    tarcza(.39,.55,-.028,[(.10,0),(.095,.025),(.06,.045),(0,.055)],'metal',None,8,60); galka(.39,.24,-.028,.038,KL,Q['bordo2'])
@wisi
@mebel
def b_hydrant():   # otwarta szafka z dużym zwojem węża i zaworem
    k=Q['bordo2']; bryla(-.33,.33,0,.75,.03,.10,KL,.05,.01,kolor=k,n=1)
    for a,b,c,d in ((-.33,.33,0,.085),(-.33,.33,.665,.75),(-.33,-.245,.05,.70),(.245,.33,.05,.70)): bryla(a,b,c,d,-.10,.06,KL,.02,.014,kolor=k,n=1)
    klocek(-.25,.25,.08,.67,.022,.034,KL,Q['czern']); tarcza(-.03,.40,.03,[(.21,0),(.215,.03),(.19,.06),(.12,.06),(.115,.03)],KL,Q['krem']); tarcza(-.03,.40,.03,[(.165,.05),(.165,.085),(.14,.105),(.09,.105),(.075,.07)],KL,Q['krem']); tarcza(-.03,.40,.03,[(.085,0),(.085,.115),(.05,.13),(0,.13)],'metal')
    rurka([(.155,.36,-.01),(.165,.20,-.03),(.08,.145,-.045),(-.03,.14,-.045)],.026,KL,Q['krem'],6); rurka([(-.02,.14,-.045),(-.19,.14,-.045)],[.036,.024],'metal',n=8)
jak('b_lodowka','w_lodowka')
@mebel
def b_kuchenka():   # w_kuchenka z niższą ścianką z tyłu
    n=len(CZ); MEBLE['w_kuchenka'](); CZ[n:]=[(np.array([[x,y-.075*(y>.93),z] for x,y,z in c[0]]),*c[1:]) for c in CZ[n:]]
def szafka(w,n,d=.6,k='biel',kd='blekit'):
    cokol(-w/2+.02,w/2-.02,-d/2+.07,d/2-.02); bryla(-w/2,w/2,.08,.82,-d/2+.03,d/2,KL,.04,.02,kolor=Q[k]); drzwiczki(-w/2+.03,w/2-.03,.12,.77,-d/2+.032,n,KL,Q[kd],l=.18,yu=.60)
@mebel
def b_szafka_k(): szafka(.6,2); bryla(-.31,.31,.80,.88,-.31,.31,'drewno',.05,.022)
@mebel
def b_zlew():   # głęboka komora pośrodku blatu, wysoka bateria
    szafka(.8,2); misa([(.795,.38,.28,.04),(.81,.41,.31,.06),(.86,.41,.31,.06),(.88,.39,.29,.05),(.88,.29,.19,.07),(.865,.275,.175,.07),(.72,.25,.15,.06)],'metal',None,1,kat=40)
    kran(0,.875,.245,.95)
@wisi
@mebel
def b_szafka_w(): bryla(-.40,.40,0,.60,-.13,.16,KL,.05,.024,kolor=Q['biel']); drzwiczki(-.375,.375,.03,.57,-.132,2,KL,Q['blekit'],l=.16,yu=.16)
@mebel
def b_wozek_sn():   # śniadanie do pokoju: duży klosz, dzbanek, dwie filiżanki
    for x in (-.33,.33):
        for z in (-.18,.18): kolko(x,.055,z,.055,.04); rurka([(x,.09,z),(x,.74,z)],.02,n=6)
    for y in (.18,.68): bryla(-.40,.40,y,y+.07,-.25,.25,'drewno',.07,.02)
    rurka([(.33,.72,-.18),(.42,.88,-.18),(.42,.88,.18),(.33,.72,.18)],.02,n=6)
    toczone([(.20,0),(.205,.015),(.16,.02),(0,.02)],KL,Q['porcelana'],8,-.16,0,.745); toczone([(.165,0),(.16,.06),(.115,.13),(.04,.165),(0,.17)],'metal',None,8,-.16,0,.765,kat=60); galka(-.16,.93,0,.028,KL,Q['bordo2'],'y')
    toczone([(.055,0),(.075,.05),(.045,.15),(.05,.17),(0,.18)],KL,Q['niebieski'],8,.14,.10,.745,kat=60); rurka([(.20,.82,.10),(.25,.90,.10)],[.022,.012],KL,Q['niebieski'],6)
    for x,z in ((.10,-.13),(.25,-.10)): toczone([(.03,0),(.045,.06),(.036,.06),(.02,.02),(0,.02)],KL,Q['porcelana'],8,x,z,.745)
    stos(-.28,.02,.245,-.16,.16,2,[Q['biel']],.075)
@mebel
def b_stol_r():
    for x in (-.53,.53):
        for z in (-.28,.28): rurka([(x,0,z),(x,.74,z)],.045,KL,Q['szary2'],4)
    bryla(-.62,.62,.72,.81,-.37,.37,'metal',.07,.022); bryla(-.56,.56,.20,.26,-.31,.31,KL,.03,.014,kolor=Q['szary2'])
    bryla(-.42,-.02,.255,.46,-.20,.20,KL,.05,.02,kolor=Q['piasek2']); garnek(.26,.0,.255,.17,.22)
def garnek(x,z,y,r,h,k=None):
    m=(KL,Q[k]) if k else ('metal',None); toczone([(r*.92,0),(r,.02),(r,h),(r*1.05,h+.008),(r*1.03,h+.03),(r*.4,h+.055),(0,h+.058)],*m,8,x,z,y); galka(x,y+h+.05,z,.026,KL,Q['czern'],'y')
    for s in (-1,1): rurka([(x+s*r*.93,y+h*.62,z-.05),(x+s*(r+.03),y+h*.62,z-.04),(x+s*(r+.03),y+h*.62,z+.04),(x+s*r*.93,y+h*.62,z+.05)],.013,KL,Q['czern'],4)
@mebel
def b_regal_m():
    for x in (-.46,.46):
        for z in (-.19,.19): rurka([(x,0,z),(x,1.90,z)],.045,KL,Q['niebieski'],4)
    for y in (.12,.66,1.20,1.72): bryla(-.49,.49,y,y+.065,-.225,.225,'metal',.03,.016,n=1)
    bryla(-.41,-.02,.18,.46,-.17,.17,KL,.05,.02,kolor=Q['piasek2']); bryla(.06,.41,.18,.40,-.17,.17,KL,.05,.02,kolor=Q['krem'])
    garnek(-.21,0,.72,.17,.24); garnek(.22,0,.72,.14,.17,'krem')
    for x,k in ((-.32,'musztarda'),(-.10,'biel'),(.12,'cegla2')): toczone([(.075,0),(.08,.02),(.08,.20),(.085,.205),(.085,.25),(0,.255)],KL,Q[k],8,x,0,1.26)
    bryla(.23,.42,1.26,1.42,-.13,.13,KL,.03,.018,kolor=Q['blekit'])
@mebel
def b_taboret(): nogi(.105,.105,.41,g=.042,d=.03,rozchyl=.08); toczone([(.16,.39),(.19,.41),(.19,.44),(.17,.47),(.09,.485),(0,.485)],'obicie',None,8,kat=70); toczone([(.15,.36),(.165,.40)],'drewno',None,8)
@dz(0,.97)
@mebel
def b_zsyp():   # szyb na bieliznę od podłogi po sufit, uchylona klapa z grubym uchwytem
    bryla(-.24,.24,.01,3.28,-.27,.35,KL,.05,.004,kolor=Q['biel'])
    for y in (0,3.18): bryla(-.275,.275,y,y+.12,-.30,.36,KL,.05,.02,kolor=Q['szary2'])
    tafla(-.205,.205,.78,1.42,-.27,.03,'metal',None,.05,1,.012); klocek(-.15,.15,1.16,1.33,-.306,-.298,KL,Q['czern'])
    wbok([(-.29,.86),(-.31,.86),(-.385,1.27),(-.36,1.29),(-.29,1.13)],-.165,.165,KL,Q['blekit'],.012); uchwyt(0,1.17,-.365,.20,.018)
    tafla(-.13,.13,1.72,1.98,-.27,.02,KL,Q['blekit'],.05,1); wprzod([(-.03,1.92),(-.03,1.85),(-.08,1.85),(0,1.76),(.08,1.85),(.03,1.85),(.03,1.92)],-.300,-.285,KL,Q['biel'],.003)
@mebel
def b_szafka_ub():
    k=Q['szalwia']; cokol(-.17,.17,-.19,.22); bryla(-.20,.20,.08,1.82,-.22,.25,KL,.05,.03,kolor=k); front(-.165,.165,.14,1.76,-.222,KL,.028,.035,k)
    for y in (1.58,1.51,1.44): bryla(-.10,.10,y,y+.03,-.262,-.24,KL,.008,.006,kolor=Q['czern'],n=1)
    uchwyt(.105,.98,-.246,.18,.018,pion=True); tafla(-.075,.075,1.24,1.34,-.248,.012,KL,Q['krem'],.02,1,.004)
@mebel
def b_regal_p():   # bielizna pościelowa w dużych, równych stosach
    for s in (-1,1): bryla(s*.565-.04,s*.565+.04,0,1.97,-.24,.24,'drewno',.03,.012)
    bryla(-.62,.62,1.94,2.02,-.26,.26,'drewno',.05,.024); bryla(-.54,.54,.05,1.95,.20,.235,'drewno',.004,.002,n=1); bryla(-.54,.54,0,.10,-.20,-.16,'listwa',.004,.002,n=1)
    G=((3,'biel biel'),(2,'blekit biel'),(3,'biel krem'))
    for q,y in enumerate((.09,.56,1.03,1.50)):
        klocek(-.54,.54,y,y+.05,-.23,.21,'drewno')
        for i in range(3): n,c=G[(i+q)%3]; x=-.35+i*.35; stos(x-.155,x+.155,y+.053,-.19,.17,n,[Q[t] for t in c.split()],.10)
@mebel
def b_wozek():   # wózek pokojowej: półki z pościelą i duży worek na brudy
    for x in (-.24,.42):
        for z in (-.20,.20): kolko(x,.065,z,.065,.045)
    for y in (.12,.50,.88): bryla(-.29,.47,y,y+.07,-.26,.26,'drewno',.05,.018)
    for x in (-.25,.43):
        for z in (-.22,.22): rurka([(x,.15,z),(x,.90,z)],.028,'metal',n=4)
    rurka([(.44,.92,-.19),(.58,1.05,-.19),(.58,1.05,.19),(.44,.92,.19)],.022,n=6)
    rurka([(-.27,.93,-.21),(-.60,.93,-.21),(-.60,.93,.21),(-.27,.93,.21)],.02,n=6)
    misa([(.20,.115,.15,.05),(.26,.135,.185,.06),(.60,.155,.215,.07),(.94,.15,.205,.06),(.965,.165,.22,.07),(.95,.13,.185,.06),(.80,.12,.17,.05)],KL,Q['niebieski'],2,-.44,0,70)
    for x,y,n,c in ((-.10,.188,4,'biel'),(.25,.188,3,'blekit'),(-.10,.568,3,'blekit'),(.25,.568,4,'biel')): stos(x-.155,x+.155,y,-.20,.20,n,[Q[c]],.072)
    stos(-.22,.06,.948,-.17,.17,1,[Q['biel']],.07); [butelka(x,.945,z,.17,Q[k],.045) for x,z,k in ((.20,-.08,'musztarda'),(.33,.07,'blekit'))]
@mebel
def b_piony():   # cztery grube, równoległe rury od podłogi po sufit; jeden zawór i jeden wskaźnik
    for y in (.75,2.55): bryla(-1.10,1.10,y,y+.09,.17,.25,KL,.02,.012,kolor=Q['szary3'],n=1)
    for x,r,k in ((-.84,.13,'krem'),(-.33,.10,'niebieski'),(.18,.10,'cegla'),(.78,.17,'biel')):
        z=.20-r; rura_p(x,z,r,.01,3.28,Q[k]); [kolnierz(x,z,y,r+.055,.07) for y in (0,3.23)]; [kolnierz(x,z,y,r+.022,.09) for y in (.75,2.55)]
    x,z=-.33,.10; kolnierz(x,z,1.12,.14,.16); rurka([(x,1.20,z),(x,1.20,z-.24)],.028,'metal',n=6); R=[(x+cos(a)*.13,1.20+sin(a)*.13,z-.24) for a in np.arange(9)*pi/4]; rurka(R,.022,KL,Q['bordo2'],6,False); [rurka([(x-cos(a)*.12,1.2-sin(a)*.12,z-.24),(x+cos(a)*.12,1.2+sin(a)*.12,z-.24)],.016,KL,Q['bordo2'],4) for a in (0,pi/2)]
    kolnierz(.78,.03,1.36,.195,.20); zegar(.78,1.46,-.155,.125,-35)
@dz(.02,.90)
@mebel
def b_rozdz():   # jedna szafa: dwa duże wskaźniki, trzy lampki, dźwignia
    cokol(-.46,.46,-.14,.18,.10); bryla(-.50,.50,.09,2.0,-.17,.20,KL,.06,.03,kolor=Q['niebieski'])
    for s in (-1,1): front(min(s*.012,s*.45),max(s*.012,s*.45),.16,1.30,-.172,KL,.026,.04,Q['niebieski']); uchwyt(s*.08,.80,-.194,.22,.018,pion=True)
    tafla(-.45,.45,1.36,1.94,-.17,.024,KL,Q['krem'],.05,1); [zegar(s*.23,1.71,-.192,.15,a) for s,a in ((-1,-40),(1,25))]
    for i,k in enumerate(('musztarda','biel','biel')): galka(-.36+i*.13,1.45,-.192,.036,'swiatlo' if i==0 else KL,None if i==0 else Q['szary2'])
    bryla(.16,.30,1.40,1.50,-.215,-.18,KL,.02,.01,kolor=Q['czern'],n=1); rurka([(.23,1.45,-.20),(.31,1.52,-.245)],.02,'metal',n=6) ; toczone([(0,-.036),(.034,-.018),(.034,.018),(0,.036)],KL,Q['bordo2'],8,.32,-.25,1.53,kat=80)
@mebel
def b_kanal():   # pionowy kanał blaszany z jedną dużą kratką
    bryla(-.41,.41,.01,3.28,-.30,.32,'metal',.05,.004)
    for y in (0,1.60,3.20): bryla(-.46,.46,y,y+.10,-.35,.36,KL,.06,.02,kolor=Q['szary2'])
    tafla(-.30,.30,2.02,2.62,-.30,.035,KL,Q['biel'],.05,1,.012); klocek(-.25,.25,2.07,2.57,-.340,-.330,KL,Q['czern'])
    for i in range(4): y=2.10+i*.12; klocek(-.25,.25,y,y+.065,-.365,-.335,KL,Q['biel'],lambda p:(p[0],p[1]+(p[2]+.35)*1.3,p[2]))
# ---------- gimnastyka, masaże, sauna, maszyny ----------
@mebel
def b_drabinki():
    for x in (-.42,.42): bryla(x-.045,x+.045,0,2.42,-.05,.09,'drewno',.02,.014,n=1)
    for i in range(8): rurka([(-.42,.24+i*.285,.02),(.42,.24+i*.285,.02)],.036,'drewno',n=6)
@mebel
def b_mata():   # trzy grube segmenty i zagłówek
    for i in range(3): z=-.95+i*.634; bryla(-.50,.50,0,.075,z,z+.630,KL,.07,.022,kolor=Q['niebieski'],n=1)
    bryla(-.36,.36,.07,.12,.62,.88,KL,.06,.02,kolor=Q['blekit'],n=1)
@mebel
def b_rower():   # rower treningowy: wielkie koło z przodu (−z), siodełko, kierownica
    kr,cz=Q['krem'],Q['czern']
    for z,w in ((-.45,.22),(.44,.25)): rurka([(-w,.04,z),(w,.04,z)],.045,KL,cz,6)
    rurka([(0,.065,-.46),(0,.065,.46)],.045,KL,kr,4); rurka([(0,.05,.10),(0,.42,.14),(0,.72,.27)],[.06,.045,.036],KL,kr,4); rurka([(0,.70,.262),(0,.82,.31)],.024,'metal',n=6)
    tw=lambda prof,mat,kol,kat=45:toczone(prof,mat,kol,8,mac=lambda p:(p[1],.40+p[2],-.27+p[0]),kat=kat)
    tw([(.20,-.062),(.295,-.045),(.295,.045),(.20,.062)],KL,cz); tw([(.19,-.068),(.165,-.076),(.165,.076),(.19,.068)],KL,Q['cegla2']); tw([(.055,-.135),(.055,.135)],'metal',None)
    for s in (-1,1): rurka([(s*.10,.05,-.41),(s*.10,.40,-.27),(s*.085,.72,-.20)],.034,KL,kr,4)
    bryla(-.13,.13,.68,.78,-.26,-.14,KL,.03,.02,kolor=kr,n=1); rurka([(0,.74,-.20),(0,1.04,-.15)],.034,KL,kr,4)
    rurka([(-.25,1.06,.02),(-.24,1.09,-.12),(-.08,1.04,-.16),(.08,1.04,-.16),(.24,1.09,-.12),(.25,1.06,.02)],.022,'metal',n=6)
    for s in (-1,1): rurka([(s*.243,1.082,-.08),(s*.252,1.058,.05)],.034,KL,cz,6)
    bryla(-.08,.08,1.03,1.13,-.24,-.16,KL,.03,.018,kolor=kr,n=1); walec((-.07,.34,.13),(.07,.34,.13),.10,KL,Q['cegla2'],8)
    for s in (-1,1): rurka([(s*.05,.34,.13),(s*.10,.34,.13),(s*.11,.34+s*.13,.13+s*.07)],.022,'metal',n=4); bryla(s*.165-.06,s*.165+.06,.32+s*.13,.365+s*.13,.07+s*.07,.19+s*.07,KL,.02,.012,kolor=cz,n=1)
    loft([(y,[(x*k,.33+z*k) for x,z in ccw([(-.06,-.21),(.06,-.21),(.155,.04),(.14,.16),(-.14,.16),(-.155,.04)])]) for y,k in ((.80,.7),(.84,1),(.88,.98),(.90,.75))],KL,Q['bordo'],50)
@mebel
def b_stol_mas():   # głowa przy +z, zagłówek z wycięciem na twarz, złożony ręcznik
    for x in (-.24,.24):
        for z in (-.70,.52): noga(x,z,.60,g=.055,d=.038,rozchyl=.07)
    bryla(-.31,.31,.56,.66,-.94,.64,'drewno',.05,.02); poduszka(-.36,.36,.64,.76,-.98,.60,KL,.10,Q['szalwia'],puch=.015)
    bryla(-.16,.16,.60,.66,.55,.92,'drewno',.03,.014)
    misa([(.64,.18,.16,.08),(.67,.20,.18,.09),(.74,.20,.18,.09),(.77,.175,.155,.08),(.77,.11,.095,.05),(.74,.085,.07,.04),(.67,.08,.065,.035)],KL,Q['szalwia'],1,0,.80,60)   # obwarzanek na twarz
    stos(-.21,.21,.768,-.90,-.60,1,[Q['biel']],.07)
@mebel
def b_parawan():   # trzy skrzydła w harmonijkę: drewniana rama i marszczone płótno
    N=[(-.80,.12),(-.268,-.12),(.268,.12),(.80,-.12)]
    for i in range(3):
        a,b=np.array(N[i]),np.array(N[i+1]); l=np.linalg.norm(b-a)/2; M=obrot_y(math.degrees(math.atan2(-(b-a)[1],(b-a)[0])),*(lambda c:(c[0],0,c[1]))((a+b)/2))
        zlobki(-l+.05,l-.05,-.008,.012,.24,1.62,KL,Q['krem'],.12,.016,M)
        for y0,y1 in ((.18,.26),(1.60,1.69)): bryla(-l+.03,l-.03,y0,y1,-.026,.026,'drewno',.01,.008,n=1,mac=M)
    for x,z in N: bryla(x-.036,x+.036,0,1.75,z-.036,z+.036,'drewno',.018,.016,n=1)
@mebel
def b_szafka_med():   # dół z drzwiczkami, góra otwarta: ręczniki i trzy duże słoje
    k=Q['biel']; cokol(-.37,.37,-.13,.17); bryla(-.40,.40,.08,.80,-.18,.20,KL,.04,.02,kolor=k,n=1); drzwiczki(-.375,.375,.13,.75,-.182,2,KL,Q['blekit'],l=.18,yu=.58)
    for s in (-1,1): bryla(s*.375-.03,s*.375+.03,.78,1.66,-.15,.20,KL,.02,.008,kolor=k,n=1)
    bryla(-.36,.36,.78,1.66,.155,.195,KL,.006,.004,kolor=k,n=1); bryla(-.42,.42,1.64,1.73,-.18,.215,KL,.05,.024,kolor=k); bryla(-.36,.36,1.20,1.25,-.14,.17,KL,.01,.006,kolor=k,n=1)
    for x,q,h in ((-.24,'cegla',.24),(-.04,'musztarda',.20),(.17,'granat',.26)): toczone([(.065,0),(.075,.02),(.075,h-.05),(.045,h-.03),(.05,h),(0,h+.01)],KL,Q[q],8,x,0,.795)
    stos(-.30,.0,1.248,-.12,.13,4,[Q['biel'],Q['blekit']],.07); stos(.05,.31,1.248,-.12,.13,3,[Q['krem']],.07)
@mebel
def b_lawka():
    for s in (-1,1): plyta([(-.17,0),(.17,0),(.13,.40),(-.13,.40)],-.035,.035,'drewno',None,.012,lambda p,s=s:(s*.52-p[2],p[1],p[0]))
    bryla(-.50,.50,.20,.28,-.03,.03,'drewno',.01,.008,n=1)
    for s in (-1,1): bryla(-.71,.71,.38,.46,s*.105-.095,s*.105+.095,'drewno',.03,.022,n=1)
@mebel
def b_lawa_s():   # dwustopniowa ława do sauny z grubych, jasnych listew
    for x in (-1.0,0,1.0): wbok([(-.50,0),(.56,0),(.56,.84),(.05,.84),(.05,.36),(-.50,.36)],x-.05,x+.05,'drewno',None,.012)
    for y,z0 in ((.35,-.60),(.83,-.03)):
        for i in range(3): bryla(-1.2,1.2,y,y+.085,z0+i*.215,z0+i*.215+.195,KL,.035,.022,kolor=Q['piasek2'],n=1)
    for y in (.10,): bryla(-1.17,1.17,y,y+.16,-.555,-.49,KL,.015,.016,kolor=Q['piasek2'],n=1)
    bryla(-1.17,1.17,.55,.72,-.01,.06,KL,.015,.016,kolor=Q['piasek2'],n=1)
@mebel
def b_piec_s():   # ciemny piec z wielkimi kamieniami, drewniana barierka
    bryla(-.23,.23,.06,.70,-.17,.19,KL,.06,.02,-.08,kolor=Q['czern']); cokol(-.19,.19,-.13,.15,.08,KL,Q['szary3']); tafla(-.15,.15,.14,.44,-.165,.03,KL,Q['szary2'],.04,1,.01); klocek(-.10,.10,.24,.34,-.200,-.19,'swiatlo'); bryla(-.265,.265,.66,.74,-.215,.23,KL,.06,.02,kolor=Q['szary3'])
    rn=np.random.default_rng(5)
    for i,(x,z,r) in enumerate(((-.145,-.10,.10),(.02,-.12,.095),(.165,-.08,.09),(-.13,.09,.105),(.05,.10,.10),(.18,.10,.08),(.0,.0,.11))):
        y=.74+(.09 if i==6 else 0); n=6; R=[]
        for h,q in ((-.5,.6),(-.1,1),(.45,.85),(.8,.4)): R.append((y+r*h,[(x+cos(2*pi*j/n+i)*r*q*rn.uniform(.88,1.08),z+sin(2*pi*j/n+i)*r*q*rn.uniform(.88,1.08)) for j in range(n)]))
        loft(R,KL,Q[('szary2','szary1','szary3')[i%3]],30)
    for x in (-.32,.32):
        for z in (-.25,.25): bryla(x-.035,x+.035,0,.72,z-.035,z+.035,'drewno',.012,.012,n=1)
    for y in (.30,.60): [bryla(-.36,.36,y,y+.09,z-.02,z+.02,KL,.01,.01,kolor=Q['piasek2'],n=1) for z in (-.293,.293)]; [bryla(x-.02,x+.02,y,y+.09,-.28,.28,KL,.01,.01,kolor=Q['piasek2'],n=1) for x in (-.36,.36)]
@mebel
def b_basenik():   # basenik z zimną wodą: jasna obudowa, gruby lastrykowy brzeg, stopnie i poręcz od −z
    C=lambda y,a,b,c:(y,a,b,c); misa([(0,1.90,1.04,.42),(.02,1.92,1.06,.42),(.475,1.92,1.06,.42)],KL,Q['biel'],1,0,.18,40)
    misa([(.46,1.95,1.09,.44),(.49,2.0,1.14,.46),(.58,2.0,1.14,.46),(.62,1.96,1.10,.44),(.62,1.66,.80,.34),(.595,1.63,.77,.33),(.40,1.60,.74,.31)],'lastryko',None,1,0,.18,40)
    bryla(-1.64,1.64,.42,.50,-.60,.96,KL,.33,.004,kolor=Q['blekit'],n=1)
    for y1,z0 in ((.20,-1.30),(.40,-1.10)): bryla(-.58,.58,0,y1,z0,-.84,'lastryko',.05,.022,n=1)
    for x in (-.70,.70): rurka([(x,.60,-.92),(x,.685,-.89),(x,.685,-.72),(x,.60,-.69)],.03,'metal',n=6)   # dwa niskie uchwyty na brzegu przy stopniach
@mebel
def b_lezanka():   # niska rama, gruby materac złamany pod plecami, wałek
    for x in (-.26,.26):
        for z in (-.72,.45): noga(x,z,.27,g=.05,d=.036,rozchyl=.06)
    bryla(-.35,.35,.24,.33,-.97,.62,'drewno',.06,.02)
    wbok([(-.97,.32),(-.97,.41),(-.92,.45),(.16,.45),(.86,.84),(.93,.80),(.95,.74),(.22,.32)],-.33,.33,KL,Q['krem'],.032,60)
    wbok([(.20,.27),(.20,.33),(.93,.755),(.98,.71),(.30,.29)],-.35,.35,'drewno',None,.012); [rurka([(s*.27,.30,.55),(s*.27,.60,.72)],.032,'drewno',n=4) for s in (-1,1)]
    U=lambda p:(p[0],.80+p[1]*cos(.51)-p[2]*sin(-.51)-.0,.72+p[2]*cos(.51)-p[1]*sin(.51)); pod_(-.24,.24,-.03,.075,-.11,.11,KL,.06,Q['niebieski'],U,.02)
@mebel
def b_wydawka():   # lada wydawcza: żłobkowany front, trzy duże tace pod szybą, stos talerzy
    cokol(-1.14,1.14,-.29,.33,.10,'listwa'); bryla(-1.18,1.18,.09,.84,-.28,.35,KL,.04,.01,kolor=Q['biel'],n=1); zlobki(-1.18,1.18,-.31,-.26,.09,.84,s=.168,g=.032)
    bryla(-1.23,1.23,.82,.90,-.385,.385,'metal',.08,.024)
    for x,k in ((-.85,'musztarda'),(-.42,'krem'),(.01,'cegla2')): misa([(.895,.17,.15,.05),(.94,.20,.18,.06),(.955,.195,.175,.06),(.945,.175,.155,.05),(.925,.165,.145,.045)],KL,Q['porcelana'],1,x,.14,40); bryla(x-.165,x+.165,.90,.965,-.0,.28,KL,.05,.02,kolor=Q[k],n=1)
    for x in (-1.10,.27): rurka([(x,.88,-.10),(x,1.13,-.14)],.024,'metal',n=6)
    bryla(-1.14,.31,1.115,1.145,-.24,.10,'szklo',.04,.008,n=1,mac=lambda p:(p[0],p[1]+.16*(p[2]+.07),p[2]))
    for i in range(3): toczone([(.09,0),(.14,.025),(.135,.03),(0,.03)],KL,Q['porcelana'] if i%2==0 else Q['blekit'],8,.62,.08,.897+i*.03)
    bryla(.84,1.12,.895,.935,-.14,.18,KL,.04,.014,kolor=Q['cegla2'],n=1); bryla(.85,1.11,.93,.97,-.13,.17,KL,.04,.014,kolor=Q['musztarda'],n=1)
@mebel
def b_centrala():   # jedna długa maszyna ze skośnym frontem u góry: troje drzwi, duży zegar, dwa króćce
    cokol(-1.72,1.72,-.62,.70,.12); wbok([(-.72,.10),(.78,.10),(.78,1.64),(.68,1.76),(-.42,1.76),(-.72,1.40)],-1.80,1.80,KL,Q['biel'],.05,40)
    for x in (-.60,.60): wbok([(-.745,.12),(.80,.12),(.80,1.65),(.69,1.785),(-.43,1.785),(-.745,1.41)],x-.045,x+.045,KL,Q['szary2'],.012,40)
    for i,x in enumerate((-1.19,0,1.19)): front(x-.46,x+.46,.24,1.30,-.722,KL,.035,.08,Q[('blekit','niebieski','blekit')[i]]); uchwyt(x+.32,.78,-.752,.30,.024,pion=True); [bryla(x-.47,x-.36,y,y+.13,-.77,-.72,'metal',.012,.01,n=1) for y in (.38,1.02)]
    an=math.atan2(.30,.36); S=lambda p:(p[0],1.58+p[1]*cos(an)+(-p[2])*sin(an),-.57+p[1]*sin(an)+p[2]*cos(an)); n=len(CZ); zegar(-.14,0,0,.17,-40); galka(.22,.0,0,.06,KL,Q['bordo2']); CZ[n:]=[(np.array([S(v) for v in c[0]]),*c[1:]) for c in CZ[n:]]
    for x,r in ((-1.19,.30),(1.19,.30)): toczone([(r+.06,1.74),(r+.06,1.82),(r,1.83),(r,2.05),(r+.06,2.06),(r+.06,2.14)],KL,Q['szary1'],8,x,.12); toczone([(r-.02,2.13),(r-.02,2.145)],KL,Q['czern'],8,x,.12)
@mebel
def b_wentyl():   # ślimak wentylatora: kanciasta muszla z wylotem w górę, okrągły wlot, silnik z tyłu
    for s in (-1,1): bryla(s*.42-.06,s*.42+.06,0,.13,-.52,.58,KL,.02,.014,kolor=Q['czern'],n=1)
    bryla(-.54,.54,.11,.19,-.50,.56,KL,.05,.02,kolor=Q['szary3'],n=1)
    P=[(-.56,1.42),(-.56,.62),(-.42,.33),(-.18,.20),(.12,.20),(.36,.34),(.48,.58),(.48,.86),(.36,1.08),(.12,1.18),(.02,1.42)]; wprzod(P,-.26,.20,KL,Q['szalwia'],.03,40); bryla(-.62,.08,1.38,1.47,-.32,.26,KL,.04,.018,kolor=Q['szary2'],n=1); klocek(-.50,-.04,1.462,1.474,-.21,.15,KL,Q['czern'])
    tarcza(-.04,.69,-.255,[(.36,0),(.36,.05),(.31,.10),(.27,.10),(.25,.02),(0,.02)],KL,Q['krem']); tarcza(-.04,.69,-.255,[(.25,.01),(.25,.028),(0,.028)],KL,Q['czern'])
    for i in range(4): a=i*pi/2+.4; c,s=cos(a),sin(a); klocek(.03,.23,-.055,.055,-.312,-.294,KL,Q['szary1'],lambda p:(-.04+p[0]*c-p[1]*s,.69+p[0]*s+p[1]*c,p[2]+.25*p[1]))
    tarcza(-.04,.69,-.27,[(.07,0),(.07,.05),(.04,.075),(0,.075)],'metal')
    walec((-.04,.69,.18),(-.04,.69,.54),.19,KL,Q['niebieski'],8); walec((-.04,.69,.52),(-.04,.69,.585),.14,KL,Q['szary3'],8); bryla(-.17,.09,.17,.56,.24,.48,KL,.03,.01,kolor=Q['szary3'],n=1)
if __name__=='__main__': braki('B'); arkusz('B2',sam=5)
