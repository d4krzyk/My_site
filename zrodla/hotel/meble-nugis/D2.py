# CZĘŚĆ D świata Nugis: piwnica, schron, maszyny, warsztat, szatnie, pralnia, magazyny, zaplecze basenu, dach. Podglądy: STYL-NUGIS.md
from stolarka import *; import W
V3=lambda *a:np.array(a,float)
def mk(k): return ('kolory',K[k]) if k in K else ('metal',None) if k=='stal' else ('metal',K['szary1']) if k=='stal2' else ('metal',K['szary2']) if k=='stal3' else (k,None)
def b(x0,x1,y0,y1,z0,z1,k='biel',r=.05,f=None,**kw): m,c=mk(k); bryla(x0,x1,y0,y1,z0,z1,m,min(r,(x1-x0)*.45,(z1-z0)*.45),f if f is not None else min(r*.6,(x1-x0)*.3,(z1-z0)*.3),kolor=c,**kw)
def kl(x0,x1,y0,y1,z0,z1,k='biel',mac=None): m,c=mk(k); klocek(x0,x1,y0,y1,z0,z1,m,c,mac)
def pod(x0,x1,y0,y1,z0,z1,k='biel',r=.09,puch=.03,mac=None): m,c=mk(k); pod_(x0,x1,y0,y1,z0,z1,m,min(r,(x1-x0)*.45,(z1-z0)*.45),c,mac,puch)
OSI={'x':lambda p:(p[1],-p[0],p[2]),'-x':lambda p:(-p[1],p[0],p[2]),'y':lambda p:(p[0],p[1],p[2]),'-y':lambda p:(p[0],-p[1],-p[2]),'z':lambda p:(p[0],-p[2],p[1]),'-z':lambda p:(p[0],p[2],-p[1])}
def T(c,os): g=OSI[os]; return lambda p:(lambda q:(c[0]+q[0],c[1]+q[1],c[2]+q[2]))(g(p))
def wal(c,os,prof,k='biel',n=8,kat=42,g=None): m,q=mk(k); toczone(prof,m,q,min(n,8),mac=g or T(c,os),kat=min(kat,45) if kat!=80 else 80)   # bryła obrotowa od punktu c w kierunku os; prof [(promień, odległość)…]
def beczka(c,os,R,l,k,n=8,e=None,pek=0): e=e or R*.45; wal(c,os,[(R*.55,0),(R,e),(R,l-e),(R*.55,l)],k)   # ośmiokątny zbiornik z dnami ściętymi jedną płaszczyzną
def rr(P,r=.06,k='krem',n=8,kon=True): 
    n=min(n,8)   # gruba prosta rura z łagodnymi kolanami
    P=[V3(*q) for q in P]; Q=[P[0]]
    for a,c,d in zip(P,P[1:],P[2:]): la,ld=np.linalg.norm(a-c),np.linalg.norm(d-c); u,w=(a-c)/la,(d-c)/ld; e=min(r*1.7,la*.48,ld*.48); Q+=[c+u*e,c+w*e]
    m,q=mk(k); rurka(Q+[P[-1]],r,m,q,n,kon,70)
def kol(c,os,r,k='stal2',g=.05,n=8): wal(c,os,[(r*1.5,-g/2),(r*1.5,g/2)],k,n,40)   # kołnierz na rurze o promieniu r
def pas(c,os,r,k,l=.10,n=8): wal(c,os,[(r+.008,-l/2),(r+.008,l/2)],k,n,40)
def obrecz(c,os,R,r,k='metal',n=8,m=4,kat=60):
    mm,q=mk(k); g=T(c,os); A=[g((cos(2*pi*i/n)*(R+r*cos(2*pi*j/m)),r*sin(2*pi*j/m),sin(2*pi*i/n)*(R+r*cos(2*pi*j/m)))) for i in range(n) for j in range(m)]
    dodaj(A,[[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j] for i in range(n) for j in range(m)],mm,None,kat,q)
def kolo(c,os,R=.12,k='bordo',s=.10):   # duże pulchne kółko zaworu; c: punkt na rurze, s: odległość kółka od osi rury
    g=OSI[os]; e=V3(*g((0,s,0))); p=V3(*c)+e; wal(c,os,[(.028,0),(.028,s)],'stal2',6); obrecz(p,os,R-.022,.024,k); wal(p-V3(*g((0,.02,0))),os,[(.045,0),(.035,.05)],k,6)
    for a in (0,pi/2): d=V3(*g((cos(a),0,sin(a))))*(R-.025); m,q=mk(k); rurka([p-d,p+d],.015,m,q,5,False)
def zegar_(c,os,r=.09,k='szary3',a=.8,tlo='biel',g=None):   # wielki zegar: gruba obręcz, jasna tarcza, jedna wskazówka
    g=g or T(c,os); w=lambda P,kk,n=8:wal(c,os,P,kk,n,40,g); w([(r,-.01),(r,.045),(r*.88,.064)],k); w([(r*.8,.05),(r*.78,.069)],tlo); kl(-r*.07,r*.07,.06,.077,-r*.18,r*.62,'cegla',lambda p:g((p[0]*cos(a)+p[2]*sin(a),p[1],-p[0]*sin(a)+p[2]*cos(a)))); w([(r*.17,.06),(r*.14,.084)],k,5)
def kor(x0,x1,P,k,f=.03): m,c=mk(k); bok((x0+x1)/2,x1-x0,P,m,c,f,38)   # korpus o wypukłym profilu bocznym P=[(z,y)…] na całą szerokość x0..x1
def lico(p0,p1):   # pochylone lico frontowe od p0=(z,y) na dole do p1=(z,y) u góry; zwraca at(x,t): układ (u w prawo, w głąb normalnej, v w górę lica)
    z0,y0=p0; z1,y1=p1; L=math.hypot(z1-z0,y1-y0); uy,uz=(y1-y0)/L,(z1-z0)/L
    return lambda x,t:(lambda p:(x+p[0],y0+(y1-y0)*t+uz*p[1]+uy*p[2],z0+(z1-z0)*t-uy*p[1]+uz*p[2]))
def plycL(g,w,h,k,r=.04,d=.024): m,c=mk(k); loft([(q,pierscien(w/2-o,h/2-o,r)) for q,o in ((-.006,0),(d*.45,0),(d,d*.7))],m,c,40,g,False)   # płycina na pochylonym licu
def lampkaL(g,r,k): wal(None,None,[(r*1.1,-.004),(r,.02),(r*.55,.042)],k,8,80,g)
def lampka(c,os,r,k): lampkaL(T(c,os),r,k)
def cokol(x0,x1,z0,z1,h,k='beton'): b(x0,x1,0,h,z0,z1,k,.08,.03,zw=.03)
def dlugi(l,P,k,mac=None,kat=40): # profil P=[(y,z)…] przeciwnie do zegara, wyciągnięty dokładnie od -l/2 do l/2 wzdłuż x
    m,c=mk(k); P=[(-y,z) for y,z in P][::-1]; loft([(-l/2,P),(l/2,P)],m,c,kat,OSI['x'])
def zebra(x0,x1,y0,y1,z,n,k='stal2',g=.03):   # kilka grubych listew kratki na licu z (wystają w -z)
    h=(y1-y0)/n
    for i in range(n): kl(x0,x1,y0+h*(i+.22),y0+h*(i+.72),z-g,z+.01,k)
def plycina(x0,x1,y0,y1,z,k='biel',g=.026,r=.04): m,c=mk(k); front(x0,x1,y0,y1,z,m,g,r,c)
def tyl(x0,x1,y0,y1,z,k,g=.026,r=.04): m,c=mk(k); w,h=(x1-x0)/2,(y1-y0)/2; loft([(q,pierscien(w-o,h-o,r,1,(x0+x1)/2,-(y0+y1)/2)) for q,o in ((-.006,0),(g*.45,0),(g,g*.7))],m,c,40,lambda p:(p[0],-p[2],z+p[1]),False)
def szyba(x0,x1,y0,y1,z,k='szklo',r=.03,g=.012): plycina(x0,x1,y0,y1,z,k,g,r)
def kolko(x,z,r=.05,k='czern',g=.04): wal((x-g/2,r,z),'x',[(r*.6,0),(r,g*.25),(r,g*.75),(r*.6,g)],k,8,50); kl(x-.012,x+.012,r,r*2.3,z-.012,z+.012,'stal2')
def slup(x,z,y0,y1,k='stal2',g=.03,r=.012): b(x-g,x+g,y0,y1,z-g,z+g,k,r,.006)

# ================= CHWYTY DRUGIEGO PRZEBIEGU: połączenia wspólne dla całej rodziny maszyn i mebli użytkowych =================
def bd(x,g,P,k='biel',f=.008,kat=38): m,c=mk(k); deska(P,g,m,c,f,lambda p:(x+p[2],p[1],p[0]),kat)      # profil boczny [(z,y)…] dowolny (także wklęsły), grubość g wokół x
def fd(z,g,P,k='biel',f=.008,kat=38,mac=None): m,c=mk(k); deska(P,g,m,c,f,(lambda p:mac((p[0],p[1],z+p[2]))) if mac else (lambda p:(p[0],p[1],z+p[2])),kat)   # profil od przodu [(x,y)…]
def pd(y,g,P,k='biel',f=.008,kat=38): m,c=mk(k); deska(P,g,m,c,f,lambda p:(p[0],y+p[2],p[1]),kat)     # profil z góry [(x,z)…]
def ob(x,z,w,d,r=.04,luk=(0,0,0),wt=None): return [(a+x,c+z) for a,c in obrys(w,d,r,wt,luk)]
def war(O,Y,k,kat=38,mac=None,dol=True): m,c=mk(k); warstwy(O,Y,m,c,kat,mac,dol)
def bl(O,y0,y1,k='drewno',mac=None): m,c=mk(k); blat(O,y0,y1,m,c,mac)
def pk(P,h,g,k='drewno',f=.008,H=None): m,c=mk(k); pasek(P,h,g,m,c,f,H=H)
def lo(R,k,kat=40,mac=None,dol=True,gora=True): m,c=mk(k); loft3(R,m,c,kat,mac,dol,gora)
def sied(O,y0,y1,k,mac=None,puch=.03,ks=None,szew=True): m,c=mk(k); siedzisko(O,y0,y1,m,c,mac,puch,szew,None if ks is None else K[ks])
def sruba(p,os,r=.014,k='stal3',h=.012): wal(p,os,[(r,-.004),(r,h)],k,6,30)
def beczka(c,os,R,l,k,n=8,e=None,pek=0): e=e or R*.42; wal(c,os,[(R*.36,0),(R*.74,e*.26),(R*.95,e*.66),(R,e),(R,l-e),(R*.95,l-e*.66),(R*.74,l-e*.26),(R*.36,l)],k,8,45)   # zbiornik z WYPUKŁYMI dennicami
def kol(c,os,r,k='stal2',g=.05,n=8): g=max(g,.05); wal(c,os,[(r*1.1,-g*.95),(r*1.5,-g*.5),(r*1.5,-.007),(r*1.34,-.006),(r*1.34,.006),(r*1.5,.007),(r*1.5,g*.5),(r*1.1,g*.95)],k,8,35)   # para kołnierzy z szyjkami i szczeliną uszczelki
def pas(c,os,r,k,l=.10,n=8): wal(c,os,[(r-.004,-l/2-.006),(r+.010,-l/2),(r+.010,l/2),(r-.004,l/2+.006)],k,8,35)
def opaska(c,os,R,k='biel',w=.06): wal(c,os,[(R-.006,-w/2),(R+.012,-w/2+.005),(R+.012,w/2-.005),(R-.006,w/2)],k,8,45)   # jeden pas na zbiorniku
def krociec(c,os,r,l=.10,k='stal2'): wal(c,os,[(r*1.75,-.02),(r*1.7,.012),(r*1.15,.035),(r*1.1,l-.05),(r*1.5,l-.03),(r*1.5,l)],k,8,38)   # króciec: spoina na płaszczu, szyjka i kołnierz
def obrecz(c,os,R,r,k='metal',n=8,m=4,kat=60):
    mm,q=mk(k); g=T(c,os); A=[g((cos(2*pi*(i+.5)/n)*(R+r*cos(2*pi*j/m)),r*sin(2*pi*j/m),sin(2*pi*(i+.5)/n)*(R+r*cos(2*pi*j/m)))) for i in range(n) for j in range(m)]
    dodaj(A,[[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j] for i in range(n) for j in range(m)],mm,None,kat,q)
def kolo(c,os,R=.12,k='bordo',s=.10,r=.05):   # pokrętło: dławica z nakrętką, trzpień, kółko o ramionach opadających do piasty
    g=OSI[os]; e=V3(*g((0,1,0))); C=V3(*c); wal(c,os,[(r*1.02,0),(r*.86,s*.52),(r*1.12,s*.54),(r*1.12,s*.66),(r*.45,s*.76),(.016,s*.78),(.016,s+.022)],'stal2',8,35); obrecz(C+e*s,os,R-.018,.019,k); wal(C+e*(s-.018),os,[(.034,0),(.034,.026),(.018,.040),(0,.042)],k,6,35)
    m,q=mk(k)
    for j in range(3): a=2*pi*j/3+pi/2; d=V3(*g((cos(a),0,sin(a)))); rurka([C+e*(s-.004)+d*.02,C+e*(s-.004)+d*(R-.022)],[.015,.012],m,q,4,False)
def zawor(c,osr,osk,r,k='bordo',R=.12,s=None,kor_='stal2'):   # zawór kołnierzowy: korpus z brzuścem między kołnierzami i pokrętło na trzpieniu
    b_=r*2.0; wal(c,osr,[(r*1.5,-b_),(r*1.5,-b_+.026),(r*1.08,-b_+.032),(r*1.62,-r*.45),(r*1.62,r*.45),(r*1.08,b_-.032),(r*1.5,b_-.026),(r*1.5,b_)],kor_,8,38); kolo(c,osk,R,k,s or r*1.4+.10,r*.95)
def zegar_(c,os,r=.09,k='szary3',a=.8,tlo='biel',g=None):   # zegar w oprawie: kołnierz na blasze, obręcz zawinięta do środka, wpuszczona tarcza, wskazówka
    g=g or T(c,os); wal(None,None,[(r*1.10,-.012),(r*1.10,.006),(r*.98,.012),(r*.98,.040),(r*.90,.052),(r*.80,.050),(r*.77,.034)],k,8,35,g); wal(None,None,[(r*.80,.030),(r*.79,.037)],tlo,8,40,g)
    kl(-r*.055,r*.055,.034,.044,-r*.16,r*.60,'cegla',lambda p:g((p[0]*cos(a)+p[2]*sin(a),p[1],-p[0]*sin(a)+p[2]*cos(a)))); wal(None,None,[(r*.13,.034),(r*.11,.050)],k,6,40,g)
def manometr(c,os,osz,r=.09,h=.09,**kw):   # zegar na króćcu z nakrętką: c punkt na rurze, os kierunek króćca, osz kierunek patrzenia
    e=V3(*OSI[os]((0,1,0))); z=V3(*OSI[osz]((0,1,0))); C=V3(*c); wal(c,os,[(.030,0),(.020,.02),(.020,h*.45),(.033,h*.47),(.033,h*.75),(.018,h*.78),(.018,h+.02)],'stal2',6,35); P=C+e*(h+r*.9); wal(P-z*.030,osz,[(r*.55,-.008),(r*.98,.004),(r*.98,.025)],kw.get('k','szary3'),8,40); zegar_(P,osz,r,**kw)
def drzwi(x0,x1,y0,y1,z,k='biel',zaw='l',uch='listwa',w=.022,g=None,kz='metal',ku=None,yu=None,r=.02):   # skrzydło blaszane: ciemna szczelina, wywinięty brzeg, zawiasy po stronie zaw, dźwignia po drugiej
    M=g or (lambda p:p); m,c=mk(k); s_=.009; cx,cy=(x0+x1)/2,(y0+y1)/2; W2,H2=(x1-x0)/2,(y1-y0)/2; O=lambda e:[(cx+a,cy+b_) for a,b_ in pierscien(W2-e,H2-e,r,1)]
    F=lambda p:M((p[0],p[2],z-p[1])); loft([(-.004,O(0)),(.002,O(0))],'kolory',SZ,40,F); loft([(.0,O(s_)),(w*.6,O(s_)),(w,O(s_+w*.45))],m,c,32,F,False)
    if uch: xu=(x1-.045 if zaw=='l' else x0+.045); yy=yu or cy; dzwignia(xu,yy,z-w,ku,M,-1 if zaw=='l' else 1) if uch=='dzw' else klamk(xu,yy,z-w,ku,M)
def klamk(x,y,z,k=None,M=nic,l=.085):   # pionowy uchwyt szafki: dwie stopki i wygięta listwa
    m,c=mk(k or 'listwa'); [klocek(x-.010,x+.010,y+s*l*.68-.012,y+s*l*.68+.012,z-.026,z+.004,m,c,M) for s in (-1,1)]; deska([(-.011,-l),(.011,-l),(.018,-l*.45),(.018,l*.45),(.011,l),(-.011,l),(-.018,l*.45),(-.018,-l*.45)],.016,m,c,.005,lambda p:M((x+p[0],y+p[1],z-.030+p[2])))
