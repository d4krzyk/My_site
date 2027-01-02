# WSPÓLNE MEBLE (właściciel: MA). Użycie:  from wspolne import *   (daje też wszystko z baza.py)
#   @mebel
#   def b_krzeslo(): krzeslo(.46,.5,.82)
# Każdy mebel: nazwa(w,d,h,…opcje, x=0,z=0,y=0,obr=0): PRZÓD w −z, środek podstawy w (0,0,0) + przesunięcie; wymiar wychodzi DOKŁADNIE w×d×h.
# mat = (materiał, kolor) np. ZIEL, BORDO, GRANAT, KOSC, ORZECH, STAL. Na dole pliku podgląd: python wspolne.py
from baza import *
import baza, functools
D,O,M,K,L='drewno','obicie','metal','kolory','lastryko'
BO,KO,KR,ZI,BU,GR,CZR,ST,JST,BR,SZ=4,0,10,2,5,12,3,21,22,8,1   # numery barw w kolory.png: bordo, kość, krem, grafit, butelkowa, granat, ciemny cokół, stal, jasna stal, brąz, szary
ZIEL=(O,None); BORDO=(K,BO); GRANAT=(K,GR); KOSC=(K,KO); ORZECH=(D,None); STAL=(M,None); CSTAL=(M,ST)
# ---------- klocki ----------
def pud(x0,x1,y0,y1,z0,z1,mat,b=.012,seg=1,kolor=None,mac=None,bez=()): # jak w baza.py, ale z bez=… ściany nie wywracają się na lewą stronę (tam znak objętości otwartej bryły zależał od położenia)
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); z0,z1=sorted((z0,z1))
    for v in bm.verts: v.co=((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0))
    bm.normal_update()
    if bez: N={'d':(0,-1,0),'g':(0,1,0),'l':(-1,0,0),'p':(1,0,0),'f':(0,0,-1),'t':(0,0,1)}; bmesh.ops.delete(bm,geom=[f for f in bm.faces if any(sum(a*c for a,c in zip(f.normal,N[k]))>.9 for k in bez)],context='FACES')
    fazuj(bm,min(b,.45*min(x1-x0,y1-y0,z1-z0)),seg)
    if mac:
        for v in bm.verts: v.co=mac(v.co)
    if not bez: sciany(bm)
    z_bm(bm,mat,50,kolor)
def p(x0,x1,y0,y1,z0,z1,mat=D,b=.01,k=None,bez='',mac=None): # prostopadłościan z fazką; bez: 'd' dół 'g' góra 'l' 'p' 'f' przód 't' tył (pomijane ściany)
    pud(x0,x1,y0,y1,z0,z1,mat,b,1,k,mac,bez)
def kolko(x,y,z,r=.05,g=.03,mat=K,k=CZR): # kółko stojące na y=0 przy y=r, oś wzdłuż x
    R=lambda e,q:[(x+e,y+cos(t)*q,z+sin(t)*q) for t in (pi/8+i*pi/4 for i in range(8))]; loft([R(-g/2,r/cos(pi/8)),R(g/2,r/cos(pi/8))],mat,k,40)
def tarcza(x,y,z,r,g,mat=K,k=None,n=8): # krążek zwrócony w −z (tarcze, pokrętła, szpule); z = tył
    R=lambda e,q:[(x+cos(t)*q,y+sin(t)*q,z+e) for t in (pi/n+i*2*pi/n for i in range(n))]; loft([R(0,r),R(-g,r)],mat,k,40)
def cyl(x,z,r,y0,y1,mat=M,k=None,r2=None): obrot([(0,y0),(r,y0),(r if r2 is None else r2,y1),(0,y1)],x,z,8,mat,k)
def loft(R,mat,k=None,kat=50,pier=False): # R: kolejne przekroje (tyle samo punktów); pier=True: zamknięta obręcz zamiast denek. Normalne liczą się same
    bm=bmesh.new(); W=[[bm.verts.new(q) for q in r] for r in R]; n=len(R[0])
    for a,b in list(zip(W,W[1:]))+([(W[-1],W[0])] if pier else []):
        for i in range(n): bm.faces.new([a[i],a[(i+1)%n],b[(i+1)%n],b[i]])
    if not pier: bm.faces.new(W[0]); bm.faces.new(W[-1])
    sciany(bm); z_bm(bm,mat,kat,k)
def sciety(w,d,y,r=.06,x=0,z=0): # prostokąt o ściętych rogach (8 punktów)
    a,b=w/2,d/2; r=min(r,a*.95,b*.95); return [(x+u,y,z+v) for u,v in ((a-r,-b),(a,-b+r),(a,b-r),(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r),(-a+r,-b))]
def owal(w,d,y,x=0,z=0,n=8): return [(x+cos(q)*w/2/cos(pi/n),y,z+sin(q)*d/2/cos(pi/n)) for q in (-pi/2+pi/n+2*pi*i/n for i in range(n))] # punkty w tej samej kolejności co sciety
def blat(w,d,y0,y1,mat=D,k=None,r=.06,x=0,z=0): # blat ze ściętymi rogami i fazką u góry
    f=min(.012,(y1-y0)*.35); loft([sciety(w-.02,d-.02,y0,r,x,z),sciety(w,d,y0+f*.8,r,x,z),sciety(w,d,y1-f,r,x,z),sciety(w-2*f,d-2*f,y1,r,x,z)],mat,k,30)
def nogi(X,Z,y,mat=D,r=(.024,.013),sp=.05,k=None,x=0,z=0): # cztery zwężane nogi; X,Z = rozstaw stóp od środka, sp = o ile bliżej u góry
    for sx in (-1,1):
        for sz in (-1,1): rura([(x+sx*(X-sp),y,z+sz*(Z-sp)),(x+sx*X,0,z+sz*Z)],list(r),4,mat,k)
def uchwyt(x,y,z,dl=.12,pion=False): # stalowy uchwyt przed licem z
    a,b=(.008,dl/2) if pion else (dl/2,.008); p(x-a,x+a,y-b,y+b,z-.024,z+.002,M,0,None,'t')
def czolo(x0,x1,y0,y1,z,mat=D,k=None,g=.018): # gładki front (szuflada); z = lico korpusu
    p(x0+.005,x1-.005,y0+.005,y1-.005,z-g,z+.002,mat,.005,k,'t')
