# TRZECIE PIĘTRO: foyer kina z barkiem, toalety, palarnia, dansing, kawiarnia kina, salonik karciany
exec(open('nag.py').read()); PI_='3'
# ---------- foyer ----------
s=A('f3_foyer','Foyer kina z barkiem',7.6,16.4,dict(MAH,f='s-wykladzina-granat',w='s-tapeta-paski-w',su='s-boazeria-ciemna',ob=-35)); R=random.Random(31)
l=[s.d('p_lada',2.17,z,270) for z in (15.55,16.75)]; b=s.sc('p_szafka_b','w',16.15); m=s.wisi('p_barek_m','w',16.15,1.30); barek(s,m,311); s.na(b,'p_szkl',-.50,.0); s.na(b,'p_szkl',-.38,.04); s.na(b,'p_kiel',.10,-.02); s.na(b,'p_samowar',.55,.02) if 'p_samowar' in WY else None
s.na(l[0],'p_kasa',.20,.0,180); s.na(l[1],'p_patera',.10,.0); s.na(l[1],'p_szkl',-.25,-.12); [s.d('p_hoker',3.05,z,r) for z,r in ((15.30,6),(16.10,-12),(16.95,18))]
for x in (5.05,8.05): s.sc('p_sofa2_g','s',x)
for k,x in enumerate((5.05,8.05)): t=s.d('p_stolik_n',x,17.20,0); s.na(t,('p_kiel','p_gazeta_b')[k],-.12,.02,10); s.na(t,('p_szkl','p_popielnica')[k],.20,-.05)
s.wisi('p_panorama','s',5.05,1.50); s.wisi('p_film_b','s',7.55,1.25); s.wisi('p_film_d','s',8.65,1.25); s.wisi('p_film_a','n',4.6,1.25); s.wisi('p_film_c','n',6.2,1.25); s.wisi('p_zegar_h','n',7.7,2.05); s.sc('p_kwiat','s',6.55); s.sc('p_kwiat','n',9.4); s.sc('p_kwietnik','n',3.45); s.sc('p_kwiat','w',17.95) if 0 else None
swiatla(s,'p_zyrandol_s',((5.0,16.1),(8.2,16.1)))
# ---------- toalety ----------
for id,n,zz,var,w_,pi_ in (('f3_wc_m','Toaleta męska',19.6,'n','blekit',1),('f3_wc_k','Toaleta damska',21.6,'p','piasek',0)):
    s=A(id,n,4.6,zz,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35)); v='_'+var; z0=s.lic('n') if pi_ else 20.66; L=s.lic; s.lic=lambda k,L=L,z0=z0,pi_=pi_:{'n':z0,'s':20.54 if pi_ else 22.48,'w':.4,'e':7.34}[k]
    for k in range(2): z=z0+.402+.822*k; s.d('p_kabina'+v,.4+1.503,z,270); s.d('p_wc'+v,.4+.004+WY['p_wc'+v][5],z,270)
    for x in ((2.55,3.45) if pi_ else (2.55,3.45,4.35)): s.d('p_umywalka'+v,x+.35,z0-WY['p_umywalka'+v][5]+.004,180); s.wisi('p_lustro','n',x+.35,1.30); s.wisi('p_kinkiet_b','n',x+.35,2.06)
    if pi_: [s.wisi('p_pisuar','s',x,0) for x in (2.45,3.20,3.95)]
    s.wisi('p_recznik'+v,'n',4.95+.42*(1-pi_),1.25); s.d('p_kosz_h',6.95 if pi_ else 5.95,s.lic('s')-.26 if pi_ else z0+.26,0); swiatla(s,'p_plafon',((4.4,zz),))
# ---------- palarnia ----------
s=A('f3_palarnia','Palarnia',4.2,5.6,dict(MAH,l='s-panele-mahon',lh=2.10,f='s-jodelka',w='s-tynk',su='s-boazeria-ciemna',ob=35)); R=random.Random(33)
for k,z in enumerate((2.55,6.25)):
    s.d(('p_dywan_wino','p_dywan_bordo')[k],2.05,z,90); s.sc('p_sofa2_w','w',z); t=s.d('p_stolik_n',1.62,z,90); s.na(t,'p_popielnica',-.10,.05); s.na(t,('p_gazeta_a','p_szkl')[k],.18,-.02,(15,0)[k])
    for dz,r in ((-.62,100),(.62,78)): s.d('p_fotel2_w',2.72,z+dz,r)
