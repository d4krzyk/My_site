# Dane bryły hotelu (metry; x w prawo, z w głąb, y w górę; prawdziwe numery pięter). Ściany pięter są w plan.json (plan/lata.py + plan/dane.cjs).
import math
H=3.6; ST=.26; D=122.4; SZ=25.2; GL=33.6; KON=47.2; ZW=8.4; OS=12.5
TEREN=-.6; FUND=-4.2                         # poziom terenu przy cokole, spód płyty fundamentowej
f=lambda x: D-34+25*(x-SZ)/22                # spód wysunięcia na szerokości x
xk=lambda y: min(KON,SZ+(y-D+34)*.88)        # i odwrotnie
Y=lambda p: round(p*H,4)
# --- WEJŚCIE: osobny, wymienny moduł. Otwór w ścianie i wszystko, co do niego należy ---
WEJSCIE=dict(os=OS, otwor=(10.9,14.1,3.15), okladzina=(7.2,18.0,6.3,.03), uskoki=dict(ile=3,szer=.42,gleb=.28,wys=.24),
  daszek=(6.7,18.3,6.3,7.0,-4.3), slupy=[(7.0,7.7,-3.9,-3.2),(17.3,18.0,-3.9,-3.2)], podest=(6.7,18.3,-4.5), stopnie=[(.2,.36),(.4,.36)],
  lizeny=[9.2,11.2,13.2,15.2], lizena=(.6,.14), przedsionek=dict(x=(10.7,14.3),z=3.4,h=3.4,strop=.2))
# --- ELEWACJA ---
PAS=dict(y=(66.0,68.4), obrys=[(-.9,22.9),(-.9,-1.2),(26.1,-1.2),(26.1,34.9),(21.7,34.9),(21.7,40.87),(20.37,42.2),(14.83,42.2),(13.5,40.87),(13.5,34.9),(-.9,34.9),(-.9,29.5),(.1,29.5),(.1,33.5),(14.6,33.5),(14.6,40.5),(20.6,40.5),(20.6,33.5),(25.1,33.5),(25.1,.1),(.1,.1),(.1,22.9)]) # przerwany tylko w szybie wind, między skorupami
ZEBRA_F=dict(x=[9.2,11.2,13.2,15.2], szer=.6, dol=[4,5,6,7], wys=.95, gora_od=27, wys2=1.0)      # front: dół dokładnie na poziomie piętra
ZEBRA_L=dict(okna=[(7.2,8.8),(10.2,11.8),(14.9,16.5),(17.9,19.5)], szer=.32, wys=.75)
BELKI=[(7.1,17.9,D-2.4,D+1.4,-1.5,.25),(-1.25,.25,D-2.4,D+1.4,6.3,20.4)]                          # front na osi 12,5; lewy bok
WYKUSZE=[dict(n='front',a=7.8,b=17.2,w=3.3,p0=19,p1=27),dict(n='bok',a=8.1,b=18.7,w=3.3,p0=13,p1=18)]
WYK=dict(N=20,wykl=2/2.5,pas=.95,gr=.3,szyba=.22,plyta=.6,plyta0=.5,attyka=.35,wsporniki=[(.75,-1.05,-.5),(1.7,-1.6,-1.05)],slupek=.1,zebra_bok=[(8.95,10.05),(11.9,12.6),(14.1,14.8),(16.6,17.8)])
WIDOWNIA=dict(podest=11.02,stopnie=[(4.1,5.25,.6),(5.25,6.4,1.1),(6.4,7.55,1.6),(7.55,8.7,2.1),(8.7,9.85,2.6),(9.85,11.0,3.1),(11.0,12.55,3.35)])   # sala kinowa: stopnie widowni i podest przy drzwiach na piętrze 3
LOGGIE=dict(p=[(1,18),(19,24)],z=(15.3,20.55),x=25.85,slupy=[15.3,17.8,20.3])
TYL_FILARY=dict(x=[(0,4.3),(6.5,7.9),(10.1,11.5),(13.7,14.5),(20.7,22.3),(24.5,25.2)],y=(7.2,D-.65),z=34.25)
KRATKI=[(p,p+2.2,64.92,65.8) for p in (4.3,7.9,11.5,22.3)]
# --- SZYB WIND: dwie skorupy (obrys zewnętrzny, x ujemne na zewnątrz) ---
SZYB=dict(gr=.75, A=[(.1,22.6),(-3.9,22.6),(-4.6,23.3),(-4.6,25.75)], B=[(-4.6,26.65),(-4.6,29.1),(-3.9,29.8),(.1,29.8)], hA=D+12, hB=D+6.2, otwor=dict(x=-2.0,y=D+7.6,r=1.1,R=1.6), dno=(-.6,-1.6))
WINDY=[(23.6,24.9),(27.5,28.8)]
# --- TYLNA WIEŻA ---
WIEZA=dict(S1=[(14.4,33.5),(14.4,40.5),(15.2,41.3),(15.7,41.3),(15.7,40.6),(16.7,40.6),(16.7,41.3),(20,41.3),(20.8,40.5),(20.8,33.5)], wew=(14.8,20.4,33.6,40.2), top=D+5, dach=.4,
  szcz=(15.7,16.7), okna=(.6,D+1.5), kratka=(17.6,19.8,D+2.6,D+4.6), dostawy=(33.95,35.5,2.3), szyb=(18.3,20.4,35.8,38.5), drzwi=(18.7,20.0,2.2), biegi=(14.8,18.1,35.7,40.2))
