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
json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print('poprawki: ok')
