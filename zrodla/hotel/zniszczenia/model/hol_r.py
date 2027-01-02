# HOL PO 50 LATACH (w siatka2.py): zarys całego wnętrza widocznego od wejścia. Trzy źródła zieleni i wilgoci: wejście bez drzwi, dziura nad windami, zalana piwnica.
# hol ma układ świata (x-12,5; y; -z); obrysy dziur podaję w układzie hotelu
DZ1=nier((10.05,14.75),1.05,1.15,13,2.3); DZ2=nier((9.55,20.0),1.30,1.55,15,5.1)      # posadzka zapadła się do magazynu mebli i do hydroforni
UH=unary_union([DZ1,DZ2])
LG=nier((26.1,1.2),2.75,2.15,19,1.4,.16).union(box(23.45,-.2,28.95,1.3)); LG=LG.intersection(box(23.0,-.2,29.3,3.2))      # front wind (z,y) wypchnięty razem z drzwiami
US=nier((1.5,25.6),2.5,2.5,17,3.3).intersection(box(.15,22.9,9,29.4))      # krawędź stropu nad windami
for g in(UH,LG,US): shapely.prepare(g)
def w_dz(g,u,v): return shapely.contains_xy(g,u,v)
def hol_():
    j=json.load(open(S+'chodh/www/h/hol.json')); b=open(S+'chodh/www/h/hol.bin','rb').read(); n=j['n']
    Ps=np.frombuffer(b,np.int16,n*4,0).reshape(-1,4)[:,:3]/1000.; N=np.frombuffer(b,np.int8,n*4,n*8).reshape(-1,4)[:,:3]/127.; U=np.frombuffer(b,np.float32,n*2,n*12).reshape(-1,2).astype(float); I=np.frombuffer(b,np.uint32,j['i'],n*24).astype(int); ile=0
    TEK={'posadzka','deski','tapeta','boazeria','dywan','piask','beton','tynk'}; kol=np.asarray(Image.open(S+'chodh/www/h/kolory.png').convert('RGB'),float)/255
    for g in j['gr']:
        m=g['m']
        if m in('swiatlo','szklo','p-szyba','p-ubrania','mozaika','p-panorama'): continue
        T=I[g['s']:g['s']+g['c']].reshape(-1,3); Q=Ps[T]; c=Q.mean(1); hx,hz=c[:,0]+12.5,-c[:,2]; przod=(np.abs(c[:,0])<5.35)&(hz>.25)&(hz<22.75)&(c[:,1]<(7.3 if m in TEK else 4.2)); tyl=(hz>=22.55)&(hz<29.9)&(hx>.15)&(hx<17.9)&(c[:,1]<3.5); ok=przod|tyl
        if m not in TEK:
            ok&=~((np.abs(c[:,0])<(1.72 if m!='listwa' else 1.60))&(hz<3.55)&(c[:,1]<2.40))      # wewnętrzna rama przedsionka: po latach zostały po niej ślady w posadzce
            ok&=~((hx<.85)&w_dz(LG.buffer(.10),hz,c[:,1])); ok&=~(w_dz(UH,hx,hz)&(c[:,1]<1.5))
        else: ok|=(m in('posadzka','beton','tynk'))&(Q[:,:,2].min(1)<-22.7)&(Q[:,:,1].max(1)<3.6)&(np.abs(c[:,0])<12.4)
        T=T[ok]
        if not len(T): continue
        if m in TEK:
            f=S+f'chodh/www/h/{m}.png'; nz='h-'+m; HOL_T[nz]=f; q=Ps[T]; l=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1); T=T[l>1e-5]; q=Ps[T]; A=[N[T],U[T]*[1,-1]]
            if m in('posadzka','listwa'): q,A=wytnij(q,A,lambda t:np.c_[t[:,0]+12.5,-t[:,2]],UH,lambda t:abs(t[:,1]).max()<.1)
            q,A=wytnij(q,A,lambda t:np.c_[-t[:,2],t[:,1]],LG,lambda t:t[:,0].max()<-11.9 and np.ptp(t[:,0])<.1)
            if m in('beton','tynk','deski'): q,A=wytnij(q,A,lambda t:np.c_[t[:,0]+12.5,-t[:,2]],US,lambda t:t[:,1].min()>2.9 and t[:,1].max()<3.6 and np.ptp(t[:,1])<.1)
            dodaj(nz,q.reshape(-1,3),A[0].reshape(-1,3),A[1].reshape(-1,2),(.84,.82,.78),'n'); ile+=len(q)
        else:      # sprzęty i metal: uproszczone jak reszta mebli, wyblakłe, zakurzone, od góry omszałe tam, gdzie dochodzi wilgoć
            im=kol if m in('kolory','metal','lisc') else np.asarray(Image.open(S+f'chodh/www/h/{m}.png').convert('RGB').resize((16,16),Image.BOX),float)/255; h_,w_=im.shape[:2]; cc=im[np.clip((U[:,1]%1.0001*h_).astype(int),0,h_-1),np.clip((U[:,0]%1.0001*w_).astype(int),0,w_-1)]
            gz=.085 if m!='metal' else .10; _,inv=np.unique(np.round(Ps/gz).astype(int),axis=0,return_inverse=True); inv=inv.ravel(); t=inv[T]; ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]; T=T[ok]; _,pi=np.unique(np.sort(t,1),axis=0,return_index=True); t=t[pi]; T=T[pi]; mm=np.bincount(inv); V2=np.stack([np.bincount(inv,Ps[:,i])/mm for i in range(3)],1); q=V2[t]; nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); l=np.linalg.norm(nn,axis=1); ok=l>1.2e-3; q=q[ok]; nn=nn[ok]/l[ok][:,None]; fn=N[T[ok]].mean(1); nn[(nn*fn).sum(1)<0]*=-1; fc=cc[T[ok]].mean(1)
            c=q.mean(1)+[12.5,0,0]; c[:,2]*=-1; sz=fc@[.3,.59,.11]; fc=fc*.55+sz[:,None]*.45; fc=fc*np.array([.80,.76,.68]); gora=nn[:,1]>.55; kz=gora&(LOS(len(fc))<.75); fc[kz]=fc[kz]*.5+np.array([.33,.315,.27])*.5; wm=wilg(c[:,0],c[:,2])+.35*np.array([SZUMI(a*2.1,b_*2.1,2.) for a,b_ in c[:,[0,2]]]); mo=(wm>(.62-.25*gora+.28*c[:,1].clip(0,2)))&(nn[:,1]>-.2); mo&=l[ok]<.05; fc[mo]=fc[mo]*.30+MECHY[rng.integers(0,5,mo.sum())]*.70
            for (fx,fz),(ka,dx,dz,dy) in FOT:      # dwa fotele przewrócone
                s_=(np.abs(c[:,0]-fx)<.47)&(np.abs(c[:,2]-fz)<.50)&(c[:,1]<1.15)&(c[:,1]>.03)
                if s_.any(): o=np.array([fx-12.5,.40,-fz]); M=rx_(ka[0])@ry_(ka[1]); q[s_]=(q[s_]-o)@M.T+o+[dx,dy,dz]; nn[s_]=nn[s_]@M.T
            dodaj('mebel',q.reshape(-1,3),np.repeat(nn,3,0),np.zeros((len(q)*3,2)),np.maximum(np.repeat(fc,3,0),BR0*.8),'n'); ile+=len(q)
    return ile
