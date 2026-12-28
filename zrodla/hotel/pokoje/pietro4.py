# CZWARTE PIĘTRO: warsztat kinowy, radiowęzeł, archiwum filmów, fonoteka, trzy różne sale narad, kabiny tłumaczy, pokój organizatora
exec(open('nag.py').read()); PI_='4'; TE=dict(OL_('szalwia'),dr='p-orzech',oram='p-orzech',f='s-linoleum-s')
PO_=(.1405,.5005,.8605,1.2205,1.5805); PL_=[.1005+i*.371 for i in range(5)]
def plyty(s,g,seed,co='pt',ile=.12):   # regał p_regal_pl: dwie kolumny pól; p płyty, t taśmy
    R=random.Random(seed)
    for y in PL_:
        for a,b in ((-.565,-.022),(.022,.565)):
            q=R.choice(co); L=['p_plyty_a','p_plyty_b','p_plyty_c'] if q=='p' else ['p_tasmy_a','p_tasmy_b']; u=a+R.uniform(0,.03)
            while True:
                n=R.choice(L); w=WY[n][3]-WY[n][0]
                if u+w>b: break
                if R.random()<ile: u+=.10; continue
                s.na(g,n,u-WY[n][0],-.004,0,y+.0002); u+=w+R.uniform(.004,.03)
