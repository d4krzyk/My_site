# modele projektanta A (parter i pierwsze piętro). Wymiary bierze z katalogu w wyp/A.js; dopasowanie skaluje najwyżej o 8%
from wspolne import *
import baza, subprocess
WY=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync('/tmp/claude-0/s/111232509825/scratchpad/hotel/pl16/wyp/A.js','utf8');console.log(JSON.stringify(new Function(s+';return WYPA.KATALOG')()))"],capture_output=True,text=True).stdout)
def m(f):
    def g():
        f(); w=WY[f.__name__]; P=np.concatenate([c[0] for c in baza.CZ]); a,b=P.min(0),P.max(0); s=np.array([w['w'],w['h'],w['d']])/(b-np.array([a[0],0 if a[1]>-.02 else a[1],a[2]])); 
        if abs(s-1).max()>.08: print('WYMIAR',f.__name__,'model',(b-a).round(3),'katalog',w['w'],w['h'],w['d'])
        o=np.array([(a[0]+b[0])/2,0,(a[2]+b[2])/2]); baza.CZ[:]=[((c[0]-o)*s,*c[1:]) for c in baza.CZ]
    g.__name__=f.__name__; return mebel(g)
szuf=lambda x0,x1,ys,z,mat=D,k=None,uch=.12: szuflady(x0,x1,ys,z,mat,k,uch)
# ---------- recepcja: ciągnięcie przekroju lady po torze ----------
def ciag(tor,prof,mat,k=None): # przekrój [(odsunięcie, y)] ciągnięty po torze [(x,z,nx,nz)]; zamknięty
    loft([[(x+nx*o,y,z+nz*o) for o,y in prof] for x,z,nx,nz in tor],mat,k,30)
def lada(tor,m,dl): # przekrój i fala jak w hol.py: fala .17 m, wychylenia −.012/.022; tor(t) -> x,z,nx,nz; m odcinków łamanej
    A=[tor(i/m) for i in range(m+1)]
    def na(t): q=min(int(t*m),m-1); f=t*m-q; return tuple(a+(b-a)*f for a,b in zip(A[q],A[q+1]))
    n=max(1,round(dl/.17))*4; V=[];F=[];U=[]
    for i in range(n+1):
        x,z,nx,nz=na(i/n); o=(-.012,.022,.022,-.012)[i%4]; V+=[(x+nx*o,.16,z+nz*o),(x+nx*o,1.03,z+nz*o)]
    for i in range(n): u,v=i*dl/n/1.2,(i+1)*dl/n/1.2; F.append([2*i,2*i+1,2*i+3,2*i+2]); U.append([(u,.13),(u,.86),(v,.86),(v,.13)])
    dodaj(V,F,D,U,18)
    for e,q in ((0,1),(-1,-1)): x,z,nx,nz=A[e]; Q=[(x-nx*.016,.16,z-nz*.016),(x-nx*.016,1.03,z-nz*.016),(x-nx*.012,1.03,z-nz*.012),(x-nx*.012,.16,z-nz*.012)]; dodaj(Q,[[0,1,2,3][::q]],D) # zaślepka szczeliny za falą
    ciag(A,[(-.06,0),(-.06,.16),(-.56,.16),(-.56,0)],K,CZR); ciag(A,[(-.016,.16),(-.016,1.03),(-.60,1.03),(-.60,.16)],D); ciag(A,[(-.016,.13),(.045,.135),(.045,.20),(-.016,.21)],K,CZR)
    ciag(A,[(-.63,1.03),(-.63,1.115),(-.615,1.13),(.06,1.13),(.10,1.095),(.10,1.05),(.07,1.025)],'listwa')
def prosta(w): return lambda t:(-w/2+w*t,-.265,0,-1)
def luk(t): a=t*pi/2; return (.65-1.2*cos(a),.65-1.2*sin(a),-cos(a),-sin(a))
@m
def a_lada_front(): lada(prosta(3.6),1,3.6)
@m
def a_lada_naroznik(): lada(luk,3,1.88)
@m
def a_lada_bok(): lada(prosta(1.24),1,1.24)
@m
def a_lada_koniec(): lada(prosta(.3),1,.3)
@m
def a_pulpit_recepcji(): # blat roboczy pod ladą, dwa kontenerki z szufladami, półki po bokach
    p(-1.8,1.8,.722,.76,-.225,.225,D,.01)
    for x in (-1.78,1.78): p(x-.018,x+.018,0,.724,-.2,.225,D,.006,None,'g')
    for s in (-1,1):
        a,b=sorted((s*.44,s*.92)); p(a,b,.07,.724,-.175,.225,D,0,None,'g'); p(a+.02,b-.02,0,.075,-.14,.2,K,0,CZR,'dg'); szuflady(a,b,(.08,.29,.5,.715),-.175); a,b=sorted((s*.92,s*1.77)); p(a,b,.38,.405,-.15,.22,D,0); p(a,b,.2,.724,.2,.22,D,0,None,'g')
@m
def a_tablica_kluczy(): # wymiary z hol.py: 8×5 przegródek .3125×.324
    r=np.random.default_rng(5); p(-1.37,1.37,0,1.8,.07,.17,D,.015)
    for i in range(9): x=-1.25+i*.3125; p(x-.018,x+.018,.052,1.775,-.13,.075,D,0,None,'dgt')
    for i in range(6): y=.07+i*.324; p(-1.25,1.25,y-.018,y+.018,-.126,.075,D,0,None,'tlp')
    p(-1.41,1.41,1.77,1.87,-.17,.17,D,.02)
    for i in range(8):
        for j in range(5):
            x=-1.25+(i+.5)*.3125; y=.09+j*.324
            if r.random()<.72: p(x-.036,x+.036,y+.03,y+.14,-.075,-.05,K,0,BO,'td'); p(x-.006,x+.006,y+.14,y+.225,-.068,-.056,M,0,None,'dgt')
            if r.random()<.22: p(x+.06,x+.08,y,y+.15,-.07,.07,K,0,KR,'dt')
@m
def a_szafka_recepcji():
    p(-1.17,1.17,0,.075,-.12,.16,K,0,CZR,'dg'); p(-1.19,1.19,.07,.82,-.145,.165,D,.006); p(-1.2,1.2,.815,.85,-.17,.17,'listwa',.01); drzwiczki(-1.18,1.18,.085,.805,-.145,5)
@m
def a_krzeslo_obrotowe(): fotel_biurowy(0.52,0.52,0.88)
@m
def a_lampka(): lampka(0.34,0.34,0.55)
@m
def a_telefon(): telefon(0.25,0.2,0.17)
@m
def a_ksiega(): # otwarta księga meldunkowa, bordowa oprawa, pióro w rowku
    p(-.26,.26,0,.012,-.17,.17,K,0,BO,'d')
    for s in (-1,1): X=[s*.004,s*.10,s*.245]; loft([[(X[0],.012,z),(X[0],.034,z),(X[1],.055,z),(X[2],.03,z),(X[2],.012,z)] for z in (-.155,.155)],K,KR)
    for s,n in ((-1,5),(1,3)):
        for i in range(n): z=.09-i*.045; dodaj([(s*.03,.0405,z),(s*.03,.0405,z+.012),(s*.1,.0562,z+.012),(s*.1,.0562,z),(s*.21,.0372,z+.012),(s*.21,.0372,z)],[[0,1,2,3],[3,2,4,5]] if s>0 else [[3,2,1,0],[5,4,2,3]],K,None,30,6)
    rura([(-.012,.045,-.11),(.012,.05,.06)],.007,4,K,CZR)
