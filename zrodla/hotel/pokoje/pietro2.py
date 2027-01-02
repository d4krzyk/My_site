# DRUGIE PIĘTRO: kino, flipery, automaty i piłkarzyki, kręgielnia, bufet kina z kuchenką
exec(open('nag.py').read()); PI_='2'
# ---------- kino: sześć stopni z rzędami po obu stronach przejścia, ekran na ścianie od strony widza kamery ----------
KINO=dict(l=None,lt=None,f='s-wykladzina-granat',w='s-tynk-granat',su='s-tynk-granat',c='p-mahon',oram='p-mahon',dr='p-mahon')
s=A('f2_kino','Kino',14.9,1.9,dict(KINO,h=6.9,ob=-20)); R=random.Random(21); s.d('p_ekran_k',11.515,s.lic('n')+.135,180)
H_=(.6,1.1,1.6,2.1,2.6,3.1); Z_=[4.675+1.15*i for i in range(6)]
for h,z in zip(H_,Z_): s.d(f'p_stopien_{round(h*10)}',11.515,z)
s.d('p_podest_k',11.515,11.735); s.d('p_schodki_k6',11.515,3.80); [s.d('p_schodki_k',11.515,z+.275,0,h) for h,z in zip(H_,Z_)]
KTORE={0:'01',1:'20',2:'00',3:'10',4:'02',5:'00'}   # w kilku rzędach ktoś zostawił opuszczone siedzenia
for i,(h,z) in enumerate(zip(H_,Z_)):
    for x,q in ((9.16,KTORE[i][0]),(13.87,KTORE[i][1])): s.d('p_fotele_k'+('' if q=='0' else q),x,z+.175,0,h)
for i in (0,2,4): [s.wisi('p_kinkiet',k,Z_[i],H_[i]+1.75) for k in 'we']
# kabina projekcyjna na najwyższym podeście, na lewo od górnych drzwi: dwa projektory celują nad głowami w ekran, wejście od strony drzwi
s.d('p_kabina_k',8.835,11.10,0,3.6); [s.d('p_projektor',x,11.70,0,3.6) for x in (8.20,9.42)]; s.d('p_puszka_c',7.62,12.22,0,3.6); s.d('p_puszka_a',7.62,11.42,0,3.6)
s.wisi('p_gasnica','e',3.30,1.0); s.d('p_plafon',9.4,3.0,0,6.9); s.d('p_plafon',13.6,3.0,0,6.9)
# ---------- flipery ----------
s=A('f2_flipery','Salon gier: flipery',6.4,18.4,dict(OR_:=dict(LAT,f='s-parkiet',w='s-tynk-ceglasty',su='s-boazeria-ciemna'),ob=-35)); R=random.Random(22)
for i,(x,q) in enumerate(((1.05,'a'),(2.10,'b'),(3.15,'c'),(4.72,'b'),(5.77,'a'),(6.82,'c'))): s.sc('p_fliper_'+q,'s',x)
for z,q in ((16.05,'c'),(17.10,'a')): s.sc('p_fliper_'+q,'w',z)
s.sc('p_szafa_gr','n',4.60); s.d('p_film_a',0,0) if 0 else None
s.d('p_dywan_kola',4.85,16.75,0); T=[s.d('p_stolik_b',3.55,16.75,0),s.d('p_stolik_b',6.15,16.65,15)]
for t,M in ((0,((0,-.62,180),(.58,.22,60))),(1,((0,-.62,178),(-.60,.10,-85),(.52,.36,35)))): przy(s,T[t],'p_puf_w',M,R)
s.na(T[0],'p_szkl',.06,.04); s.na(T[0],'p_zeton',-.12,-.02,30); s.na(T[1],'p_szkl',-.10,.06); s.na(T[1],'p_szkl',.12,-.05); s.na(T[1],'p_popielnica',.02,.15)
l=[s.d('p_lada',x,15.02,180) for x in (7.45,8.65)]; b=s.d('p_hoker',8.20,14.62,0) if 0 else None   # rozmieniarnia żetonów: lada, za nią taboret przy ścianie
s.na(l[0],'p_kasa',.10,.02); s.na(l[1],'p_zeton',-.20,-.10,15); s.na(l[1],'p_zeton',-.05,-.02,70); s.na(l[1],'p_telefon',.32,.10,10)
s.wisi('p_plakat_a','w',14.95,1.30); s.wisi('p_plakat_d','n',2.10,1.30); s.wisi('p_plakat_b','n',6.05,1.30); s.wisi('p_zegar_h','n',8.05,2.10); s.wisi('p_plakat_c','s',3.92,1.35); s.sc('p_kwiat','s',9.35); s.sc('p_kwiat','n',.85)
swiatla(s,'p_kula',((3.55,16.75),(6.15,16.65))); swiatla(s,'p_plafon',((2.4,20.0),(6.8,20.0),(8.1,15.6)))
# ---------- automaty i piłkarzyki ----------
s=A('f2_automaty','Automaty i piłkarzyki',4.2,5.6,dict(LAT,f='s-linoleum-s',w='s-tynk-niebieski',ob=35)); R=random.Random(23)
for z,q in ((1.10,'b'),(2.00,'a'),(2.90,'c'),(5.60,'a'),(6.50,'b'),(7.40,'c')): s.sc('p_automat_'+q,'w',z)
for z,q in ((1.60,'a'),(2.50,'c')): s.sc('p_automat_'+q,'e',z)
s.d('p_pilkarzyki',3.85,3.10,90); s.d('p_pilkarzyki',3.85,6.40,90)
for z in (4.35,5.25): s.sc('p_lawka_h','e',z)
s.wisi('p_plakat_c','e',4.80,1.25); s.wisi('p_plakat_a','w',4.25,1.25); s.wisi('p_tablica_w','s',2.2,1.45); s.sc('p_kwiat','s',.90); s.sc('p_kosz_h','s',4.55) if 'p_kosz_h' in WY else None
swiatla(s,'p_kula',((3.85,3.10),(3.85,6.40))); okna(s,'r',False)
# ---------- kręgielnia ----------
s=A('f2_kregle','Kręgielnia',19.8,29.4,dict(LAT,f='s-jodelka',w='s-tynk-piasek',su='s-boazeria-ciemna',ob=-20)); R=random.Random(24); X=(21.55,22.71,23.87)
for i,x in enumerate(X):
    s.d('p_maszyna_kr',x,9.445,180); s.d('p_tor',x,19.41); s.d('p_kregle',x,9.62,0,.1205)
    b=s.d('p_stol_pkt',x-.10,29.55,180); s.na(b,'p_karta_w',.0,-.02,0,.846)
