# PARTER: szatnia, kiosk, biura, bar, kawiarnia, fryzjer, toalety, kuchnia. Układ mebli i rzeczy -> grupa „Parter” w pokoje.json (hol zostaje z hol3/uklad.py)
# Rzecz: [id, x, y, z, obrót, (pochylenie)]; przód patrzy w −z, obrót 90 w −x, 180 w +z, 270 w +x.
import json,math,random,re
import pokoje as PK
from pokoje import pokoj
src=open('goscie.py').read().split('\n'); i=[k for k,l in enumerate(src) if l.startswith('class R_')][0]; j=next(k for k in range(i+1,len(src)) if src[k] and not src[k][0].isspace() and src[k][0]!='#')
WY=json.load(open('wym.json')); q_=lambda x:round(float(x),3); K={}; exec('\n'.join(src[i:j]))
W0=PK.P['0']['W']; PK.P['0']['W']=[w for w in W0 if not (w['e']==0 and w['t'] in(.05,.06) and w['c']<12.5 and w['b']<12.6)]   # ścianki kabin są meblem (p_kabina)
OUT=[]
class A:
    def __init__(s,id,n,x,z,o): r=pokoj('0',x,z,{}); r['S']=[w for w in r['S'] if w['b']-w['a']>.06]; r['m']=[]; r['id']=id; r['n']=n; r['o']={**dict(f='s-lastryko-plyty',w='s-tynk',c='p-orzech',cw=.10,h=3.34,zp=0,ob=-35,pw=.030,oram='p-orzech',dr='p-orzech'),**o}; s.r=r; b=r['bb']; s.x0,s.x1,s.z0,s.z1=b; OUT.append(r)
    def lic(s,k): return {q['s']:q['c'] for q in s.r['S']}[k]
    def d(s,id,x,z,r=0,y=0,t=0): s.r['m'].append([id,q_(x),round(float(y),4),q_(z),int(round(r))%360]+([round(t,2)] if t else [])); return len(s.r['m'])-1
    def sc(s,id,k,t,y=0,luz=None):   # plecami do ściany k; t: środek wzdłuż ściany
        luz=(.066 if s.r['o'].get('l') and s.r['o'].get('lt') else .028) if luz is None else luz; b=WY[id][5]+luz; c=s.lic(k)
        x,z,r={'n':(t,c+b,180),'s':(t,c-b,0),'e':(c-b,t,90),'w':(c+b,t,270)}[k]; return s.d(id,x,z,r,y)
    def wisi(s,id,k,t,y): return s.sc(id,k,t,y,-WY[id][5]+.0)
    def na(s,i,id,u=0,v=0,rot=0,y=None,t=0):   # na meblu nr i, w jego układzie: u w prawo, v do tyłu
        a=s.r['m'][i]; h=math.radians(a[4]); return s.d(id,a[1]+u*math.cos(h)+v*math.sin(h),a[3]-u*math.sin(h)+v*math.cos(h),a[4]+rot,a[2]+(WY[a[0]][4] if y is None else y)+.0005,t)
    okna=R_.okna; zajete=R_.zajete
    def R_(s,f,*a,**k):
        r=s.r['m']; s.d=lambda id,x,y,z,rot,t=0:r.append([id,q_(x),round(float(y),4),q_(z),int(rot)%360]+([t] if t else [])); getattr(R_,f)(s,*a,**k); del s.d
    def okn(s,**k):
        n=len(s.r['m']); s.R_('okna',**k)
        for m in s.r['m'][n:]:
            if 'okno' in m[0] and s.r['o'].get('lt'): h=math.radians(m[4]); m[1]=q_(m[1]-.064*math.sin(h)); m[3]=q_(m[3]-.064*math.cos(h))   # firanka wisi przed listwą lamperii
            if m[0]=='p_okno_tylne' and s.r['id']=='kawiarnia': m[0]='p_okno_boczne'
