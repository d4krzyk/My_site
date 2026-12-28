# RESTAURACJA I BARY: restauracja z antresolą (30. i 31. piętro), bufet, gabinety, bar koktajlowy i bufet przy sali balowej (28.), kawiarnia, salon i bar z ciastami (32.), winiarnia (27.), toalety
PS=open('parter.py').read(); exec(PS[:PS.index('# ---------- szatnia')].replace("PK.P['0']['W']=[w for w in W0 if not (w['e']==0 and w['t'] in(.05,.06) and w['c']<12.5 and w['b']<12.6)]","[PK.P[k].update(W=[w for w in PK.P[k]['W'] if not (w['e']==0 and w['t'] in(.05,.06))]) for k in ('21','22','24','25','26')]").replace("def __init__(s,id,n,x,z,o): r=pokoj('0',x,z,{})","def __init__(s,id,n,x,z,o,PI='24',R0=None): r=R0 or pokoj(PI,x,z,dict(kadr=o.pop('kadr')) if 'kadr' in o else {})"))
OR_=dict(l='s-boazeria-ciemna',lh=.96,lt='p-orzech'); JES=dict(l='s-boazeria-sosna',lh=.96,lt='p-jesion',c='p-jesion',oram='p-jesion',dr='d-jesion')
sc=lambda s,c,a,b,h=(),ot=0:dict(s=s,c=c,a=a,b=b,h=[list(q) for q in h],ot=ot)
def sw(s,id,P): [s.d(id,x,z,0,s.r['o']['h']) for x,z in P]
SZ=[26.43+1.584*i for i in range(13)]; sz=lambda i:(SZ[i]-.35,SZ[i]+.35,.2,3.2,'o',1)
def wys(k,x1,okS,n0,n1,rogN,rogS,e):   # sala w wysunięciu: ściany proste, a skośny koniec jest osobnym modelem
    S=[sc('w',25.2,8.75,33.25,[(13.4,20.2,0,3.0,'p',0),(21,29,0,3.0,'p',0)]),sc('n',8.75,25.2,rogN,[sz(i) for i in range(n0,n1)]),sc('s',33.25,25.2,rogS,okS)]
    if rogN<x1: S.append(sc('n',8.75,rogN,x1,ot=1))
    if rogS<x1: S.append(sc('s',33.25,rogS,x1,ot=1))
    S.append(sc('e',x1,8.75,33.25,**e)); return dict(S=S,F=[[25.2,x1,8.75,33.25]],bb=[25.2,x1,8.75,33.25])
# ---- nakryte stoły: krzesła i nakrycia z jednej listy miejsc
KIER=((0,-1,0),(1,0,270),(0,1,180),(-1,0,90))
def stol(s,R,id,x,z,obr=0,kto=(0,1,2,3),krz='p_krzeslo_e',nakr=True,od=.80,pt=.30,dod=(),luz=.05):
    t=s.d(id,x,z,obr); h=math.radians(obr)
    for k in kto:
        a,b,r=KIER[k]; g=od+R.uniform(0,luz); u,v=a*g,b*g; s.d(krz,x+u*math.cos(h)+v*math.sin(h),z-u*math.sin(h)+v*math.cos(h),obr+r+180+R.uniform(-6,6))
        if nakr: i=s.na(t,'p_nakrycie',a*pt,b*pt,r); (nakr=='s' or R.random()<.8) and s.na(i,'p_serwetka',0,0,R.uniform(0,40),.0125)
    for n,u,v,r in dod: s.na(t,n,u,v,r)
    return t
SR=(('p_przyprawy',-.07,.05,20),('p_menu',.07,-.05,-35)); SR2=(('p_przyprawy',.06,.06,-15),('p_wazon',-.05,-.04,0)); SR3=(('p_wazon',0,0,0),)
def loza(s,R,x,z,sg,k):   # loża między tralkami; sg=1: przy ścianie z małym z, stoliki wychodzą w stronę sali
    s.d('p_loza_r',x-.745,z,270); s.d('p_loza_r',x+.745,z,90); t=s.d('p_stol_m_o',x,z,90)
    s.d('p_lampa_fr',x,z,0,1.62); s.na(t,('p_przyprawy','p_wazon')[k%2],-.55*sg,-.15,90); s.na(t,'p_menu',-.55*sg,.15,80)
    if k%3!=1:
        for u,v,r in ((-.28,-.24,0),(.30,-.24,0),(-.28,.24,180),(.30,.24,180))[:4 if k%2==0 else 2]: i=s.na(t,'p_nakrycie',u,v,r); s.na(i,'p_serwetka',0,0,0,.0125)
    else: s.na(t,'p_kiel',.10,-.16); s.na(t,'p_kiel',.16,.14); s.na(t,'p_patera',.0,.0)
