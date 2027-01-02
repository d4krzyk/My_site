# modele projektanta B (pokoje, apartamenty VIP, łazienki, masaże, sauna). Wymiary z katalogu wyp/B.js; model jest dociągany do katalogu, a różnicę ponad 8% wypisuje jako WYMIAR
from baza import *
import baza, subprocess
from wzor import fotel, stolik, lampa_stojaca
WY=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync('/tmp/claude-0/s/111232509825/scratchpad/hotel/pl16/wyp/B.js','utf8');console.log(JSON.stringify(new Function(s+';return WYPB.KATALOG')()))"],capture_output=True,text=True).stdout)
def m(f):
    def g():
        f(); w=WY[f.__name__]; P=np.concatenate([c[0] for c in baza.CZ]); a,b=P.min(0),P.max(0); s=np.array([w['w'],w['h'],w['d']])/(b-np.array([a[0],0,a[2]]))
        if w['h']<.05: s[1]=1
        if abs(s-1).max()>.08: print('WYMIAR',f.__name__,'model',(b-a).round(3),'katalog',w['w'],w['h'],w['d'])
        o=np.array([(a[0]+b[0])/2,0,(a[2]+b[2])/2]); baza.CZ[:]=[((c[0]-o)*s,*c[1:]) for c in baza.CZ]
    g.__name__=f.__name__; return mebel(g)
D,O,M,K,L,LI,SW='drewno','obicie','metal','kolory','lastryko','listwa','swiatlo'
KO,SZ,GR0,CZR,BO,ZI,MG,PI,BR,BRJ,KR,GN,OL,LN,ST,JST=0,1,2,3,4,5,6,7,8,9,10,12,14,19,21,22
TZ,TB,TG,TK=(O,None),(K,BO),(K,GN),(K,KR)   # tkaniny: zieleń, bordo, granat, kość słoniowa
# ---------- narzędzia ----------
_N={'d':(0,-1,0),'g':(0,1,0),'l':(-1,0,0),'p':(1,0,0),'f':(0,0,-1),'t':(0,0,1)}
def p(x0,x1,y0,y1,z0,z1,mat=D,b=.01,k=None,bez='',mac=None): # skrzynka; ścianki z `bez` odcinane dopiero po ustaleniu zwrotu (pud() odwraca otwarte bryły)
    pud(x0,x1,y0,y1,z0,z1,mat,b,1,k,None); V,F,*r=baza.CZ.pop(); G=[]
    for f in F:
        n=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[1]]); n=n/(np.linalg.norm(n) or 1)
        if not any(np.dot(n,_N[c])>.9 for c in bez): G.append(f)
    baza.CZ.append((np.array([mac(v) for v in V],float) if mac else V,G,*r))
def cyl(x,z,r,y0,y1,mat=M,k=None,r2=None): obrot([(0,y0),(r,y0),(r if r2 is None else r2,y1),(0,y1)],x,z,8,mat,k)
def tarcz(x,y,z,r,g,mat=M,k=None,r2=None): obrot([(r,0),(r if r2 is None else r2,g),(0,g)],0,0,8,mat,k,mac=lambda q:(x+q[0],y+q[2],z-q[1]))  # krążek na ściance przedniej
def br(V,F,mat,k=None,kat=50,c=None): # bryła zamknięta (c=None) albo powłoka zwrócona od punktu c
    if c is None:
        bm=bmesh.new(); W=[bm.verts.new(tuple(float(t) for t in v)) for v in V]
        for f in F:
            try: bm.faces.new([W[i] for i in f])
            except ValueError: pass
        baza._sc(bm); bm.normal_update(); o=sum((v.co for v in bm.verts),bm.verts.new((0,0,0)).co*0)/(len(W)); bm.verts.ensure_lookup_table(); bm.verts.remove(bm.verts[-1])
        if sum((f.calc_center_median()-o).dot(f.normal)*f.calc_area() for f in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
        z_bm(bm,mat,kat,k); return
    V=np.array(V,float); G=[]
    for f in F:
        q=V[f]; n=sum(np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0]) for a in range(len(f))); cc=c(q.mean(0)) if callable(c) else c
        G.append(f if np.dot(n,q.mean(0)-np.array(cc,float))>=0 else f[::-1])
    dodaj(V,G,mat,None,kat,k)
def pas(R,mat,k=None,kat=50,zam=True,dno=True,wierzch=True,c=None,src=None): # pierścienie punktów łączone w bryłę
    n=len(R[0]); V=[q for r in R for q in r]; F=[[a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i] for a in range(len(R)-1) for i in range(n if zam else n-1)]
    if dno: F.append(list(range(n)))
    if src is not None: V.append(src); F+=[[(len(R)-1)*n+i,(len(R)-1)*n+(i+1)%n,len(V)-1] for i in range(n)]
    elif wierzch: F.append([(len(R)-1)*n+i for i in range(n)])
    br(V,F,mat,k,kat,c)
def osm(a,b,r): return [(a,-b+r),(a,b-r),(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r),(-a+r,-b),(a-r,-b)]  # prostokąt o ściętych rogach
def bl(cx,cz,a,b,y0,y1,mat=D,r=.06,f=.01,k=None,mac=None,pod=0): # blat o ściętych rogach, fazka u góry; pod: podcięcie od spodu
    m_=mac or (lambda q:q); R=[[m_((cx+x,y,cz+z)) for x,z in osm(a-i,b-i,r)] for y,i in ((y0,pod),(y1-f,0),(y1,f))]; pas(R,mat,k)
def tar(P,z0,z1,mat=D,f=.012,k=None,mac=None): # wielokąt (x,y) pogrubiony w z, fazka z przodu
    P=np.array(P,float); c=P.mean(0); q=c+(P-c)*(1-f/np.abs(P-c).max(0)); m_=mac or (lambda v:v)
    pas([[m_((x,y,z1)) for x,y in P],[m_((x,y,z0+f)) for x,y in P],[m_((x,y,z0)) for x,y in q]],mat,k)
def nogi(X,Z,y,mat=D,r=(.024,.013),sp=.05,k=None,cz=0):
    for sx in (-1,1):
        for sz in (-1,1): rura([(sx*(X-sp),y,cz+sz*(Z-sp)),(sx*X,0,cz+sz*Z)],list(r),4,mat,k,False)
def uch(x,y,z,l=.12,pion=False): a,b=(.008,l/2) if pion else (l/2,.008); p(x-a,x+a,y-b,y+b,z-.032,z,M,0,None,'t')
def szuf(x0,x1,ys,z,mat=D,k=None,u=.12):
    for a,b in zip(ys,ys[1:]): p(x0+.008,x1-.008,a+.008,b-.008,z-.016,z+.004,mat,0,k,'t'); uch((x0+x1)/2,(a+b)/2,z-.016,u)
def drzw(x0,x1,y0,y1,z,n=2,mat=D,k=None,u=.14,yu=None,b=.006):
    w=(x1-x0)/n
    for i in range(n): a=x0+i*w; p(a+.007,a+w-.007,y0+.007,y1-.007,z-.018,z+.004,mat,b,k,'t'); uch(a+w-.05 if i%2==0 else a+.05,yu or (y0+y1)/2,z-.018,u,True)
def zlob(x0,x1,y0,y1,z,mat=D,k=None,s=.1,g=.022): # żłobkowany orzech jak na ladzie, przodem w −z
    n=max(2,round((x1-x0)/s)); V=[];F=[]
    for i in range(n):
        for t,d in ((0,0),(.25,g),(.75,g),(1,0)): V+=[(x0+(i+t)*(x1-x0)/n,y,z-d) for y in (y0,y1)]
    F=[[2*i,2*i+1,2*i+3,2*i+2] for i in range(4*n-1) if i%4!=3]; br(V,F,mat,k,50,lambda c:(c[0],c[1],c[2]+1))
def mk(x0,x1,y0,y1,z0,z1,tk=TZ,r=.05,h=.02,mac=None,rog=None): # miękka poduszka siedziska: płaski spód, zaokrąglony i wypukły wierzch
    a,b,cx,cz=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2; rog=rog or r*1.1; m_=mac or (lambda q:q)
    R=[[m_((cx+x,y,cz+z)) for x,z in osm(a-i,b-i,rog)] for y,i in ((y0,0),(y1-r,0),(y1-.37*r,.37*r),(y1,r))]; pas(R,tk[0],tk[1],65,src=m_((cx,y1+h,cz)))
def mkp(x0,x1,y0,y1,z,g,tk=TZ,r=.05,h=.02,mac=None): # to samo na oparciu: miękka strona w −z
    m_=mac or (lambda q:q); mk(x0,x1,0,g,y0,y1,tk,r,h,lambda q:m_((q[0],q[2],z-q[1])))
def jasiek(cx,cy,cz,w,d,h,tk=TK,tilt=0,ob=0): # poduszka do spania z odciągniętymi rogami
    U,W=[-1,-.55,0,.55,1],[-1,-.45,.45,1]; V=[];I={}
    for s in (1,-1):
        for i,u in enumerate(U):
            for j,v in enumerate(W):
                e=i in(0,4) or j in(0,3)
                if e and s<0: I[s,i,j]=I[1,i,j]; continue
                y=0 if e else s*h/2*((1-u*u)*(1-v*v))**.3*(1 if s>0 else .7); x,z=u*w/2*(1-.07*(1-v*v)),v*d/2*(1-.08*(1-u*u)); z,y=z*cos(tilt)-y*sin(tilt),z*sin(tilt)+y*cos(tilt); x,z=x*cos(ob)-z*sin(ob),x*sin(ob)+z*cos(ob); I[s,i,j]=len(V); V.append((cx+x,cy+y,cz+z))
    F=[]
    for s in (1,-1):
        for i in range(4):
            for j in range(3):
                q=[I[s,i,j],I[s,i+1,j],I[s,i+1,j+1],I[s,i,j+1]]; F+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]] if (i,j) in((0,0),(3,2)) else [[q[1],q[2],q[3]],[q[1],q[3],q[0]]] if (i,j) in((3,0),(0,2)) else [q]
    br(V,F,tk[0],tk[1],80)
def nakrycie(W,z0,z1,yt,yh,tk,seed=1,bok=1,stopy=True,nz=2,wyp=.02,fal=.013): # narzuta: leży na materacu, opada po bokach i w nogach w fałdach
    r=np.random.default_rng(seed); X=[(-W/2,1),(-W/2-.006,.16),(-W/2+.07,0),(-W*.24,0),(0,0),(W*.24,0),(W/2-.07,0),(W/2+.006,.16),(W/2,1)]
    Z=([] if stopy else [(z1+.012,.2)])+[(z1+(z0+.08-z1)*i/nz,0) for i in range(nz+1)]+([(z0-.006,.16),(z0,1)] if stopy else [(z0+.066,.2)]); V=[]
    for j,(z,b) in enumerate(Z):
        for i,(x,a) in enumerate(X):
            e=max(a*bok,b); y=yt-e*(yt-yh)+(wyp*(1-(2*x/W)**2)+r.uniform(-.006,.006) if e==0 else 0); q=[x,y,z]
            if a==1: q[0]+=np.sign(x)*(.014+(fal*(-1)**j if b==0 else 0))
            if b==1: q[2]-=.014+(fal*(-1)**i if a==0 else 0)
            if a==1 and b==1: q[0]=x+np.sign(x)*.016; q[2]=z-.016
            if e>=.9: q[1]+=r.uniform(-.008,.008)
            V.append(q)
    n=len(X); br(V,[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(len(Z)-1) for i in range(n-1)],tk[0],tk[1],80,(0,yt-.6,(z0+z1)/2))
