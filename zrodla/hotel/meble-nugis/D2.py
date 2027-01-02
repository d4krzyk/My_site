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
def kol(c,os,r,k='stal2',g=.05,n=8): g=max(g,.05); wal(c,os,[(r*1.1,-g*.95),(r*1.5,-g*.5),(r*1.5,g*.5),(r*1.1,g*.95)],k,8,35)   # para kołnierzy z szyjkami i szczeliną uszczelki
def pas(c,os,r,k,l=.10,n=8): wal(c,os,[(r-.004,-l/2-.006),(r+.010,-l/2),(r+.010,l/2),(r-.004,l/2+.006)],k,8,35)
def opaska(c,os,R,k='biel',w=.06): wal(c,os,[(R-.006,-w/2),(R+.012,-w/2+.005),(R+.012,w/2-.005),(R-.006,w/2)],k,8,45)   # jeden pas na zbiorniku
def krociec(c,os,r,l=.10,k='stal2'): wal(c,os,[(r*1.75,-.02),(r*1.7,.012),(r*1.15,.035),(r*1.1,l-.05),(r*1.5,l-.03),(r*1.5,l)],k,8,38)   # króciec: spoina na płaszczu, szyjka i kołnierz
def obrecz(c,os,R,r,k='metal',n=8,m=4,kat=60):
    mm,q=mk(k); g=T(c,os); A=[g((cos(2*pi*(i+.5)/n)*(R+r*cos(2*pi*j/m)),r*sin(2*pi*j/m),sin(2*pi*(i+.5)/n)*(R+r*cos(2*pi*j/m)))) for i in range(n) for j in range(m)]
    dodaj(A,[[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j] for i in range(n) for j in range(m)],mm,None,kat,q)
def kolo(c,os,R=.12,k='bordo',s=.10,r=.05):   # pokrętło: dławica z nakrętką, trzpień, kółko o ramionach opadających do piasty
    g=OSI[os]; e=V3(*g((0,1,0))); C=V3(*c); wal(c,os,[(r*1.02,0),(r*.86,s*.52),(r*1.12,s*.54),(r*1.12,s*.66),(r*.45,s*.76),(.016,s*.78),(.016,s+.004)],'stal2',8,35); obrecz(C+e*s,os,R-.018,.019,k); wal(C+e*(s-.018),os,[(.034,0),(.034,.026),(.018,.040),(0,.042)],k,6,35)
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
    F=lambda p:M((p[0],p[2],z-p[1])); loft([(-.006,O(0)),(.004,O(0))],'kolory',SZ,40,F); loft([(.0,O(s_)),(w*.6,O(s_)),(w,O(s_+w*.45))],m,c,32,F,False)
    if uch: xu=(x1-.045 if zaw=='l' else x0+.045); yy=yu or cy; dzwignia(xu,yy,z-w,ku,M,-1 if zaw=='l' else 1) if uch=='dzw' else klamk(xu,yy,z-w,ku,M)
def klamk(x,y,z,k=None,M=nic,l=.085):   # pionowy uchwyt szafki: dwie stopki i wygięta listwa
    m,c=mk(k or 'listwa'); [klocek(x-.010,x+.010,y+s*l*.68-.012,y+s*l*.68+.012,z-.026,z+.004,m,c,M) for s in (-1,1)]; deska([(-.011,-l),(.011,-l),(.018,-l*.45),(.018,l*.45),(.011,l),(-.011,l),(-.018,l*.45),(-.018,-l*.45)],.016,m,c,.005,lambda p:M((x+p[0],y+p[1],z-.030+p[2])))
def dzwignia(x,y,z,k=None,M=nic,s=1):   # klamka na szyldzie
    m,c=mk(k or 'stal'); deska([(-.020,-.055),(.020,-.055),(.024,0),(.020,.055),(-.020,.055),(-.024,0)],.012,m,c,.004,lambda p:M((x+p[0],y+p[1],z-.004+p[2]))); deska([(-.016,-.016),(.03,-.014),(.105,-.006),(.112,.006),(.10,.016),(-.012,.018)],.016,m,c,.005,lambda p:M((x+s*p[0],y+p[1]+.01,z-.036+p[2]))); klocek(x-.011,x+.011,y,y+.022,z-.034,z,m,c,M)
def kolko(x,z,r=.05,k='czern',g=.04):   # kółko w widełkach
    zz=z+r*.30; wal((x-g/2,r,zz),'x',[(r*.86,0),(r,g*.22),(r,g*.78),(r*.86,g)],k,8,40)
    fd(zz,.022,[(x-g/2-.020,r*.75),(x-g/2-.006,r*.75),(x-g/2-.006,r*2.05),(x+g/2+.006,r*2.05),(x+g/2+.006,r*.75),(x+g/2+.020,r*.75),(x+g/2+.020,r*2.4),(x-g/2-.020,r*2.4)],'stal2',0,mac=lambda p:(p[0],p[1],p[2]-(p[1]-r)/r*r*.2))
def recznik(x0,x1,y,h,z0,z1,k='biel'):   # tkanina złożona na pół: zaokrąglone zagięcie z przodu, z boku widać rowek między połówkami
    bd((x0+x1)/2,x1-x0,[(z0+.022,y),(z1-.01,y),(z1,y+h*.12),(z1,y+h*.44),(z0+.060,y+h*.50),(z1,y+h*.56),(z1-.004,y+h*.90),(z1-.02,y+h),(z0+.030,y+h),(z0+.004,y+h*.72),(z0,y+h*.40)],k,.004,60)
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
def skaluj(n0,sx=1,sy=1,sz=1,dx=0,dy=0,dz=0):   # przeskalowanie części dopisanych od indeksu n0
    for i in range(n0,len(CZ)): P,*r=CZ[i]; CZ[i]=(np.array([(p[0]*sx+dx,p[1]*sy+dy,p[2]*sz+dz) for p in P]),*r)
def noz4(px,pz,h,k,a=.05,kop=.03): m,c=mk(k); [noga2(sx*px,sz*pz,h,a,kop,m,c,'listwa' if k=='drewno' else m) for sx in (-1,1) for sz in (-1,1)]

# ================= WŁASNE MALUNKI (tek/mal_D2.py): kafel w metrach i układ na ściankach =================
import uvm; uvm.KAFEL.update({'d2-tarcza':.2,'d2-tarcza2':.2,'d2-zwoj-c':.36,'d2-zwoj-g':.36,'d2-zwoj-m':.36,'d2-zwoj-n':.36,'d2-zwoj-p':.24,'d2-pasy-n':.5,'d2-pasy-c':.5,'d2-drelich':.6,'d2-kafle':.6,'d2-woda':1.5,'d2-kartki':.6,'d2-wykroj':.68})
def nrm(P,f): n=sum((np.cross(P[f[a]]-P[f[0]],P[f[(a+1)%len(f)]]-P[f[0]]) for a in range(len(f))),np.zeros(3)); return n/max(1e-12,np.linalg.norm(n))
def rzuc(t,s,os='z',o=(0,0),i=-1,lustro=1): # malunek t na części i: płasko na ściankach prostopadłych do os, na bokach zawinięty; s: metry na kafel (albo para)
    P,F,_,_,kat,_=CZ[i]; P=np.asarray(P,float); a,b,c={'z':(0,1,2),'y':(0,2,1),'x':(2,1,0)}[os]; sa,sb=s if hasattr(s,'__len__') else (s,s); U=[]
    for f in F:
        n=np.abs(nrm(P,f)); k=int(np.argmax(n*[1.0,1.0,1.0]+np.eye(3)[c]*.05)); q=(a,b) if k==c else (c,b) if k==a else (a,c); U.append([((lustro*P[v][q[0]]-o[0])/sa,(P[v][q[1]]-o[1])/sb) for v in f])
    CZ[i]=(P,F,t,U,kat,None)
def krag(t,g,r,h0,h1,r1=None,kat=40): # okrągła tarcza z malunkiem: lico na h1, brzeg na h0; układ lokalny jak w zegar_
    V=[];U_=[]; n=8
    for i in range(n):
        a=pi/n+2*pi*i/n
        for q,h in ((r,h0),(r1 or r*.985,h1)): V.append(g((cos(a)*q,h,sin(a)*q))); w=.485*(1+(h1-h0)/r if h==h0 else 1); U_.append((.5-cos(a)*w,.5+sin(a)*w))
    F=[[i*2,i*2+1,((i+1)%n)*2+1,((i+1)%n)*2] for i in range(n)]+[[i*2 for i in range(n)],[i*2+1 for i in range(n)][::-1]]; dodaj(V,F,t,[[U_[v] for v in f] for f in F],kat,None)
_tz=[0]
def zegar_(c,os,r=.09,k='szary3',a=.8,tlo='biel',g=None,t=None):   # jak wyżej, tylko tarcza jest malowana ręcznie (bez cyfr)
    g=g or T(c,os); wal(None,None,[(r*1.10,-.012),(r*1.10,.006),(r*.98,.012),(r*.98,.040),(r*.90,.052),(r*.80,.050),(r*.77,.034)],k,8,35,g); krag(t or ('d2-tarcza' if a>0 else 'd2-tarcza2'),g,r*.80,.030,.037)
    kl(-r*.055,r*.055,.034,.044,-r*.16,r*.60,'cegla',lambda p:g((p[0]*cos(a)+p[2]*sin(a),p[1],-p[0]*sin(a)+p[2]*cos(a)))); wal(None,None,[(r*.13,.034),(r*.11,.050)],k,6,40,g)
def pasy_wzdluz(t,i=-1): P,F,_,_,kat,_=CZ[i]; CZ[i]=(P,F,t,None,kat,None)   # płótno w pasy: pas biegnie wzdłuż najdłuższego boku (układ robi uvm)
def zwiniety(x,y,z,R,l,t='d2-pasy-n',tz='d2-zwoj-p'): # zwinięty materac leżaka: pasy obiegają rulon, na czołach spirala
    P=[(R*.86,0),(R,.022),(R,l-.022),(R*.86,l)]; toczone(P,t,None,8,mac=T((x,y,z),'z'),kat=60); Q,F,_,_,kat,_=CZ.pop(); s=.5; U=[[((P[j+q][1]-.03)/s,(i+e)*2*pi*R/8/s) for q,e in ((0,0),(1,0),(1,1),(0,1))] for i in range(8) for j in range(3)]
    dodaj(Q,F,t,U+[[(.02+.1*cos(k),.1*sin(k)) for k in np.arange(8)*pi/4]]*2,kat,None)
    for os,z0 in (('-z',z+.012),('z',z+l-.012)): krag(tz,T((x,y,z0),os),R*.84,0,.018,kat=30)
def plask(P,f,s): # ścianka rzucona na płaszczyznę, w której leży: v w górę (albo w głąb)
    k=int(np.argmax(np.abs(nrm(P,f)))); a,b={0:(2,1),1:(0,2),2:(0,1)}[k]; return [(P[v][a]/s+.03,P[v][b]/s) for v in f]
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
        for x in ([-l/4,l/4] if l>2 else [0]): kol((x,.10,z),'x',.078); pas((x-.16*(1 if x>0 else -1),.10,z),'x',.08,k,.11)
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
        a=-l/2+i*l/n+(.004 if i==0 else 0); e=-l/2+(i+1)*l/n-(.004 if i==n-1 else 0); V=[(a,y,z) for y,z in Q]+[(e,y,z) for y,z in Q]; F=[]
        for j in range(4):
            q=(j+1)%4; C=np.mean([V[j],V[q],V[4+j],V[4+q]],0); nr=V3(0,(Q[j][0]+Q[q][0])/2-y0,(Q[j][1]+Q[q][1])/2); C=C+nr/np.linalg.norm(nr)*(.012 if j==0 and Q[0][0]==Q[1][0] else .026); V.append(tuple(C)); w=len(V)-1; F+=[[j,q,w],[q,4+q,w],[4+q,4+j,w],[4+j,j,w]]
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
    for z,r,k in ((-.13,.05,'czern'),(-.005,.042,'granat'),(.12,.05,'cegla')): wal((-l/2+.005,.014+r*.93,z),'x',[(r,0),(r,l-.010)],k,8,50)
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
        kl(-.92,.92,y+.055,y+.08,-.31,.31,'drewno'); materacyk(0,0,.915,.305,y+.075,y+.18,'piasek'); pasy_wzdluz('d2-drelich'); jasiek(-.70,.0,.17,.24,y+.175,.10,'biel',.04*(i-1)); koc(-.46,.90,y+.18,-.338,.318,('niebieski','szalwia','niebieski')[i],(.19,.14,.21)[i])
    for x in (.36,.66): rr([(x,0,-.40),(x,1.55,-.40),(x,1.60,-.345)],.018,'szary2',6)
    for y in (.27,.55,.83,1.11,1.39): rura4([(.36,y,-.40),(.66,y,-.40)],'szary2',.015)
@mebel
def d_stol_schron(): # cecha: składany kozioł z nóg na krzyż, spięty sworzniem
    for i in range(3): bl(ob(0,-.235+i*.235,.90,.114,.022),.70,.75)
    for x in (-.60,.60):
        kl(x-.035,x+.035,.67,.705,-.31,.31,'drewno')
        for s in (-1,1): bd(x+s*.022,.040,[(s*p,q) for p,q in ((-.335,0),(-.265,0),(-.20,.09),(.040,.34),(.225,.60),(.275,.665),(.272,.70),(.215,.70),(.185,.675),(-.028,.395),(-.265,.10))],'drewno',.006)
        wal((x-.067,.366,0),'x',[(.034,0),(.034,.134)],'listwa',8,40)
    fd(0,.034,[(-.60,.345),(-.60,.385),(-.40,.400),(.40,.400),(.60,.385),(.60,.345),(.40,.335),(-.40,.335)],'drewno',.006)
@mebel
def d_lawka_schron(): # cecha: nogi z jednej deski z wycięciem, przez które przechodzi rozpora na klin
    war(ob(0,0,.90,.155,.030,(.006,.006,0)),[(.392,.030),(.408,.004),(.438,0),(.45,.010)],'drewno',30)
    fd(-.118,.022,[(-.72,.400),(-.70,.355),(-.40,.375),(.40,.375),(.70,.355),(.72,.400)],'drewno',.005); fd(.118,.022,[(-.72,.400),(-.70,.355),(-.40,.375),(.40,.375),(.70,.355),(.72,.400)],'drewno',.005)
    for x in (-.60,.60): bd(x,.052,[(-.150,0),(-.075,0),(-.045,.075),(0,.105),(.045,.075),(.075,0),(.150,0),(.118,.20),(.108,.402),(-.108,.402),(-.118,.20)],'drewno',.008)
    fd(0,.034,[(-.715,.205),(-.715,.275),(-.45,.262),(.45,.262),(.715,.275),(.715,.205),(.45,.218),(-.45,.218)],'drewno',.006)
    for s in (-1,1): bd(s*.650,.030,[(-.045,.290),(-.052,.185),(.040,.185),(.055,.290)],'listwa',.004)
