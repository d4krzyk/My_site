# CIENIÓWKA: osobna, mała, malowana mapa każdej rzeczy (drugi układ UV bez nakładania): przygaszone łączenia i zakamarki, jaśniejsze, nierówne pociągnięcia na krawędziach, ciemniejszy dół, chłodny cień i ciepłe światło
import numpy as np, xatlas
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter, distance_transform_edt
MNOZ=1.5   # wartość 1/1.5 w obrazie = bez zmian
_r=np.random.default_rng(4); _n=gaussian_filter(_r.standard_normal((512,512)),2.2,mode='wrap'); _n/=_n.std(); _m=gaussian_filter(_r.standard_normal((512,512)),9,mode='wrap'); _m/=_m.std(); _k=gaussian_filter(_r.standard_normal((512,512)),(1.2,14),mode='wrap'); _k/=_k.std()
def szum(T,p,s): q=(p/s*512).astype(int)%512; return (T[q[:,0],q[:,1]]+T[q[:,1],q[:,2]]+T[q[:,2],q[:,0]])/1.7
def _g(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def cienuj(S,wisi=False,R=None,promienie=28):   # S: siatki ze scal(); -> (obraz uint8 RGB, [uv2 dla każdej siatki, z powielonymi wierzchołkami], [mapa wierzchołków], [trójkąty])
    P=np.concatenate([m[2][:,:3] for m in S]); N=np.concatenate([m[2][:,3:6] for m in S]); of=np.cumsum([0]+[len(m[2]) for m in S]); T=np.concatenate([m[3]+of[i] for i,m in enumerate(S)]); gr=np.concatenate([[i]*len(m[3]) for i,m in enumerate(S)])
    a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; Fn=np.cross(b-a,c-a); ar=np.linalg.norm(Fn,axis=1)/2; Fn/=np.maximum(ar*2,1e-12)[:,None]; pole=ar.sum(); wym=np.ptp(P,axis=0)
    if R is None: R=128 if pole<.7 else 256 if pole<18 else 512 if pole<120 else 1024
    A=xatlas.Atlas(); A.add_mesh(P.astype(np.float32),T.astype(np.uint32)); po=xatlas.PackOptions(); po.resolution=R; po.padding=2; po.bilinear=True; po.bruteForce=True; po.rotate_charts=True; co=xatlas.ChartOptions(); co.max_cost=3.5; A.generate(co,po); vm,Tn,uv=A[0]
    if A.width!=R or A.height!=R or A.atlas_count>1:   # nie zmieściło się w jednym: mniejsza gęstość
        d=np.sqrt(R*R*.62/pole)
        for _ in range(14):
            A=xatlas.Atlas(); A.add_mesh(P.astype(np.float32),T.astype(np.uint32)); po.texels_per_unit=float(d); po.resolution=0; A.generate(co,po)
            if max(A.width,A.height)<=R: break
            d*=.9*min(1,R/max(A.width,A.height)*1.08)
        vm,Tn,uv=A[0]; uv=uv*[A.width/R,A.height/R]
    # rasteryzacja: który trójkąt i jaki punkt bryły wypada w każdym pikselu
    X=np.full((R,R),-1); DW=np.zeros((R,R),int); W=np.zeros((R,R,3)); Q=uv*R
    for i,t in enumerate(Tn):
        p,q,s=Q[t]; x0,y0=np.maximum(0,np.floor(np.minimum(np.minimum(p,q),s)-.6)).astype(int); x1,y1=np.minimum(R-1,np.ceil(np.maximum(np.maximum(p,q),s)+.6)).astype(int); d=(q[0]-p[0])*(s[1]-p[1])-(s[0]-p[0])*(q[1]-p[1])
        if abs(d)<1e-9 or x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); w1=((gx-p[0])*(s[1]-p[1])-(s[0]-p[0])*(gy-p[1]))/d; w2=((q[0]-p[0])*(gy-p[1])-(gx-p[0])*(q[1]-p[1]))/d; w0=1-w1-w2; e=-.7/max(1,np.sqrt(abs(d))); z=np.minimum(np.minimum(w0,w1),w2); DW[y0:y1+1,x0:x1+1]+=z>.06; ok=(z>=e)&((X[y0:y1+1,x0:x1+1]<0)|(z>=0)); X[y0:y1+1,x0:x1+1][ok]=i; W[y0:y1+1,x0:x1+1][ok]=np.stack([w0,w1,w2],-1)[ok]
    M=X>=0; t=T[X[M]] if len(Tn)==len(T) else vm[Tn[X[M]]]; w=np.clip(W[M],0,1); w/=w.sum(1,keepdims=True); p=(P[t]*w[...,None]).sum(1); n=(N[t]*w[...,None]).sum(1); n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]; fn=Fn[X[M]]
    # zasłonięcie
    sc=rs.EmbreeScene(); V3=np.stack([a,b,c],1)
    if not wisi: g=wym.max()*3+1; y=P[:,1].min()-.001; V3=np.concatenate([V3,[[[-g,y,-g],[g,y,g],[g,y,-g]],[[-g,y,-g],[-g,y,g],[g,y,g]]]])
    TriangleMesh(sc,V3.astype(np.float32)); zas=max(.08,min(.45,wym.max()*.35)); r=np.random.default_rng(1); ao=np.zeros(len(p)); o=(p+fn*max(.0012,wym.max()*.0008)).astype(np.float32); u=np.cross(fn,np.where(np.abs(fn[:,:1])<.8,[[1.,0,0]],[[0,1.,0]])); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(fn,u); f0=r.random(len(p))*6.283
    for i in range(promienie):
        s=(i+.5)/promienie; f=f0+i*2.39996; q=np.sqrt(s); d=(u*(q*np.cos(f))[:,None]+v*(q*np.sin(f))[:,None]+fn*np.sqrt(1-s)[...,None]).astype(np.float32); h=sc.run(o,d,dists=np.full(len(o),1e4,np.float32),query='DISTANCE'); ao+=1-np.clip(1-np.where(h>9e3,1e9,h)/zas,0,1)**.8
    ao/=promienie
    # krawędzie: wypukłe łapią światło, wklęsłe (łączenia) dostają cień
    _,iv=np.unique(np.round(P,5),axis=0,return_inverse=True); iv=iv.ravel(); E={}
    for i,q in enumerate(iv[T]):
        if ar[i]>1e-9:
            for k in range(3): E.setdefault((min(q[k],q[(k+1)%3]),max(q[k],q[(k+1)%3])),[]).append((i,T[i][k],T[i][(k+1)%3],T[i][(k+2)%3]))
    wy=[];wk=[]
    for L in E.values():
        if len(L)!=2: continue
        (i,x,y,_),(j,_,_,z)=L; cs=Fn[i]@Fn[j]
        if cs>.93: continue
        l=np.linalg.norm(P[x]-P[y]); k=max(2,int(l/.008)+1); pk=P[x]+np.linspace(0,1,k)[:,None]*(P[y]-P[x]); (wk if (P[z]-P[x])@Fn[i]>1e-6 else wy).append(np.c_[pk,np.full(k,min(1,(1-cs)*2.2))])
    gest=np.sqrt(pole/max(1,M.sum())); sz=np.clip(wym.max()*.011,.004,.014)+gest*.35; J=np.ones(len(p)); br1=szum(_m,p,.55); br2=szum(_n,p,.22)
    def odl(L):
        if not L: return np.full(len(p),9.),np.zeros(len(p))
        L=np.concatenate(L); D,I_=cKDTree(L[:,:3]).query(p,k=min(6,len(L)),distance_upper_bound=sz*5); D=D.reshape(len(p),-1); I_=I_.reshape(len(p),-1); q=L[np.minimum(I_,len(L)-1)]; h=np.abs(((q[...,:3]-p[:,None])*fn[:,None]).sum(-1)); D=np.where(np.isfinite(D)&(h<.35*np.minimum(D,9)+.002),D,np.inf); j=D.argmin(1); a_=np.arange(len(p)); d=D[a_,j]; ok=np.isfinite(d); return np.where(ok,d,9.),np.where(ok,q[a_,j,3],0)
    d,s=odl(wy); jas=np.exp(-(d/(sz*(1+.35*br2)).clip(sz*.4))**2)*s*np.clip(.62+.42*br1+.18*br2,0,1.15); d,s=odl(wk); cie=np.exp(-(d/(sz*1.7*(1+.25*br2)).clip(sz*.6))**1.4)*(.45+.55*s)*np.clip(.85+.2*br1,0,1.1)
    y=(p[:,1]-P[:,1].min())/max(wym[1],1e-6); J=(.36+.64*_g(ao,.02,.92))*(1+.05*n[:,1])*(.93+.09*_g(y,0,.8)); J*=1+.028*szum(_m,p,1.1)+.018*szum(_k,p,.9); J=J*(1-.34*cie)
    kol=np.stack([J**.93,J**1.07,J**.97],1); kol=kol*(1-.2*jas[:,None])+np.minimum(1.42,kol*1.0+.3)*np.array([1.03,1,.93])*(.2*jas[:,None]) ; kol*=(1+.17*jas)[:,None]
    I=np.zeros((R,R,3)); I[M]=kol; ix=distance_transform_edt(~M,return_distances=False,return_indices=True); I=I[ix[0],ix[1]]; B=gaussian_filter(I,(.45,.45,0)); I=B
    O=[];VM=[];TT=[]
    for g in range(len(S)): q=Tn[gr==g]; u_,i_=np.unique(q,return_inverse=True); VM.append(vm[u_]-of[g]); O.append(uv[u_]); TT.append(i_.reshape(-1,3))
    return (np.clip(I/MNOZ,0,1)*255+.5).astype('uint8')[::-1],O,VM,TT,{'R':R,'mm':round(gest*1000,1),'dwa':int((DW>1).sum()),'wyp':round(float(M.mean()),2)}
