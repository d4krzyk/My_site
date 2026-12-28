# SZÓSTE PIĘTRO: wypożyczalnia, ciemnia, sala gimnastyki, świetlica dla dzieci, klub szachowy, pracownia plastyczna, czytelnia prasy
exec(open('nag.py').read()); PI_='6'; PO_=(.1405,.5005,.8605,1.2205,1.5805)
# ---------- wypożyczalnia ----------
s=A('f6_wypoz','Wypożyczalnia sprzętu',7.8,15.6,dict(LAT,f='s-linoleum-r',w='s-tynk',ob=-35)); R=random.Random(61)
l=[s.d('p_lada',7.55,z,270) for z in (15.00,16.20)]; s.na(l[0],'p_kasa',.10,.0,180); s.na(l[1],'p_ksiega',.15,.0,175); s.na(l[1],'p_dlugopis',-.15,-.05,40); s.d('p_krzeslo',6.80,15.45,270) if 0 else None
for x,L in ((1.55,('a','b','','a','b')),(3.55,('b','','a','a',''))):
    n=s.sc('p_stojak_n','s',x); [s.na(n,'p_narty_'+c,u,-.012,0,.0805) for c,u in zip(L,(-.64,-.32,0,.32,.64)) if c]
n=s.sc('p_stojak_n','w',15.75); [s.na(n,'p_narty_'+c,u,-.012,0,.0805) for c,u in (('b',-.64),('a',.0),('b',.32))]; s.sc('p_regal_but','n',1.75,luz=.075); s.sc('p_lawka_h','n',3.2)
G=[s.sc('p_regal_but','s',x,luz=.075) for x in (5.45,)]; 
for r in range(5):
    for c in range(3):
        if R.random()<.7: s.na(G[0],'p_but_k'+R.choice('ab'),-.475+c*.475,-.02,R.uniform(-4,4),.0885+r*.281)
