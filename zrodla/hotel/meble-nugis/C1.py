# C1: kino, automaty, kręgielnia, bar, scena, radiowęzeł, sala treningowa, narciarnia, ciemnia, kącik dziecięcy (świat Nugis)
from baza2 import *
import W
D,O,M,C,L,S,G='drewno','obicie','metal','kolory','listwa','swiatlo','szklo'
CM=K['szary3']   # ciemny metal
# ---------- narzędzia ----------
def prf(P,x0,x1,mat=D,kolor=None,f=.015): # dowolny profil [(z,y)] pociągnięty wzdłuż x
    bm=bmesh.new(); A=[bm.verts.new((x0,y,z)) for z,y in P]; Q=[bm.verts.new((x1,y,z)) for z,y in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],Q[(i+1)%n],Q[i]])
    bm.faces.new(Q); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,f,1,25); z_bm(bm,mat,50,kolor)
def przod(P,z0,z1,mat=D,kolor=None,f=.0): # dowolny profil [(x,y)] pociągnięty wzdłuż z
    bm=bmesh.new(); A=[bm.verts.new((x,y,z0)) for x,y in P]; Q=[bm.verts.new((x,y,z1)) for x,y in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],Q[(i+1)%n],Q[i]])
    bm.faces.new(Q); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,f,1,25); z_bm(bm,mat,50,kolor)
def luk(w,h,r,y0=0): # obrys o półokrągłej górze: szerokość 2w, wysokość h, łuk o wysokości r
    return [(-w,y0),(w,y0),(w,h-r),(w*.62,h),(-w*.62,h),(-w,h-r)]
def pl(obr,z0,z1,mat,kolor=None,f=.015): plyta(obr,-z1,-z0,mat,kolor,f)
class gr: # with gr(mac): wszystko, co powstanie w środku, dostaje przekształcenie
    def __init__(s,mac): s.m=mac
    def __enter__(s): s.n=len(CZ)
    def __exit__(s,*a):
        for i in range(s.n,len(CZ)): q=CZ[i]; CZ[i]=(np.array([s.m(v) for v in q[0]]),*q[1:])
def rx(y0,z0,a): return lambda v:(v[0],y0+(v[1]-y0)*cos(a)-(v[2]-z0)*sin(a),z0+(v[1]-y0)*sin(a)+(v[2]-z0)*cos(a)) # a>0: góra do tyłu
def rz(x0,y0,a): return lambda v:(x0+(v[0]-x0)*cos(a)-(v[1]-y0)*sin(a),y0+(v[0]-x0)*sin(a)+(v[1]-y0)*cos(a),v[2])
def os_(x,y,z,o): return {'y':lambda p:(x+p[0],y+p[1],z+p[2]),'z':lambda p:(x+p[0],y+p[2],z-p[1]),'x':lambda p:(x+p[1],y+p[2],z+p[0])}[o]
def wal(x,y,z,r,l,o='y',mat=M,kolor=None,n=10,f=.01,r2=None): # walec od punktu: 'y' w górę, 'z' ku przodowi (−z), 'x' w prawo
    r2=r2 or r; toczone([(r-f,0),(r,f),(r2,l-f),(r2-f,l)] if f else [(r,0),(r2,l)],mat,kolor,n,mac=os_(x,y,z,o),kat=55)
def kul(x,y,z,r,kolor=None,mat=C,n=8): toczone([(0,-r),(r*.72,-r*.7),(r,0),(r*.72,r*.7),(0,r)],mat,kolor,n,x,z,y,kat=85)
def szpula(x,y,z,r,o='z',k=M,kd=K['czern'],g=.045): # szpula taśmy lub filmu: tarcza, trzy duże otwory, piasta
    mat,kk=(k,None) if k==M else (C,k); wal(x,y,z,r,g,o,mat,kk,12,.008)
    for i in range(3):
        a=pi/2+i*2.094; q=(x+cos(a)*r*.56,y+sin(a)*r*.56,z-g+.01) if o=='z' else (x+g-.01,y+sin(a)*r*.56,z+cos(a)*r*.56); wal(*q,r*.24,.014,o,C,kd,6,0)
    q=(x,y,z-g+.01) if o=='z' else (x+g-.01,y,z); wal(*q,r*.18,.04,o,C,kd,6,0)
def zas(x0,x1,y0,y1,z,a=.05,n=5,mat=C,kolor=K['cegla'],g=.05,zw=1.): # gruba tkanina w dużych falach; zw: szerokość u góry
    X=np.linspace(x0,x1,2*n+1); c=(x0+x1)/2; w=[(x,z+a*(-1)**i) for i,x in enumerate(X)]; P=w+[(x,q+g) for x,q in w[::-1]]
    loft([(y0,P),(y1,[(c+(x-c)*zw,q) for x,q in P])],mat,kolor,25)
def zlob(x0,x1,y0,y1,z0,z1,mat=D,kolor=None,n=None,g=.03): # płyta z pionowymi żłobkami od przodu, jak lada
    n=n or round((x1-x0)/.145); w=(x1-x0)/n; P=[(x0+w*(i+q),z0+h) for i in range(n) for q,h in ((.03,0),(.68,0),(.80,g),(.91,g))]+[(x1,z0+g),(x1,z1),(x0,z1)]; loft([(y0,P),(y1,P)],mat,kolor,30)
def ekran(x,y,z,w,h,k=K['czern'],mat=G,km=None,o=.03): # ekran lub tabliczka z ramką na licu z
    fr=lambda p:(p[0],p[2],z-p[1]); loft([(-.005,pierscien(w/2,h/2,.04,1,x,y)),(.022,pierscien(w/2-.008,h/2-.008,.035,1,x,y))],C,k,40,fr,False); loft([(.015,pierscien(w/2-o,h/2-o,.03,1,x,y)),(.030,pierscien(w/2-o-.02,h/2-o-.02,.02,1,x,y))],mat,km,85,fr,False)
def zegarek(x,y,z,r,k=K['biel'],kw=K['cegla'],a=.6): # duży miernik wskazówkowy
    wal(x,y,z+.005,r,.03,'z',C,K['czern'],10,.006); wal(x,y,z-.02,r*.8,.01,'z',C,k,10,0)
    with gr(rz(x,y,a)): klocek(x-r*.09,x+r*.09,y-.01,y+r*.66,z-.036,z-.026,C,kw)
def kratka(x0,x1,y0,y1,z,n=4,k=K['czern'],tyl=False): # kilka grubych szczelin
    h=(y1-y0)/n
    for i in range(n): a,b=(z-.008,z+.01) if not tyl else (z-.01,z+.008); klocek(x0,x1,y0+h*(i+.22),y0+h*(i+.78),a,b,C,k)
# ================= KINO =================
@mebel
def c_fotele_kinowe():
    n=6; w=.56; X=[(i-(n-1)/2)*w for i in range(n)]
    for i,x in enumerate(X):
        with gr(rx(.40,.10,.24)): pl([(x-.215,.38),(x+.215,.38),(x+.240,.74),(x+.165,.93),(x-.165,.93),(x-.240,.74)],.02,.14,O,None,.04); pl([(x-.19,.35),(x+.19,.35),(x+.205,.72),(x+.14,.87),(x-.14,.87),(x-.205,.72)],.12,.17,D,None,.012)
        if i==4: bryla(x-.225,x+.225,.36,.49,-.34,.12,O,.08,.045,kat=85,n=1)
        else:
            with gr(rx(.42,.0,-.10)): bryla(x-.225,x+.225,.36,.80,-.10,.03,O,.08,.045,kat=85,n=1)
    for i in range(n+1):
        x=(i-n/2)*w; prf([(-.14,0),(.20,0),(.12,.18),(.16,.56),(-.24,.58),(-.20,.46),(-.05,.34),(-.05,.16)],x-.028,x+.028,D,None,.0); prf([(-.33,.55),(-.33,.60),(-.27,.65),(.18,.60),(.18,.55)],x-.045,x+.045,D,None,.015)
def _stopien(h,z0,z1): # pełna bryła widowni: wykładzina i drewniany nosek; wymiary co do milimetra
    prf([(z0+.015,0),(z0+.015,h-.06),(z0+.05,h-.06),(z0+.05,h),(z1,h),(z1,0)],-4.17,4.17,C,K['niebieski'],0); klocek(-4.17,4.17,h-.06,h,z0,z0+.05,D)
for _q in (31,26,21,16,11,6):
    def _f(h=_q/10): _stopien(h,-.575,.575)
    _f.__name__=f'c_stopien_{_q}'; mebel(_f)
@mebel
def c_podest_kina(): _stopien(3.6,-.7,.7)
def _schodki(h):
    a=h/2; prf([(-.285,0),(-.285,a-.045),(-.25,a-.045),(-.25,a),(.015,a),(.015,h-.045),(.05,h-.045),(.05,h),(.3,h),(.3,0)],-.5,.5,C,K['niebieski'],0)
    for y,z in ((a,-.3),(h,0)): klocek(-.5,.5,y-.045,y,z,z+.05,D); klocek(-.42,.42,y-.085,y-.055,z+.008,z+.02,S)
@mebel
def c_schodek(): _schodki(.4)
@mebel
def c_schodki_widowni(): _schodki(.333)
@mebel
def c_ekran_kina():
    bryla(-3.02,3.02,0,.26,-.14,.10,D,.04,.02); klocek(-3.62,3.62,0,.24,.03,.13,C,K['czern']); bryla(-3.62,3.62,.22,3.62,.03,.14,C,.05,.02,kolor=K['czern']); loft([(q,pierscien(3.50-o,1.55-o,.12,1,0,1.95)) for q,o in ((0,0),(.02,.02))],C,K['biel'],40,lambda p:(p[0],p[2],.035-p[1]),False)
    for s in (-1,1): a,b=sorted((s*3.86,s*2.98)); zas(a,b,0,3.62,-.08,.035,5,C,K['cegla'],.05,.95); bryla(min(s*3.90,s*2.96),max(s*3.90,s*2.96),1.18,1.32,-.165,.03,C,.03,.012,kolor=K['musztarda'])
    zas(-3.86,3.86,3.34,3.70,-.150,.018,16,C,K['cegla2'],.03); bryla(-3.90,3.90,3.66,3.92,-.19,.15,D,.05,.03)
