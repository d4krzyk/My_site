# Pomiar tekstur na gotowych plikach glb (nie na danych skryptu).  ../../v/bin/python sprawdz_uv.py  -> 0 błędów albo lista
import json,struct,os,sys,math,collections,numpy as np
from PIL import Image
K_=os.path.dirname(os.path.abspath(__file__))+'/'; os.chdir(K_); PO=json.load(open('pola.json')); CT={5126:'f4',5120:'i1',5121:'u1',5123:'u2',5125:'u4'}; NK={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}; BL=[]; H=3.6; PPM=1024/7.2; SKALA=.5      # pomiar w skali źródeł (142,2 px na metr); na stronę idzie SKALA tej gęstości
def blad(*a): BL.append(' '.join(str(x) for x in a))
def czytaj(p):
    d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; G=json.loads(d[20:20+n]); B=d[28+n:]; O=[]
    def A(i):
        a=G['accessors'][i]; v=G['bufferViews'][a['bufferView']]; t=np.dtype(CT[a['componentType']]); k=NK[a['type']]; s=v.get('byteStride') or t.itemsize*k; r=np.frombuffer(B,'u1',s*a['count'],v['byteOffset']).reshape(-1,s)[:,:t.itemsize*k].copy().view(t).reshape(-1,k); return r.astype(float)/({5120:127,5121:255}[a['componentType']] if a.get('normalized') else 1)
    for m in G['meshes']:
        for q in m['primitives']: a=q['attributes']; O.append(dict(ob=m['name'],mat=G['materials'][q['material']]['name'],P=A(a['POSITION']),N=A(a['NORMAL']),U=A(a['TEXCOORD_0']),C=A(a['COLOR_0']),T=A(q['indices']).astype(int).reshape(-1,3),ds=G['materials'][q['material']].get('doubleSided',False)))
    return O
def miara(P,U,T,W,Hh):      # wartości osobliwe przekształcenia metry -> piksele dla każdego trójkąta
    a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; e1,e2=b-a,c-a; n=np.cross(e1,e2); S=np.linalg.norm(n,axis=1)/2; l=np.linalg.norm(e1,axis=1)+1e-12; x=e1/l[:,None]; y=np.cross(n/(2*S[:,None]+1e-12),x); u=U*[W,Hh]; f1,f2=u[T[:,1]]-u[T[:,0]],u[T[:,2]]-u[T[:,0]]
    p,q=(e2*x).sum(1),(e2*y).sum(1); J=np.stack([f1/l[:,None],(f2-f1*(p/l)[:,None])/(q[:,None]+1e-12)],-1); return S,np.linalg.svd(J,compute_uv=False)
WSZ=[]; print('Gęstość i rozciągnięcie (wzorzec %.1f px na metr w źródłach, na stronie %.1f; dopuszczone ±8%% i najwyżej 8%% różnicy między kierunkami)'%(PPM,PPM*SKALA))
for pl in ('hotel-elewacja','hotel-dach'):
    for q in czytaj(pl+'.glb'):
        m=q['mat']; q['plik']=pl; WSZ.append(q)
        if np.isnan(q['P']).any() or np.isnan(q['U']).any(): blad('NaN',pl,q['ob'],m)
        if m=='woda': continue
        W,Hh=(v/SKALA for v in Image.open('t/%s.webp'%m).size); S,sv=miara(q['P'],q['U'],q['T'],W,Hh); jed=sv[:,0]<1e-3; ok=(~jed)&(S>2e-4); s=sv[ok]; k=s[:,0]/np.maximum(s[:,1],1e-9); zl=(s[:,0]>PPM*1.08)|(s[:,1]<PPM*.92)|(k>1.08); a=S[ok]
        print(' %-15s %-14s %-7s trójkątów %6d  px/m %6.1f–%6.1f  rozciągnięcie do %.3f  barwa jednolita: %d'%(pl[6:],q['ob'],m,len(q['T']),s[:,1].min() if len(s) else 0,s[:,0].max() if len(s) else 0,k.max() if len(s) else 1,jed.sum()))
        if zl.any():
            idx=np.where(ok)[0][zl]; blad('gęstość',pl,q['ob'],m,'trójkątów',zl.sum(),'pole m2',round(float(a[zl].sum()),2),'np.',[tuple(np.round(q['P'][i],2)) for i in q['T'][idx[int(np.argmax(a[zl]))]]],np.round(sv[idx[int(np.argmax(a[zl]))]],1))
        if (jed&(S>.02)).any() and m!='okna': blad('jednolita barwa poza paletą',q['ob'],m)
