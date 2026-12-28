# SIÓDME PIĘTRO: personel. Dwa pokoje na dyżurze, mieszkanie kierowniczki zmiany, świetlica i jadalnia, umywalnie, szwalnia z przedpokojem, magazyny mebli, dywanów i zasłon
exec(open('nag.py').read()); PI_='6.4'; PO_=(.1405,.5005,.8605,1.2205,1.5805)
def laz(id,n,x,z,w_,v,L):   # łazienka: L to ściany i miejsca (umywalka, sedes, prysznic)
    s=A(id,n,x,z,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35))
    for q,k,t in L:
        if q=='u': s.sc('p_umywalka_'+v,k,t,luz=-.004); s.wisi('p_lustro',k,t,1.30); s.wisi('p_kinkiet_b',k,t,2.06)
        elif q=='w': s.sc('p_wc_'+v,k,t,luz=.004)
        elif q=='p': s.sc('p_prysznic_'+v,k,t,luz=.002)
        elif q=='r': s.wisi('p_recznik_'+v,k,t,1.25)
    swiatla(s,'p_plafon',((x,z),)); return s
# ---------- pokoje na dyżurze ----------
PE=dict(l=None,lt=None,f='s-linoleum-s',c='p-jesion',oram='p-jesion',dr='s-olejna-biala',ob=-145)
def pokoj_d(id,x,z,w_,lustro_,seed):   # długi pokój: wejście i szafa przy drzwiach, dalej łóżko, pod oknem biurko; drugi pokój jest odbity
    s=A(id,'Pokój personelu na dyżurze',x,z,dict(PE,w=w_)); R=random.Random(seed); n,q=('n','s') if not lustro_ else ('s','n')
    return s,R,n,q