def dzwignia(x,y,z,k=None,M=nic,s=1):   # klamka na szyldzie
    m,c=mk(k or 'stal'); deska([(-.020,-.055),(.020,-.055),(.024,0),(.020,.055),(-.020,.055),(-.024,0)],.012,m,c,.004,lambda p:M((x+p[0],y+p[1],z-.004+p[2]))); deska([(-.016,-.016),(.03,-.014),(.105,-.006),(.112,.006),(.10,.016),(-.012,.018)],.016,m,c,.005,lambda p:M((x+s*p[0],y+p[1]+.01,z-.036+p[2]))); klocek(x-.011,x+.011,y,y+.022,z-.034,z,m,c,M)
def kolko(x,z,r=.05,k='czern',g=.04):   # kółko w widełkach
    zz=z+r*.30; wal((x-g/2,r,zz),'x',[(r*.86,0),(r,g*.22),(r,g*.78),(r*.86,g)],k,8,40)
    fd(zz,.022,[(x-g/2-.020,r*.75),(x-g/2-.006,r*.75),(x-g/2-.006,r*2.05),(x+g/2+.006,r*2.05),(x+g/2+.006,r*.75),(x+g/2+.020,r*.75),(x+g/2+.020,r*2.4),(x-g/2-.020,r*2.4)],'stal2',0,mac=lambda p:(p[0],p[1],p[2]-(p[1]-r)/r*r*.2))
def recznik(x0,x1,y,h,z0,z1,k='biel'):   # tkanina złożona na pół: zaokrąglone zagięcie z przodu, z boku widać rowek między połówkami
    bd((x0+x1)/2,x1-x0,[(z0+.022,y),(z1-.01,y),(z1,y+h*.12),(z1,y+h*.44),(z0+.060,y+h*.50),(z1,y+h*.56),(z1-.004,y+h*.90),(z1-.02,y+h),(z0+.030,y+h),(z0+.004,y+h*.72),(z0,y+h*.40)],k,.012,70)
def reczniki(x0,x1,y,n,z0,z1,K_=('biel','niebieski'),h=.125):
    for i in range(n): e=(0,.014,.005,.018)[i%4]; recznik(x0+e,x1-e*.6,y+i*h-.003*(i>0),h,z0+e*.7,z1-e*.4,K_[i%len(K_)])
def karton(x0,x1,y,h,z0,z1,k='piasek2',typ=0):   # pudło archiwalne z nakładanym wiekiem i otworem na dłoń
    w,d,cx,cz=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2; t=min(.09,h*.3); war(ob(cx,cz,w-.014,d-.012,.014),[(y-.004,.008),(y+.012,.002),(y+h-t+.02,0)],k,30); war(ob(cx,cz,w,d,.018,(.004,0,0)),[(y+h-t,0),(y+h-.010,.0),(y+h,.012)],k,30)
    q=min(.055,w*.4); fd(z0+.008,.012,[(cx-q,y+h*.44),(cx-q*.7,y+h*.38),(cx+q*.7,y+h*.38),(cx+q,y+h*.44),(cx+q*.7,y+h*.50),(cx-q*.7,y+h*.50)],'czern',0)
def ciag(l,P,k,mac=None,kat=30): m,c=mk(k); deska(P,l,m,c,0,(lambda p:mac((p[2],p[1],p[0]))) if mac else (lambda p:(p[2],p[1],p[0])),kat)   # dowolny (także wklęsły) profil [(z,y)…] wyciągnięty dokładnie na długość l
def stopa(x,z,h,k='szary3',g=.055,w=.075): war(ob(x,z,w,w,.02),[(0,-.022),(.016,-.022),(.034,.004),(h*.75,w-g),(h+.01,w-g)],k,35)   # odlana stopa: szeroka płyta, przegięcie, słupek
def siodlo(x,yc,z,R,w=.07,k='szary2',roz=.05,ks='szary3',yp=0):   # kołyska pod leżący zbiornik (oś x): odlew obejmuje brzuch, zwęża się w talii i rozchodzi w stopy
    a=R*.80; c=R*.62; P=[(z-a-roz,yp),(z-a-roz,yp+.045),(z-a*.72,yp+.085),(z-a*.62,yc-R*1.05),(z-a-.03,yc-R*.50),(z-a-.02,yc-R*.42)]; I=[(z-R*.74,yc-R*.55),(z-R*.383,yc-R*.905)]
    bd(x,w,P+I+[(2*z-p,q) for p,q in I[::-1]]+[(2*z-p,q) for p,q in P[::-1]]+[(z+a*.40,yp),(z+a*.28,yp+.05),(z-a*.28,yp+.05),(z-a*.40,yp)],k,.010)
def lapa(cx,cz,a,R0,y0,R1,k='szary3',w=.10):   # odlana łapa zbiornika stojącego: płat przylegający do płaszcza, kolano, płaska stopka
    c,s=cos(a),sin(a); P=[(R0-.03,y0+.16),(R0+.012,y0+.17),(R0+.035,y0+.02),(R1+.012,.07),(R1+.055,.024),(R1+.055,0),(R1-.05,0),(R1-.035,.05),(R0-.035,y0-.04)]; m,q=mk(k); deska([(r,y) for r,y in P],w,m,q,.010,lambda p:(cx+c*p[0]-s*p[2],p[1],cz+s*p[0]+c*p[2]))
def koc(x0,x1,y,zp,zt,k,op=.16,g=.014):   # koc przełożony przez materac: opada z przodu, z tyłu wsunięty
    bd((x0+x1)/2,x1-x0,[(zp-.012,y-op),(zp-.018,y-.05),(zp-.004,y-.012),(zp+.035,y+g),(zt-.03,y+g),(zt+.006,y-.02),(zt+.004,y-.06),(zt-.008,y-.06),(zt-.010,y-.02),(zt-.036,y),(zp+.04,y),(zp+.012,y-.02),(zp,y-.06),(zp+.004,y-op)],k,0,60)
def jasiek(cx,cz,w,d,y,h,k='biel',st=0,ks=None):   # poduszka do spania: wcięte boki, rogi wyciągnięte
    c,s=cos(st),sin(st); O=obrys(w,d,.03,luk=(-.014,-.014,-.014)); M=lambda p:(cx+p[0]*c-p[2]*s,y+p[1],cz+p[0]*s+p[2]*c); m,q=mk(k); loft([(0,odsun(O,.045)),(h*.30,odsun(O,.008)),(h*.5,O),(h*.72,odsun(O,.012)),(h,odsun(O,min(w,d)*.55))],m,q,75,M)
def materacyk(cx,cz,w,d,y0,y1,k,r=.045,mac=None): war(ob(cx,cz,w,d,r),[(y0,.014),(y0+.020,0),(y1-.026,0),(y1-.006,.012),(y1,.045)],k,60,mac)
def rura4(P,k,r=.03,n=6): m,c=mk(k); rurka(P,r,m,c,n)
# ================= RURY, KANAŁY, KORYTA (długość dokładnie z nazwy; końce płaskie, bez wystających części) =================
def siodelko(x,y,r,Z,h0,zk,k='stal3',g=.05):   # poprzeczka z wyciętymi gniazdami pod dwie rury; P od dołu, potem górą przez gniazda
    G=[]
    for z in sorted(Z,reverse=True): G+=[(z+r*1.18,y-r*.42),(z+r*.94,y-r*.40),(z+r*.40,y-r*.94),(z-r*.40,y-r*.94),(z-r*.94,y-r*.40),(z-r*1.18,y-r*.42)]
    bd(x,g,h0+[(zk,y-r*.72)]+G+[(-zk,y-r*.72)],k,.006)
def obejma(x,y,z,r,w=.034,k='stal3'):   # jarzmo dociskające rurę do gniazda, jedna opaska
    wal((x,y,z),'x',[(r-.004,-w/2),(r+.010,-w/2+.004),(r+.010,w/2-.004),(r-.004,w/2)],k,8,45)
def rury_pod(l): # cecha: rury leżą w wyciętych gniazdach poprzeczki wiszącej na dwóch prętach
    for z,k in ((-.15,'bordo'),(.15,'granat')):
        wal((-l/2,.10,z),'x',[(.08,0),(.08,l)],'krem',8,50)
        for x in ([-l/4,l/4] if l>2 else [0]): kol((x,.10,z),'x',.078); pas((x+.16,.10,z),'x',.08,k,.11)
    for x in (np.linspace(-l/2+.40,l/2-.40,max(2,round(l/2))) if l>1.5 else [-.28]):
        siodelko(x,.10,.08,(-.15,.15),[(-.256,-.004),(-.19,-.018+.012),(.19,-.006),(.256,-.004)],.256); [obejma(x,.10,z,.08) for z in (-.15,.15)]
        for s in (-1,1): wal((x,.0,s*.243),'y',[(.010,-.004),(.010,.88)],'stal3',6,40)
def rury_nis(l): # cecha: betonowe bloki z gniazdami, zawory z pokrętłem do góry
    n=round(l/2.2)
    for z,k in ((-.15,'bordo'),(.15,'granat')):
        wal((-l/2,.42,z),'x',[(.10,0),(.10,l)],'krem',8,50); x=z*3.4
        for q in (-l/4,l/4): pas((q,.42,z),'x',.10,k,.14)
        zawor((x,.42,z),'x','y',.092,k,.115,.17,'niebieski')
    for i in range(n):
        x=-l/2+l*(i+.5)/n; G=[(-.284,0),(.284,0),(.284,.05),(.262,.075),(.262,.36)]; siodelko(x,.42,.10,(-.15,.15),G,.262,'beton',.24); [obejma(x,.42,z,.10,.05,'stal2') for z in (-.15,.15)]
def kanal(l): # cecha: blacha kopertowana (każde pole lekko załamane po przekątnych) i skręcane ramki kołnierzy
    n=max(2,round(l/1.3)); m,c=mk('krem'); H,D,y0=.30,.31,.30; Q=[(y0-H,-D),(y0-H,D),(y0+H,D),(y0+H,-D)]
    for i in range(n):
        a=-l/2+i*l/n; e=a+l/n; V=[(a,y,z) for y,z in Q]+[(e,y,z) for y,z in Q]; F=[]
        for j in range(4):
            q=(j+1)%4; C=np.mean([V[j],V[q],V[4+j],V[4+q]],0); nr=V3(0,(Q[j][0]+Q[q][0])/2-y0,(Q[j][1]+Q[q][1])/2); C=C+nr/np.linalg.norm(nr)*.016; V.append(tuple(C)); w=len(V)-1; F+=[[j,q,w],[q,4+q,w],[4+q,4+j,w],[4+j,j,w]]
        F+=[[3,2,1,0],[4,5,6,7]]
        vol=sum(np.dot(V[f[0]],np.cross(V[f[i_]],V[f[i_+1]])) for f in F for i_ in range(1,len(f)-1))
        dodaj(V,F if vol>0 else [f[::-1] for f in F],m,None,4,c)
    def ramka(x,g): # kątownik dookoła
        loft([(x-g/2,pierscien(.322,.338,.012,1,-y0,0)),(x+g/2,pierscien(.322,.338,.012,1,-y0,0))],'metal',K['szary1'],40,OSI['x'])
    for i in range(n+1):
        x=-l/2+i*l/n
        if i in(0,n): x+=(1 if i==0 else -1)*.016; ramka(x,.032)
        else: ramka(x-.020,.032); ramka(x+.020,.032)
    for i in range(n):
        x=-l/2+(i+.5)*l/n; ciag(.05,[(-.35,-.018),(.35,-.018),(.35,.012),(.335,.012),(.335,-.006),(-.335,-.006),(-.335,.012),(-.35,.012)],'stal3',lambda p:(x+p[0],p[1],p[2]))
        for s in (-1,1): wal((x,-.018,s*.340),'y',[(.010,0),(.010,.818)],'stal3',6,40)
def koryto(l): # cecha: korytko z wywiniętymi brzegami, kable spięte listwą co kawałek
    ciag(l,[(-.24,.0),(.24,.0),(.24,.112),(.212,.120),(.212,.108),(.226,.100),(.226,.016),(-.226,.016),(-.226,.100),(-.212,.108),(-.212,.120),(-.24,.112)],'stal')
    for z,r,k in ((-.13,.05,'czern'),(-.005,.042,'granat'),(.12,.05,'cegla')): wal((-l/2,.014+r*.93,z),'x',[(r,0),(r,l)],k,8,50)
    n=round(l/1.3)
    for i in range(n): x=-l/2+(i+.5)*l/n; ciag(.045,[(-.205,.016),(-.195,.016),(-.178,.108),(-.09,.118),(.09,.118),(.170,.108),(.190,.016),(.205,.016),(.185,.122),(.09,.132),(-.09,.132),(-.19,.122)],'stal3',lambda p:(x+p[0],p[1],p[2]))
    for x in (-l/2+.4,l/2-.4):
        for s in (-1,1): bd(x,.05,[(s*.250,.022),(s*.250,.098),(s*.238,.098),(s*.238,.022)],'stal3',0); wal((x,.050,s*.243),'y',[(.0095,0),(.0095,.75)],'stal3',6,40)
def _par(f,pre,ls):
    for l in ls: n=f'{pre}_{l}'; g=(lambda l:lambda:f(l/100))(l); g.__name__=n; g.wisi=1; mebel(g)
_par(rury_pod,'d_rury',(350,300,230,165,313,324,114)); _par(rury_nis,'d_rurynis',(670,660,638)); _par(kanal,'d_kanal',(345,512)); _par(koryto,'d_koryto',(260,400))

# ================= SCHRON =================
@mebel
def d_prycza(): # cecha: stelaż z jednej giętej rury na każdym końcu; koc zwisa z przodu
    for s in (-1,1): rr([(s*.965,0,-.345),(s*.965,1.72,-.345),(s*.965,1.72,.345),(s*.965,0,.345)],.032,'szary2',6)
    for i,y in enumerate((.30,.86,1.42)):
        for z in (-.322,.322): fd(z,.034,[(-.95,y+.10),(-.95,y),(-.70,y),(-.60,y+.030),(.60,y+.030),(.70,y),(.95,y),(.95,y+.10)],'drewno',.006)
        for s in (-1,1): kl(s*.93-.02,s*.93+.02,y+.02,y+.10,-.31,.31,'drewno')
        kl(-.92,.92,y+.055,y+.08,-.31,.31,'drewno'); materacyk(0,0,.915,.305,y+.075,y+.18,'piasek'); jasiek(-.70,.0,.17,.24,y+.175,.10,'biel',.04*(i-1)); koc(-.46,.90,y+.18,-.338,.318,('niebieski','szalwia','niebieski')[i],(.19,.14,.21)[i])
    for x in (.36,.66): rr([(x,0,-.40),(x,1.55,-.40),(x,1.60,-.345)],.018,'szary2',6)
    for y in (.27,.55,.83,1.11,1.39): rura4([(.36,y,-.40),(.66,y,-.40)],'szary2',.015)
@mebel
def d_stol_schron(): # cecha: składany kozioł z nóg na krzyż, spięty sworzniem
    for i in range(3): bl(ob(0,-.235+i*.235,.90,.114,.022),.70,.75)
    for x in (-.60,.60):
        kl(x-.035,x+.035,.67,.705,-.31,.31,'drewno')
        for s in (-1,1): bd(x+s*.022,.040,[(s*p,q) for p,q in ((-.335,0),(-.265,0),(-.20,.09),(.040,.34),(.225,.60),(.275,.665),(.272,.70),(.215,.70),(.185,.675),(-.028,.395),(-.265,.10))],'drewno',.006)
        wal((x-.060,.366,0),'x',[(.026,0),(.026,.120)],'listwa',8,40)
    fd(0,.034,[(-.60,.345),(-.60,.385),(-.40,.400),(.40,.400),(.60,.385),(.60,.345),(.40,.335),(-.40,.335)],'drewno',.006)
@mebel
def d_lawka_schron(): # cecha: nogi z jednej deski z wycięciem, przez które przechodzi rozpora na klin
    war(ob(0,0,.90,.155,.030,(.006,.006,0)),[(.392,.030),(.408,.004),(.438,0),(.45,.010)],'drewno',30)
    fd(-.118,.022,[(-.72,.40),(-.70,.355),(-.40,.375),(.40,.375),(.70,.355),(.72,.40)],'drewno',.005); fd(.118,.022,[(-.72,.40),(-.70,.355),(-.40,.375),(.40,.375),(.70,.355),(.72,.40)],'drewno',.005)
    for x in (-.60,.60): bd(x,.052,[(-.150,0),(-.075,0),(-.045,.075),(0,.105),(.045,.075),(.075,0),(.150,0),(.118,.20),(.128,.397),(-.128,.397),(-.118,.20)],'drewno',.008)
    fd(0,.034,[(-.715,.205),(-.715,.275),(-.45,.262),(.45,.262),(.715,.275),(.715,.205),(.45,.218),(-.45,.218)],'drewno',.006)
    for s in (-1,1): bd(s*.650,.030,[(-.045,.290),(-.052,.185),(.040,.185),(.055,.290)],'listwa',.004)