s.d('p_podajnik',20.72,26.9,180)
i=s.r['m'].__len__()-1; [s.na(i,'p_kula_'+c,.0,v,0,.41) for c,v in (('a',-.52),('c',-.30))]
g=s.sc('p_regal_kul','w',26.30,luz=.075)
for y,v,L in ((.245,-.080,'abc_a'),(.595,.030,'c_ba'),(.945,.130,'b_c')):
    for j,c in enumerate(L):
        if c!='_': s.na(g,'p_kula_'+c,-.44+j*.225,v,0,y)
# siedzenia graczy: kanapy przy ścianie patrzą na tory, przed każdą stolik; pod oknem grzejnik
for x in (22.10,24.02): s.sc('p_sofa2_w','s',x,luz=.17)
for k,x in enumerate((21.45,24.02)): t=s.d('p_stolik_n',x,31.95,0); s.na(t,'p_szkl',-.20,.05); s.na(t,('p_popielnica','p_but2')[k],.18,-.04)
# wypożyczalnia butów: lada, za nią regały
l=[s.d('p_lada',x,31.62) for x in (18.55,19.75)]; s.na(l[0],'p_kasa',-.05,.0,180); s.na(l[1],'p_but_ka',.12,-.05,160); s.na(l[1],'p_ksiega',-.30,.02,175) 
for j,x in enumerate((18.68,20.16)):
    a=s.sc('p_regal_but','s',x,luz=.075)
    for r in range(5):
        for c in range(3):
            if R.random()<(.75,.6)[j]: s.na(a,'p_but_k'+R.choice('ab'),-.475+c*.475,-.02,R.uniform(-4,4),.0885+r*.281)
s.wisi('p_plakat_b','w',24.6,1.35); s.wisi('p_plakat_d','w',21.0,1.35); s.wisi('p_plakat_a','w',17.4,1.35); s.wisi('p_plakat_c','w',13.8,1.35); s.wisi('p_zegar_h','w',31.0,2.3); s.wisi('p_gasnica','w',27.30,1.0) if 0 else None
[s.sc('p_lawka_h','w',z) for z in (22.35,23.25)]; s.sc('p_kwiat','w',19.2); s.sc('p_kwiat','w',15.6)
swiatla(s,'p_plafon',tuple((x,z) for x in (19.6,22.7) for z in (11.5,15.5,19.5,23.5))); swiatla(s,'p_kula',((21.45,31.6),(24.0,31.6),(19.2,31.4),(19.2,28.8))); okna(s,'r',False)
for m in list(s.r['m']):   # przy torach nie ma miejsca na grzejniki, a ustawiarka zasłania pierwsze okno
    if m[0]=='p_kaloryfer' and m[3]<28.8: s.r['m'].remove(m)
# ---------- bufet kina ----------
s=A('f2_bufet','Bufet kina',20.8,3.4,dict(JES,f='s-lastryko-plyty',w='s-tynk',ob=35)); R=random.Random(25)
l=[s.d('p_lada_j',20.14,z,90) for z in (1.55,2.75)]; w=s.d('p_witryna',20.14,3.97,90); b=s.sc('p_szafka_j','e',1.62); c=s.sc('p_lodowka_b','e',5.45); m=s.wisi('p_barek_j','e',1.62,1.30); barek(s,m,251,.7)
s.na(w,'p_ciasto_a',-.36,-.03,0,.7605); s.na(w,'p_ciasto_b',.30,.0,40,.7605); s.na(w,'p_paczki',-.05,.05,0,1.0505); s.na(l[1],'p_kasa',.12,-.012,180); s.na(l[0],'p_patera',.20,.0); s.na(l[0],'p_szkl',-.20,-.06); s.na(b,'p_ekspres',-.40,.0,0); s.na(b,'p_filizanka',.12,-.05,20); s.na(b,'p_filizanka',.26,.04,80); s.na(b,'p_tacka' if 'p_tacka' in WY else 'p_szkl',.60,.0)
for z,a in ((1.30,0),(3.15,10)):
    t=s.d('p_stolik_b',18.62,z,a); przy(s,t,'p_puf_m',((0,-.62,180),(0,.62,0)) if a==0 else ((-.02,-.62,180),(.02,.62,0)),R); s.na(t,'p_filizanka',.10,-.08,30); (a and s.na(t,'p_patera',-.08,.06))
