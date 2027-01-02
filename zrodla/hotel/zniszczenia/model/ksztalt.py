# wspólne kształty ruiny (wykonywane w siatka2.py): cięcie gotowych trójkątów, przełomy, rury, pogięta blacha, mech
SZUMI=lambda x,y,s=0.:math.sin(x*1.9+1.7*math.sin(y*1.3+s)+s)*math.sin(y*2.3+1.5*math.sin(x*1.1+2*s))
def nier(c,rx,rz,n=15,s=1.,am=.26):      # nieregularny obrys dziury: kanciasty, każda inna
    O=[]
    for i in range(n): a=i/n*6.2832+.16*math.sin(i*2.7+s*5); k=1+am*SZUMI(math.cos(a)*2.3+s*3,math.sin(a)*2.1+s*7,s)+.10*math.sin(i*4.1+s*11); O.append((c[0]+math.cos(a)*rx*k,c[1]+math.sin(a)*rz*k))
    return Polygon(O).buffer(0)
def wytnij(q,AT,rzut,U,co=None):      # q: n x 3 x 3; AT: atrybuty n x 3 x c; rzut: punkt 3D -> (u,v); bez wnętrza U
    shapely.prepare(U); nq=[]; na=[[] for _ in AT]; b=U.bounds
    for i,T in enumerate(q):
        uv=rzut(T); ok=True
        if (co is None or co(T)) and not(uv[:,0].max()<b[0] or uv[:,0].min()>b[2] or uv[:,1].max()<b[1] or uv[:,1].min()>b[3]):
            a1,a2=uv[1]-uv[0],uv[2]-uv[0]; M=a1[0]*a2[1]-a1[1]*a2[0]
            if abs(M)<1e-6: ok=not U.contains(Point(uv.mean(0)))
            else:
                p=Polygon(uv)
                if U.intersects(p):
                    ok=False; R=p.difference(U); L_=np.linalg.inv(np.c_[uv,np.ones(3)])
                    for g in zl(R,1e-4):
                        v,t=troj(g); l=np.c_[v,np.ones(len(v))]@L_; P3=l@T; n0=np.cross(T[1]-T[0],T[2]-T[0])
                        for c in t:
                            if np.cross(P3[c[1]]-P3[c[0]],P3[c[2]]-P3[c[0]])@n0<0: c=c[::-1]
                            nq.append(P3[c]); [na[k].append((l@x[i])[c]) for k,x in enumerate(AT)]
        if ok: nq.append(T); [na[k].append(x[i]) for k,x in enumerate(AT)]
    return np.array(nq).reshape(-1,3,3),[np.array(x).reshape(len(nq),3,-1) for x in na]
def rant(U,pk,g0,g1,am=.10,krok=.35,prety=.35,filtr=lambda c:True,k=(.78,.76,.72),opad=.5):      # przełom płyty na brzegu dziury; pk(u,v,w) -> punkt hotelu
    for g in zl(U):
        R=gesto(np.array(g.exterior.coords)[:-1],krok); R=R if g.exterior.is_ccw else R[::-1]; n=len(R); d=np.roll(R,-1,0)-np.roll(R,1,0); nn=np.c_[-d[:,1],d[:,0]]/(np.hypot(*d.T)[:,None]+1e-9); S_=R+nn*(am*(.3+LOS(n)))[:,None]; gm=g0+(g1-g0)*(.35+.3*LOS(n)); G1=R+nn*(am*.5*(LOS(n)-.6))[:,None]
        for i in range(n):
            j=(i+1)%n; c=(R[i]+R[j])/2
            if not filtr(c): continue
            V=np.array([pk(*R[i],g0),pk(*R[j],g0),pk(*S_[j],gm[j]),pk(*S_[i],gm[i]),pk(*G1[j],g1),pk(*G1[i],g1)]); s=R[i].sum(),R[j].sum(); m=(nn[i]+nn[j])/2
            sciana(V,np.array([[0,1,2],[0,2,3],[3,2,4],[3,4,5]]),np.array(pk(*(c+m),0))-np.array(pk(*c,0)),'przelom',np.array([[s[0],g0],[s[1],g0],[s[1],gm[j]],[s[0],gm[i]],[s[1],g1],[s[0],g1]])*.9,np.array(k)*(.84+.24*LOS()),'z',ID)
            if LOS()<prety: pret(pk(*c,g0+(g1-g0)*(.3+.5*LOS())),np.array(pk(*(c+m),0))-np.array(pk(*c,0)),.25+rng.exponential(.35),opad*(.3+LOS()*1.2),r=.016)