g=s.sc('p_regal_po','n',4.85,luz=.075); [s.na(g,'p_pilka_l',u,.0,u*200,.1405) for u in (-.4,-.05,.3)]; s.na(g,'p_rakiety',-.35,.0,90,.5005); s.na(g,'p_rakiety',.30,.0,90,.5005); s.na(g,'p_karton_a',-.30,.0,3,.8605); s.na(g,'p_karton_b',.20,.0,-4,.8605); s.na(g,'p_paletka',-.1,.0,20,1.2205); s.na(g,'p_paletka',.25,.0,70,1.2205)
s.wisi('p_plakat_a','n',8.6,1.30); s.wisi('p_cennik','s',7.0,1.45) if 'p_cennik' in WY else None; s.sc('p_lawka_h','s',9.0); s.sc('p_kwiat','n',9.5); swiatla(s,'p_plafon',((2.4,16.4),(5.6,16.4),(8.7,16.2)))
# ---------- ciemnia ----------
s=A('f6_ciemnia','Ciemnia fotograficzna',5,20.4,dict(l='s-olejna-szalwia',lh=1.45,lt=None,c='listwa',f='s-linoleum-s',w='s-tynk-ceglasty',dr='p-orzech',oram='p-orzech',ob=-35)); R=random.Random(62)
s.d('p_zaslona_c',8.35,19.49,90,2.32)   # śluza: za drzwiami ciemna zasłona, żeby otwarte drzwi nie prześwietliły odbitek
a=s.sc('p_stol_c','n',1.45); b=s.sc('p_stol4_j','n',3.45); c=s.sc('p_szafka_j','n',5.55); s.na(a,'p_powieksz',-.38,.06); s.na(a,'p_powieksz',.36,.06); s.na(b,'p_powieksz',-.08,.04); s.na(b,'p_pudelko_c',.33,-.10,5); s.na(c,'p_suszarka_f',-.40,.0); s.na(c,'p_pudelko_a',.25,.03,8); s.na(c,'p_pudelko_b',.60,.02,-6)
for x in (1.10,3.30): s.d('p_taboret_f',x,19.72,0)
k=s.sc('p_koryto','s',2.10,luz=.03); s.na(k,'p_kuweta_a',-.75,.0,90,.7605); s.na(k,'p_kuweta_b',-.32,.0,90,.7605); s.na(k,'p_kuweta_a',.12,.0,90,.7605); s.wisi('p_sznur_z','s',2.10,1.95); 0
g=s.sc('p_szafka_lek' if 0 else 'p_regal_po','s',5.35,luz=.012); [s.na(g,'p_butelka_l',-.55+i*.13+R.uniform(0,.03),.0,i*30,y) for y,n in ((.8605,6),(1.2205,3)) for i in range(n)]; s.na(g,'p_karton_a',.35,.0,3,.1405); s.na(g,'p_karton_b',-.30,.0,-3,.1405); s.na(g,'p_kuweta_b',-.25,.0,0,.5005); s.na(g,'p_kuweta_a',-.25,.0,0,.5575); s.na(g,'p_pudelko_a',.35,.0,8,.5005); s.na(g,'p_pudelko_b',.40,.0,-5,1.2205)
s.wisi('p_lampa_cz','n',4.45,1.95); s.wisi('p_lampa_cz','w',20.4,1.95); s.wisi('p_zegar_h','n',2.40,2.0); s.d('p_wiadro',7.0,22.0,20); s.wisi('p_wieszak_h','n',9.2,1.55); swiatla(s,'p_plafonik' if 'p_plafonik' in WY else 'p_plafon',((3.2,20.4),(6.6,20.4),(9.1,20.4)))
# ---------- gimnastyka ----------
SP=dict(l='s-olejna-szalwia',lh=1.45,lt=None,c='p-jesion',oram='p-jesion',dr='d-jesion',w='s-tynk')
s=A('f6_gimnastyka','Sala gimnastyki',4.2,5.6,dict(SP,f='s-parkiet',ob=35)); R=random.Random(63); s.wisi('p_lustro_s','w',2.75,.0); s.wisi('p_lustro_s','w',6.55,.0); s.d('p_porecz_b',1.15,3.00,90); s.d('p_porecz_b',1.15,6.75,90)
for i in range(3): [s.d('p_mata_g',x,2.05+i*1.75,90 if 0 else 0) for x in (3.15,5.35)]
s.sc('p_pianino','s',2.75); s.d('p_taboret_f',2.75,8.42,0); s.d('p_pilka_l',6.70,8.90,0) if 0 else None; s.sc('p_stos_mat','e',8.05) if 0 else s.sc('p_lawka_g','e',7.7); s.d('p_pilka_l',6.80,5.95,0); s.d('p_pilka_l',6.72,.62,0); s.wisi('p_plakat_c','e',4.6,1.30); s.wisi('p_zegar_h','s',4.6,2.05); s.sc('p_kwiat','s',4.75); swiatla(s,'p_plafon',((3.6,2.6),(3.6,6.6))); okna(s,'s')
# ---------- świetlica ----------
s=A('f6_swietlica','Świetlica dla dzieci',21.2,12.4,dict(JES,f='s-parkiet',w='s-tynk-niebieski',ob=-35)); R=random.Random(64)
s.d('p_dywan_kola',22.35,15.75,0); s.d('p_teatrzyk',21.30,17.35,0) ; g=s.d('p_skrzynia_z',23.45,17.42,0); s.na(g,'p_mis',-.18,.0,-20,.065) if 'p_mis' in WY else None; s.na(g,'p_pilka_p',.20,.02,0,.065) if 'p_pilka_p' in WY else None; s.d('p_pacynka_a',21.0,17.30,0,.9105) if 0 else None
s.d('p_mis',22.10,15.55,-25,.012); s.d('p_klocki',22.75,15.45,20,.012); s.d('p_klocki',23.05,15.95,100,.012); s.d('p_pacynka_b',21.80,16.05,30,.012)
G=[s.sc('p_regal_z','n',x) for x in (19.30,20.86,22.42)]
for i,L in enumerate(((('p_klocki',-.5,.0641),('p_pudelko_c',0,.0641),('p_klocki',.5,.4601),('p_mis',-.5,.4601)),(('p_pacynka_a',-.615,.4601),('p_pacynka_b',-.375,.4601),('p_pudelko_a',.0,.4601),('p_karton_b',.5,.0641),('p_klocki',-.5,.0641)),(('p_karton_b',-.5,.4601),('p_klocki',.02,.0641),('p_pudelko_b',.5,.4601),('p_pilka_p',.47,.0641)))): [s.na(G[i],n,u,.0,R.uniform(-8,8),y) for n,u,y in L if n in WY]
s.na(G[0],'p_farby',-.35,-.02,0,.8605); s.na(G[0],'p_globus',.40,-.01,30,.8605); s.na(G[1],'p_pacynka_a',.45,-.02,10,.8605)
for i,(x,z,a) in enumerate(((20.10,10.55,0),(22.75,10.95,8),(22.75,13.10,-6))):
    t=s.d('p_stolik_dz',x,z,a); M=((-.26,-.55,180),(.26,-.55,180),(-.26,.55,0),(.26,.55,0)); L=((0,1,2,3),(0,3,2),(1,2))[i]; h=math.radians(a)
    for j in L: u,v,r=M[j]; s.d('p_krz_dz_'+'ab'[(i+j)%2],x+u*math.cos(h)+v*math.sin(h),z-u*math.sin(h)+v*math.cos(h),a+r+R.uniform(-9,9))
    s.na(t,('p_farby','p_klocki','p_pudelko_c')[i],.25,.0,20*i); 