# ================= SALON GIER =================
@mebel
def c_fliper():
    k=K['cegla']; y=lambda z:.84+(z+.70)*.13 # pole gry pochylone ku graczowi
    prf([(-.70,.58),(-.70,y(-.70)),(.62,y(.62)),(.62,.50),(.30,.50)],-.30,.30,C,K['krem'],0)
    for s in (-1,1): prf([(-.70,.56),(-.76,.70),(-.74,.95),(.50,1.12),(.72,1.12),(.72,.48),(.30,.48),(.10,.56)],min(s*.28,s*.365),max(s*.28,s*.365),C,k,.022)
    bryla(-.36,.36,.56,.96,-.76,-.68,C,.03,.02,kolor=k); bryla(-.37,.37,.92,.98,-.79,-.68,M,.03,.02)
    with gr(lambda v:(v[0],v[1]+y(v[2]),v[2])):
        klocek(-.285,.285,-.01,.012,.16,.48,C,K['niebieski'])
        for x,z in ((-.13,.33),(.13,.33),(0,.13)): toczone([(.045,0),(.045,.05),(.085,.06),(.075,.09),(0,.10)],C,K['musztarda'],8,x,z)
        for s in (-1,1):
            with gr(obrot_y(s*28,s*.17,0,-.46)): bryla(min(0,-s*.14)-.02,max(0,-s*.14)+.02,0,.055,-.028,.028,C,.025,.01,kolor=K['granat'],n=1)
            with gr(obrot_y(s*30,s*.225,0,-.33)): klocek(-.025,.025,0,.05,-.14,.12,C,K['granat'])
    klocek(-.29,.29,.50,1.10,.66,.735,C,k); pl([(-.33,1.06),(.33,1.06),(.37,1.30),(.37,1.62),(.27,1.76),(-.27,1.76),(-.37,1.62),(-.37,1.30)],.46,.74,C,k,.03); ekran(0,1.42,.462,.62,.52,K['krem'],C,K['granat'],.04)
    for i in range(5): a=pi*(i+.5)/5; przod([(cos(a)*.09,1.24+sin(a)*.09),(cos(a-.14)*.25,1.24+sin(a-.14)*.25),(cos(a+.14)*.25,1.24+sin(a+.14)*.25)],.418,.436,C,K['musztarda'])
    wal(0,1.24,.44,.075,.03,'z',S,None,8,0)
    wal(.22,.74,-.75,.022,.05,'z',M,None,6,0); kul(.22,.74,-.81,.04,K['czern'],n=6)
    for s in (-1,1): wal(s*.34 if s>0 else -.38,.80,-.58,.035,.04,'x',C,K['musztarda'],6,0)
    for s in (-1,1):
        for z,h in ((-.64,.62),(.60,.54)): rurka([(s*.31,h,z),(s*.345,.03,z+(.03 if z>0 else -.03))],[.055,.034],M,None,4); wal(s*.345,0,z+(.03 if z>0 else -.03),.045,.035,'y',C,K['czern'],6,0)
@mebel
def c_automat():
    P=[(-.32,.02),(-.32,.78),(-.40,.90),(-.38,.98),(-.13,1.06),(-.03,1.42),(-.30,1.50),(-.30,1.75),(.24,1.75),(.37,1.58),(.37,.02)]
    for s in (-1,1): prf(P,min(s*.28,s*.35),max(s*.28,s*.35),C,K['niebieski'],.018)
    prf([(-.28,.08),(-.28,.80),(-.355,.905),(-.10,1.02),(.01,1.42),(.01,1.70),(.23,1.71),(.34,1.56),(.34,.08)],-.29,.29,C,K['krem'],0); klocek(-.29,.29,0,.10,-.25,.33,C,K['czern'])
    with gr(rx(1.04,-.09,.27)): ekran(0,1.235,-.082,.52,.36,K['czern'],G,None,.05); [klocek(x-.03,x+.03,y-.022,y+.022,-.122,-.108,C,k) for x,y,k in ((-.12,1.31,K['musztarda']),(0,1.31,K['musztarda']),(.12,1.31,K['musztarda']),(.04,1.155,K['biel']))]
    bryla(-.29,.29,1.49,1.71,-.285,.02,S,.03,.02); klocek(-.29,.29,1.695,1.735,-.27,.235,C,K['krem'])
    for x in (-.16,0,.16): wal(x,1.605,-.27,.045,.035,'z',C,K['cegla'],8,.006)
    ma=lambda v:(v[0],v[1]+.955+(v[2]+.27)*.42,v[2])
    with gr(ma): wal(-.13,-.02,-.25,.05,.03,'y',C,K['czern'],8,0); rurka([(-.13,0,-.25),(-.13,.09,-.26)],.013,M,n=5); kul(-.13,.115,-.262,.04,K['cegla'],n=8); [wal(x,-.02,z,.036,.045,'y',C,K['musztarda'],8,.008) for x,z in ((.05,-.27),(.17,-.24))]
    front(-.16,.16,.26,.60,-.282,C,.03,.04,K['niebieski']); wal(0,.47,-.31,.035,.02,'z',M,None,8,0); klocek(-.06,.06,.32,.39,-.318,-.30,C,K['czern'])
    kratka(-.18,.18,1.05,1.35,.34,3,tyl=True)
@mebel
def c_pilkarzyki():
    for s in (-1,1): bryla(-.70,.70,.62,.92,min(s*.33,s*.41),max(s*.33,s*.41),D,.035,.02); bryla(min(s*.62,s*.70),max(s*.62,s*.70),.62,.92,-.36,.36,D,.03,.02); klocek(min(s*.612,s*.63),max(s*.612,s*.63),.76,.86,-.12,.12,C,K['czern'])
    klocek(-.64,.64,.60,.75,-.36,.36,C,K['szalwia']); klocek(-.015,.015,.745,.755,-.33,.33,C,K['biel']); wal(0,.74,0,.09,.0145,'y',C,K['biel'],10,0); kul(.12,.775,.06,.028,K['biel'],n=6)
    nogi(.58,.29,.64,g=.06,d=.042,rozchyl=.05)
    for i,x in enumerate((-.42,-.14,.14,.42)):
        s=-1 if i in (0,2) else 1; k=K['granat'] if s<0 else K['musztarda']; rurka([(x,.86,-.50+(.06 if s>0 else 0)),(x,.86,.50-(.06 if s<0 else 0))],.014,M,n=6); rurka([(x,.86,s*.44),(x,.86,s*.565)],.03,C,K['czern'],6)
        for z in ((-.16,.16) if i in (0,3) else (-.21,0,.21)): klocek(x-.028,x+.028,.765,.915,z-.035,z+.035,C,k); kul(x,.935,z,.033,K['krem'],n=6)
@mebel
def c_szafa_grajaca():
    pl(luk(.47,1.45,.40),-.18,.285,D,None,.035); pl(luk(.42,1.39,.36,.10),-.225,-.16,S,None,.02); pl(luk(.345,1.31,.295,.12),-.255,-.18,D,None,.012)
    pl(luk(.29,1.26,.25,.86),-.268,-.24,C,K['granat'],.006); wal(0,1.05,-.262,.165,.02,'z',C,K['czern'],12,.004); wal(0,1.05,-.28,.06,.008,'z',C,K['cegla'],8,0); rurka([(.23,.92,-.262),(.23,.92,-.30),(.21,1.10,-.30),(.10,1.12,-.292)],.013,M,n=5)
    prf([(-.36,.64),(-.36,.70),(-.235,.84),(-.20,.84),(-.20,.60),(-.28,.60)],-.42,.42,C,K['krem'],.018)
    for i in range(6): x=-.30+i*.12; prf([(-.345,.71),(-.365,.735),(-.272,.835),(-.25,.812)],x-.042,x+.042,C,(K['cegla'],K['niebieski'])[i%2],0)
    zlob(-.30,.30,.15,.56,-.285,-.24,C,K['krem'],5); klocek(-.44,.44,0,.06,-.24,.27,L)
    kratka(-.25,.25,.25,.75,.285,4,tyl=True)
# ================= LADY I BAR =================
def _lada(w,h,d):
    klocek(-w/2+.05,w/2-.05,0,.12,-d/2+.10,d/2-.06,L); zlob(-w/2+.02,w/2-.02,.10,h-.06,-d/2+.045,-d/2+.13)
    for s in (-1,1): bryla(min(s*(w/2-.09),s*(w/2-.02)),max(s*(w/2-.09),s*(w/2-.02)),.10,h-.06,-d/2+.10,d/2-.03,D,.02,.01,n=1)
    klocek(-w/2+.08,w/2-.08,.10,.17,-d/2+.12,d/2-.05,D); klocek(-w/2+.08,w/2-.08,.55,.61,-d/2+.12,d/2-.05,D); bryla(-w/2,w/2,h-.08,h,-d/2,d/2,L,.07,.026)
@mebel
def c_lada():
    _lada(1.3,1.08,.6)
    for x,a,k in ((-.36,.16,K['piasek2']),(.02,.14,K['niebieski']),(.38,.14,K['krem'])): bryla(x-a,x+a,.165,.42,-.10,.20,C,.03,.02,kolor=k,n=1)
    for s in (-1,1): bryla(s*.29-.26,s*.29+.26,.86,1.02,-.10,.262,D,.02,.012,n=1); wal(s*.29,.94,.30,.032,.05,'z',M,None,8,.006)
def butla(x,y,z,k,h=.32,r=.05): toczone([(r,0),(r,h*.55),(r*.38,h*.76),(r*.38,h)],C,k,6,x,z,y)
def szklanka(x,y,z,r=.04,h=.10): toczone([(r*.8,0),(r,h)],G,None,6,x,z,y)
@mebel
def c_bar():
    _lada(1.8,1.12,.62); rurka([(-.84,.24,-.33),(.84,.24,-.33)],.026,M,n=8)
    for x in (-.70,0,.70): rurka([(x,.24,-.33),(x,.24,-.24)],.02,M,n=6)
    for x,k in ((-.60,K['butelka']),(-.40,K['bordo']),(-.20,K['musztarda2'])): butla(x,.60,.06,k)
    for x in (.15,.30,.45,.60): szklanka(x,.60,.08)
    bryla(.10,.70,.16,.40,-.10,.18,C,.03,.02,kolor=K['piasek2'],n=1)
@mebel
def c_zaplecze_baru():
    klocek(-.86,.86,0,.10,-.12,.18,L); bryla(-.90,.90,.08,.84,-.16,.21,D,.03,.015,n=1); bryla(-.92,.92,.82,.90,-.22,.21,L,.04,.024,n=1)
    for i in range(3): x=(i-1)*.585; front(x-.27,x+.27,.14,.78,-.158,g=.03); galka(x+(.19 if i<2 else -.19),.60,-.18,.032)
    klocek(-.86,.86,.88,2.02,.15,.21,D); klocek(-.80,.80,.98,1.95,.138,.155,G)
    for s in (-1,1): bryla(min(s*.90,s*.82),max(s*.90,s*.82),.88,2.04,-.06,.21,D,.02,.01,n=1)
    bryla(-.92,.92,2.02,2.12,-.11,.21,D,.04,.024,n=1); klocek(-.75,.75,1.995,2.03,-.06,.02,S)
    for y in (1.26,1.64): bryla(-.84,.84,y-.03,y+.03,-.05,.145,D,.012,.01,n=1)
    B=(K['butelka'],K['bordo'],K['musztarda2'],K['krem'],K['niebieski'],K['butelka'],K['musztarda2'],K['bordo'])
    for i in range(8): butla(-.66+(i%4)*.18 if i<4 else .12+(i%4)*.18,1.29 if i<4 else 1.67,.05,B[i],.30,.052)
    for x in (.12,.30,.48,.66): szklanka(x,1.29,.05,.045,.12)
    for x in (-.60,-.40): szklanka(x,1.67,.05,.045,.12)
    toczone([(.06,0),(.075,.16),(.05,.20),(.045,.27),(0,.28)],M,None,8,0,-.02,.885)