rx_=lambda a:np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); ry_=lambda a:np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
FOT=[((9.43,7.28),((-1.75,.5),-.25,.35,.02)),((10.37,9.52),((1.5,-.4),.55,-.1,-.02))]
def wilg(x,z):      # skąd idzie wilgoć: próg, rumowisko pod dziurą, brzegi zapadlisk
    x,z=np.asarray(x,float),np.asarray(z,float); w=np.exp(-((z-.3).clip(0)/3.6)**1.5)*.95; w=np.maximum(w,np.exp(-(np.hypot((x-1.5)*.62,z-25.6)/4.0)**2)); d=shapely.distance(UH,shapely.points(x,z)); return np.maximum(w,.85*np.exp(-(d/.9)**1.2))
def trawka(x,y,z,s,n=7,k=None):      # kępa z pojedynczych, wygiętych źdźbeł
    for _ in range(n):
        a=LOS()*6.283; r=LOS()*s*.28; b_=np.array([x-12.5+math.cos(a)*r,y,-z+math.sin(a)*r]); h=s*(.6+.7*LOS()); g=np.array([math.cos(a),0,math.sin(a)])*h*(.25+.45*LOS()); t=np.array([-math.sin(a),0,math.cos(a)])*(.012+.03*s); c0=np.array(k if k is not None else((.34,.37,.17),(.40,.41,.20),(.29,.33,.15),(.46,.43,.25))[rng.integers(4)]); m=b_+[0,h*.62,0]+g*.35; e=b_+[0,h*.95,0]+g
        for t3,kk in(((b_-t,b_+t,m+t*.7),(.55,.55,.9)),((b_-t,m+t*.7,m-t*.7),(.55,.9,.9)),((m-t*.7,m+t*.7,e),(.9,.9,1.15))): dodaj('trawa',np.array(t3),[[0,.9,.4]]*3,[[0,0]]*3,np.array([c0*q for q in kk]),'n')
