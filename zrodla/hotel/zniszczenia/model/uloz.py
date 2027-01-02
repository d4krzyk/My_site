# UKŁADANIE LUŹNYCH BRYŁ JEDNA NA DRUGIEJ bez wbijania: od najniższej, każda kładzie się na trzech punktach tego, co już leży (płaszczyzna z programowania liniowego)
import numpy as np
from scipy.optimize import linprog
from shapely.geometry import MultiPoint,Point
from embreex import rtcore_scene as rs_
from embreex.mesh_construction import TriangleMesh as TM_
from kolizje import _tr,_pr
NIE=('pret','trawa','lisc','lodyga','mech','szyba')
def _gora(Q,t,szcz=False):      # najwyższy punkt siatki t nad punktami xz (nan, gdy pudło)
    a=t[:,0]; b=t[:,1]; c=t[:,2]; d=(b[:,2]-c[:,2])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,2]-c[:,2]); ok=np.abs(d)>1e-9; a,b,c,d=a[ok],b[ok],c[ok],d[ok]
    if not len(a): return np.full(len(Q),np.nan)
    x=Q[:,None,0]-c[None,:,0]; z=Q[:,None,2]-c[None,:,2]; u=((b[:,2]-c[:,2])*x+(c[:,0]-b[:,0])*z)/d; v=((c[:,2]-a[:,2])*x+(a[:,0]-c[:,0])*z)/d; w=1-u-v; y=np.where((u>=-1e-6)&(v>=-1e-6)&(w>=-1e-6),u*a[:,1]+v*b[:,1]+w*c[:,1],-9e9).max(1); return np.where(y<-8e9,np.nan,y)
def stoi(Q,c):      # środek ciężkości nad obrysem punktów podparcia
    return len(Q)>2 and MultiPoint(Q[:,[0,2]]).convex_hull.buffer(.02).contains(Point(c[[0,2]]))
def _obr(M,c,h,E): 
    for e in E: e[0][:]=(e[0]-c)@M.T+c+[0,h,0]; e[1][:]=e[1]@M.T
def _mac(a_,b_):
    n=np.array([-a_,1,-b_]); n/=np.linalg.norm(n); ax=np.cross([0,1,0],n); sn=np.linalg.norm(ax); ax=ax/(sn+1e-12); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+sn*K+(1-n[1])*K@K
