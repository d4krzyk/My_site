# dane do chodzenia: pomieszczenia (parter, pierwsze piętro, dach), mapy prześwitu, przejścia, wybrane modele i tekstury
import json,pickle,math,base64,re,os,sys
import numpy as np
from scipy.ndimage import distance_transform_edt as edt
from PIL import Image
S='/tmp/claude-0/s/111232509825/scratchpad/'; W=S+'chodh/www/'; Q=.10
A=json.load(open(S+'pok/pokoje.json')); PI={'0':'Parter','1':'Pierwsze piętro','D':'Dach'}
R={}; 
for k,n in PI.items():
    for r in [g for g in A if g[0]==n][0][1]:
        if r['id']!='hol': R[r['id']]=(k,r)
B={**pickle.load(open(S+'test/d/b-V2.pkl','rb')),**pickle.load(open(S+'test/d/b-P1.pkl','rb'))}
PL=re.compile(r'dywan|chodnik|wycieraczka|mata$|plafon|woda_b|dach_|zyrandol|brodzik|boaz_sch|^p_schody$|kratka')
NAZ={'szatnia':'Szatnia','schody':'Schody','p_schody_1':'Schody','winda_1':'Winda','winda_2':'Winda','d_dach':'Dach','p_hol':'Hol piętra','hol':'Hol'}
def raster(T,G,x0,z0):   # trójkąty (n,3,2) na siatkę: próbkowanie gęste
    nz,nx=G.shape; e=np.max([np.linalg.norm(T[:,a]-T[:,b],axis=1) for a,b in((0,1),(1,2),(0,2))],0); m=e<Q*.8   # drobne trójkąty: wystarczą wierzchołki
    p=T[m].reshape(-1,2); i=((p[:,0]-x0)/Q).astype(int); j=((p[:,1]-z0)/Q).astype(int); k=(i>=0)&(j>=0)&(i<nx)&(j<nz); G[j[k],i[k]]=True; T=T[~m]
    for t in T:
        L=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1])); n=max(1,int(math.ceil(L/(Q*.45))))
        if n>400: n=400
        a,b=np.meshgrid(np.arange(n+1),np.arange(n+1)); k=(a+b)<=n; a=a[k]/n; b=b[k]/n
        P=t[0]+np.outer(a,t[1]-t[0])+np.outer(b,t[2]-t[0]); i=((P[:,0]-x0)/Q).astype(int); j=((P[:,1]-z0)/Q).astype(int); m=(i>=0)&(j>=0)&(i<nx)&(j<nz); G[j[m],i[m]]=True
def tnij(V,F,y0,y1):   # trójkąty mające coś w wysokości y0..y1
    T=V[F]; lo=T[:,:,1].min(1); hi=T[:,:,1].max(1); return T[(hi>y0)&(lo<y1)]
def zapisz(G,x0,z0):   # prześwit w cm (0 = zajęte)
    d=edt(np.pad(~G,1,constant_values=False))[1:-1,1:-1]*Q-.05; d[G]=0; return dict(x0=round(x0,3),z0=round(z0,3),w=int(G.shape[1]),h=int(G.shape[0]),g=base64.b64encode(np.clip(d*100,0,255).astype(np.uint8).tobytes()).decode())
N_={'n':(0,-1),'s':(0,1),'w':(-1,0),'e':(1,0)}
DR=[]   # wszystkie przejścia pomieszczeń: (miejsce, piętro, środek, normalna na zewnątrz, szerokość, rodzaj)
for id,(k,r) in R.items():
    for w in r['S']:
        for h in w['h']:
            if h[4] in 'dkpq' and h[2]<.2:
                m=(h[0]+h[1])/2; n=N_[w['s']]; p=(m,w['c']) if w['s'] in 'ns' else (w['c'],m); DR.append(dict(m=id,k=k,p=p,n=n,sz=h[1]-h[0],r=h[4],wy=h[3]))