@mebel
def d_zbiornik_wody(): # cecha: zbiornik wtulony w dwie kołyski, dwa krany nad rynienką
    y,z=1.10,.03; beczka((-.72,y,z),'x',.375,1.44,'niebieski',e=.17); opaska((0,y,z),'x',.375,'biel',.07)
    for x in (-.42,.42): siodlo(x,y,z,.375,.10,'szary2',.06)
    kl(-.40,.40,.33,.40,z-.03,z+.03,'szary2')
    for x in (-.17,.17): rr([(x,.86,z-.24),(x,.86,z-.41),(x,.75,z-.41)],.026,'stal',8); fd(z-.36,.026,[(x-.055,.895),(x+.055,.895),(x+.048,.93),(x-.048,.93)],'bordo2',.006)
    war(ob(0,-.32,.34,.105,.03),[(.40,.045),(.44,.004),(.50,0),(.50,.014),(.45,.022)],'stal',35); kl(-.05,.05,.36,.42,-.25,.02,'szary2')
    wal((0,1.42,z),'y',[(.175,-.02),(.165,.030),(.195,.036),(.195,.066),(.15,.10),(0,.108)],'szary3',8,38); wal((0,1.52,z),'y',[(.026,0),(.026,.02),(.045,.035),(.035,.055)],'szary3',6)
def regal_stal(w,d,Y,ys,k='szary1'): # cecha: słupki z kątownika, półki z podwiniętym brzegiem, trójkątne węzłówki u góry
    for sx in (-1,1):
        for sz in (-1,1):
            X,Z=sx*(w/2-.004),sz*(d/2-.004); pd(Y/2,Y,[(X,Z),(X-sx*.062,Z),(X-sx*.062,Z-sz*.012),(X-sx*.012,Z-sz*.012),(X-sx*.012,Z-sz*.055),(X,Z-sz*.055)],k,0)
            y=ys[-1]; fd(sz*(d/2-.020),.010,[(sx*(w/2-.02),y-.14),(sx*(w/2-.02),y+.01),(sx*(w/2-.18),y+.01)],k,0)
    for y in ys: ciag(w-.034,[(-d/2+.018,y),(-d/2+.018,y+.055),(d/2-.018,y+.055),(d/2-.018,y),(d/2-.032,y),(d/2-.032,y+.035),(-d/2+.032,y+.035),(-d/2+.032,y)],k)
@mebel
def d_regal():
    regal_stal(1.2,.5,2.0,(.10,.72,1.34,1.92)); y=.055
    karton(-.52,-.06,.10+y,.38,-.21,.19); karton(.02,.50,.10+y,.46,-.20,.18,'cegla2'); karton(-.50,.08,.72+y,.33,-.21,.19); karton(.16,.52,.72+y,.44,-.19,.18,'piasek'); karton(-.51,-.13,1.34+y,.31,-.19,.18,'cegla2'); karton(-.05,.50,1.34+y,.38,-.21,.19)
@mebel
def d_regal_bielizna():
    regal_stal(1.2,.5,2.0,(.10,.72,1.34,1.92),'biel')
    for y,L in ((.155,((-.52,-.05,3,('biel',)),(.03,.51,2,('niebieski','biel')))),(.775,((-.52,-.20,2,('szalwia','biel')),(-.13,.51,3,('biel','krem')))),(1.395,((-.51,.02,2,('niebieski','biel')),(.10,.51,2,('biel',))))):
        for a,c,n,q in L: reczniki(a,c,y,n,-.21,.19,q,.13)
def butla(x,y,z,r,h,k,ks='biel'): # butelka: ramiona, szyjka, korek
    wal((x,y,z),'y',[(r*.90,0),(r,h*.05),(r,h*.60),(r*.80,h*.72),(r*.40,h*.80),(r*.40,h*.88)],k,8,50); wal((x,y,z),'y',[(r*.54,h*.86),(r*.50,h)],ks,8,40)
@mebel
def d_apteczka(): # cecha: górna nadstawka z boków ściętych jak daszek, na daszku niebieski krzyż
    war(ob(0,.01,.355,.165,.02),[(0,.006),(.085,0)],'szary3'); D=[(-.375,-.006,.11,.765),(.006,.375,.11,.765)]; skrzynia(-.40,.40,.08,.80,-.19,.20,D,*mk('biel')); [szuflada(*q,-.19,*mk('biel'),None) for q in D]; [listewka(s*.045,.47,-.20,.075,K['niebieski']) for s in (-1,1)]
    bl(ob(0,.005,.40,.205,.03,(.006,0,0)),.795,.845,'biel')
    for s in (-1,1): bd(s*.376,.040,[(-.165,.84),(.195,.84),(.195,1.80),(-.045,1.80),(-.165,1.62),(-.165,1.50),(-.100,1.38),(-.100,1.00)],'biel',.008)
    kl(-.37,.37,.84,1.79,.165,.187,'krem'); kl(-.36,.36,1.250,1.285,-.095,.175,'biel'); kl(-.36,.36,1.755,1.792,-.045,.17,'biel')
    L=lico((-.150,1.60),(-.040,1.785)); g=L(0,.5); loft([(q,[(x,y) for x,y in ((.36,-.105),(.36,.105),(-.36,.105),(-.36,-.105))]) for q in (-.022,.006)],*mk('biel'),30,g)
    m,c=mk('niebieski'); deska([(-.024,-.075),(.024,-.075),(.024,-.024),(.075,-.024),(.075,.024),(.024,.024),(.024,.075),(-.024,.075),(-.024,.024),(-.075,.024),(-.075,-.024),(-.024,-.024)],.014,m,c,0,lambda p:g((p[0],p[2]+.008,p[1])))
    butla(-.24,.843,.04,.080,.32,'niebieski'); butla(-.02,.843,.02,.095,.26,'piasek'); butla(.22,.843,.05,.075,.30,'granat'); butla(-.20,1.283,.05,.085,.24,'cegla2'); reczniki(.02,.30,1.283,2,-.08,.14,('biel',),.075)
@mebel
def d_parawan(): # cecha: płótno wiązane w fałdy między drążkami
    X=[(-.77,.14),(-.26,-.14),(.26,.14),(.77,-.14)]
    for a,z in X: wal((a,0,z),'y',[(.052,0),(.046,.018),(.024,.032),(.022,1.74),(.034,1.755),(.030,1.785),(.012,1.80)],'stal',8,45)
    for (a,c),(d,e) in zip(X,X[1:]):
        u=V3(d-a,e-c); L=np.linalg.norm(u); u/=L; q=(a+d)/2,(c+e)/2; M=lambda p,u=u,q=q:(q[0]+p[0]*u[0]-p[2]*u[1],p[1],q[1]+p[0]*u[1]+p[2]*u[0]); W2=L/2-.045
        for y in (.33,1.63): rurka([(a,y,c),(d,y,e)],.014,'metal',n=6,kon=False)
        n=8; fa=lambda y,am,k,g:[(-W2*k+2*W2*k*i/n,y,(am if i%2 else -am)-g) for i in range(n+1)]+[(W2*k-2*W2*k*i/n,y,(am if (n-i)%2 else -am)+g) for i in range(n+1)]
        lo([fa(.275,.024,.99,.004),fa(.345,.010,.95,.016),fa(.42,.026,.985,.004),fa(1.54,.026,.985,.004),fa(1.615,.010,.95,.016),fa(1.685,.024,.99,.004)],'biel',60,M)
@mebel
def d_toaleta_sucha(): # cecha: skrzynka rozszerzająca się ku górze, uszy do niesienia
    war(ob(0,0,.215,.235,.04),[(0,.008),(.035,0)],'szary3'); lo([[(x,y,z) for x,z in O] for y,O in ((.03,ob(0,0,.215,.235,.05)),(.20,ob(0,-.01,.232,.250,.05)),(.34,ob(0,-.012,.245,.258,.05)),(.365,ob(0,-.012,.235,.248,.05)))],'niebieski',35)
    G=lambda o,y:(y,[(x,z-.045) for x,z in odsun(obrys(.165,.205,.075,.185,(.03,0,.022)),o)]); m,c=mk('drewno'); loft([G(.012,.362),G(0,.372),G(0,.394),G(.012,.398),G(.012,.402),G(0,.406),G(.0,.425),G(.02,.436)],m,c,30)
    fd(.195,.050,[(-.12,.355),(.12,.355),(.105,.415),(.05,.432),(-.05,.432),(-.105,.415)],'niebieski',.008)
    for s in (-1,1): bd(s*.246,.020,[(-.085,.250),(-.085,.275),(-.055,.302),(.045,.302),(.075,.275),(.075,.250),(.05,.255),(.036,.276),(-.046,.276),(-.06,.255)],'biel',.004)
def hak(x,y,z,k='stal2'): # hak na podstawce
    fd(z-.004,.014,[(x-.022,y-.05),(x+.022,y-.05),(x+.026,y+.01),(x+.012,y+.05),(x-.012,y+.05),(x-.026,y+.01)],k,.004); rurka([(x,y-.02,z),(x,y-.030,z-.07),(x,y+.015,z-.105)],[.015,.014,.012],*mk(k),n=6); wal((x,y+.010,z-.105),'y',[(.019,0),(.019,.020),(0,.027)],k,6,40)
def plaszcz(x,k,y0): # okrycie: kołnierz, opadające ramiona, rękawy z mankietem, ciemna plisa
    O=lambda w,d,cz=0:[(x+a,cz+c) for a,c in obrys(w,d,min(w,d)*.55,luk=(.010,0,0))]; m,c=mk(k); loft([(y0,O(.165,.070)),(y0+.012,O(.170,.075)),(y0+.32,O(.150,.074,.003)),(.60,O(.142,.080,.006)),(.735,O(.135,.070,.015)),(.795,O(.095,.050,.03)),(.825,O(.052,.040,.04))],m,c,60)
    pk([(x-.050,.815,.060),(x-.058,.828,.015),(x-.030,.805,-.045),(x,.770,-.062),(x+.030,.805,-.045),(x+.058,.828,.015),(x+.050,.815,.060)],.050,.016,k,.004)
    for s in (-1,1):
        R=[]
        for (px,py,pz),w,d in (((x+s*.095,.775,.03),.036,.050),((x+s*.140,.700,.020),.046,.054),((x+s*.172,.52,.012),.040,.046),((x+s*.178,.34,-.012),.042,.046)): R.append([(px+a*w,py+(s*a*-.018 if py>.6 else 0),pz+q*d) for a,q in ((1,-.45),(1,.45),(.5,1),(-.5,1),(-1,.45),(-1,-.45),(-.5,-1),(.5,-1))])
        lo(R,k,60)
    kl(x+.0,x+.010,y0+.03,.765,-.092,-.066,'czern')
@wisi
@mebel
def d_wieszak(): # cecha: deska z falistym dolnym brzegiem, na skrajnych hakach dwa okrycia
    fd(.135,.030,[(-.60,.835),(-.57,.815),(-.50,.815),(-.43,.835),(-.24,.835),(-.14,.810),(.14,.810),(.24,.835),(.43,.835),(.50,.815),(.57,.815),(.60,.835),(.60,.925),(.57,.95),(-.57,.95),(-.60,.925)],'drewno',.008)
    for x in (-.40,0,.40): hak(x,.885,.118)
    plaszcz(-.40,'musztarda',0); plaszcz(.40,'niebieski',.10)
@mebel
def d_natrysk(): # cecha: zasłona zebrana z lewej na wygiętym drążku, deszczownica na łuku rury
    k='porcelana'; war(ob(0,0,.45,.45,.045),[(0,.02),(.03,.004),(.115,0),(.145,.012),(.145,.060),(.075,.095),(.065,.30)],k,38); wal((0,.062,0),'y',[(.055,0),(.050,.012),(0,.012)],'stal2',8,30)
    fd(.428,.044,[(-.45,.135),(.45,.135),(.45,2.0),(.42,2.03),(-.42,2.03),(-.45,2.0)],'blekit',.008); bd(-.428,.044,[(-.38,.135),(.41,.135),(.41,2.03),(-.34,2.03),(-.38,1.99)],'blekit',.008)
    rr([(-.41,1.93,-.405),(.415,1.93,-.405),(.415,1.93,.405)],.016,'stal',6); wal((.415,.140,-.405),'y',[(.036,0),(.034,.012),(.016,.022),(.016,1.79)],'stal',8,40)
    fd(.392,.050,[(-.125,1.035),(.125,1.035),(.135,1.06),(.125,1.085),(-.125,1.085),(-.135,1.06)],'stal2',.008)
    for s,c in ((-1,'bordo2'),(1,'niebieski')): wal((s*.085,1.06,.370),'-z',[(.022,0),(.022,.020),(.042,.026),(.036,.052),(0,.056)],c,8,38)
    rurka([(0,1.08,.385),(0,1.98,.385),(0,2.05,.355),(0,2.075,.29),(0,2.06,.17),(0,2.03,.13)],.016,'metal',None,6); wal((0,0,0),'y',[(.018,-.01),(.022,.02),(.090,.055),(.096,.074),(0,.078)],'stal2',8,38,lambda p:(p[0],2.045-p[1],.14-p[2]-p[1]*.25))
    n=8; fa=lambda y,am,x0,x1:[(x0+(x1-x0)*i/n,y,-.405+(am if i%2 else -am)-.006) for i in range(n+1)]+[(x1-(x1-x0)*i/n,y,-.405+(am if (n-i)%2 else -am)+.006) for i in range(n+1)]
    lo([fa(.20,.030,-.40,.13),fa(1.2,.036,-.40,.075),fa(1.80,.030,-.40,.06),fa(1.945,.022,-.40,.06)],'biel',60)
@mebel
def d_kosz_metal(): # cecha: wysoki kosz z pedałem i wypukłym wiekiem
    R=lambda o:odsun(obrys(.262,.215,.085,luk=(.014,0,.008)),o); m,c=mk('szary1'); loft([(0,R(.055)),(.040,R(.050)),(.30,R(.024)),(.62,R(.006)),(.64,R(-.012)),(.672,R(-.012)),(.680,R(.002))],m,c,38); loft([(.674,R(.010)),(.692,R(.010))],*mk('czern'),30)
    m,c=mk('musztarda'); loft([(.690,R(-.018)),(.722,R(-.018)),(.790,R(.045)),(.828,R(.110)),(.836,R(.165))],m,c,50)
    rurka([(-.065,.822,0),(-.058,.862,0),(.058,.862,0),(.065,.822,0)],.014,'metal',None,6); fd(-.215,.090,[(-.070,.045),(.070,.045),(.060,.070),(-.060,.070)],'szary3',.010); kl(-.05,.05,.690,.730,.225,.245,'stal2')
# ================= MASZYNY: jedna dobrze narysowana bryła, czyste przyłącza; piony dokładnie tam, gdzie rury pod stropem =================
def pion(x,z,y0,r,k,y1=2.49,kk=None,yp=2.15): kol((x,y1-.08,z),'y',r); pas((x,yp,z),'y',r,k,.12)
def zebrak(R,a,e,n,r=.022): # profil korpusu silnika: żebra chłodzące jako jedna bryła obrotowa [(r,y)…]
    P=[]; w=(e-a)/n
    for i in range(n): P+=[(R,a+i*w),(R,a+(i+.55)*w),(R-r,a+(i+.62)*w),(R-r,a+(i+.95)*w)]
    return P
def skrzynka_za(x0,x1,y0,y1,z0,z1,k,r=.02): war(ob((x0+x1)/2,(z0+z1)/2,(x1-x0)/2,(z1-z0)/2,r),[(y0,.006),(y0+.015,0),(y1-.030,0),(y1,.016)],k,35)
@mebel
def d_filtr_schron(): # cecha: dwa bliźniacze pochłaniacze w jednej ramie, wielkie koło między nimi
    for x in (-.30,.30): beczka((x,1.20,0),'y',.245,.84,'szalwia',e=.13); opaska((x,1.62,0),'y',.245); rr([(x,.90,0),(x,1.24,0)],.055); rr([(x,2.0,0),(x,2.29,0)],.06)
    rr([(-.605,.92,0),(.605,.92,0)],.07); [kol((x,.92,0),'x',.07) for x in (-.55,.55)]; zawor((0,.92,0),'x','-z',.075,'musztarda',.14,.20)
    rr([(-.37,2.27,0),(.37,2.27,0)],.075); rr([(0,2.27,.03),(0,2.27,.30)],.06); kol((0,2.27,.25),'z',.06)
    for s in (-1,1): bd(s*.55,.075,[(-.28,0),(-.28,.04),(-.03,.10),(.08,.30),(.135,1.0),(.135,2.08),(.215,2.08),(.215,1.0),(.255,.06),(.255,0),(.12,0),(.06,.05),(-.06,.05),(-.12,0)],'szary1',.008)
    for y in (1.36,1.86): kl(-.55,.55,y-.04,y+.04,.150,.205,'szary1')
    kl(-.55,.55,.88,.96,.125,.18,'szary1')
@mebel
def d_went_korba(): # cecha: ślimak wentylatora z długą korbą, wyciągnięty w jeden odlew ze stopą
    y=.92; war(ob(0,.02,.25,.28,.06),[(0,.0),(.035,0),(.075,.06),(.16,.130),(.62,.150),(.70,.11)],'szary1',38)
    wal((0,y,.17),'-z',[(.22,0),(.30,.02),(.335,.07),(.335,.22),(.30,.27),(.16,.30),(.13,.36),(.10,.38)],'szalwia',8,38); rr([(-.50,y,0),(.50,y,0)],.07); [kol((x,y,0),'x',.07) for x in (-.44,.44)]
    manometr((0,y+.28,0),'y','-z',.095,.09,k='szary3')
    bd(0,.0,[(0,0),(0,0),(0,0)],'stal') if 0 else fd(-.235,.030,[(-.034,y+.028),(-.034,y-.02),(.135,y-.185),(.168,y-.185),(.168,y-.150),(.028,y+.030)],'stal2',.006); wal((.152,y-.168,-.225),'-z',[(.018,0),(.030,.020),(.036,.055),(.028,.092),(0,.100)],'musztarda',8,60)
