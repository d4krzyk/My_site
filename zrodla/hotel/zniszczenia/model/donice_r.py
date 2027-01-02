# donice na dachu po 50 latach (w siatka2.py): beton z pęknięciami, sucha ziemia osiadła niżej, zwiędłe i uschnięte rośliny w barwach łąki
RDO=np.random.default_rng(414); LD_=RDO.random
SLOMA=((.58,.50,.31),(.64,.57,.37),(.50,.41,.25),(.46,.36,.22)); ZIEL=((.40,.43,.20),(.47,.49,.24),(.35,.38,.17)); ZIEM=np.array([.25,.20,.145])
def zdzblo(x,y,z,l,a,g,sz,k):      # zwisające źdźbło z trzech odcinków, łukiem w dół
    P=[np.array([x,y,z])]; d=np.array([math.cos(a),0,math.sin(a)]); t=np.array([-math.sin(a),0,math.cos(a)])
    for i,(u,v) in enumerate(((.30,.95),(.55,.25),(.62,-.75-g))): P.append(P[-1]+(d*u*(.5+.6*g)+np.array([0,v,0]))*l/3)
    sz_=(sz,sz*.9,sz*.6,0)
    for i in range(3):
        A=np.array([P[i]-t*sz_[i],P[i]+t*sz_[i],P[i+1]+t*sz_[i+1],P[i+1]-t*sz_[i+1]]); n=np.cross(t,P[i+1]-P[i]); n/=np.linalg.norm(n)+1e-9; n=n if n[1]>0 else -n; n=n*.6+np.array([0,.5,0]); c=[.62,.88,1.,1.1]
        dodaj('trawa',W3(A[[0,1,2,0,2,3]] if i<2 else A[[0,1,2]]),np.repeat(W3(n[None])-W3(np.zeros((1,3))),6 if i<2 else 3,0),np.zeros((6 if i<2 else 3,2)),np.array(k)*np.array([c[i],c[i],c[i+1]]+([c[i],c[i+1],c[i+1]] if i<2 else []))[:,None],'n')
def badyl(x,y,z,h,k=(.36,.27,.18)):      # suchy, rozgałęziony badyl z kilkoma zwiniętymi liśćmi
    a=LD_()*6.28; P=[np.array([x,y,z])]
    for i in range(4): a+=(LD_()-.5)*1.6; P.append(P[-1]+np.array([math.cos(a)*.10*h,h/4,math.sin(a)*.10*h]))
    rura(np.array(P),.010,k,n=3,otw=(0,0),mat='pret')
    for i in(1,2,3,4):
        for s in(0,1):
            if LD_()<.25: continue
            b=a+s*3.1+LD_(); e=P[i]+np.array([math.cos(b),.55,math.sin(b)])*h*(.34-.05*i); rura(np.array([P[i],e]),.006,k,n=3,otw=(0,0),mat='pret'); zdzblo(*e,.10+.08*LD_(),b,.9,.018,SLOMA[RDO.integers(4)])
def kepka_(x,y,z,s,zyw=.3):
    for _ in range(int(9+7*LD_())): a=LD_()*6.28; r=LD_()*.05; zdzblo(x+math.cos(a)*r,y,z+math.sin(a)*r,s*(.7+.6*LD_()),a,LD_(),.011+.010*LD_(),(ZIEL[RDO.integers(3)] if LD_()<zyw else SLOMA[RDO.integers(4)]))
def donica(x0,x1,z0,z1,y=122.4,h=.55,g=.09,urw=None,zyw=.3):
    k=(.80,.78,.72); yz=y+h-.11
    def sk(a0,a1,b0,b1):      # ścianka jako pełna bryła
        V=np.array([(x,yy,z) for x in(a0,a1) for yy in(y-.01,y+h) for z in(b0,b1)],float); m=V.mean(0)
        for f in((0,1,3,2),(4,6,7,5),(2,3,7,6),(0,2,6,4),(1,5,7,3)): q=V[list(f)]; n=q.mean(0)-m; ax=int(np.argmax(np.abs(np.cross(q[1]-q[0],q[2]-q[0])))); uv=np.delete(q,ax,1)/2.4; sciana(q,np.array([[0,1,2],[0,2,3]]),n,'s-beton',uv,k,'z',ID)
    xl=x0 if urw is None else urw
    if urw is None: sk(x0,x0+g,z0,z1)
    sk(x1-g,x1,z0,z1); sk(xl if urw is None else xl+.22,x1-g,z0,z0+g); sk(xl if urw is None else xl-.05,x1-g,z1-g,z1)
    nx,nz=max(3,int((x1-xl)/.22)),max(3,int((z1-z0)/.22)); X,Z=np.linspace(xl+(.02 if urw is None else -.35),x1-.02,nx+1),np.linspace(z0+.02,z1-.02,nz+1); hy=lambda x,z:yz+.035*math.sin(x*5+z*3)+.03*math.sin(z*7-x*2)-(0 if urw is None else max(0,min(1,(urw+.55-x)/.9))**1.3*(yz-y-.03))
    V=np.array([(x,hy(x,z),z) for x in X for z in Z]); T=[t for i in range(nx) for j in range(nz) for a,b,c,d in[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1)] for t in((a,c,b),(a,d,c))]; gladkie(W3(V),np.array(T),'mech',np.zeros((len(V),2)),ZIEM*(.85+.35*LD_((len(V),1))),'n')
    if urw is not None:      # z ułamanego końca wysypała się ziemia, obok leży kawał ścianki
        podusz(urw-.35,y,(z0+z1)/2,.55,.10,ZIEM,.9); bryla((urw-.75-12.5,y+.10,-(z1-.12)),(.50,.10,.42),(.10,.5,.06)); bryla((urw-.30-12.5,y+.09,-(z0+.05)),(.34,.10,.30),(.05,1.9,-.08))
    for _ in range(int((x1-xl)*(z1-z0)*8.5)):
        x,z=xl+.15+LD_()*(x1-xl-.3),z0+.15+LD_()*(z1-z0-.3); kepka_(x,hy(x,z)-.01,z,.30+.28*LD_(),zyw)
    for _ in range(max(1,int((x1-xl)*(z1-z0)*1.3))): x,z=xl+.2+LD_()*(x1-xl-.4),z0+.2+LD_()*max(.01,(z1-z0-.4)); badyl(x,hy(x,z)-.01,z,.45+.35*LD_())
    for _ in range(max(1,int((x1-xl)*1.2))): x=xl+.2+LD_()*(x1-xl-.4); podusz(x,hy(x,z0+.3)-.01,z0+.25+LD_()*max(.01,(z1-z0-.5)),.16+.10*LD_(),.05)
A=np.array([(10.9,122.4,.262),(17.1,122.4,.262),(17.1,122.97,.262),(10.9,122.97,.262)]); sciana(A,np.array([[0,1,2],[0,2,3]]),[0,0,1],'s-beton',A[:,:2]/2.4,(.80,.78,.72),'z',ID)      # lico murka za donicą
donica(4.7,5.6,15.8,17.8,zyw=.35); donica(8.4,16.8,.25,1.1,urw=12.3,zyw=.25); donica(9.9,10.3,21.9,23.4,h=.60,g=.07,zyw=.2); donica(9.9,10.67,26.2,27.29,h=.60,g=.07,zyw=.45)
