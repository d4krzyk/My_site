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
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
def w_obrysie(P,c,zap=.03):      # czy rzut środka ciężkości leży w obrysie punktów podparcia
    if len(P)<1: return False
    m=MultiPoint(P).convex_hull; return m.buffer(zap).contains(Point(c))
def probki_(t,R,ns):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1)+1e-12; j=R.choice(len(t),ns,p=l/l.sum()); u=R.random((ns,2)); z=u.sum(1)>1; u[z]=1-u[z]; p=t[j,0]+u[:,:1]*(t[j,1]-t[j,0])+u[:,1:]*(t[j,2]-t[j,0]); v=np.unique(np.round(t.reshape(-1,3),3),axis=0); v=v[R.permutation(len(v))[:60]] if len(v)>60 else v; return np.r_[p,v]
NP_=90
def rownowaga(KAW_,rund=4,popr=True,progd=.28):      # środek ciężkości nad podparciem; gdy nie, rzecz kładzie się tak, jak naprawdę by legła (płaszczyzna na trzech punktach)
    SP=[(m,i) for m in B for i in range(len(B[m])) if m not in('pret','trawa','lisc','lodyga','mech','szyba')]; wl={e:k for k,K_ in enumerate(KAW_) for e in K_}; R=np.random.default_rng(5); wyn=[]; polozone=0
    wr=np.repeat([wl.get(e,-1) for e in SP],[len(B[m][i][0])//3 for m,i in SP]); KT=[]
    for k,K_ in enumerate(KAW_):
        t=[B[m][i][0].reshape(-1,3,3) for m,i in K_ if m!='pret']
        if not t: continue
        t=np.concatenate(t).reshape(-1,3); c=t.mean(0)+[12.5,0,0]
        if 8<c[0]<17 and -4.5<-c[2]<4.5 and c[1]<2.6: continue      # gruz w wejściu układa wejscie_r.py: między nim zostaje przejście
        if np.ptp(t,axis=0).max()>progd: KT.append(k)
    for k in KT:      # na piętrach płaskie kawały nie stoją na sztorc: leżą
        t=np.concatenate([B[m][i][0].reshape(-1,3,3).astype(float) for m,i in KAW_[k] if m!='pret']); v=t.reshape(-1,3); c=v.mean(0)
        if KAW_[k][0][0]=='mebel' or v[:,1].min()<2.6 or not popr: continue
        n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1)+1e-12; w_,Q_=np.linalg.eigh((n/l[:,None]).T@(n/l[:,None]*l[:,None])); a_=Q_[:,2]; gr_=np.ptp((v-c)@a_); dl_=np.ptp((v-c)@Q_[:,0]); a_=a_*(1 if a_[1]>=0 else -1)
        if gr_>.80*dl_ or a_[1]>.80: continue
        h_=a_*[1,0,1]; h_/=np.linalg.norm(h_)+1e-9; cel=np.array([0,.97,0])+h_*.243; cel/=np.linalg.norm(cel); ax=np.cross(a_,cel); sn=np.linalg.norm(ax); cs=a_@cel; ax/=sn+1e-12; K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); M=np.eye(3)+sn*K+(1-cs)*K@K
        for m,i in KAW_[k]: e=B[m][i]; e[0][:]=(e[0]-c)@M.T+c+[0,.15,0]; e[1][:]=e[1]@M.T
        polozone+=1
    print('kawałów położonych na płask',polozone); osiadz(KAW_,2) if polozone else None
    for ru in range(rund):
        SC=rs_.EmbreeScene(); TM_(SC,np.concatenate([B[m][i][0].reshape(-1,3,3) for m,i in SP]).astype(np.float32)); zle=[]; KI=np.float32([(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1)])
        P_={k:probki_(np.concatenate([B[m][i][0].reshape(-1,3,3).astype(float) for m,i in KAW_[k] if m!='pret']),R,NP_) for k in KT}; PP=np.concatenate([P_[k] for k in KT]); IK=np.repeat(KT,[len(P_[k]) for k in KT]); G=[]
        for q,ki in enumerate(KI):
            g=np.full(len(PP),99.); d=np.zeros(len(PP)); zy=np.arange(len(PP))
            for _ in range(5 if q==0 else 3):
                if not len(zy): break
                h=SC.run((PP[zy]+ki*d[zy][:,None]).astype(np.float32),np.tile(ki,(len(zy),1)),output=1); pr=h['primID']; ok=pr>=0; wla=ok&(wr[pr.clip(0)]==IK[zy]); do=ok&~wla; g[zy[do]]=d[zy[do]]+h['tfar'][do]; d[zy[wla]]+=h['tfar'][wla]+.002; zy=zy[wla]
            G.append(np.minimum(g,np.where(PP[:,1]>-.62,PP[:,1]+.60,99.)) if q==0 else g)
        po=0
        for k in KT:
            s=IK==k; P=P_[k]; c=P[:NP_].mean(0); gd=G[0][s]; bok=np.min([g[s] for g in G[1:]],0); dol=(gd<.05); bo=(bok<.04)&(P[:,1]>c[1]-.25)
            if w_obrysie(np.r_[P[dol][:,[0,2]],P[bo][:,[0,2]]],c[[0,2]],.05): continue
            zle.append(k)
            if not popr: continue
            u=gd<6
            if u.sum()<3: continue
            r=linprog([0,0,1.],A_ub=-np.c_[P[u][:,0]-c[0],P[u][:,2]-c[2],np.ones(u.sum())],b_ub=gd[u],bounds=[(-.42,.42),(-.42,.42),(-8,1)],method='highs')
            if not r.success: continue
            a_,b_,h_=r.x; n=np.array([-a_,1,-b_]); n/=np.linalg.norm(n); ax=np.cross([0,1,0],n); sn=np.linalg.norm(ax); cs=n[1]; ax=ax/(sn+1e-12); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); M=np.eye(3)+sn*K+(1-cs)*K@K
            for m,i in KAW_[k]: e=B[m][i]; e[0][:]=(e[0]-c)@M.T+c+[0,h_,0]; e[1][:]=e[1]@M.T
            po+=1
        print('równowaga, runda',ru,'niestabilnych',len(zle),'z',len(KT),'ułożone',po); wyn=zle
        if not po: break
        osiadz(KAW_,2)
    return wyn
