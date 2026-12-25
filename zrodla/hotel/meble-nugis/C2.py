# część C2 świata Nugis: kuchnia główna, restauracja, sala balowa, klub, gry stolikowe, toalety, zaplecze i instalacje pięter
from baza2 import *
import W
# ---------- pomocnicze ----------
def kl(x0,x1,y0,y1,z0,z1,barwa,r=.05,f=None,**k): bryla(x0,x1,y0,y1,z0,z1,'kolory',r,f,kolor=K[barwa],**k)       # pękaty klocek w barwie z listy
def stal(x0,x1,y0,y1,z0,z1,r=.03,f=None,kol=None,**k): bryla(x0,x1,y0,y1,z0,z1,'metal',r,f,kolor=kol,**k)
def dr(x0,x1,y0,y1,z0,z1,r=.05,f=None,**k): bryla(x0,x1,y0,y1,z0,z1,'drewno',r,f,**k)
def os_z(x,y,z): return lambda p:(x+p[0],y+p[2],z-p[1])     # bryła toczona leżąca, wystaje w −z
def os_x(x,y,z): return lambda p:(x+p[1],y-p[0],z+p[2])     # bryła toczona wzdłuż x
def walec(x,z,r,y0,y1,mat='metal',kol=None,n=10,f=.012,r2=None):
    r2=r if r2 is None else r2; toczone([(r-f,y0),(r,y0+f),(r2,y1-f),(r2-f,y1)],mat,kol,n,x,z,kat=50)
def torus(M,r,g,mat='kolory',kol=None,n=8):
    n=min(n,8); V=[];F=[]
    for i in range(n):
        a=2*pi*(i+.5)/n
        for b in range(5): q=2*pi*b/5; R=r+cos(q)*g; V.append(M((cos(a)*R,sin(q)*g,sin(a)*R)))
    for i in range(n):
        for b in range(5): j=(i+1)%n; c=(b+1)%5; F.append([i*5+b,i*5+c,j*5+c,j*5+b])
    dodaj(V,F,mat,None,70,kol)
def koleczko(x,y,z,r,kol='bordo2',g=.016):     # pokrętło zaworu na osi −z: wieniec i jedna gruba poprzeczka
    torus(os_z(x,y,z),r,g,'kolory',K[kol],10); bryla(x-r,x+r,y-.014,y+.014,z-.012,z+.012,'kolory',.008,.006,kolor=K[kol],n=1); toczone([(.028,-.06),(.028,.012),(.018,.022)],'metal',None,8,mac=os_z(x,y,z))
def zegar(x,y,z,r=.09,a=60,barwa='biel'):      # duży zegar: rant, tarcza, wskazówka
    toczone([(r*.9,-.01),(r,.012),(r,.03),(r*.86,.038)],'metal',None,12,mac=os_z(x,y,z)); toczone([(r*.84,.030),(r*.82,.041),(0,.041)],'kolory',K[barwa],12,mac=os_z(x,y,z))
    c,s=cos(math.radians(a)),sin(math.radians(a)); P=[(-s*r*.10-c*r*.2,c*r*.10-s*r*.2),(c*r*.72,s*r*.72),(s*r*.10-c*r*.2,-c*r*.10-s*r*.2)]; V=[(x+u,y+v,z-q) for q in (.040,.050) for u,v in P]; dodaj(V,[[3,4,5],[0,3,5,2],[2,5,4,1],[1,4,3,0],[0,1,2]],'kolory',None,20,K['bordo'])
def kolka(px,pz,r=.055,kol='czern'):           # cztery kółka wózka
    for sx in (-1,1):
        for sz in (-1,1): toczone([(r,-.02),(r,.02)],'kolory',K[kol],8,mac=os_x(sx*px,r,sz*pz)); klocek(sx*px-.03,sx*px+.03,r*1.2,r*1.2+.06,sz*pz-.025,sz*pz+.025,'metal')
def gz(x,y,z,r=.024,mat='kolory',kol=39): toczone([(r*.6,-.004),(r,r*.7),(r*.7,r*1.3),(0,r*1.4)],mat,kol,7,x,z,y,kat=80)   # prosty uchwyt pokrywy
def talerz(x,y,z,r=.105,rant='niebieski'): toczone([(r*.55,0),(r,.018),(r*.96,.024),(r*.70,.014)],'kolory',K[rant],10,x,z,y,kat=70); toczone([(r*.72,.012),(r*.68,.022),(0,.022)],'kolory',K['blekit' if rant=='niebieski' else 'biel'],10,x,z,y)
def szklanka(x,y,z,r=.032,h=.10): toczone([(r*.8,0),(r,h),(r*.8,h),(r*.7,h*.55),(0,h*.55)],'szklo',None,6,x,z,y,kat=60)
def garnek(x,y,z,r=.13,h=.17,mat='metal',kol=None):
    toczone([(r*.95,0),(r,h),(r*1.07,h+.008),(r*.98,h+.03),(0,h+.055)],mat,kol,10,x,z,y); gz(x,y+h+.048,z,.026)
    for s in (-1,1): klocek(x+s*(r+.016)-.026,x+s*(r+.016)+.026,y+h*.66,y+h*.66+.03,z-.045,z+.045,'kolory',K['czern'])
def kopula(x,y,z,r=.15): toczone([(r*1.12,0),(r*1.14,.012),(r,.02)],'metal',None,12,x,z,y); toczone([(r,.018),(r*.96,r*.42),(r*.68,r*.80),(0,r)],'metal',None,12,x,z,y,kat=80); gz(x,y+r*.98,z,.026)
def butelka(x,y,z,kol='butelka',h=.30,r=.045): toczone([(r,0),(r,h*.52),(r*.36,h*.74),(r*.36,h),(0,h)],'kolory',K[kol],7,x,z,y,kat=65)
def lampka(x,y,z,h=.17): toczone([(.045,0),(.045,.014),(.016,.024),(.016,h*.5)],'metal',None,8,x,z,y); toczone([(.066,h*.42),(.036,h),(0,h)],'swiatlo',None,8,x,z,y)
def zlozone(x0,x1,y0,y1,z0,z1,barwa):          # złożona tkanina: 20 trójkątów, miękka
    f=min(.035,(y1-y0)*.34); q=lambda o:[(x1-o,z1-o),(x0+o,z1-o),(x0+o,z0+o),(x1-o,z0+o)]; loft([(y0,q(f)),((y0+y1)/2,q(0)),(y1,q(f))],'kolory',K[barwa],85)
def zlob(x0,x1,y0,y1,z,n,g=.034,mat='drewno',kol=None,mac=None):   # pionowe żłobki jak na ladzie w holu; same lico (w −z), brzegi chowają się pod blatem i cokołem
    X=[]; s=(x1-x0)/n
    for i in range(n): X+=[(x0+s*(i+.04),z),(x0+s*(i+.24),z-g),(x0+s*(i+.76),z-g),(x0+s*(i+.96),z)]
    V=[(x,y,q) for x,q in X for y in (y0,y1)]
    if mac: V=[mac(v) for v in V]
    dodaj(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(X)-1)],mat,None,30,kol)
def wanna(x0,x1,z0,z1,y0,y1,dno,mat='metal',kol=None,r=.06,g=.045,fd=.02):  # komora zlewu z grubym rantem
    w,d,cx,cz=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2; loft([(y,pierscien(w-o,d-o,max(.01,r-o*.5),2,cx,cz)) for y,o in ((y0,fd+.03),(y0+.05,fd),(y1-.09,fd),(y1-.07,0),(y1-.014,0),(y1,.014),(y1-.004,g),(dno+.05,g+.02),(dno,g+.06))],mat,kol,38)
def kran(x,y,z,h=.22,l=.17,zaw=True):          # gruba bateria: wylewka ku −z i dwa kurki
    rurka([(x,y-.01,z),(x,y+h*.8,z),(x,y+h,z-l*.35),(x,y+h*.92,z-l*.85),(x,y+h*.72,z-l)],[.024,.021,.02,.02,.02],n=7)
    if zaw:
        for s,c in ((-1,'bordo2'),(1,'niebieski')): toczone([(.016,-.01),(.016,.03),(.036,.035),(.034,.06),(0,.066)],'kolory',K[c],8,x+s*.12,z,y)
def prof(x,g,obr,mat='kolory',barwa=None,f=.03,mac=None):   # KORPUS z profilu bocznego [(z,y)…] wyciągnięty na szerokość g wokół x (pochylone fronty maszyn)
    P=obr if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(obr,obr[1:]+obr[:1]))>0 else obr[::-1]; m=lambda p:(x-p[2],p[1],p[0]); plyta(P,-g/2,g/2,mat,K[barwa] if barwa else None,f,(lambda p:mac(m(p))) if mac else m,38)
def tafla(x0,x1,y0,y1,z,g=.012,mat='szklo',kol=None,r=.04): w,h=(x1-x0)/2,(y1-y0)/2; loft([(q,pierscien(w-o,h-o,r,1 if r<.06 else 2,(x0+x1)/2,(y0+y1)/2)) for q,o in ((-.004,0),(g,.006))],mat,kol,40,lambda p:(p[0],p[2],z-p[1]),False)
def nogi4(w,d,h,g=.04,mat='metal',kol=None,y0=0): # proste, grube nogi stalowe na krążkach
    for sx in (-1,1):
        for sz in (-1,1): toczone([(g*.95,y0),(g*.75,y0+.04),(g*.75,y0+h)],mat,kol,7,sx*w,sz*d)
def blat(w,d,y=.75,g=.08,r=.14,mat='drewno',kol=None): bryla(-w/2,w/2,y-g,y,-d/2,d/2,mat,r,.026,kolor=kol)
def stol(w,d,h=.75,r=.14,g=.055,dd=.036,roz=.05):  # rodzina w_stol w dowolnym rozmiarze
    nogi(w/2-.12,d/2-.12,h-.07,g=g,d=dd,rozchyl=roz); bryla(-w/2+.11,w/2-.11,h-.15,h-.07,-d/2+.11,d/2-.11,'drewno',.05,.01); blat(w,d,h,r=r)
def obrus(w,d,y,dl=.17,kol='biel',r=.13):      # gruby obrus: rogi opadają niżej i lekko się rozchylają
    a,b=w/2,d/2
    def M(p):
        if p[1]>y-dl*.8: return p
        k=max(0,min(abs(p[0])/a,abs(p[2])/b)-.35)/.65; return (p[0]*(1+.035*k),p[1]-.075*k,p[2]*(1+.035*k))
    loft([(q,pierscien(a+o,b+o,r,2)) for q,o in ((y-dl,.022),(y-dl*.45,.004),(y-.012,0),(y+.006,-.022))],'kolory',K[kol],60,M)
def korpus(w,h,d,Y,g=.07,cok=True):            # drewniany regał z rodziny w_regal
    for s in (-1,1): dr(s*(w/2-.045)-.035,s*(w/2-.045)+.035,0,h-.04,-d/2+.01,d/2-.01,.03,.012)
    dr(-w/2,w/2,h-.07,h,-d/2,d/2,.05,.024); klocek(-w/2+.05,w/2-.05,.05,h-.05,d/2-.05,d/2-.02,'drewno')
    if cok: klocek(-w/2+.05,w/2-.05,0,.10,-d/2+.04,-d/2+.07,'listwa')
    for y in Y: klocek(-w/2+.06,w/2-.06,y-.05,y,-d/2+.02,d/2-.04,'drewno')