@mebel
def d_przylacze(): # cecha: szafka z pochylonym pulpitem na rozkraczonych nogach, dwa zegary jak oczy
    for y,x,k in ((1.25,-.54,'bordo'),(.55,-.84,'granat')):
        rr([(1.10,y,0),(x,y,0),(x,2.49,0)],.09); wal((1.10,y,0),'-x',[(.17,0),(.165,.022),(.12,.035),(.11,.07)],'stal2',8,38); pas((.92,y,0),'x',.09,k,.12); pion(x,0,0,.09,k)
    for x in (-.25,.37): bd(x,.07,[(-.20,0),(-.20,.04),(-.165,.34),(.165,.34),(.23,.04),(.23,0),(.13,0),(.09,.24),(-.09,.24),(-.10,0)],'szary3',.008)
    bd(.06,.80,[(-.17,.30),(-.21,.36),(-.21,.86),(-.10,1.44),(-.06,1.50),(.17,1.50),(.21,1.44),(.21,.34),(.17,.30)],'cegla2',.018); L=lico((-.21,.86),(-.10,1.44))
    zegar_(None,None,.145,a=.8,g=L(-.12,.52)); zegar_(None,None,.145,a=-.6,g=L(.24,.52)); drzwi(-.24,.36,.42,.80,-.21,'cegla','l','listwa')
    zawor((.76,1.25,0),'x','-z',.092,'bordo',.15,.22); bd(.76,.07,[(-.13,0),(-.13,.03),(-.035,.10),(-.035,1.02),(-.085,1.17),(.085,1.17),(.035,1.02),(.035,.10),(.13,.03),(.13,0)],'szary1',.006)
@mebel
def d_wymiennik(): # cecha: dwa leżące walce piętrowo, w siodłach i na wspólnych kołyskach
    Y=(1.42,.78); R=.245
    for y in Y: beczka((-1.02,y,0),'x',R,1.46,'cegla2',e=.13); opaska((-.29,y,0),'x',R)
    I=[(-.20,-.62),(-.17,-.60),(-.092,-.905),(.092,-.905),(.17,-.60),(.20,-.62)]
    for x in (-.70,.12):
        siodlo(x,Y[1],0,R,.10,'szary1',.09); u=[(z,Y[0]+q*R) for z,q in I]; v=[(z,Y[1]-q*R) for z,q in I]; bd(x,.10,u+[(.115,1.10)]+v[::-1]+[(-.115,1.10)],'szary1',.008)
    rr([(.36,Y[0],0),(.54,Y[0],0),(.54,2.49,0)],.065); rr([(.36,Y[1],0),(.84,Y[1],0),(.84,2.49,0)],.065); pion(.54,0,0,.065,'bordo'); pion(.84,0,0,.065,'granat'); zawor((.84,1.42,0),'y','-z',.068,'bordo',.13)
    for x,k in ((-.45,'bordo'),(-.13,'granat')): rr([(x,.60,0),(x,0,0)],.06); pas((x,.32,0),'y',.06,k); wal((x,0,0),'y',[(.10,0),(.095,.022),(.068,.035)],'stal2',8,38)
    zegar_((-.86,Y[0],-R*.90),'-z',.12) if 0 else manometr((-.86,Y[0]+R*.9,0),'y','-z',.095,.10)
@mebel
def d_pompa(): # cecha: muszla pompy z szyjką w górę i żebrowany silnik na jednej ramie, sprzęgło pod żółtą osłoną
    y=.46; war(ob(0,0,.63,.28,.06),[(0,0),(.09,.006),(.12,.03)],'beton',35); bd(0,0,[(0,0)]*3,'stal') if 0 else [bd(s*.0+.06,1.02,[(z-.045,.115),(z-.045,.175),(z+.045,.175),(z+.045,.115)],'szary3',.006) for z in (-.15,.15) for s in (1,)]
    wal((-.40,y,0),'x',[(.09,0),(.13,.02),(.22,.05),(.255,.10),(.255,.24),(.22,.29),(.13,.32),(.10,.35),(.10,.44)],'niebieski',8,45); bd(-.24,.18,[(-.19,.165),(-.19,.195),(-.10,.24),(-.08,.34),(.08,.34),(.10,.24),(.19,.195),(.19,.165)],'niebieski',.008)
    loft([(q,pierscien(w,w,w*.42,1,-.20,0)) for q,w in ((.56,.125),(.70,.085),(.75,.078))],*mk('niebieski'),45); kol((-.20,.775,0),'y',.062)
    bd(.085,.13,[(-.15,.17),(-.15,.50),(-.085,.605),(.085,.605),(.15,.50),(.15,.17),(.125,.17),(.125,.49),(.075,.58),(-.075,.58),(-.125,.49),(-.125,.17)],'musztarda',.004); wal((-.02,y,0),'x',[(.045,0),(.045,.22)],'stal2',8,40)
    wal((.15,y,0),'x',[(.10,0),(.185,.02)]+zebrak(.20,.03,.30,4)+[(.185,.32),(.185,.40),(.09,.43)],'szary1',8,40); bd(.34,.24,[(-.19,.165),(-.19,.20),(-.12,.33),(.12,.33),(.19,.20),(.19,.165)],'szary1',.008); skrzynka_za(.27,.43,.62,.72,-.085,.085,'szary1')
    rr([(-.50,2.49,0),(-.50,y,0),(-.36,y,0)],.06); rr([(-.20,.76,0),(-.20,2.49,0)],.06); pion(-.50,0,0,.06,'granat'); pion(-.20,0,0,.06,'bordo'); zawor((-.20,1.32,0),'y','-z',.063,'bordo',.13)
    manometr((-.20,1.0,-.05),'-z','-z',.0,.0) if 0 else None
def rozdz(podl): # cecha: dwa kolektory jak organy, na wspólnych widełkowych podporach
    y=.95
    for x0,x1,xg,X,k in ((-1.28,.46,.35,(-1.08,-.72,-.36),'granat'),(.54,1.28,.65,(.90,1.13),'bordo')):
        beczka((x0,y,0),'x',.155,x1-x0,'cegla2',e=.08); opaska(((-.54 if k=='granat' else 1.015),y,0),'x',.155,'biel',.06)
        for x in X: rr([(x,y+.10,0),(x,3.32,0)],.06); kol((x,y+.23,0),'y',.06); pas((x,2.6,0),'y',.06,k,.12)
        if podl: rr([(xg,y-.08,0),(xg,0,0)],.07); wal((xg,0,0),'y',[(.115,0),(.11,.022),(.078,.036)],'stal2',8,38); zawor((xg,.48,0),'y','-z',.072,k,.12,.19)
        else: rr([(xg,y+.08,0),(xg,2.55,0),(xg,2.55,-.25)],.07); kol((xg,2.55,-.20),'z',.07); zawor((xg,1.45,0),'y','-z',.072,k,.12,.19); pas((xg,2.1,0),'y',.07,k,.12)
    for x in (-1.13,.10,1.15): R=.155; bd(x,.085,[(-.15,0),(-.15,.03),(-.05,.10),(-.045,y-.32),(-.135,y-R*.65),(-.125,y-R*.52),(-.115,y-R*.55),(-R*.383,y-R*.90),(R*.383,y-R*.90),(.115,y-R*.55),(.125,y-R*.52),(.135,y-R*.65),(.045,y-.32),(.05,.10),(.15,.03),(.15,0)],'szary1',.008)
    manometr((-.08,y+.13,0),'y','-z',.10,.10)
@mebel
def d_rozdzielacz(): rozdz(False)
@mebel
def d_rozdzielacz_pion(): rozdz(True)
@mebel
def d_naczynie(): # cecha: wysokie jajo na trzech odlanych łapach
    z=-.06; m,c=mk('cegla'); toczone([(.10,.40),(.22,.44),(.30,.55),(.33,.74),(.335,1.20),(.315,1.60),(.25,1.84),(.14,1.95),(.07,1.975)],m,c,8,0,z,kat=45); wal((0,1.965,z),'y',[(.075,0),(.075,.035),(.04,.045),(.04,.08),(.055,.085),(.055,.11),(0,.12)],'szary3',8,38); opaska((0,1.10,z),'y',.335)
    for i in range(3): lapa(0,z,2*pi*i/3+pi/6,.27,.42,.255)
    rr([(0,.44,z),(0,.20,z),(0,.20,.33),(.15,.20,.33),(.15,2.49,.33)],.045); pion(.15,.33,0,.045,'granat',yp=2.2); zawor((.15,1.3,.33),'y','x',.050,'bordo',.11); zegar_((0,1.45,z-.30),'-z',.12)
@mebel
def d_sterownica(): # cecha: pulpit złamany w kolanie: pochylony blat z pokrętłami i stojąca tablica z dwoma zegarami
    war(ob(0,.02,.41,.15,.02),[(0,.0),(.09,.0)],'szary3'); bd(0,.90,[(-.14,.08),(-.165,.12),(-.225,.80),(-.245,.86),(-.245,.93),(-.225,.97),(-.055,1.24),(.005,1.84),(.03,1.90),(.17,1.90),(.20,1.87),(.20,.08)],'krem',.018)
    L=lico((-.055,1.24),(.005,1.84)); plycL(L(0,.50),.78,.46,'szalwia',.05,.016); g=lambda x:(lambda q:lambda p:q((p[0],p[1]+.016,p[2])))(L(x,.50)); zegar_(None,None,.145,a=.8,g=g(-.19)); zegar_(None,None,.145,a=-.5,g=g(.19))
    P=lico((-.225,.97),(-.055,1.24))
    for x,k in ((-.28,'musztarda'),(-.10,'niebieski'),(.08,'musztarda')): wal(None,None,[(.060,-.005),(.060,.006),(.046,.012),(.038,.045),(0,.050)],k,8,38,P(x,.5))
    q=P(.29,.45); wal(None,None,[(.062,-.005),(.058,.016),(.030,.022)],'szary3',8,38,q); m,c=mk('bordo2'); toczone([(.012,.01),(.014,.07),(.032,.085),(.030,.120),(0,.130)],m,c,8,mac=q,kat=50)
    D=lico((-.165,.12),(-.225,.80)); [drzwi(min(s*.004,s*.41),max(s*.004,s*.41),-.31,.31,0,'krem','r' if s<0 else 'l','listwa',yu=.10,g=lambda p,f=D(0,.5):f((p[0],-p[2],p[1]))) if 0 else None for s in (-1,1)]
    for s in (-1,1): drzwi(min(s*.006,s*.41),max(s*.006,s*.41),-.31,.31,0,'krem','r' if s>0 else 'l','listwa',yu=.08,g=lambda p,f=D(0,.5):f((p[0],-p[2],p[1])))
@mebel
def d_hydrofor(): # cecha: pękaty, wysoki zbiornik na czterech odlanych łapach, wielki zegar na brzuchu
    m,c=mk('niebieski'); toczone([(.14,.24),(.30,.29),(.41,.42),(.445,.62),(.445,1.62),(.41,1.86),(.29,2.02),(.13,2.09)],m,c,8,kat=45); opaska((0,.80,0),'y',.445); wal((0,2.075,0),'y',[(.14,0),(.14,.03),(.075,.04),(.075,.075),(0,.085)],'szary3',8,38)
    for i in range(4): lapa(0,0,pi/4+i*pi/2,.36,.36,.36,w=.12)
    for s,k in ((-1,'granat'),(1,'bordo')): x,z=s*.535,s*.15; rr([(x,2.49,z),(x,.55,z),(s*.25,.55,z*.8)],.055); pion(x,z,0,.055,k)
    zawor((-.535,1.20,-.15),'y','-z',.058,'bordo',.12); zegar_((0,1.36,-.405),'-z',.15)
@mebel
def d_wodomierz(): # cecha: niebieski korpus jak kowadło z zegarem patrzącym skośnie w górę
    y,z=.75,-.13; rr([(.80,y,z),(-.56,y,z),(-.56,2.49,z)],.07); wal((.80,y,z),'-x',[(.14,0),(.135,.022),(.095,.035),(.085,.06)],'stal2',8,38); pion(-.56,z,0,.07,'granat',yp=2.1)
    bd(-.09,.36,[(z-.13,.56),(z-.185,.62),(z-.205,.72),(z-.205,.80),(z-.02,1.07),(z+.05,1.09),(z+.12,1.04),(z+.185,.90),(z+.185,.66),(z+.13,.56)],'niebieski',.030); [kol((x,y,z),'x',.085,g=.05) for x in (-.31,.13)]
    zegar_(None,None,.145,g=lico((z-.205,.80),(z-.02,1.07))(-.09,.5)); zawor((.46,y,z),'x','-z',.073,'bordo',.13,.19)
    bd(-.09,.16,[(z-.17,0),(z-.17,.035),(z-.06,.09),(z-.055,.46),(z-.12,.58),(z+.12,.58),(z+.055,.46),(z+.06,.09),(z+.17,.035),(z+.17,0)],'szary1',.008)
def drabinka(M,h,yl,n=5): # układ: ściana zbiornika w z=0, drabinka w stronę -z, poręcze przechodzą na dach
    m,c=mk('stal')
    for s in (-1,1): rurka([M(p) for p in ((s*.20,0,-.15),(s*.20,h-.07,-.15),(s*.20,h,-.08),(s*.20,h,.13),(s*.20,h-.07,.20),(s*.20,yl-.02,.20))],.022,m,c,6); rurka([M((s*.20,yl-.45,-.15)),M((s*.20,yl-.45,.06))],.018,m,c,6,False)
    for i in range(n): y=.28+i*(yl-.40)/(n-1); rurka([M((-.20,y,-.15)),M((.20,y,-.15))],.020,m,c,6,False)
def wodowskaz(x,z,y0,y1): wal((x,y0,z-.055),'y',[(.030,0),(.030,y1-y0)],'szklo',8,50); [bd(x,.090,[(z+.035,y-.045),(z-.075,y-.035),(z-.095,y-.015),(z-.095,y+.025),(z+.035,y+.045)],'szary3',.006) for y in (y0,y1)]
def klapa(x,z,y): wal((x,y-.02,z),'y',[(.27,0),(.27,.045),(.30,.050),(.30,.078),(.20,.105),(0,.112)],'szary1',8,38); rurka([(x-.09,y+.085,z),(x-.08,y+.14,z),(x+.08,y+.14,z),(x+.09,y+.085,z)],.018,'metal',n=6)
def zbiornik(x0,x1,z0,z1,Y): # cecha: skrzynia spawana z blach o mocno ściętych narożach, dach z wyraźnym spadkiem, jeden pas, betonowe łoża
    cx,cz,w,d=(x0+x1)/2,(z0+z1)/2,(x1-x0)/2,(z1-z0)/2
    for x in np.linspace(x0+.38,x1-.38,3): bd(x,.28,[(z0+.06,0),(z0+.06,.10),(z0+.10,.21),(z1-.10,.21),(z1-.06,.10),(z1-.06,0)],'beton',.015)
    m,c=mk('niebieski'); O=lambda o,r:pierscien(w-.03-o,d-.03-o,r,1,cx,cz); loft([(.19,O(.05,.18)),(.25,O(0,.20)),(Y-.13,O(0,.20)),(Y-.05,O(.035,.18)),(Y,O(.22,.14))],m,c,38); y=Y-.42; loft([(y-.06,O(.004,.20)),(y-.052,O(-.028,.21)),(y+.052,O(-.028,.21)),(y+.06,O(.004,.20))],*mk('biel'),38)
@mebel
def d_zbiornik_przerw():
    zbiornik(-1.29,1.29,-.34,.73,1.86); z=-.60; q=.065
    rr([(-.15,2.49,z),(-.15,1.64,z),(-.15,1.64,-.28)],q); rr([(.15,2.49,z),(.15,.42,z),(.15,.42,-.28)],q); pion(-.15,z,0,q,'granat'); pion(.15,z,0,q,'bordo'); krociec((-.15,1.64,-.31),'-z',q,.12); krociec((.15,.42,-.31),'-z',q,.12)
    zawor((.15,1.10,z),'y','-z',.068,'bordo',.13,.17); wodowskaz(.85,-.31,.45,1.62); drabinka(lambda p:(p[0]-.84,p[1],p[2]-.34),2.18,1.80); klapa(-.35,.20,1.86)
