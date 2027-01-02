# wykrywa powierzchnie dwóch RÓŻNYCH części leżące prawie w tej samej płaszczyźnie i patrzące w tę samą stronę (mrugają i przebijają się)
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import tessellate_polygon
_K=[Vector((x,y,z)).normalized() for x in (-1,0,1) for y in (-.35,.3,1) for z in (-1,0,1) if x or z or y>.9]
def widac(B,p,nv): # czy choć jeden promień z tego miejsca wychodzi na zewnątrz
    for d in _K:
        if d.dot(nv)>.12 and B.ray_cast(p+nv*.0045,d)[0] is None: return True
    return False
def nakladki(cz,odl=.0022,min_cm2=5):   # cz: lista części z czesci(); zwraca [(cm2,i,j,(x,y,z))]
    V=[];T=[];C=[]
    for i,(P,F,m,*_) in enumerate(cz):
        o=len(V); V+=[tuple(map(float,p)) for p in P]
        for f in F:
            for t in ([(0,1,2)] if len(f)==3 else tessellate_polygon([[Vector(V[o+v]) for v in f]])):
                q=[np.array(V[o+f[k]]) for k in t]; nw=sum((np.cross(np.array(V[o+f[a]])-V[o+f[0]],np.array(V[o+f[(a+1)%len(f)]])-V[o+f[0]]) for a in range(len(f))),np.zeros(3)); t=t if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),nw)>=0 else t[::-1]; T.append(tuple(o+f[k] for k in t)); C.append(i)
    A=np.array(V); T_=np.array(T); a,b,c=A[T_[:,0]],A[T_[:,1]],A[T_[:,2]]; N=np.cross(b-a,c-a); S=np.linalg.norm(N,axis=1)/2; ok=S>2e-6; N=N/np.maximum(2*S,1e-12)[:,None]
    ix=np.where(ok)[0]; B=BVHTree.FromPolygons(V,[T[i] for i in ix],epsilon=0); W={}
    for q in ix:
        s=S[q]; n=min(60,max(1,int(s/.0004))); k=int(np.ceil(np.sqrt(n))); p0,nn=a[q],N[q]; nv=Vector(nn); da=s/(k*k)
        for i in range(k):
            for j in range(k):
                u,v=(i+.37)/k,(j+.43)/k
                if u+v>1: u,v=1-u,1-v
                p=Vector(p0+u*(b[q]-p0)+v*(c[q]-p0))
                for loc,m,r,d in B.find_nearest_range(p,odl):
                    r=ix[r]
                    e=loc-p
                    if (e-nv*e.dot(nv)).length>.0004 or C[r]<=C[q] or np.dot(N[r],nn)<.985: continue
                    if not widac(B,p,nv): break   # schowane
                    x=W.setdefault((C[q],C[r]),[0,p]); x[0]+=da*1e4; break
    return sorted([(round(s,1),i,j,tuple(round(t,2) for t in p)) for (i,j),(s,p) in W.items() if s>=min_cm2],reverse=True)
if __name__=='__main__':   # python nakladki.py A2 [id…]  bez renderu; indeks części = kolejność budowania
    import sys,time; f=sys.argv[1]; I=sys.argv[2:]; sys.argv=['x']; import importlib; importlib.import_module(f); from baza2 import MEBLE,czesci; t=time.time(); z=0
    for n in list(MEBLE):
        if (I and n not in I) or (not I and MEBLE[n].__module__ not in (f,'__main__')): continue
        cz=czesci(MEBLE[n]); r=nakladki(cz)
        if r: z+=1; print(n,'; '.join(f'{s} cm² części {i}/{j} ({cz[i][2]}/{cz[j][2]}) przy {p}' for s,i,j,p in r[:4]),f'… razem {len(r)}' if len(r)>4 else '')
    print('modeli z nakładkami:',z,'czas',round(time.time()-t))