def plycina(x0,x1,y0,y1,z,mat=D,k=None,ram=.055,gl=.01,g=.02,wyp=None): # drzwiczki ramowe z cofniętą płyciną (wyp = materiał wypełnienia, np. 'szklo')
    x0+=.004; x1-=.004; y0+=.004; y1-=.004; R=lambda e,zz:[(x0+e,y0+e,zz),(x1-e,y0+e,zz),(x1-e,y1-e,zz),(x0+e,y1-e,zz)]
    loft([R(0,z+.002),R(0,z-g+.004),R(.004,z-g),R(ram,z-g),R(ram+.008,z-g+gl)],mat,k,30)
    if wyp: p(x0+ram,x1-ram,y0+ram,y1-ram,z-g+gl-.003,z-g+gl,wyp,0,None,'t')
def szuflady(x0,x1,Y,z,mat=D,k=None,uch=.12): # Y: wysokości podziałów od dołu
    for a,b in zip(Y,Y[1:]): czolo(x0,x1,a,b,z,mat,k); uchwyt((x0+x1)/2,(a+b)/2,z-.018,min(uch,(x1-x0)*.5))
def drzwiczki(x0,x1,y0,y1,z,n=2,mat=D,k=None,wyp=None,wys=None): # n skrzydeł, uchwyty parami przy styku
    w=(x1-x0)/n
    for i in range(n):
        a=x0+i*w; plycina(a,a+w,y0,y1,z,mat,k,wyp=wyp); uchwyt(a+w-.03 if i%2==0 else a+.03,wys or (y0+y1)/2,z-.02,.14,True)
def zlobki(x0,x1,y0,y1,z,mat=D,k=None,g=.03,s=.17): # żłobkowana okładzina jak na ladzie; z = tył okładziny, fala w stronę −z
    n=max(2,round((x1-x0)/s))*4; P=[(x0+(x1-x0)*i/n,z-g-(-.012,.012,.012,-.012)[i%4]) for i in range(n+1)]+[(x1,z),(x0,z)]; wyciag(P,y0,y1,mat,0,1,True,True,k)
def ksiazki(x0,x1,y,z0,z1,h,r,kol=(4,5,12,8,7,20,0,6)): # grzbiety w blokach, czasem luka
    x=x0
    while x<x1-.05:
        w=min(r.uniform(.07,.17),x1-x); p(x,x+w-.004,y,y+h*r.uniform(.72,1),z0+r.uniform(0,.02),z1,K,0,int(r.choice(kol)),'dt'); x+=w+(.05 if r.random()<.12 else 0)
def kran(x,y,z,dl=.13,h=.1): rura([(x,y,z),(x,y+h*.8,z),(x,y+h,z-dl*.35),(x,y+h*.8,z-dl)],.012,4,M)
def misa(w,d,y,gl=.15,mat=K,k=KO,x=0,z=0,owalna=True): # misa z prawdziwym zagłębieniem; y = górny brzeg
    f=owal if owalna else (lambda w,d,y,x,z:sciety(w,d,y,.04,x,z))
    loft([sciety(w*.5,d*.5,y-gl-.03,.05,x,z+d*.06),sciety(w*.96,d*.96,y-.05,.07,x,z),sciety(w,d,y-.03,.07,x,z),sciety(w-.016,d-.016,y,.07,x,z),f(w*.8,d*.66,y,x,z-d*.08),f(w*.74,d*.6,y-.03,x,z-d*.08),f(w*.4,d*.32,y-gl,x,z-d*.05)],mat,k,40)
