# wykonywane w siatka2.py: dalszy ciąg wyrwy nad szybem: rozerwana ściana, złamany taras i hol wind piętra pod nim
Y33=118.8
# przełom ściany: nad tarasem cienka skorupa, niżej pełny mur 40 cm
rant(UWA,lambda u,v,w:(.35-w,v,u),0.,.30,am=.22,krok=.30,prety=.75,opad=1.1,filtr=lambda c:122.45<c[1]<128.62)
rant(UWA,lambda u,v,w:(w,v,u),0.,.42,am=.16,krok=.26,prety=.8,opad=1.2,filtr=lambda c:c[1]<=122.40)
rant(UTA,lambda u,v,w:(u,122.4-w,v),0.,.36,am=.16,krok=.28,prety=.45,opad=1.5,filtr=lambda c:c[0]>.42)
# --- dziura przez wszystkie piętra: hole wind z planu, każdy strop złamany po swojemu, środek pusty aż do rumowiska na parterze ---
RSZ=np.random.default_rng(77); LSZ=RSZ.random
def skrzydlo_y(x,z,ex,ez,sz,h,kat,k,Y): c_,s_=math.cos(-kat),math.sin(-kat); d=np.array([ex*c_-ez*s_,0,ex*s_+ez*c_])*sz; o=np.array([x,Y+.01,z]); u=np.array([0,h,0]); plyta_([o,o+d,o+d+u,o+u],.04,np.array([-d[2],0,d[0]])/sz,k)
UPY[1]=US
WG={p:P[p] for p in range(1,8)}; PIE=[(8,18,('s-wykladzina-luki-rdza','s-tapeta-prl-paski')),(19,24,('s-wykladzina-luki','s-tapeta-galazki-w')),(25,29,('s-wykladzina-granat','s-tapeta-paski-n')),(30,32,('s-wykladzina-zielen','s-panele-mahon')),(18,18,('s-lastryko-prl','s-tynk')),(33,33,('s-lastryko-prl','s-tynk'))]
def wyg(p):      # podłoga, lamperia, ściana holu na piętrze
    if p<8: o=pokoj(p,2,25)['o']; return o['f'],o.get('l') or o['w'],o.get('lh') or .96,o['w']
    f,w=[q for a,b,q in PIE if a<=p<=b][-1]; return f,('s-olejna-szalwia' if p in(18,33) else w if p in(30,31,32) else 's-boazeria-ciemna'),(1.5 if p in(18,33) else .96),w
# ściana między holem wind a pokojem: tam, gdzie poszedł za nią strop, pękła razem z nim
OTW_={}
for p,(s_,b_) in SZR.items():
    R_=np.random.default_rng(300+p); pod_=UPY[p].bounds[1]<22.5; xa,xb=max(.62,b_[0]-.15),min(s_[1]-.25,b_[2]+.35); L_=[]; yd=-.01 if pod_ else 1.25+.5*R_.random()
    for y in np.linspace(yd,3.25,6): L_.append((xa+.34*R_.random(),y))
    for y in np.linspace(3.25,yd,6): L_.append((xb-.42*R_.random()+.10*y*(R_.random()-.3),y))
    if not pod_: L_+=[(xa+(xb-xa)*(1-t)+.1,yd+.45*(R_.random()-.5)) for t in(.3,.6)]
    OTW_[p]=Polygon(L_).buffer(0).intersection(box(.5,-.01,7.2,3.25))
