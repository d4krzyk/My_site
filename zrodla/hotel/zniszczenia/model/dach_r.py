# dach (w siatka2.py): niecka basenu, otwór w skorupie wind i przebity strop nad szybem
from basen_r import mul,NX0,NX1,NZ0,NZ1,DNO,PLY,LUSTRO
_b=lambda A:np.c_[(A[:,0]-NX0)/(NX1-NX0),(A[:,2]-NZ0)/(NZ1-NZ0)]
def plasko(x0,x1,z0,z1,y,mat,k=(.95,.95,.95),m=3.):
    nx,nz=max(1,round((x1-x0)/m)),max(1,round((z1-z0)/m)); X,Z=np.linspace(x0,x1,nx+1),np.linspace(z0,z1,nz+1); V=np.array([(x,y,z) for x in X for z in Z]); T=[]
    for i in range(nx):
        for j in range(nz): a,b,c,d=i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1; T+=[[a,b,c],[a,c,d]]
    sciana(V,np.array(T),[0,1,0],mat,_b(V)*[1,-1],k,'z',ID)
plasko(13,22,5,12.2,PLY+.012,'b-dno'); plasko(13,40,12.2,24,DNO+.012,'b-dno')
for z0,z1,y in((12.2,12.75,121.4),(12.75,13.3,121.14),(13.3,13.85,120.88)): plasko(13,22,z0,z1+.012,y+.012,'b-dno')
NI=[(13,5),(13,24),(40,24),(40,12.2),(22,12.2),(22,5)]; u=0.
for (x0,z0),(x1,z1) in zip(NI,NI[1:]+NI[:1]):
    l=math.hypot(x1-x0,z1-z0); dx,dz=(x1-x0)/l,(z1-z0)/l; nx,nz=(1,0) if x0==x1 and dz>0 and x0==13 else (dz,-dx); n_=np.array([nx,nz]); c_=np.array([(x0+x1)/2,(z0+z1)/2]); n_=n_ if Polygon(NI).contains(Point(c_+n_*.1)) else -n_; s=0
    while s<l-1e-6:
        r=int((u+s+1e-5)//12.8); e=min(l,(r+1)*12.8-u,s+3.2); e=7.2 if x0==x1==13 and z0<z1 and s<7.19<e else e; e=l-7.2 if x0==x1==13 and z0>z1 and s<l-7.21<e-.01 else e; A=[]; U=[]; yd=PLY if max(z0+dz*s,z0+dz*e)<12.21 and x0+dx*(s+e)/2<22.2 else DNO      # pod płytką częścią płytek nie ma

        for q,yy in((s,yd),(e,yd),(e,122.69),(s,122.69)):
            A.append((x0+dx*q+n_[0]*.012,yy,z0+dz*q+n_[1]*.012)); U.append(((u+q)/12.8-r,-(r%4+1-.02-(yy-DNO)/2.12*.96)/4))
        sciana(np.array(A,float),np.array([[0,1,2],[0,2,3]]),[n_[0],0,n_[1]],'b-sciana',np.array(U),(.95,.95,.95),'z',ID); s=e
    u+=l
for i in range(4): yy=(121.65,121.4,121.14,120.88)[i]; z_=(12.2,12.75,13.3,13.85)[i]+.013; A=np.array([(13,yy-.27,z_),(22,yy-.27,z_),(22,yy+.01,z_),(13,yy+.01,z_)],float); sciana(A,np.array([[0,1,2],[0,2,3]]),[0,0,1],'b-sciana',np.array([[0,-.20],[.7,-.20],[.7,-.16],[0,-.16]]),(.9,.9,.9),'z',ID)
plasko(13,40,12.2,24,LUSTRO,'b-woda',(1,1,1),3.)
# niecka od spodu: gruby beton z odciskiem desek, belki pod dnem i pęknięcie, którym przez lata ciekło
NB=Polygon(NI); NZ=NB.buffer(.30,join_style=2); PLYT=box(12.5,4.5,22.4,12.05)      # płytka część ma dno wyżej
YD,YP_=120.22,121.27; YG=122.06
def scian_n(p0,p1,y0,y1,n_):
    l=math.hypot(p1[0]-p0[0],p1[1]-p0[1]); k=max(1,round(l/2.4))
    for i in range(k):
        a,b=i/k,(i+1)/k; A=[(p0[0]+(p1[0]-p0[0])*t,y,p0[1]+(p1[1]-p0[1])*t) for t,y in((a,y0),(b,y0),(b,y1),(a,y1))]; sciana(np.array(A,float),np.array([[0,1,2],[0,2,3]]),n_,'deski',np.array([[a*l,y0],[b*l,y0],[b*l,y1],[a*l,y1]])/2.4,(.66,.64,.59),'z',ID)
C_n=np.array(NZ.exterior.coords)
for p0,p1 in zip(C_n,C_n[1:]):
    m_=(p0+p1)/2; d_=np.array([p1[1]-p0[1],p0[0]-p1[0]]); d_/=np.hypot(*d_); d_=-d_ if NZ.contains(Point(m_+d_*.05)) else d_
    for g_,y0 in((LineString([p0,p1]).intersection(box(0,0,22.31,11.91)),YP_),(LineString([p0,p1]).difference(box(0,0,22.31,11.91)),YD)):
        for s_ in(g_.geoms if hasattr(g_,'geoms') else [g_]):
            if not s_.is_empty and s_.length>.05: q_=np.array(s_.coords); scian_n(q_[0],q_[-1],y0,YG,[d_[0],0,d_[1]])
scian_n((12.7,11.9),(22.3,11.9),YD,YP_,[0,0,-1])
for g_,y_ in((NZ.intersection(box(0,0,22.31,11.91)),YP_),(NZ.difference(box(0,0,22.31,11.91)),YD)):
    for g in zl(g_): V,T=troj(g); sciana(np.array([(a,y_,b_) for a,b_ in V]),T,[0,-1,0],'s-beton',V/2.4,(.60,.58,.53),'z',ID)
def peka(P_,n_,w=.035):      # pęknięcie z jasnym naciekiem wapna i zielonym śladem pod nim
    P_=np.array(P_,float); n_=np.array(n_,float)
    for i in range(len(P_)-1):
        a,b=P_[i],P_[i+1]; d=b-a; t=np.cross(d,n_); t/=np.linalg.norm(t); w0,w1=w*(.5+i%3*.35),w*(.5+(i+1)%3*.35)
        for s_,k_,o_ in((3.2,(.74,.73,.66),.012),(1.,(.10,.09,.07),.020)): A=np.array([a-t*w0*s_,b-t*w1*s_,b+t*w1*s_,a+t*w0*s_])+n_*o_; sciana(A,np.array([[0,1,2],[0,2,3]]),n_,'mebel',np.full((4,2),.56),k_,'z',ID)
peka([(12.7,121.98,14.1),(12.7,121.55,14.35),(12.7,121.30,14.22),(12.7,120.92,14.62),(12.7,120.60,14.50),(12.7,120.24,14.78)],(-1,0,0),.045); peka([(12.7,121.30,14.22),(12.7,121.12,13.75),(12.7,120.80,13.55)],(-1,0,0),.03)
peka([(12.72,YD,14.78),(13.6,YD,15.3),(14.5,YD,15.1),(15.5,YD,15.9),(16.9,YD,15.7)],(0,-1,0),.04); peka([(12.7,122.0,7.6),(12.7,121.75,7.45),(12.7,121.5,7.7),(12.7,121.29,7.6)],(-1,0,0),.03)
# muł wystaje z wody tam, gdzie go naniosło
X,Z=np.arange(13,40.01,.5),np.linspace(12.2,24,25); V=np.array([(x,float(mul(np.array(x),np.array(z))),z) for x in X for z in Z]); nz=len(Z); T=[]
for i in range(len(X)-1):
    for j in range(nz-1):
        a,b,c,d=i*nz+j,(i+1)*nz+j,(i+1)*nz+j+1,i*nz+j+1
        if V[[a,b,c,d],1].max()>LUSTRO-.02 and not(X[i+1]<=22 and Z[j+1]<=13.9): T+=[[a,c,b],[a,d,c]]
K_=np.array([.33,.30,.20])[None]*(.85+.25*LOS((len(V),1))); gz_=np.clip((V[:,1]-121.15)/.2,0,1)[:,None]*(LOS((len(V),1))>.35); K_=K_*(1-gz_*.8)+np.array([.33,.37,.16])*gz_*.8; gladkie(W3(V),np.array(T),'mech',np.zeros((len(V),2)),K_,'n')
# --- kawał korony wyrwał się nad ośmiokątem, spadł na strop szybu i go przebił ---
from siatka import UOK,USZ,UWA,UTA
okt=lambda c:c[1]<134.38 and c[0]<.03 and not((c[0]>-3.47 and c[0]<-.53 and 128.54<c[1]<131.46) and math.hypot(c[0]+2,c[1]-130)<1.46)
rant(UOK,lambda u,v,w:(u,v,22.6+w),0.,.75,am=.16,krok=.30,prety=.5,filtr=okt)
rant(USZ,lambda u,v,w:(u,128.6-w,v),0.,.3,am=.12,krok=.28,prety=.8,opad=1.6,filtr=lambda c:c[0]<.02)
# maszynownia: strop na 122,4 wybity, belka z wciągarką wisi na jednym końcu
UM=Polygon([(-3.45,26.2),(-3.30,25.4),(-3.52,24.9),(-3.28,24.35),(-3.42,23.95),(-2.85,23.72),(-2.3,23.84),(-1.7,23.66),(-1.1,23.80),(-.5,23.62),(.3,23.74),(.3,26.4),(-3.45,26.4)]); M_=box(-3.85,23.30,.0,25.75).difference(UM)
for g in zl(M_):
    for y,n in((122.3,[0,1,0]),(122.02,[0,-1,0])): V,T=troj(g); A=np.array([(a,y,b_) for a,b_ in V]); sciana(A,T,n,'s-beton',V/2.4,(.66,.64,.60),'z',ID)
rant(UM,lambda u,v,w:(u,122.3-w,v),0.,.28,am=.10,krok=.3,prety=.7,opad=1.5,filtr=lambda c:c[0]<-.03 and c[1]<25.75)
RD=(.40,.27,.20)
def belka(a,b_,h,k=RD):
    a,b_=np.array(a,float),np.array(b_,float); d=b_-a; s=np.cross(d,[0,1,0]); s/=np.linalg.norm(s); t=np.cross(s,d); t/=np.linalg.norm(t); w=h*.55
    for c0,c1,c2,c3 in((-w/2,w/2,h/2,h/2-.025),(-w/2,w/2,-h/2,-h/2+.025),(-.012,.012,-h/2,h/2)):
        V=np.array([p+s*i+t*j for p in(a,b_) for i in(c0,c1) for j in(c2,c3)]); m=V.mean(0)
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): q=V[list(f)]; sciana(q,np.array([[0,1,2],[0,2,3]]),q.mean(0)-m,'mebel',np.zeros((4,2)),np.array(k)*(.85+.3*LOS()),'n',ID)
belka((-3.95,122.45,23.52),(.05,122.45,23.52),.26)
for x,z,l in((-2.9,23.56,26.),(-1.1,23.58,14.)):      # liny nośne
    P_=[(x,122.3,z)]; 
    for i in range(6): P_.append((x+SZUMI(i*1.3,x)*.10,122.3-l*(i+1)/6,z+.05+abs(SZUMI(z,i*1.7))*.10))
    rura(krzywa(P_,2),.022,(.27,.23,.20),n=3,otw=(0,0),mat='pret')
