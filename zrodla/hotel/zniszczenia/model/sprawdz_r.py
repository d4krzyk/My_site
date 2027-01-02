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
        if b['wisi']: wisi+=m*(b['wisi']['kat']<=.55 and not(q['r']=='s' and q['p'] in(32,33,34)))      # stromych kawałów nie ma w modelu: to część rumowiska w holu wind
        elif b.get('nr') is not None and abs(K[b['nr']][0][0])<45 and K[b['nr']][0][2]>-3: leza+=m
_x,_z=np.meshgrid(np.arange(-3.7,8.1,.1),np.arange(22.9,29.5,.1)); _r=np.hypot((_x+.9)/np.where(_x>-.9,8.3,3.4),(_z-25.4-.10*(_x+.9))/(2.9+.05*_x)); rumo=.65*.01*((2.05+.75*(_x<-.4))*np.clip(1-_r,0,1)**1.25).sum()      # rumowisko pod szybem (35% to pustki)
w('bilans gruzu',(leza+wisi+rumo)/ub>.90,f'brakuje w ścianach {ub:.0f} m3, leży na zewnątrz {leza:.0f}, w holu wind {rumo:.0f}, wisi {wisi:.0f} ({(leza+wisi+rumo)/ub:.0%})')
w('wszystko spoczęło',ruch<=12,f'bryły jeszcze w ruchu: {ruch}')
# strop nie wystaje dalej niż 3,2 m od ścian
n=0
for q in PL:
    if q['r'] in('fr','le','pr','w','s') and q['s'] in 'GR': n+=sum(1 for k in q['K'] if k['na'] and k.get('spad'))
w('podparcie',n==0,f'kawały bez podparcia: {n}')
B=pickle.load(open('bufory.pkl','rb')); V=np.concatenate([v['v'] for v in B.values()]); g=np.concatenate([v['g'] for v in B.values()]); T=V.reshape(-1,3,3); c=T.mean(1); gt=g[::3]
x,z=c[:,0]+12.5,-c[:,2]; m=(gt==2)&(c[:,1]<1)&(z<-6)&(z>-30); ax=12.5+(9.6-12.5)*(-5.2-z)/27.8; w('ścieżka wolna',(abs(x-ax)[m]<1.1).sum()==0,f'trójkąty gruzu na ścieżce: {(abs(x-ax)[m]<1.1).sum()}')
w('pod ziemią',(pz:=(c[:,1]<-2.2)&~((x>7.2)&(x<15.9)&(z>12.6)&(z<22.6))).sum()==0,f'{pz.sum()} trójkątów poza piwnicą'); w('NaN',np.isfinite(V).all(),''); w('budżet',len(c)<580000,f'{len(c)} trójkątów')
# wejście: co pół kroku musi być wolny pas na szerokość postaci
naj=9; mt=np.concatenate([np.full(len(v['v'])//3,m) for m,v in B.items()]); Q=T+np.array([12.5,0,0]); Q[:,:,2]*=-1; ok_=(mt!='trawa')&(mt!='mech')&(mt!='pret')&(mt!='lisc'); Q=Q[ok_]; lo,hi=Q.min(1),Q.max(1)
for zz in np.arange(-3.4,5.,.2):
    k=(lo[:,2]<zz+.2)&(hi[:,2]>zz)&(hi[:,1]>.20)&(lo[:,1]<1.85)&(lo[:,0]<14.3)&(hi[:,0]>10.7); I=sorted([(a,b) for a,b in zip(lo[k,0],hi[k,0])]+[(14.1,15)]); x0=10.9; g=0
    for a,b in I: 
        if a-x0>g: g=a-x0
        x0=max(x0,b)
    naj=min(naj,g)
w('przejście w drzwiach',naj>.80,f'najwęższe miejsce {naj:.2f} m (postać ma 0,78 m)')
sys.exit(zle>0)
