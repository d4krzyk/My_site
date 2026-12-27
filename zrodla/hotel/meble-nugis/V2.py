# WARIANTY I NOWE RZECZY (2026-12-27). Hotel kupował meble kompletami, więc wariant to osobny komplet z własną konstrukcją, a nie ta sama bryła w innym kolorze.
#   (bez końcówki) MIÓD: skośne nogi, bordowe muszle i stopki, płyciny z łukiem, ceglaste obicie: B2.py i W.py
#   _o ORZECH: gruba rama jak obudowa telewizora na drewnianych płozach, zamiast uchwytów długie jasne listwy, piaskowy sztruks
#   _l LAKIER: białe korpusy o ściętych narożach na giętej rurce, szałwiowe fronty z okrągłymi otworami, jasne blaty, musztardowe obicie
# Rzuty i wysokości jak w MIODZIE, więc układy pokoi zostają. g_*: drobiazgi gości. n_*: rzeczy, których brakowało w rzutach.
from B2 import *
OR='orzech'; JA='jasny'; OP='obicie-p'; OM='obicie-m'; BI=Q['biel']; SA=Q['szalwia']
def kpl(**zm):   # dekorator: podmienia materiały gotowej rzeczy
    def d(f):
        def g(): n=len(CZ); f(); CZ[n:]=[(c[0],c[1],zm.get(c[2],c[2]),*c[3:]) for c in CZ[n:]]; CZ[n:]=[prazki(c) if c[2] in(OP,OM) and c[3] is None else c for c in CZ[n:]]
        g.__name__=f.__name__; g.__module__='__main__'; MEBLE[f.__name__]=g; return g
    return d
def prazki(c):   # obicie z kierunkiem: każda poduszka rzutowana z własnych sześciu stron, prążek biegnie przód–tył albo góra–dół
    P=np.array(c[0],float); q=P-P.mean(0); A=np.linalg.svd(q,full_matrices=False)[2]; ix=int(np.argmax(np.abs(A[:,0]))); X=A[ix]*np.sign(A[ix][0]); B=[A[i] for i in range(3) if i!=ix]; B=[b if abs(b[0])<.02 else b for b in B]; S=uvm.KAFEL[c[2]]; U=[]
    for f in c[1]:
        p=q[f]; n=sum((np.cross(p[a]-p[0],p[(a+1)%len(f)]-p[0]) for a in range(len(f))),np.zeros(3)); d=[abs(n@X),abs(n@B[0]),abs(n@B[1])]; k=int(np.argmax(d)); a,b=((B[1],B[0]) if k==0 else (X,B[1]) if k==1 else (X,B[0])); U.append([(float(v@a)/S,float(v@b)/S) for v in p])
    return (c[0],c[1],c[2],U,*c[4:])