@m
def a_dzwonek(): p(-.045,.045,0,.012,-.045,.045,K,.004,CZR); obrot([(0,.012),(.046,.012),(.042,.035),(.022,.055),(.009,.06),(.009,.076),(0,.08)],0,0,8,M)
@m
def a_kartoteka(): # skrzynka z kartami gości; karty na sztorc, przekładki
    for a in ((-.15,.15,0,.12,-.17,-.155),(-.15,.15,0,.12,.155,.17),(-.15,-.135,0,.12,-.156,.156),(.135,.15,0,.12,-.156,.156)): p(*a,D,0)
    p(-.136,.136,0,.02,-.156,.156,D,0)
    for i in range(6): z=-.14+i*.05; t=-.1 if i%3==0 else 0; p(-.128,.128,.02,.165,z,z+.034,K,0,(KR,KO,KR)[i%3],'d'); p(-.11+(i%3)*.08,-.05+(i%3)*.08,.165,.2,z+.014,z+.02,K,0,(BO,ZI,BU)[i%3],'d')
    uchwyt(0,.06,-.168,.08)
@m
def a_zegar(): # tarcza z tekstury holu, stalowa obręcz, z tyłu zamknięty
    n=12; R=.42; c=.45; V=[(0,c,-.018)]+[(cos(2*pi*i/n)*R,c+sin(2*pi*i/n)*R,-.018) for i in range(n)]; dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)],'zegar',[[(.5,.5),(.5-cos(2*pi*(i+1)/n)*.485,.5+sin(2*pi*(i+1)/n)*.485),(.5-cos(2*pi*i/n)*.485,.5+sin(2*pi*i/n)*.485)] for i in range(n)])
    Q=lambda r,z:[(cos(2*pi*i/n)*r,c+sin(2*pi*i/n)*r,z) for i in range(n)]; loft([Q(.41,-.015),Q(.415,-.035),Q(.45,-.028),Q(.45,.035)],M,JST,40)
# ---------- hol ----------
@m
def a_wozek_bagazowy(): # platforma z bordową wykładziną, dwa pałąki, drążek na ubrania, gumowe kółka
    p(-.3,.3,.155,.205,-.525,.525,M,.012,ST); p(-.275,.275,.2,.222,-.5,.5,K,.008,BO,'d')
    for s in (-1,1): rura([(-.27,.19,s*.48),(-.27,1.3,s*.48),(-.17,1.6,s*.48),(0,1.69,s*.48),(.17,1.6,s*.48),(.27,1.3,s*.48),(.27,.19,s*.48)],.016,4,M)
    rura([(0,1.685,-.48),(0,1.685,.48)],.014,4,M)
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.23,.07,sz*.4,.07,.035); p(sx*.23-.025,sx*.23+.025,.07,.16,sz*.4-.012,sz*.4+.012,M,0,ST,'dg')
@m
def a_walizka(): # skórzana, dwa pasy, okute rogi
    p(-.3,.3,.004,.405,-.1,.1,K,.03,BR); p(-.301,.301,.0,.409,-.008,.008,K,0,CZR)
    for x in (-.17,.17): p(x-.018,x+.018,.0,.411,-.106,.106,K,.004,9); p(x-.026,x+.026,.27,.31,-.112,-.1,M,0,None,'t')
    rura([(-.08,.4,0),(-.065,.448,0),(.065,.448,0),(.08,.4,0)],.012,4,K,CZR)
@m
def a_pulpit_portiera(): # żłobkowany trzon jak lada, pochylony bordowy blat z kartką, listwa podpierająca
    p(-.23,.23,0,.07,-.17,.2,K,0,CZR,'dg'); p(-.25,.25,.06,1.03,-.18,.22,D,.008,None,'g',lambda v:(v[0],v[1]+(.1*(.25-v[2]) if v[1]>.9 else 0),v[2])); zlobki(-.25,.25,.09,.98,-.18,g=.02,s=.125)
    T=lambda v:(v[0],v[1]-.2*(v[2]-.25)*.5,v[2]); p(-.3,.3,1.03,1.07,-.25,.25,'listwa',.012,None,'',T); p(-.28,.28,1.065,1.08,.2,.225,D,0,None,'d',T); p(-.13,.13,1.068,1.076,-.14,.16,K,0,KR,'d',T)
@m
def a_dywan_okragly(): dywan(3.5,3.5,0.02,okragly=True)
@m
def a_wycieraczka(): # stalowa rama i kokos w pasach
    p(-1.4,1.4,0,.016,-.9,.9,M,0,ST,'d')
    for i in range(5): x=-1.37+i*.55; p(x,x+.54,.012,.02,-.87,.87,K,0,23 if i%2 else 2,'d')
@m
def a_popielnica(): popielnica(0.26,0.26,0.62)
@m
def a_stojak_gazety():
    r=np.random.default_rng(2)
    for x in (-.38,.38): p(x-.018,x+.018,0,1.45,-.0,.17,D,.008,None,'d',lambda v:(v[0],v[1],v[2]-.17*(1-v[1]/1.45)*(v[2]<.1)))
    for i in range(4):
        y=.22+i*.3; z=-.13+i*.045; p(-.365,.365,y,y+.02,z,.16,D,0); p(-.365,.365,y+.02,y+.09,z,z+.015,D,0)
        for j in range(3): x=-.24+j*.24; p(x-.1,x+.1,y+.02,y+.27,z+.03,z+.045,K,0,int(r.choice([0,7,6,10,20])),'d',lambda v,y=y:(v[0],v[1],v[2]+.3*(v[1]-y)))
@m
def a_lawka(): # ława z oparciem w pikowane pola
    for x in (-.72,.72):
        for s in (-1,1): rura([(x,.29,s*.16),(x+(.06 if x>0 else -.06),0,s*.24)],[.028,.015],4,D)
    p(-.86,.86,.27,.325,-.23,.23,D,.01)
    for i in range(3): x=-.6+i*.6; poducha(x-.297,x+.297,.32,.46,-.27,.18,O,.05); poducha(x-.297,x+.297,.40,.8,.1,.21,O,.05,mac=lambda v:(v[0],v[1],v[2]+.2*(v[1]-.42)))
@m
def a_donica(): donica(0.5,0.5,1.6)
@m
def a_tablica_pieter(): # drewniana rama, ciemne tło, białe listewki: numer i nazwa
    f=lambda e,z:[(x,y+.55,z) for x,_,y in sciety(.8-2*e,1.1-2*e,0,.05)]; loft([f(0,.03),f(0,-.02),f(.008,-.03),f(.05,-.03),f(.056,-.018)],D,None,30); dodaj(f(.05,-.0185),[list(range(8))[::-1]],K,None,30,ZI)
    for i in range(10): y=.13+i*.088; p(-.3,-.255,y,y+.045,-.024,-.0185,K,0,KR,'t'); p(-.2,-.2+(.42,.3,.47,.36,.25,.44,.33,.4,.28,.38)[i],y+.008,y+.036,-.023,-.0185,K,0,KR,'dt')
