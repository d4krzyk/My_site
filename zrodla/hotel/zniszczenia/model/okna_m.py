# wykonywane w siatka2.py: wszystkie okna, pokoje za nimi, meble, zasłony
import okna_r as OR
from okna_r import *
OR.BEZ=lambda p:unary_union([LOB.buffer(.10,join_style=2)]+([box(SZR[p][0][0]-.02,SZR[p][0][2]-.02,SZR[p][0][1]+.02,22.7)] if p in SZR else [])) if 0<p<34 else Polygon()
JUZ=set()
def mebel_(a,siat,y0,cz=.80):
    kj=(a[0],round(a[1],1),round(a[3],1),round(y0/H)); 
    if kj in JUZ: return 0
    JUZ.add(kj)
    n,x,y,z,ob=a[:5]; q,nn,fc=model2(n,siat); q,nn,fc=zgnile_nogi(q,nn,fc) if y<.05 and len(q)>20 and czy_drewniany(q,fc) and LD()<.5 else (q,nn,fc); co,si=math.cos(math.radians(ob)),math.sin(math.radians(ob)); f=lambda L:np.c_[co*L[:,0]+si*L[:,2],L[:,1],-(-si*L[:,0]+co*L[:,2])]; A=q.reshape(-1,3); dodaj('mebel',f(A)+np.array([x-12.5,y0+y+.04,-z]),f(np.repeat(nn,3,0)),np.zeros((len(A),2)),mal(fc,cz),'n'); return len(q)
def zaslona(t,kol,w=.26):
    x0,y0,x1,y1=t['P'].bounds; W_=x1-x0
    kar=[t['o']+a*t['eu']+b_*t['ev']-c_*t['n'] for a in(x0-.16,x1+.16) for b_ in(y1+.0,y1+.09) for c_ in(.06,w+.05)]; cs_=np.mean(kar,0)      # karnisz
    for f_ in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): q_=np.array([kar[i] for i in f_]); sciana(q_,np.array([[0,1,2],[0,2,3]]),q_.mean(0)-cs_,'mebel',np.full((4,2),.19),(.30,.22,.15),'n',W3)
    for s in((0,1) if L9()<.55 else ((0,) if L9()<.5 else (1,))):
        sz=min(W_*.42,.35+.5*L9()); a=x0-.06 if s==0 else x1+.06-sz; n=max(3,int(sz/.13)); X=np.linspace(a,a+sz,n+1); D=np.where(np.arange(n+1)%2,.045,-.045)+.02*L9(n+1); dol=y0-.15+(0 if L9()<.5 else (y1-y0)*(.2+.5*L9()))+np.cumsum((L9(n+1)-.5)*.34); g=y1+.05-(np.linspace(0,.35*L9(),n+1) if L9()<.3 else 0)
        for i in range(n):
            V=np.array([[X[i],dol[i]],[X[i+1],dol[i+1]],[X[i+1],y1+.05],[X[i],y1+.05]]); P=t['o']+V[:,:1]*t['eu']+V[:,1:]*t['ev']-(w+np.array([D[i],D[i+1],D[i+1],D[i]]))[:,None]*t['n']; sciana(P,np.array([[0,1,2],[0,2,3]]),t['n'],'mebel',np.full((4,2),.31),np.array(kol)*(.86 if i%2 else 1.05),'n',W3)
