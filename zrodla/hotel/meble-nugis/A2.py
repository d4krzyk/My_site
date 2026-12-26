# świat Nugis, część A (drugi przebieg, „ręczna robota”): parter i pierwsze piętro. W komentarzu przy każdej rzeczy: jej cecha charakterystyczna
from stolarka import *; import W, uvm; uvm.KAFEL['a2-ekran']=2.7
D,KO,ME,LI,OB='drewno','kolory','metal','listwa','obicie'
BI,PS,PS2,CE,CE2,GR,NI,BL,MU,MU2,SA,BU,SA2,KR,MI,CN,PO,S1,S2,S3,BO,BO2,PA=(K[q] for q in 'biel piasek piasek2 cegla cegla2 granat niebieski blekit musztarda musztarda2 szalwia butelka szalwia2 krem miod czern porcelana szary1 szary2 szary3 bordo bordo2 papier'.split())
# ---------- własne narzędzia ----------
def zam(V,F,mat,k=None,kat=50):   # zamknięta bryła; sama pilnuje strony ścian
    V=np.array(V,float); W_=V-V.mean(0); v=sum(np.dot(W_[f[0]],np.cross(W_[f[i]],W_[f[i+1]])) for f in F for i in range(1,len(f)-1)); dodaj(V,F if v>0 else [f[::-1] for f in F],mat,None,kat,k)
def ringi(R,mat,k=None,kat=38,zawin=False):   # kolejne przekroje (listy punktów 3D) z zaślepkami; zawin: ostatni łączy się z pierwszym
    m=len(R[0]); n=len(R); F=[[i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n if zawin else n-1) for j in range(m)]; zam([p for r in R for p in r],F+([] if zawin else [list(range(m)),[(n-1)*m+j for j in range(m)][::-1]]),mat,k,kat)
def _lam(P,r=.010,mat='obicie',kolor=None):   # lamówka jako zamknięta pętla (wersja ze stolarki nakładała końcówkę na początek: czarna plama)
    P=[np.array(p,float) for p in P]; n=len(P); nn=np.sum([np.cross(P[i],P[(i+1)%n]) for i in range(n)],0); nn/=np.linalg.norm(nn); R=[]
    for i,p in enumerate(P): d=P[(i+1)%n]-P[i-1]; d/=np.linalg.norm(d); u=np.cross(d,nn); u/=np.linalg.norm(u); R.append([p+u*r,p+nn*r,p-u*r,p-nn*r])
    ringi(R,mat,kolor,50,True)
def tasma(P,w,g,mat=ME,k=None,x=0,kat=38):   # gięty płaskownik w płaszczyźnie yz, P: [(y,z)], szerokość w wzdłuż x, grubość g
    P=np.array(P,float); R=[]
    for i,p in enumerate(P): d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])*g/2; W_=w[i] if hasattr(w,'__len__') else w; R.append([(x+sx*W_/2,p[0]+q*n[0],p[1]+q*n[1]) for sx,q in ((-1,-1),(1,-1),(1,1),(-1,1))])
    ringi(R,mat,k,kat)