def regal_st(w,h,d,Y):                         # stalowy regał: cztery grube słupki i pełne półki
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.034,0),(.034,h-.01),(.022,h)],'metal',None,7,sx*(w/2-.035),sz*(d/2-.035))
    for y in Y: stal(-w/2+.01,w/2-.01,y-.045,y,-d/2+.015,d/2-.015,.03,.012,n=1)
def cokol(x0,x1,z0,z1,h=.08,kol='bordo'): kl(x0,x1,0,h+.01,z0,z1,kol,.03,.004)

# ================= KUCHNIA GŁÓWNA =================
@mebel
def c_trzon():  # duża kuchnia na środek wyspy: cztery wielkie palniki, piekarnik, pięć gałek
    kl(-.42,.42,0,.09,-.38,.40,'czern',.04,.004); kl(-.45,.45,.08,.88,-.42,.44,'biel',.07,.03,pek=.008); stal(-.455,.455,.84,.90,-.43,.445,.07,.02)
    front(-.36,.36,.15,.60,-.425,'kolory',.03,.06,K['biel']); tafla(-.22,.22,.21,.42,-.450,r=.04); uchwyt(0,.53,-.447,.52,.02)
    for i in range(5): galka(-.32+i*.16,.72,-.423,.042,'kolory',K['bordo'] if i!=2 else K['czern'])
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.155,0),(.155,.022),(.12,.034),(.05,.024),(0,.024)],'kolory',K['czern'],12,sx*.21,.01+sz*.21,.892)
@wisi
@mebel
def c_okap():   # okap nad wyspą: gruby rant, jeden wielki kaptur, kanał z kołnierzem do stropu
    R=lambda w,d,r: pierscien(w,d,r,2); loft([(.10,R(1.80,.92,.10)),(.02,R(1.84,.96,.12)),(0,R(1.88,1.0,.14)),(0.02,R(1.98,1.08,.18)),(.20,R(1.98,1.08,.18)),(.23,R(1.94,1.04,.17)),(.62,R(1.18,.60,.15)),(.82,R(.62,.42,.12)),(.86,R(.52,.36,.10))],'metal',None,38)
    stal(-.44,.44,.82,1.26,-.32,.32,.08,.01); stal(-.52,.52,1.22,1.30,-.39,.39,.08,.02,41)
    for x in (-1.1,0,1.1): bryla(x-.36,x+.36,.05,.11,-.14,.14,'swiatlo',.06,.02)
    for s in (-1,1): kl(-1.70,1.70,.085,.145,s*1.08-.022,s*1.08+.022,'bordo',.02,.012,n=1)
@mebel
def c_kociol(): # kocioł warzelny: wielki garnek na nogach, pokrywa z pałąkiem, zegar i kran spustowy
    for i in range(4): a=pi/4+i*pi/2; noga(cos(a)*.26,sin(a)*.26,.24,'metal',.05,.045,.03,41)
    toczone([(.26,.16),(.36,.20),(.405,.30),(.415,.55),(.405,.80),(.43,.81),(.43,.86),(.40,.875)],'metal',None,14)
    toczone([(.418,.49),(.424,.50),(.424,.58),(.418,.59)],'kolory',K['bordo'],14)
    toczone([(.40,.862),(.38,.93),(.22,1.00),(0,1.02)],'kolory',K['biel'],14,kat=80); rurka([(-.10,.99,0),(-.09,1.09,0),(.09,1.09,0),(.10,.99,0)],.02,'kolory',K['czern'],6)
    zegar(0,.70,-.395,.085,120); rurka([(0,.33,-.36),(0,.33,-.46),(0,.27,-.47)],[.035,.035,.03],n=8); koleczko(0,.40,-.455,.05,'bordo2',.013); rurka([(0,.33,-.44),(0,.40,-.44)],.014,n=6)
    for s in (-1,1): rurka([(s*.39,.62,-.08),(s*.455,.62,-.07),(s*.455,.62,.07),(s*.39,.62,.08)],.02,'kolory',K['czern'],6)
@mebel
def c_stol_metal():  # stalowy stół z półką i dwoma garnkami
    nogi4(.72,.27,.84,.05); stal(-.74,.74,.24,.30,-.29,.29,.05,.02); stal(-.80,.80,.81,.89,-.35,.35,.09,.026)
    garnek(-.34,.30,0,.18,.24); garnek(.12,.30,.02,.14,.18,'kolory',K['cegla']); kl(.36,.66,.29,.40,-.20,.20,'krem',.04,.02)
@mebel
def c_stol_roboczy():  # gruby drewniany blat, półka z misą, deska z wałkiem
    nogi(.68,.24,.80,g=.06,d=.046,rozchyl=.04); dr(-.66,.66,.24,.30,-.24,.24,.05,.02); blat(1.6,.7,.88,.09,.10)
    toczone([(.10,0),(.20,.13),(.215,.13),(.215,.155),(.19,.155),(.10,.05),(0,.05)],'kolory',K['krem'],12,-.32,0,.295); kl(.10,.50,.29,.44,-.18,.18,'piasek2',.03,.02)
    toczone([(.02,-.24),(.028,-.23),(.028,-.16),(.045,-.15),(.045,.15),(.028,.16),(.028,.23),(.02,.24)],'kolory',K['krem'],8,mac=lambda p:os_x(0,.923,0)(p)) 
@mebel
def c_zlew_kuchenny():  # dwie duże komory w jednym zlewie, wysoki fartuch, bateria
    nogi4(.72,.26,.62,.05); 
    for s in (-1,1): wanna(min(s*.005,s*.80),max(s*.005,s*.80),-.35,.27,.56,.90,.63,r=.08,g=.05)
    stal(-.80,.80,.80,1.22,.25,.34,.05,.025); kran(0,.90,.215,.28,.22); stal(-.70,.70,.19,.25,-.28,.28,.05,.02); kl(-.52,-.12,.24,.42,-.18,.18,'niebieski',.05,.03,zw=-.10); garnek(.32,.25,0,.17,.2)
@mebel
def c_regal_metal():  # stalowy regał z wielkimi garnkami
    regal_st(1.2,1.9,.46,(.20,.72,1.24,1.80))
    garnek(-.33,.20,0,.18,.26); garnek(.10,.20,0,.16,.20,'kolory',K['cegla']); kl(.30,.55,.195,.46,-.17,.17,'piasek2',.03,.02)
    garnek(-.36,.72,0,.15,.17,'kolory',K['krem']); garnek(.33,.72,0,.18,.23); 
    for i in range(3): toczone([(.10,0),(.17,.05),(.16,.055)],'kolory',K['biel'],10,-.02,0,.72+i*.045)
    kl(-.53,-.12,1.235,1.46,-.17,.17,'cegla',.04,.02); garnek(.17,1.24,0,.16,.19)
@mebel
def c_wydawka():  # lada wydawcza: biała szafka, blat, na dwóch słupach półka z lampami, trzy talerze pod kopułami
    cokol(-.84,.84,-.28,.30,.08,'czern'); kl(-.88,.88,.08,.82,-.32,.33,'biel',.06,.02,pek=.006); stal(-.90,.90,.80,.88,-.35,.35,.08,.024)
    for s in (-1,1): front(min(s*.03,s*.80),max(s*.03,s*.80),.17,.72,-.325,'kolory',.026,.05,K['biel']); uchwyt(s*.12,.45,-.348,.24,.018,pion=True); walec(s*.82,.24,.032,.86,1.44,'metal',None,8)
    stal(-.90,.90,1.40,1.48,-.26,.33,.08,.024); bryla(-.74,.74,1.365,1.41,-.12,.12,'swiatlo',.05,.015)
    for x in (-.52,0,.52): kopula(x,.878,-.02,.165)
@mebel
def c_zmywarka():  # kapturowa: biały pękaty kaptur, wielki pałąk, zegar
    cokol(-.32,.32,-.30,.32,.08,'czern'); kl(-.355,.355,.08,.80,-.345,.36,'biel',.08,.03,pek=.006); stal(-.375,.375,.79,.87,-.375,.375,.08,.024)
    prof(0,.67,[(-.32,.88),(-.33,1.18),(-.20,1.44),(-.08,1.50),(.20,1.50),(.30,1.40),(.30,.88)],'kolory','biel',.06); stal(-.30,.30,.86,.90,-.29,.27,.10,.01); stal(-.10,.10,.86,1.58,.28,.37,.03,.02)
    rurka([(-.32,1.20,.10),(-.385,1.18,.0),(-.385,1.04,-.36),(-.33,1.03,-.40),(.33,1.03,-.40),(.385,1.04,-.36),(.385,1.18,.0),(.32,1.20,.10)],.022,n=7)
    zegar(-.16,.62,-.352,.08,140); galka(.06,.62,-.350,.04,'kolory',K['bordo']); galka(.21,.62,-.350,.04,'kolory',K['niebieski']); front(-.27,.27,.15,.46,-.349,'kolory',.02,.05,K['biel'])
@mebel
def c_wozek_kelnerski():  # dwie drewniane tace w stalowej ramie, kopuła, czajnik i filiżanki
    kolka(.36,.19)
    for s in (-1,1): rurka([(s*.36,.10,-.19),(s*.40,.80,-.19),(s*.42,.90,-.14),(s*.42,.90,.14),(s*.40,.80,.19),(s*.36,.10,.19)],.02,n=7)
    dr(-.43,.43,.27,.33,-.24,.24,.07,.02); dr(-.43,.43,.66,.72,-.24,.24,.07,.02)
    kopula(-.17,.72,0,.15); toczone([(.06,0),(.095,.05),(.09,.11),(.055,.155),(0,.17)],'kolory',K['krem'],10,.17,.03,.72,kat=80); galka(.17,.885,.03,.02,'kolory',K['bordo'],os_='y'); rurka([(.10,.77,.0),(.05,.80,-.03),(.03,.85,-.04)],[.024,.018,.014],'kolory',K['krem'],6); rurka([(.24,.85,.05),(.30,.83,.06),(.24,.75,.05)],.012,'kolory',K['krem'],5)
    for i in range(3): toczone([(.09,0),(.15,.03),(.145,.036)],'kolory',K['biel'],10,-.18,0,.33+i*.032)
    zlozone(.06,.32,.33,.43,-.15,.15,'cegla'); zlozone(.06,.32,.42,.50,-.15,.15,'biel')
@mebel
def c_regal_win():  # cztery półki, na każdej trzy wielkie leżące butelki
    korpus(1.2,1.9,.42,(.12,.55,.98,1.41)); B=('granat','bordo','piasek2')
    for r,y in enumerate((.12,.55,.98,1.41)):
        klocek(-.53,.53,y-.005,y+.055,-.12,-.07,'drewno')
        for i in range(3):
            x=-.33+i*.33; M=lambda p,x=x,y=y:os_z(x,y+.135,.14)(p); toczone([(.088,0),(.092,.17),(.036,.25),(.036,.30)],'kolory',K[B[(i+r)%3]],8,mac=M,kat=65); toczone([(.041,.285),(.041,.332),(0,.332)],'kolory',K['krem'],6,mac=M)