s,R,n,q=pokoj_d('f7_dyzur_a',23.3,10.24,'s-tynk-szalwia',0,71)
s.sc('p_lozko1_j','s',23.0) if 0 else None; b=s.d('p_lozko1_j',23.62,9.32,90) if 0 else None
s.lic=lambda k:{'n':8.79,'s':11.69,'w':20.15,'e':24.8}[k]
a=s.d('p_lozko1_j',22.10,8.79+.52,90); s.sc('p_szafa_j','s',21.05); s.sc('p_nocna_j','n',23.38) ; s.na(len(s.r['m'])-1,'p_lampa_b',.0,.02,20); b=s.sc('p_biurko_j','e',10.55); s.d('p_krzeslo_g',23.83,10.55,268); s.na(b,'p_radio',.25,.05); s.na(b,'g_ksiazka',-.20,-.06,20) if 'g_ksiazka' in WY else None; s.d('p_dywan_schodki' if 0 else 'p_dywan_krem_m',22.4,10.45,0); s.wisi('p_plakat_c','s',22.6,1.25); s.wisi('p_wieszak_h','s',19.2,1.55) ; s.sc('p_lawka_h','s',19.2); s.sc('p_fotel2_a','s',23.0) if 0 else None; swiatla(s,'p_plafon',((22.6,10.2),(19.0,11.1))); okna(s,'z')
s=A('f7_dyzur_b','Pokój personelu na dyżurze',23.3,13.315,dict(PE,w='s-tynk-piasek')); R=random.Random(72); s.lic=lambda k:{'n':11.87,'s':14.76,'w':20.15,'e':24.8}[k]
a=s.d('p_lozko1_j',22.10,14.76-.52,90); s.sc('p_szafa_j','n',21.05); s.sc('p_nocna_j','s',23.38); s.na(len(s.r['m'])-1,'g_budzik' if 'g_budzik' in WY else 'p_lampa_b',.0,.0); s.sc('p_sofa2_g' if 0 else 'p_fotel2_g','n',22.35); t=s.d('p_stolik_m',23.05,12.20,0); s.na(t,'p_kubek',.0,.0,40); b=s.sc('p_biurko_j','e',13.10); s.d('p_krzeslo_g',23.83,13.08,272); s.na(b,'p_lampa_b',.35,.05,-20); s.na(b,'p_papiery',-.10,-.04,8); s.d('p_dywan_braz_m',22.2,13.15,0); s.wisi('p_plakat_a','n',22.35,1.35); s.wisi('p_kalendarz','n',21.7,1.45) if 0 else None; s.wisi('p_wieszak_h','n',19.2,1.55); s.sc('p_lawka_h','n',19.2); swiatla(s,'p_plafon',((22.6,13.3),(19.0,12.4))); okna(s,'z')
laz('f7_laz_a','Łazienka',19,9.6,'szalwia','s',(('p','w',9.25),('w','w',10.10),('u','n',19.25),('r','s',19.30)))
laz('f7_laz_b','Łazienka',19,13.8,'piasek','p',(('p','w',13.58),('w','w',14.42),('u','n',19.25),('r','s',19.30)))
# ---------- kierowniczka zmiany ----------
s=A('f7_kierowniczka','Kierowniczka zmiany',20.9,6.2,dict(OL,f='s-parkiet',ob=35)); s.lic=lambda k:{'n':.3,'s':8.61,'w':17.9,'e':21.52}[k]; R=random.Random(73)
b=s.d('p_biurko_s',19.75,1.80,180) if 0 else s.d('p_biurko_s',19.30,1.95,0); s.d('p_fotel_b',19.34,1.12,184); s.d('p_krzeslo_g',19.30,2.85,2) if 0 else s.d('p_krzeslo_g',19.30,2.72,0); s.na(b,'p_telefon',-.60,-.02,10); s.na(b,'p_lampa_b',.66,.18,-30); s.na(b,'p_papiery',.02,-.12,4); s.na(b,'p_ksiega',.34,.0,175) if 0 else None
segr(s,s.sc('p_szafa_a','s',20.45),731,p=.7); segr(s,s.sc('p_szafa_a','s',19.45),732,p=.4); s.wisi('p_tablica_o','e',2.0,1.25); s.wisi('p_tablica_k' if 0 else 'p_kalendarz','e',3.4,1.45); s.sc('p_fotel2_g','w',7.35); s.wisi('p_plakat_b','e',4.75,1.30); s.sc('p_lawka_h','n',0) if 0 else None; s.L_=0; s.wisi('p_wieszak_h','s',18.4,1.55); s.sc('p_lawka_h','s',18.45); s.wisi('p_zegar_h','e',6.4,2.05); s.sc('p_kwiat','e',.70); swiatla(s,'p_plafon',((19.7,1.7),(20.8,4.4),(19.7,7.1))); okna(s,'z')
s=A('f7_kier_pokoj','Sypialnia kierowniczki',23,3,dict(PE,f='s-parkiet',w='s-tapeta-paski-z',ob=-145)); a=s.d('p_lozko1_j',23.24,.3+1.03,180) if 0 else s.sc('p_lozko1_j','n',23.05); s.sc('p_nocna_j','n',22.25); s.na(len(s.r['m'])-1,'p_lampa_b',.0,.0,10); s.sc('p_szafa_j','s',22.66); s.sc('p_komoda_j','s',24.02); s.na(len(s.r['m'])-1,'p_wazon',-.35,.0); s.na(len(s.r['m'])-1 if 0 else len(s.r['m'])-2,'p_radio',.25,.0); s.d('p_dywan_wino',23.35,4.10,90); f=s.d('p_fotel2_w',22.25,4.55,270+12); t=s.d('p_stolik_m',22.10,3.80,270); s.na(t,'p_filizanka',.0,.0,30); b=s.sc('p_biurko_j','e',4.65); s.d('p_krzeslo_g',23.83,4.68,268); s.na(b,'p_papiery',-.10,-.04,8); s.wisi('p_plakat_d','w',2.4,1.25); s.wisi('p_plakat_a','s',24.02,1.25); s.sc('p_kwiat','s',24.52) if 0 else None; swiatla(s,'p_zyrandol_s',((23.2,4.3),)); okna(s,'z')
laz('f7_laz_c','Łazienka',19,4.3,'blekit','n',(('p','w',4.35),('w','n',19.10),('u','s',19.40),('r','n',19.65)))
# ---------- świetlica: część wypoczynkowa (za przejściem jadalnia) ----------
SW_=dict(JES,f='s-linoleum-s',w='s-tynk-piasek',ob=-35)
s=A('f7_swietlica','Świetlica personelu',10.2,7.6,dict(SW_)); s.lic=lambda k:{'n':5.66,'s':9.15,'w':7.33,'e':11.12}[k]; R=random.Random(74); s.sc('p_sofa2_g','w',7.45); s.d('p_dywan_kilim',8.95,7.35,90); t=s.d('p_stolik_n',8.80,7.45,90); s.na(t,'p_gazeta_a',.05,.0,12); s.na(t,'p_popielnica',-.25,.05); s.d('p_fotel2_g',9.75,8.20,60) if 0 else s.sc('p_sofa2_g','s',8.55); s.sc('p_tv_o','e',7.45); s.wisi('p_zegar_h','e',9.9,2.05); s.sc('p_kwiat','e',5.98) if 0 else None; s.wisi('p_tablica_o','e',11.0,1.25); s.wisi('p_plakat_a','w',7.45,1.30); s.sc('p_kwiat','w',6.05); swiatla(s,'p_plafon',((9.2,7.4),(10.3,11.0)))
s=A('f7_szachy','Kącik przy oknie',9,3,dict(SW_)); R=random.Random(75); t=s.d('p_stol4_j',8.55,2.65,0); przy(s,t,'p_krzeslo_g',((0,-.68,180),(.68,0,90),(0,.68,0)),R); s.na(t,'p_karty_t',.0,.0,8); s.sc('p_regal_j','w',2.65) if 0 else s.sc('p_regal_j','w',1.05); s.sc('p_regal_j','w',4.45); s.R_('ksiazki',.55); [s.sc('p_fotel2_g','e',z) for z in (1.75,3.75)]; t=s.d('p_stolik_m',10.75,2.75,90); s.na(t,'p_radio',.0,.0,0); swiatla(s,'p_plafon',((9.2,2.8),)); okna(s,'z',False)
# ---------- jadalnia ----------
s=A('f7_jadalnia','Jadalnia personelu',14,3,dict(SW_)); R=random.Random(76)
for k,(x,z) in enumerate(((12.75,1.75),(14.60,1.75),(14.45,3.95))): t=s.d('p_stol4_j',x,z,0); przy(s,t,'p_krzeslo_l',[((0,-.68,180),(.68,0,90),(0,.68,0),(-.68,0,270))[i] for i in ((0,2,3),(0,1,2),(0,2,3,1))[k]],R,.04); s.na(t,('p_wazon','p_kubek','p_szkl')[k],.0,.05); s.na(t,('p_kubek','p_talerze','p_kubek')[k],-.22,-.15,40)
s.wisi('p_zegar_h','w',4.4,2.05); s.wisi('p_plakat_c','w',2.6,1.30); swiatla(s,'p_plafon',((13.5,2.8),)); okna(s,'z',False)
s=A('f7_aneks','Aneks kuchenny personelu',14,7.4,dict(SW_)); s.lic=lambda k:{'n':5.66,'s':9.15,'w':11.28,'e':15.7}[k]; R=random.Random(78)
b=s.sc('p_szafka_j','e',7.40); s.na(b,'p_termos' if 'p_termos' in WY else 'p_dzbanek',-.60,.0); s.na(b,'p_kubek',-.30,.05,20); s.na(b,'p_kubek',-.18,-.03,120); s.na(b,'p_talerze',.25,.0); s.sc('p_lodowka_b','s',15.30); z=s.sc('p_zlew','s',13.95,luz=.09); q_b=s.wisi('p_barek_j','e',7.40,1.35); [s.na(q_b,n_,u,-.09,20,y) for n_,u,y in (('p_kubek',-.8,.0725),('p_kubek',-.65,.0725),('p_talerze',-.2,.0725),('p_szkl',-.7,.4075),('p_szkl',-.55,.4075),('p_dzbanek',.2,.4075))]
s.wisi('p_plakat_d','w',7.6,1.30); s.sc('p_lawka_h','w',7.6); swiatla(s,'p_plafon',((13.5,7.4),(12.1,11.0)))
# ---------- umywalnie ----------
for id,n,x,w_,v,k in (('f7_umyw_m','Umywalnia męska',8.2,'blekit','n','w'),('f7_umyw_k','Umywalnia damska',14.3,'piasek','p','e')):
    s=laz(id,n,x,10.8,w_,v,()); [s.d('p_kabina_'+v,*((s.lic('w')+1.503,z,270) if k=='w' else (s.lic('e')-1.503,z,90))) for z in (11.24,12.065)] if 0 else None
    if k=='w': L=[(7.73+.0,)]; [ (s.sc('p_umywalka_'+v,'n',x_,luz=-.004),s.wisi('p_lustro','n',x_,1.30)) for x_ in (7.80,8.65)]; [(s.d('p_kabina_'+v,x_,12.5-1.503,180 if 0 else 0),s.d('p_wc_'+v,x_,12.5-.004-WY['p_wc_'+v][5],0)) for x_ in (7.33+.402,7.33+1.224)]
    else: [(s.sc('p_umywalka_'+v,'n',x_,luz=-.004),s.wisi('p_lustro','n',x_,1.30)) for x_ in (13.60,14.45,15.25)]; [(s.d('p_kabina_'+v,x_,12.5-1.503,0),s.d('p_wc_'+v,x_,12.5-.004-WY['p_wc_'+v][5],0)) for x_ in (13.45+.402,13.45+1.224)]