# ---------- restauracja ----------
oS=[(26.4+3.6*i,29.7+3.6*i,1.0,2.9,'o',1) for i in range(3)]; r=wys('24',42.45,oS,0,8,38.0,37.0,dict(ot=1)); r['S'][1]['h'][7][2]=1.4
s=A('r_rest','Restauracja z widokiem',0,0,dict(OR_,f='s-wykladzina-zielen',w='s-tynk',su='s-boazeria-ciemna',ob=-35),R0=r); R=random.Random(301)
s.d('p_skos_r',42.45,21.0,0); s.d('p_skos_n',42.45,8.75,0); s.d('p_skos_s',42.45,33.25,0)
XL=[28.10+2.24*i for i in range(5)]
for sg,z0 in ((1,8.75+.13+.81),(-1,33.25-.13-.81)):
    for i,x in enumerate(XL): loza(s,R,x,z0,sg,i+(2 if sg<0 else 0))
    for i in range(6): s.d('p_tralki',XL[0]-1.12+2.24*i,z0,90)
for j,z in enumerate((13.10,16.10,25.90,28.90)):
    for i,x in enumerate((28.60,31.85,35.10,38.35)):
        k=(i+j*3)%5; kt=(0,1,2,3) if k!=3 else (0,2,3)
        stol(s,R,'p_stol_o4',x,z,0,kt,dod=(SR,SR2,SR3,SR,SR2)[k],nakr='s' if j in (0,3) else True)
for z in (12.2,14.7,17.2,19.7,22.3,24.8,27.3,29.8): stol(s,R,'p_stol_o2',41.25,z,0,(0,2),od=.72,pt=.20,dod=(SR3 if int(z)%2 else (('p_kiel',.18,.0,0),('p_kiel',-.17,.03,0),('p_wazon',0,0,0))))
for x in (30.23,33.48,36.73):
    for z in (17.80,24.20): s.d('p_skrz_sans',x,z,0)
f=s.d('p_fortepian',29.0,21.0,90); s.d('p_palma',32.30,21.0,0)
t=s.d('p_stol_o8',36.70,21.0,0)
for a in (-.90,-.30,.30,.90):
    for v,r_ in ((-1,180),(1,0)): s.d('p_krzeslo_e',36.70+a,21.0+v*(.86+R.uniform(0,.05)),r_+R.uniform(-5,5)); i=s.na(t,'p_nakrycie',a,v*.33,0 if v<0 else 180); s.na(i,'p_serwetka',0,0,0,.0125)
s.na(t,'p_wazon',-.60,0); s.na(t,'p_wazon',.60,0); s.na(t,'p_przyprawy',.0,.0,10); s.na(t,'p_wiadro_l',.28,.02,40) 
for z in (11.95,30.05): p=s.sc('p_pomocnik','w',z); s.na(p,'p_talerze',-.28,.02,0,.9505); s.na(p,'p_talerze',.0,.03,0,.9505); s.na(p,('p_dzbanek','p_wiadro_l')[z>20],.30,.0,0,.9505)
s.d('p_filar_k',25.2,20.6,270); s.d('p_tablica_m',25.2+.055,20.6,270,1.15); s.okn(grzej=False); sw(s,'p_kula_d',[(x,z) for x in (30.2,33.5,36.7) for z in (14.6,27.4)]); sw(s,'p_zyrandol_s',[(x,21.0) for x in (29.0,36.7)])
# ---------- antresola ----------
oS=[(26.4+3.6*i,29.7+3.6*i,1.0,2.9,'o',1) for i in range(4)]; oS[3]=(37.2,40.35,1.0,2.9,'o',1); r=wys('25',40.4,oS,0,9,40.4,40.4,dict(ot=1))
s=A('r_antr','Restauracja: antresola nad salą',0,0,dict(OR_,f='s-wykladzina-zielen',w='s-tynk',su='s-boazeria-ciemna',ob=-35),R0=r); R=random.Random(302)
s.d('p_skos_r',42.45,21.0,0,-3.6); s.d('p_skos_n',42.45,8.75,0,-3.6); s.d('p_skos_s',42.45,33.25,0,-3.6)
for i in range(16): s.d('p_balustr',40.36,8.75+.08+.7615+1.5225*i,90)
for i,z in enumerate((10.4,12.9,15.4,17.9,21.0,24.1,26.6,29.1,31.6)): stol(s,R,'p_stol_o2',39.30,z,0,(0,2),od=.72,pt=.20,dod=SR3 if i%2 else ())
for j,z in enumerate((10.95,14.25,27.75,31.05)):
    for i,x in enumerate((28.40,31.70,35.00)): stol(s,R,'p_stol_o4',x,z,0,(0,1,2,3) if (i+j)%4 else (1,3),dod=(SR,SR2,SR3)[(i+j)%3])
for x in (30.05,33.35): 
    for z in (12.60,29.40): s.d('p_skrz_sans',x,z,90)
