# wspólny początek układów pięter 2–7: klasa A z parter.py, komplety drewna, narzędzia. Użycie: exec(open('nag.py').read()); PI_='2'
PS=open('parter.py').read(); PK_=('2','3','4','5','6','6.4')
exec(PS[:PS.index('# ---------- szatnia')].replace("PK.P['0']['W']=[w for w in W0 if not (w['e']==0 and w['t'] in(.05,.06) and w['c']<12.5 and w['b']<12.6)]","[PK.P[k].update(W=[w for w in PK.P[k]['W'] if not (w['e']==0 and w['t'] in(.05,.06))]) for k in PK_]").replace("def __init__(s,id,n,x,z,o): r=pokoj('0',x,z,{})","def __init__(s,id,n,x,z,o): r=pokoj(PI_,x,z,dict(kadr=o.pop('kadr')) if 'kadr' in o else {})"))
for k_ in PK_:   # szpary po 2–5 cm na stykach ścianek działowych zlewały sąsiednie pokoje w jeden
    PK.P[k_]['W']=[{**w,'a':w['a']-.04,'b':w['b']+.04} if w['t']<.2 and not w['e'] else w for w in PK.P[k_]['W']]
exec(PS[PS.index('OL_=lambda'):PS.index('# ---------- przedsionek toalet')])
MAH=dict(l='s-boazeria-ciemna',lh=.96,lt='p-mahon',c='p-mahon',oram='p-mahon',dr='p-mahon'); LAT=dict(l='s-boazeria-ciemna',lh=.96,lt='p-orzech'); JES=dict(l='s-boazeria-sosna',lh=.96,lt='p-jesion',c='p-jesion',oram='p-jesion',dr='d-jesion'); OL=dict(l='s-olejna-piasek',lh=1.45,lt=None)
def swiatla(s,id,P): [s.d(id,x,z,0,s.r['o']['h']) for x,z in P]
def segr(s,i,seed,ys=(.7435,1.1235),p=.6):
    R=random.Random(seed)
    for y in ys:
        u=-.385+R.random()*.12
        while u<.36:
            if R.random()<p: s.na(i,'p_segr_'+R.choice('aabcc'),u,-.02,0,y); u+=.076
            else: u+=R.uniform(.08,.22)
def okna(s,rodz,grzej=True):   # rodz: r ciemne zasłony, z żaluzje, s mleczny dół, m mleczne, e jasne zasłony; tak samo widać je z ulicy
    n=len(s.r['m']); lt=s.r['o'].get('lt'); 
    if rodz in 'zsm': s.r['o']['lt']=None
    s.okn(grzej=grzej); s.r['o']['lt']=lt
    for m in s.r['m'][n:]:
        if m[0].startswith('p_okno'):
            m[0]+='_'+rodz; pi=m[4]%180==0; k,q=(1,3) if pi else (3,1)   # zasłona szersza niż ściana: węższa i przesunięta, okno dalej całe zakryte
            S=[w for w in s.r['S'] if (w['s'] in 'ns')==pi and abs(w['c']-m[q])<.3 and w['a']<m[k]<w['b']] if WY.get(m[0]) else []
            if S:
                h=WY[m[0]][3]; a=max(m[k]-h,S[0]['a']+.012); b=min(m[k]+h,S[0]['b']-.012)
                if b-a<2*h-.004: m[k]=q_((a+b)/2); m[:]=m[:5]+[0,round((b-a)/2/h,3)]
    H=[(w,h) for w in s.r['S'] for h in w['h'] if h[4]=='o' and h[2]>=2]   # naświetla między pokojami nie mają zasłon ani kaloryfera
    s.r['m'][n:]=[m for m in s.r['m'][n:] if not any(abs((m[1] if w['s'] in 'ns' else m[3])-(h[0]+h[1])/2)<.3 and abs((m[3] if w['s'] in 'ns' else m[1])-w['c'])<.35 for w,h in H)]
def barek(s,m,seed,ile=.8):   # butelki i szkło w p_barek_*: w każdym inaczej
    R=random.Random(seed)
    for y in (.0725,.4075,.7425):
        u=-.92+R.random()*.1
        while u<.94:
            n=R.choice(['p_but1','p_but2','p_but3','p_szkl','p_szkl'] if y<.7 else ['p_kiel','p_kiel','p_but1']); s.na(m,n,u,-.09,R.uniform(-15,15),y); u+=R.uniform(.09,.13) if R.random()<ile else R.uniform(.2,.36)
def przy(s,t,krz,M,R,luz=.06):   # krzesła dookoła stołu t: (u, v, obrót) w układzie stołu
    a=s.r['m'][t]; h=math.radians(a[4])
    for u,v,r in M: g=1+R.uniform(-.01,luz); s.d(krz,a[1]+(u*math.cos(h)+v*math.sin(h))*g,a[3]+(-u*math.sin(h)+v*math.cos(h))*g,a[4]+r+R.uniform(-6,6),a[2] if 0 else 0)
def pelne(s,i,L,ys,u0,u1,v,seed,luz=(.01,.05),przerwa=.15):   # rzeczy z listy L na półkach mebla i od u0 do u1; kolejność i przerwy losowe
    R=random.Random(seed)
    for y in ys:
        u=u0+R.uniform(0,luz[1])
        while u<u1:
            n=R.choice(L); w=WY[n][3]-WY[n][0]
            if R.random()<przerwa: u+=R.uniform(.12,.3); continue
            if u+w>u1: break
            s.na(i,n,u-WY[n][0],v,0,y); u+=w+R.uniform(*luz)