# ---- ciągłość na krawędziach
KR=collections.defaultdict(list)
for q in WSZ:
    if q['mat'] in('okna','woda','szklo'): continue
    R=np.round(q['P'],3); a,b,c=(q['P'][q['T'][:,i]] for i in range(3)); n=np.cross(b-a,c-a); l=np.linalg.norm(n,axis=1); 
    for t,(i,nn,ll) in enumerate(zip(q['T'],n,l)):
        if ll<1e-6 or ll/max(math.dist(q['P'][i[0]],q['P'][i[1]]),math.dist(q['P'][i[1]],q['P'][i[2]]),math.dist(q['P'][i[2]],q['P'][i[0]]))<.003: continue      # drzazgi poniżej 3 mm
        for x,y in ((0,1),(1,2),(2,0)):
            A,B=tuple(R[i[x]]),tuple(R[i[y]]); f=A>B; A,B,i0,i1=(B,A,i[y],i[x]) if f else (A,B,i[x],i[y]); KR[(A,B)].append((q['mat'],nn/ll,q['U'][i0],q['U'][i1],q['C'][i0][0],q['C'][i1][0]))
PL=PO['plyty']; TOL=1.2/512
def na_brzegu(u0,u1):      # czy krawędź leży na brzegu pola płyty (fuga)
    x=[u0[0]*2048,u1[0]*2048]; y=[u0[1]*1024,u1[1]*1024]
    for p in PL.values():
        if all(p['x']-1<=v<=p['x']+p['w']+1 for v in x) and all(p['y']-1<=v<=p['y']+p['h']+1 for v in y):
            if all(abs(v-p['x'])<1.6 for v in x) or all(abs(v-p['x']-p['w'])<1.6 for v in x) or all(abs(v-p['y'])<1.6 for v in y) or all(abs(v-p['y']-p['h'])<1.6 for v in y): return True
    return False
def fuga(m,u0,u1):
    if m=='plyty': return na_brzegu(u0,u1)
    if m=='beton': return all(abs(u[1]-round(u[1]))<TOL for u in (u0,u1))
    w=lambda v,L:any(abs(v%1-q)<.006 for q in L)      # spoiny płyt kamienia i stopni przy wejściu
    if m=='kamien-w': return all(w(u[1],(0,.25,.5,.75,1)) for u in (u0,u1)) or all(w(u[0],(0,.5,1)) for u in (u0,u1))
    if m=='stopnie': return all(w(u[0],(0,.5,1)) for u in (u0,u1)) or all(w(u[1],(0,.217,.301,.5,1)) for u in (u0,u1))
    if m=='deski': return all(abs(u[0]-round(u[0]))<TOL for u in (u0,u1))
    return False
