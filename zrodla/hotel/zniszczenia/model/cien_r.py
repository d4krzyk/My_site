# ŚWIATŁO NIEBA w wierzchołkach (Blender BVH) + zapis ruina.bin / ruina.json
import bpy,pickle,json,struct,sys,math,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D=pickle.load(open('bufory.pkl','rb')); TR=[np.round(v['v'].astype(float),3) for m,v in D.items() if m!='pret']
def glb(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); b=b[28+n:]
    for m in j['meshes']:
        for p in m['primitives']:
            a=j['accessors'][p['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; V=np.frombuffer(b,np.float32,a['count']*3,v['byteOffset']).reshape(-1,3); i=j['accessors'][p['indices']]; I=np.frombuffer(b,np.uint32,i['count'],j['bufferViews'][i['bufferView']]['byteOffset']); yield j['materials'][p['material']]['name'],V[I].astype(float)
for f in('wyn/hotel-elewacja.bin','wyn/hotel-dach.bin'):
    for n,V in glb(f): TR.append(V) if n not in('szklo','okna') else None
s=70.; TR.append(np.array([[-s,-.6,-s],[s,-.6,-s],[s,-.6,s],[-s,-.6,-s],[s,-.6,s],[-s,-.6,s]],float)*[1,1,1])
V=np.concatenate(TR); T=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True); print('przesłony',len(V)//3,flush=True)
K=18; g=(1+5**.5)/2; KIER=[]
for i in range(K): y=1-(i+.5)/K*.97; r=math.sqrt(1-y*y); a=6.2832*i/g; KIER.append((r*math.cos(a),y,r*math.sin(a)))
KIER=np.array(KIER); WAG=.55+.45*KIER[:,1]
SL=Vector((-.35,.75,.60)).normalized(); CZ,ILE=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1)
W={}
for m,d in D.items():
    if m=='pret': W[m]=None; continue
    P=d['v'].astype(float); N=d['n'].astype(float); c=np.repeat(P.reshape(-1,3,3).mean(1),3,0); Q=P+(c-P)*.12+N*.03; kl=np.round(np.c_[Q,N*2],1); _,pi,inv=np.unique(kl,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); O=np.zeros(len(pi))
    for a in range(CZ,len(pi),ILE):
        p=Vector(Q[pi[a]]); n=N[pi[a]]; s=0;w=0
        for k,wg in zip(KIER,WAG):
            x=k@n
            if x<-.35: continue
            x=max(x,0)*.75+.25; w+=x*wg; h=T.ray_cast(p,Vector(k),60)
            if h[3] is None: s+=x*wg
            else: s+=x*wg*.16*min(1,h[3]/9)
        O[a]=s/w if w else 0
    W[m]=(O,inv)
pickle.dump(W,open(f'cien-{CZ}.pkl','wb')); print('gotowe',CZ)
