# świat Nugis, część A: parter i pierwsze piętro (recepcja, hol, kiosk, toalety, bar, fryzjer, biura, kuchnia, sala konferencyjna, klub, biblioteka, lekarz)
from baza2 import *; import W
D,KO,ME,LI,OB='drewno','kolory','metal','listwa','obicie'
BI,PS,PS2,CE,CE2,GR,NI,BL,MU,MU2,SA,BU,SA2,KR,MI,CN,PO,S1,S2,S3,BO,BO2=(K[q] for q in 'biel piasek piasek2 cegla cegla2 granat niebieski blekit musztarda musztarda2 szalwia butelka szalwia2 krem miod czern porcelana szary1 szary2 szary3 bordo bordo2'.split())
# ---------- własne narzędzia ----------
def zam(V,F,mat,k=None,kat=50):   # zamknięta bryła; sama pilnuje strony ścian
    V=np.array(V,float); v=sum(np.dot(V[f[0]],np.cross(V[f[i]],V[f[i+1]])) for f in F for i in range(1,len(f)-1)); dodaj(V,F if v>0 else [f[::-1] for f in F],mat,None,kat,k)
def ringi(R,mat,k=None,kat=50):   # kolejne przekroje (listy punktów 3D) z zaślepkami
    m=len(R[0]); zam([p for r in R for p in r],[[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(len(R)-1) for j in range(m)]+[list(range(m)),[(len(R)-1)*m+j for j in range(m)][::-1]],mat,k,kat)
def ciag(T,prof,mat,k=None,kat=50): ringi([[(x+nx*o,y,z+nz*o) for o,y in prof] for x,z,nx,nz in T],mat,k,kat)
def profil(P,x0,x1,mat,k=None,kat=50,f=0):   # przekrój [(z,y)] ciągnięty wzdłuż x; f: ścięcie końców
    c=np.mean(np.array(P,float),0); q=[(z-np.sign(z-c[0])*min(f,abs(z-c[0])),y-np.sign(y-c[1])*min(f,abs(y-c[1]))) for z,y in P]
    ringi(([[(x0,y,z) for z,y in q]] if f else [])+[[(x0+f,y,z) for z,y in P],[(x1-f,y,z) for z,y in P]]+([[(x1,y,z) for z,y in q]] if f else []),mat,k,kat)
def zebra(x0,x1,y0,y1,z0,z1,n,mat=D,k=None,a=.03,tyl=False):   # płyta z pionowymi półokrągłymi żłobkami na z0 (tyl: na z1)
    p=(x1-x0)/n; s=1 if tyl else -1; u,w=(z1,z0) if tyl else (z0,z1)
    P=[(x0+(i+q)*p,u+s*(o-1)*a) for i in range(n) for q,o in ((0,0),(.18,.72),(.5,1),(.82,.72))]+[(x1,u-s*a),(x1,w),(x0,w)]; ringi([[(x,y,z) for x,z in P] for y in (y0,y1)],mat,k,48)
def kb(x0,x1,y0,y1,z0,z1,k,r=.04,f=None,**q): bryla(x0,x1,y0,y1,z0,z1,KO,r,f,kolor=k,**q)
def kc(x0,x1,y0,y1,z0,z1,k,f=.01,mac=None,mat=KO):   # tani klocek ze ściętą górą (20 trójkątów): książki, paczki, listwy
    R=lambda y,o:(y,[(x1-o,z1-o),(x0+o,z1-o),(x0+o,z0+o),(x1-o,z0+o)]); loft([R(y0,0),R(y1-f,0),R(y1,f)],mat,k,30,mac)
def zam_os(x,y,z): return lambda p:(x+p[0],y+p[2],z-p[1])   # obrót bryły obrotowej przodem do -z
def tarcza(x,y,z,r,g=.03,mat=ME,k=None,n=12,s=.88): toczone([(r,0),(r,g*.6),(r*s,g),(0,g)],mat,k,n,mac=zam_os(x,y,z))
def kolo(x,y,z,r=.06,g=.045,mat=KO,k=CN,n=8): toczone([(r*.75,-g/2),(r,-g*.25),(r,g*.25),(r*.75,g/2)],mat,k,n,mac=lambda p:(x+p[1],y-p[0],z+p[2]),kat=40)
def kolka(px,pz,r=.06,g=.05): [kolo(sx*px,r,sz*pz,r,g) for sx in (-1,1) for sz in (-1,1)]
def korpus(w,h,d,Y,mat=D,k=None,y0=0,g=.055,kp=None):   # otwarty regał: boki, gruby wierzch, plecy, półki
    for s in (-1,1): bryla(s*(w/2-g/2-.015)-g/2,s*(w/2-g/2-.015)+g/2,y0,h-.04,-d/2+.01,d/2-.01,mat,.022,.01,kolor=k)
    bryla(-w/2,w/2,h-.075,h,-d/2,d/2,mat,.05,.024,kolor=k); klocek(-w/2+.05,w/2-.05,y0+.03,h-.05,d/2-.05,d/2-.02,mat,kp if kp is not None else k)
    for y in Y: klocek(-w/2+.05,w/2-.05,y-.045,y,-d/2+.02,d/2-.03,mat,k)
def stelaz(w,h,d,Y,k=S1,kn=S3,r=.028):   # metalowy regał otwarty z każdej strony: cztery słupki i grube półki
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*(w/2-r),0,sz*(d/2-r)),(sx*(w/2-r),h,sz*(d/2-r))],r,KO,kn,6)
    for y in Y: kb(-w/2+.012,w/2-.012,y-.05,y,-d/2+.012,d/2-.012,k,.03,.012)
def butla(x,y,z,k,h=.30,r=.048,ks=None,n=7): toczone([(r*.9,0),(r,.02),(r,h*.52),(r*.42,h*.72),(r*.42,h),(0,h)],KO,k,n,x,z,y,kat=60)
def sloj(x,y,z,k,h=.18,r=.06,kl=CN,n=8): toczone([(r*.85,0),(r,.02),(r,h*.78),(r*.8,h*.84)],KO,k,n,x,z,y,kat=60); toczone([(r*.88,h*.82),(r*.88,h),(0,h)],KO,kl,n,x,z,y)
def blat(w,d,y0,y1,mat=D,r=.14,k=None,f=.026): bryla(-w/2,w/2,y0,y1,-d/2,d/2,mat,r,f,kolor=k)
def stol(w,d,h): nogi(w/2-.12,d/2-.12,h-.07,g=.055,d=.036,rozchyl=.05); bryla(-w/2+.11,w/2-.11,h-.15,h-.07,-d/2+.11,d/2-.11,D,.05,.01); blat(w,d,h-.08,h)
def lustro(w,h,y,z=0,g=.05,mat=D,k=None,ob=.05,r=.09): # rama i szyba, z: plecy, wystaje w -z
    fr=lambda p:(p[0],p[2],z-p[1]); loft([(q,pierscien(w/2-o,h/2-o,r,2,0,y+h/2)) for q,o in ((0,.008),(g*.5,0),(g,.014),(g,ob),(g*.55,ob+.008))],mat,k,50,fr,True,False); loft([(g*.5,pierscien(w/2-ob,h/2-ob,r*.8,2,0,y+h/2)),(g*.56,pierscien(w/2-ob,h/2-ob,r*.8,2,0,y+h/2))],'szklo',None,50,fr,False)
def misa(hw,hd,y0,y1,cz=0,cx=0,k=PO,mat=KO,r=.6,dno=.5): h=y1-y0; loft([(y0+h*b,pierscien(hw*a,hd*a,min(hw,hd)*a*r,2,cx,cz)) for a,b in ((dno,0),(.88,.45),(1,.86),(.96,1),(.82,.97),(dno*.95,.35))],mat,k,80)
def kran(x,y,z,h=.18,w=.15,r=.024): rurka([(x,y,z),(x,y+h,z),(x,y+h+.025,z-w*.35),(x,y+h-.015,z-w)],[r,r*.92,r*.9,r*.9],n=8)
def kurek(x,y,z,k): toczone([(.016,0),(.016,.03),(.036,.035),(.034,.06),(0,.066)],KO,k,8,x,z,y)
def sofa(w,d,h,n,mat=OB,k=None):   # jak w_kanapa
    od=pochyl(.22,.36); a=w/2-.15; q=2*a/n; z=d/2
    for x in (-a,a):
        for s in (-1,1): noga(x,s*(z-.13),.22,g=.05,d=.034,rozchyl=.04)
    bryla(-a-.04,a+.04,.17,.30,-z+.04,z-.08,mat,.12,.04,kolor=k,kat=85)
    for i in range(n): poduszka(-a+i*q+.004,-a+(i+1)*q-.004,.28,.47,-z,z-.22,mat,.10,k,puch=.03)
    plyta([(-a,.22),(a,.22),(a+.02,h-.20),(a-.09,h),(-a+.09,h),(-a-.02,h-.20)],-z+.07,-z+.30,mat,k,.06,od,60)
    for s in (-1,1): bok(s*(w/2-.115),.18,[(-z,.21),(-z-.02,.50),(-z+.04,.62),(z-.26,.55),(z-.06,.46),(z-.06,.21)],mat,k,.045,60,.06)
def oparcie(w,y0,y1,z,g,k=None,mat=OB,mac=None,f=.045,sz=.72):   # kanciaste oparcie: szersze u góry, ścięte rogi
    h=y1-y0; plyta([(-w*.92,y0),(w*.92,y0),(w,y0+h*.62),(w*sz,y1),(-w*sz,y1),(-w,y0+h*.62)],-z-g/2,-z+g/2,mat,k,f,mac,60)
# ---------- recepcja: jedna lada z modułów o wspólnym przekroju ----------
def lada(tor,m,n):   # tor(t) -> (x,z,nx,nz); n żłobków, m odcinków łuku
    T=[tor(i/m) for i in range(m+1)]; V=[];F=[];U=[]; dl=n*.172
    for i in range(4*n+1): x,z,nx,nz=tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n)); o=(0,.034,.045,.034)[i%4]; V+=[(x+nx*o,.13,z+nz*o),(x+nx*o,1.05,z+nz*o)]
    for i in range(4*n): u,v=i*dl/(4*n)/1.2,(i+1)*dl/(4*n)/1.2; F.append([2*i,2*i+1,2*i+3,2*i+2]); U.append([(u,.11),(u,.87),(v,.87),(v,.11)])
    dodaj(V,F,D,U,48)
    ciag(T,[(-.002,.15),(-.002,1.05),(-.60,1.05),(-.60,.15)],D); ciag(T,[(.045,0),(.045,.12),(.03,.15),(-.57,.15),(-.57,0)],KO,CN)
    ciag(T,[(-.63,1.03),(-.63,1.11),(-.61,1.13),(.055,1.13),(.088,1.115),(.10,1.08),(.088,1.045),(.055,1.03)],LI,None,60)