@mebel
def d_zbiornik_wody(): # cecha: zbiornik wtulony w dwie kołyski, dwa krany nad rynienką
    y,z=1.10,.03; beczka((-.72,y,z),'x',.375,1.44,'niebieski',e=.17); opaska((0,y,z),'x',.375,'biel',.07)
    for x in (-.42,.42): siodlo(x,y,z,.375,.10,'szary2',.06)
    kl(-.40,.40,.33,.40,z-.03,z+.03,'szary2')
    for x in (-.17,.17): rr([(x,.88,z-.20),(x,.88,z-.41),(x,.75,z-.41)],.026,'stal',8); fd(z-.36,.026,[(x-.055,.898),(x+.055,.898),(x+.048,.935),(x-.048,.935)],'bordo2',.006)
    war(ob(0,-.32,.34,.105,.03),[(.40,.045),(.44,.004),(.50,0),(.50,.014),(.45,.022)],'stal',35); kl(-.05,.05,.36,.42,-.25,.02,'szary2')
    wal((0,1.42,z),'y',[(.175,-.02),(.165,.030),(.195,.036),(.195,.066),(.15,.10),(0,.108)],'szary3',8,38); wal((0,1.52,z),'y',[(.026,0),(.026,.02),(.045,.035),(.035,.055)],'szary3',6)
def regal_stal(w,d,Y,ys,k='szary1'): # cecha: słupki z kątownika, półki z podwiniętym brzegiem, trójkątne węzłówki u góry
    for sx in (-1,1):
        for sz in (-1,1):
            X,Z=sx*(w/2-.004),sz*(d/2-.004); pd(Y/2,Y,[(X,Z),(X-sx*.062,Z),(X-sx*.062,Z-sz*.012),(X-sx*.012,Z-sz*.012),(X-sx*.012,Z-sz*.055),(X,Z-sz*.055)],k,0)
            y=ys[-1]; fd(sz*(d/2-.016),.018,[(sx*(w/2-.02),y-.14),(sx*(w/2-.02),y+.01),(sx*(w/2-.18),y+.01)],k,0)
    for y in ys: ciag(w-.0235,[(-d/2+.011,y),(-d/2+.011,y+.055),(d/2-.011,y+.055),(d/2-.011,y)],k)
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
    kl(-.37,.37,.84,1.79,.165,.187,'krem'); kl(-.36,.36,1.250,1.285,-.095,.175,'biel'); kl(-.36,.36,1.752,1.786,-.045,.17,'biel')
    L=lico((-.150,1.60),(-.040,1.785)); g=L(0,.5); loft([(q,[(x,y) for x,y in ((.36,-.105),(.36,.105),(-.36,.105),(-.36,-.105))]) for q in (-.022,.006)],*mk('biel'),30,g)
    [kl(-a,a,-.004,h,-b_,b_,'niebieski',g) for a,b_,h in ((.024,.075,.016),(.075,.024,.012))]
    butla(-.24,.843,.04,.080,.32,'niebieski'); butla(-.02,.843,.02,.095,.26,'piasek'); butla(.22,.843,.05,.075,.30,'granat'); butla(-.20,1.283,.05,.085,.24,'cegla2'); reczniki(.02,.30,1.283,2,-.08,.14,('biel',),.075)
@mebel
def d_parawan(): # cecha: płótno wiązane w fałdy między drążkami
    X=[(-.77,.14),(-.26,-.14),(.26,.14),(.77,-.14)]
    for a,z in X: wal((a,0,z),'y',[(.052,0),(.046,.018),(.024,.032),(.022,1.74),(.034,1.755),(.030,1.785),(.012,1.80)],'stal',8,45)
    for (a,c),(d,e) in zip(X,X[1:]):
        u=V3(d-a,e-c); L=np.linalg.norm(u); u/=L; q=(a+d)/2,(c+e)/2; M=lambda p,u=u,q=q:(q[0]+p[0]*u[0]-p[2]*u[1],p[1],q[1]+p[0]*u[1]+p[2]*u[0]); W2=L/2-.045
        for y in (.345,1.615):
            for s in (-1,1): rurka([M((s*L/2,y,0)),M((s*(W2*.95-.02),y,0))],.011,'metal',n=6)
        n=8; fa=lambda y,am,k,g:[(-W2*k+2*W2*k*i/n,y,(am if i%2 else -am)-g) for i in range(n+1)]+[(W2*k-2*W2*k*i/n,y,(am if (n-i)%2 else -am)+g) for i in range(n+1)]
        lo([fa(.275,.024,.99,.004),fa(.345,.010,.95,.016),fa(.42,.026,.985,.004),fa(1.54,.026,.985,.004),fa(1.615,.010,.95,.016),fa(1.685,.024,.99,.004)],'biel',60,M)
@mebel
def d_toaleta_sucha(): # cecha: skrzynka rozszerzająca się ku górze, uszy do niesienia
    war(ob(0,0,.215,.235,.05),[(0,.018),(.036,.012)],'szary3'); lo([[(x,y,z) for x,z in O] for y,O in ((.03,ob(0,0,.215,.235,.05)),(.20,ob(0,-.01,.232,.250,.05)),(.34,ob(0,-.012,.245,.258,.05)),(.365,ob(0,-.012,.235,.248,.05)))],'niebieski',35)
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
    kl(x+.0,x+.010,y0+.03,.765,-.092,-.066,'czern'); kl(x-.024,x+.024,.795,.868,.034,.058,k)   # wieszak wszyty w kołnierz, wchodzi na hak
@wisi
@mebel
def d_wieszak(): # cecha: deska z falistym dolnym brzegiem, na skrajnych hakach dwa okrycia
    fd(.135,.030,[(-.60,.835),(-.57,.815),(-.50,.815),(-.43,.835),(-.24,.835),(-.14,.810),(.14,.810),(.24,.835),(.43,.835),(.50,.815),(.57,.815),(.60,.835),(.60,.925),(.57,.95),(-.57,.95),(-.60,.925)],'drewno',.008)
    for x in (-.40,0,.40): hak(x,.885,.118)
    plaszcz(-.40,'musztarda',0); plaszcz(.40,'niebieski',.10)
@mebel
def d_natrysk(): # cecha: zasłona zebrana z lewej na wygiętym drążku, deszczownica na łuku rury
    k='porcelana'; war(ob(0,0,.45,.45,.045),[(0,.02),(.03,.004),(.115,0),(.145,.012),(.145,.060),(.075,.095),(.065,.30)],k,38); wal((0,.062,0),'y',[(.055,0),(.050,.012),(0,.012)],'stal2',8,30)
    fd(.428,.044,[(-.45,.135),(.45,.135),(.45,2.0),(.42,2.03),(-.42,2.03),(-.45,2.0)],'blekit',.008); rzuc('d2-kafle',.6,'z',(.45,.135)); bd(-.428,.044,[(-.38,.135),(.41,.135),(.41,2.03),(-.34,2.03),(-.38,1.99)],'blekit',.008); rzuc('d2-kafle',.6,'x',(-.44,.135))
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
    rurka([(-.065,.822,0),(-.058,.862,0),(.058,.862,0),(.065,.822,0)],.014,'metal',None,6); fd(-.215,.090,[(-.070,.045),(.070,.045),(.060,.070),(-.060,.070)],'szary3',.010); kl(-.05,.05,.655,.725,.215,.241,'stal2')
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
    kl(-.55,.55,.88,.96,.060,.12,'szary1')
@mebel
def d_went_korba(): # cecha: ślimak wentylatora z długą korbą, wyciągnięty w jeden odlew ze stopą
    y=.92; war(ob(0,.02,.25,.28,.06),[(0,.0),(.035,0),(.075,.06),(.16,.130),(.62,.150),(.70,.11)],'szary1',38)
    wal((0,y,.17),'-z',[(.22,0),(.30,.02),(.335,.07),(.335,.22),(.30,.27),(.16,.30),(.13,.36),(.10,.40)],'szalwia',8,38); rr([(-.50,y,0),(.50,y,0)],.07); [kol((x,y,0),'x',.07) for x in (-.44,.44)]
    manometr((0,y+.28,0),'y','-z',.095,.09,k='szary3')
    fd(-.222,.034,[(-.045,y+.040),(-.045,y-.03),(.135,y-.185),(.168,y-.185),(.168,y-.150),(.028,y+.030)],'stal2',.006); wal((.152,y-.168,-.225),'-z',[(.018,0),(.030,.020),(.036,.055),(.028,.092),(0,.100)],'musztarda',8,60)
@mebel
def d_przylacze(): # cecha: szafka z pochylonym pulpitem na rozkraczonych nogach, dwa zegary jak oczy
    for y,x,k in ((1.25,-.54,'bordo'),(.55,-.84,'granat')):
        rr([(1.085,y,0),(x,y,0),(x,2.49,0)],.09); wal((1.10,y,0),'-x',[(.17,0),(.165,.022),(.12,.035),(.11,.07)],'stal2',8,38); pas((.92,y,0),'x',.09,k,.12); pion(x,0,0,.09,k)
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
    for x,k in ((-.45,'bordo'),(-.13,'granat')): rr([(x,.60,0),(x,.012,0)],.06); pas((x,.32,0),'y',.06,k); wal((x,0,0),'y',[(.10,0),(.095,.022),(.068,.035)],'stal2',8,38)
    manometr((-.86,Y[0]+R*.9,0),'y','-z',.095,.10)
@mebel
def d_pompa(): # cecha: muszla pompy z szyjką w górę i żebrowany silnik na jednej ramie, sprzęgło pod żółtą osłoną
    y=.46; war(ob(0,0,.63,.28,.06),[(0,0),(.09,.006),(.12,.03)],'beton',35); [bd(s*.0+.06,1.02,[(z-.045,.115),(z-.045,.175),(z+.045,.175),(z+.045,.115)],'szary3',.006) for z in (-.15,.15) for s in (1,)]
    wal((-.40,y,0),'x',[(.09,0),(.13,.02),(.22,.05),(.255,.10),(.255,.24),(.22,.29),(.13,.32),(.10,.35),(.10,.44)],'niebieski',8,45); bd(-.24,.18,[(-.19,.165),(-.19,.195),(-.10,.24),(-.08,.34),(.08,.34),(.10,.24),(.19,.195),(.19,.165)],'niebieski',.008)
    loft([(q,pierscien(w,w,w*.42,1,-.20,0)) for q,w in ((.56,.100),(.70,.085),(.75,.078))],*mk('niebieski'),45); kol((-.20,.775,0),'y',.062)
    bd(.085,.13,[(-.15,.17),(-.15,.50),(-.085,.622),(.085,.622),(.15,.50),(.15,.17),(.125,.17),(.125,.49),(.075,.58),(-.075,.58),(-.125,.49),(-.125,.17)],'musztarda',.004); wal((-.02,y,0),'x',[(.045,0),(.045,.22)],'stal2',8,40)
    wal((.15,y,0),'x',[(.10,0),(.185,.02)]+zebrak(.20,.03,.30,4)+[(.185,.32),(.185,.40),(.09,.43)],'szary1',8,40); bd(.34,.24,[(-.19,.165),(-.19,.20),(-.12,.33),(.12,.33),(.19,.20),(.19,.165)],'szary1',.008); skrzynka_za(.27,.43,.62,.72,-.085,.085,'szary1')
    rr([(-.50,2.49,0),(-.50,y,0),(-.36,y,0)],.06); rr([(-.20,.76,0),(-.20,2.49,0)],.06); pion(-.50,0,0,.06,'granat'); pion(-.20,0,0,.06,'bordo'); zawor((-.20,1.32,0),'y','-z',.063,'bordo',.13)
def rozdz(podl): # cecha: dwa kolektory jak organy, na wspólnych widełkowych podporach
    y=.95
    for x0,x1,xg,X,k in ((-1.28,.46,.35,(-1.08,-.72,-.36),'granat'),(.54,1.28,.65,(.90,1.13),'bordo')):
        beczka((x0,y,0),'x',.155,x1-x0,'cegla2',e=.08); opaska(((-.54 if k=='granat' else 1.015),y,0),'x',.155,'biel',.06)
        for x in X: rr([(x,y+.10,0),(x,3.32,0)],.06); pas((x,2.6,0),'y',.06,k,.12)
        if podl: rr([(xg,y-.08,0),(xg,.012,0)],.07); wal((xg,0,0),'y',[(.115,0),(.11,.022),(.078,.036)],'stal2',8,38); zawor((xg,.48,0),'y','-z',.072,k,.12,.19)
        else: rr([(xg,y+.08,0),(xg,2.55,0),(xg,2.55,-.25)],.07); kol((xg,2.55,-.20),'z',.07); zawor((xg,1.45,0),'y','-z',.072,k,.12,.19); pas((xg,2.1,0),'y',.07,k,.12)
    for x in (-1.13,.10,1.15): R=.155; bd(x,.085,[(-.15,0),(-.15,.03),(-.05,.10),(-.045,y-.32),(-.135,y-R*.65),(-.125,y-R*.52),(-.115,y-R*.55),(-R*.383,y-R*.90),(R*.383,y-R*.90),(.115,y-R*.55),(.125,y-R*.52),(.135,y-R*.65),(.045,y-.32),(.05,.10),(.15,.03),(.15,0)],'szary1',.008)
    kl(-1.13,1.15,.60,.67,-.030,.030,'szary1'); manometr((-.08,y+.13,0),'y','-z',.10,.10)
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
    D=lico((-.165,.12),(-.225,.80))
    for s in (-1,1): drzwi(min(s*.006,s*.41),max(s*.006,s*.41),-.31,.31,0,'krem','r' if s>0 else 'l','listwa',yu=.08,g=lambda p,f=D(0,.5):f((p[0],-p[2],p[1])))