WYJ={id:[] for id in [*R,'hol']}
def para(a,b): return a['k']==b['k'] and abs(a['n'][0]+b['n'][0])+abs(a['n'][1]+b['n'][1])<.1 and math.hypot(a['p'][0]-b['p'][0],a['p'][1]-b['p'][1])<.75
uz=set()
def wy(a,do,cel,**o): WYJ[a['m']].append(dict(p=[round(v,3) for v in a['p']],n=list(a['n']),sz=round(a['sz'],3),do=do,d2=cel,**o))
ZEW={('bagaz','s'),('dostawy','s'),('p_hol','s16'),('d_dach','s16')}
for i,a in enumerate(DR):
    b=[q for q in DR if q is not a and para(a,q)]
    if b: wy(a,b[0]['m'],[round(v,3) for v in b[0]['p']]); continue
    s={(0,1):'s',(0,-1):'n',(1,0):'e',(-1,0):'w'}[a['n']]; x,z=a['p']
    if a['k']=='0':
        if z>33 : continue
        if a['m'].startswith('winda'): wy(a,'^',None); continue
        # drugie skrzydło leży w holu
        d=dict(a,m='hol',p=(x+a['n'][0]*.30,z+a['n'][1]*.25),n=(-a['n'][0],-a['n'][1])); wy(a,'hol',[round(v,3) for v in d['p']]); wy(d,a['m'],[round(v,3) for v in a['p']],r=a['r'],wy=a['wy']); continue
    if x<.6 and a['m']=='d_dach' and z<26: continue   # pierwsza winda staje na piętrach 0-17
    if x<.6 and a['m'] in('p_hol','d_dach'): wy(a,'winda_1' if z<26 else 'winda_2',None); continue
    if a['m']=='d_dach' and x<11: wy(a,'p_schody_1','gora'); continue
    print('bez przejścia:',a['m'],[round(v,2) for v in a['p']],s)
for z,w in((24.25,'winda_1'),(28.15,'winda_2')): WYJ['hol'].append(dict(p=[.35,z],n=[-1,0],sz=1.3,do=w,d2=None))
WYJ['schody'].append(dict(p=[13.45,28.42],n=[0,-1],sz=1.3,do='p_schody_1',d2='dol',id='gora',y=3.6)); WYJ['p_schody_1']+= [dict(p=[13.45,28.42],n=[0,1],sz=1.3,do='schody',d2='gora',id='dol'),dict(p=[13.45,28.42],n=[0,-1],sz=1.3,do='d_dach',d2=[10.68,28.05],id='gora',y=3.6)]
OUT=[]
for id,(k,r) in R.items():
    x0,x1,z0,z1=r['bb'];
    if id.startswith('winda'): pass
    X0,Z0=x0-.6,z0-.6; G=np.ones((int(round((z1-z0+1.2)/Q)),int(round((x1-x0+1.2)/Q))),bool); xc=X0+(np.arange(G.shape[1])+.5)*Q; zc=Z0+(np.arange(G.shape[0])+.5)*Q
    for a,b,c,d in ([[10.93,14.27,27.03,28.4],[10.93,12.5,28.4,31.1],[10.93,14.27,31.1,33.25],[12.7,14.27,28.4,31.1]] if 'schody' in id else r['F']): G[np.ix_((zc>=c)&(zc<=d),(xc>=a)&(xc<=b))]=False
    # połączone prostokąty podłogi: szczelina do 5 cm nie dzieli pokoju
    for m in r['m']:
        if PL.search(m[0]) or m[2]>1.75: continue
        V,F=B[m[0]][:2]; V=np.array(V,float)
        if len(m)>5 and m[5]: t=math.radians(m[5]); c,s=math.cos(t),math.sin(t); V=V@np.array([[c,s,0],[-s,c,0],[0,0,1]])
        h=math.radians(m[4]); c,s=math.cos(h),math.sin(h); U=np.stack([m[1]+V[:,0]*c+V[:,2]*s,m[2]+V[:,1],m[3]-V[:,0]*s+V[:,2]*c],1); T=tnij(U,np.array(F),.16,1.75)
        if len(T): raster(T[:,:,[0,2]],G,X0,Z0)
    if 'schody' in id: G[np.ix_((zc>28.4)&(zc<31.1),(xc>12.45)&(xc<12.75))]=True; G[np.ix_((zc>28.35)&(zc<28.45),(xc>12.6))]=True
    for e in WYJ[id]:   # próg drzwi: pas podłogi w głąb ściany
        if e.get('id'): continue
        (px,pz),(nx,nz),w=e['p'],e['n'],e['sz']/2; a,b=(px-w,px+w) if nz else sorted((px-nx*.05,px+nx*.45)); c,d=(pz-w,pz+w) if nx else sorted((pz-nz*.05,pz+nz*.45)); G[np.ix_((zc>=c)&(zc<=d),(xc>=a)&(xc<=b))]=False
    OUT.append(dict(id=id,k=k,n=r['n'],bb=r['bb'],w=WYJ[id],s=zapisz(G,X0,Z0)))