prosta=lambda w:lambda t:(-w/2+w*t,-.265,0,-1)
def luk(t): a=t*pi/2; return (.65-1.2*cos(a),.65-1.2*sin(a),-cos(a),-sin(a))
@mebel
def a_lada_front(): lada(prosta(3.6),1,21)
@mebel
def a_lada_naroznik(): lada(luk,11,11)
@mebel
def a_lada_bok(): lada(prosta(1.24),1,7)
@mebel
def a_lada_koniec(): lada(prosta(.3),1,2)
def szafka3(x0,x1,z0,z1,h,ile=3,y0=.08):   # kontenerek z szufladami na bordowym cokole
    bryla(x0,x1,y0,h,z0,z1,D,.05,.02); bryla(x0+.03,x1-.03,0,y0+.01,z0+.04,z1-.04,LI,.03,.004); q=(h-y0-.04)/ile
    for i in range(ile): a=y0+.02+i*q; front(x0+.035,x1-.035,a+.008,a+q-.008,z0-.006); galka((x0+x1)/2,a+q/2,z0-.024,.028)
@mebel
def a_pulpit_recepcji():
    for s in (-1,1): a,b=sorted((s*.38,s*.92)); szafka3(a,b,-.17,.19,.70,2); bryla(s*1.70-.05,s*1.70+.05,.08,.70,-.18,.19,D,.04,.015); bryla(s*1.70-.035,s*1.70+.035,0,.09,-.15,.16,LI,.02,.004)
    bryla(-1.68,1.68,.40,.62,.10,.15,D,.01,.006,n=1); blat(3.6,.45,.68,.76,r=.07)
@mebel
def a_tablica_kluczy():   # 6x3 duże przegródki, duże okrągłe breloki, dwa listy
    w,h,q,v=2.82,1.87,.435,.545; klocek(-1.33,1.33,.03,1.80,.09,.15,D)
    for s in (-1,1): bryla(s*1.35-.05,s*1.35+.05,0,1.82,-.15,.16,D,.03,.012)
    bryla(-w/2,w/2,1.77,1.87,-.17,.17,D,.06,.03); bryla(-1.38,1.38,0,.09,-.16,.16,D,.04,.02)
    for i in range(1,6): x=-1.305+i*q; klocek(x-.022,x+.022,.06,1.80,-.13,.10,D)
    for j in (1,2): y=.075+j*v; klocek(-1.33,1.33,y,y+.045,-.135,.10,D)
    C=[NI,MU,BO2]; pusto={(1,0),(4,1),(3,2),(5,0)}
    for i in range(6):
        for j in range(3):
            x=-1.305+(i+.5)*q; y=.10+j*v
            if (i,j) in ((4,1),(1,0)): kb(x-.13,x+.13,y,y+.20,-.06,-.03,KR,.012,.004,n=1,mac=lambda p,y=y:(p[0],p[1]+.02,p[2]+.35*(p[1]-y))); 
            if (i,j) in pusto: continue
            kc(x-.024,x+.024,y+.375,y+.425,.02,.10,None,.01,None,ME); rurka([(x,y+.40,.03),(x,y+.30,.02)],.016,n=4); plyta([(x-.055,y+.03),(x+.055,y+.03),(x+.125,y+.18),(x+.055,y+.33),(x-.055,y+.33),(x-.125,y+.18)],-.045,.02,KO,C[j],.016); tarcza(x,y+.18,-.015,.05,.012,KO,KR,6)
@mebel
def a_szafka_recepcji():
    bryla(-1.17,1.17,.07,.79,-.145,.16,D,.05,.02,0,.006); bryla(-1.13,1.13,0,.08,-.11,.13,LI,.03,.004); blat(2.4,.34,.77,.85,r=.06)
    for i in range(4): x=-.8475+i*.565; front(x-.265,x+.265,.12,.74,-.150,g=.028,r=.05); galka(x+(.20 if i%2==0 else -.20),.56,-.175,.034)
@mebel
def a_krzeslo_obrotowe():
    for i in range(5): a=pi/2+i*2*pi/5; rurka([(0,.115,0),(cos(a)*.215,.075,sin(a)*.215)],[.034,.024],KO,CN,6); toczone([(.022,0),(.036,.02),(.036,.05),(.02,.07)],KO,CN,6,cos(a)*.215,sin(a)*.215)
    rurka([(0,.08,0),(0,.40,0)],[.036,.03],n=8); bryla(-.21,.21,.37,.43,-.20,.20,D,.09,.02); poduszka(-.23,.23,.41,.51,-.23,.21,r=.10,puch=.025)
    rurka([(0,.39,.10),(0,.42,.235),(0,.66,.26)],.026,ME,n=7); oparcie(.225,.58,.90,.20,.075,f=.026,mac=pochyl(.14,.6))
jak('a_lampka','w_lampka',sk=(1.1,1.2,1.1)); jak('a_telefon','w_telefon')
@wisi
@mebel
def a_ksiega():
    kb(-.27,.27,0,.022,-.18,.18,BO,.025,.008)
    for s in (-1,1): X=[(s*.004,.02),(s*.004,.046),(s*.06,.074),(s*.15,.074),(s*.245,.05),(s*.245,.02)]; ringi([[(x,y,z) for x,y in X] for z in (-.155,.155)],KO,KR,60)
    rurka([(.09,.088,-.10),(.17,.086,.10)],[.006,.013],KO,GR,6); klocek(-.018,.018,.05,.062,-.20,.10,KO,BO2)
@wisi
@mebel
def a_dzwonek(): toczone([(.062,0),(.066,.012),(.055,.024),(0,.024)],KO,CN,12); toczone([(.052,.02),(.054,.034),(.042,.062),(.018,.078),(0,.08)],ME,None,12,kat=80); toczone([(.009,.074),(.009,.092),(.018,.096),(.016,.108),(0,.112)],ME,None,8,kat=80)
@wisi
@mebel
def a_kartoteka():
    bryla(-.15,.15,0,.14,-.17,.17,D,.03,.016); galka(0,.07,-.168,.026)
    for i,k in enumerate((NI,MU,CE)): z=-.10+i*.095; kb(-.115,.115,.12,.20,z-.032,z+.032,KR,.01,.004,n=1); x=-.06+i*.06; kb(x-.04,x+.04,.18,.245,z-.014,z+.014,k,.01,.008,n=1)
@wisi
@mebel
def a_zegar():
    n=8; c=.45; toczone([(.43,0),(.45,.02),(.45,.055),(.43,.075),(.39,.075),(.375,.05)],D,None,n,mac=zam_os(0,c,.035),kat=50); a=lambda i:2*pi*i/n+pi/n; R=.385; V=[(0,c,-.02)]+[(cos(a(i))*R,c+sin(a(i))*R,-.02) for i in range(n)]
    dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)],'zegar',[[(.5,.5),(.5-cos(a(i+1))*.48,.5+sin(a(i+1))*.48),(.5-cos(a(i))*.48,.5+sin(a(i))*.48)] for i in range(n)]); tarcza(0,c,-.022,.03,.014,KO,BO,8)
# ---------- hol ----------
@mebel
def a_wozek_bagazowy():
    kolka(.21,.40,.08,.06); bryla(-.30,.30,.145,.215,-.525,.525,D,.10,.024); kb(-.26,.26,.205,.24,-.48,.48,CE,.08,.014)
    for s in (-1,1): rurka([(-.25,.19,s*.43),(-.25,1.25,s*.43),(-.21,1.50,s*.43),(-.10,1.63,s*.43),(.10,1.63,s*.43),(.21,1.50,s*.43),(.25,1.25,s*.43),(.25,.19,s*.43)],.027,n=7); galka(0,1.655,s*.43,.036,os_='y')
    rurka([(0,1.63,-.43),(0,1.63,.43)],.024,n=6)
def walizka(x0,x1,y0,y1,z0,z1,k,kp=MI,uch=True):
    c,l=(x0+x1)/2,x1-x0; kb(x0,x1,y0,y1,z0,z1,k,.06,.045)
    for s in (-1,1): x=c+s*l*.27; kb(x-.028,x+.028,y0-(.0 if uch else 0),y1+.008,z0-.01,z1+.01,kp,.045,.04)
    if uch: rurka([(c-.09,y1-.02,(z0+z1)/2),(c-.07,y1+.05,(z0+z1)/2),(c+.07,y1+.05,(z0+z1)/2),(c+.09,y1-.02,(z0+z1)/2)],.018,KO,kp,6)
@mebel
def a_walizka(): walizka(-.30,.30,0,.42,-.11,.11,CE2); [bryla(s*.162-.035,s*.162+.035,.27,.33,-.135,-.11,ME,.012,.008,n=1) for s in (-1,1)]
@mebel
def a_pulpit_portiera():
    bryla(-.24,.24,0,.09,-.19,.20,LI,.03,.006); zebra(-.255,.255,.08,1.04,-.215,.21,3,a=.03)
    T=lambda v:(v[0],v[1]-.18*v[2],v[2]); bryla(-.30,.30,1.03,1.11,-.25,.25,LI,.07,.026,mac=T); klocek(-.15,.15,1.10,1.122,-.16,.15,KO,KR,T); bryla(-.20,.20,1.095,1.135,.17,.205,D,.012,.008,n=1,mac=T)
@mebel
def a_dywan_okragly():
    n=24; a=1.75; h=.022; c=lambda j,r=.465:(.5+cos(2*pi*j/n)*r,.5+sin(2*pi*j/n)*r); P=lambda r,y:[(cos(2*pi*i/n)*r,y,sin(2*pi*i/n)*r) for i in range(n)]
    dodaj([(0,h,0)]+P(a-.03,h)+P(a,0),[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i] for i in range(n)],'dywan',[[(.5,.5),c(i+1),c(i)] for i in range(n)]+[[c(i),c(i+1),c(i+1,.455),c(i,.455)] for i in range(n)],35)