# ---------- sypialnia ----------
def lozko(w,h,tk,nj,wz,seed=1):
    a=w/2; nogi(a-.07,.91,.18,D,(.032,.019),.05); p(-a+.045,a-.045,.17,.30,-.995,1.0,D,0); p(-a+.08,a-.08,.28,.485,-.94,.97,K,0,KR,'d')
    nakrycie(w-.05,-1.0,.36,.515,.25,tk,seed); nakrycie(w-.045,.24,.52,.527,.38,TK,seed+3,1,False,1,.02,.006)
    for i in range(nj): s=(i-(nj-1)/2)*(w-.12)/nj; jasiek(s,.585,.74,(w-.16)/nj,.46,.17,TK,.42)
    wz(a,h)
def wez_zlob(a,h): # wezgłowie: orzech żłobkowany jak lada i bordowa listwa
    tar([(-a,.12),(a,.12),(a,h-.12),(a-.09,h-.03),(-a+.09,h-.03),(-a,h-.12)],1.0,1.05,D,.012); zlob(-a+.09,a-.09,.42,h-.09,1.0,D,None,.1,.02); p(-a+.085,a-.085,h-.05,h,.97,1.056,LI,.012)
@m
def b_lozko1(): lozko(.95,.95,TZ,1,wez_zlob)
@m
def b_lozko2(): lozko(1.7,1.0,TB,2,wez_zlob,5)
@m
def b_lozkoV(): # wezgłowie tapicerowane w trzech polach, w orzechowej ramie
    def wz(a,h):
        tar([(-a,.1),(a,.1),(a,h-.16),(a-.12,h),(-a+.12,h),(-a,h-.16)],1.0,1.05,D,.014)
        for i in range(3): s=(i-1)*(2*a-.12)/3; w=(2*a-.12)/6-.006; mkp(s-w,s+w,.45,h-.07 if i==1 else h-.13,1.0,.055,TG,.045,.012)
    lozko(1.9,1.15,TG,2,wz,9)
@m
def b_nocny():
    nogi(.19,.165,.17,D,(.02,.012),.035); p(-.19,.19,.16,.185,-.16,.175,D,0)
    for s in (-1,1): p(s*.18-.011,s*.18+.011,.185,.46,-.165,.175,D,0)
    p(-.17,.17,.185,.46,.155,.175,D,0); p(-.17,.17,.32,.46,-.15,.16,D,0); szuf(-.172,.172,(.315,.462),-.15,D,None,.1); bl(0,0,.21,.19,.46,.5,D,.035,.01)
    p(-.09,.07,.185,.215,-.1,.09,K,0,BO,'d',lambda v:(v[0]*.96+v[2]*.2,v[1],v[2]*.96-v[0]*.2))
@m
def b_lampka(): obrot([(0,0),(.07,0),(.07,.014),(.03,.04),(.012,.06),(.012,.2),(0,.2)],0,0,8,M); obrot([(.12,.16),(.075,.36),(0,.36)],0,0,8,SW); 
@m
def b_telefon():
    pas([[(x,0,z) for x,z in osm(.105,.095,.025)],[(x,.04,z) for x,z in osm(.105,.095,.025)],[(x*.78,.04+.028*(z+.1)/.1*1.2,z*.62+.012) for x,z in osm(.1,.09,.02)]],K,BO,35)
    obrot([(.05,0),(.05,.01),(.02,.013),(0,.013)],0,0,8,K,KR,mac=lambda q:(q[0],.077+q[1]+.42*q[2],q[2]*.8-.018)); rura([(-.11,.1,.055),(-.08,.12,.055),(.08,.12,.055),(.11,.1,.055)],[.024,.014,.014,.024],4,K,BO)
@m
def b_szafa():
    p(-.45,.45,0,.07,-.25,.29,K,0,CZR,'dg'); p(-.465,.465,.07,2.04,-.265,.3,D,.01); bl(0,0,.475,.3,2.04,2.1,D,.035,.012)
    szuf(-.455,.455,(.09,.36),-.265,D,None,.3); drzw(-.455,.455,.37,2.03,-.265,2,D,None,.3,1.1)
@m
def b_biurko():
    nogi(.52,.225,.60,D,(.024,.014),.05); p(-.5,.5,.60,.705,-.2,.22,D,.006); szuf(-.49,-.0,(.607,.70),-.2); szuf(0,.49,(.607,.70),-.2); bl(0,0,.55,.25,.705,.75,D,.05,.01)
@m
def b_krzeslo():
    for s in (-1,1): rura([(s*.165,.42,-.19),(s*.2,0,-.23)],[.021,.013],4,D); rura([(s*.2,0,.25),(s*.175,.43,.17),(s*.165,.8,.245)],[.013,.022,.014],4,D)
    p(-.19,.19,.37,.415,-.215,.19,D,.0); mk(-.215,.215,.415,.475,-.235,.185,TB,.035,.012); poducha(-.2,.2,.58,.82,.175,.22,K,.03,kolor=BO,mac=lambda v:(v[0],v[1],v[2]+.2*(v[1]-.6)-.35*v[0]*v[0]))
@m
def b_stolik_m():
    bl(0,0,.225,.225,.465,.5,D,.07,.01); cyl(0,0,.022,.08,.47,M)
    for i in range(4): a=pi/4+i*pi/2; rura([(0,.12,0),(cos(a)*.22,.012,sin(a)*.22)],[.02,.012],4,M)
@m
def b_komoda():
    nogi(.54,.16,.17,D,(.026,.015),.05); p(-.57,.57,.16,.68,-.18,.19,D,.01); bl(0,0,.6,.2,.68,.72,D,.045,.01)
    szuf(-.56,-.005,(.175,.34,.505,.67),-.18,D,None,.16); szuf(.005,.56,(.175,.34,.505,.67),-.18,D,None,.16)
@m
def b_szafka_tv():
    nogi(.21,.18,.17,D,(.022,.013),.035); p(-.235,.235,.16,.19,-.2,.2,D,0)
    for s in (-1,1): p(s*.224-.012,s*.224+.012,.19,.68,-.2,.2,D,0)
    p(-.22,.22,.19,.68,.18,.2,D,0); p(-.22,.22,.45,.47,-.19,.19,D,0); drzw(-.214,.214,.19,.455,-.185,1); bl(0,0,.25,.22,.68,.72,D,.035,.01)
    p(-.18,-.02,.47,.53,-.14,.1,K,0,KR); p(-.17,-.03,.53,.56,-.12,.1,K,0,BO)
@m
def b_tv(): # orzechowa skrzynia, wypukły kineskop, z prawej pokrętła i głośnik, z tyłu garb lampy
    for s in (-1,1): p(s*.17-.02,s*.17+.02,0,.03,-.13,.05,K,0,CZR,'g')
    p(-.24,.24,.025,.42,-.18,.07,D,.014); pas([[(x*a,.215+y*b,z) for x,y in osm(.21,.17,.05)] for a,b,z in ((1,1,.07),(.86,.86,.12),(.5,.5,.2))],K,ST,35)
    p(-.22,.22,.045,.4,-.19,-.17,K,.006,KO,'t')
    R=[[(-.055+x*a,.2225+y*a,z) for x,y in osm(.155,.15,.035)] for a,z in ((1,-.1905),(.93,-.196))]; pas(R,K,CZR,30,True,False,False,(0,.22,1)); pas([[(-.055+x*.93,.2225+y*.93,-.196) for x,y in osm(.155,.15,.035)]],K,MG,60,True,False,False,(0,.22,1),(-.055,.2225,-.212))
    tarcz(.162,.345,-.19,.03,.022,M,None,.024); tarcz(.162,.265,-.19,.03,.022,M,None,.024)
    for i in range(4): y=.075+i*.032; p(.125,.2,y,y+.014,-.194,-.188,K,0,ST,'t')
# ---------- sofy ----------
def sofa(w,d,n,tk,h=.8):
    a=w/2; sz=lambda q,s=.24:(q[0],q[1],q[2]+s*max(0,q[1]-.34)); u=a-.16; f=-d/2+.02
    p(-a+.1,a-.1,.2,.31,f+.04,d/2-.14,tk[0],0,tk[1]); nogi(a-.1,d/2-.08,.22,D,(.028,.015),.06)
    for i in range(n):
        x0,x1=-u+i*2*u/n,-u+(i+1)*2*u/n; mk(x0+.004,x1-.004,.30,.44,f,.2,tk,.055,.02); poducha(x0+.004,x1-.004,.33,h,.16,.31,tk[0],.07,kolor=tk[1],mac=sz)
    for s in (-1,1): poducha(s*(a-.105)-.08,s*(a-.105)+.08,.2,.6,f,d/2-.06,tk[0],.07,kolor=tk[1],mac=lambda q,s=s:(q[0]+s*.08*max(0,q[1]-.3),q[1]-.05*q[2],q[2]))
@m
def b_sofa2(): sofa(1.6,.84,2,TB)
@m
def b_sofa3(): sofa(2.2,.88,3,TZ)
@m
def b_sofaL(): # łukowa: cztery kliny, wklęsła strona i siedzisko ku −z
    R=1.87; T=57*pi/180; n=6; G=lambda q:(sin(q[0])*(R-.62+q[2]),q[1],cos(q[0])*(R-.62+q[2]))
    def luk(P,t): V=[G((-t+i*2*t/n,y,z)) for i in range(n+1) for y,z in P]; c=len(P); br(V,[[i*c+j,i*c+(j+1)%c,i*c+c+(j+1)%c,i*c+c+j] for i in range(n) for j in range(c)]+[list(range(c)),[n*c+j for j in range(c)]],K,GN,60)
    luk([(.17,-.23),(.29,-.23),(.29,.40),(.17,.38)],T*.985); luk([(.30,.24),(.68,.27),(.76,.305),(.80,.36),(.77,.43),(.68,.45),(.29,.38)],T)
    for i in range(4): t0,t1=-T+i*T/2,-T+(i+1)*T/2; mk(t0+.004,t1-.004,.28,.43,-.27,.27,TG,.055,.02,G,.05)
    for t in (-T*.88,0,T*.88):
        for z in ((-.14,-.19),(.32,.38)): rura([G((t,.19,z[0])),G((t,0,z[1]))],[.028,.016],4,D,None,False)