# ================= KRĘGIELNIA =================
@mebel
def c_tor(): # rozbieg od strony gracza (+z), dalej tor między rynnami; powierzchnia i wymiary bez zmian
    klocek(-.55,.55,0,.12,4.9,9.3,D); V=[(x,y,z) for z in (-9.3,4.9) for x,y in ((-.55,0),(-.55,.12),(-.53,.12),(-.5,.05),(-.44,.05),(-.41,.12),(.41,.12),(.44,.05),(.5,.05),(.53,.12),(.55,.12),(.55,0))]
    s=lambda i:[i,i+12,i+13,i+1]; dodaj(V,[s(5)],D); dodaj(V,[s(i) for i in (2,3,4,6,7,8)],C,None,20,K['granat']); dodaj(V,[s(i) for i in (0,1,9,10)]+[list(range(12))],D,None,20)
    klocek(-.41,.41,.10,.1225,4.80,4.90,C,K['bordo'])
    for i in range(-1,2): x=i*.24; z=.6+abs(i)*.45; dodaj([(x-.07,.1225,z+.42),(x+.07,.1225,z+.42),(x,.1225,z-.10)],[[0,1,2]],C,None,20,K['bordo'])
    for i in range(-2,3): dodaj([(i*.18+cos(a)*.035,.1225,8.6+sin(a)*.035) for a in np.arange(6)*pi/3],[list(range(6))[::-1]],C,None,20,K['bordo'])
def kregiel(x,y,z,s=1,n=6): # biały kręgiel z jednym pasem
    P=[(.030,0),(.062,.13),(.030,.25),(.026,.27),(.026,.30),(.036,.335),(.022,.37),(0,.38)]; P=[(a*s,b*s) for a,b in P]; toczone(P[:3],C,K['biel'],n,x,z,y,kat=80); toczone(P[2:5],C,K['cegla'],n,x,z,y,kat=80); toczone(P[4:],C,K['biel'],n,x,z,y,kat=80)
@mebel
def c_maszyna_kregli(): # przód (−z) ku graczowi: maska ze słońcem i dużym kręglem, pod nią ustawione kręgle
    for s in (-1,1): bryla(min(s*.55,s*.46),max(s*.55,s*.46),0,1.70,-.62,.63,C,.04,.02,kolor=K['krem'],n=1)
    prf([(-.63,1.62),(-.67,1.70),(-.58,1.80),(.56,1.80),(.65,1.70),(.65,1.62)],-.57,.57,C,K['cegla'],.025); klocek(-.47,.47,.62,1.66,-.56,-.50,C,K['granat'])
    for i in range(7): # promienie w obrębie maski
        a=pi*(i+.5)/7; q=lambda b,R:(lambda t:(cos(b)*t,.76+sin(b)*t))(min(.45/max(abs(cos(b)),1e-6),.86/sin(b))); przod([(cos(a)*.10,.76+sin(a)*.10),q(a-.12,2),q(a+.12,2)],-.578,-.55,C,K['musztarda'])
    kregiel(0,.76,-.55,2.0,8); bryla(-.47,.47,.58,.74,-.64,-.50,C,.04,.03,kolor=K['cegla'])
    klocek(-.47,.47,.02,1.60,.36,.42,C,K['czern'])
    for r in range(4):
        for i in range(r+1): kregiel((i-r/2)*.24,0,-.36+r*.19,.95,5)
    klocek(-.47,.47,.06,1.66,.41,.60,C,K['krem'])
    for s in (-1,1): front(min(s*.02,s*.42),max(s*.02,s*.42),.14,1.02,0,C,.03,.05,K['niebieski']); P,*q=CZ[-1]; CZ[-1]=(np.array([(-v[0],v[1],-v[2]+.60) for v in P]),*q); wal(s*.08,.60,.65,.035,.04,'z',M,None,8,0)
    wal(-.18,1.34,.61,.17,.05,'z',C,K['czern'],10,.01); wal(-.18,1.34,.635,.07,.05,'z',M,None,8,0); wal(.24,1.34,.61,.10,.05,'z',C,K['czern'],10,.01); wal(.24,1.34,.635,.045,.05,'z',M,None,8,0)
@mebel
def c_podajnik_kul(): # kule wracają spod zaokrąglonej osłony na rynnę
    bryla(-.17,.17,0,.09,-.56,.56,L,.05,.01); prf([(-.50,.07),(-.61,.44),(.60,.44),(.50,.07)],-.21,.21,D,None,.03)
    for s in (-1,1): bryla(min(s*.20,s*.28),max(s*.20,s*.28),.40,.60,-.40,.65,C,.035,.03,kolor=K['krem'],n=1)
    klocek(-.21,.21,.40,.50,-.40,.60,C,K['granat']); bryla(-.28,.28,.40,.62,.57,.65,C,.04,.03,kolor=K['krem'],n=1)
    prf([(-.61,.36),(-.18,.40),(-.18,.66),(-.27,.78),(-.48,.78),(-.65,.62)],-.31,.31,C,K['cegla'],.04); klocek(-.15,.15,.46,.68,-.19,-.172,C,K['czern'])
    for z,k in ((-.06,'granat'),(.17,'musztarda'),(.40,'niebieski')): kul(0,.605,z,.118,K[k],n=10)
@mebel
def c_regal_kul():
    for s in (-1,1): prf([(-.25,0),(-.27,.10),(-.22,.44),(.05,.62),(.10,1.0),(.25,1.0),(.25,0)],min(s*.75,s*.67),max(s*.75,s*.67),D,None,.025)
    klocek(-.69,.69,.04,.96,.19,.235,D)
    B=['granat','musztarda','cegla','niebieski']
    for j,(y,z) in enumerate(((.12,-.06),(.50,.03))):
        with gr(rx(y,z,-.0)): bryla(-.70,.70,y,y+.08,z-.17,.20,D,.02,.015,n=1); bryla(-.70,.70,y+.05,y+.14,z-.20,z-.14,D,.02,.02,n=1)
        for i in range(5): kul(-.53+i*.265,y+.195,z-.005,.122,K[B[(i*(1+j)+j)%4]],n=8)
def but(x,y,z,k,s=1): # but do kręgli, noskiem ku przodowi
    a=.042; R=[(0,[(x+u,z+w) for u,w in ((a,.13),(-a,.13),(-a,-.09),(-a*.5,-.14),(a*.5,-.14),(a,-.09))])]; P=R[0][1]
    klocek(x-a-.004,x+a+.004,y,y+.022,z-.135,z+.135,C,K['krem']); c=lambda f,zt:[(x+(u-x)*f,min(max(w,z-.13),z+.125) if w>z+.0 else z-.13+(w-z+.14)*zt) for u,w in P]
    loft([(y+.02,P),(y+.06,c(.95,1.0)),(y+.125,[(x+(u-x)*.8,z+.12 if w>z else z-.005) for u,w in P])],C,k,70)
@mebel
def c_regal_butow():
    klocek(-.60,.60,0,.10,-.13,.16,L); klocek(-.62,.62,.08,1.64,.14,.18,D); bryla(-.66,.66,1.60,1.70,-.20,.20,D,.05,.028)
    for i in range(4): x=(-.61,-.205,.205,.61)[i]; g=.035 if i in (0,3) else .022; klocek(x-g,x+g,.08,1.62,-.18,.17,D)
    Y=[.08+i*.38 for i in range(4)]
    for y in Y: klocek(-.60,.60,y,y+.05,-.17,.16,D)
    for j,y in enumerate(Y):
        for i in range(3):
            if (i,j) in ((1,1),(2,3)): continue
            k=K[('cegla','niebieski','musztarda')[(i+j)%3]]; x=(i-1)*.405
            for s in (-1,1): but(x+s*.075,y+.048,-.01,k)
@mebel
def c_stol_punktow():
    nogi(.34,.16,.70,g=.05,d=.034,rozchyl=.05); bryla(-.36,.36,.62,.76,-.18,.20,D,.04,.02)
    with gr(lambda v:(v[0],v[1]+.24*v[2],v[2])):
        bryla(-.45,.45,.755,.83,-.25,.25,D,.07,.024); bryla(-.40,.40,.82,.86,-.245,-.205,D,.015,.012,n=1); klocek(-.36,.02,.825,.837,-.17,.19,C,K['biel'])
        for i in range(3): klocek(-.31,-.03,.836,.841,-.10+i*.09,-.065+i*.09,C,K['niebieski'])
        rurka([(.10,.845,-.10),(.24,.845,-.15),(.27,.845,-.161)],[.018,.018,.003],C,K['musztarda'],6)
    wal(.33,.85,.15,.075,.03,'y',C,K['granat'],8,.008); rurka([(.33,.87,.16),(.33,.96,.16)],.016,M,n=6); klosz(.90,1.03,.105,.06,.33,.145,8)
@mebel
def c_ping_pong():
    bryla(-1.37,1.37,.69,.755,-.76,.76,C,.03,.01,kolor=K['biel'],n=1)
    for sx in (-1,1):
        for sz in (-1,1): klocek(min(sx*.03,sx*1.335),max(sx*.03,sx*1.335),.75,.762,min(sz*.013,sz*.725),max(sz*.013,sz*.725),C,K['niebieski'])
    for s in (-1,1): bryla(s*.68-.50,s*.68+.50,.60,.70,-.60,.60,D,.03,.02,n=1); [noga(s*x,z,.62,g=.055,d=.04,rozchyl=.04) for x in (.28,1.08) for z in (-.5,.5)]
    klocek(-.012,.012,.76,.865,-.74,.74,C,K['szary2']); bryla(-.018,.018,.86,.915,-.76,.76,C,.01,.008,kolor=K['biel'],n=1); [bryla(-.04,.04,.66,.92,min(s*.74,s*.79),max(s*.74,s*.79),M,.015,.012,n=1) for s in (-1,1)]
    for x,z,a in ((.85,.28,35),(-.75,-.28,215)):
        with gr(obrot_y(a,x,.76,z)): wal(0,0,0,.105,.03,'y',C,K['cegla'],10,.008); bryla(-.02,.02,.0,.032,.09,.21,D,.012,.01,n=1)
    kul(.62,.79,-.18,.032,K['musztarda'],n=8)
# ================= PARKIET I SCENA (wymiary co do milimetra) =================
def parkiet(w,n):
    h=.02; g=.12; a=w/2-g; s=2*a/n; V=[];F=[];U=[]
    for i in range(n):
        for j in range(n): x,z=-a+i*s,-a+j*s; q=[(x,h,z),(x,h,z+s),(x+s,h,z+s),(x+s,h,z)]; F.append([len(V)+c for c in range(4)]); V+=q; U.append([((v[0]/1.2,v[2]/1.2) if (i+j)%2 else (v[2]/1.2,v[0]/1.2)) for v in q])
    dodaj(V,F,D,U,20)
    for s_ in (-1,1): klocek(-w/2,w/2,0,h,min(s_*a,s_*w/2),max(s_*a,s_*w/2),L); klocek(min(s_*a,s_*w/2),max(s_*a,s_*w/2),0,h,-a,a,L)
@mebel
def c_parkiet(): parkiet(5,8)
@mebel
def c_parkiet_duzy(): parkiet(7.6,12)
def _podium(w,d,h):
    klocek(-w/2+.08,w/2-.08,0,.07,-d/2+.12,d/2-.05,C,K['czern']); zlob(-w/2+.03,w/2-.03,.05,h-.05,-d/2+.04,d/2-.02,D,None,round(w/.22),.035)
    klocek(-w/2,w/2,h-.07,h,-d/2+.12,d/2,D); bryla(-w/2,w/2,h-.07,h,-d/2,-d/2+.12,L,.02,.02,n=1)
