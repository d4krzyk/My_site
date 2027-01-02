# zbiorniki filtrów w modelu (w siatka2.py): trzy na górze, dwa w gruzie na ziemi; rury pogięte i wyrwane ze złączek
from zbiorniki import plaszcz
def polozenie(c,os_,obr=0.):      # os_: kierunek osi zbiornika (układ hotelu), c: środek dolnego dna
    a=np.array(os_,float); a/=np.linalg.norm(a); x=np.cross([.13,0,1.] if abs(a[1])>.9 else [0,1.,0],a); x/=np.linalg.norm(x); z=np.cross(x,a); x,z=x*math.cos(obr)+z*math.sin(obr),-x*math.sin(obr)+z*math.cos(obr); R=np.c_[x,a,z]; return lambda V:np.asarray(V,float)@R.T+np.array(c,float)
def zbiornik(pol,mat,k=(1,1,1),**o):
    V,T,U=plaszcz(**o); P=W3(pol(V)); gladkie(P,T,mat,U,np.broadcast_to(np.array(k,float),(len(V),3)),'m')
    if o.get('rozd'): Vi=V*[.88,.985,.88]; gladkie(W3(pol(Vi)),T,'mebel',U*0,(.10,.075,.06),'m')
def kolnierz(pol,y,a,r=.72,l=.16):      # króciec z kołnierzem na płaszczu; zwraca punkt i kierunek
    d=np.array([math.cos(a),0,math.sin(a)]); p0,p1=d*(r-.05)+[0,y,0],d*(r+l)+[0,y,0]; rura(pol(np.array([p0,p1])),.085,(.33,.29,.25),n=8,otw=(0,0)); rura(pol(np.array([p1-d*.02,p1+d*.03])),.14,(.36,.25,.17),n=8,otw=(0,1)); return pol(p1[None])[0],pol(p1[None]+d)[0]-pol(p1[None])[0]
RZ=(.40,.37,.34); RR=(.38,.25,.16)
def nogi(pol,ile=(0,1,2)):
    for i in ile: a=.5+i*2.094; c_,s_=math.cos(a),math.sin(a); rura(pol(np.array([(c_*.55,.16,s_*.55),(c_*.60,-.30,s_*.60)])),.05,RR,n=5,otw=(0,0))