# ---------- dopasowanie wymiaru i ustawienie ----------
def wsp(f):
    @functools.wraps(f)
    def g(w,d,h,*a,x=0,z=0,y=0,obr=0,**o):
        n=len(CZ); r=f(w,d,h,*a,**o); P=np.concatenate([c[0] for c in CZ[n:]]); lo,hi=P.min(0),P.max(0); s=np.array([w,h,d])/(hi-lo); q=np.array([(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2]); c,sn=cos(math.radians(obr)),sin(math.radians(obr))
        if abs(s-1).max()>.12: print('UWAGA wymiar',f.__name__,'zbudowany',(hi-lo).round(3),'zamówiony',w,h,d)
        for i in range(n,len(CZ)):
            V=(CZ[i][0]-q)*s; V=np.stack([x+c*V[:,0]+sn*V[:,2],y+V[:,1],z-sn*V[:,0]+c*V[:,2]],1); CZ[i]=(V,*CZ[i][1:])
        return r
    return g
# ---------- siedziska ----------
@wsp
def krzeslo(w=.46,d=.5,h=.82,mat=ZIEL,rama='drewno',podlok=False,s=None): # s = wysokość siedziska; rama 'drewno' albo 'metal' (rurka)
    s=s or min(.46,h*.57); a,b=w/2,d/2; m,k=mat; R=[.021,.013] if rama==D else [.012,.012]; T=[.013,.021,.013] if rama==D else [.012]*3
    for e in (-1,1):
        rura([(e*(a-.05),s-.05,-b+.05),(e*(a-.015),0,-b+.015)],R,4,rama); rura([(e*(a-.015),0,b-.02),(e*(a-.045),s-.03,b-.1),(e*(a-.05),h-.05,b-.035)],T,4,rama)
        if podlok: rura([(e*(a-.03),s-.05,-b+.07),(e*(a-.012),s+.2,-b+.09),(e*(a-.03),s+.22,b-.09)],[.016,.014,.014],4,rama); p(e*(a-.012)-.022,e*(a-.012)+.022,s+.2,s+.225,-b+.06,b-.1,D,.007)
    p(-a+.04,a-.04,s-.095,s-.045,-b+.03,b-.08,rama,.006)
    poducha(-a+.015,a-.015,s-.05,s,-b,b-.085,m,.03,kolor=k,mac=lambda v:(v[0]*(1-.12*(v[2]+b)/d),v[1]-.018*(v[2]+b)/d*2,v[2]))
    poducha(-a+.025,a-.025,h-.25,h,b-.1,b-.055,m,.03,kolor=k,mac=lambda v:(v[0],v[1],v[2]+.13*(v[1]-h+.25)-.32*v[0]*v[0]))
@wsp
def hoker(w=.4,d=.4,h=.92,mat=BORDO,rama='metal',oparcie=True): # stołek barowy z podnóżkiem
    s=h-.17 if oparcie else h; a,b=w/2,d/2; m,k=mat; r=(.013,.012) if rama==M else (.022,.014); nogi(a-.012,b-.012,s-.06,rama,r,.05); q=.3; e=.05*(q/(s-.06)); X,Z=a-.012-e,b-.012-e
    for u,v,u2,v2 in ((-X,-Z,X,-Z),(X,-Z,X,Z),(X,Z,-X,Z),(-X,Z,-X,-Z)): rura([(u,q,v),(u2,q,v2)],.01,4,M)
    p(-a+.05,a-.05,s-.08,s-.055,-b+.05,b-.05,rama,.005); poducha(-a+.01,a-.01,s-.06,s,-b+.01,b-.02,m,.035,kolor=k)
    if oparcie:
        for u in (-1,1): rura([(u*(a-.1),s-.07,b-.07),(u*(a-.1),s-.04,b-.005),(u*(a-.1),h-.06,b-.012)],.01,4,M)
        poducha(-a+.02,a-.02,h-.12,h,b-.06,b-.018,m,.025,kolor=k,mac=lambda v:(v[0],v[1],v[2]-.5*v[0]*v[0]+.01))
@wsp
def fotel_biurowy(w=.52,d=.52,h=.88,mat=ZIEL,podlok=False): # obrotowe, pięć ramion na kółkach
    m,k=mat; q=min(w,d)/2; s=.48; b=d/2
    for i in range(5): t=2*pi*i/5+pi/2; rura([(cos(t)*.02,.11,sin(t)*.02),(cos(t)*(q-.01),.055,sin(t)*(q-.01))],[.022,.014],4,M); cyl(cos(t)*(q-.025),sin(t)*(q-.025),.025,0,.05,K,CZR)
    rura([(0,.06,0),(0,s-.06,0)],.026,4,M); p(-.12,.12,s-.09,s-.055,-.12,.14,M,.006,ST); poducha(-w/2+.02,w/2-.02,s-.06,s+.015,-b+.01,b-.07,m,.04,kolor=k); rura([(0,s-.07,.1),(0,s-.04,b-.01),(0,h-.14,b-.02)],.017,4,M,ST)
    poducha(-w/2+.04,w/2-.04,s+.13,h,b-.08,b-.02,m,.04,kolor=k,mac=lambda v:(v[0],v[1],v[2]+.08*(v[1]-s-.13)-.35*v[0]*v[0]))
    if podlok:
        for e in (-1,1): rura([(e*.1,s-.07,.02),(e*(w/2-.02),s-.05,.02),(e*(w/2-.02),s+.19,.02)],.013,4,M,ST); p(e*(w/2-.025)-.025,e*(w/2-.025)+.025,s+.185,s+.215,-.14,.13,K,.008,CZR)
@wsp
def sofa(w=1.9,d=.86,h=.8,mat=ZIEL,miejsca=None,boki=True): # ród fotela z holu: poduchy, pochylone oparcie, boki, zwężane nogi
    m,k=mat; n=miejsca or max(1,round((w-.3)/.6)); a,b=w/2,d/2; g=.15 if boki else .02; i0=-a+g; q=(w-2*g)/n; s=.44
    p(-a+.05,a-.05,.2,.31,-b+.04,b-.06,m,.03,k)
    for i in range(n):
        u=i0+i*q; poducha(u+.003,u+q-.003,.29,s,-b,b-.24,m,.055,kolor=k); poducha(u+.003,u+q-.003,s-.12,h,b-.26,b-.12,m,.06,kolor=k,mac=lambda v:(v[0],v[1],v[2]+.26*max(0,v[1]-s+.1)))
    if boki:
        for e in (-1,1): poducha(e*(a-.09)-.075,e*(a-.09)+.075,.2,.6,-b+.005,b-.05,m,.06,kolor=k,mac=lambda v,e=e:(v[0]+e*.05*max(0,v[1]-.3),v[1]-.04*(v[2]+b),v[2]))
    N=[-a+.14,a-.14]+([0] if w>2.0 else [])
    for x in N:
        e=(x>0)-(x<0)
        for t in (-1,1): rura([(x,.22,t*(b-.12)),(x+e*.05,0,t*(b-.04))],[.028,.015],4,D)
@wsp
def lawka(w=1.4,d=.4,h=.45,mat=ORZECH,rama='drewno',listwy=0): # ława bez oparcia; mat obicie/kolory = poducha, drewno = blat albo listwy
    m,k=mat; a,b=w/2,d/2; y=h-.06
    for x in ([-a+.16,a-.16] if w<1.7 else [-a+.16,0,a-.16]):
        for t in (-1,1): rura([(x,y,t*(b-.08)),(x+(.04 if x>.01 else -.04 if x<-.01 else 0),0,t*(b-.025))],[.024,.014] if rama==D else [.013,.013],4,rama)
    if m==D and not listwy: p(-a+.06,a-.06,y-.05,y,-b+.06,b-.06,D,0); blat(w,d,y+.02,h,D,None,.05)
    elif listwy:
        p(-a+.13,-a+.18,y-.02,y+.03,-b+.02,b-.02,rama,0); p(a-.18,a-.13,y-.02,y+.03,-b+.02,b-.02,rama,0); q=d/listwy; [p(-a,a,y+.03,h,-b+i*q+.008,-b+(i+1)*q-.008,m,.006,k) for i in range(listwy)]
    else:
        p(-a+.03,a-.03,y-.05,y-.01,-b+.03,b-.03,rama if rama==D else M,.006); n=max(1,round(w/.6)); q=w/n; [poducha(-a+i*q+.002,-a+(i+1)*q-.002,y-.015,h,-b,b,m,.035,kolor=k) for i in range(n)]
# ---------- stoły, biurka ----------
@wsp
def stol(w=1.6,d=.9,h=.76,mat=ORZECH,rama='drewno',r=.07,oskrz=True): # prostokątny lub kwadratowy, ścięte rogi, oskrzynia, rozchylone nogi
    m,k=mat; blat(w,d,h-.038,h,m,k,r)
    if oskrz: p(-w/2+.09,w/2-.09,h-.115,h-.036,-d/2+.09,d/2-.09,rama,0,None,'g')
    nogi(w/2-.045,d/2-.045,h-.036,rama,(.03,.016) if rama==D else (.016,.016),.05)
@wsp
def stolik_okragly(w=.6,d=.6,h=.6,mat=ORZECH,k_st=ST): # ośmiokątny blat na stalowej nodze z talerzem
    m,k=mat; q=w/2; obrot([(0,0),(q*.62,0),(q*.62,.018),(.035,.055),(.028,h-.09),(q*.45,h-.034),(0,h-.034)],0,0,8,M,k_st); obrot([(0,h-.036),(q-.012,h-.036),(q,h-.024),(q,h-.01),(q-.012,h),(0,h)],0,0,8,m,k,30)
@wsp
def biurko(w=1.4,d=.7,h=.75,szafki='p',mat=ORZECH,sukno=False,n=3): # siedzący od −z; szafki: 'p' (+x), 'l' (−x), 'lp' albo ''; n szuflad
    m,k=mat; a,b=w/2,d/2; t=h-.038; blat(w,d,t,h,m,k,.05); sz=min(.42,w*.3); L_=-a+.06; P_=a-.06
    if sukno: blat(w*.62,d*.6,h-.002,h+.004,K,BU,.03,0,-d*.1)
    y0=.13; 
    for e in szafki:
        x0,x1=(P_-sz,P_) if e=='p' else (L_,L_+sz); p(x0,x1,y0,t+.002,-b+.05,b-.05,m,0,k,'g'); szuflady(x0,x1,[y0+.005+i*(t-y0-.01)/n for i in range(n+1)],-b+.05,m,k,.13)
        for x,ex in ((x0+.05,-1),(x1-.05,1)):
            for ez in (-1,1): rura([(x,y0+.01,ez*(b-.1)),(x+ex*.03,0,ez*(b-.065))],[.024,.014],4,D)
    for e,x in (('l',-1),('p',1)):
        if e not in szafki:
            for ez in (-1,1): rura([(x*(a-.08),t,ez*(b-.09)),(x*(a-.04),0,ez*(b-.05))],[.03,.015],4,D)
    x0=L_+sz if 'l' in szafki else L_+.03; x1=P_-sz if 'p' in szafki else P_-.03
    p(x0-.01,x1+.01,t-.1,t+.002,-b+.07,-b+.09,m,0,k,'g'); p(x0-.01,x1+.01,h*.42,t+.002,b-.09,b-.07,m,0,k,'g')
# ---------- regały, szafy ----------
def zlozone(x,z,w,d,y0,y1,k=KO): # złożona pościel, ręczniki, koce: wypukły bok, 18 trójkątów
    R=lambda q,y:[(x-w/2+q,y,z-d/2+q),(x+w/2-q,y,z-d/2+q),(x+w/2-q,y,z+d/2-q),(x-w/2+q,y,z+d/2-q)]; g=y1-y0; loft([R(.012,y0),R(0,y0+g*.5),R(.012,y1-.004)],K,k,75)
@wsp
def regal(w=1.2,d=.42,h=1.9,n=4,rodzaj='drewno',zaw=None,ziarno=1,plecy=None,mat=None): # rodzaj 'drewno' albo 'stal' (kątowniki); zaw: ksiazki, teczki, posciel, kartony, puszki, talerze, butelki albo None; zwraca wierzchy półek i prześwit
    r=np.random.default_rng(ziarno); a,b=w/2,d/2; m,k=mat or ORZECH; plecy=rodzaj==D if plecy is None else plecy
    if rodzaj==D:
        for e in (-1,1): p(e*(a-.016)-.016,e*(a-.016)+.016,0,h-.03,-b+.012,b,m,.005,k,'d')
        p(-a,a,h-.035,h,-b,b,m,.008,k); p(-a+.03,a-.03,0,.08,-b+.035,-b+.05,m,0,k); y0=.08; Y=[y0+i*(h-.035-y0)/n for i in range(n)]; [p(-a+.03,a-.03,y,y+.026,-b+.018,b-.014,m,0,k) for y in Y]; Y=[y+.026 for y in Y]; pr=(h-.035-y0)/n-.026
        if plecy: p(-a+.02,a-.02,.05,h-.03,b-.016,b-.002,m,0,k)
        zp,zt=-b+.03,b-.018
    else:
        for ex in (-1,1):
            for ez in (-1,1): p(ex*(a-.018)-.018,ex*(a-.018)+.018,0,h,ez*(b-.018)-.018,ez*(b-.018)+.018,M,0,ST)
            p(ex*(a-.018)-.006,ex*(a-.018)+.006,h*.5,h*.5+.04,-b+.03,b-.03,M,0,ST)
        y0=.12; Y=[y0+i*(h-.06-y0)/(n-1) for i in range(n)]; [p(-a+.006,a-.006,y-.035,y,-b+.006,b-.006,M,0,JST) for y in Y]; pr=(h-.06-y0)/(n-1)-.04; zp,zt=-b+.03,b-.03
        if plecy: p(-a+.01,a-.01,y0-.03,h-.06,b-.012,b-.004,M,0,JST)
    X0,X1=-a+.045,a-.045
    for j,y in enumerate(Y if zaw else []):
        q=pr if y+pr<=h else h-y
        if rodzaj!=D and j==len(Y)-1: q=.28
        if y+.08>h or (rodzaj!=D and j==len(Y)-1): continue
        if zaw=='ksiazki': ksiazki(X0,X1 if r.random()<.6 else X1-.18*w,y,zp,zt,min(q*.92,.32),r)
        elif zaw=='teczki':
            x=X0; kl=[BO,GR,BU,BR,7]
            while x<X1-.2: u=min(r.uniform(.24,.4),X1-x); e=min(q*.9,.33); c=int(r.choice(kl)); p(x,x+u-.008,y,y+e,zp,zt,K,0,c,'dt'); p(x+.012,x+u-.02,y+e*.55,y+e*.8,zp-.003,zp,K,0,KR,'t'); x+=u+(.1 if r.random()<.2 else 0)
        elif zaw=='posciel':
            c=max(1,int((X1-X0)/.36)); u=(X1-X0)/c
            for i in range(c):
                e=int(r.integers(2,4)); hh=min(.11,q*.9/3); 
                for t in range(e): zlozone(X0+(i+.5)*u,(zp+zt)/2,u-.03,zt-zp-.01,y+t*hh,y+(t+1)*hh,int(r.choice([KO,KR,19,KO,6])))
        elif zaw=='kartony':
            x=X0
            while x<X1-.2: u=min(r.uniform(.26,.46),X1-x); e=min(q*r.uniform(.6,.9),.42); p(x,x+u-.02,y,y+e,zp+r.uniform(0,.03),zt,K,.006,int(r.choice([7,20,23,7])),'d'); x+=u+r.uniform(0,.08)
        elif zaw=='puszki':
            c=int((X1-X0)/.15); 
            for i in range(c):
                if r.random()<.85: cyl(X0+.075+i*(X1-X0-.15)/max(1,c-1),zp+.08,.055,y,y+min(q*.7,float(r.choice([.13,.17,.22]))),K,int(r.choice([BU,BO,KO,6,7])))
        elif zaw=='talerze':
            c=int((X1-X0)/.27)
            for i in range(c): e=min(q*.7,r.uniform(.06,.2)); xx=X0+.13+i*(X1-X0-.26)/max(1,c-1); loft([owal(.12,.12,y,xx,0),owal(.22,.22,y+.02,xx,0),owal(.22,.22,y+e,xx,0)],K,KO)
        elif zaw=='butelki':
            c=int((X1-X0)/.2)
            for i in range(c):
                if r.random()<.85: butelka(X0+.05+i*(X1-X0-.1)/max(1,c-1),y,zp+.06,min(q*.85,r.uniform(.24,.3)),int(r.choice([BU,BR,BO,18,9,GR])))
    return Y,pr
def butelka(x,y,z,h=.28,k=BU,r=.038): # 5 boków, 38 trójkątów
    N=5; R=lambda q,yy:[(x+cos(2*pi*i/N)*q,yy,z+sin(2*pi*i/N)*q) for i in range(N)]; loft([R(r,y),R(r,y+h*.6),R(r*.38,y+h*.76),R(r*.38,y+h)],K,k)
@wsp
def szafa(w=1.2,d=.6,h=2,drzwi=2,mat=ORZECH,rodzaj='pelna',nozki=False,zaw=None,ziarno=1): # rodzaj: 'pelna', 'witryna' (góra przeszklona), 'stal' (szafa metalowa, gładka)
    m,k=mat; a,b=w/2,d/2; z=-b+.022; y0=.14 if nozki else .07
    if nozki: nogi(a-.05,b-.05,y0+.01,D,(.026,.015),.04)
    else: p(-a+.03,a-.03,0,y0+.005,-b+.06,b-.02,K,0,CZR,'dg')
    if rodzaj=='stal':
        p(-a,a,y0,h,z,b,m,.01,k); q=(w-.03)/drzwi
        for i in range(drzwi):
            x=-a+.015+i*q; czolo(x,x+q,y0+.015,h-.02,z,m,k,.014); uchwyt(x+q-.05 if i%2==0 and drzwi>1 or drzwi==1 else x+.05,h*.52,z-.014,.12,True); [p(x+q/2-.09,x+q/2+.09,h-.16-t*.035,h-.145-t*.035,z-.017,z-.013,K,0,CZR,'t') for t in range(3)]
    elif rodzaj=='witryna':
        yb=h*.42; p(-a+.008,a-.008,y0,yb,z,b,m,.006,k); drzwiczki(-a+.012,a-.012,y0+.01,yb-.01,z,drzwi,m,k); p(-a,a,yb,yb+.025,-b,b,m,.006,k)
        for e in (-1,1): p(e*(a-.02)-.012,e*(a-.02)+.012,yb+.02,h-.03,z,b-.002,m,0,k)
        p(-a+.02,a-.02,yb+.02,h-.03,b-.015,b,m,0,k); p(-a,a,h-.035,h,-b,b,m,.008,k); r=np.random.default_rng(ziarno); n=2 if h<1.7 else 3
        for j in range(n):
            y=yb+.025+j*(h-.06-yb)/n
            if j: p(-a+.03,a-.03,y-.018,y,z+.02,b-.015,m,0,k)
            if zaw=='ksiazki' or zaw is None: ksiazki(-a+.05,a-.05,y,z+.05,b-.016,(h-.06-yb)/n*.82,r)
            elif zaw=='sloje': [cyl(-a+.12+i*.13,0,.045,y,y+float(r.uniform(.1,.17)),'szklo' if i%2 else K,None if i%2 else int(r.choice([KO,BR,BU]))) for i in range(int((w-.16)/.13))]
        q=(w-.024)/drzwi
        for i in range(drzwi): # skrzydła: sama rama, w środku widać półki (szyba jest nieprzezroczysta, więc jej nie ma)
            x0=-a+.012+i*q; x1=x0+q; Y0=yb+.03; Y1=h-.04; R=lambda e,zz:[(x0+.004+e,Y0+e,zz),(x1-.004-e,Y0+e,zz),(x1-.004-e,Y1-e,zz),(x0+.004+e,Y1-e,zz)]; loft([R(0,z),R(0,z-.018),R(.04,z-.018),R(.04,z)],m,k,30,True); uchwyt(x1-.022 if i%2==0 else x0+.022,Y0+.35*(Y1-Y0),z-.018,.12,True)
    else: p(-a+.008,a-.008,y0,h-.03,z,b,m,.006,k); p(-a,a,h-.035,h,-b,b,m,.008,k); drzwiczki(-a+.012,a-.012,y0+.01,h-.045,z,drzwi,m,k,wys=min(1.05,h*.55))
@wsp
def komoda(w=.9,d=.42,h=.85,uklad='s',mat=ORZECH,n=3,wierzch=None): # uklad: ciąg pól 's' szuflady, 'd' drzwiczki; np. 'sd', 'dsd'
    m,k=mat; a,b=w/2,d/2; z=-b+.03; nogi(a-.04,b-.04,.17,D,(.026,.014),.045); p(-a+.012,a-.012,.15,h-.03,z,b-.004,m,.006,k); blat(w,d,h-.034,h,*(wierzch or mat),r=.04); q=(w-.04)/len(uklad)
    for i,u in enumerate(uklad):
        x=-a+.02+i*q
        if u=='s': szuflady(x,x+q,[.16+j*(h-.2)/n for j in range(n+1)],z,m,k,.16)
        else: drzwiczki(x,x+q,.16,h-.04,z,2 if q>.62 else 1,m,k)
# ---------- drobiazgi ----------
@wsp
def wieszak(w=.46,d=.46,h=1.75): # stojak na płaszcze
    q=min(w,d)/2*1.414
    for i in range(4): t=pi/4+i*pi/2; c,s=cos(t),sin(t); rura([(c*.015,.24,s*.015),(c*(q-.01),0,s*(q-.01))],[.02,.014],4,D); rura([(c*.015,h-.24,s*.015),(c*.12,h-.2,s*.12),(c*.17,h-.08,s*.17)],[.015,.013,.011],4,D)
    rura([(0,.1,0),(0,h-.05,0)],[.028,.02],4,D); obrot([(0,h-.06),(.032,h-.045),(.032,h-.02),(0,h)],0,0,8,D)
def plaszcz(x,y,z,k,dl=.95,szer=.42,gr=.1): # y = drążek; ramiona wzdłuż z
    R=lambda yy,g,s:[(x-g/2,yy,z-s*.4),(x,yy,z-s/2),(x+g/2,yy,z-s*.4),(x+g/2,yy,z+s*.4),(x,yy,z+s/2),(x-g/2,yy,z+s*.4)]; loft([R(y-.08-dl,gr*1.4,szer*1.12),R(y-.08-dl*.5,gr*1.05,szer*.92),R(y-.13,gr,szer),R(y-.045,gr*.5,.12)],K,k,60)
@wsp
def wieszak_szatnia(w=1.8,d=.55,h=1.75,plaszcze=.8,ziarno=6): # drążek na ramie, półka na kapelusze, płaszcze i wieszaki
    r=np.random.default_rng(ziarno); a,b=w/2,d/2; y=h-.2
    for e in (-1,1): p(e*(a-.03)-.03,e*(a-.03)+.03,0,.045,-b,b,M,.008,ST); rura([(e*(a-.03),.04,0),(e*(a-.03),h-.02,0)],.02,4,M)
    rura([(-a+.02,y,0),(a-.02,y,0)],.015,4,M); p(-a+.01,a-.01,h-.03,h,-.16,.16,D,.006); p(-a+.04,a-.04,.16,.18,-.03,.03,M,0,ST); n=int((w-.2)/.17)
    for i in range(n):
        x=-a+.13+i*(w-.26)/max(1,n-1)
        if r.random()<plaszcze: plaszcz(x,y,0,int(r.choice([BO,BU,GR,BR,ZI,7,6])),r.uniform(.72,1.0))
        else: loft([[(x-.01,y-.13,-.2),(x+.01,y-.13,-.2),(x+.01,y-.13,.2),(x-.01,y-.13,.2)],[(x-.008,y-.06,-.02),(x+.008,y-.06,-.02),(x+.008,y-.06,.02),(x-.008,y-.06,.02)]],D); rura([(x,y-.07,0),(x,y+.02,0)],.005,4,M)
def lisc(a,b,l,el,k,sz=.36): # a nasada, b kierunek, l długość, el wzniesienie; jednostronny jak w holu: materiał lisc jest dwustronny
    a=np.array(a,float); d=np.array([cos(b)*cos(el),sin(el),sin(b)*cos(el)]); s=np.array([-sin(b),0,cos(b)]); c=a+d*l*.48; u=np.array([0,.05*l,0]); V=[a,c-s*l*sz+u,c,c+s*l*sz+u,a+d*l*1.05-np.array([0,.26*l,0])]; F=[[2,1,0],[3,2,0],[2,4,1],[3,4,2]]; dodaj(V,F,'lisc',None,25,k)
@wsp
def donica(w=.6,d=.6,h=1.45,ziarno=3,lisci=11,mat=(L,None)): # fikus w lastrykowej donicy
    r=np.random.default_rng(ziarno); q=min(.5,w*.74,h*.3); hd=q*.9; m,k=mat; loft([sciety(q*.86,q*.86,.04,.05),sciety(q,q,hd,.06),sciety(q-.07,q-.07,hd,.05),sciety(q-.08,q-.08,hd-.04,.05)],m,k,30); p(-q*.36,q*.36,0,.045,-q*.36,q*.36,K,0,CZR,'d'); p(-q/2+.045,q/2-.045,hd-.045,hd-.03,-q/2+.045,q/2-.045,K,0,BR,'d')
    H=h-hd; S=min(w,.8); n0=len(CZ)
    for i in range(3):
        f=i*2.1+r.uniform(0,.8); hh=H*(.8,.66,.5)[i]; g=lambda t:np.array([cos(f)*(.04+S*.16*t*t),hd-.05+hh*t,sin(f)*(.04+S*.16*t*t)]); rura([g(0),g(.5),g(1)],[.014,.011,.006],4,K,9)
        for j in range(lisci): t=.22+.78*j/(lisci-1); lisc(g(t),j*2.4+i+r.uniform(-.3,.3),S*.62*(1-.25*t),1.15 if j==lisci-1 else .75-.5*(1-t)+r.uniform(-.1,.1),int(r.choice([15,16,16,17])))
    P=np.concatenate([c[0] for c in CZ[n0:]]); lo,hi=P.min(0),P.max(0); sk=(h-hd)/(hi[1]-hd) # roślina wypełnia zamówiony obrys, donica się nie odkształca
    for c in CZ[n0:]: c[0][:]=np.stack([(c[0][:,0]-lo[0])/(hi[0]-lo[0])*w-w/2,hd+(c[0][:,1]-hd)*sk,(c[0][:,2]-lo[2])/(hi[2]-lo[2])*d-d/2],1)
@wsp
def dywan(w=3,d=2.2,h=.012,okragly=False,mat=(K,BO),pas=True): # okrągły = wzór gwiazdy z holu; prostokątny: obrzeże i kremowy pas
    if okragly:
        n=16; a=w/2; V=[(0,h,0)]+[(cos(2*pi*i/n)*a,h,sin(2*pi*i/n)*d/2) for i in range(n)]+[(cos(2*pi*i/n)*a,0,sin(2*pi*i/n)*d/2) for i in range(n)]; c=lambda j:(.5+cos(2*pi*j/n)*.49,.5+sin(2*pi*j/n)*.49)
        dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i] for i in range(n)],'dywan',[[(.5,.5),c(i+1),c(i)] for i in range(n)]+[[c(i),c(i+1),c(i+1),c(i)] for i in range(n)]); return
    m,k=mat; e=min(w,d); R=lambda q,y:[(-w/2+q,y,-d/2+q),(w/2-q,y,-d/2+q),(w/2-q,y,d/2-q),(-w/2+q,y,d/2-q)]
    pp=[0,.0]+([e*.07,e*.10] if pas else [])
    loft([R(0,0),R(0,h),R(pp[2] if pas else e*.45,h)],m,k,30)
    if pas: CZ.pop(); obw=lambda a,b,mt,kk:dodaj(R(a,h)+R(b,h),[[(i+1)%4,i,4+i,4+(i+1)%4] for i in range(4)],mt,None,30,kk); dodaj(R(0,0)+R(0,h),[[(i+1)%4,i,4+i,4+(i+1)%4] for i in range(4)],m,None,30,k); obw(0,e*.07,m,k); obw(e*.07,e*.095,K,7); dodaj(R(e*.095,h),[[3,2,1,0]],m,None,30,k)
