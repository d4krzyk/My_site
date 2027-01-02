# wykonywane w siatka2.py: drzwi po 50 latach (jedno skrzydło wyrwane, drugie zakleszczone), gruz w przejściu i prawdziwy hol za nimi
BR0=np.array([.20,.15,.115])
def hol_():
    j=json.load(open(S+'chodh/www/h/hol.json')); b=open(S+'chodh/www/h/hol.bin','rb').read(); n=j['n']; A=np.frombuffer(b,np.uint8,n*24)
    Ps=np.frombuffer(b,np.int16,n*4,0).reshape(-1,4)[:,:3]/1000.; N=np.frombuffer(b,np.int8,n*4,n*8).reshape(-1,4)[:,:3]/127.; U=np.frombuffer(b,np.float32,n*2,n*12).reshape(-1,2).astype(float); I=np.frombuffer(b,np.uint32,j['i'],n*24).astype(int); ile=0
    TEK={'posadzka','deski','tapeta','boazeria','dywan','piask','beton','tynk'}; kol=np.asarray(Image.open(S+'chodh/www/h/kolory.png').convert('RGB'),float)/255
    for g in j['gr']:
        m=g['m']
        if m in('swiatlo','szklo','p-szyba','p-ubrania','mozaika','p-panorama'): continue
        T=I[g['s']:g['s']+g['c']].reshape(-1,3); c=Ps[T].mean(1); ok=(np.abs(c[:,0])<5.35)&(c[:,2]<-.25)&(c[:,2]>-23)&(c[:,1]<(7.3 if m in TEK else 4.2)); T=T[ok]
        if not len(T): continue
        if m in TEK:
            f=S+f'chodh/www/h/{m}.png'; nz='h-'+m; HOL_T[nz]=f; q=Ps[T]; l=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1); T=T[l>1e-5]; k=(.86,.84,.80); dodaj(nz,Ps[T].reshape(-1,3),N[T].reshape(-1,3),U[T].reshape(-1,2)*[1,-1],k,'n'); ile+=len(T)
        else:      # sprzęty i metal: uproszczone jak reszta mebli
            im=kol if m in('kolory','metal','lisc') else np.asarray(Image.open(S+f'chodh/www/h/{m}.png').convert('RGB').resize((16,16),Image.BOX),float)/255; h_,w_=im.shape[:2]; cc=im[np.clip((U[:,1]%1.0001*h_).astype(int),0,h_-1),np.clip((U[:,0]%1.0001*w_).astype(int),0,w_-1)]
            gz=.085 if m!='metal' else .10; _,inv=np.unique(np.round(Ps/gz).astype(int),axis=0,return_inverse=True); inv=inv.ravel(); t=inv[T]; ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]; T=T[ok]; _,pi=np.unique(np.sort(t,1),axis=0,return_index=True); t=t[pi]; T=T[pi]; uz=np.unique(inv[T]); mm=np.bincount(inv); V2=np.stack([np.bincount(inv,Ps[:,i])/mm for i in range(3)],1); q=V2[t]; nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); l=np.linalg.norm(nn,axis=1); ok=l>1.2e-3; q=q[ok]; nn=nn[ok]/l[ok][:,None]; fn=N[T[ok]].mean(1); nn[(nn*fn).sum(1)<0]*=-1; fc=cc[T[ok]].mean(1); dodaj('mebel',q.reshape(-1,3),np.repeat(nn,3,0),np.zeros((len(q)*3,2)),np.maximum(np.repeat(fc,3,0)*.75,BR0),'n'); ile+=len(q)
    return ile
HOL_T={}; print('hol',hol_(),HOL_T.keys())
def bryla(c,d,ob,mat='przelom',k=(.80,.78,.73),j=.14):   # kawał betonu: nieregularna bryła z kilku ścian
    V=np.array([[a,b_,e] for a in(-.5,.5) for b_ in(-.5,.5) for e in(-.5,.5)])*(1+j*(2*LOS((8,3))-1))*np.array(d); R=np.eye(3)
    for a,(x_,y_) in zip(ob,((1,2),(2,0),(0,1))): M=np.eye(3); s_,c_=math.sin(a),math.cos(a); M[x_,x_]=M[y_,y_]=c_; M[x_,y_]=-s_; M[y_,x_]=s_; R=M@R
    V=V@R.T; V[:,1]-=V[:,1].min(); V+=np.array(c)
    for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)):
        t=V[[f[0],f[1],f[2],f[0],f[2],f[3]]]; nn=np.cross(t[1]-t[0],t[2]-t[0]); nn/=np.linalg.norm(nn)+1e-9; nn=nn if nn@(t.mean(0)-V.mean(0))>0 else -nn; a_=int(np.argmax(np.abs(nn))); dodaj(mat,t,[nn]*6,t[:,[i for i in range(3) if i!=a_]]*.9,np.array(k)*(.82+.25*LOS()),'d')