def zapisz_(grupa):
    JS=json.load(open('pokoje.json')); G=[g for g in JS if g[0]==grupa]
    if G: G[0][1]=OUT
    else: JS.append([grupa,OUT])
    json.dump(JS,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print(grupa,len(OUT),{r['id']:len(r['m']) for r in OUT})
KOR=dict(LAT,f='s-wykladzina-luki',w='s-tapeta-luki',su='s-tynk',drs={'e':'p-orzech'},ob=-35)
def hol(k,o=KOR,ile=1):   # hol windy i korytarze: ten sam plan na każdym piętrze, inne są siedzenia, obrazy i kwiaty
    s=A(f'f{k}_hol','Hol windy i korytarz',9,25,dict(o)); s.L={'n':22.73,'s':29.7,'w':.4,'e':17.7}; s.lic=lambda q:s.L[q]
    [w['h'].insert(0,[5.57,6.58,0,2.28,'d',0] if k!=7 else [5.67,6.68,0,2.13,'d',0]) for w in s.r['S'] if w['s']=='n' and w['a']<5<w['b'] and abs(w['c']-12.7)<.02]   # drzwi w drugim kawałku tej samej ściany
    s.wisi('p_wezwanie','w',25.25,1.05); s.wisi(f'p_numer_{k}','w',25.25,1.40); s.wisi('p_tablica_h','s',2.60,1.15); s.wisi('p_hydrant','e',23.10 if k!=7 else 21.6,1.0)
    swiatla(s,'p_plafon',((3.0,26.2),(7.0,26.2),(11.0,24.8),(16.8,24.8),(16.8,28.6),(16.8,20.4),(16.8,16.0),(16.8,11.0),(16.8,6.0),(16.8,1.8),(10.9,20.4),(10.9,16.2),(12.6,13.4),(8.0,13.4),(3.0,13.4))); return s
def schody_(k,ost=0):
    s=A(f'f{k}_schody','Schody',12.6,27.7,{**dict(l=None,lt=None,c=None,w='s-tynk',f='s-lastryko-prl',dr='p-orzech',oram='p-orzech'),'ob':-25,'h':4.6}); [s.d(q,12.6,28.4,0) for q in ('p_schody_uo','p_schody_g','p_schody_d')]; s.r['F']=[[10.9,14.3,27.0,28.4],[10.9,12.5,28.4,31.1]]
    [w.update(l='s-boazeria-sosna',lh=1.0,lt='p-jesion') for w in s.r['S'] if w['s']=='n']; s.wisi(f'p_numer_{k}','s',11.42,3.12); s.wisi('p_gasnica','n',11.32,1.06); s.d('p_plafon',12.6,27.7,0,3.34)

def przeds(k,pl='a'):   # przedsionek między korytarzem a pokojem od frontu; z boku toaleta albo schowek
    s=A(f'f{k}_przed','Przedsionek',5.3,11,{**KOR,'ob':-35}); s.sc('p_lawka_h','e',11.0); s.wisi('p_plakat_'+pl,'e',11.0,1.30); s.sc('p_kwiat','n',4.0); swiatla(s,'p_plafon',((5.3,11.0),)); return s
def toal(k,w_,v):   # toaleta na piętrze: dwie kabiny, dwie umywalki
    s=A(f'f{k}_wc','Toaleta',1.9,11,dict(l='s-plytki-'+w_,lh=2.05,lt=None,c=None,f='s-lastryko-'+w_,w='s-farba-'+w_,dr='s-olejna-biala',oram='s-olejna-biala',ob=-35))
    for i in range(2): z=9.57+.402+.822*i; s.d('p_kabina_'+v,.4+1.503,z,270); s.d('p_wc_'+v,.4+.004+WY['p_wc_'+v][5],z,270)
    for x in (2.10,2.95): s.sc('p_umywalka_'+v,'s',x,luz=-.004); s.wisi('p_lustro','s',x,1.30); s.wisi('p_kinkiet_b','s',x,2.06)
    s.wisi('p_recznik_'+v,'n',2.70,1.25); s.sc('p_kosz_h','w',12.1); swiatla(s,'p_plafon',((2.5,11.0),)); return s

def gaz_drut(s,g,R):   # czasopisma na drucianym stojaku: na każdej półce dwa, oparte o druty, czasem jedno zabrane
    for j,(y,z) in enumerate(((.300,-.132),(.680,-.026),(1.060,.080))):
        for u in (-.17,.17):
            if R.random()<.18: continue
            s.na(g,'p_gazeta_'+R.choice('abc'),u+R.uniform(-.015,.015),z-.004,-90,y+.0105,-15.7)
def gaz_drazki(s,g,L): [s.na(g,'p_drazek_'+c,0,-.077-i*.055,0,.8135-i*.180) for i,c in L]
def gaz_polki(s,g,R):   # czasopisma na pochyłych półkach stojaka z orzecha, jak w holu
    for i in range(4):
        f=math.radians(6.6 if i<3 else 17.0); y=.130+i*.280+.0186+.008*math.sin(f); z=-.150+i*.070+.0025+.008*math.cos(f)
        for u in (-.19,.19):
            if R.random()>.15: s.na(g,'p_gazeta_'+R.choice('abc'),u,z,-90,y,-round(math.degrees(f),2))