def pokoj_za(p):
    Y=p*H; (x0,x1,z0,z1),_=SZR[p]; r=pokoj(p,2,21.5); w,(l,lh),f=malow(p,r); w,f=[{'beton':'s-beton'}.get(mat_(q_),mat_(q_)) for q_ in(w,f)]; l=mat_(l) if l else None; g0,g1=UPY[p],UPY[p+1]; B_=box(x0,z0,x1,z1); ok_=[box(h[0],h[2],h[1],h[3]) for s in P[p]['W'] if s['o']=='x' and abs(s['c']-.15)<.05 for h in s['h']]
    for g in zl(B_.difference(g0.buffer(.02))): V,T=troj(g); sciana(np.array([(a,Y,b_) for a,b_ in V]),T,[0,1,0],f,V/kafel(f),(.78,.76,.72),'z',ID)
    for g in zl(B_.difference(g1.buffer(.02))): V,T=troj(g); sciana(np.array([(a,Y+3.24,b_) for a,b_ in V]),T,[0,-1,0],'s-tynk',V/1.2,(.74,.72,.66),'z',ID)
    for g,pk,n in((box(x0,0,x1,3.24),lambda u,y:(u,Y+y,z0),(0,0,1)),(box(x0,0,x1,3.24).difference(OTW_[p]),lambda u,y:(u,Y+y,z1),(0,0,-1)),(box(z0,0,z1,3.24),lambda u,y:(x1,Y+y,u),(-1,0,0)),(box(z0,0,z1,3.24).difference(unary_union(ok_)),lambda u,y:(x0,Y+y,u),(1,0,0))):
        for m,pas,k in(((l,box(-1,-1,99,lh),(.82,.80,.75)),(w,box(-1,lh,99,9),(.86,.83,.77))) if l else ((w,box(-1,-1,99,9),(.86,.83,.77)),)):
            for q in zl(g.intersection(pas)): V,T=troj(q); sciana(np.array([pk(u,y) for u,y in V]),T,n,m,V/kafel(m),k,'z',ID)
    rant(OTW_[p],lambda u,v,t:(u,Y+v,22.5+t),0.,.24,am=.10,krok=.30,prety=.30,opad=.6,filtr=lambda c:.02<c[1]<3.2)
    K_=[a for a in P[p]['M'] if a[0] in MOD and a[2]<.1 and box(x0+.1,z0+.1,x1-.1,z1-.1).contains(Point(a[1],a[3])) and not re.search('zaslon|firan|rolet|zaluz|drzwi|okno',a[0])]; n_=0
    for a in sorted(K_,key=lambda a:-np.prod(np.array(MOD[a[0]][0][1][3:])-np.array(MOD[a[0]][0][1][:3]))):
        w_=np.array(MOD[a[0]][0][1][3:])-np.array(MOD[a[0]][0][1][:3]); c_,s_=abs(math.cos(math.radians(a[4]))),abs(math.sin(math.radians(a[4]))); hx,hz=(c_*w_[0]+s_*w_[2])/2+.06,(s_*w_[0]+c_*w_[2])/2+.06
        if box(a[1]-hx,a[3]-hz,a[1]+hx,a[3]+hz).intersects(g0) or n_>4: continue      # co stało nad dziurą, spadło
        mebel_(a,.17,Y); n_+=1
for p in SZR: pokoj_za(p)
for p in range(1,34):
    Y=p*H; fo,la,lh,wa=[mat_(m) if isinstance(m,str) else m for m in wyg(p)]; g0=UPY[p]; g1=UPY[p+1]; c_=.05*math.sin(p*2.3)
    for g in zl(LOB.difference(g0.buffer(.02))): V,T=troj(g); sciana(np.array([(a,Y,b_) for a,b_ in V]),T,[0,1,0],fo,V/kafel(fo),(.78+c_,.76+c_,.72+c_),'z',ID)
    for g in zl(LOB.difference(g1.buffer(.02))): V,T=troj(g); sciana(np.array([(a,Y+3.24,b_) for a,b_ in V]),T,[0,-1,0],'s-tynk',V/1.2,(.74,.72,.66),'z',ID)
    if p>1: rant(g0,lambda u,v,w:(u,Y-w,v),0.,.36,am=.16,krok=.34,prety=.24,opad=1.5,filtr=lambda c:c[0]>.42)
    drz=[box(4.37,0,5.38,2.13)] if p in(33,18) else []
    for g,pk,n in((box(22.74,0,29.69,3.24).difference(af.translate(UWA,0,-Y)).difference(box(27.5,0,28.8,2.2)),lambda u,y:(.42,Y+y,u),(1,0,0)),(box(22.74,0,27.36,3.24),lambda u,y:(8.2,Y+y,u),(-1,0,0)),(box(.42,0,8.2,3.24).difference(OTW_[p]) if p in OTW_ else box(.42,0,8.2,3.24),lambda u,y:(u,Y+y,22.74),(0,0,1)),(box(3.06,0,8.2,3.24),lambda u,y:(u,Y+y,27.36),(0,0,-1)),(box(27.36,0,29.69,3.24),lambda u,y:(3.06,Y+y,u),(-1,0,0)),(box(.42,0,3.06,3.24),lambda u,y:(u,Y+y,29.69),(0,0,-1))):
        for m,pas,k in((la,box(-1,-1,99,lh),(.82,.80,.75)),(wa,box(-1,lh,99,9),(.86,.83,.77))):
            for q in zl(g.intersection(pas)): V,T=troj(q); sciana(np.array([pk(u,y) for u,y in V]),T,n,m,V/kafel(m),k,'z',ID)
    # drzwi na korytarz (zamknięte albo uchylone), za nimi ciemno; drzwi drugiej windy
    DK=(.27,.18,.12) if p not in(5,18,33) else (.46,.38,.27); kosc(4.58,5.62,Y,Y+2.15,27.33,27.358,'mebel',(.07,.065,.06)); kosc(4.62,5.58,Y+.01,Y+2.11,27.30,27.34,'mebel',DK) if p%3 else skrzydlo_y(4.62,27.33,1,0,.96,2.1,.5+.6*LSZ(),DK,Y)
    if drz: kosc(4.35,5.40,Y,Y+2.15,22.742,22.77,'mebel',(.07,.065,.06)); kosc(4.39,5.36,Y+.01,Y+2.11,22.76,22.80,'mebel',DK)
    kosc(.34,.45,Y,Y+2.2,27.48,28.15,'mebel',(.55,.53,.47)); kosc(.34,.45,Y,Y+2.2,28.15,28.82,'mebel',(.52,.50,.44))