@mebel
def c_beczka():  # pękata beczka z trzema obręczami i drewnianym kranem
    P=lambda y:.235+.075*(1-((y-.47)/.47)**2); toczone([(.20,0),(P(0),.0),(P(.16),.16),(P(.47),.47),(P(.78),.78),(P(.94),.94),(.205,.94),(.20,.90),(0,.90)],'drewno',None,14,kat=55)
    for a in (.07,.30,.60,.83): toczone([(P(a)-.004,a-.003),(P(a)+.012,a),(P(a+.055)+.012,a+.055),(P(a+.055)-.004,a+.058)],'metal',42,14)
    toczone([(.05,-.05),(.05,.02),(.028,.03),(.028,.085),(0,.085)],'metal',None,8,mac=os_z(0,.215,-.285)); walec(0,-.335,.024,.17,.30,'metal',None,7,.005); kl(-.045,.045,.29,.325,-.35,-.32,'bordo',.012,.008,n=1)
@mebel
def c_regal_naczyn():  # kredens: stosy wielkich talerzy, misy, rząd kubków, na dole drzwiczki
    korpus(1.2,1.9,.45,(.62,1.05,1.46)); klocek(-.54,.54,.08,.60,-.17,.18,'drewno')
    for s in (-1,1): front(min(s*.014,s*.53),max(s*.014,s*.53),.13,.60,-.17,g=.03,r=.05); galka(s*.09,.40,-.196,.034,'listwa')
    for x,n,k in ((-.33,3,'biel'),(.04,3,'niebieski')):
        for i in range(n): toczone([(.10,0),(.165,.042)],'kolory',K[k],8,x,0,.62+i*.045)
    toczone([(.07,0),(.13,.08),(.14,.16),(.12,.16),(.10,.07),(0,.07)],'kolory',K['cegla'],10,.36,0,.62)
    for i in range(4): toczone([(.055,0),(.07,.13),(.055,.13),(.05,.03),(0,.03)],'kolory',K[('krem','cegla','krem','niebieski')[i]],8,-.38+i*.25,-.02,1.05); rurka([(-.32+i*.25,1.15,-.02),(-.275+i*.25,1.13,-.02),(-.32+i*.25,1.08,-.02)],.012,'kolory',K[('krem','cegla','krem','niebieski')[i]],5)
    toczone([(.08,0),(.12,.10),(.10,.20),(.05,.26),(.06,.30),(0,.30)],'kolory',K['blekit'],10,-.32,0,1.46,kat=80); garnek(.22,1.46,0,.16,.17,'kolory',K['krem'])
@mebel
def c_piec_cukierniczy():  # trzy komory jedna nad drugą, trzy gałki, na dachu komin
    nogi4(.38,.32,.20,.06,kol=42); kl(-.46,.46,.17,1.62,-.38,.42,'biel',.08,.04,pek=.006); stal(-.13,.13,1.60,1.70,.06,.32,.05,.02,41)
    for i in range(3): y=.24+i*.45; front(-.40,.22,y,y+.40,-.383,'kolory',.03,.06,K['biel']); tafla(-.30,.12,y+.06,y+.22,-.408,r=.04); uchwyt(-.09,y+.315,-.405,.42,.02); galka(.335,y+.20,-.383,.05,'kolory',K[('bordo','bordo','bordo')[i]])
@mebel
def c_mikser():  # wielki mikser: stopa, kolumna, pękata głowica, stalowa dzieża
    kl(-.25,.25,0,.10,-.32,.30,'biel',.09,.03); prof(0,.24,[(.03,.08),(.10,.40),(.08,.90),(.29,.90),(.30,.08)],'kolory','biel',.04); prof(0,.31,[(-.27,.84),(-.29,.98),(-.20,1.09),(.0,1.14),(.20,1.12),(.32,.98),(.31,.80),(-.10,.80)],'kolory','biel',.055)
    toczone([(.10,0),(.12,.02),(.12,.05),(.08,.06),(.17,.14),(.205,.30),(.205,.40),(.225,.405),(.225,.43),(.19,.43),(.18,.30),(0,.26)],'metal',None,12,0,-.115,.095)
    walec(0,-.115,.055,.72,.84,'metal',None,8); rurka([(0,.74,-.115),(0,.42,-.115)],.03,n=6)
    galka(.0,.955,-.272,.05,'kolory',K['bordo']); toczone([(.045,0),(.05,.02),(.02,.03),(.02,.10),(.04,.11),(.04,.15),(0,.155)],'kolory',K['czern'],8,mac=os_x(.13,.72,.20))
@mebel
def c_worki():  # dwa pełne worki stoją, trzeci leży z przodu
    def worek(M,k,w='cegla'): toczone([(.16,0),(.205,.05),(.215,.20),(.19,.36),(.10,.44),(.055,.47),(.11,.545),(.0,.53)],'kolory',K[k],10,kat=48,mac=M); toczone([(.062,.452),(.07,.465),(.07,.49),(.062,.50)],'kolory',K[w],8,mac=M)
    worek(lambda p:(p[0]*1.05-.21,p[1]*1.08,p[2]*.92+.13),'piasek'); worek(lambda p:(p[0]*1.05+.23,p[1]*1.02,p[2]*.92+.12),'piasek2')
    worek(lambda p:(p[1]*1.15-.28,.158-p[0]*.77,p[2]*.72-.19),'piasek')
jak('c_kuchenka','w_kuchenka',sk=(1,.96,.98))
@mebel
def c_waga():  # waga magazynowa: gruba platforma, kolumna i jedna wielka tarcza
    kl(-.29,.29,0,.12,-.37,.30,'szalwia',.06,.025); stal(-.25,.25,.11,.145,-.33,.13,.05,.014); prof(0,.15,[(.12,.10),(.17,.80),(.29,.80),(.30,.10)],'kolory','szalwia',.03)
    toczone([(.19,-.07),(.22,-.05),(.22,.05),(.20,.065)],'kolory',K['szalwia'],14,mac=os_z(0,.95,.23)); zegar(0,.95,.172,.19,70)
@mebel
def c_chlodnia():  # komora chłodnicza: wielka lodówka, w którą się wchodzi; gruby rant, drzwi z dźwignią, agregat na dachu
    cokol(-1.10,1.10,-1.00,1.10,.08,'szary3'); kl(-1.14,1.14,.08,2.08,-1.00,1.14,'biel',.16,.07)
    fr=lambda p:(p[0],p[2],-1.00-p[1]); loft([(q,pierscien(.56-o,.95-o,.12,2,-.12,1.05)) for q,o in ((-.02,0),(.03,0),(.05,.02))],'metal',None,50,fr,False)
    loft([(q,pierscien(.49-o,.88-o,.10,2,-.12,1.05)) for q,o in ((0,0),(.10,0),(.125,.03))],'kolory',K['krem'],60,fr,False)
    for y in (.45,1.62): kl(-.70,-.28,y,y+.10,-1.155,-1.0,'szary2',.03,.02)
    stal(.20,.32,.96,1.18,-1.16,-1.11,.03,.015,41); rurka([(.26,1.12,-1.14),(.26,1.12,-1.21),(.24,.84,-1.21)],[.03,.03,.024],n=7); zegar(.74,1.45,-1.002,.14,200)
    prof(-.10,.90,[(-.12,2.05),(-.08,2.28),(.02,2.35),(.60,2.35),(.72,2.25),(.72,2.05)],'kolory','krem',.04)
    for i in range(3): kl(-.43,.23,2.11+i*.055,2.137+i*.055,-.128+i*.010,-.06,'szary3',.01,.008,n=1)
@mebel
def c_winda_kuchenna():  # wieża małej windy: uchylone okienko z daniem pod kopułą, dwa przyciski, u góry wskaźnik pięter
    kl(-.75,.75,.0,3.3,-.44,.525,'krem',.08,.03); kl(-.76,.76,0,.10,-.45,.535,'bordo',.08,.01)
    fr=lambda p:(p[0],p[2],-.44-p[1]); loft([(q,pierscien(.55-o,.62-o,.07,2,0,1.45)) for q,o in ((-.02,0),(.04,0),(.055,.02))],'metal',None,50,fr,False); tafla(-.45,.45,.95,1.96,-.494,.006,'kolory',K['szary3'],.05)
    stal(-.44,.44,1.44,1.95,-.535,-.49,.03,.015); uchwyt(0,1.53,-.53,.34,.02); stal(-.56,.56,.84,.92,-.565,-.43,.04,.02)
    toczone([(.17,0),(.17,.02),(.15,.03),(.145,.10),(.10,.17),(0,.20)],'metal',41,10,0,-.495,.918,kat=80,splaszcz=.42); galka(0,1.115,-.495,.026,'kolory',K['czern'],os_='y')
    stal(.60,.72,1.28,1.60,-.465,-.43,.03,.012); galka(.66,1.52,-.462,.036,'kolory',K['krem']); galka(.66,1.37,-.462,.036,'kolory',K['bordo2'])
    n=8; P=[(cos(pi*i/n)*.34,2.52+sin(pi*i/n)*.34) for i in range(n+1)]; plyta(P,.42,.475,'metal',None,.012); plyta([(x*.84,2.535+(y-2.52)*.84) for x,y in P],.46,.482,'kolory',K['biel'],.006); 
    dodaj([(.03,2.55,-.482),(-.03,2.55,-.482),(-.16,2.76,-.482),(.03,2.55,-.494),(-.03,2.55,-.494),(-.16,2.76,-.494)],[[3,4,5],[0,3,5,2],[2,5,4,1],[1,4,3,0]],'kolory',None,20,K['bordo'])

# ================= STOŁY: jedna rodzina ze wzorcem w_stol =================
@mebel
def c_stol4(): stol(.9,.9)
@mebel
def c_stol_nakryty():
    stol(.84,.84,.74,r=.13); obrus(.90,.90,.755)
    for i in range(4): a=i*pi/2; c,q=cos(a),sin(a); talerz(q*.27,.76,-c*.27); szklanka(q*.27+c*.155-q*.05,.76,-c*.27+q*.155+c*.05)
    lampka(0,.76,0)
@mebel
def c_stol2():
    nogi(.21,.21,.67,g=.05,d=.034,rozchyl=.05); blat(.64,.64,.74,r=.11); obrus(.70,.70,.755,.15,r=.11)
    for s in (-1,1): talerz(s*.03,.76,s*.20,.10); szklanka(-s*.16,.76,s*.17)
    toczone([(.03,0),(.045,.04),(.02,.09),(.026,.11),(0,.105)],'kolory',K['niebieski'],8,.20,.02,.76,kat=80); toczone([(0,.10),(.036,.13),(.03,.165),(0,.175)],'kolory',K['musztarda'],7,.20,.02,.76,kat=80)