# ---------- salon, gabinet ----------
def ksiazki(x0,x1,y,z0,z1,h,r,kol=(BO,ZI,GN,BR,PI,20,KO,MG)): # grzbiety w blokach
    x=x0
    while x<x1-.05: w=min(r.uniform(.08,.18),x1-x); p(x,x+w-.004,y,y+h*r.uniform(.74,1),z0+r.uniform(0,.02),z1,K,0,int(r.choice(kol)),'dt'); x+=w+(.05 if r.random()<.15 else 0)
@m
def b_fotel_ob(): # obrotowy kubełek: skorupa kość słoniowa, wnętrze granat, stalowa noga
    n=10; A=[pi/2+2*pi*i/n for i in range(n)]; W=lambda a:(1+sin(a))/2 # 1 = oparcie (+z)
    g=lambda a:.46+.44*W(a)**1.5; o=lambda a,r,y,s=0:(cos(a)*r,y,sin(a)*r+s*W(a))
    R=[[o(a,.13,.19) for a in A],[o(a,.33,.31) for a in A],[o(a,.385,g(a)-.02,.02) for a in A],[o(a,.365,g(a),.02) for a in A]]; pas(R,K,KO,60,True,True,False,lambda c:(0,c[1]+.1,0))
    pas([[o(a,.365,g(a),.02) for a in A],[o(a,.335,g(a)-.02,.02) for a in A],[o(a,.27,.40) for a in A]],K,GN,60,True,False,False,lambda c:2*c-np.array([0,c[1],0]) if c[1]<.0 else (c[0]*3,c[1]-.05,c[2]*3))
    pas([[o(a,.29,.37) for a in A],[o(a,.285,.45,-.01) for a in A],[o(a,.24,.475,-.01) for a in A]],K,GN,65,src=(0,.49,0)); obrot([(.27,0),(.27,.015),(.06,.05),(.035,.08),(.035,.21)],0,0,8,M)
@m
def b_szezlong(): # leżanka: łagodna fala, wezgłowie przy +z
    P=[(-.80,.40),(-.72,.43),(-.35,.44),(0,.42),(.22,.46),(.46,.63),(.66,.80),(.74,.84),(.80,.80),(.70,.62),(.50,.42),(.2,.31),(-.3,.29),(-.78,.30)]; n=len(P)
    R=[[(x,y+(.0 if i else 0),z) for z,y in P] for i,x in enumerate((-.33,.33))]; q=np.array(P); c=q.mean(0); V=[]
    for x,k in ((-.30,0),(-.35,.03),(.35,.03),(.30,0)):
        for i,(z,y) in enumerate(P): t=q[(i+1)%n]-q[i-1]; nn=np.array([-t[1],t[0]])/np.hypot(*t); d=0 if k else .028; V.append((x,y-nn[1]*d,z-nn[0]*d))
    F=[[a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i] for a in range(3) for i in range(n)]+[[8,7,6,9],[6,5,10,9],[5,4,11,10],[4,3,11],[3,2,12,11],[2,1,13,12],[1,0,13]]; F+=[[3*n+i for i in f] for f in F[-7:]]; br(V,F,O,None,60)
    p(-.27,.27,.22,.30,-.6,.42,D,.008); nogi(.27,.58,.23,D,(.027,.015),.05,None,-.09)
    obrot([(0,-.3),(.05,-.3),(.072,-.26),(.072,.26),(.05,.3),(0,.3)],0,0,8,K,KR,mac=lambda q:(q[1],.80-q[0],.61+q[2]))
@m
def b_luneta(): # luneta na drewnianym trójnogu, okular przy +z, obiektyw w górę ku −z
    for i in range(3): a=-pi/2+i*2*pi/3; rura([(cos(a)*.05,1.12,sin(a)*.05),(cos(a)*.42,0,sin(a)*.42)],[.024,.015],4,D)
    a=pi/2; 
    for i in range(3): f,e=-pi/2+i*2*pi/3,-pi/2+(i+1)*2*pi/3; rura([(cos(f)*.24,.55,sin(f)*.24),(cos(e)*.24,.55,sin(e)*.24)],.009,4,M,None,False)
    cyl(0,0,.075,1.08,1.15,M); cyl(0,0,.03,1.15,1.25,M,ST); d=np.array([0,.30,-.954]); q=np.array([0,1.31,0]); u=np.array([1,0,0]); w=np.cross(d,u)
    def tuba(P,mat,k=None): pas([[q+d*s+(u*cos(t)+w*sin(t))*r for t in (2*pi*i/8+pi/8 for i in range(8))] for s,r in P],mat,k,45)
    tuba([(-.24,.045),(-.22,.052),(.34,.062),(.36,.062)],K,BO); tuba([(.34,.076),(.5,.076),(.5,.06),(.47,.055)],M); tuba([(-.34,.03),(-.23,.03)],M); tuba([(-.41,.04),(-.33,.026)],K,ST); p(-.02,.02,1.22,1.27,-.06,.06,M,0,ST)
def lisc(a,b,l,op,w,k):
    a=np.array(a,float); d=np.array([cos(b)*cos(op),sin(op),sin(b)*cos(op)]); s=np.array([-sin(b),0,cos(b)]); q=a+d*l*.5; V=[a,q-s*w+[0,.02,0],q,q+s*w+[0,.02,0],a+d*l+[0,-.2*l,0]]; F=[[0,1,2],[0,2,3],[1,4,2],[2,4,3]]; dodaj(V,F,'lisc',None,25,k); dodaj(V,[f[::-1] for f in F],'lisc',None,25,k)
@m
def b_kwiat(): # fikus w donicy z lastryka
    tp=lambda v:(v[0]*(.86+.32*v[1]),v[1],v[2]*(.86+.32*v[1])); pas([[tp((x,y,z)) for x,z in osm(a,a,.07)] for y,a in ((.03,.25),(.36,.25),(.38,.24),(.38,.2),(.345,.2))],L,None,45); cyl(0,0,.18,0,.04,K,ST); r=np.random.default_rng(3)
    for k in range(3):
        f=k*2.1+.4; H=(.86,.72,.55)[k]; g=lambda t:(cos(f)*.1*t*t,.34+H*t,sin(f)*.1*t*t); rura([g(0),g(.5),g(1)],[.013,.01,.005],4,K,BRJ,False)
        for i in range(8): t=.2+.8*i/7; lisc(g(t),i*2.4+k,.24+.07*(1-t),.5 if i<7 else 1.2,.06,int(r.choice([15,16,17])))
@m
def b_fortepian(): # klawiatura w −z, prosty bok z lewej strony grającego, wcięcie z prawej
    P=[(-.75,-.66),(.75,-.66),(.75,-.12),(.70,.12),(.54,.33),(.36,.48),(.24,.66),(.10,.82),(-.12,.90),(-.42,.90),(-.75,.74)]; f=lambda i,y:[(x*(1-i/.75),y,z-(i if z>0 else -i)*.8) for x,z in P]
    pas([f(.02,.60),f(0,.62),f(0,.88)],D,None,35); pas([f(-.0,.885),f(-.012,.895),f(-.012,.91),f(.004,.92)],D,None,35)
    p(-.75,.75,.60,.70,-.90,-.65,D,.01); 
    for s in (-1,1): p(s*.715-.035,s*.715+.035,.70,.86,-.86,-.65,D,.012)
    p(-.68,.68,.70,.725,-.865,-.72,K,0,KR,'d'); 
    for i in range(7):
        for j in ((0,1) if i%2 else (0,1,2)): x=-.62+i*.187+j*.053; p(x-.012,x+.012,.725,.74,-.81,-.72,K,0,CZR,'dt')
    p(-.68,.68,.70,.87,-.72,-.65,D,0,None,'dt'); p(-.36,.36,.915,1.0,-.60,-.585,D,0,None,'',lambda v:(v[0],v[1],v[2]+.35*(v[1]-.915)))
    p(-.2,.0,.93,1.0,-.615,-.605,K,0,KR,'',lambda v:(v[0],v[1],v[2]+.35*(v[1]-.915))); p(.0,.2,.93,.99,-.615,-.605,K,0,KR,'',lambda v:(v[0],v[1],v[2]+.35*(v[1]-.915)))
    for x,z in ((-.62,-.6),(.62,-.6),(-.22,.62)): rura([(x,.62,z),(x,.05,z)],[.062,.032],8,D,None,False); cyl(x,z,.035,0,.055,M)
    rura([(-.05,.62,-.35),(-.05,.12,-.42)],.014,4,D,None,False); rura([(.05,.62,-.35),(.05,.12,-.42)],.014,4,D,None,False); p(-.1,.1,.08,.14,-.46,-.38,D,.006); [p(x-.012,x+.012,.09,.105,-.53,-.45,M,0) for x in (-.05,.0,.05)]
@m
def b_taboret_f(): nogi(.27,.145,.38,D,(.026,.015),.03); p(-.27,.27,.36,.41,-.145,.145,D,.006); mk(-.3,.3,.41,.47,-.175,.175,TB,.035,.012)
def stol(a,b,h=.75,r=.09,sp=.07): p(-a+.12,a-.12,h-.12,h-.035,-b+.12,b-.12,D,0,None,'g'); nogi(a-.06,b-.06,h-.05,D,(.034,.018),sp); bl(0,0,a,b,h-.036,h,D,r,.012,None,None,.012)
@m
def b_stol6(): stol(.95,.5,.75,.14)
@m
def b_stol4(): stol(.425,.425,.75,.09)
@m
def b_stol_ok(): # okrągły stół śniadaniowy na żłobkowanym trzonie
    n=12; c=lambda r,y,f=0:[(cos(2*pi*i/n)*r,y,sin(2*pi*i/n)*r) for i in range(n)]; pas([c(.535,.712),c(.55,.722),c(.55,.742),c(.538,.75)],D)
    pas([[(cos(2*pi*i/16)*(.10 if i%2 else .125),y,sin(2*pi*i/16)*(.10 if i%2 else .125)) for i in range(16)] for y in (.05,.715)],D,None,30,True,False,False,lambda q:(0,q[1],0)); pas([c(.29,0),c(.29,.025),c(.13,.065)],M)
@m
def b_barek(): # szafka barowa: na dole żłobkowane drzwi, wyżej półka z butelkami i lustrem
    nogi(.54,.17,.15,D,(.027,.016),.04); p(-.58,.58,.14,.66,-.17,.2,D,.0); zlob(-.56,.56,.16,.64,-.17,D,None,.112,.02); p(-.008,.008,.17,.63,-.2,-.165,D,0,None,'t'); uch(-.05,.42,-.19,.14,True); uch(.05,.42,-.19,.14,True)
    bl(0,0,.6,.21,.66,.695,LI,.04,.01)
    for s in (-1,1): p(s*.565-.015,s*.565+.015,.695,1.115,-.1,.2,D,0)
    p(-.55,.55,.695,1.115,.18,.2,D,0); p(-.54,.54,.70,1.11,.172,.18,M,0,MG,'t'); bl(0,.05,.6,.16,1.115,1.15,D,.035,.01)
    for x,k,h in ((-.42,ZI,.27),(-.30,BO,.23),(-.14,BRJ,.21)): obrot([(.034,0),(.034,h*.6),(.012,h*.76),(.012,h),(0,h)],x,.07,8,K,k,y=.695)
    for x,z in ((.2,.02),(.32,.06)): obrot([(.02,0),(.028,.08),(.02,.08)],x,z,8,'szklo',y=.695)
