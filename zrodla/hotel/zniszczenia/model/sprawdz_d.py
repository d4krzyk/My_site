# KONTROLA DOKŁADNA: podwójne powierzchnie, parter zgodny z planem, z holu nie widać pustki ani tyłów ścian. Każdy test: python sprawdz_d.py nakl|plan|pustka|luz
import pickle,sys,re,numpy as np; A0=sys.argv; C=A0[1]; sys.argv=['x']
from siatka import glb,acc
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
B=pickle.load(open('bufory.pkl','rb')); L=[(v['v'].reshape(-1,3,3).astype(float),m,v['g'][::3]) for m,v in B.items() if m not in('trawa','mech','lisc','lodyga','pret','szyba')]
for f in('elewacja','dach'):
    j,b=glb(f'wyn/hotel-{f}.bin')
    for m in j['meshes']:
        for p in m['primitives']: q=acc(j,b,p['attributes']['POSITION']).astype(float)[acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3)]; L.append((q,'E:'+j['materials'][p['material']].get('name','?'),np.full(len(q),-1)))
T=np.concatenate([a for a,_,_ in L])*[1,1,-1]+[12.5,0,0]; mt=np.concatenate([np.full(len(a),m,dtype='U24') for a,m,_ in L]); T=T[:,::-1]
N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(N,axis=1)/2; N/=np.maximum(2*A,1e-12)[:,None]; S=rs.EmbreeScene(); TriangleMesh(S,T.astype(np.float32)); r=np.random.default_rng(5)
def strzal(P,D): h=S.run(P.astype(np.float32),D.astype(np.float32),output=1); return h['primID'],h['tfar']
zle=0
def w(n,ok,t): global zle; zle+=not ok; print('OK ' if ok else 'ZLE',n,t,flush=True)
if C=='nakl':
    n=1500000; i=r.choice(len(T),n,p=A/A.sum()); u=r.random((n,2)); m=u.sum(1)>1; u[m]=1-u[m]; P=T[i,0]+u[:,:1]*(T[i,1]-T[i,0])+u[:,1:]*(T[i,2]-T[i,0]); h,d=strzal(P+N[i]*.0002,N[i]); ok=(h>=0)&(d<.02)&((N[i]*N[h.clip(0)]).sum(1)>.99); e=A.sum()/n
    for k,t in((ok&(d<.006),'do 6 mm'),(ok,'do 2 cm')):
        a,c=np.unique(np.char.add(np.char.add(mt[i[k]],' < '),mt[h[k]]),return_counts=True); o=np.argsort(-c)[:7]; print('  ',t,[(a[x],round(c[x]*e,1),(np.round(np.median(P[k][np.char.add(np.char.add(mt[i[k]],' < '),mt[h[k]])==a[x]],0),1)).tolist()) for x in o])
    st=ok&(d<.006)&(mt[i]!='mebel')&(mt[h]!='mebel'); el=ok&(d<.006)&(np.char.startswith(mt[i],'E:')|np.char.startswith(mt[h],'E:')); w('podwójne ściany i elewacja',(st|el).sum()*e<1.5,f'{st.sum()*e:.2f} m2, z tego na elewacji {el.sum()*e:.2f}'); w('podwójne powierzchnie z meblami',ok.sum()*e<130,f'{(ok&(d<.006)).sum()*e:.1f} m2 do 6 mm, {ok.sum()*e:.1f} m2 do 2 cm, z {A.sum():.0f} m2')
if C=='plan':
    R=pickle.load(open('dane.pkl','rb'))['P'][0]['R']; br=0; zl=[]; il=0
    for ro in R:
        if ro['id'] in('hol','winda_1','winda_2'): continue
        for s in ro['S']:
            if s['ot']: continue
            n={'n':(0,0,1),'s':(0,0,-1),'w':(1,0,0),'e':(-1,0,0)}[s['s']]; a,b=s['a'],s['b']
            if b-a<.15: continue
            u=a+.04+(b-a-.08)*r.random(260); y=.05+3.2*r.random(260); k=np.ones(260,bool)
            for h in s['h']: k&=~((u>h[0]-.06)&(u<h[1]+.06)&(y>h[2]-.06)&(y<h[3]+.06))
            u,y=u[k],y[k]; P=np.c_[u,y,np.full(len(u),s['c'])] if s['s'] in 'ns' else np.c_[np.full(len(u),s['c']),y,u]; h,d=strzal(P+np.array(n)*.25,np.tile(-np.array(n,float),(len(u),1))); z_=(h<0)|(d>.30); il+=len(u); br+=z_.sum(); z_.mean()>.01 and zl.append((ro['id'],s['s'],round(float(z_.mean()),2)))
    w('ściany parteru jak w planie',br<=il*.001,f'{br} z {il} punktów bez ściany {zl[:12]}')
    br=0; il=0
    for ro in R:
        for f in ro['F']:
            if ro['id'].startswith('winda') or ro['id']=='hol': continue
            n=300; P=np.c_[f[0]+.06+(f[1]-f[0]-.12)*r.random(n),np.full(n,1.),f[2]+.06+(f[3]-f[2]-.12)*r.random(n)]; h,d=strzal(P,np.tile([0.,-1,0],(n,1))); h2,d2=strzal(P,np.tile([0.,1,0],(n,1))); il+=2*n; z_=(h<0)|(d>1.06); z2=(h2<0)|(d2>2.45); br+=z_.sum()+z2.sum(); (z_.mean()>.01 or z2.mean()>.01) and print('  ',ro['id'],round(z_.mean(),2),round(z2.mean(),2))
    w('podłogi i sufity parteru',br<=il*.001,f'{br} z {il}')
