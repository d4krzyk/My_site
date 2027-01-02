# Poprawki układu po pierwszym przejściu spaceru (2026-12-29); uruchamiać po skryptach układów: cd pok; python popr.py (można wielokrotnie)
import json,math
JS=json.load(open('pokoje.json')); WY=json.load(open('wym.json'))
R={r['id']:r for g,L in JS for r in L}
q_=lambda v:round(float(v),4)
ROT={'n':180,'s':0,'w':270,'e':90}
def bez(r,f): r['m'][:]=[m for m in r['m'] if not f(m)]
def przy(r,id,sciana,c,t,y=0.,tyl=None):   # przy ścianie: c to jej położenie, t miejsce wzdłuż
    d=(WY[id][5] if tyl is None else tyl)+.004
    x,z={'n':(t,c+d),'s':(t,c-d),'w':(c+d,t),'e':(c-d,t)}[sciana]; r['m'].append([id,q_(x),y,q_(z),ROT[sciana]])
# ---------- klatki schodowe: okno nad boazerią, boazeria także pod nim ----------
SCH=[i for i in R if i.endswith('schody') or i=='p_schody_1']
for i in SCH:
    r=R[i]; r['o']['dol']=-2.05
    if i=='d_schody':   # tak wysoka jak pozostałe, podłoga tylko przy wejściu
        r['o']['h']=4.6; r['o']['dol']=-3.65; [m.__setitem__(0,'p_schody_dn') for m in r['m'] if m[0]=='p_schody_d']; r['F']=[[10.9,14.3,27.0,28.4]]; r['bb']=[10.9,14.3,27.0,33.3]; bez(r,lambda m:m[0] in('p_kwiat','p_okno_zaslony'))
        for w in r['S']:
            if w['s']=='s': w['h']=[[11.5,13.7,1.2,3.1,'o',1]]
            for h in w['h']:
                if w['s']=='w' and h[4]=='d': h[0],h[1]=27.36,28.37   # drzwi na dach przed balustradą
        for m in r['m']:
            if m[0]=='p_plafon': m[2]=3.34
        continue
    for w in r['S']:
        for h in w['h']:
            if w['s']=='s' and h[4]=='o': h[2],h[3]=3.0,4.25
    for m in r['m']:
        if m[0]=='p_schody_uo' and i!='p_schody_1_': m[0]='p_schody_u'
    bez(r,lambda m:m[0].startswith('p_okno'))
    for q in r['F']:
        if q[1]==12.5 and i!='schody': q[1]=12.42   # na najniższej klatce nie ma szybu, podłoga zostaje cała
# ---------- okna między pokojami, za którymi stoi drugi pokój ----------
for i in ('f7_swietlica','f7_szachy','f7_jadalnia','f7_aneks','r_wino','cukiernia'):
    if i not in R: continue
    for w in R[i]['S']: w['h']=[h for h in w['h'] if not(h[4]=='o' and len(h)>5 and h[5]==0)]
# ---------- kino: bez projektorów na sali, zamiast nich dwa okienka w tylnej ścianie ----------
r=R['f2_kino']; bez(r,lambda m:m[0] in('p_kabina_k','p_projektor','p_okienko_k') or (m[2]>3.5 and m[0].startswith(('p_puszk','p_krazek','p_szpul','p_puszka'))))
pass   # snop pada z projektora piętro wyżej (hotel.js), na sali nie ma nic
# ---------- kabiny: dwie, szersze, z otwieranymi drzwiami; umywalki na widocznych ścianach ----------
W=.46; P=2*W
for i,r in R.items():
    K=[m for m in r['m'] if m[0] in('p_kabina_n','p_kabina_p')]
    if not K: continue
    v=K[0][0][-1]; rot=K[0][4]; x0,x1,z0,z1=r['bb']; wc=next(m for m in r['m'] if m[0]=='p_wc_'+v); kx,kz=K[0][1],K[0][3]; wx,wz=wc[1],wc[3]
    bez(r,lambda m:m[0].startswith(('p_kabina_','p_drzwik_','p_wc_')))
    for n in range(2):
        if rot==270: cx,cz=kx,z0+W+.004+n*P; tx,tz=wx,cz
        else: cx,cz=(x0+W+.004+n*P),kz; tx,tz=cx,wz
        h=math.radians(rot); c,s=math.cos(h),math.sin(h)
        r['m']+=[['p_kabina_'+v,q_(cx),0,q_(cz),rot],['p_drzwik_'+v,q_(cx-.337*c),0,q_(cz+.337*s),rot],['p_wc_'+v,q_(tx),0,q_(tz),rot]]
    U=[m for m in r['m'] if m[0]=='p_umywalka_'+v]
    if i.startswith('f7_umyw'):   # umywalki na ścianie naprzeciw drzwi
        sc='w' if i.endswith('_m') else 'e'; c_=x0 if sc=='w' else x1
        bez(r,lambda m:m[0] in('p_umywalka_'+v,'p_lustro','p_kinkiet_b'))
        for t in (z0+.42,z0+1.12):
            przy(r,'p_umywalka_'+v,sc,c_,t); przy(r,'p_lustro',sc,c_,t,1.30); przy(r,'p_kinkiet_b',sc,c_,t,2.06)
    elif U and abs(U[0][3]-z0)<.1:   # były na bliższej, niewidocznej ścianie: na przeciwległą
        X=[m[1] for m in U]; pis=any(m[0]=='p_pisuar' for m in r['m'])
        if pis:   # w męskich pisuary (dwa) przy kabinach, umywalki za nimi
            y=next(m for m in r['m'] if m[0]=='p_pisuar'); z_=y[3]; bez(r,lambda m:m[0]=='p_pisuar'); r['m']+=[['p_pisuar',2.35,0,z_,0],['p_pisuar',3.05,0,z_,0]]; X=[x1-1.50,x1-.70]
        bez(r,lambda m:m[0] in('p_umywalka_'+v,'p_lustro','p_kinkiet_b'))
        for t in X:
            przy(r,'p_umywalka_'+v,'s',z1,t); przy(r,'p_lustro','s',z1,t,1.30); przy(r,'p_kinkiet_b','s',z1,t,2.06)