# ---------- warsztat kinowy: projektory grają w kabinie na widowni, tu przewija się taśmy i stoi maszyna zapasowa ----------
s=A('f4_projekcja','Warsztat kinowy',12.1,11.9,dict(TE,ob=-35)); R=random.Random(41)
s.r['S'][0]['h']=[]; s.d('p_projektor',11.90,10.55); t=s.sc('p_stol_prz','s',8.70); s.na(t,'p_puszka_a',-.0,.10,0,.7805)
t=s.sc('p_stol_prz','s',10.25); s.na(t,'p_puszka_a',-.0,.10,0,.7805); s.d('p_krzeslo',10.28,11.42,178); w=s.sc('p_szafa_wz','s',11.62); s.wisi('p_kalendarz','s',12.8,1.45)
a=s.sc('p_regal_po','w',11.45,luz=.012); b=s.sc('p_regal_po','e',10.75,luz=.012)
for k,g in enumerate((a,b)): pelne(s,g,['p_puszka_a','p_puszka_b','p_puszka_c','p_puszka_b'],PO_[:4+k],-.64,.64,.0,411+k,przerwa=.25)
s.d('p_puszka_c',12.75,12.22,0); s.d('p_puszka_b',13.20,12.24,20); s.wisi('p_gasnica','s',15.3,1.0); s.wisi('p_telefon','n',13.2,1.1) if 0 else None; swiatla(s,'p_plafon',((9.9,11.2),(13.2,11.2)))
# ---------- radiowęzeł ----------
s=A('f4_radio','Radiowęzeł hotelu',7.4,16.4,dict(LAT,l='s-korek',lh=2.10,f='s-wykladzina-piasek',w='s-tynk',ob=-35)); R=random.Random(42)
c=s.d('p_konsola_r',5.10,16.62,0); s.d('p_fotel_b',5.06,15.72,184); s.na(c,'p_mikrofon_s',.70,-.30,180,.863) if 0 else None
for z in (15.10,15.90): s.sc('p_magnetofon','w',z)
s.sc('p_szafa_wz','w',16.85); s.sc('p_szafa_wz','w',17.52)
G=[s.sc('p_regal_pl','s',x) for x in (2.05,3.29,6.55,7.79)]; [plyty(s,g,421+i,('pt','p','ppt','t')[i],(.10,.05,.2,.12)[i]) for i,g in enumerate(G)]
b=s.sc('p_biurko_s','n',3.10); s.na(b,'p_gramofon',-.45,.02); s.na(b,'p_gramofon',.12,.02); s.na(b,'p_plyty_c',.62,.10,0) if 0 else s.na(b,'p_sluchawki',.60,-.12,20); s.d('p_fotel_b',3.10,15.62,-6)
t=s.d('p_stol4',7.70,16.05,0); s.na(t,'p_mikrofon_s',-.02,.16,0); s.na(t,'p_papiery',.02,-.16,5); s.na(t,'p_szkl',.28,.05); s.d('p_krzeslo_g',7.70,15.33,180)
s.wisi('p_zegar_h','s',4.92,2.45); s.wisi('p_tablica_o','n',5.60,2.20) if 0 else s.wisi('p_tablica_o','n',5.40,1.25); s.wisi('p_kalendarz','n',6.9,1.45); s.sc('p_kwiat','n',9.45); swiatla(s,'p_plafon',((2.6,16.2),(5.2,16.2),(7.9,16.2)))
# ---------- archiwum ----------
s=A('f4_archiwum','Archiwum filmów',7.4,20.6,dict(TE,**{'l':'s-olejna-niebieska'},ob=-35)); R=random.Random(43); C=['p_puszka_a','p_puszka_b','p_puszka_c','p_puszka_c','p_puszka_b']
for i,x in enumerate((1.20,2.66,4.12,6.20,7.66)): g=s.sc('p_regal_po','s',x,luz=.012); pelne(s,g,C,PO_,-.64,.64,.0,430+i,przerwa=(.1,.3,.15,.45,.2)[i])
for i,x in enumerate((1.20,2.66,4.12)): g=s.sc('p_regal_po','n',x,luz=.012); pelne(s,g,C if i else ['p_karton_a','p_karton_b','p_puszka_c'],PO_[:4 if not i else 5],-.64,.64,.0,440+i,przerwa=(.2,.12,.35)[i])
t=s.sc('p_stol_prz','n',6.55); s.na(t,'p_szpula',.02,-.05,0,.7805); s.d('p_krzeslo',6.50,19.62,-4); a=s.sc('p_szafa_a','n',8.20); segr(s,a,45,p=.7); d=s.d('p_wozek_t',3.0,20.55,90); s.na(d,'p_puszka_c',.0,-.18,0,.20) if 0 else None
s.wisi('p_gasnica','n',9.3,1.0); swiatla(s,'p_plafon',((2.4,20.5),(5.2,20.5),(8.0,20.5)))
# ---------- fonoteka ----------
s=A('f4_fonoteka','Fonoteka',4.2,5.6,dict(JES,f='s-parkiet',w='s-tynk',su='s-boazeria-sosna',ob=35)); R=random.Random(44)
for i,z in enumerate((1.05,2.29,3.53,5.75,6.99,8.23)): plyty(s,s.sc('p_regal_pl','w',z),450+i,('p','pt','p','ppt','p','t')[i],(.05,.12,.2,.08,.15,.1)[i])
for i,z in enumerate((1.70,2.90,4.10)):
    o=s.sc('p_odsluch','e',z); s.na(o,'p_gramofon',-.14,.08,0,.7605); s.na(o,'p_sluchawki',.26,-.10,(10,-30,60)[i],.7605); s.d('p_krzeslo_g',6.02+(.0,.10,-.03)[i],z,270+(4,-14,2)[i])
