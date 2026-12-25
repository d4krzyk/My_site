# świat Nugis, część A (drugi przebieg, „ręczna robota”): parter i pierwsze piętro. W komentarzu przy każdej rzeczy: jej cecha charakterystyczna
from stolarka import *; import W
D,KO,ME,LI,OB='drewno','kolory','metal','listwa','obicie'
BI,PS,PS2,CE,CE2,GR,NI,BL,MU,MU2,SA,BU,SA2,KR,MI,CN,PO,S1,S2,S3,BO,BO2,PA=(K[q] for q in 'biel piasek piasek2 cegla cegla2 granat niebieski blekit musztarda musztarda2 szalwia butelka szalwia2 krem miod czern porcelana szary1 szary2 szary3 bordo bordo2 papier'.split())
# ---------- własne narzędzia ----------
def zam(V,F,mat,k=None,kat=50):   # zamknięta bryła; sama pilnuje strony ścian
    V=np.array(V,float); W_=V-V.mean(0); v=sum(np.dot(W_[f[0]],np.cross(W_[f[i]],W_[f[i+1]])) for f in F for i in range(1,len(f)-1)); dodaj(V,F if v>0 else [f[::-1] for f in F],mat,None,kat,k)
def ringi(R,mat,k=None,kat=38,zawin=False):   # kolejne przekroje (listy punktów 3D) z zaślepkami; zawin: ostatni łączy się z pierwszym
    m=len(R[0]); n=len(R); F=[[i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n if zawin else n-1) for j in range(m)]; zam([p for r in R for p in r],F+([] if zawin else [list(range(m)),[(n-1)*m+j for j in range(m)][::-1]]),mat,k,kat)
def _lam(P,r=.010,mat='obicie',kolor=None):   # lamówka jako zamknięta pętla (wersja ze stolarki nakładała końcówkę na początek: czarna plama)
    P=[np.array(p,float) for p in P]; n=len(P); nn=np.sum([np.cross(P[i],P[(i+1)%n]) for i in range(n)],0); nn/=np.linalg.norm(nn); R=[]
    for i,p in enumerate(P): d=P[(i+1)%n]-P[i-1]; d/=np.linalg.norm(d); u=np.cross(d,nn); u/=np.linalg.norm(u); R.append([p+u*r,p+nn*r,p-u*r,p-nn*r])
    ringi(R,mat,kolor,50,True)
import stolarka as _st; _st.lamowka=_lam
def tasma(P,w,g,mat=ME,k=None,x=0,kat=38):   # gięty płaskownik w płaszczyźnie yz, P: [(y,z)], szerokość w wzdłuż x, grubość g
    P=np.array(P,float); R=[]
    for i,p in enumerate(P): d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])*g/2; W_=w[i] if hasattr(w,'__len__') else w; R.append([(x+sx*W_/2,p[0]+q*n[0],p[1]+q*n[1]) for sx,q in ((-1,-1),(1,-1),(1,1),(-1,1))])
    ringi(R,mat,k,kat)
def ciag(T,prof,mat,k=None,kat=38): ringi([[(x+nx*o,y,z+nz*o) for o,y in prof] for x,z,nx,nz in T],mat,k,kat)
def cap(f,M):   # wykonaj f i przekształć to, co zbudowała
    St=list(CZ); CZ.clear(); f(); N=list(CZ); CZ.clear(); CZ.extend(St)
    for P,F,m,uv,kat,kol in N: CZ.append((np.array([M(tuple(v)) for v in P]),F,m,uv,kat,kol))
sk_=lambda a,b,c,x=0,y=0,z=0:(lambda p:(p[0]*a+x,p[1]*b+y,p[2]*c+z))
bk=lambda x,s=1,zb=0:(lambda p:(x-p[2]*s+s*zb*p[1],p[1],p[0]))   # obrys (z,y) -> deska stojąca bokiem w x
wz=lambda z:(lambda p:(p[0],p[1],p[2]+z))
def plytka(obr,g,mat=D,k=None,mac=nic,f=0): # tania deska bez faz (f: ścięcie obrysu od przodu, -z)
    R=[[(x,y,g/2) for x,y in obr],[(x,y,-g/2+(f*.6)) for x,y in obr]]+([[(x,y,-g/2) for x,y in odsun(obr,f)]] if f else []); ringi([[mac(p) for p in r] for r in R],mat,k,30)
def kc(x0,x1,y0,y1,z0,z1,k,f=.01,mac=None,mat=KO):   # klocek ze ściętą górą, 20 trójkątów
    R=lambda y,o:(y,[(x1-o,z1-o),(x0+o,z1-o),(x0+o,z0+o),(x1-o,z0+o)]); loft([R(y0,0),R(y1-f,0),R(y1,f)],mat,k,30,mac)
FR=lambda p:(p[0],p[2],-p[1])   # loft od tyłu do przodu: „wysokość” q rośnie w stronę -z
Q8=lambda w,h,cx,cy,r:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
def lico(R,mat,k=None,kat=35,dol=True,gora=True): loft([(-z,o) for z,o in R],mat,k,kat,FR,dol,gora)  # R: [(z, obrys xy)] od tyłu do przodu
def przod(x,y,z): return lambda p:(x+p[0],y+p[2],z-p[1])   # toczone przodem do -z
def bokiem(x,y,z,s=1): return lambda p:(x+s*p[1],y-s*p[0],z+p[2])   # toczone osią w ±x
def tarcza(x,y,z,r,g=.03,mat=ME,k=None,n=8,s=.88): toczone([(r,0),(r,g*.6),(r*s,g),(0,g)],mat,k,n,mac=przod(x,y,z),kat=38)
def zegarek(x,y,z,r,wsk=.6,kob=ME): # tarcza we wpuszczonej obręczy, z jedną wskazówką
    toczone([(r*.9,-.004),(r*1.16,-.004),(r*1.16,.012),(r*1.02,.022),(r*.92,.022),(r*.92,.010),(0,.010)],kob,None,8,mac=przod(x,y,z),kat=35); toczone([(r*.90,.0105),(r*.90,.0125),(0,.0125)],KO,PO,8,mac=przod(x,y,z))
    c,s=cos(wsk),sin(wsk); klocek(-.12*r,.12*r,-.2*r,.78*r,z-.018,z-.0125,KO,BO2,lambda p:(x+p[0]*c+p[1]*s,y-p[0]*s+p[1]*c,p[2])); toczone([(r*.14,.012),(r*.14,.022),(0,.024)],KO,CN,6,mac=przod(x,y,z))