for x in (29.6,34.2):
    t=s.d('p_stol_o6',x,21.0,0)
    for k in range(6): a=math.radians(60*k+30); u,v=math.sin(a),-math.cos(a); g=1.02+R.uniform(0,.05); s.d('p_krzeslo_e',x+u*g,21+v*g,180-math.degrees(a)+R.uniform(-4,4)); i=s.na(t,'p_nakrycie',u*.46,v*.46,-math.degrees(a)); s.na(i,'p_serwetka',0,0,0,.0125)
    s.na(t,'p_wazon',.0,.0)
s.d('p_palma',31.90,22.45,40); s.sc('p_pomocnik','w',11.95); p=s.sc('p_pomocnik','w',30.05); s.na(p,'p_talerze',-.2,.02,0,.9505); s.d('p_filar_k',25.2,20.6,270); s.d('p_tablica_m',25.255,20.6,270,1.15); s.okn(grzej=False); sw(s,'p_kula_d',[(x,z) for x in (30.05,33.35) for z in (12.6,29.4)]); sw(s,'p_zyrandol_s',[(29.6,21.0),(34.2,21.0)])
# ---------- bufet śniadaniowy ----------
s=A('r_bufet','Bufet śniadaniowy',21,20,dict(OR_,f='s-wykladzina-zielen',w='s-tynk',ob=35,kadr=[17.9,24.8,12.7,29.5])); R=random.Random(303)
B=[s.d('p_bufet_s',21.35,z,90) for z in (16.40,18.30,20.20,22.10)]
for i,n,u,v,r_ in ((0,'p_talerze',-.70,-.18,0),(0,'p_talerze',-.70,.16,0),(0,'p_talerze',-.42,.0,0),(0,'p_koszyk_p',.10,-.18,0),(0,'p_koszyk_p',.10,.20,0),(0,'p_koszyk_p',.60,.0,0),(1,'p_polmisek',-.60,-.12,90),(1,'p_polmisek',-.10,.12,90),(1,'p_salatka',.32,-.16,0),(1,'p_salatka',.60,.14,40),(2,'p_bemar',-.55,.0,90),(2,'p_bemar',.10,.0,90),(2,'p_talerze',.68,.05,0),(3,'p_patera',-.66,-.12,0),(3,'p_patera',-.44,.16,0),(3,'p_salatka',-.10,-.12,20),(3,'p_dzbanek',.25,.14,40),(3,'p_dzbanek',.50,-.12,-30),(3,'p_wazon',.76,.0,0)):
    q=s.na(B[i],n,u,v,r_)
    if n=='p_koszyk_p': s.na(q,'p_bulki',0,0,R.uniform(-30,30),.0225)
k=s.sc('p_szafka_o','n',22.75); s.na(k,'p_talerze',-.70,.02); s.na(k,'p_talerze',-.42,.02); [s.na(k,'p_kubek',-.12+q*.13,.08-.12*(q%2),R.uniform(-40,40)) for q in range(5)]; s.na(k,'p_dzbanek',.72,.0,20)
b=s.d('p_szafka_o',24.8-.066-.222,25.0,90) if 0 else None
c=[s.sc('p_szafka_o','s',21.40)]; e=c[0]; s.na(e,'p_samowar',-.55,.0); s.na(e,'p_ekspres',.42,.012); [s.na(e,'p_filizanka',-.30+q*.11,.10-.12*(q%2),R.uniform(0,90)) for q in range(4)]
s.sc('p_kwietnik','n',18.85); s.d('p_palma',18.95,28.55,20) if 0 else s.sc('p_kwiat','s',18.40); s.d('p_filar_k',24.8,20.6,90); s.d('p_tablica_m',24.8-.055,20.6,90,1.15); s.wisi('p_zegar_h','s',21.40,2.0)
for x,z in ((19.0,18.0),(19.0,22.4),(19.0,26.2),(23.4,25.2),(23.4,17.0)): stol(s,R,'p_stol_o2',x,z,0,(0,2),od=.72,pt=.20,dod=SR3)
sw(s,'p_zyrandol_s',((21.35,17.5),(21.35,21.2),(21.35,25.6)))
# ---------- gabinety do kolacji ----------
GAB=(('r_gab1','Gabinet narożny',4,3,'s-tapeta-galazki-z',35),('r_gab2','Gabinet mały',4,10.8,'s-tapeta-paski-z',-35),('r_gab3','Gabinet podłużny',4.6,16,'s-tapeta-paski-n',35),('r_gab4','Gabinet z kątem na kawę',4.6,19.4,'s-tapeta-galazki-n',35))
def gab(i,**o): id,n,x,z,w,ob=GAB[i]; return A(id,n,x,z,dict(OR_,f='s-parkiet',w=w,ob=ob,**o)),random.Random(310+i)
s,R=gab(0); t=s.d('p_stol_o8',3.05,3.05,0)
for a in (-.90,-.30,.30,.90):
    for v,r_ in ((-1,180),(1,0)): s.d('p_krzeslo_e',3.05+a,3.05+v*(.86+R.uniform(0,.05)),r_+R.uniform(-5,5)); i=s.na(t,'p_nakrycie',a,v*.33,0 if v<0 else 180); s.na(i,'p_serwetka',0,0,0,.0125)
