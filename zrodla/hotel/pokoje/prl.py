# próbka PRL: pokój dwuosobowy z zatwierdzonego rzutu i jego łazienka -> pokoje.json (grupa „Próbka PRL”)
import json
A=json.load(open('pokoje.json')); W={r['id']:r for g in A for r in g[1]}; c=lambda x:json.loads(json.dumps(x))
r=c(W['km_dwuosobowy']); r.update(id='prl_pokoj',n='Pokój dwuosobowy'); r['o']=dict(f='s-pcv-plecionka',w='s-tapeta-prl-bez',a={'s':'s-tapeta-prl-paski'},c='p-orzech',cw=.07,h=3.34,zp=0,ob=-35,pw=.030,oram='p-orzech',drs={'w':'d-skaj','s':'d-lazienka'})
# od drzwi: wieszak z ławką, za rogiem szafa (między nią a rogiem łazienki 0,85 m), dalej jeden długi mebel: szuflady z telewizorem na wprost łóżek, biurko, przy oknie walizka
r['m']=[['p_wieszak_h',19.50,1.55,11.868,180],['p_lawka_h',19.50,0,12.015,180],['p_szafa_h',21.20,0,12.170,180],['p_blat_h',23.10,0,12.115,180],['p_tv_s',22.237,.7485,12.125,180],['p_lustro_h',23.307,.98,11.868,180],['p_krzeslo',23.307,0,12.56,0],
 ['p_lozko1',21.30,0,14.26,270],['p_nocna',20.36,0,13.50,180],['p_lozko1',23.70,0,14.26,90],['p_nocna',24.50,0,13.50,180],['p_kinkiet',20.85,1.36,14.735,0],['p_kinkiet',24.15,1.36,14.735,0],
 ['p_telefon',20.37,.50,13.50,180],['p_glosnik',24.50,.50,13.50,180],['p_dywan_braz_m',22.05,0,13.10,0],['p_kaloryfer',24.68,0,12.98,90],['p_okno_zaslony',24.80,0,13.175,90],
 ['p_ceramika',20.153,1.40,14.24,270],['p_dzbanek',22.98,.7485,12.05,150],['p_filizanka',22.96,.7485,12.23,30],['p_plafon',22.5,3.34,13.2,0],['p_plafon',19.3,3.34,12.44,0]]

for q in r['S']:
    if q['s']=='w' and q['h'] and q['c']==17.9: q['h'][0][0]=11.955; q['h'][0][1]=12.925   # opaska drzwi nie wchodzi w ścianę obok
# przedpokój w sosnowej boazerii do końca ścianki łazienki, dalej pokój bez zmian; ściana n dzieli się tam na dwa odcinki
n=next(q for q in r['S'] if q['s']=='n'); n2=c(n); n2['a']=20.15; n['b']=20.15; r['S'].insert(1,n2)
for q in r['S']:
    if q is not n2 and (q['s'] in 'ns' and q['b']<20.2 and q['c']<13.1 or q['s']=='w' and q['c']==17.9): q['w']='s-boazeria-sosna'
    if q['s']=='s' and q['c']>13.1: q['l']='s-boazeria-sosna'; q['lh']=1.15   # za łóżkami boazeria do połowy ściany: chroni tapetę przed głowami i pościelą
# ścianka łazienki kończy się jednym prostym narożnikiem, bez pięciocentymetrowych uskoków, na których zderzały się listwy
r['S']=[q for q in r['S'] if not(q['b']-q['a']<.06)]
for q in r['S']:
    if q['s']=='s' and q['c']<13.1: q['b']=20.15
    if q['s']=='w' and q['c']==20.15: q['a']=13.015