@wsp
def telefon(w=.25,d=.2,h=.17,k=CZR): # tarczowy, tarcza w −z
    a=w*.42; f=lambda q,y,z0,z1:[(-q,y,z0),(q,y,z0),(q,y,z1),(-q,y,z1)]; b=d/2; loft([f(a,0,-b,b),f(a,h*.2,-b,b),f(a*.74,h*.62,0,b*.8),f(a*.62,h*.7,b*.1,b*.7)],K,k,35)
    sl=(h*.42)/b; obrot([(0,0),(d*.27,0),(d*.27,.01),(d*.12,.012),(d*.12,.016),(0,.017)],0,0,8,K,KO,mac=lambda q:(q[0],h*.41+q[1]+sl*q[2]*.9,q[2]*.9-b*.5-q[1]*.6))
    y=h-.03; z=b*.4; rura([(-w/2+.004,y-.02,z),(-w*.33,y,z),(w*.33,y,z),(w/2-.004,y-.02,z)],[.026,.018,.018,.026],4,K,k)
    for e in (-1,1): p(e*w*.2-.01,e*w*.2+.01,h*.6,y,z-.02,z+.02,K,0,k,'dg')
@wsp
def lampka(w=.34,d=.34,h=.55,k=None): # stołowa z kloszem jak na ladzie
    q=w/2; hk=min(h*.46,w*.75); b=q*.52; obrot([(0,0),(b,0),(b,.018),(b*.5,.045),(.013,.08),(.013,h-hk*.5),(0,h-hk*.5)],0,0,8,M,k); obrot([(0,h-hk+.004),(q,h-hk),(q*.6,h),(0,h-.004)],0,0,8,'swiatlo')
