# KONTROLA: czy uproszczone meble nie mają dziur (promień z zewnątrz trafia w tył ścianki); python dziury.py
import numpy as np,re,json,os,pickle,collections
from PIL import Image
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
S='/tmp/claude-0/s/111232509825/scratchpad/'; src=open('siatka2.py').read(); i=src.index("KOLY=["); j=src.index("exec(open('meble_r.py').read())"); DROB={}; exec(src[i:j])
J=pickle.load(open('spad.pkl','rb')); C=collections.Counter(m['n'] for m in J['MEB']); D=pickle.load(open('dane.pkl','rb'))['P']
for p in D: C.update(m[0] for m in D[p]['M'])
R=np.random.default_rng(3); d=R.normal(size=(1500,3)); d/=np.linalg.norm(d,axis=1)[:,None]
def tyl(n,siat,pelny=False):
    q,nn,fc=model2(n,siat); c=(q.min((0,1))+q.max((0,1)))/2; r=np.linalg.norm(np.ptp(q.reshape(-1,3),axis=0))*.6+.1; SC=rs.EmbreeScene(); TriangleMesh(SC,q.astype(np.float32)); a=q.mean(1)[R.integers(0,len(q),1500)]; dd=d*[1,np.sign(1),1]; dd[:,1]=np.abs(dd[:,1]); o=a+dd*r*2; h=SC.run(o.astype(np.float32),(-dd).astype(np.float32),output=1); k=h['primID']; ok=k>=0; return float((((nn[k[ok]])*dd[ok]).sum(1)<-.05).mean()),len(q)
if __name__=='__main__':
    W=[]
    for n,ile in C.items():
        if n not in MOD: continue
        try: a=tyl(n,.075); b=tyl(n,.03); W.append((round(a[0],3),round(b[0],3),n,ile,a[1],b[1]))
        except Exception as e: print(n,e)
    W.sort(key=lambda w:-(w[0])); print('modeli',len(W),'z dziurami >6%',sum(w[0]>.06 for w in W)); json.dump(W,open('dziury.json','w')); [print(w) for w in W[:70]]