s.na(t,'p_wazon',.0,.0); s.na(t,'p_przyprawy',-.6,0,20); s.na(t,'p_przyprawy',.6,0,-20); k=s.sc('p_komoda','w',3.05); s.na(k,'p_talerze',-.55,.0); s.na(k,'p_dzbanek',.10,.0); s.na(k,'p_wiadro_l',.55,.0)
s.wisi('p_panorama','n',3.05,1.35); s.sc('p_kwiat','n',.75); s.wisi('p_wieszak_h','s',2.35,1.55); s.sc('p_kwietnik','n',6.55); sw(s,'p_zyrandol_s',((3.05,3.05),))
s,R=gab(1); stol(s,R,'p_stol_o4',2.75,11.15,0,(0,1,2,3),nakr='s',dod=SR3); s.sc('p_pomocnik','s',.98) if 0 else s.sc('p_kwiat','n',4.70); s.wisi('p_obraz','s',2.75,1.45); s.wisi('p_wieszak_h','n',3.60,1.55); s.okn(); sw(s,'p_zyrandol_s',((2.75,11.15),))
s,R=gab(2); stol(s,R,'p_stol_o4',3.05,16.10,0,(0,1,2,3),nakr='s',dod=SR); p=s.d('p_pomocnik',7.25-.066-WY['p_pomocnik'][5],15.05,90); s.na(p,'p_talerze',-.2,.02,0,.9505); s.na(p,'p_dzbanek',.22,.0,0,.9505); s.d('p_obraz',3.05,14.3,180,1.45); s.d('p_kwiat',5.35,14.3+.066+WY['p_kwiat'][5],180); s.wisi('p_wieszak_h','s',8.6,1.55); s.okn(); sw(s,'p_zyrandol_s',((3.05,16.1),))
s,R=gab(3); t=s.d('p_stol_o6',3.30,19.15,0)
for k in range(6): a=math.radians(60*k+30); u,v=math.sin(a),-math.cos(a); g=1.02+R.uniform(0,.04); s.d('p_krzeslo_e',3.30+u*g,19.15+v*g,180-math.degrees(a)+R.uniform(-4,4)); i=s.na(t,'p_nakrycie',u*.46,v*.46,-math.degrees(a)); s.na(i,'p_serwetka',0,0,0,.0125)
s.na(t,'p_wazon',0,0); s.d('p_sofa2_g',5.30,22.48-.066-WY['p_sofa2_g'][5],0); t=s.d('p_stolik_n',5.30,21.12,0); s.na(t,'p_filizanka',-.15,.05); s.na(t,'p_filizanka',.16,-.04,70); s.d('p_kwiat',.80,22.48-.066-WY['p_kwiat'][5],0); s.d('p_obraz',5.30,22.48,0,1.45); s.wisi('p_wieszak_h','n',7.6,1.55); s.sc('p_pomocnik','n',5.75); s.okn(); sw(s,'p_zyrandol_s',((3.3,19.15),(8.4,18.9)))
# ---------- bar koktajlowy (28. piętro) ----------
def bar(s,R,L,b,m,szkl='p_kiel'):   # butelki i szkło na półkach, każda półka inna
    for y in (.0725,.4075,.7425):
        u=-.92+R.random()*.1
        while u<.93:
            n=R.choice(['p_but1','p_but2','p_but3',szkl]) if y>.1 else R.choice([szkl,'p_szkl','p_but2']); 
            if y+WY[n][4]<(.38 if y<.1 else .715 if y<.5 else 1.07): s.na(m,n,u,-.09,R.uniform(-15,15),y)
            u+=R.uniform(.085,.12) if R.random()<.8 else R.uniform(.18,.3)