# ---------- łazienki 7. piętra: natrysk w dalekim rogu, sedes na tylnej ścianie, umywalka na bocznej ----------
for i,v in (('f7_laz_a','s'),('f7_laz_b','p'),('f7_laz_c','n')):
    r=R[i]; x0,x1,z0,z1=r['bb']
    bez(r,lambda m:m[0].startswith(('p_prysznic','p_wc_','p_umywalka','p_lustro','p_kinkiet','p_recznik')))
    r['m'].append(['p_prysznic_'+v,q_(x0+.452),0,q_(z1-.452),270])
    przy(r,'p_wc_'+v,'s',z1,x0+1.38)
    t=z0+.42 if z1-z0<2 else z0+.75
    przy(r,'p_umywalka_'+v,'w',x0,t); przy(r,'p_lustro','w',x0,t,1.30); przy(r,'p_kinkiet_b','w',x0,t,2.06)
    przy(r,'p_recznik_'+v,'s',z1,x1-.24,1.25)
# ---------- lampy stojące: klosz do środka pokoju ----------
for r in R.values():
    x0,x1,z0,z1=r['bb']
    for m in r['m']:
        if m[0]=='p_lampa' and m[2]<.1:
            dx,dz=(x0+x1)/2-m[1],(z0+z1)/2-m[3]; m[4]=round(math.degrees(math.atan2(dz,-dx)))%360
# ---------- puste pomieszczenia (2027-01-01): każde dostaje to, czego się w nim używa ----------
def na_(r,i,id,u=0,v=0,rot=0,y=None):   # drobiazg na meblu nr i
    m=r['m'][i]; h=math.radians(m[4]); c,s=math.cos(h),math.sin(h); r['m'].append([id,q_(m[1]+u*c-v*s if 0 else m[1]+u*c+v*s),q_(WY[m[0]][4]+.0005 if y is None else y),q_(m[3]-u*s+v*c),int(m[4]+rot)%360])
def st(r,id,x,z,rot=0,y=0.): r['m'].append([id,q_(x),y,q_(z),rot]); return len(r['m'])-1
def polki(r,i,ys,wzor):   # towar na półkach; wzor: [(nr półki, rzecz, u, v, obrót)]
    for p,id,u,v,o in wzor: na_(r,i,id,u,v,o,ys[p]+.0005)
RT=(.140,.600,1.060,1.520)
# sala treningowa: kosz z polem rzutów, równoważnia, odskocznia przed kozłem
r=R['f5_trening']; bez(r,lambda m:m[0] in('p_stos_mat','p_klima','p_tablica_w') or (m[0]=='p_lawka_g') or m[0]=='p_pilka_l')
r['m'].append(['p_linie_g',9.3,0,12.5,0]); przy(r,'p_kosz_g','s',12.5,9.3,2.90,0); przy(r,'p_tablica_w','s',12.5,14.45,2.35,0); przy(r,'p_klima','s',12.5,14.45); przy(r,'p_klima','e',15.7,11.55); przy(r,'p_stos_mat','e',15.7,9.90); next(m for m in r['m'] if m[0]=='p_mata_g' and m[1]>13)[3]=7.78
przy(r,'p_lawka_g','w',7.325,8.75); przy(r,'p_obrecze','w',7.325,11.15,1.75,0)
for x,z in ((7.62,10.40),(7.55,10.75),(7.90,10.66)): st(r,'p_pilka_l',x,z)
st(r,'p_pilka_l',10.55,9.15,40)
st(r,'p_rownow',10.2,6.55); st(r,'p_odskocz',14.05,4.66,0)
# foyer: druga para miejsc na dywanie, stojak z programami, cennik przy barku
r=R['f3_foyer']; i=st(r,'p_lawa_o',6.55,15.20); na_(r,i,'p_popielnica',.30,.05); na_(r,i,'p_kiel',-.20,-.06); na_(r,i,'p_szkl',-.34,.05); st(r,'p_fotel2_g',5.28,15.20,270); st(r,'p_fotel2_g',7.82,15.20,90); st(r,'p_dywan_bordo',6.55,15.20,0)
przy(r,'p_gazetnik','s',18.46,3.70); i=len(r['m'])-1
for j,(y,z) in enumerate(((.300,-.132),(.680,-.026),(1.060,.080))):
    for u,k in zip((-.17,.17),('ab','c','ba')[j]): na_(r,i,'p_gazeta_'+k,u,z-.004,-90,y+.0105); r['m'][-1].append(-15.7)
