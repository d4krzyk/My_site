# KOLIZJE BRYŁ: luźne rzeczy wbite w siebie, w zbiorniki albo w strop. pary(B,KAW_) -> [(k,j,głębokość,udział)], j=-1-nr dla zbiorników
import numpy as np
from scipy.spatial import cKDTree
STAL=('z-rdza','z-stal')
def _tr(B,K_,pom=('pret','trawa','lisc','lodyga','mech','szyba')):
    t=[B[m][i][0].reshape(-1,3,3).astype(float) for m,i in K_ if m not in pom]; return np.concatenate(t) if t else np.zeros((0,3,3))
def _pr(t,R,ns):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1)+1e-12; j=R.choice(len(t),ns,p=l/l.sum()); u=R.random((ns,2)); z=u.sum(1)>1; u[z]=1-u[z]; p=t[j,0]+u[:,:1]*(t[j,1]-t[j,0])+u[:,1:]*(t[j,2]-t[j,0]); v=np.unique(np.round(t.reshape(-1,3),3),axis=0); return np.r_[p,v[R.permutation(len(v))[:80]]]
def _w(P,t,d):      # parzystość przecięć promienia d z siatką t
    a=t[:,0]; e1=t[:,1]-a; e2=t[:,2]-a; h=np.cross(d,e2); D=(e1*h).sum(1); ok=np.abs(D)>1e-10; a,e1,e2,h,D=a[ok],e1[ok],e2[ok],h[ok],D[ok]
    s=P[:,None]-a[None]; u=(s*h).sum(2)/D; q=np.cross(s,e1[None]); v=(q@d)/D; w=(q*e2[None]).sum(2)/D; return (((u>=0)&(v>=0)&(u+v<=1)&(w>1e-6)).sum(1)%2)==1
DK=[np.array(d,float)/np.linalg.norm(d) for d in((.31,.91,.27),(-.77,.42,.48),(.53,-.36,.77))]
def wnetrze(P,t): return sum(_w(P,t,d).astype(int) for d in DK)>=3
def glebokosc(P,t):      # jak daleko punkty w środku są od powierzchni t (gęste próbki)
    return np.sqrt(((P[:,None]-_g(t)[None])**2).sum(2)).min(1) if len(P) else np.zeros(0)
def _g(t): R=np.random.default_rng(1); return _pr(t,R,900)
def pary(B,KAW_,min_w=.25,min_gl=.03,zb=()):
    R=np.random.default_rng(3); T=[_tr(B,K_) for K_ in KAW_]+[z for z in zb]; n0=len(KAW_); lo=np.array([t.min((0,1)) if len(t) else [9e9]*3 for t in T]); hi=np.array([t.max((0,1)) if len(t) else [-9e9]*3 for t in T]); ro=(hi-lo).max(1); ok=ro>min_w
    o=np.argsort(lo[:,0]); o=o[ok[o]]; W=[]
    P={}
    def pk(k):
        if k not in P: P[k]=_pr(T[k],R,160)
        return P[k]
    for a,k in enumerate(o):
        for j in o[a+1:]:
            if lo[j,0]>hi[k,0]-min_gl: break
            if (lo[j]>hi[k]-min_gl).any() or (lo[k]>hi[j]-min_gl).any() or (k>=n0 and j>=n0): continue
            gl=0; ud=0
            for x,y in((k,j),(j,k)):
                p=pk(x); m=((p>lo[y]+.01)&(p<hi[y]-.01)).all(1)
                if not m.any() or len(T[y])>2500: continue
                q=p[m]; s=wnetrze(q,T[y])
                if s.any(): d=glebokosc(q[s],T[y]); gl=max(gl,float(d.max())); ud=max(ud,float((d>.01).sum())/len(p))
            if gl>min_gl: W.append((int(k),int(j),gl,ud))
    return W
