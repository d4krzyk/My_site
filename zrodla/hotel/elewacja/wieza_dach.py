# TYLNA WIEŻA NA DACHU: ściana od strony dachu wypadła przy podziale bryły na części (otwór 14,8–20,4 × 125,05–127,4), a wieża była za wysoka. Poprawia oba pliki modelu (nowy hotel i wejście ruiny).
# python wieza_dach.py wejście.glb wyjście.glb
import sys,json,struct,numpy as np
NY=lambda y:126+(y-126)*.39      # szczyt 127,8 → 126,7; fuga na 126 m zostaje na miejscu
def popraw(we,wy):
    b=open(we,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); d=bytearray(b[28+n:28+n+j['buffers'][0]['byteLength']])
    def czyt(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:np.float32,5120:np.int8,5121:np.uint8,5123:np.uint16,5125:np.uint32}[a['componentType']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; s=v.get('byteStride') or c*t().itemsize; o=v.get('byteOffset',0)+a.get('byteOffset',0)
        return np.stack([np.frombuffer(bytes(d[o+k*s:o+k*s+c*t().itemsize]),t) for k in range(a['count'])]),s
    def zapis(i,A,s):      # nowy widok na końcu bufora
        a=j['accessors'][i]; w=A.shape[1]*A.itemsize; R=np.zeros((len(A),s),np.uint8); R[:,:w]=np.ascontiguousarray(A).view(np.uint8).reshape(len(A),w); 
        while len(d)%4: d.append(0)
        v=dict(j['bufferViews'][a['bufferView']],byteOffset=len(d),byteLength=R.size); d.extend(R.tobytes()); j['bufferViews'].append(v); a=dict(a,bufferView=len(j['bufferViews'])-1,count=len(A)); a.pop('byteOffset',None)
        if 'min' in a: a['min']=A.min(0).tolist(); a['max']=A.max(0).tolist()
        j['accessors'].append(a); return len(j['accessors'])-1
    nowe=niz=0
    for m in j['meshes']:
        for p in m['primitives']:
            P,sp=czyt(p['attributes']['POSITION']); P=P.copy(); x,y,z=P[:,0]+12.5,P[:,1],-P[:,2]; w=(x>14.35)&(x<20.85)&(z>33.45)&(z<41.6)&(y>126.01); stara=P.copy(); mat=j['materials'][p['material']]['name']
            at={k:czyt(i) for k,i in p['attributes'].items() if k!='POSITION'}; I,si=czyt(p['indices']); T=I.reshape(-1,3).astype(int); dod=None
            if mat=='beton' and m['name'].startswith('dach'):
                S=[t for t in T if all(abs(z[t]-33.5)<.01) and y[t].max()>127.3 and x[t].max()<14.9]
                if S:
                    t=max(S,key=lambda t:abs(np.linalg.det(np.c_[P[t,:2],np.ones(3)]))); M=np.linalg.solve(np.c_[P[t,0],P[t,1],np.ones(3)].astype(float),at['TEXCOORD_0'][0][t].astype(float)); X=[(14.8,125.05),(20.4,125.05),(20.4,126.),(20.4,NY(127.4)),(14.8,NY(127.4)),(14.8,126.)]
                    N0=np.array([(a-12.5,b_,-33.5) for a,b_ in X],np.float32); dod=(N0,{k:np.repeat(at[k][0][t[:1]],6,0) if k!='TEXCOORD_0' else (np.c_[N0[:,:2],np.ones(6)]@M).astype(at[k][0].dtype) for k in at}); nowe+=4
            if not w.any() and dod is None: continue
            niz+=int(w.sum()); P[w,1]=NY(P[w,1])
            if 'TEXCOORD_0' in at and w.any():      # tekstura na ścianach zostaje w tej samej skali: ściana jest przycięta, a nie ściśnięta
                UV,su=at['TEXCOORD_0']; UV=UV.copy(); juz=set()
                for t in T:
                    A=stara[t].astype(float); nn=np.cross(A[1]-A[0],A[2]-A[0]); nn/=np.linalg.norm(nn)+1e-12
                    if abs(nn[1])>.5: continue
                    for v in t:
                        if w[v] and v not in juz:
                            k,*_=np.linalg.lstsq(np.c_[A[1]-A[0],A[2]-A[0]],P[v]-A[0],rcond=None); q=at['TEXCOORD_0'][0][t].astype(float); juz.add(v); UV[v]=q[0]+k[0]*(q[1]-q[0])+k[1]*(q[2]-q[0])
                at['TEXCOORD_0']=(UV,su)
                if dod is None: p['attributes']['TEXCOORD_0']=zapis(p['attributes']['TEXCOORD_0'],UV,su)
            if dod is not None:
                fr=(abs(z-33.5)<.01)&((x>20.35)&(x<20.85)|(x>14.35)&(x<14.85))&(y>125.)&(at['NORMAL'][0][:,2]>100); UV=at['TEXCOORD_0'][0].copy(); UV[fr]=np.c_[P[fr,0],P[fr,1],np.ones(fr.sum())]@M; at['TEXCOORD_0']=(UV,at['TEXCOORD_0'][1])      # wąski pas przy narożniku: ta sama tekstura bez szwu
                N0,A0=dod; n0=len(P); P=np.r_[P,N0]; I=np.r_[I,(np.array([[0,1,2],[0,2,5],[5,2,3],[5,3,4]]).reshape(-1,1)+n0).astype(I.dtype)]; p['indices']=zapis(p['indices'],I,si)
                for k in at: p['attributes'][k]=zapis(p['attributes'][k],np.r_[at[k][0],A0[k]],at[k][1])
            p['attributes']['POSITION']=zapis(p['attributes']['POSITION'],P.astype(np.float32),sp)
    # porządek: dane, których nic już nie używa, wypadają z pliku
    uz=sorted({i for m in j['meshes'] for p in m['primitives'] for i in list(p['attributes'].values())+[p['indices']]}); na={o:k for k,o in enumerate(uz)}; j['accessors']=[j['accessors'][o] for o in uz]
    for m in j['meshes']:
        for p in m['primitives']: p['attributes']={k:na[i] for k,i in p['attributes'].items()}; p['indices']=na[p['indices']]
    ob=[q for q in j.get('images',[]) if 'bufferView' in q]; uv=sorted({a['bufferView'] for a in j['accessors']}|{q['bufferView'] for q in ob}); nv={o:k for k,o in enumerate(uv)}; e=bytearray(); W=[]
    for o in uv:
        v=j['bufferViews'][o]; b0=v.get('byteOffset',0)
        while len(e)%4: e.append(0)
        W.append(dict(v,byteOffset=len(e))); e.extend(d[b0:b0+v['byteLength']])
    for q in j['accessors']+ob: q['bufferView']=nv[q['bufferView']]
    j['bufferViews']=W; d=e
    while len(d)%4: d.append(0)
    j['buffers'][0]['byteLength']=len(d); js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(wy,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(d))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(d),b'BIN\0')+bytes(d)); print(wy.split('/')[-1],'nowe trójkąty',nowe,'obniżone wierzchołki',niz)
if __name__=='__main__': popraw(*sys.argv[1:3])