def kolnierz(x,y,z,r,mat=ME,k=None,d='g'):  # kołnierz, w którym siedzi rura; d: g w górę, d w dół, p ku -z
    M={'g':lambda p:(x+p[0],y+p[1],z+p[2]),'d':lambda p:(x+p[0],y-p[1],z-p[2]),'p':przod(x,y,z)}[d]; toczone([(r*1.95,-.004),(r*1.95,.006),(r*1.35,.012),(r*1.25,.026),(r*.98,.028)],mat,k,8,mac=M,kat=35)
def kolko(x,z,y,r=.05,g=.036,k=CN):  # kółko w widełkach pod płytą o spodzie y
    toczone([(r*.42,-g/2-.004),(r*.42,-g/2),(r*.92,-g/2),(r,-g*.22),(r,g*.22),(r*.92,g/2),(r*.42,g/2),(r*.42,g/2+.004)],KO,k,8,mac=bokiem(x,r,z),kat=38)
    for s in (-1,1): plytka([(-.012,r-.014),(.012,r-.014),(.022,y-.010),(-.022,y-.010)],.007,ME,None,bk(x+s*(g/2+.007)))
    klocek(x-g/2-.011,x+g/2+.011,y-.013,y+.003,-.024,.024,ME,None,wz(z))
    CZ[-2]=(CZ[-2][0]+np.array([0,0,z]),*CZ[-2][1:]); CZ[-3]=(CZ[-3][0]+np.array([0,0,z]),*CZ[-3][1:])
def kolka(px,pz,y,r=.05,g=.036): [kolko(sx*px,sz*pz,y,r,g) for sx in (-1,1) for sz in (-1,1)]
def pokretlo(x,y,z,k,r=.026,d='g'): # krzyżowy kurek z kolorowym oczkiem
    M=(lambda p:(x+p[0],y+p[1],z+p[2])) if d=='g' else przod(x,y,z); toczone([(r,-.003),(r,.007),(r*.45,.011),(r*.45,.034)],ME,None,8,mac=M,kat=35)
    for q in (.4,.4+pi/2): deska([(-r*1.4,-.010),(r*1.4,-.010),(r*1.4,.010),(-r*1.4,.010)],.018,ME,None,.004,lambda p,q=q:M((p[0]*cos(q)-p[1]*sin(q),.040+p[2],p[0]*sin(q)+p[1]*cos(q))))
    toczone([(r*.55,.046),(r*.55,.053),(0,.056)],KO,k,8,mac=M)
def panel(a,b,c,d,z,e=.045,h=.05,mat=D,k=None,g=.016): # wypukła płycina w ramiaku drzwi, ścięta u góry
    plytka([(b-e,c+e),(b-e,d-e-h),(b-e-h*.8,d-e),(a+e+h*.8,d-e),(a+e,d-e-h),(a+e,c+e)],g,mat,k,wz(z-g*.3),.007)
def cokol(x0,x1,z0,z1,h=.10,mat=LI,k=None): warstwy([((x0+x1)/2+x,(z0+z1)/2+z) for x,z in obrys((x1-x0)/2,(z1-z0)/2,.02)],[(0,.012),(h*.35,0),(h,0)],mat,k)
def kont(x0,x1,z0,z1,y0,y1,n,uch='pol',mat=D,k=None,ku=None,wys=None):   # kontenerek: skrzynia z otworami, szuflady, wcięty cokół
    g=.026; H=wys or [1]*n; q=(y1-y0-g*(n+1))/sum(H); y=y0+g; O=[]
    for h in H: O.append((x0+g,x1-g,y,y+h*q)); y+=h*q+g
    skrzynia(x0,x1,y0,y1,z0,z1,O,mat,k,r=.022); [szuflada(*o,z0,mat,k,uch,ku) for o in O]; cokol(x0+.03,x1-.03,z0+.045,z1-.03,y0+.008)
def boczek(q,h,wc=.045,sc=.055): return [(-q,0),(-q,h-.17),(-q+sc,h-.05),(q,h-.05),(q,0),(q-.06,0),(q-.095,wc),(-q+.095,wc),(-q+.06,0)]   # bok regału z wycięciem na dole
def regal(w,h,d,PO,b=None,mat=D,k=None,kp=None,cz=0):   # regał z rodziny w_regal: rzeźbione boki, półki z noskiem, cokół
    q=d/2-.005; 
    for s in (-1,1): deska(b or boczek(q,h),.042,mat,k,.007,bk(s*(w/2-.035),s))
    klocek(-w/2+.05,w/2-.05,.06,h-.05,q-.028,q-.008,mat,k if kp is None else kp); a=w/2-.055
    deska([(-a,.085),(-a,.012),(-a+.08,.012),(-a+.13,.042),(a-.13,.042),(a-.08,.012),(a,.012),(a,.085)],.020,LI,None,.004,wz(-q+.035)); blat(obrys(w/2,d/2-.002,.03,luk=(.010,0,0)),h-.055,h,mat,k)
    for y in PO: klocek(-a,a,y-.03,y,-q+.022,q-.026,mat,k); plytka([(-a,-.036),(a,-.036),(a,.006),(-a,.006)],.016,mat,k,lambda p,y=y:(p[0],y+p[1],p[2]-q+.018),.005)