@m
def b_biurkoD(): # biurko gospodarza: gość widzi żłobkowany front (−z to strona siedzącego: szuflady)
    for s in (-1,1): p(s*.60-.2,s*.60+.2,.06,.70,-.36,.36,D,0,None,'g'); p(s*.60-.19,s*.60+.19,0,.06,-.33,.33,K,0,ST,'dg'); szuf(s*.6-.198,s*.6+.198,(.07,.28,.49,.695),-.36,D,None,.14)
    p(-.40,.40,.60,.70,-.33,.3,D,0,None,'g'); szuf(-.395,.395,(.605,.695),-.33,D,None,.2); p(-.40,.40,.07,.60,.28,.3,D,0)
    zlob_t(-.8,.8,.07,.70,.36); bl(0,0,.85,.425,.70,.74,D,.09,.012); bl(0,-.09,.5,.25,.735,.75,K,.03,.004,ZI)
def zlob_t(x0,x1,y0,y1,z): # ten sam żłobek na ścianie tylnej (+z)
    n0=len(baza.CZ); zlob(x0,x1,y0,y1,-z,D,None,.1,.02); c=baza.CZ.pop(); baza.CZ.append((np.asarray(c[0])*[-1,1,-1],*c[1:]))
@m
def b_fotel_biur():
    for i in range(5): a=2*pi*i/5+pi/2; rura([(0,.12,0),(cos(a)*.28,.055,sin(a)*.28)],[.028,.016],4,M); p(cos(a)*.27-.02,cos(a)*.27+.02,0,.05,sin(a)*.27-.02,sin(a)*.27+.02,K,0,ST,'g')
    rura([(0,.09,0),(0,.42,0)],.03,8,M,None,False); p(-.2,.2,.40,.44,-.2,.2,K,0,ST); mk(-.26,.26,.43,.54,-.29,.22,TZ,.05,.02); ln=lambda q:(q[0],q[1],q[2]+.2*(q[1]-.5)); poducha(-.25,.25,.50,1.0,.17,.27,O,.06,mac=ln)
    for s in (-1,1): rura([(s*.24,.45,.05),(s*.30,.47,.05),(s*.30,.68,-.02)],.013,4,M,None,False); poducha(s*.295-.028,s*.295+.028,.67,.71,-.2,.17,D,.015)
@m
def b_regal(): # szafka z drzwiczkami u dołu, wyżej półki z książkami
    r=np.random.default_rng(8); p(-.47,.47,0,.06,-.13,.16,K,0,ST,'dg'); p(-.49,.49,.06,.66,-.15,.17,D,0,None,'g'); drzw(-.49,.49,.07,.655,-.15,2,b=0)
    for s in (-1,1): p(s*.478-.013,s*.478+.013,.66,2.05,-.13,.17,D,0,None,'dg')
    p(-.47,.47,.66,2.05,.15,.17,D,0,None,'dg'); bl(0,0,.5,.17,2.05,2.1,D,.03,.012)
    for y in (.66,1.02,1.38,1.72): p(-.468,.468,y-.022,y,-.13,.16,D,0,None,'t')
    ksiazki(-.45,.2,.66,-.09,.14,.29,r); p(.25,.42,.66,.8,-.08,.1,K,.01,LN); ksiazki(-.2,.45,1.02,-.09,.14,.29,r); obrot([(.05,0),(.075,.08),(.03,.16),(.04,.2),(0,.19)],-.33,0,8,K,OL,y=1.02); ksiazki(-.45,.3,1.38,-.09,.14,.27,r); ksiazki(-.4,.45,1.72,-.09,.14,.26,r)
@m
def b_lustro_d(): tar([(-.27,0),(.27,0),(.35,.08),(.35,1.62),(.27,1.7),(-.27,1.7),(-.35,1.62),(-.35,.08)],-.02,.03,D,.012); lus([(-.24,.05),(.24,.05),(.30,.11),(.30,1.59),(.24,1.65),(-.24,1.65),(-.30,1.59),(-.30,.11)],-.024)
def lus(P,z): br([(x,y,z) for x,y in P],[list(range(len(P)))],K,MG,30,(0,.8,z+1)); a=np.array(P); c=a.mean(0); w,h=np.ptp(a,0)/2; br([(c[0]+x*w,c[1]+y*h,z-.0015) for x,y in ((-.75,.1),(-.75,.35),(.35,.85),(.75,.85))],[[0,1,2,3]],K,SZ,30,(c[0],c[1],z+1)) # ukośny odblask jak na dawnych lustrach
@m
def b_puf(): nogi(.38,.16,.2,D,(.026,.015),.04); p(-.41,.41,.18,.25,-.19,.19,D,.006); mk(-.45,.0-.003,.25,.40,-.225,.225,TZ,.055,.018); mk(.003,.45,.25,.40,-.225,.225,TZ,.055,.018)
@m
def b_konsola(): nogi(.44,.13,.66,D,(.024,.013),.05); p(-.42,.42,.62,.74,-.12,.15,D,0); szuf(-.42,0,(.625,.735),-.12); szuf(0,.42,(.625,.735),-.12); bl(0,0,.5,.17,.74,.78,LI,.05,.01); p(-.37,.37,.22,.24,-.1,.1,D,0)
@m
def b_popiel(): obrot([(.13,0),(.13,.02),(.035,.04),(.02,.07),(.02,.5),(.06,.53),(.15,.57),(.15,.6),(.13,.6),(.03,.565),(0,.565)],0,0,8,M,JST)
# ---------- łazienka ----------
def misa(a,b,R,mat=K,k=KO,rog=.1,cx=0,cz=0,dno=.0): # wnętrze wanny albo umywalki: pierścienie (wcięcie, y) od brzegu do dna, ściankami do środka
    pas([[(cx+x,y,cz+z) for x,z in osm(a-i,b-i,min(rog,.8*(min(a,b)-i)))] for i,y in R],mat,k,60,True,False,True,lambda c:(cx+(c[0]-cx)*2.2,c[1]-.12,cz+(c[2]-cz)*2.2))
def bateria(x,y,z,s=1,k=None): # dwa kurki i wylewka zwrócona do −z
    for u in (-.07,.07): cyl(x+u*s,z,.02*s,y,y+.055*s)
    rura([(x,y,z),(x,y+.09*s,z),(x,y+.10*s,z-.05*s),(x,y+.07*s,z-.12*s)],.013*s,4,M)
@m
def b_wanna(): # obudowana; wejście od −z, bateria z prawej na wieńcu
    p(-.78,.78,0,.07,-.32,.35,K,0,ST,'dg'); p(-.8,.8,.07,.53,-.35,.35,K,.01,LN,'g')
    for x in (-.4,0,.4): p(x-.004,x+.004,.08,.52,-.353,-.349,K,0,PI,'tgd')
    pas([[(x,y,z) for x,z in osm(.8-i,.35-i,.03)] for y,i in ((.53,-.0),(.565,0),(.58,.012))]+[[(x,.58,z) for x,z in osm(.70,.265,.11)]],K,KO,50,True,False,False)
    misa(.70,.265,((0,.58),(.03,.55),(.09,.2),(.14,.16)),rog=.11)
    obrot([(.028,0),(.028,.006),(0,.006)],.45,0,8,M,ST,y=.16); 
    for u in (-.09,.09): cyl(.75,u,.022,.58,.625)
    rura([(.75,.58,0),(.75,.67,0),(.68,.68,0),(.62,.65,0)],.015,4,M)
@m
def b_wannaV(): # wanna w kamiennej obudowie z lastryka, ze stopniem od −z i lastrykowym wieńcem
    pas([[(x,y,z+.1) for x,z in osm(.92,.42,.16)] for y in (0,.55)],L,None,35,True,False,False); pas([[(x,y,z+.1) for x,z in osm(.95-i,.45-i,.16)] for y,i in ((.55,.03),(.555,0),(.60,0),(.615,.014))]+[[(x,.615,z+.1) for x,z in osm(.76,.29,.17)]],L,None,50,True,False,False)
    pas([[(x,y,z-.42) for x,z in osm(.55-i,.13-i,.06)] for y,i in ((0,0),(.19,0),(.20,.01))],L,None); misa(.76,.29,((0,.615),(.025,.59),(.10,.22),(.16,.17)),rog=.17,cz=.1); obrot([(.03,0),(.03,.006),(0,.006)],.4,.1,8,M,ST,y=.17)
    for u in (-.1,.1): cyl(.85,.1+u,.024,.615,.665)
    rura([(.85,.61,.1),(.85,.73,.1),(.77,.75,.1),(.69,.71,.1)],.017,4,M); rura([(-.55,.60,-.29),(-.55,.68,-.29),(-.25,.68,-.29),(-.25,.60,-.29)],.013,4,M,None,False)
    p(.55,.74,.615,.66,-.27,-.14,K,.01,KR)
@m
def b_wc(): # kompakt: misa zwężona do stopy, deska, spłuczka przy +z
    G=lambda a,l0,l1,y:[(sin(t)*a,y,(l0+l1)/2-cos(t)*(l1-l0)/2) for t in (2*pi*i/10+pi/10 for i in range(10))]
    pas([G(.115,-.17,.2,0),G(.10,-.15,.2,.12),G(.17,-.29,.2,.32),G(.185,-.315,.2,.39)],K,KO,60,True,False,False); pas([G(.19,-.32,.15,.39),G(.19,-.32,.15,.42),G(.175,-.30,.14,.432)],K,LN)
    p(-.09,.09,0,.4,.1,.30,K,.01,KO,'d'); p(-.185,.185,.39,.76,.13,.32,K,.022,KO); p(-.19,.19,.76,.79,.122,.325,K,.008,KO); cyl(0,.22,.022,.79,.80)
    for s in (-1,1): p(s*.09-.02,s*.09+.02,.425,.445,.105,.135,M,0)
@m
def b_umywalka(): # na postumencie
    pas([[(x,y,z+c) for x,z in osm(a,b,.04)] for y,a,b,c in ((0,.10,.085,.06),(.04,.095,.08,.06),(.10,.075,.065,.06),(.62,.085,.07,.04),(.672,.11,.09,.02))],K,KO,50,True,False,False)
    pas([[(x,y,z+.0) for x,z in osm(a,b,r)] for y,a,b,r in ((.66,.15,.13,.06),(.74,.24,.19,.08),(.80,.26,.21,.09),(.825,.25,.2,.085))],K,KO,60,True,True,False)
    pas([[(x,.825,z) for x,z in osm(.25,.2,.085)],[(x,.815,z-.035) for x,z in osm(.2,.13,.09)]],K,KO,50,True,False,False,lambda c:c-np.array([0,1,0])); misa(.2,.13,((0,.815),(.07,.70)),rog=.09,cz=-.035); bateria(0,.82,.145,.85)