b=s.d('p_biurko_j',3.60,8.05,180); s.d('p_krzeslo_g',3.62,8.72,3); s.na(b,'p_pudelko_c',-.33,.05,3); s.na(b,'p_papiery',.15,-.04,5); s.na(b,'p_lampa_b',.40,.05,150) if 0 else None; s.sc('p_katalog','s',2.40)
s.d('p_dywan_schodki',3.25,3.10,90); [s.d('p_fotel',x,z,r) for x,z,r in ((2.60,2.35,200),(2.70,3.95,-20))] if 0 else [s.d('p_fotel2_a',x,z,r) for x,z,r in ((3.25,2.25,180),(3.25,3.95,0))]; t=s.d('p_stolik_m',3.25,3.10,0); s.na(t,'p_plyty_c' if 0 else 'p_gazeta_b',.0,.02,10)
s.sc('p_radiola','e',5.70); s.wisi('p_plakat_a','e',5.70,1.35); s.wisi('p_plakat_d','e',7.4,1.30); s.sc('p_kwiat','e',7.4); s.wisi('p_zegar_h','s',4.2,2.05); swiatla(s,'p_kula',((3.25,3.10),(3.6,6.4))); swiatla(s,'p_plafon',((5.6,7.4),)); okna(s,'z')
# ---------- sala narad: duży stół ----------
s=A('f4_narady_a','Sala narad: duży stół',19.2,11.6,dict(MAH,f='s-wykladzina-granat',w='s-tynk',su='s-tynk',ob=-145)); R=random.Random(45); X,Z=21.55,11.72; t=s.d('p_stol_n',X,Z,90)
for i in range(4): [s.d('p_krzeslo_g',X+sg*(.96+R.uniform(0,.05)),Z-1.20+i*.80,(90 if sg>0 else 270)+R.uniform(-6,6)) for sg in (-1,1)]
s.d('p_krzeslo_g',X,Z-2.05,178); s.d('p_krzeslo_g',X+.02,Z+2.06,4)
for u,v,r in ((-1.2,-.28,0),(-.4,-.28,5),(.4,-.28,-4),(1.2,-.28,0),(-1.2,.28,180),(-.4,.28,176),(1.2,.28,184)): s.na(t,R.choice(['p_teczka','p_papiery','p_teczka']),u,v,r)
s.na(t,'p_karafka',.0,.0); [s.na(t,'p_szkl',u,v) for u,v in ((-.12,.06),(.12,-.05),(.80,.05),(-.80,-.04))]; s.na(t,'p_popielnica',.45,.06)
s.wisi('p_mapa','s',21.55,1.30); s.wisi('p_plakat_c','n',20.0,1.30); k=s.sc('p_komoda_h','n',22.4); s.na(k,'p_karafka',.30,.0); s.na(k,'p_wazon',-.35,.0); s.wisi('p_zegar_h','n',23.9,2.05); s.sc('p_kwiat','s',24.4); s.sc('p_kwiat','n',18.35); swiatla(s,'p_zyrandol_s',((21.55,10.7),(21.55,12.8))); okna(s,'z')
# ---------- sala narad: podkowa z rzutnikiem ----------
s=A('f4_narady_b','Sala narad: podkowa',19.2,17.6,dict(LAT,l='s-panele-mahon',lh=2.10,c='p-mahon',lt='p-mahon',oram='p-mahon',dr='p-mahon',f='s-parkiet',w='s-tynk',ob=-35)); R=random.Random(46); xs=(20.95,22.55)
S1=[s.d('p_stol_kw',x,16.22,0) for x in xs]; S2=[s.d('p_stol_kw',20.511,z,90) for z in (17.384,18.986)]; S3=[s.d('p_stol_kw',22.989,z,270) for z in (17.384,18.986)]
for t in S1+S2+S3: przy(s,t,'p_krzeslo_l',((-.40,-.60,180),(.40,-.60,180)),R); s.na(t,'p_papiery',-.40,-.10,R.uniform(-8,8)); s.na(t,'p_teczka' if R.random()<.6 else 'p_dlugopis',.40,-.10,R.uniform(-8,8))
s.na(S1[0],'p_karafka',.70,.10); s.na(S1[1],'p_szkl',-.68,.05); s.na(S2[0],'p_szkl',.0,.10); s.na(S3[1],'p_szkl',.0,.10)
s.sc('p_ekran_s','s',21.75,1.45,luz=.036); t=s.d('p_stolik_tv',21.75,18.10,180); s.na(t,'p_rzutnik',.0,.0,180); s.sc('p_kwiat','n',18.35); s.sc('p_kwiat','s',18.35); s.wisi('p_wieszak_h','w',16.2,1.55); s.wisi('p_zegar_h','w',18.3,2.4); swiatla(s,'p_plafon',((20.0,16.4),(23.3,16.4),(20.0,19.4),(23.3,19.4))); okna(s,'z')
# ---------- sala narad: z tłumaczeniem ----------
s=A('f4_narady_c','Sala narad z tłumaczeniem',19.2,24,dict(MAH,f='s-wykladzina-zielen',lt='p-orzech',c='p-orzech',oram='p-orzech',dr='p-orzech',w='s-tynk',ob=-35)); R=random.Random(47); s.L=0
t=s.d('p_stol_pz',21.75,22.42,180); [s.d('p_krzeslo_g',20.65+i*.74,21.72,180+(3,-5,4,0)[i]) for i in range(4)]; [s.na(t,'p_mikrofon_s',u,-.02,180) for u in (-.75,.75)]; s.na(t,'p_karafka',.0,.05); s.na(t,'p_szkl',.18,.02); s.na(t,'p_papiery',-.35,.12,184); s.na(t,'p_teczka',1.15,.05,180)
for j,z in enumerate((24.15,25.75)):
    for i,x in enumerate((20.52,22.13,23.74)):
        q=s.d('p_stol_kw',x,z,180); przy(s,q,'p_krzeslo_l',((-.40,-.60,180),(.40,-.60,180)) if (i,j)!=(2,1) else ((.40,-.60,180),),R,.03); s.na(q,'p_sluchawki',-.42,.02,R.uniform(-30,30)); s.na(q,'p_sluchawki',.38,.02,R.uniform(-30,30)) if (i+j)%2 else s.na(q,'p_papiery',.38,-.05,R.uniform(-8,8))