def paproc(x,y,z,s,n=7):      # rozeta: łukowate liście z parami listków coraz krótszych ku końcowi
    f=LOS()*6
    for i in range(n):
        a=f+i/n*6.283+LOS()*.4; d=np.array([math.cos(a),0,math.sin(a)]); t=np.array([-d[2],0,d[0]]); l=s*(.75+.45*LOS()); c0=np.array(((.30,.36,.16),(.35,.40,.18),(.26,.32,.14))[rng.integers(3)]); P=[np.array([x-12.5,y,-z])+d*l*u+np.array([0,l*(1.25*u-1.15*u*u),0]) for u in np.linspace(.04,1,7)]
        for q in range(6):
            w=l*.25*math.sin((q+1.1)/7.2*3.1416)**.7
            for sg in(-1,1): A_,B_2=P[q],P[q+1]; C2=(A_+B_2)/2+t*w*sg+(B_2-A_)*.35-np.array([0,w*.18,0]); dodaj('trawa',np.array([A_,B_2,C2]),[[0,.95,.3]]*3,[[0,0]]*3,np.array([c0*.72,c0*.9,c0*1.12]),'n')
def lisc_p(x,y,z,s=.09):      # suchy liść na podłodze
    a=LOS()*6.3; d=np.array([math.cos(a),.1*LOS(),math.sin(a)])*s; t=np.array([-d[2],.35*abs(d[0])+.02,d[0]])*.55; p=np.array([x-12.5,y+.012,-z]); k=np.array(((.34,.24,.13),(.42,.32,.16),(.28,.21,.13))[rng.integers(3)]); dodaj('trawa',np.array([p-d,p+t,p+d]),[[0,1,0]]*3,[[0,0]]*3,k,'n'); dodaj('trawa',np.array([p-d,p+d,p-t*[1,-1,1]]),[[0,1,0]]*3,[[0,0]]*3,k*.85,'n')
HOL_T={}; print('hol',hol_(),HOL_T.keys())
# --- brzegi zapadlisk i piwnica pod nimi (układ i sprzęty z planu) ---
rant(UH,lambda u,v,w:(u,-w,v),0.,.24,am=.10,krok=.24,prety=.26,opad=.9)
YP=-3.6; YS=-.25
def piw(x0,x1,z0,z1,sc,lam,pod,gl):
    for g in zl(box(x0,z0,x1,z1).difference(UH.buffer(.03))): V,T=troj(g); sciana(np.array([(a,YS,b_) for a,b_ in V]),T,[0,-1,0],'s-beton',V/2.4,(.60,.58,.53),'z',ID)
    V=np.array([(x0,YP,z0),(x1,YP,z0),(x1,YP,z1),(x0,YP,z1)],float); sciana(V,np.array([[0,1,2],[0,2,3]]),[0,1,0],pod,V[:,[0,2]]/1.6,(.70,.68,.62),'z',ID)
    for a,b_,n_ in(((x0,z0),(x1,z0),(0,0,1)),((x1,z0),(x1,z1),(-1,0,0)),((x1,z1),(x0,z1),(0,0,-1)),((x0,z1),(x0,z0),(1,0,0))):
        l=math.hypot(b_[0]-a[0],b_[1]-a[1])
        for y0,y1,mt in((YP,YP+1.5,lam),(YP+1.5,YS,sc)): V=np.array([(a[0],y0,a[1]),(b_[0],y0,b_[1]),(b_[0],y1,b_[1]),(a[0],y1,a[1])],float); sciana(V,np.array([[0,1,2],[0,2,3]]),n_,mt,np.array([[0,y0],[l,y0],[l,y1],[0,y1]])/1.2,(.74,.72,.66),'z',ID)