@m
def a_kabina_tel(): # trzy ściany, w środku bordowa wyściółka, półka na książkę, aparat na płycie; światło w suficie
    for s in (-1,1): p(s*.425-.022,s*.425+.022,.1,2.12,-.42,.43,D,.012); p(s*.425-.026,s*.425+.026,0,.11,-.43,.44,K,0,CZR); poducha(s*.39-.018,s*.39+.018,1.08,1.98,-.36,.36,K,.02,kolor=BO)
    p(-.41,.41,.1,2.12,.4,.44,D,0); p(-.42,.42,0,.1,.38,.44,K,0,CZR); p(-.405,.405,1.08,1.98,.37,.405,K,.015,BO,'t'); loft([sciety(.86,.86,2.1,.06),sciety(.9,.9,2.13,.07),sciety(.9,.9,2.18,.07),sciety(.86,.86,2.2,.06)],D,None,30); p(-.2,.2,2.075,2.105,-.2,.2,'swiatlo',.01,None,'g')
    p(-.405,.405,.96,1.0,.08,.4,D,.008); p(.12,.36,1.0,1.045,.14,.34,K,0,7,'d'); p(-.17,.13,1.2,1.75,.35,.375,D,.008); p(-.13,.1,1.33,1.68,.26,.355,K,.02,CZR); tarcza(.02,1.55,.262,.055,.014,M,JST); p(-.02,.06,1.38,1.42,.25,.262,M,0,JST,'t')
    rura([(-.1,1.64,.25),(-.1,1.61,.215),(-.1,1.42,.215),(-.1,1.39,.25)],[.026,.016,.016,.026],4,K,ZI); rura([(-.1,1.39,.25),(-.07,1.2,.25),(.0,1.16,.26),(.04,1.33,.3)],.007,4,M,JST)
# ---------- okienka, kiosk, szatnia ----------
@m
def a_lada_okienka(): # od strony obsługi szuflady i półki, blat równo z parapetem okienka
    p(-.78,.78,0,.96,.05,.23,D,0); p(-.8,.8,.96,1,-.25,.25,D,.01)
    for x in (-.78,-.27,.27,.78): p(x-.015,x+.015,0,.96,-.2,.23,D,0)
    p(-.26,.26,.3,.95,-.18,.1,D,0); szuf(-.26,.26,(.32,.53,.74,.95),-.18)
    for a,b in ((-.77,-.28),(.28,.77)): p(a,b,.45,.475,-.18,.05,D,0); p(a,b,.06,.085,-.18,.05,D,0)
    p(-.7,-.42,.475,.62,-.12,.03,K,0,7); p(.35,.6,.085,.3,-.12,.03,K,0,BO)
@m
def a_hoker(): hoker(0.4,0.4,0.92)
@m
def a_krzeslo(): krzeslo(0.46,0.5,0.82)
@m
def a_wieszak_plaszcze(): wieszak_szatnia(2.2,0.6,1.85,.75)
@m
def a_wieszak_stojacy(): wieszak(0.46,0.46,1.75)
@m
def a_regal_kiosk(): # u góry czasopisma okładkami do gościa, na dole kartony i pudełka
    r=np.random.default_rng(6); Y,s=regal(1.8,.35,2,5)
    for j,y in enumerate(Y):
        if j<2:
            x=-.84
            while x<.62: w=r.uniform(.2,.34); p(x,x+w-.015,y,y+r.uniform(.16,.27),-.12,.13,K,0,int(r.choice([7,0,5,4,12,20])),'dt'); x+=w+.03
        else:
            for i in range(6): x=-.725+i*.29; k=int(r.choice([0,4,6,10,5,12,7])); T=lambda v,y=y:(v[0],v[1],v[2]+.42*(v[1]-y)); p(x-.112,x+.112,y,y+.28,-.13,-.12,K,0,k,'dt',T); p(x-.08,x+.08,y+.17,y+.24,-.133,-.13,K,0,int(r.choice([2,8,10])),'t',T)
            p(-.86,.86,y,y+.045,-.155,-.145,D,0,None,'dt')
@m
def a_regal_mag(): # stalowy regał z walizkami gości i paczką
    r=np.random.default_rng(8); Y,s=regal(1.8,.5,1.9,4,'stal')
    for y in Y[:3]:
        x=-.82
        while x<.45:
            w=min(r.uniform(.42,.6),.84-x); h=r.uniform(.3,.42); k=int(r.choice([BR,9,BO,GR,BU,2])); p(x,x+w,y,y+h,-.18,.16,K,.022,k,'dt'); p(x+w/2-.07,x+w/2+.07,y+h*.55,y+h*.55+.03,-.2,-.18,K,0,CZR,'td'); [p(q-.012,q+.012,y+.02,y+h-.02,-.184,-.18,K,0,CZR,'tdglp') for q in (x+w*.2,x+w*.8)]; x+=w+.04
# ---------- toalety ----------
@m
def a_sedes(): wc(0.38,0.66,0.8)
@m
def a_umywalka(): umywalka(0.56,0.46,0.86)
@m
def a_lustro(): lustro(0.5,0.03,0.7)
@m
def a_pisuar(): pisuar(0.36,0.34,0.62)
@m
def a_kosz(): kosz(0.28,0.28,0.5)
# ---------- bary i kawiarnia ----------
@m
def a_lada_baru(): # moduł 1,2 m: cokół, bordowe tapicerowane pola, blat z zaokrąglonym licem, reling na stopy
    p(-.6,.6,0,.12,-.14,.26,K,0,CZR,'d'); p(-.6,.6,.11,1.045,-.19,.28,D,0)
    for i in range(3): x=-.4+i*.4; poducha(x-.19,x+.19,.2,.95,-.232,-.18,K,.03,kolor=BO)
    loft([[(x,1.04,-.24),(x,1.06,-.29),(x,1.085,-.3),(x,1.1,-.285),(x,1.1,.3),(x,1.04,.3)] for x in (-.6,.6)],'listwa',None,30); rura([(-.6,.2,-.27),(.6,.2,-.27)],.018,4,M); [rura([(x,.2,-.27),(x,.18,-.18)],.012,4,M) for x in (-.4,.4)]
@m
def a_kredens_baru(): # dół z drzwiczkami, góra: lustro, dwie półki, butelki i szkło
    r=np.random.default_rng(9); p(-.68,.68,0,.075,-.13,.19,K,0,CZR,'dg'); p(-.7,.7,.07,.885,-.178,.2,D,0); drzwiczki(-.69,.69,.08,.875,-.178,3); p(-.7,.7,.88,.92,-.2,.2,'listwa',.01)
    for s in (-1,1): p(s*.685-.015,s*.685+.015,.92,2.04,-.03,.198,D,0,None,'dg')
    p(-.7,.7,2.035,2.1,-.07,.2,D,.012); p(-.68,.68,.92,2.04,.185,.2,D,0); p(-.66,.66,.94,2.02,.172,.186,'szklo',0,None,'t')
    for y in (1.3,1.66): p(-.67,.67,y,y+.022,-.01,.175,D,0,None,'t')
    for y in (.92,1.322): [butelka(-.55+i*.275+r.uniform(-.04,.04),y,.08,r.uniform(.27,.32),int(r.choice([BU,BR,BO,18,9,GR])),.042) for i in range(5)]
    for i in range(5):
        x=-.54+i*.27; loft([[(x+u*.03,1.682,.08+v*.03) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],[(x+u*.038,1.79,.08+v*.038) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]],K,6)