st=collections.Counter(); szw=collections.Counter(); zm=collections.Counter(); prz={}; ZL=[]
for (A,B),L in KR.items():
    if len(L)!=2 or math.dist(A,B)<.05: continue      # krótsze: rogi fazki 3 cm
    if A[1]<-.59 and B[1]<-.59: continue      # pod ziemią
    p,q=L; kat=math.degrees(math.acos(max(-1,min(1,float(p[1]@q[1])))))
    if kat>35: st['ostre krawędzie']+=1; continue
    st['krawędzie gładkie i w płaszczyźnie']+=1
    if p[0]==q[0]:
        d=np.array([p[2]-q[2],p[3]-q[3]]); d=d-np.round(d) if p[0]!='plyty' else d
        if np.abs(d).max()<TOL: st['  ta sama tekstura, bez szwu']+=1
        elif (any if p[0]=='deski' else all)((fuga(p[0],p[2],p[3]),fuga(q[0],q[2],q[3]))): st['  szew ukryty w fudze']+=1
        else: szw[p[0]]+=1; p[0] in('kamien-w','stopnie','gladki') and print('   szew',p[0],np.round([A,B],2).tolist(),np.round([p[2],p[3],q[2],q[3]],3).tolist()); prz.setdefault(('szew',p[0]),(A,B,kat,p[2],p[3],q[2],q[3]))
    else:
        k=tuple(sorted((p[0],q[0])))
        if kat>15: st['  styk dwóch części pod kątem 15–35 stopni']+=1; continue
        if fuga(p[0],p[2],p[3]) or fuga(q[0],q[2],q[3]) or abs(A[1]-B[1])<.002 and abs(A[1]/H-round(A[1]/H))<.001: st['  zmiana materiału na fudze']+=1
        elif k==('beton','gladki') or k==('gladki','plyty'): zm[k]+=1; ZL.append((k,tuple(np.round(A,2)+[12.5,0,0]),tuple(np.round(B,2)+[12.5,0,0]),tuple(np.round(p[1],1))))
        else: zm[k]+=1; print('   ?',k,np.round(A,2)+[12.5,0,0],np.round(B,2)+[12.5,0,0],np.round(p[1],2)); blad('zmiana materiału w płaszczyźnie',k,A,B)
print('Ciągłość:'); [print('  ',k,v) for k,v in st.items()]
[print('   zmiana:',*z) for z in ZL[::max(1,len(ZL)//25)]]; print('   szwy poza fugą',dict(szw),'zmiana materiału w płaszczyźnie poza fugą',dict(zm)); [print('     np.',k,v) for k,v in prz.items()]
for k,v in szw.items(): blad('szew na widocznej, łagodnej krawędzi',k,v)
# ---- fugi poziome na tej samej wysokości na wszystkich ścianach
n=0
for q in WSZ:
    if q['mat'] not in('beton','plyty'): continue
    for t in q['T']:
        P,U=q['P'][t],q['U'][t]; S=np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]))
        if S<1e-3: continue
        nn=np.cross(P[1]-P[0],P[2]-P[0])/S
        if abs(nn[1])>.01: continue
        if q['mat']=='beton':
            M=np.c_[P[:,[0,2]]@np.array([-nn[2],nn[0]]),P[:,1],np.ones(3)]; g=np.linalg.solve(M,U[:,1])
            if abs(g[0])>.05: continue       # beton obrócony: fugi pionowe
            y=(1-U[:,1])*H; e=np.abs((P[:,1]-y)/H-np.round((P[:,1]-y)/H)).max()*H
        else:
            v=U[:,1]*1024; r=0 if v.mean()<512 else 512; y=(r+512-v)/512*H; p=math.floor((P[:,1].mean())/H+1e-6); e=np.abs(P[:,1]-p*H-y).max()
        n+=1
        if e>.012: blad('fuga pozioma nie na poziomie piętra',q['mat'],np.round(P,2).tolist(),round(float(e),3)); break