@m
def b_lustro(): # lustro z półeczką i kinkietem
    P=lambda i:[(-.21+i,.10+i),(.21-i,.10+i),(.24-i*.8,.14+i*.6),(.24-i*.8,.66-i*.6),(.21-i,.70-i),(-.21+i,.70-i),(-.24+i*.8,.66-i*.6),(-.24+i*.8,.14+i*.6)]
    tar(P(0),.03,.06,D,.01); lus2(P(.022),.028,(0,.4)); p(-.25,.25,.0,.02,-.06,.06,K,.004,KO); [p(s*.2-.01,s*.2+.01,.02,.05,.0,.06,M,0) for s in (-1,1)]
    p(-.18,.18,.73,.79,-.02,.03,SW,.01); [p(s*.19-.012,s*.19+.012,.72,.80,-.025,.06,M,0) for s in (-1,1)]; obrot([(.028,0),(.032,.08),(.026,.08),(.0,.02)],.15,-.01,8,K,OL,y=.02)
def lus2(P,z,c): br([(x,y,z) for x,y in P],[list(range(len(P)))],K,MG,30,(c[0],c[1],z+1)); a=np.array(P); w,h=np.ptp(a,0)/2; br([(c[0]+x*w,c[1]+y*h,z-.0015) for x,y in ((-.75,.05),(-.75,.4),(.3,.85),(.75,.85))],[[0,1,2,3]],K,SZ,30,(c[0],c[1],z+1))
@m
def b_wieszak(): # ścienny: orzechowa deska, półka na kapelusze, cztery stalowe haki
    tar([(-.31,.05),(.31,.05),(.35,.09),(.35,.23),(.31,.27),(-.31,.27),(-.35,.23),(-.35,.09)],.07,.1,D,.01)
    for s in (-1,1): p(s*.30-.012,s*.30+.012,.2,.31,-.06,.08,D,0)
    p(-.35,.35,.31,.335,-.1,.1,D,.006); rura([(-.31,.345,-.09),(.31,.345,-.09)],.009,4,M)
    for i in range(4): x=-.225+i*.15; p(x-.014,x+.014,.10,.18,.058,.07,M,0,None,'t'); rura([(x,.12,.06),(x,.06,.015),(x,.01,-.005),(x,.035,-.05)],[.009,.009,.009,.012],4,M); rura([(x,.165,.06),(x,.175,-.03)],[.009,.013],4,M)
@m
def b_recznik(): # stalowa drabinka i przewieszony ręcznik
    for s in (-1,1): rura([(s*.28,0,.01),(s*.28,.6,.01)],.014,4,M); [p(s*.28-.012,s*.28+.012,y,y+.024,.01,.05,M,0) for y in (.08,.5)]
    for y in (.06,.24,.42,.575): rura([(-.28,y,.01),(.28,y,.01)],.011,4,M,None,False)
    X=(-.2,-.08,.05,.17); pr=((.18,.035),(.40,.03),(.595,.027),(.605,.01),(.595,-.012),(.35,-.018),(.10,-.016)); V=[(x,y,z-(.010 if (i%2) and j>3 else 0)) for j,(y,z) in enumerate(pr) for i,x in enumerate(X)]; F=[[j*4+i,j*4+i+1,j*4+5+i,j*4+4+i] for j in range(6) for i in range(3)]; br(V,F,K,KR,70,lambda c:(c[0],c[1]-.05,.011))
    br([(x,y,-.033) for x,y in ((-.202,.14),(.172,.14),(.172,.18),(-.202,.18))],[[0,1,2,3]],K,BO,30,(0,.2,1))
@m
def b_prysznic(): # brodzik, tylna płyta, stalowa rama, zasłonka zebrana po bokach
    pas([[(x,y,z) for x,z in osm(.45-i,.45-i,.04)] for y,i in ((0,0),(.13,0),(.15,.015))]+[[(x,y,z) for x,z in osm(.45-i,.45-i,.05)] for y,i in ((.15,.06),(.08,.09))],K,KO,50); obrot([(.035,0),(.035,.006),(0,.006)],0,0,8,M,ST,y=.08)
    p(-.44,.44,.14,2.05,.41,.445,K,0,LN); 
    for i in range(1,4): p(-.44,.44,.14+i*.48-.004,.14+i*.48+.004,.406,.411,K,0,PI,'tlp')
    for s in (-1,1): p(s*.43-.015,s*.43+.015,.15,2.1,-.44,-.41,M,0,None,'d')
    for q in (((-.43,2.08,.42),(-.43,2.08,-.425)),((.43,2.08,.42),(.43,2.08,-.425)),((-.43,2.08,-.425),(.43,2.08,-.425))): rura(q,.013,4,M)
    def zasl(P,k): V=[(x*(.985 if y<1 else 1),y,z) for y in (.2,2.06) for x,z in P]; n=len(P); dodaj(V,[[i,i+1,n+i+1,n+i] for i in range(n-1)],K,None,60,k); dodaj(V,[[n+i,n+i+1,i+1,i] for i in range(n-1)],K,None,60,k)
    for s in (-1,1): zasl([(s*(.43+.018*(-1)**i),.38-i*.115) for i in range(8)]+([(-.36+i*.06,-.425+.018*(-1)**i) for i in range(5)] if s<0 else []),OL)
    rura([(.0,.95,.39),(.0,1.92,.39),(.0,1.98,.34),(.0,1.96,.22)],.013,4,M); obrot([(0,-.03),(.07,-.03),(.02,.02)],0,.21,8,M,y=1.95); [tarcz(u,1.1,.41,.03,.04) for u in (-.08,.08)]
# ---------- tkaniny ----------
def dywan(w,d,B,r=.12,h=.02): # B: [(wcięcie, kolor)] od brzegu; barwy leżą obok siebie, nic się nie nakłada
    a,b=w/2,d/2; pas([[(x,y,z) for x,z in osm(a,b,r)] for y in (0,h)],K,B[0][1],20,True,False,False)
    for (i,k),nx in zip(B,B[1:]+[None]):
        R0=[(x,h,z) for x,z in osm(a-i,b-i,max(.02,r-i*.4))]
        if nx is None: br(R0,[list(range(8))],K,k,20,(0,-9,0)); break
        pas([R0,[(x,h,z) for x,z in osm(a-nx[0],b-nx[0],max(.02,r-nx[0]*.4))]],K,k,20,True,False,False,lambda c:(c[0],-9,c[2]))
def wstawka(a,b,k,cx=0,cz=0,h=.025): br([(cx+x,h,cz+z) for x,z in ((-a,0),(0,-b),(a,0),(0,b))],[[0,1,2,3]],K,k,20,(0,-9,0))
@m
def b_dywan(): dywan(1.8,.9,[(0,BO),(.05,PI),(.075,BO),(.16,ZI)],.1); [wstawka(.13,.13,PI,x) for x in (-.4,0,.4)]
@m
def b_dywanD(): dywan(3.2,2.4,[(0,BO),(.10,PI),(.15,BO),(.34,ZI),(.40,PI),(.43,ZI)],.3); wstawka(.62,.42,BO); wstawka(.16,.16,PI,0,0,.03); [wstawka(.12,.12,PI,x) for x in (-.78,.78)]
@m
def b_dywanik(): dywan(.7,.45,[(0,GN),(.05,KR),(.07,GN)],.05)
@m
def b_chodnik(): dywan(1.1,4,[(0,BO),(.09,PI),(.125,BO)],.03)
@m
def b_zaslona(): # zebrana zasłona na stalowej szynie, przewiązana na wysokości parapetu
    n=9; V=[]; H=((.0,1.0),(.95,.80),(1.12,.72),(1.3,.80),(3.12,1.0))
    for y,s in H: V+=[(-.165*s+i*.33*s/(n-1),y,(.04 if i%2 else -.04)*(1 if s>.9 else .8)) for i in range(n)]
    F=[[j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1] for j in range(len(H)-1) for i in range(n-1)]; dodaj(V,F,K,None,55,BO); dodaj(V,[f[::-1] for f in F],K,None,55,BO); p(-.125,.125,1.09,1.15,-.045,.045,K,.008,PI); p(-.17,.17,3.13,3.2,-.06,.06,D,.01); 
# ---------- światła ----------
@m
def b_plafon(): obrot([(.205,.07),(.22,.075),(.22,.14),(.20,.16),(0,.16)],0,0,8,M); obrot([(0,0),(.12,.012),(.19,.045),(.2,.08)],0,0,8,SW)
@m
def b_zyrandol(): # sześć kloszy na stalowej gwieździe
    obrot([(0,0),(.05,.03),(.05,.12),(.014,.15),(.014,.74),(.06,.76),(.07,.8),(0,.8)],0,0,8,M)
    for i in range(6): a=i*pi/3+pi/6; c,s=cos(a),sin(a); rura([(c*.03,.07,s*.03),(c*.2,.0,s*.2),(c*.345,.04,s*.345)],.012,4,M,None,False); p(c*.35-.03,c*.35+.03,.03,.08,s*.35-.03,s*.35+.03,M,0); pas([[(c*.35+cos(t)*r,y,s*.35+sin(t)*r) for t in (pi/3*j for j in range(6))] for r,y in ((.055,.08),(.105,.24),(.04,.14))],SW,None,50)
@m
def b_kinkiet(): # muszla jak w holu
    p(-.05,.05,.03,.24,.045,.08,M,.008); p(-.02,.02,.10,.14,-.0,.05,M,0); pas([[(cos(t)*r,y,sin(t)*r*.72-.0) for t in (2*pi*i/8+pi/8 for i in range(8))] for r,y in ((.035,.05),(.07,.12),(.115,.30),(.1,.30),(.05,.15))],SW,None,50); obrot([(0,0),(.03,.015),(.045,.06),(0,.06)],0,0,8,M)
# ---------- etażowa, kuchenka, zaplecze ----------
@m
def b_lada_et(): # od gościa (−z) żłobkowany orzech i bordowy blat jak w holu, od strony etażowej półki
    p(-.68,.68,0,.09,-.26,.24,K,0,ST,'dg'); p(-.72,.72,.09,1.0,-.29,-.26,D,0); zlob(-.72,.72,.09,1.0,-.29,D,None,.12,.022)
    for s in (-1,1): p(s*.71-.015,s*.71+.015,.09,1.0,-.27,.30,D,0)
    p(-.70,.70,.09,.115,-.26,.28,D,0); p(-.70,.70,.55,.575,-.26,.24,D,0); bl(0,0,.75,.35,1.0,1.05,LI,.09,.014); p(-.6,-.25,.575,.65,-.15,.1,K,0,KR); p(.1,.55,.115,.3,-.15,.1,K,0,KR); p(.12,.53,.3,.42,-.13,.09,K,0,BO)
