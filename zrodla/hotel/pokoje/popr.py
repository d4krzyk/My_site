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
json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print('poprawki: ok')