s=A('r_bar_k','Bar koktajlowy',21,5,dict(OR_,f='s-parkiet',w='s-tapeta-luki',ob=35),PI='22'); R=random.Random(321); L=[s.d('p_lada_o',18.58+1.2*i,2.22,180) for i in range(4)]
for i,x in enumerate((18.55,19.45,20.35,21.40,22.20)): s.d('p_hoker_m',x,3.12,180+(6,-12,3,18,-7)[i])
for i,x in enumerate((19.05,21.18)): b=s.sc('p_szafka_o','n',x); m=s.wisi('p_barek_s','n',x,1.24); bar(s,R,L,b,m); s.na(b,('p_radio','p_wiadro_l')[i],.45,.0); s.na(b,'p_szkl',-.55,.0); s.na(b,'p_szkl',-.46,.04); s.na(b,'p_kiel',-.30,.02)
s.sc('p_lodowka','n',22.62); s.na(L[0],'p_kiel',.10,-.12); s.na(L[1],'p_patera',-.1,.0); s.na(L[2],'p_szkl',-.2,-.15); s.na(L[2],'p_kiel',.25,-.12); s.na(L[3],'p_but3',.05,.02)
for x in (19.45,21.95): s.sc('p_sofa2_m','s',x)
for k,(x,z,P) in enumerate(((19.45,7.02,((.70,.00,-78),(-.05,-.70,186))),(21.95,7.02,((.68,-.05,-80),(-.10,-.68,170))))): t=s.d('p_stolik_b',x,z,k*15); s.na(t,'p_kiel',.08,-.05); s.na(t,('p_szkl','p_kiel')[k],-.12,.06); [s.d('p_puf_m',x+a,z+b,r_) for a,b,r_ in P]
for z,r_ in ((3.75,75),(5.55,108)): s.d('p_fotel2_m',24.05,z,r_)
t=s.d('p_stolik_n',24.00,4.65,90); s.na(t,'p_kiel',.12,.0); s.na(t,'p_szkl',-.14,.05); s.sc('p_kwiat','s',24.35); s.sc('p_kwiat','w',7.85); s.wisi('p_plakat_c','s',20.70,1.25); s.wisi('p_plakat_a','w',4.35,1.25); s.wisi('p_kinkiet','s',18.55,1.62); s.wisi('p_kinkiet','s',22.95,1.62); s.okn(grzej=False); sw(s,'p_zyrandol_s',((21.3,5.0),)); sw(s,'p_kula',((19.1,2.1),(21.5,2.1)))
# ---------- bufet i stoliki przy sali balowej ----------
s=A('r_bufet_b','Bufet i stoliki przy sali balowej',21,20,dict(OR_,f='s-parkiet',w='s-tapeta-luki',ob=35,kadr=[17.9,24.8,8.8,29.5]),PI='22'); R=random.Random(322); L=[s.d('p_lada_o',19.90+1.2*i,10.62,180) for i in range(3)]
b=s.sc('p_szafka_o','n',21.10); m=s.wisi('p_barek_s','n',21.10,1.24); bar(s,R,L,b,m); s.sc('p_winda_k','n',18.62); s.sc('p_lodowka','n',22.50); s.na(b,'p_wiadro_l',.5,.0); s.na(b,'p_szkl',-.5,.0); s.na(L[0],'p_patera',.1,.0); s.na(L[1],'p_kiel',.0,-.12); s.na(L[1],'p_kiel',.12,-.10); s.na(L[2],'p_szkl',.1,-.12)
for i,x in enumerate((19.70,20.60,21.60,22.45)): s.d('p_hoker_m',x,11.52,180+(8,-10,15,-4)[i])
for z in (17.45,20.05): 
    s.sc('p_sofa2_m','w',z); t=s.d('p_stolik_b',19.55,z,10); s.na(t,'p_kiel',.08,.05); s.na(t,'p_szkl',-.10,-.05); s.d('p_puf_m',20.20,z-.22,-70); s.d('p_puf_m',19.72,z+.68,10)
for x,z in ((22.6,15.2),(22.6,18.3),(22.6,21.4),(21.2,24.7),(22.9,26.9)): 
    t=s.d('p_stolik_b',x,z,0); s.na(t,'p_kiel',.05,-.08); s.na(t,'p_kiel',-.10,.07); [s.d('p_puf_m',x+a,z+c,r_) for a,c,r_ in ((-.62,-.12,80),(.60,.16,-75),(.04,.66,0))[:3 if z>18 else 2]]
for z,r_ in ((27.05,255),(28.75,285)): s.d('p_fotel2_m',18.60,z,r_)
t=s.d('p_stolik_n',18.62,27.90,90); s.na(t,'p_kiel',.1,.0); s.sc('p_kwiat','w',22.05); s.sc('p_kwiat','s',21.40); s.wisi('p_plakat_b','w',18.75,1.25); s.wisi('p_plakat_d','s',18.60,1.25); s.d('p_wazon',0,0) if 0 else None; sw(s,'p_zyrandol_s',((21.3,14.5),(21.3,19.5),(21.3,24.6)))
# ---------- kawiarnia z widokiem (32. piętro) ----------
oS=[(26.4,28.48,1.0,2.9,'o',1),(28.79,31.37,1.0,2.9,'o',1),(32.57,35.83,1.0,2.9,'o',1),(36.13,39.29,1.0,2.9,'o',1)]; r=wys('26',39.7,oS,0,9,39.7,39.7,dict(h=[(19.4,21.8,0,2.5,'p',0)]))
s=A('r_kaw','Kawiarnia z widokiem',0,0,dict(JES,f='s-parkiet',w='s-tynk',ob=-35),R0=r); R=random.Random(331)
for j,z in enumerate((10.80,13.90,17.00,25.00,28.10,31.20)):
    for i,x in enumerate((28.00,31.10,34.30)):
        if (i+j)%3==1:
            t=s.d('p_stolik_l',x,z,0); q=(j%2)*90; [s.d('p_fotel2_g',x+a,z+c,r_) for a,c,r_ in (((-1.0,.0,270),(1.0,.05,90)) if not q else ((.0,-1.0,180),(.05,1.0,0)))]; s.na(t,'p_filizanka',.18,.05,30); s.na(t,'p_filizanka',-.18,-.02,80)
        else:
            K=[k for k in range(4) if R.random()<.85] or [0,2]; t=stol(s,R,'p_stol_ok_l',x,z,0,K,krz='p_krzeslo_gi',nakr=False,od=.80); [s.na(t,'p_filizanka',KIER[k][0]*.30,KIER[k][1]*.30,k*70) for k in K if R.random()<.6]; s.na(t,'p_wazon',.0,.0)