@mebel
def c_stol_okragly():   # wielki okrągły stół bankietowy: obrus w miękkich fałdach
    for i in range(5): a=i*2*pi/5+.3; noga(cos(a)*.44,sin(a)*.44,.70,g=.055,d=.036,rozchyl=.05)
    n=16; q=lambda r,k=0:[(cos(2*pi*i/n)*(r if i%2 else r*.924+k),sin(2*pi*i/n)*(r if i%2 else r*.924+k)) for i in range(n)]   # ośmiokąt, a między rogami fałda
    loft([(.50,q(.755,.075)),(.62,q(.745,.03)),(.735,q(.75)),(.757,q(.73))],'kolory',K['biel'],50)
    for i in range(6): a=i*pi/3; c,s=cos(a),sin(a); talerz(s*.51,.757,-c*.51,.125); szklanka(s*.42+c*.19,.757,-c*.42+s*.19,.036,.115)
    toczone([(.13,0),(.14,.016),(0,.018)],'metal',None,12,0,0,.755); lampka(0,.77,0,.18)
@mebel
def c_stol_jadalny():   # długi stół: bieżnik, sześć talerzy, waza na środku i dwie lampki
    stol(2.2,1.0); zlozone(-1.02,1.02,.744,.762,-.17,.17,'cegla')
    for x in (-.68,0,.68):
        for s in (-1,1): talerz(x,.75,s*.33,.125); szklanka(x+.19,.75,s*.27)
    toczone([(.07,0),(.13,.05),(.135,.09),(.10,.13),(0,.145)],'kolory',K['krem'],12,0,0,.76,kat=80); gz(0,.90,0,.022,kol=K['niebieski']); [lampka(s*.52,.76,0,.165) for s in (-1,1)]
def karta(x,z,a,y=.755,kol='bordo2'): M=obrot_y(a,x,y,z); V=[M((u*.045,h,w*.062)) for h in (0,.006) for u,w in ((-1,-1),(1,-1),(1,1),(-1,1))]; dodaj(V,[[7,6,5,4]]+[[i,4+i,4+(i+1)%4,(i+1)%4] for i in range(4)],'kolory',None,20,K[kol])
@mebel
def c_stol_karciany():  # stół z suknem, cztery ręce kart i jedna talia
    stol(.9,.9); kl(-.34,.34,.735,.757,-.34,.34,'szalwia2',.10,.008)
    for i in range(4):
        a=i*90; c,s=cos(math.radians(a)),sin(math.radians(a))
        for j in (-1,0,1): karta(s*(-.27)+c*j*.085,c*(-.27)-s*j*.085,a-j*14,.757+.003*(j+1),'biel' if i==0 else 'niebieski')
    zlozone(-.05,.05,.755,.80,-.065,.065,'niebieski'); karta(.13,0,10,.757,'biel')
@mebel
def c_stol_szachowy():  # wielka szachownica i kilka dużych figur
    nogi(.22,.22,.68,g=.055,d=.036,rozchyl=.05); dr(-.25,.25,.60,.68,-.25,.25,.05,.01); blat(.7,.7,r=.11)
    kl(-.27,.27,.735,.765,-.27,.27,'krem',.02,.008,n=1); c=.0625; V=[];F=[]
    for i in range(8):
        for j in range(8):
            if (i+j)%2: k=len(V); x,z=-.25+i*c,-.25+j*c; V+=[(x,.767,z),(x,.767,z+c),(x+c,.767,z+c),(x+c,.767,z)]; F.append([k,k+1,k+2,k+3])
    dodaj(V,F,'drewno',None,20)
    def fig(i,j,k,h,t): toczone([(.026,0),(.024,h*.18),(.012,h*.34),(.013,h*.66),(.021,h*.78),(t,h)]+([(0,h)] if t else []),'kolory',K[k],7,-.25+(i+.5)*c,-.25+(j+.5)*c,.766,kat=70)
    for i,j,k,h,t in ((1,1,'biel',.09,0),(3,2,'biel',.09,0),(6,1,'biel',.09,0),(4,0,'biel',.145,.014),(2,0,'biel',.12,.022),(2,4,'granat',.09,0),(5,5,'granat',.09,0),(6,6,'granat',.09,0),(3,7,'granat',.145,.014),(7,7,'granat',.12,.022)): fig(i,j,k,h,t)
@mebel
def c_stol_narad():     # długi stół o zaokrąglonych końcach, trzy grube podpory, granatowe podkładki, karafka
    for x in (-1.15,0,1.15): dr(x-.13,x+.13,.07,.68,-.26,.26,.07,.01); bryla(x-.17,x+.17,0,.09,-.34,.34,'listwa',.05,.012)
    dr(-1.45,1.45,.58,.66,-.09,.09,.03,.01,n=1)
    P=lambda o:[(x*(1.8-o)/1.8,z*(.6-o)/.6) for x,z in ((1.8,-.22),(1.8,.22),(1.68,.42),(1.3,.56),(0,.58),(-1.3,.56),(-1.68,.42),(-1.8,.22),(-1.8,-.22),(-1.68,-.42),(-1.3,-.56),(0,-.58),(1.3,-.56),(1.68,-.42))]; loft([(.66,P(.03)),(.69,P(0)),(.725,P(0)),(.75,P(.03))],'drewno',None,40)
    for x in (-1.0,-.33,.33,1.0):
        for s in (-1,1): klocek(x-.19,x+.19,.744,.760,s*.38-.12,s*.38+.12,'kolory',K['granat'])
    for x in (-1.0,.33): kl(x-.09,x+.09,.758,.768,-.47,-.31,'biel',.01,.003,n=1)
    for x in (-.33,1.0): kl(x-.09,x+.09,.758,.768,.31,.47,'biel',.01,.003,n=1)
    kl(-.22,.22,.745,.765,-.10,.10,'biel',.05,.006); toczone([(.07,0),(.07,.045),(.03,.075),(.045,.095),(0,.09)],'szklo',None,8,0,0,.75); szklanka(.14,.76,.02,.036,.075); szklanka(-.14,.76,-.02,.036,.075)
@mebel
def c_stol_wysoki():    # stolik do stania: gruby krążek na jednej nodze
    toczone([(.25,0),(.26,.03),(.10,.07),(.045,.12),(.04,1.0),(.10,1.035)],'drewno',None,12); toczone([(.28,1.02),(.31,1.045),(.31,1.08),(.285,1.10),(0,1.10)],'drewno',None,14); torus(lambda p:(p[0],.32+p[1],p[2]),.155,.016,'metal',None,12); [rurka([(-cos(a)*.155,.32,-sin(a)*.155),(cos(a)*.155,.32,sin(a)*.155)],.012,n=5) for a in (.5,.5+pi/2)]
@mebel
def c_stoliczek(): nogi(.14,.14,.44,g=.044,d=.03,rozchyl=.07); blat(.5,.5,.5,.08,.11); dr(-.16,.16,.19,.225,-.16,.16,.07,.012)
@mebel
def c_stolik_dz():      # niski stolik: gruby niebieski blat, trzy klocki i kartka
    nogi(.31,.31,.42,g=.06,d=.046,rozchyl=.05); blat(.9,.9,.48,.09,.18,'kolory',K['blekit'])
    kl(.05,.15,.475,.575,-.02,.08,'cegla',.016,.012,n=1); kl(.19,.29,.475,.575,-.06,.04,'musztarda',.016,.012,n=1); kl(-.10,0,.475,.545,.10,.20,'granat',.016,.012,n=1)
    M=obrot_y(14,-.16,0,-.16); kl(-.15,.15,.476,.488,-.10,.10,'biel',.01,.003,n=1,mac=M); toczone([(.05,.487),(.05,.492),(0,.492)],'kolory',K['cegla2'],8,-.16,-.16); toczone([(.012,-.07),(.016,-.06),(.016,.05),(0,.08)],'kolory',K['granat'],6,mac=os_x(.02,.494,-.24))
@mebel
def c_krzeselko():      # małe krzesło: te same części co w_krzeslo, tylko grubsze i niższe
    for s in (-1,1): noga(s*.10,-.10,.27,g=.034,d=.027,rozchyl=.025); rurka([(s*.125,0,.15),(s*.115,.28,.115),(s*.105,.47,.15)],[.027,.034,.026],'drewno',n=7)
    kl(-.16,.16,.245,.315,-.16,.145,'musztarda',.06,.022); plyta([(-.125,.39),(.125,.39),(.16,.50),(.12,.58),(-.12,.58),(-.16,.50)],-.17,-.115,'kolory',K['musztarda'],.018,lambda p:(p[0],p[1],p[2]+.16*(p[1]-.40)))
@mebel
def c_stol_plast():     # stół do malowania: jasny blat, dwa wielkie obrazki, słój z pędzlami, farby
    nogi(.86,.36,.68,g=.055,d=.038,rozchyl=.05); dr(-.86,.86,.59,.67,-.36,.36,.05,.01); blat(2.0,1.0,.75,.085,.12,'kolory',K['krem'])
    for x,z,a,q in ((-.55,-.12,8,0),(.40,-.20,-10,1)):
        M=obrot_y(a,x,.748,z); kl(-.27,.27,0,.012,-.19,.19,'biel',.01,.004,n=1,mac=M)
        for u,w,r,k in (((-.10,.06,.085,'musztarda'),(.08,-.05,.10,'niebieski')) if q else ((-.05,.03,.11,'cegla2'),(.14,-.08,.06,'granat'))): toczone([(r,.010),(r,.016),(0,.016)],'kolory',K[k],9,mac=lambda p,u=u,w=w:M((p[0]+u,p[1],p[2]+w)))
    toczone([(.065,0),(.075,.085),(.06,.085),(.055,.04),(0,.04)],'kolory',K['blekit'],9,-.05,.24,.748)
    for i,k in enumerate(('cegla','musztarda','granat')): a=i*2.1; c,s=cos(a),sin(a); rurka([(-.05,.78,.24),(-.05+c*.05,.885,.24+s*.05)],.012,'kolory',K['miod'],5); toczone([(.014,0),(.022,.03),(0,.075)],'kolory',K[k],6,-.05+c*.051,.24+s*.051,.875)
    kl(.42,.88,.748,.785,.18,.36,'biel',.03,.012); [toczone([(.05,.78),(.05,.795),(0,.795)],'kolory',K[k],9,.51+i*.14,.27) for i,k in enumerate(('cegla','musztarda','niebieski'))]
@mebel
def c_bufet():          # szwedzki stół: żłobkowana lada, bordowy blat, półka z grubego szkła nad daniami
    bryla(-.88,.88,0,.10,-.38,.38,'listwa',.05,.004); dr(-.90,.90,.08,.84,-.40,.40,.03,.004,n=1); zlob(-.90,.90,.10,.82,-.398,12); zlob(-.90,.90,.10,.82,-.398,12,mac=obrot_y(180)); bryla(-.95,.95,.82,.90,-.45,.45,'listwa',.10,.024)
    for s in (-1,1): walec(s*.80,0,.03,.88,1.28,'metal',None,8)
    bryla(-.90,.90,1.27,1.32,-.24,.24,'szklo',.08,.016)
    kopula(-.52,.898,0,.20); kopula(.52,.898,0,.20) 
    toczone([(.12,0),(.24,.09),(.225,.10),(0,.085)],'kolory',K['krem'],12,0,-.02,.898,kat=70)
    for i in range(5): a=i*2*pi/5; r=.11 if i<4 else 0; x,z=(cos(i*pi/2)*.10,sin(i*pi/2)*.10) if i<4 else (0,0); toczone([(0,-.055),(.058,-.02),(.055,.035),(0,.06)],'kolory',K[('musztarda','cegla2')[i%2]],7,x,z-.02,1.02+(.05 if i==4 else 0),kat=80)