@mebel
def d_zbiornik_wyr():
    x0,x1,z0,z1,Y=-1.50,1.76,-.50,1.22,2.12; zbiornik(x0,x1,z0,z1,Y); X=1.463; q=.075
    rr([(X,2.49,-.75),(X,1.88,-.75),(X,1.88,-.40)],q); rr([(X,2.49,-1.05),(X,.44,-1.05),(X,.44,-.40)],q); pion(X,-.75,0,q,'bordo',yp=2.25); pion(X,-1.05,0,q,'granat',yp=2.25); krociec((X,1.88,-.47),'-z',q,.12); krociec((X,.44,-.47),'-z',q,.14)
    zawor((X,1.15,-1.05),'y','-z',.078,'bordo',.14,.19); wodowskaz(.62,z0+.03,.45,1.86); zegar_((-.30,1.15,z0+.03),'-z',.19); drabinka(lambda p:(x0+p[2],p[1],.36-p[0]),2.44,Y-.06,6); klapa(-.72,.36,Y)
@mebel
def d_szafa_nn(): # cecha: górna część odchylona jak tablica, wielka dźwignia na drzwiach
    war(ob(0,.03,.37,.25,.02),[(0,0),(.11,0)],'szary3'); bd(0,.80,[(-.235,.10),(-.25,.13),(-.25,1.53),(-.235,1.57),(-.145,2.36),(-.12,2.40),(.27,2.40),(.30,2.36),(.30,.10)],'krem',.020); war(ob(0,.06,.26,.16,.03),[(2.37,0),(2.43,0),(2.46,.04),(2.52,.04)],'szary1',35)
    L=lico((-.235,1.57),(-.145,2.36)); plycL(L(0,.50),.68,.64,'szary1',.05,.016); g=lambda x,t:(lambda q:lambda p:q((p[0],p[1]+.016,p[2])))(L(x,t)); zegar_(None,None,.14,a=.8,g=g(-.165,.60)); zegar_(None,None,.14,a=-.6,g=g(.165,.60)); [wal(None,None,[(.044,-.004),(.040,.012),(.024,.026),(0,.030)],k,8,60,g(x,.24)) for x,k in ((-.165,'musztarda'),(.165,'niebieski'))]
    drzwi(-.36,.36,.17,1.49,-.25,'krem','l',None); fd(-.280,.022,[(-.08,.95),(.08,.95),(.095,1.10),(.08,1.30),(-.08,1.30),(-.095,1.10)],'szary3',.008); bd(0,.040,[(-.275,1.02),(-.275,1.08),(-.300,1.12),(-.325,1.22),(-.345,1.215),(-.335,1.09),(-.310,1.03)],'stal2',.006); wal((0,1.20,-.335),'y',[(.026,0),(.036,.025),(.032,.065),(0,.075)],'bordo2',8,60)
@mebel
def d_agregat(): # cecha: silnik jak podwójny dach z trzema głowicami, przed nim chłodnica, z tyłu żebrowana prądnica
    for z in (-.30,.30): fd(z,.14,[(-1.28,0),(-.98,0),(-.94,.05),(.94,.05),(.98,0),(1.28,0),(1.28,.10),(1.22,.15),(-1.22,.15),(-1.28,.10)],'szary3',.010)
    bd(.17,1.10,[(-.22,.14),(-.32,.30),(-.32,.62),(-.20,.94),(.20,.94),(.32,.62),(.32,.30),(.22,.14)],'szalwia',.030)
    for x in (-.17,.18,.53): loft([(y,pierscien(w,d,.045,1,x,0)) for y,w,d in ((.92,.155,.19),(1.0,.155,.19),(1.02,.135,.165),(1.07,.135,.165),(1.09,.150,.185),(1.16,.12,.13))],*mk('biel'),38)
    bd(1.09,.20,[(-.40,.15),(-.42,.20),(-.42,1.06),(-.36,1.16),(-.16,1.25),(.16,1.25),(.36,1.16),(.42,1.06),(.42,.20),(.40,.15)],'szalwia',.018); [kl(1.17,1.225,y,y+.09,-.31,.31,'szary3') for y in (.30,.48,.66,.84)]; wal((1.02,.62,0),'-x',[(.33,0),(.33,.07),(.12,.10),(.12,.33)],'szary2',8,38)
    wal((-.34,.56,0),'-x',[(.22,0),(.35,.05)]+zebrak(.37,.08,.56,4,.026)+[(.35,.58),(.33,.68),(.20,.76)],'szary1',8,38); bd(-.66,.40,[(-.33,.14),(-.33,.18),(-.24,.32),(.24,.32),(.33,.18),(.33,.14)],'szary1',.010)
    bd(-.72,.48,[(-.18,.90),(-.21,.98),(-.12,1.32),(.13,1.32),(.16,1.28),(.16,.90)],'biel',.014); L=lico((-.21,.98),(-.12,1.32)); zegar_(None,None,.105,g=L(-.84,.5)); zegar_(None,None,.105,a=-.6,g=L(-.60,.5))
    fd(0,.16,[(-1.28,.12),(-1.12,.12),(-1.12,2.52),(-1.28,2.52)],'szary1',.008); bd(-1.06,.16,[(-.06,.44),(-.06,.56),(.06,.56),(.06,.44)],'szary1',.006)
    rr([(.36,.84,.22),(.36,1.22,.34),(.36,1.60,.34)],.06,'szary3'); beczka((.72,1.66,.34),'-x',.15,1.08,'szary3',e=.08); rr([(-.30,1.66,.34),(-.76,1.66,.34),(-.76,1.95,.34),(-.76,1.95,.55)],.06,'szary3'); kol((-.76,1.95,.49),'z',.06)
@mebel
def d_centrala(): # cecha: długa szafa ze ściętym jak maska przodem, trzy różne komory: krata, okno, drzwi z zegarem
    war(ob(0,.02,1.46,.50,.03),[(0,0),(.15,0)],'szary3'); bd(0,3.0,[(-.53,.14),(-.55,.18),(-.55,1.90),(-.52,1.97),(-.36,2.20),(-.32,2.23),(.40,2.23),(.45,2.20),(.55,2.08),(.57,2.03),(.57,.18),(.55,.14)],'krem',.022)
    for x in (-.55,.50): bd(x,.045,[(-.56,.14),(-.56,1.905),(-.365,2.215),(-.325,2.245),(.405,2.245),(.585,2.04),(.585,.14)],'szary1',.008)
    fd(-.552,.030,[(-1.42,.30),(-.66,.30),(-.63,.34),(-.63,1.82),(-.66,1.86),(-1.42,1.86),(-1.45,1.82),(-1.45,.34)],'szary1',.012)
    for i in range(5): bd(-1.04,.66,[(-.560,.44+i*.27),(-.600,.42+i*.27),(-.600,.44+i*.27),(-.560,.60+i*.27)],'szary2',0)
    drzwi(-.49,.44,.26,1.88,-.55,'biel','l','listwa',w=.028,yu=.98); wal((-.025,1.36,-.575),'-z',[(.27,-.004),(.26,.018),(.21,.026),(.20,.010)],'stal2',8,38); wal((-.025,1.36,-.575),'-z',[(.205,-.004),(.20,.013),(0,.016)],'szklo',8,60)
    drzwi(.56,1.45,.26,1.88,-.55,'biel','r','listwa',w=.028,yu=.98); zegar_((1.005,1.40,-.575),'-z',.18)
    loft([(y,pierscien(w,d,.015,1)) for y,w,d in ((2.20,.33,.30),(2.42,.33,.30))]+[(2.421,pierscien(.36,.33,.015)),(2.52,pierscien(.36,.33,.015))],*mk('szary1'),35)
@mebel
def d_pion_rury(): # cecha: rury w jednym ceowniku, obok zamykany kanał kablowy
    for x,r_,k in ((-.80,.085,'bordo'),(-.45,.085,'granat'),(-.10,.07,'bordo'),(.22,.07,'granat')):
        rr([(x,0,.02),(x,3.32,.02)],r_); pas((x,2.45,.02),'y',r_,k,.14); wal((x,0,.02),'y',[(r_*1.5,0),(r_*1.46,.022),(r_*1.05,.036)],'stal2',8,38)
    for x in (-.80,-.10): zawor((x,1.30,.02),'y','-z',.080,'bordo',.13,.17)
    bd(.72,.40,[(-.085,0),(-.085,3.32),(.15,3.32),(.15,0)],'szary1',.010); drzwi(.55,.89,1.05,1.95,-.085,'krem','r','listwa',w=.018)
    for y in (.55,1.80,2.95): bd(-.02,1.98,[(.115,y-.045),(.115,y+.045),(.215,y+.045),(.215,y+.030),(.135,y+.030),(.135,y-.030),(.215,y-.030),(.215,y-.045)],'szary2',0); [wal((x,y,.02),'y',[(r_-.004,-.030),(r_+.013,-.026),(r_+.013,.026),(r_-.004,.030)],'stal2',8,45) for x,r_ in ((-.80,.085),(-.45,.085),(-.10,.07),(.22,.07))]
@mebel
def d_pion_went(): # cecha: blaszany szyb składany z trzech odcinków, każdy z wywiniętym kołnierzem, z kratą u góry
    for a,e in ((0,1.09),(1.09,2.19),(2.19,3.30)): loft([(y,pierscien(.70-o,.34-o,.09,1,0,.01)) for y,o in ((a,.012),(a+.012,0),(a+.045,0),(a+.055,.040),(e-.055,.040),(e-.045,0),(e-.012,0),(e,.012))],*mk('krem'),35)
    fd(-.292,.030,[(-.42,2.38),(.42,2.38),(.45,2.41),(.45,3.05),(.42,3.08),(-.42,3.08),(-.45,3.05),(-.45,2.41)],'szary1',.012)
    for i in range(4): bd(0,.72,[(-.300,2.46+i*.145),(-.340,2.44+i*.145),(-.340,2.46+i*.145),(-.300,2.555+i*.145)],'szary2',0)
    drzwi(-.29,.29,.26,.86,-.29,'biel','l','listwa')
@wisi
@mebel
def d_hydrant(): # cecha: ośmiokątna szyba z wężem zwiniętym jak precel
    loft([(q,pierscien(.35-o,.35-o,.05,1,0,-.35)) for q,o in ((-.075,.020),(-.055,0),(.11,0))],*mk('cegla'),38,lambda p:(p[0],-p[2],p[1])); drzwi(-.325,.325,.025,.675,-.075,'cegla2','l','biel',w=.018,yu=.35)
    x=-.03; wal((x,.35,-.090),'-z',[(.235,-.004),(.230,.014),(.205,.018),(.200,.006)],'biel',8,38); wal((x,.35,-.090),'-z',[(.203,-.004),(.20,.008)],'szary3',8,40); obrecz((x,.35,-.108),'-z',.140,.034,'krem',8,6); wal((x,.35,-.094),'-z',[(.075,0),(.060,.024),(0,.030)],'stal2',8,40)
# ================= WARSZTAT =================
@mebel
def d_szafka_bhp():
    b(-.36,.36,0,.10,-.12,.16,'szary3',.03,.006); kor(-.40,.40,[(-.155,.08),(-.155,1.50),(-.08,1.64),(.175,1.64),(.175,.08)],'krem',.03)
    for s in (-1,1): x0,x1=sorted((s*.012,s*.37)); plycina(x0,x1,.14,1.48,-.155,'niebieski',.022,.04); szyba(s*.19-.11,s*.19+.11,1.04,1.38,-.174); uchwyt(s*.07,.80,-.172,.20,.018,'kolory',K['biel'],pion=True)
    for x,k in ((-.18,'musztarda'),(.19,'biel')): wal((x,1.625,.05),'y',[(.155,0),(.155,.03),(.12,.045),(.115,.11),(.06,.17)],k,8,80); b(x-.018,x+.018,1.64,1.80,-.05,.15,k,.012)
@mebel
def d_mata():
    b(-2.0,2.0,0,.018,-.50,.50,'szary3',.06,.008)
    for i in range(5): z=-.36+i*.18; b(-1.88,1.88,.012,.028,z-.05,z+.05,'szary2',.03,.006)
def imadlo(x,y,z):
    b(x-.10,x+.10,y-.01,y+.06,z-.06,z+.14,'granat',.03,.02); b(x-.09,x+.09,y+.04,y+.17,z,z+.12,'granat',.03,.02); b(x-.09,x+.09,y+.05,y+.17,z-.15,z-.07,'granat',.03,.02); b(x-.045,x+.045,y+.05,y+.11,z-.10,z+.04,'stal2',.015); wal((x,y+.09,z-.13),'-z',[(.022,0),(.022,.09)],'metal',6); rurka([(x-.10,y+.09,z-.205),(x+.10,y+.09,z-.205)],.016,'metal')
@mebel
def d_stol_warszt():
    b(-.80,.80,.80,.90,-.35,.35,'drewno',.08,.03); b(.16,.72,.09,.82,-.29,.30,'niebieski',.05,.02); b(.20,.68,0,.11,-.25,.27,'szary3',.03,.004)
    for i in range(3): y=.13+i*.225; plycina(.20,.68,y,y+.20,-.29,'krem'); uchwyt(.44,y+.10,-.312,.20,.018,'kolory',K['szary3'])
    for z in (-.25,.25): noga(-.68,z,.82,g=.06,d=.045,rozchyl=.03)
    b(-.70,.18,.16,.23,-.24,.24,'drewno',.03,.015); b(-.70,.18,.66,.80,.20,.26,'drewno',.02); b(-.52,-.10,.22,.42,-.15,.12,'cegla',.05,.03); rurka([(-.42,.41,-.01),(-.42,.49,-.01),(-.20,.49,-.01),(-.20,.41,-.01)],.018,'metal'); imadlo(-.48,.90,-.12)
@wisi
@mebel
def d_tablica_narz():
    b(-.79,.79,.01,.89,.0,.045,'piasek2',.012,.01); [b(-.80,.80,y,y+.07,-.012,.05,'drewno',.012) for y in (0,.83)]; z=-.02
    P=lambda P_,k,g=.035,f=.01:plyta(P_,.0,g,*mk(k),f)   # narzędzie: ścięta płytka od lica deski w stronę -z
    P([(-.60,.12),(-.52,.12),(-.53,.60),(-.59,.60)],'drewno'); P([(-.72,.58),(-.42,.58),(-.42,.70),(-.62,.72),(-.72,.66)],'stal3',.05,.015)
    P([(-.28,.22),(-.20,.22),(-.20,.64),(-.28,.64)],'stal',.03); P([(-.34,.60),(-.14,.60),(-.14,.70),(-.18,.77),(-.30,.77),(-.34,.70)],'stal',.034); kl(-.275,-.205,.68,.775,-.045,-.02,'piasek2')
    P([(.02,.13),(.10,.13),(.115,.38),(.005,.38)],'cegla',.05,.015); P([(.04,.36),(.08,.36),(.075,.72),(.045,.72)],'stal',.03)
    P([(.24,.42),(.58,.52),(.58,.60),(.24,.66)],'stal',.022); P([(.54,.42),(.72,.46),(.74,.64),(.66,.70),(.55,.68)],'drewno',.045,.015)
    b(.22,.70,.08,.26,-.10,.02,'niebieski',.03,.02); [wal((x,.24,-.045),'y',[(.032,0),(.032,.08),(.02,.11)],k,6) for x,k in ((.33,'musztarda'),(.46,'biel'),(.59,'cegla'))]
@mebel
def d_wiertarka():
    b(-.25,.25,0,.09,-.33,.34,'szary3',.08,.03); wal((0,.07,.18),'y',[(.10,0),(.065,.10),(.065,1.35)],'metal'); b(-.20,.20,.80,.88,-.31,.08,'szary1',.07,.025); b(-.08,.08,.74,.92,.02,.27,'szalwia',.03,.02)
    kor(-.14,.14,[(-.27,1.22),(-.27,1.44),(-.19,1.58),(.30,1.58),(.30,1.22)],'szalwia',.03); kor(-.12,.12,[(-.17,1.56),(-.12,1.69),(.25,1.69),(.30,1.56)],'szary3',.02); wal((0,1.24,-.14),'-y',[(.075,0),(.065,.12),(.035,.17)],'metal'); wal((0,1.09,-.14),'-y',[(.018,0),(.014,.14),(.004,.18)],'metal',6)
    wal((.13,1.36,-.02),'x',[(.045,0),(.045,.05)],'stal2')
    for i in range(3): a=2*pi*i/3+.5; q=(.165,1.36+cos(a)*.17,-.02+sin(a)*.17); rurka([(.165,1.36,-.02),q],.014,'metal'); wal(q,'x',[(.014,-.03),(.034,-.015),(.034,.015),(.014,.03)],'musztarda',6)
    lampka((0,1.36,-.27),'-z',.045,'musztarda')
@mebel
def d_stol_rob():
    b(-1.0,1.0,.79,.88,-.50,.50,'drewno',.12,.03); b(-.86,.86,.70,.80,-.38,.38,'biel',.04,.01); nogi(.86,.38,.80,mat='kolory',kolor=K['biel'],g=.06,d=.042,rozchyl=.05); b(-.90,.90,.17,.24,-.40,.40,'drewno',.08,.02)
@mebel
def d_taboret():
    nogi(.10,.10,.43,g=.042,d=.03,rozchyl=.045); b(-.175,.175,.41,.48,-.175,.175,'drewno',.075,.022); [b(-.12,.12,.19,.23,z-.018,z+.018,'drewno',.01) for z in (-.118,.118)]; [b(x-.018,x+.018,.24,.28,-.12,.12,'drewno',.01) for x in (-.118,.118)]