przy(r,'p_cennik','s',18.5,1.75,1.45,0)
# magazyn krzeseł: krzesła w dwóch rzędach na środku, pod tylną ścianą regały
r=R['p_magazyn']; bez(r,lambda m:m[0]=='p_stos_k'); [st(r,'p_stos_k',x,z,o) for z,O in ((30.95,(0,3,-2,0,2)),(31.70,(-2,0,2,-3,0))) for x,o in zip((1.40,1.95,2.50,3.05,3.60),O)]
for x,W_ in ((1.25,[(0,'p_karton_a',-.45,0,3),(0,'p_karton_a',.10,0,-2),(1,'p_rzutnik',-.35,0,8),(1,'p_karton_b',.30,0,0),(2,'p_karafka',-.55,0,0),(2,'p_karafka',-.38,.04,0),(2,'p_karafka',-.20,-.02,0),(2,'p_pudelko_c',.30,0,4),(3,'p_karton_b',-.30,0,-5),(3,'p_karton_b',.25,0,3)]),(2.87,[(0,'p_karton_a',-.20,0,2),(0,'p_karton_b',.40,0,-4),(1,'p_segr_a',-.60,0,0),(1,'p_segr_b',-.50,0,0),(1,'p_segr_a',-.40,0,0),(1,'p_karton_b',.30,0,5),(2,'p_mikrofon_s',-.45,0,0),(2,'p_mikrofon_s',-.20,.03,20),(2,'p_pudelko_a',.35,0,0),(3,'p_karton_a',.20,0,0)])):
    przy(r,'p_regal_t','s',33.3,x); polki(r,len(r['m'])-1,RT,[w for w in W_ if w[1] in WY])
# zaplecze bufetu: regały z towarem, lodówka i zlew
r=R['f2_zaplecze']; bez(r,lambda m:m[0]in('p_skrzynka','p_karton_a','p_karton_b')); S_=8.61
for y in (0,.283,.566): st(r,'p_skrzynka',24.50,7.50,0,y)
for x,W_ in ((19.50,[(0,'p_worek_l',-.30,0,0),(0,'p_karton_a',.45,0,3),*[(1,'p_sloik_a',-.62+.14*k,.02,0) for k in range(5)],*[(1,'p_sloik_b',.16+.14*k,-.02,0) for k in range(4)],*[(2,'p_but1',-.62+.11*k,.0,0) for k in range(7)],(2,'p_karton_b',.45,0,-4),(3,'p_pudelko_a',-.55,0,0),(3,'p_pudelko_a',-.28,0,4),(3,'p_pudelko_c',.20,0,0),(3,'p_pudelko_b',.55,0,0)]),(21.14,[(0,'p_karton_a',-.48,0,0),(0,'p_karton_a',.02,0,2),(0,'p_karton_b',.50,0,0),(1,'p_talerze',-.55,0,0),(1,'p_talerze',-.25,0,0),*[(1,'p_szkl',.15+.085*k,(k%2)*.07,0) for k in range(6)],*[(2,'p_kiel',-.62+.09*k,(k%2)*.07,0) for k in range(7)],(2,'p_dzbanek',.20,0,0),(2,'p_dzbanek',.48,0,0),(3,'p_miska',-.45,0,0),(3,'p_karton_b',.10,0,3),(3,'p_pudelko_a',.50,0,0)])):
    przy(r,'p_regal_t','s',S_,x); polki(r,len(r['m'])-1,RT,[w for w in W_ if w[1] in WY])
przy(r,'p_lodowka','s',S_,22.32); przy(r,'p_zlew','s',S_,23.50); st(r,'p_kosz_k',24.52,8.36)
# przedpokój apartamentu VIP: dywan od wejścia, chodnik do pokoi, komoda z telefonem i lustrem, obrazy
r=R['go_vip_h']; i=(przy(r,'p_komoda_h','s',10.35,8.98),len(r['m'])-1)[1]; na_(r,i,'p_telefon',-.35,0); na_(r,i,'p_wazon',.38,.02); przy(r,'p_lustro_h','s',10.35,8.98,1.10,0); [przy(r,'p_kinkiet','s',10.35,x,1.75,0) for x in (8.40,9.56)]
[przy(r,'p_obraz','n',7.675,x,1.45,0) for x in (8.50,10.10)]; przy(r,'p_kinkiet','n',7.675,9.30,1.75,0); st(r,'p_dywan_wino',9.35,8.98); st(r,'p_dywan_wino',14.35,9.35,90); przy(r,'p_kwiat','n',7.675,15.25)
# ---------- meble tyłem do kamery stoją teraz na ścianach, które widać (2027-01-01) ----------
def nr(r,id,x=None,z=None): return min((k for k,m in enumerate(r['m']) if m[0]==id),key=lambda k:(0 if x is None else abs(r['m'][k][1]-x))+(0 if z is None else abs(r['m'][k][3]-z)))
def przen(r,i,x,z,rot):   # przenosi mebel razem z tym, co na nim stoi
    a=r['m'][i]; w=WY[a[0]]; h=math.radians(a[4]); d=math.radians(rot-a[4])
    for m in r['m']:
        if m is a or m[2]<=a[2]+.02 or m[2]>a[2]+w[4]+.05: continue
        u=m[1]-a[1]; v=m[3]-a[3]; lu=u*math.cos(h)-v*math.sin(h); lv=u*math.sin(h)+v*math.cos(h)
        if not(w[0]-.03<lu<w[3]+.03 and w[2]-.03<lv<w[5]+.03): continue
        m[1]=q_(x+u*math.cos(d)+v*math.sin(d)); m[3]=q_(z-u*math.sin(d)+v*math.cos(d)); m[4]=q_((m[4]+rot-a[4])%360)
    a[1],a[3],a[4]=q_(x),q_(z),rot