for z,r in ((1.55,82),(3.10,98)): s.d('p_fotel2_m' if 0 else 'p_fotel2_w',6.42,z,r)
t=s.d('p_stolik_m',6.60,2.32,90); s.na(t,'p_popielnica',.05,.0); s.na(t,'p_kiel',-.12,.04)
k=s.sc('p_komoda_h','e',5.20); s.na(k,'p_radio',-.28,.0); s.na(k,'p_karafka',.25,.0); s.na(k,'p_szkl',.42,-.03); s.wisi('p_plakat_c','e',5.20,1.15); g=s.sc('p_gazetnik','e',6.75); s.wisi('p_ryby','s',2.5,1.45); s.sc('p_kwiat','s',4.75); s.d('p_lampa',.95,4.40,0); s.sc('p_kwiat','e',.80) if 0 else None
swiatla(s,'p_zyrandol_s',((3.4,2.6),(3.4,6.3))); okna(s,'r',False)
# ---------- dansing ----------
s=A('f3_dansing','Dansing',20.4,18,dict(MAH,f='s-wykladzina-granat',w='s-tynk-granat',su='s-boazeria-ciemna',ob=-35)); R=random.Random(34); X0,Z0,Y=19.24,16.90,.3005
s.d('p_scena',X0,Z0,270); s.wisi('p_kotara','w',Z0-.18,.0); s.r['m'][-1][1]=q_(s.r['m'][-1][1]+.07)
s.d('p_perkusja',18.83,Z0-.05,270,Y); p=s.d('p_pianino',19.00,Z0+1.70,0,Y); s.d('p_hoker' if 0 else 'p_taboret_f',19.00,Z0+.98,0,Y); s.d('p_wzmacn',18.45,Z0-1.35,270,Y); s.d('p_krzeslo',19.35,Z0-1.55,262,Y); s.d('p_gitara',18.86,Z0-1.22,270,Y) if 0 else None
s.d('p_mikrofon',20.05,Z0-.20,90,Y); [s.d('p_kolumna',20.12,z,270,Y) for z in (Z0-1.85,Z0+1.85)]
s.d('p_parkiet_t',22.62,Z0); [s.d('p_reflektor',21.9,Z0+u,90,3.34) for u in (-1.2,0,1.2)]
s.wisi('p_litery','s',21.0,2.62)
T=((19.15,10.0),(21.35,10.05),(23.45,10.25),(23.55,12.95),(19.05,20.65),(19.05,22.85),(23.60,20.55),(23.60,22.85))
for k,(x,z) in enumerate(T):
    t=s.d('p_stolik_b',x,z,R.uniform(0,30)); M=[(0,-.68,180),(.68,0,90),(0,.68,0),(-.68,0,270)]; a=R.randrange(4); przy(s,t,'p_krzeslo_m',[M[(a+i)%4] for i in range((3,2,4,2,3,2,2,3)[k])],R)
    s.na(t,R.choice(['p_kiel','p_szkl']),.10,-.08); s.na(t,R.choice(['p_kiel','p_szkl','p_but1']),-.12,.05); (k%3==0 and s.na(t,'p_popielnica',.02,.16))
s.wisi('p_plakat_a','w',10.1,1.35); s.wisi('p_plakat_c','w',21.8,1.35); s.sc('p_kwiat','n',20.15); s.sc('p_kwiat','n',22.45); s.sc('p_kwiat','s',22.2); [s.wisi('p_kinkiet','w',z,1.75) for z in (9.3,20.9,22.7)]
swiatla(s,'p_zyrandol_s',((20.6,10.6),(23.3,11.4),(22.6,16.9),(20.8,21.6),(23.3,21.8))); okna(s,'r',False)
# ---------- kawiarnia kina ----------
s=A('f3_kawiarnia','Kawiarnia kina',21,31.4,dict(JES,f='s-lastryko-plyty',w='s-tynk',ob=-35)); R=random.Random(35)
l=[s.d('p_lada_j',x,31.38) for x in (18.55,19.75)]; w=s.d('p_witryna',20.97,31.38); b=s.sc('p_szafka_j','s',18.98); m=s.wisi('p_barek_j','s',19.05,1.30); barek(s,m,351,.7); s.sc('p_lodowka_b','s',20.50); s.na(b,'p_ekspres',-.45,.0); s.na(b,'p_filizanka',.05,-.04,20); s.na(b,'p_filizanka',.20,.05,70); s.na(b,'p_filizanka',.33,-.04,10)
s.na(w,'p_ciasto_b',-.36,-.03,30,.7605); s.na(w,'p_ciasto_c',.02,-.03,0,.7605); s.na(w,'p_ciasto_a',.36,.0,60,.7605); s.na(w,'p_ciasto_c',-.20,.05,0,1.0505); s.na(w,'p_paczki',.26,.05,0,1.0505); s.na(l[1],'p_kasa',.25,-.012,180); s.na(l[0],'p_filizanka',.40,-.06,30); s.na(l[0],'p_wazon',-.35,.02)
for k,(x,z,n) in enumerate(((23.35,25.55,4),(23.35,27.95,3),(23.35,30.35,4),(20.35,28.75,3),(19.0,29.0,0))):
    if not n: continue
    t=s.d('p_stol4_j',x,z,(0,6,-3,0)[k]); M=[(0,-.70,180),(.70,0,90),(0,.70,0),(-.70,0,270)]; a=k; przy(s,t,'p_krzeslo_gi',[M[(a+i)%4] for i in range(n)],R); s.na(t,'p_wazon' if k%2 else 'p_filizanka',.0 if k%2 else .20,.0); s.na(t,'p_filizanka',-.22,.16,60)