@mebel
def a_wycieraczka():
    kb(-1.4,1.4,0,.024,-.9,.9,S3,.06,.01)
    for i in range(5): x=-1.33+i*.532; kb(x+.012,x+.52,.018,.034,-.83,.83,PS2 if i%2==0 else MI,.03,.008,n=1)
@mebel
def a_popielnica(): toczone([(.095,0),(.10,.025),(.13,.26),(.12,.46)],KO,GR,10,kat=60); toczone([(.135,.45),(.14,.47),(.135,.50),(.09,.58),(.03,.61),(0,.61)],KO,KR,10,kat=70); galka(0,.60,0,.03,os_='y'); kb(-.065,.065,.485,.545,-.137,-.07,CN,.02,.012,n=1)
@mebel
def a_stojak_gazety():
    for s in (-1,1): ringi([[(x,y,z) for y,z in ((0,-.18),(0,.18),(1.38,.18),(1.45,.14),(1.45,.04),(1.38,0))] for x in (s*.37-.03,s*.37+.03)],D)
    C=[(CE,KR,NI),(MU,GR,PS),(BL,CE2,SA)]
    for i in range(3):
        y=.10+i*.43; z=-.165+i*.055; T=lambda v,y=y:(v[0],v[1],v[2]+.24*(v[1]-y)); bryla(-.36,.36,y,y+.05,z,.17,D,.01,.008,n=1); bryla(-.36,.36,y+.02,y+.12,z,z+.035,D,.01,.01,n=1); klocek(-.36,.36,y+.03,y+.42,z+.115,z+.14,D,None,T)
        for j in range(3): x=-.228+j*.228; kb(x-.10,x+.10,y+.04,y+.36,z+.055,z+.095,C[i][j],.012,.006,n=1,mac=T); klocek(x-.07,x+.07,y+.20,y+.31,z+.048,z+.06,KO,(KR if C[i][j] not in (KR,PS) else CE),T)
@mebel
def a_lawka():
    od=pochyl(.22,.38)
    for x in (-.68,.68):
        for z in (-.15,.15): noga(x,z,.31,g=.05,d=.034,rozchyl=.05)
    bryla(-.86,.86,.27,.34,-.24,.22,D,.06,.02)
    for i in range(3): x=-.59+i*.59; poduszka(x-.29,x+.29,.32,.47,-.275,.15,r=.09,puch=.02); oparcie(.28,.38,.83,.145,.13,mac=lambda p,x=x:od((p[0]+x,p[1],p[2])))
@mebel
def a_donica():
    toczone([(.17,0),(.185,.03),(.225,.40),(.245,.41),(.245,.48),(.205,.48),(.20,.44)],'lastryko',None,10,kat=50); toczone([(.203,.43),(0,.46)],KO,8,10)
    rurka([(0,.42,0),(.03,.85,.01),(-.01,1.28,0)],[.03,.024,.016],KO,MI,6)
    for i in range(12): a=i*2.4; t=i/11; y=.72+t*.58; lisc_duzy((.02,y,0),a,.42+.9*t**2,.29-.02*t,.155,16 if i%3 else 17)
@wisi
@mebel
def a_tablica_pieter():
    fr=lambda p:(p[0],p[2],.03-p[1]); loft([(q,pierscien(.40-o,.55-o,.08,2,0,.55)) for q,o in ((0,.008),(.04,0),(.07,.014),(.07,.05),(.045,.056))],D,None,50,fr,True,False); loft([(q,pierscien(.35,.50,.06,2,0,.55)) for q in (.04,.047)],KO,GR,50,fr,False)
    for i,l in enumerate((.36,.26,.40,.30,.38)): y=.21+i*.17; tarcza(-.23,y,-.014,.045,.02,KO,MU if i==3 else KR,8); kb(-.13,-.13+l,y-.03,y+.03,-.034,-.012,KR,.012,.008,n=1)
@mebel
def a_kabina_tel():
    for s in (-1,1): bryla(s*.415-.035,s*.415+.035,.08,2.12,-.44,.44,D,.03,.012); bryla(s*.415-.045,s*.415+.045,0,.12,-.44,.44,LI,.03,.01); bok(s*.415,.084,[(-.30,1.12),(-.34,1.20),(-.34,1.88),(-.30,1.96),(.26,1.96),(.30,1.88),(.30,1.20),(.26,1.12)],'szklo',None,.008)
    bryla(-.40,.40,.02,2.12,.36,.44,D,.01,.01,n=1); kb(-.33,.33,.14,.86,.335,.37,NI,.05,.012); bryla(-.45,.45,2.08,2.20,-.45,.45,D,.12,.045); toczone([(.12,2.05),(.16,2.09)],'swiatlo',None,10)
    bryla(-.39,.39,.92,1.0,.04,.38,D,.06,.024); kb(.08,.30,.99,1.05,.10,.30,CE,.02,.012,n=1)
    kb(-.21,.12,1.22,1.72,.24,.37,CN,.05,.03); tarcza(-.0,1.42,.245,.085,.03,KO,PO); tarcza(-.0,1.42,.218,.034,.014,KO,BO2,8); rurka([(-.13,1.66,.20),(-.13,1.62,.165),(-.13,1.36,.165),(-.13,1.32,.20)],[.042,.03,.03,.042],KO,CN,8); bryla(-.15,-.11,1.47,1.51,.17,.25,ME,.008,.006,n=1); rurka([(-.13,1.33,.19),(-.10,1.10,.17),(.0,1.07,.19),(.05,1.25,.27)],.014,KO,CN,5)
# ---------- okienka, kiosk, szatnia ----------
@mebel
def a_lada_okienka():   # przód do obsługi: szuflady pośrodku, wnęki po bokach
    klocek(-.782,.782,.05,.93,.165,.215,D); blat(1.6,.5,.92,1.0,r=.07)
    for x in (-.75,.75): bryla(x-.035,x+.035,.06,.94,-.20,.21,D,.02,.01)
    szafka3(-.29,.29,-.20,.17,.94,3); 
    for s in (-1,1): a,b=sorted((s*.28,s*.75)); klocek(a,b,.05,.12,-.19,.18,D); klocek(a,b,.48,.53,-.18,.18,D); klocek(a,b,0,.06,-.15,.17,LI)
    kb(-.66,-.38,.115,.33,-.13,.12,PS2,.03,.02); kb(.38,.66,.525,.72,-.13,.12,CE,.03,.02)
@mebel
def a_hoker():
    nogi(.11,.11,.72,g=.042,d=.030,rozchyl=.08); q=.165
    for a in range(4): c,s=cos(a*pi/2),sin(a*pi/2); f=lambda x,z:(x*c-z*s,.27,x*s+z*c); rurka([f(-q+.005,-q+.005),f(q-.005,-q+.005)],.018,ME,n=6)
    toczone([(.15,.70),(.17,.72),(.17,.75)],D,None,10); toczone([(.16,.74),(.195,.765),(.195,.80),(.15,.83),(0,.835)],OB,None,12,kat=80)
    rurka([(-.13,.74,.10),(-.135,.92,.155)],.018,ME,n=6); rurka([(.13,.74,.10),(.135,.92,.155)],.018,ME,n=6); oparcie(.19,.84,1.0,.165,.06,f=.022)
jak('a_krzeslo','w_krzeslo')
def plaszcz(x,k,h=.92,y=1.50):
    loft([(y+a,pierscien(b,c,min(b,c)*.8,2,x)) for a,b,c in ((-h,.085,.23),(-h*.52,.07,.18),(-.14,.075,.20),(-.03,.05,.13),(.0,.02,.04))],KO,k,75)
    for s in (-1,1): rurka([(x,y-.09,s*.17),(x,y-.32,s*.235),(x,y-.60,s*.245)],[.05,.055,.05],KO,k,6,kat=75)
    rurka([(x,y-.02,0),(x,y+.10,0)],.012,n=5)
@mebel
def a_wieszak_plaszcze():
    for s in (-1,1): bryla(s*1.04-.045,s*1.04+.045,0,.09,-.30,.30,D,.04,.02); rurka([(s*1.04,.05,0),(s*1.04,1.78,0)],[.042,.034],D,n=8)
    bryla(-1.10,1.10,1.76,1.83,-.20,.20,D,.07,.022); rurka([(-1.04,1.58,0),(1.04,1.58,0)],.024,n=6); rurka([(-1.04,.17,0),(1.04,.17,0)],.028,D,n=6)
    for x,k,h in ((-.80,GR,1.0),(-.55,PS2,.88),(-.30,CE,.95),(.05,SA,.85),(.62,MU2,.95),(.86,NI,.9)): plaszcz(x,k,h)
    toczone([(.17,1.82),(.175,1.84),(.10,1.85),(.09,1.93),(.06,1.95),(0,1.94)],KO,S3,10,.45,0,kat=60); toczone([(.103,1.847),(.10,1.88)],KO,KR,10,.45,0)
@mebel
def a_wieszak_stojacy():
    rurka([(0,.12,0),(0,1.0,0),(0,1.66,0)],[.04,.032,.03],D,n=8); toczone([(.03,1.64),(.05,1.68),(.045,1.73),(0,1.755)],D,None,8,kat=70)
    for i in range(4): a=pi/4+i*pi/2; c,s=cos(a),sin(a); rurka([(0,.24,0),(c*.13,.17,s*.13),(c*.27,.021,s*.27)],[.034,.036,.03],D,n=4); rurka([(0,1.42,0),(c*.14,1.45,s*.14),(c*.21,1.57,s*.21)],[.022,.022,.018],D,n=6); toczone([(.018,-.03),(.034,0),(.02,.03),(0,.034)],D,None,8,c*.215,s*.215,1.585,kat=70)