# hol: mapa z gotowej bryły
j=json.load(open(S+'hol3/www/hol.json')); b=open(S+'hol3/www/hol.bin','rb').read(); n=j['n']; P=np.frombuffer(b,np.int16,n*4).reshape(-1,4)[:,:3]/1000.; I=np.frombuffer(b,np.uint32,j['i'],n*24).reshape(-1,3)
P=np.stack([P[:,0]+12.5,P[:,1],-P[:,2]],1); T=tnij(P,I,.16,1.75); X0,Z0=-.4,-.3; G=np.ones((308,184),bool); xc=X0+(np.arange(184)+.5)*Q; zc=Z0+(np.arange(308)+.5)*Q
for a,b_,c,d in ((7.36,17.65,.35,22.7),(7.36,14.3,22.6,23.1),(.35,14.3,22.75,26.8),(.35,10.7,26.7,29.85),(9.0,16.0,0,.4)): G[np.ix_((zc>=c)&(zc<=d),(xc>=a)&(xc<=b_))]=False
br=[m for m in json.load(open(S+'hol3/uklad.json')) if m[0]=='p_lada_b'][0]; V=np.array(B['p_lada_b'][0]); print('bramka',br,V.min(0),V.max(0))
c_=T.mean(1); w0,w1=V[:,0].min(),V[:,0].max(); bx=sorted((br[1]-w0,br[1]-w1)); bz=(br[3]-V[:,2].max(),br[3]-V[:,2].min()); g=(T[:,:,0].min(1)>bx[0]-.01)&(T[:,:,0].max(1)<bx[1]+.01)&(T[:,:,2].min(1)>bz[0]-.03)&(T[:,:,2].max(1)<bz[1]+.03); print('trójkątów bramki',g.sum(),bx,bz)
raster(T[~g][:,:,[0,2]],G,X0,Z0)
for e in WYJ['hol']:
    (px,pz),(nx,nz),w=e['p'],e['n'],e['sz']/2-.02; a,b_=(px-w,px+w) if nz else sorted((px-nx*.12,px+nx*.45)); c,d=(pz-w,pz+w) if nx else sorted((pz-nz*.12,pz+nz*.45)); G[np.ix_((zc>=c)&(zc<=d),(xc>=a)&(xc<=b_))]=False