# ---------- szwalnia ----------
s=A('f7_szwalnia','Szwalnia i naprawa pościeli',4,4.8,dict(OL_('piasek'),f='s-linoleum-r',ob=35)); s.lic=lambda k:{'n':.3,'s':6.55,'w':.4,'e':5.12}[k]; R=random.Random(77)
for k,(x,q) in enumerate(((4.45,'a'),(6.10,'b'))): s.d('p_maszyna_'+q,x,.98,0); s.d('p_krzeslo_g',x+.03,1.72,(4,-6)[k])
t=s.d('p_stol_kr',2.55,3.55,0); s.na(t,'p_kroj',-.30,.0,4); s.na(t,'p_posciel_b',.62,.0,8); s.d('p_manekin',4.55,3.20,250) if 0 else s.d('p_manekin',1.15,1.05,200); d=s.d('p_deska_p',2.35,5.45,0); s.na(d,'p_zelazko',.52,.0,90,.8685)
for i,z in enumerate((2.35,3.85)):
    g=s.sc('p_regal_po','w',z,luz=.012)
    for y in PO_:
        u=-.46+R.uniform(-.02,.04)
        while u<.52:
            if R.random()<.78: n_=R.choice(['p_posciel_a','p_posciel_b','p_posciel_c','p_reczniki']); w=WY[n_][3]; s.na(g,n_,u if u-w>-.66 else -.66+w,.0,R.uniform(-3,3),y); u+=w+.24
            else: u+=.34