@mebel
def a_regal_kiosk():
    Y=(.10,.52,.94,1.42); korpus(1.8,2.0,.35,Y); klocek(-.85,.85,0,.07,-.14,.14,LI)
    C=[(CE,NI,KR,MU,GR),(BL,MU,GR,CE2,PS)]
    for q,y in enumerate(Y[2:]):
        T=lambda v,y=y:(v[0],v[1],v[2]+.34*(v[1]-y)); bryla(-.84,.84,y-.03,y+.07,-.172,-.14,D,.01,.01,n=1)
        for i in range(5): x=-.66+i*.33; k=C[q][i]; kc(x-.135,x+.135,y,y+.38,-.115,-.08,k,.008,T); klocek(x-.09,x+.09,y+.17,y+.32,-.125,-.11,KO,KR if k not in (KR,PS) else CE,T)
    for x,w,h,k in ((-.60,.44,.26,PS2),(-.12,.40,.20,CE),(.36,.46,.28,KR)): kb(x-w/2,x+w/2,.09,.09+h,-.13,.10,k,.03,.018,n=1)
    for i in range(3): sloj(-.68+i*.22,.52,-.02,(MU,BL,CE)[i],.26,.085,KR)
    kb(.02,.38,.51,.73,-.13,.10,GR,.03,.018,n=1); kb(.44,.78,.51,.68,-.13,.10,PS2,.03,.018,n=1)
@mebel
def a_regal_mag():
    Y=(.14,.70,1.26,1.88); stelaz(1.8,1.9,.5,Y); C=[(CE,GR,PS2),(MI,NI,CE2),(BO,PS2,GR)]
    for j,y in enumerate(Y[:3]):
        for i in range(3):
            if (i,j)==(1,2): continue
            x=-.55+i*.55; h=(.36,.32,.38)[(i+j)%3]; k=C[j][i]; kb(x-.245,x+.245,y-.004,y+h,-.17,.17,k,.05,.035,n=1); q=KR if k!=PS2 else MI
            for s in (-1,1): kc(x+s*.13-.024,x+s*.13+.024,y-.003,y+h+.008,-.18,.18,q,.01)
            uchwyt(x,y+h*.6,-.165,.14,.017,KO,q)
# ---------- toalety ----------
jak('a_sedes','w_wc',sk=(1,.98,1)); jak('a_umywalka','w_umywalka',sk=(1,.91,1)); jak('a_kosz','w_kosz',sk=(1,1.15,1),k34=S2)
@wisi
@mebel
def a_lustro(): lustro(.5,.7,0,.03,.055,r=.10)
@wisi
@mebel
def a_pisuar():
    plyta([(-.17,.06),(.17,.06),(.18,.50),(.14,.60),(0,.635),(-.14,.60),(-.18,.50)],-.165,-.07,KO,PO,.025,kat=60)
    loft([(y,pierscien(a,b,min(a,b)*.8,3,0,c)) for y,a,b,c in ((0,.07,.07,.06),(.05,.12,.115,.03),(.18,.165,.155,0),(.29,.185,.175,-.02),(.32,.178,.168,-.02),(.30,.14,.13,-.02),(.14,.09,.08,.0))],KO,PO,80)
    rurka([(0,.52,.09),(0,.52,.03),(0,.46,.02)],[.028,.028,.03],n=8); galka(0,.555,.075,.032)
# ---------- bary i kawiarnia ----------
@mebel
def a_lada_baru():   # moduł: końce równe, żeby się stykały
    klocek(-.6,.6,0,.14,-.15,.25,KO,CN); klocek(-.6,.6,.13,1.03,-.18,.27,D)
    for i in range(3): x=-.4+i*.4; loft([(q,pierscien(.197-o,.40-o,.06,2,x,.58)) for q,o in ((0,0),(.03,0),(.055,.03),(.068,.09))],OB,None,85,lambda p:(p[0],p[2],-.178-p[1]),False)
    profil([(.30,1.01),(.30,1.08),(.28,1.10),(-.27,1.10),(-.295,1.085),(-.305,1.055),(-.295,1.025),(-.27,1.01)],-.6,.6,LI,None,60)
    rurka([(-.6,.20,-.285),(.6,.20,-.285)],.027,n=8)
    for x in (-.4,.4): rurka([(x,.20,-.285),(x,.20,-.17)],.02,n=6)
@mebel
def a_kredens_baru():
    bryla(-.67,.67,0,.09,-.15,.17,LI,.03,.004); bryla(-.69,.69,.08,.86,-.175,.19,D,.05,.02,0,.006); bryla(-.70,.70,.84,.92,-.20,.20,LI,.06,.024)
    for i in range(2): s=2*i-1; a,b=sorted((s*.02,s*.64)); front(a,b,.14,.80,-.182,g=.03,r=.05); galka(s*.10,.58,-.21,.034)
    for s in (-1,1): bryla(s*.66-.035,s*.66+.035,.90,2.04,-.05,.18,D,.02,.01)
    bryla(-.70,.70,2.02,2.10,-.08,.20,D,.05,.024); klocek(-.65,.65,.90,2.04,.15,.185,D); klocek(-.625,.625,.95,2.0,.135,.155,'szklo'); bryla(-.64,.64,1.44,1.50,-.04,.15,D,.01,.01,n=1)
    for x,k,h in ((-.46,BU,.38),(-.23,MU2,.33),(.0,GR,.38),(.23,CE,.32),(.46,MI,.38)): butla(x,.91,.05,k,h,.058)
    for x,k in ((-.46,KR),(-.24,KR),(-.02,KR)): toczone([(.05,0),(.06,.13),(.05,.13),(.04,.03)],KO,BL,8,x,.05,1.50)
    butla(.24,1.495,.05,PS2,.36,.058); butla(.46,1.495,.05,NI,.33,.058)
@mebel
def a_kanapa(): sofa(2.2,.70,.86,3,KO,GR)
@mebel
def a_stolik_bar(): toczone([(.20,0),(.205,.025),(.15,.05),(.045,.085),(.038,.28),(.045,.53),(.12,.545)],D,None,10,kat=60); toczone([(.27,.53),(.30,.55),(.30,.585),(.275,.61),(0,.61)],LI,None,14)
@mebel
def a_puf(): nogi(.12,.12,.16,g=.042,d=.03,rozchyl=.04); bryla(-.21,.21,.13,.43,-.21,.21,OB,.11,.055,-.03,0,kat=50); pod_(-.17,.17,.36,.435,-.17,.17,OB,.09,None,None,.012); galka(0,.44,0,.024,LI,None,'y')
@wisi
@mebel
def a_kasa():
    kb(-.20,.20,0,.13,-.21,.21,CN,.04,.02); front(-.17,.17,.025,.105,-.212,KO,.02,.02,S3); galka(0,.065,-.228,.022)
    profil([(-.17,.11),(-.17,.155),(.02,.29),(.17,.29),(.19,.27),(.19,.11)],-.18,.18,KO,KR,40,.015)
    T=lambda p:(p[0],.15+p[1]+(p[2]+.17)*.71,p[2]-p[1]*.55)
    for i in range(4):
        for j in range(3): x=-.12+i*.08; z=-.135+j*.052; kc(x-.028,x+.028,0,.035,z-.020,z+.020,S3 if i<3 else BO2,.008,T)
    kb(-.14,.14,.27,.41,.04,.17,CE,.04,.03,n=2)
    for a,b in ((.045,.0),(.165,.012)): klocek(-.105,.105,.31,.375,a-.012,a+.012,'swiatlo')
    rurka([(.17,.20,.08),(.225,.20,.08),(.225,.29,.03)],.019,n=6); toczone([(.018,-.025),(.032,0),(.018,.025),(0,.028)],KO,BO,8,.225,.028,.30)
@wisi
@mebel
def a_ekspres():   # kolbowy: korpus, wysunięta głowica, dwie kolby, taca, duży zegar
    kb(-.29,.29,0,.07,-.21,.20,CN,.05,.02); bryla(-.27,.27,.06,.36,.02,.19,ME,.04,.02); profil([(-.17,.31),(-.20,.34),(-.19,.44),(-.13,.49),(.17,.49),(.20,.46),(.20,.31)],-.30,.30,KO,KR,60,.025)
    klocek(-.24,.24,.068,.082,-.18,.01,ME)
    for s in (-1,1):
        toczone([(.04,.225),(.055,.24),(.055,.32)],ME,None,10,s*.14,-.09); rurka([(s*.14,.26,-.12),(s*.14,.25,-.18),(s*.14,.235,-.27)],[.014,.022,.024],KO,CN,7); toczone([(.028,0),(.04,.03),(.046,.075),(.036,.075),(.025,.03)],KO,PO,8,s*.14,-.09,.08,kat=70)
        galka(s*.235,.395,-.192,.03,KO,BO2); toczone([(.034,0),(.05,.07),(.04,.07),(.025,.02)],KO,PO,8,s*.16,.05,.488,kat=70)
    tarcza(0,.395,-.19,.066,.025,ME); tarcza(0,.395,-.212,.05,.008,KO,PO); rurka([(0,.395,-.223),(.026,.42,-.223)],.006,KO,BO,5)
    toczone([(.034,0),(.05,.07),(.04,.07),(.025,.02)],KO,PO,8,0,.05,.488,kat=70)
jak('a_stolik_kaw','w_stol',sk=(.89,1,.89))
def ciasto(x,y,z,k,kg,r=.13): toczone([(r*1.12,0),(r*1.12,.012),(r,.014),(r,.10)],KO,k,10,x,z,y); toczone([(r*1.03,.085),(r*1.03,.115),(r*.85,.13),(0,.13)],KO,kg,10,x,z,y,kat=70); toczone([(.02,.12),(.032,.15),(0,.175)],KO,BO2 if kg!=CE else KR,7,x,z,y,kat=80)
@mebel
def a_witryna():
    kb(-.57,.57,0,.12,-.24,.27,CN,.04,.01); bryla(-.60,.60,.10,.82,-.28,.29,D,.05,.02,0,.006); kb(-.60,.60,.79,.87,-.30,.30,BI,.06,.024)
    for i in range(3): x=-.38+i*.38; front(x-.175,x+.175,.17,.74,-.284,KO,.03,.05,KR)
    klocek(-.55,.55,.86,1.30,.255,.28,'szklo'); kb(-.60,.60,1.28,1.36,-.10,.30,BI,.06,.026); kb(-.55,.55,1.075,1.11,-.06,.26,BI,.02,.01,n=1); klocek(-.45,.45,1.265,1.285,-.02,.10,'swiatlo')
    for s in (-1,1): rurka([(s*.565,.85,-.26),(s*.565,1.0,-.255),(s*.565,1.20,-.15),(s*.565,1.31,-.05)],.022,n=6); rurka([(s*.565,.85,.265),(s*.565,1.31,.265)],.022,n=6); klocek(s*.565-.006,s*.565+.006,1.08,1.105,-.17,.26,ME)
    for i,(k,g) in enumerate(((MI,KR),(PS2,CE),(MI,PS))): ciasto(-.36+i*.36,.868,-.07,k,g,.135)
    for i,(k,g) in enumerate(((PS,MU),(CE,KR),(PS2,MI))): toczone([(.10,0),(.105,.03),(.08,.10),(0,.115)],KO,g,8,-.36+i*.36,.10,1.108,kat=70)