def ksiazka(x,y,w,h,g,c,zf,st=0):  # okładka, blok kartek, pasek na grzbiecie; zf: gdzie jest grzbiet
    M=lambda p:(x+p[0]*cos(st)+p[1]*sin(st),y+p[1]*cos(st),p[2]+zf+g/2); plytka([(w,0),(w,h),(0,h),(0,0)],g,KO,c,M,.006); klocek(.007,w-.007,h-.004,h+.001,-g/2+.02,g/2-.008,KO,PA,M)
def pudlo(x,y,z,w,h,d,c,et=False): # pudełko z nasuwaną pokrywą i etykietą
    warstwy([(a+x,b+z) for a,b in obrys(w/2,d/2,.012)],[(y,.005),(y+.008,0),(y+h*.80,0)],KO,c); warstwy([(a+x,b+z) for a,b in obrys(w/2+.008,d/2+.008,.015)],[(y+h*.74,.0),(y+h-.008,0),(y+h,.010)],KO,c)
    if et: klocek(x-w*.17,x+w*.17,y+h*.26,y+h*.52,z-d/2-.004,z-d/2+.004,KO,PA)
def sloj(x,y,z,k,h=.18,r=.06,kl=CN,et=None): # słój z szyjką, nakrętką i etykietą
    toczone([(r*.86,0),(r,.016),(r,h*.62),(r*.70,h*.78),(r*.70,h*.84)],KO,k,8,x,z,y,kat=40); toczone([(r*.80,h*.80),(r*.84,h*.83),(r*.80,h),(0,h)],KO,kl,8,x,z,y,kat=35)
    if et is not None: a=r*.95; klocek(x-r*.40,x+r*.40,y+h*.20,y+h*.52,z-r*.94-.004,z-r*.90,KO,et)
def butla(x,y,z,k,h=.30,r=.048,et=None): # butelka: ramiona, szyjka z kryzą, korek, etykieta
    toczone([(r*.86,0),(r,.014),(r*.97,h*.50),(r*.62,h*.66),(r*.36,h*.74),(r*.33,h*.90),(r*.45,h*.91),(r*.45,h*.95),(r*.33,h*.955)],KO,k,8,x,z,y,kat=42); toczone([(r*.30,h*.95),(r*.34,h*1.0),(0,h*1.01)],KO,PS2,6,x,z,y)
    if et is not None: toczone([(r*1.0,h*.16),(r*1.035,h*.17),(r*1.03,h*.40),(r*.99,h*.41)],KO,et,8,x,z,y,kat=40); CZ[-1]=(CZ[-1][0],CZ[-1][1][:-2],*CZ[-1][2:])
def kubek(x,y,z,k=PO,r=.040,h=.062): toczone([(r*.62,0),(r*.70,.006),(r,h),(r*.86,h),(r*.55,h*.45),(0,h*.4)],KO,k,8,x,z,y,kat=45)
def walizka(x,y,z,w,h,d,k,kp=MI,odm=0):  # dwie skorupy ze szczeliną na zawiasach, pasy w szlufkach, rączka na okuciach
    O=lambda e,r=.055:Q8(w/2-e,h/2-e,x,y+h/2,r)
    for s in (-1,1): a,b=sorted((z+s*.006,z+s*d/2)); R=[(z+s*.004,O(.0)),(z+s*(d/2-.022),O(.0)),(z+s*d/2,O(.022,.045))]; lico(R[::-1] if s>0 else R,KO,k,35)
    lico([(z+.007,O(.007)),(z-.007,O(.007))],KO,CN)
    for s in (-1,1):
        q=x+s*w*.28; e=.006; ringi([[(q+u,yy,zz) for yy,zz in ((y-.0,z-d/2+.018),(y+.03,z-d/2-e),(y+h-.03,z-d/2-e),(y+h+e,z-d/2+.024),(y+h+e,z+d/2-.024),(y+h-.03,z+d/2+e),(y+.03,z+d/2+e),(y-.0,z+d/2-.018))] for u in (-.02,.02)],KO,kp,38)
        klocek(q-.030,q+.030,y+h*.60,y+h*.60+.055,z-d/2-.014,z-d/2-.002,ME)
        klocek(x+s*.085-.016,x+s*.085+.016,y+h-.004,y+h+.012,z-.022,z+.022,ME)
    pasek([(x-.085,y+h+.004,z),(x-.070,y+h+.040,z),(x+.070,y+h+.040,z),(x+.085,y+h+.004,z)],.018,.034,KO,kp,.005)