@m
def a_kanapa(): sofa(2.2,0.72,0.86,BORDO,3)
@m
def a_stolik_bar(): stolik_okragly(0.6,0.6,0.6)
@m
def a_puf(): nogi(.16,.16,.17,D,(.022,.013),.03); obrot([(0,.14),(.19,.14),(.225,.18),(.225,.36),(.19,.425),(.05,.44),(0,.43)],0,0,8,O)
@m
def a_kasa(): # przód (klawisze) do obsługi, wyświetlacz odwrócony też do gościa
    p(-.2,.2,0,.12,-.21,.21,K,.012,SZ); czolo(-.19,.19,.01,.11,-.208,K,SZ,.01); uchwyt(0,.06,-.216,.12)
    S_=lambda x:[(x,.115,-.18),(x,.155,-.18),(x,.29,.03),(x,.29,.18),(x,.115,.18)]; loft([S_(-.175),S_(.175)],K,KO,30)
    for i in range(4):
        for j in range(3): x=-.11+i*.065; t=.2+j*.27; y=.155+.135*t; z=-.18+.21*t; p(x-.022,x+.022,y-.004,y+.02,z-.02,z+.02,K,0,(ZI if i<3 else BO),'d')
    p(-.05,.05,.28,.32,.08,.12,K,0,KO,'dg'); p(-.12,.12,.31,.38,.06,.14,K,.01,ZI); p(-.1,.1,.325,.365,.055,.061,'swiatlo',0,None,'t'); p(-.1,.1,.325,.365,.139,.145,'swiatlo',0,None,'f')
@m
def a_ekspres(): # kolbowy, dwie grupy, filiżanki na górze
    p(-.29,.29,0,.055,-.2,.2,K,.008,CZR); p(-.28,.28,.05,.32,.02,.2,M,.015,ST); loft([[(x,.28,-.12),(x,.3,-.17),(x,.42,-.14),(x,.46,-.08),(x,.46,.21),(x,.28,.21)] for x in (-.3,.3)],M,None,30); p(-.25,.25,.055,.075,-.17,.0,M,0,JST,'d'); p(-.26,.26,.46,.475,-.05,.19,M,0,ST,'d')
    for s in (-1,1): cyl(s*.13,-.09,.036,.235,.285,M,ST); rura([(s*.13,.25,-.09),(s*.13,.24,-.21)],[.014,.017],4,K,CZR); obrot([(0,.075),(.025,.075),(.038,.125),(0,.118)],s*.13,-.09,8,K,KO); tarcza(s*.2,.36,-.15,.03,.014,K,CZR)
    for i in range(4): x=-.18+i*.12; obrot([(0,.475),(.022,.475),(.034,.5),(0,.5)],x,.08,8,K,KO)
def nogastol(w,d,h,g=.035,mat=D,r=.06): p(-w/2,w/2,h-g,h,-d/2,d/2,mat,.012); p(-w/2+.08,w/2-.08,h-g-.07,h-g,-d/2+.08,d/2-.08,D,0,None,'g'); nogi(w/2-.05,d/2-.05,h-g,D,(.028,.016),.05)
@m
def a_stolik_kaw(): stol(0.8,0.8,0.75,('listwa',None),r=.1)
@m
def a_witryna(): # chłodzona gablota na ciasta: cokół, bordowe pola, stalowa rama, szyba pochylona do gościa (otwarta, żeby było widać ciasta)
    p(-.58,.58,0,.1,-.22,.28,K,0,CZR,'d'); p(-.6,.6,.09,.83,-.27,.3,D,0)
    for i in range(3): x=-.4+i*.4; poducha(x-.19,x+.19,.17,.76,-.3,-.262,K,.02,kolor=BO)
    p(-.6,.6,.82,.865,-.3,.3,M,.008); p(-.59,.59,1.26,1.3,-.08,.3,M,.01); p(-.57,.57,1.05,1.066,-.12,.28,M,0,JST); p(-.56,.56,.865,1.26,.285,.295,K,0,KO)
    for s in (-1,1): F=[(s*.585,.86,-.28),(s*.585,.86,.29),(s*.585,1.27,.29),(s*.585,1.27,-.06)]; dodaj(F+[(x-s*.004,y,z) for x,y,z in F],[f[::-s] for f in ([0,1,2,3],[7,6,5,4])],'szklo'); rura([(s*.585,.86,-.285),(s*.585,1.28,-.065)],.013,4,M); rura([(s*.585,.86,.285),(s*.585,1.28,.285)],.013,4,M)
    for y,z in ((.865,-.04),(1.066,.08)):
        for i in range(3): x=-.37+i*.37; k=[BO,KO,9,BR][(i+int(y*9))%4]; obrot([(.13,0),(.095,.012),(.095,.075),(0,.08)],x,z,8,K,k,y=y)
# ---------- fryzjer ----------
@m
def a_stanowisko_fryz(): # konsola z bordowym blatem i dwiema szufladami, wielkie lustro z lampą
    p(-.6,.6,.69,.73,-.2,.2,'listwa',.012); p(-.57,.57,.53,.7,-.15,.2,D,0,None,'g'); szuflady(-.57,0,(.535,.69),-.15); szuflady(0,.57,(.535,.69),-.15)
    for s in (-1,1): rura([(s*.52,.54,-.09),(s*.56,0,-.15)],[.028,.015],4,D); rura([(s*.52,.54,.15),(s*.56,0,.18)],[.028,.015],4,D)
    lustro(.96,.05,1.12,ORZECH,.045,z=.175,y=.8); p(-.4,.4,1.93,1.99,.02,.2,'swiatlo',.015); p(-.44,.44,1.985,2,.0,.2,D,0); p(-.35,.35,1.9,1.94,.17,.2,D,0)
    for x,k,h in ((-.46,BU,.19),(-.38,BO,.14),(.45,GR,.17)): cyl(x,.06,.03,.73,.73+h,K,k,.022)
    p(.12,.28,.73,.742,-.1,-.05,K,0,CZR,'d'); p(-.2,.02,.73,.75,-.1,.05,K,.006,KO,'d')
@m
def a_fotel_fryz(): # stalowa stopa z tłokiem, tapicerka, zagłówek, podnóżek
    obrot([(0,0),(.28,0),(.28,.03),(.06,.07),(.055,.36),(0,.36)],0,.05,8,M,ST); p(-.23,.23,.34,.4,-.18,.25,M,.012,ST); poducha(-.255,.255,.39,.53,-.25,.2,K,.055,kolor=BO); poducha(-.245,.245,.46,.9,.17,.3,K,.055,kolor=BO,mac=lambda v:(v[0],v[1],v[2]+.2*(v[1]-.5))); rura([(0,.8,.31),(0,.98,.37)],.014,4,M); poducha(-.13,.13,.92,1.05,.27,.35,K,.035,kolor=BO)
    for s in (-1,1): poducha(s*.295-.045,s*.295+.045,.63,.7,-.2,.24,K,.025,kolor=CZR); rura([(s*.295,.64,.12),(s*.295,.4,.1),(s*.2,.37,.08)],.018,4,M); rura([(s*.15,.37,-.14),(s*.15,.18,-.38)],.015,4,M)
    p(-.2,.2,.145,.18,-.53,-.35,M,.008,None,'',lambda v:(v[0],v[1]-.15*(v[2]+.44),v[2]))