@m
def b_tablica(): # tablica przywoławcza: okienko na pokój, kilka świeci
    tar([(-.50,0),(.50,0),(.55,.05),(.55,.75),(.50,.8),(-.50,.8),(-.55,.75),(-.55,.05)],-.03,.04,D,.012); p(-.49,.49,.06,.74,-.036,-.03,K,0,GN,'t')
    for j in range(4):
        for i in range(8): x=-.42+i*.12; y=.12+j*.15; q=(i*5+j*3)%11==0; p(x-.038,x+.038,y,y+.09,-.046,-.036,SW if q else K,0,None if q else PI,'t')
@m
def b_hydrant(): # bordowa szafka z otwartym oknem na zwinięty wąż
    for a,b,c,d in ((-.325,.325,0,.10),(-.325,.325,.65,.75),(-.325,-.225,.10,.65),(.225,.325,.10,.65)): p(a,b,c,d,-.09,.1,K,0,BO)
    p(-.23,.23,.09,.66,.07,.1,K,0,ST); p(-.25,.25,.075,.10,-.1,-.085,M,0); p(-.25,.25,.65,.675,-.1,-.085,M,0); [p(s*.2375-.0125,s*.2375+.0125,.1,.65,-.1,-.085,M,0) for s in (-1,1)]
    for r0,z in ((.19,.0),(.13,-.02)): R=[[(cos(2*pi*i/8+pi/8)*r,.40+sin(2*pi*i/8+pi/8)*r,zz) for i in range(8)] for r,zz in ((r0,.07),(r0,z),(r0-.045,z),(r0-.045,.07))]; pas(R,K,KR,40,True,False,False,lambda c,r0=r0:(0,.4,.04) if np.hypot(c[0],c[1]-.4)>r0-.03 else (c[0]*2,.4+(c[1]-.4)*2,.2))
    tarcz(0,.40,.07,.055,.1,M); rura([(.13,.28,-.02),(.17,.18,-.03),(.02,.14,-.03)],.02,4,K,KR); rura([(.02,.14,-.03),(-.12,.14,-.03)],[.022,.012],4,M); uch(.275,.4,-.09,.1,True)
def stos(x0,x1,y,z0,z1,h,n,k,mat=K): # złożona pościel: warstwy z wybrzuszonym brzegiem
    q=lambda i,yy:[(x0+i,yy,z0+i),(x1-i,yy,z0+i),(x1-i,yy,z1-i),(x0+i,yy,z1-i)]; R=[q(.016,y)]
    for j in range(n): R+=[q(0,y+(j+.5)*h/n),q(.016,y+(j+1)*h/n)]
    pas(R,mat,k,60,True,False,True)
def cokol(w,d,h=.08,b=.03): p(-w/2+.02,w/2-.02,0,h,-d/2+.06,d/2-b,K,0,ST,'dg')
@m
def b_lodowka():
    p(-.27,.27,0,.06,-.24,.26,K,0,ST,'dg'); p(-.3,.3,.06,1.5,-.22,.29,K,.03,KO); p(-.297,.297,.075,1.09,-.29,-.225,K,.028,KO,'t'); p(-.297,.297,1.105,1.49,-.29,-.225,K,.028,KO,'t')
    for y0,y1 in ((.72,1.02),(1.17,1.35)): p(-.245,-.215,y0,y1,-.325,-.305,M,0); [p(-.24,-.22,y,y+.03,-.31,-.288,M,0,None,'ft') for y in (y0,y1-.03)]
    p(-.24,.24,.25,1.3,.288,.31,K,0,ST,'f'); [p(-.22,.22,y,y+.02,.31,.318,M,0,None,'f') for y in (.35,.55,.75,.95,1.15)]
@m
def b_kuchenka():
    cokol(.6,.6); p(-.3,.3,.08,.82,-.27,.3,K,.01,KO); p(-.27,.27,.14,.66,-.3,-.265,K,.012,KO,'t'); p(-.18,.18,.28,.52,-.304,-.298,K,0,ST,'t'); p(-.22,.22,.585,.605,-.335,-.32,M,0); [p(s*.2-.01,s*.2+.01,.585,.605,-.325,-.298,M,0,None,'ft') for s in (-1,1)]
    p(-.3,.3,.82,.835,-.3,.3,M,0,None); p(-.295,.295,.70,.80,-.29,-.265,M,0,None,'t'); [tarcz(-.22+i*.11,.75,-.29,.024,.022,K,ST) for i in range(5)]
    for x in (-.145,.145):
        for z in (-.14,.14): pas([[(x+cos(pi/3*i)*r,y,z+sin(pi/3*i)*r) for i in range(6)] for r,y in ((.055,.835),(.05,.845))],K,ST,40,True,False); [p(x-a,x+a,.845,.86,z-b,z+b,K,0,ST,'d') for a,b in ((.1,.007),(.007,.1))]
def szafka(w,d,h,n,k=KO,mat=K): cokol(w,d); p(-w/2,w/2,.08,h-.035,-d/2+.025,d/2,mat,.006,k); drzw(-w/2+.004,w/2-.004,.09,h-.045,-d/2+.025,n,K,k,.12,h-.17)
@m
def b_szafka_k(): szafka(.6,.6,.86,2); p(-.3,.3,.825,.86,-.3,.3,M,.008); 
@m
def b_zlew():
    szafka(.8,.6,.86,2); P=lambda i,j,y:[(x,y,z) for x,z in ((-.4+i,-.3+j),(.4-i,-.3+j),(.4-i,.3-j),(-.4+i,.3-j))]; W=lambda a,y:[(x,y,z) for x,z in ((-.33+a,-.22+a),(.05-a,-.22+a),(.05-a,.17-a),(-.33+a,.17-a))]
    pas([P(0,0,.825),P(0,0,.855),P(.005,.005,.86),W(0,.86)],M,None,40,True,False,False); pas([W(0,.86),W(.03,.70)],M,ST,40,True,False,True,lambda c:(-.14+(c[0]+.14)*3,c[1]-.1,(c[2]+.025)*3-.025)); [p(.1,.36,.86,.866,-.2+i*.08,-.18+i*.08,M,0,ST,'d') for i in range(5)]
    p(-.4,.4,.86,.93,.28,.3,M,0); [cyl(-.14+u,.235,.02,.86,.91) for u in (-.07,.07)]; rura([(-.14,.86,.235),(-.14,1.0,.235),(-.14,1.05,.17),(-.14,1.01,.05)],.014,4,M)
@m
def b_szafka_w(): p(-.4,.4,0,.6,-.14,.16,K,.008,KO); drzw(-.395,.395,.006,.594,-.14,2,K,ZI,.12,.12)
@m
def b_wozek_sn(): # wózek śniadaniowy: serweta, taca pod kloszem, dzbanek, filiżanki
    for x in (-.36,.36):
        for z in (-.21,.21): rura([(x,.09,z),(x,.74,z)],.013,4,M,None,False); tarcz2(x,.05,z,.05,.026)
    p(-.38,.38,.17,.20,-.23,.23,D,.008); p(-.38,.38,.70,.73,-.23,.23,D,.008); 
    for s in (-1,1): rura([(s*.36,.74,-.21),(s*.39,.80,-.21),(s*.39,.80,.21),(s*.36,.74,.21)],.013,4,M,None,False) if s>0 else None
    V=[(x,y,z) for y,z in ((.60,-.243),(.736,-.24),(.736,.24),(.60,.243)) for x in (-.3,.3)]; br(V,[[0,1,3,2],[2,3,5,4],[4,5,7,6]],K,KR,30,(0,.5,0))
    obrot([(.15,0),(.13,.012)],-.13,0,8,M,ST,y=.738); obrot([(.125,0),(.10,.08),(.02,.12),(.015,.15),(0,.15)],-.13,0,8,M,y=.748); obrot([(.05,0),(.065,.05),(.035,.14),(0,.16)],.14,.09,8,K,KO,y=.738); rura([(.19,.80,.09),(.24,.87,.07)],[.014,.008],4,K,KO)
    for x,z in ((.11,-.12),(.24,-.1)): obrot([(.05,0),(.022,.01),(.036,.05),(.0,.03)],x,z,8,K,KO,y=.738)
    p(-.3,.0,.20,.27,-.15,.15,K,.01,KR); p(.08,.3,.20,.25,-.14,.12,K,0,BO)
def tarcz2(x,y,z,r,g,k=ST): pas([[(x+dx,y+sin(2*pi*i/8)*r,z+cos(2*pi*i/8)*r) for i in range(8)] for dx in (-g/2,g/2)],K,k,40)
@m
def b_stol_r():
    for x in (-.55,.55):
        for z in (-.3,.3): p(x-.02,x+.02,0,.76,z-.02,z+.02,M,0,ST,'dg')
    p(-.6,.6,.76,.8,-.35,.35,M,.01); p(-.55,.55,.22,.25,-.3,.3,M,0,ST); p(-.4,.0,.25,.38,-.2,.2,K,.01,KO); obrot([(.12,0),(.13,.16),(.13,.18),(.02,.2),(0,.2)],.28,0,8,M,y=.25)
@m
def b_regal_m():
    r=np.random.default_rng(4)
    for x in (-.48,.48):
        for z in (-.205,.205): p(x-.02,x+.02,0,1.9,z-.02,z+.02,M,0,ST,'d')
    for y in (.15,.62,1.08,1.54): p(-.47,.47,y,y+.03,-.21,.21,M,0)
    p(-.42,-.02,.18,.45,-.16,.16,K,.01,PI); p(.05,.42,.18,.4,-.17,.15,K,.01,ZI)
    for x,a,h in ((-.3,.13,.2),(.02,.12,.26),(.3,.13,.16)): obrot([(a*.95,0),(a,h),(a*.2,h+.03),(0,h+.04)],x,0,8,M,y=.65)
    for x,k in ((-.34,KR),(-.15,OL),(.2,BO)): obrot([(.06,0),(.06,.16),(.04,.19),(0,.19)],x,-.05,8,K,k,y=1.11)
    p(-.4,.1,1.57,1.8,-.17,.17,K,.01,PI); p(.15,.42,1.57,1.72,-.15,.15,K,.01,KO)
@m
def b_taboret(): nogi(.165,.165,.44,D,(.022,.014),.05); [rura([(a[0],.17,a[1]),(b[0],.17,b[1])],.009,4,D,None,False) for a,b in (((-.146,-.146),(.146,-.146)),((-.146,.146),(.146,.146)))]; bl(0,0,.18,.18,.43,.48,K,.07,.015,KO)
@m
def b_zsyp(): # szyb zsypu na bieliznę z klapą
    p(-.25,.25,0,3.3,-.33,.35,K,.012,KO); p(-.2,.2,.85,1.35,-.355,-.33,M,.01,None,'t'); p(-.165,.165,.9,1.27,-.365,-.355,M,.008,ST,'t'); p(-.09,.09,1.29,1.315,-.39,-.355,M,0); [p(s*.12-.03,s*.12+.03,.86,.89,-.37,-.355,M,0,None,'t') for s in (-1,1)]
    for y in (.4,2.1,2.9): p(-.257,.257,y,y+.03,-.337,.35,M,0,ST,'')
