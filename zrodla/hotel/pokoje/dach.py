# DACH: taras z basenem i trzy pomieszczenia w pawilonie. Korzysta z klasy A i narzędzi z parter.py
PS=open('parter.py').read(); exec(PS[:PS.index('# ---------- szatnia')]); exec(PS[PS.index('OL_=lambda'):PS.index('# ---------- przedsionek toalet')])
def reczny(id,n,S,F,o):   # pomieszczenie z podanych ścian: S=[(strona, c, a, b, otwory)]
    s=A.__new__(A); S_=[dict(s=k,c=c,a=a,b=b,h=h,ot=0) for k,c,a,b,h in S]; bb=[min(f[0] for f in F),max(f[1] for f in F),min(f[2] for f in F),max(f[3] for f in F)]
    s.r=dict(S=S_,F=F,bb=bb,m=[],id=id,n=n,o={**dict(cw=.10,h=2.40,zp=0,ob=-35,pw=.03,oram='s-olejna-biala',dr='s-olejna-biala'),**o}); s.x0,s.x1,s.z0,s.z1=bb; OUT.append(s.r); return s
otwd=lambda a,b,h=2.28:[a,b,0,h,'d',0]
F=[[.25,24.95,.25,4.67],[.25,12.67,4.67,22.7],[.35,12.67,22.7,24.33],[22.33,24.95,4.67,8.65],[22.33,46.95,8.65,11.87],[40.33,46.95,11.87,24.33],[.35,46.95,24.33,27.3],[.35,10.675,27.3,29.7],[.25,7.6,29.7,33.35],[7.6,10.675,29.7,30],[14.525,17.7,27.3,33.35],[22.4,46.95,27.3,33.35]]
S_=[('n',.25,.25,24.95,[]),('e',24.95,.25,8.65,[]),('n',8.65,24.95,46.95,[]),('e',46.95,8.65,33.35,[]),('s',33.35,22.4,46.95,[]),('s',33.35,.25,7.6,[]),('w',.25,.25,22.7,[]),('w',.25,29.7,33.35,[]),('w',.35,22.7,29.7,[otwd(23.6,24.9,2.2),otwd(27.5,28.8,2.2)]),
 ('e',7.6,30,33.35,[]),('s',30,7.6,10.675,[otwd(8.4,9.41)]),('e',10.675,27.3,30,[otwd(27.55,28.56)]),('s',27.3,10.675,14.525,[]),('w',14.525,27.3,33.35,[]),('s',33.35,14.525,17.7,[otwd(15.3,16.9,2.2)]),('e',17.7,27.3,33.35,[]),('s',27.3,17.7,22.4,[otwd(18.2,19.21),otwd(20.6,21.61)]),('w',22.4,27.3,33.35,[])]
s=reczny('d_dach','Dach z basenem',S_,F,dict(f='s-plyty-taras',w='s-tynk',c=None,h=1.1,bezs=1,ob=35)); R=random.Random(34); L_={}; s.lic=lambda k:L_[k]
for i in range(3): s.d('p_murek_a',4.2+8.4*i,.25,180); s.d('p_murek_b',28.867+7.3333*i,8.65,180); s.d('p_murek_a',4.2+8.4*i,33.35,0); s.d('p_murek_b',28.867+7.3333*i,33.35,0); s.d('p_murek_a',46.95,12.85+8.23*i,90)
for i in (0,1,2,3): s.d('p_murek_a',.25,4.2+8.4*i,270)
s.d('p_murek_a',24.95,4.2,90)
for n in ('p_windy_d','p_pawilon_d','p_donice_d','p_basen','p_woda_b'): s.d(n,0,0,0,-1.95 if n=='p_basen' else 0)
s.d('p_pergola',32.3,30,0); s.d('p_bar_daszek',44.55,22.75,0); s.d('p_lina_b',17.5,12.2,0,.095)
for x in (25.3,38.7): s.d('p_drabinka',x,24.12,0,-1.05); s.d('p_drabinka',x,12.08,180,-1.05)
# leżaki: taras słoneczny w sześciu grupach po trzy, pod pergolą dwa rzędy; każdy trochę inaczej ustawiony, materace, ręczniki i drobiazgi tylko na niektórych
def lezak(x,z,r=0):
    i=s.d('p_lezak',x+R.uniform(-.04,.04),z+R.uniform(-.08,.08),r+R.choice([0,0,0,-3,2,4])); m=s.r['m'][i]; q=R.random()
    if q<.50: s.d('p_materac_'+('a' if q<.32 else 'b'),m[1],m[3],m[4],.0005)
    elif q<.68: s.d('p_recznik_l',m[1],m[3],m[4],.0005)
    if q<.50 and R.random()<.25: h=math.radians(m[4]); s.d('p_reczniki',m[1]-.55*math.sin(h)*1,m[3]-.55*math.cos(h),m[4]+90,.3935) if 0 else None
    return i