def nasc(r,i,sciana,c,t):   # mebel nr i pod ścianę
    d=WY[r['m'][i][0]][5]+.004; x,z={'n':(t,c+d),'s':(t,c-d),'w':(c+d,t),'e':(c-d,t)}[sciana]; przen(r,i,x,z,ROT[sciana])
def wez(r,id,x=None,z=None): return r['m'][nr(r,id,x,z)]
def usun(r,id,x=None,z=None): r['m'].pop(nr(r,id,x,z))
r=R['kiosk']; usun(r,'p_polka_k',3.68,4.67); bez(r,lambda m:m[0].startswith('p_rzad') and m[3]<5.1 and m[1]<4.3); PK=[m for m in r['m'] if m[0].startswith('p_pudelko') and m[1]<3 and m[3]>6.6]; [m.__setitem__(1,q_(m[1]-1.19)) for m in PK]; nasc(r,nr(r,'p_polka_k',4.92,4.67),'s',7.325,2.18);  nasc(r,nr(r,'p_krzeslo'),'n',4.475,4.95)
r=R['biuro']; nasc(r,nr(r,'p_kwiat'),'n',5.775,18.35); nasc(r,nr(r,'p_szafa_a',21.25),'s',8.625,18.46); nasc(r,nr(r,'p_szafa_a',22.24),'s',8.625,19.43)
r=R['kierownik']; nasc(r,nr(r,'p_sofa2_g'),'n',8.775,20.05); nasc(r,nr(r,'p_kwiat',18.42),'n',8.775,18.42); nasc(r,nr(r,'p_regal',18.62),'s',12.5,18.50); nasc(r,nr(r,'p_regal',19.66),'s',12.5,19.52); nasc(r,nr(r,'p_szafa_a'),'s',12.5,20.56); wez(r,'p_obraz')[1]=23.75; wez(r,'p_zegar_h')[1]=22.72
r=R['wymiana']; nasc(r,nr(r,'p_szafa_a'),'s',5.625,18.46); m=wez(r,'p_wieszak_h'); m[1],m[3],m[4]=17.95,4.15,270
r=R['kasa']; nasc(r,nr(r,'p_szafa_a'),'s',5.625,23.40)
r=R['p_bibl']; I=[nr(r,'p_regal_j',x,15.14) for x in (18.53,19.542,20.554,21.566,22.578,23.59)]; G=[r['m'][k] for k in I]
def grzbiet(q): return r['m'].index(q)
usun(r,'p_plakat_c'); usun(r,'p_gazetnik'); bez(r,lambda m:m[0].startswith('p_gazeta') and m[1]>22.4 and m[3]>20.2)
KT=(r['m'][nr(r,'p_katalog')],nr(r,'p_katalog')); przen(r,KT[1],30.,30.,180); nasc(r,nr(r,'p_fotel'),'n',14.925,24.17); [nasc(r,grzbiet(q),'s',20.925,18.53+1.012*(3+k)) for k,q in enumerate(G[:3])]; None
for q in G[3:]:   # trzy ostatnie wypadają razem z książkami
    w=WY[q[0]]; x,z=q[1],q[3]; bez(r,lambda m:abs(m[1]-x)<.506 and abs(m[3]-z)<.17)
nasc(r,nr(r,'p_katalog'),'w',17.9,15.72)
r=R['p_pokojowe']; nasc(r,nr(r,'p_szafa_a'),'w',17.9,28.03)
r=R['f2_flipery']; nasc(r,nr(r,'p_szafa_gr'),'w',.4,18.45)
r=R['f4_archiwum']; nasc(r,nr(r,'p_szafa_a'),'w',.4,20.475)
for i,id,wz,ez,kz in (('f5_szat_m','p_szafki_a',14.94,17.45,18.325),('f5_szat_k','p_szafki_b',19.11,21.60,22.475)):
    r=R[i]; z0=kz-4; nasc(r,nr(r,id,4.65,z0),'w',3.45,wz); nasc(r,nr(r,id,5.8,z0),'e',9.9,ez); nasc(r,nr(r,id,6.95,z0),'s',kz,6.95); wez(r,'p_listwa_w')[1]=8.44; nasc(r,nr(r,'p_kosz_h'),'n',z0+.0,9.5)