# płyta tarasu zwisa na prętach nad dziurą, druga przy ścianie
def zwis(x,y,z,ex,ez,w,l,o,gr_=.30,m0='s-lastryko-plyty'):
    d=np.array([ex,0,ez])/math.hypot(ex,ez); t=np.array([-d[2],0,d[0]]); v=d*math.cos(o)*l+np.array([0,-math.sin(o)*l,0]); n_=np.cross(v,t); n_/=np.linalg.norm(n_); n_*=1 if n_[1]>0 else -1; a=np.array([x,y,z]); D2=-n_*gr_
    R=[a-t*w/2,a-t*w*.05+v*.06,a+t*w/2,a+t*w*.44+v*.55,a+t*w*.22+v,a-t*w*.18+v*.88,a-t*w*.46+v*.5]; c=np.mean(R,0); n7=len(R); T=np.array([[i,(i+1)%n7,n7] for i in range(n7)]); uv=lambda Q:np.c_[(Q-a)@t,(Q-a)@d]
    Q=np.array(R+[c]); sciana(Q,T,n_,m0,uv(Q)/kafel(m0),(.66,.66,.62),'z',ID); J=Q+D2+np.r_[(LOS((n7,3))-.5)*.12,[[0,0,0]]]; sciana(J,T,-n_,'przelom',uv(J),(.74,.72,.66),'z',ID)
    for i in range(n7): k_=(i+1)%n7; q=np.array([Q[i],Q[k_],J[k_],J[i]]); sciana(q,np.array([[0,1,2],[0,2,3]]),q.mean(0)-(c+D2/2),'przelom',np.array([[i,0],[i+1,0],[i+1,.3],[i,.3]])*.5,(.78,.76,.70),'z',ID)
    for i in range(4): p=R[0]+(R[2]-R[0])*(i+.5)/4+D2/2; pret(p-d*.25,d,.6,.15,r=.02)
    for i in(3,4,5): pret(R[i]+D2/2,v,.3+.3*LOS(),.6,r=.016)

# na niektórych piętrach kawał stropu złamał się i zwisa na prętach przy samej krawędzi (nigdy w środku, tamtędy wpada światło)
def krawedz(g,z):      # najdalszy punkt dziury w głąb holu na danym z
    l=g.intersection(LineString([(.5,z),(9,z)])); return l.bounds[2] if not l.is_empty else None
for p,z,w,l,o in((33,24.9,1.9,1.5,.42),(29,25.4,2.0,1.6,.36),(23,24.6,1.7,1.3,.45),(18,25.2,2.1,1.7,.38),(14,24.8,1.6,1.3,.42),(9,25.3,1.9,1.5,.35),(5,24.9,1.6,1.3,.44),(3,25.3,1.8,1.4,.36)):      # krawędź opadła jak klapa: dalej trzyma się stropu, pochylona o 20–25 stopni
    x=krawedz(UPY[p],z); zwis(x-.02,p*H-.05,z,-1,.06*math.sin(p),w,l,o,m0='s-lastryko-plyty' if p==34 else mat_(wyg(p)[0]))
# przy krawędziach zostało to, co stało w holu, i trochę okruchów
for p in range(2,34):
    Y=p*H; g=UPY[p].buffer(.10); shapely.prepare(g)
    for _ in range(9):
        x,z=.5+4.6*LSZ(),22.95+4.1*LSZ(); not w_dz(g,x,z) and grz(x,Y+.03,z,.06+RSZ.exponential(.07),(.84,.81,.75))
# na tarasie przy brzegu leżą kawały ściany, a przejście od wind (z > 26,9) zostaje wolne
for x,z,d,o in((2.35,23.0,(1.2,.24,.9),(.08,.5,.06)),(3.9,23.55,(.8,.24,.62),(-.12,1.4,.05)),(.95,22.95,(.7,.22,.5),(.1,2.3,-.08)),(4.25,24.85,(.5,.22,.42),(0,.4,.12))): kaw(x,122.41,z,d,o,'deski' if d[0]>.75 else 'przelom',(.88,.86,.81))
for _ in range(46):
    x,z=.4+4.6*LOS(),22.9+3.8*LOS(); not w_dz(UTA.buffer(.06),x,z) and grz(x,122.42,z,.06+rng.exponential(.08),(.84,.81,.75))
shapely.prepare(UTA)
for _ in range(16):
    x,z=.5+3.9*LOS(),23.0+3.9*LOS(); d=UTA.exterior.distance(Point(x,z))
    if not w_dz(UTA,x,z) and .1<d<.9: podusz(x,122.4,z,.14+.18*LOS(),.05); trawka(x,122.4,z,.14+.12*LOS(),5)