for z in (11.6,15.0,26.8,30.4):
    s.sc('p_sofa2_g','e',z); t=s.d('p_stolik_n',38.10,z,90); s.na(t,'p_filizanka',.12,.0); s.na(t,'p_filizanka',-.15,.04,50); s.sc('p_plakat_a','e',z) if 0 else None
for z in (18.20,23.00): s.d('p_palma',38.70,z,z*7)
for z in (18.95,23.05): s.d('p_skrz_sans',31.1,z,0)
s.sc('p_pomocnik_j','w',11.95); s.sc('p_stojak_g','w',30.6); s.wisi('p_zegar_h','w',30.6,2.0); [s.wisi('p_plakat_'+c,'e',z,1.25) for c,z in zip('abcd',(13.3,16.6,25.2,28.6))]; s.okn(grzej=False); sw(s,'p_wentylator',((29.6,14.0),(29.6,28.0),(35.6,14.0),(35.6,28.0))); sw(s,'p_kula_d',((32.6,21.0),(28.2,21.0),(36.6,21.0)))
# ---------- salon z widokiem ----------
oE=[(a,b,.5,3.0,'o',1) for a,b in ((9.92,14.12),(15.82,20.02),(21.97,26.17),(27.87,32.07))]
r=dict(S=[sc('w',39.9,8.75,33.25,[(19.4,21.8,0,2.5,'p',0)]),sc('n',8.75,39.9,46.85,[sz(9),sz(10),(SZ[11]-.35,SZ[11]+.35,1.4,3.2,'o',1)]),sc('s',33.25,39.9,46.85,[(40.49,43.28,1,2.9,'o',1),(43.58,45.47,1,2.9,'o',1)]),sc('e',46.85,8.75,33.25,oE)],F=[[39.9,46.85,8.75,33.25]],bb=[39.9,46.85,8.75,33.25])
s=A('r_salon','Salon z widokiem',0,0,dict(OR_,f='s-parkiet',w='s-tynk',ob=35),R0=r); R=random.Random(332)
for z in (12.10,17.05,24.95,29.90):
    s.d('p_dywan_'+('ramka','krem','krem','ramka')[int((z-12)/5)] if 0 else 'p_dywan_ramka',43.35,z,90); t=s.d('p_stolik_l',43.35,z,0); s.d('p_sofa3_g',41.92,z,270); s.d('p_fotel2_g',44.75,z-.55,78); s.d('p_fotel2_g',44.75,z+.55,103)
    s.na(t,'p_filizanka',.12,.18,40); s.na(t,'p_gazeta_b',.0,-.1,0,None,0) if 0 else None; s.na(t,'p_kiel',-.18,-.15)