s.wisi('p_film_c','w',2.20,1.20); s.wisi('p_film_a','w',4.10,1.20); s.wisi('p_cennik','s',19.5,1.35) if 'p_cennik' in WY else None; s.sc('p_kosz_h','s',20.6) if 'p_kosz_h' in WY else None
swiatla(s,'p_kula',((18.7,2.2),(18.7,5.4))); swiatla(s,'p_plafon',((20.7,2.4),)); okna(s,'r',False)
# ---------- kuchenka gazowa ----------
KU=dict(l='s-glazura-biala',lh=2.1,lt=None,c=None,f='s-gres-ceglasty',w='s-tynk',dr='s-olejna-biala',oram='s-olejna-biala')
s=A('f2_kuchenka','Kuchenka bufetu',23.4,5,dict(KU,ob=-35)); k=s.sc('p_kuchnia','w',2.45,luz=.02); s.sc('p_okap','w',2.45,2.02,.004); s.na(k,'p_garnek_b',-.55,.05); s.na(k,'p_garnek',.10,-.05,25); s.na(k,'p_garnek',.55,.08,80)
z=s.sc('p_zlew','e',2.55,luz=.02); t=s.sc('p_stol_r','e',4.65,luz=.03); s.na(t,'p_deska',-.30,.0,4,.8755) if 'p_deska' in WY else None; s.na(t,'p_miska',.25,.0,0,.8755); a=s.sc('p_regal_po','w',4.55,luz=.012); pelne(s,a,['p_garnek','p_garnek_b','p_miska','p_karton_b','p_pudelko_a','p_talerze'],(.1405,.5005,.8605,1.2205),-.62,.62,.0,252)
c=s.sc('p_lodowka','n',22.10,luz=.02); s.sc('p_lodowka_b','n',22.80,luz=.02); s.d('p_skrzynka',24.40,.62,90); s.d('p_skrzynka',24.40,.62,92,.283); s.wisi('p_gasnica','s',23.95,1.0); s.sc('p_kosz_k','s',22.1) if 'p_kosz_k' in WY else None; swiatla(s,'p_plafon',((23.2,2.4),(23.2,5.2))); okna(s,'m',False)
# ---------- korytarzyk za bufetem ----------
s=A('f2_zaplecze','Zaplecze bufetu',20,7.8,{**OL_('piasek'),'ob':-35}); [s.d('p_skrzynka',x,8.33,0,y) for x,y in ((21.0,0),(21.0,.283),(21.56,0))]; s.d('p_karton_a',24.45,7.30,0); s.d('p_karton_a',24.45,7.70,3); s.d('p_karton_b',24.42,7.31,4,.3035); s.wisi('p_gasnica','n',21.4,1.0); swiatla(s,'p_plafon',((20.2,7.8),(23.4,7.8)))
# ---------- hol ----------
s=hol(2); s.sc('p_sofa2_g','n',2.60); t=s.d('p_stolik_n',2.60,24.05,0); s.na(t,'p_gazeta_b',.10,.0,12); s.wisi('p_panorama','n',2.60,1.45); s.sc('p_sofa2_g','n',7.4); s.wisi('p_film_b','n',6.20,1.25); s.wisi('p_film_d','n',8.60,1.25); s.sc('p_kwiat','w',26.4); s.sc('p_kwietnik','s',6.95)
s.L['n']=22.725; s.sc('p_lawka_h','n',13.0); s.sc('p_lawka_h','n',13.86); s.wisi('p_film_a','n',12.2,1.25); s.wisi('p_film_c','n',14.75,1.25); s.L['w']=14.53; a=s.sc('p_fotel2_g','w',28.15); s.sc('p_fotel2_g','w',30.35); t=s.d('p_stolik_n',15.05,29.25,90); s.na(t,'p_popielnica',.0,.0); s.wisi('p_zegar_h','w',29.25,2.05)
s.L['w']=15.93; [s.wisi('p_film_'+c,'w',z,1.25) for c,z in (('d',15.6),('b',18.4),('a',21.2))]; s.wisi('p_plakat_a','e',13.0,1.30); s.L['n']=12.7; s.wisi('p_plakat_d','n',5.2,1.25); s.sc('p_kwiat','n',9.0); s.L['w']=10.1; s.wisi('p_film_c','w',15.4,1.25)
schody_(2)
przeds(2,'c'); toal(2,'blekit','n')
zapisz_('Drugie piętro')