@mebel
def c_estrada(): _podium(4.4,2.4,.35)
@mebel
def c_scena(): _podium(7.8,3.2,.4)
# ================= INSTRUMENTY =================
def klawisze(x0,x1,y,z0,z1,okt=2): # duże klawisze: biała płyta z rowkami, czarne grupami po dwa i trzy
    n=7*okt; w=(x1-x0)/n; klocek(x0,x1,y,y+.03,z0,z1,C,K['biel'])
    for i in range(n):
        if i%7 in (0,1,3,4,5): x=x0+(i+1)*w; klocek(x-w*.27,x+w*.27,y+.02,y+.052,z0+(z1-z0)*.40,z1,C,K['czern'])
        elif i<n-1: x=x0+(i+1)*w; klocek(x-.004,x+.004,y+.02,y+.0315,z0+.004,z1,C,K['czern'])
def nuty(y,z,a,w=.21,h=.27): # rozłożony zeszyt z nutami oparty o pulpit
    with gr(rx(y,z,a)):
        for s in (-1,1):
            klocek(min(s*.003,s*w),max(s*.003,s*w),y,y+h,z-.015,z,C,K['biel']); [klocek(s*w/2-.065,s*w/2+.065,y+h*q-.011,y+h*q+.011,z-.019,z-.01,C,K['granat']) for q in (.35,.65)]
@mebel
def c_pianino():
    prf([(-.02,.05),(-.02,.80),(.03,1.16),(.30,1.16),(.30,.05)],-.71,.71,D,None,.02); klocek(-.68,.68,0,.07,.02,.27,L); prf([(-.04,1.14),(-.02,1.20),(.05,1.24),(.29,1.24),(.32,1.20),(.32,1.14)],-.76,.76,D,None,.015)
    bryla(-.74,.74,.55,.65,-.31,.02,D,.05,.025,n=1); klawisze(-.65,.65,.645,-.275,-.09); prf([(-.10,.64),(-.09,.76),(-.03,.82),(.02,.82),(.02,.64)],-.68,.68,D,None,.012)
    for s in (-1,1): prf([(-.33,.54),(-.34,.66),(-.27,.76),(-.12,.80),(.0,.92),(.02,.92),(.02,.54)],min(s*.75,s*.655),max(s*.75,s*.655),D,None,.022); noga(s*.64,-.23,.57,g=.055,d=.038,rozchyl=.03)
    with gr(lambda v:(v[0],v[1],v[2]+.139*(v[1]-.80))): front(-.62,.62,.90,1.11,-.016,g=.02); bryla(-.32,.32,.83,.875,-.11,.0,D,.02,.012,n=1)
    nuty(.87,-.085,.16,.19,.23)
    for x in (-.08,.08): bryla(x-.03,x+.03,.05,.09,-.13,.0,M,.02,.012,n=1)
@mebel
def c_fortepian(): # prosta krawędź basowa z lewej (−x), pokrywa uchylona na podpórce
    k=K['czern']; P=[(-.74,-.62),(-.74,.80),(-.62,.95),(-.38,.95),(-.20,.80),(-.02,.46),(.22,.26),(.58,.16),(.74,.0),(.74,-.62)]
    wyciag(P,.58,.88,C,.025,1,True,True,k); wyciag([(x*.92,z*.94-.01) for x,z in P],.87,.888,C,0,1,True,False,K['miod'])
    for i in range(6): x=-.56+i*.18; z1=(.76,.78,.56,.30,.16,.10)[i]; klocek(x-.008,x+.008,.885,.897,-.46,z1,M)
    bryla(-.75,.75,.58,.69,-.95,-.55,C,.05,.025,kolor=k); klawisze(-.65,.65,.68,-.92,-.74); klocek(-.67,.67,.66,.88,-.74,-.58,C,k)
    for s in (-1,1): prf([(-.96,.59),(-.97,.72),(-.88,.86),(-.70,.92),(-.58,.92),(-.58,.59)],min(s*.76,s*.655),max(s*.76,s*.655),C,k,.025)
    klocek(-.34,.34,.87,.90,-.66,-.52,C,k); nuty(.895,-.60,.22,.20,.22)
    with gr(rz(-.74,.89,.145)): wyciag([(x,max(z,-.50)) for x,z in P],.885,.925,C,.012,1,True,True,k)
    rurka([(.56,.87,.0),(.50,1.075,.0)],.018,D,n=4)
    for x,z in ((-.58,-.68),(.58,-.68),(-.44,.66)): toczone([(.045,.06),(.05,.16),(.09,.50),(.09,.60)],C,k,8,x,z); wal(x,0,z,.05,.07,'y',M,None,8,.012)
    bryla(-.13,.13,.12,.20,-.68,-.56,C,.03,.02,kolor=k,n=1); [rurka([(s*.07,.19,-.62),(s*.07,.60,-.58)],.022,C,k,4) for s in (-1,1)]; [bryla(x-.028,x+.028,.13,.165,-.78,-.66,M,.02,.01,n=1) for x in (-.06,.06)]
@mebel
def c_taboret():
    nogi(.18,.11,.38,g=.045,d=.032,rozchyl=.04); bryla(-.23,.23,.33,.41,-.16,.16,D,.05,.015,n=1); poduszka(-.25,.25,.39,.49,-.18,.18,r=.08,puch=.02)
@mebel
def c_pulpit():
    for i in range(3): a=i*2.094+pi/2; rurka([(0,.36,0),(cos(a)*.22,.02,sin(a)*.19)],[.03,.024],M,CM,4)
    rurka([(0,.22,0),(0,.98,.02)],.026,M,CM,4)
    with gr(rx(.92,0,.38)): pl([(-.22,.89),(.22,.89),(.26,.96),(.26,1.14),(.18,1.23),(-.18,1.23),(-.26,1.14),(-.26,.96)],-.01,.025,C,K['czern'],.008); bryla(-.25,.25,.88,.93,-.07,.02,C,.015,.012,kolor=K['czern'],n=1)
    nuty(.925,-.014,.38,.20,.24)
@mebel
def c_mikrofon():
    toczone([(.20,0),(.21,.025),(.16,.055),(.035,.07),(.026,.10),(.022,1.36),(0,1.37)],M,None,8); wal(0,.92,0,.04,.08,'y',M,CM,8,.008)
    with gr(rx(1.37,0,-.55)): toczone([(0,1.33),(.032,1.33),(.045,1.45),(.045,1.47)],M,CM,8); toczone([(.05,1.46),(.075,1.49),(.075,1.55),(.045,1.60),(0,1.605)],M,None,8,kat=60)
def beben(x,y,z,r,h,k,mac=None): # korpus z jasnym naciągiem i dwiema obręczami
    with gr(mac or nic): wal(x,y,z,r,h,'y',C,k,8,0); [toczone([(r+.004,q),(r+.018,q),(r+.018,q+.034),(r-.03,q+.034)],M,None,8,x,z,y) for q in (-.012,h-.022)]; toczone([(r-.022,h-.01),(r-.022,h+.018),(0,h+.021)],C,K['krem'],8,x,z,y)
def talerz(x,z,h,r,a): # talerz perkusyjny na statywie
    rurka([(x,.0,z),(x,h,z)],.02,M,n=4); toczone([(.12,0),(.10,.03),(.02,.07)],M,None,6,x,z)
    with gr(rx(h,z,a)): toczone([(r,h-.014),(r,h),(r*.32,h+.035),(r*.22,h+.06),(0,h+.066)],C,K['musztarda'],8,x,z,kat=40)
@mebel
def c_perkusja():
    k=K['cegla']; R=.31; f=lambda p:(p[0],.302+p[2],-.10-p[1]); toczone([(R-.012,-.20),(R,-.19),(R,.21)],C,k,8,mac=f); toczone([(R-.03,.20),(R+.015,.20),(R+.015,.25),(R-.03,.25)],M,None,8,mac=f); toczone([(R-.02,.18),(R-.02,.255),(0,.265)],C,K['krem'],8,mac=f); toczone([(.13,.25),(.13,.275)],C,K['granat'],8,mac=f)
    for s in (-1,1): rurka([(s*.24,.26,-.20),(s*.36,.02,-.27)],.024,M,n=4); beben(s*.19,.67,-.08,.155,.17,k,rx(.72,-.08,.28)); rurka([(s*.05,.52,-.05),(s*.13,.74,-.05)],.026,M,n=4)
    beben(.47,.16,.18,.20,.36,k); [klocek(.47+cos(b)*.205-.018,.47+cos(b)*.205+.018,0,.34,.18+sin(b)*.205-.018,.18+sin(b)*.205+.018,M) for b in (.4,2.5,4.6)]
    beben(-.45,.50,.18,.17,.13,K['krem']); rurka([(-.45,0,.18),(-.45,.51,.18)],.026,M,n=4); toczone([(.14,0),(.11,.03),(.02,.07)],M,None,8,-.45,.18)
    talerz(-.54,-.28,1.02,.23,-.25); talerz(.52,-.28,1.12,.25,-.25)
    toczone([(.14,0),(.12,.03),(.03,.07),(.028,.42)],M,None,8,0,.46); toczone([(.12,.40),(.165,.43),(.165,.47),(.13,.50),(0,.51)],C,K['granat'],8,0,.46,kat=60)
# ================= PROJEKTORNIA, RADIOWĘZEŁ =================
@mebel
def c_projektor(): # dwie wielkie szpule nad głowicą, obiektyw ku −z
    bryla(-.27,.27,0,.10,-.42,.46,C,.09,.03,kolor=K['czern']); prf([(-.32,.08),(.34,.08),(.20,.30),(.16,.70),(-.18,.70),(-.14,.30)],-.13,.13,C,K['cegla'],.03)
    prf([(-.34,.72),(-.36,1.02),(-.24,1.16),(.34,1.16),(.52,1.00),(.52,.72)],-.22,.22,C,K['krem'],.035); prf([(-.30,.63),(-.38,.70),(-.38,.76),(.54,.76),(.54,.70),(.44,.63)],-.24,.24,C,K['cegla'],.02)
    wal(0,.92,-.33,.115,.09,'z',M,None,8,.012); toczone([(.07,0),(.07,.06),(.095,.09),(.095,.18),(.078,.18)],C,K['czern'],8,mac=os_(0,.92,-.41,'z')); wal(0,.92,-.585,.066,.012,'z',G,None,8,0)
    for z in (-.23,.32): rurka([(0,1.08,z*.55+.04),(0,1.42,z)],[.06,.04],C,K['cegla'],4); szpula(-.03,1.44,z,.27,'x',M,K['granat'],.06); wal(-.075,1.44,z,.06,.05,'x',C,K['granat'],8,0)
    wal(.205,.93,-.10,.095,.05,'x',M,None,8,.01); rurka([(.25,.93,-.10),(.25,1.01,-.10)],.022,M,n=4); kul(.27,1.02,-.10,.04,K['cegla'],n=6); wal(.205,.90,.22,.06,.05,'x',C,K['czern'],8,.01)
    kratka(-.13,.13,.78,.98,.52,3,tyl=True)