piw(7.35,15.75,12.75,17.45,'s-tynk','s-olejna-piasek','s-beton',0); piw(7.35,15.75,17.75,22.45,'s-tynk','s-olejna-szalwia','s-beton',1)
def sprzet(n_,x,z,o,y=YP,kr=(0.,0.),sk=.75,jas=.72):
    q,nn,fc=model(n_,.085); kl_=fc[:,3:]; fc=fc[:,:3]; M=ry_(math.radians(o))@rx_(kr[0])@np.array([[math.cos(kr[1]),-math.sin(kr[1]),0],[math.sin(kr[1]),math.cos(kr[1]),0],[0,0,1]]); X=q.reshape(-1,3)@M.T; X[:,1]-=min(0,X[:,1].min()); N2=np.repeat(nn,3,0)@M.T; g=fc@[.3,.59,.11]; k=(fc*sk+g[:,None]*(1-sk))*jas; go=N2[::3,1]>.6; mo=go&(LOS(len(k))<.45); k[mo]=MECHY[rng.integers(0,5,mo.sum())]*.9; dodaj('mebel',X+np.array([x-12.5,y,-z]),N2,np.zeros((len(X),2)),mal(np.c_[k,kl_]),'n')
for a in(('d_regal',8.1,13.1,180),('d_regal',9.4,13.1,180),('d_regal',10.7,13.1,180),('d_regal',12.0,13.1,180),('d_stoly_stos',11.6,16.95,0),('d_krzesla_stos',8.0,17.1,0),('d_krzesla_stos',8.6,17.1,8),('d_krzesla_stos',9.25,17.1,-5)): sprzet(*a)
sprzet('d_krzeslo',10.6,15.2,40,kr=(1.5,0)); sprzet('d_stol_kw',9.2,15.5,20,kr=(0,.5)); sprzet('d_krzeslo',11.3,14.3,200,kr=(0,1.5))
for a in(('d_hydrofor',10.9,18.45,180),('d_hydrofor',12.5,18.45,180),('d_hydrofor',14.1,18.45,180),('d_zbiornik_przerw',8.9,21.55,0),('d_pompa',10.8,21.7,0),('d_pompa',12.1,21.7,0)): sprzet(*a)
for y,z,a,b_ in((YS-.35,18.1,7.4,15.7),(YS-.62,18.15,7.4,9.6),(YS-.35,22.1,7.4,15.7)): rura([(a,y,z),((a+b_)/2,y-.03,z),(b_,y,z)],.09,(.34,.30,.26),n=6,otw=(0,y<YS-.5))
V=np.array([(7.36,YP+.42,17.76),(15.74,YP+.42,17.76),(15.74,YP+.42,22.44),(7.36,YP+.42,22.44)],float); sciana(V,np.array([[0,1,2],[0,2,3]]),[0,1,0],'b-woda',np.array([[.03,-.06],[.30,-.06],[.30,-.34],[.03,-.34]]),(.95,.95,.95),'z',ID)
def grz(x,y,z,s,k=(.78,.75,.69),m='przelom'): gruda(np.array([x-12.5,y,-z]),s,k,m)
def kaw(x,y,z,d,o,m='przelom',k=(.80,.78,.73)): bryla((x-12.5,y,-z),d,o,m,k)
# to, co się zapadło, leży w piwnicy: kawały posadzki płytkami do góry i kopczyk ziemi, na którym coś już rośnie
for x,z,y,d,o in((9.9,14.6,YP,(1.3,.22,1.0),(.25,.4,.1)),(10.5,15.3,YP,(.9,.22,.8),(-.3,1.2,.2)),(9.3,14.2,YP+.1,(.7,.2,.9),(.6,.2,-.3)),(9.2,19.7,YP+.15,(1.5,.24,1.2),(.18,.7,-.12)),(10.1,20.5,YP+.1,(1.2,.24,1.0),(-.45,.1,.15)),(8.8,20.7,YP+.2,(.9,.22,.8),(.5,2.,.3))): kaw(x,y,z,d,o)
for _ in range(34): c=(9.9,14.8) if LOS()<.5 else (9.5,20.1); grz(c[0]+rng.normal()*.9,YP+(.05 if c[1]<17 else .35),c[1]+rng.normal()*.8,.10+rng.exponential(.12))
for x,z,y in((9.7,14.9,YP+.2),(10.2,14.3,YP+.1),(9.4,20.0,YP+.42),(9.9,19.6,YP+.40)): podusz(x,y,z,.55+.3*LOS(),.16)
for x,z,y in((9.8,14.7,YP+.34),(9.3,20.2,YP+.56),(9.9,19.7,YP+.52)): paproc(x,y,z,.62)
# płyta posadzki zwisa na zbrojeniu do środka zapadliska
for (x,z),(ex,ez),w,l,o in(((11.0,14.6),(-1,.1),1.1,.9,.9),((9.3,21.45),(.1,-1),1.2,.95,1.0),((8.3,19.6),(1,.05),1.0,.7,1.15)):
    d=np.array([ex,0,ez])/math.hypot(ex,ez); t=np.array([-d[2],0,d[0]]); v=d*math.cos(o)*l+np.array([0,-math.sin(o)*l,0]); n_=np.cross(v,t); n_=n_/np.linalg.norm(n_)*(1 if n_[1]>0 else -1); a=np.array([x,-.04,z]); P4=np.array([a-t*w/2,a+t*w/2,a+t*w*.36+v,a-t*w*.42+v*.86]); D_=-n_*.16
    sciana(P4,np.array([[0,1,2],[0,2,3]]),n_,'h-posadzka',P4[:,[0,2]]/3.2,(.80,.78,.74),'z',ID); sciana(P4+D_,np.array([[0,1,2],[0,2,3]]),-n_,'przelom',P4[:,[0,2]],(.7,.68,.62),'z',ID)
    for i in range(4): q=np.array([P4[i],P4[(i+1)%4],P4[(i+1)%4]+D_,P4[i]+D_]); sciana(q,np.array([[0,1,2],[0,2,3]]),q.mean(0)-(P4.mean(0)+D_/2),'przelom',np.array([[0,0],[1,0],[1,.2],[0,.2]]),(.74,.72,.67),'z',ID)
    for i in(1,2): pret(P4[3]+(P4[2]-P4[3])*i/3+D_/2,v,.35,.6)