@wsp
def lampka_biurkowa(w=.2,d=.32,h=.42,k=ZI): # talerz, zgięte ramię, blaszany klosz pochylony do przodu
    b=d/2; q=w/2; e=1/cos(pi/8); obrot([(0,0),(q*.9*e,0),(q*.9*e,.02),(.025,.035),(0,.035)],0,b-q*.9,8,M,ST); rura([(0,.03,b-q*.9),(0,h*.68,b-.02),(0,h-.035,b*.2)],.011,4,M,ST)
    c=-b+q*.95; y=h-.15; T=lambda v:(v[0],v[1]+.32*(v[2]-c),v[2]); obrot([(q*e,y),(q*e,y+.015),(q*.42*e,h-.05),(q*.3,h-.02),(0,h-.02)],0,c,8,K,k,mac=T); obrot([(0,y+.004),(q*.96*e,y+.002)],0,c,8,'swiatlo',mac=lambda v:T((v[0],v[1],v[2]))); rura([(0,h-.035,b*.2),(0,h-.03,c+.01)],.014,4,M,ST)
@wsp
def kosz(w=.28,d=.28,h=.5,mat=CSTAL): # z obręczą i cofniętym wnętrzem
    m,k=mat; q=w/2; obrot([(0,0),(q*.8,0),(q*.95,h-.035),(q,h-.03),(q,h),(q*.88,h),(q*.7,h*.35),(0,h*.35)],0,0,8,m,k,30)
