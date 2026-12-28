# PIĄTE PIĘTRO: sala treningowa na dwa piętra, szatnie z natryskami, trenerzy, siłownia, tenis stołowy, magazyn sprzętu
exec(open('nag.py').read()); PI_='5'; SP=dict(l='s-olejna-piasek',lh=1.45,lt=None,c='p-jesion',oram='p-jesion',dr='d-jesion',w='s-tynk')
PO_=(.1405,.5005,.8605,1.2205,1.5805)
# ---------- sala treningowa ----------
s=A('f5_trening','Sala treningowa',12.6,10.4,dict(SP,f='s-parkiet',su='s-tynk',h=6.9,ob=-35)); R=random.Random(51)
for z in (1.75,3.70,5.65): s.sc('p_drabinki','w',z,luz=.004)
for i in range(3): [s.d('p_mata_g',x,2.40+i*1.24,0) for x in (9.05,11.08)]
s.d('p_skrzynia_g',14.05,3.10,90); s.d('p_koziol',14.05,5.85,90); s.d('p_mata_g',14.05,7.95,90); s.sc('p_stos_mat','s',8.60); s.sc('p_klima','s',10.30); s.sc('p_klima','e',11.60); [s.d('p_kanal',x,6.4,90,6.9) for x in (9.6,13.4)]
s.sc('p_lawka_g','w',9.60); s.sc('p_lawka_g','e',9.60); s.d('p_pilka_l',8.15,7.55,0); s.d('p_pilka_l',8.55,7.80,40); s.wisi('p_zegar_h','s',12.1,2.75); s.wisi('p_tablica_w','s',14.3,1.60); s.d('p_drabinka',0,0) if 0 else None
s.wisi('p_gasnica','s',13.4,1.0); swiatla(s,'p_plafon',tuple((x,z) for x in (9.6,13.4) for z in (2.2,)) ); swiatla(s,'p_plafon',((11.5,4.2),(11.5,8.6)))
# ---------- szatnie i natryski ----------
for id,n,zz,w_,k,q in (('f5_szat_m','Szatnia męska',16.3,'blekit','a',0),('f5_szat_k','Szatnia damska',20.5,'blekit','b',1)):
    s=A(id,n,6.6,zz,dict(l='s-olejna-'+('niebieska' if not q else 'piasek'),lh=1.45,lt=None,c='listwa',w='s-tynk',f='s-lastryko-prl',dr='s-olejna-biala',oram='s-olejna-biala',ob=-35)); R=random.Random(52+q)
    for x in (4.65,5.80,6.95): s.sc('p_szafki_'+k,'n',x)
    for x in (4.65,5.80): s.sc('p_szafki_'+k,'s',x)
    zs=s.lic('n'); [s.d('p_lawka_p',x,zs+2.01,0) for x in (5.55,7.45)]; l=s.wisi('p_listwa_w','s',7.85,1.62); s.wisi('p_lustro_dl','n',8.05,.30); s.wisi('p_lustro_dl','n',8.70,.30)
    s.d('g_torba',(5.85,7.75)[q],zs+2.01,0,.4505) if WY['g_torba'][4]<.6 else None; s.sc('p_kosz_h','s',9.35); swiatla(s,'p_plafon',((5.2,zz),(8.0,zz)))
    s=A(id.replace('szat','nat'),'Natryski',1.5,zz,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35)); v='_n'
    for i in range(3): s.sc('p_natrysk_s','w',s.lic('n')+.56+i*1.03,luz=.002)
    [ (s.d('p_umywalka'+v,x,s.lic('n')-WY['p_umywalka'+v][5]+.004,180),s.wisi('p_lustro','n',x,1.30)) for x in (2.05,2.88)]; s.wisi('p_recznik'+v,'s',2.2,1.25); s.wisi('p_recznik'+v,'s',2.9,1.25); swiatla(s,'p_plafon',((1.9,zz),))