@mebel
def c_pomocnik():       # szafka kelnerska: komoda na nogach, a na niej talerze, serwety i dzbanek
    nogi(.46,.15,.18,g=.05,d=.034,rozchyl=.04); dr(-.57,.57,.14,.74,-.215,.225,.06,.03,pek=.01); dr(-.60,.60,.72,.80,-.25,.25,.08,.024)
    for s in (-1,1): front(min(s*.02,s*.53),max(s*.02,s*.53),.20,.52,-.223); galka(s*.10,.38,-.243,.03); front(min(s*.02,s*.53),max(s*.02,s*.53),.55,.70,-.223); galka(s*.275,.625,-.243,.03)
    for i in range(4): toczone([(.09,0),(.15,.03),(.143,.037)],'kolory',K['biel'],10,-.38,0,.80+i*.03)
    zlozone(-.13,.13,.798,.86,-.11,.11,'cegla'); zlozone(-.13,.13,.85,.91,-.11,.11,'biel'); toczone([(.06,0),(.08,.06),(.05,.14),(.062,.19),(0,.18)],'kolory',K['niebieski'],10,.38,0,.798,kat=80); rurka([(.43,.96,0),(.49,.93,0),(.45,.84,0)],.014,'kolory',K['niebieski'],6)
jak('c_komoda','w_komoda',sk=(1.09,1.09,1.12))
jak('c_krzeslo','w_krzeslo')
@mebel
def c_hoker():          # wysoki stołek barowy z niskim oparciem i podnóżkiem
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*.11,.68,sz*.11),(sx*.175,0,sz*.175)],[.032,.025],'drewno',n=7)
    P=.148; [rurka([(a*P,.26,b*P),(c*P,.26,d*P)],.015,n=6) for a,b,c,d in ((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
    dr(-.15,.15,.64,.69,-.15,.15,.05,.012); poduszka(-.195,.195,.68,.765,-.195,.18,r=.09,puch=.02); plyta([(-.17,.74),(.17,.74),(.19,.84),(.14,.92),(-.14,.92),(-.19,.84)],-.20,-.125,'obicie',f=.028,mac=pochyl(.15,.74),kat=60)
jak('c_sofa','w_kanapa')
@mebel
def c_fotel_biurowy():  # pięcioramienna podstawa, gruba kolumna, pękate siedzisko i oparcie
    for i in range(5): a=i*2*pi/5+pi/2; c,s=cos(a),sin(a); rurka([(0,.13,0),(c*.24,.085,s*.24)],[.034,.022],'kolory',K['czern'],6); toczone([(.022,0),(.036,.02),(.036,.05),(.02,.075)],'kolory',K['czern'],7,c*.24,s*.24)
    walec(0,0,.04,.10,.40,'metal',None,8); kl(-.12,.12,.375,.42,-.12,.12,'czern',.04,.01,n=1)
    poduszka(-.25,.25,.40,.50,-.27,.22,r=.10,puch=.025); rurka([(0,.40,.10),(0,.42,.25),(0,.66,.275)],.026,'kolory',K['czern'],7); plyta([(-.17,.55),(.17,.55),(.23,.78),(.16,.98),(-.16,.98),(-.23,.78)],-.265,-.165,'obicie',f=.04,mac=pochyl(.12,.58),kat=60)
    for s in (-1,1): rurka([(s*.20,.43,.0),(s*.285,.45,.0),(s*.285,.62,.0)],.018,'kolory',K['czern'],6); bok(s*.285,.06,[(-.17,.60),(-.18,.645),(-.14,.665),(.12,.645),(.13,.60)],'kolory',K['czern'],.012,38)
jak('c_biurko','w_biurko',st=180)     # w planie hotelu ta strona z szufladami i krzesłem to +z (stały obrót dawnego modelu)
jak('c_lampka','w_lampka',sk=(.98,.98,.98))
jak('c_telefon','w_telefon',sk=(.94,.94,.98))
@mebel
def c_donica():         # wysoka roślina: ścięta doniczka z lastryka i trzy piętra szerokich liści
    loft([(0,pierscien(.17,.17,.06,1)),(.05,pierscien(.19,.19,.06,1)),(.36,pierscien(.235,.235,.07,1)),(.38,pierscien(.255,.255,.08,1)),(.45,pierscien(.255,.255,.08,1)),(.45,pierscien(.21,.21,.06,1)),(.40,pierscien(.20,.20,.06,1))],'lastryko'); kl(-.205,.205,.38,.415,-.205,.205,'ziemia',.06,.01)
    rurka([(0,.38,0),(.02,.70,.01),(-.01,1.0,0),(0,1.12,.0)],[.032,.028,.022,.016],'kolory',K['lisc3'],6)
    for i in range(13): t=i/12; a=i*2.4; y=.60+.50*t; q=(cos(a)*.015,y,sin(a)*.015); lisc_duzy(q,a,.42+.75*t,.34-.03*t,.115,16)
@mebel
def c_wieszak():        # stojak na płaszcze: trzy rozstawione nogi, gruby słup, cztery ramiona, kapelusz i szalik
    rurka([(0,.10,0),(0,1.70,0)],[.045,.032],'drewno',n=6)
    for i in range(4): a=i*pi/2+pi/4; c,q=cos(a),sin(a); rurka([(0,.30,0),(c*.16,.10,q*.16),(c*.27,.018,q*.27)],[.034,.036,.030],'drewno',n=4)
    for i in range(4): a=i*pi/2; c,q=cos(a),sin(a); rurka([(0,1.45,0),(c*.14,1.50,q*.14),(c*.20,1.60,q*.20)],[.026,.024,.028],'drewno',n=5)
    toczone([(.02,0),(.045,.02),(.03,.06),(0,.07)],'kolory',K['bordo'],7,0,0,1.69,kat=70)
    M=lambda p:(p[0]-.20,1.595+p[1]*1-.10*(p[0]),p[2]*.92); toczone([(.12,-.01),(.145,0),(.145,.012),(.085,.02),(.078,.10),(.055,.13),(0,.11)],'kolory',K['granat'],8,mac=M); toczone([(.087,.020),(.085,.048),(.075,.05)],'kolory',K['krem'],8,mac=M)
    for z,y in ((-.035,1.02),(.035,1.12)): kl(.135,.175,y,1.54,z-.045,z+.045,'cegla',.012,.008,n=1)
@mebel
def c_regal():          # stalowy regał z wielkimi kartonami
    regal_st(1.2,1.9,.42,(.16,.70,1.24,1.80))
    for x0,x1,y,h,b in ((-.52,-.14,.16,.34,'piasek2'),(-.08,.50,.16,.28,'piasek'),(-.50,.10,.70,.30,'piasek'),(.18,.50,.70,.40,'piasek2'),(-.44,-.06,1.24,.38,'piasek2'),(.02,.48,1.24,.26,'piasek')):
        kl(x0,x1,y-.005,y+h,-.17,.16,b,.02,.012,n=1); c=(x0+x1)/2; klocek(c-.04,c+.04,y+h*.55,y+h+.004,-.175,-.10,'kolory',K['krem']); klocek(c-.04,c+.04,y+h-.02,y+h+.004,-.12,.165,'kolory',K['krem'])
jak('c_regal_ksiazki','w_regal',sk=(1.2,1.05,1.0))
@mebel
def c_regal_posciel():  # regał z pościelą: grube, złożone kołdry i zrolowane koce
    korpus(1.2,1.9,.45,(.12,.72,1.30))
    for y,L in ((.12,('biel','niebieski','biel')),(.72,('blekit','biel')),(1.30,('biel','niebieski'))):
        for i,b in enumerate(L): zlozone(-.52,-.02,y+i*.13-.006*i,y+i*.13+.135,-.19,.15,b)
    for i,b in enumerate(('biel','piasek','biel')): zlozone(.04,.52,.72+i*.13-.006*i,.855+i*.13,-.19,.15,b)
    for y,x,b in ((.12,.16,'cegla'),(.12,.40,'krem'),(.31,.28,'krem'),(1.30,.16,'piasek'),(1.30,.40,'cegla')): toczone([(.05,-.17),(.105,-.15),(.105,.15),(0,.15)],'kolory',K[b],8,mac=os_z(x,y+.10,-.02),kat=50); toczone([(.045,.145),(.045,.158),(0,.158)],'kolory',K['biel' if b!='biel' else 'krem'],7,mac=os_z(x,y+.10,-.02))
jak('c_szafa','w_szafa',sk=(1.18,.98,1.0))
def dywan(P,B,h=.018):  # płaski dywan z sąsiadujących pasów (bez nakładania); P: obrysy od zewnątrz do środka
    n=len(P[0]); V=[(x*1.0,0,z) for x,z in P[0]]; V+=[(x,h,z) for x,z in P[0]]; dodaj(V,[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)],'kolory',None,20,K[B[0]])
    for j in range(len(P)):
        if j==len(P)-1: dodaj([(x,h,z) for x,z in P[j]],[list(range(n))[::-1]],'kolory',None,20,K[B[j]])
        else: dodaj([(x,h,z) for q in (P[j],P[j+1]) for x,z in q],[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)],'kolory',None,20,K[B[j]])
@mebel
def c_dywan():          # wielki prostokątny dywan: trzy szerokie pasy
    dywan([pierscien(1.5-o,1.1-o,.22-o*.25,1) for o in (0,.10,.17,.34,.42)],('granat','krem','cegla2','krem','granat'))
@mebel
def c_dywan_okr():      # okrągły dywan ze słońcem o tępych promieniach, ten sam co w holu (tekstura „dywan”)
    n=16; P=[(cos(2*pi*(i+.5)/n)*1.3,sin(2*pi*(i+.5)/n)*1.3) for i in range(n)]; V=[(x,0,z) for x,z in P]+[(x,.018,z) for x,z in P]; dodaj(V,[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)],'kolory',None,20,K['granat']); s=.475/1.3
    dodaj([(x,.018,z) for x,z in P],[list(range(n))[::-1]],'dywan',[[(.5+x*s,.5+z*s) for x,z in P][::-1]],20)

# ================= TOALETY I SZATNIA =================
def lustro(x0,x1,y0,y1,z,g=.05,r=.10,rama='drewno'):   # lustro w grubej, ściętej ramie; tył płasko przy ścianie z
    c=lambda o:[(x0+o+r,y0+o),(x1-o-r,y0+o),(x1-o,y0+o+r),(x1-o,y1-o-r),(x1-o-r,y1-o),(x0+o+r,y1-o),(x0+o,y1-o-r),(x0+o,y0+o+r)]
    plyta(c(0),-z,-z+.045,rama,None,.015); plyta(c(g),-z+.03,-z+.058,'szklo',None,.008)