@mebel
def d_hydrofor(): # cecha: pękaty, wysoki zbiornik na czterech odlanych łapach, wielki zegar na brzuchu
    m,c=mk('niebieski'); toczone([(.14,.24),(.30,.29),(.41,.42),(.445,.62),(.445,1.62),(.41,1.86),(.29,2.02),(.13,2.09)],m,c,8,kat=45); opaska((0,.80,0),'y',.445); wal((0,2.075,0),'y',[(.14,0),(.14,.03),(.075,.04),(.075,.075),(0,.085)],'szary3',8,38)
    for i in range(4): lapa(0,0,pi/4+i*pi/2,.36,.36,.36,w=.12)
    for s,k in ((-1,'granat'),(1,'bordo')): x,z=s*.535,s*.15; rr([(x,2.49,z),(x,.55,z),(s*.25,.55,z*.8)],.055); pion(x,z,0,.055,k)
    zawor((-.535,1.20,-.15),'y','-z',.058,'bordo',.12); zegar_((0,1.36,-.405),'-z',.15)
@mebel
def d_wodomierz(): # cecha: niebieski korpus jak kowadło z zegarem patrzącym skośnie w górę
    y,z=.75,-.13; rr([(.785,y,z),(-.56,y,z),(-.56,2.49,z)],.07); wal((.80,y,z),'-x',[(.14,0),(.135,.022),(.095,.035),(.085,.06)],'stal2',8,38); pion(-.56,z,0,.07,'granat',yp=2.1)
    bd(-.09,.36,[(z-.13,.56),(z-.185,.62),(z-.205,.72),(z-.205,.80),(z-.02,1.07),(z+.05,1.09),(z+.12,1.04),(z+.185,.90),(z+.185,.66),(z+.13,.56)],'niebieski',.030); [kol((x,y,z),'x',.085,g=.05) for x in (-.31,.13)]
    zegar_(None,None,.145,g=lico((z-.205,.80),(z-.02,1.07))(-.09,.5)); zawor((.46,y,z),'x','-z',.073,'bordo',.13,.19)
    bd(-.09,.16,[(z-.17,0),(z-.17,.035),(z-.06,.09),(z-.055,.46),(z-.12,.58),(z+.12,.58),(z+.055,.46),(z+.06,.09),(z+.17,.035),(z+.17,0)],'szary1',.008)
def drabinka(M,h,yl,n=5): # układ: ściana zbiornika w z=0, drabinka w stronę -z, poręcze przechodzą na dach
    m,c=mk('stal')
    for s in (-1,1): rurka([M(p) for p in ((s*.20,0,-.15),(s*.20,h-.07,-.15),(s*.20,h,-.08),(s*.20,h,.13),(s*.20,h-.07,.20),(s*.20,yl-.02,.20))],.022,m,c,6); rurka([M((s*.20,yl-.45,-.15)),M((s*.20,yl-.45,.06))],.018,m,c,6,False)
    for i in range(n): y=.24+i*(yl-.45)/(n-1); rurka([M((-.20,y,-.15)),M((.20,y,-.15))],.017,m,c,6,False)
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
    for x in (-.55,.50): bd(x,.045,[(-.565,.146),(-.565,1.905),(-.535,1.98),(-.370,2.215),(-.325,2.245),(.405,2.245),(.462,2.212),(.566,2.088),(.585,2.035),(.585,.146)],'szary1',.008)
    fd(-.552,.030,[(-1.42,.30),(-.66,.30),(-.63,.34),(-.63,1.82),(-.66,1.86),(-1.42,1.86),(-1.45,1.82),(-1.45,.34)],'szary1',.012)
    for i in range(5): bd(-1.04,.66,[(-.560,.44+i*.27),(-.600,.42+i*.27),(-.600,.44+i*.27),(-.560,.60+i*.27)],'szary2',0)
    drzwi(-.49,.44,.26,1.88,-.55,'biel','l','listwa',w=.028,yu=.98); wal((-.025,1.36,-.575),'-z',[(.27,-.004),(.26,.018),(.21,.026),(.20,.010)],'stal2',8,38); wal((-.025,1.36,-.575),'-z',[(.205,-.004),(.20,.013),(0,.016)],'szklo',8,60)
    drzwi(.56,1.45,.26,1.88,-.55,'biel','r','listwa',w=.028,yu=.98); zegar_((1.005,1.40,-.575),'-z',.18)
    loft([(y,pierscien(w,d,.015,1)) for y,w,d in ((2.20,.33,.30),(2.42,.33,.30))]+[(2.421,pierscien(.36,.33,.015)),(2.52,pierscien(.36,.33,.015))],*mk('szary1'),35)
@mebel
def d_pion_rury(): # cecha: rury w jednym ceowniku, obok zamykany kanał kablowy
    for x,r_,k in ((-.80,.085,'bordo'),(-.45,.085,'granat'),(-.10,.07,'bordo'),(.22,.07,'granat')):
        rr([(x,.012,.02),(x,3.32,.02)],r_); pas((x,2.45,.02),'y',r_,k,.14); wal((x,0,.02),'y',[(r_*1.5,0),(r_*1.46,.022),(r_*1.05,.036)],'stal2',8,38)
    for x in (-.80,-.10): zawor((x,1.30,.02),'y','-z',.080,'bordo',.13,.17)
    bd(.72,.40,[(-.085,0),(-.085,3.32),(.15,3.32),(.15,0)],'szary1',.010); drzwi(.55,.89,1.05,1.95,-.085,'krem','r','listwa',w=.018)
    for y in (.55,1.80,2.95): bd(-.02,1.98,[(.090,y-.045),(.090,y+.045),(.215,y+.045),(.215,y+.030),(.135,y+.030),(.135,y-.030),(.215,y-.030),(.215,y-.045)],'szary2',0); [wal((x,y,.02),'y',[(r_-.004,-.030),(r_+.013,-.026),(r_+.013,.026),(r_-.004,.030)],'stal2',8,45) for x,r_ in ((-.80,.085),(-.45,.085),(-.10,.07),(.22,.07))]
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
    x=-.03; wal((x,.35,-.090),'-z',[(.235,-.004),(.230,.014),(.205,.018),(.200,.006)],'biel',8,38); wal((x,.35,-.090),'-z',[(.203,-.004),(.20,.010)],'szary3',8,40); obrecz((x,.35,-.108),'-z',.140,.034,'krem',8,6); wal((x,.35,-.094),'-z',[(.075,0),(.060,.024),(0,.030)],'stal2',8,40)
# ================= WARSZTAT =================
@mebel
def d_szafka_bhp(): # cecha: skośny daszek, na nim odłożony kask
    war(ob(0,.02,.36,.14,.02),[(0,.006),(.10,0)],'szary3'); bd(0,.80,[(-.155,.08),(-.155,1.46),(-.14,1.50),(.03,1.60),(.175,1.60),(.175,.08)],'krem',.014)
    for s in (-1,1): x0,x1=sorted((s*.006,s*.375)); drzwi(x0,x1,.14,1.44,-.155,'niebieski','l' if s<0 else 'r','biel',yu=.80); szyba(s*.19-.10,s*.19+.10,1.02,1.34,-.174)
    m,c=mk('musztarda'); K0=lambda o,z=0:[(x+.0,q+.055+z) for x,q in odsun(obrys(.135,.115,.065,luk=(.01,.0,.004)),o)]; loft([(1.585,K0(-.012)),(1.605,K0(-.016)),(1.617,K0(0)),(1.69,K0(.012)),(1.755,K0(.045)),(1.785,K0(.085))],m,c,55); war(ob(0,-.085,.075,.05,.03),[(1.588,.004),(1.602,0)],'musztarda')
@mebel
def d_mata(): # cecha: gumowa mata z rantem i pięcioma podłużnymi żłobkami
    war(ob(0,0,2.0,.50,.05),[(0,.0),(.008,0),(.017,.010)],'szary3',30)
    for i in range(5): war(ob(0,-.36+i*.18,1.88,.055,.03),[(.010,0),(.020,0),(.0225,.008)],'szary2',30)
@mebel
def d_stol_warszt(): # cecha: gruby blat na masywnych nogach, pod nim szafka z trzema szufladami, na rogu imadło
    bl(ob(0,0,.80,.35,.06,(.0,0,0)),.80,.90); D=[(.18,.70,.12+i*.225,.12+i*.225+.205) for i in range(3)]; skrzynia(.15,.73,.09,.815,-.29,.30,D,*mk('niebieski')); [szuflada(*q,-.29,*mk('krem'),'pol') for q in D]; war(ob(.44,.01,.25,.26,.02),[(0,.0),(.10,0)],'szary3')
    for z in (-1,1): noga2(-.73,z*.30,.815,.095,.03)
    fd(.255,.035,[(-.68,.815),(-.68,.66),(-.40,.70),(-.05,.70),(.17,.66),(.17,.815)],'drewno',.006); bl(ob(-.265,0,.435,.255,.03),.17,.21)
    x,y=-.50,.895 # imadło: odlew ze szczęką stałą i ruchomą
    bd(x,.17,[(-.03,y),(-.03,y+.045),(-.055,y+.075),(-.055,y+.165),(.035,y+.165),(.075,y+.13),(.09,y+.06),(.14,y+.045),(.14,y)],'granat',.010); bd(x,.17,[(-.175,y+.045),(-.175,y+.125),(-.14,y+.165),(-.090,y+.165),(-.090,y+.045)],'granat',.010); kl(x-.04,x+.04,y+.052,y+.105,-.12,.0,'stal2')
    wal((x,y+.085,-.165),'-z',[(.020,0),(.020,.055),(.030,.060),(.030,.090),(0,.095)],'stal2',8,40); wal((x-.10,y+.085,-.238),'x',[(.012,0),(.012,.20)],'stal',6,40)
@wisi
@mebel
def d_tablica_narz(): # cecha: cztery narzędzia o wyraźnych sylwetkach na drewnianej tablicy
    fd(.022,.036,[(-.79,.02),(.79,.02),(.79,.88),(-.79,.88)],'piasek2',.004); [fd(.014,.064,[(-.80,y-.004+(.008 if y else 0)),(.80,y-.004+(.008 if y else 0)),(.80,y+.07),(-.80,y+.07)],'drewno',.010) for y in (0,.83)]
    N=lambda P,k,z=-.012,g=.040,f=.006:fd(z,g,P,k,f)
    N([(-.60,.12),(-.52,.12),(-.515,.16),(-.535,.36),(-.53,.60),(-.59,.60),(-.585,.36),(-.605,.16)],'drewno'); N([(-.72,.61),(-.66,.585),(-.60,.60),(-.52,.60),(-.50,.585),(-.42,.585),(-.42,.70),(-.50,.70),(-.52,.68),(-.60,.68),(-.70,.655)],'stal3',-.014,.056,.010)
    N([(-.275,.20),(-.245,.175),(-.215,.20),(-.215,.55),(-.165,.60),(-.150,.70),(-.175,.77),(-.205,.775),(-.205,.69),(-.245,.665),(-.285,.69),(-.285,.775),(-.315,.77),(-.340,.70),(-.325,.60),(-.275,.55)],'stal')
    N([(.045,.36),(.075,.36),(.070,.70),(.060,.75),(.050,.70)],'stal',-.010,.030,.004); N([(.025,.13),(.095,.13),(.110,.18),(.100,.32),(.080,.385),(.040,.385),(.020,.32),(.010,.18)],'cegla',-.014,.052,.014)
    N([(.22,.43),(.56,.50),(.56,.62),(.22,.49)],'stal',-.006,.022,.003); N([(.52,.44),(.66,.40),(.74,.46),(.75,.62),(.68,.71),(.56,.70),(.52,.66)],'drewno',-.014,.046,.012); N([(.600,.49),(.655,.475),(.680,.53),(.665,.61),(.620,.615)],'piasek2',-.0365,.008,0)
    bd(.46,.46,[(.010,.08),(-.070,.09),(-.090,.21),(-.078,.21),(-.062,.105),(.010,.105)],'niebieski',.004)
@mebel
def d_wiertarka(): # cecha: głowica wychylona do przodu jak dziób, gruby słup, trójramienne koło
    war(ob(0,0,.25,.33,.07),[(0,.004),(.06,0),(.095,.03)],'szary3'); wal((0,.08,.17),'y',[(.115,0),(.105,.035),(.060,.06),(.060,1.20)],'stal2',8,45)
    bl(ob(0,-.11,.20,.20,.05),.80,.875,'szary1'); bd(0,.17,[(.27,.76),(.27,.90),(.06,.90),(.04,.86),(-.02,.805),(-.02,.795),(.06,.76)],'szalwia',.012)
    bd(0,.27,[(-.27,1.27),(-.285,1.32),(-.27,1.46),(-.20,1.58),(-.12,1.66),(.24,1.66),(.31,1.58),(.31,1.30),(.24,1.19),(.08,1.19),(.03,1.24),(-.05,1.27)],'szalwia',.028)
    wal((0,1.285,-.155),'-y',[(.080,0),(.076,.10),(.052,.125),(.044,.18),(.022,.20),(.016,.215),(.014,.33),(0,.36)],'stal2',8,40)
    wal((.125,1.38,0),'x',[(.050,0),(.050,.045),(.030,.06),(.030,.085),(0,.090)],'stal2',8,40)
    for i in range(3): a=2*pi*i/3+.5; q=(.190,1.38+cos(a)*.17,sin(a)*.17); rurka([(.190,1.38,0),q],.013,'metal',None,6); wal((q[0]-.025,q[1],q[2]),'x',[(.024,0),(.032,.012),(.030,.045),(0,.050)],'musztarda',6,50)
@mebel
def d_stol_rob(): # cecha: krawiecki stół roboczy z półką wpuszczoną między nogi
    m,c=mk('biel'); rama(.90,.42,.69,.80,.095,.032,.035,None,.035,m,c,m); bl(ob(0,0,1.0,.50,.09,(.01,.01,.01)),.79,.88); bl(ob(0,0,.870,.375,.02),.20,.245)
@mebel
def d_taboret(): # cecha: siedzisko z wciętą krawędzią, nogi wychodzą na zewnątrz
    rama(.135,.135,.345,.42,.048,.022,.018,None,.036); O=obrys(.172,.172,.055,luk=(-.008,-.008,-.008)); m,c=mk('drewno'); warstwy(O,[(.412,.030),(.432,.004),(.462,0),(.478,.012)],m,c,30)
    for s in (-1,1): kl(s*.122-.010,s*.122+.010,.185,.212,-.115,.115,'drewno')
    kl(-.125,.125,.19,.217,-.010,.010,'drewno')
