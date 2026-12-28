# UKŁAD TEKSTUR I TECHNIKI MALARSKIE
# Każda część bryły jest ROZWIJANA jak karton (ścianka po ściance, bez rozciągania), a potem lekko zszywana na miękkich krawędziach.
# Technika malowania części zależy od (rzecz, barwa): tech/<PLIK>.json  {"a_fotel":{"granat":"tkanina","*":"emalia","#12":"skora"}}  (#n = numer części, najważniejszy)
import numpy as np, json, os, heapq
KAT_=os.path.dirname(os.path.abspath(__file__))+'/'
KAFEL=dict(emalia=1.0,ceramika=.9,plastik=.8,lakier=1.1,blacha=.8,tkanina=.55,plusz=.5,skora=.7,papier=.5,szklo=1.0,swiatlo=.7,lisc=1,drewno=1.2,listwa=1.0,obicie=.7,lastryko=1.0,beton=2.0,dywan=1)
KAFEL['obicie-g']=.7; KAFEL.update({'orzech':1.2,'jasny':1.2,'obicie-p':.5,'obicie-m':.45,'v2-krata':.9,'v2-dywan-a':1.3,'v2-dywan-b':1.5,'v2-dywan-c':1.35}); DRZEWA=('drewno','orzech','jasny','p-mahon','p-orzech','p-jesion','p-brzoza','p-czeczota','p-tek','p-cytryna','p-orzech-c','p-winda'); KAFEL.update({k:1.2 for k in DRZEWA}); KAFEL.update({'s-tynk':2.4,'p-ecru':.45,'p-musz':.45,'p-obrus':.45,'p-kafle':1.2,'p-oliwka':.55,'p-wino':.45,'p-granat':.45,'p-narzuta':.75,'p-zygzak':.8,'p-szyba':.8,'p-firanka':.8,'p-zaslona':.9,'p-ceratka':.6,'p-ryba':.64,'p-plakieta':.9,'p-panorama':1.0,'p-ubrania':4.5,'p-juta':.6,'p-woda':2.4,'p-sople':.12,'p-plakaty':1.0,'p-winda':1.2,'p-karton':.6,'s-wykladzina-granat':1.6,'s-parkiet':1.2,'p-filmy':1.4,'p-fliper':1.5,'p-automat':1.5,'p-szafa':.8,'p-boisko':1.34,'p-kregle':.92,'p-notes':.54,'p-plyty':1.0,'p-pulpit':1.0,'p-szachy':.5,'p-zdjecia':.96,'p-rysunki':1.4,'p-obrazki':1.8,'p-teatr':1.0,'p-rulon':.6,'p-mapa':1.36,'p-pingpong':2.74,'p-blat-m':1.76,'p-guma':.3,'s-korek':1.0,'s-plytki-blekit':1.2,'p-dywan':1,'p-ekran':.5,'p-obraz':.55,'p-brokat':.6,'p-adamaszek':.30,'p-rdza':.45,'p-lustro':2.4,'s-lastryko-prl':1.0,'p-ostroluk':.6,'p-plecionka':.36,'d-skaj':1,'p-zielen':.45,'p-skaj':.6,'p-obicie-siwe':.45,'b2-plecionka':.6,'s-plytki-prl':1.2,'s-czern':.6,'p-kratka-r':.75,'p-dywanik-a':1,'p-dywanik-b':1,'p-dywanik-c':1,'p-dywanik-s':1,'p-dywanik-n':1,'p-dywanik-p':1,'p-ceratka-b':.6,'p-ceratka-s':.6,'p-ceratka-p':.6,**{'s-plytki-'+x:1.2 for x in('szalwia','blekit','piasek')},**{'s-lastryko-'+x:1.0 for x in('szalwia','blekit','piasek')}})
BARWIONE=('emalia','lakier','ceramika','plastik','blacha','tkanina','plusz','skora','papier','lisc')   # szara, malowana tekstura × barwa części
WG_BARWY={40:'ceramika',46:'papier',41:'emalia'}   # domyślnie: porcelana → ceramika, papier → papier, reszta → emalia
_T=None
def techniki():
    global _T
    if _T is None:
        _T={}
        for f in sorted(os.listdir(KAT_+'tech')) if os.path.isdir(KAT_+'tech') else []:
            if f.endswith('.json'): _T.update(json.load(open(KAT_+'tech/'+f)))
    return _T