ko=kpl(drewno=OR)
def slup(R,mat=DR,kolor=None): loft3([[(x+a*u,y,z+b*v) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z,a,b in R],mat,kolor,30)   # słupek/noga: (y, x, z, pół szer., pół gł.)
# ================= ORZECH =================
def ramaO(hw,hd,y0,y,g=.048,ch=.034):   # obudowa: góra i boki zacięte na skos, jeden gruby pas dookoła
    przod([(-hw,y-ch),(-hw+g,y-g),(hw-g,y-g),(hw,y-ch),(hw-ch,y),(-hw+ch,y)],0,2*hd,DR,None,.009)
    for s in (-1,1): P=[(-hw,y0),(-hw+g,y0),(-hw+g+.002,y-g+.007),(-hw+.012,y-ch+.001),(-hw,y-ch-.004)]; przod(P if s<0 else [(-x,q) for x,q in P[::-1]],0,2*hd-.008,DR,None,.008)
def ploza(x,hd,h,g=.055):   # płoza: dwie nogi i stopa z jednej deski
    bokd([(-hd*.88,0),(hd*.88,0),(hd*.93,.030),(hd*.80,h+.012),(hd*.48,h+.012),(hd*.52,.046),(-hd*.52,.046),(-hd*.48,h+.012),(-hd*.80,h+.012),(-hd*.93,.030)],x,g,DR,None,.007)
def lis(x0,x1,y,z,mat=JA): przod([(x0,y-.017),(x1,y-.017),(x1-.004,y+.017),(x0+.004,y+.017)],z-.012,.034,mat,None,.007)   # długa jasna listwa: palce wchodzą od spodu
def lisp(x,y0,y1,z,mat=JA): przod([(x-.017,y0),(x+.017,y0),(x+.017,y1),(x-.017,y1)],z-.012,.034,mat,None,.007)
def korpO(hw,hd,y,D,h=.12,g=.048,otw=()):   # skrzynia w ramie: D [(x0,x1,y0,y1,rodzaj)], rodzaj: 's' szuflada, 'p'/'l' drzwi z listwą przy prawej/lewej krawędzi, 'w' wnęka
    ramaO(hw,hd,h,y,g); [ploza(s*(hw-.13 if hw>.3 else hw-.065),hd,h) for s in (-1,1)]
    przod([(-hw+g-.006,h+.005),(hw-g+.006,h+.005),(hw-g+.006,h+g),(-hw+g-.006,h+g)],0,2*hd-.016,DR,None,.007); z=-hd+.028
    skrzynia(-hw+g-.006,hw-g+.006,h+g-.006,y-g+.006,z,hd-.010,[d[:4] for d in D if d[4]!='w'],r=.004)
    for a,b,c,d,k in D:
        if k=='w': continue
        szuflada(a,b,c,d,z,uch=None)
        if k=='s': lis(a+.018,b-.018,d-.035,z)
        else: lisp((b-.032) if k=='p' else (a+.032),c+.05,d-.05,z)
def rzedy(x0,x1,y0,y1,n,m=1,s=.018,k='s'): W_=(x1-x0-s*(m-1))/m; H=(y1-y0-s*(n-1))/n; return [(x0+i*(W_+s),x0+i*(W_+s)+W_,y0+j*(H+s),y0+j*(H+s)+H,k) for i in range(m) for j in range(n)]
@ko
@mebel
def b_nocny_o():   # cecha: półka na książkę otwarta na wylot między ramą a jedną szufladą
    hw,hd,y,h=.205,.185,.50,.092; ramaO(hw,hd,h,y); [ploza(s*(hw-.055),hd,h,.05) for s in (-1,1)]; przod([(-.163,h+.005),(.163,h+.005),(.163,h+.045),(-.163,h+.045)],0,2*hd-.016,DR,None,.007)
    D=(-.140,.140,.278,.432); skrzynia(-.163,.163,.255,.458,-hd+.026,hd-.012,[D],r=.004); szuflada(*D,-hd+.026,uch=None); lis(-.122,.122,.400,-hd+.026)
    plan([(-.10,-.125),(.09,-.125),(.09,.07),(-.10,.07)],.152,.036,KL,Q['cegla'],.006)
@ko
@mebel
def b_komoda_o(): korpO(.59,.19,.72,rzedy(-.522,.11,.195,.645,3)+[(.135,.522,.195,.645,'l')])   # cecha: trzy długie szuflady i jedne drzwiczki
@ko
@mebel
def b_szafka_tv_o():   # cecha: wnęka pod telewizorem przez całą szerokość, pod nią szuflada
    hw,hd,y,h=.245,.215,.72,.115; ramaO(hw,hd,h,y); [ploza(s*(hw-.06),hd,h) for s in (-1,1)]; przod([(-.203,h+.005),(.203,h+.005),(.203,h+.045),(-.203,h+.045)],0,2*hd-.016,DR,None,.007)
    D=(-.178,.178,.178,.395); skrzynia(-.203,.203,.155,.425,-hd+.026,hd-.012,[D],r=.004); szuflada(*D,-hd+.026,uch=None); lis(-.158,.158,.360,-hd+.026); klocek(-.203,.203,.42,.68,hd-.034,hd-.014,DR)
    for i,(k,a) in enumerate((('granat',.08),('krem',-.05))): plan([(x*cos(a)-z*sin(a)-.02,z*cos(a)+x*sin(a)-.02) for x,z in ((-.13,-.10),(.13,-.10),(.13,.10),(-.13,.10))],.438+i*.027,.030,KL,Q[k],.005)
@ko
@mebel
def b_szafa_o():   # cecha: rama do podłogi prawie, dwa gładkie skrzydła i listwa przez całą wysokość pośrodku
    hw,hd=.47,.29; korpO(hw,hd,2.08,[(-.405,-.010,.60,2.01,'p'),(.010,.405,.60,2.01,'l'),(-.405,.405,.195,.575,'s')],.12,.052)
@ko
@mebel
def b_biurko_o():   # cecha: blat, który z prawej załamuje się i schodzi do ziemi, z lewej wisi na słupku szuflad
    y=.745; g=.05; hw=.55; hd=.245; ch=.034
    przod([(-hw,y-g),(hw-g,y-g),(hw,y-ch),(hw-ch,y),(-hw,y)],0,2*hd,DR,None,.009); przod([(hw-g,.0),(hw,.0),(hw,y-ch-.004),(hw-.012,y-ch+.001),(hw-g-.002,y-g+.007)],0,2*hd-.008,DR,None,.008)
    D=rzedy(-.505,-.215,.19,.655,3); przod([(-.535,.115),(-.185,.115),(-.185,.70),(-.535,.70)],.012,2*hd-.05,DR,None,.008); CZ.pop(); skrzynia(-.535,-.185,.115,.702,-hd+.022,hd-.014,[d[:4] for d in D],r=.01); [szuflada(*d[:4],-hd+.022,uch=None) for d in D]; [lis(d[0]+.016,d[1]-.016,d[3]-.032,-hd+.022) for d in D]
    [ploza(x,hd-.01,.115,.05) for x in (-.485,-.235)]; przod([(-.19,.40),(hw-g+.006,.40),(hw-g+.006,y-g+.006),(-.19,y-g+.006)],hd-.055,.026,DR,None,.006)
@ko
@mebel
def b_krzeslo_o():   # cecha: siedzisko i oparcie to jeden gięty arkusz sklejki, na nim piaskowa poduszka
    B=[(-.205,.435),(-.15,.445),(.0,.430),(.12,.425),(.175,.445),(.205,.50),(.225,.60),(.245,.72),(.25,.815)]; w=[.185,.205,.212,.205,.195,.185,.195,.200,.165]; g=.011; R=[]
    for i,(z,y) in enumerate(B):
        a=np.array(B[min(i+1,8)])-np.array(B[max(i-1,0)]); a=a/np.linalg.norm(a); n=np.array([-a[1],a[0]]); wg=.030*(i>4)*(1 if i>5 else .5); r=[]
        for u,o in ((-1,-1),(-.5,-1),(0,-1),(.5,-1),(1,-1),(1,1),(.5,1),(0,1),(-.5,1),(-1,1)): q=np.array((z,y))+n*g*o; r.append((u*w[i],q[1],q[0]-wg*u*u+wg*.3))
        R.append(r)
    loft3(R,DR,None,50); c=CZ.pop(); P=np.array(c[0],float); L=np.r_[0,np.cumsum([math.dist(B[i],B[i+1]) for i in range(8)])]; CZ.append((c[0],c[1],DR,[[(.125+P[v][0]/.92+.019*(v%10>4)*(len(f)==4),L[v//10]/1.2+.3+(.019*(v%10>4) if len(f)>4 else 0)) for v in f] for f in c[1]],c[4],c[5]))   # słój biegnie jednym ciągiem z siedziska w oparcie
    for s in (-1,1):
        slup([(0,s*.200,-.200,.015,.016),(.25,s*.182,-.178,.020,.021),(.434,s*.165,-.155,.024,.024)]); slup([(0,s*.200,.215,.015,.016),(.25,s*.180,.170,.020,.021),(.434,s*.160,.120,.024,.024)]); pasek([(s*.170,.395,-.165),(s*.166,.395,.135)],.045,.024,f=.006)
    pasek([(-.170,.393,-.158),(.170,.393,-.158)],.042,.022,f=.006); pasek([(-.168,.393,.125),(.168,.393,.125)],.042,.022,f=.006)
    siedzisko([(x,z-.03) for x,z in obrys(.180,.155,.05,.165,(.012,0,0))],.438,.478,OP,puch=.014,szew=False)
@ko
@mebel
def b_puf_o():   # cecha: ławka z trzech listew, a na niej krótsza poduszka, więc z jednej strony można postawić torbę
    for z in (-.142,0,.142): plan([(-.44,z-.060),(.44,z-.060),(.44,z+.060),(-.44,z+.060)],.315,.040,DR,None,.009)
    for s in (-1,1): bokd([(-.185,0),(.185,0),(.200,.035),(.185,.302),(-.185,.302),(-.200,.035)],s*.33,.05,DR,None,.009)
    pasek([(-.33,.13,0),(.33,.13,0)],.06,.03,JA,f=.007); siedzisko([(x-.10,z) for x,z in obrys(.325,.195,.04)],.330,.405,OP,puch=.018)
@ko
@mebel
def b_stol4_o(): stolO(obrys(.42,.42,.17,luk=(.0,.0,.0)),1)   # cecha: dwie deski na krzyż zamiast nóg, zwężone w talii
@ko
@mebel
def b_stol_ok_o(): stolO([(cos(a)*.55,sin(a)*.55) for a in np.arange(12)*pi/6+pi/12],1.18)
def stolO(O,q):
    blat(O,.69,.75)
    for a in (pi/4,-pi/4):
        c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]+s*p[2],p[1],-s*p[0]+c*p[2]); k=.0 if a>0 else .006
        deska([(u*q,v) for u,v in [(-.40,0),(-.27,0),(-.235,.035+k),(.235,.035+k),(.27,0),(.40,0),(.385,.06),(.16,.22),(.12,.40),(.20,.56),(.38,.655+k),(.38,.698+k),(-.38,.698+k),(-.38,.655+k),(-.20,.56),(-.12,.40),(-.16,.22),(-.385,.06)]],.05,DR,None,.009,M)
@ko
@mebel
def b_stolik_m_o():   # cecha: kostka otwarta z dwóch stron, z gazetami w środku
    ramaO(.215,.205,.0,.46,.045); przod([(-.175,.10),(.175,.10),(.175,.145),(-.175,.145)],0,.394,DR,None,.007); klocek(-.176,.176,.14,.42,-.012,.012,DR)
    for i,(k,a) in enumerate((('niebieski',.05),('krem',-.09),('cegla2',.06))): plan([(x*cos(a)-z*sin(a),z*cos(a)+x*sin(a)-.10) for x,z in ((-.11,-.075),(.11,-.075),(.11,.075),(-.11,.075))],.157+i*.024,.028,KL,Q[k],.004)
NER=[(-.385,.02),(-.36,-.16),(-.24,-.275),(-.05,-.285),(.13,-.235),(.29,-.24),(.385,-.12),(.385,.06),(.29,.215),(.12,.235),(-.02,.185),(-.16,.23),(-.31,.20)]
@ko
@mebel
def b_stolik_o():   # cecha: blat-nerka na trzech rozchylonych nogach, pod nim mniejsza nerka na gazety
    O=ccw([(x,z*1.28+.02) for x,z in NER]); blat(O,.375,.435); plan([(x*.60,z*.60) for x,z in O],.185,.026,DR,None,.007)
    for x,z in ((-.225,-.16),(.255,-.15),(.02,.155)): l=math.hypot(x,z); slup([(0,x+x/l*.075,z+z/l*.075,.016,.016),(.19,x+x/l*.035,z+z/l*.035,.021,.021),(.385,x,z,.030,.030)]); pasek([(x*.35,.185,z*.35),(x+x/l*.03,.185,z+z/l*.03)],.016,.026,f=.004)
def fotelO(hw,n,mt=OP):   # rodzina: drewniana rama z szerokimi, łukowatymi podłokietnikami, w niej luźne poduchy
    x=hw-.035
    for s in (-1,1):
        slup([(0,s*x,-.375,.020,.022),(.30,s*x,-.340,.026,.030),(.560,s*x,-.310,.024,.028)]); slup([(0,s*x,.405,.020,.022),(.28,s*x,.335,.026,.032),(.535,s*x,.290,.024,.028)])
        pasek([(s*x,.545,-.405),(s*x,.578,-.30),(s*x,.580,-.08),(s*x,.552,.18),(s*x,.528,.36)],.036,.082,f=.010,H=[.028,.036,.038,.036,.030]); pasek([(s*(x-.006),.325,-.352),(s*(x-.006),.265,.355)],.075,.030,f=.008)
        slup([(.255,s*(x-.052),.235,.022,.026),(.55,s*(x-.052),.315,.021,.023),(.800,s*(x-.052),.395,.018,.018)]); pasek([(s*(x+.0),.283,.245),(s*(x-.056),.283,.245)],.05,.04,f=.006)
    pasek([(-x,.300,-.335),(x,.300,-.335)],.075,.032,f=.008); pasek([(-x,.262,.330),(x,.262,.330)],.07,.032,f=.008); m=.020
    for y,z in ((.47,.297),(.63,.342),(.775,.386)): pasek([(-x+.05,y,z),(0,y,z+.012),(x-.05,y,z)],.060,.022,f=.006)
    iw=hw-.095; w=iw/n; klocek(-x+.004,x-.004,.268,.292,-.32,.32,DR,None,lambda p:(p[0],p[1]-.085*(p[2]+.02)+.0,p[2]))
    for i in range(n):
        cx=-iw+w*(2*i+1); T=lambda p,cx=cx:(p[0]+cx,p[1]-.085*p[2],p[2]-.055); siedzisko(obrys(w-.006,.320,.05,luk=(.02,0,.0)),.285,.420,mt,None,T,.035)
        G=lambda p,cx=cx:(p[0]+cx,.44+(p[2]+.18)*1.0,.235-p[1]+.275*(p[2]+.18)); siedzisko(obrys(w-.006,.180,.05,luk=(0,.02,0)),-.055,.075,mt,None,G,.028)
@ko
@mebel
def b_fotel_o(): fotelO(.43,1)
@ko
@mebel
def b_sofa2_o(): fotelO(.80,2)
@ko
@mebel
def b_sofa3_o(): fotelO(1.09,3)
def posciel(hw,npod,kol):   # pościel z rodziny łóżek, bez ramy
    n=len(CZ); lozko(hw,npod,kol); CZ[n:]=[c for c in CZ[n:] if c[2]==KL]
def koc(hw,z0,z1,mt='v2-krata',kolor=None):   # złożony koc w nogach łóżka
    X=hw+.018; loft3([[(x,y+.004*sin(z*9+x*5),z) for x,y in ((-X-.012,.25),(-X-.008,.50),(-X+.045,.582),(-X*.4,.608),(X*.4,.608),(X-.045,.582),(X+.008,.50),(X+.012,.25),(X-.012,.25),(X-.04,.49),(-X+.04,.49),(-X+.012,.25))][::-1] for z in (z0,z0+.018,z1-.018,z1)],mt,kolor,50)
def lozkoO(hw,npod,glow):   # rodzina: skrzynia na płozach, zagłówek z poziomych pól z półeczką na górze
    for s in (-1,1): pasek([(s*(hw-.012),.255,-1.018),(s*(hw-.012),.255,.985)],.16,.045,f=.010)
    przod([(-hw+.03,.178),(hw-.03,.178),(hw-.03,.335),(-hw+.03,.332)],-1.026,.040,DR,None,.010); klocek(-hw+.02,hw-.02,.20,.29,-1.012,.98,DR)
    for z in (-.66,.62): przod([(-hw+.10,0),(hw-.10,0),(hw-.07,.035),(hw-.12,.21),(hw-.30,.21),(hw-.27,.048),(-hw+.27,.048),(-hw+.30,.21),(-hw+.12,.21),(-hw+.07,.035)],z,.06,DR,None,.009)
    k=3; y0=.16; H=(glow-.05-y0)/k
    for i in range(k): przod([(-hw-.0,y0+i*H),(hw,y0+i*H),(hw,y0+(i+1)*H-.012),(-hw,y0+(i+1)*H-.012)],1.0,.048-.002*(i%2),DR,None,.011)
    for s in (-1,1): klocek(s*hw*.62-.05,s*hw*.62+.05,y0+.02,glow-.03,1.0,1.034,DR)
    plan([(-hw-.004,.930),(hw+.004,.930),(hw+.004,1.045),(-hw-.004,1.045)],glow-.024,.040,JA,None,.009)
@ko
@mebel
def b_lozko1_o(): lozkoO(.465,1,.93); posciel(.408,1,Q['cegla']); koc(.410,-.84,-.42)
@ko
@mebel
def b_lozko2_o(): lozkoO(.835,2,.96); posciel(.778,2,Q['cegla']); koc(.780,-.84,-.42)
@wisi
@ko
@mebel
def b_lampka_o():   # cecha: grzybek: porcelanowy pękaty trzon i wielki kapelusz do połowy wysokości
    toczone([(.070,0),(.078,.012),(.074,.035),(.046,.10),(.040,.16),(.050,.205)],KL,Q['porcelana'],8,kat=50); toczone([(.040,.196),(.108,.176),(.118,.190),(.112,.245),(.084,.300),(.045,.328),(0,.334)],'swiatlo',None,8,kat=60); toczone([(.024,.326),(.024,.340),(.014,.350),(0,.352)],DR,None,8,kat=40)
@ko
@mebel
def b_lampa_o():   # cecha: lampa ze stolikiem: słupek przechodzi przez okrągły blat na książkę
    toczone([(.195,0),(.205,.012),(.200,.030),(.06,.048),(.030,.06)],DR,None,8,kat=35); toczone([(.026,.04),(.028,.60),(.024,.90),(.020,1.21)],DR,None,8); blat([(cos(pi/8+i*pi/4)*.205,sin(pi/8+i*pi/4)*.205) for i in range(8)],.555,.600); toczone([(.030,.535),(.075,.558)],DR,None,8)
    toczone([(.19,1.180),(.205,1.185),(.215,1.215),(.205,1.40),(.170,1.545),(.150,1.56),(.03,1.545)],'swiatlo',None,8,kat=40); toczone([(.205,1.176),(.217,1.180),(.224,1.206),(.212,1.21)],KL,Q['cegla'],8,kat=35); toczone([(.018,1.17),(.018,1.572),(.026,1.582),(0,1.60)],DR,None,8)
    plan([(.02,-.17),(.16,-.12),(.11,.0),(-.03,-.05)][::1],.612,.030,KL,Q['granat'],.004)
@wisi
@ko
@mebel
def b_wieszak_o():   # cecha: jedna szeroka deska, z której odchylają się cztery kołki-płetwy, i półka na czapki
    przod([(-.345,.035),(.345,.035),(.345,.215),(-.345,.215)],.080,.030,DR,None,.010); plan([(-.345,-.09),(.345,-.09),(.345,.088),(-.345,.088)],.300,.030,DR,None,.009)
    for s in (-1,1): bokd([(.088,.20),(.088,.292),(-.06,.292),(.02,.24),(.055,.20)],s*.24,.028,DR,None,.006)
    for x in (-.255,-.085,.085,.255): bokd([(.072,.055),(.072,.155),(.03,.150),(-.040,.172),(-.062,.150),(-.02,.085),(.03,.055)],x,.040,JA,None,.007)
@ko
@mebel
def b_lustro_d_o():   # cecha: prostokąt w grubej ramie z półeczką na klucze na jednej trzeciej wysokości
    O=[(-.30,.015),(.30,.015),(.315,.03),(.315,1.64),(.285,1.67),(-.285,1.67),(-.315,1.64),(-.315,.03)]; ramka(O,.055,.030,.050,DR,None,None,Q['szklo']); przod([(-.325,.0),(.325,.0),(.325,.055),(-.325,.055)],-.002,.070,DR,None,.010)
def zas(Y,P,k,n=5,mt=KL): tkanina(P,Y,n,.034,.02,mt,k,kat=72)
@ko
@mebel
def b_zaslona_o():   # cecha: ciężka, wisi prosto do podłogi; u dołu szeroki ciemny pas
    P=[(-.165,0),(.165,0)]; zas([(.020,1.0,1.10,0,.036),(.09,1.0,1.10,0,.036),(.392,1.0,1.10,0,.040),(.402,1.0,1.10,0,.018)],P,Q['granat']); tkanina(P,[(.36,.985,1.10,0,.008),(.398,.985,1.10,0,.010),(.43,1.0,1.08,0,.026),(.9,1.0,1.02,0),(1.7,1,1,0),(2.6,1,.95,0),(3.02,1,.9,0),(3.115,1,.62,0)],5,.034,.026,KL,Q['piasek'],kat=72)
    walec((-.172,3.09,0),(.172,3.09,0),.022,DR,None,8); [toczone([(.030,-.006),(.034,0),(.034,.012),(0,.014)],DR,None,8,mac=okrx(s*.166,3.09,0,s),kat=40) for s in (-1,1)]; bokd([(.08,3.04),(.08,3.19),(.05,3.19),(-.03,3.145),(-.03,3.11),(.03,3.10)],.0,.03,DR,None,.006)
@ko
@mebel
def b_tv_o():   # cecha: szeroka obudowa, obok ekranu żaluzja głośnika z pionowych listew
    F=lambda p:(p[0],p[2],-p[1]); Z=lambda w,h,cx,cy,r:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
    loft([(-.10,Z(.215,.140,0,.205,.02)),(.150,Z(.235,.158,0,.205,.02)),(.172,Z(.230,.153,0,.205,.02)),(.172,Z(.215,.138,0,.205,.015)),(.150,Z(.208,.131,0,.205,.012))],DR,None,30,F); loft([(-.175,Z(.12,.09,0,.200,.03)),(-.095,Z(.18,.115,0,.200,.03))],KL,Q['czern'],32,F)
    E=lambda w,h,r:Z(w,h,-.062,.205,r); loft([(.146,E(.140,.122,.03)),(.166,E(.140,.122,.03)),(.166,E(.126,.108,.035)),(.152,E(.112,.094,.03))],KL,Q['krem'],30,F,True,False); loft([(.150,E(.116,.098,.03)),(.160,E(.09,.076,.035)),(.165,E(.045,.038,.02))],'szklo',None,80,F,False)
    for i in range(4): klocek(.092+i*.028,.108+i*.028,.205,.315,-.170,-.146,JA)
    for x in (.115,.172): toczone([(.026,-.006),(.026,.004),(.022,.022),(0,.024)],JA,None,8,mac=okr(x,.135,-.150),kat=35)
    [bokd([(-.13,0),(.13,0),(.115,.052),(-.115,.052)],s*.15,.04,DR,None,.006) for s in (-1,1)]
def regalK(PO,KS,z=.02,dz=0): 
    for y,L in zip(PO,KS): [ksiazka(x-.036,y,.072,h,.19,c,0,z) for x,h,c in L]
@ko
@mebel
def b_regal_o():   # cecha: drabina: trzy słupki, półki na przemian długie i krótkie
    for s in (-1,1):
        for z in (-.135,.135): przod([(s*.475-.022,0),(s*.475+.022,0),(s*.475+.022,2.08),(s*.475-.022,2.08)],z,.044,DR,None,.008)
        for y in (.10,.62,1.10,1.58,2.02): bokd([(-.120,y-.020),(.120,y-.020),(.120,y+.020),(-.120,y+.020)],s*.475,.030,DR,None,.005)
    D=[(-.43,-.008,.15,.565,'p'),(.008,.43,.15,.565,'l')]; skrzynia(-.458,.458,.115,.60,-.140,.145,[d[:4] for d in D],r=.006)
    for a,b,c,d,k in D: szuflada(a,b,c,d,-.140,uch=None); lisp((b-.032) if k=='p' else (a+.032),c+.05,d-.05,-.140)
    for y in (.595,1.075,1.555,1.995): plan([(-.462,-.142),(.462,-.142),(.462,.142),(-.462,.142)],y+.018,.036,DR,None,.006)
    klocek(-.455,.455,.60,2.0,.118,.132,DR); regalK((.628,1.108,1.588),(((-.40,.28,'granat'),(-.325,.25,'krem'),(-.245,.30,'cegla'),(-.165,.27,'granat')),((.16,.29,'piasek'),(.24,.26,'bordo'),(.32,.30,'krem'),(.40,.27,'niebieski')),((-.40,.27,'krem'),(-.32,.30,'cegla'))),-.02)
    paczka(.22,.628,-.01,.15,.16,.105,Q['piasek2'],0); toczone([(.05,0),(.085,.05),(.09,.11),(.04,.17),(.045,.20),(.034,.20),(.022,.17)],KL,Q['cegla2'],8,-.22,0,1.108,kat=45); paczka(.20,1.588,-.01,.18,.13,.105,Q['krem'],0)
@ko
@mebel
def b_kwiat_o():   # cecha: wysokie, sztywne miecze sansewierii w donicy zawieszonej w drewnianym krześle-stojaku
    for sx in (-1,1):
        for sz in (-1,1): slup([(0,sx*.235,sz*.235,.018,.018),(.44,sx*.200,sz*.200,.022,.022),(.47,sx*.198,sz*.198,.018,.018)])
    for a in (0,pi/2): M=lambda p,a=a:(p[0]*cos(a)-p[2]*sin(a),p[1]+.012*(a>0),p[0]*sin(a)+p[2]*cos(a)); 
    for s in (-1,1): pasek([(-.205,.30,s*.176),(.205,.30,s*.176)],.05,.030,f=.006); pasek([(s*.176,.30,-.205),(s*.176,.30,.205)],.044,.028,f=.006)
    toczone([(0,.115),(.120,.115),(.140,.130),(.196,.40),(.215,.415),(.215,.462),(.200,.470),(.180,.465),(.176,.43)],KL,Q['porcelana'],8,kat=40); toczone([(.182,.435),(.10,.447),(0,.450)],KL,8,8); rn=np.random.default_rng(5)
    for i in range(11):
        a=i*2.4; r=.035+.105*(i/10); h=.78-.40*(i/10)+rn.uniform(-.05,.05); c,s=cos(a),sin(a); t=.05+.10*(i/10); w=.036; R=[]
        for q,k,g in ((0,.62,.010),(.35,1,.012),(.75,.86,.010),(.94,.40,.006),(1,.06,.003)): cx,cz=c*(r+t*q*h),s*(r+t*q*h); R.append([(cx-s*w*k*u+c*(g*v+ (.010*abs(u))),.43+h*q,cz+c*w*k*u+s*(g*v+(.010*abs(u)))) for u,v in ((-1,0),(0,-1),(1,0),(0,1))])
        loft3(R,KL,Q['butelka'] if i%3 else Q['szalwia'],35)
# ================= LAKIER I RURKA =================
def luk_r(x,hd,h,r=.016,k=.72): k=.60 if h<.2 and hd<.2 else k; rurka([(x,h+.012,-hd*k),(x,.070,-hd*.90),(x,r*.94,-hd*.86),(x,r*.94,hd*.86),(x,.070,hd*.90),(x,h+.012,hd*k)],r,n=6)   # noga: jedna gięta rurka od przodu do tyłu
def oko(x,y,z,r=.027): toczone([(r*1.42,-.004),(r*1.42,.007),(r*1.12,.011),(r*.98,.003),(0,.003)],JA,None,8,mac=okr(x,y,z),kat=35); toczone([(r*1.0,.001),(r*1.0,.0062),(0,.0062)],KL,Q['czern'],8,mac=okr(x,y,z))   # okrągły otwór na palec w jasnej obrączce
def korpL(hw,hd,y,D,h=.14,k=None,nx=.10,top=True):   # biały korpus o ściętych narożach, fronty w kolorze; D jak w korpO
    k=SA if k is None else k; [luk_r(s*(hw-nx),hd,h) for s in (-1,1)]; t=y-(.036 if top else 0); skrzynia(-hw,hw,h,t,-hd,hd,[d[:4] for d in D],KL,BI,r=.016)
    for a,b,c,d,q in D:
        szuflada(a,b,c,d,-hd,KL,BI if q=='bs' else k,uch=None)
        if q in 's bs': oko((a+b)/2,(c+d)/2+min(.02,(d-c)*.12),-hd-.010)
        elif q in 'pl': oko((b-.062) if q=='p' else (a+.062),(c+d)/2 if d-c<.7 else c+(d-c)*.48,-hd-.010)
    if top: blat([(x,z-.004) for x,z in obrys(hw+.008,hd+.010,.030)],t-.006,y,JA)
@mebel
def b_nocny_l():   # cecha: skrzynka bez dolnej szuflady: pod białą szufladą stalowa półka z rurek
    korpL(.20,.18,.50,[(-.165,.165,.285,.435,'s')],.25,nx=.035)
    for z in (-.10,0,.10): walec((-.165,.135,z),(.165,.135,z),.010,'metal',None,6)
    for s in (-1,1): walec((s*.165,.135,-.153),(s*.165,.135,.153),.012,'metal',None,6)
    plan([(-.09,-.10),(.10,-.09),(.095,.10),(-.095,.09)],.158,.032,KL,Q['musztarda'],.005)
@mebel
def b_komoda_l(): korpL(.585,.19,.72,rzedy(-.55,.02,.185,.645,2,1,.024)+[(.044,.55,.185,.645,'p')],nx=.12)   # cecha: dwie głębokie szuflady i kwadratowe drzwiczki
@mebel
def b_szafka_tv_l():   # cecha: wózek pod telewizor: cztery rurki na kółkach, szuflada i dolna półka na gazety
    for sx in (-1,1):
        for sz in (-1,1): walec((sx*.205,.05,sz*.175),(sx*.205,.70,sz*.175),.015,'metal',None,6); toczone([(.016,-.016),(.034,-.012),(.034,.012),(.016,.016)],KL,Q['czern'],8,mac=okrx(sx*.205,.034,sz*.175),kat=40)
    D=(-.205,.205,.485,.645); skrzynia(-.235,.235,.465,.690,-.205,.205,[D],KL,BI,r=.016); szuflada(*D,-.205,KL,SA,uch=None); oko(0,.568,-.215); blat(obrys(.232,.203,.04),.682,.72,JA); blat(obrys(.232,.203,.04),.150,.190,JA)
    for i,(k,a) in enumerate((('granat',-.06),('krem',.07),('musztarda',.0))): plan([(x*cos(a)-z*sin(a),z*cos(a)+x*sin(a)) for x,z in ((-.13,-.10),(.13,-.10),(.13,.10),(-.13,.10))],.202+i*.024,.028,KL,Q[k],.004)
@mebel
def b_szafa_l():   # cecha: jedno szerokie skrzydło i jedno wąskie z lustrem
    hw,hd=.465,.285; korpL(hw,hd,2.08,[(-.43,.135,.18,2.00,'p'),(.158,.43,.18,2.00,'x')],.14); O=[(.186,.24),(.402,.24),(.402,1.93),(.375,1.955),(.213,1.955),(.186,1.93)]; F=lambda p:(p[0],p[2],-hd-.008-p[1]); loft([(0,odsun(O,.0)),(.007,O),(.007,odsun(O,.012)),(.004,odsun(O,.016))],JA,None,30,F,True,False); loft([(.001,odsun(O,.013)),(.0055,odsun(O,.013))],'szklo',None,30,F)
@mebel
def b_biurko_l():   # cecha: dwa stalowe kozły i jedna płytka, długa szuflada zawieszona pod blatem
    for s in (-1,1): luk_r(s*.46,.225,.62,.017,.86); walec((s*.46,.40,-.205),(s*.46,.40,.205),.013,'metal',None,6)
    walec((-.46,.40,.196),(.46,.40,.196),.013,'metal',None,6); D=(-.36,.36,.60,.692); skrzynia(-.485,.485,.575,.715,-.222,.215,[D],KL,BI,r=.016); szuflada(*D,-.222,KL,SA,uch=None); [oko(x,.648,-.232,.022) for x in (-.20,.20)]; blat(obrys(.548,.247,.06),.700,.745,JA)
@mebel
def b_krzeslo_l():   # cecha: krzesło bez tylnych nóg: jedna rurka od oparcia przez siedzisko do płozy
    for s in (-1,1): x=s*.192; rurka([(x,.800,.238),(x,.560,.195),(x,.462,.165),(x,.428,.115),(x,.428,-.155),(x,.400,-.205),(x,.330,-.222),(x,.070,-.232),(x,.022,-.212),(x,.0155,-.160),(x,.0155,.170)],.0155,n=6)
    walec((-.200,.0165,.168),(.200,.0165,.168),.0165,'metal',None,6); walec((-.19,.422,-.02),(.19,.422,-.02),.012,'metal',None,6)
    warstwy(obrys(.205,.185,.05,.195,(.012,0,0)),[(.428,.008),(.434,0),(.448,0)],JA,None,30,lambda p:(p[0],p[1],p[2]-.035)); siedzisko([(x,z-.035) for x,z in obrys(.196,.176,.05,.186,(.012,0,0))],.446,.486,OM,puch=.016,szew=False)
    G=lambda p:(p[0],.690+p[2],.205-p[1]+.165*p[2]-.10*p[0]**2); siedzisko(obrys(.215,.105,.04,.205,(0,.012,0)),-.016,.034,OM,None,G,.012,szew=False)
@mebel
def b_puf_l():   # cecha: siedzisko z dwóch grubych poduch, a pod nim jasna półka na buty
    for s in (-1,1): luk_r(s*.36,.205,.245,.016,.86); walec((s*.36,.115,-.196),(s*.36,.115,.196),.011,'metal',None,6)
    warstwy(obrys(.44,.205,.05),[(.235,.012),(.245,0),(.275,0)],KL,BI); [siedzisko([(x+s*.219,z) for x,z in obrys(.214,.198,.05)],.270,.395,OM,puch=.020) for s in (-1,1)]; blat(obrys(.40,.165,.03),.108,.138,JA)
@mebel
def b_stol4_l(): stolL(obrys(.42,.42,.13,luk=(.012,.012,.012)),1)   # cecha: biały blat z jasnym rantem na czterech rurkach, które zbiegają się w obręczy
@mebel
def b_stol_ok_l(): stolL([(cos(a)*.55,sin(a)*.55) for a in np.arange(12)*pi/6+pi/12],1.12)
def stolL(O,q):
    blat(O,.690,.742,JA); warstwy(odsun(O,.030),[(.735,0),(.750,.004)],KL,BI,30)
    for a in range(4): c,s=cos(pi/4+a*pi/2),sin(pi/4+a*pi/2); rurka([(c*.47*q,.0,s*.47*q),(c*.29,.38,s*.29),(c*.33*q,.695,s*.33*q)],[.017,.019,.019],n=6)
    P=[(cos(i*pi/4)*.288,.38,sin(i*pi/4)*.288) for i in range(8)]; lamowka(P,.013,'metal')
@mebel
def b_stolik_l():   # cecha: okrągła taca z podniesionym brzegiem na dwóch skrzyżowanych łukach
    for a in (0,pi/2): n=len(CZ); e=.007*(a>0); rurka([(0,.375,-.26),(0,.075,-.330),(0,.030+e,-.322),(0,.0155+e,-.28),(0,.0155+e,.28),(0,.030+e,.322),(0,.075,.330),(0,.375,.26)],.0155,n=6); c,s=cos(a+pi/4),sin(a+pi/4); CZ[n:]=[(np.array([(x*c+z*s,y,-x*s+z*c) for x,y,z in q[0]]),*q[1:]) for q in CZ[n:]]
    toczone([(.33,.362),(.385,.378),(.398,.392),(.398,.436),(.385,.440),(.372,.434),(.368,.412),(0,.412)],JA,None,8,kat=30); toczone([(.352,.408),(.350,.4165),(0,.4165)],KL,BI,8)
@mebel
def b_stolik_m_l():   # cecha: dwie okrągłe tace nadziane na rurkę z uchwytem u góry, do przenoszenia jedną ręką
    toczone([(.150,.0),(.165,.008),(.150,.022),(.020,.034)],'metal',None,8); walec((0,.02,0),(0,.50,0),.014,'metal'); rurka([(0,.495,0),(-.045,.515,0),(-.050,.565,0),(0,.585,0),(.050,.565,0),(.045,.515,0),(0,.495,0)],.010,n=5)
    for y,r,k in ((.190,.165,SA),(.405,.205,BI)): toczone([(.03,-.030),(r*.86,-.012),(r,.004),(r+.006,.034),(r-.008,.036),(r-.018,.014),(0,.014)],KL,k,8,y=y,kat=32)
    plan([(-.13,-.10),(.03,-.13),(.055,.0),(-.10,.03)],.430,.026,KL,Q['granat'],.004)
def fotelL(hw,n,mt=OM):   # rodzina: niska „kostka”: grube, ścięte bochny boków niższe od oparcia, białe dno, stalowe płozy
    for x in ([-hw+.12,hw-.12] if n<3 else [-hw+.12,0,hw-.12]): luk_r(x,.38,.13,.018,.80)
    warstwy(obrys(hw-.012,.40,.05),[(.115,.014),(.128,0),(.175,0),(.185,.01)],KL,BI)
    B=[(-.415,.178),(-.425,.24),(-.418,.46),(-.375,.545),(-.28,.575),(.20,.575),(.30,.545),(.34,.46),(.34,.178)]
    for s in (-1,1): bokd(B,s*(hw-.095),.185,mt,None,.045,60)
    iw=hw-.18; plyta([(-iw-.03,.20),(iw+.03,.20),(iw+.03,.70),(iw-.03,.775),(iw*.6,.795),(-iw*.6,.795),(-iw+.03,.775),(-iw-.03,.70)],-.405,-.215,mt,None,.045,lambda p:(p[0],p[1],p[2]+.10*max(0,p[1]-.45)-.02),60); w=iw/n
    klocek(-iw-.02,iw+.02,.170,.275,-.33,.22,mt)
    for i in range(n): cx=-iw+w*(2*i+1); siedzisko(obrys(w-.004,.305,.045,luk=(.018,0,0)),.268,.430,mt,None,lambda p,cx=cx:(p[0]+cx,p[1],p[2]-.105),.032)
@mebel
def b_fotel_l(): fotelL(.43,1)
@mebel
def b_sofa2_l(): fotelL(.80,2)
@mebel
def b_sofa3_l(): fotelL(1.09,3)
def lozkoL(hw,npod,glow):   # rodzina: gięta rurka w nogach i w głowie; na wyższym łuku wisi miękki zagłówek na dwóch szlufkach
    for z,t,r in ((1.005,glow,.020),(-1.022,.47,.019)): rurka([(-hw+.02,.0,z),(-hw+.02,t-.10,z),(-hw+.045,t-.03,z),(-hw+.11,t,z),(hw-.11,t,z),(hw-.045,t-.03,z),(hw-.02,t-.10,z),(hw-.02,.0,z)],r,n=6)
    for s in (-1,1): pasek([(s*(hw-.018),.262,-1.012),(s*(hw-.018),.262,.998)],.125,.034,KL,BI,.008)
    klocek(-hw+.03,hw-.03,.22,.30,-1.005,.985,KL,BI); przod([(-hw+.05,.205),(hw-.05,.205),(hw-.05,.345),(-hw+.05,.345)],-1.020,.028,KL,BI,.008)
    a=hw-.085; P=[(-a,.435),(a,.435),(a,glow-.10),(a-.045,glow-.055),(-a+.045,glow-.055),(-a,glow-.10)]; siedzisko(P,-.020,.055,OM,None,lambda p:(p[0],p[2],.999-p[1]),.018)
    for x in (-hw*.52,hw*.52): bokd([(.968,glow-.12),(1.040,glow-.12),(1.040,glow+.018),(1.028,glow+.030),(.980,glow+.030),(.968,glow+.018)],x,.055,OM,None,.008)
@mebel
def b_lozko1_l(): lozkoL(.465,1,.94); posciel(.420,1,SA); koc(.422,-.86,-.50,KL,Q['krem'])
@mebel
def b_lozko2_l(): lozkoL(.845,2,.99); posciel(.800,2,SA); koc(.802,-.86,-.50,KL,Q['krem'])
@wisi
@mebel
def b_lampka_l():   # cecha: szyjka z giętej rurki i pochylony kapturek, świeci tylko w dół
    toczone([(.066,0),(.072,.008),(.066,.022),(.020,.032)],KL,BI,8,.02,.045); rurka([(.02,.025,.045),(.02,.20,.062),(.02,.262,.050),(.02,.290,.015),(.02,.282,-.015)],.009,n=6)
    c,s=cos(.42),sin(.42); M=lambda p:(p[0],.262+p[1]*c+p[2]*s*.0-p[2]*s,-.018+p[2]*c+p[1]*s*.6); toczone([(.088,-.080),(.094,-.070),(.082,-.035),(.052,.015),(.024,.036),(.020,.052),(0,.056)],KL,SA,8,mac=M,kat=50); toczone([(0,-.086),(.075,-.084),(.084,-.074)],'swiatlo',None,8,mac=M)
@mebel
def b_lampa_l():   # cecha: trzy kapturki w trzech barwach na jednej rurce, każdy patrzy w inną stronę
    toczone([(.170,0),(.180,.010),(.170,.028),(.022,.044)],KL,BI,8); walec((0,.03,0),(0,1.56,0),.015,'metal'); toczone([(.018,1.555),(.022,1.565),(.018,1.585),(0,1.59)],JA,None,8)
    for y,a,k in ((1.45,.5,'krem'),(1.22,2.6,'szalwia'),(.99,4.7,'musztarda')):
        c,s=cos(a),sin(a); rurka([(0,y,0),(c*.075,y+.035,s*.075),(c*.116,y+.012,s*.116)],.010,n=5); q,w=cos(.62),sin(.62)
        def M(p,c=c,s=s,y=y,q=q,w=w): u=p[2]*q-p[1]*w; h=p[1]*q+p[2]*w; u+=.118; return (c*u+s*p[0],y+.004+h,s*u-c*p[0])
        toczone([(.088,-.150),(.096,-.138),(.084,-.075),(.050,-.010),(.024,.012),(0,.020)],KL,Q[k],8,mac=M,kat=50); toczone([(0,-.156),(.076,-.154),(.086,-.144)],'swiatlo',None,8,mac=M)
@wisi
@mebel
def b_wieszak_l():   # cecha: kolorowe kule na drucikach, każda na innej wysokości
    for y in (.085,.225): walec((-.33,y,.045),(.33,y,.045),.012,'metal',None,6)
    for s in (-1,1): przod([(s*.24-.026,.055),(s*.24+.026,.055),(s*.24+.026,.255),(s*.24-.026,.255)],.078,.026,KL,BI,.006); [klocek(s*.24-.012,s*.24+.012,y-.012,y+.012,.040,.070,KL,BI) for y in (.085,.225)]
    for i,(x,k) in enumerate(((-.31,'granat'),(-.155,'krem'),(0,'musztarda'),(.155,'cegla'),(.31,'szalwia'))):
        d=.018*(i%2); rurka([(x,.225,.045),(x,.085,.043),(x,.045,.020),(x,.055+d,-.045)],.008,n=5); T=lambda p,x=x,y=.070+d:(x+p[0],y+p[1],-.055+p[2]); toczone([(0,-.034),(.024,-.028),(.036,0),(.024,.028),(0,.034)],KL,Q[k],8,mac=T,kat=60)
        rurka([(x,.225,.045),(x,.285,.030),(x,.300,-.045)],.008,n=5); toczone([(0,-.020),(.014,-.017),(.021,0),(.014,.017),(0,.020)],KL,Q[k],8,mac=lambda p,x=x:(x+p[0],.300+p[1],-.052+p[2]),kat=60)
@mebel
def b_lustro_d_l():   # cecha: wysokie lustro o ściętych końcach, osadzone w tacce, w którą można wrzucić klucze i monety
    O=[(-.185,.095),(.185,.095),(.275,.165),(.315,.33),(.315,1.41),(.275,1.575),(.185,1.645),(-.185,1.645),(-.275,1.575),(-.315,1.41),(-.315,.33),(-.275,.165)]; ramka(O,.045,.030,.046,KL,BI,None,Q['szklo']); warstwy([(x,z-.015) for x,z in obrys(.235,.062,.025)],[(0,.008),(.012,0),(.115,0),(.128,.008)],JA)
@mebel
def b_zaslona_l():   # cecha: biała skrzynka karnisza, pod nią zasłona złapana nisko drewnianą obrączką
    tkanina([(-.165,0),(.165,0)],[(.012,.92,1.1,0),(.40,.66,1.0,-.030),(.70,.36,.70,-.055),(.80,.44,.85,-.050),(1.05,.74,1.05,-.026),(1.5,.96,1.1,0),(2.3,1,1.05,0),(3.02,1,1.0,0)],5,.034,.02,KL,SA,kat=72)
    loft3([[(-.056+x*k,y,z*k) for x,z in obrys(.080,.055,.03)] for y,k in ((.665,.95),(.675,1.05),(.725,1.05),(.735,.95))],JA,None,35); warstwy(obrys(.178,.070,.02),[(2.97,.010),(2.985,0),(3.13,0),(3.142,.008)],KL,BI)
@mebel
def b_tv_l():   # cecha: kremowa skorupa z rączką do noszenia i jednym wielkim pokrętłem
    F=lambda p:(p[0],p[2],-p[1]); Z=lambda w,h,cx,cy,r:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
    loft([(-.17,Z(.12,.09,0,.175,.04)),(-.10,Z(.185,.125,0,.180,.05)),(.06,Z(.225,.150,0,.185,.05)),(.160,Z(.228,.152,0,.185,.05)),(.176,Z(.215,.139,0,.185,.05)),(.176,Z(.196,.120,0,.185,.045)),(.150,Z(.186,.110,0,.185,.04))],KL,Q['krem'],36,F)
    E=lambda w,h,r:Z(w,h,-.052,.185,r); loft([(.146,E(.140,.112,.035)),(.160,E(.140,.112,.035)),(.160,E(.128,.100,.035)),(.150,E(.118,.090,.035))],KL,Q['czern'],30,F,True,False); loft([(.148,E(.122,.094,.035)),(.157,E(.094,.072,.035)),(.162,E(.045,.036,.02))],'szklo',None,80,F,False)
    toczone([(.044,-.008),(.044,.004),(.036,.010),(.032,.034),(0,.037)],KL,Q['cegla'],8,mac=okr(.142,.225,-.150),kat=35); klocek(.138,.146,.228,.254,-.1905,-.182,KL,Q['krem'])
    for i in range(3): klocek(.112,.172,.105+i*.026,.117+i*.026,-.166,-.146,KL,Q['czern'])
    pasek([(-.115,.325,.0),(-.105,.372,.0),(-.06,.390,.0),(.06,.390,.0),(.105,.372,.0),(.115,.325,.0)],.022,.040,KL,Q['cegla'],.006); [bokd([(-.12,0),(.12,0),(.10,.045),(-.10,.045)],s*.13,.035,KL,Q['czern'],.006) for s in (-1,1)]
@mebel
def b_regal_l():   # cecha: białe pudło z półkami przesuniętymi raz w lewo, raz w prawo i szałwiowym tyłem
    for s in (-1,1): bokd([(-.145,.06),(.145,.06),(.160,.075),(.160,2.06),(.145,2.08),(-.145,2.08),(-.160,2.06),(-.160,.075)],s*.475,.042,KL,BI,.008)
    klocek(-.46,.46,.08,2.06,.125,.145,KL,SA); D=[(-.435,-.008,.115,.555),(.008,.435,.115,.555)]; skrzynia(-.458,.458,.07,.585,-.145,.135,D,KL,BI,r=.004); [szuflada(*d,-.145,KL,SA,uch=None) for d in D]; [oko(s*.062,.36,-.155) for s in (-1,1)]
    for y in (1.02,1.46,2.045): plan([(-.458,-.150),(.458,-.150),(.458,.135),(-.458,.135)],y,.036,KL,BI,.006)
    for x,a,b in ((.10,.58,1.01),(-.12,1.03,1.45),(.16,1.47,2.03)): klocek(x-.016,x+.016,a,b,-.144,.13,KL,BI)
    regalK((.583,1.036,1.476),(((-.40,.29,'musztarda'),(-.32,.26,'granat'),(-.24,.31,'krem'),(-.16,.27,'cegla')),((.17,.28,'granat'),(.25,.25,'musztarda'),(.33,.29,'niebieski'),(.41,.27,'krem')),((-.40,.30,'cegla'),(-.32,.27,'krem'),(-.24,.29,'granat'))),-.03)
    paczka(.28,.583,-.01,.13,.15,.105,Q['musztarda2'],0); toczone([(.045,0),(.075,.03),(.082,.12),(.055,.19),(.060,.21),(.046,.21),(.040,.17)],KL,Q['niebieski'],8,-.29,0,1.036,kat=45); toczone([(.05,0),(.05,.012),(.012,.03),(.012,.07),(.075,.11),(.10,.155),(.092,.157),(.055,.12),(0,.105)],KL,Q['porcelana'],8,.30,0,1.476,kat=45); paczka(-.02,1.476,-.01,.10,.12,.105,Q['szalwia2'],0)
    warstwy(obrys(.44,.13,.02),[(0,.0),(.075,0)],KL,Q['czern'])
def doniczka(x,y,z,r,h,k): toczone([(r*.70,0),(r*.74,.010),(r*.96,h*.78),(r*1.06,h*.80),(r*1.06,h),(r*.94,h),(r*.88,h*.88),(0,h*.88)],KL,Q[k],8,x,z,y,kat=38)
def pnacze(x,y,z,A,mat=KL,k=16):   # zwisający pęd: łodyga i liście na zmianę
    for a,l,q in A:
        c,s=cos(a),sin(a); P=[(x+c*u,y+v,z+s*u) for u,v in ((.02,.0),(.075,.030),(.125,-.02),(.140,-.02-l*.5),(.130,-.02-l))]; rurka(P,.006,KL,Q['lisc3'],4)
        for i,(u,v) in enumerate(((.09,.025),(.133,-.05),(.138,-.02-l*.45),(.134,-.02-l*.75),(.128,-.02-l))): lisc_duzy((x+c*u,y+v,z+s*u),a+(1.1 if i%2 else -1.1)*q,-.35 if i else .4,.085,.036,16)
@mebel
def b_kwiat_l():   # cecha: kwietnik: trzy doniczki na trzech wysokościach na jednej giętej rurce
    lamowka([(cos(a)*.225,.016,sin(a)*.225) for a in np.arange(8)*pi/4],.016,'metal'); walec((0,.016,.222),(0,.016,-.222),.014,'metal',None,6); walec((0,.012,0),(0,1.02,0),.017,'metal'); rn=np.random.default_rng(2)
    for y,a,d,r,k in ((.28,2.7,.150,.105,'musztarda'),(.62,-.35,.150,.100,'porcelana'),(1.02,0,0,.115,'szalwia')):
        x,z=cos(a)*d,sin(a)*d
        if d: walec((0,y-.02,0),(x,y-.02,z),.012,'metal',None,6)
        toczone([(.0,-.030),(.070,-.030),(.076,-.018),(.070,-.004),(0,-.004)],'metal',None,8,x,z,y); doniczka(x,y-.006,z,r,.15,k); toczone([(r*.90,.128),(0,.134)],KL,8,8,x,z,y)
        if y>1: 
            for i in range(9): b=i*2.4; lisc_duzy((x+cos(b)*.03,y+.125,z+sin(b)*.03),b,.35+.10*i,.20,.075,16)
            pnacze(x,y+.12,z,((.9,.24,1),(3.3,.30,-1),(5.2,.18,1)))
        elif y<.4:
            for i in range(9): b=i*2.4; lisc_duzy((x+cos(b)*.02,y+.125,z+sin(b)*.02),b,.45+.09*i,.21,.060,16)
        else: pnacze(x,y+.12,z,((a-.9,.20,1),(a+.2,.26,-1),(a+1.3,.16,1))); [lisc_duzy((x,y+.125,z),i*1.57+.4,.9,.15,.055,16) for i in range(4)]
# ================= RZECZY, KTÓRYCH BRAKOWAŁO W RZUTACH =================
def pietro(dy,kol,gl=1): n=len(CZ); posciel(.42,1,kol); CZ[n:]=[(np.array(c[0],float)*[gl,.86,.985]+[0,dy,0],*c[1:]) for c in CZ[n:]]
@mebel
def b_pietrowe():   # cecha: cztery grube słupy ze ściętymi głowicami, drabinka z boku w nogach i barierka z jedną deską
    for sx in (-1,1):
        for sz in (-1,1): slup([(.045,sx*.448,sz*.995,.038,.038),(1.63,sx*.448,sz*.995,.038,.038),(1.675,sx*.448,sz*.995,.024,.024)]); slup([(0,sx*.448,sz*.995,.035,.035),(.050,sx*.448,sz*.995,.0405,.0405)],'listwa')
    for y in (.26,1.03):
        for s in (-1,1): pasek([(s*.448,y,-.97),(s*.448,y,.97)],.14,.036,f=.009); pasek([(-.42,y,s*.995),(.42,y,s*.995)],.14,.036,f=.009)
        klocek(-.44,.44,y-.066,y+.03,-.98,.98,DR)
    for z,Y in ((.995,(.52,.66,1.28,1.44,1.58)),(-.995,(.46,1.22,1.36))): [pasek([(-.42,y,z),(.42,y,z)],.095,.030,f=.008) for y in Y]
    pasek([(.448,1.40,-.97),(.448,1.40,.97)],.095,.030,f=.008); pasek([(-.448,1.40,-.40),(-.448,1.40,.97)],.095,.030,f=.008); slup([(1.045,-.448,-.42,.026,.026),(1.46,-.448,-.42,.026,.026)])
    for z in (-.83,-.46): slup([(0,-.545,z,.020,.026),(1.46,-.480,z,.020,.026)])
    for i,y in enumerate((.26,.52,.78,1.04)): pasek([(-.545+.0445*y,y,-.83),(-.545+.0445*y,y,-.46)],.045,.034,f=.008)
    pietro(.015,Q['niebieski']); pietro(.785,Q['krem'],.975); n=len(CZ); koc(.424,-.80,-.42); CZ[n:]=[(np.array(c[0],float)*[.975,.86,.985]+[0,.785,0],*c[1:]) for c in CZ[n:]]
def listwy(x0,x1,z0,z1,y,n,wzdl='x',g=.040,mat=JA):   # siedzisko z grubych listew z równymi szparami
    for i in range(n):
        if wzdl=='x': h=(z1-z0-.022*(n-1))/n; a=z0+i*(h+.022); plan([(x0,a),(x1,a),(x1,a+h),(x0,a+h)],y,g,mat,None,.008)
        else: h=(x1-x0-.022*(n-1))/n; a=x0+i*(h+.022); plan([(a,z0),(a+h,z0),(a+h,z1),(a,z1)],y,g,mat,None,.008)
@mebel
def n_lawa():   # cecha: dwa stopnie sauny skręcają w narożniku jedną, ciągłą ławą
    listwy(-1.10,1.48,-1.78,-1.20,.88,4); listwy(.90,1.48,-1.178,1.78,.88,4,'z'); listwy(-1.10,.90,-1.16,-.62,.44,4); listwy(.34,.90,-.598,1.78,.44,4,'z')
    for x0,x1,z,y in ((-1.095,.92,-1.218,.88),(-1.095,.36,-.638,.44),(-1.095,1.47,-1.762,.88)): przod([(x0,y-.13),(x1,y-.13),(x1,y-.012),(x0,y-.012)],z,.034,JA,None,.007)
    for z0,z1,x,y in ((-1.23,1.775,.918,.88),(-.65,1.775,.358,.44),(-1.775,1.775,1.462,.88)): bokd([(z0,y-.13),(z1,y-.13),(z1,y-.014),(z0,y-.014)],x,.034,JA,None,.007)
    for x,a,b,y in ((-1.05,-1.77,-1.21,.88),(-.10,-1.77,-1.21,.88),(-1.05,-1.19,-.63,.44),(-.35,-1.19,-.63,.44)): bokd([(a,y-.10),(b,y-.10),(b,y-.016),(a,y-.016)],x,.040,JA,None,.006)   # legary: na nich leżą listwy
    for z,a,b,y in ((-.90,.93,1.47,.88),(.25,.93,1.47,.88),(1.73,.93,1.47,.88),(.55,.37,.93,.44),(1.72,.37,.93,.44)): przod([(a,y-.10),(b,y-.10),(b,y-.018),(a,y-.018)],z,.040,JA,None,.006)
    for x,z,h in ((-1.05,-1.74,.80),(1.43,1.73,.80),(-1.05,-1.251,.80),(.951,-1.251,.80),(.951,.25,.80),(.951,1.73,.80),(-1.05,-.671,.36),(.391,-.671,.36),(.391,.55,.36),(.391,1.72,.36)): klocek(x-.037,x+.037,0,h,z-.037,z+.037,JA)
    for y in (1.10,1.24): przod([(-1.095,y),(1.44,y),(1.44,y+.085),(-1.095,y+.085)],-1.775,.030,JA,None,.008); bokd([(-1.77,y+.004),(1.775,y+.004),(1.775,y+.081),(-1.77,y+.081)],1.475,.030,JA,None,.008)
    [klocek(x-.030,x+.030,.83,1.31,-1.768,-1.738,JA) for x in (-.95,.10,1.05)]; [klocek(1.438,1.468,.83,1.31,z-.030,z+.030,JA) for z in (-1.0,.35,1.55)]
@mebel
def n_barierka():   # cecha: narożna barierka przed gorącym piecem, z obłą poręczą
    for x,z in ((-.49,.47),(.49,.47),(.49,-.47)): slup([(0,x,z,.030,.030),(.82,x,z,.030,.030)],JA)
    for y,h,g in ((.845,.060,.085),(.55,.075,.030),(.28,.075,.030)): k=.035*(y>.8); pasek([(-.49-k,y,.47),(.49,y,.47)],h,g,JA,f=.012); pasek([(.49,y-.002,.47),(.49,y-.002,-.47-k)],h-.004,g,JA,f=.012)
def klepki(r0,r1,h,n,woda,mat=DR,gr=.035):   # naczynie z klepek: rowki między nimi widać, ale pod nimi jest pełna ścianka, więc woda nie ucieka
    for i in range(n):
        a,b=2*pi*i/n+.005/r0,2*pi*(i+1)/n-.005/r0; q=lambda r,y:[(cos(a)*r,y,sin(a)*r),(cos((a+b)/2)*r*1.015,y,sin((a+b)/2)*r*1.015),(cos(b)*r,y,sin(b)*r)]; H=h+.010*((i*3)%2)
        loft3([q(r0-gr,0)[::-1]+q(r0,0),q(r1-gr,H)[::-1]+q(r1,H)],mat,None,30)
    k=lambda r,o=0:[(cos(pi*i/n)*(r-o),sin(pi*i/n)*(r-o)) for i in range(2*n)]; R=lambda y:r0+(r1-r0)*y/h
    loft([(.006,k(R(0),.012)),(woda-.012,k(R(woda),.012))],mat,None,40); loft([(woda-.03,k(R(woda),gr*.75)),(woda,k(R(woda),gr*.75))],'b2-woda',None,30)
    loft3([[(x*q,y,z*q) for x,z in k(1)] for y,q in ((woda-.02,R(woda)-.010),(h-.012,R(h)-.012),(h-.012,R(h)-gr*.58),(woda-.02,R(woda)-gr*.58),(woda-.02,R(woda)-.010))],mat,None,35,dol=False,gora=False)
def obrecz(r,y,h=.035,n=16,g=.007): P=[]; [P.append((cos(2*pi*i/n)*r,sin(2*pi*i/n)*r)) for i in range(n)]; loft3([[(x*k,y+d,z*k) for x,z in P] for d,k in ((0,.96),(0,1),(h,1.004),(h,.964),(0,.96))],'metal',None,35,dol=False,gora=False)
@mebel
def n_wiadro():   # cecha: jedna klepka wyższa z każdej strony, przez nie przechodzi rączka; w wodzie chochla
    klepki(.130,.158,.27,8,.215,gr=.022); obrecz(.142,.055,.026,16); obrecz(.158,.185,.026,16)
    for s in (-1,1): deska([(-.034,.20),(.034,.20),(.030,.335),(.018,.352),(-.018,.352),(-.030,.335)],.022,DR,None,.005,lambda p,s=s:(s*.146+p[2],p[1],p[0]))
    walec((-.165,.318,0),(.165,.318,0),.013,DR,None,6); toczone([(0,.0),(.040,.006),(.050,.030),(.050,.055),(.040,.055),(.036,.030),(0,.022)],DR,None,8,.03,-.06,.190); rurka([(.065,.240,-.075),(.135,.330,-.110),(.185,.385,-.135)],[.010,.011,.013],DR,None,5)
@mebel
def n_balia():   # cecha: wielka kadź z klepek, dwie stalowe obręcze, z przodu stopień
    klepki(.555,.575,.72,16,.60,gr=.045); [obrecz(r,y,.045,32,.01) for r,y in ((.576,.13),(.592,.54))]
    for s in (-1,1): bokd([(-.70,0),(-.50,0),(-.50,.24),(-.70,.24)],s*.20,.035,DR,None,.007)
    plan([(-.25,-.73),(.25,-.73),(.25,-.49),(-.25,-.49)],.252,.040,DR,None,.009)
def dyw(w,d,wz,k):   # dywan pokojowy na wymiar: malowany splot i gruba lamówka w jednej barwie
    O=obrys(w/2-.02,d/2-.02,.06); dywan(O,'v2-dywan-'+wz,.018); 
    loft3([[(x,y,z) for x,z in odsun(O,o)] for y,o in ((.0035,.028),(.0035,-.018),(.012,-.020),(.022,-.010),(.022,.022),(.0035,.028))],KL,Q[k],60,dol=False,gora=False)
@mebel
def n_dywan_a(): dyw(2.4,1.7,'a','granat')
@mebel
def n_dywan_b(): dyw(2.4,1.7,'b','bordo')
@mebel
def n_dywan_c(): dyw(2.4,1.7,'c','butelka')

def _dyw(w,d,wz,k,nr):
    f=lambda:dyw(w,d,wz,k); f.__name__='n_dywan_%s%d'%(wz,nr); f.__module__=__name__; mebel(f)
for _w,_k in (('a','granat'),('b','bordo'),('c','butelka')):
    for _i,(_a,_b) in enumerate(((1.8,.9),(2.3,2.3),(1.7,1.3)),1): _dyw(_a,_b,_w,_k,_i)
@ko
@mebel
def b_lustro_o(): MEBLE['b_lustro']()   # to samo okrągławe lustro nad biurko, tylko w ramie z orzecha
@kpl(drewno='jasny')
@mebel
def b_lustro_l(): MEBLE['b_lustro']()
# ================= DROBIAZGI GOŚCI (g_): każdy do kliknięcia, wielkość prawdziwa =================
def pl(P,a=0,x=0,z=0): return [(x+p*cos(a)-q*sin(a),z+q*cos(a)+p*sin(a)) for p,q in P]
def pr4(w,d): return [(-w,-d),(w,-d),(w,d),(-w,d)]
@mebel
def g_walizka():   # cecha: otwarta walizka, wieko odchylone, w środku trzy złożone ubrania
    k=Q['cegla']; O=obrys(.30,.20,.045); loft([(0,odsun(O,.012)),(.012,O),(.125,O),(.135,odsun(O,.006)),(.135,odsun(O,.022)),(.03,odsun(O,.030))],KL,k,38); warstwy(odsun(O,-.004),[(.108,.003),(.112,0),(.128,0),(.132,.003)],KL,Q['piasek']); CZ.pop()
    loft([(.075,odsun(O,.012)),(.063,O),(.006,O),(.0,odsun(O,.006)),(.0,odsun(O,.022)),(.055,odsun(O,.030))],KL,k,38,lambda p:(p[0],.128+(p[2]+.20)*.97-p[1]*.24,.196+(p[2]+.20)*.24+p[1]*.97))
    for x,z,w,d,h,q in ((-.135,-.02,.115,.125,.120,'niebieski'),(.115,-.06,.120,.080,.105,'krem'),(.115,.100,.115,.065,.125,'granat')): warstwy(pl(obrys(w,d,.02),0,x,z),[(.02,0),(h-.012,0),(h,.014)],KL,Q[q],70)
    pasek([(-.07,.06,-.196),(-.055,.06,-.232),(.055,.06,-.232),(.07,.06,-.196)],.022,.018,KL,Q['bordo'],.004); [klocek(x-.03,x+.03,.105,.165,.188,.206,'metal') for x in (-.17,.17)]; [klocek(x-.022,x+.022,.095,.125,-.211,-.195,'metal') for x in (-.19,.19)]
@mebel
def g_torba():   # cecha: torba podróżna, która się przechyla, z dwoma uchwytami opadającymi na jedną stronę
    k=Q['granat']; loft3([[(x,y*a,z*b) for y,z in ((0,-.115),(.035,-.135),(.14,-.125),(.215,-.065),(.235,0),(.215,.065),(.14,.125),(.035,.135),(0,.115))] for x,a,b in ((-.25,.62,.62),(-.235,.86,.90),(-.10,.98,1.0),(.10,1.02,1.0),(.235,.92,.92),(.25,.66,.64))],KL,k,60)
    for x in (-.105,.105): bokd([(-.140,.03),(-.131,.145),(-.070,.223),(0,.245),(.070,.223),(.131,.145),(.140,.03),(.120,.02),(-.120,.02)],x,.030,KL,Q['piasek'],.004)
    for s,dz in ((-1,-.03),(1,.02)): pasek([(-.105,.215,s*.066),(-.090,.300,s*.050+dz),(0,.335,s*.045+dz),(.090,.300,s*.050+dz),(.105,.215,s*.066)],.022,.014,KL,Q['piasek'],.004)
@mebel
def g_kapelusz():   # cecha: słomkowy kapelusz z wgłębieniem i granatową wstążką, rondo z jednej strony podwinięte
    n=len(CZ); toczone([(.090,.0),(.178,.010),(.182,.018),(.100,.020),(.094,.055),(.080,.098),(.050,.108),(0,.090)],KL,Q['piasek2'],8,splaszcz=1.12,kat=50); toczone([(.099,.015),(.106,.019),(.102,.045),(.094,.050)],KL,Q['granat'],8,splaszcz=1.12)
    CZ[n:]=[(np.array([(x,y+max(0,x-.10)*.42,z) for x,y,z in c[0]]),*c[1:]) for c in CZ[n:]]
@mebel
def g_ksiazka():   # cecha: książka odłożona grzbietem do góry i okulary na niej
    for s in (-1,1): loft3([[(s*x,y,z) for x,y in ((0,.062),(.045,.050),(.100,.006),(.094,.0),(.040,.036),(0,.044))] for z in (-.105,.105)],KL,Q['bordo'],45); loft3([[(s*x,y,z) for x,y in ((.0,.047),(.040,.039),(.088,.003),(.074,.002),(.030,.018),(0,.018))] for z in (-.098,.098)],KL,Q['papier'],45)
    for s in (-1,1): lamowka([(s*.032+cos(a)*.024,.066+sin(a)*.020-.0,-.02-sin(a)*.006) for a in np.arange(8)*pi/4],.0045,KL,Q['czern']); rurka([(s*.056,.066,-.02),(s*.058,.062,.035),(s*.050,.046,.075)],.0045,KL,Q['czern'],4)
    walec((-.010,.070,-.020),(.010,.070,-.020),.0045,KL,Q['czern'],4)
@mebel
def g_radio():   # cecha: radio tranzystorowe ze skośnym czołem, wielkim kółkiem strojenia i rączką
    bokd([(-.040,0),(.045,0),(.045,.150),(-.022,.150)],0,.250,KL,Q['krem'],.014); T=lambda x,y:(lambda p:(x+p[0],y+p[2]*.993+p[1]*.118,-.040+(y+p[2]*.993)*.12-p[1]*.993)); toczone([(.044,-.006),(.044,.006),(.036,.012),(0,.012)],KL,Q['cegla'],8,mac=T(.068,.078),kat=35); klocek(-.004,.004,.009,.016,.004,.034,KL,Q['krem'],T(.068,.078))
    for i in range(4): klocek(-.100,.005,-.006,.004,-.005,.005,KL,Q['czern'],T(0,.042+i*.024))
    pasek([(-.108,.135,.010),(-.104,.190,.010),(.104,.190,.010),(.108,.135,.010)],.020,.020,KL,Q['cegla'],.004); rurka([(.095,.145,.032),(.185,.330,.032)],[.004,.003],n=4); toczone([(0,-.009),(.008,0),(0,.009)],'metal',None,6,.186,.032,.332)
@mebel
def g_aparat():   # cecha: aparat fotograficzny z wielkim obiektywem i paskiem opadającym na stół
    warstwy(obrys(.070,.024,.012),[(0,.004),(.006,0),(.060,0),(.066,.004)],KL,Q['czern']); warstwy(obrys(.068,.022,.012),[(.062,0),(.078,0),(.083,.004)],'metal'); warstwy(obrys(.026,.020,.006),[(.078,0),(.094,0),(.100,.005)],'metal')
    toczone([(.036,-.004),(.036,.022),(.031,.026),(.031,.046),(.026,.046),(.022,.034),(0,.034)],KL,Q['czern'],8,mac=okr(0,.040,-.020),kat=35); toczone([(.024,.030),(.018,.037),(0,.039)],'szklo',None,8,mac=okr(0,.040,-.020),kat=60); [toczone([(.010,.078),(.010,.093),(0,.094)],'metal',None,8,x,0) for x in (-.048,.050)]
    pasek([(.068,.058,.0),(.092,.040,.012),(.105,.008,.045),(.060,.006,.100),(-.030,.006,.115),(-.100,.006,.075),(-.096,.030,.020),(-.068,.058,.0)],.012,.010,KL,Q['bordo'],.003)
@mebel
def g_budzik():   # cecha: dwa dzwonki jak uszy i młoteczek między nimi
    T=okr(0,.078,.020); toczone([(.050,-.0),(.060,.006),(.062,.036),(.058,.044),(.050,.044),(.048,.036),(0,.036)],KL,Q['granat'],8,mac=T,kat=35); toczone([(.0475,.030),(.0475,.0395),(0,.0395)],KL,Q['porcelana'],8,mac=T)
    klocek(-.003,.003,.036,.0445,-.004,.030,KL,Q['czern'],T); klocek(-.004,.022,.036,.0455,-.003,.004,KL,Q['czern'],T)
    for s in (-1,1): walec((s*.030,.040,.002),(s*.048,.0,.002),.0065,'metal',None,6); toczone([(.024,-.002),(.026,.006),(.014,.022),(0,.025)],'metal',None,8,mac=lambda p,s=s:(s*.036+s*p[1]*.45+p[0]*.89,.126+p[1]*.89-s*p[0]*.45,.002+p[2]),kat=50); walec((s*.026,.115,.002),(s*.038,.134,.002),.005,'metal',None,5)
    walec((0,.130,.002),(0,.158,.002),.0045,'metal',None,5); klocek(-.012,.012,.152,.162,-.004,.008,'metal')
@mebel
def g_termos():   # cecha: termos w pasy, obok odkręcony kubek z herbatą
    toczone([(.042,0),(.046,.006),(.046,.205),(.030,.232),(.030,.250),(.026,.262),(0,.264)],KL,Q['szalwia'],8,-.035,.01,kat=38); [toczone([(.0445,y),(.0495,y+.003),(.0495,y+.022),(.0445,y+.025)],KL,Q['krem'],8,-.035,.01) for y in (.055,.150)]
    toczone([(.030,0),(.038,.006),(.042,.060),(.037,.060),(.034,.046),(0,.046)],KL,Q['krem'],8,.062,-.030,kat=38); toczone([(.0355,.040),(.0365,.050),(0,.050)],KL,Q['cegla2'],8,.062,-.030); pasek([(.100,.048,-.030),(.122,.044,-.030),(.122,.020,-.030),(.098,.014,-.030)],.012,.012,KL,Q['krem'],.003)
@mebel
def g_pocztowki():   # cecha: rozrzucone w wachlarz pocztówki z widokami i długopis
    for i,(x,z,a,k,b) in enumerate(((-.055,.01,.35,'blekit','szalwia'),(.0,-.005,-.05,'krem','cegla2'),(.058,.012,-.48,'niebieski','piasek'))):
        y=.0045+i*.0085; plan(pl(pr4(.052,.074),a,x,z),y,.009,KL,Q['papier'],.002); plan(pl([(-.045,-.066),(.045,-.066),(.045,.005),(.010,.022),(-.020,.004),(-.045,.016)],a,x,z),y+.0048,.005,KL,Q[b],.001); plan(pl([(-.045,.024),(-.020,.013),(.010,.031),(.045,.014),(.045,.066),(-.045,.066)],a,x,z),y+.0048,.005,KL,Q[k],.001)
    walec((.018,.0350,-.028),(.098,.0350,.048),.0065,KL,Q['granat'],6)
@mebel
def g_klapki():   # cecha: jeden klapek stoi prosto, drugi zsunięty w bok
    O=[(-.030,-.130),(.022,-.135),(.046,-.090),(.046,-.020),(.036,.060),(.038,.115),(.018,.138),(-.018,.138),(-.036,.115),(-.034,.040),(-.044,-.070)]
    for s,a,x,z in ((1,.05,.062,.0),(-1,.42,-.075,.03)):
        P=pl([(s*u,v) for u,v in O],a,x,z); P=P if s>0 else P[::-1]; warstwy(P,[(0,.006),(.006,0),(.022,0),(.026,.004)],KL,Q['cegla']); R=[]
        for v,h in ((-.095,.050),(-.060,.068),(-.012,.062)): R.append([(*q,y) for q,y in zip(pl([(s*u,v) for u in (.052,.036,.0,-.034,-.050,-.040,-.028,.0,.030,.042)],a,x,z),(.012,h*.86,h,h*.88,.012,.014,h*.70,h-.012,h*.70,.014))])
        loft3([[(u,y,v) for u,v,y in r] for r in R],KL,Q['krem'],60)
@mebel
def g_parasol():   # cecha: złożony parasol z wygiętą rączką, stoi oparty o ścianę
    M=lambda p:(p[0],p[1],p[2]+.12*(p[1]-0)/.85); toczone([(.006,0),(.009,.045),(.018,.060),(.046,.30),(.050,.44),(.036,.58),(.014,.625),(0,.63)],KL,Q['granat'],8,mac=M,kat=30); toczone([(.046,.36),(.055,.366),(.056,.392),(.047,.398)],KL,Q['cegla'],8,mac=M)
    rurka([M(p) for p in ((0,.60,0),(0,.80,0),(.012,.845,0),(.045,.862,0),(.078,.845,0),(.086,.800,0))],[.009,.013,.014,.014,.014,.012],DR,None,6)
@mebel
def g_mis():   # cecha: siedzący miś z za dużą głową, jedno ucho oklapnięte
    k=Q['miod']; b=Q['piasek2']; toczone([(.050,0),(.082,.020),(.088,.070),(.066,.130),(.040,.150),(0,.155)],KL,k,8,kat=75); B=lambda x,y,z,r,c,sy_=1:toczone([(0,-r),(r*.72,-r*.70),(r,0),(r*.72,r*.70),(0,r)],KL,c,8,mac=lambda p:(x+p[0],y+p[1]*sy_,z+p[2]),kat=80)
    B(0,.205,-.005,.082,k,.92); B(0,.185,-.070,.036,b,.80); B(0,.200,-.102,.011,Q['czern']); [B(s*.036,.224,-.068,.010,Q['czern']) for s in (-1,1)]
    B(-.062,.272,.0,.030,k); B(.078,.250,.0,.030,k,.8); B(0,.075,-.062,.045,b,1.15)
    for s in (-1,1): rurka([(s*.052,.030,-.030),(s*.080,.030,-.090),(s*.088,.040,-.135)],[.034,.036,.030],KL,k,8); toczone([(.022,-.006),(.022,.006),(0,.009)],KL,b,8,mac=okr(s*.089,.040,-.134)); rurka([(s*.055,.125,-.005),(s*.098,.095,-.030),(s*.105,.060,-.062)],[.026,.026,.022],KL,k,8)
    toczone([(.046,.128),(.060,.134),(.058,.152),(.044,.156)],KL,Q['niebieski'],8)
@mebel
def g_pilka():   # cecha: piłka plażowa z ośmiu klinów w trzech barwach
    r=.15; Y=[(-1,.10),(-.86,.51),(-.5,.866),(0,1),(.5,.866),(.86,.51),(1,.10)]
    for i,k in enumerate(('granat','krem','cegla','krem','niebieski','krem','cegla','krem')): a,b=i*pi/4,(i+1)*pi/4; loft3([[(cos(t)*q*r*e,r+y*r*(1 if e>.5 else .8),sin(t)*q*r*e) for t,e in ((a,1),((a+b)/2,1.0),(b,1),(b,.3),(a,.3))][::-1] for y,q in Y],KL,Q[k],80,dol=True,gora=True)
    toczone([(0,0),(.022,.002),(.022,.010),(0,.02)],KL,Q['krem'],8); toczone([(.022,2*r-.012),(.024,2*r-.002),(0,2*r)],KL,Q['krem'],8); toczone([(0,.03),(.10,.09),(.11,.15),(.10,.21),(0,.27)],KL,Q['krem'],8)
@mebel
def g_gitara():   # cecha: gitara w stojaku, pudło z głębokim wcięciem w talii
    al=.20; M=lambda p:(p[0],.075+p[1]*cos(al)-(-p[2])*0,.02+p[1]*sin(al)*1+p[2]); O=[(-.075,.005),(.075,.005),(.165,.060),(.185,.150),(.150,.225),(.115,.270),(.130,.335),(.120,.395),(.060,.435),(-.060,.435),(-.120,.395),(-.130,.335),(-.115,.270),(-.150,.225),(-.185,.150),(-.165,.060)]
    deska(O,.085,DR,None,.008,M,30); toczone([(.052,-.004),(.052,.003),(.044,.004),(0,.004)],KL,Q['czern'],8,mac=lambda p:M((p[0],.275+p[2],-.0425-p[1]))); przod([(-.050,.10),(.050,.10),(.050,.125),(-.050,.125)],0,.02); c=CZ.pop(); CZ.append((np.array([M((p[0],p[1],p[2]-.048)) for p in c[0]]),*c[1:5],None)); CZ[-1]=(CZ[-1][0],c[1],'listwa',*CZ[-1][3:])
    deska([(-.026,.33),(.026,.33),(.021,.765),(-.021,.765)],.022,'listwa',None,.004,lambda p:M((p[0],p[1],p[2]-.050))); deska([(-.024,.755),(.024,.755),(.040,.790),(.034,.895),(-.034,.895),(-.040,.790)],.020,DR,None,.005,lambda p:M((p[0],p[1],p[2]-.046)))
    for i in range(3): [toczone([(.007,0),(.010,.010),(.009,.024),(0,.026)],'metal',None,6,mac=lambda p,s=s,i=i:M((s*(.034+p[1]),.805+i*.032-s*p[0],-.046+p[2]))) for s in (-1,1)]
    for x in (-.014,0,.014): deska([(x-.0016,.112),(x+.0016,.112),(x+.0016,.79),(x-.0016,.79)],.012,'metal',None,0,lambda p:M((p[0],p[1],p[2]-.0605)))
    for s in (-1,1): rurka([(s*.10,.0,-.13),(s*.10,.085,-.055),(s*.10,.080,.085),(s*.07,.0,.20)],.010,'metal',None,5)
    walec((-.10,.078,.060),(.10,.078,.060),.010,'metal',None,5); rurka([(0,.078,.060),(0,.44,.165),(-.0,.45,.130)],.009,'metal',None,5)
if __name__=='__main__': arkusz('V2')