r=R['f5_szat_k']; usun(r,'p_lustro_dl',8.7); m=wez(r,'p_lustro_dl'); m[1],m[3],m[4]=3.45,21.65,270
r=R['f6_wypoz']; nasc(r,nr(r,'p_regal_but',1.75,14.5),'s',18.325,6.93); wez(r,'p_cennik')[1]=8.35; i=nr(r,'p_regal_but',6.93); [na_(r,i,'p_but_k'+'ab'[(a+b)%2],-.475+a*.475,-.02,(a*3-b*2)%5-2,.0885+b*.281) for b in range(5) for a in range(3) if (a*2+b*3)%5]
r=R['f7_dyzur_b']; nasc(r,nr(r,'p_szafa_j'),'s',14.76,21.75); m=nr(r,'p_lozko1_j'); przen(r,m,22.10,12.385,90); nasc(r,nr(r,'p_nocna_j'),'n',11.865,23.40); nasc(r,nr(r,'p_fotel2_g'),'s',14.76,22.75); przen(r,nr(r,'p_stolik_m'),23.45,14.45,0); wez(r,'p_dywan_braz_m')[3]=13.55
r=R['kuchnia_b']; nasc(r,nr(r,'p_lodowka'),'w',17.9,23.06); nasc(r,nr(r,'p_lodowka_b'),'w',17.9,23.72)
r=R['f2_kuchenka']; nasc(r,nr(r,'p_lodowka'),'w',21.675,5.62); nasc(r,nr(r,'p_lodowka_b'),'w',21.675,6.30); nasc(r,nr(r,'p_kosz_k'),'n',.3,22.0)
# ---------- kręgielnia: nowy podajnik stoi dalej od toru, a kule widać od razu; krzesła przy pulpitach ----------
r=R['f2_kregle']; i=nr(r,'p_podajnik'); a=r['m'][i]; bez(r,lambda m:m[0].startswith('p_kula_') and len(m[0])==8 and abs(m[1]-a[1])<.4 and abs(m[3]-a[3])<1.1); i=r['m'].index(a); a[1],a[3],a[4]=20.55,26.60,180
for k,(c,u,v) in enumerate((('b',-.115,-.56),('a',.115,-.50),('c',-.115,-.32),('b',.115,-.25),('a',-.115,-.08),('c',.115,.01),('b',-.115,.17))): na_(r,i,'p_kula_'+c,u,v,40*k,.452)
for k,m in enumerate(r['m']):
    if m[0] in('p_kula_a','p_kula_b','p_kula_c') and m[1]<19: m[4]=(m[4]+40+77*k)%360
[st(r,'p_krzeslo',x,30.24,3*(-1)**k) for k,x in enumerate((21.45,22.61,23.77))]
# ---------- hole pięter 2–6: wspólny plan i meble hotelu, ale każde piętro ma swoje barwy i swój temat pośrodku holu ----------
W_=lambda k:'s-wykladzina-luki-'+k
HOL={2:(dict(f=W_('rdza')),'_m'),3:(dict(f=W_('granat'),w='s-tapeta-paski-w',lt='p-mahon',c='p-mahon',oram='p-mahon',dr='p-mahon',drs={'e':'p-mahon'}),'_w'),4:(dict(f=W_('oliwka'),w='s-tapeta-prl-bez'),'_g'),5:(dict(f=W_('stal'),w='s-tapeta-pasy',l='s-boazeria-sosna',lt='p-jesion',c='p-jesion',oram='p-jesion',dr='d-jesion',drs={'e':'d-jesion'}),'_g'),6:(dict(f=W_('sliwka'),w='s-tapeta-galazki-n'),'_g')}
for k,(o,t) in HOL.items():
    for i in (f'f{k}_hol',f'f{k}_przed','f3_przed_wc'):
        if i in R and i.startswith(f'f{k}'): R[i]['o'].update({a:b for a,b in o.items() if i.endswith('hol') or a in('f','w') or a in R[i]['o']})
    r=R[f'f{k}_hol']; r['m'][:]=[m for m in r['m'] if not(.9<m[1]<10.2 and m[3]>22.7 and m[2]<1.2 and m[0]!='p_tablica_h' and (m[3]<24.6 or m[3]>28.9) and m[2]<1.19 )]
    for m in r['m']: m[0]={'p_sofa2_g':'p_sofa2'+t,'p_fotel2_g':'p_fotel2'+t}.get(m[0],m[0])
