# PIERWSZE PIĘTRO: klub z bilardem, brydż, dyrektor, biura, sala konferencyjna, biblioteka, lekarz, zabiegowy, pokojowe, magazyn krzeseł, hol wind. Korzysta z klasy A i narzędzi z parter.py
PS=open('parter.py').read(); exec(PS[:PS.index('# ---------- szatnia')].replace("PK.P['0']['W']=[w for w in W0 if not (w['e']==0 and w['t'] in(.05,.06) and w['c']<12.5 and w['b']<12.6)]","PK.P['1']['W']=[w for w in PK.P['1']['W'] if not (w['e']==0 and w['t'] in(.05,.06))]").replace("def __init__(s,id,n,x,z,o): r=pokoj('0',x,z,{})","def __init__(s,id,n,x,z,o): r=pokoj('1',x,z,dict(kadr=o.pop('kadr')) if 'kadr' in o else {})"))
exec(PS[PS.index('OL_=lambda'):PS.index('# ---------- przedsionek toalet')]); MAH=dict(l='s-boazeria-ciemna',lh=.96,lt='p-mahon',c='p-mahon',oram='p-mahon',dr='p-mahon'); LAT=dict(l='s-boazeria-ciemna',lh=.96,lt='p-orzech'); JES=dict(l='s-boazeria-sosna',lh=.96,lt='p-jesion',c='p-jesion',oram='p-jesion',dr='d-jesion'); OL=dict(l='s-olejna-piasek',lh=1.45,lt=None)
def segr(s,i,seed,ys=(.7435,1.1235),p=.6):
    R=random.Random(seed)
    for y in ys:
        u=-.385+R.random()*.12
        while u<.36:
            if R.random()<p: s.na(i,'p_segr_'+R.choice('aabcc'),u,-.02,0,y); u+=.076
            else: u+=R.uniform(.08,.22)
def swiatla(s,id,P): [s.d(id,x,z,0,s.r['o']['h']) for x,z in P]
# ---------- klub: bilard i bar ----------
s=A('p_klub','Klub: bilard i bar',3,6,dict(MAH,f='s-parkiet',w='s-tynk-niebieski',su='s-boazeria-ciemna',ob=35)); R=random.Random(41)
for k,z in enumerate((2.95,7.05)):
    b=s.d('p_bilard',3.35,z,0); s.d('p_lampa_bil',3.35,z,0,1.73); B=[('p_bila_'+c,R.uniform(-.48,.48),R.uniform(-1.1,1.1)) for c in ('biala','bordo','granat','zolta','bordo','granat')[:6 if k else 0]]
    if not k:
        for r_ in range(4):
            for c in range(r_+1): B.append(('p_bila_'+('bordo','granat','zolta')[(r_*2+c)%3],(c-r_/2)*.056,-.62-r_*.049))
        B.append(('p_bila_biala',.06,.72))
    for n,u,v in B: s.na(b,n,u,v,0,.7455)
    if k: s.d('p_kij',3.35+.90,z+.60,0,0,0) if 0 else None
q=s.sc('p_stojak_k','w',5.00,0,luz=.010)
for i in (0,1,3,5): s.na(q,'p_kij',-.265+i*.106,-.050,0,.3005)
s.wisi('p_tablica_w','w',3.20,1.35); s.wisi('p_plakat_c','n',2.0,1.30); s.wisi('p_plakat_a','n',4.7,1.30)
for z,r in ((2.05,82),(3.85,98)): s.d('p_fotel2_w',6.55,z,r)
t=s.d('p_stolik_m',6.62,2.95,90); s.na(t,'p_szkl',.05,.05); s.na(t,'p_szkl',-.09,-.03)
for z,r in ((6.15,82),(7.95,98)): s.d('p_fotel2_w',6.55,z,r)
t=s.d('p_stolik_m',6.62,7.05,90); s.na(t,'p_kiel',.0,.02); s.wisi('p_kinkiet','e',2.95,1.62); s.wisi('p_kinkiet','e',7.05,1.62); s.wisi('p_plakat_b','e',5.0,1.25)
L=[s.d('p_lada',2.17,z,270) for z in (10.20,11.40)]; [s.d('p_hoker',3.05,z,r) for z,r in ((9.95,8),(10.72,-12),(11.55,20))]; b=s.sc('p_szafka_b','w',10.80); m=s.wisi('p_barek_m','w',10.80,1.22)
for y in (.0725,.4075,.7425):
    u=-.90+R.random()*.1
    while u<.93:
        n=R.choice(['p_but1','p_but2','p_but3','p_szkl','p_szkl'] if y<.7 else ['p_kiel','p_but1']); s.na(m,n,u,-.09,R.uniform(-15,15),y); u+=R.uniform(.09,.13) if R.random()<.75 else R.uniform(.2,.34)