def ulozj(B,KAW_,staly=lambda c:False,GR=-.70,MX=1.0,mow=True):
    wl={e for K_ in KAW_ for e in K_}; ST=np.concatenate([B[m][i][0].reshape(-1,3,3) for m in B if m not in NIE for i in range(len(B[m])) if (m,i) not in wl]); SC=rs_.EmbreeScene(); TM_(SC,ST.astype(np.float32)); R=np.random.default_rng(4)
    T=[_tr(B,K_,NIE) for K_ in KAW_]; lo=np.array([t.min((0,1)) if len(t) else [9e9]*3 for t in T]); hi=np.array([t.max((0,1)) if len(t) else [-9e9]*3 for t in T]); n=len(T); gotowe=np.zeros(n,bool); usun=set(); ru=0; nst=0; st_=np.array([len(t)==0 or staly((l+h)/2*[1,1,-1]+[12.5,0,0]) for t,l,h in zip(T,lo,hi)]); gotowe[st_]=True
    ro=(hi-lo).max(1); kol=np.lexsort((-ro,np.round(lo[:,1]/.3)))
    for k in kol:
        if st_[k]: continue
        E=[B[m][i] for m,i in KAW_[k]]; maly=ro[k]<.16; cal=0.
        zly=False
        for pr in range(6):
            t=T[k]; P=_pr(t,np.random.default_rng(KAW_[k][0][1]),70 if maly else 300); n_=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l_=np.linalg.norm(n_,axis=1); c=(t.mean(1)*l_[:,None]).sum(0)/max(l_.sum(),1e-9); top=hi[k,1]
            h=SC.run(np.c_[P[:,0],np.full(len(P),top+.25),P[:,2]].astype(np.float32),np.tile(np.float32([0,-1,0]),(len(P),1)),output=1); H=np.where(h['primID']>=0,top+.25-h['tfar'],-9e9); H=np.maximum(H,np.where(P[:,1]>-1.4,GR,-9e9))
            bl=np.where(gotowe&(lo[:,0]<hi[k,0])&(hi[:,0]>lo[k,0])&(lo[:,2]<hi[k,2])&(hi[:,2]>lo[k,2])&(lo[:,1]<top+.1)&(hi[:,1]>lo[k,1]-3)&(hi[:,1]-lo[k,1]<MX+.6))[0]
            for j in bl:
                if j in usun or j==k: continue
                H=np.fmax(H,_gora(P,T[j]))
            gd=P[:,1]-H; m=gd.min()
            if pr==0 and -.015<m<.04 and (maly or stoi(P[gd<.05],c)): break
            if m>20: break
            if pr and -.006<m<.02 and (maly or stoi(P[gd<.05],c)): zly=False; break
            if pr<4 and not maly:
                u=gd<4; g_=.30 if pr==0 else .12; r=linprog([0,0,1.],A_ub=-np.c_[P[u][:,0]-c[0],P[u][:,2]-c[2],np.ones(u.sum())],b_ub=gd[u],bounds=[(-g_,g_),(-g_,g_),(-8,3)],method='highs') if u.sum()>2 else None
                if r is not None and r.success: M=_mac(r.x[0],r.x[1]); hh=r.x[2]
                else: M=np.eye(3); hh=-m
            else: M=np.eye(3); hh=-m+.002
            _obr(M,c,hh,E); cal+=hh; ru+=pr==0; T[k]=_tr(B,KAW_[k],NIE); lo[k]=T[k].min((0,1)); hi[k]=T[k].max((0,1))
            zly=not maly
        if cal>MX or zly and KAW_[k][0][0]!='mebel': usun.add(k); nst+=zly
        gotowe[k]=True
    for k in usun:
        for m,i in KAW_[k]: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
    mow and print('układanie: przesunięte',ru,'usunięte',len(usun),'w tym bez oparcia',nst,'z',n); return [K_ for k,K_ in enumerate(KAW_) if k not in usun]
def pusty(B,K_):
    for m,i in K_: B[m][i]=type(B[m][i])((v[:0] if isinstance(v,np.ndarray) else v) for v in B[m][i])
def obj(t): v=t.reshape(-1,3); return float(np.ptp(v,axis=0).prod())
def bez_kolizji(B,KAW_,staly,prog=.045):      # układa dwa razy, a to, co dalej siedzi w sąsiedzie albo w zbiorniku, usuwa (mniejszą z dwóch rzeczy)
    from kolizje import pary,STAL
    from scipy.spatial import ConvexHull
    zb=[]
    for m in STAL:
        for e in B.get(m,[]):
            if len(e[0])>90: v=e[0].reshape(-1,3).astype(float); h=ConvexHull(v); zb.append(v[h.simplices])
    KAW_=ulozj(B,KAW_,staly); KAW_=ulozj(B,KAW_,staly); ile=0
    for ru in range(7):
        T=[_tr(B,K_) for K_ in KAW_]; W=[w for w in pary(B,KAW_,.2,prog,zb)]; W.sort(key=lambda w:-w[2]); us=set(); us2=set()
        for k,j,g,_ in W:
            if k in us or j in us: continue
            if ru<2 and g<.25 and max(k,j)<len(T):      # najpierw próbuję unieść tę, która leży wyżej
                w=k if T[k][:,:,1].mean()>T[j][:,:,1].mean() else j; s_=T[w].reshape(-1,3).mean(0)*[1,1,-1]+[12.5,0,0]
                if not staly(s_):
                    for m,i in KAW_[w]: B[m][i][0][:,1]+=g+.012
                    us2.add(w); T[w]=T[w]+[0,g+.012,0]; continue
            if j>=len(T): us.add(k); continue
            if k>=len(T): us.add(j); continue
            a,b=obj(T[k]),obj(T[j]); us.add(k if a<b else j)
        for k in us: pusty(B,KAW_[k])
        KAW_=[K_ for k,K_ in enumerate(KAW_) if k not in us]; ile+=len(us); print('kolizje: runda',ru,'par',len(W),'uniesione',len(us2),'usunięte',len(us),'zbiorniki',sum(max(w[0],w[1])>=len(T) for w in W))
        if not us and not us2: break
        KAW_=ulozj(B,KAW_,staly)
    return KAW_