OUT.insert(0,dict(id='hol',k='0',n='Hol',bb=[0,18,0,30],w=WYJ['hol'],s=zapisz(G,X0,Z0),bramka=[round(float(v),3) for v in (*bx,*bz)]))
json.dump(OUT,open(W+'miejsca.json','w'),ensure_ascii=False,separators=(',',':')); json.dump({i:r for i,(k,r) in R.items()},open(W+'pokoje.json','w'),ensure_ascii=False,separators=(',',':'))
for o in OUT: print(o['id'],[(e['do'],e['d2']) for e in o['w']])
# spójność: czy ze środka każdego wyjścia dojdzie się do pozostałych (r = 18 cm)
from scipy.ndimage import label
for o in OUT:
    s=o['s']; d=np.frombuffer(base64.b64decode(s['g']),np.uint8).reshape(s['h'],s['w']); 
    for rr in (30,18):
        L,_=label(d>=rr,np.ones((3,3))); q=[]
        for e in o['w']:
            z=.12 if e.get('id') else .30; x,y=e['p'][0]-e['n'][0]*z,e['p'][1]-e['n'][1]*z; jj,ii=np.nonzero(L); 
            if len(ii)==0: q.append(0); continue
            D=np.hypot(s['x0']+(ii+.5)*Q-x,s['z0']+(jj+.5)*Q-y); m=D.argmin(); q.append((int(L[jj[m],ii[m]]),round(float(D[m]),2)))
        if len({a[0] for a in q if a})>1 or any(a and a[1]>.35 for a in q): print('  uwaga',o['id'],rr,q)
# modele i tekstury
JD=[(json.load(open(S+f'tek/kon/{f}.json')),open(S+f'tek/kon/{f}.bin','rb').read()) for f in('P1','V2')]; TEX=set('s-tynk drewno listwa p-orzech p-orzech-c p-jesion s-olejna-biala s-widok szklo'.split())
def paczka(f,nn):
    bin_=bytearray(); O={}
    def doda(D,a,l):
        while len(bin_)%4: bin_.append(0)
        p=len(bin_); bin_.extend(D[a:a+l]); return p
    for n in sorted(nn):
        jd=[q for q in JD if n in q[0]]
        if not jd: print('BRAK MODELU',n); continue
        J,D=jd[0]; dod=lambda a,l,D=D: doda(D,a,l)
        sk,bb,tr,QQ,ci=J[n]; q2=[]
        for m,k,vo,nv,io,ni,us in QQ: TEX.add(m); q2.append([m,k,dod(vo,nv*20),nv,dod(io,ni*(2 if nv<65536 else 4)),ni,us])
        O[n]=[sk,bb,tr,q2,[dod(ci[0],ci[1]),ci[1]]]
    json.dump(O,open(W+f'm/{f}.json','w'),separators=(',',':')); open(W+f'm/{f}.bin','wb').write(bin_); print(f,len(O),len(bin_)//1024,'KB')
M0={m[0] for i,(k,r) in R.items() if k=='0' for m in r['m']}|{'p_klamka'}; M1={m[0] for i,(k,r) in R.items() if k=='1' for m in r['m']}-M0; M2={m[0] for i,(k,r) in R.items() if k=='D' for m in r['m']}-M0-M1
if 'bez' not in sys.argv:
    paczka('A',M0); paczka('B',M1); paczka('D',M2)
    for i,(k,r) in R.items():
        for v in re.findall(r'"([spd]-[a-z0-9-]+)"',json.dumps([r['o'],r['S'],r.get('lk')])): TEX.add(v)
    for v in list(TEX):
        if v in('d-lazienka','d-biale','d-jesion','d-sosna'): TEX|={'s-szklo-kratka','s-szklo-luska','s-szklo-prazki'}
    kb=0
    for t in sorted(TEX):
        p=S+'tek/www/t/'+t+'.png'
        if not os.path.exists(p): print('BRAK TEKSTURY',t); continue
        Image.open(p).save(S+f'chodh/t-osobno/{t}.webp',quality=88,method=5); kb+=os.path.getsize(S+f'chodh/t-osobno/{t}.webp')
    K={}
    import glob
    for f in sorted(glob.glob(S+'pok/kafle*.json')): K.update(json.load(open(f)))
    json.dump(K,open(W+'kafle.json','w'),separators=(',',':')); print(len(TEX),'tekstur',kb//1024,'KB')