k=s.d('p_kosz_b',4.62,4.20,90); s.d('p_bielizna',4.62,4.20,90,.1905); s.wisi('p_kalendarz','s',2.6,1.45); s.wisi('p_zegar_h','s',1.8,2.05); s.na(len(s.r['m'])-1,'p_rolka',0,0) if 0 else None; swiatla(s,'p_plafon',((3.8,1.6),(2.6,4.6))); okna(s,'m',False)
# ---------- przedpokój, magazyny ----------
for q_z in s.r['S']:   # narożnik przy przedpokoju: ściany różnej grubości domykają się w jednym punkcie
    if s.r['id']=='f7_szwalnia' and q_z['s']=='s' and abs(q_z['a']-5.15)<.01: q_z['a']=5.125
    if s.r['id']=='f7_szwalnia' and q_z['s']=='e' and abs(q_z['a']-2.55)<.01: q_z['a']=2.525
s=A('f7_przedpokoj','Przedpokój magazynów',6,11,dict(OL_('piasek'),f='s-linoleum-r',ob=-35)); d=s.sc('p_stojak_za','e',4.10,luz=.05); w=s.sc('p_wozek_s','e',7.6); s.na(w,'p_posciel_b',-.18,.0,90,.6105); s.wisi('p_plakat_b','e',9.6,1.30); s.sc('p_lawka_h','e',9.6); s.wisi('p_gasnica','w',8.0,1.0); swiatla(s,'p_plafon',((6.2,4.4),(6.2,8.0),(6.2,11.4)))
s=A('f7_mag_mebli','Magazyn mebli pokojowych',3,11,dict(OL_('szalwia'),ob=-35)); [s.d('p_stos_k',x,12.10,r) for x,r in ((.75,0),(1.32,3))]; s.sc('p_materace','s',2.85); s.d('p_stoly_st',2.95,9.80,0); s.sc('p_nocna_j','n',4.10) ; s.d('p_nocna_j',4.10,9.78,0,.5005) if 0 else None; s.sc('p_nocna_j','n',4.62); s.d('p_lampa',.78,9.85,0) if 0 else None; swiatla(s,'p_plafon',((2.6,11.0),)); okna(s,'m',False)
s=A('f7_dywany','Magazyn dywanów',3,16,dict(OL_('niebieska'),ob=-35)); s.lic=lambda k:{'n':14.3,'s':17.32,'w':.4,'e':7.25}[k]; g=[s.sc('p_regal_dy','n',x) for x in (1.75,4.35)]
for i,L in enumerate(((('a',.463,-.08),('c',1.003,-.08),('b',1.543,-.07)),(('c',.463,-.08),('a',1.003,-.08)))): [s.na(g[i],'p_rulon_'+c,0,v,(0,180)[j%2],y+.02) for j,(c,y,v) in enumerate(L)]
s.d('p_rulon_a',2.3,16.95,0); s.d('p_rulon_c',5.4,16.92,180); s.d('p_wozek_t',6.6,15.1,0); swiatla(s,'p_plafon',((2.4,15.9),(6.0,16.4))); okna(s,'m',False)
s=A('f7_zaslony','Magazyn zasłon i pościeli',4,19,dict(OL_('niebieska'),ob=-35)); s.lic=lambda k:{'n':17.48,'s':22.48,'w':.4,'e':9.9}[k]; [s.d('p_stojak_za',x,z,r) for x,z,r in ((2.2,18.55,0),(4.6,18.55,180),(3.4,19.90,0))]; R=random.Random(79)
for i,x in enumerate((1.20,2.66,4.12,5.58)):
    g=s.sc('p_regal_po','s',x,luz=.012)
    for y in PO_:
        u=-.46+R.uniform(-.02,.04)
        while u<.52:
            if R.random()<(.8,.55,.75,.4)[i]: n_=R.choice(['p_posciel_a','p_posciel_b','p_posciel_c','p_reczniki']); w=WY[n_][3]; s.na(g,n_,u if u-w>-.66 else -.66+w,.0,R.uniform(-3,3),y); u+=w+.24
            else: u+=.34