def towar(s,i,ys,seed,pom=()):   # rzędy towaru na półkach: na każdej inny dobór i inne przerwy
    R=random.Random(seed)
    for j,y in enumerate(ys):
        L=['p_rzad_a','p_rzad_b','p_rzad_c','p_rzad_d','p_rzad_e']; R.shuffle(L); x=-.565+R.uniform(0,.03)
        for n in L+L:
            w=WY[n][3]-WY[n][0]
            if WY[n][4]>.27 or R.random()<.12: x+=R.uniform(.05,.12); continue
            if x+w>.565: continue
            s.na(i,n,x+w/2,-.150-WY[n][2]+.004,0,y); x+=w+R.uniform(.02,.07)
def okladki(s,i,seed):
    R=random.Random(seed)
    for j in range(4):
        x=-.47+R.uniform(0,.03)
        while x<.45:
            if R.random()<.86: s.na(i,'p_okl_'+R.choice('abcd'),x,.0362,-90,.560+j*.345+.0058,-15)
            x+=.185
LAT=dict(l='s-boazeria-ciemna',lh=.96,lt='p-orzech')
# ---------- szatnia ----------
s=A('szatnia','Szatnia',3,2,dict(LAT,ob=145)); i=s.sc('p_lada_s','e',1.65,luz=.012); R=random.Random(4)
s.na(i,'p_walizka_g',-.33,.0,90,.4945) if WY['p_walizka_g'][4]<.36 else None
# każdy stojak zapełniony inaczej: własny dobór ubrań, luki, puste ramiączka i kierunek; obok siebie nigdy nie ma dwóch takich samych; „-” to luka, „_” puste ramiączko
rz=[(1.42,.70,'gafck_hd-ij',1),(3.28,.70,'n-n_i--e_m',-1),(1.42,2.22,'h-obgelda-k_',1),(3.28,2.22,'_j_c--fbm-g',-1),(1.42,3.90,'--k_a-i',1),(3.28,3.90,'l-dgho_ejac',-1)]
POL=[(('g_kapelusz',-.55,12),('p_uszanka',-.18,-20),('p_szalik',.52,8)),(('p_szalik',-.30,-14),('p_beret',-.02,0)),(('p_beret',.62,30),),(('g_kapelusz',.10,-35),('g_kapelusz',.56,20),('p_beret',-.58,0)),(),(('p_uszanka',-.62,15),('p_szalik',.05,95))]
GR={'h':.170,'i':.142,'m':.142,'n':.150,'j':.160,'l':.160,'f':.158,'o':.158,'_':.075,'k':.172}
for (x,z,ub,kier),pol in zip(rz,POL):
    k=s.d('p_stojak_p',x,z,0); u=-.82; ob=R.uniform(-5,5); pop=0
    for c in ub:
        if c=='-': u+=R.uniform(.10,.20); pop=0; continue
        g=GR.get(c,.136); u+=(g+pop)/2+R.uniform(.004,.022) if pop else g/2; pop=g
        if u>.79: break
        ob=max(-13,min(13,ob*.55+R.uniform(-7,7))); s.na(k,'p_ramiaczko' if c=='_' else 'p_palto_'+c,u,0,90*(kier if R.random()<.78 else -kier)+ob,1.660)
    for id,a,o in pol: s.na(k,id,a,0,o,1.8725)
