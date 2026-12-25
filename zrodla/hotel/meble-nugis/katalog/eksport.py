# python eksport.py W|A2|… : każda rzecz jako jedna bryła -> m/<plik>.bin + .json  (V: poz int16, normalna int8, uv uint16)
import sys,json,importlib; S='/tmp/claude-0/s/111232509825/scratchpad/'; f=sys.argv[1]; sys.argv=['x']; import os; sys.path.insert(0,S+os.environ.get('SK','meb2'))
importlib.import_module(f); import numpy as np; from baza2 import MEBLE,czesci; from scal import scal
L=[x[0] for g in json.load(open(S+'kat/lista.json')) for x in g[1]]; p='w_' if f=='W' else {'A':'a_','B':'b_','C':'c_','D':'d_'}[f[0]]; O={}; B=bytearray()
for n in L:
    if n[:2]!=p or n not in MEBLE: continue
    M,o=scal(czesci(MEBLE[n])); M=[m for m in M if len(m[3])]; q=[]; al=np.concatenate([m[2][:,:3] for m in M]); lo,hi=al.min(0),al.max(0); sk=float(np.abs(al).max())/32000
    for mt,kol,V,T in M:
        uv=V[:,6:8]; u0=np.floor(uv.min(0)); us=float(max(1e-3,(uv-u0).max()))/65000; N=V[:,3:6]; N=N/np.maximum(1e-9,np.linalg.norm(N,axis=1))[:,None]
        a=np.zeros(len(V),dtype=[('p','<i2',4),('n','i1',4),('u','<u2',2)]); a['p'][:,:3]=np.round(V[:,:3]/sk); a['n'][:,:3]=np.round(N*127); a['u']=np.round((uv-u0)/us)
        while len(B)%4: B.append(0)
        vo=len(B); B+=a.tobytes(); io=len(B); B+=T.astype('<u2' if len(V)<65536 else '<u4').tobytes(); q.append([mt,vo,len(V),io,T.size,us])
    O[n]=[sk,[round(float(x),3) for x in (*lo,*hi)],o['tr'],q]
open(S+f'kat/m/{f}.bin','wb').write(B); json.dump(O,open(S+f'kat/m/{f}.json','w')); print(f,len(O),len(B)//1024,'KB')