for i,(k,t_,y) in enumerate((('s',18.6,1.45),('s',19.0,1.15),('s',19.45,1.48),('s',19.9,1.18),('n',19.0,1.45),('n',19.5,1.35),('n',21.4,1.45),('n',21.9,1.30))): s.wisi('p_rys_'+'abcd'[i%4],k,t_,y)
s.sc('p_komoda_j','w',14.4); s.na(len(s.r['m'])-1,'p_radio',.0,.0); s.wisi('p_zegar_h','w',14.4,2.05); s.sc('p_kwiat','w',9.3) if 0 else None; s.wisi('p_rys_b','w',10.4,1.35); s.wisi('p_rys_d','w',10.9,1.15); s.sc('p_lawka_h','w',16.4); swiatla(s,'p_kula',((20.1,10.55),(22.75,12.0),(22.35,15.6))); swiatla(s,'p_plafon',((19.3,14.4),)); okna(s,'s')
# ---------- klub szachowy ----------
s=A('f6_szachy','Klub szachowy',21.6,22.4,dict(MAH,f='s-jodelka',w='s-tynk',su='s-boazeria-ciemna',ob=-35)); R=random.Random(65)
for i,(x,z,a,L,f) in enumerate(((19.85,19.10,90,2,'a'),(21.75,19.10,90,1,'b'),(23.65,19.10,90,2,'c'),(21.75,21.05,90,2,'b'),(23.65,21.05,90,2,''),(21.75,22.95,90,0,'c'))):
    t=s.d('p_stol_sz',x,z,a); przy(s,t,'p_krzeslo_g',((0,-.62,180),(0,.62,0))[:max(L,1)] if L else ((0,-.62,180),(0,.62,0)),R); (f and s.na(t,'p_szachy_'+f,.0,.0,0)); (f in ('a','b') and s.na(t,'p_zegar_sz',.33,.0,90))
s.wisi('p_szachy_t','s',20.0,1.10); r=s.sc('p_regal','s',18.55); q=s.sc('p_regal','s',23.55); s.R_('ksiazki',.65); k=s.sc('p_komoda_h','w',19.15); s.na(k,'p_radio',-.30,.0); s.na(k,'p_zegar_sz',.15,.0); s.na(k,'p_zegar_sz',.40,.02,8); s.wisi('p_plakat_a','w',19.15,1.20); s.wisi('p_zegar_h','n',21.8,2.05); s.wisi('p_plakat_d','n',20.8,1.30); s.wisi('p_plakat_b','n',22.8,1.30); s.sc('p_kwiat','w',22.4); swiatla(s,'p_zyrandol_s',((20.4,19.4),(22.8,19.4),(20.4,22.2),(22.8,22.2))); okna(s,'z')
# ---------- pracownia plastyczna ----------
s=A('f6_plastyka','Pracownia plastyczna',21.4,31.4,dict(JES,f='s-linoleum',w='s-tynk',ob=-35)); R=random.Random(66); t=s.d('p_stol_pl',22.60,31.75,0); u=s.d('p_stol_pl',19.95,31.75,0) 
for k in (t,u): s.na(k,'p_farby',-.45,.10,R.uniform(-30,30)); s.na(k,'p_farby',.40,-.05,R.uniform(100,160)); [s.d('p_taboret_f',s.r['m'][k][1]+dx,31.75+dz,0) for dx,dz in ((-.45,-.72),(.40,-.75),(.0,.70))[:3 if k==t else 2]]
p=s.d('p_stolik_b',21.45,27.35,0); s.na(p,'p_dzbanek',-.05,.05,30); s.na(p,'p_miska' if 0 else 'p_wazon',.16,-.06)   # martwa natura, dookoła sztalugi
for i,(a,q) in enumerate(((20,'a'),(75,'c'),(140,'b'),(205,'d'),(270,None))):
    h=math.radians(a); x=21.45+math.sin(h)*1.62; z=27.35-math.cos(h)*1.62; e=s.d('p_sztaluga',x,z,(-a)%360) if 0 else s.d('p_sztaluga',x,z,(180-a+180)%360); (q and s.na(e,'p_obrazek_'+q,.0,-.055,0,.7535,0))