s.d('g_torba',4.55,.62,8)
s.wisi('p_tablica_n','n',5.95,1.30); s.sc('p_krzeslo','n',5.10); s.wisi('p_kalendarz','s',5.10,1.45); s.d('p_plafon',2.4,1.45,0,3.34); s.d('p_plafon',5.7,2.4,0,3.34)
# ---------- kiosk ----------
s=A('kiosk','Kiosk',3,6,dict(LAT,w='s-boazeria-ciemna',l=None,lt=None,ob=145)); i=s.sc('p_lada_s','e',6.10,luz=.012); s.na(i,'p_liczydlo',-.30,.02,90); s.na(i,'p_stos_g',.38,.03,90)
s.na(i,'p_stos_g',-.44,.0,90,.4945); s.na(i,'p_pudelko_a',.17,.0,10,.4945)
P6=[.440+a*.318+.0245 for a in range(5)]
for a,(k,t) in enumerate((('s',5.90),('s',4.66),('s',3.42),('n',4.92),('n',3.68))): n=s.sc('p_polka_k',k,t); towar(s,n,P6 if a!=2 else P6[1:],20+a)
g=s.sc('p_regal_g','w',5.90,luz=.075); okladki(s,g,7)
s.d('p_krzeslo',5.98,6.10,276); s.d('p_pudelko_a',2.30,6.95,6); s.d('p_pudelko_c',2.62,6.93,-9); s.d('p_pudelko_b',2.30,6.95,14,.1285); s.d('p_polkola',6.55,6.10,90,3.34); s.d('p_plafon',3.6,5.9,0,3.34)
# ---------- wymiana walut i kasa ----------
OL=dict(l='s-olejna-piasek',lh=1.45,lt=None)
s=A('wymiana','Wymiana walut',19.5,2,dict(OL,f='s-linoleum-s',ob=35)); i=s.sc('p_lada_s','w',2.10,luz=.012); s.na(i,'p_papiery',-.28,.02,80); s.na(i,'p_dlugopis',.05,-.02,30); s.na(i,'p_pudelko_a',.18,.0,0,.4945); s.na(i,'p_pudelko_c',-.38,.0,4,.4945)
s.d('p_fotel_b',19.02,2.16,82); b=s.sc('p_biurko_s','e',2.05); s.na(b,'p_kasa',-.42,.10); s.na(b,'p_liczydlo',.06,-.12,-8); s.na(b,'p_telefon',.64,.14,-15); s.na(b,'p_papiery',.40,-.14,6)
a=s.sc('p_szafa_a','n',18.90); 
for u,c,y in ((-.36,'a',.7435),(-.28,'a',.7435),(-.20,'c',.7435),(.22,'b',.7435),(-.34,'c',1.1235),(-.26,'b',1.1235)): s.na(a,'p_segr_'+c,u,-.02,0,y)
s.sc('p_krzeslo','n',20.35); s.wisi('p_wieszak_h','s',18.70,1.55); s.wisi('p_kalendarz','e',3.50,1.45); s.d('p_plafon',19.7,2.6,0,3.34)
s=A('kasa','Kasa hotelu',23,2,dict(OL,f='s-linoleum-s',ob=35)); s.sc('p_sejf','n',24.22); a=s.sc('p_szafa_a','n',22.35)
for u,c,y in ((-.36,'b',.7435),(-.28,'b',.7435),(-.20,'b',.7435),(-.12,'c',.7435),(.30,'a',1.1235),(.22,'a',1.1235)): s.na(a,'p_segr_'+c,u,-.02,0,y)
b=s.d('p_biurko_s',23.35,2.95,0); s.d('p_fotel_b',23.35,2.16,176); s.d('p_krzeslo',23.85,3.72,-12); s.na(b,'p_lampa_b',.66,.18,-25); s.na(b,'p_maszyna',-.52,.02,-14); s.na(b,'p_papiery',.02,-.12,4); s.na(b,'p_telefon',.48,-.18,-20); s.wisi('p_kalendarz','w',2.60,1.45); s.d('p_plafon',23.3,3,0,3.34)
s.sc('p_kwiat','s',24.40); s.okn()
# ---------- biuro recepcji ----------
s=A('biuro','Biuro recepcji',21,7,dict(OL,f='s-parkiet',a={'s':'s-mata'},ob=35)); s.r['o']['a']={}
for w in s.r['S']:
    if w['s']=='s': w['w']='s-mata'
for k in (1,0):
    b=s.sc('p_biurko_s','e',6.74,luz=.135) if k else s.sc('p_biurko_s','s',20.95,luz=.03); s.d('p_fotel_b',*((23.46,6.78,262) if k else (20.87,7.42,166)))
    if k: s.na(b,'p_lampa_b',.66,.20,30); s.na(b,'p_maszyna',-.02,-.02,6); s.na(b,'p_papiery',-.40,-.10,-8); s.na(b,'p_kubek',.40,.10,40)
    else: s.na(b,'p_lampa_b',-.66,.20,-30); s.na(b,'p_telefon',.55,.12,-18); s.na(b,'p_papiery',.05,-.12,5); s.na(b,'p_segr_a',-.30,.14,0); s.na(b,'p_segr_b',-.38,.14,0)