jak('c_wc','w_wc',sk=(.96,1,1))
@mebel
def c_umywalka(): MEBLE['w_umywalka'](); lustro(-.27,.27,1.18,1.88,.225,.05,.09)
@wisi
@mebel
def c_pisuar():         # gruby pisuar: ścięta misa na płycie przyściennej, u góry kurek
    k=K['porcelana']; kl(-.18,.18,.06,.68,.09,.17,'porcelana',.02,.02,n=1)
    loft([(y,pierscien(a,b,min(a,b)*.7,3,0,.12-b)) for y,a,b in ((0,.07,.06),(.05,.12,.10),(.22,.165,.155),(.34,.175,.165),(.37,.165,.155),(.36,.12,.115),(.20,.09,.085),(.14,.05,.05))],'kolory',k,70)
    prof(0,.33,[(.10,.30),(.0,.36),(.03,.60),(.10,.66)],'kolory','porcelana',.03); rurka([(0,.62,.06),(0,.80,.06),(0,.82,.14)],.022,n=7); galka(0,.80,.05,.034,'kolory',K['niebieski'])
@mebel
def c_wieszak_szatnia():  # wieszak szatni: dwa boki, półka, gruby drążek i pięć płaszczy
    for s in (-1,1): bok(s*.86,.09,[(-.27,0),(-.27,.05),(-.18,.10),(.18,.10),(.27,.05),(.27,0)],'drewno',None,.014,38); dr(s*.86-.035,s*.86+.035,.07,1.68,-.10,.10,.03,.012,n=1)
    dr(-.90,.90,1.66,1.73,-.24,.24,.08,.02); rurka([(-.84,1.50,0),(.84,1.50,0)],.024,n=7); dr(-.84,.84,.20,.27,-.05,.05,.02,.01,n=1)
    for i,(b,l,w) in enumerate((('granat',.62,.25),('piasek2',.50,.23),('cegla',.72,.24),('niebieski',.56,.23),('krem',.66,.25))):
        x=-.62+i*.31; P=[(-w*.80,l),(w*.80,l),(w*.86,1.10),(w*.92,1.33),(w*.25,1.46),(-w*.25,1.46),(-w*.92,1.33),(-w*.86,1.10)]; plyta(P,-.065,.065,'kolory',K[b],.03,lambda p,x=x:(x-p[2]*(1+.35*max(0,(1.35-p[1]))),p[1],p[0]),40); rurka([(x,1.44,0),(x,1.52,0)],.012,n=5)
@mebel
def c_umywalki2():      # dwie wielkie misy na wspólnej szafce, jedno szerokie lustro, lampa
    cokol(-.62,.62,-.18,.22,.09); dr(-.66,.66,.08,.76,-.22,.25,.05,.02); bryla(-.72,.72,.74,.82,-.26,.25,'lastryko',.08,.022)
    for s in (-1,1):
        front(min(s*.02,s*.60),max(s*.02,s*.60),.15,.68,-.222,r=.05); galka(s*.10,.45,-.243,.03)
        R=[(.80,.13,.10,.05),(.90,.24,.165,.08),(.945,.25,.175,.085),(.95,.22,.145,.07),(.86,.13,.08,.04)]; loft([(y,pierscien(a,b,c,3,s*.36,-.06)) for y,a,b,c in R],'kolory',K['porcelana'],60); rurka([(s*.36,.81,.18),(s*.36,1.03,.18),(s*.36,1.06,.13),(s*.36,1.03,.04)],[.028,.025,.023,.023],n=7); galka(s*.36+.13,.82,.18,.034,'kolory',K['niebieski'],os_='y')
    lustro(-.68,.68,1.14,1.80,.25,.05,.10); bryla(-.42,.42,1.85,1.93,.13,.22,'swiatlo',.03,.02); stal(-.46,.46,1.84,1.94,.205,.25,.02,.012)
@wisi
@mebel
def c_lustro():         # ścianka luster sali tanecznej: trzy tafle w grubej drewnianej ramie
    plyta([(-1,0),(1,0),(1,1.82),(.92,1.9),(-.92,1.9),(-1,1.82)],-.03,.015,'drewno',None,.015)
    for i in (-1,0,1): x=i*.63; plyta([(x-.29,.08),(x+.29,.08),(x+.29,1.74),(x+.22,1.82),(x-.22,1.82),(x-.29,1.74)],.005,.028,'szklo',None,.008); 
    kl(-1.0,1.0,0,.05,-.03,.03,'bordo',.012,.01,n=1)
@mebel
def c_kabina_wc():      # kabina: grube ścianki na nóżkach, uchylone drzwi z gałką, w środku sedes
    for s in (-1,1): kl(s*.445-.03,s*.445+.03,.14,2.0,-.69,.72,'szalwia',.025,.012,n=1); [walec(s*.445,z,.028,0,.16,'metal',None,7,.004) for z in (-.58,.58)]
    kl(-.43,.43,.14,2.0,.67,.725,'szalwia',.02,.01,n=1); stal(-.48,.48,1.97,2.05,-.725,-.65,.025,.015,n=1)
    H=obrot_y(-48,-.405,0,-.655); kl(.0,.76,.18,1.94,-.05,0,'krem',.02,.014,n=1,mac=H); toczone([(.02,-.01),(.02,.02),(.042,.03),(.036,.055),(0,.06)],'metal',None,8,mac=lambda p:H((.67+p[0],1.02+p[2],-.05-p[1])))
    wstaw('w_wc',0,0,.35,sk=.96)

# ================= OBSŁUGA PIĘTRA I INSTALACJE =================
@mebel
def c_wozek_pokojowy(): # wózek pokojowej: dwie półki z pościelą, z boku płócienny worek, z drugiej strony pałąk
    kolka(.30,.17,.06); dr(-.38,.38,.15,.22,-.24,.24,.05,.018); dr(-.36,.36,.50,.55,-.22,.22,.03,.012,n=1); dr(-.40,.40,.86,.93,-.25,.25,.06,.02)
    for x in (-.355,.355): dr(x-.03,x+.03,.20,.88,-.22,.22,.025,.01,n=1)
    for y,x0,x1,b in ((.215,-.31,-.01,'biel'),(.335,-.31,-.01,'niebieski'),(.215,.02,.31,'krem'),(.335,.02,.31,'biel'),(.545,-.31,-.01,'biel'),(.665,-.31,-.01,'biel'),(.545,.02,.31,'niebieski')): zlozone(x0,x1,y,y+.125,-.18,.18,b)
    loft([(.30,pierscien(.07,.16,.03,1,-.47,0)),(.36,pierscien(.095,.19,.04,1,-.47,0)),(.80,pierscien(.105,.205,.04,1,-.475,0)),(.90,pierscien(.115,.22,.04,1,-.475,0)),(.95,pierscien(.115,.22,.04,1,-.475,0)),(.95,pierscien(.085,.19,.03,1,-.475,0)),(.86,pierscien(.07,.17,.03,1,-.475,0))],'kolory',K['piasek'],38); zlozone(-.55,-.40,.84,.99,-.16,.12,'biel')
    rurka([(.36,.80,-.18),(.47,.98,-.18),(.50,1.02,-.14),(.50,1.02,.14),(.47,.98,.18),(.36,.80,.18)],.02,n=6)
    butelka(-.24,.925,.06,'niebieski',.20,.05); butelka(-.11,.925,.02,'krem',.18,.05); kl(.06,.30,.925,1.0,-.13,.13,'cegla',.03,.015)
@mebel
def c_zsyp():           # zsyp na bieliznę: szafka z uchyloną klapą, z której wystaje prześcieradło
    L=-.09; kl(-.34,.34,0,.10,L+.02,.18,'bordo',.04,.008); prof(0,.70,[(L+.01,.08),(L,.60),(L,1.22),(L+.08,1.30),(.18,1.30),(.18,.08)],'kolory','biel',.03)
    fr=lambda p:(p[0],p[2],L-p[1]); loft([(q,pierscien(.29-o,.31-o,.06,1,0,.84)) for q,o in ((-.02,0),(.02,0),(.03,.012))],'metal',None,38,fr,False); tafla(-.235,.235,.59,1.09,L-.026,.008,'kolory',K['szary3'],.04)
    H=lambda p:(p[0],.60+p[1]*.97-p[2]*.22,L-.03+p[2]*.97-p[1]*.24); bryla(-.225,.225,0,.45,-.035,0,'metal',.04,.012,n=1,mac=H); uchwyt(0,.36,-.03,.24,.02); P,*q=CZ[-1]; CZ[-1]=(np.array([H(v) for v in P]),*q)
    loft([(.92,pierscien(.10,.030,.015,1,.05,L-.075)),(1.0,pierscien(.13,.042,.02,1,.05,L-.075)),(1.055,pierscien(.09,.03,.015,1,.05,L-.065))],'kolory',K['biel'],70)
@mebel
def c_zlew_gosp():      # niski zlew porządkowy z kranem, granatowe wiadro i mop
    kl(-.27,.27,0,.20,-.18,.22,'szary2',.05,.012); wanna(-.30,.30,-.25,.24,.16,.50,.24,'kolory',K['porcelana'],.07,.05); kl(-.29,.29,.46,1.12,.18,.25,'biel',.05,.02,n=1)
    rurka([(0,.94,.20),(0,.94,.10),(0,.92,-.04),(0,.85,-.06)],.024,n=7); [toczone([(.018,-.01),(.018,.03),(.04,.035),(.036,.06),(0,.066)],'kolory',K[c],8,mac=os_z(s*.13,.94,.185)) for s,c in ((-1,'bordo2'),(1,'niebieski'))]
    toczone([(.085,0),(.12,.20),(.13,.205),(.13,.225),(.105,.225),(.09,.10),(0,.10)],'kolory',K['niebieski'],8,-.10,-.03,.245); rurka([(-.215,.45,-.03),(-.19,.56,-.03),(-.01,.56,-.03),(.015,.45,-.03)],.012,n=5)
    rurka([(.15,.33,-.05),(.20,1.24,.145)],.022,'drewno',n=5); loft([(.235,pierscien(.06,.05,.02,1,.15,-.06)),(.29,pierscien(.065,.055,.02,1,.15,-.06)),(.42,pierscien(.03,.028,.01,1,.153,-.035))],'kolory',K['krem'],45)
def rura(x,r,barwa,h=3.2,z=.02,kol=None):   # jedna gruba, prosta rura z kołnierzami w podłodze i w stropie
    walec(x,z,r,.02,h-.02,'kolory' if barwa else 'metal',K[barwa] if barwa else kol,8,.004)
    for y in (0,h-.07): walec(x,z,r+.045,y,y+.07,'metal',41,8,.014)
@mebel
def c_rury():           # pion instalacyjny: cztery proste, grube rury, dwie obejmy na całość, jeden zawór i jeden zegar
    X=((-.93,.11,'krem'),(-.33,.07,'niebieski'),(.24,.07,'cegla'),(.90,.13,None))
    for x,r,b in X: rura(x,r,b)
    for y in (.62,2.45):
        stal(-1.12,1.12,y-.045,y+.045,.145,.19,.015,.01,41,n=1)
        for x,r,b in X: walec(x,.02,r+.022,y-.05,y+.05,'metal',41,8,.008); klocek(x-.05,x+.05,y-.035,y+.035,.02+r,.16,'metal',41)
    walec(.24,.02,.105,1.16,1.34,'metal',41,8,.02); rurka([(.24,1.25,-.05),(.24,1.25,-.13)],.028,n=6); koleczko(.24,1.25,-.14,.12,'bordo2',.02)
    zegar(.90,1.52,-.095,.12,60)