@m
def b_szafka_ub(): p(-.18,.18,0,.08,-.2,.23,K,0,ST,'dg'); p(-.2,.2,.08,1.8,-.23,.25,K,.008,OL); p(-.185,.185,.1,1.78,-.245,-.226,K,.006,OL,'t'); [p(-.08,.08,y,y+.012,-.249,-.244,K,0,ST,'t') for y in (.22,.25,.28,1.6,1.63,1.66)]; uch(.13,.98,-.245,.12,True); p(-.05,.05,1.42,1.48,-.25,-.244,M,0,None,'t')
@m
def b_regal_p(): # pościel: białe stosy, bordowe i zielone koce
    r=np.random.default_rng(6)
    for x in (-.585,.585): p(x-.015,x+.015,0,2.0,-.25,.25,D,0,None,'d')
    p(-.57,.57,0,2,.235,.25,D,0,None,'d')
    for y in (.1,.57,1.04,1.51,1.97): p(-.57,.57,y,y+.03,-.24,.235,D,0)
    for y in (.13,.60,1.07,1.54):
        for i in range(3):
            if (y,i) in ((.60,2),(1.54,0)): continue
            x=-.37+i*.37; stos(x-.16,x+.16,y,-.2,.18,r.uniform(.2,.34),2+int(r.random()>.8),int(r.choice([KR,KR,KO,KR,ZI,BO])))
@m
def b_wozek(): # wózek pokojowej: półki z pościelą, worek na brudy, uchwyt
    for x in (-.34,.42):
        for z in (-.235,.235): rura([(x,.11,z),(x,.98,z)],.014,4,M,None,False); tarcz2(x,.06,z,.06,.03)
    for y in (.16,.54,.9): p(-.36,.44,y,y+.025,-.25,.25,D,0)
    rura([(.42,.95,-.235),(.56,1.03,-.235),(.56,1.03,.235),(.42,.95,.235)],.014,4,M,None,False); rura([(-.34,.96,-.235),(-.58,.96,-.22),(-.58,.96,.22),(-.34,.96,.235)],.013,4,M,None,False)
    pas([[(-.465+x*a,y,z*b) for x,z in osm(.105,.22,.05)] for y,a,b in ((.24,.8,.8),(.45,1.05,1.05),(.95,1,1),(.95,.85,.9),(.8,.8,.85))],K,PI,60)
    for x,k,h in ((-.2,KR,.26),(.06,KR,.3),(.3,KO,.2)): stos(x-.12,x+.12,.185,-.2,.2,h,2,k)
    for x,k,h in ((-.2,KR,.2),(.06,ZI,.17),(.3,KR,.24)): stos(x-.12,x+.12,.565,-.2,.2,h,2,k)
    stos(-.3,.0,.925,-.17,.17,.08,1,KR); [obrot([(.03,0),(.03,.07),(.012,.11),(0,.11)],x,z,8,K,k,y=.925) for x,z,k in ((.14,-.1,OL),(.3,-.06,BO))]
@m
def b_piony(): # pięć rur z kołnierzami i zaworami, obejmy na szynach
    for y in (.5,1.7,2.9): p(-1.1,1.1,y,y+.05,.18,.25,M,0,ST)
    for x,r,k,v in ((-.9,.12,KO,0),(-.52,.09,ZI,1),(-.15,.09,BO,1),(.25,.15,ST,0),(.75,.2,KO,0)):
        z=.18-r; mat=K; pas([[(x+cos(2*pi*i/8+pi/8)*r,y,z+sin(2*pi*i/8+pi/8)*r) for i in range(8)] for y in (0,3.3)],mat,k,50,True,False,True)
        for y in (1.95 if r>.12 else .9,): pas([[(x+cos(2*pi*i/8+pi/8)*q,yy,z+sin(2*pi*i/8+pi/8)*q) for i in range(8)] for q,yy in ((r+.03,y),(r+.03,y+.05))],M,ST,40)
        for y in (.5,1.7,2.9): p(x-r-.012,x+r+.012,y+.008,y+.042,z-r-.01,.2,M,0,None,'t')
        if v: rura([(x,1.2,z),(x,1.2,z-r-.09)],.02,4,M); pas([[(x+cos(2*pi*i/8)*q,1.2+sin(2*pi*i/8)*q,zz) for i in range(8)] for q,zz in ((.09,z-r-.07),(.09,z-r-.095))],K,ST,40)
@m
def b_rozdz():
    p(-.48,.48,0,.1,-.15,.18,K,0,ST,'dg'); p(-.5,.5,.1,2.0,-.17,.2,K,.01,GN); 
    for s in (-1,1): p(s*.248-.236,s*.248+.236,.13,1.97,-.19,-.166,K,.006,GN,'t'); uch(s*.05,1.0,-.19,.16,True)
    for i,x in enumerate((-.36,-.14,.14,.36)): p(x-.07,x+.07,1.6,1.74,-.198,-.189,K,0,KR,'t'); p(x-.004,x+.004,1.62,1.71,-.201,-.197,K,0,CZR,'t',lambda v,x=x,i=i:(v[0]+(v[1]-1.62)*(.5-i*.3),v[1],v[2])); tarcz(x,1.48,-.19,.02,.015,SW if i==1 else K,None if i==1 else (OL,OL,BO,OL)[i])
    [p(-.36,-.14,y,y+.012,-.195,-.189,K,0,ST,'t') for y in (.3,.34,.38)]; [p(.14,.36,y,y+.012,-.195,-.189,K,0,ST,'t') for y in (.3,.34,.38)]
@m
def b_kanal(): # pion wentylacyjny z kołnierzami i kratką
    p(-.42,.42,0,3.3,-.32,.32,M,0,ST,'d'); [p(-.45,.45,y,y+.05,-.35,.35,M,.006) for y in (.02,.95,1.9,2.85)]
    p(-.27,.27,2.1,2.6,-.34,-.32,M,.008,None,'t'); p(-.24,.24,2.13,2.57,-.342,-.339,K,0,CZR,'t'); [p(-.24,.24,2.15+i*.085,2.19+i*.085,-.352,-.34,M,0,None,'t',lambda v,i=i:(v[0],v[1]-(v[2]+.34)*1.5,v[2])) for i in range(5)]

# ---------- masaże, sauna, bufor ----------
JD=PI # jasne drewno do sauny (matowy piasek)
@m
def b_drabinki():
    for x in (-.43,0,.43): p(x-.02,x+.02,0,2.4,-.03,.08,D,0,None,'d')
    for i in range(14): y=.12+i*.165; z=-.03 if i<12 else -.055; rura([(-.43,y,z),(.43,y,z)],.019,8,D)
@m
def b_mata():
    for i in range(3): z=-.95+i*.634; stos(-.5,.5,0,z,z+.628,.06,1,(ZI,ZI,ZI)[i])
@m
def b_rower(): # rower treningowy: koło zamachowe z przodu (−z)
    for z,w in ((-.46,.2),(.48,.26)): rura([(-w,.025,z),(w,.025,z)],.025,8,M,ST)
    rura([(0,.04,.48),(0,.30,.05),(0,.34,-.36),(0,.03,-.46)],.028,8,M,OL); rura([(0,.30,.05),(0,.78,.23)],.024,8,M,OL); rura([(0,.34,-.36),(0,1.0,-.24)],.024,8,M,OL)
    W=lambda r,x:[(x,.34+sin(2*pi*i/12)*r,-.36+cos(2*pi*i/12)*r) for i in range(12)]; pas([W(.17,-.035),W(.25,-.028),W(.25,.028),W(.17,.035)],K,ST,40)
    pas([W(.09,-.05),W(.09,.05)],M,None,40); O_=lambda r,x:[(x,.30+sin(2*pi*i/8)*r,.05+cos(2*pi*i/8)*r) for i in range(8)]; pas([O_(.085,-.045),O_(.085,-.03)],M)
    for s in (-1,1): rura([(0,.30,.05),(s*.07,.30,.05),(s*.08,.30+s*.12,.05+s*.08)],.012,4,M); p(s*.12-.045,s*.12+.045,.285+s*.12,.31+s*.12,.01+s*.08,.10+s*.08,K,0,ST)
    pas([[(x*k,y,.25+z) for x,z in ((-.05,-.17),(.05,-.17),(.12,.06),(.11,.13),(-.11,.13),(-.12,.06))] for y,k in ((.76,.7),(.80,1),(.83,.95))],K,BO,60)
    rura([(-.24,1.03,-.08),(-.24,1.06,-.18),(-.06,1.0,-.24),(.06,1.0,-.24),(.24,1.06,-.18),(.24,1.03,-.08)],.014,4,M); [rura([(s*.24,1.055,-.16),(s*.24,1.025,-.03)],.02,4,K,ST) for s in (-1,1)]; p(-.05,.05,1.0,1.1,-.29,-.25,K,.008,KO)
@m
def b_stol_mas(): # stół do masażu, głowa przy +z, uchylny zagłówek z wycięciem
    for z in (-.7,.55):
        for s in (-1,1): rura([(s*.25,.60,z),(s*.31,0,z+(-.08 if z<0 else .08))],[.03,.018],4,D,None,False)
        rura([(-.28,.25,z),(.28,.25,z)],.012,4,D,None,False)
    p(-.3,.3,.58,.64,-.92,.62,D,.008); mk(-.35,.35,.63,.73,-.975,.60,TZ,.04,.008)
    for s in (-1,1): mk(s*.115-.09,s*.115+.09,.64,.725,.61,.975,TZ,.035,.006); rura([(s*.12,.60,.5),(s*.12,.645,.95)],.014,4,M)
    p(-.2,.2,.65,.71,.62,.70,O,0); stos(-.17,.17,.735,-.90,-.62,.05,1,KR)
@m
def b_parawan(): # trzy skrzydła w harmonijkę
    N=[(-.8,.12),(-.27,-.12),(.27,.12),(.8,-.12)]; rura_=lambda a,b,y0,y1:rura([(a[0],y0,a[1]),(b[0],y1,b[1])],.014,4,M,None,False)
    for i in range(3):
        a,b=np.array(N[i]),np.array(N[i+1]); d=(b-a)/np.linalg.norm(b-a); a2,b2=a+d*.02,b-d*.02
        for q in (a2,b2): rura([(q[0],.0,q[1]),(q[0],1.75,q[1])],.014,4,M)
        rura_(a2,b2,.18,.18); rura_(a2,b2,1.73,1.73); n=np.array([-d[1],d[0]]); m_=8; P=[a2+(b2-a2)*(.03+.94*j/m_)+n*(.012 if j%2 else -.012) for j in range(m_+1)]; V=[(x,y,z) for y in (.19,1.72) for x,z in P]
        F=[[j,j+1,m_+2+j,m_+1+j] for j in range(m_)]; dodaj(V,F,K,None,30,KO); dodaj(V,[f[::-1] for f in F],K,None,30,KO)
    for x,z in N: p(x-.025,x+.025,0,.02,z-.05,z+.05,M,0,ST,'d')