for a_,x in enumerate((21.25,22.24)):
    a=s.sc('p_szafa_a','n',x); R=random.Random(30+a_)
    for y in (.7435,1.1235):
        u=-.385+R.random()*.1
        while u<.36:
            if R.random()<(.80,.35,.6)[a_]: s.na(a,'p_segr_'+R.choice('aabcc'),u,-.02,0,y); u+=.076
            else: u+=R.uniform(.08,.2)
s.wisi('p_wieszak_h','n',18.80,1.55); s.na(len(s.r['m'])-1,'p_palto_b',.0,-.14,90,.02) if 0 else None; s.wisi('p_kalendarz','s',21.62,1.35); s.wisi('p_obraz','s',20.55,1.50); s.sc('p_kwiat','s',18.45); s.d('p_plafon',21.4,7.2,0,3.34); s.okn()
# ---------- kierownik ----------
s=A('kierownik','Gabinet kierownika',21,10,dict(LAT,f='s-jodelka',w='s-tapeta-paski-z',ob=35)); b=s.d('p_biurko_s',22.75,11.05,180); s.d('p_fotel_b',22.72,11.86,-4)
s.na(b,'p_lampa_b',-.66,.18,30); s.na(b,'p_telefon',.58,-.10,-20); s.na(b,'p_papiery',-.02,-.12,-5); s.na(b,'p_dlugopis',.24,-.10,20); s.na(b,'p_kubek',.40,.16,60)
s.d('p_krzeslo',22.30,10.22,172); s.d('p_krzeslo',23.18,10.24,186)
for x in (18.62,19.66): s.sc('p_regal','n',x)
s.R_('ksiazki',.62)
a=s.sc('p_szafa_a','n',20.90)
for u,c,y in ((-.38,'b',.7435),(-.30,'b',.7435),(-.22,'b',.7435),(-.14,'b',.7435),(.36,'c',.7435),(-.36,'a',1.1235),(.02,'c',1.1235),(.10,'c',1.1235)): s.na(a,'p_segr_'+c,u,-.02,0,y)
f=s.sc('p_sofa2_g','s',19.75); s.sc('p_kwiat','s',18.42); s.sc('p_kwiat','s',24.38); s.wisi('p_obraz','s',19.75,1.50); s.wisi('p_zegar_h','s',22.75,1.95); s.wisi('p_kalendarz','w',9.45,1.45); s.d('p_plafon',21.4,10.6,0,3.34); s.okn()
# ---------- bar nocny ----------
MAH=dict(l='s-boazeria-ciemna',lh=.96,lt='p-mahon',c='p-mahon',oram='p-mahon',dr='p-mahon')
s=A('bar','Bar nocny',3,15,dict(MAH,f='s-parkiet',w='s-tynk-granat',ob=35)); L=[]
for z in (13.95,15.15,16.35): L.append(s.d('p_lada',2.17,z,270))
for z in (13.75,14.50,15.24,16.06,16.62): s.d('p_hoker',3.05,z,[4,-9,14,0,-20][int((z-13.75)/.72)])
b=s.sc('p_szafka_b','w',15.18); f=s.sc('p_lodowka','w',16.72); m=s.wisi('p_barek_m','w',15.28,1.22); s.b=(L,b,m)
R=random.Random(12)
BB=[]
for y in (.0725,.4075,.7425):
    u=-.93+R.random()*.1
    while u<.95:
        q=R.random(); n=R.choice(['p_but1','p_but2','p_but3']) if q<.7 else 'p_szkl' if q<.88 else 'p_kiel'; 
        if u<.95 and y+WY[n][4]<(.38 if y<.1 else .715 if y<.5 else 1.07): s.na(m,n,u,-.09,R.uniform(-15,15),y)
        u+=R.uniform(.085,.12) if R.random()<.8 else R.uniform(.18,.3)