# ---------- recepcja: jedna lada z modułów o wspólnym przekroju ----------
def lada(tor,m,n,prz=()):   # żłobkowany front między listwą a cokołem, zaokrąglony blat z okapem, od strony obsługi półki między przegrodami
    T=[tor(i/m) for i in range(m+1)]; V=[];F=[];U=[]; dl=n*.172
    for i in range(4*n+1): x,z,nx,nz=tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n)); o=(0,.030,.040,.030)[i%4]; V+=[(x+nx*o,.13,z+nz*o),(x+nx*o,1.02,z+nz*o)]
    for i in range(4*n): u,v=i*dl/(4*n)/1.2,(i+1)*dl/(4*n)/1.2; F.append([2*i,2*i+1,2*i+3,2*i+2]); U.append([(u,.11),(u,.87),(v,.87),(v,.11)])
    dodaj(V,F,D,U,48); ciag(T,[(-.001,.15),(-.001,1.04),(-.045,1.04),(-.045,.15)],D)
    ciag(T,[(.050,0),(.050,.125),(.030,.150),(-.55,.150),(-.55,0)],KO,CN); ciag(T,[(.046,.985),(.052,1.0),(.052,1.045),(-.01,1.045),(-.01,.985)],D)   # listwa zamyka żłobki od góry
    Tw=[tor(.02/dl),*T[1:-1],tor(1-.02/dl)]; ciag(Tw,[(-.04,.56),(-.04,.595),(-.555,.595),(-.565,.58),(-.555,.56)],D); ciag(Tw,[(-.548,.985),(-.548,1.05),(-.575,1.05),(-.575,.985)],D)
    ciag(T,[(-.625,1.052),(-.625,1.108),(-.605,1.130),(.052,1.130),(.092,1.112),(.100,1.085),(.082,1.058),(.040,1.038),(-.590,1.038)],LI,None,42)
    def przeg(x,z,nx,nz,s):
        tx,tz=-nz*s,nx*s; ringi([[(x+nx*o+tx*g,y,z+nz*o+tz*g) for o,y in ((-.03,.148),(-.03,1.045),(-.575,1.045),(-.575,.42),(-.555,.36),(-.555,.148))] for g in (0,.03)],D)
    a,b=T[0],T[-1]; przeg(*a,1); przeg(*b,-1)
    for t in prz: przeg(*tor(t),1)
prosta=lambda w:lambda t:(-w/2+w*t,-.265,0,-1)
def luk(t): a=t*pi/2; return (.65-1.2*cos(a),.65-1.2*sin(a),-cos(a),-sin(a))
@mebel
def a_lada_front(): lada(prosta(3.6),1,21,(.25,.5,.75))
@mebel
def a_lada_naroznik(): lada(luk,11,11)
@mebel
def a_lada_bok(): lada(prosta(1.24),1,7)
@mebel
def a_lada_koniec(): lada(prosta(.3),1,2)
@mebel
def a_pulpit_recepcji():   # trzy miejsca na kolana pod jednym długim blatem, łukowe fartuchy
    for s in (-1,1):
        a,b=sorted((s*.40,s*.93)); kont(a,b,-.185,.195,.10,.69,2,wys=[1.5,1])
        for z in (-.185,.185): noga2(s*1.755,z,.69,.065,.03)
        a,b=sorted((s*.92,s*1.70)); m=(a+b)/2; deska([(a,.69),(a,.61),(m-.22,.645),(m+.22,.645),(b,.61),(b,.69)],.024,D,None,.005,wz(-.165)); deska([(-.13,.69),(-.13,.60),(-.05,.62),(.05,.62),(.13,.60),(.13,.69)],.024,D,None,.005,bk(s*1.735,s)); pasek([(s*1.725,.20,-.15),(s*1.725,.20,.15)],.045,.024)
    deska([(-.41,.69),(-.41,.60),(-.26,.645),(.26,.645),(.41,.60),(.41,.69)],.024,D,None,.005,wz(-.165)); deska([(-1.70,.69),(-1.70,.45),(1.70,.45),(1.70,.69)],.022,D,None,.005,wz(.155))
    blat(obrys(1.80,.222,.05,luk=(.006,0,0)),.685,.76)
@mebel
def a_tablica_kluczy():   # łukowa korona nad wielkimi przegródkami, klucze z płaskimi brelokami
    for s in (-1,1): deska([(-.145,.045),(-.155,.10),(-.155,1.64),(-.125,1.80),(.155,1.80),(.155,0),(-.10,0)],.05,D,None,.008,bk(s*1.375,s))
    klocek(-1.36,1.36,.03,1.80,.115,.145,D); deska([(-1.41,1.735),(-1.20,1.70),(1.20,1.70),(1.41,1.735),(1.41,1.79),(1.15,1.815),(.60,1.860),(0,1.875),(-.60,1.860),(-1.15,1.815),(-1.41,1.79)],.045,D,None,.012,wz(-.145)); klocek(-1.39,1.39,1.775,1.815,-.13,.155,D)
    Y=(.075,.62,1.165); q=2.71/5
    for y in Y: klocek(-1.355,1.355,y-.035,y,-.135,.12,D); plytka([(-1.355,y-.045),(1.355,y-.045),(1.355,y+.018),(-1.355,y+.018)],.018,D,None,wz(-.140),.005)
    deska([(-1.355,.045),(-1.355,.0),(-1.1,.0),(-1.0,.022),(1.0,.022),(1.1,0),(1.355,0),(1.355,.045)],.02,LI,None,.004,wz(-.115))
    for j,y in enumerate(Y):
        for i in range(1,5): x=-1.355+i*q; plytka([(-.128,0),(-.128,.05),(-.085,.17),(-.085,.40),(-.128,.52),(-.128,.56),(.12,.56),(.12,0)],.026,D,None,lambda p,x=x,y=y:(x+p[2],y+p[1],p[0]))
    C=[NI,MU,BO2]; pusto=((1,0),(3,1),(2,2))
    for i in range(5):
        for j,y in enumerate(Y):
            x=-1.355+(i+.5)*q
            if (i,j) in pusto[:2]: plytka([(-.14,0),(.14,0),(.14,.20),(-.14,.20)],.018,KO,KR,lambda p,x=x,y=y:(x+p[0]+.12*p[1],y+.004+p[1],p[2]-.02+.36*p[1]),.003)
            if (i,j) in pusto: continue
            klocek(x-.014,x+.014,y+.435,y+.46,-.03,.12,ME); u=(-1)**(i+j); st=.05*u; M=lambda p,x=x,y=y,st=st:(x-.075*u+p[0]-st*(.40-p[1]),y+p[1],p[2]+.0)   # duży klucz: ucho, trzon, pióro
            toczone([(.040,-.011),(.076,-.011),(.076,.011),(.040,.011),(.040,-.011)],ME,None,8,mac=lambda p:M((p[0]+.075*u,.40+p[2],-p[1])),kat=35); klocek(-.013+.075*u,.013+.075*u,.06,.335,-.010,.010,ME,None,M); kc(.075*u-u*.0-.0 if u>0 else .075*u-.075,.075*u+(.075 if u>0 else 0),.065,.145,-.010,.010,None,.004,M,ME)
            M=lambda p,x=x,y=y,st=st:(x+p[0]+st*2.6*(.43-p[1]),y+p[1],p[2]+.045); plytka([(.030,.385),(.090,.28),(.090,.12),(.055,.07),(-.055,.07),(-.090,.12),(-.090,.28),(-.030,.385)],.036,KO,C[j],M,.012)