@mebel
def c_rozdzielnica():   # szafa rozdzielcza: dwoje drzwi, dwa wielkie zegary, jedna dźwignia, znak błyskawicy
    cokol(-.57,.57,-.15,.165,.11,'czern'); kl(-.60,.60,.10,1.98,-.17,.18,'niebieski',.05,.03)
    for s in (-1,1): front(min(s*.015,s*.55),max(s*.015,s*.55),.17,1.91,-.170,'kolory',.028,.05,K['niebieski']); zegar(s*.28,1.62,-.195,.14,130 if s<0 else 60)
    uchwyt(.075,1.02,-.196,.24,.018,pion=True); 
    for i in range(3): kl(.14,.42,.32+i*.075,.36+i*.075,-.207,-.19,'szary3',.01,.006,n=1)
    stal(-.38,-.18,.92,1.30,-.215,-.19,.03,.012,41,n=1); rurka([(-.28,1.02,-.20),(-.28,1.15,-.235)],.02,n=6); toczone([(.02,-.02),(.036,0),(.036,.09),(.02,.11)],'kolory',K['bordo2'],7,mac=lambda p:(-.28+p[0],1.14+p[1]*.8,-.215-p[1]*.35+p[2]))
    def zn(P,z,b): plyta(P,-z,-z+.006,'kolory',K[b],.002)
    zn([(.13,.98),(.43,.98),(.28,1.25)],-.197,'musztarda'); D=[(.30,1.18),(.235,1.075),(.275,1.075),(.255,1.0),(.325,1.10),(.285,1.10)]; dodaj([(x,y,-.206) for x,y in D],[[0,1,2],[0,2,5],[2,3,4],[2,4,5]],'kolory',None,20,K['czern'])
@mebel
def c_klimatyzator():   # centrala nawiewna: jedna spokojna bryła, wielka kratka, zegar, dwie gałki, króciec do kanału
    cokol(-.92,.92,-.33,.35,.11,'szary3'); prof(0,1.90,[(-.38,.10),(-.38,1.62),(-.24,1.78),(.40,1.78),(.40,.10)],'kolory','biel',.04)
    tafla(-.82,.12,.92,1.56,-.376,.010,'kolory',K['szary3'],.05); fr=lambda p:(p[0],p[2],-.375-p[1])
    for i in range(5): y=.985+i*.128; V=[(x,y+a,-.383-b) for x in (-.79,.09) for a,b in ((-.03,.0),(-.045,.035),(-.015,.035),(.03,.0))]; dodaj(V,[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,2,1,0],[4,5,6,7]],'kolory',None,30,K['krem'])
    zegar(.50,1.38,-.378,.16,110); galka(.36,1.05,-.378,.05,'kolory',K['bordo']); galka(.64,1.05,-.378,.05,'kolory',K['niebieski'])
    for s in (-1,1): front(min(s*.02,s*.84),max(s*.02,s*.84),.18,.82,-.378,'kolory',.026,.06,K['biel']); uchwyt(s*.11,.52,-.402,.24,.018,pion=True)
    stal(-.34,.34,1.76,1.84,-.18,.30,.06,.012); stal(-.40,.40,1.83,1.90,-.22,.34,.06,.02,41)
@mebel
def c_pion_went():      # prosty, gruby kanał pionowy z czterema kołnierzami
    stal(-.17,.17,.01,3.49,-.17,.17,.06,.004)
    for y in (0,1.14,2.29,3.43): stal(-.215,.215,y,y+.07,-.215,.215,.07,.018,41)
@mebel
def c_kanal_went():     # długi kanał pod stropem: pięć kołnierzy, dwie kratki z obu stron, grube cięgna do sufitu
    O=lambda o:[(z*(.23-o)/.23,.26+y*(.23-o)/.23) for z,y in ((-.23,-.15),(-.23,.15),(-.15,.23),(.15,.23),(.23,.15),(.23,-.15),(.15,-.23),(-.15,-.23))]
    bok(0,9.58,O(0),'metal',None,.004,38)
    for x in (-4.74,-2.37,0,2.37,4.74): bok(x if x else 1e-9,.12,O(-.03),'metal',41,.02,38)
    for x in (-3.55,3.55):
        for s in (0,180):
            M=obrot_y(s,x,0,0); kl(-.46,.46,.14,.38,-.245,-.21,'krem',.03,.012,n=1,mac=M); [kl(-.39,.39,.180+i*.068,.215+i*.068,-.255,-.23,'szary3',.012,.006,n=1,mac=M) for i in range(3)]
    for x in (-2.37,2.37,-4.74,4.74):
        for z in (-.13,.13): rurka([(x,.45,z),(x,1.79,z)],.02,n=5)
        stal(x-.09,x+.09,1.74,1.80,-.20,.20,.03,.014,41,n=1)

# ================= SALE, KLUB, ZAPLECZE =================
@wisi
@mebel
def c_tablica():        # szkolna tablica: gruba rama, zielona tafla, trzy wielkie figury kredą, półka z kredą i gąbką
    plyta([(-.90,.03),(.90,.03),(.90,1.04),(.84,1.10),(-.84,1.10),(-.90,1.04)],-.04,.015,'drewno',None,.015); plyta([(-.81,.12),(.81,.12),(.81,.97),(.77,1.01),(-.77,1.01),(-.81,.97)],.0,.024,'kolory',K['butelka'],.006)
    def kreska(P,g=.016,z=-.0265):     # łamana kredą, płaska, tuż nad taflą
        for (a,b),(c,d) in zip(P,P[1:]): l=math.hypot(c-a,d-b); u,v=(c-a)/l*g*.4,(d-b)/l*g*.4; n,m=-(d-b)/l*g/2,(c-a)/l*g/2; dodaj([(a-u+n,b-v+m,z),(c+u+n,d+v+m,z),(c+u-n,d+v-m,z),(a-u-n,b-v-m,z)],[[0,1,2,3]],'kolory',None,20,K['krem'])
    kreska([(-.66,.36),(-.22,.36),(-.44,.78),(-.66,.36)]); kreska([(.12+cos(pi/4*i+pi/8)*.19,.57+sin(pi/4*i+pi/8)*.19) for i in range(9)]); kreska([(.42,.36),(.68,.36),(.68,.62),(.42,.62),(.42,.36)]); kreska([(.42,.62),(.52,.74),(.78,.74),(.78,.48),(.68,.36)],z=-.0268); kreska([(.68,.62),(.78,.74)],z=-.0271)
    dr(-.70,.70,.0,.05,-.085,.03,.02,.012,n=1); kl(.30,.48,.045,.10,-.075,-.02,'granat',.012,.008,n=1); [kl(x,x+.09,.045,.07,-.06,-.035,b,.006,.004,n=1) for x,b in ((-.45,'biel'),(-.30,'musztarda'),(-.15,'biel'))]
@wisi
@mebel
def c_gablota():        # gablota: trzy duże plakaty bez napisów (słońce, wieża hotelu, żaglówka)
    plyta([(-.5,0),(.5,0),(.5,1.33),(.43,1.4),(-.43,1.4),(-.5,1.33)],-.04,.02,'drewno',None,.015); plyta([(-.43,.07),(.43,.07),(.43,1.29),(.39,1.33),(-.39,1.33),(-.43,1.29)],.0,.029,'kolory',K['piasek2'],.006)
    def ark(x0,x1,y0,y1,b): plyta([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],.02,.037,'kolory',K[b],.003)
    def fig(P,b,z=-.0385): n=len(P); dodaj([(x,y,z) for x,y in P],[list(range(n))[::-1]],'kolory',None,20,K[b])
    ark(-.38,.05,.70,1.27,'krem'); S=(-.165,.96); fig([(S[0]+cos(pi/4*i+pi/8)*.09,S[1]+sin(pi/4*i+pi/8)*.09) for i in range(8)],'cegla2')
    for i in range(8): a=pi/4*i; fig([(S[0]+cos(a+q)*r,S[1]+sin(a+q)*r) for q,r in ((-.24,.115),(-.18,.185),(.18,.185),(.24,.115))],'musztarda')
    fig([(-.38,.70),(.05,.70),(.05,.76),(-.38,.76)],'niebieski')
    ark(.11,.38,.62,1.22,'blekit'); fig([(.17,.62),(.32,.62),(.32,1.02),(.17,1.02)],'biel'); fig([(.17,1.0),(.32,1.0),(.355,1.05),(.355,1.13),(.17,1.13)],'biel'); [fig([(.20,y),(.30,y),(.30,y+.05),(.20,y+.05)],'bordo',-.0395) for y in (.70,.81,.92)]
    ark(-.38,.38,.13,.55,'niebieski'); fig([(-.38,.13),(.38,.13),(.38,.21),(-.38,.21)],'granat'); fig([(-.14,.21),(.10,.21),(.17,.28),(-.21,.28)],'cegla',-.0395); fig([(-.03,.30),(.14,.30),(-.03,.51)],'biel'); fig([(-.05,.30),(-.05,.46),(-.17,.30)],'krem')
@mebel
def c_witryna():        # chłodzona witryna: żłobkowany dół, bordowy blat, przeszklone boki, cztery wielkie ciasta
    bryla(-.62,.62,0,.10,-.27,.28,'listwa',.04,.004); dr(-.64,.64,.08,.70,-.29,.32,.03,.004,n=1); zlob(-.64,.64,.10,.69,-.288,9); bryla(-.66,.66,.68,.76,-.36,.34,'listwa',.07,.022)
    for s in (-1,1): bok(s*.615,.03,[(-.30,.75),(-.26,.92),(-.12,1.25),(.31,1.25),(.31,.75)],'szklo',None,.006,38); rurka([(s*.615,.75,-.315),(s*.615,.92,-.275),(s*.615,1.25,-.135)],.02,n=5)
    dr(-.66,.66,1.23,1.31,-.16,.34,.06,.022); bryla(-.55,.55,1.215,1.24,-.10,-.02,'swiatlo',.02,.008,n=1); dr(-.62,.62,.74,1.25,.30,.335,.01,.005,n=1)
    dr(-.60,.60,1.0,1.035,-.03,.31,.02,.010,n=1); stal(-.60,.60,.752,.78,-.29,.30,.03,.008,n=1)
    def ciasto(x,z,y,b,g,r=.115): toczone([(r*1.2,0),(r*1.2,.012),(r,.014)],'kolory',K['biel'],8,x,z,y); toczone([(r,.01),(r,.085),(r*.86,.105),(0,.105)],'kolory',K[b],8,x,z,y); toczone([(r*1.02,.07),(r*.98,.10),(r*.80,.118),(0,.118)],'kolory',K[g],8,x,z,y); toczone([(.016,0),(.026,.02),(0,.04)],'kolory',K['bordo2'],6,x,z,y+.113,kat=80)
    for x,b,g in ((-.40,'cegla','biel'),(0,'musztarda','krem'),(.40,'piasek2','cegla')): ciasto(x,-.13,.775,b,g)
    for x,b,g in ((-.32,'krem','musztarda'),(.02,'cegla2','biel')): ciasto(x,.12,1.03,b,g,.095)
    kl(.24,.50,1.03,1.11,.03,.23,'cegla',.03,.014,n=1)