s.na(b,'p_szkl',-.70,-.02); s.na(b,'p_szkl',-.61,.03); s.na(b,'p_szkl',-.63,-.07); s.na(b,'p_kiel',-.40,.0); s.na(b,'p_kiel',-.31,.02); s.na(b,'p_telefon',.62,.0,12); s.na(b,'p_but2',.16,.04)
s.na(L[0],'p_kiel',.10,-.12); s.na(L[1],'p_szkl',-.28,-.15); s.na(L[1],'p_but3',-.12,-.05); s.na(L[2],'p_kiel',.22,-.14); s.na(L[2],'p_patera',-.25,.02)
for x,w in ((4.35,'n'),(6.10,'n')): s.sc('p_sofa2_w',w,x)
s.sc('p_sofa2_w','s',4.35)
T=[s.d('p_stolik_b',4.35,14.18),s.d('p_stolik_b',6.12,14.12,20),s.d('p_stolik_b',4.35,16.80,10),s.d('p_stolik_b',6.28,17.60,0)]
s.d('p_puf_w',3.70,14.36,15); s.d('p_puf_w',4.94,14.52,-20); s.d('p_puf_w',4.98,16.58,30); s.d('p_puf_w',5.64,17.52,-8); s.d('p_puf_w',6.20,16.92,20)
s.na(T[0],'p_kiel',.08,-.05); s.na(T[0],'p_kiel',-.12,.08); s.na(T[1],'p_szkl',.05,.10); s.na(T[2],'p_but1',-.05,.05); s.na(T[2],'p_kiel',.12,-.04); s.na(T[2],'p_kiel',-.14,-.10)
for x,w in ((3.35,'n'),(5.22,'n'),(3.35,'s'),(5.35,'s')): s.wisi('p_kinkiet',w,x,1.62)
s.wisi('p_ryby','s',4.35,1.62); s.sc('p_kwiat','w',17.95); s.okn(zas='p_okno_waskie',grzej=False); s.r['m'][-1][3]=13.48; [s.d('p_plafon',x,z,0,3.34) for x,z in ((2.3,15.1),(5.1,13.9),(5.1,17.1))]
# ---------- kawiarnia ----------
JES=dict(l='s-boazeria-sosna',lh=.96,lt='p-jesion',c='p-jesion',oram='p-jesion',dr='d-jesion')
s=A('kawiarnia','Kawiarnia',21,17,dict(JES,w='s-tynk',f='s-lastryko-plyty',ob=-145)); R=random.Random(5)
def stol(x,z,ile):
    t=s.d('p_stol4_l',x,z)
    for k,(a,b,r) in enumerate(((0,-.70,180),(.70,0,90),(0,.70,0),(-.70,0,270))):
        if k in ile: g=R.uniform(-.03,.07); s.d('p_krzeslo_lg' if (k+int(x*7+z))%2 else 'p_krzeslo_l',x+a*(1+g),z+b*(1+g),r+R.uniform(-7,7))
    return t