# --- windy: kabina runęła z góry, wybiła front szybu i leży na rumowisku ---
rant(LG.intersection(box(23.,.05,29.3,3.2)),lambda u,v,w:(.40-w,v,u),0.,.34,am=.12,krok=.30,prety=.45,filtr=lambda c:c[1]>.12,opad=.3)
rant(US,lambda u,v,w:(u,3.34+w,v),0.,.26,am=.14,krok=.32,prety=.8,filtr=lambda c:c[0]>.3,opad=1.5)
for g in zl(US.buffer(.2)): V,T=troj(g); sciana(np.array([(a,7.0,b_) for a,b_ in V]),T,[0,-1,0],'s-tynk',V/1.2,(.50,.48,.43),'z',ID)      # przez dziurę widać sufit pierwszego piętra
def rum(x,z):      # rumowisko: najwyżej w szybie, spływa językiem w korytarz
    x,z=np.asarray(x,float),np.asarray(z,float); r=np.hypot((x+.9)/np.where(x>-.9,8.3,3.4),(z-25.4-.10*(x+.9))/(2.9+.05*x)); return 2.05*np.clip(1-r,0,1)**1.25+.16*np.array([SZUMI(a*1.7,b_*1.9,4.) for a,b_ in np.c_[x.ravel(),z.ravel()]]).reshape(x.shape)*(r<.93)-.09*(r>.82)
X,Z=np.arange(-3.7,8.1,.42),np.arange(22.9,29.5,.42); XX,ZZ=np.meshgrid(X,Z,indexing='ij'); YY=rum(XX,ZZ); XX=XX+.16*(LOS(XX.shape)-.5); ZZ=ZZ+.16*(LOS(XX.shape)-.5); V=np.c_[XX.ravel(),YY.ravel(),ZZ.ravel()]; nz=len(Z); T=[]
for i in range(len(X)-1):
    for j_ in range(nz-1):
        a,b,c,d=i*nz+j_,(i+1)*nz+j_,(i+1)*nz+j_+1,i*nz+j_+1
        for t in(((a,b,c),(a,c,d)) if (i+j_)%2 else ((a,b,d),(b,c,d))):
            q=V[list(t)]; r=(q[:,1]>-.02).any()
            if r and not(q[:,0].min()<.35 and q[:,0].max()>.0 and not w_dz(LG,q[:,2].mean(),max(.1,q[:,1].mean()))): T.append(t)