s.na(b,'p_kiel',-.55,.0); s.na(b,'p_kiel',-.45,.03); s.na(b,'p_radio',.45,.02) if 'p_radio' in WY else None; s.na(L[0],'p_szkl',.15,-.13); s.na(L[1],'p_patera',.20,.02); s.na(L[1],'p_kiel',-.15,-.14)
for x,z,a,k in ((5.35,9.75,0,0),(5.00,11.45,20,1)):
    t=s.d('p_stolik_b',x,z,a); [s.d('p_puf_w',x+dx,z+dz,r) for dx,dz,r in (((-.10,-.66,175),(.62,-.20,-70)) if k==0 else ((-.30,.58,-20),(.70,.10,-95)))]; s.na(t,('p_kiel','p_szkl')[k],.10,-.05); s.na(t,'p_szkl',-.12,.06)
s.sc('p_kwiat','n',6.55); swiatla(s,'p_zyrandol_s',((4.9,10.8),(5.2,5.0)))
# ---------- brydż ----------
s=A('p_brydz','Sala brydżowa',3,15,dict(MAH,f='s-jodelka',w='s-tapeta-paski-w',su='s-boazeria-ciemna',ob=-35)); R=random.Random(9)
for k,(x,z,a) in enumerate(((2.02,14.30,0),(4.30,14.25,4),(2.02,16.42,-3))):
    t=s.d('p_stol4',x,z,a)
    for i,(dx,dz,r) in enumerate(((0,-.62,180),(0,.62,0),(-.62,0,270),(.62,0,90))):
        if (k,i) in ((1,3),(2,1)): continue
        g=R.uniform(-.02,.09); s.d('p_krzeslo_m',x+dx*(1+g),z+dz*(1+g),r+R.uniform(-6,6))
    if k!=1: s.na(t,'p_karty_t',.0,.0,R.uniform(-9,9))
    s.na(t,'p_filizanka',.33,-.32,30); (k==1 and s.na(t,'p_wazon',.0,.0))