@mebel
def d_stojak_pretow():
    for x in (-.72,.72):
        b(x-.05,x+.05,0,1.80,.10,.20,'niebieski',.02,.012); b(x-.06,x+.06,0,.07,-.23,.21,'szary3',.02)
        for y in (.44,.88,1.32): rurka([(x,y,.13),(x,y+.05,-.19)],[.045,.036],*mk('niebieski'),n=4); b(x-.035,x+.035,y+.04,y+.15,-.22,-.17,'niebieski',.01)
    b(-.72,.72,1.62,1.71,.12,.18,'niebieski',.015)
    for y,L in ((.07,((.075,-.08,'krem'),(.075,.03,'krem'))),(.51,((.055,-.09,'metal'),(.055,.03,'metal'))),(.945,((.05,-.10,'cegla'),(.05,.0,'cegla'))),(1.385,((.035,-.10,'stal2'),(.035,-.02,'stal2'),(.035,.06,'stal2')))):
        for i,(r_,z,k) in enumerate(L): d=.035*(i%2); rr([(-.97+d,y+r_-.008-(z-.05)*.13,z),(.94+d,y+r_-.008-(z-.05)*.13,z)],r_,k,8 if r_>.04 else 6)
# ================= SZATNIE, ŁAZIENKI, STOŁÓWKA PERSONELU =================
@mebel
def d_szafki():
    b(-.56,.56,0,.12,-.19,.22,'szary3',.03,.006); kor(-.60,.60,[(-.22,.10),(-.22,1.66),(.06,1.83),(.25,1.83),(.25,.10)],'krem',.03)
    for i in range(3): x=-.575+i*.39; plycina(x,x+.37,.15,1.60,-.22,'niebieski',.024,.04); zebra(x+.09,x+.28,1.32,1.48,-.24,2,'krem',.02); galka(x+.31,.90,-.244,.03,'kolory',K['krem'])
@mebel
def d_lawka_szatnia():
    for s in (-1,1): b(-.80,.80,.375,.45,min(s*.015,s*.175),max(s*.015,s*.175),'drewno',.04,.022)
    for x in (-.58,.58):
        for z in (-.10,.10): rurka([(x,.37,z),(x*1.06,0,z*1.35)],[.045,.034],*mk('szary1'),n=4)
        b(x-.045,x+.045,.31,.385,-.15,.15,'szary1',.02,.01)
@mebel
def d_kabina_wc():
    for s in (-1,1): b(s*.435-.025,s*.435+.025,.15,1.95,-.61,.65,'blekit',.02,.012); [b(s*.435-.03,s*.435+.03,0,.17,z-.035,z+.035,'szary2',.015,.008) for z in (-.55,.58)]; b(min(s*.33,s*.46),max(s*.33,s*.46),.15,1.95,-.655,-.60,'blekit',.02,.012)
    b(-.46,.46,1.93,2.0,-.665,-.595,'krem',.02,.015)
    a=.42; M=lambda p:(-.325+(p[0]+.325)*cos(a)-(p[2]+.625)*sin(a),p[1],-.625+(p[0]+.325)*sin(a)+(p[2]+.625)*cos(a)); b(-.325,.315,.18,1.90,-.65,-.60,'niebieski',.02,.012,mac=M); q=M((.24,1.02,-.655)); toczone([(.02,-.01),(.02,.03),(.04,.045),(.03,.07)],'kolory',K['krem'],8,mac=lambda p:M((.24+p[0],1.02+p[2],-.645-p[1])),kat=80)
    wstaw('w_wc',0,0,.32); wal((-.41,.72,.02),'x',[(.018,0),(.018,.03),(.06,.03),(.06,.13),(.018,.13)],'biel')
@mebel
def d_umywalka():
    W.w_umywalka(); b(-.27,.27,.85,1.75,.155,.228,'blekit',.03,.015,n=1); plyta([(-.20,1.12),(.20,1.12),(.24,1.18),(.24,1.60),(.18,1.68),(-.18,1.68),(-.24,1.60),(-.24,1.18)],-.17,-.125,'kolory',K['biel'],.015); plyta([(-.16,1.16),(.16,1.16),(.20,1.20),(.20,1.58),(.15,1.64),(-.15,1.64),(-.20,1.58),(-.20,1.20)],-.13,-.113,'szklo',None,.008)
jak('d_wc','w_wc')
@mebel
def d_stol_dl():
    nogi(.84,.27,.68,g=.055,d=.036,rozchyl=.05); b(-.86,.86,.60,.68,-.29,.29,'drewno',.05,.01); b(-1.0,1.0,.67,.75,-.40,.40,'drewno',.14,.026)
jak('d_stol_kw','w_stol'); jak('d_krzeslo','w_krzeslo'); jak('d_kuchenka','w_kuchenka',sk=(1,.95,1)); jak('d_lodowka','w_lodowka')
@mebel
def d_blat_kuchenny():
    b(-.86,.86,0,.11,-.22,.27,'szary3',.03,.005); b(-.88,.88,.09,.82,-.27,.29,'biel',.05,.02); b(-.90,.90,.80,.88,-.305,.30,'lastryko',.05,.022,n=1); b(-.90,.90,.86,.95,.255,.30,'lastryko',.02,.015,n=1)
    for i in range(4): x=-.85+i*.428; y1=.76 if i<2 else .56; plycina(x,x+.416,.14,y1,-.27,'niebieski' if i<2 else 'biel'); galka(x+(.35 if i%2==0 else .066),y1-.12,-.293,.028)
    for i in (2,3): x=-.85+i*.428; plycina(x,x+.416,.59,.76,-.27,'biel'); galka(x+.208,.675,-.293,.028)
    loft([(y,pierscien(a,c,.07,1,-.42,-.02)) for y,a,c in ((.87,.26,.19),(.925,.27,.20),(.93,.23,.16),(.885,.19,.12))],'metal',None,50); rurka([(-.42,.86,.215),(-.42,.98,.215),(-.42,1.015,.17),(-.42,1.0,.06)],.024,'metal',n=6)
    for s,k in ((-1,'bordo2'),(1,'niebieski')): wal((-.42+s*.12,.87,.21),'y',[(.016,0),(.016,.03),(.038,.035),(.03,.07)],k,8,80)
    b(.05,.55,.87,.90,-.20,.14,'drewno',.05,.01); wal((.72,.875,.04),'y',[(.08,0),(.10,.13),(.09,.14),(.04,.165)],'cegla'); wal((.72,1.03,.04),'y',[(.03,0),(.03,.03)],'szary3',6)
@wisi
@mebel
def d_tablica_ogl():
    b(-.60,.60,0,.80,-.005,.04,'drewno',.03,.015,n=1); b(-.53,.53,.07,.73,-.02,.01,'szalwia2',.012,.004,n=1)
    for x,y,w,h,k,a in ((-.32,.42,.15,.21,'biel',.06),(.05,.40,.13,.24,'krem',-.05),(.36,.46,.11,.15,'musztarda',.08),(-.30,.17,.13,.16,'blekit',-.07),(.22,.16,.19,.15,'biel',.04)):
        M=lambda p,x=x,y=y+h/2,a=a:(x+p[0]*cos(a)-p[1]*sin(a),y+p[0]*sin(a)+p[1]*cos(a),p[2]); kl(-w,w,-h/2,h/2,-.034,-.012,k,M); wal(M((0,h/2-.035,-.032)),'-z',[(.022,0),(.016,.022)],'cegla',6)

# ================= PRALNIA =================
def okno_(x,y,z,R): # duży właz: stalowy pierścień, wypukłe szkło, uchwyt
    wal((x,y,z+.01),'-z',[(R,0),(R,.05),(R*.80,.075),(R*.76,.055)],'stal2'); wal((x,y,z),'-z',[(R*.78,.05),(R*.60,.075),(R*.3,.085)],'szklo'); b(x+R*.80,x+R*1.10,y-.09,y+.09,z-.085,z-.01,'niebieski',.03,.02)
@mebel
def d_pralnica():
    b(-.51,.51,0,.12,-.44,.48,'szary3',.05,.01); kor(-.55,.55,[(-.47,.10),(-.47,1.06),(-.33,1.40),(.48,1.40),(.48,.10)],'biel',.045); okno_(0,.62,-.47,.36)
    L=lico((-.47,1.06),(-.33,1.40)); plycL(L(0,.52),.96,.25,'niebieski',.05,.02); g=lambda x:(lambda q:lambda p:q((p[0],p[1]+.018,p[2])))(L(x,.52)); zegar_(None,None,.10,g=g(-.30)); [wal(None,None,[(.05,0),(.05,.03),(.035,.05)],k,8,40,g(x)) for x,k in ((.08,'musztarda'),(.28,'biel'))]
    for x in (.12,.36): rr([(x,1.36,.32),(x,1.48,.32),(x,1.48,.52)],.045,'krem'); kol((x,1.48,.50),'z',.045,g=.04)
@mebel
def d_suszarka():
    b(-.46,.46,0,.12,-.42,.44,'szary3',.05,.01); kor(-.50,.50,[(-.44,.10),(-.44,1.36),(-.31,1.70),(.46,1.70),(.46,.10)],'biel',.045); okno_(0,.86,-.44,.38); plycina(-.40,.40,.16,.42,-.44,'biel',.022); zebra(-.26,.26,.21,.37,-.458,2)
    L=lico((-.44,1.36),(-.31,1.70)); plycL(L(0,.52),.86,.25,'musztarda',.05,.02); g=lambda x:(lambda q:lambda p:q((p[0],p[1]+.018,p[2])))(L(x,.52)); zegar_(None,None,.10,g=g(-.26)); [wal(None,None,[(.05,0),(.05,.03),(.035,.05)],'biel',8,40,g(x)) for x in (.08,.27)]
    b(-.15,.15,1.66,1.82,-.06,.48,'szary1',.04,.03)
@mebel
def d_magiel():
    for s in (-1,1): kor(min(s*.86,s*1.10),max(s*.86,s*1.10),[(-.34,0),(-.30,.62),(-.22,1.06),(-.06,1.22),(.22,1.22),(.34,1.06),(.36,0)],'niebieski',.04); b(min(s*.84,s*1.12),max(s*.84,s*1.12),0,.09,-.38,.39,'szary3',.04,.015)
    wal((-.88,.87,-.02),'x',[(.15,0),(.15,1.76)],'krem'); wal((-.88,1.10,.13),'x',[(.12,0),(.12,1.76)],'metal'); b(-.88,.88,.10,.60,-.08,.32,'szary1',.03,.015)
    kor(-.88,.88,[(-.40,.70),(-.40,.76),(-.10,.79),(-.10,.72)],'drewno',.012); b(-.88,.88,.20,.27,-.36,-.05,'drewno',.03,.015); reczniki(-.62,-.12,.265,2,-.33,-.09,('biel','niebieski'),.10); reczniki(.10,.60,.265,3,-.33,-.09,('biel',),.10)
    [b(-.50,.42,.50,.80,-.425,-.39,'biel',.012,.008), kor(-.50,.42,[(-.42,.755),(-.42,.795),(-.14,.835),(-.10,.79)],'biel',.008)]
    L=lico((-.30,.62),(-.22,1.06)); zegar_(None,None,.095,g=L(.98,.55)); kolo(L(-.98,.40)((0,0,0)),'-z',.10,'musztarda',.10)
@mebel
def d_zsyp_dol():
    b(-.33,.33,1.42,3.29,-.22,.24,'beton',.05,.01); [b(-.36,.36,y,y+.08,-.24,.25,'szary1',.06,.015) for y in (1.40,2.36,3.22)]
    kor(-.33,.33,[(-.22,1.44),(-.29,1.13),(-.12,1.13),(.24,1.32),(.24,1.44)],'niebieski',.012); L=lico((-.29,1.13),(-.22,1.44)); plycL(L(0,.5),.54,.25,'szary3',.04,.012); b(-.22,.22,1.14,1.33,-.315,-.15,'biel',.07,.06,kat=85)
d_zsyp_dol.wisi=1
@mebel
def d_zsyp_klapa():
    b(-.33,.33,.01,3.29,-.20,.25,'beton',.05,.01); [b(-.36,.36,y,y+h,-.23,.26,'szary1',.06,.015) for y,h in ((0,.12),(3.22,.08))]
    b(-.30,.30,.84,1.56,-.225,-.18,'szary1',.03,.015); kor(-.25,.25,[(-.215,.90),(-.265,1.42),(-.25,1.50),(-.20,1.50),(-.20,.90)],'niebieski',.012); uchwyt(0,1.38,-.255,.26,.022,'kolory',K['biel'])
@mebel
def d_kosz_bielizny():
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.38,sz*.21,.055); 
    b(-.42,.42,.115,.17,-.25,.25,'szary2',.05,.015)
    R=[(.16,.38,.21),(.30,.41,.24),(.80,.45,.28),(.88,.47,.295),(.88,.42,.245),(.74,.40,.225)]; loft([(y,pierscien(a,c,.09)) for y,a,c in R],*mk('piasek'),45); [b(min(s*.42,s*.48),max(s*.42,s*.48),.81,.895,-.20,.20,'niebieski',.012) for s in (-1,1)]
    for x,z,w,k,y in ((-.18,.02,.20,'biel',.90),(.20,-.03,.18,'blekit',.86),(.05,.10,.14,'biel',.93)): b(x-w,x+w,.68,y,z-w*.62,z+w*.62,k,.10,.09,kat=85)
@mebel
def d_wozek_towar():
    b(-.56,.58,.15,.23,-.35,.35,'drewno',.07,.02); [kolko(x,z,.08,g=.05) for x in (-.40,.42) for z in (-.24,.24)]; b(-.50,.52,.12,.16,-.26,.26,'stal2',.03,.01)
    rurka([(-.52,.18,-.28),(-.58,.90,-.28),(-.58,.97,-.21),(-.58,.97,.21),(-.58,.90,.28),(-.52,.18,.28)],.026,*mk('niebieski'),n=6); rurka([(-.55,.58,-.28),(-.55,.58,.28)],.02,*mk('niebieski'),n=6,kon=False)
    karton(-.42,.06,.23,.34,-.26,.24); karton(.12,.50,.23,.26,-.24,.18,'cegla2'); karton(-.36,.0,.565,.22,-.20,.16,'piasek')
@mebel
def d_wozek_pokoj():
    for y in (.13,.50): b(-.30,.52,y,y+.055,-.23,.23,'drewno',.04,.015)
    b(-.32,.54,.83,.90,-.255,.255,'drewno',.05,.02); [slup(x,z,.10,.85,'biel',.026) for x in (-.27,.49) for z in (-.20,.20)]; [kolko(x,z,.055) for x in (-.27,.49) for z in (-.17,.17)]
    reczniki(-.20,.08,.18,3,-.19,.19,('biel',),.10); reczniki(.14,.44,.18,2,-.19,.19,('niebieski','biel'),.11); reczniki(-.20,.12,.55,2,-.19,.19,('niebieski','biel'),.11); reczniki(.18,.44,.55,2,-.18,.18,('biel',),.10)
    for x,k in ((.12,'niebieski'),(.27,'biel'),(.42,'musztarda')): wal((x,.89,-.08),'y',[(.05,0),(.05,.11),(.022,.145),(.022,.18)],k)
    reczniki(-.26,.02,.895,1,-.16,.16,('biel',),.10)
    rurka([(-.28,.80,-.20),(-.52,.80,-.20),(-.54,.80,-.17),(-.54,.80,.17),(-.52,.80,.20),(-.28,.80,.20)],.022,*mk('biel'),n=6)
    loft([(y,pierscien(a,c,.05,1,-.42,0)) for y,a,c in ((.24,.075,.13),(.32,.095,.17),(.80,.10,.18),(.83,.115,.195),(.83,.085,.155),(.74,.08,.15))],*mk('piasek'),50)
@mebel
def d_wozek_sprzat():
    b(-.44,.44,.09,.16,-.24,.24,'niebieski',.07,.02); [kolko(x,z,.055) for x in (-.36,.36) for z in (-.17,.17)]
    for x,k in ((-.27,'musztarda'),(.01,'biel')): loft([(y,pierscien(a,a,.04,1,x,-.03)) for y,a in ((.15,.105),(.44,.13),(.46,.14),(.485,.14),(.485,.11),(.36,.10))],*mk(k),45)
    b(-.36,-.18,.45,.60,-.12,.06,'szary3',.03,.02); rurka([(-.27,.58,.03),(-.27,.80,.12)],.02,'metal'); wal((-.27,.78,.11),'y',[(.02,0),(.034,.02),(.03,.06)],'bordo2',6)
    rurka([(.01,.34,0),(.06,1.02,.17)],.02,'drewno',n=6); b(-.075,.095,.28,.42,-.10,.05,'krem',.04,.03)
    b(.16,.43,.14,.90,.16,.23,'niebieski',.02,.015); [b(.15,.44,y,y+.05,-.21,.22,'niebieski',.04,.012) for y in (.55,)]; [slup(x,-.18,.14,.56,'stal2',.02) for x in (.19,.40)]
    rurka([(.18,.86,.19),(.18,.95,.14),(.41,.95,.14),(.41,.86,.19)],.022,'metal')
    for x,k in ((.23,'cegla'),(.37,'biel')): wal((x,.595,-.05),'y',[(.055,0),(.055,.12),(.024,.155),(.024,.19)],k)
    reczniki(.19,.41,.155,2,-.14,.10,('blekit','biel'),.10)