from shapely.geometry import MultiPoint
KAW_=[K_ for K_ in KAW_ if K_ and min(B[m][i][0][:,1].min() for m,i in K_)>-1.3]; osob_,ob_=osiadz(KAW_); print('luźnych rzeczy',len(KAW_),'opadło',len(osob_),'najwięcej',round(float(ob_.max()),2),'m')
NIES=rownowaga(KAW_,7)
for k in NIES:      # czego nie da się ułożyć, tego nie ma
    a_=np.concatenate([B[m][i][0] for m,i in KAW_[k]]); print("nieułożone",KAW_[k][0][0],[round(float(v),2) for v in a_.mean(0)*[1,1,-1]+[12.5,0,0]],round(float(np.ptp(a_,axis=0).max()),2))
    if a_[:,1].min()>1.2 or KAW_[k][0][0]!="mebel" and np.ptp(a_,axis=0).max()<.9:
        for m,i in KAW_[k]: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
        KAW_[k]=[]
for k,K_ in enumerate(KAW_):      # środek wejścia zostaje wolny: w tej szparze przeciska się postać
    if not K_: continue
    a_=np.concatenate([B[m][i][0] for m,i in K_])*[1,1,-1]+[12.5,0,0]; p_,q_=a_.min(0),a_.max(0)
    if p_[0]<12.75 and q_[0]>11.45 and p_[2]<5 and q_[2]>-3.4 and p_[1]<1.85 and q_[1]>.18:
        print('usunięte z przejścia',K_[0][0],np.round(p_,1),np.round(q_,1))
        for m,i in K_: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
        KAW_[k]=[]
KAW_=[K_ for K_ in KAW_ if K_]; osiadz(KAW_,4)
def sztorc(K_):      # (największy wymiar, odchylenie płyty od leżenia w stopniach, najniższy punkt)
    t=np.concatenate([B[m][i][0].reshape(-1,3,3).astype(float) for m,i in K_ if m!='pret'] or [np.zeros((0,3,3))])
    if len(t)<4: return 0,0,0
    v=t.reshape(-1,3); u=np.unique(np.round(v,3),axis=0); c=u.mean(0); w_,Q_=np.linalg.eigh(np.cov((u-c).T)); e=np.array([np.ptp((u-c)@Q_[:,i]) for i in range(3)]); o=np.argsort(e); a_=Q_[:,o[0]]; dl_=Q_[:,o[2]]
    if e[o[0]]>.75*e[o[2]]: return e.max(),0,v[:,1].min()      # bryła bez wyraźnej strony
    return e.max(),max(np.degrees(np.arccos(min(1,abs(a_[1])))) if e[o[0]]<.6*e[o[1]] else 0,np.degrees(np.arcsin(min(1,abs(dl_[1]))))),v[:,1].min()
ils=0
for k,K_ in enumerate(KAW_):
    if K_[0][0]=='mebel': continue
    e_,s_,y_=sztorc(K_)
    if e_>.45 and s_>38 and y_>2.6:
        ils+=1
        for m,i in K_: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
        KAW_[k]=[]
print('kawały na sztorc usunięte',ils); KAW_=[K_ for K_ in KAW_ if K_]; osiadz(KAW_,3)
from uloz import bez_kolizji
KAW_=bez_kolizji(B,KAW_,lambda c:8<c[0]<17 and -4.5<c[2]<4.5 and c[1]<2.6)      # nic nie siedzi w niczym
ils=0
for k,K_ in enumerate(KAW_):
    if K_[0][0]=='mebel': continue
    e_,s_,y_=sztorc(K_)
    if e_>.45 and s_>38 and y_>2.6:
        ils+=1
        for m,i in K_: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
        KAW_[k]=[]
print('kawały na sztorc usunięte',ils); KAW_=[K_ for K_ in KAW_ if K_]
pickle.dump((B,KAW_),open('przed.pkl','wb'))