k=s.sc('p_komoda_h','s',3.70); s.na(k,'p_radio',-.30,.0) if 'p_radio' in WY else None; s.na(k,'p_wazon',.40,.0); s.wisi('p_plakat_d','s',3.70,1.20); s.d('p_lampa',5.30,13.10,215); s.wisi('p_zegar_h','n',3.0,2.0); s.sc('p_fotel2_a','s',5.28); s.d('p_stolik_m',4.62,17.0,0); swiatla(s,'p_zyrandol_s',((2.0,15.0),(4.2,15.0)))
# ---------- dyrektor ----------
s=A('p_dyrektor','Gabinet dyrektora',21,2,dict(LAT,f='s-jodelka',w='s-tapeta-paski-n',su='s-boazeria-ciemna',ob=-145,kadr=[17.9,24.8,.3,5.625])); b=s.d('p_biurko_s',21.40,1.95,0); s.d('p_fotel_b',21.44,1.12,184); s.d('p_krzeslo_m',20.95,2.92,-8); s.d('p_krzeslo_m',21.90,2.94,10)
s.na(b,'p_telefon',-.60,-.02,190); s.na(b,'p_lampa_b',.66,.18,-30); s.na(b,'p_papiery',.02,-.12,4); s.na(b,'p_dlugopis',.26,-.10,20); s.na(b,'p_segr_b',-.34,.18,0) if 0 else None
[s.sc('p_regal','w',z) for z in (1.10,2.12)]; s.R_('ksiazki',.7); k=s.sc('p_komoda','w',3.75) ; s.na(k,'p_globus',-.34,.0,30); s.na(k,'p_radio',.34,.0) if 'p_radio' in WY else None; s.wisi('p_plakat_a','w',3.60,1.20)
f=s.sc('p_sofa2_g','s',22.90); s.d('p_fotel2_g',24.05,3.55,150) if 0 else None; t=s.d('p_stolik_n',22.90,4.05,0); s.na(t,'p_filizanka',-.18,.05); s.na(t,'p_filizanka',.16,-.06,70); s.sc('p_kwiat','n',24.35); s.sc('p_kwiat','s',24.35); s.wisi('p_panorama','n',21.40,1.45); s.wisi('p_zegar_h','e',2.2,2.0); s.okn(); swiatla(s,'p_zyrandol_s',((21.4,2.9),))
# ---------- korytarz przy biurach ----------
s=A('p_kor','Korytarz przy biurach',18.5,10,dict(LAT,f='s-linoleum-s',w='s-tynk',ob=-60)); s.sc('p_lawka_h','w',9.40); s.sc('p_lawka_h','w',10.24); s.wisi('p_plakat_b','w',8.35,1.30); s.wisi('p_plakat_a','w',11.40,1.30); s.wisi('p_zegar_h','w',9.82,2.10); s.sc('p_kwietnik','n',18.60); s.wisi('p_gasnica','e',9.10,.98); swiatla(s,'p_plafon',((18.6,7.6),(18.6,12.2)))
# ---------- księgowość ----------
s=A('p_ksieg','Księgowość',22,9,dict(OL,f='s-parkiet',ob=-145))
for k,z in enumerate((7.45,10.35)):
    b=s.d('p_biurko_s',22.75,z,270); s.d('p_fotel_b',23.60,z+(.05,-.06)[k],90+(6,-9)[k]); s.na(b,'p_lampa_b',.66,.20,30) ; s.na(b,('p_maszyna','p_liczydlo')[k],-.05,(-.02,-.14)[k],6); s.na(b,'p_papiery',-.45,-.10,-8); s.na(b,'p_telefon' if k==0 else 'p_kubek',.36,.16,12)
    if k: s.na(b,'p_ksiega',-.05,.14,0) if 0 else s.na(b,'p_segr_c',-.60,.20,0)
for a_,z in enumerate((9.05,10.05,11.05)): segr(s,s.sc('p_szafa_a','w',z),60+a_,p=(.85,.5,.7)[a_])
s.sc('p_krzeslo','n',21.30); s.sc('p_krzeslo','n',21.95); s.wisi('p_wieszak_h','n',21.62,1.55); s.wisi('p_kalendarz','s',22.2,1.45); s.wisi('p_zegar_h','n',22.9,2.0); s.sc('p_kwiat','s',21.0); s.okn(); swiatla(s,'p_plafon',((21.6,7.4),(21.6,10.2)))
# ---------- biuro administracji ----------
s=A('p_biuro','Biuro administracji',22,13.3,dict(OL,f='s-parkiet',ob=-35)); a=s.d('p_biurko_s',21.75,12.74,90); b=s.d('p_biurko_s',22.55,12.74,270); s.d('p_fotel_b',20.91,12.80,274); s.d('p_fotel_b',23.35,12.68,86)
s.na(a,'p_maszyna',.0,-.04,-5); s.na(a,'p_telefon',.55,-.04,10); s.na(a,'p_lampa_b',-.66,.16,-20); s.na(b,'p_papiery',.05,-.12,4); s.na(b,'p_lampa_b',.66,.16,20); s.na(b,'p_segr_a',-.50,.10,0); s.na(b,'p_segr_b',-.41,.10,0); s.na(b,'p_kubek',.35,.02,0)
segr(s,s.sc('p_szafa_a','s',21.36),71,p=.7); segr(s,s.sc('p_szafa_a','s',20.35),72,p=.5); s.sc('p_kwiat','s',24.40); s.wisi('p_tablica_o','s',22.75,1.25); s.wisi('p_kalendarz','n',20.85,1.45); s.okn(); swiatla(s,'p_plafon',((22.3,13.3),))
# ---------- sala konferencyjna ----------
s=A('p_konf','Sala konferencyjna',12,18,dict(MAH,l='s-panele-mahon',lh=2.10,f='s-wykladzina-granat',w='s-tynk',su='s-tynk',ob=-35)); P0=(11.52,13.70); s.d('p_podium',*P0,180) if 0 else s.d('p_podium',*P0,0); y=.1605
t=s.d('p_stol_pz',10.85,14.14,180,y); [s.d('p_krzeslo_l' if 0 else 'p_krzeslo_g',9.60+i*.83,13.46,180+(3,-5,2,6)[i],y) for i in range(4)]; [s.na(t,'p_mikrofon_s',u,-.08,0) for u in (-.85,.85)]; s.na(t,'p_karafka',.0,.05); s.na(t,'p_szkl',-.20,.02); s.na(t,'p_szkl',.22,.05); s.na(t,'p_papiery',.42,-.10,6); s.na(t,'p_papiery',-1.25,-.08,-4)
m=s.d('p_mownica',13.85,13.95,180,y); s.na(m,'p_mikrofon_s',.0,.06,180,1.115) if 0 else None; s.sc('p_ekran_s','n',11.0,1.45,luz=.036); s.sc('p_kwiat','n',15.35); R=random.Random(5)
for j in range(6):
    for x in [8.78+i*.56 for i in range(4)]+[12.10+i*.56 for i in range(5)]: s.d('p_krzeslo_l',x+R.uniform(-.015,.015),16.15+j*.86+R.uniform(-.02,.02),R.uniform(-3,3))
