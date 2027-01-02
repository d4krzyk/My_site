# wykonywane w siatka2.py po `model`: DREWNO PO 50 LATACH. Zgniecione i spadłe meble są przełamane na drzazgi, stojące mają zgniłe, ułamane nogi i przechylają się na tej, która została.
from nakl import ear
RD=np.random.default_rng(1974); LD=RD.random; ILD=[0,0,0]
def drewno(fc): return np.abs(fc[:,3]-1)<.3
def czy_drewniany(q,fc):
    a=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1); return a[drewno(fc)].sum()>.34*a.sum()
def zab(P,e,f,am,zn):      # nierówna krawędź złamania: ta sama dla obu połówek, bo zależy tylko od miejsca w przekroju
    c=np.floor(np.c_[P@e,P@f]/.045); h=np.modf(np.abs(np.sin(c@[12.98,78.23]+zn)*43758.5))[0]; return am*(h*2-1)
def tnij_m(q,nn,fc,n,d,am,zn):      # zostaje część po stronie n·x<d; przekrój zamknięty jasnym, poszarpanym drewnem
    n=np.asarray(n,float); n=n/np.linalg.norm(n); e=np.cross(n,[0,1,0] if abs(n[1])<.8 else [1,0,0]); e/=np.linalg.norm(e); f=np.cross(n,e); s=q@n-d; w=(s<0).sum(1); Q=[q[w==3]]; NN=[nn[w==3]]; F=[fc[w==3]]; SEG=[]
    for i in np.where((w>0)&(w<3))[0]:
        t,si=q[i],s[i]; P=[]; C=[]
        for a in range(3):
            b=(a+1)%3
            if si[a]<0: P.append(t[a])
            if (si[a]<0)!=(si[b]<0): x=t[a]+(t[b]-t[a])*(si[a]/(si[a]-si[b])); P.append(x); C.append(len(P)-1)
        if len(C)!=2: continue
        a,b=C; 
        if (a+1)%len(P)!=b: a,b=b,a
        P=P[b:]+P[:b]; x1,x0=P[0],P[-1]; L=np.linalg.norm(x1-x0); k=max(1,min(8,int(round(L/.07)))); kr=x0+(x1-x0)*(np.arange(0,k+1)/k)[:,None]; kw=n-nn[i]*(n@nn[i]); lw=np.linalg.norm(kw); kr2=kr+(kw*zab(kr,e,f,am,zn)[:,None] if lw>.3 else 0); R=np.array(P[1:-1]); R=R if len(R) else np.array([(x0+x1)/2-n*.01]); SEG.append((x0,x1))
        R0=R[len(R)//2]; V=[*kr2]; T_=[(V[j],V[j+1],R[-1 if 0 else (len(R)-1 if j<k/2 else 0)]) for j in range(k)]
        if len(R)==2: T_.append((V[(k+1)//2],R[0],R[1]))
        T_=np.array(T_); m=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); ok=np.linalg.norm(m,axis=1)>1e-6; T_,m=T_[ok],m[ok]; z=(m@nn[i])<0; T_[z]=T_[z][:,::-1]
        Q.append(T_); NN.append(np.repeat(nn[i][None],len(T_),0)); F.append(np.repeat(fc[i][None],len(T_),0))
    if SEG:      # przekrój
        try:
            S2=[((round(float(a@e),3),round(float(a@f),3)),(round(float(b@e),3),round(float(b@f),3))) for a,b in SEG]; G=shapely.node(shapely.multilinestrings([np.array(x) for x in S2 if x[0]!=x[1]])); po=[p for p in shapely.get_parts(shapely.polygonize(list(shapely.get_parts(G)))) if p.area>2e-5]
            for p in po:
                if p.area>.06 or p.buffer(-.055).area>1e-4: continue      # puste w środku (szafka), nie lita deska
                V2=np.array(p.exterior.coords[:-1]); t=np.array(ear.triangulate_float64(V2,np.array([len(V2)]))).reshape(-1,3)
                if not len(t): continue
                V3=V2[:,:1]*e+V2[:,1:]*f+n*d; V3=V3+n*zab(V3,e,f,am,zn)[:,None]; T_=V3[t]; m=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); l=np.linalg.norm(m,axis=1); ok=l>1e-7; T_,m,l=T_[ok],m[ok],l[ok]; z=m@n<0; T_[z]=T_[z][:,::-1]; m[z]*=-1; Q.append(T_); NN.append(m/l[:,None]); F.append(np.repeat([[.50,.37,.22,1]],len(T_),0))
        except Exception as x: ILD[2]+=1
    return np.concatenate(Q),np.concatenate(NN),np.concatenate(F)
def obr(os_,a): os_=np.asarray(os_,float); os_=os_/np.linalg.norm(os_); K=np.array([[0,-os_[2],os_[1]],[os_[2],0,-os_[0]],[-os_[1],os_[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def zgnile_nogi(q,nn,fc):      # układ mebla (y w górę): ukośne cięcie u dołu i posadzenie na nowo; najwyżej lekki przechył, wysokie meble mniej
    lo,hi=q.min((0,1)),q.max((0,1)); w=hi-lo; kat=math.radians(3+6*LD())*(1 if LD()<.5 else -1); kat*=min(1,.75/w[1]); R=obr([.35*(LD()-.5),0,1],kat); n=-(R@[0,1,0]); dol=q.reshape(-1,3)[np.argmax(q.reshape(-1,3)@n)]; gl=(.01+.05*LD())*min(1,w[1])
    y0=(q.reshape(-1,3)@n).max()-gl-abs(math.tan(kat))*w[0]*.55; A=tnij_m(q,nn,fc,n,y0,.012,LD()*9)
    if len(A[0])<8: return q,nn,fc
    M=R.T; Q=A[0]@M.T; Q[...,1]-=Q[...,1].min()-lo[1]; ILD[0]+=1; return Q,A[1]@M.T,A[2]
def zlam(X,N_,fc,os_,zgiete=.5,prog=None):      # X w świecie (n,3,3): przełamanie w poprzek najdłuższego boku, środek się zapada; zwraca części
    c=(X.min((0,1))+X.max((0,1)))/2; os_=os_/np.linalg.norm(os_); s=(X.reshape(-1,3)@os_); d=s.min()+np.ptp(s)*(.38+.24*LD()); n=os_+(LD(3)-.5)*.5; n/=np.linalg.norm(n); d=d+(c@(n-os_)); zn=LD()*9; D=np.ptp(s); am=min(.07,.09*D); dol=X[...,1].min(); W=[]
    for zw in(1,-1):
        Q,M,F=tnij_m(X,N_,fc,n*zw,d*zw,am,zn)
        if len(Q)<4: continue
        h=np.cross([0,1,0],n*zw); h=h if np.linalg.norm(h)>.25 else np.cross(n,[1,0,.3]); a=zgiete*(.7+.6*LD()); R=obr(h,a)@obr([0,1,0],(LD()-.5)*.35); p=Q.reshape(-1,3); p0=p[np.argmin(p@(n*zw))]; Q=(Q-p0)@R.T+p0-n*zw*(.03+.07*LD()); Q[...,1]+=max(dol-Q[...,1].min(),0)+.004; W.append((Q,M@R.T,F))
    ILD[1]+=1; return W
def drzazgi(c,r,k,ile,y):      # połamane deski i listwy obok: zaostrzone z jednego końca
    W=[]
    for _ in range(ile):
        l,b,g=.18+.42*LD(),.035+.07*LD(),.014+.014*LD(); V=np.array([(-l,-g,-b),(-l,-g,b),(-l,g,b),(-l,g,-b),(l*.55,-g,-b),(l,-g,b*.5),(l,g,b*.5),(l*.55,g,-b)])*[.5,1,.5]; R=obr([0,1,0],LD()*6.3)@obr([0,0,1],(LD()-.5)*.7); V=V@R.T; V+=np.array([c[0]+(LD()-.5)*r,0,c[2]+(LD()-.5)*r]); V[:,1]+=y-V[:,1].min()+.006
        T_=V[[(0,1,2),(0,2,3),(4,6,5),(4,7,6),(0,5,1),(0,4,5),(3,2,6),(3,6,7),(1,5,6),(1,6,2),(0,3,7),(0,7,4)]]; m=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); m/=np.linalg.norm(m,axis=1)[:,None]+1e-12; z=((T_.mean(1)-V.mean(0))*m).sum(1)<0; m[z]*=-1; W.append((T_,m,np.repeat([np.r_[np.array(k)[:3]*(.7+.5*LD()),1]],12,0)))
    return W
def gniot(X,SC):      # jaka część mebla ma gruz tuż nad sobą albo w sobie
    p=X.reshape(-1,3); p=p[RD.choice(len(p),60)]; h=SC.run((p+[0,.01,0]).astype(np.float32),np.tile(np.float32([0,1,0]),(60,1)),output=1); return float(((h['primID']>=0)&(h['tfar']<.35)).mean())