for z in (14.55,27.45): s.d('p_lampa',42.10,z,180)
K=[s.sc('p_regal','w',z) for z in (17.85,18.88,22.32,23.35)]; s.R_('ksiazki',.7)
s.d('p_luneta',45.75,20.95,90); [s.d('p_fotel2_a' if 0 else 'p_fotel2_g',45.55,z,r_) for z,r_ in ()]; s.sc('p_radiola','n',45.20) ; s.sc('p_kwiat','w',32.50); s.d('p_kwiat',46.42,32.60,90); s.sc('p_kwiat','n',46.35); s.wisi('p_panorama','w',12.10,1.45); s.wisi('p_panorama','w',29.90,1.45); s.okn(grzej=False); sw(s,'p_zyrandol_s',((43.35,12.1),(43.35,17.05),(43.35,24.95),(43.35,29.9)))
# ---------- bar z ciastami ----------
s=A('r_bar_w','Bar i lada z ciastami',21,20,dict(JES,f='s-lastryko-plyty',w='s-tynk',ob=145,kadr=[17.9,24.8,12.7,29.5]),PI='26'); R=random.Random(333)
L=[s.d('p_lada_j',19.62,z,270) for z in (26.90,25.70,24.50)]; w=s.d('p_witryna',19.62,23.29,270)
s.na(w,'p_ciasto_a',-.36,-.03,0,.7605); s.na(w,'p_ciasto_c',.02,.01,40,.7605); s.na(w,'p_ciasto_b',.38,.0,0,.7605); s.na(w,'p_ciasto_b',-.28,.04,70,1.0505); s.na(w,'p_paczki',.24,.05,0,1.0505)
s.na(L[2],'p_kasa',.20,-.012,180); g=s.na(L[1],'p_gablotka',-.02,.03); [s.na(g,k,u,.0,0,y) for y,u,k in ((.0345,.12,'p_paczki'),(.0345,-.15,'p_sloik_a'),(.2155,-.12,'p_sloik_b'),(.2155,.02,'p_sloik_b'),(.2155,.15,'p_sloik_a'),(.3955,.14,'p_kubek'),(.3955,-.02,'p_kubek'))]; s.na(L[0],'p_filizanka',.1,-.05,20); s.na(L[0],'p_patera',-.25,.0)
c=[s.sc('p_szafka_j','w',z) for z in (24.15,26.05)]; s.na(c[0],'p_ekspres',.35,.018); [s.na(c[0],'p_filizanka',-.60+.13*q,.05-.10*(q%2),q*50) for q in range(4)]; s.na(c[1],'p_dzbanek',-.5,.0); s.na(c[1],'p_talerze',.0,.02); s.na(c[1],'p_talerze',.28,.02); s.sc('p_lodowka_b','w',22.55)
m=s.wisi('p_barek_j','w',26.05,1.28); s.wisi('p_cennik','w',24.15,1.62)
for y,u0,n_,k in ((.0725,-.92,12,'p_filizanka'),(.4075,-.90,6,'p_szkl'),(.4075,-.10,5,'p_sloik_a'),(.7425,-.90,5,'p_kubek'),(.7425,.0,5,'p_sloik_b')):
    for q in range(n_):
        if R.random()<.85: s.na(m,k,u0+q*(.135 if k!='p_szkl' else .09),-.10,R.uniform(-40,40),y)
for x,z in ((21.6,15.2),(21.6,18.0)): K=(0,1,2,3) if z<16 else (0,2,3); t=stol(s,R,'p_stol_ok_l',x,z,0,K,krz='p_krzeslo_gi',nakr=False); s.na(t,'p_wazon',0,0); s.na(t,'p_filizanka',.28,.05,40)
s.sc('p_fotel2_g','w',17.35); s.sc('p_fotel2_g','w',19.05); t=s.d('p_stolik_n',18.42,18.20,90) if 0 else s.d('p_stolik_m_j',18.30,18.20,270); s.sc('p_stojak_g','n',22.60); s.sc('p_kwietnik','n',18.75); s.d('p_filar_k',24.8,20.6,90); s.d('p_tablica_m',24.745,20.6,90,1.15); s.sc('p_kwiat','s',21.40); sw(s,'p_kula_d',((21.6,16.6),(21.6,21.0),(21.6,25.4)))
# ---------- winiarnia (27. piętro) ----------
s=A('r_wino','Winiarnia',12.2,7,dict(l=None,lt=None,c=None,f='s-gres-ceglasty',w='s-kamien',ob=35),PI='21'); R=random.Random(341)
def wina(i,p):
    for a in range(9):
        for b in range(6):
            if R.random()<p: s.na(i,('p_wino_l','p_wino_c')[R.random()<.3],-.594+.026+(b+.5)*1.188/6-.026,.0,R.uniform(-2,2),.111+a*1.763/9+.0085+.0005)