@wsp
def popielnica(w=.26,d=.26,h=.62): q=w/2; obrot([(0,0),(q,0),(q,.018),(.035,.045),(.018,.09),(.018,h-.09),(q*.7,h-.05),(q,h),(q*.86,h),(q*.5,h-.03),(0,h-.03)],0,0,8,M,ST)
# ---------- łazienka ----------
@wsp
def umywalka(w=.56,d=.46,h=.86,noga=True,lustro_=False): # wisi na ścianie (tył +z); h z baterią, a z lustro_=True h obejmuje lustro z półką i lampką nad nim
    y=.8 if lustro_ else h-.07; b=d/2; misa(w,d,y)
    if noga: loft([sciety(.2,.16,0,.04,0,b-.12),sciety(.15,.13,.12,.035,0,b-.12),sciety(.15,.13,y-.32,.035,0,b-.12),sciety(.22,.18,y-.165,.04,0,b-.13)],K,KO)
    else: rura([(0,y-.15,-.02),(0,y-.3,-.02),(0,y-.3,b-.02)],.017,4,M); p(-.14,.14,y-.16,y-.06,b-.05,b,K,0,KO)
    kran(0,y-.005,b-.06,.13,.075); [cyl(e*.09,b-.06,.018,y-.005,y+.03,M) for e in (-1,1)]
    if lustro_:
        a=min(w*.42,.36); p(-a,a,1.02,1.035,b-.11,b,M,.004); p(-a,a,1.08,h-.1,b-.02,b,M,.005); p(-a+.02,a-.02,1.1,h-.12,b-.024,b-.02,'szklo',0,None,'t'); p(-a*.75,a*.75,h-.07,h,b-.075,b,'swiatlo',.012)