s.sc('p_kwiat','n',18.35); s.wisi('p_plakat_b','n',19.6,1.30); s.wisi('p_wieszak_h','w',23.2,1.55); s.wisi('p_zegar_h','n',23.9,2.05); swiatla(s,'p_plafon',((19.6,22.6),(23.2,22.6),(19.6,25.4),(23.2,25.4))); okna(s,'z')
# ---------- kabiny tłumaczy ----------
s=A('f4_tlumacze','Kabiny tłumaczy',19,30.4,dict(JES,l='s-korek',lh=1.05,f='s-wykladzina-piasek',w='s-tynk',ob=145)); R=random.Random(48)
for k,x in enumerate((20.0,22.1)):
    q=s.sc('p_kabina_tl','n',x,luz=.075); [s.d('p_krzeslo_g',x+u,28.22+(.03,-.02)[k],R.uniform(-8,8)) for u in ((-.34,.34) if k==0 else (-.30,.40))]; s.na(q,'p_sluchawki',-.45,-.10,170,.7605); s.na(q,'p_mikrofon_s',.45,.10,0,.7605); s.na(q,'p_papiery',.18,-.14,4,.7605); (k and s.na(q,'p_szkl',-.62,.12,0,.7605))
g=[s.sc('p_regal_j','s',x) for x in (18.52,19.53)]; s.R_('ksiazki',.7); s.sc('p_magnetofon','w',31.9); s.sc('p_szafa_wz','w',31.15); f=s.sc('p_sofa2_g','s',21.15); t=s.d('p_stolik_n',21.15,31.95); s.na(t,'p_filizanka',-.15,.05,20); s.na(t,'p_termos' if 'p_termos' in WY else 'p_szkl',.15,.0)
b=s.d('p_biurko_j',23.75,30.05,90) if 0 else s.sc('p_biurko_j','e',30.10); s.na(b,'p_maszyna',-.12,-.02,0); s.na(b,'p_papiery',.36,-.05,6); s.d('p_krzeslo_g',23.78,30.12,266); s.wisi('p_kalendarz','w',30.2,1.45); s.sc('p_kwiat','s',24.4); swiatla(s,'p_plafon',((20.0,29.6),(22.8,29.6),(20.6,32.0))); okna(s,'z')
# ---------- pokój organizatora ----------
s=A('f4_organizator','Pokój organizatora',21.6,5.4,dict(LAT,f='s-jodelka',w='s-tapeta-paski-z',ob=-145)); R=random.Random(49); b=s.d('p_biurko_s',22.80,2.20,270); s.d('p_fotel_b',23.68,2.24,92); s.d('p_krzeslo_g',21.95,1.75,262); s.d('p_krzeslo_g',21.95,2.62,276); s.na(b,'p_telefon',-.58,.05,10); s.na(b,'p_lampa_b',.66,.18,30); s.na(b,'p_papiery',.0,-.12,-5); s.na(b,'p_teczka',.36,-.05,12); s.na(b,'p_segr_b',-.20,.24,0) if 0 else None
for i,x in enumerate((19.20,20.20,21.20)): segr(s,s.sc('p_szafa_a','s',x),490+i,p=(.8,.45,.65)[i])
t=s.d('p_stol4',20.10,3.05,0) if 0 else s.d('p_stol4',23.05,6.35,0); przy(s,t,'p_krzeslo_g',((0,-.66,180),(0,.66,0),(-.66,0,270)),R); s.na(t,'p_teczka',.05,-.10,8); s.na(t,'p_dlugopis',-.18,-.15,20); s.na(t,'p_kubek',.25,.20)
s.wisi('p_mapa','w',2.40,1.25); s.sc('p_sofa2_g','w',3.95) if 0 else s.sc('p_sofa2_g','w',2.40); t=s.d('p_stolik_n',19.35,2.40,90); s.na(t,'p_gazeta_a',.0,.0,10); s.wisi('p_tablica_o','w',4.55,1.25); s.wisi('p_zegar_h','s',22.2,2.05); s.sc('p_kwiat','s',24.4); s.sc('p_kwiat','n',24.4); s.wisi('p_wieszak_h','w',7.55,1.55); swiatla(s,'p_plafon',((20.2,2.6),(22.9,2.6),(21.4,6.4))); okna(s,'z')
# ---------- hol ----------
s=hol(4); [s.sc('p_lawka_h','n',x) for x in (2.0,2.86)]; s.wisi('p_mapa','n',2.45,1.20); s.sc('p_kwietnik','n',4.4); s.sc('p_fotel2_g','n',6.7); s.sc('p_fotel2_g','n',8.4); t=s.d('p_stolik_n',7.55,23.30,90); s.na(t,'p_papiery',.0,.0,5); s.wisi('p_plakat_a','n',7.55,1.30); s.sc('p_kwiat','w',26.4); s.sc('p_sofa2_g','s',6.9)
s.L['n']=22.725; gaz_drut(s,s.sc('p_gazetnik','n',12.4),random.Random(95)); s.sc('p_sofa2_g','n',13.9); s.wisi('p_plakat_d','n',13.9,1.30); s.L['w']=14.53; s.sc('p_fotel2_g','w',28.2); s.sc('p_fotel2_g','w',30.2); s.d('p_stolik_n',15.00,29.2,90); s.wisi('p_zegar_h','w',29.2,2.05)
s.L['w']=15.93; [s.wisi('p_plakat_'+c,'w',z,1.30) for c,z in (('b',16.0),('c',21.0))]; s.wisi('p_zegar_h','w',18.5,2.05); s.L['w']=15.9; s.wisi('p_plakat_a','w',9.2,1.30); s.wisi('p_plakat_c','w',3.0,1.30); s.L['n']=12.7; s.wisi('p_plakat_d','n',5.2,1.30); s.sc('p_kwiat','n',8.4); s.wisi('p_plakat_b','n',10.6,1.30); s.L['w']=10.1; s.wisi('p_na_antenie','w',16.08,2.42)
schody_(4)
przeds(4,'a'); toal(4,'piasek','p')
zapisz_('Czwarte piętro')
