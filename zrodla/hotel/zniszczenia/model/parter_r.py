# wykonywane w siatka2.py: PARTER Z PLANU wokół holu. Każde pomieszczenie ma swoje ściany, podłogę, sufit i otwory dokładnie z rzutu, a to, co widać z holu, przez okna i wyrwę, także sprzęty.
RP=np.random.default_rng(404); LP=RP.random; P0=P[0]
POKR=[r for r in P0['R'] if r['id'] not in('hol','winda_1','winda_2')]; YS0=3.34
def mat_(m,z='s-tynk'): return m if m and os.path.exists(S+f'tek/t/{m}.png') else {'s-farba-blekit':'s-olejna-niebieska','s-farba-piasek':'s-tynk-piasek','s-farba-szalwia':'s-tynk-szalwia','s-plytki-blekit':'s-plytki-prl','s-plytki-piasek':'s-glazura-biala'}.get(m,z)
WIL=dict(wc_m=.5,wc_k=.5,wc_p=.35,kuchnia_b=.3,fryzjer=.3,schody=.3)      # gdzie stała woda: ciemniej i bardziej zielono
def sc_(r,s):      # jedna ściana pokoju: lico z otworami, lamperia, ościeża
    o=r['o']; c,a,b=s['c'],s['a'],s['b']; n={'n':(0,0,1),'s':(0,0,-1),'w':(1,0,0),'e':(-1,0,0)}[s['s']]; os_=s['s'] in 'ns'; zew=min(abs(c-.3),abs(c-33.3))<.02 if os_ else min(abs(c-.4),abs(c-24.8))<.02
    pk=(lambda u,y,w:(u,y,c-n[2]*w)) if os_ else (lambda u,y,w:(c-n[0]*w,y,u)); g=box(a,0,b,YS0); H_=[h for h in s['h'] if h[3]-h[2]>.1]
    for h in H_: g=g.difference(box(h[0],h[2]-(.01 if h[2]<.05 else 0),h[1],min(h[3],YS0-.02)))
    w,l,lh=mat_(o.get('w')),o.get('l') and mat_(o['l']),o.get('lh') or 0; wl=WIL.get(r['id'],.1)
    for m,pas,k in(((l,box(-99,-1,99,lh),(.84,.82,.78)),(w,box(-99,lh,99,9),(.88,.86,.81))) if l and lh else ((w,box(-99,-1,99,9),(.86,.84,.79)),)):
        for q in zl(g.intersection(pas),.002): V,T=troj(q); sciana(np.array([pk(u,y,0) for u,y in V]),T,n,m,V/kafel(m),np.array(k)*(1-.25*wl)*np.array([1-.10*wl,1,1-.22*wl]),'n',ID)
    for h in H_:      # ościeża: do połowy muru przy drzwiach, do szyby przy oknach
        y0,y1=h[2],min(h[3],YS0-.02); gl=.17 if zew and os_ else .26 if zew else .16 if abs(c-7.05)<.03 or abs(c-17.95)<.03 else .09
        if (abs(c-7.05)<.03 or abs(c-17.95)<.03) and h[4]=='p' : continue      # przejścia i okienka od holu mają już obramowanie
        for p4,nn in((((h[0],y0),(h[0],y1)),(1,0)),(((h[1],y0),(h[1],y1)),(-1,0)),(((h[0],y1),(h[1],y1)),(0,-1)))+((((h[0],y0),(h[1],y0)),(0,1)),):
            if nn==(0,1) and y0<.05 and zew: continue
            (u0,v0),(u1,v1)=p4; V=np.array([pk(u0,v0,0),pk(u1,v1,0),pk(u1,v1,gl),pk(u0,v0,gl)]); d=np.array(pk(nn[0],nn[1],0))-np.array(pk(0,0,0)); sciana(V,np.array([[0,1,2],[0,2,3]]),d,'s-tynk',np.array([[v0+u0,0],[v1+u1,0],[v1+u1,gl],[v0+u0,gl]]),(.78,.75,.69),'n',ID)