# ---------- fryzjer ----------
@mebel
def a_stanowisko_fryz():
    for sx in (-1,1): noga(sx*.48,-.10,.52,g=.05,d=.034,rozchyl=.05); noga(sx*.48,.12,.52,g=.05,d=.034,rozchyl=.05)
    bryla(-.56,.56,.50,.69,-.16,.19,D,.05,.02); blat(1.2,.4,.67,.75,LI,.07)
    for s in (-1,1): a,b=sorted((s*.02,s*.52)); front(a,b,.53,.66,-.166); galka(s*.27,.595,-.185,.028)
    lustro(1.02,1.245,.735,.19,.06,ob=.13,r=.14)
    for s in (-1,1):
        for y in (1.02,1.38,1.74): toczone([(.036,0),(.05,.025),(.036,.06),(0,.07)],'swiatlo',None,8,mac=zam_os(s*.445,y,.133),kat=80)
    butla(-.46,.745,.04,NI,.23,.045); butla(-.34,.745,.02,MU,.18,.042); sloj(.46,.745,.03,BL,.15,.055,S2); rurka([(.10,.763,-.08),(.24,.763,-.03)],[.014,.018],KO,CN,6); kb(.21,.33,.748,.785,-.045,.0,CN,.01,.008,n=1)
@mebel
def a_fotel_fryz():
    toczone([(.27,0),(.275,.03),(.20,.06),(.06,.09),(.05,.36)],ME,None,12,0,.03,kat=60); bryla(-.24,.24,.33,.40,-.22,.24,KO,.08,.02,kolor=CN); poduszka(-.255,.255,.38,.55,-.27,.20,r=.10,puch=.03)
    od=pochyl(.22,.5); oparcie(.265,.42,.94,.21,.16,mac=od); rurka([(0,.85,.30),(0,.99,.33)],.02,n=6); oparcie(.155,.92,1.10,.31,.10,f=.032)
    for s in (-1,1): bok(s*.31,.10,[(-.24,.62),(-.24,.70),(-.18,.75),(.10,.72),(.20,.68),(.20,.63)],KO,CN,.028); rurka([(s*.31,.66,-.10),(s*.27,.38,-.02)],.024,n=6); rurka([(s*.14,.36,-.16),(s*.14,.17,-.40)],.022,n=6)
    bryla(-.21,.21,.13,.19,-.52,-.33,ME,.05,.02,mac=lambda v:(v[0],v[1]-.25*(v[2]+.42),v[2]))
@mebel
def a_myjka():   # fotel tyłem do misy z wycięciem na szyję
    kb(-.18,.18,0,.68,.24,.50,PO,.10,.02,zw=-.12); misa(.31,.25,.60,.88,.29,k=PO,dno=.55); kb(-.27,.27,.78,.93,.45,.57,PO,.04,.03); kran(0,.90,.50,.10,.16); [kurek(s*.16,.915,.51,k) for s,k in ((-1,BO2),(1,NI))]
    toczone([(.21,0),(.215,.03),(.14,.055),(.045,.08),(.04,.34)],ME,None,10,0,-.24); bryla(-.22,.22,.30,.37,-.44,-.04,KO,.08,.02,kolor=CN); poduszka(-.25,.25,.35,.50,-.57,-.06,KO,.10,NI,puch=.03)
    oparcie(.25,.38,.87,-.095,.13,NI,KO,pochyl(.28,.46))
    for s in (-1,1): bok(s*.29,.09,[(-.48,.36),(-.50,.60),(-.44,.66),(-.14,.60),(-.04,.52),(-.04,.36)],KO,NI,.028)
@mebel
def a_suszarka():   # fotel pod wielką kopułą na wysięgniku
    [noga(sx*.21,z,.32,g=.045,d=.032,rozchyl=.04) for sx in (-1,1) for z in (-.32,.06)]
    poduszka(-.25,.25,.30,.48,-.39,.06,r=.10,puch=.03); oparcie(.26,.34,.94,.09,.14,mac=pochyl(.10,.46))
    for s in (-1,1): bok(s*.30,.115,[(-.37,.28),(-.39,.58),(-.33,.65),(.02,.59),(.14,.50),(.14,.28)],f=.034)
    toczone([(.15,0),(.155,.03),(.10,.055),(.03,.08)],ME,None,10,0,.30); rurka([(0,.05,.30),(0,1.30,.30),(0,1.44,.24),(0,1.47,.08)],[.028,.028,.028,.03],n=8)
    toczone([(.205,1.10),(.255,1.09),(.275,1.13),(.27,1.33),(.17,1.50),(0,1.53)],KO,KR,8,0,-.06,kat=40); CZ[-1]=(CZ[-1][0],CZ[-1][1][:-1],*CZ[-1][2:]) ; toczone([(0,1.38),(.14,1.32),(.21,1.095)],KO,S3,14,0,-.06,kat=70)
    toczone([(.274,1.15),(.284,1.165),(.284,1.21),(.272,1.225)],KO,CE,8,0,-.06); toczone([(.05,-.03),(.06,-.02),(.06,.05),(.045,.07)],KO,CE,8,0,.27,1.30,kat=50)
# ---------- biura ----------
jak('a_biurko','w_biurko')
@mebel
def a_biurko_szefa():
    for s in (-1,1): a,b=sorted((s*.40,s*.86)); szafka3(a,b,-.37,.37,.69,3)
    bryla(-.42,.42,.30,.64,.20,.26,D,.01,.008,n=1); blat(1.8,.85,.68,.77,r=.12); kb(-.40,.40,.762,.782,-.33,.12,GR,.06,.008)
@mebel
def a_szafa_akt():   # u góry segregatory, na dole drzwi
    korpus(1.0,1.9,.45,(.70,1.27)); bryla(-.46,.46,.08,.70,-.18,.19,D,.02,.01); bryla(-.45,.45,0,.09,-.17,.18,LI,.03,.004)
    for s in (-1,1): a,b=sorted((s*.012,s*.43)); front(a,b,.12,.65,-.184,g=.03,r=.05); galka(s*.08,.42,-.212,.032)
    C=[(NI,NI,GR,GR,CE,CE),(CE,PS2,PS2,NI,GR)]
    for q,y in enumerate((.70,1.27)):
        for i,k in enumerate(C[q]): x=-.35+i*.136; kc(x-.06,x+.06,y-.003,y+.40,-.15,.12,k,.01); klocek(x-.036,x+.036,y+.20,y+.32,-.157,-.14,KO,KR)
@mebel
def a_sejf():
    kb(-.35,.35,0,.10,-.26,.30,CN,.05,.01); kb(-.40,.40,.07,1.35,-.28,.35,BU,.09,.05); fr=lambda p:(p[0],p[2],-.27-p[1])
    loft([(q,pierscien(.325-o,.55-o,.08,2,0,.71)) for q,o in ((-.03,0),(.05,0),(.075,.025))],KO,BU,60,fr,False); loft([(q,pierscien(.25-o,.475-o,.06,2,0,.71)) for q,o in ((.06,0),(.082,.006))],KO,SA,60,fr,False)
    for y in (.36,1.06): rurka([(-.335,y-.09,-.31),(-.335,y+.09,-.31)],.034,n=7)
    tarcza(.03,.66,-.35,.05,.06,ME); [rurka([(.03-cos(a)*.15,.66-sin(a)*.15,-.395),(.03+cos(a)*.15,.66+sin(a)*.15,-.395)],.018,n=6) for a in (pi/6,pi/2,5*pi/6)]
    n=8; R=lambda r,z:[(.03+cos(2*pi*i/n)*r,.66+sin(2*pi*i/n)*r,z) for i in range(n)]; T=[R(.145,-.395),R(.165,-.375),R(.185,-.395),R(.165,-.415)]; zam([p for t in T for p in t],[[j*n+i,((j+1)%4)*n+i,((j+1)%4)*n+(i+1)%n,j*n+(i+1)%n] for j in range(4) for i in range(n)],ME,None,80)
    tarcza(.03,1.0,-.35,.07,.04,KO,KR); rurka([(.03,1.0,-.392),(.03,1.045,-.392)],.008,KO,CN,5)
@mebel
def a_centrala():   # łącznica: pulpit, tablica z dużymi gniazdami, trzy grube sznury
    bryla(-.56,.56,0,.10,-.03,.26,LI,.03,.004); bryla(-.60,.60,.08,1.45,.0,.30,D,.06,.03,0,.006); bryla(-.60,.60,.68,.76,-.30,.05,D,.07,.024)
    for s in (-1,1): noga(s*.50,-.22,.70,g=.045,d=.032,rozchyl=.03)
    fr=lambda p:(p[0],p[2],.0-p[1]); loft([(q,pierscien(.53-o,.285-o,.05,1,0,1.10)) for q,o in ((-.02,0),(.02,0),(.03,.012))],KO,GR,50,fr,False)
    for j in range(3):
        for i in range(6): x=-.42+i*.168; y=.92+j*.18; lit=(i,j) in ((1,2),(4,1),(3,2),(0,0)); tarcza(x,y,-.027,.048,.022,'swiatlo' if lit else KO,None if lit else PS2,7,.8)
    for (a,b,j),k in zip(((-.36,-.252,1),(.02,.252,0),(.36,.084,1)),(CE2,MU,BL)):
        y=.92+j*.18; m=(a+b)/2; toczone([(.032,0),(.032,.03),(.02,.045),(0,.045)],KO,CN,7,a,-.16,.755); rurka([(a,.79,-.16),(a,.87,-.18),(m,.90,-.20),(b,y-.05,-.13),(b,y,-.09),(b,y,-.035)],[.015,.015,.015,.015,.022,.022],KO,k,6)
