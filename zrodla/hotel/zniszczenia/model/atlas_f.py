# WSPÓLNE DLA ATLASU: karty z płaskich kawałków, pakowanie, promienie
import numpy as np,shapely,math
from shapely.geometry import box
def baza(n):
    eu=np.stack([n[:,2],np.zeros(len(n)),-n[:,0]],1); l=np.linalg.norm(eu,axis=1); pl=l<.5; eu[pl]=[1,0,0]; l[pl]=1; eu/=l[:,None]; eu[pl]-=n[pl]*n[pl][:,:1]; eu/=np.linalg.norm(eu,axis=1)[:,None]; ev=np.cross(n,eu); return eu,ev
def karty(Q,N,minp=0.,dot=.02):
    """Q: n x 3 x 3 (świat), N: n x 3. Zwraca listę kart: indeksy trójkątów, układ i prostokąt"""
    n=np.round(N,2); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; eu,ev=baza(n); d=np.round((Q.mean(1)*n).sum(1),2); kl=np.c_[np.round(n,2),np.round(d/.02)*.02]; _,g=np.unique(kl,axis=0,return_inverse=True); g=g.ravel(); por=np.argsort(g,kind='stable'); gr=np.split(por,np.flatnonzero(np.diff(g[por]))+1); K=[]
    for I in gr:
        e,f,nn=eu[I[0]],ev[I[0]],n[I[0]]; u=Q[I]@e; v=Q[I]@f; x0,x1,y0,y1=u.min(1),u.max(1),v.min(1),v.max(1)
        if len(I)==1: C=[I]; 
        else:
            T=shapely.polygons(np.stack([u,v],2)); tr=shapely.STRtree(T); a,b=tr.query(T,predicate='dwithin',distance=dot); par=np.arange(len(I))
            import scipy.sparse as sp,scipy.sparse.csgraph as cg
            _,lab=cg.connected_components(sp.coo_matrix((np.ones(len(a)),(a,b)),shape=(len(I),len(I)))); C=[np.flatnonzero(lab==i) for i in range(lab.max()+1)]; C=[c for c in C]
            C=[I[c] for c in C]
        for c in C:
            u=Q[c]@e; v=Q[c]@f; pole_=.5*np.abs((u[:,1]-u[:,0])*(v[:,2]-v[:,0])-(u[:,2]-u[:,0])*(v[:,1]-v[:,0])).sum()
            if pole_<minp: continue
            K.append(dict(i=c,e=e,f=f,n=nn,d=(Q[c].reshape(-1,3)@nn).mean(),r=(u.min(),v.min(),u.max(),v.max()),a=pole_))
    return K
def pakuj(K,W,pad=2):
    """półki; K[i]['g'] = pikseli na metr; dopisuje x, y, w, h (z ramką)"""
    for k in K: a=k['r']; k['w']=int(math.ceil((a[2]-a[0])*k['g']))+1+2*pad; k['h']=int(math.ceil((a[3]-a[1])*k['g']))+1+2*pad
    x=y=hh=0
    for k in sorted(K,key=lambda k:-k['h']):
        if x+k['w']>W: y+=hh; x=0; hh=0
        k['x'],k['y']=x,y; x+=k['w']; hh=max(hh,k['h'])
    return y+hh
def uv_(k,Q,pad=2): return (Q@k['e']-k['r'][0])*k['g']+k['x']+pad+.5,(Q@k['f']-k['r'][1])*k['g']+k['y']+pad+.5
def siatka_(k,st,pad=2):
    """środki pikseli karty co st pikseli, punkty w świecie"""
    X=(np.arange(0,k['w'],st)+(st-1)/2-pad)/k['g']+k['r'][0]; Y=(np.arange(0,k['h'],st)+(st-1)/2-pad)/k['g']+k['r'][1]; U,V=np.meshgrid(X,Y); return U,V,U[...,None]*k['e']+V[...,None]*k['f']+k['d']*k['n']
# --- światło nieba: chmury, jaśniej od strony słońca; odbicie z pierwszego przebiegu ---
SL=np.array([-.35,.75,.60]); SL/=np.linalg.norm(SL)
def kierunki(n):
    i=np.arange(n)+.5; r=np.sqrt(i/n); a=i*2.399963; return np.c_[r*np.cos(a),r*np.sin(a),np.sqrt(1-r*r)]      # cosinusowo
def niebo(D): return np.where(D[:,1]>-.04,.50+.50*D[:,1].clip(0),.0)+1.5*(D@SL).clip(0)**7
class Swiatlo:
    def __init__(s,T):
        from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
        s.S=rs.EmbreeScene(); s.M=TriangleMesh(s.S,T.astype(np.float32)); s.odb=None
    def licz(s,P,N,n=64,alb=.55,ziarno=0):
        t,b=baza(N); L=kierunki(n); R=np.zeros(len(P)); rng=np.random.default_rng(ziarno)
        for a in range(0,len(P),60000):
            p=P[a:a+60000]; m=len(p); f=rng.random(m)*6.2832; c,s_=np.cos(f)[:,None],np.sin(f)[:,None]; lx=L[:,0]*c-L[:,1]*s_; ly=L[:,0]*s_+L[:,1]*c; D=(lx[...,None]*t[a:a+m,None]+ly[...,None]*b[a:a+m,None]+L[None,:,2:3]*N[a:a+m,None]).reshape(-1,3); O=np.repeat(p+N[a:a+m]*.025,n,0); h=s.S.run(O.astype(np.float32),D.astype(np.float32),query='INTERSECT'); w=np.where(h<0,niebo(D),0 if s.odb is None else s.odb[h]*alb); R[a:a+m]=w.reshape(m,n).mean(1)
        return R
