# KONTROLA: każdy osobny kawałek geometrii łączy się (dotyka, przecina) z budynkiem albo ziemią; python wisi.py [plik] -> wisi.json
import pickle,json,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
def elew():
    from siatka import glb,acc
    E=[]
    for f in('elewacja','dach'):
        j,b=glb(f'wyn/hotel-{f}.bin')
        for m in j['meshes']:
            for p in m['primitives']: E.append(acc(j,b,p['attributes']['POSITION']).astype(float)[acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3)])
    return np.concatenate(E)
def bryly(T,g=.004):
    _,ix=np.unique(np.round(T.reshape(-1,3)/g).astype(np.int64),axis=0,return_inverse=True); t=ix.ravel().reshape(-1,3); n=t.max()+1
    k=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(n,n)),directed=False)[1]; return k[t[:,0]]
def promienie(SC,o,d,l,ja,kom,ile=4):      # pary (ja, inny) trafione na odcinku l
    P=[]; o=o.copy(); l=l.copy(); zy=np.arange(len(o))
    for _ in range(ile):
        if not len(zy): break
        h=SC.run(o[zy].astype(np.float32),d[zy].astype(np.float32),output=1); pr=h['primID']; ok=(pr>=0)&(h['tfar']<=l[zy]); i=zy[ok]; c=kom[pr[ok]]; z=c!=ja[i]; P.append(np.c_[ja[i][z],c[z]]); w=i[~z]; tf=h['tfar'][ok][~z]+.0015; o[w]+=d[w]*tf[:,None]; l[w]-=tf; zy=w[l[w]>0]
    return np.concatenate(P) if P else np.zeros((0,2),int)
def analiza(T,nE,tol=.07,bud=None):      # T: wszystkie trójkąty, pierwsze nE to elewacja
    k=bryly(T); K=k.max()+1; SC=rs.EmbreeScene(); TriangleMesh(SC,T.astype(np.float32)); mn=np.full((K,3),9e9); mx=-mn
    for i in range(3): np.minimum.at(mn,k,T[:,i]); np.maximum.at(mx,k,T[:,i])
    kor=np.zeros(K,bool); kor[k[:nE]]=True; kor[k[bud]]=True if bud is not None else False; kor|=(mn[:,1]<-.50)&(mn[:,1]>-1.5)|((mx-mn).max(1)>9)
    L=np.flatnonzero(~kor[k]); R=[]
    for a,b in((0,1),(1,2),(2,0),(1,0)): d=T[L,b]-T[L,a]; l=np.linalg.norm(d,axis=1)+1e-9; d/=l[:,None]; R.append(promienie(SC,T[L,a]+d*.0005,d,l,k[L],k))
    m=T[L].mean(1)
    for P in(T[L,0],m):
        for d in np.eye(3).tolist()+(-np.eye(3)).tolist(): R.append(promienie(SC,P,np.tile(d,(len(L),1)).astype(float),np.full(len(L),tol),k[L],k,3))
    R=np.concatenate(R); c=connected_components(coo_matrix((np.ones(len(R)),(R[:,0],R[:,1])),shape=(K,K)),directed=False)[1]; dob=np.zeros(c.max()+1,bool); dob[c[kor]]=True; zle=np.flatnonzero(~dob[c]); return k,zle,mn,mx
if __name__=='__main__':
    E=elew(); O=pickle.load(open('bufory.pkl','rb')); N=list(O); R=[O[m]['v'].reshape(-1,3,3).astype(float) for m in N]; T=np.concatenate([E]+R); mat=np.repeat([-1]+list(range(len(N))),[len(E)]+[len(r) for r in R]); gr=np.concatenate([np.zeros(len(E),int)]+[O[m]['g'][::3].astype(int) for m in N])
    k,zle,mn,mx=analiza(T,len(E),bud=np.array([m<0 or N[m][:2] in('s-','h-','b-') for m in range(-1,len(N))])[mat+1]); print('kawałków',k.max()+1,'bez styku',len(zle)); W=[]
    p0=np.unique(k,return_index=True)[1]; n=np.bincount(k)
    for i in zle: W.append((round(float((mx[i]-mn[i]).max()),2),N[mat[p0[i]]] if mat[p0[i]]>=0 else 'elew','zwldpmno'[gr[p0[i]]],int(n[i]),[round(float(v),2) for v in((mn[i]+mx[i])/2*[1,1,-1]+[12.5,0,0])]))
    W.sort(key=lambda w:-w[0]); json.dump(W,open('wisi.json','w')); import collections; print(collections.Counter((w[1],w[2]) for w in W).most_common(25)); [print(w) for w in W[:45]]
    print('---'); import re
    for w in [w for w in W if not(w[1]=='mebel' and w[2]=='n' and w[3]<13 and w[0]>1)][:90]: print(w)
