# wykonywane w siatka2.py po scaleniu: czego nic nie trzyma, to opuszczam do styku albo dosuwam do ściany; drobiazgi bez oparcia usuwam
from wisi import analiza
def dowiaz(OUT,E,rund=7):
    N=list(OUT); bud=np.array([m[:2] in('s-','h-','b-') for m in N]); us={}; ile=[0,0,0]; POZ=set()
    for ru in range(rund):
        R=[OUT[m]['v'].reshape(-1,3,3).astype(float) for m in N]; T=np.concatenate([E]+R); mat=np.repeat(np.arange(-1,len(N)),[len(E)]+[len(r) for r in R]); nr=np.concatenate([np.zeros(len(E),int)]+[np.arange(len(r)) for r in R])
        k,zle,mn,mx=analiza(T,len(E),bud=(mat<0)|np.r_[bud,True][mat]); print('dowiązanie, runda',ru,'bez styku',len(zle))
        if not len(zle): break
        SC=rs_.EmbreeScene(); TM_(SC,T.astype(np.float32)); L=np.flatnonzero(np.isin(k,zle)); pt=np.r_[T[L].reshape(-1,3),T[L].mean(1)]; ja=np.r_[np.repeat(k[L],3),k[L]]; KI=[(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,1,0)]; G=np.full((6,k.max()+1),99.)
        for i,d in enumerate(KI):
            o=pt.copy(); zy=np.arange(len(o)); dl=np.zeros(len(o))
            for _ in range(5):
                if not len(zy): break
                h=SC.run(o[zy].astype(np.float32),np.tile(np.float32(d),(len(zy),1)),output=1); pr=h['primID']; ok=pr>=0; q=zy[ok]; tf=h['tfar'][ok]; w=k[pr[ok]]==ja[q]; np.minimum.at(G[i],ja[q[~w]],dl[q[~w]]+tf[~w]); q=q[w]; tf=tf[w]+.002; dl[q]+=tf; o[q]+=np.array(d)*tf[:,None]; zy=q
        P_=np.zeros((k.max()+1,3)); kas=np.zeros(k.max()+1,bool); w1=np.zeros(k.max()+1,int); w1[k]=mat
        for c in zle:
            m=N[w1[c]]; g=G[:,c]; b=int(np.argmin(g[1:5]))+1; duz=(mx[c]-mn[c]).max()
            if m in('pret','trawa','lisc','lodyga') or ru==rund-1 or ru==rund-2 and (m=='szyba' or duz<.5): kas[c]=True; ile[1]+=1
            elif g[b]<.13 and g[b]<g[0]: P_[c]=np.array(KI[b])*(g[b]+.004); ile[2]+=1
            elif g[0]<3.5: P_[c,1]=-(g[0]+.004); ile[0]+=1
            else: kas[c]=True; ile[1]+=1; print('usunięte',m,[round(float(v),1) for v in (mn[c]+mx[c])/2*[1,1,-1]+[12.5,0,0]],round(float(duz),2))
        for i,m in enumerate(N):
            s=mat==i; kk=k[s]; z=np.repeat(~kas[kk],3); OUT[m]['v']=OUT[m]['v']+np.repeat(P_[kk],3,0).astype(np.float32)
            if not z.all(): OUT[m]={a:v[z] for a,v in OUT[m].items()}
    print('dowiązanie: opuszczone',ile[0],'dosunięte do ściany',ile[2],'usunięte',ile[1])