@mebel
def d_stojak_pretow(): # cecha: dwa słupy z wygiętymi do góry ramionami, na nich pręty od grubych do cienkich
    for x in (-.70,.70):
        bd(x,.08,[(-.225,0),(-.225,.035),(.05,.075),(.10,.12),(.115,1.78),(.13,1.80),(.19,1.80),(.205,1.78),(.205,0)],'niebieski',.010)
        for y in (.44,.88,1.32): bd(x,.070,[(.12,y-.085),(-.17,y+.015),(-.205,y+.05),(-.215,y+.13),(-.190,y+.135),(-.165,y+.06),(.12,y+.005)],'niebieski',.006)
    fd(.155,.05,[(-.70,1.60),(.70,1.60),(.70,1.69),(.45,1.675),(-.45,1.675),(-.70,1.69)],'niebieski',.006)
    G=lambda y,z:y+.005+(.12-z)*.19*0+((.12-z)/.285*.055)
    for y,L in ((None,((.070,-.10,'krem'),(.070,.035,'krem'))),(.44,((.055,-.08,'stal'),(.055,.04,'stal'))),(.88,((.048,-.09,'cegla'),(.048,.015,'cegla'))),(1.32,((.034,-.11,'stal2'),(.034,-.035,'stal2'),(.034,.04,'stal2')))):
        for i,(r_,z,k) in enumerate(L):
            yy=(G(y,z)+r_*.95) if y else ((.035+(z+.225)*.1455)+r_*.94); d=.03*(i%2); wal((-.97+d,yy,z),'x',[(r_*.94,0),(r_,.008),(r_,1.902),(r_*.94,1.91)],k,8,50)
# ================= SZATNIE, ŁAZIENKI, STOŁÓWKA PERSONELU =================
@mebel
def d_szafki(): # cecha: trzy wąskie szafki pod jednym skośnym dachem, na którym nic nie da się postawić
    war(ob(0,.015,.555,.215,.02),[(0,.0),(.12,0)],'szary3'); bd(0,1.20,[(-.22,.10),(-.235,.13),(-.235,1.62),(-.21,1.66),(.10,1.81),(.25,1.81),(.25,.10)],'krem',.016)
    for i in range(3):
        x=-.575+i*.3875; drzwi(x,x+.375,.16,1.58,-.235,'niebieski','l','biel',yu=.90)
        for y in (1.33,1.42): fd(-.255,.012,[(x+.09,y),(x+.285,y),(x+.27,y+.045),(x+.105,y+.045)],'granat',0)
@mebel
def d_lawka_szatnia(): # cecha: dwie deski na giętych stalowych kabłąkach
    for s in (-1,1): bl(ob(0,s*.092,.80,.083,.03),.395,.45)
    for x in (-.58,.58): bd(x,.060,[(-.165,0),(-.120,0),(-.085,.345),(-.065,.365),(.065,.365),(.085,.345),(.120,0),(.165,0),(.128,.375),(.095,.402),(-.095,.402),(-.128,.375)],'szary1',.006)
    fd(0,.030,[(-.58,.330),(.58,.330),(.58,.385),(-.58,.385)],'szary1',.004)
@mebel
def d_kabina_wc(): # cecha: ścianki na nóżkach, uchylone drzwi z zaokrąglonym wycięciem u góry
    for s in (-1,1):
        bd(s*.430,.046,[(-.61,.17),(.64,.17),(.64,1.94),(-.61,1.94)],'blekit',.008); [wal((s*.430,0,z),'y',[(.045,0),(.040,.016),(.020,.028),(.020,.185)],'stal2',8,38) for z in (-.52,.56)]
        fd(-.625,.046,[(s*.332,.17),(s*.453,.17),(s*.453,1.94),(s*.332,1.94)],'blekit',.008)
    fd(-.625,.062,[(-.455,1.925),(.455,1.925),(.455,2.0),(-.455,2.0)],'krem',.010)
    a=.42; M=lambda p:(-.335+(p[0]+.335)*cos(a)-(p[2]+.622)*sin(a),p[1],-.622+(p[0]+.335)*sin(a)+(p[2]+.622)*cos(a)); m,c=mk('niebieski'); deska([(-.350,.20),(.315,.20),(.315,1.80),(.24,1.88),(-.350,1.88)],.036,m,c,.008,lambda p:M((p[0],p[1],-.622+p[2])))
    toczone([(.026,-.004),(.026,.006),(.014,.010),(.014,.026),(.030,.036),(.026,.056),(0,.060)],*mk('biel'),8,mac=lambda p:M((.245+p[0],1.02+p[2],-.640-p[1])),kat=45)
    wstaw('w_wc',0,0,.315); wal((-.410,.74,.02),'x',[(.045,0),(.040,.016),(.018,.022),(.018,.035),(.058,.036),(.058,.13),(0,.132)],'biel',8,45); fd(.632,.030,[(-.44,.60),(.44,.60),(.44,.70),(-.44,.70)],'blekit',.006)
@mebel
def d_umywalka(): # cecha: wzorcowa misa przy wykafelkowanym panelu, lustro o ściętych rogach
    W.w_umywalka(); fd(.219,.040,[(-.27,.70),(.27,.70),(.27,1.71),(.23,1.75),(-.23,1.75),(-.27,1.71)],'blekit',.008); rzuc('d2-kafle',.54,'z',(.27,.70))
    fd(.194,.024,[(-.16,1.13),(.16,1.13),(.21,1.18),(.21,1.61),(.16,1.68),(-.16,1.68),(-.21,1.61),(-.21,1.18)],'biel',.008); fd(.182,.012,[(-.145,1.16),(.145,1.16),(.18,1.195),(.18,1.60),(.145,1.65),(-.145,1.65),(-.18,1.60),(-.18,1.195)],'szklo',0)
jak('d_wc','w_wc'); jak('d_stol_kw','w_stol'); jak('d_krzeslo','w_krzeslo'); jak('d_kuchenka','w_kuchenka',sk=(1,.95,1)); jak('d_lodowka','w_lodowka')
@mebel
def d_stol_dl(): # cecha: długi stół z mocno wygiętą deską pod blatem
    rama(.90,.335,.575,.69,a=.085,luk=.045,kop=.04); bl(ob(0,0,1.0,.40,.11,(.018,.018,.012)),.68,.75)
@mebel
def d_blat_kuchenny(): # cecha: lastrykowy blat ze zlewem w jednym ciągu z fartuchem przy ścianie
    war(ob(0,.03,.86,.24,.02),[(0,.0),(.11,0)],'szary3'); D=[(-.875,-.445,.12,.785),(-.425,.005,.12,.785),(.025,.44,.12,.56),(.46,.875,.12,.56),(.025,.44,.58,.785),(.46,.875,.58,.785)]
    skrzynia(-.895,.895,.095,.83,-.27,.295,D,*mk('biel')); [szuflada(*q,-.27,*mk('niebieski' if i<2 else 'biel'),None if i<4 else 'pol') for i,q in enumerate(D)]; [listewka(x,.62 if i<2 else .42,-.280,.065) for i,x in enumerate((-.49,-.38,.395,.505))]
    X=-.435; G=lambda o,y:(y,[(a+X,c-.035) for a,c in odsun(obrys(.265,.185,.05),o)]); m,c=mk('lastryko'); bd(0,1.80,[(-.305,.838),(-.312,.865),(-.300,.882),(.245,.882),(.260,.900),(.260,.945),(.268,.957),(.295,.957),(.300,.945),(.300,.82),(-.270,.82)],'lastryko',.004)
    loft([G(-.012,.872),G(-.018,.888),G(-.010,.899),G(.010,.899),G(.022,.889),G(.060,.8845)],*mk('stal'),38)
    wal((X,.878,.205),'y',[(.032,0),(.030,.014),(.017,.022)],'stal2',8,40); rurka([(X,.885,.205),(X,1.00,.205),(X,1.03,.18),(X,1.03,.06),(X,1.005,.035)],.015,'metal',None,6)
    [wal((X+s*.115,.878,.205),'y',[(.022,0),(.022,.020),(.036,.026),(.030,.052),(0,.056)],k,8,45) for s,k in ((-1,'bordo2'),(1,'niebieski'))]
    bl(ob(.29,-.05,.22,.15,.03),.878,.905); wal((.72,.878,-.02),'y',[(.075,0),(.090,.02),(.104,.075),(.098,.10),(.106,.102),(.106,.116),(.045,.134),(.014,.138),(.026,.148),(.024,.162),(0,.166)],'cegla',8,45)
@wisi
@mebel
def d_tablica_ogl(): # cecha: jedna rama, pięć krzywo przypiętych kartek
    fd(.018,.044,[(-.60,0),(.60,0),(.60,.80),(-.60,.80)],'drewno',.012); fd(-.002,.014,[(-.54,.06),(.54,.06),(.54,.74),(-.54,.74)],'szalwia2',0)
    for x,y,w,h,k,a,q in ((-.38,.36,.112,.32,'biel',.05,(0,1)),(-.09,.385,.105,.30,'krem',-.05,(1,1)),(.38,.42,.09,.265,'musztarda',.07,(0,0)),(-.24,.09,.08,.23,'blekit',-.06,(0,1)),(.17,.12,.115,.33,'biel',.04,(1,0))):
        M=lambda p,x=x,y=y+h/2,a=a:(x+p[0]*cos(a)-p[1]*sin(a),y+p[0]*sin(a)+p[1]*cos(a),p[2]); kl(-w,w,-h/2,h/2,-.016,-.006,k); rzuc('d2-kartki',(4*w*1.03,2*h*1.03),'z',(-w*1.03-q[0]*2*w*1.03,-h/2*1.03-q[1]*h*1.03)); CZ[-1]=(np.array([M(p) for p in CZ[-1][0]]),*CZ[-1][1:]); wal(M((0,h/2-.030,-.012)),'-z',[(.020,0),(.014,.016),(0,.018)],'cegla',6)
# ================= PRALNIA =================
def okno_(x,y,z,R): # duży właz: pierścień zawinięty do środka, wypukłe szkło, rygiel
    wal((x,y,z),'-z',[(R,-.006),(R,.035),(R*.93,.055),(R*.80,.050),(R*.76,.020)],'stal2',8,38); wal((x,y,z),'-z',[(R*.78,.015),(R*.60,.040),(R*.30,.052),(0,.055)],'szklo',8,60); fd(z-.045,.044,[(x+R*.74,y-.05),(x+R*1.10,y-.035),(x+R*1.13,y),(x+R*1.10,y+.035),(x+R*.74,y+.05)],'bordo',.010)
@mebel
def d_pralnica(): # cecha: wielki okrągły właz i pulpit wychylony jak daszek czapki
    war(ob(0,.02,.51,.43,.03),[(0,0),(.13,.004)],'szary3'); bd(0,1.10,[(-.44,.10),(-.46,.13),(-.46,1.02),(-.485,1.05),(-.485,1.09),(-.36,1.37),(-.32,1.40),(.44,1.40),(.48,1.36),(.48,.10)],'biel',.022); okno_(0,.60,-.46,.36)
    L=lico((-.485,1.09),(-.36,1.37)); plycL(L(0,.50),.96,.23,'niebieski',.04,.014); g=lambda x:(lambda q:lambda p:q((p[0],p[1]+.012,p[2])))(L(x,.50)); zegar_(None,None,.095,g=g(-.30)); [wal(None,None,[(.052,-.003),(.050,.010),(.036,.016),(.030,.045),(0,.048)],k,8,40,g(x)) for x,k in ((.08,'musztarda'),(.28,'biel'))]
    for x in (.12,.36): rr([(x,1.36,.32),(x,1.48,.32),(x,1.48,.52)],.045,'krem')
@mebel
def d_suszarka(): # cecha: wysoka, właz wysoko, komin na grzbiecie
    war(ob(0,.01,.46,.41,.03),[(0,0),(.13,.004)],'szary3'); bd(0,1.0,[(-.42,.10),(-.44,.13),(-.44,1.33),(-.46,1.36),(-.46,1.40),(-.35,1.67),(-.31,1.70),(.42,1.70),(.46,1.66),(.46,.10)],'biel',.022); okno_(0,.88,-.44,.37)
    drzwi(-.38,.38,.17,.44,-.44,'biel','l',None); [fd(-.462,.012,[(-.24,y),(.24,y),(.225,y+.045),(-.225,y+.045)],'szary2',0) for y in (.235,.325)]
    L=lico((-.46,1.40),(-.35,1.67)); plycL(L(0,.50),.86,.22,'musztarda',.04,.014); g=lambda x:(lambda q:lambda p:q((p[0],p[1]+.012,p[2])))(L(x,.50)); zegar_(None,None,.092,g=g(-.26)); [wal(None,None,[(.052,-.003),(.050,.010),(.036,.016),(.030,.045),(0,.048)],'biel',8,40,g(x)) for x in (.08,.27)]
    bd(0,.30,[(.05,1.69),(.12,1.80),(.49,1.80),(.49,1.62),(.45,1.62),(.45,1.69)],'szary1',.012)
@mebel
def d_magiel(): # cecha: dwa żeliwne stojaki jak kowadła, między nimi wałki, przez które schodzi prześcieradło
    for s in (-1,1): bd(s*.985,.20,[(-.37,0),(-.38,.05),(-.28,.12),(-.24,.40),(-.27,.66),(-.25,.98),(-.14,1.16),(.0,1.21),(.20,1.21),(.31,1.10),(.31,.80),(.25,.40),(.30,.12),(.38,.05),(.38,0)],'niebieski',.022)
    wal((-.90,.86,-.04),'x',[(.155,0),(.155,1.80)],'krem',8,50); wal((-.90,1.09,.10),'x',[(.105,0),(.105,1.80)],'stal',8,50)
    bd(0,1.80,[(-.385,.665),(-.385,.70),(-.16,.745),(-.14,.72),(-.36,.665)],'drewno',.004); bl(ob(0,-.10,.90,.20,.02),.19,.24); kl(-.90,.90,.40,.50,.12,.18,'niebieski')
    bd(-.05,.95,[(-.398,.47),(-.402,.70),(-.380,.722),(-.235,.755),(-.215,.93),(-.13,1.025),(.03,1.005),(.03,.99),(-.12,1.005),(-.200,.92),(-.218,.738),(-.375,.705),(-.390,.69),(-.386,.47)],'biel',0,60)
    reczniki(-.62,-.10,.236,2,-.28,.06,('biel','niebieski'),.11); reczniki(.10,.62,.236,2,-.28,.06,('biel','biel'),.13)
    L=lico((-.27,.66),(-.25,.98)); zegar_(None,None,.085,g=L(.985,.5)); kolo(L(-.985,.5)((0,0,0)),'-z',.10,'musztarda',.085,.035)