sciana(V,np.array(T),[0,1,0],'przelom',np.c_[V[:,0]*.9,V[:,2]*.9+V[:,1]*.5],(.70,.67,.60),'z',ID)
yr=lambda x,z:float(rum(np.array([x]),np.array([z]))[0])
for x,z,d,o in((.9,24.0,(1.5,.5,1.1),(.3,.5,.35)),(2.6,26.9,(1.7,.55,1.2),(-.2,1.1,-.25)),(4.1,25.1,(1.3,.5,.9),(.15,.3,-.3)),(5.6,26.2,(1.0,.4,.8),(.2,2.,.1)),(6.9,24.9,(.8,.35,.7),(.1,.8,.1)),(3.4,23.9,(1.0,.42,.8),(-.3,2.2,.2)),(8.4,25.9,(.6,.3,.5),(.1,1.4,0)),(-.6,27.7,(1.4,.5,1.1),(.4,.2,.3)),(9.6,24.6,(.42,.22,.36),(0,.4,.1)),(1.2,28.3,(.9,.4,.7),(.2,.2,.2))): kaw(x,max(yr(x,z)-.16,-.02),z,d,o)
kaw(1.6,yr(1.6,25.9)-.25,25.9,(2.1,.72,1.5),(.35,.5,.30),'deski',(.90,.89,.85)); kaw(3.0,yr(3.,25.9)-.1,25.4,(1.1,.6,.8),(-.5,1.9,.4),'deski',(.88,.87,.83))      # kawał korony z ośmiokąta
for _ in range(95): x,z=-3.2+12.8*LOS()**1.3,25.5+rng.normal()*1.5; 23.<z<29.2 and grz(x,max(yr(x,z),0)+.02,z,.10+rng.exponential(.13),(.78,.75,.69) if LOS()<.86 else (.55,.33,.27))
# kabina: pogięta skrzynia z forniru i blachy, na boku
Mk=ry_(.35)@rx_(.42)@np.array([[math.cos(-.55),-math.sin(-.55),0],[math.sin(-.55),math.cos(-.55),0],[0,0,1.]]); oK=np.array([.1,1.05,24.55]); kp=lambda *a:Mk@np.array(a,float)+oK; kv=lambda *a:Mk@np.array(a,float); FO,BL,AL=(.335,.205,.12),(.40,.38,.34),(.50,.49,.45)
blacha(kp(-.95,0,-.8),kv(1.9,0,0),kv(0,0,1.6),4,4,.05,(.25,.22,.19),s=1.); blacha(kp(-.95,0,-.8),kv(1.9,0,0),kv(0,2.05,0),5,5,.17,FO,s=2.,brzeg=.05); blacha(kp(-.95,0,-.8),kv(0,0,1.6),kv(0,1.95,0),4,5,.19,FO,s=5.,brzeg=.06); blacha(kp(-.95,0,.8),kv(1.9,0,0),kv(-.12,1.35,-.1),5,4,.20,FO,s=7.,brzeg=.10); blacha(kp(-1.0,1.95,-.85),kv(2.0,-.35,0),kv(0,-.15,1.7),5,4,.16,BL,s=9.,brzeg=.05)
for a,b_ in(((-.97,-.03,-.82),(.97,-.03,-.82)),((-.97,-.03,.82),(.97,-.03,.82)),((-.97,-.03,-.82),(-.97,2.05,-.84)),((.97,-.03,-.82),(.90,1.9,-.9)),((-.97,-.03,.82),(-1.02,1.5,.70)),((-.97,2.02,-.84),(.9,1.72,-.9)),((-.97,2.0,-.8),(-1.,1.8,.8))): belka(kp(*a),kp(*b_),.11,(.34,.26,.20))
blacha(kp(-.90,.95,-.70),kv(0,0,1.1),kv(0,.09,0),3,1,.05,AL,s=3.)
rura(krzywa([kp(0,2.0,0),kp(.2,2.6,.1),(1.2,2.0,24.0),(2.0,1.05,23.8),(2.9,.95,24.5),(2.3,1.25,25.2),(1.5,1.9,24.6)]),.022,(.27,.23,.20),n=3,otw=(0,0),mat='pret')
# skrzydła drzwi: jedno zgięte leży na gruzie, drugie wyleciało w korytarz
blacha((4.2,yr(4.2,26.4)+.18,26.9),(1.95,-.30,.35),(-.15,.12,-.62),6,2,.10,(.54,.52,.46),s=4.); blacha((8.15,.05,23.75),(1.9,.10,.45),(-.10,.42,.48),6,2,.07,(.52,.50,.44),s=8.); blacha((.34,.05,28.65),(.25,2.1,.12),(.1,.05,.55),6,2,.09,(.50,.48,.42),s=6.)
# ślad po wewnętrznych drzwiach: listwa progu i dziury po ramie
for x0,x1 in((10.9,12.0),(12.75,14.1)): kosc(x0,x1,.0,.012,3.38,3.46,'mebel',(.27,.20,.15))
# --- zieleń: od progu w głąb, pod dziurą i przy zapadliskach ---
SCI=lambda x,z:abs(x-12.65)<.55 and z<22
for (x0,x1,z0,z1,ile,r0) in((7.5,17.5,.6,5.5,26,.34),(7.5,17.5,5.,12.,12,.26),(7.45,8.3,10,22,9,.30),(16.8,17.5,4,22,8,.24),(8.0,12.0,13.0,22.3,20,.26),(4.,11.,23.,29.3,16,.34)):
    for _ in range(ile):
        x,z=x0+(x1-x0)*LOS(),z0+(z1-z0)*LOS()
        if SCI(x,z) or w_dz(UH.buffer(.12),x,z) or (abs(x-12.5)<1.9 and z<3.7 and abs(x-12.5)>1.5): continue
        w=float(wilg(x,z)); 
        if LOS()<.25+w: podusz(x,max(0,yr(x,z) if z>22.9 else 0),z,r0*(.5+.9*LOS())*(.6+.7*w),.035+.06*w*LOS(),sp=.6+.7*LOS())