def technika(id,i,mt,kol):
    from baza2 import K
    if mt not in('kolory','metal'): return mt,(kol if kol is not None else 16) if mt=='lisc' else (kol if mt in BARWIONE else None)
    c=kol if kol is not None else {'kolory':24,'metal':22}[mt]; R=techniki().get(id,{}); nz=[k for k,v in K.items() if v==c]
    for k in ('#%d'%i,*[('metal:' if mt=='metal' else '')+n for n in nz],'metal' if mt=='metal' else '*'):
        if k in R: t=R[k]; return t,(c if t in BARWIONE else None)
    return ('blacha' if mt=='metal' else WG_BARWY.get(c,'emalia')),c
def _rzut2(Q,n,kier):   # wielokąt na własnej płaszczyźnie; v wzdłuż kier
    v=kier-n*(kier@n)
    if np.linalg.norm(v)<.15: a=np.eye(3)[int(np.argmin(np.abs(n)))]; v=a-n*(a@n)
    v/=np.linalg.norm(v); u=np.cross(v,n); return np.stack([Q@u,Q@v],1)
def rozwin(P,F,kat=38,kier=None,tylko_gladkie=False,it=25):   # -> [uv w metrach dla każdej ścianki]
    P=np.asarray(P,float); _,rep,inv=np.unique(np.round(P,5),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); G=[[int(inv[v]) for v in f] for f in F]; X=P[rep]; m=len(F)
    N=np.zeros((m,3)); A=np.zeros(m)
    for i,g in enumerate(G): q=X[g]; n=sum((np.cross(q[a]-q[0],q[(a+1)%len(g)]-q[0]) for a in range(len(g))),np.zeros(3)); l=np.linalg.norm(n); A[i]=l; N[i]=n/max(l,1e-12)
    w=np.ptp(P,axis=0); c0=P.mean(0)
    if kier is None: kier=np.eye(3)[int(np.argmax(w*[1,1.15,1]))]
    loc=[_rzut2(X[g],N[i],np.asarray(kier,float)) if A[i]>1e-11 else np.zeros((len(g),2)) for i,g in enumerate(G)]
    E={}
    for i,g in enumerate(G):
        if A[i]>1e-11:
            for a in range(len(g)): E.setdefault(tuple(sorted((g[a],g[(a+1)%len(g)]))),[]).append((i,a))
    S=[[] for _ in F]; lm=max(1e-9,w.max()); cg=np.cos(np.radians(kat))
    for (a,b),L in E.items():
        if len(L)!=2 or a==b: continue
        (i,p),(j,q)=L; gl=N[i]@N[j]>cg; mid=(X[a]+X[b])/2-c0; k=(2 if gl else 0)+np.linalg.norm(X[a]-X[b])/lm-.45*max(0,mid[2]/lm)-.3*max(0,-mid[1]/lm)+.4*(N[i]@N[j])
        if gl or not tylko_gladkie: S[i].append((k,j,p,q,gl)); S[j].append((k,i,q,p,gl))
    U=[None]*m; wsp=[]
    for r in np.argsort(-A):
        if U[r] is not None: continue
        U[r]=loc[r].copy(); H=[(-k,j,r,p,q,gl) for k,j,p,q,gl in S[r]]; heapq.heapify(H)
        while H:
            _,j,i,p,q,gl=heapq.heappop(H)
            if U[j] is not None: continue
            a0,a1=U[i][p],U[i][(p+1)%len(U[i])]; b0,b1=loc[j][(q+1)%len(loc[j])],loc[j][q]; da,db=a1-a0,b1-b0; f=np.arctan2(da[1],da[0])-np.arctan2(db[1],db[0]); M=np.array([[np.cos(f),np.sin(f)],[-np.sin(f),np.cos(f)]]); U[j]=(loc[j]-(b0+b1)/2)@M+(a0+a1)/2
            for k,l,pp,qq,g2 in S[j]:
                if U[l] is None: heapq.heappush(H,(-k,l,j,pp,qq,g2))
    # zszywanie: rogi, które po rozwinięciu prawie się schodzą na miękkiej krawędzi, stają się jednym punktem; ścianki zostają prawie sztywne
    of=np.cumsum([0]+[len(g) for g in G]); par=list(range(of[-1]))
    def z(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for (a,b),L in E.items():
        if len(L)!=2 or a==b: continue
        (i,p),(j,q)=L; n1,n2=len(G[i]),len(G[j])
        if N[i]@N[j]<cg: continue
        for (x,y) in (((i,p),(j,(q+1)%n2)),((i,(p+1)%n1),(j,q))):
            if np.linalg.norm(U[x[0]][x[1]]-U[y[0]][y[1]])<.22*min(np.sqrt(A[i]),np.sqrt(A[j]))+1e-6: par[z(of[x[0]]+x[1])]=z(of[y[0]]+y[1])
    gr=np.array([z(x) for x in range(of[-1])]); 
    if len(np.unique(gr))<of[-1]:
        _,gr=np.unique(gr,return_inverse=True); ile=np.bincount(gr); wg=np.concatenate([[np.sqrt(A[i])+1e-9]*len(g) for i,g in enumerate(G)]); C=np.concatenate(U); L_=[l-l.mean(0) for l in loc]; sw=np.bincount(gr,wg)
        for _ in range(it):
            T=np.stack([np.bincount(gr,C[:,k]*wg)/sw for k in (0,1)],1)[gr]
            for i in range(m):
                t=T[of[i]:of[i+1]]; c=t.mean(0); H=L_[i].T@(t-c); f=np.arctan2(H[0,1]-H[1,0],H[0,0]+H[1,1]); C[of[i]:of[i+1]]=L_[i]@np.array([[np.cos(f),np.sin(f)],[-np.sin(f),np.cos(f)]])+c
        C=np.stack([np.bincount(gr,C[:,k]*wg)/sw for k in (0,1)],1)[gr]; U=[C[of[i]:of[i+1]] for i in range(m)]
    return U
def rozjazd(P,F,uv,kat=38,s=1):   # łączna długość miękkich krawędzi, na których wzór przeskakuje [m]
    P=np.asarray(P,float); E={}; R=np.round(P,5); nn=[]
    for i,f in enumerate(F):
        q=P[f]; n=sum((np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0]) for a in range(len(f))),np.zeros(3)); l=np.linalg.norm(n); nn.append(n/max(l,1e-12))
        if l>1e-11:
            for a in range(len(f)): x,y=f[a],f[(a+1)%len(f)]; E.setdefault(frozenset((tuple(R[x]),tuple(R[y]))),[]).append((i,a,tuple(R[x])))
    d=0; c=np.cos(np.radians(kat))
    for k,L in E.items():
        if len(L)!=2 or len(k)<2: continue
        (i,a,x),(j,b,y)=L
        if nn[i]@nn[j]<c: continue
        n1,n2=len(uv[i]),len(uv[j]); u0,u1=np.array(uv[i][a]),np.array(uv[i][(a+1)%n1]); v0,v1=np.array(uv[j][b]),np.array(uv[j][(b+1)%n2]); 
        if x!=y: v0,v1=v1,v0
        g=max(np.abs((u0-v0+.5)%1-.5).max(),np.abs((u1-v1+.5)%1-.5).max())
        if g>.02: d+=np.linalg.norm(P[F[i][a]]-P[F[i][(a+1)%n1]])
    return d