@mebel
def a_szafka_recepcji():   # troje drzwi przesuwnych zachodzących na siebie w prowadnicach
    skrzynia(-1.16,1.16,.10,.785,-.14,.155,[(-1.125,1.125,.145,.745)],r=.02); cokol(-1.13,1.13,-.10,.125,.108)
    for a,b,z in ((-1.122,-.36,-.128),(.36,1.122,-.128),(-.405,.405,-.145)): plytka([(b,.150),(b,.740),(a,.740),(a,.150)],.018,D,None,wz(z+.009),.004); 
    for x in (-.45,.45): listewka(x+(-.02 if x<0 else .02),.45,-.128,.07)
    listewka(.34,.45,-.145,.07)
    for y in (.747,.143): klocek(-1.13,1.13,y-.012,y+.012,-.158,-.13,LI)
    blat(obrys(1.20,.170,.04,luk=(.008,0,0)),.775,.85)
def siatka_oparcia(M,w,h,g,mat=OB,k=None,ks=None): siedzisko(obrys(w,h/2,.05,w*.86,(0,.02,.0)),0,g,mat,k,M,.022,ks=ks)
@mebel
def a_krzeslo_obrotowe():   # gięta stalowa sprężyna łączy siedzisko z oparciem
    toczone([(.040,.085),(.052,.095),(.046,.13),(.030,.145),(.030,.21),(.022,.215),(.022,.385)],ME,None,8,kat=38)
    for i in range(5):
        a=pi/2+i*2*pi/5; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); ringi([[M((r,y+h*q,b*u)) for u,q in ((1,0),(.8,1),(-.8,1),(-1,0))] for r,y,b,h in ((.03,.088,.024,.045),(.12,.082,.021,.036),(.222,.066,.016,.022))],KO,CN,30)
        cap(lambda:kolko(0,0,.068,.028,.022),lambda p,c=c,s=s:(c*.205+p[0]*c-p[2]*s,p[1],s*.205+p[0]*s+p[2]*c))
    warstwy(obrys(.10,.10,.03),[(.375,.01),(.385,0),(.41,0)],KO,CN); O=obrys(.225,.215,.06,.195,(.018,0,.008)); blat(odsun(O,.012),.40,.435); siedzisko(O,.428,.485,puch=.022,ks=CE2)
    tasma([(.392,.06),(.392,.225),(.425,.262),(.54,.272),(.78,.262)],[.06,.06,.055,.045,.05],.014)
    siedzisko(obrys(.17,.14,.045,.205,(.0,.018,.0)),0,.05,mac=lambda p:(p[0],.745+p[2],.235-p[1]+.13*(p[2])-.8*p[0]**2+.012),puch=.018,ks=CE2); plytka(Q8(.10,.055,0,.70,.03),.014,D,None,lambda p:(p[0],p[1],p[2]+.245+.13*(p[1]-.745)))
jak('a_lampka','w_lampka',sk=(1.06,1.16,1.06)); jak('a_telefon','w_telefon')
@wisi
@mebel
def a_ksiega():   # wypukłe bloki kartek różnej grubości, tasiemka wychodząca za okładkę
    for s in (-1,1): deska([(s*.004,-.172),(s*.262,-.172),(s*.270,-.160),(s*.270,.160),(s*.262,.172),(s*.004,.172)],.014,KO,BO,.004,lambda p:(p[0],.007+p[2]+.0*p[0],p[1]))
    klocek(-.014,.014,0,.018,-.170,.170,KO,BO2)
    for s,h in ((-1,1.0),(1,.72)): X=[(.004,.013),(.004,.030),(.030,.030+.034*h),(.085,.030+.044*h),(.160,.030+.032*h),(.236,.018+.018*h),(.250,.013)]; ringi([[(s*x,y,z) for x,y in X] for z in (-.155,.155)],KO,PA,50); 0
    ringi([[(x,y,z) for x in (-.011,.011)]+[(x,y+.003,z) for x in (.011,-.011)] for y,z in ((.044,.12),(.044,-.158),(.020,-.176),(.002,-.200),(.001,-.232))],KO,BO2,40)
    ringi([[(.10+t*.10+r*cos(a)*.8,.072+r*(1+sin(a))-.10*t*.10,.06+t*.05+r*cos(a)*-.6) for a in (0,pi/3,2*pi/3,pi,4*pi/3,5*pi/3)] for t,r in ((-.25,.002),(-.05,.0075),(.9,.0085),(1.0,.005))],KO,GR,40)
@wisi
@mebel
def a_dzwonek(): # kopuła zawieszona nad podstawą, w szczelinie widać serce
    toczone([(.060,0),(.064,.008),(.060,.016),(.022,.022),(0,.022)],KO,CN,8,kat=38); toczone([(.012,.02),(.012,.034)],ME,None,6); toczone([(.044,.034),(.054,.030),(.056,.036),(.050,.056),(.036,.074),(.016,.083),(0,.084)],ME,None,8,kat=60); toczone([(.008,.082),(.008,.096),(.017,.099),(.017,.107),(.010,.112),(0,.112)],ME,None,8,kat=45)