s.wisi('p_film_d','w',28.2,1.25); s.wisi('p_film_b','w',29.4,1.25); s.wisi('p_cennik','s',21.60,1.40) if 'p_cennik' in WY else None; s.wisi('p_zegar_h','n',19.3,2.05); s.sc('p_kwiat','n',18.35); s.sc('p_kwiat','n',24.35); s.sc('p_radiola','n',19.35) 
swiatla(s,'p_kula',((23.35,25.55),(23.35,27.95),(23.35,30.35),(20.35,28.75))); swiatla(s,'p_plafon',((19.6,32.3),(19.4,25.6))); okna(s,'e')
# ---------- salonik karciany ----------
s=A('f3_karty','Salonik karciany',21.6,5.4,dict(LAT,f='s-wykladzina-piasek',w='s-tapeta-paski-n',su='s-boazeria-ciemna',ob=-145)); R=random.Random(36); M=[(0,-.66,180),(.66,0,90),(0,.66,0),(-.66,0,270)]
for k,(x,z,a,L) in enumerate(((20.05,2.35,0,(0,1,2,3)),(23.05,2.45,4,(0,2,3)),(20.55,7.05,0,(0,1,3)),(23.05,6.35,-3,(0,1,2,3)))):
    t=s.d('p_stol4',x,z,a); przy(s,t,'p_krzeslo_m',[M[i] for i in L],R); (k!=2 and s.na(t,'p_karty_t',.0,.0,R.uniform(-9,9))); s.na(t,('p_popielnica','p_szkl','p_szkl','p_kiel')[k],.33,-.30); s.na(t,('p_szkl','p_kiel','p_popielnica','p_szkl')[k],-.33,.31)
k=s.sc('p_komoda_h','w',4.10); s.na(k,'p_wazon',-.40,.0); s.na(k,'p_karafka',.15,.0); s.na(k,'p_szkl',.32,-.04); s.na(k,'p_szkl',.42,.05); s.wisi('p_plakat_d','w',4.10,1.20); s.wisi('p_panorama','s',22.6,1.45); s.wisi('p_zegar_h','s',20.6,2.05); s.sc('p_kwiat','s',18.35); s.sc('p_kwiat','s',24.40)
swiatla(s,'p_zyrandol_s',((20.05,2.35),(23.05,2.45),(20.55,6.7),(23.05,6.35))); okna(s,'e')
# ---------- hol ----------
s=hol(3); [s.sc('p_fotel2_g','n',x) for x in (2.00,3.60)]; t=s.d('p_stolik_n',2.80,23.35,90); s.na(t,'p_gazeta_c',.05,.0,8); s.wisi('p_panorama','n',2.80,1.45); s.sc('p_sofa2_g','n',7.6); s.wisi('p_plakat_b','n',7.6,1.30); s.sc('p_kwiat','n',9.3); s.sc('p_kwiat','w',26.4); s.sc('p_lawka_h','s',6.55); s.sc('p_lawka_h','s',7.40)
s.L['n']=22.725; s.sc('p_kwietnik','n',12.4); s.sc('p_sofa2_g','n',13.9); s.wisi('p_film_d','n',13.9,1.25); s.L['w']=14.53; s.sc('p_kwietnik','w',28.0); s.sc('p_sofa2_g','w',29.5); s.wisi('p_film_b','w',29.1,1.25); s.wisi('p_film_a','w',30.0,1.25)
s.L['w']=15.93; [s.wisi('p_plakat_'+c,'w',z,1.30) for c,z in (('c',16.4),('a',20.6))]; s.wisi('p_zegar_h','w',18.5,2.05); s.wisi('p_film_c','e',15.4,1.25); s.wisi('p_plakat_d','e',21.2,1.30); s.L['w']=15.9; s.wisi('p_plakat_b','w',4.0,1.30); s.L['n']=12.7; s.wisi('p_film_a','n',9.9,1.25); s.wisi('p_film_b','n',14.2,1.25); s.wisi('p_film_d','n',5.0,1.25); s.sc('p_kwiat','n',7.4)
schody_(3)
przeds(3,'d'); s=A('f3_schowek','Schowek na krzesła',1.9,11,dict(OL_('piasek'),ob=-35)); [s.d('p_stos_k',x,12.1,r) for x,r in ((.80,0),(1.45,3),(2.10,-2))]; g=s.sc('p_regal_po','n',1.25,luz=.012); pelne(s,g,['p_karton_a','p_karton_b','p_pudelko_a','p_reczniki'],(.1405,.5005,.8605,1.2205),-.64,.64,.0,371,przerwa=.3); s.d('p_wiadro',2.3,9.95,20); swiatla(s,'p_plafon',((1.9,11.0),))
s=A('f3_przed_wc','Przedsionek toalet',8.6,20.5,{**KOR,'ob':-35}); s.sc('p_lawka_h','s',8.7); s.wisi('p_plakat_c','s',8.7,1.30); s.sc('p_kwiat','n',9.5); swiatla(s,'p_plafon',((8.7,20.6),))
zapisz_('Trzecie piętro')