t=s.d('p_stolik_tv',11.28,21.55,0); s.na(t,'p_rzutnik',.0,.0,0); s.na(t,'p_karton_b',.12,.0,4,.1505) if 0 else None; s.wisi('p_zegar_h','s',11.9,2.45); s.sc('p_kwiat','s',8.55); s.sc('p_kwiat','s',15.35); swiatla(s,'p_zyrandol_s',((10.0,17.2),(13.6,17.2),(10.0,20.2),(13.6,20.2)))
# ---------- biblioteka ----------
s=A('p_bibl','Biblioteka',21,18,dict(JES,f='s-parkiet',w='s-tynk',su='s-boazeria-sosna',ob=145))
[s.sc('p_regal_j','n',18.53+i*1.012) for i in range(6)]; [s.sc('p_regal_j','s',18.53+i*1.012) for i in range(3)]; s.R_('ksiazki',.86)
for k,x in enumerate((21.05,23.25)):
    t=s.d('p_stol_c',x,17.75,0); [s.d('p_krzeslo_g',x+dx+(.02 if (k+i)%2 else -.03),17.75+dz*(1.0 if (k,i)!=(1,2) else 1.35),r+(3,-6,5,-2)[i]) for i,(dx,dz,r) in enumerate(((-.42,-.66,180),(.42,-.66,180),(-.42,.66,0),(.42,.66,0)))]; s.na(t,'p_lampa_b',.0,.10,0); s.na(t,'p_ksiega',-.42 if k else .42,.14,0 if 0 else 180) 
b=s.d('p_biurko_j',19.45,19.30,0) if 0 else s.d('p_biurko_j',18.98,19.22,180); s.d('p_krzeslo_g',19.02,19.88,5); s.na(b,'p_pudelko_c',-.33,.05,3); s.na(b,'p_dlugopis',.0,-.08,20); s.na(b,'p_papiery',.18,-.04,5); s.d('p_krzeslo_g',18.95,19.05,176) if 0 else None
k=s.sc('p_katalog','s',22.05); s.na(k,'p_wazon',-.25,.0); g=s.sc('p_gazetnik','s',23.00)
f=s.d('p_fotel',24.15,20.22,28); s.d('p_lampa',23.55,20.45,20) if 0 else None; s.wisi('p_zegar_h','w',19.35,2.0); s.wisi('p_plakat_c','w',16.15,1.25); s.okn(); swiatla(s,'p_kula',((21.05,17.75),(23.25,17.75),(19.0,19.2)))
# ---------- toalety ----------
for id,n,z0,var,w_,pi_,ile in (('p_wc_k','Toaleta damska',17.475,'p','piasek',0,3),('p_wc_m','Toaleta męska',20.06,'n','blekit',1,2)):
    s=A(id,n,3,z0+1.2,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35)); v='_'+var
    for k in range(ile): z=z0+.402+.822*k; s.d('p_kabina'+v,.4+1.503,z,270); s.d('p_wc'+v,.4+.004+WY['p_wc'+v][5],z,270)
    for k in range(2+(1-pi_)): x=(3.10 if pi_ else 2.50)+(.98 if pi_ else .90)*k; s.d('p_umywalka'+v,x,s.lic('n')-WY['p_umywalka'+v][5]+.004,180); s.wisi('p_lustro','n',x,1.30); s.wisi('p_kinkiet_b','n',x,2.06)
    if pi_: [s.wisi('p_pisuar','s',x,0) for x in (2.35,3.10,3.85)]
    s.wisi('p_recznik'+v,'n',4.95,1.25); s.d('p_kosz_h',5.30,s.lic('s')-.30,0); s.wisi('p_znak_'+('m' if pi_ else 'k'),'e',{0:17.85,1:20.42}[pi_],2.42) if 0 else None; s.d('p_plafon',3.4,z0+1.2,0,3.34)
