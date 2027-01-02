# wykonywane w siatka2.py: dalszy ciąg wyrwy nad szybem: rozerwana ściana, złamany taras i hol wind piętra pod nim
Y33=118.8
# przełom ściany: nad tarasem cienka skorupa, niżej pełny mur 40 cm
rant(UWA,lambda u,v,w:(.35-w,v,u),0.,.30,am=.22,krok=.30,prety=.75,opad=1.1,filtr=lambda c:122.45<c[1]<128.62)
rant(UWA,lambda u,v,w:(w,v,u),0.,.42,am=.16,krok=.26,prety=.8,opad=1.2,filtr=lambda c:c[1]<=122.40)
rant(UTA,lambda u,v,w:(u,122.4-w,v),0.,.36,am=.16,krok=.28,prety=.9,opad=1.5,filtr=lambda c:c[0]>.42)
# piętro niżej: hol wind z planu
LOB=box(.42,22.74,10.68,29.69); STR=LOB.difference(UTA.buffer(.03))
for g in zl(STR): V,T=troj(g); sciana(np.array([(a,122.04,b_) for a,b_ in V]),T,[0,-1,0],'s-tynk',V/kafel('s-tynk'),(.66,.63,.57),'z',ID)
V,T=troj(LOB); sciana(np.array([(a,Y33,b_) for a,b_ in V]),T,[0,1,0],'s-lastryko-prl',V/1.2,(.68,.65,.58),'z',ID)
for w0,g,pk,n in((0,box(22.74,0,29.69,3.24).difference(af.translate(UWA,0,-Y33)).difference(box(27.5,0,28.8,2.2)),lambda u,y:(.42,Y33+y,u),(1,0,0)),(0,box(22.74,0,29.69,3.24),lambda u,y:(10.68,Y33+y,u),(-1,0,0)),(0,box(.42,0,10.68,3.24),lambda u,y:(u,Y33+y,22.74),(0,0,1)),(0,box(.42,0,10.68,3.24).difference(box(4.37,0,5.38,2.13)).difference(box(8.97,0,9.98,2.13)),lambda u,y:(u,Y33+y,29.69),(0,0,-1))):
    for m,pas,k in(('s-olejna-szalwia',box(-1,-1,99,1.5),(.80,.78,.72)),('s-tynk',box(-1,1.5,99,9),(.84,.81,.74))):
        for q in zl(g.intersection(pas)): V,T=troj(q); sciana(np.array([pk(u,y) for u,y in V]),T,n,m,V/kafel(m),k,'z',ID)