@m
def b_szafka_med():
    p(-.38,.38,0,.08,-.15,.17,K,0,ST,'dg'); p(-.4,.4,.08,.78,-.18,.2,K,0,KO); drzw(-.396,.396,.09,.77,-.18,2,K,KO,.12,.66,0)
    for s in (-1,1): p(s*.385-.015,s*.385+.015,.78,1.67,-.18,.2,K,0,KO,'dg')
    p(-.37,.37,.78,1.67,.18,.2,K,0,KO,'dg'); p(-.4,.4,1.66,1.7,-.18,.2,K,0,KO); 
    for y in (1.06,1.36): p(-.37,.37,y,y+.018,-.15,.18,K,0,MG)
    p(-.012,.012,.78,1.66,-.18,-.165,M,0,None,'dgt'); [p(a,b,c,d,-.18,-.165,M,0,None,'t') for a,b,c,d in ((-.37,.37,.78,.8),(-.37,.37,1.64,1.66))]
    for x,y,r,h,k in ((-.27,.79,.05,.17,BR),(.1,.79,.05,.2,KR),(.27,.79,.055,.12,BO),(.24,1.08,.05,.17,BR)): obrot([(r,0),(r,h*.72),(r*.45,h),(0,h)],x,.03,8,K,k,y=y)
    stos(-.08,.12,1.08,-.08,.1,.1,1,KR); stos(-.3,.0,1.38,-.1,.1,.16,2,KR); p(.08,.3,1.38,1.52,-.08,.1,K,.006,LN)
@m
def b_lawka():
    for x in (-.52,.52): rura([(x,.41,-.16),(x*1.06,0,-.19)],.015,4,M); rura([(x,.41,.16),(x*1.06,0,.19)],.015,4,M); rura([(x,.41,-.17),(x,.41,.17)],.015,4,M)
    for i in range(4): z=-.2+i*.1025; p(-.7,.7,.415,.45,z,z+.0925,D,.006,None,'d')
@m
def b_lawa_s(): # ława schodkowa z jasnych listew, niższy stopień od −z
    for x in (-1.12,0,1.12): p(x-.025,x+.025,0,.415,-.55,.58,D,0,None,'d'); p(x-.025,x+.025,.415,.905,.02,.58,D,0,None,'d')
    for y,z0,n in ((.415,-.6,5),(.905,-.02,5)):
        for i in range(n): z=z0+i*.124; p(-1.2,1.2,y,y+.045,z,z+.112,K,.0,JD)
    for i in range(3): y=.05+i*.12; p(-1.18,1.18,y,y+.085,-.575,-.55,K,0,JD)
    for i in range(3): y=.51+i*.13; p(-1.18,1.18,y,y+.09,-.005,.02,K,0,JD)
@m
def b_piec_s(): # piec z koszem kamieni i drewnianą osłoną
    p(-.24,.24,.0,.72,-.18,.2,M,.01,ST); p(-.18,.18,.12,.42,-.2,-.18,M,.006,None,'t'); [p(-.14,.14,.17+i*.05,.185+i*.05,-.206,-.199,K,0,ST,'t') for i in range(4)]
    r=np.random.default_rng(3); p(-.24,.24,.72,.80,-.18,.2,M,0,None,'g')
    for i in range(3):
        for j in range(3):
            x,z=-.155+i*.155,-.11+j*.12; h=.09+(.06 if i==j==1 else 0); q=r.uniform(0,1); pas([[(x+cos(q+2*pi*t/5)*a,y,z+sin(q+2*pi*t/5)*a) for t in range(5)] for a,y in ((.085,.77),(.09,.80+h*.4),(.045,.80+h))],K,(SZ,ST,23)[(i+j)%3],25,True,False)
    for x in (-.32,.32):
        for z in (-.26,.26): p(x-.02,x+.02,0,.74,z-.02,z+.02,D,0,None,'d')
    for y in (.3,.66): p(-.35,.35,y,y+.07,-.3,-.28,K,0,JD); [p(s*.34-.01,s*.34+.01,y,y+.07,-.28,.3,K,0,JD) for s in (-1,1)]
@m
def b_basenik(): # basenik z zimną wodą: lastrykowy murek, stopnie i poręcz od −z
    osz=lambda a,b,y,z=.18:[(x,y,z_+z) for x,z_ in osm(a,b,.28)]; pas([osz(1.96,1.08,0),osz(1.96,1.08,.54)],K,KO,30,True,False,False); pas([osz(1.96,1.08,.54),osz(2.0,1.12,.55),osz(2.0,1.12,.605),osz(1.985,1.105,.62),osz(1.70,.82,.62)],L,None,40,True,False,False)
    pas([osz(1.70,.82,.62),osz(1.70,.82,.47)],K,MG,30,True,False,False,lambda c:(c[0]*3,.55,(c[2]-.18)*3+.18)); br(osz(1.70,.82,.50),[list(range(8))],K,MG,30,(0,-5,0))
    for i,(h,z) in enumerate(((.2,-1.30),(.4,-1.08))): p(-.6+i*.03,.6-i*.03,0,h,z,-.88,L,.012,None,'dt')
    for i in range(-5,6): x=i*.3; p(x-.004,x+.004,.03,.53,-.905,-.9,K,0,PI,'tdg') if abs(x)>.62 else None
@m
def b_lezanka(): # drewniana leżanka z materacem, oparcie podniesione przy +z
    for x in (-.29,.29): p(x-.02,x+.02,.24,.30,-.95,.62,D,.006); [rura([(x,.26,z),(x*1.08,0,z+dz)],[.026,.018],4,D) for z,dz in ((-.75,-.05),(.45,.05))]
    for i in range(6): z=-.93+i*.2; p(-.33,.33,.30,.32,z,z+.13,D,0,None,'g')
    L_=lambda q:(q[0],.32+q[1]*cos(.62)+q[2]*sin(.62),.20+q[2]*cos(.62)-q[1]*sin(.62)); p(-.33,.33,0,.025,0,.86,D,0,None,'',L_); [rura([(s*.27,.60,.66),(s*.27,.26,.55)],.014,4,D) for s in (-1,1)]
    mk(-.33,.33,.32,.40,-.95,.19,TK,.035,.006); mk(-.33,.33,.025,.10,.03,.86,TK,.035,.006,L_); mk(-.2,.2,.10,.17,.60,.82,TB,.035,.012,L_)
@m
def b_wydawka(): # lada wydawcza: stalowy blat, żłobkowany front, tace i pojemniki
    p(-1.15,1.15,0,.09,-.28,.33,K,0,ST,'dg'); p(-1.18,1.18,.09,.86,-.31,.35,K,.0,KO); zlob(-1.18,1.18,.09,.86,-.31,D,None,.118,.02); p(-1.2,1.2,.86,.90,-.35,.375,M,.01)
    p(-1.2,1.2,.80,.82,-.375,-.345,M,0)
    for x,k in ((-.8,OL),(-.4,BO),(0,PI)): pas([[(x+a*(.17-i),y,.12+b*(.15-i)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))] for i,y in ((0,.90),(0,.925),(.02,.925),(.02,.908))],M,None,30,True,False,False); p(x-.15,x+.15,.90,.912,-.03,.27,K,0,k,'d')
    for s in (-1.1,.3): rura([(s,.90,.0),(s,1.09,.0)],.014,4,M,None,False)
    p(-1.12,.32,1.08,1.1,-.16,.2,'szklo',0); stos(.5,.75,.90,-.12,.2,.05,2,BO); stos(.82,1.08,.90,-.12,.2,.07,3,KO)
@m
def b_centrala(): # centrala wentylacyjna: trzy moduły na ramie, drzwi rewizyjne od −z, króćce u góry i na boku
    p(-1.75,1.75,0,.12,-.72,.72,M,0,ST,'dg')
    for i,(a,b) in enumerate(((-1.8,-.62),(-.60,.60),(.62,1.8))):
        p(a,b,.12,1.8,-.74,.8,K,.02,KO); p(a+.10,b-.10,.24,1.68,-.765,-.74,K,.01,(KO,ZI,KO)[i],'t'); [p(a+.13,a+.19,y,y+.12,-.785,-.76,M,0,None,'t') for y in (.4,1.35)]; p(b-.2,b-.165,.85,1.1,-.80,-.76,M,0,None,'t')
    for x in (-.61,.61): p(x-.025,x+.025,.1,1.83,-.77,.82,M,0,ST)
    p(-1.55,-.85,1.8,2.03,-.35,.35,M,0,ST,'dg'); p(-1.6,-.8,2.02,2.1,-.4,.4,M,0); p(.9,1.5,1.8,2.03,-.3,.3,M,0,ST,'dg'); p(.85,1.55,2.02,2.1,-.35,.35,M,0)
    p(-.25,.25,1.80,2.0,-.2,.2,K,.02,ST); rura([(.25,1.9,0),(.5,1.9,0),(.5,1.78,0)],.02,4,M,ST); tarcz(0,1.45,-.765,.07,.02,K,KR); tarcz(.22,1.45,-.765,.03,.02,K,BO)
@m
def b_wentyl(): # wentylator promieniowy: ślimak, wlot, silnik na wspólnej ramie
    for s in (-1,1): p(s*.5-.05,s*.5+.05,0,.12,-.58,.58,M,0,ST,'d')
    p(-.55,.55,.12,.17,-.56,.56,M,0,ST)
    Q=[(-.60,1.5),(-.10,1.5),(-.10,1.17)]+[(-.08+cos(a)*r,.70+sin(a)*r) for a,r in ((pi/2-.35-i*(1.5*pi-.35)/9,.42+.10*i/9) for i in range(10))]
    pas([[(x,y,z) for x,y in Q] for z in (-.30,.18)],K,ZI,35); pas([[(-.08+cos(2*pi*i/10)*r,.70+sin(2*pi*i/10)*r,z) for i in range(10)] for r,z in ((.27,-.30),(.33,-.42),(.29,-.42),(.2,-.31))],M,None,40,True,False); 
    for i in range(6): a=i*pi/3; br([(-.08+cos(a+t)*r,.70+sin(a+t)*r,z) for t,r,z in ((-.1,.06,-.36),(.2,.06,-.34),(.35,.25,-.33),(.0,.25,-.37))],[[0,1,2,3]],K,ST,20,(0,.7,5))
    pas([[(-.08+cos(2*pi*i/8)*r,.70+sin(2*pi*i/8)*r,z) for i in range(8)] for r,z in ((.05,.18),(.05,.26),(.19,.27),(.19,.52),(.13,.58))],K,GN,40); p(-.25,.09,.17,.535,.28,.5,M,0,ST,'dg'); p(-.64,-.06,1.44,1.505,-.34,.22,M,0); [p(x-.025,x+.025,.17,.55,z-.02,z+.02,M,0,ST,'dg') for x in (-.42,.30) for z in (-.27,.15)]
    p(.12,.24,.62,.82,.30,.46,K,.01,KO)
if __name__=='__main__': arkusz('B')