# --- drzwi ---
_j,_b=glb(S+'ruina/hotel-wejscie.bin'); BR=np.array([.30,.215,.155])
def obrot(a,os=1): c_,s_=math.cos(a),math.sin(a); return np.array([[c_,0,s_],[0,1,0],[-s_,0,c_]]) if os==1 else np.array([[c_,-s_,0],[s_,c_,0],[0,0,1]]) if os==2 else np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]])
def czesc(i,M=np.eye(3),o=np.zeros(3),stan=None):
    for p in _j['meshes'][i]['primitives']:
        n=_j['materials'][p['material']]['name']; V=acc(_j,_b,p['attributes']['POSITION']).astype(float); T=acc(_j,_b,p['indices'])[:,0].astype(int).reshape(-1,3); q=V[T]
        if n=='wejscie-metal': X=q.reshape(-1,3)@M.T+o; nn=np.cross(X[1::3]-X[::3],X[2::3]-X[::3]); l=np.linalg.norm(nn,axis=1); ok=l>1e-8; dodaj('mebel',X.reshape(-1,3,3)[ok].reshape(-1,3),np.repeat(nn[ok]/l[ok][:,None],3,0),np.zeros((ok.sum()*3,2)),BR,'n')
        elif stan:      # szyby: każdy prostokąt osobno
            for a in range(0,len(q),2):
                P4=q[a:a+2].reshape(-1,3); x0,y0=P4[:,0].min(),P4[:,1].min(); x1,y1=P4[:,0].max(),P4[:,1].max(); z=P4[0,2]; t=dict(o=W3((M@np.array([0,0,z])+o)[None]*[1,1,1])[0]*0+np.array([(M@np.array([0,0,z])+o)[0]+12.5,(M@np.array([0,0,z])+o)[1],-(M@np.array([0,0,z])+o)[2]]),eu=M@np.array([1,0,0])*[1,1,-1],ev=M@np.array([0,1,0])*[1,1,-1],n=M@np.array([0,0,1])*[1,1,-1]); g=box(x0,y0,x1,y1); obr=g.exterior.buffer(.012)
                for k_ in pekniecie(g,stan):
                    szklo(t,k_,0,y0,y1,.6); qq=np.array(k_.exterior.coords); [krawedz(t,u_,v_,0) for u_,v_ in zip(qq,qq[1:]) if not obr.contains(Point((u_+v_)/2))]
czesc(0,stan='resztki'); czesc(3)
czesc(1,obrot(math.radians(40)),np.array([-1.047,.0,.06]),'zbita')                     # lewe skrzydło uchylone do środka i zaklinowane
czesc(2,obrot(math.radians(-82))@obrot(math.radians(-11),0),np.array([1.34,.02,2.62]),'zbita')      # prawe wyrwane z zawiasów, oparte o ścianę portalu
# gruz w przejściu: zostaje szpara ok. 60 cm, w sam raz bokiem
for c,d,o in(((1.02,0,-.35),(.95,.55,1.1),(.1,.3,.06)),((.98,.46,-.2),(.72,.40,.85),(.16,-.5,-.12)),((1.15,.78,-.55),(.62,.34,.6),(-.2,.9,.16)),((.80,0,-1.15),(.7,.42,.6),(.05,1.1,0)),((1.55,0,-1.3),(1.1,.7,.9),(.1,.5,.05)),
 ((-.66,0,-.98),(.62,.42,.5),(.08,.7,.03)),((-1.1,0,-1.25),(.9,.6,.7),(.06,-.4,.05)),((-.95,.50,-1.2),(.6,.34,.5),(.25,.3,.1)),((-1.55,0,.55),(.55,.3,.5),(.1,.5,0)),((1.5,0,.75),(.6,.32,.5),(0,.9,.1))): bryla(c,d,o)
for _ in range(54):
    x,z=(LOS()*2-1)*4.4,.9-LOS()*13
    if abs(x-.15)<.55 and z>-4: continue
    gruda(np.array([x,.03,z]),.10+rng.exponential(.11),(.78,.75,.69))
for a,b_,z in((.55,1.05,-.1),(.7,.4,-.5),(1.2,.75,.1)): pret([12.5+a,b_,-z],[-.4+LOS()*.5,.5,LOS()-.5],.5+LOS()*.5,.9,r=.013)
