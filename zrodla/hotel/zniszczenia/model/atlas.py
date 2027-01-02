# ATLAS RUINY: odpadający tynk, zacieki, mech i miękkie światło policzone dla każdej ściany osobno
# etapy: atlas.py A (karty elewacji), atlas.py W k n (zużycie, część k z n), atlas.py L (światło), atlas.py Z (zapis)
import pickle,json,sys,os,math,time,numpy as np,shapely
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom
from shapely.geometry import Point
from PIL import Image
from atlas_f import *
C='at/'; os.makedirs(C,exist_ok=True); CEL='../ruina4/'; W=4096; WB=2048; MAT=('plyty','beton','gladki','deski','kamien-w','stopnie'); t0=time.time()
E0=sys.argv[1]
def bryly():
    from siatka import glb,acc
    R=[]
    for f in('elewacja','dach'):
        j,b=glb(f'wyn/hotel-{f}.bin')
        for mi,m in enumerate(j['meshes']):
            for pi,p in enumerate(m['primitives']):
                V=acc(j,b,p['attributes']['POSITION']).astype(float); T=acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3); R.append((f,mi,pi,j['materials'][p['material']]['name'],V[T]))
    return R
def normy(Q): n=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]); l=np.linalg.norm(n,axis=1); return n/(l[:,None]+1e-12),l/2
if E0=='A':
    R=bryly(); KA=[]
    for r,(f,mi,pi,m,Q) in enumerate(R):
        if m not in MAT: continue
        N,a=normy(Q); ok=np.flatnonzero(a>1e-5)
        for k in karty(Q[ok],N[ok]): k['i']=ok[k['i']]; k['b']=r; KA.append(k)
    for k in KA: c=k['e']*(k['r'][0]+k['r'][2])/2+k['f']*(k['r'][1]+k['r'][3])/2+k['d']*k['n']; k['c']=c; k['g']=28 if c[1]<24 and c[2]>-9 and k['r'][3]<40 else 13.5
    H=pakuj(KA,W); print('kart elewacji',len(KA),'wysokość',H,'m2',round(sum(k['a'] for k in KA)))
    B=pickle.load(open('bufory.pkl','rb')); KB=[]
    for m,d in B.items():
        if m in('mebel','pret','szyba','lisc','lodyga','trawa','mech','z-stal','z-rdza'): continue
        Q=d['v'].reshape(-1,3,3).astype(float); N=d['n'][::3].astype(float)
        for k in karty(Q,N,.7): k['b']=m; k['g']=5; KB.append(k)
    HB=pakuj(KB,WB); print('kart wnętrz',len(KB),'wysokość',HB,'m2',round(sum(k['a'] for k in KB)),round(time.time()-t0)); pickle.dump((KA,H,KB,HB),open(C+'karty.pkl','wb'))