# ---------- trenerzy ----------
s=A('f5_trenerzy','Pokój trenerów',4.2,5.6,dict(SP,f='s-parkiet',ob=35)); R=random.Random(54); a=s.d('p_biurko_s',1.90,3.10,90); s.d('p_fotel_b',1.02,3.12,272); s.d('p_krzeslo_g',2.80,3.05,92)
s.na(a,'p_telefon',.55,-.04,10); s.na(a,'p_lampa_b',-.66,.16,-20); s.na(a,'p_papiery',.0,-.10,4); s.na(a,'p_kubek',-.30,.12,20); b=s.d('p_biurko_s',4.95,2.20,180) if 0 else None
for i,x in enumerate((1.05,2.05)): segr(s,s.sc('p_szafa_a','s',x),540+i,p=(.6,.35)[i])
g=s.sc('p_regal_po','w',6.35,luz=.012); [s.na(g,'p_pilka_l',u,.0,i*40,.1405) for i,u in enumerate((-.45,-.10,.30))]; s.na(g,'p_rakiety',.30,.0,90,.5005); s.na(g,'p_karton_a',-.35,.0,3,.5005); s.na(g,'p_karton_b',-.40,.0,-4,.8605); s.na(g,'p_reczniki',.05,.0,0,.8605); s.na(g,'p_reczniki',.45,.0,3,.8605); s.na(g,'p_pudelko_b',-.1,.0,0,1.2205); s.na(g,'p_segr_b',.40,.0,0,1.2205)
s.sc('p_sofa2_k' if 0 else 'p_sofa2_g','e',3.10); t=s.d('p_stolik_n',5.72,3.10,90); s.na(t,'p_filizanka',.10,.05); s.na(t,'p_gazeta_c',-.12,.0,80); s.wisi('p_tablica_o','e',5.4,1.25); s.wisi('p_plakat_a','e',3.10,1.30); s.sc('p_waga_l','e',5.6,luz=.02) if 'p_waga_l' in WY else None; s.wisi('p_zegar_h','s',3.6,2.05); s.wisi('p_wieszak_h','s',4.3,1.55); s.sc('p_lawka_h','s',3.7); s.wisi('p_kalendarz','w',4.6,1.45)
swiatla(s,'p_plafon',((3.6,2.6),(3.6,6.6))); okna(s,'z')
# ---------- siłownia ----------
s=A('f5_silownia','Siłownia',21.2,15.6,dict(SP,f='s-guma',w='s-tynk-niebieski',ob=-35)); R=random.Random(55)
s.wisi('p_lustro_s','w',17.85,.0); s.wisi('p_lustro_s','w',11.65,.0)
for i,(z,L) in enumerate(((17.10,('aab','bb_')),(18.62,('_aa','bab')))):
    g=s.sc('p_stojak_ha','w',z,luz=.10)
    for (y,v),l in zip(((.374,-.045),(.734,.025)),L):
        for j,c in enumerate(l):
            if c!='_': s.na(g,'p_hantel_'+c,-.36+j*.36,v,90,y)
for i,(x,z,r,w) in enumerate(((20.95,18.75,0,'a'),(23.15,18.75,0,'b'),(20.95,11.70,180,'a'))):
    q=s.d('p_lawka_sz',x,z,r); g=s.na(q,'p_gryf',.0,.403,0,.985)
    for sg in (-1,1): s.na(g,f'p_talerz_{w}p',sg*.80,.0,0 if sg>0 else 180,.013); (i==0 and s.na(g,'p_talerz_bp',sg*.86,.0,0 if sg>0 else 180,.013))
for x in (18.90,20.05): s.sc('p_wyciag','s',x)
for k,z in enumerate((10.3,12.0,13.75)): s.d('p_rower',23.95,z,270+(0,4,-3)[k]) 
s.d('p_worek_b',22.6,14.9,0,3.34); s.d('p_worek_b',22.6,16.6,30,3.34) if 0 else None; [s.d('p_talerz_'+c,x,z,0,y) for c,x,z,y in (('a',21.95,20.30,0),('a',21.95,20.30,.041),('b',22.38,20.42,0))]
s.sc('p_lawka_g','n',20.05); s.wisi('p_plakat_d','n',22.5,1.35); s.wisi('p_zegar_h','n',18.6,2.05); s.sc('p_klima','n',23.9); swiatla(s,'p_plafon',tuple((x,z) for x in (19.6,23.0) for z in (11.0,14.9,18.8))); okna(s,'s')
# ---------- tenis stołowy ----------
s=A('f5_tenis','Tenis stołowy',22.8,27,dict(SP,f='s-parkiet',ob=-35)); R=random.Random(56)
for i,z in enumerate((23.00,27.00,30.75)):
    t=s.d('p_pingpong',21.70,z,(0,2,-1)[i]); 
    if i!=1: s.na(t,'p_paletka',-1.05,.30,R.uniform(0,360),.762); s.na(t,'p_paletka',1.02,-.25,R.uniform(0,360),.762)