SCHODY=dict(biegi=(10.925,14.275,28.4,33.3), spocznik=1.3, ile=12, dusza=.15, plyta=.15, gr_sp=.30)
# --- SZACHTY w stropach (x0,x1,z0,z1, piętra stropów od–do włącznie): rura albo kanał wypełnia otwór ---
SZACHTY=[('zsyp',10.22,10.62,32.55,32.95,0,33),('kanal-1',13.0,13.8,22.1,22.46,3,33),('kanal-2',14.45,15.0,22.1,22.46,3,33)]
WINDA_KUCH=(23.35,24.15,10.05,11.25,28,31)
# --- WYSUNIĘCIE ---
WYS=dict(plyty=[(0,11.35),(16.75,17.75),(21.4,22)], szyby=[(11.35,16.75),(17.75,21.4)], belki=[8.75,14.4,20.55,26.7,32.35], poprz=[4.2,7.4,10.55,16.9], listwy=[(1.15,1.65),(5.55,6.05)], zebro=.6)
# --- PARTER I PIWNICA ---
ANTRESOLA=(40.0,40.4,110.9)            # podciąg pod wolnym brzegiem stropu 31: x od, x do, spód (równo z górą tylnych okien)
MASZ_PODC=dict(x=[7.2,12.5,17.8],szer=.4,wys=.5)                   # podciągi pod stropem 19, w osiach ścian piętra wyżej
KANAL=[(12.95,15.05,2.9,3.4,22.05,22.75,1),(12.95,17.75,2.9,3.4,22.65,23.15,1),(17.2,17.75,2.9,3.4,22.7,23.5,1),(17.2,17.75,-.1,3.4,23.05,23.5,1),(17.2,17.75,-.05,3.4,23.05,23.5,0),
  (17.2,17.75,2.55,3.05,23.05,23.5,-1),(17.2,17.75,2.55,3.05,16.4,23.5,-1),(17.2,21.73,2.55,3.05,16.4,17.0,-1)]   # obudowany kanał: x0,x1,y0,y1 nad podłogą,z0,z1,piętro: z szachtu na 2 do centrali w piwnicy
