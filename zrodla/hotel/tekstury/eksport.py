# python eksport.py PLIK [-o katalog] [id…]: rzeczy jako jedna bryła + UV technik + malowana cieniówka -> <katalog>/<PLIK>.bin/.json
import sys,json,os,io,importlib; S='/tmp/hotel/'; A=sys.argv[1:]; f=A.pop(0); d=S+'tek/m/'
if '-o' in A: i=A.index('-o'); d=A[i+1]; del A[i:i+2]
cz_=None
if '-c' in A: i=A.index('-c'); cz_=tuple(map(int,A[i+1].split('/'))); del A[i:i+2]   # -c 0/3: co trzecia rzecz
sys.argv=['x']; sys.path.insert(0,S+'meb2'); importlib.import_module(f); import numpy as np; from PIL import Image; from baza2 import MEBLE,czesci; from scal import scal; from uvm import przygotuj; from cienuj import cienuj
import tekstury as Tk
L=A or (f=='W' and [n for n in MEBLE if n[:2]=='w_']) or [x[0] for g in json.load(open(S+'kat/lista.json')) for x in g[1]]; p='w_' if f=='W' else {'A':'a_','B':'b_','C':'c_','D':'d_','V':'b_','P':'p_'}[f[0]]; O={}; B=bytearray(); L=[n for n in L if n in MEBLE and (A or n[:2]==p)]; zle=0
if cz_: L=L[cz_[0]::cz_[1]]
def dop(b):
    while len(B)%4: B.append(0)
    o=len(B); B.extend(b); return o
for n in L:
    M,o=scal(przygotuj(n,czesci(MEBLE[n]))); M=[m for m in M if len(m[3])]; wi=getattr(MEBLE[n],'wisi',0); I,uv2,vm,tt,inf=cienuj(M,wi); q=[]; al=np.concatenate([m[2][:,:3] for m in M]); lo,hi=al.min(0),al.max(0); sk=float(np.abs(al).max())/32000
    U,op=Tk.sprawdz(n,M,uv2,vm,tt,inf); zle+=bool(U); print(n,op,'  !!! '+'; '.join(U) if U else '',flush=True)
    for (mt,kol,V,_),u2,w,T in zip(M,uv2,vm,tt):
        V=V[w]; uv=V[:,6:8]; u0=np.floor(uv.min(0)); us=float(max(1e-3,(uv-u0).max()))/65000; N=V[:,3:6]; N=N/np.maximum(1e-9,np.linalg.norm(N,axis=1))[:,None]
        a=np.zeros(len(V),dtype=[('p','<i2',4),('n','i1',4),('u','<u2',2),('c','<u2',2)]); a['p'][:,:3]=np.round(V[:,:3]/sk); a['n'][:,:3]=np.round(N*127); a['u']=np.round((uv-u0)/us); a['c']=np.round(np.clip(u2,0,1)*65535)
        vo=dop(a.tobytes()); io_=dop(T.astype('<u2' if len(V)<65536 else '<u4').tobytes()); q.append([mt,-1 if kol is None else int(kol),vo,len(V),io_,int(T.size),us])
    b=io.BytesIO(); Image.fromarray(I).save(b,'webp',quality=82,method=6); c=b.getvalue(); O[n]=[sk,[round(float(x),3) for x in (*lo,*hi)],o['tr'],q,[dop(c),len(c)]]
r=f+(f'-{cz_[0]}' if cz_ else ''); os.makedirs(d,exist_ok=True); open(f'{d}/{r}.bin','wb').write(B); json.dump(O,open(f'{d}/{r}.json','w')); print(r,len(O),'rzeczy',len(B)//1024,'KB, do poprawy:',zle)