@wisi
@mebel
def a_kartoteka():   # szufladka z niskim przodem, karty odchylone do tyłu
    for s in (-1,1): deska([(-.165,0),(-.165,.085),(-.10,.10),(.08,.165),(.165,.165),(.165,0)],.016,D,None,.004,bk(s*.140,s))
    klocek(-.135,.135,.004,.016,-.16,.16,D); deska([(-.135,0),(.135,0),(.135,.165),(.06,.178),(-.06,.178),(-.135,.165)],.016,D,None,.004,wz(.152)); deska([(-.149,0),(.149,0),(.149,.10),(.05,.092),(-.05,.092),(-.149,.10)],.018,D,None,.005,wz(-.158)); muszla(0,.05,-.167,.05)
    for i,k in enumerate((NI,KR,MU,KR,CE)): z=-.110+i*.050; t=.22; tab=k!=KR; h=.17+.006*(i%3); plytka([(-.122,.018),(.122,.018),(.122,h),(-.122,h)] if not tab else [(-.122,.018),(.122,.018),(.122,h),(-.02+i*.03,h),(-.03+i*.03,h+.032),(-.10+i*.03,h+.032),(-.11+i*.03,h),(-.122,h)],.020 if not tab else .012,KO,k,lambda p,z=z,t=t:(p[0],p[1],p[2]+z+t*(p[1]-.02)))
@wisi
@mebel
def a_zegar():   # schodkowa drewniana obręcz, stalowy rant, tarcza w głębi
    n=8; c=.45; toczone([(.40,-.035),(.44,-.03),(.455,-.012),(.450,.012),(.425,.030),(.405,.030),(.390,.012),(.390,-.035),(.40,-.035)],D,None,8,mac=przod(0,c,0),kat=35); toczone([(.40,-.034),(.40,-.024),(0,-.024)],D,None,8,mac=przod(0,c,0)); toczone([(.392,.004),(.398,.020),(.388,.026),(.368,.006),(.368,-.01),(.392,.004)],ME,None,8,mac=przod(0,c,0),kat=35)
    a=lambda i:2*pi*i/n+pi/n; R=.375; V=[(0,c,.0)]+[(cos(a(i))*R,c+sin(a(i))*R,.0) for i in range(n)]
    dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)],'zegar',[[(.5,.5),(.5-cos(a(i+1))*.48,.5+sin(a(i+1))*.48),(.5-cos(a(i))*.48,.5+sin(a(i))*.48)] for i in range(n)]); toczone([(.020,-.002),(.020,.010),(.012,.016),(0,.016)],KO,BO,8,mac=przod(0,c,0))
# ---------- hol ----------
@mebel
def a_wozek_bagazowy():   # dwa pałąki w tulejach spięte drążkiem z kulą, gumowy odbój dookoła platformy
    kolka(.205,.40,.140,.062,.040); O=obrys(.30,.525,.09,luk=(.012,.012,.0)); warstwy(odsun(O,.02),[(.138,.012),(.150,0),(.20,0)],D); warstwy(O,[(.160,.006),(.166,0),(.190,0),(.197,.006)],KO,CN); blat(odsun(O,.022),.194,.216); warstwy(odsun(O,.055),[(.212,0),(.224,0),(.232,.010)],KO,CE,30)
    for s in (-1,1):
        z=s*.42; rurka([(-.235,.20,z),(-.245,.75,z),(-.235,1.28,z),(-.185,1.50,z),(-.085,1.625,z),(0,1.648,z),(.085,1.625,z),(.185,1.50,z),(.235,1.28,z),(.245,.75,z),(.235,.20,z)],.019,n=6); [kolnierz(q*.235,.215,z,.021) for q in (-1,1)]
        toczone([(.026,-.035),(.030,-.028),(.030,.028),(.026,.035)],ME,None,8,mac=lambda p,z=z:(p[0],1.646-p[2],z+p[1])); toczone([(.014,1.664),(.014,1.676),(.030,1.692),(.032,1.712),(.018,1.734),(0,1.738)],ME,None,8,0,z,kat=50)
    rurka([(0,1.646,-.42),(0,1.646,.42)],.016,n=6)
@mebel
def a_walizka(): walizka(0,0,0,.58,.41,.20,CE2)
@mebel
def a_pulpit_portiera():   # boki jak wygięty kadłub: wąska talia, głowa wychylona ku portierowi
    B=[(-.185,.0),(-.175,.09),(-.150,.45),(-.165,.80),(-.215,1.085),(.200,.985),(.175,.80),(.150,.45),(.175,.09),(.185,0),(.10,0),(.07,.05),(-.07,.05),(-.10,0)]
    for s in (-1,1): deska(B,.045,D,None,.010,bk(s*.235,s))
    n=5; p=.43/n; prof=[(-.180,.08),(-.155,.45),(-.170,.80),(-.212,1.065)]
    ringi([[(-.215+(i+q)*p,y,z-(o-.3)*.026) for i in range(n) for q,o in ((0,0),(.2,.8),(.5,1),(.8,.8))]+[(.215,y,z+.008),(.215,y,z+.035),(-.215,y,z+.035)] for z,y in prof],D,None,40)
    cokol(-.215,.215,-.165,.12,.09); klocek(-.215,.215,.50,.53,-.14,.13,D); klocek(-.215,.215,.085,.115,-.15,.15,D); pasek([(-.215,.515,.140),(.215,.515,.140)],.045,.018)
    T=lambda v:(v[0],v[1]-.235*(v[2]+.01),v[2]-.005); blat(obrys(.295,.245,.05,luk=(.012,0,0)),1.035,1.095,LI,None,T); plytka([(-.145,-.15),(.145,-.15),(.145,.15),(-.145,.15)],.010,KO,PA,lambda p:T((p[0],1.101+p[2],p[1]-.0))); deska([(-.20,0),(.20,0),(.20,.028),(.185,.042),(-.185,.042),(-.20,.028)],.018,D,None,.005,lambda p:T((p[0],1.092+p[1],p[2]+.195)))