@wisi
@mebel
def d_zsyp_dol(): # cecha: szyb zakończony skośną gardzielą, z której wysuwa się worek z bielizną
    for a,e in ((1.42,2.36),(2.36,3.30)): war(ob(0,.005,.345,.245,.04),[(a,.008),(a+.008,0),(a+.05,0),(a+.06,.022),(e+.004,.022)],'beton',35)
    lo([[(x,y,z) for x,z in ob(0,cz,w,d,.05)] for y,w,d,cz in ((1.265,.225,.150,-.055),(1.30,.232,.156,-.052),(1.40,.310,.215,.002),(1.45,.318,.222,.005))],'niebieski',35)   # lej zwężający się ku przodowi
    n=18; W_=(.9,-.5,.4,-.8,.7,-.3,.8,-.7,.5,-.9,.6,-.2,.9,-.6,.3,-.8,.6,-.4); m,c=mk('biel'); R=[]   # worek naciągnięty na lej i ściągnięty taśmą: marszczenia pod taśmą, pełny brzuch, miękkie dno
    for y,w,d,f in ((1.285,.238,.160,.002),(1.262,.246,.168,.003),(1.225,.268,.186,.008),(1.150,.300,.212,.007),(1.060,.308,.220,.005),(.985,.280,.196,.005),(.945,.205,.140,.004),(.930,.110,.075,.0)):
        P=[]
        for i in range(n): a=2*pi*(i+.5)/n; k=(abs(cos(a))**3+abs(sin(a))**3)**(-1/3); P.append((cos(a)*k*(w+f*W_[i]),y+(.007*W_[(i*5)%n] if y>1.32 else 0),-.052+sin(a)*k*(d+f*W_[i])))
        R.append(P)
    loft3(R[::-1],m,c,70); lo([[(x,y,z) for x,z in ob(0,-.052,w,d,.085)] for y,w,d in ((1.262,.236,.158),(1.266,.262,.184),(1.294,.262,.184),(1.298,.236,.158))],'granat',45)
@mebel
def d_zsyp_klapa(): # cecha: betonowy szyb z jedną odchylaną klapą
    for a,e in ((0,3.24),): war(ob(0,.045,.345,.205,.04),[(0,0),(.11,0),(.125,.020),(3.21,.020),(3.22,0),(3.295,0)],'beton',35)
    fd(-.150,.040,[(-.29,.84),(.29,.84),(.30,.85),(.30,1.53),(.27,1.56),(-.27,1.56),(-.30,1.53),(-.30,.85)],'szary1',.008); bd(0,.48,[(-.160,.92),(-.170,.90),(-.190,.91),(-.228,1.44),(-.208,1.49),(-.160,1.49)],'niebieski',.008)
    pk([(-.13,1.38,-.215),(-.12,1.38,-.250),(.12,1.38,-.250),(.13,1.38,-.215)],.030,.022,'biel',.006)
@mebel
def d_kosz_bielizny(): # cecha: płócienny worek wywinięty na ramę wózka, pościel wystaje jak piana
    [kolko(sx*.36,sz*.19,.055) for sx in (-1,1) for sz in (-1,1)]; war(ob(0,0,.42,.25,.06),[(.118,.010),(.135,0),(.17,0)],'szary2',35)
    O=lambda w,d:obrys(w,d,.10,luk=(.012,.012,.012)); m,c=mk('piasek'); loft([(.16,O(.375,.205)),(.22,O(.395,.225)),(.55,O(.420,.245)),(.76,O(.440,.262)),(.765,O(.462,.284)),(.845,O(.462,.284)),(.870,O(.448,.270)),(.868,O(.415,.238)),(.80,O(.405,.228))],m,c,50)
    for s in (-1,1): bd(s*.470,.030,[(-.10,.775),(-.07,.735),(.07,.735),(.10,.775),(.10,.835),(.07,.795),(-.07,.795),(-.10,.835)],'niebieski',.005)
    m,c=mk('biel'); loft([(.79,O(.408,.230)),(.86,O(.36,.19)),(.895,O(.20,.10))],m,c,70); 
    for x,z,w,d,y,k,st in ((-.17,.02,.17,.13,.92,'biel',.3),(.16,-.02,.20,.13,.93,'blekit',-.3)): jasiek(x,z,w,d,y-.13,.17,k,st)
@mebel
def d_wozek_towar(): # cecha: drewniana platforma, rura poręczy wyrasta z ramy jednym łukiem
    [kolko(x,z,.075,g=.045) for x in (-.40,.42) for z in (-.24,.24)]; m,c=mk('stal2'); fd(-.25,.05,[(-.52,.170),(.54,.170),(.54,.215),(-.52,.215)],'stal2',.004); fd(.25,.05,[(-.52,.170),(.54,.170),(.54,.215),(-.52,.215)],'stal2',.004); bl(ob(.01,0,.57,.345,.05),.208,.265)
    rr([(-.51,.19,-.27),(-.585,.94,-.27),(-.585,.94,.27),(-.51,.19,.27)],.025,'niebieski',6); pk([(-.550,.60,-.27),(-.550,.60,.27)],.06,.026,'niebieski',.006)
    karton(-.42,.06,.262,.34,-.26,.24); karton(.12,.52,.262,.26,-.22,.20,'cegla2'); karton(-.37,-.0,.599,.22,-.20,.17,'piasek')
@mebel
def d_wozek_pokoj(): # cecha: dwa drewniane boki z uchwytem wyciętym u góry, worek na brudną bieliznę z tyłu
    for x in (-.27,.49): bd(x,.034,[(-.225,.12),(-.225,.80),(-.19,.88),(-.11,.96),(.11,.96),(.19,.88),(.225,.80),(.225,.12),(.15,.12),(.11,.155),(-.11,.155),(-.15,.12)],'drewno',.008); [kolko(x,z,.050) for z in (-.17,.17)]
    for y in (.17,.50,.83): bl(ob(.11,0,.375,.222,.01),y,y+.045)
    reczniki(-.23,.08,.213,2,-.19,.19,('biel',),.12); reczniki(.13,.45,.213,2,-.19,.19,('niebieski','biel'),.13); reczniki(-.23,.12,.543,2,-.19,.19,('niebieski','biel'),.115); reczniki(.17,.45,.543,2,-.18,.18,('biel',),.105); reczniki(-.23,.04,.872,1,-.16,.16,('biel',),.11)
    for x,k in ((.14,'niebieski'),(.26,'biel'),(.38,'musztarda')): butla(x,.870,-.05,.048,.20,k,'szary3')
    m,c=mk('piasek'); O=lambda w,d:[(x-.40,z) for x,z in obrys(w,d,.05,luk=(.006,.006,.008))]; loft([(.26,O(.085,.135)),(.34,O(.105,.175)),(.74,O(.108,.185)),(.75,O(.128,.205)),(.80,O(.128,.205)),(.815,O(.118,.195)),(.810,O(.098,.175)),(.74,O(.09,.165))],m,c,50)
@mebel
def d_wozek_sprzat(): # cecha: dwa wiadra, wyciskarka i kij mopa oparty o tylną ściankę
    [kolko(x,z,.050) for x in (-.36,.36) for z in (-.17,.17)]; war(ob(0,0,.44,.24,.06),[(.112,.008),(.125,0),(.165,0),(.175,.010)],'niebieski',35)
    for x,k in ((-.27,'musztarda'),(.01,'biel')): m,c=mk(k); loft([(y,ob(x,-.03,a,a,.045,(.004,.004,.004))) for y,a in ((.170,.095),(.18,.102),(.43,.126),(.435,.138),(.465,.138),(.470,.128),(.468,.112),(.36,.104))],m,c,45)
    bd(-.27,.17,[(-.14,.44),(-.155,.50),(-.10,.585),(.03,.585),(.085,.50),(.075,.44)],'szary3',.012); rurka([(-.27,.56,.0),(-.27,.80,.12)],.016,'metal',None,6); wal((-.27,.77,.105),'y',[(.018,0),(.028,.015),(.026,.06),(0,.068)],'bordo2',6,50)
    rurka([(.01,.40,-.03),(.055,1.04,.155)],.016,'drewno',n=6); m,c=mk('krem'); loft([(.30,ob(.01,-.03,.06,.06,.02)),(.38,ob(.012,-.027,.09,.075,.03)),(.47,ob(.016,-.02,.05,.045,.015)),(.50,ob(.018,-.015,.022,.022,.008))],m,c,60)
    fd(.200,.040,[(-.02,.17),(.43,.17),(.43,.86),(.40,.90),(.01,.90),(-.02,.86)],'niebieski',.008); bl(ob(.30,.02,.135,.20,.02),.56,.60,'niebieski'); fd(-.16,.026,[(.18,.17),(.42,.17),(.42,.57),(.39,.57),(.39,.20),(.21,.20),(.21,.57),(.18,.57)],'niebieski',.004)
    for x,k in ((.24,'cegla'),(.37,'biel')): butla(x,.597,-.03,.052,.21,k,'szary3')
    reczniki(.205,.395,.172,2,-.13,.10,('blekit','biel'),.11)
# ================= POKOJE PERSONELU =================
jak('d_lozko','w_lozko',sk=(1,.97,1),k30=K['granat']); jak('d_nocna','w_nocna'); jak('d_szafa','w_szafa'); jak('d_biurko','w_biurko'); jak('d_regal_ksiazki','w_regal',sk=(1,.93,1))
@mebel
def d_sofa(): # rodzina foteli z wzorca, trochę płytsza
    n=len(CZ); W.tapicerowane(.95,2); skaluj(n,1,.97,.97)
@mebel
def d_biurko_male(): # cecha: słupek z dwiema szufladami z prawej, dwie skośne nogi z lewej
    D=[(.125,.395,.40,.655),(.125,.395,.125,.375)]; skrzynia(.10,.42,.10,.685,-.21,.21,D); [szuflada(*q,-.21) for q in D]; warstwy(ob(.26,0,.135,.18,.02),[(0,.01),(.108,0)],'listwa')
    for z in (-.215,.215): noga2(-.415,z,.685,.062,.028)
    fd(-.190,.024,[(-.36,.685),(-.36,.585),(-.24,.61),(.0,.61),(.115,.585),(.115,.685)],'drewno',.006); fd(.180,.024,[(-.36,.685),(-.36,.43),(.115,.43),(.115,.685)],'drewno',.006); bl(ob(0,0,.45,.25,.06,(.014,0,0)),.675,.75)
@mebel
def d_szafa_akt(): # cecha: blaszana szafa z dwiema kolumnami głębokich szuflad i skośnym szczytem
    war(ob(0,.02,.41,.18,.02),[(0,0),(.10,0)],'szary3'); D=[(x,x+.41,.115+i*.4075,.115+i*.4075+.385) for x in (-.425,.015) for i in range(4)]; skrzynia(-.45,.45,.08,1.775,-.215,.222,D,*mk('krem')); m,c=mk('szalwia'); [szuflada(*q,-.215,m,c,'pol',K['krem'],wyp=.012) for q in D]
    bd(0,.90,[(-.205,1.755),(-.232,1.78),(-.232,1.80),(-.16,1.90),(.215,1.90),(.225,1.885),(.225,1.755)],'krem',.012)
@mebel
def d_telewizor(): # cecha: niska szafka na skośnych nogach, na niej pękaty odbiornik z wzorca
    W.komoda(.555,.165,.40,1,2,nog=.12); n=len(CZ); rama(.255,.135,.205,.235,a=.045,luk=.008,kop=.06,cof=.004); q=len(CZ)-n; del CZ[n:]
    W.w_telewizor(); del CZ[n:n+q]; skaluj(n,1,.96,.95,0,.396-.235*.96,0)
    for s in (-1,1): kl(s*.17-.03,s*.17+.03,.392,.412,-.10,.10,'czern')
# ================= SZWALNIA I MAGAZYNY =================
@mebel
def d_maszyna_szycia(): # cecha: czarna maszyna o wyciętym ramieniu na żeliwnych nogach w kształcie A
    bl(ob(0,0,.55,.275,.05,(.012,0,0)),.69,.76); D=[(-.30,.30,.605,.685)]; fd(-.215,.024,[(-.44,.70),(-.44,.655),(-.36,.60),(.36,.60),(.44,.655),(.44,.70)],'drewno',.006); fd(.215,.024,[(-.44,.70),(-.44,.655),(-.36,.60),(.36,.60),(.44,.655),(.44,.70)],'drewno',.006)
    for s in (-1,1): bd(s*.44,.045,[(-.235,0),(-.165,0),(-.115,.20),(.115,.20),(.165,0),(.235,0),(.165,.30),(.125,.70),(-.125,.70),(-.165,.30)],'szary3',.008); 
    fd(0,.05,[(-.44,.215),(.44,.215),(.44,.255),(-.44,.255)],'szary3',.006); bd(0,.42,[(-.16,.225),(-.16,.245),(.0,.275),(.13,.31),(.13,.29),(.0,.250)],'szary3',.005)
    war(ob(.015,0,.27,.105,.03),[(.752,0),(.778,.0),(.792,.012)],'czern',35); fd(0,.115,[(.13,.780),(.265,.780),(.262,1.00),(.235,1.045),(.16,1.055),(-.20,1.055),(-.245,1.03),(-.250,.90),(-.225,.875),(-.150,.875),(-.130,.90),(-.120,.945),(.095,.940),(.120,.915)],'czern',.022,50)
    wal((-.19,.885,0),'-y',[(.018,0),(.018,.03),(.008,.035),(.007,.10)],'stal',6,40); wal((.255,.965,0),'x',[(.030,-.01),(.030,.018),(.078,.022),(.084,.034),(.078,.050),(0,.054)],'stal2',8,40); wal((.05,1.050,0),'y',[(.034,0),(.034,.010),(.022,.014),(.020,.060),(.032,.066),(0,.072)],'cegla',8,40)
    m,c=mk('niebieski'); O=lambda w,d:[(x-.375,z-.06) for x,z in obrys(w,d,.04,luk=(.01,.0,.012))]; loft([(.752,O(.150,.17)),(.785,O(.146,.165)),(.805,O(.11,.12))],m,c,60)