def pionowo():   # słoje żłobków ciągłe w pionie, bez przerw na załamaniach: szerokość liczona po obwodzie przekroju, denka mają własny, poziomy słój
    q=CZ[-1]; P=np.asarray(q[0],float); m=len(q[1][-1]); r=P[:m]; L=np.r_[0,np.cumsum(np.linalg.norm((np.roll(r,-1,0)-r)[:,[0,2]],axis=1))]
    def uv(f):
        if len(f)>4 or len({v//m for v in f})==1: return [(P[v][2]/1.2+.06,P[v][0]/1.2+.3) for v in f]
        k=[v%m for v in f]; z=0 in k and m-1 in k; return [((L[m] if z and i==0 else L[i])/1.2,P[v][1]/1.2) for i,v in zip(k,f)]
    CZ[-1]=(*q[:3],[uv(f) for f in q[1]],*q[4:])
def rzut(a,b,s,mat=None,uv0=(.5,.5),i=-1):   # malunek albo słój położony wprost na część: a w prawo, b w górę, s metrów na całą teksturę (liczba albo para); wąskie boki dostają głębokość zamiast rozmazania
    a,b=[np.array(v,float)/np.linalg.norm(v) for v in (a,b)]; n=np.cross(a,b); q=CZ[i]; P=np.asarray(q[0],float); c=(P.max(0)+P.min(0))/2; sx,sy=s if hasattr(s,'__len__') else (s,s); U=[]
    for f in q[1]:
        N=np.abs(sum((np.cross(P[f[k]]-P[f[0]],P[f[(k+1)%len(f)]]-P[f[0]]) for k in range(len(f))),np.zeros(3))@np.array([a,b,n]).T); k=int(np.argmax(N*[1,1,1.35])); o=[float(np.mean((P[f]-c)@w)) if k==j else 0 for j,w in ((0,a),(1,b))]; g=((P-c)@n).max(); A_,B_=(-n*np.sign(o[0]),b) if k==0 else (a,-n*np.sign(o[1])) if k==1 else (a,b); o=[x+np.sign(x)*g for x in o]   # bok kartki zaczyna się tam, gdzie kończy się lico
        U.append([(((P[v]-c)@A_+o[0])/sx+uv0[0],((P[v]-c)@B_+o[1])/sy+uv0[1]) for v in f])
    CZ[i]=(q[0],q[1],mat or q[2],U,q[4],None if mat else q[5])
def obwod(m,s=1.2,i=-1):   # rama jako pętla przekrojów po m punktów: słój biegnie wzdłuż każdego boku, w narożach łączenie na skos
    q=CZ[i]; P=np.asarray(q[0],float); n=len(P)//m; r=P[:m]; L=np.r_[0,np.cumsum(np.linalg.norm(np.roll(r,-1,0)-r,axis=1))]; C=P.reshape(n,m,3).mean(1); U=[]
    for f in q[1]:
        S_=sorted({v//m for v in f}); a,b=(S_[1],S_[0]) if S_==[0,n-1] and n>2 else S_; d=C[b]-C[a]; d/=np.linalg.norm(d); J=[v%m for v in f]; z=0 in J and m-1 in J; U.append([((L[m] if z and j==0 else L[j])/s+.27*a,(P[v]-C[a])@d/s+.31*a) for v,j in zip(f,J)])
    CZ[i]=(*q[:3],U,*q[4:])
def oprawa(m,s=1.2,i=-1):   # rama z lico(): słój biegnie dookoła ramy, wzdłuż jej boków; plecy mają zwykłe deski
    q=CZ[i]; P=np.asarray(q[0],float); r=P[:m]; L=np.r_[0,np.cumsum(np.linalg.norm(np.roll(r,-1,0)-r,axis=1))]; E_=np.roll(r,-1,0)-r; E_/=np.linalg.norm(E_,axis=1)[:,None]; R=P.reshape(-1,m,3); X=(R+np.roll(R,-1,1))/2; X=np.diff(X,axis=0); X-=(X*E_).sum(2,keepdims=True)*E_; H=np.concatenate([np.zeros((1,m)),np.cumsum(np.linalg.norm(X,axis=2),axis=0)]); W_=slojeuv(P,q[1],'drewno'); U=[]
    for f,w in zip(q[1],W_):
        if len({v//m for v in f})==1: U.append(w); continue
        J=[v%m for v in f]; z=0 in J and m-1 in J; k=m-1 if z else min(J); U.append([(H[v//m][k]/s+.06,(L[k]+(P[v]-r[k])@E_[k])/s) for v in f])
    CZ[i]=(*q[:3],U,*q[4:])
def okladka(nr,w): rzut((-1,0,0),(0,1,.2),w*3.2,'a2-okladki',((nr%3+.5)/3,1-(nr//3+.5)/3))   # obrazek nr z arkusza ilustracji, w: szerokość na okładce
def ciag(T,prof,mat,k=None,kat=38): ringi([[(x+nx*o,y,z+nz*o) for o,y in prof] for x,z,nx,nz in T],mat,k,kat)
def cap(f,M):   # wykonaj f i przekształć to, co zbudowała
    St=list(CZ); CZ.clear(); f(); N=list(CZ); CZ.clear(); CZ.extend(St)
    for P,F,m,uv,kat,kol in N: CZ.append((np.array([M(tuple(v)) for v in P]),F,m,uv,kat,kol))
sk_=lambda a,b,c,x=0,y=0,z=0:(lambda p:(p[0]*a+x,p[1]*b+y,p[2]*c+z))
bk=lambda x,s=1,zb=0:(lambda p:(x-p[2]*s+s*zb*p[1],p[1],p[0]))   # obrys (z,y) -> deska stojąca bokiem w x
wz=lambda z:(lambda p:(p[0],p[1],p[2]+z))
def plytka(obr,g,mat=D,k=None,mac=nic,f=0): # tania deska bez faz (f: ścięcie obrysu od przodu, -z)
    R=[[(x,y,g/2) for x,y in obr],[(x,y,-g/2+(f*.6)) for x,y in obr]]+([[(x,y,-g/2) for x,y in odsun(obr,f)]] if f else []); ringi([[mac(p) for p in r] for r in R],mat,k,30)
def kc(x0,x1,y0,y1,z0,z1,k,f=.01,mac=None,mat=KO):   # klocek ze ściętą górą, 20 trójkątów
    R=lambda y,o:(y,[(x1-o,z1-o),(x0+o,z1-o),(x0+o,z0+o),(x1-o,z0+o)]); loft([R(y0,0),R(y1-f,0),R(y1,f)],mat,k,30,mac)
FR=lambda p:(p[0],p[2],-p[1])   # loft od tyłu do przodu: „wysokość” q rośnie w stronę -z
Q8=lambda w,h,cx,cy,r:[(cx+w,cy-h+r),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
def lico(R,mat,k=None,kat=35,dol=True,gora=True): loft([(-z,o) for z,o in R],mat,k,kat,FR,dol,gora)  # R: [(z, obrys xy)] od tyłu do przodu
def przod(x,y,z): return lambda p:(x+p[0],y+p[2],z-p[1])   # toczone przodem do -z
def bokiem(x,y,z,s=1): return lambda p:(x+s*p[1],y-s*p[0],z+p[2])   # toczone osią w ±x
def tarcza(x,y,z,r,g=.03,mat=ME,k=None,n=8,s=.88): toczone([(r,0),(r,g*.6),(r*s,g),(0,g)],mat,k,n,mac=przod(x,y,z),kat=38)
def zegarek(x,y,z,r,wsk=.6,kob=ME): # tarcza we wpuszczonej obręczy, z jedną wskazówką
    toczone([(r*.9,-.004),(r*1.16,-.004),(r*1.16,.012),(r*1.02,.022),(r*.92,.022),(r*.92,.010),(0,.010)],kob,None,8,mac=przod(x,y,z),kat=35); toczone([(r*.90,.004),(r*.90,.0135),(0,.0135)],KO,PO,8,mac=przod(x,y,z))
    c,s=cos(wsk),sin(wsk); klocek(-.12*r,.12*r,-.2*r,.78*r,z-.018,z-.010,KO,BO2,lambda p:(x+p[0]*c+p[1]*s,y-p[0]*s+p[1]*c,p[2])); toczone([(r*.14,.008),(r*.14,.022),(0,.024)],KO,CN,6,mac=przod(x,y,z))
def kolnierz(x,y,z,r,mat=ME,k=None,d='g'):  # kołnierz, w którym siedzi rura; d: g w górę, d w dół, p ku -z
    M={'g':lambda p:(x+p[0],y+p[1],z+p[2]),'d':lambda p:(x+p[0],y-p[1],z-p[2]),'p':przod(x,y,z)}[d]; toczone([(r*1.95,-.004),(r*1.95,.006),(r*1.35,.012),(r*1.25,.026),(r*.98,.028)],mat,k,8,mac=M,kat=35)
def kolko(x,z,y,r=.05,g=.036,k=CN):  # kółko w widełkach pod płytą o spodzie y
    toczone([(r*.42,-g/2-.004),(r*.42,-g/2),(r*.92,-g/2),(r,-g*.22),(r,g*.22),(r*.92,g/2),(r*.42,g/2),(r*.42,g/2+.004)],KO,k,8,mac=bokiem(x,r,z),kat=38)
    for s in (-1,1): plytka([(-.012,r-.014),(.012,r-.014),(.022,y-.010),(-.022,y-.010)],.007,ME,None,bk(x+s*(g/2+.007)))
    klocek(x-g/2-.011,x+g/2+.011,y-.013,y+.003,-.024,.024,ME,None,wz(z))
    CZ[-2]=(CZ[-2][0]+np.array([0,0,z]),*CZ[-2][1:]); CZ[-3]=(CZ[-3][0]+np.array([0,0,z]),*CZ[-3][1:])
def kolka(px,pz,y,r=.05,g=.036): [kolko(sx*px,sz*pz,y,r,g) for sx in (-1,1) for sz in (-1,1)]
def pokretlo(x,y,z,k,r=.026,d='g'): # krzyżowy kurek z kolorowym oczkiem
    M=(lambda p:(x+p[0],y+p[1],z+p[2])) if d=='g' else przod(x,y,z); toczone([(r,-.003),(r,.007),(r*.45,.011),(r*.45,.034)],ME,None,8,mac=M,kat=35)
    for q in (.4,.4+pi/2): deska([(-r*1.4,-.010),(r*1.4,-.010),(r*1.4,.010),(-r*1.4,.010)],.018,ME,None,.004,lambda p,q=q:M((p[0]*cos(q)-p[1]*sin(q),.040+p[2],p[0]*sin(q)+p[1]*cos(q))))
    toczone([(r*.55,.046),(r*.55,.053),(0,.056)],KO,k,8,mac=M)
def panel(a,b,c,d,z,e=.045,h=.05,mat=D,k=None,g=.016): # wypukła płycina w ramiaku drzwi, ścięta u góry
    plytka([(b-e,c+e),(b-e,d-e-h),(b-e-h*.8,d-e),(a+e+h*.8,d-e),(a+e,d-e-h),(a+e,c+e)],g,mat,k,wz(z-g*.3),.007)
def cokol(x0,x1,z0,z1,h=.10,mat=LI,k=None): warstwy([((x0+x1)/2+x,(z0+z1)/2+z) for x,z in obrys((x1-x0)/2,(z1-z0)/2,.02)],[(0,.012),(h*.35,0),(h,0)],mat,k)
def kont(x0,x1,z0,z1,y0,y1,n,uch='pol',mat=D,k=None,ku=None,wys=None):   # kontenerek: skrzynia z otworami, szuflady, wcięty cokół
    g=.026; H=wys or [1]*n; q=(y1-y0-g*(n+1))/sum(H); y=y0+g; O=[]
    for h in H: O.append((x0+g,x1-g,y,y+h*q)); y+=h*q+g
    skrzynia(x0,x1,y0,y1,z0,z1,O,mat,k,r=.022); [szuflada(*o,z0,mat,k,uch,ku) for o in O]; cokol(x0+.03,x1-.03,z0+.045,z1-.03,y0+.008)
def boczek(q,h,wc=.045,sc=.055): return [(-q,0),(-q,h-.17),(-q+sc,h-.05),(q,h-.05),(q,0),(q-.06,0),(q-.095,wc),(-q+.095,wc),(-q+.06,0)]   # bok regału z wycięciem na dole
def regal(w,h,d,PO,b=None,mat=D,k=None,kp=None,cz=0):   # regał z rodziny w_regal: rzeźbione boki, półki z noskiem, cokół
    q=d/2-.005; 
    for s in (-1,1): deska(b or boczek(q,h),.042,mat,k,.007,bk(s*(w/2-.035),s))
    klocek(-w/2+.05,w/2-.05,.06,h-.05,q-.028,q-.008,mat,k if kp is None else kp); a=w/2-.055
    deska([(-a,.085),(-a,.012),(-a+.08,.012),(-a+.13,.042),(a-.13,.042),(a-.08,.012),(a,.012),(a,.085)],.020,LI,None,.004,wz(-q+.035)); blat(obrys(w/2,d/2-.002,.03,luk=(.010,0,0)),h-.055,h,mat,k)
    for y in PO: klocek(-a,a,y-.03,y,-q+.022,q-.026,mat,k); plytka([(-a,-.036),(a,-.036),(a,.006),(-a,.006)],.016,mat,k,lambda p,y=y:(p[0],y+p[1],p[2]-q+.018),.005)
def ksiazka(x,y,w,h,g,c,zf,st=0):  # okładka, blok kartek, pasek na grzbiecie; zf: gdzie jest grzbiet
    y-=.004; M=lambda p:(x+p[0]*cos(st)+p[1]*sin(st),y+p[1]*cos(st),p[2]+zf+g/2); plytka([(w,0),(w,h),(0,h),(0,0)],g,KO,c,M,.006); klocek(.007,w-.007,h-.004,h+.001,-g/2+.02,g/2-.008,KO,PA,M)
def pudlo(x,y,z,w,h,d,c,et=False): # pudełko z nasuwaną pokrywą i etykietą
    y-=.004; warstwy([(a+x,b+z) for a,b in obrys(w/2,d/2,.012)],[(y,.005),(y+.008,0),(y+h*.80,0)],KO,c); warstwy([(a+x,b+z) for a,b in obrys(w/2+.008,d/2+.008,.015)],[(y+h*.74,.0),(y+h-.008,0),(y+h,.010)],KO,c)
    if et: klocek(x-w*.17,x+w*.17,y+h*.26,y+h*.52,z-d/2-.004,z-d/2+.004,KO,PA)
def sloj(x,y,z,k,h=.18,r=.06,kl=CN,et=None): # słój z szyjką, nakrętką i etykietą
    y-=.004; toczone([(r*.86,0),(r,.016),(r,h*.62),(r*.70,h*.78),(r*.70,h*.84)],KO,k,8,x,z,y,kat=40); toczone([(r*.80,h*.80),(r*.84,h*.83),(r*.80,h),(0,h)],KO,kl,8,x,z,y,kat=35)
    if et is not None: a=r*.95; klocek(x-r*.40,x+r*.40,y+h*.20,y+h*.52,z-r*.94-.004,z-r*.90,KO,et)
def butla(x,y,z,k,h=.30,r=.048,et=None): # butelka: ramiona, szyjka z kryzą, korek, etykieta
    y-=.004; toczone([(r*.86,0),(r,.014),(r*.97,h*.50),(r*.62,h*.66),(r*.36,h*.74),(r*.33,h*.90),(r*.45,h*.91),(r*.45,h*.95),(r*.33,h*.955)],KO,k,8,x,z,y,kat=42); toczone([(r*.30,h*.95),(r*.34,h*1.0),(0,h*1.01)],KO,PS2,6,x,z,y)
    if et is not None: toczone([(r*1.0,h*.16),(r*1.035,h*.17),(r*1.03,h*.40),(r*.99,h*.41)],KO,et,8,x,z,y,kat=40); CZ[-1]=(CZ[-1][0],CZ[-1][1][:-2],*CZ[-1][2:])
def kubek(x,y,z,k=PO,r=.040,h=.062): y-=.004; toczone([(r*.62,0),(r*.70,.006),(r,h),(r*.86,h),(r*.55,h*.45),(0,h*.4)],KO,k,8,x,z,y,kat=45)
def walizka(x,y,z,w,h,d,k,kp=MI,odm=0):  # dwie skorupy ze szczeliną na zawiasach, pasy w szlufkach, rączka na okuciach
    y-=.003 if y else 0; O=lambda e,r=.055:Q8(w/2-e,h/2-e,x,y+h/2,r)
    for s in (-1,1): a,b=sorted((z+s*.006,z+s*d/2)); R=[(z+s*.004,O(.0)),(z+s*(d/2-.022),O(.0)),(z+s*d/2,O(.022,.045))]; lico(R[::-1] if s>0 else R,KO,k,35)
    lico([(z+.007,O(.007)),(z-.007,O(.007))],KO,CN)
    for s in (-1,1):
        q=x+s*w*.28; e=.006; ringi([[(q+u,yy,zz) for yy,zz in ((y+.004,z-d/2+.018),(y+.018,z-d/2-e),(y+h-.018,z-d/2-e),(y+h+e,z-d/2+.024),(y+h+e,z+d/2-.024),(y+h-.018,z+d/2+e),(y+.018,z+d/2+e),(y+.004,z+d/2-.018))] for u in (-.02,.02)],KO,kp,38)
        klocek(q-.030,q+.030,y+h*.60,y+h*.60+.055,z-d/2-.014,z-d/2-.002,ME)
        klocek(x+s*.085-.016,x+s*.085+.016,y+h-.004,y+h+.012,z-.022,z+.022,ME)
    pasek([(x-.085,y+h+.004,z),(x-.070,y+h+.040,z),(x+.070,y+h+.040,z),(x+.085,y+h+.004,z)],.018,.034,KO,kp,.005)
# ---------- recepcja: jedna lada z modułów o wspólnym przekroju ----------
def lada(tor,m,n,prz=()):   # żłobkowany front między listwą a cokołem, zaokrąglony blat z okapem, od strony obsługi półki między przegrodami
    T=[tor(i/m) for i in range(m+1)]; V=[];F=[];U=[]; dl=n*.172
    for i in range(4*n+1): x,z,nx,nz=tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n)); o=(0,.030,.040,.030)[i%4]; V+=[(x+nx*o,.13,z+nz*o),(x+nx*o,1.02,z+nz*o)]
    for i in range(4*n): u,v=i*dl/(4*n)/1.2,(i+1)*dl/(4*n)/1.2; F.append([2*i,2*i+1,2*i+3,2*i+2]); U.append([(u,.11),(u,.87),(v,.87),(v,.11)])
    N=len(V)//2; V+=[(p[0]+(tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n))[2])*-.045,p[1],p[2]+(tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n))[3])*-.045) for i,p in enumerate(V[::2])]+[(p[0]+(tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n))[2])*-.045,p[1],p[2]+(tor(min(1,(i//4+(0,.16,.5,.84)[i%4])/n))[3])*-.045) for i,p in enumerate(V[1::2])]
    a,b=lambda i:2*N+i,lambda i:3*N+i; gl=lambda i:.405+(.045+(0,.030,.040,.030)[i%4])/1.2
    for i in range(N-1): u,v=i*dl/(4*n)/1.2,(i+1)*dl/(4*n)/1.2; F+=[[2*i+1,b(i),b(i+1),2*i+3],[b(i),a(i),a(i+1),b(i+1)],[a(i),2*i,2*i+2,a(i+1)]]; U+=[[(gl(i),u),(.405,u),(.405,v),(gl(i+1),v)],[(u,.87),(u,.11),(v,.11),(v,.87)],[(.405,u),(gl(i),u),(gl(i+1),v),(.405,v)]]
    F+=[[0,a(0),b(0),1],[2*N-2,2*N-1,b(N-1),a(N-1)]]; U+=[[(.44,.11),(.405,.11),(.405,.87),(.44,.87)],[(.44,.11),(.44,.87),(.405,.87),(.405,.11)]]
    dodaj(V,F,D,U,48); ciag(T,[(-.001,.15),(-.001,1.04),(-.045,1.04),(-.045,.15)],D)
    ciag(T,[(.050,0),(.050,.125),(.030,.150),(-.55,.150),(-.55,0)],KO,CN); ciag(T,[(.046,.985),(.052,1.0),(.052,1.045),(-.01,1.045),(-.01,.985)],D)   # listwa zamyka żłobki od góry
    Tw=[tor(.02/dl),*T[1:-1],tor(1-.02/dl)]; ciag(Tw,[(-.04,.56),(-.04,.595),(-.555,.595),(-.565,.58),(-.555,.56)],D); ciag(Tw,[(-.548,.985),(-.548,1.05),(-.575,1.05),(-.575,.985)],D)
    ciag(T,[(-.625,1.052),(-.625,1.108),(-.605,1.130),(.052,1.130),(.092,1.112),(.100,1.085),(.082,1.058),(.040,1.038),(-.590,1.038)],LI,None,42)
    def przeg(x,z,nx,nz,s):
        tx,tz=-nz*s,nx*s; ringi([[(x+nx*o+tx*g,y,z+nz*o+tz*g) for o,y in ((-.03,.148),(-.03,1.045),(-.575,1.045),(-.575,.42),(-.555,.36),(-.555,.148))] for g in (0,.03)],D)
    a,b=T[0],T[-1]; przeg(*a,1); przeg(*b,-1)
    for t in prz: przeg(*tor(t),1)
prosta=lambda w:lambda t:(-w/2+w*t,-.265,0,-1)
def luk(t): a=t*pi/2; return (.65-1.2*cos(a),.65-1.2*sin(a),-cos(a),-sin(a))
@mebel
def a_lada_front(): lada(prosta(3.6),1,21,(.25,.5,.75))
@mebel
def a_lada_naroznik(): lada(luk,11,11)
@mebel
def a_lada_bok(): lada(prosta(1.24),1,7)
@mebel
def a_lada_koniec(): lada(prosta(.3),1,2)
@mebel
def a_pulpit_recepcji():   # trzy miejsca na kolana pod jednym długim blatem, łukowe fartuchy
    for s in (-1,1):
        a,b=sorted((s*.40,s*.93)); kont(a,b,-.185,.195,.10,.69,2,wys=[1.5,1])
        for z in (-.185,.185): noga2(s*1.755,z,.69,.065,.03)
        a,b=sorted((s*.92,s*1.70)); m=(a+b)/2; deska([(a,.69),(a,.61),(m-.22,.645),(m+.22,.645),(b,.61),(b,.69)],.024,D,None,.005,wz(-.165)); deska([(-.13,.69),(-.13,.60),(-.05,.62),(.05,.62),(.13,.60),(.13,.69)],.024,D,None,.005,bk(s*1.735,s)); pasek([(s*1.735,.20,-.168),(s*1.735,.20,.168)],.045,.024)
    deska([(-.41,.69),(-.41,.60),(-.26,.645),(.26,.645),(.41,.60),(.41,.69)],.024,D,None,.005,wz(-.165)); deska([(-1.70,.69),(-1.70,.45),(1.70,.45),(1.70,.69)],.022,D,None,.005,wz(.155))
    blat(obrys(1.80,.222,.05,luk=(.006,0,0)),.685,.76)
@mebel
def a_tablica_kluczy():   # łukowa korona nad wielkimi przegródkami, klucze z płaskimi brelokami
    for s in (-1,1): deska([(-.145,.045),(-.155,.10),(-.155,1.64),(-.125,1.80),(.155,1.80),(.155,0),(-.10,0)],.05,D,None,.008,bk(s*1.375,s))
    klocek(-1.36,1.36,.03,1.80,.115,.145,D); deska([(-1.41,1.735),(-1.20,1.70),(1.20,1.70),(1.41,1.735),(1.41,1.79),(1.15,1.815),(.60,1.860),(0,1.875),(-.60,1.860),(-1.15,1.815),(-1.41,1.79)],.045,D,None,.012,wz(-.145)); klocek(-1.39,1.39,1.775,1.806,-.13,.155,D)
    Y=(.075,.62,1.165); q=2.71/5
    for y in Y: klocek(-1.355,1.355,y-.035,y,-.135,.12,D); plytka([(-1.355,y-.045),(1.355,y-.045),(1.355,y+.018),(-1.355,y+.018)],.018,D,None,wz(-.140),.005)
    deska([(-1.355,.045),(-1.355,.0),(-1.1,.0),(-1.0,.022),(1.0,.022),(1.1,0),(1.355,0),(1.355,.045)],.02,LI,None,.004,wz(-.115))
    for j,y in enumerate(Y):
        for i in range(1,5): x=-1.355+i*q; plytka([(-.128,0),(-.128,.05),(-.085,.17),(-.085,.40),(-.128,.52),(-.128,.56),(.12,.56),(.12,0)],.026,D,None,lambda p,x=x,y=y:(x+p[2],y+p[1],p[0]))
    C=[NI,MU,BO2]; pusto=((1,0),(3,1),(2,2))
    for i in range(5):
        for j,y in enumerate(Y):
            x=-1.355+(i+.5)*q
            if (i,j) in pusto[:2]: plytka([(-.14,0),(.14,0),(.14,.20),(-.14,.20)],.018,KO,KR,lambda p,x=x,y=y:(x+p[0]+.12*p[1],y-.004+p[1],p[2]-.02+.36*p[1]),.003)
            if (i,j) in pusto: continue
            klocek(x-.014,x+.014,y+.435,y+.46,-.03,.12,ME); u=(-1)**(i+j); st=.05*u; M=lambda p,x=x,y=y,st=st:(x-.075*u+p[0]-st*(.40-p[1]),y+p[1],p[2]+.0)   # duży klucz: ucho, trzon, pióro
            toczone([(.040,-.011),(.076,-.011),(.076,.011),(.040,.011),(.040,-.011)],ME,None,8,mac=lambda p:M((p[0]+.075*u,.40+p[2],-p[1])),kat=35); klocek(-.013+.075*u,.013+.075*u,.06,.335,-.010,.010,ME,None,M); kc(.075*u-u*.0-.0 if u>0 else .075*u-.075,.075*u+(.075 if u>0 else 0),.065,.145,-.010,.010,None,.004,M,ME)
            M=lambda p,x=x,y=y,st=st:(x+p[0]+st*2.6*(.37-p[1]),y+.065+p[1],p[2]+.045); plytka([(.030,.385),(.090,.28),(.090,.12),(.055,.07),(-.055,.07),(-.090,.12),(-.090,.28),(-.030,.385)],.036,KO,C[j],M,.012)
@mebel
def a_szafka_recepcji():   # troje drzwi przesuwnych zachodzących na siebie w prowadnicach
    skrzynia(-1.16,1.16,.10,.785,-.14,.155,[(-1.125,1.125,.145,.745)],r=.02); cokol(-1.13,1.13,-.10,.125,.108)
    for a,b,z in ((-1.122,-.36,-.141),(.36,1.122,-.141),(-.405,.405,-.153)): plytka([(b,.150),(b,.740),(a,.740),(a,.150)],.018,D,None,wz(z+.009),.004); 
    for x in (-.45,.45): listewka(x+(-.02 if x<0 else .02),.45,-.140,.07)
    listewka(.34,.45,-.152,.07)
    for y in (.747,.143): klocek(-1.13,1.13,y-.012,y+.012,-.166,-.13,LI)
    blat(obrys(1.20,.170,.04,luk=(.008,0,0)),.775,.85)
def siatka_oparcia(M,w,h,g,mat=OB,k=None,ks=None): siedzisko(obrys(w,h/2,.05,w*.86,(0,.02,.0)),0,g,mat,k,M,.022,ks=ks)
@mebel
def a_krzeslo_obrotowe():   # gięta stalowa sprężyna łączy siedzisko z oparciem
    toczone([(.040,.085),(.052,.095),(.046,.13),(.030,.145),(.030,.21),(.022,.215),(.022,.385)],ME,None,8,kat=38)
    for i in range(5):
        a=pi/2+i*2*pi/5; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); ringi([[M((r,y+h*q,b*u)) for u,q in ((1,0),(.8,1),(-.8,1),(-1,0))] for r,y,b,h in ((.03,.088,.024,.045),(.12,.082,.021,.036),(.222,.066,.016,.022))],KO,CN,30)
        cap(lambda:kolko(0,0,.068,.028,.022),lambda p,c=c,s=s:(c*.205+p[0]*c-p[2]*s,p[1],s*.205+p[0]*s+p[2]*c))
    warstwy(obrys(.10,.10,.03),[(.375,.01),(.385,0),(.41,0)],KO,CN); O=obrys(.225,.215,.06,.195,(.018,0,.008)); blat(odsun(O,.012),.40,.435); siedzisko(O,.428,.485,puch=.022,ks=CE2)
    tasma([(.392,.06),(.392,.225),(.425,.262),(.54,.262),(.78,.258)],[.06,.06,.055,.045,.05],.014)
    siedzisko(obrys(.17,.14,.045,.205,(.0,.018,.0)),0,.05,mac=lambda p:(p[0],.745+p[2],.235-p[1]+.13*(p[2])-.8*p[0]**2+.012),puch=.018,ks=CE2); plytka(Q8(.10,.055,0,.70,.03),.014,D,None,lambda p:(p[0],p[1],p[2]+.245+.13*(p[1]-.745)))
jak('a_lampka','w_lampka',sk=(1.06,1.16,1.06)); jak('a_telefon','w_telefon')
@wisi
@mebel
def a_ksiega():   # wypukłe bloki kartek różnej grubości, tasiemka wychodząca za okładkę
    for s in (-1,1): deska([(s*.004,-.172),(s*.262,-.172),(s*.270,-.160),(s*.270,.160),(s*.262,.172),(s*.004,.172)],.014,KO,BO,.004,lambda p:(p[0],.007+p[2]+.0*p[0],p[1]))
    klocek(-.014,.014,0,.018,-.170,.170,KO,BO2)
    for s,h in ((-1,1.0),(1,.72)): X=[(.004,.013),(.004,.030),(.030,.030+.034*h),(.085,.030+.044*h),(.160,.030+.032*h),(.236,.018+.018*h),(.250,.013)]; ringi([[(s*x,y,z) for x,y in X] for z in (-.155,.155)],KO,PA,50); rzut((-1,0,0),(0,0,1),(.27,.35),'a2-pismo')
    ringi([[(x,y,z) for x in (-.011,.011)]+[(x,y+.003,z) for x in (.011,-.011)] for y,z in ((.034,.12),(.034,-.152),(.016,-.176),(.002,-.200),(.001,-.232))],KO,BO2,40)
    ringi([[(.10+t*.10+r*cos(a)*.8,.054+r*(1+sin(a))-.10*t*.10,.06+t*.05+r*cos(a)*-.6) for a in (0,pi/3,2*pi/3,pi,4*pi/3,5*pi/3)] for t,r in ((-.25,.002),(-.05,.0075),(.9,.0085),(1.0,.005))],KO,GR,40)
@wisi
@mebel
def a_dzwonek(): # kopuła zawieszona nad podstawą, w szczelinie widać serce
    toczone([(.060,0),(.064,.008),(.060,.016),(.022,.022),(0,.022)],KO,CN,8,kat=38); toczone([(.012,.02),(.012,.034)],ME,None,6); toczone([(.044,.034),(.054,.030),(.056,.036),(.050,.056),(.036,.074),(.016,.083),(0,.084)],ME,None,8,kat=60); toczone([(.008,.082),(.008,.096),(.017,.099),(.017,.107),(.010,.112),(0,.112)],ME,None,8,kat=45)
@wisi
@mebel
def a_kartoteka():   # szufladka z niskim przodem, karty odchylone do tyłu
    for s in (-1,1): deska([(-.165,0),(-.165,.085),(-.10,.10),(.08,.165),(.165,.165),(.165,0)],.016,D,None,.004,bk(s*.140,s))
    klocek(-.135,.135,.004,.016,-.16,.16,D); deska([(-.135,0),(.135,0),(.135,.165),(.06,.178),(-.06,.178),(-.135,.165)],.016,D,None,.004,wz(.152)); deska([(-.149,0),(.149,0),(.149,.10),(.05,.092),(-.05,.092),(-.149,.10)],.018,D,None,.005,wz(-.158)); muszla(0,.05,-.161,.05)
    for i,k in enumerate((NI,KR,MU,KR,CE)): z=-.110+i*.050; t=.22; tab=k!=KR; h=.17+.006*(i%3); plytka([(-.122,.012),(.122,.012),(.122,h),(-.122,h)] if not tab else [(-.122,.012),(.122,.012),(.122,h),(-.02+i*.03,h),(-.03+i*.03,h+.032),(-.10+i*.03,h+.032),(-.11+i*.03,h),(-.122,h)],.020 if not tab else .012,KO,k,lambda p,z=z,t=t:(p[0],p[1],p[2]+z+t*(p[1]-.02)))
@wisi
@mebel
def a_zegar():   # schodkowa drewniana obręcz, stalowy rant, tarcza w głębi
    n=8; c=.45; toczone([(.40,-.035),(.44,-.03),(.455,-.012),(.450,.012),(.425,.030),(.405,.030),(.390,.012),(.390,-.035),(.40,-.035)],D,None,8,mac=przod(0,c,0),kat=35); toczone([(.40,-.034),(.40,-.024),(0,-.024)],D,None,8,mac=przod(0,c,0)); toczone([(.392,.004),(.398,.020),(.388,.026),(.368,.006),(.368,-.01),(.392,.004)],ME,None,8,mac=przod(0,c,0),kat=35)
    a=lambda i:2*pi*i/n+pi/n; R=.375; V=[(0,c,.0)]+[(cos(a(i))*R,c+sin(a(i))*R,.0) for i in range(n)]
    dodaj(V,[[0,1+(i+1)%n,1+i] for i in range(n)],'a2-zegar',[[(.5,.5),(.5-cos(a(i+1))*.48,.5+sin(a(i+1))*.48),(.5-cos(a(i))*.48,.5+sin(a(i))*.48)] for i in range(n)]); toczone([(.020,-.002),(.020,.010),(.012,.016),(0,.016)],KO,BO,8,mac=przod(0,c,0))
# ---------- hol ----------
@mebel
def a_wozek_bagazowy():   # dwa pałąki w tulejach spięte drążkiem z kulą, gumowy odbój dookoła platformy
    kolka(.205,.40,.140,.062,.040); O=obrys(.30,.525,.09,luk=(.012,.012,.0)); warstwy(odsun(O,.02),[(.138,.012),(.150,0),(.20,0)],D); warstwy(O,[(.160,.006),(.166,0),(.190,0),(.197,.006)],KO,CN); blat(odsun(O,.022),.194,.216); warstwy(odsun(O,.055),[(.212,0),(.224,0),(.232,.010)],KO,CE,30)
    for s in (-1,1):
        z=s*.42; rurka([(-.235,.20,z),(-.245,.75,z),(-.235,1.28,z),(-.185,1.50,z),(-.085,1.625,z),(0,1.648,z),(.085,1.625,z),(.185,1.50,z),(.235,1.28,z),(.245,.75,z),(.235,.20,z)],.019,n=6); [kolnierz(q*.235,.215,z,.021) for q in (-1,1)]
        toczone([(.026,-.035),(.030,-.028),(.030,.028),(.026,.035)],ME,None,8,mac=lambda p,z=z:(p[0],1.646-p[2],z+p[1])); toczone([(.014,1.664),(.014,1.676),(.030,1.692),(.032,1.712),(.018,1.734),(0,1.738)],ME,None,8,0,z,kat=50)
    rurka([(0,1.646,-.42),(0,1.646,.42)],.016,n=6)
@mebel
def a_walizka(): walizka(0,0,0,.58,.41,.20,CE2)
@mebel
def a_pulpit_portiera():   # boki jak wygięty kadłub: wąska talia, głowa wychylona ku portierowi
    B=[(-.185,.0),(-.175,.09),(-.150,.45),(-.165,.80),(-.215,1.085),(.200,.985),(.175,.80),(.150,.45),(.175,.09),(.185,0),(.10,0),(.07,.05),(-.07,.05),(-.10,0)]
    for s in (-1,1): deska(B,.045,D,None,.010,bk(s*.235,s))
    n=5; p=.43/n; prof=[(-.180,.08),(-.155,.45),(-.170,.80),(-.212,1.065)]
    ringi([[(-.215+(i+q)*p,y,z-(o-.3)*.026) for i in range(n) for q,o in ((0,0),(.2,.8),(.5,1),(.8,.8))]+[(.215,y,z+.008),(.215,y,z+.035),(-.215,y,z+.035)] for z,y in prof],D,None,40); pionowo()
    cokol(-.215,.215,-.165,.12,.09); klocek(-.215,.215,.50,.53,-.14,.13,D); klocek(-.215,.215,.085,.115,-.15,.15,D); pasek([(-.215,.515,.140),(.215,.515,.140)],.045,.018)
    T=lambda v:(v[0],v[1]-.235*(v[2]+.01),v[2]-.005); blat(obrys(.295,.245,.05,luk=(.012,0,0)),1.024,1.095,LI,None,T); plytka([(-.145,-.15),(.145,-.15),(.145,.15),(-.145,.15)],.010,KO,PA,lambda p:T((p[0],1.097+p[2],p[1]-.0))); rzut((1,0,0),(0,.229,-.973),.31,'a2-pismo'); deska([(-.20,0),(.20,0),(.20,.028),(.185,.042),(-.185,.042),(-.20,.028)],.018,D,None,.005,lambda p:T((p[0],1.092+p[1],p[2]+.195)))
@mebel
def a_dywan_okragly():   # wzór słońca z holu, gruby obszyty rant
    n=24; h=.022; c=lambda j,r=.465:(.5+cos(2*pi*j/n)*r,.5+sin(2*pi*j/n)*r); P=lambda r,y:[(cos(2*pi*i/n)*r,y,sin(2*pi*i/n)*r) for i in range(n)]
    dodaj([(0,h-.003,0)]+P(1.70,h-.003)+P(1.70,.003),[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+i,1+(i+1)%n,1+n+(i+1)%n,1+n+i] for i in range(n)]+[[1+n+i for i in range(n)]],'dywan',[[(.5,.5),c(i+1,.452),c(i,.452)] for i in range(n)]+[[c(i,.45),c(i+1,.45),c(i+1,.45),c(i,.45)] for i in range(n)]+[[c(i) for i in range(n)]],35); ringi([P(1.69,h-.006),P(1.70,h+.004),P(1.735,h+.004),P(1.75,0),P(1.69,0)],KO,KR,60,True)
@mebel
def a_wycieraczka():   # stalowa rama z rampą, w niej kokosowe pasy przykręcone listwami
    O=obrys(1.40,.90,.05); R=[(0,0),(.012,.018),(.020,.045),(.026,.052),(.026,.075),(.012,.080)]; ringi([[(x,y,z) for x,z in odsun(O,o)] for y,o in R],ME,None,30,False)
    for i in range(5): x=-1.30+i*.524; kc(x,x+.50,.010,.026,-.80,.80,PS2 if i%2==0 else S3,.007)
    for i in range(1,5): x=-1.312+i*.524; kc(x-.010,x+.010,.010,.031,-.81,.81,None,.004,None,ME)
@mebel
def a_popielnica():   # kosz z wahadłową klapką w pochyłej głowicy
    toczone([(.088,0),(.094,.012),(.090,.030),(.100,.10),(.122,.44),(.128,.455),(.120,.462)],KO,GR,8,kat=36); toczone([(.112,.455),(.112,.475)],KO,CN,8)
    lic=[(-.125,.472),(-.130,.50),(-.108,.605),(-.075,.635),(.085,.635),(.122,.60),(.130,.50),(.125,.472)]; deska(lic,.235,KO,KR,.022,lambda p:(-p[2]*(1-.6*max(0,p[1]-.5)),p[1],p[0]),35)
    n=np.array([0,.205,-.979]); v=np.array([0,.979,.205]); T=lambda p:tuple(np.array([0,.552,-.1185])+np.array([1,0,0])*p[0]+v*p[1]+n*(-p[2])); plytka(Q8(.082,.045,0,0,.014),.008,KO,CN,T); plytka(Q8(.074,.037,0,-.002,.012),.012,KO,GR,lambda p:T((p[0],p[1],p[2]-.008-.18*(p[1]-.037)*-1*.6)),.004)
@mebel
def a_stojak_gazety():   # odchylona drabinka na płozach, gazety w korytkach
    for s in (-1,1): deska([(-.178,0),(-.172,.045),(-.120,.075),(-.020,1.32),(.010,1.425),(.055,1.45),(.090,1.40),(.120,.90),(.160,.10),(.178,.045),(.178,0),(.10,0),(.06,.030),(-.06,.030),(-.10,0)],.040,D,None,.009,bk(s*.375,s))
    C=[(CE,KR,NI),(MU,GR,PS),(BL,CE2,SA)]
    for i in range(3):
        y=.14+i*.42; z=-.150+i*.036; T=lambda v,y=y,z=z:(v[0],v[1],v[2]+z+.20*(v[1]-y)); klocek(-.36,.36,y,y+.028,-.012,.13,D,None,T); klocek(-.36,.36,y,y+.36,.12,.14,D,None,T); pasek([(-.36,y+.042,z-.002),(0,y+.036,z-.008),(.36,y+.042,z-.002)],.08,.022,H=[.094,.082,.094])
        for j in range(3):
            x=-.236+j*.236; k=C[i][j]; d=.03*(j%2); plytka([(x-.098,y+.020),(x+.098,y+.020),(x+.098,y+.355+d),(x-.098,y+.355+d)],.026,KO,k,lambda p,T=T:T((p[0],p[1],p[2]+.075)),.004); q=KR if k not in (KR,PS) else CE; klocek(x-.07,x+.07,y+.17,y+.28,.055,.064,KO,q,T); okladka((0,3,5,1,4,8,7,6,2)[i*3+j],.14)
@mebel
def a_lawka():   # boki z jednej giętej ramy: noga przechodzi w oparcie; trzy szyte siedzenia
    B=[(-.275,0),(-.235,0),(-.190,.255),(.105,.235),(.175,0),(.225,0),(.165,.30),(.205,.56),(.275,.80),(.235,.805),(.160,.60),(.110,.345),(-.215,.345),(-.245,.32)]
    for x in (-.80,0,.80): deska(B,.042,D,None,.008,bk(x))
    for z,y in ((-.17,.30),(.06,.295)): pasek([(-.84,y,z),(.84,y,z)],.060,.032)
    for y,z in ((.50,.180),(.72,.243)): pasek([(-.84,y,z),(.84,y,z)],.055,.024)
    for i in range(3): x=-.585+i*.585; siedzisko(obrys(.280,.215,.035,luk=(.016,0,0)),.352,.455,mac=lambda p,x=x:(p[0]+x,p[1]-.07*(p[2]),p[2]-.055),puch=.028); siedzisko(obrys(.272,.185,.045,luk=(0,.02,0)),0,.065,mac=lambda p,x=x:(p[0]+x,.635+p[2]*.97,.178-p[1]+.28*(p[2]+.1)),puch=.026)
@mebel
def a_donica():   # lastrykowa donica zawieszona w drewnianym stelażu
    rama(.205,.205,.215,.27,a=.042,g=.024,luk=.014,kop=.035); toczone([(.115,.115),(.125,.13),(.170,.275),(.205,.42),(.225,.43),(.235,.445),(.235,.50),(.222,.510),(.205,.500),(.200,.46)],'lastryko',None,8,kat=36); toczone([(.202,.455),(.12,.475),(0,.480)],KO,8,8,kat=60)
    rurka([(0,.46,0),(.025,.75,.01),(-.012,1.02,.0),(.006,1.30,0)],[.028,.022,.018,.010],KO,MI,6); [pasek([(-.20,.128,-q*.20),(.20,.128,q*.20)],.034,.030) for q in (-1,1)]
    rn=np.random.default_rng(5)
    for i in range(13): a=i*2.4+rn.uniform(-.2,.2); t=i/12; y=.70+t*.58; b=(0.0,y,0) if i%4 else (0,y,0); lisc_duzy(b,a,.45+.85*t**2+rn.uniform(-.1,.1),rn.uniform(.23,.27),.135,16 if i%3 else 17)
@wisi
@mebel
def a_tablica_pieter():   # listwy wsuwane w szyny, u góry wygięta głowica, wskaźnik bieżącego piętra
    G=[(.40,.04),(.40,.99),(.33,1.055),(0,1.10),(-.33,1.055),(-.40,.99),(-.40,.04),(-.36,0),(.36,0)]; lico([(.030,odsun(G,.006)),(.022,G),(-.018,G),(-.034,odsun(G,.014)),(-.034,odsun(G,.062)),(-.012,odsun(G,.070))],D,None,32); oprawa(9); lico([(.005,odsun(G,.066)),(-.0165,odsun(G,.066))],KO,GR)
    for i,l in enumerate((.36,.24,.42,.30,.38,.27)):
        y=.115+i*.140; klocek(-.325,.325,y-.012,y,-.026,-.010,ME); kc(-.215,-.215+l,y+.003,y+.055,-.026,-.012,KR,.004); kc(-.315,-.245,y+.003,y+.055,-.026,-.012,PS2 if i!=3 else MU,.004)
@mebel
def a_kabina_tel():   # skośnie wycięte boki z szybami, gruby okap ze światłem
    B=[(.435,0),(.435,2.10),(-.40,2.10),(-.43,2.02),(-.43,1.16),(-.27,.90),(-.27,.10),(-.30,0),(-.10,0),(-.06,.05),(.22,.05),(.26,0)]
    for s in (-1,1):
        deska(B,.050,D,None,.010,bk(s*.415,s)); G=[(-.315,1.22),(-.355,1.28),(-.355,1.86),(-.30,1.93),(.28,1.93),(.33,1.87),(.33,1.28),(.28,1.22)]; plytka(G,.058,'szklo',None,bk(s*.415,s)); 
        for g in (-.030,.030): ringi([[(s*.415+g+dx,y,z) for z,y in odsun(G,o)] for o,dx in ((-.022,-np.sign(g)*.010),(-.016,np.sign(g)*.007),(.004,np.sign(g)*.007),(.004,-np.sign(g)*.010))],D,None,30,True)
    klocek(-.40,.40,.06,2.10,.385,.425,D); panel(-.39,.39,.10,.86,.383,.05,.05); panel(-.39,.39,1.02,2.04,.383,.05,.05)
    warstwy(obrys(.455,.455,.09,luk=(.018,0,0)),[(2.06,.05),(2.10,.012),(2.13,0),(2.17,0),(2.20,.035)],D,None,32); toczone([(0,2.034),(.10,2.034),(.15,2.042),(.16,2.075)],'swiatlo',None,8)
    blat([(x,z+.20) for x,z in obrys(.388,.185,.03,luk=(.02,0,0))],.925,.985); [deska([(.38,.93),(.38,.76),(.33,.77),(.12,.90),(.10,.93)],.03,D,None,.006,bk(q*.30)) for q in (-1,1)]
    deska([(-.205,1.20),(-.215,1.26),(-.215,1.72),(-.185,1.765),(.125,1.765),(.155,1.72),(.155,1.26),(.145,1.20)],.03,D,None,.008,wz(.373)); P=[(.345,1.24),(.345,1.72),(.27,1.735),(.225,1.70),(.215,1.60),(.215,1.42),(.185,1.32),(.185,1.27),(.21,1.24)]; deska(P,.215,KO,CN,.014,lambda p:(.035-p[2],p[1],p[0]+.022),35)
    toczone([(.066,-.004),(.066,.008),(.058,.014),(0,.014)],KO,PO,8,mac=przod(.035,1.51,.239)); toczone([(.020,.012),(.018,.022),(0,.023)],KO,BO2,8,mac=przod(.035,1.51,.239)); 
    klocek(-.130,-.05,1.60,1.625,.265,.300,ME); pasek([(-.135,1.70,.232),(-.135,1.665,.205),(-.135,1.60,.195),(-.135,1.42,.195),(-.135,1.355,.205),(-.135,1.32,.232)],.030,.036,KO,CN,.007,H=[.050,.034,.026,.026,.034,.050]); klocek(-.154,-.116,1.590,1.63,.200,.30,ME)
    rurka([(-.135,1.325,.235),(-.125,1.16,.215),(-.06,1.075,.21),(.02,1.12,.23),(.045,1.25,.285)],.009,KO,CN,5); pudlo(.24,.985,.20,.18,.045,.22,CE,False)
# ---------- okienka, kiosk, szatnia ----------
@mebel
def a_lada_okienka():   # jeden kadłub: szuflady pośrodku, po bokach wnęki
    klocek(-.75,.75,.08,.94,.185,.212,D); cokol(-.74,.74,-.16,.19,.095); klocek(-.75,.75,.085,.115,-.19,.19,D)
    for s in (-1,1): deska([(-.205,.082),(-.205,.94),(.216,.94),(.216,.082)],.045,D,None,.008,bk(s*.755,s)); a,b=sorted((s*.29,s*.74)); klocek(a,b,.50,.53,-.17,.19,D)
    kont(-.30,.30,-.209,.19,.10,.935,3); blat(obrys(.80,.245,.045,luk=(.008,0,0)),.925,1.0)
    pudlo(-.52,.115,-.02,.30,.24,.24,PS2); pudlo(.52,.53,-.02,.26,.19,.22,CE)
@mebel
def a_hoker():   # cztery nogi ściągnięte ku górze, kwadratowa obręcz na stopy, niskie wygięte oparcie
    for sx in (-1,1):
        for sz in (-1,1): c=lambda y,o,a,sx=sx,sz=sz:[(sx*o+u*a,y,sz*o+v*a) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([c(.04,.167,.0165),c(.45,.118,.020),c(.72,.092,.024)],D,None,30); loft3([c(0,.172,.018),c(.048,.166,.021)],LI,None,30)
    O=[(-.142,-.142),(.142,-.142),(.142,.142),(-.142,.142)]; ringi([[(x*(1+q),.27+h,z*(1+q)) for q,h in ((.10,-.010),(.10,.010),(-.10,.010),(-.10,-.010))] for x,z in O],ME,None,30,True)
    warstwy(obrys(.125,.125,.035),[(.68,.012),(.70,0),(.738,0)],D); siedzisko(obrys(.185,.18,.075,luk=(.006,.006,.006)),.732,.795,puch=.024)
    for s in (-1,1): tasma([(.71,.10),(.722,.182),(.80,.200),(.93,.212)],.034,.012,x=s*.10)
    pasek([(-.175,.915,.150),(-.10,.925,.190),(0,.928,.203),(.10,.925,.190),(.175,.915,.150)],.10,.032,OB,None,.010,H=[.075,.10,.108,.10,.075])
jak('a_krzeslo','w_krzeslo')
def plaszcz(x,k,h=.92,y=1.50,o=1):   # opadające ramiona, rozszerzone poły zachodzące na siebie, kołnierz
    def r(yy,b,c,w=0): return [(x+o*b*.55,yy,-c),(x+o*b,yy,-c*.62),(x+o*(b*1.04),yy,0),(x+o*b*.92,yy,c*.7),(x+o*b*.4,yy,c),(x-o*b*.45,yy,c),(x-o*b*.95,yy,c*.6),(x-o*b,yy,-c*.1),(x-o*(b+w),yy,-c*.55),(x-o*b*.4,yy,-c*1.02)]
    ringi([r(y-h,.080,.225,.012),r(y-h*.96,.084,.228,.012),r(y-h*.50,.064,.178,.006),r(y-.22,.066,.185),r(y-.07,.058,.170),r(y-.015,.036,.09),r(y+.01,.026,.05)],KO,k,60)
    for s in (-1,1): ringi([[(x+a*cos(q)*.9,yy,zz+a*sin(q)*.9) for q in np.arange(6)*pi/3] for yy,zz,a in ((y-.055,s*.140,.045),(y-.13,s*.192,.054),(y-.36,s*.225,.048),(y-.62,s*.215,.046),(y-.635,s*.215,.036))],KO,k,60)
    ringi([[(x+u,yy,zz) for u,yy,zz in ((-b,y-.030,c),(b,y-.030,c),(b*.7,y+.030,c*.6),(-b*.7,y+.030,c*.6))] for b,c in ((.046,-.075),(.046,.075))],KO,k,40)
    rurka([(x,y,0),(x,y+.13,0)],.009,n=4)
@mebel
def a_wieszak_plaszcze():   # boki w kształcie litery A, półka z listew, płaszcze o różnej długości
    for s in (-1,1): 
        for q in (-1,1): ringi([[(s*1.05+u*.024,y,q*o+v*.030) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,o in ((0,.262),(1.66,.075),(1.80,.075))],D,None,30)
        pasek([(s*1.05,.30,-.23),(s*1.05,.30,.23)],.06,.030); pasek([(s*1.05,1.58,-.10),(s*1.05,1.58,.10)],.10,.034)
    for q in (-.12,0,.12): pasek([(-1.10,1.812,q),(1.10,1.812,q)],.034,.085,D,None,.007)
    rurka([(-1.04,1.59,0),(1.04,1.59,0)],.020,n=6); pasek([(-1.04,.30,0),(1.04,.30,0)],.055,.036)
    for x,k,h,o in ((-.80,GR,1.02,1),(-.56,PS2,.84,1),(-.32,CE,.95,-1),(.10,SA,.80,1),(.62,MU2,.96,-1),(.86,NI,.88,1)): plaszcz(x,k,h,1.475,o)
    toczone([(.155,1.824),(.172,1.836),(.165,1.846),(.104,1.846),(.098,1.925),(.075,1.945),(0,1.935)],KO,S3,8,.42,0,kat=40)
@mebel
def a_wieszak_stojacy():   # gięte haki i łukowe płozy wyrastają z jednego toczonego słupka
    for i in range(4):
        a=pi/4+i*pi/2; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2])
        ringi([[M((r,y+h*t,b*q)) for q,t in ((1,0),(1,1),(-1,1),(-1,0))] for r,y,b,h in ((.255,0,.016,.034),(.19,.050,.020,.044),(.085,.105,.022,.060),(.020,.20,.024,.10))],D,None,30)
        ringi([[M((r+q*g,y,b*v)) for q,v in ((1,1),(-1,1),(-1,-1),(1,-1))] for r,y,g,b in ((.020,1.28,.020,.016),(.075,1.335,.016,.015),(.155,1.39,.013,.014),(.195,1.47,.012,.013),(.190,1.53,.014,.015))],D,None,38); toczone([(.014,-.035),(.026,-.012),(.024,.012),(.010,.026),(0,.027)],LI,None,8,c*.190,s*.190,1.555,kat=50)
    toczone([(.030,.15),(.040,.17),(.040,.32),(.028,.35),(.024,1.20),(.036,1.24),(.036,1.36),(.026,1.40),(.022,1.60),(.034,1.62),(.034,1.65),(.020,1.70),(0,1.72)],D,None,8,kat=38)
@mebel
def a_regal_kiosk():   # dół głęboki, góra odchylona do tyłu jak lada z czasopismami
    B=[(-.172,0),(-.172,.86),(-.155,.93),(-.060,1.86),(-.035,1.945),(.172,1.945),(.172,0),(.10,0),(.07,.045),(-.07,.045),(-.10,0)]
    for s in (-1,1): deska(B,.045,D,None,.009,bk(s*.865,s))
    klocek(-.85,.85,.07,1.93,.135,.164,D); deska([(-.85,.105),(-.85,.012),(-.74,.012),(-.68,.045),(.68,.045),(.74,.012),(.85,.012),(.85,.105)],.022,LI,None,.004,wz(-.145)); blat([(x,q+.063) for x,q in obrys(.90,.115,.03,luk=(.010,0,0))],1.935,2.0)
    for y in (.13,.50): klocek(-.85,.85,y-.032,y,-.166,.14,D)
    blat([(x,q-.02) for x,q in obrys(.850,.155,.01)],.875,.925); C=[(CE,NI,KR,MU),(BL,GR,CE2,PS)]
    for r in (0,1):
        y=.921+r*.50; zz=-.110+r*.052; T=lambda v,y=y,zz=zz:(v[0],v[1],v[2]+zz+.102*(v[1]-y)); klocek(-.85,.85,y-.012,y+.49,.055,.075,D,None,T)
        if r: klocek(-.85,.85,y-.034,y,-.010,.06,D,None,T)
        pasek([(-.85,y+.045,zz-.012),(0,y+.040,zz-.020),(.85,y+.045,zz-.012)],.055,.020)
        for i in range(4): x=-.63+i*.42; k=C[r][i]; d=.025*((i+r)%2); T2=lambda v,T=T,y=y:T((v[0],v[1],v[2]+.10*(v[1]-y))); plytka([(x-.150,y-.004),(x+.150,y-.004),(x+.150,y+.385+d),(x-.150,y+.385+d)],.022,KO,k,lambda p,T2=T2:T2((p[0],p[1],p[2]+.012)),.004); klocek(x-.105,x+.105,y+.17,y+.33,-.004,.006,KO,KR if k not in (KR,PS) else CE,T2); okladka((5,1,2,7,8,0,4,3)[r*4+i],.21)
    for x,w,h,k in ((-.60,.42,.24,PS2),(-.12,.42,.24,PS2),(.42,.50,.28,NI)): pudlo(x,.13,-.02,w,h,.22,k)
    for i in range(4): sloj(-.68+i*.23,.50,-.03,(MU,BL,CE,MU)[i],.27,.088)
    pudlo(.50,.50,-.02,.50,.20,.22,CE)
def stelaz(w,h,d,Y,k=S1,kn=S3,krz=True):   # metalowy regał: słupki z kątownika, półki z zagiętym brzegiem, z tyłu krzyżulec
    for sx in (-1,1):
        for sz in (-1,1): x,z=sx*(w/2-.002),sz*(d/2-.002); L=[(x,z),(x-sx*.045,z),(x-sx*.045,z-sz*.014),(x-sx*.014,z-sz*.014),(x-sx*.014,z-sz*.045),(x,z-sz*.045)]; ringi([[(a,y,b) for a,b in L] for y in (0,h)],KO,kn,30)
    for y in Y: warstwy(obrys(w/2-.010,d/2-.010,.012),[(y-.045,.010),(y-.040,0),(y-.008,0),(y,.008)],KO,k,30)
    if krz:
        for s in (-1,1): plytka([(-s*(w/2-.03),Y[0]+.02),(-s*(w/2-.03),Y[0]+.055),(s*(w/2-.03),Y[-1]-.06),(s*(w/2-.03),Y[-1]-.095)],.009,KO,kn,wz(d/2-.016+s*.0025))
def bagaz(x,y,z,w,h,d,k,kp,typ):   # trzy rodzaje bagażu na półkę: walizka, kufer z wiekiem, torba
    if typ==0: walizka(x,y,z,w,h,d,k,kp); return
    y-=.004
    if typ==1:
        warstwy([(a+x,b+z) for a,b in obrys(w/2,d/2,.02)],[(y,.008),(y+.01,0),(y+h*.68,0)],KO,k); warstwy([(a+x,b+z) for a,b in obrys(w/2+.010,d/2+.010,.025)],[(y+h*.62,.004),(y+h*.64,0),(y+h-.05,0),(y+h,.045)],KO,kp); klocek(x-.035,x+.035,y+h*.52,y+h*.72,z-d/2-.022,z-d/2+.01,ME)
    else:
        P=((-.92,0),(-1,.12),(-.86,.70),(-.32,1),(.32,1),(.86,.70),(1,.12),(.92,0)); ringi([[(x+u,y+v*h*.74,z+q*d/2) for q,v in P] for u in (-w/2,w/2)],KO,k,40); [ringi([[(x+s*w*.30+u,y+.001+v*h*.765,z+q*(d/2+.006)) for q,v in P] for u in (-.018,.018)],KO,kp,40) for s in (-1,1)]
        pasek([(x-w*.30,y+h*.70,z),(x-w*.18,y+h*.98,z),(x+w*.18,y+h*.98,z),(x+w*.30,y+h*.70,z)],.022,.030,KO,kp,.004)
@mebel
def a_regal_mag():   # trzy rodzaje bagażu gości na stalowym regale z krzyżulcem
    Y=(.13,.70,1.27,1.86); stelaz(1.8,1.9,.5,Y); P=[((-.55,.48,.36,CE,PS,1),(.0,.50,.40,GR,KR,0),(.56,.46,.40,PS2,CE,2)),((-.56,.46,.40,MI,KR,0),(.02,.52,.42,NI,GR,2),(.57,.44,.36,CE2,KR,0)),((-.52,.54,.40,BO,PS,2),(.50,.52,.34,PS2,MI,1))]
    for y,r in zip(Y,P):
        for x,w,h,k,kp,t in r: bagaz(x,y,.0,w,h,.34 if t else .24,k,kp,t)
# ---------- toalety ----------
jak('a_sedes','w_wc',sk=(1,.99,1)); jak('a_umywalka','w_umywalka',sk=(1,.92,1)); jak('a_kosz','w_kosz',sk=(1,1.25,1),k34=S2)
@wisi
@mebel
def a_lustro():   # rama węższa u dołu, z półeczką odlaną razem z ramą
    G=[(.205,.02),(.250,.12),(.250,.56),(.205,.665),(.10,.695),(0,.70),(-.10,.695),(-.205,.665),(-.250,.56),(-.250,.12),(-.205,.02),(0,.015)]; lico([(.030,odsun(G,.006)),(.022,G),(-.004,G),(-.020,odsun(G,.012)),(-.020,odsun(G,.040)),(-.002,odsun(G,.050))],D,None,35); oprawa(12); lico([(.004,odsun(G,.047)),(-.007,odsun(G,.047))],'szklo'); rzut((-1,0,0),(0,1,0),.62,'a2-lustro'); blat([(x,z-.024) for x,z in obrys(.215,.036,.022,luk=(.008,0,0))],.0,.038)
@wisi
@mebel
def a_pisuar():   # jedna skorupa jak kropla: wysokie plecy przechodzą w wysuniętą wargę
    def r(y,w,p,t=.160,q=.5): return [(w*q,y,-p),(w*.92,y,-p*.45+t*.1),(w,y,t*.55),(w*.97,y,t),(-w*.97,y,t),(-w,y,t*.55),(-w*.92,y,-p*.45+t*.1),(-w*q,y,-p)]
    def w_(y,w,p,t=.118,q=.45): return [(w*q,y,-p),(w*.86,y,-p*.42),(w*.90,y,t*.55),(w*.80,y,t),(-w*.80,y,t),(-w*.90,y,t*.55),(-w*.86,y,-p*.42),(-w*q,y,-p)]
    ringi([r(0,.075,.01),r(.03,.105,.07),r(.13,.155,.145),r(.235,.180,.172),r(.262,.180,.172),r(.275,.172,.162),w_(.272,.152,.135),w_(.20,.135,.105),w_(.09,.085,.03)],KO,PO,50)
    ringi([[(x,y,z) for x,z in ((-w,.164),(w,.164),(w,z1),(w*.80,z1),(w*.66,.105),(-w*.66,.105),(-w*.80,z1),(-w,z1))] for y,w,z1 in ((.255,.168,-.010),(.36,.172,.045),(.50,.170,.072),(.585,.150,.085),(.62,.110,.098))],KO,PO,45)
    toczone([(.016,.41),(.032,.42),(.032,.435),(.016,.45),(.016,.60),(.026,.615),(.026,.64),(0,.645)],ME,None,8,0,.090,kat=40)
# ---------- bary i kawiarnia ----------
@mebel
def a_lada_baru():   # trzy wyściełane pola między słupkami, poręcz na stopy, blat z zawiniętym nosem
    T=[(-.6,0,0,-1),(.6,0,0,-1)]; Tw=[(-.59,0,0,-1),(.59,0,0,-1)]; klocek(-.6,.6,0,.13,-.14,.22,KO,CN); ciag(Tw,[(.16,.125),(.16,1.03),(.13,1.03),(.13,.125)],D); ciag(Tw,[(.14,.125),(.14,.16),(-.245,.16),(-.245,.125)],D); ciag(Tw,[(.14,.56),(.14,.59),(-.22,.59),(-.22,.56)],D)
    for x in (-.584,0,.584): deska([(-.185,.122),(-.185,1.03),(.25,1.03),(.25,.60),(.225,.54),(.225,.122)],.032 if abs(x)>.1 else .026,D,None,0,bk(x))
    ciag(Tw,[(.195,.120),(.195,.185),(.15,.185),(.15,.120)],D); ciag(Tw,[(.195,.945),(.195,1.03),(.15,1.03),(.15,.945)],D)
    for i in range(3): O=Q8(.178,.375,(-.39,0,.39)[i],.565,.022); lico([(-.150,O),(-.195,O),(-.215,odsun(O,.022)),(-.228,odsun(O,.09))],OB,None,70)
    ringi([[(x,y,z) for y,z in ((1.022,-.22),(1.030,-.285),(1.052,-.312),(1.080,-.315),(1.100,-.292),(1.100,.285),(1.085,.300),(1.022,.300))] for x in (-.603,.603)],LI,None,45)
    rurka([(-.6,.215,-.275),(.6,.215,-.275)],.020,n=8); [rurka([(x,.215,-.275),(x,.170,-.245),(x,.160,-.180)],.016,n=6) for x in (-.3,.3)]
@mebel
def a_kredens_baru():   # nadstawka z łukowym lustrem i wciętymi bokami
    cokol(-.66,.66,-.14,.175,.11); O=[(-.655,-.008,.135,.815),(.008,.655,.135,.815)]; skrzynia(-.685,.685,.10,.85,-.175,.195,O,r=.02)
    for a,b,c,d in O: szuflada(a,b,c,d,-.175,uch=None); rzut((-1,0,0),(0,1,0),1.2,None,(.25,.5+a*.4))   # lico i jego ścięty brzeg to jedna deska: wspólny słój
    for s in (-1,1): listewka(s*.045,.52,-.185,.08)
    blat(obrys(.70,.204,.035,luk=(.008,0,0)),.84,.915,LI)
    for s in (-1,1): deska([(-.150,.90),(-.135,.99),(-.045,1.12),(-.030,1.70),(-.060,1.92),(-.045,2.00),(.192,2.00),(.192,.90)],.040,D,None,.008,bk(s*.655,s))
    klocek(-.645,.645,.90,2.00,.165,.187,D); deska([(-.70,1.985),(.70,1.985),(.70,2.035),(.45,2.080),(0,2.10),(-.45,2.080),(-.70,2.035)],.26,D,None,.014,wz(.065)); plytka([(-.60,.93),(.60,.93),(.60,1.86),(.40,1.94),(0,1.965),(-.40,1.94),(-.60,1.86)],.020,'szklo',None,wz(.162))
    klocek(-.645,.645,1.420,1.452,-.018,.170,D)
    for x,k,h,r in ((-.48,BU,.40,.062),(-.22,MU2,.34,.068),(.10,GR,.42,.056),(.42,CE,.32,.070)): butla(x,.915,.05,k,h,r)
    for x in (-.50,-.32,-.14): kubek(x,1.452,.06,BL,.056,.12)
    for x,k,h,r in ((.14,PS2,.36,.056),(.42,NI,.32,.064)): butla(x,1.452,.06,k,h,r)
@mebel
def a_kanapa(): cap(lambda:W.tapicerowane(1.05,3,KO,GR),sk_(1,.95,.83))
@mebel
def a_stolik_bar():   # trzy wygięte łapy schodzą się w słupek pod blatem
    for i in range(3):
        a=2*pi*i/3+.5; c,s=cos(a),sin(a); M=lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1],s*p[0]+c*p[2]); ringi([[M((r+u*g,y,b*q)) for q,u in ((1,-1),(1,1),(-1,1),(-1,-1))] for r,y,b,g in ((.225,0,.018,.024),(.18,.045,.020,.030),(.075,.16,.022,.032),(.040,.30,.022,.026),(.055,.43,.022,.026),(.13,.545,.018,.024))],D,None,38)
    toczone([(.030,.13),(.036,.15),(.036,.46),(.030,.48)],D,None,8); toczone([(.15,.532),(.17,.55),(.28,.568)],D,None,8,kat=35); toczone([(.262,.560),(.292,.566),(.300,.580),(.292,.596),(.270,.600),(0,.600)],LI,None,8,kat=35)
@mebel
def a_puf():   # ściągnięty w talii, na niskim toczonym stelażu z nóżkami
    [noga2(sx*.135,sz*.135,.125,.05,.035) for sx in (-1,1) for sz in (-1,1)]; toczone([(.155,.105),(.175,.112),(.175,.140),(.165,.146)],D,None,8,kat=35)
    toczone([(.165,.137),(.200,.158),(.206,.215),(.178,.272),(.206,.330),(.200,.392),(.182,.408),(.12,.425),(.03,.430),(.018,.418),(0,.417)],OB,None,8,kat=60); toczone([(.170,.262),(.190,.266),(.190,.279),(.170,.283),(.170,.262)],KO,CE2,8,kat=50); toczone([(.022,.410),(.022,.424),(0,.428)],KO,CE2,8)
@wisi
@mebel
def a_kasa():   # schodkowy profil z klawiaturą, wysoki wyświetlacz, korba z boku
    skrzynia(-.20,.20,.0,.115,-.205,.205,[(-.175,.175,.020,.095)],KO,CN,r=.02); szuflada(-.175,.175,.020,.095,-.205,KO,S3,'pol',ku=S1)
    deska([(-.185,.110),(-.190,.150),(-.030,.262),(.010,.272),(.030,.330),(.050,.400),(.075,.410),(.150,.410),(.170,.395),(.185,.30),(.190,.110)],.350,KO,KR,.014,bk(0),35)
    n=np.array([0,.8192,-.5735]); v=np.array([0,.5735,.8192]); c=np.array([0,.206,-.110])
    for i in range(4):
        for j in range(3): k=BO2 if i==3 else S3; T=lambda p,i=i,j=j:tuple(c+np.array([1,0,0])*(p[0]-.114+i*.076)+v*(p[1]-.054+j*.054)+n*(-p[2])); plytka(Q8(.029,.020,0,0,.008),.034,KO,k,lambda p,T=T:T((p[0],p[1],p[2]-.008)),.006)
    klocek(-.115,.115,.330,.380,.016,.06,'swiatlo',None,lambda p:(p[0],p[1],p[2]+.24*(p[1]-.31)))
    toczone([(.034,-.004),(.034,.010),(.018,.014),(.018,.036)],ME,None,8,mac=lambda p:(.172+p[1],.215+p[0],.08-p[2]),kat=35); tasma([(.215,.09),(.300,.028)],.014,.022,x=.204); toczone([(.016,-.004),(.022,.012),(.018,.045),(0,.048)],KO,BO,8,mac=lambda p:(.206+p[1],.298+p[0],.030-p[2]),kat=45)
@wisi
@mebel
def a_ekspres():   # dwie wysokie dźwignie nad głowicą, korpus z podcięciem na filiżanki
    P=[(-.205,0),(-.210,.018),(-.205,.055),(-.030,.062),(.010,.090),(.018,.255),(-.030,.275),(-.150,.280),(-.170,.300),(-.150,.400),(-.110,.435),(.150,.435),(.185,.400),(.200,.10),(.200,0)]; deska(P,.56,KO,KR,.018,bk(0),38)
    for s in (-1,1): deska([(-.212,-.003),(-.216,.02),(-.210,.066),(-.025,.072),(.0,.095),(.008,.245),(-.035,.264),(-.158,.270),(-.182,.298),(-.160,.408),(-.115,.447),(.155,.447),(.196,.405),(.210,.10),(.210,-.003)],.022,ME,None,.004,bk(s*.285,s),38)
    zegarek(0,.350,-.163,.044)
    for s in (-1,1):
        x=s*.145; toczone([(.040,.205),(.048,.215),(.048,.288)],ME,None,8,x,-.095,kat=35); rurka([(x,.228,-.12),(x,.228,-.165),(x,.226,-.240)],[.011,.013,.017],KO,CN,6)
        toczone([(.030,.42),(.034,.43),(.034,.475),(.022,.49),(0,.49)],ME,None,8,x,-.085,kat=35); tasma([(.465,-.085),(.500,-.120),(.525,-.155)],.018,.016,x=x); rurka([(x,.517,-.144),(x,.527,-.156),(x,.565,-.205),(x,.572,-.214)],[.010,.016,.020,.013],KO,CN,6); kubek(x,.060,-.105)
    for x in (-.17,-.05,.08,.19): kubek(x,.435,.075)
jak('a_stolik_kaw','w_stol',sk=(.90,1,.90))
def ciasto(x,y,z,k,kg,r=.13,n=7,st=0,h=.095):   # tort bez jednego kawałka: przekrój pokazuje warstwę
    A=[pi/8+st+i*pi/4 for i in range(n+1)]; y-=.004
    def seg(P,kol): R=[[(x+cos(a)*rr,y+yy,z+sin(a)*rr) for rr,yy in P] for a in A]; ringi(R,KO,kol,40)
    toczone([(r*.55,0),(r*1.16,.008),(r*1.14,.016),(0,.016)],KO,PO,8,x,z,y,kat=35); seg([(.004,.010),(r,.010),(r,.014+h*.92),(.004,.014+h*.92)],k); seg([(.002,.014+h*.42),(r+.004,.014+h*.42),(r+.004,.014+h*.55),(.002,.014+h*.55)],kg); seg([(.001,.014+h*.88),(r*1.05,.014+h*.74),(r*1.06,.014+h*.95),(r*.90,.014+h*1.10),(.001,.014+h*1.14)],kg)
@mebel
def a_witryna():   # gięta rama frontu, dwa piętra tortów z wykrojonym kawałkiem
    cokol(-.56,.56,-.23,.27,.115,KO,CN); O=[(-.57+i*.385,-.57+i*.385+.37,.15,.735) for i in range(3)]; skrzynia(-.595,.595,.10,.775,-.285,.29,O,KO,BI,r=.03)
    for a,b,c,d in O: szuflada(a,b,c,d,-.285,D,None,None,wyp=.018)
    blat(obrys(.605,.304,.045,luk=(.010,0,0)),.765,.835,KO,BI)
    for s in (-1,1): tasma([(.820,-.262),(.96,-.258),(1.13,-.225),(1.255,-.150),(1.310,-.060)],.030,.034,ME,x=s*.575); klocek(s*.575-.013,s*.575+.013,.82,1.31,.255,.285,ME)
    klocek(-.57,.57,.83,1.30,.262,.278,'szklo'); warstwy([(x,z+.105) for x,z in obrys(.605,.195,.045,luk=(.012,0,0))],[(1.285,.020),(1.300,0),(1.330,0),(1.350,.022)],KO,BI)
    klocek(-.585,.585,1.075,1.097,-.085,.268,KO,BI)
    for s in (-1,1): plytka([(-.095,1.068),(-.095,1.104),(.268,1.104),(.268,1.068)],.016,ME,None,bk(s*.580,s))
    for i,(k,g,st) in enumerate(((MI,KR,-2.2),(PS,CE,-1.4),(CE,PS,-2.2))): ciasto(-.36+i*.36,.835,-.09,k,g,.135,7,st+.55)
    for x,k in ((-.40,MU),(-.20,MU),(0,CE),(.20,CE),(.40,KR)): toczone([(.045,-.004),(.058,.045),(.064,.050),(.050,.085),(0,.105)],KO,k,8,x,.09,1.097,kat=45)
# ---------- fryzjer ----------
@mebel
def a_stanowisko_fryz():   # tylne nogi idą bez przerwy w górę i niosą lustro z żarówkami
    for s in (-1,1):
        ringi([[(s*x+u*a,y,z+v*b) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z,a,b in ((0,.555,.170,.018,.018),(.60,.535,.170,.030,.024),(.76,.535,.172,.032,.024),(1.60,.490,.172,.032,.022),(1.86,.440,.172,.026,.020))],D,None,30); noga2(s*.555,-.165,.70,.06,.035)
        for y in (1.00,1.32,1.64): x=s*(.523-.053*max(0,(y-.76)/.84)); toczone([(.020,-.006),(.036,.018),(.032,.048),(.014,.062),(0,.063)],'swiatlo',None,8,mac=przod(x,y,.151),kat=70)
    O=((-.50,-.012,.565,.672),(.012,.50,.565,.672)); skrzynia(-.52,.52,.545,.69,-.163,.17,O,r=.015); [szuflada(*o,-.163) for o in O]; blat(obrys(.60,.193,.05,luk=(.016,0,0)),.68,.75,LI)
    G=[(.435,.74),(.445,1.55),(.385,1.80),(.26,1.915),(0,1.965),(-.26,1.915),(-.385,1.80),(-.445,1.55),(-.435,.74)]; lico([(.187,odsun(G,.006)),(.180,G),(.146,G),(.136,odsun(G,.010)),(.136,odsun(G,.040)),(.156,odsun(G,.050))],D,None,35); oprawa(9); lico([(.165,odsun(G,.046)),(.151,odsun(G,.046))],'szklo'); rzut((-1,0,0),(0,1,0),1.16,'a2-lustro')
    butla(-.40,.75,.03,NI,.24,.046); butla(-.29,.75,-.01,MU,.18,.044); sloj(.40,.75,.02,BL,.15,.055,S2)
@mebel
def a_fotel_fryz():   # jeden profil od siedziska po zagłówek, podnóżek na giętej ramie
    toczone([(.262,0),(.270,.012),(.262,.026),(.16,.045),(.075,.075),(.062,.16),(.050,.17),(.045,.33)],ME,None,8,0,.03,kat=38); toczone([(.10,.315),(.125,.335),(.125,.36)],KO,CN,8,0,.0,kat=35)
    warstwy(obrys(.225,.235,.05,.20),[(.350,.02),(.362,0),(.400,0)],KO,CN); siedzisko(obrys(.262,.250,.07,.235,(.022,0,.006)),.39,.525,mac=lambda p:(p[0],p[1],p[2]-.02),ks=CE2)
    B=[(-.215,.0),(.215,.0),(.262,.17),(.250,.36),(.175,.455),(-.175,.455),(-.250,.36),(-.262,.17)]; T=lambda p:(p[0],.455+p[1]*.975,.175+p[2]+.24*p[1]); O=lambda z,o:[T((x,y,z)) for x,y in odsun(B,o)]; loft3([O(.055,.03),O(.040,0),O(-.030,0),O(-.055,.022),O(-.075,.10)],OB,None,60); _lam([T((x,y,-.044)) for x,y in odsun(B,.010)],.010,KO,CE2)
    for s in (-1,1): tasma([(.84,.268),(.97,.305),(1.03,.318)],.026,.014,x=s*.075)
    siedzisko(obrys(.150,.062,.030,.135),0,.075,mac=lambda p:(p[0],1.035+p[2],.330-p[1]+.24*p[2]),puch=.02,ks=CE2)
    for s in (-1,1):
        ringi([[(s*x+u*.012,y,z+v*.022) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for x,y,z in ((.18,.366,.03),(.30,.378,.04),(.312,.50,.06),(.312,.670,.03))],ME,None,38)
        deska([(-.225,.655),(-.240,.690),(-.215,.720),(.05,.712),(.185,.690),(.190,.660),(.05,.648)],.075,KO,CN,.018,bk(s*.312,s),50); ringi([[(s*.135+u*.013,y,z+v*.013) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,z in ((.372,-.14),(.352,-.235),(.21,-.345),(.160,-.38))],ME,None,38)
    deska([(-.210,-.075),(.210,-.075),(.190,.075),(-.190,.075)],.028,ME,None,.007,lambda p:(p[0],.160+p[2]-.28*p[1],-.425+p[1]))
@mebel
def a_myjka():   # leżący profil fotela dochodzi pod misę z wycięciem na kark
    toczone([(.215,0),(.222,.012),(.215,.024),(.10,.050),(.052,.075),(.045,.33)],ME,None,8,0,-.24,kat=38); warstwy([(x,z-.25) for x,z in obrys(.20,.21,.05)],[(.310,.02),(.322,0),(.352,0)],KO,CN)
    P=[(-.545,.355),(-.560,.420),(-.525,.475),(-.20,.450),(-.120,.490),(.010,.800),(.060,.845),(.115,.825),(.115,.770),(.0,.440),(-.060,.360),(-.150,.335)]; deska(P,.47,KO,NI,.035,bk(0),50)
    for s in (-1,1): deska([(-.470,.360),(-.500,.590),(-.460,.640),(-.200,.615),(-.040,.560),(-.030,.520),(-.110,.360)],.070,KO,NI,.022,bk(s*.266,s),50)
    w0=len(CZ); loft([(y,[(x,z+.375) for x,z in obrys(a,b,a*.4,c)]) for y,a,b,c in ((0,.150,.135,.150),(.04,.145,.130,.145),(.08,.110,.105,.115),(.45,.095,.095,.115),(.66,.150,.140,.170))],KO,PO,45)
    def m(o,y,dk): return [(x,y-(dk if (abs(x)<.12 and z<-.1) else 0),z+.335) for x,z in odsun([(.255,-.150),(.300,-.02),(.285,.160),(.215,.215),(-.215,.215),(-.285,.160),(-.300,-.02),(-.255,-.150),(-.115,-.205),(-.075,-.200),(.075,-.200),(.115,-.205)],o)]
    loft3([m(.12,.640,0),m(.03,.745,.02),m(0,.830,.055),m(0,.872,.075),m(.012,.882,.078),m(.034,.878,.074),m(.052,.845,.04),m(.13,.735,0)],KO,PO,50)
    warstwy([(x,z+.535) for x,z in obrys(.25,.038,.02)],[(.80,0),(.915,0),(.925,.010)],KO,PO); rurka([(0,.915,.535),(0,1.00,.535),(0,1.025,.51),(0,1.015,.44),(0,.985,.42)],[.018,.017,.017,.017,.020],n=6); [toczone([(.030,.915),(.030,.945),(.022,.957),(0,.957)],KO,k,8,s*.14,.535,kat=40) for s,k in ((-1,BO2),(1,NI))]; CZ[w0:]=[(np.array(q[0],float)-[0,0,.045],*q[1:]) for q in CZ[w0:]]
@mebel
def a_suszarka():   # hełm wycięty z przodu, zawieszony na wysięgniku
    cap(lambda:W.tapicerowane(.40,1),sk_(.83,.95,.70,0,0,-.10))
    toczone([(.150,0),(.156,.012),(.145,.026),(.05,.045),(.030,.07)],ME,None,8,0,.285,kat=38); rurka([(0,.04,.285),(0,1.32,.285),(0,1.47,.25),(0,1.505,.16),(0,1.508,-.03)],.021,n=6)
    klocek(-.045,.045,.50,.60,.08,.310,ME); A=[pi/8+i*pi/4 for i in range(8)]; r=lambda rr,y,wyc:[(cos(a)*rr,y+wyc*max(0,-sin(a)),-.055+sin(a)*rr*1.04) for a in A]
    ringi([r(.10,1.37,0),r(.215,1.27,.03),r(.240,1.090,.085),r(.262,1.085,.085),r(.268,1.140,.07),r(.258,1.30,.02),r(.190,1.435,0),r(.090,1.495,0),r(.060,1.50,0)],KO,KR,40)
    ringi([r(.255,1.150,.068),r(.279,1.156,.068),r(.277,1.190,.062),r(.255,1.196,.060)],KO,CE,40); toczone([(.060,1.485),(.064,1.505),(.050,1.530),(0,1.535)],ME,None,8,0,-.055,kat=40)
# ---------- biura ----------
jak('a_biurko','w_biurko')
@mebel
def a_biurko_szefa():   # łukowo wygięty front blatu na dwóch kontenerach, skórzana podkładka wpuszczona w blat
    for s in (-1,1): a,b=sorted((s*.42,s*.85)); kont(a,b,-.36,.37,.10,.69,3,wys=[1.4,1,1])
    deska([(-.43,.688),(-.43,.60),(-.28,.645),(.28,.645),(.43,.60),(.43,.688)],.026,D,None,.006,wz(-.325)); deska([(-.43,.688),(-.43,.30),(.43,.30),(.43,.688)],.026,D,None,.006,wz(.30))
    blat(obrys(.90,.405,.09,luk=(.030,.020,.0)),.68,.76); warstwy([(x,z-.10) for x,z in obrys(.40,.225,.045,luk=(.018,0,0))],[(.750,0),(.764,0),(.768,.006)],KO,GR)
@mebel
def a_szafa_akt():   # u góry żaluzja z listewek, na wpół zwinięta nad segregatorami
    rama(.465,.205,.10,.165,a=.065,luk=.016,kop=.035,cof=.006)
    for s in (-1,1): deska([(-.215,.155),(-.215,1.80),(-.195,1.835),(.22,1.835),(.22,.155)],.045,D,None,.008,bk(s*.468,s))
    klocek(-.45,.45,.16,1.832,.185,.214,D); O=[(-.435,-.008,.20,.665),(.008,.435,.20,.665)]; skrzynia(-.450,.450,.163,.70,-.205,.19,O,r=.01)
    for a,b,c,d in O: szuflada(a,b,c,d,-.205,uch=None)
    for s in (-1,1): listewka(s*.045,.45,-.215,.07)
    klocek(-.45,.45,1.20,1.232,-.165,.19,D); blat(obrys(.50,.228,.045,luk=(.006,0,0)),1.825,1.90)
    n=6; ringi([[(x,1.834-(i+q)*.062,-.180-o*.016) for i in range(n) for q,o in ((.08,0),(.25,1),(.75,1),(.92,0))]+[(x,1.834-n*.062,-.150),(x,1.834,-.150)] for x in (-.450,.450)],D,None,30); pasek([(-.450,1.446,-.183),(.450,1.446,-.183)],.045,.036,LI,None,.007)
    C=[(NI,GR,GR,CE,CE),(CE,PS2,NI,GR)]
    for q,y in enumerate((.70,1.232)):
        x=-.43
        for i,k in enumerate(C[q]): w=.135+.012*(i%2); h=.40-.03*(i%3==2); plytka([(x+w-.006,y-.004),(x+w-.006,y+h),(x,y+h),(x,y-.004)],.26,KO,k,wz(-.01),.007); klocek(x+w*.24,x+w*.72,y+.20,y+.31,-.146,-.13,KO,PA); x+=w
@mebel
def a_sejf():   # schodkowe drzwi w głębokiej ościeżnicy, trójramienne koło ryglowe
    for sx in (-1,1):
        for sz in (-1,1): loft3([[(sx*x+u*a,y,sz*z_+v*a+.035) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,x,z_,a in ((0,.315,.225,.058),(.05,.325,.235,.050),(.11,.330,.240,.062))],KO,CN,30)
    G=Q8(.40,.63,0,.72,.065); lico([(.335,odsun(G,.03)),(.305,G),(-.245,G),(-.280,odsun(G,.030)),(-.280,odsun(G,.058)),(-.258,odsun(G,.062))],KO,BU,35)
    H=odsun(G,.076); lico([(-.250,H),(-.292,H),(-.305,odsun(H,.012)),(-.305,odsun(H,.045)),(-.330,odsun(H,.058)),(-.338,odsun(H,.070))],KO,BU,35)
    for y in (.36,1.08): toczone([(.026,-.085),(.032,-.078),(.032,.078),(.026,.085)],ME,None,8,-.325,-.296,y,kat=35)
    c=(.03,.68); toczone([(.062,-.004),(.062,.012),(.036,.022),(.036,.055),(.046,.060),(.046,.080),(0,.086)],ME,None,8,mac=przod(*c,-.336),kat=35)
    for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3): plytka([(.02,-.013),(.160,-.010),(.160,.010),(.02,.013)],.018,ME,None,lambda p,a=a:(c[0]+p[0]*cos(a)-p[1]*sin(a),c[1]+p[0]*sin(a)+p[1]*cos(a),p[2]-.404))
    R=lambda r,z:[(c[0]+cos(pi/8+pi*i/4)*r,c[1]+sin(pi/8+pi*i/4)*r,z) for i in range(8)]; ringi([R(.145,-.404),R(.163,-.388),R(.181,-.404),R(.163,-.420)],ME,None,50,True)
    toczone([(.060,-.004),(.060,.012),(.046,.030),(0,.032)],ME,None,8,mac=przod(.03,1.02,-.336),kat=35)
@mebel
def a_centrala():   # boki wycięte jak w pianinie, pochyły pulpit, trzy sznury wpięte w gniazda
    B=[(-.285,.655),(-.300,.700),(-.295,.755),(-.230,.780),(-.060,.830),(-.010,.910),(.020,1.36),(.060,1.425),(.290,1.425),(.290,0),(.18,0),(.14,.045),(.04,.045),(.0,0),(-.045,0),(-.045,.50),(-.110,.600)]
    for s in (-1,1): deska(B,.055,D,None,.010,bk(s*.572,s))
    klocek(-.555,.555,.08,1.40,.255,.284,D); klocek(-.555,.555,.09,.71,.0,.025,D); cokol(-.545,.545,.03,.25,.095); blat([(x,z+.170) for x,z in obrys(.61,.135,.03,luk=(.006,0,0))],1.405,1.45)
    warstwy([(x,z-.13) for x,z in obrys(.550,.165,.012)],[(.690,.01),(.700,0),(.735,0),(.740,.004)],D,None,30,lambda p:(p[0],p[1]+.20*(p[2]+.13),p[2])); klocek(-.555,.555,1.34,1.41,.022,.27,D)
    Pn=lambda x,y,w=0:(x,y,-.004+(y-.86)*.050-w); ringi([[Pn(x,y,w) for x,y in Q8(.553,.300,0,1.075,.01)] for w in (-.03,.014)],KO,GR,30); Y=(.94,1.09,1.24)
    for j,y in enumerate(Y):
        for i in range(6): x=-.43+i*.172; lit=(i,j) in ((1,2),(4,1),(0,0)); toczone([(.046,-.008),(.046,.008),(.036,.014),(0,.014)],'swiatlo' if lit else KO,None if lit else PS,8,mac=przod(*Pn(x,y,.013)),kat=38)
    for a,b,j,k in ((-.40,-.258,1,CE2),(.02,.258,0,MU),(.30,.086,2,BL)):
        xx,yy,zz=Pn(b,Y[j],.013); y0=.735; toczone([(.030,-.012),(.030,.012),(.016,.018)],KO,CN,8,a,-.17,y0,kat=35); rurka([(a,y0,-.17),(a,y0+.07,-.175),(a*.75+b*.25,y0+.115,-.185),(a*.25+b*.75,yy-.115,-.150),(b,yy-.055,-.105),(b,yy,zz-.055)],.012,KO,k,5); rurka([(b,yy,zz-.075),(b,yy,zz-.055),(b,yy,zz)],[.016,.022,.022],KO,CN,6)
@wisi
@mebel
def a_maszyna():   # obudowa schodzi do klawiatury dwoma stopniami, szeroki wałek z dźwignią
    deska([(-.180,0),(-.185,.030),(-.170,.042),(-.045,.075),(-.020,.110),(.020,.135),(.050,.128),(.080,.110),(.150,.120),(.175,.095),(.180,0)],.350,KO,SA,.016,bk(0),38)
    for j,(n,y,zz) in enumerate(((5,.048,-.148),(6,.062,-.102),(5,.076,-.058))):
        for i in range(n): x=(i-(n-1)/2)*.054; toczone([(.020,-.014),(.021,.010),(.016,.014),(0,.012)],KO,KR,6,x,zz,y,kat=35)
    toczone([(.024,-.195),(.032,-.193),(.032,-.180),(.026,-.178),(.026,.178),(.032,.180),(.032,.193),(.024,.195)],KO,CN,8,mac=lambda p:(p[1],.152-p[0],.090+p[2]),kat=38); [plytka([(.055,.10),(.055,.150),(.075,.178),(.110,.178),(.135,.150),(.135,.10)],.014,KO,SA,bk(s*.163)) for s in (-1,1)]
    tasma([(.156,.085),(.185,.045),(.182,-.005)],.014,.014,ME,x=-.186); ringi([[(x,y,z) for x in (-.115,.115)]+[(x,y,z+.006) for x in (.115,-.115)] for y,z in ((.125,.110),(.185,.112),(.225,.128),(.270,.158))],KO,PA,60); rzut((-1,0,0),(0,.95,.31),.26,'a2-pismo',(.5,.68))
@wisi
@mebel
def a_lampa_biurkowa():   # jedna gięta rurka od stopy po klosz ścięty z przodu
    toczone([(.082,0),(.086,.010),(.078,.024),(.030,.036),(.020,.05)],KO,NI,8,0,.075,kat=38); rurka([(0,.03,.075),(0,.13,.090),(0,.26,.135),(0,.345,.125),(0,.395,.065),(0,.400,.0),(0,.375,-.045)],.0115,ME,n=6)
    M=lambda p:(p[0],.330+p[1]*.93-(p[2])*.36,-.070+p[2]*.93+p[1]*.36); toczone([(0,-.046),(.092,-.046),(.106,-.058),(.112,-.058),(.108,-.040),(.066,.022),(.040,.040),(.036,.062),(.024,.070),(0,.070)],KO,NI,8,mac=M,kat=42); toczone([(0,-.052),(.088,-.052),(.088,-.040),(0,-.040)],'swiatlo',None,8,mac=M)
@wisi
@mebel
def a_papiery():   # dwa stosy ułożone na krzyż, na wierzchu ołówek
    for (w,d,y0,y1,k,st,x,z) in ((.140,.105,0,.030,PS2,.05,-.008,.006),(.130,.098,.026,.052,PA,-.16,.006,-.004)): ringi([[(x+a*cos(st)-b*sin(st),y,z+a*sin(st)+b*cos(st)) for a,b in ((-w,-d),(w,-d),(w,d),(-w,d))] for y in (y0,y1)],KO,k,30)
    rzut((-cos(.16),0,sin(.16)),(sin(.16),0,cos(.16)),(.28,.215),'a2-pismo')
    ringi([[(-.075+t*.13*cos(.5)+r*sin(a)*-sin(.5),.056+r*cos(a),-.02+t*.13*sin(.5)+r*sin(a)*cos(.5)) for a in np.arange(6)*pi/3] for t,r in ((-.14,.001),(0,.0085),(1,.0085),(1.02,.004))],KO,CE,38)
# ---------- kuchnia ----------
def garnek(x,y,z,r,h,k,kp=None,uch=True):   # brzuch zwężony ku dołowi, wywinięty rant, wpuszczona pokrywa z gałką
    y-=.004; toczone([(r*.84,0),(r*.92,.014),(r,h*.45),(r*.98,h*.92),(r*1.07,h*.95),(r*1.07,h),(r*.92,h),(r*.92,h*.8),(0,h*.8)],KO,k,8,x,z,y,kat=40); toczone([(r*.94,h*.93),(r*.95,h*1.03),(r*.60,h*1.13),(r*.15,h*1.17),(r*.12,h*1.24),(r*.25,h*1.27),(r*.22,h*1.40),(0,h*1.43)],KO,k if kp is None else kp,8,x,z,y,kat=45)
    if uch:
        for s in (-1,1): pasek([(x+s*r*.90,y+h*.74,z-r*.32),(x+s*r*1.27,y+h*.76,z-r*.26),(x+s*r*1.27,y+h*.76,z+r*.26),(x+s*r*.90,y+h*.74,z+r*.32)],.020,.022,KO,k,.004)
@mebel
def a_kuchnia():   # jeden żeliwny blat z sześcioma polami, dwa piekarniki z drążkami, relingi na gałki
    cokol(-1.15,1.15,-.32,.38,.115,KO,CN); O=[(-1.15+i*.78,-1.15+i*.78+.74,.16,.68) for i in range(3)]; skrzynia(-1.185,1.185,.10,.83,-.365,.395,O,KO,BI,r=.03)
    for i,(a,b,c,d) in enumerate(O):
        szuflada(a,b,c,d,-.365,KO,BI if i!=1 else KR,None,wyp=.02)
        if i!=1: O8=Q8(.24,.12,(a+b)/2,.36,.03); lico([(-.375,odsun(O8,-.018)),(-.392,odsun(O8,-.018)),(-.396,odsun(O8,-.006))],KO,S3,35); lico([(-.38,O8),(-.401,O8)],KO,CN)
        pasek([(a+.10,.60,-.375),(a+.10,.60,-.425),(b-.10,.60,-.425),(b-.10,.60,-.375)],.030,.030,ME,None,.006)
    for i in range(6): toczone([(.036,-.006),(.036,.012),(.028,.040),(0,.042)],KO,CN,8,mac=przod(-.96+i*.384,.765,-.365),kat=40)
    warstwy([(x,z+.005) for x,z in obrys(1.20,.405,.05)],[(.80,.022),(.830,0),(.862,0),(.872,.012)],KO,S3,30)
    for i in range(3):
        for j in range(2): x,z=-.76+i*.76,-.18+j*.36; toczone([(.150,.865),(.150,.882),(.138,.890),(0,.890)],KO,CN,8,x,z,kat=38)
@wisi
@mebel
def a_okap():   # szeroki dzwon zwężający się do komina, z rantem i dwiema lampami od spodu
    q=lambda w,d,r,z=0:[(x,zz+z) for x,zz in obrys(w,d,r)]; loft([(.03,q(1.24,.44,.05)),(.0,q(1.25,.45,.06)),(0,q(1.29,.49,.07)),(.02,q(1.30,.50,.07)),(.13,q(1.30,.50,.07)),(.15,q(1.27,.475,.06)),(.40,q(.72,.30,.05,.10)),(.62,q(.40,.22,.04,.17)),(1.29,q(.38,.21,.04,.18))],KO,BI,32)
    warstwy(q(1.306,.506,.075),[(.05,.004),(.055,0),(.095,0),(.10,.004)],ME,None); warstwy(q(.415,.235,.045,.17),[(.60,.02),(.62,0),(.66,0),(.68,.02)],ME,None)
    for s in (-1,1): klocek(s*.6-.30,s*.6+.30,.012,.04,-.09,.09,'swiatlo')
@wisi
@mebel
def a_garnek(): garnek(0,0.004,0,.137,.185,NI,None)
@mebel
def a_stol_rob():   # stalowy blat z tylnym rantem na okrągłych nogach, niska półka
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.024,0),(.030,.010),(.030,.045),(.022,.055),(.022,.83)],ME,None,8,sx*.725,sz*.255,kat=38)
    warstwy(obrys(.755,.285,.03),[(.20,.012),(.21,0),(.240,0),(.248,.008)],KO,S2); klocek(-.74,.74,.74,.83,-.272,.272,KO,S2)
    ringi([[(x,y,z) for y,z in ((.822,-.290),(.832,-.318),(.858,-.325),(.880,-.312),(.880,.280),(.890,.292),(.955,.300),(.960,.312),(.955,.325),(.822,.325))] for x in (-.80,.80)],ME,None,32)
    warstwy([(x-.38,z-.02) for x,z in obrys(.25,.15,.02)],[(.874,0),(.905,0),(.912,.007)],D); garnek(.40,.248,.0,.17,.19,CE,None); pudlo(-.30,.248,0,.52,.20,.34,PS2)
@mebel
def a_zlew():   # dwie głębokie komory w jednej blasze, wysoki kark z łabędzim kranem
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.024,0),(.030,.010),(.030,.045),(.022,.055),(.022,.86)],ME,None,8,sx*.645,sz*.255,kat=38)
    for z in (-.255,.255): pasek([(-.645,.22,z),(.645,.22,z)],.035,.030,ME,None,.006)
    for sx in (-1,1): pasek([(sx*.645,.225,-.255),(sx*.645,.225,.255)],.035,.030,ME,None,.006)
    cap(lambda:sciana('x',0,-.70,.70,-.325,.325,.035,[(-.60,-.04,-.23,.19),(.04,.60,-.23,.19)],ME,.007),lambda p:(p[0],.895-p[2],p[1]))
    for s in (-1,1):
        c=s*.32; q=lambda w,d,r:[(x+c,z-.02) for x,z in obrys(w,d,r)]; loft([(.60,q(.24,.17,.04)),(.63,q(.275,.205,.05)),(.888,q(.300,.230,.05)),(.888,q(.283,.213,.05)),(.65,q(.262,.192,.05)),(.635,q(.22,.15,.04))],KO,S2,40)
    ringi([[(x,y,z) for y,z in ((.86,.270),(.90,.280),(1.02,.290),(1.03,.300),(1.02,.325),(.86,.325))] for x in (-.70,.70)],ME,None,32)
    rurka([(0,.89,.245),(0,1.00,.245),(0,1.07,.215),(0,1.085,.13),(0,1.06,.045),(0,1.02,.035)],[.026,.018,.018,.018,.018,.020],n=6)
    for s,k in ((-1,BO2),(1,NI)): toczone([(.030,.89),(.030,.925),(.024,.94),(0,.94)],KO,k,8,s*.12,.245,kat=40)
jak('a_lodowka','w_lodowka',sk=(1.25,1.27,1.12))
@mebel
def a_chlodnia():   # komora z grubych płyt, drzwi jak z sejfu na wielkiej klamce, agregat na dachu
    warstwy(obrys(1.18,1.13,.09),[(0,.03),(.10,.03)],KO,CN); warstwy(obrys(1.20,1.16,.10),[(.09,.02),(.11,0),(1.93,0),(1.96,.03)],KO,BI,32)
    for x in (-.55,.55): ringi([[(x+u,y,z) for y,z in ((.12,-1.166),(1.95,-1.166),(1.966,-1.13),(1.966,1.13),(1.95,1.166),(.12,1.166))] for u in (-.02,.02)],KO,S2,30)
    G=Q8(.50,.86,0,1.0,.09); lico([(-1.10,G),(-1.185,G),(-1.20,odsun(G,.015)),(-1.20,odsun(G,.060)),(-1.17,odsun(G,.066))],KO,S2,32); H=odsun(G,.074); lico([(-1.15,H),(-1.225,H),(-1.245,odsun(H,.02))],KO,KR,32)
    for y in (.45,1.55): klocek(-.50,-.28,y-.05,y+.05,-1.262,-1.22,ME)
    for y in (.88,1.12): klocek(.29,.335,y-.025,y+.025,-1.30,-1.235,ME)
    deska([(-.02,-.20),(.02,-.20),(.03,-.10),(.03,.10),(.02,.20),(-.02,.20),(-.03,.10),(-.03,-.10)],.035,ME,None,.008,lambda p:(.312+p[0],1.0+p[1],-1.305+p[2]))
    warstwy([(x-.45,z+.30) for x,z in obrys(.50,.42,.06)],[(1.95,0),(2.24,0),(2.27,.03)],KO,S1,32)
    for i in range(4): plytka([(-.85,2.008+i*.058),(-.05,2.008+i*.058),(-.05,2.036+i*.058),(-.85,2.036+i*.058)],.030,KO,S3,wz(-.128))
@mebel
def a_regal_spiz():   # stalowe półki z workiem mąki, słojami i skrzynką
    Y=(.13,.68,1.23,1.86); stelaz(1.2,1.9,.45,Y)
    def worek(x,y,h,w,k): 
        r=lambda q,a,b,t=0:[(x+t+cos(pi/8+i*pi/4)*a,y-.004+q,sin(pi/8+i*pi/4)*b) for i in range(8)]; ringi([r(0,w*.80,.13),r(h*.10,w,.165),r(h*.50,w*.97,.155),r(h*.74,w*.80,.12),r(h*.82,w*.42,.06),r(h*1.0,w*.62,.085,.01),r(h*.97,w*.40,.05,.01)],KO,k,60); ringi([r(h*.80,w*.40,.055),r(h*.795,w*.50,.072),r(h*.84,w*.50,.072),r(h*.845,w*.40,.055)],KO,CE,40)
    worek(-.30,.13,.47,.21,PS); worek(.20,.13,.42,.19,PS2)
    for i,k in enumerate((CE,MU,SA,CE)): sloj(-.41+i*.23,.68,.0,k,.30,.095)
    pudlo(-.26,1.23,0,.46,.30,.32,PS2); sloj(.12,1.23,0,MU2,.34,.10); sloj(.38,1.23,0,CE2,.28,.10)
@mebel
def a_waga():   # duża tarcza na smukłym słupie, szeroka platforma z najazdem
    kolka(.20,.27,.075,.036,.030); warstwy(obrys(.29,.38,.06),[(.065,.015),(.08,0),(.125,0),(.14,.015)],KO,S3); warstwy([(x,z-.06) for x,z in obrys(.255,.28,.05)],[(.13,0),(.152,0),(.160,.010)],ME,None)
    loft([(.13,[(x,z+.29) for x,z in obrys(.10,.075,.03)]),(.20,[(x,z+.29) for x,z in obrys(.065,.050,.02)]),(.74,[(x,z+.29) for x,z in obrys(.050,.042,.02)]),(.80,[(x,z+.29) for x,z in obrys(.065,.045,.02)])],KO,KR,35)
    toczone([(.20,-.07),(.235,-.055),(.235,.030),(.215,.055),(.192,.055),(.186,.035),(0,.035)],KO,KR,8,mac=przod(0,.905,.285),kat=35); toczone([(.182,.025),(.182,.040),(0,.040)],KO,PO,8,mac=przod(0,.905,.285))
    for a in range(5): t=pi*(.0+a*.25); plytka([(.130,-.007),(.165,-.007),(.165,.007),(.130,.007)],.016,KO,S3,lambda p,t=t:(p[0]*cos(t)-p[1]*sin(t),.905+p[0]*sin(t)+p[1]*cos(t),.245+p[2]))
    plytka([(-.018,-.05),(.018,-.05),(.006,.135),(-.006,.135)],.012,KO,BO2,lambda p:(p[0]*.80+p[1]*.60,.905+p[1]*.80-p[0]*.60,.240+p[2])); toczone([(.022,.035),(.022,.058),(0,.060)],KO,CN,8,mac=przod(0,.905,.285))
@mebel
def a_skrzynki():   # skrzynki z listew wsunięte jedna na drugą, w górnej jabłka i marchew
    def sk(y,k=D):
        for s in (-1,1): klocek(s*.283-.012,s*.283+.012,y,y+.262,-.185,.185,D)
        klocek(-.285,.285,y+.006,y+.026,-.18,.18,D)
        for z in (-.188,.188):
            for q,h in ((.012,.070),(.095,.070),(.178,.070)): klocek(-.296,.296,y+q,y+q+h,z-.010,z+.010,D)
    for i in range(3): sk(i*.272)
    for x in (-.262,.262):
        for z in (-.166,.166): klocek(x-.018,x+.018,.01,.825,z-.016,z+.016,D)
    warstwy(obrys(.270,.172,.02),[(.56,0),(.745,0)],KO,BU)
    rn=np.random.default_rng(3)
    for i in range(4):
        for j in range(3): r=.066; toczone([(r*.55,-r*.80),(r*.98,-r*.25),(r,r*.25),(r*.62,r*.85),(0,r*.70)],KO,(MU,CE,MU)[(i+j)%3],8,-.200+i*.133,-.116+j*.116,.775+rn.uniform(0,.014),kat=60)
@mebel
def a_wozek_plat():   # stalowa platforma, giety pałąk z tyłu, skrzynia i worek
    kolka(.20,.36,.150,.062,.044); warstwy(obrys(.29,.46,.05),[(.14,.015),(.155,0),(.205,0),(.215,.010)],KO,NI); warstwy(obrys(.265,.435,.04),[(.20,0),(.226,0),(.230,.004)],D)
    rurka([(-.235,.20,.425),(-.235,.78,.455),(-.200,.90,.47),(-.13,.935,.475),(.13,.935,.475),(.200,.90,.47),(.235,.78,.455),(.235,.20,.425)],.018,n=6); rurka([(-.235,.52,.441),(.235,.52,.441)],.013,n=6)
    pudlo(0,.23,.16,.44,.30,.40,PS2); pudlo(-.02,.23,-.24,.40,.22,.32,CE); pudlo(.01,.527,.17,.34,.20,.28,NI)
@mebel
def a_zsyp():   # blaszany komin z wychyloną klapą i kołnierzem przy suficie
    q=lambda w,d,r,z=.0:[(x,zz+z) for x,zz in obrys(w,d,r)]; warstwy(q(.27,.21,.05),[(0,0),(3.30,0)],ME,None,32)
    for y in (0,.92,1.62,2.45,3.22): warstwy(q(.295,.235,.055),[(y,.010),(y+.012,0),(y+.068,0),(y+.080,.010)],ME,None,32)
    G=Q8(.235,.235,0,1.31,.035); lico([(-.15,G),(-.212,G),(-.225,odsun(G,.012)),(-.225,odsun(G,.030)),(-.190,odsun(G,.034))],KO,KR,32)
    ringi([[(x,y,z) for y,z in ((1.115,-.180),(1.125,-.232),(1.155,-.236),(1.525,-.300),(1.530,-.275),(1.45,-.150),(1.13,-.150))] for x in (-.190,.190)],KO,CE,32); pasek([(-.09,1.44,-.27),(-.09,1.45,-.318),(.09,1.45,-.318),(.09,1.44,-.27)],.026,.026,ME,None,.005)
@mebel
def a_zlew_gosp():   # głęboka komora z pochyłą ścianą, wiadro na kratce, kran wprost ze ściany
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.026,0),(.032,.010),(.032,.045),(.024,.055),(.024,.40)],ME,None,8,sx*.200,sz*.150,kat=38)
    q=lambda w,d,r,z=0:[(x,zz+z) for x,zz in obrys(w,d,r)]; loft([(.30,q(.22,.17,.04,.01)),(.34,q(.250,.200,.05,.01)),(.56,q(.285,.235,.06)),(.60,q(.300,.250,.06)),(.635,q(.300,.250,.06)),(.645,q(.290,.240,.06)),(.640,q(.262,.212,.05)),(.42,q(.225,.175,.05,.01)),(.41,q(.18,.13,.04,.01))],KO,PO,45)
    ringi([[(x,y,z) for y,z in ((.61,.215),(.93,.222),(.95,.232),(.94,.250),(.61,.250))] for x in (-.29,.29)],KO,PO,35)
    rurka([(0,.82,.235),(0,.82,.12),(0,.80,.06),(0,.765,.05)],[.026,.020,.020,.022],n=6); [toczone([(.034,-.004),(.034,.020),(.026,.040),(0,.042)],KO,k,8,mac=przod(s*.13,.82,.225),kat=40) for s,k in ((-1,BO2),(1,NI))]
    toczone([(.078,.405),(.105,.60),(.112,.605),(.112,.625),(.098,.625),(.080,.46),(0,.46)],KO,NI,8,-.075,-.02,kat=42)
@mebel
def a_wozek_sprz():   # worek rozpięty na stelażu, wiadro z wyżymaczką, mop oparty w uchwycie
    kolka(.17,.34,.135,.055,.040); warstwy(obrys(.245,.44,.06),[(.125,.015),(.14,0),(.19,0),(.20,.010)],KO,BL)
    for x in (-.20,.20): rurka([(x,.18,.40),(x,.93,.40),(x,.955,.375),(x,.93,.35),(x,.90,-.01),(x,.18,-.01)],.014,n=5)
    pasek([(-.20,.935,.395),(.20,.935,.395)],.030,.030,ME,None,.006)
    r=lambda y,w,d,z=.19:[(x,y,zz+z) for x,zz in obrys(w,d,.05)]; loft3([r(.24,.150,.140),r(.29,.178,.165),r(.60,.182,.172),r(.88,.188,.178),r(.915,.226,.206),r(.948,.222,.200),r(.935,.180,.170),r(.80,.170,.160)],KO,MU,60); warstwy([(x,z+.19) for x,z in obrys(.16,.15,.04)],[(.19,0),(.26,0)],KO,CN)
    toczone([(.105,.194),(.118,.21),(.140,.43),(.150,.435),(.150,.460),(.132,.460),(.115,.30),(0,.30)],KO,NI,8,-.04,-.24,kat=42); klocek(-.165,.085,.42,.475,-.20,-.11,KO,S1)
    rurka([(.165,.19,-.30),(.165,1.03,-.12)],.013,KO,MI,6); klocek(.155,.215,.84,.885,-.175,-.01,ME); ringi([[(.165+cos(pi/8+i*pi/4)*a,y,-.302+z+sin(pi/8+i*pi/4)*a*.8) for i in range(8)] for y,a,z in ((.190,.070,0),(.21,.078,0),(.29,.045,.012),(.34,.020,.03))],KO,KR,55)
# ---------- pierwsze piętro ----------
def zlobki(x0,x1,y0,y1,z,n,k=None,s=1,g=.03):   # żłobkowana ściana jako jedna bryła; s: strona, w którą patrzą żłobki (+1: +z)
    p=(x1-x0)/n; ringi([[(x0+(i+q)*p,y,z+s*(o*.026)) for i in range(n) for q,o in ((.02,0),(.2,.8),(.5,1),(.8,.8),(.98,0))]+[(x1,y,z-s*g),(x0,y,z-s*g)] for y in (y0,y1)],D if k is None else KO,k,48); pionowo()
@mebel
def a_podium():   # deski na cofniętym cokole, z noskiem i dwoma stopniami po bokach frontu
    warstwy(obrys(3.14,1.04,.04),[(0,.01),(.02,0),(.09,0)],LI); warstwy(obrys(3.2,1.1,.07),[(.075,.03),(.095,.004),(.135,0),(.150,.014)],D)
@mebel
def a_stol_prez():   # żłobkowany front wygięty do sali (+z), od strony prezydium wnęki na kolana
    zlobki(-1.97,1.97,.10,.70,.200,16); cokol(-1.95,1.95,.12,.205,.12); klocek(-1.97,1.97,.46,.49,-.06,.18,D)
    for x in (-1.95,-.65,.65,1.95): deska([(-.20,0),(-.24,.10),(-.245,.60),(-.275,.70),(.215,.70),(.215,.02),(.10,0)],.055,D,None,.010,bk(x))
    blat(obrys(2.10,.350,.08,luk=(0,.025,0)),.68,.76)
    for x in (-1.3,0,1.3): plytka([(-.13,-.18),(.13,-.18),(.13,.18),(-.13,.18)],.018,KO,PA,lambda p,x=x:(x+p[0],.764+p[2],p[1]-.08)); rzut((-1,0,0),(0,0,1),(.28,.38),'a2-pismo')
    for x in (-.65,.65): [kubek(x+q,.76,.05,BL,.042,.085) for q in (-.07,.07)]
@mebel
def a_mownica():   # kadłub rozszerza się ku górze jak kielich, pochyły pulpit z mikrofonem; żłobki do sali (+z)
    B=[(-.165,0),(-.155,.09),(-.135,.40),(-.165,.80),(-.215,.985),(.225,1.075),(.205,.80),(.165,.40),(.185,.09),(.195,0),(.10,0),(.08,.04),(-.05,.04),(-.07,0)]
    for s in (-1,1): deska(B,.045,D,None,.010,bk(s*.240,s))
    n=5; p=.45/n; ringi([[(-.225+(i+q)*p,y,z+o*.024) for i in range(n) for q,o in ((.02,0),(.2,.8),(.5,1),(.8,.8),(.98,0))]+[(.225,y,z-.03),(-.225,y,z-.03)] for y,z in ((.08,.158),(.40,.143),(.80,.180),(1.05,.198))],D,None,45); pionowo()
    cokol(-.22,.22,-.12,.165,.10); klocek(-.23,.23,.56,.59,-.14,.16,D); T=lambda v:(v[0],v[1]+.20*v[2],v[2]+.005); blat(obrys(.295,.245,.06,luk=(0,.014,0)),1.018,1.085,LI,None,T)
    plytka([(-.15,-.15),(.15,-.15),(.15,.15),(-.15,.15)],.014,KO,PA,lambda p:T((p[0],1.088+p[2],p[1]))); rzut((-1,0,0),(0,.196,.98),.32,'a2-pismo'); deska([(-.20,0),(.20,0),(.20,.030),(.185,.042),(-.185,.042),(-.20,.030)],.018,D,None,.005,lambda p:T((p[0],1.078+p[1],p[2]-.195)))
    rurka([(.21,1.10,.17),(.21,1.16,.16),(.185,1.20,.10),(.175,1.205,.05)],.012,n=6); rurka([(.175,1.205,.07),(.175,1.205,.05),(.175,1.205,.0),(.175,1.205,-.015)],[.016,.027,.027,.015],KO,CN,8)
@wisi
@mebel
def a_ekran():   # kaseta z zaokrąglonym czołem, płótno z czarną ramą, listwa obciążająca z kółkiem do ciągnięcia
    ringi([[(x,y,z) for y,z in ((1.675,-.035),(1.70,-.062),(1.79,-.062),(1.82,-.035),(1.82,.055),(1.675,.055))] for x in (-1.50,1.50)],D,None,32)
    klocek(-1.41,1.41,.13,1.70,-.012,.012,KO,S3); klocek(-1.34,1.34,.20,1.62,-.0165,.004,KO,KR); rzut((-1,0,0),(0,1,0),2.7,'a2-ekran'); klocek(-1.34,1.34,.20,1.62,-.004,.0165,KO,KR); rzut((1,0,0),(0,1,0),2.7,'a2-ekran')
    pasek([(-1.44,.12,0),(1.44,.12,0)],.060,.050,D,None,.014); toczone([(.022,-.012),(.040,-.012),(.040,.012),(.022,.012),(.022,-.012)],ME,None,8,mac=przod(0,.062,0),kat=35)
@mebel
def a_rzutnik():   # dwie szpule na wysięgnikach nad korpusem, stoi na stoliku z półką
    rama(.225,.335,.585,.69,a=.06,luk=.02,kop=.035); warstwy(obrys(.225,.335,.05),[(.27,.012),(.285,0),(.305,0),(.312,.008)],D); blat(obrys(.27,.39,.07,luk=(.010,.010,0)),.68,.75); pudlo(0,.312,.0,.26,.12,.34,CE)
    deska([(-.20,.742),(-.20,.93),(-.17,.985),(.02,1.005),(.17,.97),(.21,.90),(.21,.742)],.17,KO,SA,.022,bk(-.02),35)
    toczone([(.055,-.02),(.055,.075),(.068,.080),(.068,.140),(.056,.145),(.050,.110),(0,.110)],ME,None,8,mac=przod(-.02,.875,-.20),kat=38); toczone([(.052,.100),(.052,.120),(0,.124)],'szklo',None,8,mac=przod(-.02,.875,-.20))
    for z,y,w in ((-.17,1.09,.10),(.17,1.08,.125)):
        plytka([(-.022,-.02),(.022,-.02),(.018,.15),(-.018,.15)],.026,KO,SA,lambda p,z=z,y=y:(-.02+p[2]*.9,.955+p[1]*(y-.955)/.13,z*.72+p[0]+(z*.28)*(p[1]/.13)))
        R=lambda r,x,y=y,z=z:[(x,y+sin(pi/8+i*pi/4)*r,z+cos(pi/8+i*pi/4)*r) for i in range(8)]; ringi([R(.142,.0),R(.142,.014)],KO,KR,30); ringi([R(w,.010),R(w,.062)],KO,CN,40); ringi([R(.142,.058),R(.142,.072)],KO,KR,30); ringi([R(.030,-.045),R(.030,.090)],ME,None,40)
@mebel
def a_bilard():   # ciężka skrzynia na sześciu zwężanych nogach, banda z ciemnymi kieszeniami, kule w trójkącie
    for sx in (-1,1):
        for z in (-1.12,0,1.12): c=lambda y,a,o,sx=sx,z=z:[(sx*(.50+o)+u*a,y,z+v*a) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([c(.06,.045,.03),c(.34,.066,.015),c(.42,.080,0),c(.58,.080,0)],D,None,30); loft3([c(0,.040,.034),c(.065,.050,.029)],LI,None,30)
    warstwy(obrys(.66,1.29,.09),[(.50,.075),(.57,.010),(.62,0),(.735,0)],D); warstwy(obrys(.66,1.29,.03),[(.70,0),(.765,0)],'a2-sukno')
    # rama bandy jako jedna pętla o ściętych narożach
    O=lambda o:[(x,z) for x,z in odsun([(.775,-1.30),(.775,1.30),(.675,1.40),(-.675,1.40),(-.775,1.30),(-.775,-1.30),(-.675,-1.40),(.675,-1.40)],o)]
    ringi([[(*[(a,y,b) for a,b in [O(o)[i]]][0],) for o,y in ((.012,.690),(0,.72),(0,.795),(.022,.822),(.110,.822),(.125,.812),(.125,.690))] for i in range(8)],D,None,30,True); obwod(7)
    ringi([[(*[(a,y,b) for a,b in [O(o)[i]]][0],) for o,y in ((.115,.755),(.115,.815),(.150,.812),(.172,.795),(.160,.755))] for i in range(8)],'a2-sukno',None,30,True)
    for sx in (-1,1):
        for z in (-1.265,0,1.265): x=sx*(.645 if z else .668); toczone([(.085,.74),(.090,.832),(.080,.844),(.066,.842),(.060,.830),(0,.830)],KO,CN,8,x,z,kat=40)
    r=.036
    for i in range(4):
        for j in range(i+1): toczone([(r*.55,-r*.82),(r*.97,-r*.3),(r*.97,r*.3),(r*.55,r*.82),(0,r)],KO,(MU,NI,PO,MU2)[(i+j)%4],8,(j-i/2)*r*2.0,.50+i*r*1.74,.765+r*.80,kat=85)
    toczone([(r*.55,-r*.82),(r*.97,-r*.3),(r*.97,r*.3),(r*.55,r*.82),(0,r)],KO,PO,8,0,-.55,.765+r*.80,kat=85)
@wisi
@mebel
def a_lampa_bilard():   # trzy graniaste klosze na jednej drewnianej belce
    pasek([(0,.36,-.86),(0,.375,0),(0,.36,.86)],.085,.075,D,None,.016,H=[.075,.095,.075]); [rurka([(0,.37,s*.52),(0,1.63,s*.52)],.014,n=6) for s in (-1,1)]; [toczone([(.030,1.56),(.075,1.615),(.075,1.64)],ME,None,8,0,s*.52,kat=35) for s in (-1,1)]
    for z in (-.62,0,.62): toczone([(0,.030),(.215,.030),(.232,.0),(.250,.0),(.250,.025),(.160,.165),(.075,.245),(.050,.340),(0,.340)],KO,BU,8,0,z,kat=38); toczone([(0,.020),(.200,.020),(.200,.036),(0,.036)],'swiatlo',None,8,0,z)
@mebel
def a_stojak_kije():   # boki jak wieszak: łukowe szczyty, kije w gniazdach i wycięciach górnej listwy
    for s in (-1,1): deska([(-.058,0),(-.055,.10),(-.030,.22),(-.030,1.16),(-.020,1.27),(.020,1.30),(.055,1.27),(.055,0)],.05,D,None,.010,bk(s*.470,s))
    klocek(-.455,.455,.06,1.20,.028,.048,D); klocek(-.455,.455,.03,.115,-.045,.045,D); pasek([(-.455,1.13,.008),(.455,1.13,.008)],.085,.075,D)
    for i,x in enumerate((-.36,-.24,.24,.36)): rurka([(x,.10,-.012),(x,.62,-.012),(x,.64,-.012),(x,1.55,-.012),(x,1.585,-.012)],[.027,.024,.021,.012,.010],KO,(NI,CE,CE,NI)[i],7); toczone([(.013,1.572),(.013,1.60),(0,1.604)],KO,PO,6,x,-.012)
    c=(0,.80); T=[(c[0]+cos(a)*.17,c[1]+sin(a)*.17) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; q=lambda k:[(c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for x,y in T]; ringi([[(*q(k)[i],z) for k,z in ((1.12,.033),(1.12,-.004),(.80,-.004),(.80,.033))] for i in range(3)],KO,CE2,30,True); rurka([(0,.975,.04),(0,.965,-.022)],.012,n=6)
@mebel
def a_stol_brydz():   # sukno wpuszczone w ramę, w narożach gniazda na szklanki, karty w wachlarzu
    rama(.385,.385,.56,.675,a=.07,luk=.035,kop=.055); blat(obrys(.44,.44,.13,luk=(.012,.012,.012)),.665,.732); O=obrys(.345,.345,.13); warstwy(O,[(.72,0),(.736,0),(.739,.004)],'a2-sukno')
    for sx in (-1,1):
        for sz in (-1,1): toczone([(.046,.722),(.046,.742),(.034,.742),(.032,.736),(0,.736)],ME,None,8,sx*.335,sz*.335)
    for i in range(5): a=-.5+i*.25; plytka([(-.028,-.045),(.028,-.045),(.028,.045),(-.028,.045)],.004,KO,PO if i<4 else BO2,lambda p,a=a,i=i:(-.02+(p[0])*cos(a)+(p[1]+.09)*sin(a),.7405+i*.0032+p[2],-.17+(-p[0]*sin(a)+(p[1]+.09)*cos(a)))); 
    klocek(.09,.150,.735,.765,.04,.135,KO,NI)
@mebel
def a_komoda(): W.komoda(.41,.18,.85,3,1)
@mebel
def a_regal_ksiazki():   # rodzina regałów: rzeźbione boki, łukowy szczyt, rzędy książek różnej wysokości
    Y=(.12,.56,1.00,1.44); regal(1.0,2.02,.34,Y[1:],kp=None); klocek(-.445,.445,.085,.12,-.14,.145,D); deska([(-.46,1.99),(.46,1.99),(.46,2.03),(.25,2.075),(0,2.095),(-.25,2.075),(-.46,2.03)],.03,D,None,.008,wz(-.125))
    rn=np.random.default_rng(7); C=[NI,CE,PS2,GR,MU2,BO,SA,KR]; q=0
    for j,y in enumerate(Y):
        x=-.435; kon=(.42,.20,.42,.12)[j]
        while x<kon-.06:
            w=float(rn.uniform(.060,.090)); 
            if x+w>.432: break
            ksiazka(x,y,w-.002,float(rn.uniform(.25,.36)),.20,C[q%8],-.115); x+=w; q+=1+(q%3==0)
        if kon<.4: pudlo(.31,y,0,.20,.18,.20,CE2) if j==1 else sloj(.30,y,0,BL,.26,.085,S2)
@mebel
def a_stol_czyt():   # wspólny pulpit: pośrodku listwa i cztery skórzane podkładki
    rama(.715,.375,.575,.69,a=.08,luk=.03,kop=.045); blat(obrys(.80,.45,.08,luk=(.014,.014,0)),.68,.76)
    warstwy(obrys(.62,.040,.020),[(.752,0),(.805,0),(.815,.010)],LI)
    for x,z in ((-.36,-.24),(.36,-.24),(-.36,.24),(.36,.24)): warstwy([(x+a,z+c) for a,c in obrys(.24,.145,.03)],[(.752,0),(.764,0),(.767,.004)],KO,GR)
    ksiazka_plaska=lambda x,z,w,h,g,k,st,y=.763:(warstwy([(x+a*cos(st)-b*sin(st),z+a*sin(st)+b*cos(st)) for a,b in ((w,-h),(w,h),(-w,h),(-w,-h))],[(y,0),(y+g,0)],KO,k)); ksiazka_plaska(-.42,-.29,.11,.15,.034,CE,.15); ksiazka_plaska(-.41,-.29,.10,.14,.034,PS,-.08,.791)
# ---------- lekarz ----------
@mebel
def a_kozetka():   # wezgłowie uniesione z tego samego materaca, papier na środku, stalowe nogi w ramie
    for sx in (-1,1):
        for sz in (-1,1): c=lambda y,o,a,sx=sx,sz=sz:[(sx*(.86+o)+u*a,y,sz*(.27+o*.5)+v*a) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]; loft3([c(.05,.05,.020),c(.44,0,.026)],ME,None,30); loft3([c(0,.052,.024),c(.055,.049,.026)],KO,CN,30)
    warstwy(obrys(.95,.31,.05),[(.41,.012),(.425,0),(.475,0),(.485,.010)],ME)
    P=[(-.985,.475),(-.985,.565),(-.955,.595),(.36,.595),(.44,.615),(.90,.745),(.945,.735),(.965,.690),(.955,.640),(.52,.490),(.44,.475)]
    deska(P,.66,KO,NI,.030,nic,60); ringi([[(x,y,z) for x,y in ((-.70,.585),(-.70,.6015),(.36,.6015),(.442,.6215),(.80,.7230),(.80,.700),(.44,.600),(.36,.580))] for z in (-.20,.20)],KO,PA,40)
    klocek(.62,.66,.46,.58,-.18,.18,ME)
@mebel
def a_szafka_lek():   # biała szafka z oszklonym wnętrzem u góry i niebieskim krzyżem na drzwiach
    cokol(-.35,.35,-.14,.17,.11,KO,S3); O=[(-.355,.355,.70,1.60),(-.355,-.008,.14,.655),(.008,.355,.14,.655)]
    for s in (-1,1): deska([(-.180,.10),(-.180,1.62),(-.160,1.66),(.195,1.66),(.195,.10)],.040,KO,BI,.008,bk(s*.375,s))
    klocek(-.365,.365,.10,1.655,.165,.189,KO,BL); klocek(-.365,.365,.66,.70,-.172,.17,KO,BI); klocek(-.365,.365,1.13,1.16,-.150,.17,KO,BI); klocek(-.365,.365,.10,.14,-.172,.17,KO,BI); klocek(-.365,.365,.12,.67,-.148,-.13,KO,CN)
    warstwy(obrys(.40,.20,.045,luk=(.008,0,0)),[(1.63,.02),(1.645,0),(1.685,0),(1.70,.015)],KO,BI)
    for a,b in ((-.352,-.004),(.004,.352)): o=Q8((b-a)/2,.254,(a+b)/2,.400,.012); lico([(-.135,o),(-.182,o),(-.196,odsun(o,.014))],KO,BI,30); galka2((-.045 if a<0 else .045),.44,-.194,.022)
    plytka([(x*.027,y*.027) for x,y in ((1,-3),(1,-1),(3,-1),(3,1),(1,1),(1,3),(-1,3),(-1,1),(-3,1),(-3,-1),(-1,-1),(-1,-3))],.020,KO,NI,lambda p:(p[0]-.195,p[1]+.40,p[2]-.196))
    for j,y in enumerate((.70,1.16)):
        for i,x in enumerate((-.23,0,.23)): k=((MU2,BL,PO),(PO,CE2,MU2))[j][i]; sloj(x,y,.01,k,(.30,.22,.27)[(i+j)%3],.082,S3)
@mebel
def a_waga_lek():   # ramię z przesuwnym ciężarkiem na wysokiej kolumnie, platforma z gumą
    warstwy(obrys(.195,.255,.06),[(0,.012),(.02,0),(.075,0),(.09,.015)],KO,BI); warstwy([(x,z-.06) for x,z in obrys(.155,.165,.04)],[(.08,0),(.100,0),(.106,.006)],KO,S3)
    q=lambda w,d:[(x,z+.19) for x,z in obrys(w,d,.015)]; loft([(.08,q(.085,.060)),(.16,q(.058,.045)),(1.20,q(.042,.036)),(1.27,q(.060,.045)),(1.33,q(.060,.045))],KO,BI,35)
    pasek([(-.215,1.355,.17),(.215,1.355,.17)],.050,.034,ME,None,.008); klocek(.045,.110,1.310,1.415,.135,.205,KO,NI); toczone([(.030,-.012),(.030,.012)],KO,CE,8,mac=lambda p:(-.215+p[1],1.355-p[0],.17+p[2])) 
    rurka([(0,1.30,.205),(0,1.50,.205),(0,1.515,.19),(0,1.515,-.10)],.013,n=6)
@mebel
def a_stolik_zab():   # dwie tace z wywiniętym rantem na giętych pałąkach
    kolka(.235,.155,.105,.045,.032)
    for sx in (-1,1): rurka([(sx*.235,.095,-.155),(sx*.235,.86,-.155),(sx*.235,.90,-.115),(sx*.235,.90,.115),(sx*.235,.86,.155),(sx*.235,.095,.155)],.014,n=6)
    for y in (.24,.72): warstwy(obrys(.285,.205,.05),[(y,.020),(y+.012,.006),(y+.055,0),(y+.060,.006),(y+.055,.012),(y+.020,.020)],KO,BI,38)
    ringi([[(x+.10,y,z) for x,z in odsun(obrys(.115,.075,.05),o)] for y,o in ((.735,.02),(.75,.004),(.785,0),(.785,.010),(.765,.018))],ME,None,40); sloj(-.14,.74,.04,BL,.14,.045,S2); sloj(-.04,.74,.07,MU2,.11,.042,S2); pudlo(-.02,.26,.0,.30,.13,.22,PS2)
@mebel
def a_regal_posciel():   # otwarta szafa na bieliznę: miękkie stosy złożone na zakładkę
    Y=(.56,1.02,1.48); regal(1.2,2.0,.45,Y); klocek(-.545,.545,.085,.12,-.195,.20,D)
    def stos(x,y,w,n,ks,g=.062):
        for i in range(n):
            d=.165-.006*(i%2); yy=y-.004+i*(g-.003); P=[(-d+.012,0),(-d-.004,g*.5),(-d+.012,g),(d,g*.97),(d,.0)]; ringi([[(x+u*(1 if j not in (1,2) else 1),yy+h,z) for z,h in P] for j,u in enumerate((-w,-w+.02,w-.02,w))],KO,ks[i%len(ks)],60)
    for x,y,w,n,k in ((-.29,.12,.215,5,(BI,BL)),(.27,.12,.225,4,(PS,)),(-.28,.56,.225,4,(BI,)),(.28,.56,.215,5,(NI,PS)),(-.29,1.02,.215,5,(PS,BI)),(.27,1.02,.225,3,(BL,)),(.0,1.48,.0,0,(BI,))): stos(x,y,w,n,k)
    for i,x in enumerate((-.27,.27)): pod_(x-.235,x+.235,1.476,1.62,-.165,.165,KO,.08,(BI,PS)[i],None,.03)
# ---------- stosy ----------
@mebel
def a_stos_krzesel():   # trzy krzesła z hotelowej rodziny wsunięte jedno w drugie, każde trochę do przodu
    for i in range(3): cap(lambda:MEBLE['w_krzeslo'](),sk_(1-.045*i,1,1,0,.207*i,.055-.053*i))
@mebel
def a_stos_stolow():   # cztery blaty stoją na kant między pałąkami wózka
    kolka(.72,.20,.145,.055,.045); warstwy(obrys(.86,.29,.06),[(.135,.015),(.15,0),(.20,0),(.21,.010)],KO,S3)
    for s in (-1,1): rurka([(s*.82,.19,-.215),(s*.82,.86,-.215),(s*.82,.93,-.145),(s*.82,.93,.145),(s*.82,.86,.215),(s*.82,.19,.215)],.022,n=6)
    P=[(.70,.205),(.76,.27),(.76,1.02),(.69,1.085),(-.69,1.085),(-.76,1.02),(-.76,.27),(-.70,.205)]
    for i in range(4): deska(P,.058,D,None,.014,wz(-.180+i*.12))
    for s in (-1,1): rurka([(s*.50,.55,-.18),(s*.50,.55,.18)],.045,KO,CN,6)
# ---------- porządkowanie: powierzchnie dwóch części w jednej płaszczyźnie rozsuwa o 3,5 mm (cofa mniejszą część), wynik zapamiętany ----------
def _czysc(n):
    f=MEBLE[n]; pam=[]
    def g():
        if not pam:
            from nakladki import nakladki
            f0=list(CZ); CZ.clear(); f(); C=[(np.array(q[0],float),*q[1:]) for q in CZ]; CZ.clear(); CZ.extend(f0); pole=lambda q:np.prod(np.ptp(q[0],0)+.004)
            for _ in range(5):
                N=nakladki(C); zr=set()
                if not N: break
                for _s,i,j,p in N:
                    if i in zr or j in zr: continue
                    w=i if pole(C[i])<pole(C[j]) else j; o=j if w==i else i; P,F=C[w][:2]; Q,G=C[o][:2]; NR=[]
                    nz=lambda X,h:sum((np.cross(X[h[a]]-X[h[0]],X[h[(a+1)%len(h)]]-X[h[0]]) for a in range(len(h))),np.zeros(3))
                    for h in F:
                        a=nz(P,h); l=np.linalg.norm(a)
                        if l<1e-10: continue
                        a=a/l; c=P[h].mean(0); 
                        for k in G:
                            b=nz(Q,k); m=np.linalg.norm(b)
                            if m<1e-10 or np.dot(a,b/m)<.985: continue
                            if abs(np.dot(c-Q[k[0]],b/m))<.0032 and np.all(P[h].min(0)-.003<=Q[k].max(0)) and np.all(Q[k].min(0)-.003<=P[h].max(0)): NR.append((h,a)); break
                    if not NR: continue
                    D={}
                    for h,a in NR:
                        for v in h: D.setdefault(int(v),[]).append(a)
                    P=P.copy(); sam={}
                    for v,L in D.items(): sam[tuple(P[v].round(6))]=L
                    for v in range(len(P)):
                        L=sam.get(tuple(P[v].round(6)))
                        if L:
                            U=[]; [U.append(a) for a in L if all(np.dot(a,u)<.97 for u in U)]
                            for a in U: P[v]=P[v]-a*.0036
                    C[w]=(P,*C[w][1:]); zr|={i,j}
            pam.append(C)
        for q in pam[0]: CZ.append((q[0].copy(),*q[1:]))
    g.__name__=n; g.__module__=f.__module__; g.wisi=getattr(f,'wisi',0); g.surowy=f; MEBLE[n]=g
for _n in json.load(open(KAT2+'podzial.json'))['A']:
    if _n in MEBLE: _czysc(_n)
if __name__=='__main__': braki('A'); arkusz("A2",float(os.environ.get('SZER',6.6)),int(os.environ.get('SAM',10)))