@wisi
@mebel
def a_maszyna():
    profil([(-.18,0),(-.18,.05),(-.02,.12),(.04,.15),(.15,.15),(.18,.12),(.18,0)],-.19,.19,KO,SA,50,.02)
    T=lambda p:(p[0],.05+p[1]+(p[2]+.18)*.4375,p[2])
    for j,n in enumerate((4,5,4)):
        for i in range(n): x=(i-(n-1)/2)*.066; z=-.148+j*.05; kc(x-.025,x+.025,-.004,.028,z-.018,z+.018,KR,.007,T)
    rurka([(-.185,.165,.09),(.185,.165,.09)],.034,KO,CN,8); [toczone([(.026,0),(.036,.008),(.036,.03),(.026,.036)],KO,S3,8,mac=lambda p,s=s:(s*(.183+p[1]),.165-s*p[0],.09+p[2])) for s in (-1,1)]
    kb(-.125,.125,.14,.27,.105,.122,BI,.006,.004,n=1,mac=lambda p:(p[0],p[1],p[2]+.25*(p[1]-.15)))
@wisi
@mebel
def a_lampa_biurkowa():
    toczone([(.085,0),(.09,.02),(.07,.04),(.02,.05)],KO,NI,10,0,.08); rurka([(0,.03,.08),(0,.22,.13),(0,.38,.05),(0,.375,-.03)],[.016]*4,ME,n=7)
    M=lambda p:(p[0],.33+p[1]*.94-.34*p[2]*.6,-.07+p[2]*.94+.2*p[1]); toczone([(.085,-.045),(.115,-.06),(.11,-.03),(.06,.05),(.03,.08),(0,.085)],KO,NI,10,mac=M,kat=70); toczone([(.05,-.07),(.055,-.045)],'swiatlo',None,8,mac=M)
@wisi
@mebel
def a_papiery(): kb(-.15,.12,0,.035,-.12,.10,PS2,.012,.006,n=1); kb(-.12,.14,.03,.065,-.10,.12,BI,.01,.006,n=1,mac=lambda v:(v[0]+.14*v[2],v[1],v[2]-.14*v[0])); rurka([(-.05,.075,-.05),(.06,.075,.05)],[.007,.013],KO,CE,6)
# ---------- kuchnia i zaplecze ----------
@mebel
def a_kuchnia():
    kb(-1.16,1.16,0,.10,-.35,.38,CN,.03,.004); kb(-1.2,1.2,.08,.84,-.36,.40,BI,.05,.025); bryla(-1.2,1.2,.82,.89,-.40,.40,ME,.05,.02)
    for i in range(3):
        x=-.78+i*.78; front(x-.33,x+.33,.14,.62,-.366,KO,.03,.06,BI); loft([(q,pierscien(.21-o,.11-o,.04,1,x,.34)) for q,o in ((0,0),(.006,.012))],'szklo',None,60,lambda p:(p[0],p[2],-.396-p[1]),False); uchwyt(x,.555,-.392,.40,.02)
        for s in (-1,1): galka(x+s*.18,.72,-.362,.042,KO,CN)
        for z in (-.18,.18): toczone([(.15,0),(.15,.022),(.12,.032),(.045,.024),(0,.024)],KO,CN,10,x,z,.882)
@wisi
@mebel
def a_okap():
    P=lambda hw,hd,z=0:pierscien(hw,hd,.06,1,0,z); loft([(0,P(1.24,.44)),(.0,P(1.29,.49)),(.03,P(1.30,.50)),(.15,P(1.30,.50)),(.18,P(1.28,.48)),(.62,P(.46,.28,.16)),(1.29,P(.45,.28,.16))],ME,None,40)
    kb(-1.32,1.32,.05,.12,-.52,.52,NI,.08,.02)
    for i in range(3): x=-.8+i*.8; kb(x-.34,x+.34,-.012,.02,-.34,.34,S3,.04,.01,n=1)
@wisi
@mebel
def a_garnek():
    toczone([(.13,0),(.145,.02),(.15,.17),(.16,.18),(.16,.195)],KO,NI,12,kat=60); toczone([(.155,.19),(.15,.205),(.08,.235),(0,.24)],KO,NI,12,kat=70); toczone([(.02,.23),(.022,.25),(.036,.262),(.03,.285),(0,.29)],KO,CN,8,kat=70)
    for s in (-1,1): rurka([(s*.13,.14,-.045),(s*.19,.145,-.035),(s*.19,.145,.035),(s*.13,.14,.045)],.015,KO,CN,6)
@mebel
def a_stol_rob():
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*.74,0,sz*.27),(sx*.74,.84,sz*.27)],.032,KO,BI,8)
    bryla(-.80,.80,.82,.90,-.325,.325,ME,.06,.024); kb(-.77,.77,.19,.25,-.30,.30,BI,.04,.016); kb(-.70,-.08,.62,.84,-.28,.20,BI,.03,.015); front(-.67,-.11,.645,.81,-.284,KO,.025,.03,BI); galka(-.39,.73,-.305,.034)
    toczone([(.14,0),(.155,.03),(.16,.24),(.145,.26),(0,.28)],ME,None,10,-.40,0,.245,kat=60); toczone([(.10,0),(.20,.13),(.215,.14),(.19,.14),(.09,.03)],KO,CE2,10,.05,0,.245,kat=60); toczone([(.13,0),(.14,.03),(.14,.30),(.12,.33),(0,.33)],KO,KR,10,.48,0,.245,kat=60)
@mebel
def a_zlew():
    kb(-.66,.66,0,.10,-.27,.29,CN,.03,.004); kb(-.69,.69,.08,.76,-.30,.32,BI,.05,.02)
    for i in range(2): s=2*i-1; a,b=sorted((s*.02,s*.64)); front(a,b,.13,.68,-.306,KO,.03,.06,BI); galka(s*.12,.52,-.333,.034)
    for s in (-1,1): c=s*.35; loft([(y,pierscien(a,b,q,2,c,z)) for y,a,b,q,z in ((.74,.35,.325,.03,0),(.88,.35,.325,.03,0),(.90,.335,.31,.03,0),(.90,.285,.225,.08,-.04),(.87,.275,.215,.08,-.04),(.765,.245,.185,.08,-.04))],ME,None,50); toczone([(.035,0),(.035,.006),(0,.006)],KO,S3,8,c,-.04,.765)
    bryla(-.70,.70,.88,1.0,.27,.325,ME,.02,.018,n=1); kran(0,.89,.235,.24,.22,.028); [kurek(s*.13,.895,.235,k) for s,k in ((-1,BO2),(1,NI))]
jak('a_lodowka','w_lodowka',sk=(1.25,1.27,1.15))
@mebel
def a_chlodnia():
    kb(-1.17,1.17,0,.10,-1.10,1.17,CN,.06,.01); kb(-1.2,1.2,.08,2.05,-1.13,1.2,BI,.12,.06); fr=lambda p:(p[0],p[2],-1.13-p[1])
    for y in (.70,1.38): kb(-1.215,1.215,y-.03,y+.03,-1.145,1.215,BL,.13,.012)
    loft([(q,pierscien(.56-o,.93-o,.12,2,0,1.02)) for q,o in ((-.02,0),(.02,0),(.03,.012))],ME,None,50,fr,False); loft([(q,pierscien(.47-o,.84-o,.12,2,0,1.02)) for q,o in ((.01,0),(.08,0),(.11,.035))],KO,BI,60,fr,False)
    for y in (.50,1.55): bryla(-.58,-.32,y-.05,y+.05,-1.27,-1.21,ME,.02,.015,n=1)
    rurka([(.32,1.26,-1.23),(.32,1.24,-1.30),(.32,.92,-1.30),(.32,.90,-1.23)],.03,n=8); tarcza(0,1.45,-1.235,.12,.03,ME); tarcza(0,1.45,-1.262,.095,.008,KO,PO); rurka([(0,1.45,-1.274),(-.05,1.50,-1.274)],.01,KO,NI,5)
    kb(-.10,1.0,2.02,2.36,-.60,.30,S1,.08,.04); kb(.0,.90,2.10,2.29,-.615,-.56,CN,.02,.01,n=1); [bryla(-.01,.91,y,y+.028,-.635,-.59,ME,.01,.008,n=1) for y in (2.115,2.18,2.245)]
@mebel
def a_regal_spiz():
    Y=(.12,.58,1.04,1.50); korpus(1.2,1.9,.45,Y); klocek(-.55,.55,0,.08,-.17,.19,LI)
    kb(-.52,-.18,.115,.46,-.15,.13,PS2,.09,.07,pek=.02); kb(-.13,.21,.115,.40,-.15,.13,KR,.09,.07,pek=.02); toczone([(.11,0),(.14,.12),(.12,.24),(.125,.26),(0,.26)],KO,CE2,8,.38,0,.12,kat=60)
    for i,k in enumerate((CE,MU,CE)): sloj(-.40+i*.235,.58,-.02,k,.28,.10,KR)
    kb(.26,.52,.575,.82,-.14,.12,NI,.02,.012,n=1)
    for x,r,h,k in ((-.38,.13,.24,S1),(-.06,.11,.30,CE),(.20,.11,.30,CE),(.43,.09,.20,MU2)): toczone([(r,0),(r,h),(r*.9,h+.01),(0,h+.01)],KO,k,9,x,-.01,1.04)
    kb(-.52,-.10,1.495,1.74,-.14,.13,PS2,.03,.02,n=1); sloj(.08,1.50,0,MI,.24,.095,KR); sloj(.33,1.50,0,PS,.24,.095,KR)
@mebel
def a_waga():
    kb(-.30,.30,0,.13,-.40,.26,S3,.08,.03); kb(-.25,.25,.12,.145,-.35,.15,S1,.05,.01); bryla(-.07,.07,.08,.86,.22,.35,KO,.04,.02,kolor=NI)
    toczone([(.20,0),(.215,.03),(.215,.10),(.195,.13),(.17,.13),(.165,.105)],KO,NI,14,mac=zam_os(0,.96,.35),kat=60); toczone([(.17,.10),(.17,.112),(0,.112)],KO,PO,14,mac=zam_os(0,.96,.35))
    rurka([(0,.96,.23),(.07,1.07,.23)],.012,KO,BO2,5); tarcza(0,.96,.24,.026,.022,KO,CN,8)
    for i in range(5): a=pi/2+(i-2)*pi/3.4; klocek(-.01,.01,-.022,.022,.226,.24,KO,CN,lambda p,a=a:(cos(a)*(.135+p[1])-sin(a)*p[0],.96+sin(a)*(.135+p[1])+cos(a)*p[0],p[2]))