@mebel
def d_stol_kroj(): # cecha: stół roboczy, na nim rozwinięty materiał i nożyce, na półce bele
    d_stol_rob(); [wal((-.80,.238+r_*.924,z),'x',[(r_*.95,0),(r_,.010),(r_,1.59),(r_*.95,1.60)],k,8,50) or wal((-.84,.238+r_*.924,z),'x',[(r_*.36,0),(r_*.36,1.68)],'piasek2',8,50) for z,r_,k in ((-.265,.110,'cegla'),(0,.125,'niebieski'),(.265,.110,'musztarda'))]
    bd(-.20,1.0,[(-.522,.70),(-.518,.888),(-.500,.900),(.40,.900),(.40,.874),(-.490,.874),(-.505,.70)],'blekit',0,60); pd(.901,.010,[(-.52,-.33),(.02,-.36),(.10,-.12),(.02,.08),(.08,.28),(-.50,.30),(-.56,.02)],'krem',.0); rzuc('d2-wykroj',.68,'y',(-.12,-.37))
    for s in (-1,1): M=lambda p,s=s:(.60+p[0]*cos(.24*s)-p[2]*sin(.24*s),.8765+p[1]+(.007 if s>0 else 0),.05+p[0]*sin(.24*s)+p[2]*cos(.24*s)); m,c=mk('stal2'); deska([(-.012,-.28),(.016,-.02),(.012,.10),(-.012,.10),(-.018,-.02)],.012,m,c,0,lambda p:M((p[0],p[2]+.004,p[1]))); q=M((0,.006,.145)); obrecz(q,'y',.050,.015,'bordo',8,4)
@mebel
def d_deska_pras(): # cecha: deska zwężona w nos, na nogach skrzyżowanych w X, żelazko z dziobem
    P=[(.64,-.13),(.58,-.185),(-.10,-.185),(-.46,-.135),(-.61,-.05),(-.61,.05),(-.46,.135),(-.10,.185),(.58,.185),(.64,.13)][::-1]; war(P,[(.795,.022),(.812,0),(.836,0),(.850,.014)],'niebieski',60); war(odsun(P,.05),[(.775,0),(.80,0)],'szary2',30)
    for s,a in ((1,.100),(-1,.066)): 
        for z in (-1,1): fd(z*a,.028,[(s*-.44-.022,.782),(s*-.44+.022,.782),(s*.44+.022,.02),(s*.44-.022,.02)],'szary1',.005)
        wal((s*.44,.022,-.195),'z',[(.022,0),(.022,.39)],'szary3',8,45)
    wal((0,.402,-.125),'z',[(.018,0),(.018,.25)],'stal2',8,40)
    I=lambda y,e,t=0:(y,[(x,z) for x,z in ((.58-e*.4-t,.078-e),(.38,.072-e),(.24+e*1.6,0),(.38,-.072+e),(.58-e*.4-t,-.078+e))]); loft([I(.846,0),I(.870,0)],*mk('stal'),30); loft([I(.868,.006),I(.905,.018),I(.930,.036)],*mk('bordo'),45); fd(0,.034,[(.35,.925),(.38,.925),(.40,.955),(.42,.965),(.55,.965),(.55,.925),(.585,.925),(.580,.985),(.56,1.0),(.40,.995),(.37,.975)],'czern',.008)
@mebel
def d_krzesla_stos(): # cecha: cztery krzesła z giętego profilu wsunięte w siebie, każde trochę dalej w tył
    for i in range(4):
        y=i*.165; z=0; w=.220+.004*i; u=0 if i==0 else .235
        for s in (-1,1): bd(s*w,.030,[(p+z,q+y) for p,q in ((-.235+u*.10,u),(-.200+u*.06,u),(-.178,.395),(.130,.395),(.185-u*.05,u),(.222-u*.05,u),(.190,.42),(.255,.805),(.222,.812),(.155,.445),(-.150,.445),(-.200,.425))],'szary2',.005)
        bl(ob(0,-.02+z,w-.004,.195,.05,(.012,0,0)),y+.425,y+.475); pk([(-.222,.71+y,.215+z),(-.11,.72+y,.232+z),(.11,.72+y,.232+z),(.222,.71+y,.215+z)],.15,.026,H=[.12,.15,.15,.12])
@mebel
def d_stoly_stos(): # cecha: duży stół, a na nim mniejszy odwrócony nogami do góry
    rama(.72,.335,.565,.68,a=.08,luk=.035,kop=.04); bl(ob(0,0,.80,.40,.10,(.012,.012,.012)),.67,.745)
    n=len(CZ); m,c=mk('biel'); [noga2(sx*.40,sz*.25,.30,.06,.05,m,c,m) for sx in (-1,1) for sz in (-1,1)]; skaluj(n,1,-1,1,0,1.055); [CZ.__setitem__(i,(CZ[i][0],[f[::-1] for f in CZ[i][1]],*CZ[i][2:])) for i in range(n,len(CZ))]
    war(ob(0,0,.46,.31,.07),[(.740,.012),(.757,0),(.790,.006),(.812,.030)],'biel',35)
@mebel
def d_materace(): # cecha: krzywo ułożone materace w różnych pokrowcach na dwóch legarach, spięte jednym pasem
    [bd(x,.10,[(-.27,0),(.27,0),(.27,.05),(-.27,.05)],'drewno',.008) for x in (-.62,.62)]
    for i,(dx,st,k) in enumerate(((0,0,'biel'),(.02,.012,'blekit'),(-.015,-.010,'biel'),(.012,.014,'blekit'),(-.01,-.006,'biel'))):
        M=lambda p,dx=dx,st=st:(dx+p[0]*cos(st)-p[2]*sin(st),p[1],p[0]*sin(st)+p[2]*cos(st)); y=.042+i*.2; war(obrys(.975,.285,.07,luk=(-.006,-.006,-.004)),[(y,.022),(y+.030,.002),(y+.100,-.004),(y+.172,.002),(y+.206,.026)],k,60,M); pasy_wzdluz('d2-drelich')
    bd(.10,.07,[(-.306,.03),(-.306,1.035),(-.285,1.056),(.285,1.056),(.306,1.035),(.306,.03),(.290,.03),(.290,1.02),(.275,1.035),(-.275,1.035),(-.290,1.02),(-.290,.03)],'cegla',.0)
@mebel
def d_mebel_plachta(): # cecha: miękkie płótno narzucone na kanapę; siedzisko, boki i oparcie tylko się domyślają, brzeg w nierównych fałdach
    r=np.random.default_rng(12); xs=[-.905,-.86,-.77,-.68,-.56,-.38,-.17,.04,.25,.44,.60,.70,.78,.86,.905]; zs=[-.385,-.345,-.27,-.15,-.01,.09,.165,.235,.32,.365,.385]
    gl=lambda x,a,b:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
    def H(x,z): # tkanina napięta między podporami: miękkie zejścia, lekkie zwisy pośrodku siedziska i oparcia
        b_=gl(abs(x),.56,.80); o_=gl(z,.02,.25); s_=.475-.030*(1-(x/.6)**2)*(1-abs(z+.13)/.3)*(abs(x)<.6); a_=.655-.012*cos(z*7); op=.895-.022*cos(x*4.2)-.05*gl(abs(x),.55,.9); y=max(s_+(a_-s_)*b_,0); y=y+(op-y)*o_*(1-.10*b_)
        k=max(gl(abs(x),.80,.93),gl(-z,.30,.41),gl(z,.34,.41)); return y-.050*k*k+.006*sin(x*9+z*13)*(1-k)
    nx,nz=len(xs),len(zs); V=[(x+r.normal(0,.006)*(0<i<nx-1),H(x,z),z+r.normal(0,.005)*(0<j<nz-1)) for i,x in enumerate(xs) for j,z in enumerate(zs)]; id_=lambda i,j:i*nz+j; F=[[id_(i,j),id_(i,j+1),id_(i+1,j+1),id_(i+1,j)] for i in range(nx-1) for j in range(nz-1)]
    ob_=[(i,0) for i in range(nx)]+[(nx-1,j) for j in range(1,nz)]+[(i,nz-1) for i in range(nx-2,-1,-1)]+[(0,j) for j in range(nz-2,0,-1)]; m=len(ob_); A=[(1 if q%2 else -1)*r.uniform(.45,1.25)*(1-.55*(r.random()<.25)) for q in range(m)]; b0=len(V); C=V3(0,0,0)
    LV=((.80,.004,.45),(.45,.016,1.2),(.16,.030,1.75),(0,.034,1.95))   # wysokość jako ułamek zwisu, rozchylenie, siła fałdy
    for l,(h,e,s) in enumerate(LV):
        for q,(i,j) in enumerate(ob_):
            x,y,z=V[id_(i,j)]; nx_=np.sign(x)*(i in(0,nx-1)); nz_=np.sign(z)*(j in(0,nz-1)); L_=math.hypot(nx_,nz_); d=e+.015*s*A[q]+.004*sin(q*1.7+l); V.append((x+nx_/L_*d+.010*s*sin(q*2.3)*(nx_==0),y*h,z+nz_/L_*d+.010*s*sin(q*1.9)*(nz_==0)))
    for l in range(len(LV)):
        for q in range(m): w=(q+1)%m; u=(id_(*ob_[q]),id_(*ob_[w])) if l==0 else (b0+(l-1)*m+q,b0+(l-1)*m+w); F.append([u[0],u[1],b0+l*m+w,b0+l*m+q])
    F.append([b0+(len(LV)-1)*m+q for q in range(m)]); V=[V3(*p) for p in V]
    vol=sum(np.dot(V[f[0]],np.cross(V[f[a]],V[f[a+1]])) for f in F for a in range(1,len(f)-1)); mm,c=mk('krem'); dodaj(V,F if vol>0 else [f[::-1] for f in F],mm,None,70,c)
@mebel
def d_regal_dywany(): # cecha: niski, szeroki stelaż, z którego patrzą rulony jak plastry
    for sx in (-1,1):
        bd(sx*1.155,.07,[(-.375,0),(-.375,2.0),(-.315,2.0),(-.315,1.90),(.315,1.90),(.315,2.0),(.375,2.0),(.375,0),(.315,0),(.315,1.84),(-.315,1.84),(-.315,0)],'szary1',.006)
    for y in (.08,.72,1.36): 
        for z in (-.33,.33): fd(z,.05,[(-1.13,y),(1.13,y),(1.13,y+.085),(-1.13,y+.085)],'szary1',.006)
        kl(-1.124,1.124,y+.045,y+.072,-.33,.33,'szary1')
    KL=('cegla','granat','musztarda','blekit','piasek2','niebieski','cegla2'); KZ=dict(cegla='c',cegla2='c',granat='g',blekit='n',niebieski='n',musztarda='m',piasek2='m'); q=0
    for y,Rs in ((.155,(.20,.185,.21,.19,.18)),(.795,(.17,.20,.18,.205,.17,.13)),(1.435,(.185,.20,.17,.19,.20))):
        x=-1.09; w=sum(2*a for a in Rs); g=(2.18-w)/(len(Rs)-1)
        for a in Rs: k=KL[q%7]; z=-.385+.025*(q%2); wal((x+a,y+a*.924-.004,z),'z',[(a*.95,0),(a,.022),(a,.735),(a*.95,.755)],k,8,60); [krag('d2-zwoj-'+KZ[k],T((x+a,y+a*.924-.004,zz),o),a*.93,-.004,.010,kat=30) for o,zz in (('-z',z),('z',z+.755))]; x+=2*a+g; q+=1
@mebel
def d_stojak_zaslon(): # cecha: jezdny stojak z jednej rury, trzy różne zasłony zebrane w fałdy
    rr([(-.86,.09,0),(-.86,1.86,0),(.86,1.86,0),(.86,.09,0)],.026,'szary1',6); wal((-.86,.24,0),'x',[(.020,0),(.020,1.72)],'szary1',6,45)
    for s in (-1,1): bd(s*.86,.055,[(-.27,.095),(.27,.095),(.26,.125),(.05,.150),(-.05,.150),(-.26,.125)],'szary1',.006); [kolko(s*.86,z,.042) for z in (-.23,.23)]
    for a,e,k,y0 in ((-.79,-.29,'cegla',.30),(-.23,.24,'niebieski',.38),(.30,.79,'krem',.32)):
        n=8; f=lambda y,am,q,g:[(a+(e-a)*(.5+(i/n-.5)*q),y,(am if i%2 else -am)-g) for i in range(n+1)]+[(a+(e-a)*(.5+(.5-i/n)*q),y,(am if (n-i)%2 else -am)+g) for i in range(n+1)]
        lo([f(y0,.060,1.0,.022),f(1.10,.045,.92,.022),f(1.70,.028,.80,.024),f(1.820,.008,.78,.042),f(1.900,.004,.78,.040)],k,60)
# (szwalnia i magazyny są w 07.py)
# ================= ZAPLECZE BASENU =================
@mebel
def d_filtr_basen(): # cecha: wielki pękaty filtr z włazem na brzuchu i dwiema rurami biegnącymi razem do sufitu
    cx,cz,X=-.25,.42,.56; q=.075; m,c=mk('niebieski'); toczone([(.24,.36),(.50,.42),(.66,.58),(.71,.80),(.71,1.48),(.65,1.70),(.48,1.86),(.22,1.93)],m,c,8,cx,cz,kat=45)
    for i in range(4): lapa(cx,cz,pi/4+i*pi/2,.58,.52,.60,w=.15)
    opaska((cx,.98,cz),'y',.71); wal((cx,1.32,cz-.64),'-z',[(.23,0),(.23,.055),(.205,.075),(.13,.095),(0,.10)],'szary1',8,38); fd(cz-.755,.040,[(cx-.19,1.30),(cx+.19,1.30),(cx+.19,1.34),(cx-.19,1.34)],'bordo',.008)
    rr([(cx,1.90,cz),(cx,2.16,cz),(X,2.16,cz),(X,.92,cz),(X,.92,-.83),(X,2.49,-.83)],q); rr([(cx+.45,.62,cz),(X,.42,cz),(X,.42,-1.13),(X,2.49,-1.13)],q)
    pion(X,-.83,0,q,'bordo',yp=2.2); pion(X,-1.13,0,q,'granat',yp=2.2); zawor((X,1.40,-1.13),'y','-x',.078,'bordo',.14)
    bd(X,.07,[(-.99,0),(-.55,0),(-.55,.03),(-.70,.10),(-.72,.88),(-.82,.88),(-.84,.10),(-.99,.03)],'szary2',.006)