[s.sc('p_lawka_g','w',z) for z in (28.6,)]; s.sc('p_lawka_h','w',22.2); s.wisi('p_tablica_w','w',28.6,1.50); s.wisi('p_tablica_w','w',22.2,1.50); s.wisi('p_plakat_b','n',21.0,1.35); s.wisi('p_plakat_c','n',22.6,1.35); s.wisi('p_zegar_h','n',19.3,2.05); s.sc('p_lawka_h','s',20.4); s.sc('p_lawka_h','s',19.5); s.sc('p_kosz_h','s',18.4)
swiatla(s,'p_kula',((21.7,23.0),(21.7,27.0),(21.7,30.75))); swiatla(s,'p_plafon',((19.4,25.0),(23.6,25.0),(19.4,29.0),(23.6,29.0))); okna(s,'s')
# ---------- magazyn sprzętu ----------
s=A('f5_magazyn','Magazyn sprzętu',21.6,5.4,dict(OL_('szalwia'),ob=-145)); R=random.Random(57); s.sc('p_stos_mat','s',19.35); s.sc('p_stos_mat','s',21.55); s.d('p_koziol',23.55,7.75,0); s.d('p_skrzynia_g',23.7,6.35,0)
G=[s.sc('p_regal_po','w',z,luz=.012) for z in (1.15,2.62,4.09)]
for u,y in ((-.45,.1405),(-.1,.1405),(.25,.1405),(-.35,.5005),(.05,.5005)): s.na(G[0],'p_pilka_l',u,.0,u*300,y)
s.na(G[0],'p_rakiety',-.25,.0,90,.8605); s.na(G[0],'p_rakiety',.40,.0,90,.8605); s.na(G[0],'p_karton_a',.0,.0,4,1.2205); pelne(s,G[1],['p_karton_a','p_karton_b','p_pudelko_a','p_reczniki'],PO_[:4],-.64,.64,.0,571,przerwa=.25); [s.na(G[2],'p_hantel_'+c,u,.0,90,y) for c,u,y in (('a',-.4,.1405),('a',-.15,.1405),('b',.2,.1405),('b',.4,.5005))]; s.na(G[2],'p_kula_a',-.30,.0,0,.5005) if 0 else None; s.na(G[2],'p_paletka',.0,.0,30,.8605); s.na(G[2],'p_paletka',.3,.0,80,.8605)
n=s.sc('p_stojak_n','e',2.3); [s.na(n,'p_narty_'+c,u,-.012,0,.0805) for c,u in (('a',-.64),('b',-.32),('a',.32),('b',.64))]; s.d('p_lawka_g',21.6,2.9,0); s.d('p_drabinka',22.6,.62,180) if 0 else None; s.d('p_stoly_st',22.9,1.05,0) if 0 else None
swiatla(s,'p_plafon',((20.2,3.0),(23.0,3.4),(21.4,6.6))); okna(s,'m',False)
# ---------- hol ----------
s=hol(5); [s.sc('p_lawka_h','n',x) for x in (1.75,2.60,3.45)]; s.wisi('p_plakat_b','n',2.18,1.30); s.wisi('p_plakat_d','n',3.03,1.30); s.sc('p_sofa2_g','n',7.0); s.wisi('p_panorama','n',7.0,1.45); s.sc('p_kwiat','n',8.6); s.wisi('p_tablica_o','s',6.9,1.25); s.sc('p_lawka_h','s',6.9); s.sc('p_kwiat','w',26.4)
s.L['n']=22.725; s.sc('p_sofa2_g','n',13.5); s.wisi('p_plakat_a','n',13.5,1.30); s.sc('p_kwiat','n',14.9); s.L['w']=14.53; [s.sc('p_lawka_h','w',z) for z in (28.6,29.46)]; s.wisi('p_plakat_c','w',29.03,1.30); s.sc('p_kwietnik','w',30.7)
s.L['w']=15.93; s.wisi('p_plakat_d','w',16.0,1.30); s.wisi('p_zegar_h','w',18.5,2.05); s.wisi('p_plakat_b','w',21.0,1.30); s.L['w']=15.9; s.wisi('p_plakat_a','w',9.2,1.30); s.wisi('p_plakat_c','w',3.0,1.30); s.L['n']=12.7; s.sc('p_lawka_h','n',9.4); s.wisi('p_plakat_b','n',9.4,1.30); s.wisi('p_plakat_a','n',5.2,1.30); s.sc('p_kwiat','n',7.0)
schody_(5)
przeds(5,'b'); toal(5,'blekit','n')
zapisz_('Piąte piętro')