C=(5.90,25.70); S_=29.7
# 2, rozrywka: pomarańczowe lata siedemdziesiąte i dwa flipery na zachętę
r=R['f2_hol']; st(r,'p_dywan_kola',*C); st(r,'p_sofa2_m',4.42,C[1],270); st(r,'p_sofa2_m',7.38,C[1],90); i=st(r,'p_stolik_b',*C); na_(r,i,'p_szkl',.08,.05); na_(r,i,'p_popielnica',-.10,-.04); [st(r,'p_puf_m',C[0]+u,C[1]+v,g) for u,v,g in ((.05,-.72,5),(-.06,.74,172))]
[przy(r,n,'s',S_,x) for n,x in (('p_fliper_b',6.45),('p_fliper_c',7.55))]; przy(r,'p_kwiat','s',S_,8.55); przy(r,'p_kwiat','s',S_,3.80); przy(r,'p_palma','n',22.73,9.15,0,.86)
# 3, kino: kanapy tyłem do siebie, stary projektor jako pamiątka i afisze
r=R['f3_hol']; st(r,'p_dywan_wino',C[0],25.55); st(r,'p_sofa2_w',C[0],26.62,0); [st(r,'p_fotel2_w',C[0]+u,25.45,g) for u,g in ((-1.42,270),(1.42,90))]; i=st(r,'p_stolik_n',C[0],25.55); na_(r,i,'p_gazeta_c',.08,.0,12); [st(r,'p_kwietnik',C[0]+u,26.62,g) for u,g in ((-1.08,20),(1.08,200))]; i=(przy(r,'p_projektor','s',S_,7.17,0,.66),len(r['m'])-1)[1]; r['m'][i][4]=335
[przy(r,'p_film_'+c,'s',S_,x,1.25,0) for c,x in (('a',6.00),('d',8.34),('c',1.20),('b',3.72))]; przy(r,'p_palma','n',22.73,9.15,0,.86)
# 4, biura i radio: poczekalnia za skrzyniami z sansewierią, budka telefoniczna, mapa
r=R['f4_hol']; [st(r,'p_fotel2_g',x,C[1]+v,g) for x,g in ((4.72,270),(7.08,90)) for v in (-.45,.45)]; i=st(r,'p_stolik_n',C[0],C[1],90); na_(r,i,'p_gazeta_b',.1,.03,20); [st(r,'p_skrz_sans',x,26.98) for x in (5.26,6.54)]
przy(r,'p_budka','s',S_,6.15); na_(r,len(r['m'])-1,'p_telefon',0,.20,0,.9965); [przy(r,'p_lawka_h','s',S_,x) for x in (7.28,8.13)]; przy(r,'p_mapa','s',S_,7.70,1.25,0); przy(r,'p_kwiat','n',22.73,9.3)
# 5, sport: jasne drewno, drabinki, długie ławki, piłki
r=R['f5_hol']; wez(r,'p_tablica_o')[1]=8.30; przy(r,'p_drabinki','s',S_,6.60); przy(r,'p_drabinki','s',S_,1.35) if 0 else None; [st(r,'p_lawka_g',C[0],z) for z in (25.25,26.25)]; i=len(r['m'])-2; na_(r,i,'g_torba',-.9,0,8); na_(r,i+1,'g_torba',.7,0,172); st(r,'p_pilka_p',7.55,25.62); st(r,'p_pilka_l',7.72,25.95); st(r,'p_pilka_l',4.05,25.80)
przy(r,'p_kwiat','s',S_,8.55); przy(r,'p_palma','n',22.73,9.15,0,.86)
# 6, kultura: mała wystawa na sztalugach i kanapa do oglądania
r=R['f6_hol']; E=((4.85,26.35,-16,'b'),(5.92,26.62,0,'a'),(6.99,26.35,16,'d'))
for x,z,g,c in E: i=st(r,'p_sztaluga',x,z,g%360); na_(r,i,'p_obrazek_'+c,0,-.055,0,.7535)
st(r,'p_dywan_krem',5.92,25.05); st(r,'p_sofa3_g',5.92,24.55,180); [przy(r,'p_obrazek_'+c,'s',S_,x,y,0) for c,x,y in (('c',6.15,1.30),('a',6.85,1.38),('d',7.55,1.28),('b',8.25,1.36))]; [przy(r,'p_lawka_h','s',S_,x) for x in (6.75,7.60)]; przy(r,'p_palma','n',22.73,9.15,0,.86)
# ---------- uwagi z 2027-01-01 (drugie przejście): siłownia, sprzęt sportowy zamiast nart, ciemnia, teatrzyk, dansing ----------
NARTY=lambda m:m[0] in('p_stojak_n','p_narty_a','p_narty_b')
def pilki(r,i,wz):   # piłki na stojaku: wz to trzy rzędy liter (k koszykowa, n nożna, s siatkowa, l lekarska, _ puste), od dołu
    for (y,z),L in zip(((.190,-.090),(.560,.010),(.930,.110)),wz):
        for j,c in enumerate(L):
            if c!='_': na_(r,i,'p_pilka_'+c,-.680+j*.272,z,(j*67+ord(c)*13)%360,y-.009)
