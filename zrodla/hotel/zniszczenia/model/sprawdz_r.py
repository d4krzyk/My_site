# KONTROLA RUINY: bilans gruzu, podparcie, nic nie wisi w powietrzu, wolna ścieżka, budżet trójkątów
import pickle,json,numpy as np,sys
D=pickle.load(open('spad.pkl','rb')); PL=D['PL']; DYN=pickle.load(open('sym_we.pkl','rb'))['DYN']; zle=0
def w(n,ok,t): global zle; zle+=not ok; print('OK ' if ok else 'ZLE',n,t)
ub=sum(q['ubyt'].area*q['t'] for q in PL if q['r']!='sz2'); K={}; ruch=0; uc=0
for X in 'GRS':
    k=pickle.load(open(f'wy-{X}.pkl','rb')); f=sorted(k); a,b=k[f[-2]],k[f[-1]]; K.update(b); ruch+=sum(np.linalg.norm(np.subtract(a[i][0],b[i][0]))>.05 and abs(b[i][0][0])<45 and b[i][0][2]>-3 for i in b)
leza=wisi=0
for q in PL:
    for b in q.get('bryly',[]):
        m=b['g'].area*q['t']
        if b['wisi']: wisi+=m
        elif b.get('nr') is not None and abs(K[b['nr']][0][0])<45 and K[b['nr']][0][2]>-3: leza+=m
w('bilans gruzu',(leza+wisi)/ub>.93,f'brakuje w ścianach {ub:.0f} m3, leży {leza:.0f}, wisi {wisi:.0f} ({(leza+wisi)/ub:.0%})')
w('wszystko spoczęło',ruch<=12,f'bryły jeszcze w ruchu: {ruch}')
# strop nie wystaje dalej niż 3,2 m od ścian
n=0
for q in PL:
    if q['r'] in('fr','le','pr','w','s') and q['s'] in 'GR': n+=sum(1 for k in q['K'] if k['na'] and k.get('spad'))
w('podparcie',n==0,f'kawały bez podparcia: {n}')
B=pickle.load(open('bufory.pkl','rb')); V=np.concatenate([v['v'] for v in B.values()]); g=np.concatenate([v['g'] for v in B.values()]); T=V.reshape(-1,3,3); c=T.mean(1); gt=g[::3]
x,z=c[:,0]+12.5,-c[:,2]; m=(gt==2)&(c[:,1]<1)&(z<-6)&(z>-30); ax=12.5+(9.6-12.5)*(-5.2-z)/27.8; w('ścieżka wolna',(abs(x-ax)[m]<1.1).sum()==0,f'trójkąty gruzu na ścieżce: {(abs(x-ax)[m]<1.1).sum()}')
w('pod ziemią',(c[:,1]<-2.2).sum()==0,f'{(c[:,1]<-2.2).sum()} trójkątów'); w('NaN',np.isfinite(V).all(),''); w('budżet',len(c)<260000,f'{len(c)} trójkątów')
sys.exit(zle>0)