@mebel
def a_skrzynki():
    for i in range(3):
        y=i*.28
        for s in (-1,1):
            for t in (-1,1): klocek(s*.262-.022,s*.262+.022,y,y+.27,t*.162-.022,t*.162+.022,D)
            for q in (.02,.155): kc(-.30,.30,y+q,y+q+.105,s*.19-.018,s*.19+.018,None,.008,None,D); klocek(s*.288-.014,s*.288+.014,y+q,y+q+.105,-.175,.175,D)
        klocek(-.27,.27,y+.03,y+(.24 if i<2 else .20),-.17,.17,KO,MI)
    for i in range(6): toczone([(.04,-.06),(.082,-.02),(.08,.03),(.04,.065),(0,.07)],KO,(MU,CE2,MU,CE2,MU,CE2)[i],8,-.17+(i%3)*.17,-.08+(i//3)*.16,.79,kat=80)
@mebel
def a_wozek_plat():
    kolka(.21,.36,.08,.06); bryla(-.30,.30,.145,.225,-.5,.5,D,.08,.026); rurka([(-.24,.20,-.44),(-.24,.86,-.46),(-.18,.94,-.465),(.18,.94,-.465),(.24,.86,-.46),(.24,.20,-.44)],.027,n=7); rurka([(-.24,.55,-.45),(.24,.55,-.45)],.022,n=6); rurka([(-.13,.94,-.465),(.13,.94,-.465)],.034,KO,CE,8)
@mebel
def a_zsyp():
    kb(-.35,.35,.01,3.28,-.19,.23,BI,.08,.004); kb(-.38,.38,0,.12,-.215,.25,BO,.09,.02); kb(-.38,.38,3.20,3.3,-.215,.25,S1,.09,.02); fr=lambda p:(p[0],p[2],-.21-p[1])
    fr=lambda p:(p[0],p[2],-.19-p[1]); loft([(q,pierscien(.29-o,.36-o,.08,2,0,1.10)) for q,o in ((-.02,0),(.03,0),(.04,.012))],KO,S3,60,fr,False); loft([(q,pierscien(.24-o,.31-o,.07,2,0,1.10)) for q,o in ((.02,0),(.055,0),(.07,.02))],ME,None,60,fr,False)
    uchwyt(0,1.30,-.255,.28,.024,KO,CN); [bryla(s*.14-.05,s*.14+.05,.76,.84,-.255,-.20,KO,.02,.015,n=1,kolor=S3) for s in (-1,1)]
@mebel
def a_zlew_gosp():
    kb(-.12,.12,0,.52,.05,.22,PO,.06,.01); misa(.31,.255,.42,.68,-.01,k=PO,r=.35,dno=.7); kb(-.30,.30,.60,.98,.20,.255,PO,.02,.02,n=1); rurka([(0,.86,.21),(0,.87,.12),(0,.84,.02)],[.028,.024,.024],n=8)
    for s,k in ((-1,BO2),(1,NI)): galka(s*.15,.86,.205,.036,KO,k)
    toczone([(.095,0),(.10,.02),(.13,.25),(.14,.255),(.14,.28),(.12,.28),(.09,.05)],KO,MU,10,-.14,-.17,kat=60); rurka([(-.27,.265,-.17),(-.25,.35,-.20),(-.14,.385,-.215),(-.03,.35,-.20),(-.01,.265,-.17)],.011,n=5)
@mebel
def a_wozek_sprz():
    kolka(.17,.34,.07,.05); kb(-.25,.25,.125,.19,-.45,.45,S3,.08,.022)
    rurka([(-.21,.17,.40),(-.21,.95,.40),(-.15,1.02,.41),(.15,1.02,.41),(.21,.95,.40),(.21,.17,.40)],.025,n=7); [rurka([(s*.21,.17,.02),(s*.21,.60,.02)],.022,n=6) for s in (-1,1)]
    kb(-.24,.24,.57,.63,-.0,.42,S1,.04,.016); kb(-.20,.20,.18,.44,.06,.36,PS2,.04,.025,n=1)
    kb(-.185,.185,.62,.73,.04,.36,NI,.06,.04,kat=85); kb(-.175,.175,.725,.83,.05,.35,BI,.06,.04,kat=85)
    toczone([(.13,0),(.14,.02),(.175,.28),(.19,.285),(.19,.32),(.165,.32),(.15,.24)],KO,MU,10,0,-.23,.18,kat=60); toczone([(.152,.41),(0,.415)],KO,BL,10,0,-.23)
    rurka([(.05,.36,-.24),(.11,1.10,-.16)],.018,D,n=6); toczone([(.12,.36),(.11,.44),(.05,.54),(.02,.56)],KO,KR,8,.055,-.235,kat=70)
# ---------- pierwsze piętro ----------
@mebel
def a_podium(): bryla(-3.17,3.17,0,.09,-1.07,1.07,LI,.04,.004); bryla(-3.2,3.2,.07,.15,-1.1,1.1,D,.06,.026)
@mebel
def a_stol_prez():   # żłobkowany front do sali (+z), prezydium siedzi od -z
    zebra(-1.96,1.96,.10,.70,.12,.27,22,a=.03,tyl=True); bryla(-1.94,1.94,0,.12,.13,.24,LI,.02,.004)
    for x in (-1.90,0,1.90): bryla(x-.045,x+.045,.06,.70,-.24,.15,D,.03,.012); bryla(x-.03,x+.03,0,.07,-.21,.15,LI,.02,.004)
    blat(4.2,.7,.68,.76,r=.12)
    for x in (-1.45,0,1.45): kb(x-.13,x+.13,.757,.772,-.24,.10,KR,.012,.005,n=1)
    for x in (-.72,.72): toczone([(.05,0),(.07,.03),(.065,.065),(.035,.085),(.04,.095),(0,.095)],KO,BL,8,x,.05,.758,kat=70); toczone([(.032,0),(.038,.075),(.03,.075),(.02,.02)],KO,PO,8,x+.14,-.02,.758)
@mebel
def a_mownica():   # mówca od -z, żłobki do sali (+z)
    bryla(-.25,.25,0,.09,-.19,.20,LI,.03,.006); zebra(-.255,.255,.08,1.02,-.17,.21,3,a=.03,tyl=True)
    T=lambda v:(v[0],v[1]+.20*v[2],v[2]); bryla(-.30,.30,1.0,1.08,-.25,.25,D,.07,.026,mac=T); klocek(-.15,.15,1.07,1.092,-.13,.14,KO,KR,T); bryla(-.20,.20,1.065,1.105,-.20,-.165,D,.012,.008,n=1,mac=T)
    rurka([(.21,1.10,.17),(.21,1.15,.16),(.17,1.185,.06)],.013,n=6); toczone([(.02,-.03),(.032,0),(.03,.035),(0,.05)],KO,CN,8,mac=lambda p:(.165+p[0],1.187+p[2],.05-p[1]),kat=70)
@wisi
@mebel
def a_ekran():
    kb(-1.38,1.38,.13,1.72,-.012,.012,KR,.01,.004,n=1); [kb(-1.42,1.42,a,b,-.018,.018,S3,.01,.006,n=1) for a,b in ((.10,.18),(1.62,1.72))]; [kb(s*1.385-.035,s*1.385+.035,.12,1.70,-.017,.017,S3,.01,.006,n=1) for s in (-1,1)]
    bryla(-1.50,1.50,1.68,1.82,-.07,.07,D,.05,.045,kat=70); rurka([(-1.42,.12,0),(1.42,.12,0)],.034,D,n=8); rurka([(0,.11,-.01),(0,.05,-.01)],.012,n=5); toczone([(.02,0),(.034,.025),(.02,.055)],KO,BO,8,0,-.01)
@mebel
def a_rzutnik():
    for sx in (-1,1):
        for sz in (-1,1): noga(sx*.18,sz*.27,.70,g=.045,d=.032,rozchyl=.05)
    blat(.55,.78,.68,.76,r=.10); bryla(-.19,.19,.26,.31,-.29,.29,D,.06,.016); kb(-.13,.11,.75,1.03,-.20,.20,SA,.05,.035)
    toczone([(.06,0),(.06,.10),(.075,.105),(.075,.17),(.06,.17),(.055,.14)],ME,None,10,mac=zam_os(-.02,.91,-.19)); toczone([(.058,.138),(.058,.15),(0,.155)],'szklo',None,10,mac=zam_os(-.02,.91,-.19))
    X=lambda y,z:(lambda p:(.12+p[1],y-p[0],z+p[2]))
    for z,y in ((-.15,1.10),(.17,1.10)):
        for a in (0,.055): toczone([(.145,a),(.145,a+.016)],KO,KR,12,mac=X(y,z))
        toczone([(.10,.012),(.10,.06)],KO,CN,10,mac=X(y,z)); toczone([(.032,-.06),(.032,.085),(0,.09)],KO,CE,8,mac=X(y,z))
    bryla(.0,.10,.97,1.12,-.17,.19,KO,.03,.03,kolor=SA); [toczone([(.018,0),(.034,.006),(.032,.03),(0,.034)],KO,BO,8,mac=lambda p,z=z:(-.13-p[1],.88+p[0],z+p[2])) for z in (-.08,.06)]
@mebel
def a_bilard():
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*.52,.56,sz*1.10),(sx*.56,0,sz*1.16)],[.11,.07],D,n=8)
    bryla(-.69,.69,.50,.76,-1.32,1.32,D,.10,.03); kb(-.66,.66,.70,.775,-1.29,1.29,BU,.03,.004)
    for s in (-1,1): bryla(s*.71-.065,s*.71+.065,.72,.84,-1.40,1.40,D,.05,.03); bryla(-.68,.68,.72,.838,s*1.335-.065,s*1.335+.065,D,.03,.03)
    for s in (-1,1):
        for c in (-1,1): kb(s*.625-.04,s*.625+.04,.76,.82,c*.62-.53,c*.62+.53,SA,.02,.015,n=1)
        kb(-.53,.53,.76,.82,s*1.25-.04,s*1.25+.04,SA,.02,.015,n=1)
    for sx in (-1,1):
        for z in (-1.27,0,1.27): toczone([(.095,.74),(.10,.850),(.085,.864),(.07,.848),(0,.848)],KO,CN,10,sx*(.64 if z else .67),z)
    B=[(0,-.62,PO)]+[(-.047*j+.094*i,.50+.082*j,k) for (i,j),k in zip(((0,0),(0,1),(1,1),(0,2),(1,2),(2,2)),(MU,GR,CN,NI,MU,GR))]
    for x,z,k in B: toczone([(.022,0),(.045,.028),(.045,.06),(.022,.085),(0,.09)],KO,k,8,x,z,.772,kat=85)
    rurka([(.42,.79,-1.0),(.14,.79,.28)],[.02,.010],KO,MU2,6); rurka([(.42,.79,-1.0),(.354,.79,-.70)],[.0225,.0205],KO,CN,6)
