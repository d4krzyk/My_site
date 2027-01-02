# czerwona obwódka podłogi w holu: wszędzie ta sama szerokość od lica ściany (W), narożniki domknięte na skos.
# Podmienia w gotowej bryle (www/h/hol.bin) samą podłogę: jasny środek i pas; układ tekstur taki sam jak w hol.py
import json,os,shutil,numpy as np
F='www/h/hol.bin'; J='www/h/hol.json'
if not os.path.exists('hol.bin.przed3'): shutil.copy(F,'hol.bin.przed3'); shutil.copy(J,'hol.json.przed3')
W=.36   # szerokość pasa razem z 5 cm listwy przypodłogowej
j=json.load(open('hol.json.przed3')); b=open('hol.bin.przed3','rb').read(); n=j['n']
P=np.frombuffer(b,'<i2',n*4).reshape(n,4); N=np.frombuffer(b,'i1',n*4,n*8).reshape(n,4); U=np.frombuffer(b,'<f4',n*2,n*12).reshape(n,2); L=np.frombuffer(b,'<u2',n*2,n*20).reshape(n,2); I=np.frombuffer(b,'<u4',j['i'],n*24)
# ściany dookoła holu (wnętrze po lewej): (oś, położenie, o ile podłoga wchodzi pod ścianę)
K=[('z',.30,0.),('x',17.65,.30),('z',22.50,.10),('x',14.30,.13),('z',26.775,.155),('x',10.675,.025),('z',29.70,.16),('x',.40,.18),('z',22.725,0.),('x',7.35,.30)]
ZN=[1,-1,-1,-1,-1,-1,-1,1,1,1]   # w którą stronę jest wnętrze
def rog(o):   # narożniki łamanej odsuniętej o o(i) do wnętrza
    l=[(a,c+ZN[i]*o(i)) for i,(a,c,_) in enumerate(K)]; r=[]
    for i in range(len(l)): p=dict([l[i-1],l[i]]); r.append((p['x'],p['z']))
    return r
ze=rog(lambda i:-K[i][2]); we=rog(lambda i:W); m=len(K); wi=lambda i:we[i%m]; zi=lambda i:ze[i%m]
V=[]; T={'posadzka':[],'listwa':[]}; SW=(10663,3208)
def dod(mat,Q,uv):
    s=len(V); V.extend((x,z,*f) for (x,z),f in zip(Q,uv)); a=sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))
    return s,a
def troj(mat,Q,uv,tr):
    s=len(V); V.extend((x,z,*f) for (x,z),f in zip(Q,uv))
    for a,c,d in tr:
        p,q,r=Q[a],Q[c],Q[d]; cr=(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); T[mat].append((s+a,s+c,s+d) if cr>0 else (s+a,s+d,s+c))
uv_p=lambda Q:[((x-12.5)/2.4,(z-1.3)/2.4) for x,z in Q]
# pas: każdy bok to czworokąt ścięty na rogach; przód jest przerwany portalem (10,7-14,3)
for i,(o,c,_) in enumerate(K):
    Q=[zi(i),zi(i+1),wi(i+1),wi(i)]; C=[Q]
    if i==0: zp=.30+W; C=[[zi(0),(10.7,.30),(10.7,zp),wi(0)],[(14.3,.30),zi(1),wi(1),(14.3,zp)]]
    for Q in C:
        g=lambda x,z:(((z-1.3)/1.2,.16+(W-(x-c)*ZN[i])/1.2) if o=='x' else ((x-12.5)/1.2,.16+(W-(z-c)*ZN[i])/1.2)); troj('listwa',Q,[g(*q) for q in Q],[(0,1,2),(0,2,3)])
troj('listwa',[(10.7,-.02),(14.3,-.02),(14.3,.30),(10.7,.30)],[((x-12.5)/1.2,.13+(z+.02)/1.2) for x,z in [(10.7,-.02),(14.3,-.02),(14.3,.30),(10.7,.30)]],[(0,1,2),(0,2,3)])
# środek: jeden wielokąt bez wspólnych krawędzi z punktem w połowie, pocięty na trójkąty obcinaniem uszu
Q=[we[0],(10.7,.30+W),(10.7,.30),(14.3,.30),(14.3,.30+W),*we[1:]]; ix=list(range(len(Q))); tr=[]
kr=lambda a,c,d:(c[0]-a[0])*(d[1]-a[1])-(c[1]-a[1])*(d[0]-a[0]); assert sum(Q[i-1][0]*Q[i][1]-Q[i][0]*Q[i-1][1] for i in ix)>0
while len(ix)>3:
    for k in range(len(ix)):
        a,c,d=ix[k-1],ix[k],ix[(k+1)%len(ix)]
        if kr(Q[a],Q[c],Q[d])<=1e-9: continue
        if any(min(kr(Q[a],Q[c],Q[q]),kr(Q[c],Q[d],Q[q]),kr(Q[d],Q[a],Q[q]))>=-1e-9 for q in ix if q not in(a,c,d)): continue
        tr.append((a,c,d)); ix.pop(k); break
    else: raise SystemExit('podłoga: nie da się pociąć')
tr.append(tuple(ix)); troj('posadzka',Q,uv_p(Q),tr)
# stara podłoga wypada (ścianki leżące na y=0 i patrzące w górę), nowa dochodzi na koniec tych samych grup
Y=P[:,1]; nI=[]; s=0; zos={}
for g in j['gr']:
    t=I[g['s']:g['s']+g['c']].reshape(-1,3); k=len(t)
    if g['m'] in T: t=t[~((Y[t]==0).all(1)&(N[t][:,:,1]>100).all(1))]; zos[g['m']]=k-len(t); t=np.r_[t,np.array(T.pop(g['m']),'<u4')+n]
    g['s']=s; g['c']=int(t.size); s+=t.size; nI.append(t.ravel())
assert not T; V=np.array(V); q=len(V)
P2=np.zeros((q,4),'<i2'); P2[:,0]=np.round((V[:,0]-12.5)*1000); P2[:,2]=np.round(-V[:,1]*1000); N2=np.tile(np.array([0,127,0,0],'i1'),(q,1)); j['n']=n+q; j['i']=int(s)
open(F,'wb').write(np.r_[P,P2].tobytes()+np.r_[N,N2].tobytes()+np.r_[U,V[:,2:].astype('<f4')].astype('<f4').tobytes()+np.r_[L,np.tile(np.array(SW,'<u2'),(q,1))].astype('<u2').tobytes()+np.concatenate(nI).astype('<u4').tobytes()); json.dump(j,open(J,'w'),separators=(',',':'))
print('wypadło',zos,'punktów',q,'obwódka',W)