l=c(W['lazienka']); l.update(id='prl_lazienka',n='Łazienka'); l['o']=dict(f='s-lastryko-prl',l='s-plytki-prl',lh=1.20,w='s-olejna-prl',c='s-lastryko-prl',cw=.08,h=3.34,zp=0,ob=-35,dr='d-lazienka')
l['m']=[['p_wanna',18.27,0,13.94,270],['p_zaslonka',18.27,0,13.94,270],['p_umywalka',19.62,0,14.755,0],['p_lustro',19.62,1.30,14.755,0],['p_kinkiet_b',19.62,2.06,14.755,0],['p_wc',18.97,0,14.41,0],['p_recznik',19.15,1.25,13.12,180]]
# --- biblioteka: puste regały, a książki ułożone osobno: w każdym regale inny rozkład, przerwy, kilka oparte naprawdę o sąsiada ---
import random,math
b=c(W['biblioteka']); b.update(id='prl_biblioteka',n='Biblioteka'); b['o']=dict(f='s-jodelka',w='s-tynk-szalwia',c='p-orzech',cw=.09,h=3.34,zp=0,ob=145,a={'w':'s-panele-mahon'},oram='p-orzech',dr='d-fornir')
KS={1:(.150,.215,.030),2:(.140,.200,.022),3:(.165,.240,.038),4:(.135,.195,.018),5:(.155,.225,.045),6:(.140,.205,.026),7:(.160,.230,.020)}
PO=[.101,.431,.761,1.091,1.401,1.711]
def ksiazki(X,Z,obr,z):   # X,Z: środek regału; obr 0: front w -z, 180: front w +z
    r_=random.Random(z); M=[]; s=1 if obr==180 else -1
    def dodaj(u,y,k,t=0): d=.150-KS[k][0]/2-.030-r_.uniform(0,.012); M.append([f'p_ks{k}',round(X-s*u,4),round(y+(KS[k][2]/2*math.sin(math.radians(abs(t))) if t else .0005),4),round(Z+s*d,4),obr,t])
    for y in PO:
        if r_.random()<.10: continue
        u=-.470+(r_.choice([0,0,0,.08,.25])); kon=.470 if r_.random()<.45 else r_.uniform(-.05,.40)
        while u<kon:
            k=r_.choice([1,2,3,4,5,6,7]); n=r_.choice([1,1,2,3,5]); hp=0
            for _ in range(n):
                g=KS[k][2]
                if u+g>kon: break
                dodaj(u+g/2,y,k); u+=g+.0012; hp=KS[k][1]
            if u+.05>kon: break
        if kon<.38 and u>-.40 and hp and r_.random()<.75:   # ostatnia oparta: dolny brzeg odsunięty, górny dotyka poprzedniej
            k=r_.choice([1,2,4,6]); w,h,g=KS[k]; t=r_.uniform(8,14); q=math.radians(t)
            if h*math.cos(q)<=hp+.02: dodaj(u+h*math.sin(q)+g/2*math.cos(q)+.0005,y,k,t*1.0)
    return M
m=[]
for i,x in enumerate((18.45,19.46,20.47,21.48,22.49,23.50)): m+=[['p_regal',x,0,15.082,180]]+ksiazki(x,15.082,180,10+i)
for i,x in enumerate((18.45,19.46,20.47,21.48)): m+=[['p_regal',x,0,20.768,0]]+ksiazki(x,20.768,0,30+i)
for x in (20.75,23.15):
    m+=[['p_stol_c',x,0,17.55,0],['p_lampka_h',x,.747,17.55,0]]
    for dx in (-.38,.38): m+=[['p_krzeslo_g',x+dx,0,16.95,180],['p_krzeslo_g',x+dx,0,18.15,0]]
m+=[['p_stol',19.20,0,18.95,180],['p_krzeslo',19.20,0,19.50,0],['p_dywan_wino',23.35,0,19.85,0],['p_fotel_o',22.72,0,20.36,0],['p_fotel_o',23.98,0,20.36,0],['p_lampa',23.35,0,20.68,180],['p_lawa',23.35,0,19.42,0],['p_ks3',20.3,.748,17.42,0]]
m.pop(); m+=[['p_ks1',19.02,.763,18.93,20,90],['p_ks6',19.025,.7895,18.93,28,90],['p_lampka_h',19.47,.747,18.80,0]]; m+=[['p_gobelin',23.35,1.50,20.922,0]]; b['m']=m; print('książek',sum(q[0][:4]=='p_ks' for q in m))
# --- klub: bilard, bar i kącik z fotelami; dwie ściany w ciemnej boazerii, dwie jasne ---
k=c(W['klub']); k.update(id='prl_klub',n='Klub z bilardem'); k['o']=dict(f='s-wykladzina-sliwka',w='s-tynk',a={'n':'s-boazeria-skos','w':'s-boazeria-ciemna'},c='p-orzech',cw=.09,h=3.34,zp=0,ob=35,oram='p-orzech',dr='d-skaj')
k['m']=[]
for q_ in k['S']:
    if q_['s'] in 'es': q_['l']='s-boazeria-ciemna'; q_['lh']=1.15   # reszta ścian do połowy, bo tam ocierają krzesła
for q_ in k['S']:
    for h in q_['h']: h[0],h[1]=5.90,6.87   # drzwi odsunięte od narożnika, żeby opaska miała kawałek muru