g=s.sc('p_regal_b','n',19.30); pelne(s,g,['p_karton_a','p_karton_b','p_farby','p_pudelko_c','p_farby'],(.1405,.7605),-.84,.84,.0,661,przerwa=.3); s.wisi('p_umywalka_s','n',22.3,0) if 'p_umywalka_s' in WY else None; s.d('p_manekin',18.60,28.6,250) if 0 else None
for i,(k,t_,y) in enumerate((('w',28.0,1.25),('w',28.75,1.35),('w',29.5,1.22),('s',19.0,1.30),('s',20.6,1.25),('n',21.0,1.30))): s.wisi('p_obrazek_'+'badcab'[i],k,t_,y)
s.sc('p_komoda_j','w',29.6) if 0 else None; s.sc('p_kwiat','n',24.35); s.wisi('p_zegar_h','n',23.3,2.05); swiatla(s,'p_kula',((22.6,31.6),(19.95,31.6))); swiatla(s,'p_plafon',((19.6,27.2),(23.2,27.2))); okna(s,'s')
# ---------- czytelnia prasy ----------
s=A('f6_czytelnia','Czytelnia prasy',21.6,5.4,dict(LAT,f='s-wykladzina-zielen',w='s-tynk',su='s-boazeria-ciemna',ob=-145)); R=random.Random(67)
for i,x in enumerate((19.2,20.15,21.10)): gaz_drut(s,s.sc('p_gazetnik','s',x),random.Random(90+i))
gaz_polki(s,s.sc('p_stojak_g','s',22.6),random.Random(93)); gaz_drazki(s,s.wisi('p_drazki','w',4.35,1.08),((0,'b'),(1,'a'),(3,'b'))); gaz_drazki(s,s.wisi('p_drazki','w',3.35,1.08),((0,'a'),(2,'b'),(3,'a')))
for i,(x,z) in enumerate(((20.35,2.30),(22.90,2.30))):
    t=s.d('p_stol_c',x,z,0); [s.d('p_krzeslo_g',x+dx,z+dz*(1+R.uniform(0,.12)),r+R.uniform(-6,6)) for j,(dx,dz,r) in enumerate(((-.42,-.66,180),(.42,-.66,180),(-.42,.66,0),(.42,.66,0))) if (i,j)!=(1,1)]; s.na(t,'p_lampa_b',.0,.10,0); s.na(t,'p_gazeta_a' if i else 'p_gazeta_b',(-.42,.40)[i],-.12,(4,184)[i]); s.na(t,'p_gazeta_c',(.40,-.40)[i],.14,(180,3)[i])
[s.d('p_fotel2_g',x,z,r) for x,z,r in ((23.95,6.05,82),(23.95,7.55,98))]; t=s.d('p_stolik_m',24.25,6.80,90); s.na(t,'p_gazeta_b',.0,.02,20); s.d('p_lampa',24.35,8.20,20) if 0 else None; s.wisi('p_zegar_h','w',2.3,2.05); s.wisi('p_plakat_c','w',1.35,1.25); s.sc('p_kwiat','s',18.35); s.sc('p_kwiat','n',24.40); s.d('p_biurko_s',0,0) if 0 else None
swiatla(s,'p_zyrandol_s',((20.35,2.6),(22.9,2.6),(21.4,6.2))); okna(s,'z')
# ---------- hol ----------
s=hol(6); s.sc('p_sofa2_g','n',2.60); t=s.d('p_stolik_n',2.60,24.05,0); s.na(t,'p_gazeta_a',.10,.0,12); s.wisi('p_obrazek_a','n',2.0,1.35); s.wisi('p_obrazek_d','n',2.62,1.30); s.wisi('p_obrazek_c','n',3.24,1.36); [s.sc('p_fotel2_g','n',x) for x in (6.6,8.2)]; s.d('p_stolik_n',7.4,23.35,90); s.wisi('p_plakat_a','n',7.4,1.30); s.sc('p_kwiat','w',26.4); s.sc('p_kwietnik','s',6.0); s.sc('p_lawka_h','s',7.3)
s.L['n']=22.725; gaz_drut(s,s.sc('p_gazetnik','n',12.5),random.Random(94)); s.sc('p_sofa2_g','n',13.9); s.wisi('p_plakat_c','n',13.9,1.30); s.L['w']=14.53; s.sc('p_sofa2_g','w',29.0); s.wisi('p_sznur_z' if 0 else 'p_plakat_b','w',29.0,1.30); s.sc('p_kwiat','w',30.4)
s.L['w']=15.93; [s.wisi('p_rys_'+c,'w',z,1.35+d) for c,z,d in (('a',15.7,0),('c',16.15,.12),('d',16.6,-.04),('b',20.6,.05),('a',21.05,-.06))]; s.wisi('p_zegar_h','w',18.5,2.05); s.L['w']=15.9; s.wisi('p_obrazek_b','w',9.2,1.30); s.wisi('p_plakat_d','w',3.0,1.30); s.L['n']=12.7; s.wisi('p_obrazek_c','n',5.2,1.30); s.wisi('p_obrazek_a','n',10.4,1.30); s.sc('p_kwiat','n',8.0)
schody_(6)
przeds(6,'c'); toal(6,'blekit','n')
zapisz_('Szóste piętro')