# ================= POKOJE PERSONELU =================
jak('d_lozko','w_lozko',sk=(1,.97,1),k30=K['granat']); jak('d_nocna','w_nocna'); jak('d_szafa','w_szafa'); jak('d_biurko','w_biurko'); jak('d_sofa','w_kanapa',sk=(.985,1,1)); jak('d_regal_ksiazki','w_regal',sk=(1,.93,1))
@mebel
def d_biurko_male():
    b(.10,.42,.08,.68,-.21,.21,'drewno',.05,.02); b(.13,.39,0,.09,-.18,.18,'listwa',.03,.004); noga(-.36,-.16,.68,g=.05,d=.034,rozchyl=.04); noga(-.36,.16,.68,g=.05,d=.034,rozchyl=.04)
    b(-.36,.12,.42,.62,.13,.18,'drewno',.01,.006); b(-.45,.45,.67,.75,-.25,.25,'drewno',.09,.026)
    for y0,y1 in ((.39,.65),(.11,.37)): plycina(.125,.395,y0,y1,-.21,'drewno',.022,.03); galka(.26,(y0+y1)/2,-.23,.028)
@mebel
def d_szafa_akt():
    b(-.41,.41,0,.10,-.18,.20,'szary3',.03,.006); kor(-.45,.45,[(-.21,.08),(-.21,1.80),(-.15,1.90),(.225,1.90),(.225,.08)],'krem',.03)
    for i in range(4):
        y=.13+i*.415
        for s in (-1,1): x0,x1=sorted((s*.012,s*.42)); plycina(x0,x1,y,y+.39,-.21,'szalwia',.024,.035); b(s*.216-.09,s*.216+.09,y+.23,y+.31,-.24,-.22,'biel',.012,.006); uchwyt(s*.216,y+.13,-.232,.16,.017,'kolory',K['krem'])
@mebel
def d_telewizor():
    nogi(.46,.12,.14,g=.045,d=.03,rozchyl=.045); b(-.60,.60,.11,.40,-.20,.21,'drewno',.06,.028); [(plycina(min(s*.02,s*.55),max(s*.02,s*.55),.155,.355,-.20,'drewno',.022,.03),galka(s*.10,.255,-.222,.026,'listwa')) for s in (-1,1)]
    St=list(CZ); CZ.clear(); W.w_telewizor(); N=list(CZ)[4:]; CZ.clear(); CZ.extend(St)
    for P,F,m,uv,kat,kol_ in N: CZ.append((np.array([(p[0]*1.05,(p[1]-.17)*.86+.385,p[2]*.95-.01) for p in P]),F,m,uv,kat,kol_))

# ================= SZWALNIA I MAGAZYNY =================
@mebel
def d_maszyna_szycia():
    b(-.55,.55,.68,.76,-.275,.275,'drewno',.08,.024); b(-.34,.34,.58,.69,-.20,.20,'drewno',.04,.02)
    for s in (-1,1):
        for z in (-1,1): rurka([(s*.41,.69,z*.12),(s*.46,.014,z*.23)],[.045,.036],*mk('szary3'),n=4)
        b(s*.435-.025,s*.435+.025,.28,.34,-.17,.17,'szary3',.012)
    b(-.43,.43,.08,.13,-.03,.03,'szary3',.012); b(-.22,.22,.10,.15,-.15,.15,'szary3',.05,.015)
    b(-.24,.27,.75,.81,-.10,.10,'czern',.04,.015); P=lambda q,g=.12:plyta(q,-g/2,g/2,*mk('czern'),.02)
    P([(.12,.79),(.26,.79),(.24,1.02),(.13,1.02)]); P([(-.24,.94),(.24,.92),(.25,1.0),(.20,1.06),(-.20,1.06),(-.24,1.03)]); P([(-.24,.88),(-.13,.88),(-.12,1.0),(-.24,1.0)],.10); wal((-.185,.89,0),'-y',[(.016,0),(.012,.075)],'metal',6)
    wal((.245,.97,0),'x',[(.03,0),(.03,.02),(.085,.025),(.085,.055),(.04,.065)],'metal'); wal((.05,1.05,0),'y',[(.035,0),(.035,.02),(.025,.03),(.025,.08),(.035,.09)],'cegla'); pod(-.50,-.12,.755,.80,-.26,.10,'niebieski',.05,.0)
@mebel
def d_stol_kroj():
    d_stol_rob(); [wal((-.80,.235+r_,z),'x',[(r_,0),(r_,1.60)],k) or wal((-.83,.235+r_,z),'x',[(r_*.4,0),(r_*.4,1.66)],'piasek2',6) for z,r_,k in ((-.27,.115,'cegla'),(0,.13,'niebieski'),(.27,.115,'musztarda'))]
    b(-.70,.30,.87,.905,-.46,.40,'blekit',.06,.015,kat=85); b(-.55,.18,.90,.915,-.32,.28,'krem',.05,.004); 
    for s in (-1,1): M=lambda p,s=s:(.62+p[0]*cos(.22*s)-p[2]*sin(.22*s),p[1],.05+p[0]*sin(.22*s)+p[2]*cos(.22*s)); b(-.02,.02,.875,.90,-.26,.06,'stal',.012,.004,mac=M); obrecz(M((0,.892,.115)),'y',.05,.018,'szary3',8,4)
@mebel
def d_deska_pras():
    m,c=mk('niebieski'); O=lambda e:[(x-e*np.sign(x),z*(1-e*4)) for x,z in ((.64,-.13),(.58,-.19),(-.10,-.19),(-.48,-.15),(-.63,-.06),(-.63,.06),(-.48,.15),(-.10,.19),(.58,.19),(.64,.13))][::-1]; loft([(.77,O(.02)),(.79,O(0)),(.83,O(0)),(.85,O(.02))],m,c,60)
    for s in (-1,1): rurka([(-.42,.785,s*.09),(.44,.03,s*.15)],.024,*mk('szary2'),n=6); rurka([(.40,.785,s*.09),(-.44,.03,s*.15)],.024,*mk('szary2'),n=6)
    for x in (.44,-.44): rurka([(x,.028,-.195),(x,.028,.195)],.028,*mk('szary3'),n=6)
    rurka([(0,.41,-.13),(0,.41,.13)],.02,'metal',n=6)
    I=lambda y,e:(y,[(x,z) for x,z in ((.60-e*.3,.075-e*.5),(.36+e,.065-e*.5),(.27+e*1.4,0),(.36+e,-.065+e*.5),(.60-e*.3,-.075+e*.5))]); loft([I(.845,0),I(.875,0)],'metal',None,40); loft([I(.87,.005),I(.92,.045)],*mk('biel'),40); rurka([(.40,.91,0),(.42,.975,0),(.57,.975,0),(.57,.90,0)],.024,*mk('szary3'),n=6)
@mebel
def d_krzesla_stos():
    for i in range(4):
        y=i*.165; z=-.045+i*.03
        for s in (-1,1): rurka([(s*.235,y+.014 if not i else y,-.21+z),(s*.215,y+.42,-.17+z)],[.026,.032],*mk('szary2'),n=4); rurka([(s*.235,y+.014 if not i else y,.21+z),(s*.215,y+.44,.15+z),(s*.205,y+.80,.215+z)],[.026,.032,.026],*mk('szary2'),n=4)
        b(-.20,.20,y+.41,y+.47,-.22+z,.16+z,'drewno',.05,.02); plyta([(-.19,.60),(.19,.60),(.21,.74),(.16,.83),(-.16,.83),(-.21,.74)],-.225,-.165,'drewno',f=.018,mac=lambda p,y=y,z=z:(p[0],p[1]+y,p[2]+z))
@mebel
def d_stoly_stos():
    for sx in (-1,1):
        for sz in (-1,1): noga(sx*.66,sz*.27,.68,g=.055,d=.036,rozchyl=.05); rurka([(sx*.32,.80,sz*.18),(sx*.40,1.12,sz*.26)],[.056,.040],*mk('biel'),n=4)
    b(-.68,.68,.60,.68,-.29,.29,'drewno',.05,.01); b(-.80,.80,.665,.745,-.40,.40,'drewno',.14,.026); b(-.50,.50,.74,.82,-.33,.33,'biel',.13,.026); b(-.36,.36,.81,.86,-.21,.21,'krem',.05,.01)
@mebel
def d_materace():
    [b(-.90,.90,0,.05,z-.07,z+.07,'drewno',.02,.01) for z in (-.17,.17)]
    for i in range(5): dx=(0,.02,-.015,.015,-.01)[i]; b(-.98+dx,.98+dx,.04+i*.20,.245+i*.20,-.29,.29,('biel','blekit')[i%2],.09,.05,kat=60)
    for x in (-.52,.52): [b(x-.035,x+.035,.05,1.055,z-.012,z+.012,'cegla',.006,.004) for z in (-.294,.294)]; b(x-.035,x+.035,1.035,1.06,-.30,.30,'cegla',.006,.004)
@mebel
def d_mebel_plachta():
    kor(-.88,.88,[(.02,.10),(.06,.80),(.12,.92),(.30,.92),(.38,.80),(.41,.10)],'krem',.05); b(-.80,.80,.08,.50,-.38,.16,'krem',.10,.05,kat=60)
    for s in (-1,1): kor(min(s*.70,s*.93),max(s*.70,s*.93),[(-.40,.10),(-.40,.56),(-.32,.65),(.16,.65),(.38,.58),(.39,.10)],'krem',.05)
    n=36; O=[]
    for i in range(n):
        t=(i/n*4)%4; e=int(t); f=t-e; x,z=((1-2*f,1),(-1,1-2*f),(-1+2*f,-1),(1,-1+2*f))[e]; O.append((x,z))
    loft([(0,[(x*(.95 if i%2 else .90),z*(.425 if i%2 else .385)) for i,(x,z) in enumerate(O)]),(.34,[(x*(.935 if i%2 else .925),z*(.41 if i%2 else .40)) for i,(x,z) in enumerate(O)]),(.42,[(x*.90,z*.38) for x,z in O])],*mk('krem'),30,dol=False,gora=False)
@mebel
def d_regal_dywany():
    for x in (-1.15,1.15):
        for z in (-.33,.33): slup(x,z,0,2.0,'szary1',.05)
    for y in (.08,.72,1.36): b(-1.19,1.19,y,y+.08,-.37,.37,'szary1',.03,.015)
    [b(s*1.15-.03,s*1.15+.03,1.84,1.92,-.33,.33,'szary1',.015) for s in (-1,1)]
    KL=('cegla','granat','musztarda','blekit','piasek2','niebieski','cegla2'); q=0
    for y,Rs in ((.155,(.20,.185,.21,.19,.18)),(.795,(.17,.20,.18,.205,.17,.13)),(1.435,(.185,.20,.17,.19,.20))):
        x=-1.09; w=sum(2*a for a in Rs); g=(2.18-w)/(len(Rs)-1)
        for a in Rs: z=-.40+.03*(q%2); k=KL[q%7]; wal((x+a,y+a*.924-.004,z),'z',[(a*.93,0),(a,.03),(a,.74),(a*.93,.77)],k); wal((x+a,y+a*.924-.004,z+.012),'-z',[(a*.62,0),(a*.62,.02)],'krem'); wal((x+a,y+a*.924-.004,z-.005),'-z',[(a*.34,0),(a*.34,.01)],k); x+=2*a+g; q+=1
@mebel
def d_stojak_zaslon():
    for s in (-1,1): rurka([(s*.86,.10,0),(s*.86,1.86,0)],.032,*mk('szary1'),n=6); b(s*.86-.045,s*.86+.045,.075,.14,-.28,.28,'szary1',.02,.012); [kolko(s*.86,z,.045) for z in (-.23,.23)]
    rurka([(-.90,1.86,0),(.90,1.86,0)],.032,*mk('szary1'),n=6); rurka([(-.86,.22,0),(.86,.22,0)],.026,*mk('szary1'),n=6)
    for a,c,k,y0 in ((-.78,-.29,'cegla',.30),(-.22,.24,'niebieski',.36),(.31,.78,'krem',.30)):
        n=6; w=(c-a)/n
        for i in range(n): t=.028 if i%2 else -.028; loft([(y0,pierscien(w*.62,.075,.03,1,a+(i+.5)*w,t)),(1.10,pierscien(w*.58,.062,.03,1,a+(i+.5)*w,t)),(1.80,pierscien(w*.55,.045,.025,1,a+(i+.5)*w*.94+.015,t*.6)),(1.91,pierscien(w*.5,.035,.02,1,a+(i+.5)*w*.94+.015,t*.4))],*mk(k),70)
# ================= ZAPLECZE BASENU =================
@mebel
def d_filtr_basen():
    cx,cz,X=-.25,.42,.56; q=.075
    beczka((cx,.30,cz),'y',.72,1.62,'niebieski',8,.34); [wal((cx,y,cz),'y',[(.735,-.05),(.735,.05)],'biel') for y in (.80,1.46)]
    for sx in (-1,1):
        for sz in (-1,1): rurka([(cx+sx*.36,.62,cz+sz*.36),(cx+sx*.46,.014,cz+sz*.46)],[.10,.07],*mk('szary3'),n=4)
    wal((cx,1.12,cz-.66),'-z',[(.24,0),(.24,.07),(.20,.10)],'szary1'); uchwyt(cx,1.12,cz-.755,.20,.022,'kolory',K['szary3'])
    rr([(cx,1.88,cz),(cx,2.16,cz),(X,2.16,cz),(X,.92,cz),(X,.92,-.83),(X,2.49,-.83)],q); rr([(cx+.45,.42,cz),(X,.42,cz),(X,.42,-1.13),(X,2.49,-1.13)],q); kol((cx,1.95,cz),'y',q); kol((X,.92,cz-.24),'z',q); kol((X,.42,cz-.24),'z',q)
    pion(X,-.83,0,q,'bordo',yp=2.2); pion(X,-1.13,0,q,'granat',yp=2.2); kolo((X,1.30,-1.13),'-x',.14,'bordo',.17); kol((X,1.30,-1.13),'y',q,g=.13); zegar_((X-.075,1.62,-.83),'-x',.12); kol((X,1.62,-.83),'y',.055,g=.12)
    b(X-.09,X+.09,0,.36,-.72,-.54,'beton',.03,.015,zw=.15); b(X-.05,X+.05,.46,.86,-.68,-.58,'szary1',.02)
@mebel
def d_dmuchawa():
    b(-.68,.68,0,.15,-.36,.38,'beton',.08,.03); kor(-.12,.40,[(-.16,.13),(-.28,.30),(-.28,.62),(-.14,.80),(.14,.80),(.28,.62),(.28,.30),(.16,.13)],'szalwia',.05)
    wal((-.10,.46,0),'-x',[(.10,0),(.10,.08),(.20,.10),(.20,.46),(.12,.54)],'szary1'); [wal((x,.46,0),'x',[(.218,-.03),(.218,.03)],'szary2') for x in (-.32,-.48)]; b(-.54,-.26,.13,.32,-.15,.15,'szary1',.03)
    wal((.14,.78,.02),'y',[(.08,0),(.08,.08),(.17,.12),(.17,.34),(.10,.42)],'krem'); rr([(.14,.36,-.22),(.14,.36,-.33),(.14,0,-.33)],.055); kol((.14,.36,-.29),'z',.055)
    zegar_((.14,.60,-.27),'-z',.105)
@mebel
def d_dozownik():
    R=[(0,.47,.47),(.03,.50,.50),(.16,.50,.50),(.16,.45,.45),(.06,.43,.43)]; loft([(y,pierscien(a,c,.09)) for y,a,c in R],*mk('szary3'),40)
    wal((-.10,.05,.03),'y',[(.32,0),(.345,.05),(.345,.74),(.24,.86)],'blekit'); wal((-.10,.50,.03),'y',[(.36,-.04),(.36,.04)],'biel'); wal((-.10,.90,.03),'y',[(.13,0),(.13,.05),(.09,.07),(.09,.30),(.06,.35)],'granat')
    b(.27,.45,.05,1.36,.12,.21,'szary1',.02); b(.24,.47,.74,1.02,-.10,.14,'musztarda',.05,.03); zegar_((.355,.88,-.095),'-z',.08); rr([(.18,.55,.03),(.36,.55,.03),(.36,.76,.03)],.028,'krem',6); rr([(.36,1.0,.05),(.36,1.29,.05),(.36,1.29,.49)],.028,'krem',6); wal((.36,1.29,.49),'-z',[(.07,0),(.07,.025)],'stal2')
@mebel
def d_beczki():
    [b(-.58,.58,0,.09,z-.07,z+.07,'drewno',.02,.01) for z in (-.48,0,.48)]; [b(x-.13,x+.13,.08,.125,-.59,.59,'drewno',.02,.01) for x in (-.45,-.15,.15,.45)]
    for x,z,k in ((-.29,-.29,'niebieski'),(.29,-.29,'biel'),(-.29,.29,'biel'),(.29,.29,'niebieski')):
        wal((x,.115,z),'y',[(.26,0),(.285,.05),(.285,.86),(.26,.90)],k); [wal((x,y,z),'y',[(.300,-.03),(.300,.03)],k) for y in (.43,.75)]; wal((x+.10,1.01,z-.06),'y',[(.05,0),(.045,.035)],'musztarda')