# siłownia: klimatyzator na ścianie, którą widać, pełne stojaki z hantlami, ciężkie sztangi i stojak z talerzami
r=R['f5_silownia']; bez(r,lambda m:m[0].startswith(('p_hantel','p_talerz')) or m[0]=='p_klima'); przy(r,'p_klima','s',20.91,23.95); wez(r,'p_lawka_g',20.05)[1]=21.6
for i,m in [(i,m) for i,m in enumerate(r['m']) if m[0]=='p_stojak_ha']:
    for j in range(5): na_(r,i,'p_hantel_c',-.44+j*.22,-.045,90,.374)
    for j in range(6): na_(r,i,'p_hantel_'+'aaabbb'[j],-.46+j*.184,.025,90,.734)
for i,m in [(i,m) for i,m in enumerate(r['m']) if m[0]=='p_gryf']:
    u=.655
    for c,g in ((('c',.052),('c',.052),('a',.040),('b',.034)) if m[3]>19 and m[1]<22 else (('c',.052),('a',.040),('a',.040)) if m[3]>19 else (('c',.052),('c',.052),('a',.040))):
        for sg in (-1,1): na_(r,i,f'p_talerz_{c}p',sg*(u+g/2),0,0 if sg>0 else 180,m[2]+.016)
        u+=g+.003
    for sg in (-1,1): na_(r,i,'p_zacisk',sg*(u+.020),0,0,m[2]+.016)
i=st(r,'p_drzewko',22.10,20.38)
for y,L in ((.330,'cc'),(.720,'aaa'),(1.060,'bbb')):
    for sg in (-1,1):
        u=.052
        for c in L: g=dict(c=.052,a=.040,b=.034)[c]; na_(r,i,f'p_talerz_{c}p',sg*(u+g/2),0,0 if sg>0 else 180,y); u+=g+.003
# magazyn sprzętu i wypożyczalnia: piłki, rakiety i wrotki
r=R['f5_magazyn']; bez(r,NARTY); przy(r,'p_stojak_pil','e',24.8,2.2); pilki(r,len(r['m'])-1,('kkkn_n','nns_ss','kk_sn_'))
r=R['f6_wypoz']; bez(r,NARTY); przy(r,'p_stojak_pil','s',18.295,1.45); pilki(r,len(r['m'])-1,('kknk_n','nn_nss','s_skk_'))
przy(r,'p_listwa_rak','s',18.325,3.55,1.62); i=len(r['m'])-1
for j,c in enumerate('aabb_'): c!='_' and na_(r,i,'p_rakieta_'+c,-.72+j*.36,0,0,1.62)
nasc(r,nr(r,'p_lawka_h',3.2),'s',18.325,3.55); przy(r,'p_regal_but','w',.4,16.2,0,.265); i=len(r['m'])-1
for b in range(5):
    for a in range(3):
        if (a+b*2)%4!=1: na_(r,i,'p_wrotki' if b<3 else 'p_but_kc',-.475+a*.475,-.02,(a*3-b*2)%5-2,.0885+b*.281)
# ciemnia: zasłona od ściany do ściany, czerwone lampy tam, gdzie je widać i gdzie się pracuje
r=R['f6_ciemnia']; m=wez(r,'p_zaslona_c'); m[1],m[3]=8.25,20.475; bez(r,lambda m:m[0]=='p_lampa_cz'); przy(r,'p_lampa_cz','s',22.475,3.62,2.0); przy(r,'p_lampa_cz','w',.4,19.9,2.0); przy(r,'p_lampa_cz','s',22.475,7.1,2.0)
# świetlica: teatrzyk odsunięty od ściany, za nim miejsce dla tego, kto rusza pacynkami
r=R['f6_swietlica']; m=wez(r,'p_teatrzyk'); m[3]=16.62; wez(r,'p_dywan_kola')[3]=15.55; 
for m in r['m']:
    if m[2]==.012: m[3]=q_(m[3]-.22)
# hol kina: bez projektora, gazety leżą na stolikach
r=R['f3_hol']; bez(r,lambda m:m[0]=='p_projektor'); [(m.append(-90),m.__setitem__(2,q_(m[2]+.0085))) for q in R.values() for m in q['m'] if m[0].startswith('p_gazeta') and len(m)<6]
# dansing: na scenę wchodzi się po stopniu do mikrofonu, a bokiem do perkusji i pianina
r=R['f3_dansing']; m=wez(r,'p_wzmacn'); m[3]=15.14; m=wez(r,'p_krzeslo',19.35,15.35); m[1],m[3]=18.50,15.72
# sala narad z podkową: stoły dalej od bliższej ściany (za krzesłami da się przejść), rzutnik obiektywem do ekranu, pod nim pudełko ze slajdami
r=R['f4_narady_b']
for m in r['m']:
    if 19.5<m[1]<24 and m[3]<20 and m[0] not in('p_stolik_tv','p_rzutnik') and m[2]<1.2: m[3]=q_(m[3]+.27)
m=wez(r,'p_rzutnik'); m[4]=180; m[3]=18.10; na_(r,nr(r,'p_stolik_tv',21.75),'p_pudelko_c',.0,.0,4,.199)
# płyty i taśmy: dwanaście i sześć różnych zestawów rozdanych tak, żeby ten sam nie trafiał się blisko drugiego
ZP=dict(a='adef',b='bghi',c='cjkl'); ZT=dict(a='ace',b='bdf')
for k_,r in R.items():
    import random as _r; Z=_r.Random(k_); ost=[]
    for m in r['m']:
        for p,T in (('p_plyty_',ZP),('p_tasmy_',ZT)):
            if m[0][:8]==p and m[0][8:] in T: L=[c for c in T[m[0][8:]] if p+c not in ost[-(5 if p=='p_plyty_' else 3):]] or list(T[m[0][8:]]); m[0]=p+Z.choice(L); ost.append(m[0])
