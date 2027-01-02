# wykonywane w siatka2.py na końcu: każda luźna rzecz musi na czymś leżeć. Szukam, co jest pod nią, i opuszczam, aż dotknie; potem od nowa, bo to, co leżało na niej, też opada.
from embreex import rtcore_scene as rs_
from embreex.mesh_construction import TriangleMesh as TM_
def osiadz(KAW_,rund=7,prog=.035):
    SP=[(m,i) for m in B for i in range(len(B[m])) if m not in('pret','trawa','lisc','lodyga','mech','szyba')]; wl={}
    for k,K_ in enumerate(KAW_):
        for e in K_: wl[e]=k
    R=np.random.default_rng(8); BR={}; ile=0; suma=0.; osob=set()
    for k,K_ in enumerate(KAW_):
        t=[B[m][i][0].reshape(-1,3,3).astype(float) for m,i in K_ if m!='pret']
        if not t: continue
        t=np.concatenate(t); n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1); ns=160 if len(t)>12 else 30; j=R.choice(len(t),ns,p=l/l.sum()); u=R.random((ns,2)); z=u.sum(1)>1; u[z]=1-u[z]; p=t[j,0]+u[:,:1]*(t[j,1]-t[j,0])+u[:,1:]*(t[j,2]-t[j,0]); v=t.reshape(-1,3); BR[k]=np.r_[p,v[np.argsort(v[:,1])[:6]]]
    KT=list(BR); Pk=np.concatenate([BR[k] for k in KT]); Ik=np.repeat(KT,[len(BR[k]) for k in KT]); ob=np.zeros(len(KAW_))
    for ru in range(rund):
        T=np.concatenate([B[m][i][0].reshape(-1,3,3) for m,i in SP]); wr=np.repeat([wl.get(e,-1) for e in SP],[len(B[m][i][0])//3 for m,i in SP]); SC=rs_.EmbreeScene(); TM_(SC,T.astype(np.float32))
        d=np.full(len(Pk),0.); g=np.full(len(Pk),99.); zy=np.arange(len(Pk))
        for _ in range(6):      # w dół, pomijając własne ścianki
            if not len(zy): break
            o=Pk[zy]-[0,1,0]*d[zy][:,None]; h=SC.run(o.astype(np.float32),np.tile(np.float32([0,-1,0]),(len(zy),1)),output=1); pr=h['primID']; tr_f=pr>=0; wla=tr_f&(wr[pr.clip(0)]==Ik[zy]); do=tr_f&~wla; g[zy[do]]=d[zy[do]]+h['tfar'][do]; d[zy[wla]]+=h['tfar'][wla]+.002; zy=zy[wla]
        g=np.minimum(g,np.where(Pk[:,1]>-.62,Pk[:,1]+.60,99.)); m=np.full(len(KAW_),99.); np.minimum.at(m,Ik,g); m[m>90]=0; r=0
        for k in KT:
            if m[k]<prog: continue
            s=m[k]-.012; r+=1; suma+=s; osob.add(k); ob[k]+=s
            for mm,i in KAW_[k]: B[mm][i][0][:,1]-=s
            Pk[Ik==k,1]-=s
        print('osiadanie, runda',ru,'opadło',r,'najdalej',round(float(m.max()),2))
        if not r: break
    return osob,ob
KAW_=[K_ for K_ in KAW_ if K_ and min(B[m][i][0][:,1].min() for m,i in K_)>-1.3]; osob_,ob_=osiadz(KAW_); print('luźnych rzeczy',len(KAW_),'opadło',len(osob_),'najwięcej',round(float(ob_.max()),2),'m')
