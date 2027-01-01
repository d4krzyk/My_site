# meble holu: bryła holu była liczona pod dawny podgląd i nie ma ścianek, których stamtąd nie było widać (plecy kanapy, boki kosza).
# Wolno stojące rzeczy dostają w gotowej bryle całe modele, te same co w pokojach; barwy bierze z ocalałych ścianek.
import json,os,shutil,sys,numpy as np
from collections import Counter
from scipy.spatial import cKDTree
F='www/h/hol.bin'; J='www/h/hol.json'
if 'nowe' in sys.argv or not os.path.exists('hol.bin.przed4'): shutil.copy(F,'hol.bin.przed4'); shutil.copy(J,'hol.json.przed4')
CO='p_sofa2_g p_wozek_b p_walizka p_walizka_m p_walizka_g p_kosz_h p_kwiat p_fotel2_g p_lawa_o p_lampa_p p_budka p_fotel_b p_polka_t p_telefon'.split()
j=json.load(open('hol.json.przed4')); b=open('hol.bin.przed4','rb').read(); n=j['n']
P=np.frombuffer(b,'<i2',n*4).reshape(n,4); N=np.frombuffer(b,'i1',n*4,n*8).reshape(n,4); U=np.frombuffer(b,'<f4',n*2,n*12).reshape(n,2); L=np.frombuffer(b,'<u2',n*2,n*20).reshape(n,2); I=np.frombuffer(b,'<u4',j['i'],n*24).reshape(-1,3)
GR={g['m']:(g['s']//3,(g['s']+g['c'])//3) for g in j['gr']}; gt=np.zeros(len(I),int)
for i,g in enumerate(j['gr']): gt[g['s']//3:(g['s']+g['c'])//3]=i
NZ=[g['m'] for g in j['gr']]; STALE={NZ.index(m) for m in ('posadzka','tapeta','boazeria','tynk','beton','deski','piask','dywan','mozaika')}
BEZ={NZ.index(m) for m in ('listwa','drewno')}; W=P[:,:3]/1000.; KD=cKDTree(W); gv=np.full(n,-1); gv[I.ravel()]=np.repeat(gt,3)
D={}
for p in ('www/m/A','www/m/B','www/m/D','../tek/kon/P1','../tek/kon/V2'):   # paczki spaceru, a czego w nich nie ma, z pełnego eksportu
    J_=json.load(open(p+'.json')); B_=open(p+'.bin','rb').read()
    for k in CO:
        if k in J_ and k not in D: D[k]=(J_[k],B_)
def siatki(k):
    (sk,bb,tr,Q,ci),B_=D[k]
    for m,c,vo,nv,io,ni,us in Q:
        a=np.frombuffer(B_,np.uint8,nv*20,vo).copy().reshape(nv,20); i16=a.view('<i2').reshape(nv,10); u16=a.view('<u2').reshape(nv,10); i8=a.view('i1').reshape(nv,20)
        yield m,c,i16[:,:3]*sk,i8[:,8:11]/127.,u16[:,6:8]*us,np.frombuffer(B_,'<u2' if nv<65536 else '<u4',ni,io).reshape(-1,3).astype(int)
PRZES={('p_sofa2_g',15.7):.06}   # kanapa przy wejściu: tył wchodził w miejsce, które spacer ucina (36 cm od wejścia), i brakowało kawałków
ST_=json.load(open('../hol3/uklad.przed51.json')); NW_=json.load(open('../hol3/uklad.json')); assert len(ST_)==len(NW_)   # bryła holu ma rzeczy tam, gdzie mówi dawny układ; trafiają na miejsca z obecnego
RZ=[q+n_[1:5] for q,n_ in zip(ST_,NW_) if q[0] in CO and 7.3<q[1]<17.66]; BAR={}; prace=[]; out=np.zeros(len(I),bool)
for q in RZ:
    k,x,y,z,rot=q[:5]; r=np.radians(rot); c,s=np.cos(r),np.sin(r); ile=Counter(); M_=[]; N_=[]; wsz=np.zeros(n,bool)
    for m,ko,p,nn,uv,t in siatki(k):
        f=lambda v,o=(0,0,0):np.c_[c*v[:,0]+s*v[:,2]+o[0],v[:,1]+o[1],-(-s*v[:,0]+c*v[:,2]+o[2])]
        w=f(p,(x-12.5,y,z)); r2=np.radians(q[8]); c2,s2=np.cos(r2),np.sin(r2); f2=lambda v,o=(0,0,0):np.c_[c2*v[:,0]+s2*v[:,2]+o[0],v[:,1]+o[1],-(-s2*v[:,0]+c2*v[:,2]+o[2])]; w_=f2(p,(q[5]-12.5,q[6],q[7]))+np.array([0,0,-PRZES.get((k,x),0)]); wn2=f2(nn); d,i=KD.query(w,8,distance_upper_bound=.004); ile['v']+=len(w); ile['ok']+=(d[:,0]<1).sum(); wn=f(nn)
        for a in range(len(w)):
            for e in range(8):
                if d[a,e]<1 and gv[i[a,e]]>=0 and gv[i[a,e]] not in STALE: wsz[i[a,e]]=True; BAR.setdefault((m,ko),Counter())[(NZ[gv[i[a,e]]],round(float(U[i[a,e],0]),3),round(float(U[i[a,e],1]),3)) if m in('emalia','blacha') else NZ[gv[i[a,e]]]]+=1
        M_.append((m,ko,w,wn,uv,t)); N_.append((m,ko,w_,wn2,uv,t))
    Q=[]   # stare ścianki tej rzeczy: takie, które całe leżą na powierzchni modelu (próbki co ok. 8 mm)
    for a in M_:
        V=a[2][a[5]]
        for tr in V:
            l=max(np.linalg.norm(tr[1]-tr[0]),np.linalg.norm(tr[2]-tr[0]),np.linalg.norm(tr[2]-tr[1])); h=min(60,int(l/.008)+1); g_=np.array([(i_/h,k_/h) for i_ in range(h+1) for k_ in range(h+1-i_)]); Q.append(tr[0]+g_[:,:1]*(tr[1]-tr[0])+g_[:,1:]*(tr[2]-tr[0]))
    Q=np.concatenate(Q); lo,hi=Q.min(0)-.02,Q.max(0)+.02; kand=np.nonzero((((W[I]>=lo)&(W[I]<=hi)).all((1,2)))&~np.isin(gt,list(STALE|BEZ)))[0]; kq=cKDTree(Q); T_=W[I[kand]]; pr=np.concatenate([T_,T_.mean(1,keepdims=True),(T_+T_[:,[1,2,0]])/2],1); u=np.zeros(len(I),bool); u[kand]=(kq.query(pr.reshape(-1,3))[0].reshape(-1,7)<.0095).all(1); zost=len(kand)-u.sum(); out|=u; prace.append(N_); print(k,x,z,f"punkty {ile['ok']}/{ile['v']}",'usunięte',u.sum(),'zostaje w pudełku',zost,'nowe',sum(len(a[5]) for a in M_))
CEL={}
for k in {(a[0],a[1]) for M_ in prace for a in M_}: CEL[k]=('metal' if k[0]=='blacha' else 'kolory',(k[1]%8+.5)/8,1-(k[1]//8+.5)/8) if k[1]>=0 else k[0]; assert k[1]<0 or k[0] in('emalia','blacha'),k
# rzecz przestawiona w inne miejsce: w dawnym nie może zostać żaden jej kawałek (lampka budki, plecy, strzępy obić), też zlany z listwami i drewnem
for q in RZ:
    if abs(q[1]-q[5])+abs(q[3]-q[7])<.03: continue
    lo,hi=np.full(3,9e9),np.full(3,-9e9)
    for m,ko,p,nn,uv,t in siatki(q[0]):
        r=np.radians(q[4]); c,s=np.cos(r),np.sin(r); w=np.c_[c*p[:,0]+s*p[:,2]+q[1]-12.5,p[:,1]+q[2],-(-s*p[:,0]+c*p[:,2]+q[3])]; lo=np.minimum(lo,w.min(0)); hi=np.maximum(hi,w.max(0))
    lo-=.012; hi+=.012; lo[1]=max(lo[1],.012); T_=W[I]; u=((T_>=lo)&(T_<=hi)).all((1,2))&~np.isin(gt,list(STALE)); print('przestawione',q[0],'resztki',(u&~out).sum(),Counter(NZ[a] for a in gt[u&~out])); out|=u
# przedsionek: słupki przy szybie jako pełne, proste słupki do wysokości poprzeczki, a strzęp listwy przy niewidocznej bliższej ścianie znika
tx,ty,tz=W[I][...,0],W[I][...,1],-W[I][...,2]; ax=abs(tx)
out|=(gt==NZ.index('metal'))&(ax.max(1)<1.64)&(ty.max(1)<3.2)&(((tz.min(1)>.38)&(tz.max(1)<.52))|((tz.min(1)>3.25)&(tz.max(1)<3.40)))
out|=(gt==NZ.index('listwa'))&(ax.min(1)>1.795)&(ax.max(1)<2.45)&(tz.max(1)<.34)&(tz.min(1)>.27)&(ty.max(1)<.23)
def slup(x0,x1,y0,y1,z0,z1):
    w,nn,t=[],[],[]
    for o in range(3):
        for s in (0,1):
            b=[(x0,x1),(y0,y1),(-z1,-z0)]; a_,c_=(o+1)%3,(o+2)%3; k=len(w); q=[0,0,0]; q[o]=2*s-1
            for i,l in ((0,0),(1,0),(1,1),(0,1)): v=[0,0,0]; v[o]=b[o][s]; v[a_]=b[a_][i]; v[c_]=b[c_][l]; w.append(v); nn.append(q)
            t+=[(k,k+1,k+2),(k,k+2,k+3)]
    return ('x',0,np.array(w,float),np.array(nn,float),np.zeros((len(w),2)),np.array(t))
CEL[('x',0)]=('metal',.312,.938); CEL[('y',0)]=('metal',.812,.688); R_=[]   # ramy obu ścianek przedsionka; zamknięte drzwi zewnętrzne też są tu, skrzydła od strony holu buduje hotel.js
for z in(.42,3.30):
    R_+=[slup(x-.03,x+.03,0,2.22,z-.03,z+.03) for x in(-1.6,-.8,.8,1.6)]+[slup(-1.63,1.63,2.22,2.30,z-.031,z+.031)]+[slup(*sorted((s*.83,s*1.57)),0,.07,z-.02,z+.02) for s in(-1,1)]
for s in(-1,1):
    k_=lambda a,b,*r:slup(*sorted((s*a,s*b)),*r)
    R_+=[k_(.005,.06,.02,2.21,.398,.442),k_(.713,.768,.02,2.21,.398,.442),k_(.06,.713,.02,.13,.398,.442),k_(.06,.713,2.13,2.21,.398,.442)]+[('y',*k_(.054,.078,.74,1.36,.460,.480)[1:])]
prace.append(R_)
# przedsionek ma niski kamienny cokół, a nad nim okno; bliższy filarek (z do 0,5 m) jest w spacerze niewidoczny, więc znikają i jego resztki. Cokół i listwa to całe bryły
out|=(gt==NZ.index('listwa'))&(ax.min(1)>1.55)&(ax.max(1)<1.845)&(tz.max(1)<2.52)&(ty.max(1)<.23)&(ty.min(1)>-.02)&(tz.min(1)>.28)
def uvz(b,m,sk=1):   # tekstura bryły wzdłuż ścianki, w metrach
    k,ko,w,nn,uv,t=b; o=abs(nn).argmax(1); uv=np.where((o==0)[:,None],np.c_[-w[:,2],w[:,1]],np.where((o==2)[:,None],np.c_[w[:,0],w[:,1]],np.c_[-w[:,2],w[:,0]]))*sk; return (m,-1,w,nn,uv,t)
out|=(gt==NZ.index('piask'))&(ax.min(1)>1.58)&(ax.max(1)<1.82)&(tz.max(1)<.56)&(ty.max(1)>.03)
CEL[('listwa',-1)]='listwa'; CEL[('piask',-1)]='piask'; B3=[]
for s in(-1,1):
    lx=lambda a,b:sorted((s*a,s*b))
    B3+=[uvz(slup(*lx(1.601,1.799),0,.498,.365,1.30),'piask',1/2.4),uvz(slup(*lx(1.797,1.835),-.01,.215,.365,2.5),'listwa',.5),uvz(slup(*lx(1.565,1.603),-.01,.215,.455,2.5),'listwa',.5)]
prace.append(B3)
# (spacer ucina wszystko bliżej niż 0,36 m od wejścia, stąd przód brył w 0,365)
# zapis
VP,VN,VU=[],[],[]; T={m:[] for m in NZ}; nn_=n
for M_ in prace:
    for m,ko,w,wn,uv,t in M_:
        cel=CEL.get((m,ko)); assert cel,(m,ko)
        if isinstance(cel,tuple): g=cel[0]; uv=np.tile(cel[1:],(len(w),1))
        else: g=cel
        # układ pokoju jest lustrzany w z, więc kolejność wierzchołków się odwraca, chyba że normalna mówi inaczej
        cr=np.cross(w[t[:,1]]-w[t[:,0]],w[t[:,2]]-w[t[:,0]]); zle=(cr*wn[t].sum(1)).sum(1)<0; t=t.copy(); t[zle]=t[zle][:,::-1]
        T[g].append(t+nn_); nn_+=len(w); VP.append(w); VN.append(wn); VU.append(uv)
VP=np.concatenate(VP); VN=np.concatenate(VN); VU=np.concatenate(VU); q=len(VP); nI=[]; s=0
for i,g in enumerate(j['gr']):
    a,e=GR[g['m']]; t=I[a:e][~out[a:e]]; t=np.concatenate([t,*T[g['m']]]) if T[g['m']] else t; g['s']=s; g['c']=int(t.size); s+=t.size; nI.append(t.ravel())
A=np.concatenate(nI).astype(int); uz=np.zeros(nn_,bool); uz[A]=True; nr=np.cumsum(uz)-1   # nieużywane punkty wypadają
P2=np.zeros((q,4),'<i2'); P2[:,:3]=np.round(VP*1000); N2=np.zeros((q,4),'i1'); N2[:,:3]=np.round(VN*127).clip(-127,127); j['n']=int(uz.sum()); j['i']=int(s)
open(F,'wb').write(np.r_[P,P2][uz].astype('<i2').tobytes()+np.r_[N,N2][uz].tobytes()+np.r_[U,VU][uz].astype('<f4').tobytes()+np.r_[L,np.tile(np.array((10663,3208)),(q,1))][uz].astype('<u2').tobytes()+nr[A].astype('<u4').tobytes()); json.dump(j,open(J,'w'),separators=(',',':'))
print('punktów',n,'->',j['n'],'trójkątów',len(I),'->',s//3)