@mebel
def d_dmuchawa(): # cecha: ślimak wentylatora jak muszla, wlot z boku, silnik na wspólnej ramie
    war(ob(0,.01,.68,.36,.07),[(0,0),(.10,.006),(.13,.03)],'beton',35); [bd(-.06,1.10,[(z-.045,.125),(z-.045,.185),(z+.045,.185),(z+.045,.125)],'szary3',.006) for z in (-.17,.17)]
    bd(.14,.26,[(-.17,.175),(-.29,.34),(-.32,.52),(-.27,.70),(-.14,.82),(.02,.86),(.20,.82),(.31,.68),(.33,.50),(.28,.33),(.17,.175)],'szalwia',.035); wal((.26,.51,0),'x',[(.17,-.01),(.17,.03),(.13,.05),(.13,.10),(.20,.19),(.20,.215),(.17,.215),(.11,.12),(0,.12)],'stal2',8,38)
    wal((.02,.51,0),'-x',[(.09,0),(.09,.08),(.185,.10)]+zebrak(.20,.11,.40,4)+[(.185,.42),(.185,.49),(.09,.52)],'szary1',8,40); bd(-.31,.28,[(-.20,.175),(-.20,.21),(-.12,.36),(.12,.36),(.20,.21),(.20,.175)],'szary1',.008)
    wal((.14,.82,.03),'y',[(.10,0),(.09,.06),(.15,.10),(.17,.14),(.17,.31),(.13,.36),(0,.375)],'krem',8,40); rr([(.14,.40,-.24),(.14,.40,-.33),(.14,.10,-.33)],.055); kol((.14,.17,-.33),'y',.055)
@mebel
def d_dozownik(): # cecha: beczułka z roztworem w wannie, obok słupek z pompką, wąż wraca pod sufit
    O=lambda o:odsun(obrys(.50,.50,.10),o); m,c=mk('szary3'); loft([(0,O(.03)),(.03,O(0)),(.17,O(0)),(.18,O(.012)),(.175,O(.045)),(.07,O(.06))],m,c,40)
    m,c=mk('blekit'); toczone([(.30,.065),(.33,.11),(.345,.30),(.335,.44),(.345,.58),(.33,.76),(.22,.86),(.14,.88),(.14,.90)],m,c,8,-.10,.03,kat=45); wal((-.10,.89,.03),'y',[(.155,0),(.155,.045),(.105,.06),(.105,.24),(.085,.28),(0,.29)],'granat',8,40)
    bd(.36,.10,[(.08,.065),(.08,.10),(.12,.16),(.12,1.36),(.20,1.36),(.20,.16),(.24,.10),(.24,.065)],'szary1',.010); bd(.36,.21,[(.13,.74),(-.05,.76),(-.09,.80),(-.07,.98),(-.03,1.02),(.13,1.02)],'musztarda',.014); L=lico((-.09,.80),(-.07,.98)); zegar_(None,None,.075,g=L(.36,.5))
    rr([(.18,.60,.03),(.36,.60,.03),(.36,.76,.03)],.028,'krem',6); rr([(.36,1.0,.05),(.36,1.29,.05),(.36,1.29,.488)],.028,'krem',6); wal((.36,1.29,.50),'-z',[(.07,0),(.066,.022),(.040,.032)],'stal2',8,40)
@mebel
def d_beczki(): # cecha: cztery beczki z dwoma wytłoczonymi żebrami na palecie z desek
    [bd(0,1.16,[(z-.06,0),(z-.06,.09),(z+.06,.09),(z+.06,0)],'drewno',.010) for z in (-.48,0,.48)]; [kl(x-.125,x+.125,.082,.125,-.585,.585,'drewno') for x in (-.45,-.15,.15,.45)]
    for i,(x,z,k) in enumerate(((-.29,-.29,'niebieski'),(.29,-.29,'biel'),(-.29,.29,'biel'),(.29,.29,'niebieski'))):
        m,c=mk(k); toczone([(.255,.118),(.270,.15),(.270,.40),(.288,.42),(.288,.45),(.270,.47),(.270,.72),(.288,.74),(.288,.77),(.270,.79),(.270,.99),(.278,1.00),(.278,1.02),(.245,1.02),(.245,.995)],m,c,8,x,z,kat=45); wal((x+.10,.990,z-.06),'y',[(.05,0),(.045,.035)],'musztarda',8,40)
@mebel
def d_oczomyjka(): # cecha: miska na smukłej nodze jak kwiat, dwa pyszczki patrzące w górę i duża łapa dźwigni
    m,c=mk('biel'); loft([(y,ob(0,z,a,d_,.35*min(a,d_),(.0,.0,.0))) for y,a,d_,z in ((0,.17,.165,.02),(.035,.17,.165,.02),(.07,.13,.125,.03),(.12,.065,.07,.04),(.55,.05,.055,.05),(.82,.08,.075,.0))],m,c,40)
    m,c=mk('niebieski'); O=lambda a,d_:ob(0,-.02,a,d_,min(.085,d_*.85),(.010,.010,.0)); loft([(.80,O(.10,.09)),(.88,O(.18,.135)),(.95,O(.24,.170)),(.985,O(.25,.178)),(.990,O(.235,.165)),(.985,O(.215,.145)),(.90,O(.12,.075))],m,c,50)
    for s in (-1,1): wal((s*.070,.885,-.02),'y',[(.024,0),(.022,.075),(.050,.10),(.046,.15),(.030,.155)],'biel',8,40)
    fd(-.02,.10,[(.215,.930),(.252,.930),(.268,1.02),(.262,1.09),(.225,1.10),(.232,1.03)],'musztarda',.008)
@mebel
def d_filar(): loft([(y,pierscien(a,a,.07)) for y,a in ((0,.25),(.10,.25),(.16,.19),(1.24,.18),(1.38,.25),(1.48,.25))],'beton',None,38)
def zaslonka(x0,x1,z,y0,y1,k,n=6): # jedna tkanina w zakładkach, u góry zebrana
    f=lambda y,a,q,g:[(x0+(x1-x0)*(.5+(i/n-.5)*q),y,z+(a if i%2 else -a)-g) for i in range(n+1)]+[(x0+(x1-x0)*(.5+(.5-i/n)*q),y,z+(a if (n-i)%2 else -a)+g) for i in range(n+1)]
    lo([f(y0,.040,1,.012),f((y0+y1)/2,.034,.95,.012),f(y1-.10,.014,.90,.024),f(y1-.045,.006,.90,.036),f(y1+.004,.004,.90,.034)],k,60)
@mebel
def d_przebieralnia(): # cecha: boki z zaokrąglonym progiem, zasłona na drążku, ławeczka od ściany do ściany
    for s in (-1,1): bd(s*.425,.055,[(-.45,0),(-.45,1.95),(-.41,2.0),(.41,2.0),(.45,1.95),(.45,0),(.33,0),(.29,.16),(-.29,.16),(-.33,0)],'drewno',.010)
    fd(.415,.050,[(-.405,.16),(.405,.16),(.405,1.94),(-.405,1.94)],'piasek',.006); rurka([(-.405,1.86,-.36),(.405,1.86,-.36)],.022,'metal',n=6); bd(0,.81,[(.08,.40),(.07,.43),(.085,.46),(.395,.46),(.395,.38),(.12,.38)],'drewno',.008)
    fd(.385,.034,[(-.28,1.54),(.28,1.54),(.28,1.64),(-.28,1.64)],'drewno',.008); [bd(x,.034,[(.375,1.60),(.33,1.60),(.29,1.64),(.27,1.63),(.31,1.56),(.375,1.555)],'bordo',.006) for x in (-.15,.15)]; zaslonka(-.385,.10,-.36,.20,1.885,'niebieski'); P,F,_,_,kt,_=CZ[-1]; CZ[-1]=(P,F,'d2-pasy-n',[[(min(v%14,13-v%14)*.105/.5+.04,P[v][1]/.5) for v in f] if len(f)==4 and set(v%14 for v in f) not in ({6,7},{0,13}) else plask(P,f,.5) for f in F],kt,None)
@mebel
def d_lezaki_stos(): # cecha: pięć złożonych leżaków z krótkimi nogami, na nich dwa rzędy zwiniętych materacy
    for i in range(5):
        y=i*.185; dx=.012*(-1)**i
        for s in (-1,1): fd(s*(.300+.004*(i%2)),.062,[(-.95+dx,y+.115),(-.93+dx,y+.178),(.93+dx,y+.178),(.95+dx,y+.115),(.80,y+.105),(.775,y-(.012 if i else 0)),(.715,y-(.012 if i else 0)),(.69,y+.105),(-.69,y+.105),(-.715,y-(.012 if i else 0)),(-.775,y-(.012 if i else 0)),(-.80,y+.105)],'drewno',.008)
        L=.92 if i==4 else .79; kl(-L+dx,L+dx,y+.125,y+.160,-.285,.285,'drewno')
    for j,(y,X) in enumerate(((.905,(-.456,-.228,0,.228,.456)),(1.094,(-.342,-.114,.114,.342)))):
        for x in X: zwiniety(x,y+.110,-.30+.01*j,.118,.60)