@m
def a_myjka(): # misa na szafce przy ścianie, fotel odchylony tyłem do niej
    p(-.27,.27,.05,.72,.3,.55,K,.02,KO); p(-.24,.24,0,.06,.32,.55,K,0,CZR,'dg'); misa(.56,.44,.88,.15,z=.33); loft([sciety(.3,.22,.71,.04,0,.36),sciety(.3,.22,.76,.04,0,.36)],K,KO); kran(0,.87,.5,.15,.08)
    p(-.21,.21,0,.045,-.4,.05,M,.01,ST); rura([(0,.04,-.17),(0,.37,-.17)],.045,5,M); poducha(-.25,.25,.36,.49,-.56,-.02,K,.05,kolor=GR); poducha(-.24,.24,.44,.86,-.08,.03,K,.05,kolor=GR,mac=lambda v:(v[0],v[1],v[2]+.22*(v[1]-.46)))
    for s in (-1,1): poducha(s*.285-.035,s*.285+.035,.42,.64,-.45,-.02,K,.025,kolor=ZI)
@m
def a_suszarka(): # fotel i kopuła na wysięgniku ze stojaka z tyłu
    nogi(.25,.25,.36,M,(.016,.014),.04,None,0,-.07); poducha(-.26,.26,.34,.48,-.38,.12,K,.05,kolor=GR); poducha(-.25,.25,.42,.95,.07,.18,K,.05,kolor=GR,mac=lambda v:(v[0],v[1],v[2]+.13*(v[1]-.47)))
    for s in (-1,1): poducha(s*.295-.035,s*.295+.035,.36,.65,-.32,.14,K,.03,kolor=GR)
    p(-.2,.2,0,.04,.14,.42,M,.01,ST); rura([(0,.03,.35),(0,1.4,.35),(0,1.5,.3),(0,1.52,.1)],.02,4,M,ST); obrot([(0,1.24),(.15,1.22),(.17,1.14),(.215,1.17),(.205,1.36),(.13,1.49),(0,1.54)],0,.0,8,M,JST); CZ.pop(); obrot([(.17,1.15),(.215,1.17),(.205,1.36),(.13,1.49),(0,1.54)],0,0,8,M,JST); obrot([(0,1.4),(.12,1.36),(.17,1.15)],0,0,8,K,ZI)
# ---------- biura ----------
@m
def a_biurko(): biurko(1.4,0.7,0.75)
@m
def a_biurko_szefa(): biurko(1.8,0.85,0.76,'lp',sukno=True)
@m
def a_szafa_akt(): szafa(1,0.45,1.9,rodzaj='witryna')
@m
def a_sejf(): # pancerny, zielona emalia, drzwi z kołem i zawiasami
    p(-.4,.4,.05,1.35,-.29,.35,K,.03,BU); p(-.36,.36,0,.06,-.26,.32,K,0,CZR,'dg'); p(-.33,.33,.13,1.27,-.325,-.28,K,.015,BU); p(-.27,.27,.19,1.21,-.332,-.32,K,.006,ZI,'t')
    for y in (.32,1.08): rura([(-.35,y-.08,-.31),(-.35,y+.08,-.31)],.022,4,M,ST)
    tarcza(.05,.72,-.33,.05,.03,M,ST); [rura([(.05-cos(a)*.13,.72-sin(a)*.13,-.355),(.05+cos(a)*.13,.72+sin(a)*.13,-.355)],.011,4,M) for a in (.4,.4+pi/3,.4+2*pi/3)]; tarcza(.05,1.0,-.33,.045,.02,M,None)
@m
def a_centrala(): # łącznica telefoniczna z pulpitem i sznurami; telefonistka od przodu
    p(-.6,.6,0,.1,-.02,.28,K,0,CZR); p(-.6,.6,.1,1.45,-.0,.3,D,.012); p(-.6,.6,.7,.76,-.3,.02,D,.01)
    for s in (-1,1): p(s*.57-.025,s*.57+.025,0,.7,-.26,.02,D,.006)
    p(-.54,.54,.84,1.38,-.012,.0,K,0,CZR,'t'); r=np.random.default_rng(1)
    for j in range(4):
        p(-.5,.5,.9+j*.12,.935+j*.12,-.018,-.012,M,0,ST,'t')
        for i in range(8): x=-.46+i*.13; p(x-.012,x+.012,.945+j*.12,.97+j*.12,-.022,-.012,'swiatlo' if r.random()<.18 else K,0,13,'tlp')
    for i in range(6): x=-.4+i*.16; p(x-.012,x+.012,.76,.82,-.12,-.095,K,0,BO,'d')
    for a,b,y in ((-.4,-.2,1.17),(.08,.32,1.05),(-.08,-.33,.93)): rura([(a,.8,-.1),((a+b)/2,.9,-.13),(b,y,-.02)],.006,4,K,BO,False)
@m
def a_maszyna():
    V=[(-.18,0,-.18),(.18,0,-.18),(.18,0,.16),(-.18,0,.16),(-.18,.04,-.18),(.18,.04,-.18),(.18,.12,.02),(-.18,.12,.02),(.18,.12,.16),(-.18,.12,.16)]; dodaj(V,[[4,7,6,5],[7,9,8,6],[0,4,5,1],[1,5,6,8,2],[0,3,9,7,4],[2,8,9,3]],K,None,40,GR)
    for j in range(3): t=.15+j*.27; y=.04+.08*t; z=-.18+.2*t; p(-.15,.15,y,y+.014,z,z+.03,K,0,KR,'d')
    rura([(-.2,.135,.08),(.2,.135,.08)],.024,5,K,CZR); p(-.12,.12,.13,.18,.1,.106,K,0,KR)
@m
def a_lampa_biurkowa(): lampka_biurkowa(0.2,0.32,0.42)
@m
def a_papiery(): p(-.15,.13,0,.03,-.12,.1,K,0,KO,'d'); p(-.12,.15,.028,.045,-.1,.12,K,0,7,'d',lambda v:(v[0]+.12*v[2],v[1],v[2]-.08*v[0])); rura([(-.04,.049,-.06),(.05,.049,.05)],.005,4,K,CZR)
# ---------- kuchnia i zaplecze ----------
@m
def a_kuchnia():
    p(-1.17,1.17,0,.1,-.35,.38,K,0,CZR,'d'); p(-1.2,1.2,.1,.84,-.37,.4,M,.01); p(-1.2,1.2,.84,.87,-.4,.4,M,.008,ST); rura([(-1.15,.78,-.42),(1.15,.78,-.42)],.013,4,M)
    for i in range(3): x=-.8+i*.8; p(x-.33,x+.33,.18,.66,-.385,-.37,M,.008,ST,'t'); p(x-.25,x+.25,.6,.62,-.41,-.385,M,0,None,'t'); [p(x+q-.02,x+q+.02,.72,.76,-.4,-.37,K,0,CZR,'t') for q in (-.18,.18)]
    for x in (-.9,-.3,.3,.9):
        for z in (-.18,.19):
            for s in (-.09,.09): p(x-.17,x+.17,.87,.9,z+s-.01,z+s+.01,K,0,CZR,'d')