def gladkie(V,T,mat,U,K,gr):      # siatka w świecie, miękkie cieniowanie
    V=np.asarray(V,float); T=np.asarray(T); q=V[T]; nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); N=np.zeros_like(V); [np.add.at(N,T[:,i],nn) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; ok=np.linalg.norm(nn,axis=1)>1e-8; T=T[ok]; K=np.asarray(K,float); dodaj(mat,V[T].reshape(-1,3),N[T].reshape(-1,3),np.asarray(U,float)[T].reshape(-1,2),K if K.ndim==1 else K[T].reshape(-1,3),gr)
def rura(P_,r,k,n=7,otw=(1,1),mat='mebel'):      # rura po punktach (układ hotelu), końce rozerwane: postrzępiony, rozgięty brzeg i ciemny środek
    P_=W3(np.array(P_,float)); m=len(P_); d=np.gradient(P_,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; a=np.cross(d[0],[.31,.9,.2]); a/=np.linalg.norm(a); V=[];K=[]
    for i in range(m):
        a=a-d[i]*(a@d[i]); a/=np.linalg.norm(a); b=np.cross(d[i],a); kon=(i==0 and otw[0]) or (i==m-1 and otw[1])
        for j in range(n): t=j/n*6.2832; rr=r*((1.25+.25*LOS()) if kon else 1); V.append(P_[i]+(a*math.cos(t)+b*math.sin(t))*rr+(d[i]*(LOS()-.3)*r*1.5*(1 if i else -1) if kon else 0)); K.append(np.array(k)*(.55 if kon else .82+.3*LOS()))
    T=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,i*n+j,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(m-1) for j in range(n)]; gladkie(V,np.array(T).reshape(-1,3),mat,np.zeros((len(V),2)),K,'n')
    for e,i in((otw[0],0),(otw[1],m-1)):
        if e: c=len(V); gladkie(V[i*n:i*n+n]+[P_[i]-d[i]*(r*1.2*(1 if i else -1))],[[j,(j+1)%n,n] for j in range(n)],mat,np.zeros((n+1,2)),(.05,.045,.04),'n')
def krzywa(P_,n=5):      # punkty -> gładka krzywa (Catmull-Rom)
    P_=np.array(P_,float); Q=np.r_[[2*P_[0]-P_[1]],P_,[2*P_[-1]-P_[-2]]]; O=[]
    for i in range(1,len(Q)-2):
        for t in np.arange(n)/n: a,b,c,d=Q[i-1:i+3]; O.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(O+[P_[-1]])
def blacha(o,eu,ev,nu,nv,am,k,mat='mebel',gr='n',uv=(1,1),brzeg=.0,s=0.):      # pogięty arkusz: o + u*eu + v*ev, zagięcia w poprzek; układ hotelu
    o,eu,ev=[np.array(a,float) for a in(o,eu,ev)]; n=np.cross(eu,ev); n/=np.linalg.norm(n); G=[];U=[]
    for i in range(nu+1):
        for j in range(nv+1): u,v=i/nu,j/nv; b=brzeg*(LOS()-.5) if i in(0,nu) or j in(0,nv) else 0; h=am*(SZUMI(u*3.1+s,v*2.7-s,s*1.7)+.6*(LOS()-.5)); G.append(o+eu*(u+b*.5)+ev*(v+b*.5)+n*h); U.append((u*uv[0],v*uv[1]))
    G=np.array(G); I=lambda i,j:i*(nv+1)+j; T=[]
    for i in range(nu):
        for j in range(nv): a,b,c,d=I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1); T+=[[a,b,c],[a,c,d]] if (i+j)%2 else [[a,b,d],[b,c,d]]
    sciana(G,np.array(T),n,mat,np.array(U),k,gr,ID); sciana(G-n*.012,np.array(T),-n,mat,np.array(U),np.array(k)*.62,gr,ID)
MECHY=np.array([[.300,.335,.135],[.355,.385,.155],[.415,.430,.180],[.255,.290,.120],[.465,.445,.205]])
def podusz(x,y,z,r,h,k=None,sp=1.,n=9,na=None):      # poduszka mchu albo nanos ziemi: nieregularny, miękki kopczyk na podłodze
    f=LOS()*6; k=MECHY[rng.integers(5)] if k is None else np.array(k); V=[(x,y+h,z)]; K=[k*1.10]
    for t,hh in((.42,.86),(.78,.45),(1.,-.02)):
        for i in range(n): a=i/n*6.2832+f; q=r*t*(1+.34*math.sin(a*2+f*3)+.22*math.sin(a*3+f*7)); X,Z=x+math.cos(a)*q,z+math.sin(a)*q*sp; V.append((X,(na(X,Z) if na else y)+h*hh*(.7+.6*LOS() if hh>0 else 1),Z)); K.append(k*(.72+.36*LOS()))
    T=[[0,1+i,1+(i+1)%n] for i in range(n)]+[t for l in(0,1) for i in range(n) for t in([1+l*n+i,1+l*n+n+i,1+l*n+n+(i+1)%n],[1+l*n+i,1+l*n+n+(i+1)%n,1+l*n+(i+1)%n])]; V=W3(np.array(V,float)); T=np.array(T); q=V[T]; nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); T[nn[:,1]<0]=T[nn[:,1]<0][:,::-1]; gladkie(V,T,'mech',np.zeros((len(V),2)),np.array(K),'n')