for _ in range(20): x,z=-2.6+8.5*LOS(),25.5+rng.normal()*1.25; 23.1<z<29 and podusz(x,yr(x,z)-.03,z,.22+.28*LOS(),.05+.06*LOS(),na=lambda a,b_:yr(a,b_)-.02)
for x,z,s in((1.9,24.6,.85),(3.6,26.3,.75),(.2,26.6,.9),(5.1,24.6,.6),(-1.4,26.1,.8),(2.6,25.0,.55),(8.05,1.15,.62),(17.0,1.3,.55),(8.3,21.3,.5),(11.15,15.9,.45)): paproc(x,max(yr(x,z),0) if z>22.9 else .02,z,s,8)
# przy progu: ziemia nawiana z zewnątrz, darń i trawa po bokach przejścia
ZI_=np.array([.235,.200,.135])
for x,z,r,h in((11.2,.9,.55,.10),(14.0,1.0,.60,.12),(14.3,2.2,.5,.07),(10.8,2.3,.42,.06),(13.9,4.4,.6,.05),(10.9,4.9,.5,.05),(8.6,1.3,.8,.10),(16.5,1.5,.8,.10)): podusz(x,0,z,r,h,ZI_,1.3); trawka(x+.2*(LOS()-.5),h*.6,z,.28+.16*LOS(),9); trawka(x-.2,h*.5,z+.15,.2+.12*LOS(),7)
for _ in range(44):
    x,z=7.7+9.6*LOS(),.6+rng.exponential(3.2)
    if z<12 and not SCI(x,z): trawka(x,.0,z,.10+.16*LOS(),5)
for _ in range(34): x,z=-2.4+9.5*LOS(),25.5+rng.normal()*1.4; 23.1<z<29.2 and trawka(x,max(yr(x,z),0),z,.16+.2*LOS(),6)
for g in(DZ1,DZ2):
    for i in range(16):
        p=g.exterior.interpolate(LOS(),normalized=True); c=g.centroid; d=np.array([p.x-c.x,p.y-c.y]); d/=np.hypot(*d); x,z=p.x+d[0]*.14,p.y+d[1]*.14
        if not SCI(x,z): trawka(x,0,z,.12+.14*LOS(),5); LOS()<.5 and podusz(x+d[0]*.12,0,z+d[1]*.12,.16+.14*LOS(),.05)
for _ in range(130):
    x,z=7.7+9.6*LOS(),.5+rng.exponential(4.5)
    if z<22 and not w_dz(UH,x,z): lisc_p(x,0,z,.05+.05*LOS())
# tynk i kawałki sufitu na podłodze
for _ in range(46):
    x,z=7.6+9.8*LOS(),4.+18*LOS()
    if not SCI(x,z) and not w_dz(UH.buffer(.1),x,z): grz(x,.02,z,.07+rng.exponential(.07),(.84,.81,.75))