@mebel
def c_stol_przewijania():
    nogi(.62,.20,.70,g=.055,d=.038,rozchyl=.05); bryla(-.75,.75,.70,.79,-.30,.30,D,.10,.026); bryla(-.64,.64,.20,.26,-.21,.21,D,.06,.015,n=1)
    for s in (-1,1): prf([(-.05,.77),(.02,1.12),(.10,1.12),(.18,.77)],s*.50-.055,s*.50+.055,C,K['cegla'],.015); szpula(s*.50,1.08,.04,.23,'z',M,K['granat'],.05); rurka([(s*.50+.11,1.14,-.01),(s*.50+.11,1.14,-.07)],.024,C,K['czern'],6)
    prf([(-.10,.77),(-.10,1.0),(-.02,1.08),(.12,1.08),(.18,.98),(.18,.77)],-.17,.17,C,K['krem'],.022); ekran(0,.925,-.098,.26,.15,K['czern'],S); galka(0,.815,-.10,.026,C,K['cegla'])
    bryla(-.15,.15,.78,.82,-.25,-.16,M,.02,.01,n=1)
    for x,n in ((-.38,2),(.05,1),(.42,3)): [wal(x,.25+i*.065,0,.165,.06,'y',(M,C)[i%2],(None,K['musztarda'])[i%2],8,.012) for i in range(n)]
def _szafa_ap(w,h,k): # szafa aparatury: ścięty przód u góry, cofnięty cokół
    prf([(-.17,.06),(-.20,.12),(-.20,h-.10),(-.10,h),(.18,h),(.24,h-.08),(.24,.06)],-w/2,w/2,C,k,.03); klocek(-w/2+.05,w/2-.05,0,.08,-.13,.20,C,K['czern'])
@mebel
def c_wzmacniacz():
    _szafa_ap(.6,1.7,K['granat']); front(-.25,.25,1.02,1.58,-.198,C,.03,.06,K['krem']); front(-.25,.25,.44,.98,-.198,C,.03,.06,K['krem']); front(-.25,.25,.15,.40,-.198,C,.03,.05,K['czern'])
    zegarek(0,1.39,-.225,.15,a=.7); [galka(x,1.13,-.222,.042,C,K['czern']) for x in (-.15,0,.15)]
    for x,a in ((-.115,.5),(.115,-.6)): zegarek(x,.83,-.225,.092,a=a)
    for x,k in ((-.15,'cegla'),(0,'musztarda'),(.15,'musztarda')): galka(x,.57,-.222,.042,C,K[k])
    for i in range(3): klocek(-.20,.20,.185+i*.065,.22+i*.065,-.232,-.222,M)
    kratka(-.18,.18,.40,1.1,.24,4,tyl=True)
def _konsola(k): # pulpit operatora: on siedzi od +z, plecy pulpitu patrzą na −z
    P=[(-.34,.02),(-.41,.90),(-.36,1.04),(-.27,1.09),(-.08,.90),(.38,.79),(.42,.70),(.18,.60),(.08,.30),(.14,.02)]
    for s in (-1,1): prf(P,min(s*.91,s*.82),max(s*.91,s*.82),D,None,.022)
    prf([(-.30,.08),(-.365,.90),(-.34,.99),(-.27,1.035),(-.085,.865),(.36,.755),(.36,.68),(.15,.58),(.06,.30),(.06,.08)],-.83,.83,C,k,0); klocek(-.80,.80,0,.10,-.27,.04,C,K['czern']); bryla(-.84,.84,.665,.755,.33,.42,L,.03,.03,n=1)
    return (lambda v:(v[0],.755+(.36-v[2])*.2472+v[1],v[2])),(lambda v:(-v[0],.865+v[2]*.68+v[1]*.733,-.085-v[2]*.733+v[1]*.68)) # f: pole płaskie (z hotelowe), g: skośne czoło (z od dołu do góry 0–.25)
def suwak(x,z0,z1,q,k): klocek(x-.012,x+.012,-.01,.004,z0,z1,C,K['czern']); bryla(x-.036,x+.036,0,.055,q-.03,q+.03,C,.014,.016,kolor=k,n=1)
def _plecy_konsoli():
    with gr(lambda v:(v[0],v[1],v[2]-.0793*(v[1]-.08))): kratka(-.50,.50,.32,.72,-.302,4)
@mebel
def c_konsola():
    f,g=_konsola(K['krem']); _plecy_konsoli()
    with gr(f):
        for i in range(5): suwak(-.24+i*.12,.02,.30,(.08,.16,.11,.22,.15)[i],K[('granat','granat','cegla','granat','musztarda')[i]])
        for s in (-1,1): wal(s*.58,-.01,.13,.165,.045,'y',C,K['czern'],8,.01); wal(s*.58,.03,.13,.06,.012,'y',C,K['cegla'],8,0); rurka([(s*.58+.19,.0,.02),(s*.58+.19,.06,.02),(s*.58+.17,.06,.12),(s*.58+.09,.05,.16)],.014,M,n=4)
    with gr(g):
        for x in (-.18,.18): wal(x,-.01,.125,.10,.03,'y',C,K['czern'],8,.006); wal(x,.015,.125,.08,.012,'y',C,K['biel'],8,0); klocek(x-.008,x+.008,.02,.034,.115,.19,C,K['cegla'])
        for s in (-1,1): [wal(s*x,-.01,.125,.036,.05,'y',C,K['granat'],8,.008) for x in (.42,.58)]
    rurka([(.70,.95,-.18),(.70,1.10,-.16),(.66,1.14,-.06)],.018,M,n=4); kul(.655,1.13,-.03,.045,K['czern'],n=8)
@mebel
def c_konsola_swiatel():
    f,g=_konsola(K['krem']); _plecy_konsoli()
    with gr(f):
        for i in range(7): suwak(-.70+i*.155,.0,.30,(.06,.20,.12,.24,.09,.17,.05)[i],K[('musztarda','niebieski')[i%2]])
        bryla(.42,.76,-.01,.03,.0,.30,C,.05,.01,kolor=K['granat'],n=1)
        with gr(lambda v:(v[0],v[1]+.03,v[2])): suwak(.59,.03,.27,.10,K['cegla'])
    with gr(g):
        for i in range(8): x=-.665+i*.19; bryla(x-.065,x+.065,-.01,.035,.055,.195,(C,S)[i in (1,4,5)],.03,.012,kolor=K[('cegla','musztarda','niebieski')[i%3]],n=1)
@mebel
def c_magnetofony():
    _szafa_ap(1.2,1.75,K['granat'])
    for s in (-1,1):
        x=s*.285; front(x-.265,x+.265,.84,1.64,-.198,C,.03,.06,K['krem']); [szpula(x+q*.128,1.48,-.215,.125,'z',M,K['czern'],.04) for q in (-1,1)]; pl([(x-.07,1.21),(x+.07,1.21),(x+.11,1.29),(x+.07,1.34),(x-.07,1.34),(x-.11,1.29)],-.275,-.21,C,K['czern'],.015)
        zegarek(x-.115,1.06,-.225,.09,a=s*.5); [galka(x+q,1.06,-.222,.04,C,K['czern']) for q in (.06,.18)]
        for i in range(3): bryla(x-.20+i*.14,x-.09+i*.14,.875,.945,-.255,-.215,C,.015,.012,kolor=K[('niebieski','niebieski','cegla')[i]],n=1)
        front(x-.265,x+.265,.15,.80,-.198,C,.03,.06,K['czern']); [klocek(x-.20,x+.20,.22+i*.135,.275+i*.135,-.235,-.222,M) for i in range(4)]
    kratka(-.40,.40,.5,1.2,.24,4,tyl=True)
@mebel
def c_stanowisko_odsluchu():
    for s in (-1,1): prf([(.29,0),(.29,1.20),(.08,1.20),(-.18,.94),(-.29,.76),(-.24,.64),(-.06,.56),(-.02,.30),(-.12,0)],min(s*.50,s*.43),max(s*.50,s*.43),D,None,.022)
    klocek(-.44,.44,.40,1.16,.22,.27,D); bryla(-.40,.40,.80,1.13,.17,.235,O,.05,.03,n=1); bryla(-.45,.45,.67,.75,-.27,.25,D,.03,.022,n=1)
    prf([(-.21,.74),(-.21,.80),(-.18,.83),(.14,.83),(.14,.74)],-.38,.12,C,K['krem'],.015); wal(-.16,.825,-.04,.155,.03,'y',C,K['czern'],8,.008); wal(-.16,.85,-.04,.055,.012,'y',C,K['cegla'],8,0); wal(.07,.82,.09,.03,.05,'y',M,None,6,.006); rurka([(.07,.875,.09),(.07,.875,-.05),(-.02,.87,-.09)],.014,M,n=4)
    rurka([(.21,.93,.10),(.19,1.05,.12),(.235,1.12,.13),(.305,1.12,.13),(.35,1.05,.12),(.33,.93,.10)],.02,C,K['granat'],4); [wal(x,.92,.10,.068,.05,'x',C,K['granat'],8,.012) for x in (.165,.325)]; wal(.27,1.07,.18,.028,.08,'z',M,None,6,0)
@mebel
def c_kabina_tlumacza(): # budka z szybą od sali (−z), drzwi z tyłu
    klocek(-.90,.90,0,.06,-.84,.84,L); prf([(-.80,2.04),(-.88,2.10),(-.80,2.20),(.80,2.20),(.88,2.10),(.80,2.04)],-.93,.93,D,None,.03)
    for sx in (-1,1):
        for sz in (-1,1): bryla(min(sx*.89,sx*.80),max(sx*.89,sx*.80),.05,2.07,min(sz*.84,sz*.75),max(sz*.84,sz*.75),D,.02,.01,n=1)
        klocek(min(sx*.87,sx*.83),max(sx*.87,sx*.83),.05,2.07,-.77,.77,C,K['krem'])
    klocek(-.82,.82,.05,.98,-.82,-.77,D); bryla(-.86,.86,.95,1.05,-.88,-.72,D,.03,.022,n=1); klocek(-.82,.82,1.90,2.07,-.82,-.77,D); klocek(-.82,.82,1.02,1.93,-.80,-.785,G); klocek(-.03,.03,1.02,1.93,-.83,-.76,D)
    klocek(-.82,.03,.05,2.07,.77,.82,C,K['krem']); klocek(.75,.82,.05,2.07,.77,.82,C,K['krem']); klocek(.02,.76,1.98,2.07,.77,.82,C,K['krem']); bryla(.05,.73,.06,1.96,.775,.86,D,.03,.015,n=1); wal(.15,1.02,.92,.035,.07,'z',M,None,8,.008); wal(.39,1.55,.87,.15,.02,'z',M,None,8,0); wal(.39,1.55,.878,.12,.02,'z',G,None,8,0)
    bryla(-.80,.80,.68,.76,-.78,-.32,D,.02,.02,n=1)
    for x in (-.40,.40): wal(x,.75,-.56,.06,.03,'y',C,K['czern'],8,.006); rurka([(x,.77,-.56),(x,.94,-.56),(x,1.0,-.48)],.014,M,n=4); kul(x,1.01,-.46,.035,K['czern'],n=6); toczone([(.17,.05),(.03,.10),(.03,.42)],M,None,8,x,.05); toczone([(.15,.40),(.19,.43),(.16,.49),(0,.50)],C,K['cegla'],8,x,.05)
    wal(0,2.0,0,.16,.05,'y',S,None,8,.01)