@wisi
@mebel
def a_lampa_bilard():
    bryla(-.035,.035,.32,.39,-.78,.78,D,.03,.02); [rurka([(0,.36,s*.52),(0,1.62,s*.52)],.016,n=6) for s in (-1,1)]; [toczone([(.03,1.56),(.07,1.62),(.07,1.64)],ME,None,8,0,s*.52) for s in (-1,1)]
    for z in (-.63,0,.63): toczone([(.24,0),(.26,.0),(.265,.03),(.17,.17),(.07,.27),(.045,.34),(0,.34)],KO,BU,12,0,z,kat=60); toczone([(.10,-.03),(.14,.0),(.13,.03)],'swiatlo',None,10,0,z,kat=70)
@mebel
def a_stojak_kije():
    bryla(-.50,.50,0,.10,-.075,.075,D,.03,.02); klocek(-.44,.44,.06,1.22,.035,.065,D); bryla(-.50,.50,1.16,1.26,-.065,.075,D,.03,.02); [bryla(s*.46-.035,s*.46+.035,.05,1.20,-.03,.07,D,.02,.01,n=1) for s in (-1,1)]
    for i,x in enumerate((-.34,-.22,.22,.34)): rurka([(x,.08,-.03),(x,.62,-.03)],[.026,.022],KO,(CN,GR,GR,CN)[i],7); rurka([(x,.60,-.03),(x,1.54,-.03)],[.0205,.013],KO,MU2,7); toczone([(.014,1.53),(.014,1.57),(0,1.575)],KO,PO,6,x,-.03)
    q=[(cos(a)*.17,.82+sin(a)*.17,.0) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]
    [rurka([q[i],q[(i+1)%3]],.018,KO,CE,6) for i in range(3)]; [toczone([(.022,0),(.036,.012),(.036,.03),(.022,.045)],KO,CE,6,mac=zam_os(x,y,.02)) for x,y,_ in q]; galka(0,.955,.04,.026)
    for i,k in enumerate((MU,GR,PO)): toczone([(.022,0),(.045,.028),(.045,.06),(.022,.085),(0,.09)],KO,k,8,-.10+i*.10,-.01,.095,kat=85)
@mebel
def a_stol_brydz():
    W.w_stol(); kb(-.37,.37,.742,.758,-.37,.37,BU,.10,.006)
    for x,z,k,a in ((-.16,-.02,NI,8),(.06,.04,PO,-15),(.17,-.04,PO,12),(0,-.27,PO,4),(-.05,.27,PO,-6)): M=obrot_y(a,x,0,z); kb(-.045,.045,.754,.80 if k==NI else .770,-.065,.065,k,.012,.004,n=1,mac=M)
    for x,z,a in ((.05,-.24,20),): M=obrot_y(a,x,0,z); kb(-.045,.045,.756,.778,-.065,.065,PO,.012,.004,n=1,mac=M)
@mebel
def a_komoda():
    nogi(.35,.13,.17,g=.05,d=.034,rozchyl=.04); bryla(-.43,.43,.13,.80,-.185,.19,D,.06,.03,0,.010); blat(.9,.42,.78,.86,r=.08)
    for i in range(3): a=.175+i*.20; front(-.38,.38,a,a+.185,-.194,r=.04); [galka(s*.20,a+.092,-.214,.03) for s in (-1,1)]
jak('a_regal_ksiazki','w_regal',sk=(1,1.1,1))
@mebel
def a_stol_czyt(): stol(1.6,.9,.76)
@mebel
def a_kozetka():
    for x in (-.80,0,.80):
        for s in (-1,1): rurka([(x,.46,s*.24),(x+(.03 if x>0 else -.03 if x<0 else 0),0,s*.27)],[.03,.026],n=7)
    kb(-.97,.97,.43,.51,-.32,.32,BI,.06,.024); poduszka(-1.0,.44,.49,.64,-.35,.35,KO,.08,SA,puch=.02); T=lambda v:(v[0],v[1]+.24*(v[0]-.44),v[2]); poduszka(.45,1.0,.49,.64,-.35,.35,KO,.08,SA,T,.02); bryla(.55,.95,.44,.60,-.20,.20,KO,.02,.01,kolor=BI,n=1)
    pod_(-.93,.36,.53,.67,-.365,.365,KO,.06,BI,None,.008)
@mebel
def a_szafka_lek():
    korpus(.8,1.7,.4,(.66,1.14),KO,BI,kp=BL); kb(-.36,.36,.08,.68,-.19,.16,BI,.03,.02); kb(-.34,.34,0,.09,-.15,.16,S2,.03,.004)
    for s in (-1,1): a,b=sorted((s*.008,s*.335)); front(a,b,.12,.61,-.192,KO,.028,.05,BI)
    for s in (-1,1): galka(s*.29,.36,-.216,.026)
    kb(-.10,.10,.335,.395,-.245,-.20,NI,.01,.01,n=1); kb(-.03,.03,.265,.465,-.244,-.20,NI,.01,.01,n=1)
    for j,y in enumerate((.66,1.14)):
        for i in range(3): x=-.22+i*.22; k=((MU2,BL,PO),(PO,CE2,MU2))[j][i]; sloj(x,y,-.02,k,(.28,.20,.25)[(i+j)%3],.075,S3 if k!=S3 else CN)
@mebel
def a_waga_lek():
    kb(-.20,.20,0,.10,-.27,.20,PO,.08,.03); kb(-.15,.15,.09,.115,-.22,.08,S3,.05,.01); kb(-.05,.05,.06,1.34,.13,.23,PO,.04,.02)
    kb(-.21,.21,1.32,1.38,.09,.15,PO,.02,.018,n=1); kb(.03,.10,1.29,1.42,.07,.17,NI,.02,.018,n=1); kb(-.13,-.08,1.30,1.40,.075,.165,CE,.015,.012,n=1); kb(-.06,.06,1.26,1.36,.12,.24,PO,.03,.02)
    rurka([(.0,1.30,.20),(.0,1.50,.20)],.018,n=6); rurka([(0,1.50,.21),(0,1.50,-.10)],.018,n=6); tarcza(0,1.12,.135,.075,.03,KO,PO); 
@mebel
def a_stolik_zab():
    kolka(.25,.15,.045,.04)
    for sx in (-1,1):
        for sz in (-1,1): rurka([(sx*.25,.07,sz*.15),(sx*.25,.80,sz*.15)],.024,n=6)
    for y in (.26,.76): loft([(y+a,pierscien(.30-o,.21-o,.06,2)) for a,o in ((-.03,.02),(0,0),(.045,0),(.05,.012),(.02,.02))],KO,BI,60)
    sloj(-.17,.775,.04,MU2,.16,.055,CN); sloj(-.04,.775,.07,BL,.13,.05,S2); toczone([(.05,0),(.085,.045),(.09,.045),(.07,.045),(.045,.015)],ME,None,10,.13,-.02,.78)
    toczone([(.065,-.13),(.075,-.12),(.075,.12),(.065,.13)],KO,PO,10,mac=lambda p:(-.02+p[1],.355-p[0],p[2]),kat=70); 
@mebel
def a_regal_posciel():
    Y=(.12,.75,1.38,1.98); stelaz(1.2,2.0,.45,Y,BI,S2); C=[((BI,NI),(PS,BI),(BL,BI)),((NI,BI),(BI,BL),(BI,PS)),((BI,PS),(NI,BI),(BI,NI))]
    for j,y in enumerate(Y[:3]):
        for i in range(3):
            x=-.355+i*.355
            for q,k in enumerate(C[j][i]): a=y-.004+q*.165; kb(x-.165+q*.008,x+.165-q*.008,a,a+.175,-.17,.17,k,.035,.045,n=1,kat=60)
@mebel
def a_stos_krzesel():
    od=lambda p:(p[0],p[1],p[2])
    for i in range(4):
        y=.175*i; z=-.035*i+.03
        for s in (-1,1): rurka([(s*(.21-.002*i),y,z-.21),(s*.18,y+.40,z-.16)],[.026,.034],D,n=6); rurka([(s*.20,y,z+.25),(s*.18,y+.42,z+.19),(s*.17,y+.70,z+.235)],[.026,.034,.028],D,n=6)
        bryla(-.225,.225,y+.37,y+.43,z-.21,z+.21,D,.06,.018,n=1); bryla(-.21,.21,y+.42,y+.485,z-.20,z+.17,OB,.06,.022,n=1,kat=85) if i<3 else poduszka(-.21,.21,y+.42,y+.49,z-.20,z+.17,r=.08,puch=.02)
        oparcie(.22,y+(.66 if i<3 else .58),y+.84,z+.22,.06,None,D,lambda p,y=y:(p[0],p[1],p[2]+.15*(p[1]-y-.7)),.02,.74)
@mebel
def a_stos_stolow():
    kolka(.74,.21,.07,.06); kb(-.86,.86,.125,.19,-.30,.30,S3,.06,.022)
    for s in (-1,1): rurka([(s*.83,.17,-.22),(s*.83,.84,-.22),(s*.83,.90,-.16),(s*.83,.90,.16),(s*.83,.84,.22),(s*.83,.17,.22)],.027,n=7)
    for i in range(4): z=-.195+i*.13; plyta([(-.74,.18),(.74,.18),(.77,.22),(.77,1.0),(.70,1.09),(-.70,1.09),(-.77,1.0),(-.77,.22)],-z-.032,-z+.032,D,f=.016)
    for i in range(3): z=-.13+i*.13; [rurka([(s*.55,.24,z),(s*.55,.98,z)],.026,KO,CN,6) for s in (-1,1)]
if __name__=='__main__': braki('A'); arkusz("A2",6.6,7)