if E0=='W':
    nr,ile=int(sys.argv[2]),int(sys.argv[3]); KA,H,KB,HB=pickle.load(open(C+'karty.pkl','rb')); LI=pickle.load(open('lica.pkl','rb')); TAF=pickle.load(open('taf.pkl','rb'))
    def los(c,s): return np.modf(np.abs(np.sin(c@np.array([12.9898,78.233,37.719])+s*17.31)*43758.5453))[0]
    def komorki(P,a,s,sk=(1,1,1)):      # nieregularna siatka punktów w okolicy P; zwraca najbliższy punkt
        q=np.unique(np.floor(P*sk/a).astype(np.int32),axis=0); o=np.array([(i,j,k) for i in(-1,0,1) for j in(-1,0,1) for k in(-1,0,1)]); g=np.unique((q[:,None]+o[None]).reshape(-1,3),axis=0).astype(float); c=(g+.5+.84*(np.stack([los(g,s+i) for i in range(3)],1)-.5))*a; return c
    def szu(P,s): x,y,z=P.T; return np.sin(x*.19+1.7*np.sin(z*.13+s)+y*.11+s)*np.sin(y*.17+1.5*np.sin(x*.12+z*.14)+2*s)
    Wd=dict(fr=LI['fr'],le=LI['le'],pr=LI['pr'],pf=LI['pf'],pl=LI['pl'],wyk=None)
    def powod(c):      # szansa, że w tym miejscu tynk odpadł (układ hotelu)
        x,y,z=c.T; p=np.full(len(c),.030); pt=lambda u,v:shapely.points(u,v); fr=z<.9; le=x<.9; pr=x>24.3; od=np.full(len(c),99.)
        for m,a,u in((fr,('fr','pf'),x),(le&(z<22.7),('le','pl'),z),(pr,('pr',),z)):
            for n in a:
                if not LI[n].is_empty: od[m]=np.minimum(od[m],shapely.distance(LI[n],pt(u[m],y[m])))
        sz=x<.2; 
        for n,u in(('sz0',None),):
            m=sz&(z>21.8); 
            if m.any(): od[m]=np.minimum(od[m],np.hypot(np.hypot(x[m]+2,z[m]-23),(y[m]-8).clip(0)))
        p+=.62*np.exp(-od/1.5); p+=.40*np.exp(-(y+.6).clip(0)/1.1); p+=.34*np.exp(-np.abs(122.-y)/1.6)*(y<124)
        m=(y<66)&((z<.9)|(x<.9)); p[m]+=.34*np.exp(-(65.8-y[m])/1.9)
        nar=np.minimum.reduce([np.hypot(x-a,z-b) for a,b in((0,0),(25.2,0),(25.2,33.6),(0,33.6),(0,22.7))]); p+=.22*np.exp(-nar/.45)
        for t in OKR:
            pass
        d,_=DO.query(c,distance_upper_bound=2.); p+=.20*np.exp(-np.where(np.isfinite(d),d,9)/.42)
        return p*(.30+1.35*np.clip(.5+1.15*szu(c,3.),0,1))
    OKR=[]; RO=[]
    for t in TAF:      # dolne narożniki okien: tu stała woda
        for u in(t['b'][0]-.1,t['b'][2]+.1): RO.append(t['o']+u*t['eu']+np.array([0,1,0])*(t['b'][1]-.25) if abs(t['n'][1])<.1 else t['c'])
    DO=cKDTree(np.array(RO))
    # --- zacieki: mapa ściany, woda spływa z parapetów, spod pasa i z korony ---
    PX=14; rng=np.random.default_rng(8); MA={s:np.zeros((3,137*PX,46*PX),np.float32) for s in('f','l','p','t')}      # [brud, zieleń], u od -6
    def smuga(s,u,y,sz,dl,a,z=0.,wa=0):
        M=MA[s]; y0=int((y+1)*PX); n=int(dl*PX); f1,f2=rng.random(2)*6; kr=(rng.random()-.5)*.05
        for i in range(n):
            j=y0-i
            if j<0 or j>=M.shape[1]: continue
            t=i/n; c=u+6+kr*i/PX+.035*math.sin(i/PX*1.3+f1)+.02*math.sin(i/PX*3.1+f2); w=sz*(1-.62*t)*(.85+.25*math.sin(i/PX*2.2+f2)); A=a*(1-t)**.75*min(1,(i+1)/2); x0=int((c-w*1.4)*PX); x1=int((c+w*1.4)*PX)+2; x0=max(x0,0)
            if x1<=x0: continue
            xx=(np.arange(x0,x1)+.5)/PX-c; g=A*np.clip(1.35*(1-(np.abs(xx)/w)**1.6),0,1); M[wa,j,x0:x1]=np.maximum(M[wa,j,x0:x1],g[:max(0,M.shape[2]-x0)]); 
            if z: M[1,j,x0:x1]=np.maximum(M[1,j,x0:x1],z*g[:max(0,M.shape[2]-x0)])
    for t in TAF:
        n=t['n']; x,y,z=t['c']; s='f' if n[2]<-.9 and z<1 else 't' if n[2]>.9 and z>33 else 'l' if n[0]<-.9 and x<1 else 'p' if n[0]>.9 and x>24 else None
        if not s or abs(n[1])>.1: continue
        k=0 if s in'ft' else 2; U=[(t['o']+u*t['eu'])[k] for u in(t['b'][0],t['b'][2])]; a_,b_=min(U),max(U); yy=t['c'][1]-(t['b'][3]-t['b'][1])/2-.06
        for u in(a_+.02,b_-.02):
            if rng.random()<.62: smuga(s,u,yy,.05+.07*rng.random(),.9+rng.exponential(1.1),.60+.4*rng.random())
        for _ in range(rng.poisson(.7*(b_-a_))): smuga(s,a_+(b_-a_)*rng.random(),yy,.04+.05*rng.random(),.3+rng.exponential(.5),.3+.4*rng.random())
    def okap(s,a_,b_,y,co,sz,dl,a,zi):
        u=a_
        while u<b_:
            k=rng.integers(1,4); 
            for _ in range(k): smuga(s,u+rng.random()*1.1,y,sz*(.5+rng.random()),dl*(.25+rng.exponential(.55)),a*(.5+.6*rng.random()),zi if rng.random()<.28 else 0)
            u+=co*(.5+1.2*rng.random())
    # łączenia wielkich płyt: brud trzyma się szczeliny odcinkami i spływa z niej nierównymi językami
    for s,a_,b_ in(('f',0,25.2),('l',0,22.6),('p',0,33.6),('t',0,25.2)):
        for p in range(1,34):
            y=p*3.6
            if 65<y<69.5: continue
            u=a_+rng.random()*4
            while u<b_:
                l=1.2+rng.exponential(2.6); e=min(u+l,b_); x0,x1=int((u+6)*PX),int((e+6)*PX); tt=np.linspace(0,1,max(x1-x0,1)); A=(.30+.38*rng.random())*np.clip(np.sin(tt*3.14)*2.2,0,1)*(.75+.25*np.sin(tt*l*5+u)); j0=int((y+1)*PX)
                for dj,w_ in((1,.5),(0,1.),(-1,.85),(-2,.45)): M=MA[s]; q=M[0,j0+dj,x0:x1]; np.maximum(q,(A*w_)[:len(q)],out=q)
                for _ in range(rng.poisson(l*.75)): smuga(s,u+(e-u)*rng.random(),y,.05+.10*rng.random(),.25+rng.exponential(.55),.25+.35*rng.random())
                u=e+rng.exponential(4.2)
    for s,a_,b_ in(('f',0,25.2),('l',0,22.6),('p',0,8.)): okap(s,a_,b_,65.95,2.3,.17,4.6,.62,.55)
    for s,a_,b_ in(('f',0,25.2),('l',0,22.6),('p',0,33.6),('t',0,25.2)): okap(s,a_,b_,122.3,2.6,.20,6.,.60,.45)
    okap('l',22.8,30,133.9,1.8,.2,6.,.55,.3); okap('f',6.5,18.5,4.45,.8,.09,.7,.6,0)
    for u,y in((3.1,40.),(20.2,52.),(22.6,58.)): smuga('f',u,y,.22,9,.55,.6)
    # --- 50 lat smogu i kwaśnych deszczów ---
    for s,a_,b_ in(('f',0,25.2),('l',0,22.6),('p',0,33.6),('t',0,25.2)):      # długie czarne języki spod korony i pasa
        okap(s,a_,b_,122.3,1.5,.34,17.,.95,.10); okap(s,a_,b_,122.3,.8,.12,7.,.90,0); okap(s,a_,b_,65.9,1.5,.30,13.,.95,.10); okap(s,a_,b_,65.9,.7,.10,5.,.9,0)
        for p in range(1,34):
            for _ in range(rng.poisson((b_-a_)*.16)): smuga(s,a_+(b_-a_)*rng.random(),p*3.6,.07+.16*rng.random(),1.2+rng.exponential(2.2),.45+.45*rng.random())
    okap('l',22.8,30,133.9,1.1,.34,20.,.95,.1); okap('f',6.5,18.5,4.45,.45,.10,.8,.85,0)
    for t in TAF:      # sadza i rdza z ram okien
        n=t['n']; x,y,z=t['c']; s='f' if n[2]<-.9 and z<1 else 't' if n[2]>.9 and z>33 else 'l' if n[0]<-.9 and x<1 else 'p' if n[0]>.9 and x>24 else None
        if not s or abs(n[1])>.1: continue
        k=0 if s in'ft' else 2; U=[(t['o']+u*t['eu'])[k] for u in(t['b'][0],t['b'][2])]; a_,b_=min(U),max(U); yy=t['c'][1]-(t['b'][3]-t['b'][1])/2-.06
        for _ in range(1+rng.poisson(1.6*(b_-a_))): smuga(s,a_+(b_-a_)*rng.random(),yy,.06+.13*rng.random(),.7+rng.exponential(1.5),.55+.4*rng.random())
        for u in(a_+.05,b_-.05):
            if rng.random()<.42: smuga(s,u,yy,.035+.05*rng.random(),.5+rng.exponential(1.2),.5+.45*rng.random(),wa=2)
    for s,nn in(('f',('fr','pf')),('l',('le','pl')),('p',('pr',))):      # rdza z prętów: spływa z dolnych brzegów wyrw
        for n_ in nn:
            for g in getattr(LI[n_],'geoms',[LI[n_]]):
                if g.is_empty: continue
                L=g.exterior.length
                for d in np.arange(rng.random(),L,.75):
                    q=g.exterior.interpolate(d)
                    if not g.contains(Point(q.x,q.y-.15)): smuga(s,q.x,q.y+.05,.04+.09*rng.random(),.8+rng.exponential(1.9),.55+.4*rng.random(),wa=2); rng.random()<.5 and smuga(s,q.x+.2,q.y,.1+.15*rng.random(),1.5+rng.exponential(2.2),.6)
    for s,a_,b_ in(('f',0,25.2),('l',0,22.6),('p',0,33.6),('t',0,25.2)):
        for _ in range(16): smuga(s,a_+(b_-a_)*rng.random(),rng.choice([122.2,65.8,122.2,rng.integers(4,32)*3.6]),.05+.07*rng.random(),2+rng.exponential(3.),.5+.4*rng.random(),wa=2)
    MA={k:gaussian_filter(v,(0,1.2,.45)) for k,v in MA.items()}
    # sadza: chmury rozciągnięte w pionie, w nich smugi, które wypłukał deszcz
    def sza(sy,sx): q=gaussian_filter(rng.standard_normal((137*PX,46*PX)),(sy*PX,sx*PX),mode='wrap'); return (q/q.std()).astype(np.float32)
    SAD={}
    for s in 'flpt':
        yy=(np.arange(137*PX)/PX-1)[:,None]; c_=1.05*sza(6.,1.7)+.55*sza(1.1,.55); sm=sza(4.5,.16); dr=sza(.32,.20); okd=np.exp(-((122.3-yy).clip(0))/5.)*(yy<122.4)+.9*np.exp(-((65.9-yy).clip(0))/4.)*(yy<66)+.75*np.exp(-(yy+.6).clip(0)/5.)
        q=.21+.155*c_+.33*okd+.07*sm*(1+.6*c_)+.045*dr-.16*np.clip(sm-1.0,0,1.5); SAD[s]=np.clip(q,0,.92).astype(np.float32)
    X=np.zeros((H,W,3),np.uint8); Z=np.zeros((H,W),np.uint8); RD_=np.zeros((H,W),np.uint8); por=np.argsort([-k['w']*k['h'] for k in KA]); px=0
    for q in por[nr::ile]:
        k=KA[q]; SS=2; kk=dict(k); g=k['g']; pad=2; XX=(np.arange(k['w']*SS)+.5)/SS; YY=(np.arange(k['h']*SS)+.5)/SS; U,V=np.meshgrid((XX-pad-.5)/g+k['r'][0],(YY-pad-.5)/g+k['r'][1]); P=(U[...,None]*k['e']+V[...,None]*k['f']+k['d']*k['n']).reshape(-1,3); P=np.c_[P[:,0]+12.5,P[:,1],-P[:,2]]; px+=len(P)
        if k['a']<.02: X[k['y']:k['y']+k['h'],k['x']:k['x']+k['w']]=(255,255,0); continue
        sk=np.array([1,.72,1]); Pp=P[::max(1,len(P)//60000)] if len(P)>60000 else P
        q_=np.array([P.min(0),P.max(0)]); c1=komorki(Pp+0,.40,1.); _,i1=cKDTree(c1).query(P,workers=1); c2=komorki(c1*sk,1.45,2.)/sk; c2_=c2*sk; _,i2=cKDTree(c2_).query(c1*sk+ (np.stack([los(c1,7+i) for i in range(3)],1)-.5)*.10); pr=powod(c2); R=los(c2,5.); odp=R<pr; gl=los(c2,6.)<.30
        f=odp[i2]; fl=f[i1].reshape(U.shape); zost=~fl
        def sdf(M): return (edt(M)-edt(~M))/SS/g if M.any() and (~M).any() else np.full(M.shape,1. if M.all() else -1.)
        s1=sdf(zost); c3=komorki(Pp,.55,9.); _,i3=cKDTree(c3).query(P); cb=los(c3,4.); _,ib=cKDTree(c2_).query(c3*sk); glM=(gl&odp)[ib][i3].reshape(U.shape)&(cb[i3].reshape(U.shape)<.62)&(s1<-.05); s2=sdf(~glM)
        ds=lambda a:a.reshape(k['h'],SS,k['w'],SS).mean((1,3)); en=lambda a:np.clip(np.round((.5+ds(a)/.6)*255),0,255).astype(np.uint8)
        # zaciek i mech
        pc=P.reshape(*U.shape,3)[::SS,::SS]; x,y,z=pc[...,0],pc[...,1],pc[...,2]; n=k['n']; st=np.zeros(x.shape); zi=np.zeros(x.shape)
        if abs(n[1])<.6:
            cx,cz=np.median(x),np.median(z); s='f' if cz<.6 and -.5<cx<25.7 else 'l' if cx<.6 else 'p' if cx>24.6 and cx<25.6 and cz<33 else 't' if cz>33 and cx<25.6 else None
            if s:
                u=x if s in'ft' else z; a=np.clip(((u+6)*PX).astype(int),0,46*PX-1); b=np.clip(((y+1)*PX).astype(int),0,137*PX-1); bok=(abs(n[0])>.7)==(s in'ft'); st=MA[s][0][b,a]*(.55 if bok else 1); zi=MA[s][1][b,a]*(.5 if bok else 1)
            sz=szu(np.stack([x*9,y*9,z*9],-1).reshape(-1,3),1.).reshape(x.shape); zi=np.maximum(zi,np.clip(1.15-(y+.6)/(.55+.45*sz),0,1)*.9); st=np.maximum(st,.5*np.clip(1-(y+.6)/1.4,0,1))
        elif n[1]>.5: a=szu(np.stack([x*4,y,z*4],-1).reshape(-1,3),2.).reshape(x.shape)+.45*szu(np.stack([x*13,y,z*13],-1).reshape(-1,3),5.).reshape(x.shape); zi=np.clip((a-.05)*3,0,1)*.8
        rd=np.zeros(x.shape)
        if abs(n[1])<.6:      # także skorupy wind, tylna wieża i wysunięcie: ta sama sadza, przesunięta
            if s: rd=MA[s][2][b,a]*(.5 if bok else 1)
            s_='f' if n[2]<-.7 else 't' if n[2]>.7 else 'l' if n[0]<0 else 'p'; uu=(x if abs(n[2])>.7 else z)+6+(0 if s else 13.7); a2=(uu*PX).astype(int)%(46*PX); b2=np.clip(((y+1)*PX).astype(int),0,137*PX-1); sd=SAD[s_][b2,a2]; st=np.clip(np.maximum(st*1.12,sd)+.30*np.minimum(st,sd),0,1)
            rz=los(np.c_[np.floor(x*13.5).ravel(),np.floor(y*13.5).ravel(),np.floor(z*13.5).ravel()],3.).reshape(x.shape); st=np.clip((np.floor(st*9+.35+.5*rz))/9,0,1)
        elif n[1]>.5: st=np.maximum(st,np.clip(.30+.22*szu(np.stack([x*3,y,z*3],-1).reshape(-1,3),7.).reshape(x.shape),0,1))
        else: st=np.maximum(st,.42)
        sl=np.s_[k['y']:k['y']+k['h'],k['x']:k['x']+k['w']]; RD_[sl]=np.clip(rd*255,0,255).astype(np.uint8); X[sl]=np.stack([en(s1),en(s2),np.clip(st*255,0,255).astype(np.uint8)],-1); Z[sl]=np.clip(zi*255,0,255).astype(np.uint8)
    np.savez_compressed(C+f'zuz-{nr}.npz',X=X,Z=Z,RD=RD_); print('część',nr,'punktów',px,'s',round(time.time()-t0))
if E0=='L':
    KA,H,KB,HB=pickle.load(open(C+'karty.pkl','rb')); B=pickle.load(open('bufory.pkl','rb')); R=bryly(); s=90.
    EL=[Q for f,_,_,m,Q in R if m not in('woda',)]; BU=[(m,d['v'].reshape(-1,3,3).astype(float)) for m,d in B.items() if m not in('pret','szyba')]; ZI=np.array([t for a,b_,c_,d_ in((-s,s,-12.6,s),(-s,s,-s,-22.6),(-s,-5.3,-22.6,-12.6),(3.4,s,-22.6,-12.6)) for t in([[a,-.6,c_],[b_,-.6,d_],[b_,-.6,c_]],[[a,-.6,c_],[a,-.6,d_],[b_,-.6,d_]])],float); T=np.concatenate(EL+[q for _,q in BU]+[ZI]); S_=Swiatlo(T); print('przesłony',len(T),flush=True)
    N,a=normy(T); c=T.mean(1); n1=S_.licz(c+N*.01,N,20); n2=S_.licz(c-N*.01,-N,20); odb=np.maximum(n1,n2); S_.odb=odb; odb=np.maximum(S_.licz(c+N*.01,N,20,ziarno=1),S_.licz(c-N*.01,-N,20,ziarno=2)); S_.odb=odb; print('odbicie',round(time.time()-t0),flush=True)
    def dziura(P):      # hol: światło z dziury nad zawalonymi windami na końcu pasażu (dalej niż sięga model)
        x,y,z=P[:,0]+12.5,P[:,1],-P[:,2]; pk=(y>-.1)&(y<3.4)&(z>.25)&(z<33.4)&(x>.35)&(x<24.9)&((x<7.1)|(x>17.9)|(z>29.85)|((x>14.45)&(z>22.65))); dp=np.where(x<12.5,np.hypot(x-6.6,z-15.4),np.hypot(x-18.4,z-15.4)); d33=np.hypot(x-1.8,z-25.); p33=(y>118.6)&(y<122.2)&(x>.36)&(x<10.8)&(z>22.6)&(z<29.8); dod_=np.where(pk,.17+.42*np.exp(-(dp/4.2)**2)+.16*np.exp(-np.minimum(np.abs(24.8-x),z)/3.),0.)+np.where(p33,.12+.45*np.exp(-(d33/3.2)**2),0.); w=~pk&(x>-4)&(x<17.8)&(z>.4)&(z<29.8)&(y<7.3)&(y>-3.7); d=np.sqrt((x-1.2)**2+((y-1.6)*.8)**2+(z-25.5)**2); ko=(z>22.6)|(x>7.2); return dod_+np.where(w&ko,(y>-.3)*((1.35*np.exp(-(d/5.6)**2)+.50*np.exp(-(np.hypot(x-9.5,z-25.)/7.5)**2))*np.clip((z-15)/7.5,0,1)+.28*np.exp(-(z-.3)/9.)+.20)+(y<=-.3)*(.05+.42*np.exp(-np.minimum(np.hypot(x-9.9,z-14.9),np.hypot(x-9.5,z-20.1))**2/3.6)),0.)+np.where((y>7.25)&(y<28.7)&(x>.35)&(x<24.9)&(z>.32)&(z<7.)&(x<9.),.30*np.exp(-((z-.5)/4.2)**2),0.)   # okna kadru 3: jasne niebo wpada głębiej
    def mapa(K,Hh,Wd,st0,ile,Qs):
        M=np.zeros((Hh,Wd),np.float32); PP=[];NN=[];ID=[]; SI=[]
        for i,k in enumerate(K):
            st=max(1,int(round(st0*k['g']))); U,V,P=siatka_(k,st); u=Qs(k)@k['e'],Qs(k)@k['f']; G=shapely.union_all(shapely.polygons(np.stack(u,2)).tolist(),grid_size=.001) if len(k['i'])>1 else shapely.polygons(np.stack(u,2))[0]; G=shapely.buffer(G,-.012) if k['a']>.3 else G; m=shapely.contains_xy(G,U,V)
            if not m.any():
                p=shapely.point_on_surface(G if not G.is_empty else shapely.polygons(np.stack(u,2))[0]); P=(p.x*k['e']+p.y*k['f']+k['d']*k['n'])[None,None]; m=np.ones((1,1),bool); 
            SI.append((st,m,P.shape[:2])); PP.append(P[m]); NN.append(np.broadcast_to(k['n'],(m.sum(),3))); ID.append(m.sum())
        PP=np.concatenate(PP);NN=np.concatenate(NN); L=S_.licz(PP,NN,ile)+dziura(PP); print('punktów',len(PP),round(time.time()-t0),flush=True); o=0
        for k,(st,m,sh),n in zip(K,SI,ID):
            A=np.zeros(sh); A[m]=L[o:o+n]; o+=n
            if not m.all(): ix=edt(~m,return_distances=False,return_indices=True); A=A[tuple(ix)]
            if min(sh)>2: A=gaussian_filter(A,.75,mode='nearest')
            if sh!=(k['h'],k['w']):
                yy=np.clip((np.arange(k['h'])-(st-1)/2)/st,0,sh[0]-1); xx=np.clip((np.arange(k['w'])-(st-1)/2)/st,0,sh[1]-1); y0=np.floor(yy).astype(int);x0=np.floor(xx).astype(int); y1=np.minimum(y0+1,sh[0]-1);x1=np.minimum(x0+1,sh[1]-1); fy=(yy-y0)[:,None];fx=(xx-x0)[None]; A=(A[y0][:,x0]*(1-fx)+A[y0][:,x1]*fx)*(1-fy)+(A[y1][:,x0]*(1-fx)+A[y1][:,x1]*fx)*fy
            M[k['y']:k['y']+k['h'],k['x']:k['x']+k['w']]=A
        return M
    CO=sys.argv[2]
    if CO=='A': pickle.dump(mapa(KA,H,W,.20,56,lambda k:R[k['b']][4][k['i']]),open(C+'swA.pkl','wb')); print('światło A',round(time.time()-t0)); sys.exit()
    LB=mapa(KB,HB,WB,.19,64,lambda k:B[k['b']]['v'].reshape(-1,3,3)[k['i']].astype(float))
    WIE={}
    for m,d in B.items():
        if m in('pret','szyba'): continue
        P=d['v'].astype(float); N=d['n'].astype(float); c=np.repeat(P.reshape(-1,3,3).mean(1),3,0); Q=P+(c-P)*.15; kl=np.round(np.c_[Q*8,N*4]); _,pi,inv=np.unique(kl,axis=0,return_index=True,return_inverse=True); WIE[m]=(S_.licz(Q[pi],N[pi],40)+dziura(Q[pi]))[inv.ravel()]
    pickle.dump((LB,WIE),open(C+'swB.pkl','wb')); print('światło B',round(time.time()-t0))
if E0=='Z':
    import struct,gzip,glob; from siatka import glb,acc
    KA,H,KB,HB=pickle.load(open(C+'karty.pkl','rb')); LA=pickle.load(open(C+'swA.pkl','rb')); LB,WIE=pickle.load(open(C+'swB.pkl','rb')); X=np.zeros((H,W,3),np.uint8); ZI=np.zeros((H,W),np.uint8); RZ=np.zeros((H,W),np.uint8)
    for f in glob.glob(C+'zuz-*.npz'): d=np.load(f); X=np.maximum(X,d['X']); ZI=np.maximum(ZI,d['Z']); RZ=np.maximum(RZ,d['RD'])
    en=lambda L:np.clip(np.sqrt(L.clip(0)/1.25)*255,0,255).astype(np.uint8)
    Image.fromarray(X).save(CEL+'tr/zuzycie.webp',lossless=True,quality=40,method=3); h2=(H+1)//2; Lp=Image.fromarray(en(LA)).resize((W//2,h2),Image.BOX); Zp=Image.fromarray(ZI).resize((W//2,h2),Image.BOX); Image.merge('RGB',(Lp,Zp,Image.fromarray(RZ).resize((W//2,h2),Image.BOX))).save(CEL+'tr/swiatlo.webp',quality=92,method=4); Image.fromarray(en(LB)).convert('RGB').save(CEL+'tr/swiatlo-w.webp',quality=86,method=4)
    print({f:os.path.getsize(CEL+'tr/'+f)//1000 for f in('zuzycie.webp','swiatlo.webp','swiatlo-w.webp')},X.shape,LB.shape)
    # elewacja i dach: druga para współrzędnych (atlas) i gęstość karty
    r=0; GA={}
    for k in KA: GA.setdefault(k['b'],[]).append(k)
    for f in('elewacja','dach'):
        j,b=glb(f'wyn/hotel-{f}.bin'); bufs=[]; views=[]; na=[]; roz=[0]
        def dod(a,**q): d=a.tobytes(); d+=b'\0'*(-len(d)%4); views.append(dict(buffer=0,byteOffset=roz[0],byteLength=len(d),**q)); bufs.append(d); roz[0]+=len(d); return len(views)-1
        st=j['bufferViews']
        for im in [q for q in j.get('images',[]) if 'bufferView' in q]: v=st[im['bufferView']]; im['bufferView']=dod(np.frombuffer(b,np.uint8,v['byteLength'],v.get('byteOffset',0)))
        for m in j['meshes']:
            for p in m['primitives']:
                A={k:acc(j,b,i) for k,i in p['attributes'].items()}; ix=acc(j,b,p['indices'])[:,0].astype(int); R_={k:v[ix] for k,v in A.items()}; Q=R_['POSITION'].astype(float); U=np.zeros((len(ix),2),np.float32); G=np.zeros((len(ix),1),np.float32)
                for k in GA.get(r,[]): t=(k['i'][:,None]*3+np.arange(3)).ravel(); u,v=uv_(k,Q[t]); U[t]=np.c_[u/W,v/H]; G[t]=k['g']
                r+=1; R_['TEXCOORD_1']=U; R_['_GES']=G; kl=np.concatenate([np.ascontiguousarray(v).view(np.uint8).reshape(len(ix),-1) for v in R_.values()],1); _,pi,inv=np.unique(kl,axis=0,return_index=True,return_inverse=True); p['attributes']={}
                for k,v in R_.items():
                    v=v[pi]; ct={np.dtype(np.float32):5126,np.dtype(np.uint8):5121,np.dtype(np.int8):5120}[v.dtype]; c=v.shape[1]; nn=ct!=5126; 
                    if ct==5120 and c==3: bv=dod(np.c_[v,np.zeros(len(v),np.int8)],byteStride=4)
                    else: bv=dod(np.ascontiguousarray(v))
                    na.append(dict(bufferView=bv,componentType=ct,count=len(v),type='SCALAR' if c==1 else 'VEC%d'%c,**({'normalized':True} if nn else {}),**(dict(min=v.min(0).tolist(),max=v.max(0).tolist()) if k=='POSITION' else {}))); p['attributes'][k]=len(na)-1
                na.append(dict(bufferView=dod(inv.ravel().astype(np.uint32)),componentType=5125,count=len(ix),type='SCALAR')); p['indices']=len(na)-1
        d=b''.join(bufs); j['accessors']=na; j['bufferViews']=views; j['buffers']=[dict(byteLength=len(d))]; js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(CEL+f'hotel-{f}.bin','wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(d))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(d),b'BIN\0')+d)
    # wnętrza, gruz, meble, szyby
    B=pickle.load(open('bufory.pkl','rb')); J={}; b=b''; tot=0; GB={}
    for k in KB: GB.setdefault(k['b'],[]).append(k)
    for m,d in B.items():
        n=len(d['v']); tot+=n//3; sw=np.where((np.abs(d['v'][:,0])<12)&(d['v'][:,2]<-.5)&(d['v'][:,2]>-41)&(d['v'][:,1]<122),.20,.55) if m=='pret' else np.ones(n) if m=='szyba' else WIE[m]; sw=np.sqrt(sw.clip(0)/1.25); U2=np.zeros((n,2),np.uint16)
        for k in GB.get(m,[]): t=(k['i'][:,None]*3+np.arange(3)).ravel(); u,v=uv_(k,d['v'][t].astype(float)); U2[t]=np.round(np.c_[u/WB,v/HB]*65535).clip(1,65535)
        v=np.round(d['v']*200).clip(-32767,32767).astype(np.int16); v=np.c_[v,d['g'].astype(np.int16)]; nr=np.c_[np.round(d['n']*127).astype(np.int8),np.zeros(n,np.int8)]; kol=np.c_[np.round(d['k'].clip(0,1)*255),np.round(sw.clip(0,1)*255)].astype(np.uint8); u=d['u'].astype(np.float32); u=u-np.repeat(np.floor(u.reshape(-1,3,2).min(1)),3,0); uv=np.round(u*1024).clip(0,65535).astype(np.uint16)
        R_=np.concatenate([np.ascontiguousarray(a).view(np.uint8).reshape(n,-1) for a in(v,nr,kol,uv,U2)],1); Y,inv=np.unique(R_,axis=0,return_inverse=True); i=inv.ravel().astype(np.uint32); J[m]=dict(o=len(b),n=len(Y),i=len(b)+Y.size,ni=len(i)); b+=Y.tobytes()+i.tobytes()
    open(CEL+'ruina.bin','wb').write(gzip.compress(b,9)); json.dump(J,open(CEL+'ruina.json','w'),separators=(',',':')); HT=json.load(open('hol_t.json'))
    for m in J:
        if m.startswith('s-'): Image.open('../tek/t/'+m+'.png').convert('RGB').resize((96,96),Image.BOX).save(CEL+f'tr/{m}.png')
        if m in HT: q=Image.open(HT[m]).convert('RGB'); s=max(1,max(q.size)/(768 if m=='h-mozaika' else 256)); q.resize((round(q.width/s),round(q.height/s)),Image.BOX).save(CEL+f'tr/{m}.png')
    print('trójkątów',tot,'MB',round(len(b)/1e6,1),'spakowane',round(os.path.getsize(CEL+'ruina.bin')/1e6,1))
if E0=='O':      # kafel odprysków dla ścian w pokojach: duże, kanciaste płaty i łagodne zacieki
    n=512; rng=np.random.default_rng(12); tor=lambda p:np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); yy,xx=np.mgrid[:n,:n]; P=np.c_[(xx.ravel()+.5)/n,(yy.ravel()+.5)/n]
    def chm(m,z_): g=rng.random((m,m)); q=gaussian_filter(np.tile(np.kron(g,np.ones((n//m+1,n//m+1)))[:n,:n],(3,3)),n/m*z_)[n:2*n,n:2*n]; return (q-q.mean())/q.std()
    f=chm(5,.45)+.55*chm(13,.45); a=rng.random((1500,2)); krz=P+np.c_[chm(40,.4).ravel(),chm(40,.4).ravel()]*.006; _,i=cKDTree(tor(a)).query(krz%1); i%=1500; ca=(a*n).astype(int)%n; w=f[ca[:,1],ca[:,0]]+rng.normal(0,.42,1500); fl=(w>.78)[i].reshape(n,n); T=np.tile(~fl,(3,3)); s=((edt(T)-edt(~T))/n*5)[n:2*n,n:2*n]; ple=np.clip(.5+.28*(chm(4,.5)+.5*chm(11,.5)),0,1); z=np.zeros((n,n))
    for _ in range(13):
        x,l,w_=rng.random()*n,rng.integers(120,420),rng.uniform(3,9); y0=rng.integers(0,n)
        for q in range(l): d=np.abs((np.arange(n)-x+n/2)%n-n/2); z[(y0+q)%n]=np.maximum(z[(y0+q)%n],np.clip(1.3-(d/w_)**2,0,1)*(1-q/l))
    Image.fromarray(np.stack([np.clip((.5+s/.8)*255,0,255),z*255,ple*255],-1).astype(np.uint8)).save(CEL+'tr/odpryski.png')