TAF=tafle(); print('tafli',len(TAF))
wyk_=[t for t in TAF if (t['c'][2]<-.25 and t['c'][0]<20) or (t['c'][0]<-.25 and t['c'][2]<20)]; zwy=[t for t in TAF if not any(t is q for q in wyk_)]
# --- wykusze: trzy odcinki łuku to jedna gięta szyba między słupkami ---
LUK=collections.defaultdict(list)
for t in wyk_: LUK[('f' if t['c'][2]<-.25 and t['c'][0]>5 else 'l',int((t['c'][1]+.4)/H))].append(t)
ILO=collections.Counter(); POKOJE={}
def stan_(d,p,nisko): return 'puste' if d<1.2 else (.06,.14,.62) if d<5 else (.16,.36,.84) if nisko else (.34,.52,.86)
for (s,p),L in sorted(LUK.items()):
    L.sort(key=lambda t:t['c'][0] if s=='f' else t['c'][2]); y0=min((t['o'][1]+t['P'].bounds[1]) for t in L)
    for i in range(0,len(L),3):
        G_=L[i:i+3]; u=0; S_=[]
        for t in G_:
            eu=t['eu']; kier=eu[0] if s=='f' else eu[2]; a,_,b_,_=t['P'].bounds; l=b_-a; o=t['o']+eu*a if kier>0 else t['o']+eu*b_; eu2=eu if kier>0 else -eu; o=o+t['ev']*t['P'].bounds[1]; S_.append(dict(o=o,eu=eu2,ev=t['ev'],n=t['n'],u=u,l=l)); u+=l
        h=G_[0]['P'].bounds[3]-G_[0]['P'].bounds[1]; c=np.mean([t['c'] for t in G_],0); d=min(wyrwane(t['c']+np.array([0,v_,0]),t['n']) for t in G_ for v_ in(-1.6,-1.25,0,1.25,1.6))
        d=min([d]+[wyrwane(q['o']+q['eu']*(q['l'] if e else 0)+np.array([0,v_,0]),q['n'])-.20 for e,q in((0,S_[0]),(1,S_[-1])) for v_ in(-.75,-.35,h+.35,h+.75)])
        if d<0: ILO['brak']+=1; continue
        t=dict(seg=S_,P=box(0,0,u,h),n=G_[len(G_)//2]['n'],ev=G_[0]['ev'],eu=S_[len(S_)//2]['eu'],c=c); ILO['szyb']+=okno(t,stan_(d,p,False),.5+.3*L9(),1)
    pt=[np.array([t['c'][0],t['c'][2]])+np.array([t['n'][0],t['n'][2]])*-.16 for t in L]
    if s=='f': pol=Polygon([(x,z) for x,z in pt]+[(17.1,.3),(17.1,6.),(7.9,6.),(7.9,.3)]).buffer(0)
    else: a,b_=min(q[1] for q in pt),max(q[1] for q in pt); pol=Polygon([(x,z) for x,z in pt]+[(.3,b_+.2),(6.,b_+.2),(6.,a-.2),(.3,a-.2)]).buffer(0)
    if s=='f' and 18<=p<=21: continue      # tu widać prawdziwe piętra w wyrwie
    r=pokoj(p,(9. if s=='f' else 1.5),(1.5 if s=='f' else np.mean([q[1] for q in pt]))); pudlo(p,pol,r,('z',0.,1) if s=='f' else ('x',0.,1),6.,zap=4.)
    for a in sorted([a for a in P[p]['M'] if a[0] in MOD and pol.buffer(-.2).contains(Point(a[1],a[3]))],key=lambda a:-np.prod(np.array(MOD[a[0]][0][1][3:])-np.array(MOD[a[0]][0][1][:3])))[:2]: mebel_(a,.18,p*H)
# --- zwykłe okna ---
GRU=collections.defaultdict(list)
for t in zwy:
    x,y,z=t['c']; n=t['n']; p=int((y+.45)/H); d=wyrwane(t['c'],n); pz=abs(n[1])<.1
    if d<0: ILO['brak']+=1; continue
    fr_=n[2]<-.9 and z<1; kadr=fr_ and p<11; okno(t,stan_(d,p,p<9),.45+.35*L9(),0 if kadr or d<4 else 2); ILO['okna']+=1
    if not pz or x>25.4: continue
    if z<.6 and fr_: f=('z',0.,1)
    elif x<.6 and n[0]<-.9 and z<22.7: f=('x',0.,1)
    elif x>24.6 and n[0]>.9: f=('x',25.2,-1)
    elif z>33 and n[2]>.9: f=('z',33.6,-1)
    else: ILO['bez pokoju']+=1; f=('z' if abs(n[2])>.5 else 'x',z if abs(n[2])>.5 else x,-1 if n[2]+n[0]>0 else 1)
    u=x if f[0]=='z' else z; GRU[(p,f)].append((u,t,d))
mebli=0
def kadr3(p,t,F,r):
    x0,_,x1,_=F.bounds; cx=t['c'][0]; x0=max(x0,cx-2.6); x1=min(x1,cx+2.6); Y=p*H+3.19; war=p%3
    for k,(x,z,dl) in enumerate(((cx-.75,1.15,.55),(cx+.85,2.5,.62),(cx-.9,4.1,.6))):      # kule na prętach, jedna zerwana wisi krzywo
        if not F.contains(Point(x,z)) or (k==war and p%2): continue
        kr=(.34 if k==(war+1)%3 else .03); d=np.array([math.sin(kr)*(1 if k%2 else -1),-math.cos(kr),.1*kr]); A=np.array([x,Y,z]); B_=A+d*dl; s_=np.array([.014,0,0]); w_=np.array([0,0,.014])
        for e in(s_,w_): sciana(np.array([A-e,A+e,B_+e,B_-e]),np.array([[0,1,2],[0,2,3]]),np.array([0,0,-1.]) if e is s_ else np.array([-1.,0,0]),'mebel',np.zeros((4,2)),(.30,.22,.17),'n',W3)
        C_=B_+d*.17; R_=.19
        for i in range(8):
            for j in range(5):
                if k==(war+2)%3 and j>2 and i<5: continue      # stłuczony klosz
                q=[C_+R_*np.array([math.sin(b_)*math.cos(a_),math.cos(b_),math.sin(b_)*math.sin(a_)]) for a_,b_ in((i*.7854,j*.6283),((i+1)*.7854,j*.6283),((i+1)*.7854,(j+1)*.6283),(i*.7854,(j+1)*.6283))]; T=np.array([[0,1,2],[0,2,3]]); T=T[1:] if j==0 else T[:1] if j==4 else T; sciana(np.array(q),T,np.mean(q,0)-C_,'mebel',np.zeros((4,2)),(.86,.83,.74),'n',W3)
    zaslona(t,[(.56,.50,.40),(.40,.20,.18),(.27,.31,.37),(.52,.38,.22)][p%4])
for (p,f),L in sorted(GRU.items(),key=str):
    L.sort(key=lambda q:q[0]); zajete=[]
    for i,(u,t,d) in enumerate(L):
        x,y,z=t['c']; ci=np.array([x,z])-np.array([t['n'][0],t['n'][2]])*.9; r=pokoj(p,*ci); sz=t['P'].bounds[2]-t['P'].bounds[0]
        if r: F=unary_union([box(a[0]-.04,a[2]-.04,a[1]+.04,a[3]+.04) for a in r['F']]); k=r['id']
        else:
            a=max(u-sz/2-1.1,(L[i-1][0]+u)/2+.06 if i else -99); b_=min(u+sz/2+1.1,(L[i+1][0]+u)/2-.06 if i<len(L)-1 else 99)
            F=box(max(a,.4),-99,min(b_,24.8 if f[1]<1 or f[1]==33.6 else 99),199) if f[0]=='z' else box(-99,max(a,.3),199,min(b_,33.2)); k=('g',i); 
        prawd=any(pole(*q,'x')>-6.4 for q in((x,y,z),(ci[0],y,ci[1]),(ci[0]-t['n'][0]*3,y,ci[1]-t['n'][2]*3))) or (p in(18,19,20,21) and z<8 and 5<x<20) or (d<3.2)
        if p in P and 7.9<p<27 and L9()<.50 and sz>.9 and 'seg' not in t: zaslona(t,[(.47,.42,.34),(.34,.17,.16),(.24,.27,.34),(.50,.47,.40)][(p*7+i*3)%4])
        elif p<8 and p and L9()<.30 and sz>1.3 and not(z<.6 and fr_): zaslona(t,[(.42,.37,.28),(.30,.20,.17)][p%2])
        if p<8 and f==('z',0.,1): print('kadr',p,round(x,1),prawd,k,k in zajete,round(d,1),[round(pole(*q,'x'),1) for q in((x,y,z),(ci[0],y,ci[1]),(ci[0]-t['n'][0]*3,y,ci[1]-t['n'][2]*3))])
        if prawd or k in zajete or p>33 or p==0: continue
        zajete.append(k); pudlo(p,F,r,f)
        if p not in P: continue
        pas=(box(-9,f[1],99,f[1]+4.6) if f[2]>0 else box(-9,f[1]-4.6,99,f[1])) if f[0]=='z' else (box(f[1],-9,f[1]+4.6,99) if f[2]>0 else box(f[1]-4.6,-9,f[1],99)); pol=F.intersection(pas)
        K=[a for a in P[p]['M'] if a[0] in MOD and pol.buffer(.05).contains(Point(a[1],a[3])) and not re.search('zaslon|okno|firan|rolet|zaluz',a[0])]; wym=lambda a:np.sort(np.array(MOD[a[0]][0][1][3:])-np.array(MOD[a[0]][0][1][:3])); K=[a for a in K if wym(a)[1]>.3 and wym(a)[2]>.45]; K.sort(key=lambda a:-np.prod(wym(a)+.1)*(1.6 if a[2]>1.5 else 1))
        for a in K[:12 if p<8 and f==("z",0.,1) else 3 if p<8 else 1]: mebli+=mebel_(a,.075 if p<8 and f==("z",0.,1) else .22,p*H)
        if p<8 and f==('z',0.,1) and p>=2: kadr3(p,t,F,r)
# --- sale wysunięcia za skośnymi szybami ---
xs=lambda y:25.2+(y-88.4)*22/25
for p,y1 in((25,93.4),(26,97.),(27,100.6),(28,107.8),(30,115.),(32,118.6),(33,122.)):
    a,b_=p*H+.05,y1; xa,xb=min(xs(a)-.35,46.7),min(xs(b_)-.35,46.7); w,l,lh,fo=barwy(p,None); m=ok_({'beton':'s-beton'}.get(fo,fo))
    for g,y,n,mm,k in((box(25.5,8.85,xa,33.1),a,[0,1,0],m,(.80,.78,.74)),(box(25.5,8.85,xb,33.1).difference(BASEN if b_>120.5 else Polygon()),b_,[0,-1,0],'s-tynk',(.76,.74,.70))): V,T=troj(g); sciana(np.c_[V[:,0],np.full(len(V),y),V[:,1]],T,n,mm,V/kafel(mm),k,'n',W3)
    b_=min(b_,120.25)      # pod niecką basenu
    V=np.array([[25.5,a,8.85],[25.5,a,33.1],[25.5,b_,33.1],[25.5,b_,8.85]]); w=ok_(w); sciana(V,np.array([[0,1,2],[0,2,3]]),[1,0,0],w,V[:,[2,1]]/kafel(w),(.84,.82,.78),'n',W3)
# --- pas okien między skorupami wind ---
for p in range(34):
    y=p*H; t=dict(o=np.array([-4.20,0,25.74]),eu=np.array([0,0,1.]),ev=np.array([0,1.,0]),n=np.array([-1.,0,0]),P=box(0,y+.84,.92,y+3.34),c=np.array([-4.2,y+2,26.2])); d=99.
    if min(LICA_['sz2'].distance(Point(-4.2+5,y+2)) if 0 else 99,0 if 30<y<36 else 9)<1: okno(t,'puste',.5,2)
    else: okno(t,(.30,.5,.85),.5,2)
pickle.dump([dict(o=t['o'],eu=t['eu'],n=t['n'],c=t['c'],b=t['P'].bounds,w=t['P'].area>.9*(t['P'].bounds[2]-t['P'].bounds[0])*(t['P'].bounds[3]-t['P'].bounds[1])) for t in TAF],open('taf.pkl','wb'))
print('okna',dict(ILO),'trójkąty mebli',mebli)
