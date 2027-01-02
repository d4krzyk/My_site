# bez podwójnych powierzchni: gdy dwa trójkąty leżą w tej samej płaszczyźnie (do 3 cm) i patrzą w tę samą stronę, zostaje ten z przodu, a z drugiego znika zakryta część
import numpy as np,shapely,mapbox_earcut as ear
from shapely.ops import unary_union
def pary(T,N,A,tol,ile,ziarno=3,tylko=None):
    """pary (zakryty, zakrywający) znalezione promieniami; T w metrach"""
    from embreex import rtcore_scene as rs
    from embreex.mesh_construction import TriangleMesh
    S=rs.EmbreeScene(); TriangleMesh(S,T.astype(np.float32)); r=np.random.default_rng(ziarno); O=set()
    n=np.clip((A*ile).astype(int),6,400); i=np.repeat(np.arange(len(T)),n); i=i if tylko is None else i[tylko[i]]
    for cz in np.array_split(i,max(1,len(i)//2000000)):
        u=r.random((len(cz),2)); m=u.sum(1)>1; u[m]=1-u[m]; u=.03+u*.94; q=T[cz]; P=q[:,0]+u[:,:1]*(q[:,1]-q[:,0])*.98+u[:,1:]*(q[:,2]-q[:,0])*.98
        # start tuż za ścianą, żeby złapać też powierzchnie w tym samym miejscu; własny trójkąt i przeciwne zwroty pomijam kolejnymi krokami
        o=P-N[cz]*.0006; d=np.zeros(len(cz)); zyw=np.ones(len(cz),bool)
        for _ in range(4):
            k=np.flatnonzero(zyw)
            if not len(k): break
            h=S.run((o[k]+N[cz[k]]*d[k][:,None]).astype(np.float32),N[cz[k]].astype(np.float32),output=1); p=h['primID']; t=d[k]+h['tfar']; ok=(p>=0)&(t<tol+.0006); zyw[k[~ok]]=False; k=k[ok]; p=p[ok]; t=t[ok]; do=(p!=cz[k])&((N[cz[k]]*N[p]).sum(1)>.995)
            for a,b in zip(cz[k[do]],p[do]): O.add((int(a),int(b)))
            d[k]=t+.0003
    return O
def czysc(OUT,stale=(),tol=.03,pomin=('pret','trawa','mech','lisc','lodyga','szyba'),rowny=('mebel','z-stal','z-rdza')):
    """OUT: materiał -> v,n,u,k,g (po 3 na trójkąt). stale: trójkąty elewacji, których nie ruszam, ale które zakrywają"""
    for runda in range(4):
        M=[m for m in OUT if m not in pomin]; T=np.concatenate([OUT[m]['v'].reshape(-1,3,3).astype(float) for m in M]+([stale] if len(stale) else [])); mt=np.concatenate([np.full(len(OUT[m]['v'])//3,i) for i,m in enumerate(M)]+([np.full(len(stale),-1)] if len(stale) else [])); lok=np.concatenate([np.arange(len(OUT[m]['v'])//3) for m in M]+([np.arange(len(stale))] if len(stale) else []))
        N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); l=np.linalg.norm(N,axis=1); A=l/2; N/=l[:,None]+1e-12; dobre=A>2e-5
        meb=np.array([m in rowny for m in M]+[False])[mt]; PA=pary(T,N,A,tol,14 if runda else 9,3+runda,dobre&(mt>=0)); K={}
        for a,b in PA:
            if not dobre[b]: continue
            g=((T[b].mean(0)-T[a].mean(0))@N[a]); 
            if meb[b] and not meb[a]: continue       # mebel przy ścianie to nie podwójna ściana
            if g<.0008 and mt[b]>=0 and (b,a) in PA and not(meb[a] and not meb[b]) and (A[a],a)>(A[b],b): continue      # równe miejsce: znika mniejszy
            K.setdefault(a,[]).append(b)
        ile=0; uby=0.; nowe={m:[] for m in M}; zn={m:np.ones(len(OUT[m]['v'])//3,bool) for m in M}
        for a,Bs in K.items():
            t=T[a]; n=N[a]; e=t[1]-t[0]; e/=np.linalg.norm(e); f=np.cross(n,e); uv=np.c_[(t-t[0])@e,(t-t[0])@f]; p=shapely.Polygon(uv); Z=[]
            for b in Bs: q=shapely.Polygon(np.c_[(T[b]-t[0])@e,(T[b]-t[0])@f]); q.is_valid and Z.append(q.buffer(.002,join_style=2))
            z=p.intersection(unary_union(Z)); 
            if z.area<max(2e-4,.004*p.area) : continue
            m=M[mt[a]]; zb=p.difference(z); ile+=1; uby+=z.area
            if meb[a]:
                if zb.area>.35*p.area: continue      # sprzętów nie tnę, usuwam tylko zakryte ścianki
                zb=shapely.Polygon()
            zn[m][lok[a]]=False; L=np.linalg.inv(np.c_[uv,np.ones(3)])
            for g in (zb.geoms if hasattr(zb,'geoms') else [zb]):
                if g.geom_type!='Polygon' or g.area<6e-5 or g.buffer(-.0015).is_empty: continue
                g=g.simplify(.0008); R=[np.array(g.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in g.interiors]; V=np.concatenate(R); tr=ear.triangulate_float64(V,np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3); w=np.c_[V,np.ones(len(V))]@L
                for c in tr:
                    x=V[c]; s=(x[1,0]-x[0,0])*(x[2,1]-x[0,1])-(x[1,1]-x[0,1])*(x[2,0]-x[0,0])
                    if abs(s)<2e-5: continue
                    nowe[m].append((lok[a],w[c if s>0 else c[::-1]]))
        for m in M:
            if zn[m].all(): continue
            o=OUT[m]; ma=np.repeat(zn[m],3); d={k:[o[k][ma]] for k in o}
            if nowe[m]:
                i=np.array([x[0] for x in nowe[m]]); w=np.array([x[1] for x in nowe[m]])
                for k in o:
                    s=o[k].reshape(len(zn[m]),3,-1)[i]; q=np.einsum('abc,acd->abd',w,s.astype(float)).reshape(-1,s.shape[2]) if k!='g' else np.repeat(s[:,0,0],3); d[k].append(q.astype(o[k].dtype).reshape((-1,)+o[k].shape[1:]))
            OUT[m]={k:np.concatenate(v) for k,v in d.items()}
        print('nakładki, runda',runda,'par',len(PA),'pocięte',ile,'m2',round(uby,1),'trójkątów',sum(len(o['v'])//3 for o in OUT.values()),flush=True)
        if ile<30: break
    return OUT

def rozsun(OUT,E,prog=.012,o=.028):
    """nasze ścianki tuż (do 12 mm) przed albo za taką samą ścianką elewacji migotałyby z daleka: odsuwam je o 3 cm w tę samą stronę"""
    from embreex import rtcore_scene as rs
    from embreex.mesh_construction import TriangleMesh
    S=rs.EmbreeScene(); TriangleMesh(S,E.astype(np.float32)); n_=np.cross(E[:,1]-E[:,0],E[:,2]-E[:,0]); n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-12; il=0
    for m,d in OUT.items():
        if m in('pret','trawa','lisc','lodyga','mech','szyba'): continue
        T=d['v'].reshape(-1,3,3); n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]).astype(float); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; p=np.zeros(len(T))
        for b in((1/3,)*3,(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)):
            P=np.einsum('i,nij->nj',np.array(b),T.astype(float))
            for s in(1,-1): h=S.run((P-s*n*.0005).astype(np.float32),(n*s).astype(np.float32),output=1); k=(h['primID']>=0)&(h['tfar']<prog)&((n*n_[h['primID'].clip(0)]).sum(1)>.99); p[k]=-s
        k=p!=0; T=T+(n*(p*o)[:,None])[:,None].astype(T.dtype); d['v']=T.reshape(-1,3); il+=k.sum()
    print('odsunięte od elewacji',il)