# ---------- lekarz ----------
LE=dict(l='s-plytki-szalwia',lh=1.32,lt=None,c=None,f='s-linoleum-s',w='s-tynk',dr='s-olejna-biala',oram='s-olejna-biala')
s=A('p_lekarz','Gabinet lekarski',21,22.5,dict(LE,ob=-145)); b=s.d('p_biurko_s',22.75,22.62,270); s.d('p_fotel_b',23.52,22.60,92); s.d('p_krzeslo',21.85,22.70,268); s.na(b,'p_telefon',-.58,.05,10); s.na(b,'p_lampa_b',.66,.18,30); s.na(b,'p_papiery',.0,-.12,-5); s.na(b,'p_ksiega',.02,.17,0) if 0 else None
k=s.sc('p_kozetka','n',20.35,luz=.012); s.na(k,'p_przescierad',.0,.0,0,.5605) ; s.sc('p_waga_l','n',18.45,luz=.02); a=s.sc('p_szafka_lek','s',19.90,luz=.012)
for j,(n,u,y) in enumerate((('p_wata',-.24,.6660),('p_butelka_l',-.04,.6660),('p_butelka_l',.07,.6660),('p_wata',.24,.9925),('p_butelka_l',-.22,.9925),('p_butelka_l',-.10,.9925),('p_pudelko_b',.05,1.3225),('p_butelka_l',.26,1.3225))): s.na(a,n,u,.02,j*20,y)
s.wisi('p_tablica_oczu','s',18.70,1.30); s.wisi('p_umywalka_s','s',22.55,0); s.wisi('p_lustro','s',22.55,1.30); s.d('p_kosz_k',23.15,23.72,0); s.wisi('p_wieszak_h','n',22.4,1.55); s.okn(); swiatla(s,'p_plafon',((21.3,22.5),))
# ---------- zabiegowy ----------
s=A('p_zabieg','Gabinet zabiegowy',21,25.5,dict(LE,ob=35)); k=s.sc('p_kozetka','s',21.55,luz=.012); s.na(k,'p_przescierad',.0,.0,0,.5605); s.d('p_parawan',20.02,26.28,90); t=s.d('p_stolik_zab',22.95,26.55,0); s.na(t,'p_nerka',-.12,.0,20,.8365); s.na(t,'p_butelka_l',.14,.05,0,.8365); s.na(t,'p_wata',.20,-.10,0,.8365); s.na(t,'p_reczniki',.0,.0,0,.3165)
a=s.sc('p_szafka_lek','s',24.20,luz=.012)
for j,(n,u,y) in enumerate((('p_butelka_l',-.26,.6660),('p_butelka_l',-.15,.6660),('p_butelka_l',.02,.6660),('p_wata',.22,.6660),('p_nerka',-.15,.9925),('p_wata',.20,.9925),('p_pudelko_a',-.15,1.3225),('p_pudelko_b',.12,1.3225))): s.na(a,n,u,.02,j*0,y)
s.wisi('p_umywalka_s','n',23.10,0); s.wisi('p_lustro','n',23.10,1.30); s.d('p_kosz_k',22.45,24.45,180); [s.sc('p_krzeslo','n',x) for x in (19.35,20.0)]; s.wisi('p_wieszak_h','n',18.55,1.55); s.wisi('p_kalendarz','s',18.7,1.45); s.okn(); swiatla(s,'p_plafon',((21.4,25.4),))
# ---------- pokojowe i bielizna ----------
s=A('p_pokojowe','Pokój pokojowych i bielizna',21,30,{**OL_('piasek'),'ob':-145,'f':'s-linoleum-r'}); b=s.d('p_biurko_s',22.95,28.60,270); s.d('p_fotel_b',23.80,28.62,88); s.na(b,'p_telefon',-.58,.05,10); s.na(b,'p_lampa_b',.66,.18,30); s.na(b,'p_ksiega',.0,-.08,0); s.na(b,'p_kubek',.36,.16,0)
Z_=['p_posciel_a','p_posciel_b','p_posciel_c','p_reczniki','p_posciel_a','p_reczniki']; R=random.Random(77)
for i,(k,x) in enumerate((('s',18.95),('s',20.42),('w',31.15))):
    a=s.sc('p_regal_po',k,x,luz=.012)
    for y in (.1405,.5005,.8605,1.2205,1.5805):
        u=-.46+R.uniform(-.02,.04)
        while u<.52:
            if R.random()<.80: n=R.choice(Z_ if y<1.5 else ['p_reczniki','p_posciel_b']); w=WY[n][3]; s.na(a,n,u if u-w>-.66 else -.66+w,.0,R.uniform(-3,3),y); u+=w+.24
            else: u+=.34