@mebel
def d_oczomyjka():
    b(-.17,.17,0,.07,-.15,.18,'szary3',.06,.02); b(-.075,.075,.05,.86,-.02,.12,'biel',.03,.012,zw=.15); b(-.03,.03,.60,.66,.10,.20,'biel',.01)
    loft([(y,pierscien(a,c,.09,1,0,-.02)) for y,a,c in ((.80,.10,.09),(.92,.24,.175),(.98,.25,.185),(.98,.205,.14),(.90,.12,.08))],*mk('niebieski'),50)
    for s in (-1,1): wal((s*.075,.89,-.02),'y',[(.022,0),(.022,.07),(.048,.09),(.044,.14)],'biel'); 
    rurka([(.235,.93,.02),(.27,1.02,-.02)],.018,'metal'); b(.20,.29,1.0,1.10,-.07,.02,'musztarda',.02)
@mebel
def d_filar(): loft([(y,pierscien(a,a,.07)) for y,a in ((0,.25),(.10,.25),(.16,.19),(1.24,.18),(1.38,.25),(1.48,.25))],'beton',None,38)
def zaslonka(x0,x1,z,y0,y1,k,n=4):
    w=(x1-x0)/n
    for i in range(n): t=.022 if i%2 else -.022; loft([(y0,pierscien(w*.62,.05,.022,1,x0+(i+.5)*w,z+t)),(y1-.12,pierscien(w*.56,.042,.02,1,x0+(i+.5)*w,z+t*.8)),(y1,pierscien(w*.52,.036,.018,1,x0+(i+.5)*w,z+t*.4))],*mk(k),70)
@mebel
def d_przebieralnia():
    for s in (-1,1): b(s*.43-.025,s*.43+.025,.14,1.96,-.45,.45,'drewno',.02,.012); [b(s*.43-.03,s*.43+.03,0,.16,z-.035,z+.035,'szary2',.015,.008) for z in (-.38,.38)]
    b(-.42,.42,.14,1.96,.395,.445,'drewno',.02,.012); rurka([(-.42,1.88,-.38),(.42,1.88,-.38)],.024,'metal'); b(-.41,.41,.38,.46,.08,.40,'biel',.03,.02); b(-.45,.45,1.93,2.0,-.45,-.39,'biel',.02,.012)
    b(-.26,.26,1.52,1.62,.36,.40,'biel',.015); [wal((x,1.57,.37),'-z',[(.022,0),(.022,.06),(.042,.07),(.036,.10)],'metal') for x in (-.14,.14)]; zaslonka(-.39,.12,-.38,.20,1.90,'niebieski')
@mebel
def d_lezaki_stos():
    for i in range(5):
        y=i*.19
        for s_ in (-1,1): b(-.975,.975,y+.10,y+.185,s_*.30-.04,s_*.30+.04,'drewno',.03,.015); [b(x-.045,x+.045,y if i else 0,y+.12,s_*.30-.035,s_*.30+.035,'drewno',.015,.008) for x in (-.76,.76)]
        b(-.93,.93,y+.11,y+.155,-.28,.28,'drewno',.02,.01)
    for y in (.93,1.10): [b(x-.30,x+.30,y,y+.175,-.30,.30,'niebieski',.08,.05,kat=70) for x in (-.62,0,.62)]
@mebel
def d_parasole():
    b(-.57,.57,0,.12,-.25,.25,'beton',.06,.025); [slup(x,z,.10,.685,'drewno',.035) for x in (-.52,.52) for z in (-.20,.20)]; [b(-.55,.55,.58,.66,z-.03,z+.03,'drewno',.015) for z in (-.215,.215)]; [b(x-.03,x+.03,.585,.655,-.21,.21,'drewno',.01) for x in (-.52,.52)]
    for x,z,k in ((-.36,-.06,'cegla'),(-.12,.07,'biel'),(.12,-.06,'cegla'),(.36,.07,'biel')):
        rurka([(x,.10,z),(x,1.56,z)],.026,'drewno',n=6); toczone([(.05,.50),(.115,.56),(.11,.84),(.085,.90),(.10,1.0),(.03,1.50)],*mk(k),8,x,z,kat=30); wal((x,.90,z),'y',[(.098,-.03),(.098,.03)],'krem' if k!='biel' else 'cegla'); wal((x,1.52,z),'y',[(.02,0),(.034,.03),(.015,.065)],'drewno',8,80)
@mebel
def d_skrzynki():
    for x0,m,k,kb in ((-.595,4,'cegla','szary3'),(.015,3,'niebieski','musztarda')):
        for j in range(m):
            y=j*.29; g=j==m-1
            if not g: b(x0,x0+.58,y,y+.285,-.39,.39,k,.05,.02)
            else:
                b(x0,x0+.58,y,y+.05,-.39,.39,k,.05,.015); [b(x0,x0+.58,y+.02,y+.285,s_*.37-.025,s_*.37+.025,k,.02,.012) for s_ in (-1,1)]; [b(x-.025,x+.025,y+.02,y+.285,-.38,.38,k,.02,.012) for x in (x0+.025,x0+.555)]
                for i in range(6): wal((x0+.17+i%2*.24,y+.04,-.24+i//2*.24),'y',[(.08,0),(.08,.20),(.032,.28),(.032,.35)],kb)
            [b(x0+.17,x0+.41,y+.15,y+.21,s_*.395-.01,s_*.395+.01,'szary3',.02,.006) for s_ in (-1,1)]
# ================= DACH =================
@mebel
def d_lezak(): # prosta rama i gruby materac; nogi leżącego w stronę -z
    a=.72; ca,sa=cos(a),sin(a); zb,yb=.24,.25; M=lambda p:(p[0],yb+p[2]*sa+p[1]*ca,zb+p[2]*ca-p[1]*sa)
    for s_ in (-1,1):
        kor(s_*.305-.035,s_*.305+.035,[(-.95,.21),(-.93,.29),(.66,.29),(.72,.21)],'drewno',.012); rurka([(s_*.29,.24,-.72),(s_*.315,0,-.80)],[.055,.040],'drewno',n=4); rurka([(s_*.29,.24,.52),(s_*.315,0,.60)],[.055,.040],'drewno',n=4)
        b(s_*.24-.03,s_*.24+.03,-.045,.02,.0,.80,'drewno',.012,mac=M); q=M((0,-.02,.52)); rurka([(s_*.24,q[1],q[2]),(s_*.27,.25,.63)],.026,'metal')
    b(-.28,.28,.215,.265,-.92,.30,'drewno',.02,.01); b(-.25,.25,-.03,.01,.02,.78,'drewno',.02,.01,mac=M)
    for z0,z1 in ((-.945,-.55),(-.555,-.15),(-.155,.26)): b(-.315,.315,.255,.385,z0,z1,'niebieski',.06,.04,kat=70)
    for z0,z1 in ((.035,.40),(.395,.80)): b(-.305,.305,.0,.13,z0,z1,'niebieski',.06,.04,mac=M,kat=70)
    b(-.24,.24,.10,.20,.52,.76,'biel',.06,.045,mac=M,kat=85)
def okr(P,k,x=0,z=0): m,c=mk(k); loft([(y,pierscien(a,a,a*.42,1,x,z)) for y,a in P],m,c,40)   # kwadrat o ściętych narożach z profilu [(y, połowa boku)…]
@mebel
def d_stolik_lez(): okr([(0,.16),(.04,.17),(.09,.06),(.33,.05),(.36,.10)],'beton'); okr([(.325,.175),(.345,.20),(.385,.20),(.40,.185)],'lastryko')
@mebel
def d_stol_dach(): okr([(0,.28),(.05,.29),(.13,.10),(.60,.075),(.66,.18)],'beton'); okr([(.635,.41),(.66,.45),(.705,.45),(.725,.43)],'lastryko')
@mebel
def d_lawka_dach():
    for s_ in (-1,1): kor(s_*.68-.09,s_*.68+.09,[(-.14,0),(-.185,.38),(.185,.38),(.14,0)],'beton',.02)
    for z in (-.132,0,.132): b(-1.0,1.0,.37,.45,z-.062,z+.062,'drewno',.03,.02)
@mebel
def d_natrysk_dach():
    b(-.30,.30,0,.09,-.21,.21,'lastryko',.07,.025); b(-.22,.22,.08,.105,-.17,.05,'stal2',.03,.01); kor(-.12,.12,[(.05,.07),(.075,2.16),(.10,2.22),(.17,2.22),(.20,2.14),(.20,.07)],'beton',.025)
    rr([(0,2.18,.13),(0,2.37,.13),(0,2.37,-.10),(0,2.22,-.10)],.028,'stal',7); wal((0,2.30,-.10),'-y',[(.03,0),(.115,.09),(.12,.12),(.09,.13)],'metal'); wal((0,1.12,.075),'-z',[(.05,0),(.05,.03),(.03,.04),(.03,.07)],'metal'); wal((0,1.12,.01),'-z',[(.06,0),(.05,.045)],'niebieski'); b(-.10,.10,1.36,1.40,-.04,.08,'biel',.02,.01)
@mebel
def d_brodzik(): # rant z lastryka, woda do kostek; wymiary i położenie jak w planie
    R=[(0,.84,1.29),(.05,.85,1.30),(.13,.80,1.25),(.16,.77,1.22),(.16,.66,1.11),(.03,.60,1.05)]; loft([(y,pierscien(a,c,.16)) for y,a,c in R],'lastryko',None,38,gora=False); loft([(y,pierscien(.655,1.105,.16)) for y in (.095,.105)],*mk('blekit'),30); [b(x-.10,x+.10,.10,.111,z-.012,z+.012,'biel',.01,.004) for x,z in ((-.28,-.6),(.22,-.15),(-.10,.42),(.30,.75))]
@mebel
def d_pergola(): # słupy .32 co 4,4 m w z=±2,95: miejsca z planu, nie zmieniać
    for i in range(5):
        for s_ in (-1,1): x=-8.8+i*4.4; loft([(y,pierscien(a,c,.055,1,x,s_*2.95)) for y,a,c in ((0,.20,.20),(.14,.20,.20),(.19,.16,.16),(2.36,.15,.15),(2.60,.25,.18),(2.63,.25,.18))],'beton',None,38)
    for s_ in (-1,1): plyta([(-9.3,2.74),(-9.12,2.60),(9.12,2.60),(9.3,2.74),(9.3,2.96),(-9.3,2.96)],-s_*2.95-.18,-s_*2.95+.18,'beton',None,.025)
    for i in range(17): x=-8.8+i*1.1; kor(x-.085,x+.085,[(-3.4,3.10),(-3.16,2.93),(3.16,2.93),(3.4,3.10),(3.4,3.2),(-3.4,3.2)],'beton',.02)
@mebel
def d_ratownik():
    Tn=lambda s_,y,t:(s_*(.375-.07*y/1.9),y,t*(.365-.13*y/1.9))
    for s_ in (-1,1):
        rurka([Tn(s_,.0,-1),Tn(s_,1.18,-1)],[.052,.045],*mk('biel'),n=4); rurka([Tn(s_,.0,1),Tn(s_,1.18,1),(s_*.29,1.86,.33)],[.052,.045,.036],*mk('biel'),n=4); a_,c_=Tn(s_,.55,-1),Tn(s_,.55,1); b(a_[0]-.025,a_[0]+.025,.52,.59,a_[2],c_[2],'biel',.01)
        b(s_*.325-.04,s_*.325+.04,1.42,1.48,-.29,.28,'drewno',.02,.012); rurka([Tn(s_,1.18,-1),(s_*.325,1.43,-.25)],[.040,.036],*mk('biel'),n=4)
    for y in (.27,.56,.85): p=Tn(1,y,-1); b(-p[0],p[0],y-.03,y+.03,p[2]-.05,p[2]+.03,'drewno',.015)
    b(-.36,.36,1.13,1.21,-.30,.28,'drewno',.05,.02); b(-.29,.29,1.20,1.27,-.27,.20,'niebieski',.06,.03,kat=70)
    for y in (1.40,1.66): z=.262+.075*(y-1.2)/.68; b(-.31,.31,y,y+.19,z-.045,z,'drewno',.012,.012)
@mebel
def d_bar_dach(): # moduł: końce lady równe, żeby stały jeden przy drugim; goście od -z
    b(-1.10,1.10,0,.13,-.16,.24,'szary3',.02,.004); kl(-1.10,1.10,.12,1.05,-.19,-.13,'drewno')
    for i in range(10): x=-1.10+i*.22; kor(x+.004,x+.216,[(-.17,.13),(-.225,.15),(-.225,1.02),(-.17,1.04)],'drewno',.03)
    dlugi(2.2,[(1.05,-.31),(1.10,-.31),(1.12,-.27),(1.12,.27),(1.10,.29),(1.05,.29),(1.03,.27),(1.03,-.27)],'listwa')
    [b(x-.03,x+.03,.12,1.05,-.15,.27,'drewno',.01,.005) for x in (-1.07,0,1.07)]; [b(-1.08,1.08,y,y+.06,-.15,.26,'drewno',.02,.012) for y in (.12,.56)]
    rurka([(-1.10,.22,-.275),(1.10,.22,-.275)],.030,'metal',n=8); [b(x-.03,x+.03,.19,.25,-.275,-.20,'metal',.012) for x in (-.77,.77)]
@mebel
def d_bar_regal():
    b(-1.08,1.08,0,.11,-.18,.22,'szary3',.02,.004); b(-1.10,1.10,.09,.84,-.23,.25,'drewno',.03,.02); b(-1.10,1.10,.82,.91,-.265,.25,'listwa',.03,.02)
    for i in range(4): x=-1.08+i*.54; plycina(x+.012,x+.528,.13,.80,-.23,'biel' if i in (1,2) else 'drewno',.026,.05); uchwyt(x+(.45 if i%2==0 else .09),.56,-.253,.20,.018,pion=True)
    kl(-1.08,1.08,.90,1.88,.20,.245,'drewno'); [b(x-.035,x+.035,.90,1.86,-.0,.24,'drewno',.012) for x in (-1.065,0,1.065)]; b(-1.10,1.10,1.83,1.90,-.03,.25,'drewno',.03,.02); b(-1.05,1.05,1.36,1.42,.0,.22,'drewno',.012)
    B=lambda x,y,k,h=.30:wal((x,y-.004,.10),'y',[(.055,0),(.06,.02),(.06,h*.55),(.024,h*.74),(.024,h)],k)
    for x,k in ((-.86,'butelka'),(-.66,'piasek'),(-.46,'granat'),(.30,'musztarda'),(.50,'butelka'),(.84,'granat')): B(x,1.42,k,.33)
    for x,k in ((-.84,'granat'),(-.62,'musztarda')): B(x,.91,k,.34)
    b(.22,.82,.90,.94,-.18,.14,'stal2',.05,.012); [wal((x,.935,-.02),'y',[(.05,0),(.065,.12),(.055,.12),(.04,.03)],'biel') for x in (.33,.52,.71)]; b(-.40,-.10,.90,1.12,-.10,.16,'biel',.05,.03); lampka((-.25,1.04,-.10),'-z',.035,'musztarda'); b(-.33,-.17,.92,.96,-.17,-.09,'szary3',.02)
@mebel
def d_hoker_dach():
    wal((0,0,0),'y',[(.20,0),(.20,.03),(.07,.07),(.04,.09),(.04,.66),(.10,.71)],'metal'); obrecz((0,.28,0),'y',.145,.02,'metal'); [rurka([(-.14*c_,.28,-.14*d_),(.14*c_,.28,.14*d_)],.016,'metal',n=5,kon=False) for c_,d_ in ((1,0),(0,1))]; okr([(.69,.15),(.72,.185),(.765,.185),(.79,.15)],'cegla')
@mebel
def d_krzeslo_dach():
    for s_ in (-1,1): rurka([(s_*.235,0,-.235),(s_*.215,.41,-.20)],[.034,.036],*mk('biel'),n=4); rurka([(s_*.235,0,.25),(s_*.215,.42,.16),(s_*.20,.80,.235)],[.034,.036,.030],*mk('biel'),n=4); b(s_*.215-.02,s_*.215+.02,.37,.42,-.20,.17,'biel',.01)
    for i in range(3): z=-.165+i*.135; b(-.245,.245,.405,.455,z-.06,z+.06,'drewno',.02,.012)
    for y in (.52,.67): z=.18+.2*(y-.42); b(-.225,.225,y,y+.12,z-.035,z+.012,'drewno',.012,.012)
@wisi
@mebel
def d_kolo_rat():
    n,m,R,r_=16,6,.27,.075; g=T((0,.35,-.005),'-z'); A=[g((cos(2*pi*(i+.5)/n)*(R+r_*cos(2*pi*j/m)),r_*.85*sin(2*pi*j/m),sin(2*pi*(i+.5)/n)*(R+r_*cos(2*pi*j/m)))) for i in range(n) for j in range(m)]
    for k,w in (('biel',lambda i:i%4!=1),('cegla',lambda i:i%4==1)): dodaj(A,[[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j] for i in range(n) if w(i) for j in range(m)],*mk(k)[:1],None,50,K[k])
    b(-.055,.055,.02,.69,.035,.075,'drewno',.015,.012); rurka([(0,.57,.05),(0,.52,-.01),(0,.53,-.09),(0,.58,-.10)],.02,'metal')
if __name__=='__main__': braki('D'); arkusz('D2')
