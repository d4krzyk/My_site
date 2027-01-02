import json,numpy as np,sys; from scipy.ndimage import label
P=json.load(open('pietra.json')); q=.05
def siatka(k):
    W=P[k]['W']; X=int(49/q); Z=int(34.5/q); g=np.ones((Z,X),bool)
    for w in W:
        a,b,c,t=w['a'],w['b'],w['c'],w['t']
        r=(a,b,c-t/2,c+t/2) if w['o']=='x' else (c-t/2,c+t/2,a,b)
        if w['o'] not in 'xz': continue
        g[max(0,round(r[2]/q)):max(0,round(r[3]/q)),max(0,round(r[0]/q)):max(0,round(r[1]/q))]=False
    return g
if __name__=='__main__':
    for k in sys.argv[1:]:
        L,n=label(siatka(k))
        for i in range(1,n+1):
            m=L==i; a=m.sum()*q*q; zz,xx=np.where(m)
            if a<1.2 or a>420: continue
            F={}
            for f in P[k]['M']:
                x,z=int(f['x']/q),int(f['z']/q)
                if 0<=z<m.shape[0] and 0<=x<m.shape[1] and m[max(0,z-3):z+4,max(0,x-3):x+4].any(): F[f['id']]=F.get(f['id'],0)+1
            N=[u[0] for u in P[k]['N'] if m[min(m.shape[0]-1,int(u[2]/q)),min(m.shape[1]-1,int(u[1]/q))]]
            print(k,f'{a:.0f}m2 x{xx.min()*q:.1f}-{xx.max()*q:.1f} z{zz.min()*q:.1f}-{zz.max()*q:.1f}',N[:1],' '.join(f'{a}{"×"+str(b) if b>1 else ""}' for a,b in list(F.items())[:11]))