print('Fugi poziome: sprawdzone trójkąty',n,'(każda fuga na wielokrotności 3,6 m, więc schodzą się na każdym narożniku)')
# ---- odcisk desek: wzdłuż elementu, a na narożnikach te same linie desek z obu stron
kie=collections.Counter(); nz=nn_=0
for q in WSZ:
    if q['mat']!='deski': continue
    for t in q['T']:
        P,U=q['P'][t],q['U'][t]; n=np.cross(P[1]-P[0],P[2]-P[0]); S=np.linalg.norm(n)
        if S<4e-3: continue
        n/=S; M=np.linalg.lstsq(np.array([P[1]-P[0],P[2]-P[0],n]),np.array([U[1]-U[0],U[2]-U[0],[0,0]]),rcond=None)[0][:,0]; k=M/np.linalg.norm(M); y=P[:,1].mean(); pas=not(P[:,0].max()<-12.35 and P[:,2].max()<-22.5) and (66<=P[:,1].min() and P[:,1].max()<=68.41 or 119.99<=P[:,1].min() and P[:,0].min()<6 and P[:,2].min()>-20.5 and not(P[:,0].max()<-13.8))
        if abs(n[1])>.05: kie['skosy i spody (kierunek z konstrukcji)']+=1; continue
        ob='poziomo' if abs(k[1])<.02 else 'pionowo' if abs(k[1])>.98 else 'po skosie'; kie[('pasy i belki górne: ' if pas else 'żebra, wieża wind, belki wysunięcia: ')+ob]+=1
        if pas and ob!='poziomo' and not(P[:,1].max()>68.5 and P[:,1].min()<120): blad('deski w poprzek pasa',np.round(P,2).tolist())
print('Kierunek desek (trójkąty):',dict(kie))
for (A,B),L in KR.items():
    if len(L)!=2 or L[0][0]!='deski' or L[1][0]!='deski' or abs(A[1]-B[1])<.3 or math.hypot(A[0]-B[0],A[2]-B[2])>.01: continue
    p,q=L; k=math.degrees(math.acos(max(-1,min(1,float(p[1]@q[1])))))
    if k<40: continue
    poz=[abs(x[2][0]-x[3][0])<.002 for x in L]
    if not all(poz): continue      # deski pionowe: narożnik wypada na krawędzi deski
    nn_+=1; d=p[2][1]-q[2][1]; nz+=abs(d-round(d))>.01; abs(d-round(d))>.01 and print('   niezgodny narożnik',np.round(A,2),np.round(B,2),np.round(p[1],1),np.round(q[1],1),round(float(d),3))
print('Narożniki pasów i belek z poziomymi deskami:',nn_,'; niezgodne linie desek:',nz); nz and blad('deski nie schodzą się na narożniku',nz)
# ---- fugi względem okien i drzwi
OT=json.load(open('rob/otwory.json')); SC=dict(front=(2,0,0,-1),tyl=(2,-33.6,0,1),prawy=(0,12.7,2,1),lewy=(0,-12.5,2,-1),wiezaL=(0,1.9,2,-1),wiezaP=(0,8.3,2,1),wiezaT=(2,-41.3,0,1)); no=0; nk=0; mi=9
for s,(os_,c,wu,_) in SC.items():
    V=[]; J=[]
    for q in WSZ:
        if q['mat']!='plyty': continue
        for t in q['T']:
            P,U=q['P'][t],q['U'][t]
            if np.abs(P[:,os_]-c).max()>.004: continue
            u=P[:,0]+12.5 if wu==0 else -P[:,2]
            for i,j in ((0,1),(1,2),(2,0)):
                if abs(u[i]-u[j])<.002 and na_brzegu(U[i],U[j]): V.append((u[i],min(P[i,1],P[j,1]),max(P[i,1],P[j,1])))
            q_=PL
            uu=U[:,0]*2048; f=next((p for p in PL.values() if uu.min()>=p['x']-1 and uu.max()<=p['x']+p['w']+1 and p['y']-1<=U[:,1].mean()*1024<=p['y']+513),None)
            if f is None: blad('ścianka poza polem płyty',s,np.round(P,2).tolist()); continue
            for hx,hy in f['otw']:        # otwór po ściągu: czy widać go w całości
                X=np.array([f['x']+hx*PPM,f['y']+512-hy*PPM]); uv=U*[2048,1024]; M=np.c_[uv,np.ones(3)]
                if abs(np.linalg.det(M))<1: continue
                w=np.linalg.solve(M.T,np.r_[X,1])
                if (w>-1e-6).all(): J.append((float(w@u),float(w@P[:,1])))
    V=np.array(V) if V else np.zeros((0,3))
    for a,b,y0,y1 in OT.get(s,[]):
        if s=='front' and y1<3.2 and y0==0: continue      # wejście: osobny moduł zakrywa ten kawałek ściany
        no+=1; k=(V[:,0]>a+.03)&(V[:,0]<b-.03)&(V[:,1]<y1+.05)&(V[:,2]>y0-.05)
        if k.any(): blad('fuga przez okno',s,(a,b,y0,y1),V[k][0].round(3).tolist())
        if math.floor(y0/H+.003)!=math.floor(y1/H-.003) and s!='wiezaT': blad('okno na dwóch piętrach płyt',s,(a,b,y0,y1))
        for x,y in J:
            nk+=1; dx,dy=max(a-x,x-b,0),max(y0-y,y-y1,0); d=math.hypot(dx,dy); mi=min(mi,d) if d>0 else mi
            if d<.045 : blad('otwór po ściągu przy brzegu okna',s,(a,b,y0,y1),(round(x,2),round(y,2)))