@wsp
def lustro(w=.5,d=.03,h=.7,mat=STAL,ram=.025): # rama i cofnięta tafla, ścięte rogi
    m,k=mat; a,b,c=w/2,h/2,min(.05,w*.12); f=lambda e,z:[(x,y+b,z) for x,_,y in sciety(w-2*e,h-2*e,0,c)]; loft([f(0,d/2),f(0,-d/2+.004),f(.005,-d/2),f(ram,-d/2),f(ram,-d/2+.008)],m,k,30); dodaj([(x,y,z-.001) for x,y,z in f(ram-.001,-d/2+.008)],[list(range(8))[::-1]],'szklo')
@wsp
def wc(w=.38,d=.66,h=.8,deska=BR): # miska kompaktowa ze zbiornikiem
    b=d/2; q=w-.02; dl=d*.62; c=-b+dl/2; loft([owal(q*.56,dl*.6,0,0,c+.06),owal(q*.5,dl*.52,.12,0,c+.06),owal(q*.95,dl*.96,.34,0,c),owal(q,dl,.385,0,c),owal(q*.66,dl*.66,.385,0,c),owal(q*.4,dl*.36,.24,0,c+.02)],K,KO,45); p(-.09,.09,0,.38,c+dl*.3,b-.05,K,.02,KO)
    loft([owal(q,dl,.385,0,c),owal(q*1.02,dl*1.01,.405,0,c),owal(q*.62,dl*.62,.408,0,c),owal(q*.62,dl*.62,.385,0,c)],K,deska,40,True)
    loft([sciety(w*.9,.17,.37,.03,0,b-.085),sciety(w,.19,h-.06,.03,0,b-.095)],K,KO); loft([sciety(w+.0,.195,h-.062,.03,0,b-.0975),sciety(w,.195,h-.03,.03,0,b-.0975),sciety(w*.92,.16,h-.012,.03,0,b-.095)],K,KO,30); cyl(0,b-.095,.022,h-.015,h,M)