@m
def a_okap(): # ścięty ostrosłup, komin do stropu, rant ociekowy
    loft([sciety(2.6,1,0,.02),sciety(2.6,1,.12,.02),sciety(.9,.56,.6,.02,0,.16),sciety(.9,.56,1.29,.02,0,.16)],M,None,30); CZ.pop(); R=lambda w,d,y,z=0:[(-w/2,y,z-d/2),(w/2,y,z-d/2),(w/2,y,z+d/2),(-w/2,y,z+d/2)]; loft([R(2.5,.9,.1),R(2.56,.96,0),R(2.6,1,0),R(2.6,1,.13),R(.9,.56,.62,.16),R(.9,.56,1.29,.16)],M,None,30)
    for i in range(4): x=-.93+i*.62; p(x-.28,x+.28,.075,.105,-.4,.4,M,0,ST,'g')
@m
def a_garnek(): obrot([(0,0),(.145,0),(.15,.2),(.16,.21),(.05,.24),(0,.24)],0,0,8,M); p(-.025,.025,.24,.26,-.02,.02,K,0,CZR); [rura([(s*.14,.15,-.04),(s*.185,.16,-.03),(s*.185,.16,.03),(s*.14,.15,.04)],.008,4,M,ST) for s in (-1,1)]
@m
def a_stol_rob(): # stal, z tyłu niski rant, szuflada, półka z pojemnikami
    p(-.8,.8,.86,.9,-.325,.325,M,.008); p(-.7,-.1,.72,.862,-.29,.25,M,0,ST,'g'); czolo(-.7,-.1,.725,.855,-.29,M,JST); uchwyt(-.4,.79,-.307,.16); p(-.76,.76,.2,.225,-.28,.28,M,.006,ST)
    for sx in (-1,1):
        for sz in (-1,1): p(sx*.76-.02,sx*.76+.02,0,.862,sz*.28-.02,sz*.28+.02,M,0,None,'dg')
    for x,r,h,k in ((-.5,.13,.24,KO),(-.18,.11,.14,7),(.3,.14,.3,None)): obrot([(0,.225),(r,.225),(r,.225+h),(r*.9,.24+h),(0,.24+h)],x,0,8,K if k is not None else M,k)
@m
def a_zlew():
    p(-.68,.68,0,.1,-.27,.3,K,0,CZR,'d'); p(-.7,.7,.1,.74,-.3,.32,M,0); drzwiczki(-.69,.69,.12,.72,-.3,3,M,ST); 
    U=[-.7,-.62,-.06,.06,.62,.7]
    for a,b in ((-.7,-.62),(-.06,.06),(.62,.7)): p(a,b,.74,.9,-.325,.325,M,0)
    for a,b in ((-.62,-.06),(.06,.62)): p(a,b,.74,.9,-.325,-.25,M,0); p(a,b,.74,.9,.2,.325,M,0); p(a,b,.735,.745,-.25,.2,M,0,ST)
    p(-.7,.7,.9,1.0,.305,.325,M,0); rura([(0,.9,.26),(0,1.08,.26),(0,1.1,.2),(0,1.05,.05)],.014,4,M)
@m
def a_lodowka(): p(-.38,.38,0,.08,-.28,.33,K,0,CZR,'d'); p(-.4,.4,.08,1.9,-.29,.35,K,.03,KO); p(-.39,.39,.1,.72,-.335,-.29,K,.015,KO,'t'); p(-.39,.39,.735,1.88,-.335,-.29,K,.015,KO,'t'); p(.28,.31,.5,.68,-.36,-.335,M,0); p(.28,.31,.8,1.1,-.36,-.335,M,0)
@m
def a_chlodnia(): # komora chłodnicza z grubymi drzwiami i agregatem na górze
    p(-1.2,1.2,0,.08,-1.13,1.2,K,0,CZR,'d'); p(-1.2,1.2,.08,2.05,-1.13,1.2,K,.03,KO); 
    for y in (.7,1.4): p(-1.205,1.205,y-.012,y+.012,-1.135,1.205,M,0,ST)
    p(-.52,.52,.1,1.98,-1.15,-1.12,M,.01,ST,'t'); p(-.45,.45,.14,1.92,-1.2,-1.14,K,.02,KR,'t'); [p(-.52,-.4,y-.04,y+.04,-1.215,-1.19,M,.006) for y in (.45,1.6)]; rura([(.36,.9,-1.2),(.36,.92,-1.24),(.36,1.18,-1.24),(.36,1.2,-1.2)],.014,4,M)
    p(.1,1.0,2.05,2.3,-.5,.4,M,.015); [obrot([(.1,0),(.1,.012),(0,.012)],0,0,8,K,CZR,mac=lambda q,x=x:(x+q[0],2.175+q[2],-.5-q[1])) for x in (.33,.77)]
@m
def a_regal_spiz():
    r=np.random.default_rng(11); Y,s=regal(1.2,.45,1.9,4,'stal')
    for j,y in enumerate(Y[:-1]):
        x=-.54
        while x<.42:
            w=r.uniform(.14,.3); h=r.uniform(.14,.3); q=min(w/2,.13)
            if r.random()<.45: cyl(x+q,0,q,y,y+h,K,int(r.choice([0,20,4,5,1])))
            else: p(x,x+w,y,y+h,-.16,.16,K,0,int(r.choice([7,20,9,0])),'d')
            x+=w+.04
@m
def a_waga(): # waga pomostowa: wchodzi się od przodu, tarcza na słupku z tyłu
    p(-.3,.3,.02,.12,-.4,.26,M,.012,ST); p(-.27,.27,.12,.13,-.37,.22,K,0,2,'d'); p(-.08,.08,0,.9,.28,.38,M,.01,JST); obrot([(0,0),(.17,0),(.17,.09),(0,.09)],0,0,8,M,ST,mac=lambda q:(q[0],.93+q[2],.38-q[1])); obrot([(.145,.092),(0,.092)],0,0,8,K,KR,mac=lambda q:(q[0],.93+q[2],.38-q[1])); rura([(0,.93,.283),(.06,1.02,.283)],.007,4,K,BO)