@mebel
def c_reflektor():
    for i in range(3): a=i*2.094-pi/2; rurka([(0,.62,0),(cos(a)*.29,.02,sin(a)*.29)],[.034,.026],M,CM,4)
    wal(0,.56,0,.055,.09,'y',C,K['cegla'],8,.01); rurka([(0,.50,0),(0,1.24,0)],.028,M,None,4); rurka([(-.215,1.50,0),(-.215,1.27,0),(-.14,1.22,0),(.14,1.22,0),(.215,1.27,0),(.215,1.50,0)],.026,M,CM,4); [wal(s*.225-.02,1.50,0,.05,.04,'x',C,K['cegla'],8,.008) for s in (-1,1)]
    with gr(rx(1.5,0,-.20)):
        toczone([(.09,-.20),(.145,-.14),(.175,-.02),(.175,.14),(.195,.15),(.195,.19),(.155,.19)],C,K['granat'],8,mac=os_(0,1.5,0,'z')); wal(0,1.5,-.165,.16,.03,'z',S,None,8,.008)
        for s in (-1,1): prf([(-.16,1.5+s*.160),(-.16,1.5+s*.195),(-.30,1.5+s*.285),(-.30,1.5+s*.250)],-.16,.16,C,K['czern'],0)
# ================= REGAŁY =================
def _regal(w,d,h,Y,kr=D,k=None): # boki, plecy, półki o wysokościach Y, cokół
    for s in (-1,1): bryla(min(s*w/2,s*(w/2-.07)),max(s*w/2,s*(w/2-.07)),0,h-.04,-d/2+.01,d/2-.01,D,.03,.012,n=1)
    bryla(-w/2-.02,w/2+.02,h-.075,h,-d/2,d/2,D,.05,.026); klocek(-w/2+.05,w/2-.05,.05,h-.05,d/2-.06,d/2-.025,D); klocek(-w/2+.05,w/2-.05,0,Y[0]-.04,-d/2+.05,-d/2+.09,L)
    for y in Y: klocek(-w/2+.05,w/2-.05,y-.05,y,-d/2+.03,d/2-.05,D)