@wsp
def pisuar(w=.36,d=.34,h=.62): # wiszący; tył +z, wnęka od przodu
    a,b=w/2,d/2; V=lambda y,wz,z0,z1:[(-wz,y,z1),(-wz*.96,y,z0+(z1-z0)*.35),(-wz*.5,y,z0),(wz*.5,y,z0),(wz*.96,y,z0+(z1-z0)*.35),(wz,y,z1)]
    loft([V(0,a*.45,b-.1,b),V(.1,a*.8,-b+.12,b),V(.2,a,-b,b),V(.235,a,-b,b),V(.24,a*.78,-b+.035,b-.05),V(.13,a*.5,-b+.1,b-.07)],K,KO,45)
    loft([[(-a,.23,b),(-a,.23,b-.12),(-a+.035,.23,b-.13),(-a+.05,.23,b-.055),(a-.05,.23,b-.055),(a-.035,.23,b-.13),(a,.23,b-.12),(a,.23,b)],[(-a*.86,h-.06,b),(-a*.86,h-.06,b-.13),(-a*.7,h-.06,b-.14),(-a*.66,h-.06,b-.06),(a*.66,h-.06,b-.06),(a*.7,h-.06,b-.14),(a*.86,h-.06,b-.13),(a*.86,h-.06,b)]],K,KO,40); loft([sciety(w*.87,.15,h-.065,.03,0,b-.075),sciety(w*.8,.13,h-.02,.03,0,b-.067)],K,KO); rura([(0,h-.03,b-.05),(0,h,b-.05)],.015,4,M)
# ---------- kontrola i podgląd ----------
def kontrola(nazwy=None): # bryły wywrócone na lewą stronę i otwarte krawędzie (metry); lampy, liście, dywany pomijane
    for n in nazwy or MEBLE:
        zle=0; otw=0
        for V,F,m,*_ in czesci(MEBLE[n]):
            if m=='lisc': continue
            V=np.asarray(V); kr={}
            for f in F:
                for a,b in zip(f,f[1:]+f[:1]): q=tuple(sorted((tuple(V[a].round(5)),tuple(V[b].round(5))))); kr[q]=kr.get(q,0)+1
            o=sum(np.linalg.norm(np.subtract(*q)) for q,c in kr.items() if c==1); otw+=o
            if o<1e-6 and sum(np.dot(V[f[0]],np.cross(V[f[i]],V[f[i+1]])) for f in F for i in range(1,len(f)-1))<-1e-9: zle+=1
        print(f'{n:22s} odwrócone {zle}  otwarte {otw:.2f} m')
if __name__=='__main__':
    T={'krzeslo':lambda:krzeslo(.46,.5,.82),'krzeslo_met':lambda:krzeslo(.46,.5,.82,BORDO,'metal'),'krzeslo_pod':lambda:krzeslo(.56,.54,.84,GRANAT,podlok=True),'hok':lambda:hoker(.4,.4,.92),'fot_biur':lambda:fotel_biurowy(.6,.6,.98,podlok=True),'fot_biur2':lambda:fotel_biurowy(.52,.52,.88),'law':lambda:lawka(1.4,.4,.45),'law_ob':lambda:lawka(1.2,.4,.45,ZIEL),'pop':lambda:popielnica(.26,.26,.62),
     'sof3':lambda:sofa(1.9,.86,.8),'sof2':lambda:sofa(1.6,.84,.8,BORDO),'sto':lambda:stol(1.6,.9,.76),'sto_o':lambda:stolik_okragly(.6,.6,.6),
     'biu':lambda:biurko(1.4,.7,.75),'biu_tyl':lambda:biurko(1.4,.7,.75,obr=180),'biu_s':lambda:biurko(1.8,.85,.76,'lp',sukno=True),
     'reg':lambda:regal(1,.35,2.1,6,zaw='ksiazki'),'reg_t':lambda:regal(1.2,.42,1.9,5,zaw='teczki'),'reg_p':lambda:regal(1.2,.45,1.9,4,'stal',zaw='posciel'),'reg_k':lambda:regal(1.2,.5,1.9,4,'stal',zaw='kartony'),'reg_b':lambda:regal(1.2,.4,1.9,5,zaw='butelki'),'sza':lambda:szafa(1.2,.6,2),
     'sza_w':lambda:szafa(1,.45,1.9,rodzaj='witryna'),'sza_s':lambda:szafa(.8,.4,1.9,2,(K,BU),'stal'),'kom':lambda:komoda(.9,.42,.85),'kom2':lambda:komoda(1.4,.42,.8,'sdd'),'wie':lambda:wieszak(.46,.46,1.75),'wie_s':lambda:wieszak_szatnia(1.8,.55,1.75),
     'don':lambda:donica(.6,.6,1.45),'lus':lambda:lustro(.5,.03,.7),'umy':lambda:umywalka(.56,.46,.86),'umy_l':lambda:umywalka(.56,.46,1.95,lustro_=True),'wuc':lambda:wc(.38,.66,.8),'pis':lambda:pisuar(.36,.34,.62),'kos':lambda:kosz(.28,.28,.5),'tel':lambda:telefon(.25,.2,.17),'lam':lambda:lampka(.34,.34,.55),'lam_b':lambda:lampka_biurkowa(.2,.32,.42),'dyw':lambda:dywan(2,1.4,.012)}
    for n,f in T.items(): f.__name__=n; mebel(f)
    kontrola([a for a in sys.argv[1:] if a in MEBLE] or None); arkusz('wspolne')