for k,z in enumerate((2.6,5.8,9.0,12.2,15.4,18.6)):
    for g,x in enumerate((1.25,2.55,3.85)): lezak(x,z)
    for g,x in enumerate((6.55,7.85,9.15)): lezak(x,z)
    for x in ((1.90,8.50),(3.20,7.20),(1.90,7.20))[k%3]:
        t=s.d('p_stolik_d',x,z-.10+R.uniform(-.1,.1),R.randrange(360))
        if R.random()<.6: s.na(t,R.choice(['p_szkl','g_kapelusz','p_kiel','p_gazeta_a']),0,0,R.randrange(360))
    if k%2==0: s.d('p_parasol_d',(3.20,8.50,3.20)[k//2] if k!=2 else 8.50,z+.72 if 0 else z+.95,0)
for z in (28.35,31.25):
    for i in range(12):
        x=23.98+i*1.45; lezak(x,z)
        if i%4==1: t=s.d('p_stolik_d',x+.725,z,0); (R.random()<.7 and s.na(t,R.choice(['p_szkl','p_kiel','p_gazeta_a']),0,0,40))
s.d('p_klapki',4.60,7.0,20); s.d('p_klapki',24.75,29.72,-160); s.d('p_klapki',11.9,20.3,95); s.d('g_torba',10.05,9.6,12)
# sucha część: ławki, brodzik i natryski przy przejściu do wody
s.d('p_brodzik',9.35,24.80,0); s.d('p_woda_n',9.35,24.80,0); [s.d('p_natrysk_d',x,22.56,180) for x in (6.10,7.55)]
[s.d('p_lawka_d',x,33.05,0) for x in (2.0,5.2)]; s.d('p_lawka_d',.65,26.2,270); s.d('p_kosz_h',7.2,32.95,0)
# bar i stoliki z widokiem
B=[s.d('p_bar_d',43.45,z,90) for z in (20.55,22.75,24.95)]; G=[s.d('p_regal_d',46.10,z,90) for z in (20.55,22.75,24.95)]
for z,r in ((19.95,85),(20.85,98),(22.3,90),(23.6,80),(24.6,95),(25.5,102)): s.d('p_hoker_d',42.62,z,r)
for g,i in enumerate(G):
    for y in (.940,1.392):
        u=-.95+R.random()*.15
        while u<.95:
            if abs(u)>.09 and (y>1 or R.random()<.6): s.na(i,R.choice(['p_but1','p_but2','p_but3','p_szkl','p_szkl'] if y>1 else ['p_kiel','p_szkl','p_but2']),u,.04,R.randrange(-15,15),y)
            u+=R.uniform(.10,.15) if R.random()<.75 else R.uniform(.25,.4)
s.na(B[0],'p_szkl',.30,-.10); s.na(B[1],'p_patera',-.40,.0); s.na(B[1],'p_szkl',.35,-.12); s.na(B[2],'p_radio',.45,.05); s.na(B[2],'p_kiel',-.30,-.1)
for k,(x,z) in enumerate([(x,z) for z in (10.55,13.35,16.15) for x in (43.70,45.80)]):
    t=s.d('p_stol_d',x,z,0)
    for j,(dx,dz,r) in enumerate(((0,-.74,180),(0,.74,0),(-.74,0,270))):
        if (k,j) in ((1,2),(2,1),(4,2),(5,2),(3,2)): continue
        s.d('p_krzeslo_d',x+dx*R.uniform(1,1.12),z+dz*R.uniform(1,1.10),r+R.uniform(-8,8))
    if k!=2: s.na(t,('p_szkl','p_wazon','p_szkl','p_kiel','p_wazon','p_szkl')[k],.05,-.06); (k%2==0 and s.na(t,'p_szkl',-.16,.1))
s.d('p_parasol_d',44.75,11.95,0); s.d('p_parasol_d',44.75,14.75,0)
# ratownik w narożniku, z którego widzi obie części basenu; ławki przy murku, koła ratunkowe, zieleń, latarenki
s.d('p_ratownik',23.95,7.55,135); [s.d('p_lawka_d',x,9.05,180) for x in (27.4,31.2,35.0,38.8)]
L_['w']=22.4; s.wisi('p_kolo_r','w',28.0,1.0); L_['s']=27.3; s.wisi('p_kolo_r','s',20.0,1.0); L_['e']=10.675; s.wisi('p_zegar_h','e',29.35,1.85); L_['s']=22.2 
for x in (9.45,11.55,13.65,15.75): s.d('p_zielen_a',x,.68,R.choice([0,180]),.4805)
for z in (4.0,10.4,16.8): s.d('p_zielen_a',5.15,z,90,.4805)
s.d('p_zielen_b',10.10,22.64,90,.5305); s.d('p_zielen_b',10.285,26.745,90,.5305)
for x,z in ((.75,.75),(18.6,.80),(24.4,.80),(25.6,9.15),(41.2,9.15),(46.4,18.3),(46.4,27.6),(12.6,26.75),(17.2,26.6),(.75,20.9),(22.9,32.8)): s.d('p_lampa_d',x,z,0)
s.d('p_pilka_p',19.4,8.1,0,.111); s.d('p_kolo_p',15.3,9.7,0,.111)
# ---------- toalety ----------
for id,n,x0,x1,d,var,w_,pi_ in (('d_wc_m','Toaleta męska na dachu',17.9,20.0,(18.2,19.21),'n','blekit',1),('d_wc_k','Toaleta damska na dachu',20.1,22.2,(20.6,21.61),'p','piasek',0)):
    s=reczny(id,n,[('n',27.5,x0,x1,[otwd(*d)]),('s',33.35,x0,x1,[]),('w',x0,27.5,33.35,[]),('e',x1,27.5,33.35,[])],[[x0,x1,27.5,33.35]],dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,ob=-55)); v='_'+var; a=x0+.402+.03
    for k in (0,1): x=a+.822*k; s.d('p_kabina'+v,x,33.35-1.503,0); s.d('p_wc'+v,x,33.35-.004-WY['p_wc'+v][5],0)
    for z in (29.0,29.95): s.sc('p_umywalka'+v,'e',z,luz=-.004); s.wisi('p_lustro','e',z,1.30)
    s.wisi('p_recznik'+v,'e',30.75,1.25)
    if pi_: [s.wisi('p_pisuar','w',z,0) for z in (29.6,30.4)]
    else: pass
    s.d('p_kosz_h',x1-.27,31.5-.25,0); s.d('p_plafon',(x0+x1)/2,29.8,0,2.40)
# ---------- ręczniki i ratownik ----------
s=reczny('d_reczniki','Ręczniki i ratownik',[('n',30.15,7.75,10.675,[otwd(8.4,9.41)]),('s',33.35,7.75,10.675,[[8.2,10.2,1.7,2.2,'o',0]]),('w',7.75,30.15,33.35,[]),('e',10.675,30.15,33.35,[])],[[7.75,10.675,30.15,33.35]],{**OL_('niebieska'),'ob':-35})
for k,z in enumerate((30.86,32.27)):
    i=s.sc('p_regal_po','e',z,luz=.012)
    for y in (.1405,.5005,.8605,1.2205,1.5805):
        for u in (-.40,.0,.40):
            if R.random()<.78: s.na(i,'p_reczniki' if R.random()<.8 or y>1.5 else 'p_rolka',u+R.uniform(-.03,.03),0,R.randrange(-5,6),y)
b=s.sc('p_biurko_j','w',31.35,luz=.02); s.d('p_krzeslo',8.72,31.35,90); s.na(b,'p_radio',-.30,.05); s.na(b,'p_kubek',.10,-.05); s.wisi('p_zegar_h','w',31.35,1.75); s.d('p_kosz_b',8.25,32.75,0); s.wisi('p_kolo_r','w',32.55,1.15); s.d('p_plafon',9.2,31.7,0,2.40)
# ---------- najwyższa klatka schodowa: wyjście na dach, zejście, bez schodów w górę ----------
s=reczny('d_schody','Schody',[('n',27.025,10.925,14.275,[]),('s',33.3,10.925,14.275,[]),('w',10.925,27.025,33.3,[otwd(27.55,28.56)]),('e',14.275,27.025,33.3,[])],[[10.9,14.3,27.0,28.4],[10.9,12.5,28.4,33.3]],dict(f='s-lastryko-prl',w='s-tynk',c=None,h=3.0,oram='p-orzech',dr='p-orzech'))
[s.d(k,12.6,28.4,0) for k in ('p_schody_s','p_schody_d')]; s.r['S'][0].update(l='s-boazeria-sosna',lh=1.0,lt='p-jesion'); s.wisi('p_gasnica','n',11.32,1.06); s.d('p_kwiat',11.42,32.70,0); s.d('p_plafon',12.6,27.7,0,2.98)
for r in OUT: r['o'].setdefault('oram','s-olejna-biala')
JS=json.load(open('pokoje.json')); G=[g for g in JS if g[0]=='Dach']
if not G: JS.insert([g[0] for g in JS].index('Pierwsze piętro')+1,['Dach',[]]); G=[g for g in JS if g[0]=='Dach']
G[0][1]=OUT; json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print(len(OUT),'pokoi',{r['id']:len(r['m']) for r in OUT})