print('Okna i drzwi w ścianach z płyt:',no,'; najbliższy otwór po ściągu od okna: %.2f m'%mi)
# ---- powtarzanie: te same pola obok siebie
SAS=collections.defaultdict(set)
for q in WSZ:
    if q['mat']!='plyty' or q['plik']!='hotel-elewacja': continue
    for t in q['T']:
        P,U=q['P'][t],q['U'][t]
        if np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]))<1e-4: continue
        for s,(os_,c,wu,_) in SC.items():
            if np.abs(P[:,os_]-c).max()<.004:
                u=(P[:,0]+12.5 if wu==0 else -P[:,2]); uu=U[:,0]*2048; f=next((k for k,p in PL.items() if uu.min()>=p['x']-1 and uu.max()<=p['x']+p['w']+1 and p['y']-1<=U[:,1].mean()*1024<=p['y']+513),None)
                if f and u.max()-u.min()>.05: i,j=int(u.argmin()),int(u.argmax()); x0=(uu[i]-PL[f]['x'])/PL[f]['w']; od=uu[j]<uu[i]; w=PL[f]['szer']; lew=u[i]-(1-x0 if od else x0)*w; SAS[(s,math.floor(P[:,1].mean()/H))].add((f,bool(od),round(lew*2)/2,round((lew+w)*2)/2))
np_=ns=0
for (s,p),E in SAS.items():
    for a in E:
        for b in SAS.get((s,p+1),()):
            if abs(a[2]-b[2])<.3 and abs(a[3]-b[3])<.6: np_+=1; ns+=a[:2]==b[:2]; a[:2]==b[:2] and print('   takie same:',s,'piętro',p,a,b)
        for b in E:
            if abs(a[3]-b[2])<.3 and b[2]>a[2]+.8: np_+=1; ns+=a[:2]==b[:2]; a[:2]==b[:2] and print('   takie same:',s,'piętro',p,a,b)
print('Sąsiednie płyty: par',np_,', w tym takich samych i tak samo odwróconych',ns)
if ns: blad('takie same płyty obok siebie',ns)
# ---- wersja daleka
q=czytaj('hotel-daleka.glb')[0]; S,sv=miara(q['P'],q['U'],q['T'],*Image.open('t/daleka.webp').size); ok=S>.01; s=sv[ok]; print('Wersja daleka na stronie: px/m %.2f–%.2f, rozciągnięcie do %.3f, trójkątów %d'%(s.min(),s.max(),(s[:,0]/s[:,1]).max(),len(S)))
if (s[:,0]/s[:,1]).max()>1.03: blad('daleka: rozciągnięcie')
if q['U'].min()<0 or q['U'].max()>1: blad('daleka: UV poza teksturą')
for q in WSZ:
    if q['mat'] in('okna','szklo') and not q['ds']: blad('szyba jednostronna',q['ob'])
b=sum(os.path.getsize('t/'+f) for f in os.listdir('t') if f.endswith('.webp')); print('Tekstury webp razem %d kB'%(b//1024)); (b>2*1048576) and blad('tekstury ponad 2 MB')
print('BŁĘDY:',len(BL)); [print(' -',x) for x in BL[:40]]; sys.exit(bool(BL))