t=s.d('p_stol_c',20.30,30.55,0); s.na(t,'p_posciel_b',-.45,.0,4); s.na(t,'p_posciel_a',.10,.05,-5); d=s.d('p_deska_p',23.15,31.35,0); s.na(d,'p_zelazko',.52,.0,90,.8685); k=s.d('p_kosz_b',22.05,32.78,0); s.d('p_bielizna',22.05,32.78,0,.1905)
a=s.sc('p_szafa_a','n',20.10); segr(s,a,81,p=.4); s.wisi('p_tablica_o','n',21.70,1.25); s.sc('p_kwiat','n',24.35); s.wisi('p_zegar_h','w',28.05,2.0) if 0 else s.wisi('p_zegar_h','n',18.75,2.0); s.okn(zas=None) if 0 else None; swiatla(s,'p_plafon',((20.6,28.8),(21.4,31.6)))
# ---------- magazyn krzeseł ----------
s=A('p_magazyn','Magazyn krzeseł',4,31.6,{**OL_('piasek'),'ob':-35}); [s.d('p_stos_k',x,z,r) for x,z,r in ((.85,32.85,0),(1.50,32.87,3),(2.15,32.83,-2),(2.80,32.86,0),(3.45,32.84,2),(4.12,32.85,-3))]
for i in range(3): s.d('p_stol_sk',.40+.700*math.sin(math.radians(9))+.036+.070*i,30.90,0,0,9)
s.d('p_mownica',6.95,30.45,90); s.d('p_wozek_r',5.95,30.25,180); s.d('p_karton_a',7.35,32.95,4); s.d('p_karton_a',6.85,32.98,-6); s.d('p_karton_b',7.33,32.93,9,.3035); s.d('p_stolik_tv',7.25,32.20,90); [s.d('p_plafon',x,31.6,0,3.34) for x in (2.2,5.6)]
# ---------- sprzątanie ----------
s=A('p_sprz','Pokojowe i zsyp na pościel',9.3,31.6,{**OL_('niebieska'),'ob':-35}); a=s.sc('p_regal_po','w',31.00,luz=.012); ladunek(s,a,[('p_posciel_c',-.40,.0,0,.1405),('p_karton_b',.10,.0,4,.1405),('p_posciel_b',-.42,.0,0,.5005),('p_posciel_a',.02,.0,3,.5005),('p_reczniki',.42,.0,0,.5005),('p_posciel_a',-.42,.0,2,.8605),('p_reczniki',.40,.0,-2,.8605),('p_posciel_b',.40,.0,1,1.2205),('p_reczniki',-.40,.0,3,1.2205),('p_rolka',-.52,-.04,0,1.5805),('p_rolka',-.36,.05,0,1.5805),('p_karton_b',.30,.0,5,1.5805)])
s.sc('p_zlew_g','w',32.72,luz=.002); s.sc('p_zsyp','e',32.88,luz=.0); s.d('p_kosz_b',10.35,31.70,90); w=s.d('p_wozek_s',9.10,31.90,86) if 0 else s.d('p_wozek_s',9.25,32.95,0); s.na(w,'p_wiadro',-.24,.0,20,.1505); s.na(w,'p_posciel_b',-.18,.0,90,.6105)
l=s.wisi('p_listwa_s','e',30.60,1.80); [s.na(l,k,u,-.044,0,.056) for k,u in (('p_mop',-.42),('p_szczotka',.14))]; s.d('p_wiadro',8.15,32.15,0) if 0 else None; s.d('p_plafon',9.3,31.6,0,3.34)
# ---------- hol wind i korytarz ----------
s=A('p_hol','Hol wind i korytarz',9,25,dict(LAT,f='s-wykladzina-luki',w='s-tapeta-luki',su='s-tynk',drs={'e':'p-orzech'},ob=-35)); L_={}; s.lic=lambda k:L_[k]   # hol ma po kilka ścian z każdej strony: L_ mówi, przy której stoimy
L_.update(n=22.73,s=29.7,w=.4,e=17.7)
for z in (25.20,27.20): s.wisi('p_wezwanie','w',z,1.05); s.wisi('p_numer_1','w',z,1.40)
s.sc('p_kwiat','w',26.20); s.sc('p_sofa2_g','n',2.60); t=s.d('p_stolik_n',2.60,24.05,0); s.na(t,'p_gazeta_a',.10,.0,12); s.wisi('p_panorama','n',2.60,1.45); s.wisi('p_tablica_h','s',2.60,1.15); s.sc('p_lawka_h','s',6.60); s.wisi('p_plakat_d','s',6.60,1.30); s.sc('p_kwiat','s',8.05)
L_['n']=22.7
for x in (9.40,13.20): s.sc('p_sofa2_g','n',x)
s.sc('p_kwietnik','n',11.30); s.wisi('p_plakat_a','n',9.40,1.30); s.wisi('p_plakat_b','n',13.20,1.30)
L_['w']=14.53; a=s.sc('p_fotel2_g','w',29.70); b=s.sc('p_fotel2_g','w',31.60); t=s.d('p_stolik_n',15.00,30.65,90); s.wisi('p_zegar_h','w',30.65,2.05)
L_['w']=15.9; s.wisi('p_plakat_c','w',17.80,1.30); s.wisi('p_hydrant','e',23.70,1.0); s.wisi('p_plakat_a','e',20.35,1.30); s.wisi('p_plakat_b','e',27.40,1.30); L_['n']=12.72; s.sc('p_kwiat','n',7.60)
swiatla(s,'p_plafon',((3.0,26.2),(7.0,26.2),(11.0,24.8),(16.8,24.8),(16.8,28.6),(16.8,32.0),(16.8,20.4),(16.8,16.0),(7.0,20.0),(7.0,15.5)))
# ---------- schody ----------
s=A('p_schody_1','Schody',12.6,27.7,{**dict(l=None,lt=None,c=None,w='s-tynk',f='s-lastryko-prl',dr='p-orzech',oram='p-orzech'),'ob':-25,'h':4.6}); s.r['F']=[[10.9,14.3,27.0,28.4],[10.9,12.5,28.4,31.1],[10.9,12.5,31.1,33.3]]; [s.d(k,12.6,28.4,0) for k in ('p_schody_uo','p_schody_g','p_schody_d')]; s.r['F']=[[10.9,14.3,27.0,28.4],[10.9,12.5,28.4,31.1]]; [w.update(l='s-boazeria-sosna',lh=1.0,lt='p-jesion') for w in s.r['S'] if w['s']=='n']; s.wisi('p_numer_1','s',11.42,3.12); s.wisi('p_gasnica','n',11.32,1.06); s.d('p_plafon',12.6,27.7,0,3.34)
for r in OUT:   # dwoje drzwi plan pokazywał tylko z jednej strony ściany; drzwi klubu węższe i pośrodku między narożnikami
    for w in r['S']:
        if r['id']=='p_klub' and w['s']=='s': w['h'][0][:2]=[6.05,7.0]
        if r['id']=='p_hol' and w['s']=='n' and w['a']<6<w['b']: w['h'].append([6.05,7.0,0,2.28,'d',0])
        if r['id']=='p_kor' and w['s']=='w': w['h'].append([12.95,14.25,0,2.28,'d',0])
JS=json.load(open('pokoje.json')); G=[g for g in JS if g[0]=='Pierwsze piętro'][0]; G[1]=OUT; json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print(len(OUT),'pokoi',{r['id']:len(r['m']) for r in OUT})
