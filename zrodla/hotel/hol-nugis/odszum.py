# odszumianie mapy światła, osobno dla każdej wyspy UV: lm.npy + www/hol.bin -> www/lm.png
#  1. brzeg wyspy sięga trochę za narożnik, gdzie świeci słońce: teksel brzegowy nie może być dużo jaśniejszy niż wnętrze wyspy
#  2. filtr bilateralny w logarytmie; w półmroku szerszy i mniej czuły na różnice (tam szum robił plamy)
import numpy as np, json
from PIL import Image, ImageDraw
from scipy.ndimage import median_filter, distance_transform_edt, binary_dilation
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
K='/tmp/claude-0/s/111232509825/scratchpad/hol2/'; A=np.load(K+'lm.npy').astype('f4'); R0=A.shape[0]
j=json.load(open(K+'www/hol.json')); d=open(K+'www/hol.bin','rb').read(); n=j['n']; lm=np.frombuffer(d,'<u2',2*n,20*n).reshape(-1,2); T=np.frombuffer(d,'<u4',j['i'],24*n).reshape(-1,3)
_,k=np.unique(lm,axis=0,return_inverse=True); k=k.ravel(); m=k.max()+1; t=k[T]; g=coo_matrix((np.ones(2*len(t)),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(m,m)); nc,c=connected_components(g,False); ct=c[t[:,0]]+1
I=Image.new('I',(R0,R0),0); D=ImageDraw.Draw(I); P=lm[T]/65535*R0-.5
for q,i in zip(P,ct): D.polygon([tuple(v) for v in q],fill=int(i),outline=int(i))
W=np.asarray(I).astype(int); print('wysp',nc)
# odległość od brzegu wyspy
br=np.zeros(W.shape,bool)
for ax in (0,1):
    for s in (1,-1): br|=np.roll(W,s,ax)!=W
dist=distance_transform_edt(~br); ok=(W>0)&(A.sum(2)>0)
# 1. brzeg: porównanie z najbliższym tekselem w głębi (co najmniej 3 od brzegu) tej samej wyspy; rl>.12, bo wzorem nie może być część zasłonięta gzymsem
wn=ok&(dist>=3); ix=distance_transform_edt(~wn,return_distances=False,return_indices=True); sa=W[tuple(ix)]==W; L=A.mean(2); M=np.stack([median_filter(A[...,i],5) for i in range(3)],2); ref=M[tuple(ix)]; rl=ref.mean(2)
zl=ok&(dist<3)&sa&(rl>.12)&(L>1.5*rl+.02); A[zl]=ref[zl]; print('poprawione brzegi',zl.sum())
def bil(A,s,R,sp):
    l=np.log(A.mean(2)+.02); g=median_filter(l,3); S=np.zeros_like(A); Q=np.zeros(l.shape,'f4')
    for dy in range(-R,R+1):
        for dx in range(-R,R+1):
            if dx*dx+dy*dy>R*R: continue
            q=lambda a:np.roll(a,(dy,dx),(0,1)); w=np.exp(-(dx*dx+dy*dy)/(2*sp*sp)-(q(g)-g)**2/(2*s*s))*(q(ok)&(q(W)==W)); S+=q(A)*w[...,None]; Q+=w
    return np.where((Q>1e-4)[...,None],S/np.maximum(Q,1e-4)[...,None],A)
B=bil(bil(A,.55,5,2.6),.28,5,2.6); C=bil(bil(A,.8,11,5.5),.5,9,4.5)
ciem=np.clip((.42-median_filter(B.mean(2),9))/.22,0,1)[...,None]; B=B*(1-ciem)+C*ciem
# 2b. brzeg dużo ciemniejszy niż wnętrze wyspy tuż obok: resztka szumu, nie cień (cień przy styku sięga głębiej)
MB=np.stack([median_filter(B[...,i],5) for i in range(3)],2)[tuple(distance_transform_edt(~(ok&(dist>=4)),return_distances=False,return_indices=True))]; ix4=distance_transform_edt(~(ok&(dist>=4)),return_distances=False,return_indices=True); cz=ok&(dist<4)&(W[tuple(ix4)]==W)&(B.mean(2)<.55*MB.mean(2)); B[cz]=MB[cz]; print('ciemne brzegi',cz.sum())
# 2c. wąskie wyspy (listwy, ościeża na 1-3 teksele): pojedyncze ciemne teksele zastępuje mediana wzdłuż tej samej wyspy
l=np.where(ok,B.mean(2),np.nan).astype('f4'); S_=[np.where(np.roll(W,k,ax)==W,np.roll(l,k,ax),np.nan) for ax in (0,1) for k in range(-7,8)]; import warnings; warnings.simplefilter('ignore'); me=np.nanmedian(np.stack(S_),0); cz=ok&(dist<4)&(l<.62*me); B[cz]*=(me[cz]/np.maximum(l[cz],1e-3))[:,None]; print('ciemne w wąskich',cz.sum())
# 3. margines dookoła wysp z najbliższego dobrego teksela
ma=(W>0)&(B.sum(2)>0); ix=distance_transform_edt(~ma,return_distances=False,return_indices=True); B=B[tuple(ix)]
Image.fromarray((np.sqrt(np.clip(B/9,0,1))*255+.5).astype('uint8')[::-1]).save(K+'www/lm.png')
