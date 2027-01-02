import pickle,numpy as np,sys
D=pickle.load(open('sym_we.pkl','rb'))['DYN']
for X in sys.argv[1:] or 'GRS':
    K=pickle.load(open(f'wy-{X}.pkl','rb')); f=max(K); K.setdefault(f-1,K[f]); W=K[f]; I=list(W); A=np.array([W[i][0] for i in I]); A=np.c_[A[:,0]+12.5,A[:,2],A[:,1]]; B=np.array([K[f-1][i][0] for i in I]) if f-1 in K else None
    C=np.array([D[i]['c'] for i in I]); m=np.array([D[i]['m'] for i in I]); ok=(np.abs(A)<150).all(1)
    print(X,f,'brył',len(I),'uciekło',int((~ok).sum()),'pod ziemią',int((A[ok,1]<-.9).sum()),'w ruchu',int((np.linalg.norm(B-np.c_[A[:,0]-12.5,A[:,2],A[:,1]],axis=1)>.02).sum()),'nie spadło',int((np.linalg.norm(A-C,axis=1)<.4).sum()))
    for a,c in list(zip(A[~ok],C[~ok]))[:5]: print('   ',c.round(1),'->',a.round(0))
    g=ok&(A[:,1]<4); print('  na ziemi',int(g.sum()),'masa t',round(m[g].sum()/1e3),'zasięg x',np.percentile(A[g,0],[2,50,98]).round(1),'z',np.percentile(A[g,2],[2,50,98]).round(1),'y',np.percentile(A[g,1],[2,50,98,100]).round(1)); h=ok&(A[:,1]>=4); print('  wyżej',int(h.sum()),np.unique((A[h,1]/3.6).astype(int),return_counts=True))