BELKI_HOLU=dict(dol=[(2.26+i*2.15,2.56+i*2.15) for i in range(5)], podl=[9.31,11.37,13.43,15.49], pas=[(12.75+i*1.667,13.05+i*1.667) for i in range(6)])
PODCIAG=dict(x=(7.0,7.4),z=(.3,12.6),y=(-1.1,-.6),slupy=[(4.2,4.6),(8.2,8.6)])                      # pod ścianą nośną holu x = 7,2 (nowe, patrz KONSTRUKCJA.md)
DOSTAWY=dict(x=(20.7,24.4),z=36.6,rampa=40.6,daszek=(20.7,24.6,2.95,3.25,36.8)); STOPNIE_T=(1.3,3.1,[(33.6,34.7,0),(34.7,35.06,-.2),(35.06,35.42,-.4)])
# --- DACH ---
BAS=[(13,5),(22,5),(22,12.2),(40,12.2),(40,24),(13,24)]; BAS_Z=[(12.7,4.7),(22.3,4.7),(22.3,11.9),(40.3,11.9),(40.3,24.3),(12.7,24.3)]
FILARKI=[(x,z) for x in (14.65,17.85,20.85) for z in (7.25,10.45,13.65,16.85,20.05)]+[(x,z) for x in (25.85,29.05,32.25,35.45,38.65) for z in (13.65,16.85,20.05)]
ATTYKI=[(0,25.2,0,.25),(24.95,25.2,0,8.65),(25.0,47.2,8.4,8.65),(46.95,47.2,8.4,33.6),(0,.25,0,22.7),(0,.25,29.7,33.6),(0,15.3,33.35,33.6),(16.9,47.2,33.35,33.6)]
# pawilony na dachu: (oś, c, a, b, grubość, otwory [u0,u1,v0,v1])
PAW=[('z',10.8,27.3,33.5,.25,[(27.55,28.56,0,2.28)]),('z',14.4,27.3,33.5,.25,[]),('x',27.4,10.675,14.525,.2,[]),
 ('z',7.675,30,33.5,.15,[]),('x',30.075,7.6,10.8,.15,[(8.4,9.41,0,2.13)]),
 ('z',17.8,27.3,33.5,.2,[]),('x',27.4,17.7,22.4,.2,[(18.2,19.21,0,2.28),(20.6,21.61,0,2.28)]),('z',20.05,27.4,33.5,.1,[]),('z',22.3,27.3,33.5,.2,[]),
 ('x',33.475,7.6,22.4,.25,[(8.2,10.2,1.7,2.2),(15.3,16.9,0,2.2),(21,21.9,1.7,2.2)])]
KABINY=[(a,b,m) for a,b in ((17.9,20),(20.1,22.2)) for m in ((a+b)/2,)]
PAW_DACHY=[(7.5,10.8,29.8,33.6,2.4,2.65),(10.5,22.6,27.1,33.6,2.4,2.65)]; PAW_WYC=None
DONICE=[(.2,9.9,21.9,22.2,2.1),(9.9,10.3,21.9,23.4,.6),(9.9,10.7,26.2,27.35,.6),(8.4,16.8,.2,1.1,.55),(4.7,5.6,3,5,.55),(4.7,5.6,9.4,11.4,.55),(4.7,5.6,15.8,17.8,.55)]
PERGOLA=dict(x=[23.4+i*4.4 for i in range(5)],z=(27.05,32.95),konc=(23,41.6),listwy=[round(23.3+i*1.1,3) for i in range(17)])
BAR=dict(x=(42.6,46.5),z=(19,26.2),dach=(42.2,46.9,18.6,26.9))
MASZYNOWNIA=dict(x=(.05,.35),z=(22.7,29.7),y=D+6.2)
# --- FUGI (PROJEKT.md): które x albo z na którym piętrze ---
FUGI=dict(front=lambda p:[3.6,7.2,18,21.6] if p<2 else [3.6,7.2,9.5,11.5,13.5,15.5,18,21.6] if p<18 else [3.9,7.8,9.5,11.5,13.5,15.5,17.2,21.2],
 prawy=lambda p:[2.9,5.8,8.7,11.775,14.85,17.925,21,24.075,27.15,30.225], lewy=lambda p:[3.3,6.6,9.5,12.7,14,17.2,20.1],
 tyl=lambda p:[3.6,7.2,10.8,21.6] if p<2 else [2.15,4.3,6.5,7.9,10.1,11.5,13.7,22.3,24.5], wieza_b=lambda p:[37.05], wieza_t=lambda p:[])

KL_DACH=[(10.925,28.7),(12.525,28.7),(12.525,28.4),(14.275,28.4),(14.275,33.3),(10.925,33.3)]   # otwór klatki w dachu; lewy bieg zaczyna się głębiej, żeby drzwi miały spocznik
# --- STOLARKA: ościeżnica stalowa obejmująca mur: 3 cm w otworze + 3,5 cm na licu ściany (razem widać 6,5 cm), wystaje 1,8 cm, fazka 6 mm ---
FUTRYNA=dict(w_otw=.03,na_mur=.035,wyst=.018,faz=.006); PROG=dict(szer=.06,wys=.008,faz=.008); SKRZYDLO=dict(gr=.04,luz=.006)