@mebel
def a_dywan_okragly():   # wzór słońca z holu, gruby obszyty rant
    n=24; h=.022; c=lambda j,r=.465:(.5+cos(2*pi*j/n)*r,.5+sin(2*pi*j/n)*r); P=lambda r,y:[(cos(2*pi*i/n)*r,y,sin(2*pi*i/n)*r) for i in range(n)]
    dodaj([(0,h-.003,0)]+P(1.69,h-.003),[[0,1+(i+1)%n,1+i] for i in range(n)],'dywan',[[(.5,.5),c(i+1,.452),c(i,.452)] for i in range(n)],35); ringi([P(1.69,h-.004),P(1.70,h+.004),P(1.735,h+.004),P(1.75,0)],KO,KR,60,False) ; CZ[-1]=(CZ[-1][0],CZ[-1][1][:-2],*CZ[-1][2:])
@mebel
def a_wycieraczka():   # stalowa rama z rampą, w niej kokosowe pasy przykręcone listwami
    O=obrys(1.40,.90,.05); R=[(0,0),(.012,.018),(.020,.045),(.026,.052),(.026,.075),(.012,.080)]; ringi([[(x,y,z) for x,z in odsun(O,o)] for y,o in R],ME,None,30,False)
    for i in range(5): x=-1.30+i*.524; kc(x,x+.50,.010,.026,-.80,.80,PS2 if i%2==0 else MI,.007)
    for i in range(1,5): x=-1.312+i*.524; kc(x-.010,x+.010,.010,.031,-.81,.81,None,.004,None,ME)
@mebel
def a_popielnica():   # kosz z wahadłową klapką w pochyłej głowicy
    toczone([(.088,0),(.094,.012),(.090,.030),(.100,.10),(.122,.44),(.128,.455),(.120,.462)],KO,GR,8,kat=36); toczone([(.112,.455),(.112,.475)],KO,CN,8)
    lic=[(-.125,.472),(-.130,.50),(-.108,.605),(-.075,.635),(.085,.635),(.122,.60),(.130,.50),(.125,.472)]; deska(lic,.235,KO,KR,.022,lambda p:(-p[2]*(1-.6*max(0,p[1]-.5)),p[1],p[0]),35)
    n=np.array([0,.205,-.979]); v=np.array([0,.979,.205]); T=lambda p:tuple(np.array([0,.552,-.1185])+np.array([1,0,0])*p[0]+v*p[1]+n*(-p[2])); plytka(Q8(.082,.045,0,0,.014),.008,KO,CN,T); plytka(Q8(.074,.037,0,-.002,.012),.012,KO,GR,lambda p:T((p[0],p[1],p[2]-.008-.18*(p[1]-.037)*-1*.6)),.004)
@mebel
def a_stojak_gazety():   # odchylona drabinka na płozach, gazety w korytkach
    for s in (-1,1): deska([(-.178,0),(-.172,.045),(-.120,.075),(-.020,1.32),(.010,1.425),(.055,1.45),(.090,1.40),(.120,.90),(.160,.10),(.178,.045),(.178,0),(.10,0),(.06,.030),(-.06,.030),(-.10,0)],.040,D,None,.009,bk(s*.375,s))
    C=[(CE,KR,NI),(MU,GR,PS),(BL,CE2,SA)]
    for i in range(3):
        y=.14+i*.42; z=-.150+i*.036; T=lambda v,y=y,z=z:(v[0],v[1],v[2]+z+.20*(v[1]-y)); klocek(-.36,.36,y,y+.028,-.005,.13,D,None,T); klocek(-.36,.36,y,y+.36,.12,.14,D,None,T); pasek([(-.36,y+.085,z+.002),(0,y+.078,z-.006),(.36,y+.085,z+.002)],.05,.022,H=[.06,.048,.06])
        for j in range(3):
            x=-.236+j*.236; k=C[i][j]; d=.03*(j%2); plytka([(x-.098,y+.03),(x+.098,y+.03),(x+.098,y+.355+d),(x-.098,y+.355+d)],.026,KO,k,lambda p,T=T:T((p[0],p[1],p[2]+.075)),.004); q=KR if k not in (KR,PS) else CE; klocek(x-.07,x+.07,y+.17,y+.28,.055,.064,KO,q,T)
@mebel
def a_lawka():   # boki z jednej giętej ramy: noga przechodzi w oparcie; trzy szyte siedzenia
    B=[(-.275,0),(-.235,0),(-.190,.255),(.105,.235),(.175,0),(.225,0),(.165,.30),(.205,.56),(.275,.80),(.235,.805),(.160,.60),(.110,.345),(-.215,.345),(-.245,.32)]
    for x in (-.80,0,.80): deska(B,.042,D,None,.008,bk(x))
    for z,y in ((-.17,.30),(.06,.295)): pasek([(-.84,y,z),(.84,y,z)],.060,.032)
    for y,z in ((.50,.180),(.72,.243)): pasek([(-.84,y,z),(.84,y,z)],.055,.024)
    for i in range(3): x=-.585+i*.585; siedzisko(obrys(.280,.215,.035,luk=(.016,0,0)),.352,.455,mac=lambda p,x=x:(p[0]+x,p[1]-.07*(p[2]),p[2]-.055),puch=.028); siedzisko(obrys(.272,.185,.045,luk=(0,.02,0)),0,.065,mac=lambda p,x=x:(p[0]+x,.635+p[2]*.97,.178-p[1]+.28*(p[2]+.1)),puch=.026)