F33,F32=118.8,115.2
# A: stoi na swoich nogach, zardzewiały; rura od góry wyrwana i wygięta w dół
A=polozenie((7.3,F33+.30,11.35),(.03,1,.02)); zbiornik(A,'z-rdza',wgn=((3.3,1.0,.10,.42),)); nogi(A); p,d=kolnierz(A,.42,1.2); rura(krzywa([p,p+d*.35,p+d*.55+[0,-.12,0],p+d*1.2+[0,-.30,0],p+d*2.1+[.15,-.33,0]]),.085,RZ,otw=(0,0)); p,d=kolnierz(A,1.22,3.4)
rura(krzywa([p,p+d*.3,p+d*.55+[0,.25,0],p+d*.75+[0,.9,.05],p+d*1.15+[-.05,1.25,.1],p+d*1.75+[-.1,1.12,.1],p+d*2.1+[-.1,.70,.05]]),.085,RZ,otw=(0,1))
# B: zsunął się na brzeg stropu i przechylił; wisi na dwóch rurach, które wygięły się pod jego ciężarem
B_=polozenie((3.55,F33+.06,11.5),(-.62,.78,-.14),.4); zbiornik(B_,'z-stal',wgn=((2.4,.9,.20,.55),(5.1,.45,.10,.35))); nogi(B_,(1,2)); p,d=kolnierz(B_,1.18,.3); q=np.array([5.55,F33+2.55,13.1]); rura(krzywa([p,p+d*.3,(p+q)/2+[.1,-.55,-.1],q+[-.35,-.25,-.25],q,q+[.5,.03,.6]]),.085,RZ,otw=(0,1)); p,d=kolnierz(B_,.40,1.5); q=np.array([4.6,F33+.14,13.5]); rura(krzywa([p,p+d*.3+[0,-.05,0],(p+q)/2+[-.15,-.25,0],q+[-.05,0,-.4],q]),.085,RZ,otw=(0,0))
# C: wpadł piętro niżej i leży rozbity; z rozdartego szwu wysypał się piasek filtracyjny
C_=polozenie((3.1,F32+.56,12.6),(.72,-.02,-.55),2.2); zbiornik(C_,'z-rdza',(.95,.95,.95),wgn=((1.6,.8,.42,.75),(4.4,.5,.25,.5)),spl=.86,rozd=(5.2,.55)); p,d=kolnierz(C_,1.2,3.6); rura(krzywa([p,p+d*.25,p+d*.5+[.2,.15,0],p+d*.7+[.6,.05,-.2]]),.085,RR,otw=(0,1))
PIA=np.array([.50,.445,.345])
podusz(4.0,F32+.01,11.5,1.05,.26,PIA,1.); podusz(4.7,F32+.01,11.2,.6,.10,PIA*.94,1.2)
# rurociągi pod stropem: urwane tam, gdzie urwał się strop
rura([(12.97,F33+2.9,15.2),(7.6,F33+2.9,15.2)],.11,RZ,otw=(0,0)); rura([(12.97,F33+2.6,12.9),(8.0,F33+2.6,12.9)],.085,RZ,otw=(0,0))      # idą od niecki basenu, na wieszakach pod stropem
for x_ in(7.2,9.4,11.6): rura([(x_,F33+2.95,15.2),(x_,F33+3.30,15.2)],.022,RR,n=4,otw=(0,0)); rura([(x_,F33+2.65,12.9),(x_,F33+3.30,12.9)],.022,RR,n=4,otw=(0,0))
rura(krzywa([(7.6,F33+2.9,15.2),(5.6,F33+2.9,15.2),(4.1,F33+2.85,15.1),(3.0,F33+2.55,14.9),(2.3,F33+1.75,14.6),(2.15,F33+1.2,14.5)]),.11,RZ,otw=(0,1)); rura(krzywa([(8.0,F33+2.6,12.9),(6.6,F33+2.6,12.9),(5.9,F33+2.5,12.8),(5.2,F33+2.0,12.3),(4.75,F33+1.7,11.9)]),.085,RZ,otw=(0,1))
# na ziemi: dwa zgniecione wraki wbite w gruz; reszta leży pod nim
G=-.6
D_1=polozenie((-3.4,G+.16,6.2),(.80,.13,-.58),.25); zbiornik(D_1,'z-rdza',(.92,.90,.88),wgn=((1.9,.9,.50,.80),(.6,.4,.35,.6),(4.2,1.2,.25,.5)),spl=.48,rozd=(1.35,.50),n=18); p,d=kolnierz(D_1,1.1,3.3,l=.05); rura(krzywa([p,p+d*.3,p+d*.6+[0,.30,.1],p+d*.7+[.1,.62,.3]]),.085,RR,otw=(0,1))
D_2=polozenie((-9.0,G-.14,8.6),(-.42,.62,.66),1.); zbiornik(D_2,'z-rdza',(.90,.90,.90),wgn=((2.8,1.25,.45,.7),(5.6,.8,.38,.65),(1.0,1.3,.2,.4)),spl=.66,rozd=(4.1,.62),n=18)
for x,z,r,h in((-2.4,4.9,1.15,.22),(-3.4,4.5,.7,.10),(-8.0,7.7,1.0,.16)): podusz(x,G,z,r,h,PIA*(.92,.95,.90),1.2)
for x,z,r,h in((-4.4,6.7,.45,.10),(-1.7,6.4,.4,.08),(-9.8,9.1,.55,.14),(-8.4,9.5,.4,.09)): podusz(x,G,z,r,h)
GRUZY=[((-4.1,5.8),(.9,.5,.7)),((-2.5,6.7),(1.2,.45,.8)),((-1.5,5.7),(.6,.35,.5)),((-10.0,8.1),(1.1,.6,.9)),((-9.3,9.4),(.8,.5,.6)),((-8.3,8.8),(.55,.35,.5))]
def gruz_zb():
    for (x,z),s in GRUZY: bryla((x-12.5,G-.08,-z),s,(LOS()*.3,LOS()*6,LOS()*.25))