T=[stol(23.45,13.76,(0,1,2,3)),stol(23.45,16.28,(0,2,3)),stol(23.45,18.82,(0,1,2,3)),stol(20.85,13.80,(0,1,2,3)),stol(20.85,16.00,(1,2,3)),stol(20.85,18.12,(0,1,2,3))]
s.na(T[0],'p_filizanka',.22,.0); s.na(T[0],'p_filizanka',-.05,-.24,40); s.na(T[1],'p_wazon',.0,.0); s.na(T[2],'p_filizanka',.0,.25,80); s.na(T[2],'p_gazeta_b',.24,-.10,20,None,90) if 0 else None; s.na(T[3],'p_wazon',.05,.05); s.na(T[4],'p_filizanka',-.22,.02,10); s.na(T[4],'p_filizanka',.24,.05,70); s.na(T[5],'p_wazon',-.04,.02)
L=[s.d('p_lada_j',x,20.60) for x in (18.75,19.95)]; w=s.d('p_witryna',21.17,20.60)
s.na(w,'p_ciasto_a',-.36,-.03,0,.7605); s.na(w,'p_ciasto_b',.02,-.03,40,.7605); s.na(w,'p_ciasto_c',.36,.02,0,.7605); s.na(w,'p_paczki',-.30,.05,0,1.0505); s.na(w,'p_ciasto_a',.08,.04,120,1.0505)
s.na(L[1],'p_kasa',.22,-.012,180); s.na(L[0],'p_filizanka',.44,-.05,30); g=s.na(L[0],'p_gablotka',-.02,.03)
for y,(u,k) in ((.0345,(-.14,'p_paczki')),(.0345,(.14,'p_kubek')),(.2155,(-.16,'p_sloik_a')),(.2155,(-.02,'p_sloik_b')),(.2155,(.13,'p_sloik_a')),(.3955,(-.12,'p_pudelko_a'))) if 0 else ((.0345,(-.10,'p_paczki')),(.0345,(.15,'p_sloik_b')),(.2155,(-.16,'p_sloik_a')),(.2155,(-.02,'p_sloik_b')),(.2155,(.13,'p_sloik_a')),(.3955,(-.17,'p_kubek')),(.3955,(-.03,'p_kubek')),(.3955,(.13,'p_kubek'))): s.na(g,k,u,.0,0,y)
s.wisi('p_cennik','s',19.10,1.62)
b=s.sc('p_szafka_j','s',19.10); c=s.sc('p_szafka_j','s',20.99); s.na(b,'p_ekspres',.35,.018); s.na(b,'p_filizanka',-.30,-.05); s.na(b,'p_filizanka',-.44,-.04,60); s.na(b,'p_filizanka',-.37,.06,20); s.na(b,'p_waga',-.74,.0) if 0 else None; s.na(c,'p_dzbanek',-.60,.0); s.na(c,'p_radio',.50,.02) 
m=s.wisi('p_barek_j','s',20.99,1.28); 
for y,u0,n_,k in ((.0725,-.92,9,'p_filizanka'),(.4075,-.90,5,'p_sloik_a'),(.7425,-.90,4,'p_kubek'),(.4075,.10,4,'p_sloik_b'),(.7425,.0,6,'p_szkl')):
    for q in range(n_):
        if R.random()<.85: s.na(m,k,u0+q*(.135 if k!='p_szkl' else .09),-.10,R.uniform(-40,40),y)
s.sc('p_kwiat','n',18.36); s.wisi('p_wieszak_l','w',17.75,1.55 if WY['p_wieszak_l'][4]<.6 else 0); s.sc('p_kwiat','w',19.55); s.wisi('p_zegar_h','s',22.75,2.20); s.okn(); [s.d('p_kula',x,z,0,3.34) for x,z in ((20.85,13.8),(23.45,13.76),(20.85,18.12),(23.45,18.82),(18.75,20.6),(20.55,20.6))]
# ---------- fryzjer ----------
s=A('fryzjer','Fryzjer',3,20,dict(l='s-plytki-blekit',lh=1.32,lt=None,c=None,f='s-linoleum-r',ob=145)); F=['p_flakon_a','p_flakon_b']; R=random.Random(3)
for k,x in enumerate((1.75,3.55,5.35)):
    c=s.sc('p_konsola_f','s',x,0,.003); s.d('p_fotel_fr',x+(0,.03,-.04)[k],21.12,(180,196,171)[k])
    for u in ((-.42,-.33,.30),(-.38,.36,.45),(-.44,.10,.40))[k]: s.na(c,R.choice(F),u,R.uniform(-.03,.05),R.uniform(-30,30),.7625)