@mebel
def a_donica():   # lastrykowa donica zawieszona w drewnianym stelażu
    rama(.205,.205,.215,.27,a=.042,g=.024,luk=.014,kop=.035); toczone([(.115,.115),(.125,.13),(.170,.275),(.205,.42),(.225,.43),(.235,.445),(.235,.50),(.222,.510),(.205,.500),(.200,.46)],'lastryko',None,8,kat=36); toczone([(.202,.455),(.12,.475),(0,.480)],KO,8,8,kat=60)
    rurka([(0,.46,0),(.025,.75,.01),(-.012,1.02,.0),(.006,1.30,0)],[.028,.022,.018,.010],KO,MI,6); rurka([(.018,.72,.01),(.10,.90,.05),(.115,1.08,.055)],[.016,.012,.008],KO,MI,5)
    rn=np.random.default_rng(5)
    for i in range(13): a=i*2.4+rn.uniform(-.2,.2); t=i/12; y=.70+t*.58; b=(0.0,y,0) if i%4 else (.105,min(y,1.06),.05); lisc_duzy(b,a,.30+.95*t**2+rn.uniform(-.1,.1),rn.uniform(.24,.29),.135,16 if i%3 else 17)
@wisi
@mebel
def a_tablica_pieter():   # listwy wsuwane w szyny, u góry wygięta głowica, wskaźnik bieżącego piętra
    G=[(.40,.04),(.40,.99),(.33,1.055),(0,1.10),(-.33,1.055),(-.40,.99),(-.40,.04),(-.36,0),(.36,0)]; lico([(.030,odsun(G,.006)),(.022,G),(-.018,G),(-.034,odsun(G,.014)),(-.034,odsun(G,.062)),(-.012,odsun(G,.070))],D,None,32); lico([(-.010,odsun(G,.072)),(-.0125,odsun(G,.072))],KO,GR)
    for i,l in enumerate((.36,.24,.42,.30,.38,.27)):
        y=.115+i*.140; klocek(-.325,.325,y-.012,y,-.024,-.010,ME); kc(-.215,-.215+l,y+.003,y+.055,-.026,-.012,KR,.004); kc(-.315,-.245,y+.003,y+.055,-.026,-.012,PS2 if i!=3 else MU,.004)
    plytka([(-.355,.545),(-.318,.565),(-.355,.585)],.014,KO,BO2,wz(-.036))
@mebel
def a_kabina_tel():   # skośnie wycięte boki z szybami, gruby okap ze światłem
    B=[(.435,0),(.435,2.10),(-.40,2.10),(-.43,2.02),(-.43,1.16),(-.27,.90),(-.27,.10),(-.30,0),(-.10,0),(-.06,.05),(.22,.05),(.26,0)]
    for s in (-1,1):
        deska(B,.050,D,None,.010,bk(s*.415,s)); G=[(-.315,1.22),(-.355,1.28),(-.355,1.86),(-.30,1.93),(.28,1.93),(.33,1.87),(.33,1.28),(.28,1.22)]; plytka(G,.058,'szklo',None,bk(s*.415,s)); 
        for g in (-.030,.030): ringi([[(s*.415+g+dx,y,z) for z,y in odsun(G,o)] for o,dx in ((-.022,0),(-.016,np.sign(g)*.010),(.004,np.sign(g)*.010),(.004,0))],D,None,30,True)
    klocek(-.40,.40,.06,2.10,.385,.425,D); panel(-.39,.39,.10,.86,.383,.05,.05); panel(-.39,.39,1.02,2.04,.383,.05,.05)
    warstwy(obrys(.455,.455,.09,luk=(.018,0,0)),[(2.06,.05),(2.10,.012),(2.13,0),(2.17,0),(2.20,.035)],D,None,32); toczone([(.13,2.066),(.16,2.050),(.15,2.040),(.10,2.034),(0,2.034)],'swiatlo',None,8); toczone([(.175,2.068),(.175,2.054),(.155,2.046)],ME,None,8)
    blat([(x,z+.20) for x,z in obrys(.388,.185,.03,luk=(.02,0,0))],.925,.985); [deska([(.38,.93),(.38,.76),(.33,.77),(.12,.90),(.10,.93)],.03,D,None,.006,bk(q*.30)) for q in (-1,1)]
    deska([(-.205,1.20),(-.215,1.26),(-.215,1.72),(-.185,1.765),(.125,1.765),(.155,1.72),(.155,1.26),(.145,1.20)],.03,D,None,.008,wz(.355)); P=[(.345,1.24),(.345,1.72),(.27,1.735),(.225,1.70),(.215,1.60),(.215,1.42),(.185,1.32),(.185,1.27),(.21,1.24)]; deska(P,.215,KO,CN,.014,bk(.035),35)
    toczone([(.066,-.004),(.066,.008),(.058,.014),(0,.014)],KO,PO,8,mac=przod(.035,1.51,.217)); toczone([(.020,.012),(.018,.022),(0,.023)],KO,BO2,8,mac=przod(.035,1.51,.217)); 
    klocek(-.135,-.07,1.60,1.625,.245,.285,ME); pasek([(-.135,1.70,.232),(-.135,1.665,.205),(-.135,1.60,.195),(-.135,1.42,.195),(-.135,1.355,.205),(-.135,1.32,.232)],.030,.036,KO,CN,.007,H=[.050,.034,.026,.026,.034,.050]); klocek(-.152,-.118,1.595,1.63,.20,.29,ME)
    rurka([(-.135,1.325,.235),(-.125,1.16,.215),(-.06,1.075,.21),(.02,1.12,.23),(.045,1.25,.285)],.009,KO,CN,5); pudlo(.24,.985,.20,.18,.045,.22,CE,False)
if __name__=='__main__': braki('A'); arkusz("A2",float(os.environ.get('SZER',6.6)),int(os.environ.get('SAM',10)))