def plyta_(P4,gr_,n,k):      # skrzydło drzwi: płaska skrzynka
    P4=np.array(P4,float); d=np.array(n,float)*gr_
    for q,nn in((P4,-np.array(n)),(P4+d,n)): sciana(q,np.array([[0,1,2],[0,2,3]]),nn,'mebel',np.zeros((4,2)),k,'n',ID)
    for i in range(4): q=np.array([P4[i],P4[(i+1)%4],P4[(i+1)%4]+d,P4[i]+d]); sciana(q,np.array([[0,1,2],[0,2,3]]),q.mean(0)-(P4.mean(0)+d/2),'mebel',np.zeros((4,2)),np.array(k)*.8,'n',ID)
def skrzydlo(x,z,ex,ez,sz,h,kat,k):      # zawias (x,z), kierunek zamkniętego skrzydła (ex,ez), obrót w radianach
    c_,s_=math.cos(kat),math.sin(kat); d=np.array([ex*c_-ez*s_,0,ex*s_+ez*c_])*(sz-.03); o=np.array([x,.02,z]); u=np.array([0,h-.05,0]); plyta_([o,o+d,o+d+u,o+u],.04,np.array([-d[2],0,d[0]])/(sz-.03),k)
DW={'p-orzech':(.27,.18,.12),'p-mahon':(.24,.12,.09),'p-jesion':(.46,.36,.24),'s-olejna-biala':(.58,.56,.50)}
ZR=[]
for r in POKR:
    o=r['o']; F=unary_union([box(f[0],f[2],f[1],f[3]) for f in r['F']]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
    F=unary_union([F]+[box(min(s['a'],s['b']),min(s['c'],F.centroid.y if abs(s['c']-F.bounds[1])>.1 and abs(s['c']-F.bounds[3])>.1 else s['c']),max(s['a'],s['b']),s['c']) for s in ()]); x0,z0,x1,z1=F.bounds
    xs=[s['c'] for s in r['S'] if s['s'] in 'we']; zs=[s['c'] for s in r['S'] if s['s'] in 'ns']
    if len(r['F'])==1 and xs and zs: F=box(min(xs),min(zs),max(xs),max(zs))
    fo=mat_({'beton':'s-beton'}.get(o.get('f'),o.get('f')),'s-lastryko-prl'); wl=WIL.get(r['id'],.1)
    for g in zl(F):
        V,T=troj(g); sciana(np.c_[V[:,0],np.full(len(V),.0),V[:,1]],T,[0,1,0],fo,V/kafel(fo),np.array((.76,.74,.68))*(1-.2*wl),'n',ID); sciana(np.c_[V[:,0],np.full(len(V),YS0),V[:,1]],T,[0,-1,0],'s-tynk',V/kafel('s-tynk'),(.74,.72,.66),'n',ID)
    for s in r['S']: s['ot'] or sc_(r,s)
    ZR.append((r['id'],F))
# progi w przejściach i drzwiach: w grubości muru między dwiema podłogami
for w in P0['W']:
    for h in w['h']:
        if h[4] not in 'dp' or h[2]>.05 or w['t']>.36 and w.get('e'): continue
        a,b_=w['c']-w['t']/2-.10,w['c']+w['t']/2+.10; g=box(h[0],a,h[1],b_) if w['o']=='x' else box(a,h[0],b_,h[1])
        if w['o']=='x' and abs(w['c']-3.3)<.02 or w['c']==.15: continue
        for q in zl(g): V,T=troj(q); sciana(np.c_[V[:,0],np.full(len(V),-.004),V[:,1]],T,[0,1,0],'s-lastryko-prl',V/1.2,(.66,.62,.54),'n',ID)
# skrzydła między pokojami: każde w innym położeniu, kilku nie ma
KD=[1.25,None,-.5,1.9,.18,None,-1.35,2.3,.7]; i_=0
for w in P0['W']:
    if w.get('e') or w['v1']<2.5 or abs(w['c']-7.2)<.02 and w['o']=='z' or abs(w['c']-17.8)<.02 and w['o']=='z' and w['a']<1 or w['win'] or w['o']=='x' and w['c'] in(29.8,): continue
    for h in w['h']:
        if h[4]!='d' or h[1]-h[0]<.8: continue
        kt=KD[i_%9]; i_+=1
        if kt is None: continue
        m=(h[0]+h[1])/2; r=pokoj(0,m,w['c']+.6) if w['o']=='x' else pokoj(0,w['c']+.6,m); k=np.array(DW.get((r or {'o':{}})['o'].get('dr'),(.42,.36,.28)))
        if h[1]-h[0]<1.2: skrzydlo(*((h[0]+.02,w['c'],1,0) if w['o']=='x' else (w['c'],h[0]+.02,0,1)),h[1]-h[0],min(h[3],2.2),kt,k)
        else: [skrzydlo(*((e,w['c'],zn,0) if w['o']=='x' else (w['c'],e,0,zn)),(h[1]-h[0])/2,2.2,kt*zn*q,k) for e,zn,q in((h[0]+.02,1,1),(h[1]-.02,-1,.4))]
# ścianki kabin
for w in P0['W']:
    if w['v1']>2.5 or w['v1']<2: continue
    g=box(w['a'],.12,w['b'],2.02)
    for h in w['h']: g=g.difference(box(h[0],0,h[1],1.97))
    for q in zl(g):
        V,T=troj(q)
        for sg in(-1,1): e=w['c']+sg*.02; sciana(np.array([(u,y,e) if w['o']=='x' else (e,y,u) for u,y in V]),T,(0,0,sg) if w['o']=='x' else (sg,0,0),'mebel',np.zeros((len(V),2)),(.55,.58,.55),'n',ID)
    for j,h in enumerate(w['h']):
        if j!=1: skrzydlo(w['c'],h[0],0,1,h[1]-h[0],1.95,(.9,0,-.5)[j],(.52,.55,.52))
# --- sprzęty: duże zostały, część się przewróciła, część wyniesiono ---
WIDAC={'szatnia':(14,.5),'kiosk':(10,.5),'wymiana':(7,.45),'kasa':(6,.45),'biuro':(8,.45),'kierownik':(8,.45),'bar':(18,.42),'kawiarnia':(26,.42),'fryzjer':(9,.45),'wc_p':(3,.4),'wc_m':(6,.3),'kuchnia_b':(8,.5),'przyjecie':(4,.5),'bagaz':(4,.6),'spizarnia':(3,.8),'dostawy':(3,.5)}
OBL={}; ilm=tr_=0
for r,F in ZR:
    if r not in WIDAC: continue
    ile,mn=WIDAC[r]; K=[]
    for a in P0['M']:
        if a[0] not in MOD or not F.buffer(.12).contains(Point(a[1],a[3])) or re.search('zaslon|okno|firan|rolet|zaluz|lampa|plafon|kinkiet|zyrand|dywan|ramiacz|kabina',a[0]): continue
        bb=MOD[a[0]][0][1]; wy=np.array(bb[3:])-np.array(bb[:3]); s=np.sort(wy)
        if s[1]<mn*.7 or s[2]<mn: continue
        K.append((-(np.prod(wy+.1)*(1.7 if a[2]>.6 else 1)),a,wy))
    K.sort(key=lambda t:t[0]); paltow=0
    for _,a,wy in K[:ile]:
        n,x,y,z,ob=a[:5]; lek=re.search('krzes|hoker|fotel_b|taboret|stolik|wozek|wieszak',n) is not None
        if lek and LP()<.22: continue
        q,nn,fc=model2(n,.045 if re.search('stolik|hoker|krzes|stol4',n) else .10 if wy.max()<1.3 else .15); dre=czy_drewniany(q,fc); lam=dre and y<.05 and LP()<(.16 if wy.max()>.8 else .10); q,nn,fc=zgnile_nogi(q,nn,fc) if dre and y<.05 and LP()<.6 and not lam else (q,nn,fc); A=q.reshape(-1,3).copy(); N_=np.repeat(nn,3,0); kl_=fc[:,3:]; fc=fc[:,:3]; R=ry_(math.radians(ob)); kd=.72+.12*LP()
        if lek and LP()<.45:      # przewrócone: na bok albo na oparcie, oparte o podłogę
            M=rx_(1.5708*(1 if LP()<.5 else -1)+.10*(LP()-.5)) if LP()<.6 else np.array([[0,-1,0],[1,0,0],[0,0,1.]]); A=A@M.T; N_=N_@M.T; A[:,1]-=A[:,1].min(); y=0; ob_=LP()*6.3; R=ry_(ob_); x+=.25*(LP()-.5); z+=.25*(LP()-.5)
        A=A@R.T; N_=N_@R.T; sz=(fc@[.3,.59,.11])[:,None]; fc=(fc*.6+sz*.4)*np.array([.84,.80,.72])*kd; g=nn[:,1]>.55; fc[g]=fc[g]*.55+np.array([.33,.31,.26])*.45
        X=A+np.array([x-12.5,max(y,0)+.006,-z])
        if lam:      # zgniło i zawaliło się samo
            for Q_,M_,F_ in zlam(X.reshape(-1,3,3),N_[::3],np.c_[fc,kl_],R@np.eye(3)[int(np.argmax(wy))],.45)+drzazgi(X.mean(0),1.2,fc.mean(0),4,.006): kw_=Kawal(); kw_.__enter__(); dodaj('mebel',Q_.reshape(-1,3),np.repeat(M_,3,0),np.zeros((len(Q_)*3,2)),mal(F_),'n'); kw_.__exit__()
            ilm+=1; continue
        dodaj('mebel',X,N_,np.zeros((len(X),2)),mal(np.c_[fc,kl_]),'n'); ilm+=1; tr_+=len(q)
# --- to, co leży: tynk, kartki, liście; przy dziurach i oknach zieleń ---
for r,F in ZR:
    x0,z0,x1,z1=F.bounds; w=WIL.get(r,.1); wid=r in WIDAC
    if r in('schody',): continue
    for _ in range(int(F.area*(.55 if wid else .25))):
        x,z=x0+(x1-x0)*LP(),z0+(z1-z0)*LP(); F.buffer(-.15).contains(Point(x,z)) and gruda([x-12.5,.02,-z],.07+RP.exponential(.07),(.82,.79,.73))
    if wid:
        for _ in range(int(F.area*.30)):      # rozrzucone papiery
            x,z=x0+.3+(x1-x0-.6)*LP(),z0+.3+(z1-z0-.6)*LP(); a=LP()*6.3; d=np.array([math.cos(a),0,math.sin(a)])*.15; t=np.array([-d[2],0,d[0]])*.7; c=np.array([x,.010+.006*LP(),z]); sciana(np.array([c-d-t,c+d-t,c+d+t+[0,.03*LP(),0],c-d+t]),np.array([[0,1,2],[0,2,3]]),[0,1,0],'mebel',np.zeros((4,2)),np.array((.60,.57,.48))*(.8+.3*LP()),'n',ID)
    for _ in range(int(F.area*w*.55)):
        x,z=x0+.2+(x1-x0-.4)*LP(),z0+.2+(z1-z0-.4)*LP(); podusz(x,0,z,.14+.22*LP(),.03+.03*LP(),sp=.6+.7*LP())
# pod oknami z prawej i przy wejściach z holu mech wchodzi do środka
for h in P0['W'][5]['h']:
    for _ in range(4): z=h[0]+(h[1]-h[0])*LP(); podusz(24.55-.5*LP()**2,0,z,.16+.18*LP(),.05)
    LP()<.7 and paproc(24.5,.02,h[0]+.3+(h[1]-h[0]-.6)*LP(),.42)
for _ in range(7): x=.75+.9*LP(); z=12.9+1.2*LP(); podusz(x,0,z,.22+.2*LP(),.06)
print('parter: pokoi',len(ZR),'sprzętów',ilm,'trójkątów',tr_)