if C=='pustka':
    n=900000; P=np.c_[7.9+9.2*r.random(n),1.2+.9*r.random(n),1.+21*r.random(n)]; D=r.normal(size=(n,3)); D[:,1]*=.45; D/=np.linalg.norm(D,axis=1)[:,None]; h,d=strzal(P,D); Q=P+D*np.where(h<0,60,d)[:,None]; ucie=h<0; tyl=(h>=0)&((N[h.clip(0)]*D).sum(1)>.02); t_=np.where(D[:,2]<0,(P[:,2]-.2)/np.maximum(-D[:,2],1e-9),99); front=(np.where(ucie,60,d)>t_)  # wyszło przez front (wejście, okna)
    bok=Q[:,0]>25.1; gora=ucie&~front&~bok; w('z holu nie widać pustki',gora.mean()<.0015,f'{gora.mean():.4%} promieni ucieka nie przez wejście ani okna; przykłady {np.round(Q[gora][:0],1).tolist()}')
    k=tyl&~front&~bok&(mt[h.clip(0)]!='mebel'); a,c=np.unique(mt[h[k]],return_counts=True); o=np.argsort(-c)[:8]; print('  tyły:',[(a[x],int(c[x]),np.round(np.median(Q[k][mt[h[k]]==a[x]],0),1).tolist()) for x in o]); w('z holu nie widać tyłów ścian',k.mean()<.004,f'{k.mean():.3%} promieni')
if C=='luz':      # każda leżąca bryła czegoś dotyka: od spodu albo bokiem (opiera się)
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    g=np.concatenate([x for _,_,x in L]); J=np.where(g==2)[0]; K=np.round(T[J].reshape(-1,3)/.002).astype(np.int64); _,i=np.unique(K,axis=0,return_inverse=True); i=i.ravel().reshape(-1,3); n=i.max()+1; _,l=cc(coo_matrix((np.ones(len(i)*2),(np.r_[i[:,0],i[:,1]],np.r_[i[:,1],i[:,2]])),(n,n)),False); lab=l[i[:,0]]; LB=np.full(len(T),-1); LB[J]=lab
    dz=np.ptp(T[J].reshape(-1,3),0); ui,lab2=np.unique(lab,return_inverse=True); lo=np.full((len(ui),3),1e9); hi=-lo; np.minimum.at(lo,lab2,T[J].min(1)); np.maximum.at(hi,lab2,T[J].max(1)); duz=(hi-lo).max(1)>.6; P=[];D=[];I=[]
    k=np.where(duz[lab2])[0]; s=np.maximum(40,(A[J[k]]*60)).astype(int); q=np.repeat(k,s); u=r.random((len(q),2)); m=u.sum(1)>1; u[m]=1-u[m]; t=T[J[q]]; P=t[:,0]+u[:,:1]*(t[:,1]-t[:,0])+u[:,1:]*(t[:,2]-t[:,0]); naj=np.full(len(ui),99.)
    for D in(N[J[q]],np.tile([0.,-1,0],(len(q),1)),-N[J[q]]):
        o=P+D*.001; h,d=strzal(o,D); ob=(h>=0)&(LB[h.clip(0)]!=lab[q]); np.minimum.at(naj,lab2[q[ob]],d[ob])
    z_=duz&(naj>.06)&(lo[:,1]>-.57); w('nic nie wisi w powietrzu',z_.sum()==0,f'{z_.sum()} z {duz.sum()} większych kawałów bez styku {[(np.round((lo[x]+hi[x])/2,1).tolist(),round(naj[x],2)) for x in np.where(z_)[0][:14]]}')
sys.exit(zle>0)