jak('c_lodowka','w_lodowka',sk=(1.1,1.14,1.02))
@mebel
def c_warsztat():       # stół warsztatowy: gruby blat, wielkie imadło, tablica z młotkiem, kluczem i piłą, skrzynka
    nogi(.68,.24,.78,g=.06,d=.048,rozchyl=.03); dr(-.66,.66,.18,.24,-.24,.24,.04,.016); blat(1.6,.70,.86,.09,.08); dr(.14,.66,.46,.79,-.25,.26,.04,.02); front(.18,.62,.51,.74,-.252); galka(.40,.625,-.272,.036)
    plyta([(-.76,.84),(.76,.84),(.76,1.39),(.70,1.45),(-.70,1.45),(-.76,1.39)],-.345,-.30,'kolory',K['krem'],.012)
    kl(-.64,-.40,.85,.90,-.28,-.06,'granat',.03,.012,n=1); prof(-.52,.17,[(-.17,.89),(-.15,1.03),(-.09,1.03),(-.06,.89)],'kolory','granat',.012); kl(-.605,-.435,.92,1.03,-.27,-.215,'granat',.02,.012,n=1); rurka([(-.52,.955,-.12),(-.52,.955,-.41)],.022,n=6); rurka([(-.61,.955,-.395),(-.43,.955,-.395)],.014,n=5)
    M=lambda p:(p[0],p[1],p[2]); dr(-.47,-.43,1.0,1.28,.255,.305,.012,.008,n=1); kl(-.55,-.35,1.26,1.34,.245,.305,'szary3',.02,.014,n=1)
    plyta([(-.155,1.03),(-.105,1.03),(-.09,1.27),(-.17,1.27)],-.305,-.275,'metal',42,.008); [plyta([(-.13+s*.012,1.25),(-.13+s*.065,1.28),(-.13+s*.06,1.37),(-.13+s*.025,1.35)][::s],-.305,-.275,'metal',42,.008) for s in (-1,1)]
    plyta([(.12,1.12),(.46,1.22),(.46,1.30),(.12,1.17)],-.305,-.285,'metal',None,.004); dr(.44,.60,1.17,1.33,.265,.305,.03,.012,n=1)
    kl(.12,.50,.85,.99,-.12,.10,'cegla',.03,.016,n=1); kl(.10,.52,.98,1.025,-.135,.115,'cegla',.03,.014,n=1); rurka([(.21,1.01,-.01),(.23,1.09,-.01),(.39,1.09,-.01),(.41,1.01,-.01)],.016,'kolory',K['czern'],5)
    kl(-.58,-.20,.235,.44,-.18,.18,'piasek2',.03,.016,n=1); garnek(.02,.235,0,.12,.13)
@mebel
def c_balustrada():     # moduł 1,44 m: drewniana poręcz na styk, dwa słupy, pięć grubych prętów
    pl=lambda x0,x1,y0,y1,d,mat,kol=None,f=.02: bok(0,x1-x0,[(-d+f,y0),(-d,y0+f),(-d,y1-f),(-d+f,y1),(d-f,y1),(d,y1-f),(d,y0+f),(d-f,y0)],mat,kol,.001,38)
    pl(-.72,.72,.96,1.05,.05,'drewno'); pl(-.72,.72,.12,.17,.025,'metal',None,.01)
    for x in (-.60,.60): stal(x-.032,x+.032,0,.98,-.032,.032,.015,.004,n=1); stal(x-.065,x+.065,0,.04,-.05,.05,.02,.012,n=1)
    for x in (-.36,-.12,.12,.36): walec(x,0,.02,.15,.98,'metal',None,6,.003)
@mebel
def c_stos_krzesel():   # cztery krzesła bankietowe wsunięte jedno w drugie
    for i in range(4):
        y=i*.165; z=-i*.028
        for s in (-1,1): rurka([(s*.225,y,-.22+z),(s*.215,y+.41,-.17+z),(s*.215,y+.43,.14+z)],.02,n=5); rurka([(s*.225,y,.29+z),(s*.215,y+.42,.17+z),(s*.18,y+.80,.27+z)],.02,n=5)
        poduszka(-.215,.215,y+.40,y+.48,-.22+z,.19+z,r=.08,puch=.015); plyta([(-.17,.59),(.17,.59),(.215,.74),(.16,.85),(-.16,.85),(-.215,.74)],-.255,-.195,'obicie',f=.02,mac=lambda p:(p[0],p[1]+y,p[2]+z+.22*(p[1]-.62)),kat=60)
@mebel
def c_stoly_zlozone():  # trzy złożone stoły na wózku, grube blaty, z tyłu widać podwinięte nogi
    kolka(.62,.24,.065); stal(-.72,.72,.12,.18,-.30,.30,.04,.016,41)
    for s in (-1,1): rurka([(s*.66,.15,.27),(s*.66,.98,.31),(s*.60,1.04,.31)],.024,n=6)
    rurka([(-.61,1.035,.31),(.61,1.035,.31)],.024,n=6)
    for i in range(3):
        M=lambda p,i=i:(p[0],p[1],p[2]+.05*(p[1]-.17)-.21+i*.15); plyta([(-.80,.17),(.80,.17),(.88,.27),(.88,1.13),(.78,1.23),(-.78,1.23),(-.88,1.13),(-.88,.27)],-.035,.035,'drewno',None,.016,M)
        for s in (-1,1): rurka([M((s*.62,1.0,.06)),M((s*.62,.42,.06)),M((s*.10,.42,.06)),M((s*.10,1.0,.06))],.02,n=5)
@mebel
def c_toaletka():       # garderobiana: stolik z dwiema szufladami, lustro w ramie z wielkimi żarówkami
    nogi(.42,.13,.55,g=.05,d=.034,rozchyl=.05); dr(-.51,.51,.53,.69,-.195,.20,.04,.016); blat(1.1,.45,.75,.075,.09)
    for s in (-1,1): front(min(s*.02,s*.47),max(s*.02,s*.47),.555,.665,-.197); galka(s*.245,.61,-.217,.028)
    lustro(-.43,.43,.74,1.60,.21,.115,.10)
    for x,y in [(s*.372,.88+i*.20) for s in (-1,1) for i in range(4)]+[(-.17,1.542),(.17,1.542)]: toczone([(.026,-.01),(.044,.02),(.036,.05),(0,.062)],'swiatlo',None,7,mac=os_z(x,y,.168),kat=80)
    toczone([(.05,0),(.05,.035),(.052,.036),(.05,.06),(0,.062)],'kolory',K['krem'],8,-.32,-.06,.748); butelka(-.17,.748,.03,'niebieski',.17,.042); kl(.16,.38,.745,.82,-.12,.02,'cegla',.03,.014,n=1); gz(.27,.818,-.05,.022,'metal',None)
@mebel
def c_kominek():        # wolnostojący kominek z lat 70.: lastrykowa misa, wielki ceglasty stożek, rura do stropu, trzy płomienie
    toczone([(.46,0),(.50,.03),(.50,.08),(.60,.16),(.62,.36),(.58,.41),(.46,.41),(.42,.28),(0,.28)],'lastryko',None,8); toczone([(.44,.27),(.40,.30),(0,.31)],'kolory',K['czern'],8)
    for a,y,l in ((.35,.36,.33),(1.75,.37,.31),(1.05,.46,.28)): rurka([(cos(a)*l,y,sin(a)*l),(-cos(a)*l,y+.01,-sin(a)*l)],.062,'drewno',n=6); [toczone([(.048,-.006),(.048,.008),(0,.008)],'kolory',K['krem'],6,mac=lambda p,s=s,a=a,y=y,l=l:(s*cos(a)*l+cos(a)*s*p[1]-sin(a)*s*p[2],y+(0.0 if s>0 else .01)-p[0],s*sin(a)*l+sin(a)*s*p[1]+cos(a)*s*p[2])) for s in (-1,1)]
    for x,z,h,r,b in ((-.13,.08,.40,.11,'musztarda'),(.15,.05,.34,.10,'cegla2'),(.02,-.05,.50,.12,None)): toczone([(r*.5,0),(r,h*.22),(r*.86,h*.45),(r*.34,h*.8),(0,h)],'swiatlo' if b is None else 'kolory',K[b] if b else None,6,x,z,.44,kat=50)
    toczone([(.60,1.26),(.66,1.27),(.66,1.38),(.20,2.02),(.17,2.10),(.17,3.24)],'kolory',K['cegla2'],8); toczone([(.665,1.265),(.685,1.28),(.685,1.36),(.665,1.375)],'kolory',K['krem'],8); toczone([(.24,3.20),(.26,3.23),(.26,3.29),(.24,3.30)],'kolory',K['krem'],8); toczone([(.185,2.05),(.205,2.07),(.205,2.13),(.185,2.15)],'kolory',K['krem'],8)
    for i in range(4): a=i*pi/2+pi/4; rurka([(cos(a)*.53,.38,sin(a)*.53),(cos(a)*.57,1.30,sin(a)*.57)],.03,'metal',42,6)
@mebel
def c_telewizor():      # telewizor na niskiej szafce na skośnych nogach
    nogi(.42,.14,.17,g=.05,d=.034,rozchyl=.05); dr(-.54,.54,.14,.40,-.235,.235,.07,.03)
    for s in (-1,1): front(min(s*.015,s*.49),max(s*.015,s*.49),.18,.36,-.237,r=.04); galka(s*.09,.27,-.257,.026)
    n=len(CZ); wstaw('w_telewizor',0,.40-.175*1.03,0,sk=1.03); 
    CZ[n:n+4]=[]     # bez nóżek odbiornika: stoi płasko na szafce
@mebel
def c_koryto():         # długi zlew ciemni: trzy barwne kuwety, kran, czerwona lampka
    nogi4(.88,.25,.62,.05); wanna(-1.0,1.0,-.35,.31,.56,.88,.66,r=.10,g=.05); stal(-1.0,1.0,.78,1.12,.27,.345,.05,.02); stal(-.90,.90,.19,.25,-.27,.27,.05,.02)
    for x,b in ((-.62,'krem'),(-.14,'niebieski'),(.34,'musztarda')): loft([(.655,pierscien(.17,.20,.04,1,x,-.02)),(.80,pierscien(.205,.235,.05,1,x,-.02)),(.82,pierscien(.205,.235,.05,1,x,-.02)),(.82,pierscien(.175,.205,.04,1,x,-.02)),(.74,pierscien(.165,.195,.04,1,x,-.02))],'kolory',K[b],38)
    kran(.74,.87,.24,.24,.20); kl(-.76,-.48,1.05,1.22,.18,.33,'szary3',.04,.02); bryla(-.72,-.52,1.075,1.195,.15,.20,'kolory',.03,.015,kolor=K['bordo2'])
    for x,b in ((-.60,'granat'),(-.40,'piasek2'),(-.20,'granat')): butelka(x,.245,0,b,.29,.07)
    kl(.15,.62,.245,.44,-.18,.18,'piasek',.03,.016,n=1)
if __name__=='__main__': braki('C2'); arkusz('C2')