def _lisc(P,F):  # liść: v od nasady do czubka, u w poprzek
    P=np.asarray(P,float); q=P-P.mean(0); V=np.linalg.svd(q,full_matrices=False)[2]; d=V[0]*(1 if (P[0]-P[len(P)//2])@V[0]<=0 else -1); b=V[1]; u,v=P@b,P@d; w=max(np.ptp(u),1e-6); h=max(np.ptp(v),1e-6); m=(u.max()+u.min())/2; return [[((u[i]-m)/w*.94+.5,(v[i]-v.min())/h*.96+.02) for i in f] for f in F]
def _wyprost(P,F,U): # ścianka zdeformowana przy zszywaniu (wąski rant, spód) wraca do własnego kształtu, w tym samym miejscu i kierunku
    O=[]
    for f,u in zip(F,U):
        q=P[f]; u=np.array(u,float); n=sum((np.cross(q[k]-q[0],q[(k+1)%len(f)]-q[0]) for k in range(len(f))),np.zeros(3)); s=np.linalg.norm(n)
        if s>1e-9:
            n/=s; k=int(np.argmax([np.linalg.norm(q[(i+1)%len(f)]-q[i]) for i in range(len(f))])); x=q[(k+1)%len(f)]-q[k]; x/=np.linalg.norm(x); y=np.cross(n,x); L=np.c_[(q-q[0])@x,(q-q[0])@y]
            J=np.linalg.lstsq(L-L.mean(0),u-u.mean(0),rcond=None)[0]; w=np.linalg.svd(J,compute_uv=0)
            if w[1]>0 and w[0]/max(w[1],1e-9)>1.8 or w[1]<=1e-9: a,_,b=np.linalg.svd(J); R_=a@b; R_=R_ if np.linalg.det(R_)>0 or np.linalg.det(J)<0 else a@np.diag([1,-1])@b; u=(L-L.mean(0))@R_+u.mean(0)
        O.append(u)
    return O
def _slojzgodny(P,F,A,B,prog=25): # czy rozwinięcie B prowadzi słój tak samo jak A (skośna krawędź potrafi obrócić deskę o 90 stopni)
    zl=po=0
    for f,a,b in zip(F,A,B):
        X=np.c_[P[f],np.ones(len(f))]; n=sum((np.cross(P[f[k]]-P[f[0]],P[f[(k+1)%len(f)]]-P[f[0]]) for k in range(len(f))),np.zeros(3)); s=np.linalg.norm(n)
        if s<1e-9: continue
        g=[np.linalg.lstsq(X,np.array(u,float),rcond=None)[0][:3,1] for u in (a,b)]; c=abs(g[0]@g[1])/max(1e-9,np.linalg.norm(g[0])*np.linalg.norm(g[1])); po+=s; zl+=s*(c<np.cos(np.radians(prog)))
    return zl<.05*po
def przygotuj(id,cz):   # czesci() -> czesci z właściwą techniką i gotowym UV
    import baza2 as B; O=[]
    for i,(P,F,mt,uv,kat,kol) in enumerate(cz):
        t,k=technika(id,i,mt,kol); P=np.asarray(P,float); F=[[int(v) for v in f] for f in F]
        if uv is not None and mt==t: O.append((P,F,t,uv,kat,k)); continue
        if t=='lisc': O.append((P,F,t,_lisc(P,F),kat,k)); continue
        s=KAFEL.get(t,1); w=np.ptp(P,axis=0).max(); z=1 if t in(*DRZEWA,'listwa','lastryko','beton','dywan') else 1. if w>.55 else .75 if w>.3 else .55 if w>.12 else .4; zi=np.abs(np.array([P.mean(0)@[3.7,9.1,5.3],P.mean(0)@[7.3,2.9,8.7]]))%1
        def R(): return [((u-c_)/(s*z)+0+zi).tolist() for u in U0]
        if t in DRZEWA:
            U1=B.slojeuv(P,F,'drewno'); d1=rozjazd(P,F,U1,kat)
            if d1>.05:
                U0=rozwin(P,F,kat,_os(P)); c_=np.concatenate(U0).mean(0); zi=np.array([.125+.25*(int(zi[0]*4)),zi[1]]); U2=R()
                if rozjazd(P,F,U2,kat)<d1*.6 and _slojzgodny(P,F,U1,U2): U1=U2
            O.append((P,F,t,U1,kat,k)); continue
        U0=_wyprost(P,F,rozwin(P,F,kat,_os(P))); c_=np.concatenate(U0).mean(0); O.append((P,F,t,R(),kat,k))
    return O
def _os(P):   # najdłuższy kierunek części
    q=P-P.mean(0); w=np.ptp(P,axis=0); o=np.argsort(-w); e=np.eye(3)[o[0]]
    if w[o[1]]<.45*w[o[0]]: d=np.linalg.svd(q,full_matrices=False)[2][0]; e=d if abs(d[o[0]])>.8 else e
    elif w[1]>.8*w[o[0]]: e=np.array([0,1.,0])
    return e