for z in (2.95,7.05): k['m']+=[['p_bilard',3.05,0,z,0],['p_lampa_bil',3.05,1.72,z,0]]
B=['zolta','bordo','granat','zolta','granat','bordo','bordo','zolta','bordo','granat','granat','zolta','granat','bordo','zolta']; q=0
for i in range(5):
    for j in range(i+1): k['m'].append(['p_bila_'+B[q],round(3.05+(j-i/2)*.0585,4),.7465,round(7.50+i*.0507,4),0]); q+=1
k['m']+=[['p_bila_biala',3.05,.7465,6.30,0],['p_trojkat',3.35,.7465,2.55,20],['p_bila_biala',2.86,.7465,3.30,0],['p_bila_bordo',3.22,.7465,3.72,0],['p_bila_zolta',2.90,.7465,2.15,0]]
k['m']+=[['p_stol_ok',5.95,0,3.0,0],['p_fotel3',5.95,0,2.06,180],['p_fotel3',5.95,0,3.94,0],['p_radiola',5.95,0,.525,180],['p_stol_ok',5.95,0,6.9,0],['p_fotel3_r',5.95,0,5.96,180],['p_fotel3_r',5.95,0,7.84,0]]
for x in (1.02,2.22,3.42): k['m'].append(['p_lada_o',x,0,10.05,0])
for x in (1.02,1.92,2.82,3.72): k['m'].append(['p_hoker',x,0,9.43,0])
k['m']+=[['p_stojak',.40,.50,5.0,270]]+[['p_kij',.445,.545,z,0] for z in (4.70,4.82,5.06,5.18)]+[['p_ryby',7.072,1.42,6.9,90],['p_zegar_h',.428,1.75,8.35,270]]
k['m']+=[['p_komoda',2.10,0,12.255,0],['p_barek_s',2.10,1.26,12.497,0]]
rb=random.Random(5)
for y in (1.3325,1.6675,2.0025):   # butelki stoją grupami, z przerwami, każda półka inna
    x=1.20+rb.uniform(0,.15)
    while x<2.98:
        t=rb.choice(['p_but1','p_but2','p_but3','p_szkl','p_szkl'])
        for _ in range(rb.choice([1,2,3])):
            if x<3.02: k['m'].append([t,round(x,3),y,12.39,rb.randrange(0,360,15)]); x+=.098 if t!='p_szkl' else .082
        x+=rb.uniform(.04,.22)
k['m']+=[[t,x,1.091,z,0] for t,x,z in (('p_szkl',1.75,10.02),('p_szkl',1.86,10.09),('p_but2',3.62,10.12))]
# --- sypialnia w apartamencie VIP: cały komplet mahoniowy z mosiężną listewką, jasne ściany i jasna kapa (ustawienie na próbę, na wymiarach prawdziwej sypialni) ---
v=c(W['vip_sypialnia']); v.update(id='prl_vip',n='Sypialnia VIP'); v['o']=dict(f='s-wykladzina-granat',w='s-tapeta-prl-bez',a={'n':'s-tapeta-prl-paski'},c='p-mahon',cw=.09,h=3.34,zp=0,ob=145,oram='p-mahon',dr='d-fornir')
v['m']=[['p_vip_lozko',2.30,0,6.505,180],['p_vip_nocna',1.00,0,5.70,180],['p_vip_nocna',3.60,0,5.70,180],['p_lampka_h',1.00,.553,5.70,180],['p_lampka_h',3.60,.553,5.70,180],
 ['p_vip_rtv',2.30,0,8.700,0],['p_tv_s',2.30,.629,8.655,0],['p_vip_sciana',4.72,0,8.700,0],['p_fotel2',4.75,0,5.98,180],['p_plafon',3.6,3.34,7.2,0]]
D=[]
import os
if 'DRZWI' in os.environ:   # sama ściana ze wszystkimi skrzydłami, tylko do zdjęcia
    H=[]; x=.45
    for t,w in (('d-skaj',.97),('d-pasy',.97),('d-lazienka',.97),('d-biale',.97),('d-jesion',.97),('d-sosna',.97),('d-fornir',1.6)): H.append([x,x+w,0,2.28,'d',0,t]); x+=w+.40
    D=[dict(id='prl_drzwi',n='Drzwi',S=[dict(s='n',c=0,a=0,b=x-.05+.10,h=H,ot=0)],F=[[0,x+.05,0,1.0]],bb=[0,x+.05,0,1.0],m=[],o=dict(f='s-jodelka',w='s-tapeta-prl-bez',c='p-orzech',cw=.09,h=2.7,zp=0,ob=20,oram='p-orzech'))]
G=[g for g in A if g[0]!='Próbka PRL']; json.dump([['Próbka PRL',[r,l,b,k,v]+D]]+G,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':'))