s.sc('p_kufer','n',7.4) if 0 else None; swiatla(s,'p_plafon',((2.6,19.4),(7.6,18.9),(4.6,21.0))); okna(s,'m',False)
# ---------- hol ----------
s=hol(7,{**KOR,'f':'s-linoleum-r','w':'s-tynk','l':'s-olejna-piasek','lh':1.45,'lt':None,'drs':{}}); [s.sc('p_lawka_h','n',x) for x in (2.0,2.86)]; s.wisi('p_tablica_o','n',2.45,1.25); s.sc('p_wozek_s','n',7.2); s.na(len(s.r['m'])-1,'p_posciel_a',-.18,.0,90,.6105); s.sc('p_kosz_b','n',8.6); s.wisi('p_zegar_h','n',4.4,2.05); s.sc('p_kwiat','w',26.4)
s.L['n']=22.725; s.sc('p_lawka_h','n',13.4); s.wisi('p_plakat_a','n',13.4,1.30); s.sc('p_kwiat','n',14.6); s.L['w']=14.53; s.sc('p_wozek_s','w',29.6); s.wisi('p_plakat_c','w',28.4,1.30); s.L['w']=15.93; s.wisi('p_kalendarz','w',16.4,1.45); s.wisi('p_zegar_h','w',20.2,2.05); s.L['w']=15.9; s.wisi('p_plakat_d','w',4.0,1.30); s.wisi('p_plakat_b','w',9.2,1.30)
schody_(7)
zapisz_('Siódme piętro')