m=s.d('p_myjka',.4+.002+WY['p_myjka'][5],19.55,270); s.d('p_fotel_fr',1.62,19.55,270)
[(s.d('p_suszarka',x,18.475+.28,180),s.d('p_fotel3_r',x,18.475+.96,180)) for x in (2.75,3.75)]
s.wisi('p_recznik_n','w',20.55,1.25); s.sc('p_lawka_h','n',5.55); s.wisi('p_wieszak_h','n',5.55,1.55); s.sc('p_kwiat','n',4.66); s.wisi('p_zegar_h','e',20.90,1.9); s.d('p_plafon',3.5,20.6,0,3.34); s.d('p_plafon',5.6,19.6,0,3.34)
# ---------- toalety ----------
for id,n,z0,var,w_,pi_ in (('wc_m','Toaleta męska',7.475,'n','blekit',1),('wc_k','Toaleta damska',10.06,'p','piasek',0)):
    s=A(id,n,3,z0+1.2,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35)); v='_'+var
    for k in range(3): z=z0+.402+.822*k; s.d('p_kabina'+v,.4+1.503,z,270); s.d('p_wc'+v,.4+.004+WY['p_wc'+v][5],z,270)
    for k in range(2+(1-pi_)): x=(3.10 if pi_ else 2.50)+(.98 if pi_ else .90)*k; s.d('p_umywalka'+v,x,s.lic('n')-WY['p_umywalka'+v][5]+.004,180); s.wisi('p_lustro','n',x,1.30); s.wisi('p_kinkiet_b','n',x,2.06)
    if pi_:
        for x in (2.55,3.30,4.05): s.wisi('p_pisuar','s',x,0)
    s.wisi('p_recznik'+v,'n',(4.86 if pi_ else 5.06),1.25); s.d('p_kosz_h',5.12 if pi_ else 5.15,s.lic('n')+.32 if 0 else s.lic('s')-.30,0); s.d('p_plafon',3.4,z0+1.2,0,3.34)
# ---------- kuchnia kawiarni ----------
s=A('kuchnia_b','Kuchnia kawiarni',21,25,dict(l='s-glazura-biala',lh=2.1,lt=None,c=None,f='s-gres-ceglasty',w='s-tynk',dr='s-olejna-biala',oram='s-olejna-biala',ob=-35,zp=1)); k=s.sc('p_kuchnia','n',20.85,luz=.02); s.sc('p_okap','n',20.85,2.02,.004)
s.na(k,'p_garnek',.00,-.18,20,.899); s.na(k,'p_garnek_b',.58,.17,150,.899); s.na(k,'p_garnek',-.58,.17,80,.899)
s.sc('p_lodowka','n',18.40,luz=.03); s.sc('p_lodowka_b','n',19.13,luz=.03)
z=s.sc('p_zlew','e',25.22,luz=.012); s.d('p_kosz_k',24.55,24.18,90)
t=s.sc('p_stol_r','s',20.35,luz=.012); u=s.sc('p_stol_r','s',21.95,luz=.012); c=s.d('p_stol_r',21.20,25.35,0)
s.na(t,'p_waga',-.45,.05,0,.8755); s.na(t,'p_deska',.25,.02,0,.8755); s.na(u,'p_garnek_b',.35,.05,200,.8755); s.na(u,'p_dzbanek',-.40,.08,0,.8755); s.na(u,'p_garnek',.10,.0,30,.2405); s.na(t,'p_pudelko_c',.40,.0,5,.2405)
s.na(u,'p_talerze',-.02,.08,0,.8755); s.na(u,'p_talerze',-.45,.0,0,.2405); s.na(c,'p_talerze',.08,.12,0,.2405); s.na(c,'p_miska',-.35,.0,0,.2405); s.na(t,'p_miska',-.40,.0,0,.2405); s.na(c,'p_deska',-.40,.0,12,.8755); s.na(c,'p_ciasto_b',.42,.02,0,.8755)
k=s.d('p_skrzynka',18.40,27.55,0); s.d('p_ziemniaki',18.40,27.55,0,.0265); s.d('p_skrzynka',19.02,27.52,6); s.d('p_skrzynka',19.02,27.52,6,.2805)
m=s.wisi('p_listwa_k','s',21.95,1.62); [s.na(m,k,u,-.036-WY['p_listwa_k'][5]*0,0,-.0155) for u,k in ((-.35,'p_chochla'),(-.21,'p_lopatka'),(-.07,'p_chochla'),(.07,'p_widelec'),(.35,'p_lopatka'))]; s.wisi('p_zegar_h','w',26.4,2.2); s.d('p_plafon',21.2,25.3,0,3.34); s.okn(zas=None) if 0 else None
JS=json.load(open('pokoje.json')); G=[g for g in JS if g[0]=='Parter'][0]
def po(): 
    G[1]=[r for r in G[1] if r['id']=='hol']+OUT; json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print(len(OUT),'pokoi',{r['id']:len(r['m']) for r in OUT})
po()
