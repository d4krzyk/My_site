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
        r=int((u+s+1e-5)//12.8); e=min(l,(r+1)*12.8-u,s+3.2); A=[]; U=[]
        for q,yy in((s,DNO),(e,DNO),(e,122.69),(s,122.69)):
            A.append((x0+dx*q+n_[0]*.012,yy,z0+dz*q+n_[1]*.012)); U.append(((u+q)/12.8-r,-(r%4+1-.02-(yy-DNO)/2.12*.96)/4))
        sciana(np.array(A,float),np.array([[0,1,2],[0,2,3]]),[n_[0],0,n_[1]],'b-sciana',np.array(U),(.95,.95,.95),'z',ID); s=e
    u+=l
for i in range(4): yy=(121.65,121.4,121.14,120.88)[i]; z_=(12.2,12.75,13.3,13.85)[i]+.013; A=np.array([(13,yy-.27,z_),(22,yy-.27,z_),(22,yy+.01,z_),(13,yy+.01,z_)],float); sciana(A,np.array([[0,1,2],[0,2,3]]),[0,0,1],'b-sciana',np.array([[0,-.20],[.7,-.20],[.7,-.16],[0,-.16]]),(.9,.9,.9),'z',ID)
plasko(13,40,12.2,24,LUSTRO,'b-woda',(1,1,1),3.)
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