skrzydlo(4.39,29.80,1,0,1.01,2.1,-.9,(.46,.44,.38)); skrzydlo(8.99,29.80,1,0,1.01,2.1,0,(.46,.44,.38))
kosc(.36,.40,Y33,Y33+2.2,27.52,28.13,'mebel',(.55,.53,.47)); kosc(.36,.40,Y33,Y33+2.2,28.17,28.78,'mebel',(.55,.53,.47))
# zwał pod dziurą: kawały tarasu i skorupy, płytkami do góry, przykryte ziemią
def zw(x,z): r=np.hypot((np.asarray(x,float)-1.55)/2.35,(np.asarray(z,float)-25.0)/1.75); return .95*np.clip(1-r,0,1)**1.1
X,Z=np.arange(.43,4.5,.38),np.arange(22.9,27.3,.38); XX,ZZ=np.meshgrid(X,Z,indexing='ij'); YY=zw(XX,ZZ)*(.8+.4*LOS(XX.shape)); XX=XX+.10*(LOS(XX.shape)-.5)*(XX>.5); V=np.c_[XX.ravel(),Y33+YY.ravel(),ZZ.ravel()]; nz=len(Z); T=[t for i in range(len(X)-1) for j_ in range(nz-1) for t in((i*nz+j_,(i+1)*nz+j_,(i+1)*nz+j_+1),(i*nz+j_,(i+1)*nz+j_+1,i*nz+j_+1)) if V[list(t),1].max()>Y33+.02]; sciana(V,np.array(T),[0,1,0],'przelom',V[:,[0,2]]*.9,(.70,.67,.60),'z',ID)
yz=lambda x,z:Y33+float(zw(x,z))
for x,z,d,o in((1.3,24.6,(1.35,.36,1.05),(.28,.4,-.22)),(2.5,25.6,(1.2,.36,.95),(-.25,1.2,.2)),(2.9,24.3,(.9,.36,.8),(.18,2.1,.3)),(1.0,26.0,(1.0,.20,1.2),(.5,.2,.1)),(4.0,25.4,(.7,.3,.6),(.1,.8,-.15)),(3.6,26.9,(.6,.28,.5),(-.1,1.7,.1))): kaw(x,yz(x,z)-.12,z,d,o)
kaw(1.9,yz(1.9,25.1)+.12,25.1,(1.5,.22,1.25),(.38,.9,.30),'deski',(.86,.84,.79))      # kawał ściany skorupy
for _ in range(60): x,z=.6+4.6*LOS()**1.3,25+RP.normal()*1.3; 22.9<z<29 and grz(x,max(yz(x,z),Y33)+.02,z,.09+rng.exponential(.11))
# płyta tarasu zwisa na prętach nad dziurą, druga przy ścianie
def zwis(x,y,z,ex,ez,w,l,o,gr_=.30,m0='s-gres-ceglasty'):
    d=np.array([ex,0,ez])/math.hypot(ex,ez); t=np.array([-d[2],0,d[0]]); v=d*math.cos(o)*l+np.array([0,-math.sin(o)*l,0]); n_=np.cross(v,t); n_/=np.linalg.norm(n_); n_*=1 if n_[1]>0 else -1; a=np.array([x,y,z]); D2=-n_*gr_
    R=[a-t*w/2,a-t*w*.05+v*.06,a+t*w/2,a+t*w*.44+v*.55,a+t*w*.22+v,a-t*w*.18+v*.88,a-t*w*.46+v*.5]; c=np.mean(R,0); n7=len(R); T=np.array([[i,(i+1)%n7,n7] for i in range(n7)]); uv=lambda Q:np.c_[(Q-a)@t,(Q-a)@d]
    Q=np.array(R+[c]); sciana(Q,T,n_,'s-lastryko-plyty',uv(Q)/1.2,(.66,.66,.62),'z',ID); J=Q+D2+np.r_[(LOS((n7,3))-.5)*.12,[[0,0,0]]]; sciana(J,T,-n_,'przelom',uv(J),(.74,.72,.66),'z',ID)
    for i in range(n7): k_=(i+1)%n7; q=np.array([Q[i],Q[k_],J[k_],J[i]]); sciana(q,np.array([[0,1,2],[0,2,3]]),q.mean(0)-(c+D2/2),'przelom',np.array([[i,0],[i+1,0],[i+1,.3],[i,.3]])*.5,(.78,.76,.70),'z',ID)
    for i in range(4): p=R[0]+(R[2]-R[0])*(i+.5)/4+D2/2; pret(p-d*.25,d,.6,.15,r=.02)
    for i in(3,4,5): pret(R[i]+D2/2,v,.3+.3*LOS(),.6,r=.016)
zwis(3.05,122.34,24.75,-1,.12,1.25,1.25,.95); zwis(1.45,122.34,26.42,.05,-1,1.05,.9,1.15)
# na tarasie przy brzegu leżą kawały ściany, a przejście od wind (z > 26,9) zostaje wolne
for x,z,d,o in((2.35,23.0,(1.2,.24,.9),(.08,.5,.06)),(3.9,23.55,(.8,.24,.62),(-.12,1.4,.05)),(.95,22.95,(.7,.22,.5),(.1,2.3,-.08)),(4.25,24.85,(.5,.22,.42),(0,.4,.12))): kaw(x,122.41,z,d,o,'deski' if d[0]>.75 else 'przelom',(.88,.86,.81))
for _ in range(46):
    x,z=.4+4.6*LOS(),22.9+3.8*LOS(); not w_dz(UTA.buffer(.06),x,z) and grz(x,122.42,z,.06+rng.exponential(.08),(.84,.81,.75))
shapely.prepare(UTA)
for _ in range(16):
    x,z=.5+3.9*LOS(),23.0+3.9*LOS(); d=UTA.exterior.distance(Point(x,z))
    if not w_dz(UTA,x,z) and .1<d<.9: podusz(x,122.4,z,.14+.18*LOS(),.05); trawka(x,122.4,z,.14+.12*LOS(),5)
for _ in range(12): x,z=.7+3.2*LOS(),24.0+2.4*LOS(); podusz(x,yz(x,z)-.01,z,.2+.25*LOS(),.06,na=lambda a,b_:yz(a,b_)-.03)
for x,z,s in((1.0,24.2,.6),(2.9,25.1,.5)): paproc(x,yz(x,z)+.02,z,s,7)