def plotno_par(t): # pasy zbiegają się ku czubkowi tak jak brzegi klinów prawdziwego parasola
    P,F,_,_,kat,_=CZ[-1]; m=len(P)//8; O_=[sum(np.linalg.norm(P[i*8+k]-P[i*8+(k+1)%8]) for k in range(8)) for i in range(m)]; H=[0]
    for i in range(1,m): d=np.mean([np.linalg.norm(P[i*8+k]-P[i*8-8+k]) for k in range(8)]); H.append(H[-1]+d*2/(O_[i]+O_[i-1]))
    CZ[-1]=(P,F,t,[[((v%8+(8 if v%8==0 and max(w%8 for w in f)==7 and len(f)==4 else 0))/8+.03,H[v//8]) for v in f] if len(f)==4 else [(P[v][0]/.5,P[v][2]/.5) for v in f] for f in F],kat,None)
@mebel
def d_parasole(): # cecha: cztery złożone parasole jak zamknięte kwiaty w drewnianym stojaku
    war(ob(0,0,.58,.26,.07),[(0,0),(.09,.004),(.12,.03)],'beton',35); [bd(s*.52,.055,[(-.21,.11),(-.21,.66),(-.18,.69),(.18,.69),(.21,.66),(.21,.11),(.15,.11),(.15,.60),(-.15,.60),(-.15,.11)],'drewno',.006) for s in (-1,1)]
    [fd(z,.040,[(-.515,.60),(.515,.60),(.515,.665),(-.515,.665)],'drewno',.006) for z in (-.182,.182)]; kl(-.50,.50,.612,.642,-.17,.17,'drewno')
    for x,k in ((-.36,'cegla'),(-.12,'biel'),(.12,'cegla'),(.36,'biel')):
        rurka([(x,.10,0),(x,1.53,0)],.024,'drewno',n=6); m,c=mk(k); loft([(y,[(x+cos(2*pi*(i+.5)/8)*r_*(1 if i%2 else 1-q),sin(2*pi*(i+.5)/8)*r_*(1 if i%2 else 1-q)) for i in range(8)]) for y,r_,q in ((.645,.050,.1),(.72,.118,.32),(.92,.112,.32),(.985,.075,.10),(1.03,.074,.10),(1.10,.098,.25),(1.19,.082,.20),(1.28,.066,.15),(1.37,.050,.10),(1.46,.034,.05))],m,c,32); plotno_par('d2-pasy-c' if k=='cegla' else 'd2-pasy-n'); wal((x,1.52,0),'y',[(.020,0),(.034,.025),(.014,.06),(0,.062)],'drewno',6,60)
@mebel
def d_skrzynki(): # cecha: dwa stosy skrzynek z uchwytem wyciętym w boku, w górnych stoją butelki
    for x0,n,k,kb in ((-.583,4,'cegla','blekit'),(-.009,3,'niebieski','musztarda')):
        cx=x0+.29
        for j in range(n):
            y=j*.276; m,c=mk(k); O=lambda o:odsun(ob(cx,0,.29,.39,.045),o)
            loft([(y,O(.020)),(y+.04,O(.018)),(y+.05,O(0)),(y+.235,O(0)),(y+.245,O(.012)),(y+.280,O(.012))]+([(y+.280,O(.040)),(y+.06,O(.045))] if j==n-1 else []),m,c,38); [fd(s*.387,.024,[(cx-.11,y+.12),(cx-.09,y+.105),(cx+.09,y+.105),(cx+.11,y+.12),(cx+.11,y+.175),(cx-.11,y+.175)],'szary3',.006) for s in (-1,1)]
        for i in range(6): wal((cx-.12+i%2*.24,y+.055,-.24+i//2*.24),'y',[(.082,0),(.086,.02),(.086,.17),(.034,.26),(.034,.34),(0,.345)],kb,8,45)
# ================= DACH =================
def pasy_mat(S): # pasy wzdłuż leżaka: v to droga po materacu (osobno wierzch i spód), u w poprzek; boki zawijają się bez przerwy
    P,F,_,_,kat,_=CZ[-1]; G=[[0],[0]]
    for a,b_ in zip(S,S[1:]): [G[e].append(G[e][-1]+math.hypot(b_[e][0]-a[e][0],b_[e][1]-a[e][1])) for e in (0,1)]
    def w(v): i,j=divmod(v,8); x=P[v][0]; k=min(j,7-j); return (math.copysign(abs(x)+(.160,.088,.01,0)[k],x)/.5+.06,(G[0][i]*(.93,.75,.25,.07)[k]+G[1][i]*(.07,.25,.75,.93)[k])/.5)
    def f_(f):
        J=set(v%8 for v in f)
        if len(f)!=4: s=1 if P[f[0]][2]<0 else -1; return [(P[v][0]/.5+.06,(P[v][1] if s>0 else (P[v][1]-P[v][2])*.707)/.5) for v in f]
        return [(P[v][0]/.5+.06,w(v)[1]) for v in f] if J=={0,7} else [w(v) for v in f]
    CZ[-1]=(P,F,'d2-pasy-n',[f_(f) for f in F],kat,None)
@mebel
def d_lezak(): # cecha: jedna gięta drewniana rama, na niej jeden długi materac z dwoma przeszyciami; nogi leżącego w stronę -z
    for s in (-1,1):
        bd(s*.300,.066,[(-.95,.225),(-.935,.275),(.18,.275),(.27,.305),(.80,.745),(.835,.705),(.31,.235),(.20,.205),(-.90,.205)],'drewno',.010); bd(s*.300,.056,[(.655,0),(.72,0),(.640,.56),(.545,.50)],'drewno',.008); bd(s*.300,.056,[(-.785,0),(-.72,0),(-.612,.25),(-.70,.25)],'drewno',.008)
    bd(0,.55,[(-.90,.232),(-.90,.258),(.19,.258),(.275,.290),(.775,.705),(.790,.685),(.285,.265),(.20,.232)],'drewno',0)
    S=[((-.935,.268),(-.93,.385)),((-.90,.262),(-.90,.402)),((-.58,.262),(-.58,.402)),((-.555,.262),(-.555,.380)),((-.53,.262),(-.53,.402)),((-.19,.262),(-.19,.402)),((-.165,.262),(-.165,.380)),((-.14,.262),(-.14,.402)),((.19,.262),(.135,.402)),((.268,.288),(.180,.418)),((.50,.480),(.410,.610)),((.525,.501),(.448,.612)),((.55,.522),(.460,.652)),((.79,.718),(.700,.848)),((.815,.740),(.735,.840))]
    m,c=mk('niebieski'); R=[]
    for i,(d,g) in enumerate(S):
        w=.30 if i in(0,14) else .325; q=[(d[0]+(g[0]-d[0])*t,d[1]+(g[1]-d[1])*t) for t in (0,.22,.78,1)]; zz=lambda f:[(s*a,q[j][1],q[j][0]) for s,a,j in f]
        R.append(zz(((-1,w-.03,0),(-1,w,1),(-1,w,2),(-1,w-.04,3),(1,w-.04,3),(1,w,2),(1,w,1),(1,w-.03,0))))
    loft3(R,m,c,55); pasy_mat(S); a=.69; M=lambda p:(p[0],.695+p[2]*sin(a)+p[1]*cos(a),.525+p[2]*cos(a)-p[1]*sin(a)); m,c=mk('biel'); war([(x,z) for x,z in obrys(.22,.105,.06,luk=(.008,.008,.012))],[(-.045,.030),(.0,.004),(.030,0),(.062,.012),(.078,.045)],'biel',65,lambda p:M((p[0],p[1],p[2]+.115)))
def okr(P,k,x=0,z=0,q=.42): m,c=mk(k); loft([(y,pierscien(a,a,a*q,1,x,z)) for y,a in P],m,c,40)   # kwadrat o ściętych narożach z profilu [(y, połowa boku)…]
@mebel
def d_stolik_lez(): # cecha: betonowy grzybek z lastrykowym kapeluszem
    okr([(0,.155),(.035,.160),(.075,.120),(.14,.070),(.24,.058),(.31,.085),(.345,.135)],'beton'); okr([(.335,.180),(.350,.198),(.385,.200),(.400,.186)],'lastryko')
@mebel
def d_stol_dach(): # cecha: ta sama rodzina, noga jak kielich
    okr([(0,.275),(.04,.285),(.09,.21),(.20,.105),(.40,.080),(.56,.115),(.65,.220)],'beton'); okr([(.638,.415),(.660,.448),(.700,.450),(.720,.428)],'lastryko')
@mebel
def d_lawka_dach(): # cecha: dwa betonowe klocki o wciętych bokach, siedzisko z trzech grubych listew
    for s in (-1,1): bd(s*.66,.20,[(-.165,0),(-.165,.05),(-.115,.12),(-.115,.24),(-.175,.33),(-.175,.385),(.175,.385),(.175,.33),(.115,.24),(.115,.12),(.165,.05),(.165,0)],'beton',.012)
    for i,z in enumerate((-.132,0,.132)): bl(ob(0,z,1.0-.012*(i==1),.060,.03),.375,.45)
@mebel
def d_natrysk_dach(): # cecha: betonowa płetwa zawinięta u góry w daszek, spod którego patrzy sitko
    war(ob(0,0,.30,.21,.07),[(0,0),(.075,0),(.09,.012),(.090,.035),(.070,.05)],'lastryko',38); bd(0,.24,[(.05,.06),(.07,.40),(.09,2.02),(.05,2.13),(-.04,2.19),(-.145,2.20),(-.155,2.25),(-.14,2.34),(.05,2.36),(.16,2.28),(.20,2.12),(.20,.06)],'beton',.018)
    wal((0,2.225,-.085),'-y',[(.045,0),(.040,.055),(.105,.10),(.105,.125),(.085,.135)],'stal2',8,40); wal((0,1.12,.085),'-z',[(.060,0),(.055,.022),(.028,.030),(.028,.060),(.062,.066),(.056,.115),(0,.12)],'niebieski',8,40)
@mebel
def d_brodzik(): # cecha: rant z lastryka z zaokrągloną koroną, woda do kostek; wymiary i położenie jak w planie
    R=[(0,.84,1.29),(.05,.85,1.30),(.13,.80,1.25),(.16,.77,1.22),(.158,.66,1.11),(.07,.63,1.08)]; loft([(y,pierscien(a,c,.16)) for y,a,c in R],'lastryko',None,38); loft([(y,pierscien(a,a+.45,.16)) for y,a in ((.060,.640),(.105,.652))],*mk('blekit'),30); rzuc('d2-woda',1.5,'y')
@mebel
def d_pergola(): # cecha: słup rozszerza się w głowicę, belka leży w jej siodle, żebra są nacięte na belkę; słupy .32 co 4,4 m w z=±2,95 z planu
    for i in range(5):
        for s in (-1,1): x=-8.8+i*4.4; loft([(y,pierscien(a,c,.055,1,x,s*2.95)) for y,a,c in ((0,.20,.20),(.14,.20,.20),(.19,.16,.16),(2.22,.15,.15),(2.46,.27,.215),(2.69,.28,.225))],'beton',None,38)
    for s in (-1,1): fd(s*2.95,.36,[(-9.3,2.74),(-9.12,2.60),(9.12,2.60),(9.3,2.74),(9.3,2.96),(-9.3,2.96)],'beton',.025)
    for i in range(17): x=-8.8+i*1.1; bd(x,.17,[(-3.4,3.10),(-3.18,2.93),(-3.05,2.90),(-2.85,2.90),(-2.72,2.97),(2.72,2.97),(2.85,2.90),(3.05,2.90),(3.18,2.93),(3.4,3.10),(3.4,3.2),(-3.4,3.2)],'beton',.02)
@mebel
def d_ratownik(): # cecha: wysokie krzesło na rozkraczonych nogach, z przodu trzy szczeble drabiny
    T_=lambda y,t:.385-.075*y/1.2 if t==0 else .375-.115*y/1.2
    for s in (-1,1):
        for z in (-1,1): lo([[(s*(T_(y,0)+dx*.026),y,z*(T_(y,1))+dz*.030) for dx,dz in ((-1,-1),(1,-1),(1,1),(-1,1))] for y in (0,1.19)],'biel',30)
        x=T_(.55,0)*s; bd(x,.034,[(-.32,.52),(-.32,.58),(.32,.58),(.32,.52)],'biel',.006); bd(s*.325,.050,[(-.27,1.15),(-.285,1.42),(-.30,1.47),(.29,1.47),(.34,1.88),(.39,1.87),(.33,1.40),(.30,1.15),(.24,1.15),(.255,1.41),(-.215,1.41),(-.205,1.15)],'biel',.008)
    for y in (.29,.58,.87): z=-T_(y,1); w=T_(y,0)+.02; fd(z-.028,.056,[(-w,y-.026),(w,y-.026),(w,y+.026),(-w,y+.026)],'drewno',.006)
    bl(ob(0,-.005,.375,.315,.05),1.14,1.205); sied(ob(0,-.03,.285,.245,.06,(.012,0,0)),1.195,1.275,'niebieski'); [fd(0,.036,[(-.31,0),(.31,0),(.31,.16),(-.31,.16)],'drewno',.008,mac=(lambda p,y=y:(p[0],y+p[1],.290+(y+p[1]-1.40)*.115+p[2]))) for y in (1.50,1.70)]
def klepki(n): # każda klepka lady to osobna deska: słój pionowo, inny kawałek drewna
    P,F,_,_,kat,_=CZ[-1]; m=4*n+2; W_=lambda v,i:(.125+.25*((i*3+1)%4)+(-.145,-.075,.075,.145)[(v%m)%4]/1.2,P[v][1]/1.2+(i*.37)%1); U=[]
    for f in F:
        S=set((v%m)//4 for v in f if v%m<4*n); U.append([W_(v,min(S)) for v in f] if len(f)==4 and len(S)==1 and all(v%m<4*n for v in f) else plask(P,f,1.2))
    CZ[-1]=(P,F,'drewno',U,kat,None)
@mebel
def d_bar_dach(): # cecha: lada z pionowych klepek o falistym licu; moduł: końce równe, żeby stały jeden przy drugim; goście od -z
    ciag(2.17,[(-.155,.0),(-.155,.14),(.23,.14),(.23,0)],'szary3'); n=10; P=[]
    for i in range(n): x=-1.1+i*.22; P+=[(x+(.0 if i==0 else .010),-.160),(x+.035,-.225),(x+.185,-.225),(x+(.22 if i==n-1 else .210),-.160)]
    P+=[(1.1,-.110),(-1.1,-.110)]; lo([[(x,y,z) for x,z in P] for y in (.10,1.06)],'drewno',30); klepki(n)
    ciag(2.2,[(-.290,1.05),(-.305,1.065),(-.305,1.105),(-.285,1.12),(.275,1.12),(.295,1.105),(.295,1.065),(.275,1.05)],'listwa',kat=30); [bd(x,.045,[(-.13,.12),(-.13,1.06),(.265,1.06),(.265,.12)],'drewno',.0) for x in (-1.0725,0,1.0725)]; [ciag(2.15,[(-.125,y),(-.125,y+.045),(.25,y+.045),(.25,y)],'drewno') for y in (.13,.58)]
    wal((-1.1,.24,-.275),'x',[(.028,0),(.028,2.2)],'stal',8,45); [bd(x,.045,[(-.292,.215),(-.292,.262),(-.215,.30),(-.215,.18)],'stal2',.006) for x in (-.55,.55)]
@mebel
def d_bar_regal(): # cecha: szafka z czterema drzwiami, nad nią jedna wnęka z ukośnym daszkiem na butelki
    war(ob(0,.03,1.07,.19,.02),[(0,0),(.11,0)],'szary3'); D=[(-1.075+i*.54,-1.075+i*.54+.53,.12,.80) for i in range(4)]; skrzynia(-1.095,1.095,.09,.83,-.23,.245,D); [szuflada(*q,-.23,*mk('biel' if i in (1,2) else 'drewno'),'pion' if i%2==0 else 'pionl') for i,q in enumerate(D)]; bl(ob(0,-.007,1.10,.257,.02),.82,.91,'listwa')
    for s in (-1,1): bd(s*1.065,.055,[(-.0,.90),(.02,1.30),(-.03,1.80),(-.03,1.84),(.24,1.84),(.24,.90)],'drewno',.008)
    fd(.222,.030,[(-1.05,.90),(1.05,.90),(1.05,1.84),(-1.05,1.84)],'piasek',0); bd(0,2.2,[(-.055,1.82),(-.065,1.86),(-.045,1.90),(.235,1.90),(.248,1.88),(.248,1.82)],'drewno',.006); bd(0,2.09,[(.025,1.35),(.025,1.40),(.215,1.40),(.215,1.35)],'drewno',.005)
    B=lambda x,y,k,h=.30:wal((x,y-.005,.115),'y',[(.055,0),(.062,.015),(.062,h*.55),(.024,h*.74),(.024,h),(0,h+.003)],k,8,45)
    for x,k in ((-.86,'butelka'),(-.66,'piasek'),(-.46,'granat'),(.46,'musztarda'),(.66,'butelka'),(.86,'granat')): B(x,1.40,k,.33)
    for x,k in ((-.84,'granat'),(-.62,'musztarda')): B(x,.91,k,.34)
    m,c=mk('stal2'); loft([(y,ob(.52,-.02,a,d_,.05)) for y,a,d_ in ((.902,.29,.15),(.925,.31,.165),(.937,.31,.165),(.932,.285,.14))],m,c,38); [wal((x,.925,-.02),'y',[(.045,0),(.060,.10),(.070,.15),(.055,.15),(.040,.03)],'biel',8,45) for x in (.35,.52,.69)]
@mebel
def d_hoker_dach(): # cecha: odlana noga jak szpulka z pierścieniem na stopy, siedzisko w kształcie poduszki
    okr([(0,.195),(.03,.200),(.06,.12),(.11,.045),(.24,.038),(.26,.060),(.30,.060),(.32,.038),(.58,.042),(.69,.12)],'szary1'); obrecz((0,.28,0),'y',.150,.018,'metal'); wal((-.150,.28,0),'x',[(.014,0),(.014,.300)],'stal',6,45); wal((0,.28,-.150),'z',[(.0135,0),(.0135,.300)],'stal',6,45); m,c=mk('cegla'); warstwy(obrys(.185,.185,.075,luk=(.008,.008,.008)),[(.675,.035),(.700,.006),(.735,0),(.765,.014),(.785,.050)],m,c,55)
@mebel
def d_krzeslo_dach(): # cecha: noga tylna i oparcie z jednej wygiętej deski, trzy listwy siedziska, dwie oparcia
    for s in (-1,1): bd(s*.205,.036,[(-.235,0),(-.190,0),(-.165,.355),(.135,.355),(.195,0),(.240,0),(.195,.40),(.245,.785),(.205,.79),(.150,.425),(-.20,.425)],'biel',.007)
    for i in range(3): bl(ob(0,-.140+i*.124,.240,.056,.018),.417,.455)
    for y in (.53,.67): fd(0,.034,[(-.228,0),(.228,0),(.228,.105),(-.228,.105)],'drewno',.008,mac=lambda p,y=y:(p[0],y+p[1],.168+.135*(y+p[1]-.425)-.010+p[2]))
@wisi
@mebel
def d_kolo_rat(): # cecha: pękate koło w dwóch barwach na drewnianej desce, zawieszone na kołku
    n,m,R,r_=16,6,.265,.080; g=T((0,.35,-.012),'-z'); A=[g((cos(2*pi*(i+.5)/n)*(R+r_*cos(2*pi*j/m)),r_*.80*sin(2*pi*j/m),sin(2*pi*(i+.5)/n)*(R+r_*cos(2*pi*j/m)))) for i in range(n) for j in range(m)]
    F=[[i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j] for i in range(n) for j in range(m)]; ko=lambda i:'cegla' if i%4==1 else 'biel'
    for k in ('biel','cegla'): dodaj(A,[f for q,f in enumerate(F) if ko(q//m)==k],'kolory',None,50,K[k])
    fd(.055,.036,[(-.055,.02),(.055,.02),(.055,.66),(.03,.69),(-.03,.69),(-.055,.66)],'drewno',.008); bd(0,.05,[(.045,.50),(.045,.57),(-.09,.585),(-.115,.625),(-.135,.62),(-.12,.555),(-.08,.525)],'bordo',.006)
if __name__=='__main__': braki('D'); arkusz('D2')