@mebel
def c_regal_tasm(): # puszki z filmami i duże pudełka
    Y=[.13,.61,1.09,1.57]; _regal(1.6,.42,2.1,Y)
    for j,y in enumerate(Y):
        if j%2: 
            for i in range(4):
                n=(3,2,4,2)[i] if j==1 else (2,3,1,3)[i]
                for q in range(n): wal(-.555+i*.37,y+q*.07-.003,-.02,.165,.066,'y',M if (i+q)%2 else C,None if (i+q)%2 else K['musztarda'],8,.014 if q==n-1 else 0)
        else:
            for i in range(4): x=-.555+i*.37; h=(.32,.25,.32,.28)[(i+j)%4]; bryla(x-.155,x+.155,y-.004,y+h,-.17,.13,C,.03,.02,kolor=K[('piasek2','niebieski','piasek2','cegla')[(i+j//2)%4]],n=1); klocek(x-.075,x+.075,y+h*.35,y+h*.70,-.178,-.16,C,K['biel'])
@mebel
def c_regal_plyt(): # grube okładki płyt, na środku jedna przodem
    Y=[.13,.61,1.09]; _regal(1.2,.40,1.6,Y); B=('cegla','krem','niebieski','musztarda','granat','piasek2','bordo','krem','niebieski')
    rn=np.random.default_rng(8)
    for j,y in enumerate(Y):
        x=-.52; b=.50
        while x<b:
            w=rn.uniform(.05,.09)
            if j==1 and -.17<x+w and x<.20: x=.20; continue
            if x+w>b+.02: break
            klocek(x,x+w-.006,y-.003,y+.32,-.13+rn.uniform(0,.025),.13,C,K[B[int(rn.integers(9))]]); x+=w
    with gr(rx(.61,-.10,.12)): bryla(-.165,.165,.61,.94,-.12,-.09,C,.01,.006,kolor=K['krem'],n=1); wal(0,.775,-.115,.125,.012,'z',C,K['granat'],8,0); wal(0,.775,-.123,.05,.012,'z',C,K['musztarda'],8,0)
# ================= SALA TRENINGOWA =================
@mebel
def c_drabinki():
    for s in (-1,1): prf([(-.09,0),(-.06,2.45),(-.10,2.60),(.10,2.60),(.10,0)],min(s*.475,s*.40),max(s*.475,s*.40),D,None,.018)
    for i in range(10): z=-.04 if i<9 else -.07; rurka([(-.42,.24+i*.235,z),(.42,.24+i*.235,z)],.033,D,None,6,False)
    klocek(-.42,.42,2.50,2.58,.05,.09,D); klocek(-.42,.42,.05,.13,.05,.09,D)
@mebel
def c_mata():
    for i in range(3): x=(i-1)*.632; bryla(x-.318,x+.318,0,.055,-.60,.60,C,.03,.016,kolor=K[('niebieski','granat','niebieski')[i]],n=1)
@mebel
def c_stos_mat():
    for i,(dx,k,a) in enumerate(((0,'niebieski',0),(.02,'krem',1.5),(-.02,'niebieski',-1),(.0,'musztarda',2))):
        with gr(obrot_y(a)): bryla(-.92+dx,.92+dx,i*.15,.152+i*.15,-.57,.57,C,.07,.035,kolor=K[k])
    for s in (-1,1): bryla(s*.45-.10,s*.45+.10,.33,.40,-.605,-.55,C,.02,.015,kolor=K['bordo'],n=1)
@mebel
def c_lawka_gimn():
    bryla(-1.2,1.2,.27,.345,-.16,.16,D,.06,.022); klocek(-1.0,1.0,.12,.19,-.03,.03,D)
    for x in (-.92,.92): prf([(-.17,0),(-.17,.05),(-.09,.28),(.09,.28),(.17,.05),(.17,0),(.08,0),(.05,.05),(-.05,.05),(-.08,0)],x-.04,x+.04,D,None,.0)
@mebel
def c_koziol(): # skórzany tułów na czterech rozchylonych nogach
    P=[(-.13,.80),(.13,.80),(.21,.90),(.20,1.03),(.11,1.15),(-.11,1.15),(-.20,1.03),(-.21,.90)]; c=(0,.97); q=lambda f:[(c[0]+(x-c[0])*f,c[1]+(y-c[1])*f) for x,y in P]
    loft([(z,q(f)) for z,f in ((-.44,.70),(-.36,1),(.36,1),(.44,.70))],C,K['miod'],40,lambda p:(p[0],p[2],-p[1]))
    for z in (-.22,.22): loft([(z-.035,q(1.035)),(z+.035,q(1.035))],C,K['krem'],40,lambda p:(p[0],p[2],-p[1]))
    bryla(-.15,.15,.73,.82,-.36,.36,D,.04,.02,n=1)
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*.10,.78,sz*.26),(sx*.30,.05,sz*.47)],[.058,.044],D,None,4); rurka([(sx*.293,.09,sz*.462),(sx*.312,.018,sz*.485)],.054,C,K['czern'],4)
@mebel
def c_worek(): # worek na wysięgniku z ciężką podstawą
    for s in (-1,1): bryla(min(s*.54,s*.44),max(s*.54,s*.44),0,.09,-.55,.55,C,.03,.02,kolor=K['granat'],n=1)
    bryla(-.46,.46,.0,.09,.36,.48,C,.02,.02,kolor=K['granat'],n=1); prf([(.36,.05),(.36,1.92),(.24,2.08),(-.20,2.08),(-.20,2.20),(.30,2.20),(.48,1.98),(.48,.05)],-.055,.055,C,K['granat'],.02)
    for s in (-1,1): rurka([(s*.42,.06,.42),(s*.03,.62,.42)],.034,C,K['granat'],4)
    toczone([(.12,.62),(.19,.68),(.20,1.10),(.19,1.62),(.13,1.70),(0,1.71)],C,K['cegla'],8,0,-.12)
    for y,r in ((.80,.202),(1.42,.202)): toczone([(r+.008,y),(r+.006,y+.09)],C,K['krem'],8,0,-.12)
    for i in range(4): a=i*pi/2+pi/4; rurka([(cos(a)*.13,1.66,-.12+sin(a)*.13),(0,1.92,-.12)],.013,M,None,4)
    rurka([(0,1.89,-.12),(0,2.10,-.12)],.03,M,None,6)
def pedal(s): rurka([(s*.05,.34,.06),(s*.10,.34-s*.13,.06+s*.09)],.022,M,None,4); bryla(min(s*.09,s*.22),max(s*.09,s*.22),.315-s*.13,.355-s*.13,.0+s*.09,.11+s*.09,C,.015,.01,kolor=K['czern'],n=1)
@mebel
def c_rower(): # treningowy: ciężkie koło w osłonie, siodełko, kierownica z licznikiem
    for z in (-.46,.46): bryla(-.25,.25,0,.08,z-.05,z+.05,C,.03,.02,kolor=K['czern'],n=1)
    prf([(-.47,.05),(-.47,.13),(-.10,.15),(.10,.15),(.47,.13),(.47,.05)],-.04,.04,C,K['krem'],.015)
    wal(-.045,.41,-.25,.29,.09,'x',M,None,8,.02); [wal(q,.41,-.25,.20,.02,'x',C,K['granat'],8,0) for q in (-.055,.035)]; [wal(q,.41,-.25,.06,.05,'x',M,None,6,.006) for q in (-.095,.045)]
    prf([(.02,.12),(.02,.44),(.13,.60),(.17,.80),(.27,.80),(.24,.56),(.20,.40),(.26,.12)],-.045,.045,C,K['krem'],.018); prf([(-.02,.36),(.06,.46),(-.26,.92),(-.38,.92)],-.04,.04,C,K['krem'],.015)
    for s in (-1,1): prf([(-.30,.10),(-.22,.10),(-.22,.44),(-.30,.44)],min(s*.115,s*.085),max(s*.115,s*.085),C,K['krem'],.0)
    rurka([(0,.76,.22),(0,.90,.25)],.026,M,None,4); prf([(.05,.92),(.08,.97),(.32,.99),(.42,1.02),(.47,.96),(.38,.88),(.16,.89)],-.12,.12,C,K['cegla'],.035)
    rurka([(0,.88,-.32),(0,1.03,-.36)],.026,M,None,4); rurka([(-.24,1.07,-.16),(-.24,1.09,-.34),(-.10,1.02,-.37),(.10,1.02,-.37),(.24,1.09,-.34),(.24,1.07,-.16)],.022,M,None,6)
    for s in (-1,1): rurka([(s*.24,1.077,-.27),(s*.24,1.066,-.13)],.033,C,K['czern'],6); pedal(s)
    with gr(rx(1.04,-.36,-.35)): bryla(-.09,.09,1.02,1.17,-.41,-.34,C,.03,.015,kolor=K['czern'],n=1); klocek(-.06,.06,1.06,1.14,-.345,-.333,C,K['biel'])
def tarcza(x,y,z,r,g,k,s=1): wal(x-g/2,y,z,r,g,'x',C,k,8,.012)
@mebel
def c_lawka_sztanga(): # głowa przy stojakach (+z)
    bryla(-.17,.17,.40,.50,-.62,.48,O,.07,.035,kat=60); bryla(-.13,.13,.34,.41,-.52,.40,D,.03,.012,n=1)
    rurka([(0,.36,-.46),(0,.05,-.54)],.05,C,K['krem'],4); bryla(-.25,.25,0,.08,-.62,-.51,C,.03,.02,kolor=K['krem'],n=1)
    for s in (-1,1): prf([(.38,.04),(.38,.96),(.31,1.02),(.31,1.10),(.35,1.11),(.38,1.05),(.44,1.05),(.48,1.14),(.52,1.14),(.52,.04)],s*.46-.035,s*.46+.035,C,K['krem'],.0); bryla(s*.46-.05,s*.46+.05,0,.08,.10,.64,C,.03,.02,kolor=K['krem'],n=1)
    klocek(-.44,.44,.22,.30,.42,.48,C,K['krem'])
    rurka([(-.90,1.08,.41),(.90,1.08,.41)],.02,M,None,6)
    for s in (-1,1): tarcza(s*.63,1.08,.41,.17,.07,K['granat']); tarcza(s*.71,1.08,.41,.125,.07,K['musztarda']); wal(s*.77-.02,1.08,.41,.045,.04,'x',M,None,6,.006)
@mebel
def c_stojak_hantli():
    for s in (-1,1): prf([(-.25,0),(-.25,.08),(-.20,.36),(.0,.50),(.06,.90),(.20,.90),(.25,.08),(.25,0)],s*.70-.04,s*.70+.04,D,None,.022)
    B=('granat','cegla','musztarda','niebieski')
    for j,(y,z) in enumerate(((.26,-.06),(.64,.09))):
        with gr(rx(y,z,-.16)): bryla(-.68,.68,y,y+.06,z-.15,z+.15,D,.02,.015,n=1)
        for i in range(4):
            x=-.48+i*.32; r=.085-.018*j
            with gr(rx(y,z,-.16)):
                rurka([(x,y+.05+r,z-.08),(x,y+.05+r,z+.08)],.022,M,None,6); [wal(x,y+.05+r,z+q,r,.075,'z',C,K[B[(i+j)%4]],6,.012) for q in (-.045,.12)]
    klocek(-.68,.68,.06,.16,.14,.18,D)
@mebel
def c_atlas(): # wyciąg: rama, stos ciężarów z tyłu, siedzisko przodem do −z, drążek na lince
    k=K['krem']
    for s in (-1,1): bryla(min(s*.60,s*.49),max(s*.60,s*.49),0,.09,-.60,.85,C,.03,.02,kolor=k,n=1); prf([(.46,.05),(.46,1.95),(.52,2.06),(.62,2.06),(.62,.05)],s*.545-.045,s*.545+.045,C,k,.018)
    bryla(-.60,.60,1.98,2.10,.46,.62,C,.03,.025,kolor=k,n=1); bryla(-.55,.55,0,.09,.74,.85,C,.02,.02,kolor=k,n=1); prf([(-.40,1.98),(-.44,2.05),(-.34,2.12),(.86,2.12),(.86,2.0)],-.06,.06,C,k,.02)
    for i in range(6): klocek(-.21,.21,.09+i*.115,.195+i*.115,.63,.79,C,K['cegla'] if i==3 else K['granat'])
    for s in (-1,1): rurka([(s*.14,.05,.71),(s*.14,2.03,.71)],.02,M,None,6)
    rurka([(0,.76,.71),(0,2.03,.71)],.012,C,K['czern'],4); wal(-.075,2.03,-.32,.07,.15,'x',C,K['czern'],8,.01)
    prf([(.16,.05),(.16,1.30),(.24,1.30),(.24,.05)],-.05,.05,C,k,.015); bryla(-.06,.06,.0,.09,-.58,.76,C,.02,.02,kolor=k,n=1); klocek(-.06,.06,1.20,1.30,.20,.50,C,k); klocek(-.50,.50,1.20,1.30,.48,.56,C,k)
    rurka([(0,.05,-.22),(0,.44,-.20)],.055,C,k,4); bryla(-.21,.21,.42,.53,-.40,.12,O,.08,.04,kat=60); pl([(-.15,.60),(.15,.60),(.20,.95),(.14,1.30),(-.14,1.30),(-.20,.95)],.09,.18,O,None,.03)
    rurka([(0,1.98,-.36),(0,1.70,-.36)],.012,C,K['czern'],4); rurka([(-.52,1.58,-.36),(-.36,1.70,-.36),(.36,1.70,-.36),(.52,1.58,-.36)],.022,M,None,6); [rurka([(s*.40,1.67,-.36),(s*.535,1.569,-.36)],.034,C,K['czern'],6) for s in (-1,1)]
    rurka([(0,.40,-.32),(0,.27,-.48)],.04,C,k,4); rurka([(-.25,.26,-.48),(.25,.26,-.48)],.06,O,None,6)
@mebel
def c_szafki(): # trzy blaszane szafki szatni
    nogi(.48,.14,.16,g=.045,d=.034,rozchyl=.02,mat=M,kolor=CM); bryla(-.60,.60,.13,1.90,-.20,.22,C,.05,.03,kolor=K['krem'])
    for i in range(3):
        x=(i-1)*.385; front(x-.18,x+.18,.20,1.82,-.198,C,.03,.05,K[('niebieski','musztarda','niebieski')[i]]); galka(x+.115,1.0,-.224,.034); [klocek(x-.09,x+.09,1.56+q*.07,1.595+q*.07,-.234,-.22,C,K['czern']) for q in range(3)]
@mebel
def c_lawka():
    for z in (-.10,.10): bryla(-.90,.90,.385,.455,z-.088,z+.088,D,.05,.022)
    for x in (-.68,.68): bryla(x-.05,x+.05,.32,.39,-.16,.16,D,.015,.012,n=1); [noga(x,z,.34,g=.05,d=.034,rozchyl=.05) for z in (-.11,.11)]
@mebel
def c_natrysk():
    bryla(-.48,.48,0,.13,-.48,.48,C,.06,.03,kolor=K['porcelana']); klocek(-.38,.38,.125,.134,-.38,.36,C,K['szary1']); wal(0,.13,-.05,.06,.012,'y',M,CM,8,0)
    for s in (-1,1): bryla(min(s*.47,s*.41),max(s*.47,s*.41),.11,2.02,-.45,.46,C,.02,.015,kolor=K['niebieski'],n=1)
    bryla(-.43,.43,.11,2.02,.40,.46,C,.01,.008,kolor=K['niebieski'],n=1); bryla(-.48,.48,1.98,2.07,.38,.48,C,.02,.02,kolor=K['porcelana'],n=1); [bryla(min(s*.48,s*.39),max(s*.48,s*.39),1.98,2.07,-.48,.46,C,.02,.02,kolor=K['porcelana'],n=1) for s in (-1,1)]
    rurka([(-.42,2.02,-.43),(.42,2.02,-.43)],.026,M,None,6); zas(.10,.41,.20,2.01,-.44,.028,3,C,K['krem'],.03)
    rurka([(0,1.02,.39),(0,1.94,.39),(0,2.02,.30),(0,1.99,.16)],.022,M,None,6); toczone([(.12,1.86),(.125,1.89),(.05,1.96),(0,2.0)],M,None,8,0,.14)
    bryla(-.15,.15,.97,1.06,.34,.42,M,.03,.02,n=1)
    for s,c in ((-1,'cegla'),(1,'granat')): galka(s*.10,1.015,.345,.045,C,K[c])
@mebel
def c_drazek(): # dwa drążki baletowe na trzech stojakach
    for x in (-1.0,0,1.0): bryla(x-.07,x+.07,0,.06,-.17,.17,C,.03,.02,kolor=K['krem'],n=1); prf([(.0,.04),(.02,.92),(-.05,1.00),(-.05,1.05),(.02,1.05),(.09,.96),(.10,.04)],x-.03,x+.03,C,K['krem'],.012); klocek(x-.025,x+.025,.68,.74,-.06,.05,C,K['krem'])
    rurka([(-1.2,1.035,-.07),(1.2,1.035,-.07)],.034,D,None,8); rurka([(-1.2,.71,-.07),(1.2,.71,-.07)],.034,D,None,8)
# ================= NARCIARNIA, CIEMNIA =================
@mebel
def c_stojak_nart(): # cztery pary nart oparte w przegródkach, między nimi kije, jedna para butów
    for s in (-1,1): prf([(-.30,0),(-.30,.10),(-.20,.24),(.06,.30),(.08,1.52),(.18,1.52),(.24,.10),(.30,.10),(.30,0)],s*.86-.04,s*.86+.04,D,None,.02)
    bryla(-.84,.84,.12,.20,-.24,.16,D,.02,.02,n=1); bryla(-.84,.84,1.36,1.47,.08,.17,D,.02,.02,n=1); klocek(-.84,.84,.75,.83,.09,.15,D)
    for i,k in enumerate(('cegla','granat','musztarda','niebieski')):
        x=-.63+i*.42
        for s in (-1,1): prf([(-.055,.195),(-.02,.195),(.055,1.80),(-.045,2.0),(-.075,1.985),(.02,1.79)],x+s*.052-.043,x+s*.052+.043,C,K[k],0); bryla(x+s*.052-.04,x+s*.052+.04,.90,1.06,-.065,.0,C,.012,.01,kolor=K['czern'],n=1)
        if i<3:
            for q in (-.035,.035): rurka([(x+.21+q,.20,-.02),(x+.21+q,1.28,.05)],.014,M,None,4); rurka([(x+.21+q,1.24,.048),(x+.21+q,1.42,.06)],.026,C,K['czern'],6); toczone([(.045,.30),(.045,.32)],C,K['czern'],6,x+.21+q,-.013)
@mebel
def c_powiekszalnik():
    bryla(-.22,.22,0,.06,-.25,.25,D,.05,.02,n=1); klocek(-.16,.16,.055,.068,-.21,.08,C,K['biel']); prf([(.13,.04),(.10,.88),(.17,.92),(.21,.88),(.22,.04)],-.035,.035,M,None,.01)
    bryla(-.07,.07,.48,.66,.06,.24,C,.03,.02,kolor=K['cegla'],n=1); klocek(-.04,.04,.53,.61,-.06,.10,C,K['cegla']); wal(.06,.57,.15,.05,.05,'x',C,K['czern'],8,.008)
    toczone([(.04,.34),(.045,.42),(.075,.46),(.115,.56),(.115,.60)],C,K['czern'],8,0,-.08); toczone([(.125,.57),(.145,.61),(.145,.76),(.075,.86),(.075,.90),(.055,.92)],C,K['cegla'],8,0,-.08,kat=40); wal(0,.32,-.08,.05,.03,'y',M,None,8,.006)
@wisi
@mebel
def c_suszarka_zdjec(): # listwa ze sznurkiem i odbitkami na klamerkach
    bryla(-.70,.70,.42,.50,.0,.06,D,.02,.018,n=1)
    for s in (-1,1): bryla(min(s*.70,s*.62),max(s*.70,s*.62),.36,.50,-.06,.05,D,.015,.015,n=1)
    rurka([(-.64,.40,-.035),(0,.375,-.035),(.64,.40,-.035)],.010,C,K['krem'],4)
    for i in range(5):
        x=-.48+i*.24; h=(.30,.24,.30,.24,.30)[i]; y=.385-.01*(2-abs(i-2)); w=.095
        with gr(rz(x,y,(.03,-.04,.02,.04,-.03)[i])): klocek(x-w,x+w,y-h,y,-.05,-.036,C,K['biel']); klocek(x-w+.022,x+w-.022,y-h+.05,y-.03,-.056,-.045,C,K[('niebieski','piasek2','granat','piasek2','niebieski')[i]]); bryla(x-.018,x+.018,y-.035,y+.045,-.07,-.018,D,.006,.008,n=1)
        if i%2==0: wal(x+.02,y-h*.45,-.05,.035,.012,'z',C,K['musztarda' if i==2 else 'krem'],6,0)
        else: prf_=[(x-.06,y-h+.055),(x+.06,y-h+.055),(x+.01,y-h*.45)]; przod(prf_,-.062,-.05,C,K['cegla'])
@mebel
def c_kotara():
    zas(-.72,.72,.0,2.20,-.02,.045,6,C,K['granat'],.04); rurka([(-.76,2.24,0),(.76,2.24,0)],.032,M,None,8)
    for x in (-.54,-.18,.18,.54): bryla(x-.035,x+.035,2.17,2.29,-.045,.045,D,.015,.012,n=1)
# ================= KĄCIK DZIECIĘCY =================
@mebel
def c_teatrzyk(): # parawan z oknem sceny, kurtynki i dwie kukiełki
    k=K['cegla']; z0,z1=-.18,-.09
    klocek(-.72,.72,0,.80,z0,z1,C,k); [klocek(min(s*.72,s*.52),max(s*.72,s*.52),.78,1.32,z0,z1,C,k) for s in (-1,1)]; pl([(-.75,1.28),(.75,1.28),(.75,1.44),(.42,1.60),(.16,1.72),(-.16,1.72),(-.42,1.60),(-.75,1.44)],z0-.02,z1+.01,C,k,.02)
    for s in (-1,1): prf([(-.12,0),(-.12,1.34),(.05,1.20),(.25,.90),(.25,0)],min(s*.75,s*.68),max(s*.75,s*.68),C,K['niebieski'],.018)
    bryla(-.62,.62,.74,.83,-.27,.02,D,.04,.025,n=1); [zas(min(s*.515,s*.30),max(s*.515,s*.30),.82,1.31,-.128,.022,2,C,K['krem'],.02) for s in (-1,1)]
    for i in range(5): a=pi*(i+.5)/5; przod([(cos(a)*.06,1.40+sin(a)*.06),(cos(a-.17)*.24,1.40+sin(a-.17)*.24),(cos(a+.17)*.24,1.40+sin(a+.17)*.24)],-.215,-.195,C,K['krem'])
    bryla(-.42,.42,.18,.60,-.205,-.17,C,.08,.012,kolor=K['krem']); przod([(-.10,.39),(0,.25),(.10,.39),(0,.53)],-.222,-.20,C,K['niebieski']) # romb
    # kukiełki: miś i ptak, uszyte z klinów
    for x,c in ((-.13,'miod'),(.13,'musztarda')): toczone([(.075,.80),(.05,1.0)],C,K['granat' if c=='miod' else 'niebieski'],6,x,-.10); kul(x,1.06,-.10,.085,K[c],n=8)
    [kul(-.13+s*.06,1.135,-.10,.032,K['miod'],n=6) for s in (-1,1)]; bryla(-.165,-.095,1.02,1.07,-.20,-.15,C,.012,.012,kolor=K['krem'],n=1); przod([(.10,1.045),(.16,1.045),(.13,1.08)],-.23,-.16,C,K['cegla'])
@mebel
def c_skrzynia():
    prf([(-.21,0),(-.24,.32),(.24,.32),(.21,0)],-.42,.42,D,None,.02); prf([(-.255,.30),(-.265,.38),(-.17,.50),(.17,.50),(.265,.38),(.255,.30)],-.455,.455,D,None,.02)
    for x in (-.28,.28): prf([(-.22,.0),(-.252,.31),(-.275,.38),(-.176,.51),(.176,.51),(.275,.38),(.252,.31),(.22,.0)],x-.045,x+.045,C,K['granat'],.0)
    bryla(-.06,.06,.25,.38,-.282,-.23,M,.02,.015,n=1); [rurka([(s*.42,.22,-.09),(s*.46,.17,-.09),(s*.46,.17,.09),(s*.42,.22,.09)],.02,M,None,4) for s in (-1,1)]
@mebel
def c_regal_dz(): # niski regalik: skrzynki, książki, klocki i miś
    Y=[.12,.53]; _regal(1.2,.38,.95,Y); klocek(-.03,.03,.10,.90,-.15,.14,D)
    for x,k in ((-.41,'cegla'),(-.17,'musztarda')): bryla(x-.11,x+.11,.115,.38,-.17,.12,C,.03,.02,-.06,kolor=K[k],n=1); klocek(x-.05,x+.05,.27,.31,-.182,-.16,C,K['czern'])
    for x,y,k in ((.14,.115,'niebieski'),(.30,.115,'cegla'),(.46,.115,'krem'),(.22,.255,'musztarda')): bryla(x-.07,x+.07,y,y+.14,-.11,.03,C,.012,.012,kolor=K[k],n=1)
    x=.07
    for w,h,k in ((.08,.27,'niebieski'),(.06,.30,'krem'),(.09,.25,'cegla'),(.07,.30,'granat'),(.08,.27,'musztarda')): klocek(x,x+w-.006,.527,.53+h,-.12,.11,C,K[k]); x+=w
    c=K['miod']; toczone([(.075,.525),(.11,.58),(.095,.67),(.05,.70)],C,c,8,-.30,-.02); kul(-.30,.755,-.03,.085,c,n=8); [kul(-.30+s*.065,.825,-.02,.034,c,n=6) for s in (-1,1)]; [bryla(-.30+s*.09-.035,-.30+s*.09+.035,.528,.60,-.17,-.06,C,.02,.018,kolor=c,n=1) for s in (-1,1)]; [rurka([(-.30+s*.07,.66,-.03),(-.30+s*.15,.59,-.08)],[.036,.03],C,c,6) for s in (-1,1)]; bryla(-.335,-.265,.71,.765,-.135,-.08,C,.015,.015,kolor=K['krem'],n=1)
@mebel
def c_sztaluga(): # trójnóg z zaczętym obrazem
    f=lambda x,y,z=0:(x,y,-.28+.20*y+z)
    for s in (-1,1): rurka([f(s*.31,0),f(s*.05,1.60)],[.04,.034],D,None,4)
    rurka([(0,1.45,.03),(0,0,.40)],[.034,.04],D,None,4); rurka([f(-.25,.42),f(.25,.42)],.03,D,None,4); prf([(-.02,1.44),(-.02,1.64),(.06,1.64),(.06,1.44)],-.07,.07,D,None,.015)
    with gr(lambda v:(v[0],v[1],v[2]-.28+.20*v[1])):
        bryla(-.33,.33,.56,.63,-.11,.02,D,.02,.018,n=1); klocek(-.31,.31,.62,1.16,-.075,-.02,C,K['biel']); klocek(-.27,.27,.66,.84,-.082,-.07,C,K['szalwia']); klocek(-.27,.27,.835,1.12,-.082,-.07,C,K['blekit']); wal(.16,1.02,-.078,.055,.012,'z',C,K['musztarda'],8,0); klocek(-.14,.0,.80,1.05,-.09,-.075,C,K['krem']); klocek(-.0,.06,.80,.95,-.09,-.075,C,K['krem']); bryla(-.05,.05,1.14,1.21,-.10,.02,D,.015,.015,n=1)
@mebel
def c_stojak_gazet(): # trzy skośne półki z dużymi okładkami
    for s in (-1,1): prf([(-.21,0),(-.22,.36),(.02,1.45),(.14,1.45),(.21,.08),(.21,0)],min(s*.45,s*.38),max(s*.45,s*.38),D,None,.022)
    klocek(-.40,.40,.05,.12,-.18,.18,D); prf([(.10,.10),(.075,1.40),(.115,1.40),(.19,.10)],-.40,.40,D,None,0)
    C_=(('cegla','niebieski','musztarda'),('granat','krem','cegla'),('musztarda','cegla','niebieski')); W_=(('krem','musztarda','granat'),('musztarda','granat','krem'),('bordo','krem','krem'))
    for j in range(3):
        y=.38+j*.34; z=-.205+j*.075; bryla(-.40,.40,y-.05,y+.0,z,.12,D,.01,.01,n=1); bryla(-.41,.41,y-.03,y+.055,z-.025,z+.015,D,.012,.012,n=1)
        with gr(rx(y,z,.24)):
            for i in range(3): x=(i-1)*.255; klocek(x-.112,x+.112,y,y+.29,z+.03,z+.055,C,K[C_[j][i]]); (klocek(x-.075,x+.075,y+.12,y+.24,z+.022,z+.035,C,K[W_[j][i]]) if (i+j)%2 else wal(x,y+.17,z+.035,.07,.012,'z',C,K[W_[j][i]],8,0))
    for x in (-.19,.19): klocek(x-.16,x+.16,.115,.20,-.16,.08,C,K['biel']); klocek(x-.13,x+.13,.198,.206,-.14,.05,C,K['szary1'])
# ================= PORZĄDEK: ściany leżące w jednej płaszczyźnie =================
def rozsun(): # dwie nachodzące na siebie ściany w tej samej płaszczyźnie migotałyby: mniejsza wysuwa się o 2,5 mm
    Q=[]
    for i,c in enumerate(CZ):
        P=np.asarray(c[0],float)
        for f in c[1]:
            q=P[f]; lo,hi=q.min(0),q.max(0); w=hi-lo; ax=int(np.argmin(w))
            if w[ax]>1e-5: continue
            n=sum(np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0])[ax] for a in range(len(f))); u=[t for t in (0,1,2) if t!=ax]; Q.append((i,ax,1 if n>0 else -1,lo[ax],lo[u],hi[u],w[u[0]]*w[u[1]]))
    R={}
    for a in range(len(Q)):
        for b in range(a+1,len(Q)):
            A,B=Q[a],Q[b]
            if A[0]==B[0] or A[1]!=B[1] or A[2]!=B[2] or abs(A[3]-B[3])>6e-4: continue
            if (np.minimum(A[5],B[5])-np.maximum(A[4],B[4])).min()>.002: k=A if A[6]<B[6] else B; R[(k[0],k[1],k[2],round(k[3],4))]=k[3]
    for (i,ax,z,_),v in R.items(): c=CZ[i]; P=np.array(c[0],float); P[abs(P[:,ax]-v)<1e-5,ax]+=.0025*z; CZ[i]=(P,*c[1:])
    return len(R)
DOKL=('c_stopien','c_podest','c_schod','c_tor','c_parkiet','c_estrada','c_scena') # te rzeczy się stykają albo się po nich chodzi: zero przesunięć
def _czysto(f):
    def h():
        f(); q=0
        while q<3 and rozsun(): q+=1
    h.__name__=f.__name__; h.__module__=f.__module__; h.wisi=getattr(f,'wisi',0); return h
for _n,_f in list(MEBLE.items()):
    if _n.startswith('c_') and not _n.startswith(DOKL): MEBLE[_n]=_czysto(_f)
if __name__=='__main__': braki('C1'); arkusz('C1')