W=[s.sc('p_regal_w',k,t) for k,t in (('w',1.35),('w',2.62),('e',1.35),('e',2.62))]+[s.sc('p_regal_w','e',7.40)]
for i,q in zip(W,(.62,.40,.55,.20,.48)): wina(i,q)
t=s.d('p_stol_m_o',13.50,2.35,90); [s.d('p_krzeslo_go',13.5+a,2.35+b,r_) for a,b,r_ in ((-.66,-.30,274),(-.68,.34,266),(.67,-.02,92))]; s.na(t,'p_kiel',-.30,-.15); s.na(t,'p_kiel',.28,-.18); s.na(t,'p_kiel',.0,.20); s.na(t,'p_but1',-.05,-.02); s.na(t,'p_but3',.12,.06); s.na(t,'p_patera',.42,.05)
for x,z in ((13.35,8.72),(14.05,8.70),(14.75,8.75)): b=s.d('p_beczka',x,z,R.uniform(0,90))
s.na(b,'p_wiadro_l',.0,.0); s.wisi('p_plakat_d','e',8.55,1.25) if 0 else None; s.d('p_skrzynka',11.72,9.88,90); s.d('p_skrzynka',11.74,10.42,86); sw(s,'p_plafon',((13.5,2.6),(13.4,7.3),(12.1,10.8)))
s.r['m']=[m for m in s.r['m'] if 'okno' not in m[0]]; s.r['F'].append([11.6,12.7,5.5,5.7])
# ---------- toalety przy restauracji ----------
s=A('r_wc_m','Toaleta męska przy restauracji',19.5,31.5,dict(l='s-plytki-blekit',lh=2.05,lt=None,c=None,f='s-lastryko-blekit',w='s-farba-blekit',dr='s-olejna-biala',oram='s-olejna-biala',ob=-35,kadr=[17.9,21.24,29.69,33.3]))
for k in range(2): x=18.335+.822*k; s.d('p_kabina_n',x,33.3-1.503,0); s.d('p_wc_n',x,33.3-.004-WY['p_wc_n'][5],0)
for k in range(2): z=30.45+.72*0+.80*k if 0 else 30.25+.80*k; s.d('p_umywalka_n',17.9+WY['p_umywalka_n'][5]-.004,z,270); s.wisi('p_lustro','w',z,1.30); s.wisi('p_kinkiet_b','w',z,2.06)
for z in (31.15,31.90,32.65): s.wisi('p_pisuar','e',z,0)
s.wisi('p_recznik_n','n',18.75,1.25) ; s.d('p_kosz_h',20.95,30.0,0) if 0 else s.d('p_kosz_h',18.20,29.98,0); s.d('p_plafon',19.6,31.2,0,3.34)
s=A('r_wc_k','Toaleta damska przy restauracji',23,31.5,dict(l='s-plytki-piasek',lh=2.05,lt=None,c=None,f='s-lastryko-piasek',w='s-farba-piasek',dr='s-olejna-biala',oram='s-olejna-biala',ob=35,kadr=[21.36,24.8,29.69,33.3]))
for k in range(2): z=33.3-.51-.822*k; s.d('p_kabina_p',21.36+1.503,z,270); s.d('p_wc_p',21.36+.004+WY['p_wc_p'][5],z,270)
for k in range(3): z=30.55+.85*k; s.d('p_umywalka_p',24.8-WY['p_umywalka_p'][5]+.004,z,90); s.wisi('p_lustro','e',z,1.30); s.wisi('p_kinkiet_b','e',z,2.06)
s.wisi('p_recznik_p','n',24.10,1.25) if 0 else s.wisi('p_recznik_p','w',30.85,1.25); s.d('p_kosz_h',21.66,30.05,0); s.d('p_plafon',23,31.2,0,3.34)
# jasne zasłony w całej grupie, w szerokich oknach odpowiednia szerokość i środek
OKN={'p_okno_waskie':'p_okno_waskie_e','p_okno_boczne':'p_okno_boczne_e','p_okno_zaslony':'p_okno_zaslony_e','p_okno_tylne':'p_okno_tylne_e','p_okno_szerokie':'p_okno_wielkie'}
SRO={'r_kaw':{27:(27.30,'p_okno_tylne_e'),30:(30.11,'p_okno_tylne_e'),34:(34.13,'p_okno_wielkie'),37:(37.71,'p_okno_wielkie')},'r_salon':{41:(41.885,'p_okno_tylne_e'),44:(44.92,'p_okno_tylne_e')},'r_antr':{38:(38.62,'p_okno_tylne_e')}}
for r in OUT:
    r['m']=[m for m in r['m'] if not (m[0]=='p_okno_tylne' and r['id'][:6] in('r_wino','r_gab5','r_gab6') or r['id']=='r_kaw' and m[0]=='p_okno_waskie' and m[1]>38.6)]
    for m in r['m']:
        if m[0] in OKN:
            m[0]=OKN[m[0]]
            if m[4]==0 and r['id'] in SRO and int(m[1]) in SRO[r['id']]: m[1],m[0]=SRO[r['id']][int(m[1])]
            if r['id']=='r_salon' and m[4]==90: m[0]='p_okno_kon'
            if r['id']=='r_rest': m[0]={'p_okno_waskie_e':'p_okno_loza','p_okno_wielkie':'p_okno_loza_s'}[m[0]]; m[1]=37.518 if m[1]>37 and m[4]==180 else m[1]
    br={m[0] for m in r['m']}-set(WY)
    if br: print('BRAK',r['id'],br)
JS=json.load(open('pokoje.json')); G=[g for g in JS if g[0]=='Restauracja i bary']; G=G[0] if G else (JS.insert([g[0] for g in JS].index('Dach')+1,['Restauracja i bary',[]]) or [g for g in JS if g[0]=='Restauracja i bary'][0]); G[1]=OUT; json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print(len(OUT),'pomieszczeń',{r['id']:len(r['m']) for r in OUT})