# ---------- do każdego większego kawałka podłogi da się dojść (pilnuje tego wyspy.cjs) ----------
def grupa(id,x0,x1,z0,z1,dx,dz,bezt=()):   # przesuwa razem wszystko, co stoi w prostokącie
    for m in R[id]['m']:
        if x0<m[1]<x1 and z0<m[3]<z1 and not m[0].startswith(('p_okno','p_kaloryfer','p_dywan',*bezt)): m[1]=q_(m[1]+dx); m[3]=q_(m[3]+dz)
grupa('p_brydz',1.1,3.0,15.5,16.9,0,.22); grupa('p_brydz',1.1,3.0,13.3,15.1,0,-.16)
grupa('p_brydz',3.3,4.9,13.3,15.1,.20,0)
bez(R['f7_jadalnia'],lambda m:m[0]=='p_krzeslo_l' and abs(m[1]-15.148)<.02)   # przy ścianie nie było na nie miejsca
grupa('f3_kawiarnia',22.3,24.4,29.4,31.4,0,.16)
grupa('f3_dansing',22.6,24.4,9.3,11.0,0,.14)
for m in R['f3_dansing']['m']:
    if m[0]=='p_kwiat' and abs(m[1]-22.45)<.05: m[1],m[3]=24.30,9.17
grupa('f7_kierowniczka',18.3,20.2,.9,2.4,.12,.15); grupa('f7_kierowniczka',19.2,19.7,1.1,1.5,0,.16)
grupa('f7_jadalnia',11.7,13.2,.9,2.6,.14,0); grupa('f7_jadalnia',13.6,15.3,3.1,4.8,-.24,.42); grupa('f7_jadalnia',13.6,15.6,.9,2.6,0,.07)
for m in R['f3_kawiarnia']['m']:
    if m[0]=='p_cennik': m[1]=21.42
for m in R['f2_kregle']['m']:
    if m[0]=='p_sofa2_w' and abs(m[1]-24.02)<.05: m[3]=q_(m[3]+.03)
# murek dachu kończy się na ścianie wind, zamiast iść przez jej drzwi (uwaga autora)
for m in R['d_dach']['m']:
    if m[0]=='p_murek_a' and abs(m[1]-.25)<.01:
        if abs(m[3]-21.0)<.01: m[0],m[3]='p_murek_c',19.75      # 16,8-22,7
        elif abs(m[3]-29.4)<.01: m[0],m[3]='p_murek_e',31.65    # 29,7-33,6
# ---------- rzeczy przy ścianach jadą razem ze ścianą: prostowanie murów przesuwało lico o kilka centymetrów, a lustra i umywalki zostawały w murze albo wisiały przed nim ----------
NIE_=('p_dywan','p_wykl','p_okno','p_drzwi','p_zaslon','p_firan','p_roleta','p_zaluzj','p_schody','p_listwa','p_plafon','p_zyrandol','p_skrzydlo','p_parapet','p_opaska','p_kwiat','p_palma')
NA_=('p_lustro','p_kinkiet','p_obrazek','p_zegar','p_numer','p_mapa','p_tablic','p_recznik','p_umywalk','p_plakat','p_gasnic','p_pisuar')
def doscian(k,r):
    n=0
    for q in r['m']:
        if q[0] not in WY or q[0].startswith(NIE_) or q[4]%90: continue
        a=WY[q[0]]; h=math.radians(q[4]); c,s_=round(math.cos(h)),round(math.sin(h))
        for w in r['S']:
            P=[(q[1]+u*c+v*s_,q[3]-u*s_+v*c) for u in(a[0],a[3]) for v in(a[2],a[5])]; x0,x1=min(p[0] for p in P),max(p[0] for p in P); z0,z1=min(p[1] for p in P),max(p[1] for p in P)
            po=w['s'] in 'ns'; m=(x0+x1)/2 if po else (z0+z1)/2; zn=1 if w['s'] in 'se' else -1
            if not w['a']<m<w['b'] or any(o[0]<m<o[1] and o[2]<q[2]+(a[1]+a[4])/2<o[3] for o in w['h']): continue
            g=(w['c']-(z1 if po else x1)) if zn>0 else ((z0 if po else x0)-w['c']); tyl={0:'s',180:'n',90:'e',270:'w'}[q[4]%360]==w['s']
            if -.05<=g<-.002 or (.012<g<=.06 and tyl and q[0].startswith(NA_)): i_=3 if po else 1; q[i_]=q_(q[i_]+zn*(g-.003)); n+=1
    return n
print('dosunięte do ścian:',sum(doscian(k,r) for k,r in R.items() if k not in('d_dach','hol')))
json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print('poprawki: ok')