@m
def a_skrzynki(): # trzy ażurowe skrzynki; górna z warzywami, w dolnych ciemne wnętrze
    for i in range(3):
        y=i*.28; g=i==2
        for s in (-1,1):
            B='' if g else ('t' if s<0 else 'f'); C='' if g else ('p' if s<0 else 'l')
            for q in (.03,.15): p(-.3,.3,y+q,y+q+.095,s*.19-.01,s*.19+.01,D,0,None,B); p(s*.28-.01,s*.28+.01,y+q,y+q+.095,-.18,.18,D,0,None,C)
            for t in (-1,1): p(s*.262-.016,s*.262+.016,y,y+.27,t*.165-.015,t*.165+.015,D,0,None,'d')
        if not g: p(-.265,.265,y+.02,y+.24,-.172,.172,K,0,BR,'d')
        else: p(-.27,.27,y+.02,y+.15,-.18,.18,K,0,BR)
    r=np.random.default_rng(4)
    for i in range(6): obrot([(.062,.03),(.066,.06),(.03,.1),(0,.105)],-.18+(i%3)*.18,-.085+(i//3)*.17,8,K,int(r.choice([14,BO,9,14])),y=.68)
@m
def a_wozek_plat(): # niska platforma, pałąk z przodu, cztery kółka
    p(-.3,.3,.16,.2,-.5,.5,D,.012); p(-.28,.28,.13,.165,-.46,.46,M,0,ST); rura([(-.26,.18,-.46),(-.26,.86,-.47),(-.2,.935,-.475),(.2,.935,-.475),(.26,.86,-.47),(.26,.18,-.46)],.016,4,M); rura([(-.26,.55,-.465),(.26,.55,-.465)],.012,4,M)
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.22,.07,sz*.38,.07,.035)
@m
def a_zsyp(): # pion zsypu od podłogi do stropu z uchylną klapą
    p(-.35,.35,0,3.3,-.21,.25,'beton',.01); p(-.25,.25,.8,1.4,-.225,-.2,M,.008,ST,'t'); p(-.21,.21,.85,1.35,-.24,-.22,M,.01,JST,'t'); p(-.09,.09,1.26,1.29,-.27,-.24,M,0)
@m
def a_zlew_gosp(): # nisko zawieszony zlew na nodze, fartuch na ścianie, wiadro pod spodem z boku
    misa(.6,.46,.62,.2,owalna=False,z=.0); p(-.3,.3,.6,.95,.225,.25,K,.006,KO); kran(0,.78,.23,.2,.07); [tarcza(s*.08,.8,.228,.025,.02,M,JST) for s in (-1,1)]; rura([(.12,.42,.08),(.12,0,.08)],.03,5,M,ST); p(-.28,-.24,.4,.44,.1,.25,M,0,ST) ; p(.24,.28,.4,.44,.1,.25,M,0,ST)
    obrot([(0,0),(.1,0),(.13,.23),(.115,.23),(.09,.04),(0,.04)],-.13,-.03,8,K,GR); rura([(-.25,.22,-.03),(-.13,.33,-.06),(-.01,.22,-.03)],.006,4,M)
@m
def a_wozek_sprz():
    p(-.24,.24,.1,.14,-.44,.44,M,.008,ST); rura([(-.22,.14,.42),(-.22,.98,.42),(.22,.98,.42),(.22,.14,.42)],.014,4,M); rura([(-.22,.14,.02),(-.22,.9,.02),(.22,.9,.02),(.22,.14,.02)],.012,4,M)
    p(-.22,.22,.5,.52,.02,.42,M,0,JST); obrot([(0,.14),(.14,.14),(.18,.44),(.15,.44),(.12,.18),(0,.18)],0,-.22,8,K,GR); poducha(-.2,.2,.52,.7,.06,.38,K,.03,kolor=KO); poducha(-.18,.18,.7,.86,.08,.36,K,.03,kolor=6); p(-.19,.19,.14,.4,.06,.38,K,0,7,'d'); rura([(.1,.2,-.2),(.16,1.05,.0)],.012,4,D)
    for sx in (-1,1):
        for sz in (-1,1): cyl(sx*.19,sz*.38,.035,0,.1,K,CZR)
# ---------- pierwsze piętro ----------
@m
def a_podium(): p(-3.2,3.2,0,.11,-1.07,1.07,D,0); p(-3.2,3.2,.11,.15,-1.1,1.1,O,.01)
@m
def a_stol_prez(): # długi stół prezydium: żłobkowany front do sali (+z), od strony siedzących otwarty
    blat(4.2,.7,.722,.76,D,None,.08); p(-2.0,2.0,.1,.724,.2,.23,D,0,None,'g'); n=len(CZ); zlobki(-2.0,2.0,.1,.7,0); V=CZ[n][0]; V[:,0]*=-1; V[:,2]=.23-V[:,2]
    for x in (-1.98,-.67,.67,1.98): p(x-.02,x+.02,0,.724,-.25,.22,D,0,None,'dg')
    for x in (-1.6,-.8,0,.8,1.6): p(x-.105,x+.105,.759,.764,-.25,.04,K,0,KR,'d')
@m
def a_mownica(): p(-.27,.27,0,.05,-.2,.22,K,0,CZR); p(-.26,.26,.05,1.0,-.12,.21,D,.012,None,'',lambda v:(v[0]*(.8+.2*v[1]),v[1],v[2])); p(-.2,.2,.18,.88,.21,.222,D,.006,None,'f',lambda v:(v[0]*(.8+.2*v[1]),v[1],v[2])); p(-.3,.3,.98,1.02,-.25,.25,D,.01,None,'',lambda v:(v[0],v[1]+.16*(v[2]+.25),v[2])); rura([(.12,1.04,.12),(.12,1.12,.1),(.06,1.15,-.02)],[.008,.008,.014],4,M,ST)
@m
def a_ekran(): rura([(-1.5,1.75,0),(1.5,1.75,0)],.05,5,M,JST); p(-1.42,1.42,.04,1.72,-.004,.004,K,0,KR); p(-1.42,1.42,0,.04,-.015,.015,D,0); p(-1.42,-1.34,.04,1.72,-.006,.006,K,0,CZR); p(1.34,1.42,.04,1.72,-.006,.006,K,0,CZR)
@m
def a_rzutnik(): # stolik na kółkach, rzutnik: obiektyw w −z, dwie szpule
    blat(.55,.8,.74,.77,D,None,.05); blat(.44,.62,.3,.32,D,None,.04); [rura([(sx*.22,.74,sz*.32),(sx*.25,0,sz*.36)],[.022,.013],4,D) for sx in (-1,1) for sz in (-1,1)]
    p(-.09,.09,.77,1.0,-.16,.18,K,.02,2); R=lambda z,r:[(cos(t)*r,.9+sin(t)*r,z) for t in (pi/8+i*pi/4 for i in range(8))]; loft([R(-.15,.05),R(-.27,.045),R(-.3,.055),R(-.34,.055)],M,None,40); loft([R(-.341,.042),R(-.343,.042)],'szklo'); p(-.05,.05,.98,1.02,-.05,.12,K,0,ZI,'d')
    for z,y in ((-.14,1.03),(.2,1.0)): S_=lambda x,r:[(x,y+cos(t)*r,z+sin(t)*r) for t in (pi/8+i*pi/4 for i in range(8))]; loft([S_(-.03,.14),S_(-.03,.13)],M); CZ.pop(); [loft([S_(x,.125),S_(x+.008,.125)],M,JST) for x in (.1,.135)]; loft([S_(.107,.08),S_(.136,.08)],K,CZR); p(.05,.11,y-.012,y+.012,z-.012,z+.012,M,0,ST)
@m
def a_bilard():
    p(-.68,.68,.76,.785,-1.3,1.3,K,0,BU,'d'); p(-.7,.7,.5,.76,-1.32,1.32,D,.012)
    for s in (-1,1): p(s*.725-.05,s*.725+.05,.74,.82,-1.4,1.4,D,.014); p(s*.66-.02,s*.66+.02,.78,.812,-1.22,1.22,K,0,18,'d'); p(-.68,.68,.74,.82,s*1.35-.05,s*1.35+.05,D,.014); p(-.56,.56,.78,.812,s*1.285-.02,s*1.285+.02,K,0,18,'d')
    for sx in (-1,1):
        for z in (-1.27,0,1.27): dodaj([(sx*(.655 if z else .68)+.052*cos(-q*pi/4),.8225,z+.052*sin(-q*pi/4)) for q in range(8)],[list(range(8))],K,None,30,CZR)
        for sz in (-1,1): p(sx*.55-.09,sx*.55+.09,0,.52,sz*1.12-.09,sz*1.12+.09,D,.02,None,'g',lambda v,sx=sx,sz=sz:(sx*.55+(v[0]-sx*.55)*(.6+.77*v[1]),v[1],sz*1.12+(v[2]-sz*1.12)*(.6+.77*v[1])))
    B=[(0,-.6)]+[(-.032*j+.064*i,.55+.056*j) for j in range(4) for i in range(j+1)]
    for i,(x,z) in enumerate(B): V=[(x,.785,z),(x-.028,.813,z-.028),(x+.028,.813,z-.028),(x+.028,.813,z+.028),(x-.028,.813,z+.028),(x,.841,z)]; dodaj(V,[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],K,None,80,10 if i==0 else (13,12,4,3,20,5,9,2,14,6)[i%10])
@m
def a_lampa_bilard():
    p(-.03,.03,.3,.34,-.75,.75,M,.006,ST); [rura([(0,.34,s*.55),(0,1.64,s*.55)],.007,4,M,ST) for s in (-1,1)]
    for z in (-.67,0,.67): obrot([(.27,0),(.08,.24),(.03,.3),(0,.3)],0,z,8,K,BU); obrot([(0,.05),(.235,.03)],0,z,8,'swiatlo')
@m
def a_stojak_kije():
    p(-.5,.5,0,.09,-.06,.06,D,.01); p(-.5,.5,1.2,1.26,-.05,.06,D,.01); p(-.48,.48,.09,1.2,.04,.06,D,0); 
    for i in range(6): x=-.4+i*.16; rura([(x,.07,-.01),(x,1.6,-.01)],[.015,.006],4,K,(9,20,9,8,20,9)[i])
@m
def a_stol_brydz(): p(-.45,.45,.7,.74,-.45,.45,D,.014); p(-.38,.38,.738,.744,-.38,.38,K,0,BU,'d'); p(-.38,.38,.63,.7,-.38,.38,D,0,None,'g'); nogi(.4,.4,.7,D,(.028,.016),.04); [p(x-.03,x+.03,.744,.75,z-.045,z+.045,K,0,k,'d') for x,z,k in ((-.08,0,BO),(.05,.02,KR),(.2,-.25,KR),(-.2,.25,KR))]
@m
def a_komoda(): komoda(0.9,0.42,0.85)
@m
def a_regal_ksiazki(): regal(1,0.35,2.1,5,zaw='ksiazki')
@m
def a_stol_czyt(): stol(1.6,0.9,0.76)
@m
def a_kozetka(): nogi(.88,.27,.55,M,(.016,.016),.02); p(-.95,.95,.52,.57,-.31,.31,M,.008,ST); poducha(-1,.45,.57,.67,-.35,.35,K,.04,kolor=GR); poducha(.45,1,.57,.67,-.35,.35,K,.04,kolor=GR,mac=lambda v:(v[0],v[1]+.14*(v[0]-.45),v[2])); p(-.9,.4,.668,.676,-.352,.352,K,0,KR)
@m
def a_szafka_lek(): # szkło w stalowej ramie, w środku słoje
    p(-.38,.38,0,.1,-.16,.18,M,0,ST); p(-.4,.4,.1,.6,-.18,.2,K,.012,KO); drzwiczki(-.39,.39,.12,.58,-.18,2,K,KO); p(-.4,.4,1.66,1.7,-.2,.2,K,.008,KO); p(-.4,.4,.6,1.66,.18,.2,K,0,KO)
    for s in (-1,1): p(s*.385-.015,s*.385+.015,.6,1.66,-.19,.2,K,0,KO)
    p(-.012,.012,.6,1.66,-.19,-.17,K,0,KO); r=np.random.default_rng(2)
    for y in (.6,.95,1.3): 
        p(-.37,.37,y-.008,y+.008,-.15,.18,'szklo',0)
        for i in range(6): x=-.3+i*.12; k=int(r.choice([0,9,6,8,1])); h=r.uniform(.1,.2); p(x-.035,x+.035,y+.008,y+h,.0,.07,K,0,k,'d'); p(x-.02,x+.02,y+h,y+h+.025,.015,.055,K,0,CZR,'d')
@m
def a_waga_lek(): p(-.2,.2,.02,.09,-.27,.2,K,.012,KO); p(-.17,.17,.09,.1,-.24,.1,K,0,CZR,'d'); p(-.035,.035,.06,1.38,.17,.24,K,.008,KO); p(-.2,.2,1.38,1.42,.13,.17,M,.006); p(.03,.07,1.36,1.45,.11,.15,M,0,ST); p(-.1,.1,.0,.06,.12,.28,K,.01,KO)
@m
def a_stolik_zab():
    for sx in (-1,1):
        for sz in (-1,1): rura([(sx*.28,.05,sz*.19),(sx*.28,.85,sz*.19)],.011,4,M); cyl(sx*.28,sz*.19,.022,0,.05,K,CZR)
    for y in (.28,.76): p(-.29,.29,y,y+.02,-.2,.2,M,.004); p(-.29,.29,y+.02,y+.045,.19,.2,M,0)
    p(-.2,-.02,.78,.8,-.12,.08,M,0,ST); cyl(.12,.02,.045,.78,.88,'szklo'); poducha(-.2,.15,.3,.38,-.13,.12,K,.02,kolor=KO)
@m
def a_regal_posciel(): regal(1.2,0.45,2,4,'stal',zaw='posciel')
@m
def a_stos_krzesel(): # trzy puste ramy pod spodem i całe krzesło na wierzchu
    for i in range(3):
        y,z=.177*i,-.04*i
        for s in (-1,1): p(s*.2-.016,s*.2+.016,y,y+.44,z-.24,z-.21,D,0,None,'dg',lambda v,s=s,y=y:(v[0]-s*.04*(v[1]-y),v[1],v[2])); p(s*.19-.014,s*.19+.014,y,y+.8,z+.17,z+.2,D,0,None,'d')
        poducha(-.215,.215,y+.4,y+.46,z-.24,z+.17,O,.03); p(-.2,.2,y+.58,y+.81,z+.16,z+.2,O,.012)
    krzeslo(.46,.5,.82,y=.53,z=-.12)
@m
def a_stos_stolow(): # złożone stoły na wózku, oparte na sztorc
    p(-.88,.88,.1,.15,-.28,.28,M,.01,ST); [rura([(s*.86,.13,-.24),(s*.86,.9,-.24),(s*.86,.9,.24),(s*.86,.13,.24)],.015,4,M) for s in (-1,1)]
    for i in range(5): z=-.2+i*.1; p(-.8,.8,.15,1.08,z-.018,z+.018,D,.006); rura([(-.6,.2,z+.035),(-.6,.95,z+.035)],.012,4,M,ST); rura([(.6,.2,z+.035),(.6,.95,z+.035)],.012,4,M,ST)
    for sx in (-1,1):
        for sz in (-1,1): cyl(sx*.75,sz*.24,.05,0,.1,K,CZR)
if __name__=='__main__':
    brak=[n for n in WY if n.startswith('a_') and n not in MEBLE]; print('brak modeli',brak)
    arkusz('A') # podgląd wybranych id; A.json zawsze zawiera komplet
    J={}
    for n in MEBLE: c=czesci(MEBLE[n]); P=np.concatenate([q[0] for q in c]); a,b=P.min(0),P.max(0); J[n]={'w':round(float(b[0]-a[0]),3),'h':round(float(b[1]),3),'d':round(float(b[2]-a[2]),3),'tr':sum(len(f)-2 for q in c for f in q[1]),'od':round(float(a[1]),3)}
    json.dump(J,open(KAT+'meble/A.json','w'),indent=0)
