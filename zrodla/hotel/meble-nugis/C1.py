# C1: kino, automaty, kręgielnia, bar, scena, radiowęzeł, sala treningowa, narciarnia, ciemnia, kącik dziecięcy (świat Nugis), drugi przebieg: stolarka
from stolarka import *
import W, uvm
uvm.KAFEL.update({'c1-klepki':1.19,'c1-tor':1.65,'c1-rozbieg':1.65,'c1-aksamit':1.0,'c1-aksamit-g':1.0,'c1-wykladzina':1.3,'c1-ekran':2.4,'c1-maskownica':.22,'c1-siatka':.30,'c1-plyta':.32,'c1-fliper':1.2,'c1-obrazki':1.35})   # tekstury z tek/mal_C1.py
D,O,M,C,L,S,G='drewno','obicie','metal','kolory','listwa','swiatlo','szklo'
CM=K['szary3']; k_=lambda n:K[n]
# ---------- narzędzia tej części ----------
def mal(fn,mat=None,os_='z',ile=1): # układa malunek na ostatniej części: fn(x,y) -> (u,v); lico bez zniekształceń, boki odwinięte jak karton. os_: 'z' obraz na stojąco (przód -z), 'y' obraz na leżąco (x,z)
    for q in range(len(CZ)-ile,len(CZ)):
        P,F,m,_,kat,kol=CZ[q]; P=np.array(P,float); Q=P if os_=='z' else P[:,[0,2,1]]*[1,1,-1]; z0=Q[:,2].min(); U=[]
        for f in F:
            p=Q[list(f)]; N=sum(np.cross(p[a]-p[0],p[(a+1)%len(f)]-p[0]) for a in range(1,len(f))); N=N/max(1e-12,np.linalg.norm(N)); a=int(np.argmax(np.abs(N)*[1,1,1.0001])); g=(p[:,2]-z0)*(1 if a==2 else np.sign(N[a]) if abs(N[2])<.05 else -np.sign(N[2]*N[a]))
            U.append([fn(*t) for t in (zip(p[:,0]+(g if a==0 else 0),p[:,1]+(g if a==1 else 0)))])
        CZ[q]=(P,F,mat or m,U,kat,None if mat else kol)
def wzdluz(ile=1): # słój zawsze wzdłuż części, każda ścianka osobno (gdy rozwinięcie dałoby słoje na skos)
    import baza2 as _b
    for q in range(len(CZ)-ile,len(CZ)): P,F,m,_,kat,kol=CZ[q]; CZ[q]=(P,F,m,_b.slojeuv(P,F,m),kat,kol)
_szu=szuflada
def szuflada(*a,**k): # drewniane lico i jego ścięty brzeg to jedna deska: słój przechodzi przez fazę bez przeskoku
    import baza2 as _b; n=len(CZ); _szu(*a,**k); P,F,m,_,kat,kol=CZ[n]
    if m!='drewno': return
    P=np.array(P,float); U=_b.slojeuv(P,F,m); N=[sum((np.cross(P[f[i]]-P[f[0]],P[f[(i+1)%len(f)]]-P[f[0]]) for i in range(len(f))),np.zeros(3)) for f in F]; j=max(range(len(F)),key=lambda i:abs(N[i][2])); A=np.linalg.lstsq(np.c_[P[F[j]][:,:2],np.ones(len(F[j]))],np.array(U[j],float),rcond=None)[0]
    CZ[n]=(P,F,m,[(np.c_[P[f][:,:2],np.ones(len(f))]@A).tolist() if abs(v[2])>.55*np.linalg.norm(v) else u for f,u,v in zip(F,U,N)],kat,kol)
def obrazek(i,cx,cy,w): # pole arkusza c1-obrazki o szerokości w metrów, środek w (cx,cy); patrzymy od -z, więc x rośnie w lewo
    k=.25/w; return lambda x,y:((i%4+.5)/4-(x-cx)*k,1-(i//4+.5)/4+(y-cy)*k)
def prf(P,x0,x1,mat=D,kolor=None,f=.012): deska(P,x1-x0,mat,kolor,f,lambda p:((x0+x1)/2-p[2],p[1],p[0]))   # profil boczny [(z,y)] pociągnięty od x0 do x1
def bd(P,x,g,mat=D,kolor=None,f=.01): prf(P,x-g/2,x+g/2,mat,kolor,f)
def dw(P,z,g,mat=D,kolor=None,f=.006): deska(P,g,mat,kolor,f,lambda p:(p[0],p[1],p[2]+z))   # deska stojąca przodem: obrys [(x,y)], środek grubości na z
class gr: # with gr(mac): wszystko, co powstanie w środku, dostaje przekształcenie
    def __init__(s,mac): s.m=mac
    def __enter__(s): s.n=len(CZ)
    def __exit__(s,*a):
        for i in range(s.n,len(CZ)): q=CZ[i]; CZ[i]=(np.array([s.m(v) for v in q[0]]),*q[1:])
def rx(y0,z0,a): return lambda v:(v[0],y0+(v[1]-y0)*cos(a)-(v[2]-z0)*sin(a),z0+(v[1]-y0)*sin(a)+(v[2]-z0)*cos(a)) # a>0: góra do tyłu
def rz(x0,y0,a): return lambda v:(x0+(v[0]-x0)*cos(a)-(v[1]-y0)*sin(a),y0+(v[0]-x0)*sin(a)+(v[1]-y0)*cos(a),v[2])
def prz(x,y,z): return lambda v:(v[0]+x,v[1]+y,v[2]+z)
TYL=lambda v:(-v[0],v[1],-v[2])
def os_(x,y,z,o): return {'y':lambda p:(x+p[0],y+p[1],z+p[2]),'z':lambda p:(x+p[0],y+p[2],z-p[1]),'x':lambda p:(x+p[1],y+p[2],z+p[0]),'t':lambda p:(x-p[0],y+p[2],z+p[1])}[o]
def tok(prof,x,y,z,o='y',mat=M,kolor=None,n=8,kat=42): toczone(prof,mat,kolor,n,mac=os_(x,y,z,o),kat=kat)
def wal(x,y,z,r,l,o='y',mat=M,kolor=None,n=8,f=.008): tok([(r-f,0),(r,f),(r,l-f),(r-f,l)] if f else [(r,0),(r,l)],x,y,z,o,mat,kolor,n)
def kul(x,y,z,r,kolor=None,mat=C,n=8): toczone([(0,-r),(r*.72,-r*.7),(r,0),(r*.72,r*.7),(0,r)],mat,kolor,n,x,z,y,kat=60)
def osm(cx,cy,w,h,r=.03,r2=None): # ośmiokątny obrys (x,y); r2: inne ścięcie na dole
    q=r if r2 is None else r2; return [(cx+w,cy-h+q),(cx+w,cy+h-r),(cx+w-r,cy+h),(cx-w+r,cy+h),(cx-w,cy+h-r),(cx-w,cy-h+q),(cx-w+q,cy-h),(cx+w-q,cy-h)]
def lustro(P): return P+[(-x,y) for x,y in P[::-1] if x>1e-9]   # prawa połowa od dołu do góry -> cały obrys
def ccw(P): return P if sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))>0 else P[::-1]
def skor(O_,R,mat,kolor=None,kat=32,dol=False,gora=False): # skorupa: R=[(z, wcięcie)…] od tyłu do przodu; ta sama ściana zawija się do wnęki
    O_=ccw(O_); loft([(-z,odsun(O_,o) if o else O_) for z,o in R],mat,kolor,kat,lambda p:(p[0],p[2],-p[1]),dol,gora)
def wneka(O_,z,ram,wy=.018,gl=.013,mat=C,kolor=None,dm=C,dk=None): # ramka wyrastająca z lica z i zawinięta do wnęki, w środku dno
    skor(O_,[(z+.006,0),(z-wy+.005,0),(z-wy,.006),(z-wy,ram),(z-wy+gl,ram+.006)],mat,kolor); skor(O_,[(z-wy+gl+.005,ram),(z-wy+gl-.001,ram+.004)],dm,dk,60,False,True)
def kuweta(O_,Y,mat,kolor=None,kat=32,mac=None): loft([(y,odsun(O_,o) if o else O_) for y,o in Y],mat,kolor,kat,mac,True,False)   # otwarta skrzynka z jednej skorupy: na zewnątrz w górę i do środka w dół
def kolnierz(x,y,z,r,o='y',mat=M,kolor=None): tok([(r*1.7,-.003),(r*1.7,.007),(r*1.15,.016),(r*.9,.016)],x,y,z,o,mat,kolor)
def _lam(P,r=.010,mat=O,kolor=None): # zamknięta lamówka z równymi narożami (ta ze stolarki na styku dawała czarną plamkę)
    P=[np.array(p,float) for p in P]; n=len(P); q=np.cross(P[n//3]-P[0],P[2*n//3]-P[0]); q/=np.linalg.norm(q); R=[]
    for i in range(n):
        a=P[i]-P[i-1]; b=P[(i+1)%n]-P[i]; a/=np.linalg.norm(a); b/=np.linalg.norm(b); u=np.cross(q,a+b); u/=np.linalg.norm(u); u=u/max(.6,np.dot(u,np.cross(q,b))); R.append([P[i]+u*r,P[i]+q*r,P[i]-u*r,P[i]-q*r])
    V=[tuple(p) for r_ in R for p in r_]; F=[[i*4+k,((i+1)%n)*4+k,((i+1)%n)*4+(k+1)%4,i*4+(k+1)%4] for i in range(n) for k in range(4)]; f=F[0]; w=np.cross(np.subtract(V[f[1]],V[f[0]]),np.subtract(V[f[2]],V[f[1]])); m=sum(np.array(V[j]) for j in f)/4-(P[0]+P[1])/2
    dodaj(V,F if np.dot(w,m)>0 else [g[::-1] for g in F],mat,None,60,kolor)
import stolarka as _st; _st.lamowka=_lam; lamowka=_lam
def ramka(Oz,Ow,z0,z1,mat=D,kolor=None): # ściana z otworem: jedna bryła zawinięta z lica do środka
    A,B=ccw(Oz),ccw(Ow); loft([(-z1,A),(-z0,A),(-z0,B),(-z1,B),(-z1,A)],mat,kolor,30,lambda p:(p[0],p[2],-p[1]),False,False)
def pod8(O_,h,mat=O,kolor=None,mac=None,puch=.03,szew=True): # lżejsza szyta poduszka: ścianka, szew, wypchany środek
    c=np.mean(np.array(O_),0); m=min(np.ptp(np.array(O_),0))/2; sk=lambda k:[tuple(c+(np.array(p)-c)*k) for p in O_]
    loft([(0,sk(1-.022/m)),(h*.25,O_),(h*.8,O_),(h,sk(1-.022/m)),(h+puch,sk(.50))],mat,kolor,70,mac)
    if szew: lamowka([(mac or nic)((x,h*.88,z)) for x,z in odsun(O_,.006)],.010,mat,kolor)
def zaslona(R,z,n=5,mat=C,kolor=None,g=.05): # tkanina w fałdach: R=[(y,x0,x1,głębokość fałd)] od dołu, dowolnie zebrana
    Q=[]
    for y,x0,x1,a in R: X=np.linspace(x0,x1,2*n+1); w=[(x,y,z-g/2+a*(-1)**i) for i,x in enumerate(X)]; Q.append(w+[(x,y,q+g*.8) for x,_,q in w[::-1]])
    loft3(Q,mat,kolor,25)
def zlob(hw,y0,y1,z0,z1,n,g=.028,bow=0,mat=D,kolor=None): # żłobkowany front, wygięty łukiem o bow
    w=2*hw/n; P=[(-hw+w*(i+q),z0+h) for i in range(n) for q,h in ((.03,g),(.16,g*.25),(.35,0),(.65,0),(.84,g*.25),(.97,g))]+[(hw,z0+g)]; P=[(x,z-bow*(1-(x/hw)**2)) for x,z in P]+[(hw,z1),(-hw,z1)]; loft([(y0,P),(y1,P)],mat,kolor,28)
def szpula(x,y,z,r,o='z',k=None,kd=K['czern'],g=.04,tas=None): # szpula: dwie tarcze, między nimi nawinięta taśma, trzy otwory, piasta z nakrętką
    Z=os_(x,y,z,o); mt,kk=(M,None) if k is None else (C,k)
    toczone([(r*.78,.006),(r*.78,g-.006)],C,kd if tas is None else tas,8,mac=Z)
    for a in (0,g-.010): toczone([(r-.006,a),(r,a+.005),(r-.006,a+.010)],mt,kk,8,mac=Z)
    for i in range(3): a=pi/2+i*2.094; toczone([(r*.24,g-.002),(r*.22,g+.003)],C,kd,6,cos(a)*r*.56,sin(a)*r*.56,mac=Z)
    toczone([(r*.20,g-.002),(r*.20,g+.012),(r*.10,g+.014),(r*.10,g+.028),(0,g+.030)],C,kd,6,mac=Z)
def zegarek(x,y,z,r,a=.6,kr=K['czern'],k=K['biel'],kw=K['cegla']): # miernik: obręcz zawinięta do wnęki, tarcza w środku, trzy kreski, wskazówka na osi
    T=os_(x,y,z,'z'); toczone([(r,-.004),(r,.012),(r*.92,.022),(r*.82,.022),(r*.79,.008),(r*.79,-.004),(r,-.004)],C,kr,8,mac=T,kat=35); toczone([(r*.81,.002),(r*.81,.009),(0,.009)],C,k,8,mac=T)
    with gr(rz(x,y-r*.35,a)): dw([(x-r*.07,y-r*.45),(x+r*.07,y-r*.45),(x+r*.02,y+r*.42),(x-r*.02,y+r*.42)],z-.013,.006,C,kw,0)
    toczone([(r*.14,.008),(r*.12,.020),(0,.021)],C,kr,6,0,-r*.35,mac=T); [klocek(x+sin(q)*r*.58-r*.05,x+sin(q)*r*.58+r*.05,y-r*.35+cos(q)*r*.85,y-r*.35+cos(q)*r*.98,z-.012,z-.008,C,kr) for q in (-.7,0,.7)]
def pokretlo(x,y,z,r,k,kw=K['krem'],a=0,o='z'): # gałka z obrzeżem i kreską wskaźnika
    T=os_(x,y,z,o); toczone([(r*1.2,-.004),(r*1.2,.004),(r,.007),(r*.84,.030),(0,.032)],C,k,8,mac=T,kat=35); c,s=cos(a),sin(a); klocek(-r*.10,r*.10,.028,.0345,r*.15,r*.80,C,kw,lambda p:T((p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c)))
def kratka(x0,x1,y0,y1,z,n=4,k=SZ,ty=False): # wpuszczona kratka: ciemna wnęka z ramką i kilkoma skośnymi listwami
    with gr(TYL if ty else nic):
        zz=-z if ty else z; a,b=(x0,x1) if not ty else (-x1,-x0); O_=osm((a+b)/2,(y0+y1)/2,(b-a)/2,(y1-y0)/2,.02); wneka(O_,zz,.014,.010,.007,C,k,C,SZ); h=(y1-y0-.05)/n
        for i in range(n): q=y0+.025+h*(i+.5); prf([(zz-.002,q-h*.30),(zz-.013,q-h*.12),(zz-.013,q+h*.02),(zz-.002,q+h*.22)],a+.018,b-.018,M,CM,0)
# ================= KINO =================
@mebel
def c_fotele_kinowe(): # cecha: odlewane kozły płynnie przechodzące w podłokietnik; złożone siedziska pokazują drewniany spód
    n=6; w=.555; X=[(i-(n-1)/2)*w for i in range(n)]; kr=K['krem']
    pl=lustro([(.185,.31),(.222,.40),(.238,.66),(.205,.82),(.105,.895)]); so=osm(0,0,.196,.205,.055)
    sd=[(.20,-.20),(.215,-.02),(.205,.17),(.12,.185),(-.12,.185),(-.205,.17),(-.215,-.02),(-.20,-.20)]; sd=ccw([(x,z-(.02 if abs(x)<.1 else 0)) for x,z in sd])
    for i,x in enumerate(X):
        with gr(rx(.40,.10,.20)): deska(pl,.024,D,None,.007,prz(x,0,.115)); pod8(so,.055,O,None,lambda p:(x+p[0],.635+p[2],.106-p[1]),.032)
        def sie():
            deska([(a*1.02,b*1.02) for a,b in sd],.022,D,None,.006,lambda p:(x+p[0],.375+p[2],-.175+p[1])); pod8([(a*.95,b*.95) for a,b in sd],.055,O,None,lambda p:(x+p[0],.384+p[1],-.175+p[2]),.030,False)
        if i==4: sie(); klocek(x-.05,x+.05,.368,.396,-.03,.05,M,CM)
        else:
            with gr(rx(.395,.045,1.30)): sie()
        rurka([(x-w/2,.392,.045),(x+w/2,.392,.045)],.014,M,CM,5,False); rurka([(x-w/2,.530,.132),(x+w/2,.530,.132)],.013,M,CM,5,False)
    P=[(-.15,0),(-.155,.022),(-.03,.055),(.0,.18),(-.01,.33),(-.09,.45),(-.27,.515),(-.275,.55),(.16,.55),(.175,.50),(.095,.37),(.085,.18),(.12,.055),(.235,.022),(.23,0)]
    for i in range(n+1):
        x=(i-n/2)*w; bd(P,x,.034,C,kr,.007); pasek([(x,.555,-.325),(x,.574,-.26),(x,.578,-.05),(x,.566,.175)],.036,.066,D,None,.010,30)
def wykl(): # wykładzina: wzór leży równo na stopnicach i podstopnicach (rozwinięta wzdłuż profilu)
    P,F,m,_,kat,kol=CZ[-1]; P=np.array(P,float); U=[]
    for f in F:
        p=P[list(f)]; n=np.abs(sum(np.cross(p[a]-p[0],p[(a+1)%len(f)]-p[0]) for a in range(1,len(f)))); a=int(np.argmax(n)); U.append([(x/1.3,(y+z)/1.3) if a else (z/1.3,y/1.3) for x,y,z in p])
    CZ[-1]=(P,F,'c1-wykladzina',U,kat,None)
def _stopien(h,z0,z1): # wymiary co do milimetra: wykładzina, drewniany nosek i cofnięty bordowy cokół
    prf([(z0+.030,0),(z0+.030,.075),(z0+.014,.075),(z0+.014,h-.06),(z0+.05,h-.06),(z0+.05,h),(z1,h),(z1,0)],-4.17,4.17,C,K['niebieski'],0); wykl(); prf([(z0,h-.06),(z0,h),(z0+.05,h),(z0+.05,h-.012),(z0+.056,h-.012),(z0+.056,h-.054),(z0+.03,h-.06)],-4.1665,4.1665,D,None,0); klocek(-4.17,4.17,.0,.073,z0+.021,z0+.031,L)
for _q in (31,26,21,16,11,6):
    def _f(h=_q/10): _stopien(h,-.575,.575)
    _f.__name__=f'c_stopien_{_q}'; mebel(_f)
@mebel
def c_podest_kina(): _stopien(3.6,-.7,.7)
def _schodki(h): # drewniane policzki po bokach, stopnice z noskiem, świetlna listwa wpuszczona pod nosek
    a=h/2; prf([(-.280,0),(-.280,a-.045),(-.25,a-.045),(-.25,a),(.02,a),(.02,h-.045),(.05,h-.045),(.05,h),(.3,h),(.3,0)],-.46,.46,C,K['niebieski'],0); wykl()
    for y,z in ((a,-.3),(h,0)): prf([(z+.004,y-.045),(z,y-.034),(z,y-.006),(z+.006,y),(z+.052,y),(z+.052,y-.045)],-.46,.46,D,None,0); klocek(-.40,.40,y-.078,y-.052,z+.010,z+.022,S)
    for s in (-1,1): prf([(-.3,0),(-.3,a-.01),(-.29,a),(-.01,a),(0,a+.01),(0,h-.01),(.01,h),(.3,h),(.3,0),(.20,0),(.17,.03),(-.17,.03),(-.20,0)],min(s*.5,s*.459),max(s*.5,s*.459),D,None,.005)
@mebel
def c_schodek(): _schodki(.4)
@mebel
def c_schodki_widowni(): _schodki(.333)
@mebel
def c_ekran_kina(): # cecha: kurtyna zebrana w pasie szarfą i falisty lambrekin; ekran w skośnej czarnej ramie
    O_=osm(0,1.95,3.56,1.62,.10); skor(O_,[(.15,.03),(.14,0),(-.02,0),(-.035,.015),(-.035,.10),(.03,.19)],C,SZ,32,True); skor(O_,[(.034,.185),(.028,.195)],'c1-ekran',None,60,False,True)
    for s in (-1,1): klocek(min(s*3.5,s*2.95),max(s*3.5,s*2.95),0,.40,.02,.12,C,SZ)
    warstwy(obrys(2.86,.115,.05),[(0,.0),(.07,0)],L); loft([(y,[(x*w/3.02,z*d/.14) for x,z in obrys(3.02,.14,.06,luk=(.02,0,0))]) for y,w,d in ((.065,2.95,.125),(.09,2.98,.13),(.235,2.98,.13))],D,None,30); blat(obrys(3.05,.15,.05,luk=(.025,0,0)),.225,.30)
    for s in (-1,1):
        zaslona([(y,*sorted((s*a,s*b)),q) for y,a,b,q in ((0,3.84,3.18,.032),(.55,3.84,3.26,.030),(1.22,3.80,3.46,.016),(1.38,3.80,3.46,.016),(1.95,3.84,3.18,.030),(3.62,3.86,2.86,.036))],-.075,6,'c1-aksamit')
        warstwy([(x+s*3.63,z-.07) for x,z in obrys(.185,.062,.03,luk=(.012,0,0))],[(1.24,.006),(1.26,0),(1.34,0),(1.36,.006)],C,K['krem'],30)
    n=9; Q=[(3.84,3.70),(-3.84,3.70)]
    for i in range(n):
        a=-3.84+7.68*i/n; b=7.68/n; Q+=[(a+.012,3.52),(a+b*.22,3.40),(a+b*.5,3.36),(a+b*.78,3.40),(a+b-.012,3.52)]
    dw(Q,-.145,.028,C,K['cegla2'],.006); prf([(.15,3.62),(-.155,3.62),(-.175,3.655),(-.165,3.72),(-.19,3.80),(-.19,3.87),(-.165,3.905),(.13,3.905),(.15,3.88)],-3.90,3.90,D,None,.012)
# ================= SALON GIER =================
@mebel
def c_fliper(): # cecha: klinowaty korpus z wcięciem od spodu i trapezowa głowica na szyi, szersza u góry
    k=K['cegla']; kr=K['krem']; gn=K['granat']; mu=K['musztarda']; a=.140; y=lambda z:.815+(z+.70)*a
    B=[(-.715,.585),(-.735,.61),(-.738,.885),(-.715,.912),(.44,1.078),(.49,1.115),(.70,1.115),(.72,1.09),(.715,.52),(.68,.485),(.40,.475),(.06,.555)]
    for s in (-1,1): bd(B,s*.333,.052,C,k,.010); pasek([(s*.333,.914,-.66),(s*.333,1.082,.46)],.018,.040,M,None,.004)
    dw([(-.312,.60),(.312,.60),(.312,.90),(-.312,.90)],-.712,.04,C,k,.004); prf([(-.70,.61),(-.70,y(-.70)),(.50,y(.50)),(.50,.585)],-.31,.31,C,kr,0); klocek(-.31,.31,.50,1.09,.66,.70,C,k); klocek(-.31,.31,1.045,1.085,.47,.68,C,k)
    prf([(-.755,.878),(-.762,.905),(-.745,.935),(-.67,.948),(-.665,.925),(-.725,.905),(-.74,.878)],-.375,.375,M,None,.005)
    with gr(lambda v:(v[0],v[1]+y(v[2]),v[2])): # pole gry
        dw_=lambda P,h,kol,f=.006,y0=0: deska(P,h,C,kol,f,lambda p:(p[0],y0+h/2+p[2],p[1]))
        deska([(-.306,-.692),(.306,-.692),(.306,.488),(-.306,.488)],.012,'c1-fliper',None,0,lambda p:(p[0],p[2],p[1])); mal(lambda x,z:(.5-x/1.2,(z+.70)/1.2),None,'y'); dw_([(-.305,-.69),(-.305,-.55),(-.10,-.665),(.10,-.665),(.305,-.55),(.305,-.69)],.05,gn,.008)
        for x,z in ((-.17,.30),(.07,.32),(-.05,.13)): toczone([(.062,0),(.062,.008),(.034,.014),(.034,.044)],C,K['biel'],8,x,z); toczone([(.040,.040),(.070,.050),(.070,.060),(.030,.078),(0,.080)],C,mu,8,x,z,kat=35)
        for s,q in ((-1,-.03),(1,-.03)):
            dw_([(q+s*(.165+x*.913-z*.408),-.40+x*.408+z*.913) for x,z in ((.02,-.032),(.03,0),(.02,.032),(-.105,.016),(-.12,0),(-.105,-.016))],.045,gn,.006)
        pasek([(-.295,.055,.10),(-.29,.055,.33),(-.20,.055,.455),(.0,.055,.482),(.20,.055,.455),(.285,.055,.33)],.055,.014,M,None,.003); pasek([(.225,.022,-.56),(.225,.022,.14)],.055,.014,M,None,.003); kul(.262,.018,-.50,.024,None,M,6)
    # drzwiczki monet w ramce i sprężyna
    wneka(osm(-.03,.742,.115,.105,.025),-.732,.016,.012,.008,M,CM,C,SZ); skor(osm(-.03,.742,.090,.080,.016),[(-.730,0),(-.741,0),(-.746,.008)],M,None,32,False,True); klocek(-.075,.015,.755,.775,-.751,-.744,C,SZ)
    kolnierz(.222,.80,-.732,.022,'z'); wal(.222,.80,-.735,.012,.030,'z',M,None,6,0); tok([(.018,.022),(.032,.028),(.032,.040),(.018,.046),(0,.047)],.222,.80,-.735,'z',C,SZ)
    for s in (-1,1): tok([(.034,-.004),(.034,.012),(.026,.018),(0,.018)],s*.359,.795,-.56,'x' if s>0 else 't',C,mu) if 0 else klocek(min(s*.355,s*.374),max(s*.355,s*.374),.765,.825,-.59,-.53,C,mu)
    # głowica: jedna skorupa zawinięta do wnęki
    H=lustro([(.285,1.165),(.335,1.205),(.372,1.60),(.325,1.70),(.19,1.755)]); klocek(-.23,.23,1.08,1.19,.52,.68,C,gn)
    skor(H,[(.735,.025),(.72,0),(.50,0),(.478,.018),(.478,.050),(.515,.060)],C,k,32,True); skor(H,[(.520,.055),(.512,.062)],C,gn,60,False,True)
    for i in range(7): q=pi*(i+.5)/7; t=lambda a_,R:(cos(a_)*R,1.255+sin(a_)*R*1.15); dw([t(q-.05,.115),t(q+.05,.115),t(q+.105,.29),t(q-.105,.29)],.508,.012,C,mu,0)
    dw([(cos(q)*.088,1.255+sin(q)*.10) for q in np.linspace(0,pi,6)],.504,.016,S,None,.004); prf([(.515,1.215),(.482,1.215),(.482,1.245),(.515,1.255)],-.285,.285,C,kr,0)
    for s in (-1,1):
        for z,h in ((-.750,.80),(.726,.66)): noga2(s*.379,z*1.008,h,.066,.022,M,None,None,.022); wal(s*.366,0,z*1.0,.034,.03,'y',C,SZ,8,.006)
@mebel
def c_automat(): # cecha: esowaty bok z obwódką, daszek wystaje jak czapka, ekran głęboko w cieniu
    b=K['niebieski']; kr=K['krem']; mu=K['musztarda']
    P=[(-.285,0),(-.300,.05),(-.285,.70),(-.375,.845),(-.392,.915),(-.355,.955),(-.150,1.015),(-.085,1.33),(-.115,1.405),(-.290,1.480),(-.318,1.535),(-.308,1.700),(-.260,1.755),(.190,1.755),(.295,1.690),(.372,1.480),(.372,.05),(.355,0)]
    for s in (-1,1): bd(P,s*.322,.052,C,b,.010); bd(odsun(P,-.006),s*.322,.018,C,mu,.004)
    klocek(-.30,.30,0,.075,-.245,.33,C,SZ); klocek(-.30,.30,.07,.735,-.262,-.235,C,kr); prf([(-.262,.70),(-.350,.845),(-.362,.905),(-.150,.970),(-.120,.935),(-.235,.70)],-.30,.30,C,kr,.006)
    with gr(rx(1.0,-.10,.20)): # wnęka ekranu
        klocek(-.30,.30,.955,1.45,-.075,-.05,C,SZ); wneka(osm(0,1.185,.252,.165,.045),-.075,.030,.026,.018,C,K['szary3'],'c1-obrazki'); mal(obrazek(12,0,1.185,.60))
        for x in (-.12,0,.12): dw([(x-.036,1.245),(x-.018,1.245),(x-.010,1.26),(x+.010,1.26),(x+.018,1.245),(x+.036,1.245),(x+.036,1.275),(x+.018,1.30),(x-.018,1.30),(x-.036,1.275)],-.087,.008,C,mu,0)
        dw([(-.005,1.085),(.075,1.085),(.075,1.105),(.045,1.105),(.035,1.13),(.025,1.105),(-.005,1.105)],-.087,.008,C,K['biel'],0)
    prf([(-.085,1.365),(-.262,1.455),(-.270,1.505),(-.235,1.515),(.02,1.40),(.02,1.365)],-.30,.30,C,kr,0)
    klocek(-.30,.30,1.50,1.71,-.262,-.22,S); [prf([(-.300,a),(-.300,a+.022),(-.255,a+.026),(-.255,a-.004)],-.30,.30,M,None,0) for a in (1.505,1.690)]; [dw([(x+cos(q)*r,1.605+sin(q)*r) for q,r in ((-1.57,.046),(-.8,.049),(0,.050),(.8,.048),(1.57,.050),(2.4,.047),(3.14,.049),(3.9,.050))],-.268,.016,C,K[c],0) for x,c in ((-.17,'cegla'),(0,'niebieski'),(.17,'cegla'))]
    prf([(-.265,1.705),(-.265,1.738),(.185,1.738),(.280,1.678),(.355,1.475),(.355,.06),(.325,.06),(.325,1.465),(.255,1.655),(.18,1.705)],-.30,.30,C,kr,0)
    f=lambda v:(v[0],v[1]+.921+(v[2]+.30)*.307,v[2])   # pulpit
    with gr(f): tok([(.050,-.01),(.050,.008),(.034,.014),(.018,.030)],-.14,0,-.25,'y',C,SZ); rurka([(-.14,.02,-.25),(-.135,.10,-.262)],.011,M,None,5); kul(-.134,.122,-.264,.036,K['cegla'],n=8); [tok([(.037,-.01),(.037,.006),(.027,.010),(.027,.022),(.019,.029),(0,.029)],x,0,z,'y',C,mu) for x,z in ((.04,-.285),(.13,-.262),(.22,-.255))]
    wneka(osm(0,.40,.165,.200,.03),-.262,.018,.012,.008,M,CM,C,SZ); skor(osm(0,.40,.138,.173,.02),[(-.258,0),(-.272,0),(-.278,.010)],C,b,32,False,True); klocek(-.055,.055,.485,.507,-.285,-.276,C,SZ)
    with gr(TYL): wneka(osm(0,.80,.235,.52,.03),-.355,.012,.008,.005,C,SZ,C,kr)
@mebel
def c_pilkarzyki(): # cecha: skrzynia rozchylona ku górze na szeroko rozstawionych nogach, wałki przez łożyska
    O_=obrys(.700,.405,.05,luk=(.006,.006,.006)); kuweta(O_,[(.615,.035),(.632,.028),(.865,.006),(.885,-.004),(.915,-.004),(.925,.006),(.925,.044),(.915,.052),(.745,.056)],D)
    kuweta(odsun(O_,.052),[(.70,.0),(.757,0)],C,K['szalwia']); dodaj([(x,.757,z) for x,z in odsun(O_,.053)],[list(range(12))[::-1]],C,None,30,K['szalwia']); P,F,*q=CZ[-1]; n_=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][1]])[1]; CZ[-1]=(P,F if n_>0 else [F[0][::-1]],*q)
    klocek(-.011,.011,.755,.761,-.345,.345,C,K['biel']); toczone([(.105,.750),(.105,.7645),(.085,.7645),(.085,.750),(.105,.750)],C,K['biel'],8); [klocek(s*.50-.009,s*.50+.009,.755,.761,-.18,.18,C,K['biel']) for s in (-1,1)]; [klocek(min(s*.50,s*.65),max(s*.50,s*.65),.755,.761,z-.009,z+.009,C,K['biel']) for s in (-1,1) for z in (-.18,.18)]
    rama(.60,.325,.52,.63,a=.082,luk=.03,kop=.075)
    for s in (-1,1): # bramki: ciemna wnęka z białą ramką w krótkim boku
        with gr(lambda p,s=s:(s*(.642+p[2]),p[1],-s*p[0])): dw([(-.13,.757),(-.13,.865),(.13,.865),(.13,.757),(.105,.757),(.105,.842),(-.105,.842),(-.105,.757)],-.004,.018,C,K['biel'],.003); klocek(-.106,.106,.758,.843,-.003,.002,C,SZ)
    for i,x in enumerate((-.42,-.14,.14,.42)):
        s=-1 if i in (0,2) else 1; k=K['granat'] if s<0 else K['musztarda']; rurka([(x,.868,-s*.47),(x,.868,s*.52)],.011,M,n=6); [tok([(0,-.003),(.030,-.003),(.030,.016),(0,.016)],x,.868,-.398 if z<0 else .411,'z',C,SZ,6) for z in (-1,1)]
        toczone([(.018,.0),(.022,.01),(.026,.09),(.018,.105),(0,.105)],C,SZ,6,mac=os_(x,.868,s*.455,'z' if s<0 else 't'))
        for z in ((-.15,.15) if i in (0,3) else (-.205,0,.205)): loft([(y,[(x-a,z-b),(x-a,z+b),(x+a,z+b),(x+a,z-b)][::-1]) for y,a,b in ((.772,.030,.030),(.800,.020,.022),(.855,.022,.030),(.900,.026,.042),(.915,.016,.026))],C,k,30); toczone([(.020,.91),(.029,.93),(.022,.965),(0,.965)],C,K['krem'],6,x,z)
    kul(.05,.779,.04,.026,K['biel'],n=6)
@mebel
def c_szafa_grajaca(): # cecha: szerokie ramiona nad wciętą talią i świetlna wstęga wpuszczona w rowek dookoła okna
    H=lustro([(.395,.075),(.420,.11),(.412,.56),(.462,.72),(.462,1.02),(.385,1.27),(.215,1.435)]); kr=K['krem']; gn=K['granat']
    warstwy([(x,z+.030) for x,z in obrys(.40,.205,.04,luk=(.015,0,0))],[(0,.008),(.085,0)],L)
    skor(H,[(.262,.018),(.247,0),(-.125,0),(-.165,.022),(-.165,.046),(-.140,.052),(-.060,.056)],D,None,32,True); skor(H,[(-.060,.050),(-.138,.048),(-.172,.054),(-.180,.066),(-.180,.092),(-.172,.104),(-.138,.110),(-.060,.113)],S,None,50); skor(H,[(-.02,.106),(-.186,.110),(-.192,.118),(-.192,.140),(-.075,.150)],D,None,32); skor(H,[(-.070,.145),(-.078,.152)],C,gn,60,False,True)
    # gramofon stojący w oknie, półka z klawiszami, żebrowana maskownica
    toczone([(.205,-.002),(.205,.010),(.195,.016)],M,None,8,mac=os_(0,1.055,-.078,'z')); toczone([(.182,.014),(.182,.024),(.174,.028),(.085,.028),(.080,.024)],'c1-plyta',None,8,mac=os_(0,1.055,-.078,'z')); mal(lambda x,y:(.5+x/.39,.5+(y-1.055)/.39)); toczone([(.072,.022),(.068,.032),(0,.032)],C,K['cegla'],8,mac=os_(0,1.055,-.078,'z')); toczone([(.010,.03),(.008,.044),(0,.045)],M,None,6,mac=os_(0,1.055,-.078,'z'))
    kolnierz(.225,.93,-.078,.020,'z'); wal(.225,.93,-.082,.011,.046,'z',M,None,6,.003); pasek([(.225,.935,-.125),(.222,1.06,-.128),(.150,1.125,-.122),(.105,1.135,-.118)],.018,.014,M,None,.004); dw([(.075,1.115),(.115,1.115),(.125,1.155),(.085,1.155)],-.120,.022,C,kr,.004)
    prf([(-.345,.655),(-.358,.690),(-.340,.722),(-.215,.832),(-.18,.838),(-.12,.838),(-.12,.625),(-.21,.612)],-.375,.375,C,kr,.012)
    for s in (-1,1): bd([(-.365,.640),(-.372,.700),(-.345,.745),(-.215,.862),(-.12,.868),(-.12,.590),(-.19,.560)],s*.388,.030,D,None,.007)
    for i in range(6): x=-.305+i*.122; q=lambda t,h:(-.340+t*.125-h*.66,.722+t*.110+h*.75); prf([q(.20,-.01),q(.16,.022),q(.24,.030),q(.80,.020),q(.86,-.01)],x-.050,x+.050,C,(K['cegla'],K['niebieski'])[i%2],.004)
    klocek(-.285,.285,.215,.60,-.150,-.120,'c1-maskownica'); [prf([(-.140,.20),(-.190,.225),(-.215,.40),(-.205,.60),(-.140,.62)],x-.017,x+.017,C,kr,.004) for x in (-.24,-.144,-.048,.048,.144,.24)]; pasek([(-.29,.212,-.197),(0,.200,-.205),(.29,.212,-.197)],.035,.022,L)
    kratka(-.20,.20,.34,.62,.267,3,SZ,True)
# ================= LADY I BAR =================
def _lada(w,h,d,n,k): # cecha: żłobkowany front wygięty w łuk, blat z okapem nad nim, boki z łukowym wycięciem
    hw=w/2; warstwy([(x,z+.045) for x,z in obrys(hw-.055,d/2-.09,.03,luk=(.03,0,0))],[(0,.006),(.115,0)],L); zlob(hw-.065,.10,h-.055,-d/2+.080,-d/2+.150,n,.034,.035,C,k)
    for s in (-1,1): bd([(-d/2+.055,.10),(-d/2+.045,.22),(-d/2+.045,h-.055),(d/2-.025,h-.055),(d/2-.025,.0),(d/2-.07,0),(d/2-.10,.05),(-.02,.09)],s*(hw-.045),.050,D,None,.008)
    for y in (.105,.52): klocek(-hw+.065,hw-.065,y,y+.030,-d/2+.13,d/2-.045,D); dw([(-hw+.065,y-.012),(hw-.065,y-.012),(hw-.065,y+.036),(-hw+.065,y+.036)],d/2-.042,.018,D,None,.004)
    blat(obrys(hw,d/2,.075,luk=(.018,0,0)),h-.075,h,L)
@mebel
def c_lada():
    _lada(1.3,1.08,.58,6,K['niebieski'])
    with gr(TYL):
        skrzynia(-.58,.58,.80,1.01,-.262,.10,[(-.555,-.012,.825,.985),(.012,.555,.825,.985)],r=.006); szuflada(-.555,-.012,.825,.985,-.262); szuflada(.012,.555,.825,.985,-.262)
        for x,a,h,k in ((-.36,.15,.24,'piasek2'),(.02,.14,.19,'blekit'),(.37,.15,.24,'krem')): warstwy([(p+x,q-.08) for p,q in obrys(a,.13,.015)],[(.13,.006),(.14,0),(.13+h,0)],C,K[k]); warstwy([(p+x,q-.08) for p,q in obrys(a+.007,.137,.018)],[(.10+h,0),(.145+h,0),(.152+h,.01)],C,K[k])
def butla(x,y,z,k,t=0,h=.31): # trzy kształty butelek: smukła, z ramionami, przysadzista; etykieta i korek
    P=((( .036,0),(.040,.01),(.040,.16),(.030,.20),(.014,.25),(.014,.30)),((.040,0),(.044,.01),(.044,.17),(.038,.195),(.015,.215),(.015,.28)),((.046,0),(.052,.012),(.056,.09),(.040,.14),(.016,.17),(.017,.22)))[t]; H=P[-1][1]; q=h/.31; P=[(r,b*q) for r,b in P]
    toczone(P,C,k,7,x,z,y,kat=45); toczone([(P[-1][0]*.75,H*q-.004),(P[-1][0]*.95,H*q+.016),(0,H*q+.018)],C,K['piasek2'],6,x,z,y)
def szklanka(x,y,z,r=.036,h=.10): toczone([(r*.70,0),(r*.74,.008),(r,h),(r*.86,h),(r*.62,.022),(0,.022)],G,None,7,x,z,y,kat=40)
@mebel
def c_bar():
    _lada(1.8,1.12,.60,8,K['granat']); R=[(-.80,.215,-.270),(-.74,.215,-.325),(-.30,.215,-.348),(.30,.215,-.348),(.74,.215,-.325),(.80,.215,-.270)]; rurka(R,.020,M,None,7)
    for x in (-.52,0,.52): kolnierz(x,.215,-.252,.016,'z'); rurka([(x,.215,-.18),(x,.215,-.336)],.014,M,None,6); wal(x-.014,.215,-.344,.028,.028,'x',M,None,8,.005)
    with gr(TYL):
        for i,(k,t) in enumerate((('butelka',1),('musztarda2',2),('butelka',0))): butla(.68-i*.15,.55,-.10,K[k],t)
        for i in range(3): szklanka(-.66+i*.14,.55,-.10,.046,.12)
@mebel
def c_zaplecze_baru(): # cecha: nadstawka z łukowym nadprożem i bokami opadającymi esowato na blat, za butelkami lustro
    warstwy([(x,z+.03) for x,z in obrys(.84,.165,.02)],[(0,.006),(.095,0)],L); T=[(-.875+i*.5875,-.875+i*.5875+.575,.115,.795) for i in range(3)]; T=[(a+.012,b-.012,c,d) for a,b,c,d in T]; skrzynia(-.89,.89,.085,.825,-.165,.205,T,r=.02)
    for i,q in enumerate(T): szuflada(*q,-.165,uch=('pion','pion','pionl')[i]); a,b,c,d=q
    blat(obrys(.925,.215,.04,luk=(.014,0,0)),.815,.885,L)
    for s in (-1,1): bd([(-.135,.88),(-.140,.90),(-.075,.97),(-.050,1.10),(-.050,1.95),(-.075,2.03),(.20,2.03),(.20,.88)],s*.862,.046,D,None,.008)
    klocek(-.845,.845,.88,2.03,.175,.198,D); klocek(-.79,.79,.955,1.93,.165,.177,G); [klocek(min(s*.79,s*.842),max(s*.79,s*.842),.95,1.94,.155,.178,D) for s in (-1,1)]; klocek(-.842,.842,.90,.957,.155,.178,D)
    for y in (1.27,1.64): klocek(-.842,.842,y-.030,y,-.030,.168,D); dw([(-.842,y-.044),(.842,y-.044),(.842,y+.010),(-.842,y+.010)],-.036,.018,D,None,.005)
    dw([(-.842,2.04),(-.842,1.90),(-.74,1.925),(-.55,1.96),(-.25,1.985),(.25,1.985),(.55,1.96),(.74,1.925),(.842,1.90),(.842,2.04)],-.045,.024,D,None,.006); klocek(-.60,.60,2.005,2.03,-.02,.06,S); blat(obrys(.925,.15,.04,luk=(.012,0,0)),2.025,2.10,mac=prz(0,0,.062))
    for i,(k,t) in enumerate((('butelka',1),('bordo',0),('musztarda2',2))): butla(-.70+i*.18,1.27,.06,K[k],t,.30)
    for i,(k,t) in enumerate((('niebieski',0),('butelka',2),('musztarda2',1))): butla(-.62+i*.18,1.64,.06,K[k],t,.30)
    for i in range(3): szklanka(.20+i*.18,1.27,.05+.03*(i%2),.046,.125)
# ================= KRĘGIELNIA =================
def plan(P,y0,y1,mat=D,kolor=None,f=.01): deska(P,y1-y0,mat,kolor,f,lambda p:(p[0],(y0+y1)/2+p[2],p[1]))   # płyta o dowolnym obrysie z góry [(x,z)]
@mebel
def c_tor(): # rozbieg od strony gracza (+z), dalej tor między rynnami; powierzchnia i wymiary bez zmian
    klocek(-.55,.55,0,.12,4.897,9.3,D); mal(lambda x,z:(x/1.65,z/1.65),'c1-rozbieg','y'); T=lambda p:(p[0],p[1],p[2]-2.2); W_=lambda P,mat,kol=None,l=14.2: deska(P,l,mat,kol,0,T)
    W_([(-.55,0),(.55,0),(.55,.12),(.53,.12),(.53,.03),(.41,.03),(.41,.12),(-.41,.12),(-.41,.03),(-.53,.03),(-.53,.12),(-.55,.12)],D); mal(lambda x,z:(x/1.65,z/1.65),'c1-tor','y')
    for s in (-1,1): W_([(s*x,y) for x,y in ((.53,.0165),(.53,.117),(.50,.05),(.44,.05),(.41,.117),(.41,.0165))][::s],C,K['granat'],14.186)
    klocek(-.408,.408,.09,.1235,4.80,4.93,C,K['bordo'])
    for i in range(-1,2): x=i*.24; z=.6+abs(i)*.45; plan([(x-.07,z+.42),(x+.07,z+.42),(x,z-.10)],.09,.1235,C,K['bordo'],0)
    for i in range(-2,3): plan([(i*.18+cos(a)*.035,8.6+sin(a)*.035) for a in np.arange(6)*pi/3],.09,.1235,C,K['bordo'],0)
def kregiel(x,y,z,s=1,n=6): # jedna toczona bryła: brzuch nisko, wąska szyja z paskiem
    toczone([(a*s,b*s) for a,b in ((.028,0),(.052,.05),(.062,.125),(.052,.195),(.028,.265),(.027,.305),(.037,.345),(.027,.378),(0,.388))],C,K['biel'],n,x,z,y,kat=70); toczone([(a*s,b*s) for a,b in ((.028,.262),(.034,.268),(.033,.298),(.026,.304))],C,K['cegla'],n,x,z,y,kat=70)
@mebel
def c_maszyna_kregli(): # cecha: maska jak wielki daszek zwisa nad ustawionymi kręglami; na niej jeden duży kręgiel
    kr=K['krem']; P=[(.62,0),(.62,1.50),(.54,1.68),(.38,1.74),(-.40,1.74),(-.55,1.70),(-.63,1.58),(-.65,1.10),(-.60,.66),(-.50,.60),(-.44,.52),(-.42,.05),(-.40,0)]
    for s in (-1,1): bd(P,s*.51,.095,C,kr,.018)
    prf([(.56,.03),(.56,1.48),(.49,1.63),(.37,1.69),(-.39,1.69),(-.52,1.655),(-.56,1.60),(-.56,.70),(-.44,.655),(.34,.655),(.34,.03)],-.468,.468,C,K['cegla'],0)
    skor(osm(0,1.155,.468,.455,.06),[(-.55,0),(-.592,.0),(-.606,.012),(-.606,.045),(-.575,.060)],C,K['cegla']); skor(osm(0,1.155,.468,.455,.06),[(-.571,.055),(-.578,.062)],C,K['granat'],60,False,True)
    dw([(.17+cos(a)*.165,.95+sin(a)*.165) for a in np.arange(8)*pi/4+pi/8],-.587,.026,C,K['musztarda'],.008)
    with gr(rz(-.08,1.15,.14)):
        with gr(prz(-.08,0,0)): dw(lustro([(a*2.05-0,.765+b*1.98) for a,b in ((.028,0),(.052,.05),(.062,.125),(.052,.195),(.028,.265),(.027,.305),(.037,.345),(.022,.385))]),-.600,.035,C,K['biel'],.012); dw([(-.058,1.29),(.058,1.29),(.055,1.355),(-.055,1.355)],-.617,.012,C,K['cegla'],.003)
    for r in range(4):
        for i in range(r+1): kregiel((i-r/2)*.235,0,-.34+r*.19,.95,6)
    with gr(TYL):
        skrzynia(-.465,.465,.10,1.46,-.600,-.50,[(-.43,-.006,.14,1.42),(.006,.43,.14,1.42)],C,kr,r=.006); szuflada(-.43,-.006,.14,1.42,-.600,C,K['niebieski'],'pion',K['bordo']); szuflada(.006,.43,.14,1.42,-.600,C,K['niebieski'],'pionl',K['bordo'])
@mebel
def c_podajnik_kul(): # cecha: osłona jak muszla ślimaka, z ciemnej paszczy wytacza kule na długą tacę
    gn=K['granat']; warstwy([(x,z+.02) for x,z in obrys(.17,.50,.07)],[(0,.008),(.07,0)],L); loft([(y,[(x*a,z*b+.02) for x,z in obrys(1,1,.32)]) for y,a,b in ((.065,.150,.47),(.20,.125,.43),(.34,.165,.50),(.43,.235,.585))],D,None,34)
    kuweta([(x,z+.02) for x,z in obrys(.28,.63,.12,luk=(.0,.02,.0))],[(.41,.05),(.425,.030),(.555,0),(.580,.004),(.584,.016),(.580,.040),(.475,.062)],C,K['krem'],34); warstwy([(x,z+.02) for x,z in obrys(.225,.575,.09)],[(.455,0),(.482,0)],C,gn)
    H=[(-.625,.50),(-.645,.62),(-.60,.73),(-.47,.79),(-.31,.775),(-.20,.705),(-.165,.60),(-.165,.50)]; prf(H,-.265,.265,C,K['cegla'],.045); 
    with gr(TYL): skor(osm(0,.605,.215,.125,.07),[(.10,0),(.172,.0),(.186,.012),(.186,.034),(.168,.040)][1:],C,K['cegla']) if 0 else None
    with gr(lambda v:(v[0],v[1],v[2])): prf([(-.20,.50),(-.20,.665),(-.158,.63),(-.158,.50)],-.17,.17,C,SZ,.0)
    for z,k in ((-.03,'granat'),(.21,'musztarda'),(.45,'niebieski')): kul(0,.590,z,.115,K[k],n=8)
@mebel
def c_regal_kul(): # cecha: boki w kształcie esa, każdy rząd kul leży na dwóch drążkach
    P=[(.25,0),(.25,.96),(.21,1.0),(.10,1.0),(.05,.95),(.035,.78),(-.02,.66),(-.17,.575),(-.215,.50),(-.215,.30),(-.245,.22),(-.245,.13),(-.20,.055),(-.20,0),(-.10,0),(-.06,.045),(.10,.045),(.14,0)]
    for s in (-1,1): bd(P,s*.715,.066,D,None,.012)
    dw([(-.69,.06),(.69,.06),(.69,.94),(.45,.97),(-.45,.97),(-.69,.94)],.215,.03,D,None,.006); B=['granat','musztarda','cegla','niebieski']
    for j,(y,z) in enumerate(((.17,-.095),(.60,.055))):
        for q,h in ((-.075,0),(.075,.02)): rurka([(-.69,y+h,z+q),(.69,y+h,z+q)],.024,L,None,6,False)
        for i in range(5): kul(-.53+i*.265,y+.115,z-.006,.120,K[B[(i*(1+j)+j)%4]])
def but(x,y,z,k): # but do kręgli z profilu: wysoka pięta, niski nosek, jasna podeszwa
    prf([(-.135,y),(-.140,y+.012),(-.130,y+.026),(.125,y+.026),(.130,y)],x-.046,x+.046,C,K['krem'],.004); prf([(-.128,y+.022),(-.122,y+.055),(-.085,y+.070),(-.02,y+.105),(.03,y+.130),(.115,y+.125),(.120,y+.022)],x-.041,x+.041,C,k,.014)
@mebel
def c_regal_butow(): # cecha: jedna gruba rama z przegródkami, pochyłe półki
    X=(-.60,-.2067,.2067,.60); Y=(.135,.515,.895,1.275,1.655); warstwy([(x,z+.02) for x,z in obrys(.60,.155,.03)],[(0,.006),(.10,0)],L)
    for i,x in enumerate(X): g=.05 if i in (0,3) else .032; bd([(-.175,.10),(-.180,.16),(-.180,1.60),(-.165,1.66),(.185,1.66),(.185,.10)],x+(.012 if i==0 else -.012 if i==3 else 0),g,D,None,.006)
    klocek(-.58,.58,.10,1.65,.155,.182,D)
    for y in Y[:4]:
        for i in range(3): prf([(-.172,y-.05),(-.172,y-.008),(.16,y+.055),(.16,y+.02),(-.12,y-.05)],X[i]+.012,X[i+1]-.012,D,None,.003)
    blat(obrys(.655,.195,.04,luk=(.012,0,0)),1.63,1.70)
    for j,y in enumerate(Y[:4]):
        for i in range(3):
            if (i,j) in ((1,1),(2,3),(0,2)): continue
            x=(X[i]+X[i+1])/2
            with gr(rx(y-.008,-.172,0)):
                with gr(lambda v,y=y:(v[0],v[1]+(v[2]+.172)*.19,v[2])): [but(x+s*.072,y-.013,-.02,K[('cegla','niebieski','musztarda')[(i+j)%3]]) for s in (-1,1)]
@mebel
def c_stol_punktow(): # cecha: pochyły pulpit na rozkraczonym stelażu, lampka na zgiętym ramieniu
    rama(.36,.19,.56,.68,.062,.028,.02,kop=.055)
    for s in (-1,1): bd([(-.19,.66),(-.20,.705),(.20,.80),(.19,.66)],s*.325,.030,D,None,.004)
    with gr(rx(.745,0,-.232)):
        blat(obrys(.45,.245,.05,luk=(.012,0,0)),.735,.80); klocek(-.35,.06,.797,.806,-.19,.17,C,K['biel']); mal(lambda x,z:(.625-(x+.145)*.6,.125+(z+.01)*.6),'c1-obrazki','y'); prf([(-.235,.79),(-.235,.822),(-.215,.822),(-.205,.79)],-.38,.38,L,None,.004)
    dw([(-.32,.66),(.32,.66),(.32,.80),(-.32,.80)],.160,.026,D,None,.004)
    wal(.31,.80,.13,.068,.045,'y',C,K['granat'],8,.012); rurka([(.31,.83,.13),(.31,.90,.165),(.295,.925,.13),(.25,.925,.055)],.012,M,None,6)
    with gr(rx(.90,.05,.30)): toczone([(0,.850),(.068,.850),(.078,.858),(.042,.922),(.024,.934),(0,.934)],C,K['granat'],8,.240,.045,kat=40); toczone([(0,.836),(.034,.840),(.042,.856),(0,.860)],S,None,8,.240,.045)
@mebel
def c_ping_pong(): # cecha: dwie połówki, każda na własnym koźle z wygiętą belką
    for s in (-1,1):
        blat([(s*.683+x,z) for x,z in obrys(.681,.762,.03)],.69,.76,C,K['biel']); [klocek(min(s*.022,s*1.335),max(s*.022,s*1.335),.755,.763,min(q*.013,q*.725),max(q*.013,q*.725),C,K['niebieski']) for q in (-1,1)]
        with gr(prz(s*.69,0,0)): rama(.47,.60,.58,.70,.075,.032,.04,kop=.07)
    dw([(-.72,.775),(.72,.775),(.72,.885),(-.72,.885)],0,.008,C,K['szary2'],0) if 0 else None
    klocek(-.007,.007,.735,.875,-.78,.78,C,K['szary2']); klocek(-.014,.014,.868,.905,-.79,.79,C,K['biel']); [prf([(s*.80,.665),(s*.80,.915),(s*.775,.925),(s*.755,.915),(s*.755,.665)][::s],-.022,.022,M,None,.004) for s in (-1,1)]
    R=[(cos(a)*.088,.045+sin(a)*.095) for a in np.linspace(-1.05,pi+1.05,7)]+[(-.017,-.075),(-.021,-.165),(.021,-.165),(.017,-.075)]
    for x,z,a in ((.85,.28,35),(-.75,-.28,215)):
        with gr(obrot_y(a,x,.757,z)): deska(R,.020,D,None,.004,lambda p:(p[0],.012+p[2],p[1])); deska([(x_*.95,y_) for x_,y_ in R[:7]]+[],.012,C,K['cegla'],.003,lambda p:(p[0],.026+p[2],p[1]))
    kul(.62,.788,-.18,.032,K['musztarda'])
# ================= PARKIET I SCENA (wymiary co do milimetra) =================
def parkiet(w,n):
    h=.02; g=.12; a=w/2-g; s=2*a/n; m=n+1; V=[(-a+i*s,h,-a+j*s) for i in range(m) for j in range(m)]; F=[];U=[]; I=lambda i,j:i*m+j
    for i in range(n):
        for j in range(n): f=[I(i,j),I(i,j+1),I(i+1,j+1),I(i+1,j)]; F.append(f); B_=(i//2*5+j//2*3+(i//2)*(j//2))%4; U.append([(lambda a,b:(a if B_&1 else -a,b if B_&2 else -b))((V[v][0]+a)/(2*s),(V[v][2]+a)/(2*s)) for v in f])   # wzór co dwa pola, na przemian odbity, żeby się nie powtarzał
    B=[I(i,0) for i in range(n)]+[I(n,j) for j in range(n)]+[I(i,n) for i in range(n,0,-1)]+[I(0,j) for j in range(n,0,-1)]; o=len(V); V+=[(V[v][0],0,V[v][2]) for v in B]; q=len(B)
    for k in range(q): F.append([B[k],B[(k+1)%q],o+(k+1)%q,o+k]); U.append([(V[v][0]/2/s,V[v][2]/2/s-V[v][1]/2/s) if abs(V[B[k]][2]-V[B[(k+1)%q]][2])<1e-6 else (V[v][0]/2/s-V[v][1]/2/s,V[v][2]/2/s) for v in F[-1]])
    F.append([o+k for k in range(q)]); U.append([(V[v][0]/2/s,V[v][2]/2/s) for v in F[-1]]); dodaj(V,F,'c1-klepki',U,20); klocek(-w/2+.03,w/2-.03,.005,.014,-w/2+.03,w/2-.03,L)
    for s_ in (-1,1): prf([(s_*a,0),(s_*a,h),(s_*(w/2-.02),h),(s_*w/2,.004),(s_*w/2,0)][::s_],-a,a,L,None,0); bd([(-w/2,0),(-w/2,.004),(-w/2+.02,h),(w/2-.02,h),(w/2,.004),(w/2,0)],s_*(w/2-g/2),g,L,None,0)
@mebel
def c_parkiet(): parkiet(5,8)
@mebel
def c_parkiet_duzy(): parkiet(7.6,12)
def _podium(w,d,h): # wypukłe pola tapicerki pod drewnianym noskiem, cofnięty cokół
    klocek(-w/2+.08,w/2-.08,0,.07,-d/2+.12,d/2-.05,C,K['czern']); zlob(w/2-.03,.05,h-.055,-d/2+.045,d/2-.02,round(w/.42),.035,0,C,K['bordo'])
    klocek(-w/2,w/2,h-.07,h,-d/2+.12,d/2,D); mal(lambda x,z:(z/1.65,x/1.65),'c1-rozbieg','y'); prf([(-d/2+.03,h-.07),(-d/2,h-.045),(-d/2,h-.012),(-d/2+.012,h),(-d/2+.12,h),(-d/2+.12,h-.07)],-w/2,w/2,L,None,0)
@mebel
def c_estrada(): _podium(4.4,2.4,.35)
@mebel
def c_scena(): _podium(7.8,3.2,.4)
# ================= INSTRUMENTY =================
def klawisze(x0,x1,y,z0,z1,okt=2): # białe z rowkami, czarne grupami po dwa i trzy
    n=7*okt; w=(x1-x0)/n; prf([(z0,y),(z0,y+.022),(z0+.008,y+.03),(z1,y+.03),(z1,y)],x0,x1,C,K['biel'],0)
    for i in range(n-1):
        x=x0+(i+1)*w
        if i%7 in (0,1,3,4,5): prf([(z0+(z1-z0)*.40,y+.02),(z0+(z1-z0)*.46,y+.054),(z1,y+.054),(z1,y+.02)],x-w*.28,x+w*.28,C,K['czern'],0)
        klocek(x-.003,x+.003,y+.02,y+.0335,z0+.009,z1-.01,C,SZ)
def nuty(y,z,a,w=.20,h=.26): # rozłożony zeszyt: dwie strony wygięte ku grzbietowi
    with gr(rx(y,z,a)): pasek([(-w,y+h/2,z-.020),(-w*.5,y+h/2,z-.028),(0,y+h/2,z-.008),(w*.5,y+h/2,z-.028),(w,y+h/2,z-.020)],h,.012,'c1-obrazki',None,.003,30); mal(lambda a,b:(.375-a/w*.12,.125+(b-y-h/2)/w*.12))
@mebel
def c_pianino(): # cecha: bok wycięty z jednej deski, esowato przechodzi z nogi w poręcz klawiatury
    B=[(.29,0),(.29,1.17),(.02,1.17),(-.035,1.06),(-.030,.90),(-.075,.82),(-.20,.775),(-.295,.745),(-.315,.69),(-.300,.575),(-.290,.045),(-.300,0),(-.215,0),(-.215,.40),(-.175,.50),(-.075,.525),(-.030,.46),(-.030,.08),(-.05,0)]
    for s in (-1,1): bd(B,s*.695,.068,D,None,.012)
    klocek(-.665,.665,.02,1.165,.255,.283,D); klocek(-.665,.665,0,.075,.0,.05,L); wneka(osm(0,.32,.662,.245,.02),-.005,.075,.022,.012,D,None,L,None); prf([(-.28,.545),(-.295,.585),(-.295,.645),(-.28,.66),(.02,.66),(.02,.545)],-.665,.665,D,None,.006)
    klawisze(-.60,.60,.655,-.268,-.085); [klocek(min(s*.60,s*.664),max(s*.60,s*.664),.655,.70,-.268,-.085,D) for s in (-1,1)]; prf([(-.105,.655),(-.108,.735),(-.085,.775),(-.03,.80),(.02,.80),(.02,.655)],-.664,.664,D,None,.008)
    with gr(rx(.80,-.02,.10)): wneka(osm(0,.985,.66,.185,.02),-.022,.070,.022,.012,D,None,D,None); prf([(-.075,.845),(-.085,.875),(-.075,.882),(-.01,.868),(-.01,.835)],-.34,.34,D,None,.005); nuty(.878,-.042,.06,.19,.225)
    with gr(prz(0,0,.135)): blat(obrys(.745,.180,.03,luk=(.010,0,0)),1.155,1.22)
    for x in (-.07,.07): prf([(-.115,.065),(-.13,.08),(-.115,.098),(-.05,.085),(.0,.085),(.0,.065)],x-.026,x+.026,M,None,.005)
    [klocek(x-.045,x+.045,.0,1.12,.278,.318,D) for x in (-.62,0,.62)]
@mebel
def c_fortepian(): # cecha: skrzydło; prosta krawędź basowa po lewej, wcięta w talii po prawej, klapa uniesiona jak żagiel
    k=K['czern']; P=[(-.735,-.62),(.735,-.62),(.735,-.02),(.70,.10),(.56,.19),(.30,.27),(.10,.42),(-.02,.62),(-.14,.80),(-.32,.925),(-.55,.945),(-.70,.86),(-.735,.72)]; P=ccw([(x,z) for x,z in P])[::-1]
    A=np.array(P); a_=sum(A[i][0]*A[(i+1)%len(A)][1]-A[(i+1)%len(A)][0]*A[i][1] for i in range(len(A))); P=P if a_>0 else P[::-1]
    kuweta(P,[(.565,.05),(.585,.028),(.610,.018),(.872,0),(.882,.005),(.882,.030),(.815,.036)],C,k,30); loft([(.812,odsun(P,.032)),(.822,odsun(P,.036))],D,None,60,None,False,True)
    for i in range(5): x=-.56+i*.22; z1=(.74,.74,.52,.26,.10)[i]; prf([(-.36,.82),(-.36,.836),(z1,.836),(z1,.82)],x-.009,x+.009,M,None,0)
    prf([(-.30,.815),(-.30,.86),(-.36,.86),(-.36,.815)],-.66,.66,C,K['cegla'],.004)
    for s in (-1,1): bd([(-.55,.57),(-.90,.57),(-.945,.60),(-.950,.70),(-.925,.755),(-.84,.785),(-.74,.80),(-.68,.868),(-.62,.890),(-.55,.890)],s*.705,.070,C,k,.012)
    prf([(-.60,.565),(-.915,.565),(-.930,.60),(-.925,.665),(-.91,.68),(-.60,.68)],-.668,.668,C,k,.006); klawisze(-.60,.60,.672,-.905,-.735); [klocek(min(s*.60,s*.667),max(s*.60,s*.667),.672,.712,-.905,-.735,C,k) for s in (-1,1)]; prf([(-.755,.675),(-.755,.75),(-.735,.80),(-.68,.872),(-.60,.875),(-.60,.675)],-.667,.667,C,k,.006)
    with gr(rx(.875,-.61,.24)): dw([(-.33,.875),(.33,.875),(.36,.93),(.30,1.04),(-.30,1.04),(-.36,.93)],-.595,.020,C,k,.005); prf([(-.66,.875),(-.66,.900),(-.645,.900),(-.64,.890),(-.59,.890),(-.59,.862)],-.33,.33,C,k,.003); nuty(.892,-.598,0,.19,.21)
    with gr(rz(-.735,.89,.140)): Q=[(x,max(z,-.47)) for x,z in P]; warstwy(ccw(Q)if 0 else Q,[(.876,.014),(.884,.0),(.910,.0),(.917,.008)],C,k,30)
    rurka([(.55,.835,.05),(.50,1.055,.03)],.014,D,None,6); rurka([(.55,.80,.05),(.55,.845,.05)],.024,C,k,6)
    for x,z in ((-.60,-.50),(.60,-.50),(-.40,.70)):
        with gr(prz(x,0,z)): loft([(y,[(u*a,w*a) for u,w in obrys(1,1,.35)]) for y,a in ((.065,.036),(.30,.050),(.47,.074),(.50,.082),(.60,.082))],C,k,30); wal(0,0,0,.040,.068,'y',M,None,8,.010)
    dw([(-.11,.15),(.11,.15),(.075,.60),(-.075,.60)],-.55,.030,C,k,.006); prf([(-.62,.105),(-.62,.165),(-.52,.165),(-.52,.105)],-.14,.14,C,k,.008); [prf([(-.735,.105),(-.75,.120),(-.735,.138),(-.67,.128),(-.61,.135),(-.61,.112)],x-.024,x+.024,M,None,.004) for x in (-.06,.06)]
@mebel
def c_taboret(): rama(.195,.135,.285,.365,.055,.026,.022,kop=.05); siedzisko(obrys(.235,.170,.06),.362,.455,puch=.035)
@mebel
def c_pulpit(): # cecha: szeroka płyta o ściętych rogach pochylona na cienkim trójnogu
    cz=K['czern']
    for i in range(3): a=i*2.094+pi/2; rurka([(cos(a)*.02,.36,sin(a)*.02),(cos(a)*.13,.24,sin(a)*.115),(cos(a)*.235,.012,sin(a)*.205)],[.018,.018,.016],M,CM,6); wal(cos(a)*.232,0,sin(a)*.203,.026,.026,'y',C,cz,6,.005)
    rurka([(0,.25,0),(0,.98,.0)],.017,M,CM,6); tok([(.017,.30),(.034,.31),(.034,.39),(.017,.40)],0,0,0,'y',C,cz); tok([(.017,.86),(.030,.87),(.030,.95),(.017,.96)],0,0,0,'y',C,cz)
    with gr(rx(.95,0,.42)): dw([(-.20,.90),(.20,.90),(.252,.95),(.252,1.10),(.19,1.215),(-.19,1.215),(-.252,1.10),(-.252,.95)],.0,.020,C,cz,.006); prf([(-.075,.905),(-.080,.945),(-.066,.945),(-.060,.925),(.0,.925),(.0,.895),(-.06,.895)],-.235,.235,C,cz,.004); nuty(.926,-.012,.02,.195,.235)
@mebel
def c_mikrofon(): # cecha: ciężka ścięta stopa, cienki drążek i pękata kratka na skos
    toczone([(.205,0),(.215,.012),(.205,.035),(.085,.062),(.030,.080),(.022,.11),(0,.11)],C,K['czern'],8,kat=35); rurka([(0,.09,0),(0,.92,0)],.017,M,None,8); toczone([(.017,.86),(.030,.87),(.030,.945),(.012,.965)],C,K['czern'],8); rurka([(0,.95,0),(0,1.39,0)],.012,M,None,6)
    with gr(rx(1.39,0,-.95)): toczone([(0,1.33),(.028,1.33),(.034,1.36),(.026,1.38)],C,K['czern'],8); toczone([(.022,1.34),(.026,1.36),(.040,1.475),(.048,1.480),(.048,1.500),(.040,1.503)],C,K['granat'],8,kat=35); toczone([(.044,1.498),(.070,1.525),(.075,1.565),(.060,1.605),(.028,1.622),(0,1.624)],'c1-siatka',None,8,kat=60)
def beben(x,y,z,r,h,k,mac=None,dol=True): # beczułkowaty korpus, obręcze zawijają się nad naciąg
    T=(lambda p:mac((x+p[0],y+p[1],z+p[2]))) if mac else prz(x,y,z); toczone([(r,.02),(r*1.03,h*.5),(r,h-.02)],C,k,8,mac=T,kat=50)
    for a,s in ((h,1),(0,-1)): toczone([(r-.002,a-s*.034),(r+.016,a-s*.032),(r+.016,a+s*.006),(r-.004,a+s*.008),(r-.012,a-s*.006),(0,a-s*.003)] if 0 else [(r-.002,a-s*.034),(r+.016,a-s*.032),(r+.016,a+s*.006),(r-.006,a+s*.008),(r-.012,a-s*.008)][::s],M,None,8,mac=T,kat=35); toczone([(r-.008,a-s*.012),(r-.012,a-s*.004),(0,a-s*.003)][::s],C,K['krem'],8,mac=T)
def talerz(x,z,h,r,a,ax=0): # talerz na trójnogu, lekko pochylony ku grającemu
    for i in range(3): b=i*2.094+.5; rurka([(x+cos(b)*.018,.26,z+sin(b)*.018),(x+cos(b)*.16,.012,z+sin(b)*.16)],.014,M,CM,5)
    rurka([(x,.10,z),(x,h+.075,z)],.014,M,CM,6); tok([(.014,.22),(.028,.23),(.028,.29),(.014,.30)],x,0,z,'y',M,CM)
    with gr(rx(h,z,a)): toczone([(r-.004,h-.012),(r,h-.006),(r*.34,h+.030),(r*.24,h+.052),(.02,h+.058),(.02,h+.075),(0,h+.076)],C,K['musztarda'],8,x,z,kat=40)
@mebel
def c_perkusja(): # cecha: wielki bęben basowy z jasnym naciągiem, reszta zawieszona nad nim jak wachlarz
    k=K['cegla']; bb=lambda p:(p[0],.315+p[2],-.06-p[1]); beben(0,0,0,.285,.38,k,lambda p:bb((p[0],p[1]-.17,p[2]))); toczone([(0,-.012),(.115,-.012),(.115,0),(.110,.006),(0,.006)],C,K['granat'],8,mac=lambda p:bb((p[0],p[1]+.209,p[2])))
    for s in (-1,1): rurka([(s*.20,.20,-.20),(s*.33,.018,-.30)],.016,M,None,6); beben(s*.185,.70,-.06,.150,.165,k,rx(.72,-.06,.30)); rurka([(s*.03,.575,-.02),(s*.04,.72,-.02),(s*.10,.77,-.02)],.017,M,None,6)
    tok([(.0,.585),(.05,.585),(.05,.622),(0,.624)][1:3]+[(0,.622)],0,0,-.02,'y',M,CM)
    beben(.46,.17,.20,.195,.33,k); beben(-.44,.52,.22,.165,.12,K['krem'])
    for i in range(3):
        b=i*2.094+.5; rurka([(.46+cos(b)*.200,.36,.20+sin(b)*.200),(.46+cos(b)*.200,.012,.20+sin(b)*.200)],.013,M,None,5); rurka([(-.44+cos(b)*.13,.53,.22+sin(b)*.13),(-.44,.36,.22),(-.44-cos(b)*0+cos(b)*.17,.012,.22+sin(b)*.17)],.013,M,CM,5)
    talerz(-.50,-.27,1.02,.225,-.26); talerz(.50,-.27,1.06,.235,-.26)
    toczone([(.135,0),(.145,.012),(.13,.035),(.03,.06),(.026,.42)],M,CM,8,0,.47); toczone([(.10,.40),(.155,.42),(.165,.45),(.160,.495),(.10,.525),(0,.53)],C,K['granat'],8,0,.47,kat=60)
# ================= PROJEKTORNIA, RADIOWĘZEŁ =================
@mebel
def c_projektor(): # cecha: dwie wielkie szpule na ramieniu w kształcie litery V
    kr=K['krem']; ce=K['cegla']
    for s in (-1,1): prf([(-.40,0),(-.40,.045),(-.10,.125),(.10,.125),(.44,.045),(.44,0),(.34,0),(.28,.03),(-.26,.03),(-.31,0)],s*.20-.045,s*.20+.045,C,K['czern'],.010)
    loft([(y,[(x*a,z*b+c) for x,z in obrys(1,1,.22)]) for y,a,b,c in ((.06,.215,.27,.02),(.12,.190,.24,.02),(.42,.125,.155,.03),(.60,.130,.175,.02),(.685,.190,.30,.02))],C,ce,34); warstwy([(x,z+.03) for x,z in obrys(.215,.40,.05)],[(.675,.02),(.695,0),(.725,0),(.735,.008)],M,CM)
    prf([(-.31,.73),(-.355,.80),(-.355,1.00),(-.27,1.11),(.13,1.13),(.21,1.10),(.24,.98),(.24,.73)],-.165,.165,C,kr,.035); prf([(.20,.73),(.20,1.04),(.25,1.09),(.40,1.05),(.47,.96),(.47,.73)],-.135,.135,C,ce,.030); kratka(-.09,.09,.79,.94,.47,2,SZ,True)
    tok([(.105,-.01),(.105,.03),(.085,.045),(.070,.05),(.070,.12),(.092,.135),(.092,.200),(.078,.210),(.066,.205),(.060,.175)],0,.905,-.35,'z',C,K['czern'],8,35); tok([(.062,.16),(.062,.178),(0,.185)],0,.905,-.35,'z',G)
    V=[(-.05,1.09),(-.10,1.18),(-.345,1.385),(-.355,1.455),(-.29,1.475),(.0,1.235),(.055,1.235),(.335,1.475),(.40,1.455),(.39,1.385),(.17,1.18),(.13,1.09)]; bd(V,0,.055,C,ce,.012)
    for z in (-.30,.345): szpula(.023,1.425,z,.250,'x',None,K['granat'],.060)
    with gr(lambda v:(.165+(-.0-v[2]),v[1],v[0]-.05)): wneka(osm(0,.92,.155,.135,.03),0,.014,.010,.004,C,K['czern'],C,kr); pokretlo(.075,.92,-.002,.045,ce)
@mebel
def c_stol_przewijania(): # cecha: dwie stojące szpule na łukowych słupkach, między nimi mała przeglądarka z daszkiem
    rama(.68,.245,.56,.70,.075,.032,.035,kop=.06); blat(obrys(.75,.295,.09,luk=(.02,.0,.0)),.69,.765); kr=K['krem']
    klocek(-.675,.675,.235,.265,-.235,.235,D); [wal(x,.261+i*.056,0,.155,.060,'y',M if i%2 else C,None if i%2 else K['musztarda'],8,.012) for x,n in ((-.33,2),(.33,1)) for i in range(n)]
    for s in (-1,1):
        bd([(-.09,.76),(-.085,.80),(-.02,.86),(-.005,1.05),(.02,1.115),(.07,1.115),(.09,1.05),(.095,.86),(.15,.80),(.155,.76)],s*.46,.07,C,K['cegla'],.012); szpula(s*.46,1.065,-.005,.225,'z',None,K['granat'],.045)
    prf([(-.115,.76),(-.125,.79),(-.085,.96),(-.125,.995),(-.12,1.02),(.02,1.05),(.11,1.01),(.15,.76)],-.155,.155,C,kr,.018); 
    with gr(rx(.875,-.105,.23)): wneka(osm(0,.882,.118,.060,.02),-.108,.012,.010,.005,C,K['czern'],S)
    prf([(-.24,.76),(-.235,.785),(-.17,.795),(-.15,.76)],-.12,.12,M,None,.004)
def _rama_ap(w,h,otw,k): # szafa aparatury: jedna rama z otworami, ścięty daszek, cofnięty cokół
    hw=w/2; warstwy([(x,z+.02) for x,z in obrys(hw-.03,.185,.03)],[(0,.006),(.085,0)],C,K['czern']); skrzynia(-hw,hw,.08,h-.085,-.205,.225,otw,C,k,r=.02); warstwy([(x,z+.01) for x,z in obrys(hw+.008,.228,.035,luk=(.008,0,0))],[(h-.09,.012),(h-.075,0),(h-.04,0),(h,.045)],C,k,30)
@mebel
def c_wzmacniacz(): # cecha: jedno wielkie oko miernika nad dwoma mniejszymi
    T=[(-.255,.255,1.09,1.58),(-.255,.255,.60,1.065),(-.255,.255,.13,.575)]; _rama_ap(.6,1.7,T,K['granat']); [szuflada(*t,-.205,C,K[k],None) for t,k in zip(T,('krem','krem','szary3'))]
    zegarek(0,1.375,-.218,.165,.7); [pokretlo(x,1.155,-.216,.036,K['czern'],a=a) for x,a in ((-.17,.6),(.17,-.8))]
    [zegarek(x,.90,-.218,.100,a) for x,a in ((-.118,.5),(.118,-.6))]; [pokretlo(x,.69,-.216,.045,K[k],a=a) for x,k,a in ((-.15,'cegla',.3),(0,'czern',-.5),(.15,'czern',.9))]
    kratka(-.20,.20,.19,.515,-.216,5); kratka(-.18,.18,.60,1.20,.228,5,SZ,True)
@mebel
def c_magnetofony(): # cecha: dwa magnetofony, każdy z parą szpul jak oczy i pochyłą głowicą
    T=[t for x in (-.29,.29) for t in ((x-.262,x+.262,.80,1.63),(x-.262,x+.262,.13,.775))]; _rama_ap(1.2,1.75,T,K['granat']); [szuflada(*t,-.205,C,K['krem' if i%2==0 else 'szary3'],None) for i,t in enumerate(T)]
    for i,x in enumerate((-.29,.29)):
        [szpula(x+q*.127,1.47,-.214,.120,'z',None,K['czern'],.045) for q in (-1,1)]; prf([(-.21,1.165),(-.262,1.185),(-.285,1.225),(-.255,1.300),(-.21,1.315)],x-.095,x+.095,C,K['czern'],.012)
        zegarek(x-.135,1.03,-.218,.098,(.5,-.4)[i]); pokretlo(x+.10,1.03,-.216,.062,K['czern'],a=.5); [prf([(-.21,.85),(-.255,.855),(-.262,.885),(-.21,.915)],x-.19+j*.13,x-.075+j*.13,C,K[('niebieski','niebieski','cegla')[j]],.006) for j in range(3)]
        kratka(x-.20,x+.20,.20,.70,-.216,4)
    kratka(-.38,.38,.50,1.25,.228,5,SZ,True)
def _konsola(k): # cecha: bok pulpitu jak dziób łódki, wycięty z jednej deski; operator siedzi od +z
    P=[(-.31,0),(-.32,.05),(-.405,.84),(-.40,.98),(-.325,1.085),(-.265,1.09),(-.075,.905),(.355,.805),(.415,.765),(.415,.705),(.355,.665),(.17,.595),(.09,.46),(.065,.22),(.10,.07),(.165,.03),(.165,0)]
    for s in (-1,1): bd(P,s*.865,.070,D,None,.012)
    prf([(-.285,.09),(-.365,.86),(-.355,.97),(-.27,1.035),(-.085,.865),(.36,.755),(.36,.69),(.14,.57),(.045,.42),(.02,.09)],-.835,.835,C,k,0); klocek(-.80,.80,0,.10,-.25,.0,C,K['czern']); prf([(.34,.665),(.34,.768),(.385,.768),(.412,.745),(.412,.705),(.385,.668)],-.835,.835,L,None,.006)
    return (lambda v:(v[0],.755+(.36-v[2])*.2472+v[1],v[2])),(lambda v:(-v[0],.865+v[2]*.68+v[1]*.733,-.085-v[2]*.733+v[1]*.68)) # f: pole płaskie, g: skośne czoło
def suwak(x,z0,z1,q,k,w=.030): klocek(x-.010,x+.010,-.01,.003,z0,z1,C,SZ); loft([(y,[(x+u*a,q+v*b) for u,v in obrys(1,1,.2)]) for y,a,b in ((.0,w*.6,.016),(.018,w,.036),(.045,w*.72,.018),(.060,w*.86,.026))],C,k,30)
def _plecy_konsoli():
    with gr(lambda v:(v[0],v[1],v[2]-.1039*(v[1]-.09))): kratka(-.50,.50,.32,.72,-.285,4)
def gramofon(x,z,r,k): # talerz w obręczy, płyta z etykietą, ramię na kołnierzu
    toczone([(r*1.12,-.01),(r*1.12,.012),(r*1.06,.018)],M,CM,8,x,z); toczone([(r,.014),(r,.028),(r*.96,.033),(r*.40,.033),(r*.36,.028)],'c1-plyta',None,8,x,z); mal(lambda a,b:(.5+(a-x)/r/2.12,.5+(b-z)/r/2.12),None,'y'); toczone([(r*.34,.026),(r*.30,.036),(0,.036)],C,k,8,x,z)
@mebel
def c_konsola():
    f,g=_konsola(K['krem']); _plecy_konsoli()
    with gr(f):
        for i in range(4): suwak(-.21+i*.14,.01,.29,(.08,.18,.11,.22)[i],K[('granat','granat','cegla','granat')[i]])
        for s in (-1,1): gramofon(s*.55,.13,.145,K['cegla']); tok([(.036,-.004),(.036,.03),(.024,.045),(0,.046)],s*.77,0,.02,'y',C,K['czern']); pasek([(s*.77,.044,-.01),(s*.77,.044,.10),(s*.735,.042,.17),(s*.68,.040,.19)],.014,.020,M,None,.003)
    with gr(g): [zegarek_g(x,.125,.098,a) for x,a in ((-.16,.5),(.16,-.5))]
    kolnierz(.74,1.005,-.235,.018,'y',C,K['czern']); rurka([(.74,.97,-.235),(.74,1.09,-.225),(.73,1.13,-.17),(.72,1.12,-.10)],.013,M,CM,6); 
    with gr(rx(1.115,-.09,0)): tok([(.022,.0),(.036,.015),(.040,.055),(.026,.080),(0,.085)],.718,1.112,-.045,'t' if 0 else 'z',C,K['czern'],8,60)
def zegarek_g(x,z,r,a): # miernik leżący na skośnym polu (y w górę od pola)
    with gr(lambda v:(v[0],-v[2],v[1])): zegarek(x,z,0,r,a)
@mebel
def c_konsola_swiatel():
    f,g=_konsola(K['krem']); _plecy_konsoli()
    with gr(f):
        for i in range(6): suwak(-.70+i*.175,.0,.29,(.06,.20,.12,.23,.09,.17)[i],K[('musztarda','niebieski')[i%2]],.040)
        warstwy([(x+.57,z+.145) for x,z in obrys(.17,.155,.05)],[(-.01,0),(.016,0),(.024,.008)],C,K['granat'])
        with gr(prz(0,.024,0)): suwak(.57,.02,.27,.10,K['cegla'],.07)
    with gr(g):
        for i in range(6): x=-.625+i*.25; O_=[(x+u,.125+v) for u,v in obrys(.092,.078,.025)]; warstwy(O_,[(-.01,0),(.010,0),(.014,.004)],C,K['czern']); warstwy(O_,[(.01,.010),(.034,.012),(.042,.022)],(C,S)[i in (1,4)],K[('cegla','musztarda','niebieski')[i%3]])
@mebel
def c_stanowisko_odsluchu(): # cecha: boki jak skrzydła fotela uszatego, wyściełane plecy, słuchawki na kołku
    P=[(.285,0),(.285,1.15),(.24,1.20),(.12,1.20),(.03,1.13),(-.06,.98),(-.24,.86),(-.285,.79),(-.285,.72),(-.24,.66),(-.08,.60),(-.02,.48),(-.03,.20),(-.10,.04),(-.10,0),(.0,0),(.05,.04),(.15,.04),(.20,0)]
    for s in (-1,1): bd(P,s*.462,.068,D,None,.012)
    klocek(-.43,.43,.42,1.17,.235,.265,D); pod8(osm(0,0,.405,.180,.05),.045,O,None,lambda p:(p[0],.965+p[2],.236-p[1]),.02,False)
    blat([(x,z-.02) for x,z in obrys(.432,.250,.02,luk=(.02,0,0))],.665,.740); dw([(-.432,.50),(-.33,.535),(.33,.535),(.432,.50),(.432,.67),(-.432,.67)],.20,.03,D,None,.006)
    warstwy([(x-.13,z-.03) for x,z in obrys(.235,.185,.04)],[(.735,.012),(.75,0),(.80,0),(.81,.010)],C,K['krem'])
    with gr(prz(0,.808,0)): gramofon(-.17,-.03,.135,K['cegla']); tok([(0,-.006),(.026,-.006),(.026,.040),(0,.050)],.055,0,.10,'y',C,K['czern']); pasek([(.055,.040,.12),(.055,.040,.02),(.03,.038,-.03),(-.03,.036,-.055)],.012,.016,M,None,.003)
    tok([(.018,0),(.018,.075),(.030,.080),(.030,.095),(0,.098)],.255,1.06,.20,'z',D,None,8); pasek([(.175,.93,.145),(.178,1.02,.145),(.215,1.078,.145),(.255,1.092,.145),(.295,1.078,.145),(.332,1.02,.145),(.335,.93,.145)],.030,.018,C,K['granat'],.005) if 0 else rurka([(.168,.92,.145),(.170,1.02,.145),(.210,1.080,.145),(.255,1.095,.145),(.300,1.080,.145),(.340,1.02,.145),(.342,.92,.145)],.015,C,K['granat'],6)
    for x,o in ((.176,'x'),(.334,'t')): tok([(.040,-.030),(.062,-.022),(.062,.004),(.050,.012),(.050,.030),(0,.032)],x,.91,.145,o,C,K['granat'],8)
@mebel
def c_kabina_tlumacza(): # cecha: szerokie okno o ściętych rogach pochylone jak w kabinie dźwigu; w środku pulpit i mikrofon
    kr=K['krem']; warstwy(obrys(.90,.84,.05),[(0,.01),(.07,0)],L); warstwy(obrys(.93,.87,.06,luk=(.02,0,0)),[(2.035,.05),(2.075,0),(2.115,0),(2.17,.10)],D,None,30)
    ramka([(-.88,.06),(.88,.06),(.88,2.05),(.88,2.05),(-.88,2.05),(-.88,2.05)][:0]+osm(0,1.055,.88,.995,.02),osm(0,1.47,.76,.43,.10),-.82,-.765)
    for s in (-1,1): bd([(-.80,.06),(.80,.06),(.80,2.05),(-.80,2.05)],s*.85,.05,D,None,.004); wneka_b(s)
    with gr(TYL): ramka(osm(0,1.055,.88,.995,.02),osm(-.32,1.02,.37,.915,.02),-.82,-.765); skor(osm(-.32,1.02,.376,.921,.02),[(-.775,0),(-.80,0),(-.806,.008)],C,K['niebieski'],32,True,True); ramka(osm(-.32,1.50,.16,.19,.05),osm(-.32,1.50,.125,.155,.04),-.822,-.79,D); dw(osm(-.32,1.50,.13,.16,.04),-.806,.006,G,None,0); galka2(-.05,1.02,-.804,.032)
    prf([(-.875,.985),(-.885,1.02),(-.87,1.045),(-.74,1.045),(-.74,.985)],-.84,.84,L,None,.006); klocek(-.82,.82,.70,.755,-.77,-.34,D); 
    toczone([(.075,.755),(.075,.775),(.03,.785)],C,K['czern'],8,0,-.55); rurka([(0,.77,-.55),(0,.98,-.55),(0,1.07,-.60)],.014,M,CM,6); tok([(.022,0),(.040,.015),(.040,.055),(0,.08)],0,1.08,-.60,'z',C,K['czern'],8,60)
    toczone([(.17,.07),(.16,.095),(.035,.12),(.03,.44)],M,CM,8,0,.02); toczone([(.15,.43),(.20,.45),(.20,.50),(.12,.535),(0,.54)],C,K['cegla'],8,0,.02,kat=60)
def wneka_b(s): # jasne, wpuszczone pole w boku kabiny
    with gr(lambda v:(s*(.875-v[2]-.0),v[1],s*v[0])): wneka(osm(0,1.055,.70,.86,.06),.0,.020,.012,.006,D,None,C,K['krem'])
@mebel
def c_reflektor(): # cecha: pękata lampa z czterema skrzydełkami, wisi w widełkach na trójnogu
    for i in range(3): a=i*2.094-pi/2; rurka([(cos(a)*.02,.66,sin(a)*.02),(cos(a)*.27,.015,sin(a)*.27)],[.019,.017],M,CM,6); rurka([(cos(a)*.02,.33,sin(a)*.02),(cos(a)*.155,.31,sin(a)*.155)],.011,M,CM,5)
    tok([(.022,.60),(.042,.61),(.042,.70),(.022,.71)],0,0,0,'y',C,K['cegla']); rurka([(0,.30,0),(0,1.21,0)],.020,M,None,8); tok([(.020,1.15),(.036,1.16),(.036,1.20),(.020,1.22)],0,0,0,'y',C,K['cegla'])
    pasek([(-.222,1.52,0),(-.225,1.32,0),(-.175,1.235,0),(.175,1.235,0),(.225,1.32,0),(.222,1.52,0)],.022,.046,M,CM,.005) if 0 else rurka([(-.222,1.53,0),(-.225,1.32,0),(-.165,1.23,0),(.165,1.23,0),(.225,1.32,0),(.222,1.53,0)],.017,M,CM,6)
    for s,o in ((-1,'t'),(1,'x')): tok([(.026,-.075),(.026,.02),(.046,.024),(.046,.044),(0,.046)],s*.21,1.50,0,o,C,K['cegla'])
    with gr(rx(1.5,0,-.20)):
        tok([(0,-.215),(.075,-.205),(.120,-.15),(.165,-.04),(.170,.11),(.192,.125),(.192,.165),(.170,.172),(.158,.150),(.150,.09)],0,1.5,0,'z',C,K['granat'],8,42); tok([(.155,.085),(.150,.115),(0,.135)],0,1.5,0,'z',S,None,8,50)
        for s in (-1,1): loft3([[(x*w,1.5+s*(y+d),z) for x,d in ((-1,0),(1,0),(1,.012),(-1,.012))] for z,y,w in ((-.150,.165,.125),(-.285,.235,.155))],C,K['czern'],20); loft3([[(s*(y+d),1.5+x*w,z) for x,d in ((-1,0),(1,0),(1,.012),(-1,.012))] for z,y,w in ((-.150,.165,.10),(-.245,.215,.12))],C,K['czern'],20)
# ================= REGAŁY =================
def _regal(w,d,h,Y,gz=0): # boki z wyciętą stopą i skośną górą, półki z listwą czołową, cokół wygięty w łuk
    a=d/2
    for s in (-1,1): bd([(-a+.02,0),(-a+.01,.06),(-a+.01,h-.20),(-a+.06,h-.07),(a-.01,h-.07),(a-.01,0),(a-.09,0),(a-.13,.055),(-a+.15,.055),(-a+.11,0)],s*(w/2-.035),.060,D,None,.010)
    klocek(-w/2+.05,w/2-.05,.06,h-.05,a-.045,a-.020,D); blat([(x,z+.012) for x,z in obrys(w/2+.012,a-.02,.035,luk=(.012,0,0))],h-.075,h); W_=w/2-.063
    for y in Y: klocek(-W_,W_,y-.035,y,-a+.045,a-.04,D); dw([(-W_,y-.05),(W_,y-.05),(W_,y+.008),(-W_,y+.008)],-a+.038,.020,D,None,.005)
    dw([(-W_,Y[0]-.045),(-W_,.035),(-W_*.7,.055),(W_*.7,.055),(W_,.035),(W_,Y[0]-.045)],-a+.055,.022,L,None,.004)
def pudlo(x,y,z,a,b,h,k): warstwy([(p+x,q+z) for p,q in obrys(a,b,.012)],[(y,.004),(y+.01,0),(y+h*.7,0)],C,k); warstwy([(p+x,q+z) for p,q in obrys(a+.007,b+.007,.015)],[(y+h*.66,0),(y+h-.008,0),(y+h,.010)],C,k)
@mebel
def c_regal_tasm(): # na przemian: okrągłe puszki z filmami i kartony
    Y=[.13,.61,1.09,1.57]; _regal(1.6,.42,2.1,Y)
    for y,N in ((.61,(3,2,0,3)),(1.57,(2,0,2,1))):
        for i,n in enumerate(N): [toczone([(.156,0),(.156,.034),(.163,.036),(.163,.060),(.152,.066),(0,.066)],M if (i+q)%2 else C,None if (i+q)%2 else K['musztarda'],8,-.555+i*.37,-.015,y-.004+q*.0635) for q in range(n)]
    for y,N in ((.13,((-.50,.17,.30,'piasek2'),(-.12,.17,.24,'niebieski'),(.46,.21,.32,'cegla'))),(1.09,((-.48,.20,.26,'krem'),(.10,.17,.32,'piasek2'),(.50,.17,.25,'niebieski')))): [pudlo(x,y,-.01,a,.135,h,K[k]) for x,a,h,k in N]
@mebel
def c_regal_plyt(): # u góry okładki przodem na skośnej półce, niżej grube grzbiety płyt
    Y=[.13,.61]; _regal(1.2,.40,1.6,Y); B=('cegla','krem','niebieski','musztarda','granat','piasek2','bordo','krem','niebieski'); rn=np.random.default_rng(8)
    for j,y in enumerate(Y):
        x=-.525; b=(.30,.50)[j]
        while x<b: w=rn.uniform(.055,.10); klocek(x,x+w-.006,y-.002,y+.32,-.125+rn.uniform(0,.025),.13,C,K[B[int(rn.integers(9))]]); x+=w
        if j==0:
            with gr(rz(b+.10,y,-.13)): klocek(b+.075,b+.125,y-.008,y+.31,-.115,.13,C,K['granat'])
    prf([(-.165,1.05),(-.172,1.12),(-.145,1.13),(-.135,1.10),(.165,1.45),(.165,1.36),(-.10,1.05)],-.537,.537,D,None,.004)
    with gr(rx(1.10,-.132,.70)):
        for x,k,q in ((-.28,'krem','cegla'),(.28,'niebieski','krem')): deska(osm(x,1.27,.165,.165,.008),.022,'c1-obrazki',None,.003,lambda p:(p[0],p[1],p[2]-.146)); mal(obrazek(4 if x<0 else 5,x,1.27,.345))
# ================= SALA TRENINGOWA =================
# plan(): zob. kręgielnia
@mebel
def c_drabinki(): # cecha: boki wychylają się u góry jak głowa laski, pod nimi wysunięty najwyższy szczebel
    for s in (-1,1): bd([(-.050,0),(-.050,2.30),(-.095,2.40),(-.100,2.53),(-.070,2.60),(.06,2.60),(.095,2.54),(.095,0),(.03,0),(.02,.05),(.0,.05),(-.005,0)],s*.437,.070,D,None,.010)
    for i in range(10): rurka([(-.42,.20+i*.235,-.005),(.42,.20+i*.235,-.005)],.026,D,None,8,False) if i<9 else rurka([(-.42,2.47,-.045),(.42,2.47,-.045)],.030,D,None,8,False)
    [dw([(-.42,y-.045),(.42,y-.045),(.42,y+.045),(-.42,y+.045)],.070,.03,D,None,.005) for y in (.32,2.36)]
@mebel
def c_mata(): # składana na trzy, segmenty spina wspólny pas płótna
    klocek(-.92,.92,.010,.022,-.56,.56,C,K['czern'])
    for i in range(3): warstwy([(x+(i-1)*.634,z) for x,z in obrys(.311,.60,.03)],[(0,.010),(.012,0),(.034,0),(.050,.022)],C,K[('niebieski','granat','niebieski')[i]],45)
@mebel
def c_stos_mat(): # cecha: na trzech płaskich leży czwarta, złożona na pół jak naleśnik
    for i,(dx,k,a) in enumerate(((0,'niebieski',0),(.015,'krem',2),(-.01,'niebieski',-1.5))):
        with gr(obrot_y(a)): warstwy([(x+dx,z) for x,z in obrys(.90,.565,.06)],[(i*.142,.02),(i*.142+.022,0),(i*.142+.115,0),(i*.142+.146,.03)],C,K[k],45)
    with gr(obrot_y(2.5)): deska([(.80,.425),(.83,.445),(.83,.485),(.80,.497),(-.60,.503),(-.60,.515),(.76,.520),(.79,.540),(.79,.578),(.76,.598),(-.70,.605),(-.80,.575),(-.845,.515),(-.80,.450),(-.70,.422)],1.06,C,K['musztarda'],.022,None,45)
@mebel
def c_lawka_gimn(): # cecha: wysoka belka pod spodem wygięta jak łuk, kozły wycięte w trapez
    blat(obrys(1.2,.145,.05),.275,.34); dw([(-1.05,.285),(-1.05,.215),(-.80,.115),(-.35,.150),(.35,.150),(.80,.115),(1.05,.215),(1.05,.285)],0,.045,D,None,.008)
    for x in (-.86,.86): bd([(-.150,0),(-.152,.035),(-.085,.285),(.085,.285),(.152,.035),(.150,0),(.085,0),(.055,.075),(-.055,.075),(-.085,0)],x,.060,D,None,.008)
@mebel
def c_koziol(): # cecha: skórzany grzbiet zapadnięty jak siodło, nogi z osadzonych jedna w drugiej belek
    P=[(.11,-.150),(.185,-.085),(.200,.02),(.155,.115),(.06,.165),(-.06,.165),(-.155,.115),(-.200,.02),(-.185,-.085),(-.11,-.150)]
    loft([(z,[(x*f,.965+dy+y*f) for x,y in P]) for z,f,dy in ((-.485,.66,-.01),(-.445,.93,.0),(-.33,1.0,.005),(0,.93,-.012),(.33,1.0,.005),(.445,.93,.0),(.485,.66,-.01))],C,K['miod'],50,lambda p:(p[0],p[2],-p[1]))
    plan([(-.12,-.36),(.12,-.36),(.14,-.30),(.14,.30),(.12,.36),(-.12,.36),(-.14,.30),(-.14,-.30)],.765,.835,D,None,.012)
    for sx in (-1,1):
        for sz in (-1,1):
            q=lambda t:(sx*(.085+.215*t),.80-.79*t,sz*(.25+.215*t)); g=lambda t,a,k,m:[(q(t)[0]+u*a,q(t)[1],q(t)[2]+v*a) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
            loft3([g(0,.040,0,0),g(.55,.038,0,0),g(.575,.033,0,0)],D,None,30); loft3([g(.55,.024,0,0),g(.95,.022,0,0)],M,None,30); loft3([g(.93,.032,0,0),g(1,.036,0,0)],C,K['czern'],30)
@mebel
def c_worek(): # cecha: jeden wygięty wysięgnik jak latarnia, szeroka stopa w kształcie podkowy
    gn=K['granat']; plan([(-.53,-.50),(-.49,-.54),(-.40,-.54),(-.37,-.50),(-.33,.10),(-.20,.24),(.20,.24),(.33,.10),(.37,-.50),(.40,-.54),(.49,-.54),(.53,-.50),(.51,.20),(.30,.50),(-.30,.50),(-.51,.20)],0,.075,C,gn,.014)
    bd([(.30,.06),(.315,.40),(.325,1.72),(.26,1.95),(.12,2.055),(-.17,2.07),(-.20,2.10),(-.20,2.15),(-.17,2.18),(.17,2.185),(.36,2.07),(.455,1.80),(.465,.40),(.49,.06)],0,.10,C,gn,.018)
    toczone([(0,.60),(.13,.605),(.185,.645),(.198,.80),(.200,1.20),(.192,1.55),(.160,1.66),(.06,1.70),(0,1.70)],C,K['cegla'],8,0,-.12,kat=50); [toczone([(.186,y-.004),(.205,y),(.205,y+.075),(.184,y+.080),(.186,y-.004)],C,K['krem'],8,0,-.12) for y in (.80,1.40)]
    for i in range(4): a=i*pi/2; rurka([(cos(a)*.135,1.64,-.12+sin(a)*.135),(cos(a)*.012,1.90,-.12+sin(a)*.012)],.012,M,None,5)
    tok([(0,1.865),(.034,1.88),(.034,1.93),(.016,1.95),(.016,2.09),(0,2.09)],0,0,-.12,'y',M,None)
@mebel
def c_rower(): # cecha: wielkie pełne koło zamachowe wciśnięte w widelec, siodło jak ziarno fasoli
    kr=K['krem']; cz=K['czern']
    for z in (-.44,.44): prf([(z-.05,0),(z-.055,.02),(z-.035,.065),(z+.035,.065),(z+.055,.02),(z+.05,0)],-.24,.24,C,cz,.008)
    bd([(-.46,.03),(-.46,.078),(-.12,.080),(-.02,.16),(.06,.36),(.13,.62),(.165,.80),(.26,.80),(.235,.58),(.215,.34),(.26,.16),(.36,.095),(.46,.085),(.46,.03)],0,.085,C,kr,.014); bd([(.13,.50),(.03,.60),(-.15,.75),(-.335,.915),(-.29,.965),(-.23,.965),(-.08,.81),(.08,.71),(.16,.69)],0,.075,C,kr,.012)
    tok([(0,-.036),(.235,-.036),(.250,-.044),(.285,-.044),(.292,-.030),(.292,.030),(.285,.044),(.250,.044),(.235,.036),(0,.036)],0,.385,-.25,'x',M,CM); tok([(0,-.092),(.05,-.092),(.05,.092),(0,.092)],0,.385,-.25,'x',M,None)
    for s in (-1,1): bd([(-.30,.05),(-.29,.36),(-.265,.42),(-.235,.42),(-.21,.36),(-.20,.05)],s*.070,.026,C,K['cegla'],.006); 
    klocek(-.076,.076,.045,.090,-.292,-.208,C,K['cegla'])
    rurka([(0,.74,.21),(0,.91,.235)],.020,M,None,8); loft([(y,[(x*a,z*a+.24*(1-a)) for x,z in ((.028,.06),(.045,.10),(.075,.24),(.125,.33),(.120,.42),(.06,.45),(-.06,.45),(-.120,.42),(-.125,.33),(-.075,.24),(-.045,.10),(-.028,.06))]) for y,a in ((.885,.70),(.915,.97),(.955,1),(.985,.86))],C,K['cegla'],50)
    rurka([(0,.90,-.275),(0,1.055,-.335)],.020,M,None,8); rurka([(-.235,1.09,-.13),(-.235,1.105,-.30),(-.15,1.06,-.345),(.15,1.06,-.345),(.235,1.105,-.30),(.235,1.09,-.13)],.014,M,None,6); [rurka([(s*.235,1.101,-.255),(s*.235,1.0885,-.115)],.022,C,cz,8) for s in (-1,1)]
    tok([(0,-.075),(.085,-.075),(.085,.075),(0,.075)],0,.37,.12,'x',C,K['cegla']); 
    for s in (-1,1): bd([(.105,.385),(.135,.385),(.135+.075,.37-s*.125),(.205,.355-s*.125),(.18,.355-s*.125),(.105,.355)] if s<0 else [(.105,.385),(.135,.385),(.150,.245),(.140,.225),(.115,.225),(.105,.355)],s*.086,.024,M,None,.004); y,z=((.495,.195) if s<0 else (.235,.128)); prf([(z-.05,y-.012),(z-.05,y+.012),(z+.05,y+.012),(z+.05,y-.012)],min(s*.09,s*.20),max(s*.09,s*.20),C,cz,.005)
@mebel
def c_lawka_sztanga(): # cecha: stojaki z hakami wycięte z jednej blachy jak kopyto, głowa przy stojakach (+z)
    kr=K['krem']; bd([(-.52,.31),(-.52,.36),(.44,.36),(.49,.33),(.49,.26),(.40,.26),(-.40,.27)],0,.085,C,kr,.010); bd([(-.50,.03),(-.48,.33),(-.40,.33),(-.42,.03)],0,.075,C,kr,.010)
    prf([(-.52,0),(-.53,.02),(-.50,.06),(-.42,.06),(-.39,.02),(-.40,0)],-.24,.24,C,kr,.008); klocek(-.46,.46,.245,.325,.44,.485,C,kr)
    siedzisko([(x,z-.06) for x,z in ((.10,-.55),(.15,-.52),(.155,-.05),(.185,.10),(.185,.42),(.14,.50),(-.14,.50),(-.185,.42),(-.185,.10),(-.155,-.05),(-.15,-.52),(-.10,-.55))],.345,.455,puch=.03)
    for s in (-1,1): bd([(.10,0),(.09,.03),(.12,.065),(.36,.085),(.385,.20),(.395,.92),(.365,1.00),(.355,1.085),(.385,1.095),(.405,1.045),(.440,1.035),(.460,1.06),(.468,1.14),(.505,1.14),(.510,1.0),(.495,.20),(.52,.085),(.63,.065),(.65,.03),(.64,0)],s*.465,.060,C,kr,.010)
    rurka([(-.90,1.052,.425),(.90,1.052,.425)],.018,M,None,8)
    for s,o in ((-1,'t'),(1,'x')): tok([(0,0),(.150,0),(.170,.014),(.170,.046),(.150,.060),(0,.060)],s*.60,1.052,.425,o,C,K['granat']); tok([(0,.055),(.112,.055),(.125,.068),(.125,.098),(.112,.110),(.035,.112),(.035,.150),(0,.152)],s*.60,1.052,.425,o,C,K['musztarda'])
@mebel
def c_stojak_hantli(): # cecha: dwie pochyłe półki wsunięte w boki w kształcie litery Z
    for s in (-1,1): bd([(-.245,0),(-.245,.05),(-.215,.12),(-.235,.27),(-.225,.36),(-.10,.41),(-.055,.50),(-.075,.62),(-.065,.72),(.10,.78),(.16,.74),(.17,.40),(.245,.05),(.245,0),(.14,0),(.11,.05),(-.11,.05),(-.14,0)],s*.70,.075,D,None,.012)
    dw([(-.68,.14),(.68,.14),(.68,.30),(.45,.33),(-.45,.33),(-.68,.30)],.135,.028,D,None,.006); B=('granat','cegla','musztarda','niebieski')
    for j,(y,z,m) in enumerate(((.27,-.085,.285),(.63,.045,.62))):
        with gr(rx(y,z,-.28)): prf([(z-.13,y),(z-.13,y+.075),(z-.105,y+.075),(z-.10,y+.035),(z+.10,y+.035),(z+.105,y+.075),(z+.125,y+.075),(z+.125,y)],-.675,.675,D,None,.005); r=(.092,.074)[j]; [(tok([(0,-.055),(.018,-.055),(.018,.055),(0,.055)],-.48+i*.32,y+.030+r*.924,z,'z',M,None,6),[tok([(0,-.036),(r*.86,-.036),(r,-.018),(r,.018),(r*.86,.036),(0,.036)],-.48+i*.32,y+.030+r*.924,z+q,'z',C,K[B[(i+j)%4]],8) for q in (-.060,.060)]) for i in range(4)]
@mebel
def c_atlas(): # cecha: jeden wygięty maszt z daszkiem nad siedziskiem, za nim klatka z ciężarami
    k=K['krem']; cz=K['czern']
    for s in (-1,1): bd([(-.56,0),(-.57,.03),(-.54,.075),(.44,.085),(.50,.20),(.505,1.90),(.54,1.99),(.64,1.99),(.66,1.92),(.665,.20),(.74,.07),(.83,.05),(.83,0)],s*.52,.080,C,k,.012)
    klocek(-.50,.50,.012,.070,-.45,-.36,C,k); klocek(-.50,.50,.012,.070,.70,.80,C,k); klocek(-.50,.50,1.885,1.965,.535,.635,C,k)
    bd([(.18,.03),(.19,1.62),(.10,1.86),(-.02,1.955),(-.36,1.975),(-.40,2.005),(-.39,2.06),(-.34,2.085),(.05,2.075),(.60,1.98),(.62,1.90),(.36,1.88),(.31,1.62),(.30,.03)],0,.10,C,k,.016); klocek(-.05,.05,.015,.078,-.40,.76,C,k)
    for i in range(6): warstwy([(x,z+.585) for x,z in obrys(.20,.075,.03)],[(.10+i*.118,.008),(.108+i*.118,0),(.200+i*.118,0),(.208+i*.118,.008)],C,K['cegla'] if i==3 else K['granat'])
    for s in (-1,1): rurka([(s*.13,.03,.585),(s*.13,1.92,.585)],.016,M,None,6); pass
    rurka([(0,.79,.585),(0,1.92,.585)],.010,C,cz,5); tok([(0,-.075),(.065,-.075),(.075,-.060),(.055,-.02),(.055,.02),(.075,.060),(.065,.075),(0,.075)],0,1.975,-.33,'x',C,cz)
    bd([(-.24,.03),(-.22,.44),(-.14,.44),(-.14,.03)],0,.085,C,k,.010); klocek(-.045,.045,.36,.43,-.20,.24,C,k); siedzisko([(x,z-.13) for x,z in ((.15,-.24),(.20,-.18),(.20,.18),(.15,.24),(-.15,.24),(-.20,.18),(-.20,-.18),(-.15,-.24))],.415,.515,puch=.03); klocek(-.04,.04,.86,1.00,.12,.24,C,k)
    pod8(ccw([(-.14,.60),(.14,.60),(.19,.72),(.19,1.12),(.13,1.28),(-.13,1.28),(-.19,1.12),(-.19,.72)]),.07,O,None,lambda p:(p[0],p[2],.17-p[1]),.03)
    rurka([(0,2.03,-.375),(0,1.63,-.40)],.010,C,cz,5); rurka([(-.52,1.53,-.40),(-.40,1.615,-.40),(0,1.64,-.40),(.40,1.615,-.40),(.52,1.53,-.40)],.018,M,None,6); [rurka([(s*.43,1.594,-.40),(s*.535,1.519,-.40)],.026,C,cz,8) for s in (-1,1)]
@mebel
def c_szafki(): # cecha: skośny blaszany dach, żeby nic na nim nie kłaść; każda klatka z trzema szczelinami
    w=.60; T=[(-.565+i*.384,-.565+i*.384+.362,.19,1.68) for i in range(3)]
    for s in (-1,1): bd([(-.18,0),(-.18,.04),(-.10,.075),(.12,.075),(.20,.04),(.20,0),(.13,0),(.10,.045),(-.08,.045),(-.11,0)] if 0 else [(-.185,0),(-.170,.17),(.195,.17),(.205,0),(.145,0),(.13,.09),(-.115,.09),(-.13,0)],s*.50,.07,M,CM,.008)
    skrzynia(-w,w,.15,1.72,-.205,.215,T,C,K['krem'],r=.02); prf([(-.212,1.70),(-.212,1.745),(.205,1.895),(.222,1.88),(.222,1.70)],-.607,.607,C,K['krem'],0)
    for i,t in enumerate(T): szuflada(*t,-.205,C,K[('niebieski','musztarda','niebieski')[i]],'pion',K['krem']); c=(t[0]+t[1])/2; [klocek(c-.085,c+.085,1.45+q*.065,1.478+q*.065,-.2195,-.20,C,SZ) for q in range(3)]
@mebel
def c_lawka(): # cecha: dwie grube deski na kozłach z giętej rury o ściętych rogach
    for s in (-1,1): blat([(x,z+s*.097) for x,z in obrys(.90,.090,.03)],.375,.45)
    for x in (-.62,.62): rurka([(x,.012,-.165),(x,.10,-.160),(x,.355,-.115),(x,.385,-.08),(x,.385,.08),(x,.355,.115),(x,.10,.160),(x,.012,.165)],.022,M,CM,8); [wal(x,0,s*.165,.032,.03,'y',C,K['czern'],8,.006) for s in (-1,1)]
    rurka([(-.62,.20,0),(.62,.20,0)],.016,M,CM,8); [rurka([(x,.20,-.146),(x,.20,.146)],.016,M,CM,8) for x in (-.62,.62)]
@mebel
def c_natrysk(): # cecha: ścianka zagięta z jednego arkusza w podkowę, głęboki brodzik o ściętych rogach
    n=K['niebieski']; P=K['porcelana']; kuweta(obrys(.475,.475,.09),[(0,.03),(.02,.012),(.12,0),(.140,.006),(.146,.016),(.146,.050),(.138,.056),(.075,.085)],C,P,34); toczone([(.050,.070),(.050,.081),(0,.081)],M,CM,8,0,0)
    plan([(-.445,-.43),(-.445,.35),(-.35,.445),(.35,.445),(.445,.35),(.445,-.43),(.405,-.43),(.405,.335),(.335,.405),(-.335,.405),(-.405,.335),(-.405,-.43)],.10,2.03,C,n,.008); plan([(-.46,-.45),(-.46,.355),(-.355,.46),(.355,.46),(.46,.355),(.46,-.45),(.39,-.45),(.39,.33),(.33,.39),(-.33,.39),(-.39,.33),(-.39,-.45)],2.0,2.075,C,P,.010)
    rurka([(-.42,2.015,-.425),(.42,2.015,-.425)],.018,M,None,8); zaslona([(.19,.10,.385,.022),(1.1,.13,.385,.018),(2.045,.12,.385,.022)],-.425,3,C,K['krem'],.045)
    prf([(.36,.98),(.36,1.05),(.38,1.07),(.41,1.07),(.41,.96),(.38,.96)],-.13,.13,M,None,.008); [tok([(0,-.01),(.022,-.01),(.022,.02),(.046,.024),(.050,.044),(.038,.058),(0,.06)],s*.085,1.015,.365,'z',C,K[c]) for s,c in ((-1,'cegla'),(1,'granat'))]
    rurka([(0,1.04,.385),(0,1.90,.385),(0,1.965,.34),(0,1.955,.20),(0,1.90,.16)],.016,M,None,8); toczone([(0,1.835),(.105,1.835),(.115,1.850),(.105,1.868),(.030,1.905),(0,1.91)],M,None,8,0,.16)
@mebel
def c_drazek(): # cecha: słupki wygięte jak pastorał, z dwoma gniazdami na drążki
    for x in (-1.0,0,1.0): bd([(-.15,0),(-.155,.025),(-.12,.05),(.0,.065),(.035,.14),(.045,.60),(.010,.665),(-.075,.665),(-.105,.69),(-.100,.735),(-.05,.755),(.035,.755),(.040,.93),(.0,.99),(-.075,.99),(-.105,1.01),(-.100,1.045),(-.05,1.05),(.045,1.05),(.105,.97),(.115,.14),(.13,.06),(.15,.025),(.145,0)],x,.060,C,K['krem'],.010)
    for y in (.779,1.028): rurka([(-1.2,y,-.055),(1.2,y,-.055)],.030,D,None,8)
# ================= NARCIARNIA, CIEMNIA =================
@mebel
def c_stojak_nart(): # cecha: boki jak sanki; narty z zadartymi dziobami oparte parami
    for s in (-1,1): bd([(-.29,0),(-.295,.05),(-.27,.17),(-.20,.215),(.02,.23),(.075,.32),(.085,1.44),(.115,1.50),(.17,1.50),(.195,1.44),(.225,.18),(.29,.05),(.29,0),(.16,0),(.12,.06),(-.12,.06),(-.17,0)],s*.86,.075,D,None,.012)
    prf([(-.215,.10),(-.225,.20),(-.195,.21),(-.175,.145),(.13,.145),(.14,.10)],-.835,.835,D,None,.006); dw([(-.835,1.33),(.835,1.33),(.835,1.45),(-.835,1.45)],.135,.05,D,None,.008); dw([(-.835,.70),(.835,.70),(.835,.79),(-.835,.79)],.150,.035,D,None,.006)
    for i,k in enumerate(('cegla','granat','musztarda','niebieski')):
        x=-.62+i*.413
        for s in (-1,1): bd([(-.120,.135),(-.055,.80),(.052,1.32),(.100,1.66),(.085,1.83),(.035,1.955),(.015,1.985),(.0,1.97),(.050,1.82),(.058,1.68),(.018,1.33),(-.090,.80),(-.148,.137)],x+s*.054,.086,C,K[k],.004); prf([(-.055,.90),(-.118,.905),(-.100,1.05),(-.060,1.09),(-.015,1.08)],x+s*.054-.032,x+s*.054+.032,C,K['czern'],.006)
        if i in (0,2):
            for q in (-.032,.032): x_=x+.206+q; rurka([(x_,.135,-.06),(x_,1.30,.105)],.011,M,None,6); rurka([(x_,1.20,.091),(x_,1.365,.114)],.021,C,K['czern'],8); toczone([(0,.215),(.045,.218),(.045,.236),(0,.239)],C,K['czern'],8,x_,-.049,.02 if q>0 else 0)
@mebel
def c_powiekszalnik(): # cecha: głowica jak dzwon wisi na pochyłym maszcie, pod nią miech
    ce=K['cegla']; blat(obrys(.22,.245,.045,luk=(.006,0,0)),0,.06); warstwy([(x,z-.07) for x,z in obrys(.155,.145,.01)],[(.05,0),(.066,0),(.069,.003)],C,K['biel'])
    bd([(.105,.045),(.07,.10),(.045,.80),(.055,.85),(.09,.87),(.125,.85),(.16,.10),(.20,.045)],0,.065,M,CM,.010); bd([(-.10,.56),(-.09,.635),(.02,.655),(.13,.635),(.145,.575),(.10,.52),(-.02,.52)],0,.100,C,ce,.014); pokretlo(.048,.585,.075,.042,K['czern'],o='x')
    toczone([(0,.335),(.046,.335),(.050,.375),(.040,.385),(.062,.415),(.050,.430),(.082,.462),(.066,.478),(.105,.515),(.105,.56),(0,.56)],C,K['czern'],8,0,-.09,kat=25); toczone([(0,.54),(.118,.54),(.138,.565),(.135,.67),(.105,.775),(.060,.815),(.060,.845),(.085,.855),(.085,.875),(0,.90)],C,ce,8,0,-.09,kat=40); toczone([(0,.300),(.030,.300),(.034,.345),(0,.345)],M,None,8,0,-.09)
@wisi
@mebel
def c_suszarka_zdjec(): # cecha: linka na dwóch wygiętych wspornikach, na niej trzy duże odbitki
    dw([(-.68,.425),(.68,.425),(.69,.44),(.69,.485),(.68,.50),(-.68,.50),(-.69,.485),(-.69,.44)],.035,.045,D,None,.008)
    for s in (-1,1): bd([(.05,.488),(.05,.35),(.02,.345),(-.045,.375),(-.055,.41),(-.035,.435),(-.01,.445),(.0,.488)],s*.645,.050,D,None,.008)
    rurka([(-.65,.405,-.03),(-.32,.388,-.03),(0,.382,-.03),(.32,.388,-.03),(.65,.405,-.03)],.008,C,K['krem'],5)
    for i,(h,k) in enumerate(((.30,'niebieski'),(.345,'granat'),(.29,'piasek2'))):
        x=(-.40,0,.40)[i]; y=.40
        with gr(rz(x,y,(.04,-.03,.03)[i])): dw([(x-.135,y-h),(x+.135,y-h),(x+.135,y),(x-.135,y)],-.030,.024,C,K['biel'],.003); dw([(x-.108,y-h+.045),(x+.108,y-h+.045),(x+.108,y-.03),(x-.108,y-.03)],-.041,.010,'c1-obrazki',None,0); mal(obrazek((0,2,1)[i],x,y-h/2+.0075,(.236,.285,.232)[i])); prf([(-.058,y-.045),(-.060,y+.045),(-.040,y+.05),(-.032,y+.012),(-.022,y+.05),(-.002,y+.045),(-.004,y-.045)],x-.020,x+.020,D,None,.003)
@mebel
def c_kotara(): # cecha: ciężki materiał wisi na szerokich szlufkach
    zaslona([(0,-.725,.725,.028),(.9,-.70,.70,.022),(2.12,-.72,.72,.028),(2.16,-.72,.72,.026)],0,7,'c1-aksamit-g',None,.045)
    for i in range(6): x=-.62+i*.248; bd([(-.034,2.13),(-.040,2.26),(-.024,2.290),(.024,2.290),(.040,2.26),(.034,2.13)],x,.085,'c1-aksamit-g',None,.008)
    rurka([(-.70,2.245,0),(.70,2.245,0)],.022,M,None,8); [tok([(0,-.01),(.022,-.01),(.034,.0),(.040,.022),(.026,.042),(0,.045)],s*.695,2.245,0,'x' if s>0 else 't',M,None) for s in (-1,1)]
# ================= KĄCIK DZIECIĘCY =================
@mebel
def c_teatrzyk(): # cecha: fronton jak dach namiotu cyrkowego, boki wycięte falą; zza lady wyglądają miś i kura
    ce=K['cegla']; kr=K['krem']; n=K['niebieski']; ramka(lustro([(.70,.02),(.70,1.30),(.60,1.40),(.42,1.47),(.20,1.56),(.05,1.69)]),lustro([(.50,.80),(.50,1.16),(.45,1.22),(.36,1.26),(.20,1.285),(.05,1.29)]),-.16,-.10,C,ce)
    for s in (-1,1): bd([(-.215,0),(-.22,.08),(-.185,.16),(-.18,1.33),(-.14,1.37),(-.05,1.33),(.0,1.16),(.10,.98),(.20,.86),(.235,.70),(.235,0),(.16,0),(.13,.07),(-.09,.07),(-.12,0)],s*.715,.062,C,n,.010)
    warstwy([(x,z-.125) for x,z in obrys(.672,.115,.05,luk=(.02,0,0))],[(.765,.03),(.780,.004),(.810,0),(.822,.008)],D,None,30)
    for s in (-1,1): zaslona([(.815,*sorted((s*.512,s*.33)),.014),(1.0,*sorted((s*.512,s*.36)),.010),(1.275,*sorted((s*.512,s*.15)),.016)],-.128,3,C,kr,.030)
    dw([(cos(a)*.085,1.42+sin(a)*.085) for a in np.arange(8)*pi/4+pi/8],-.160,.026,C,kr,.005); dw([(0,.17),(.30,.40),(0,.63),(-.30,.40)],-.160,.030,C,n,.008)
    for x,c,u in ((-.13,'piasek2','granat'),(.13,'musztarda','niebieski')): toczone([(0,.79),(.085,.79),(.070,.90),(.045,.99),(0,.99)],C,K[u],8,x,-.115,kat=50); toczone([(0,.955),(.060,.965),(.092,1.035),(.080,1.105),(.040,1.135),(0,1.14)],C,K[c],8,x,-.115,kat=60)
    [tok([(0,-.018),(.034,-.018),(.034,.014),(0,.018)],-.13+s*.065,1.115,-.115,'z',C,K['piasek2']) for s in (-1,1)]; tok([(0,0),(.034,0),(.026,.030),(0,.034)],-.13,1.030,-.190,'z',C,kr); prf([(-.185,1.012),(-.245,1.022),(-.185,1.058)],.105,.155,C,ce,.004); bd([(-.14,1.12),(-.15,1.155),(-.125,1.175),(-.105,1.155),(-.085,1.17),(-.07,1.12)],.13,.030,C,ce,.004)
    for s in (-1,1): [tok([(.0,-.02),(.012,-.02),(.012,.004),(0,.004)],x+s*.036,1.062,-.192,'z',C,K['czern'],6) for x in (-.13,.13)]
@mebel
def c_skrzynia(): # cecha: otwarta skrzynia z niskim, wygiętym przodem, z którego wystają zabawki; tył wyższy
    n=K['niebieski']; dw([(.40,.06),(.42,.10),(.425,.385),(.36,.38),(.24,.285),(-.24,.285),(-.36,.38),(-.425,.385),(-.42,.10),(-.40,.06)],-.205,.035,C,n,.008); dw([(.40,.06),(.42,.10),(.42,.43),(.33,.49),(-.33,.49),(-.42,.43),(-.42,.10),(-.40,.06)],.205,.035,C,n,.008); klocek(-.41,.41,.075,.105,-.20,.20,D)
    for s in (-1,1): bd([(-.235,0),(-.245,.05),(-.245,.375),(-.215,.405),(-.10,.415),(.08,.46),(.20,.495),(.245,.475),(.245,.05),(.235,0),(.13,0),(.10,.045),(-.10,.045),(-.13,0)],s*.425,.040,D,None,.008)
    kul(-.21,.245,-.02,.150,K['musztarda']); 
    with gr(obrot_y(18,.10,0,-.02)): warstwy(obrys(.095,.095,.018),[(.10,.004),(.108,0),(.288,0),(.296,.010)],C,K['cegla'])
    with gr(obrot_y(-14,.285,0,.03)): warstwy(obrys(.080,.080,.016),[(.10,.004),(.108,0),(.25,0),(.258,.010)],C,K['krem'])
    with gr(obrot_y(30,.12,0,-.01)): deska([(-.080,.288),(.080,.288),(0,.425)],.10,C,K['granat'],.008)
def mis(x,y,z,c): # siedzący miś z pięciu miękkich brył
    toczone([(0,y),(.070,y),(.100,y+.045),(.090,y+.115),(.050,y+.165),(0,y+.17)],C,c,8,x,z,kat=60); toczone([(0,y+.145),(.055,y+.15),(.088,y+.205),(.078,y+.265),(.040,y+.295),(0,y+.30)],C,c,8,x,z-.01,kat=60); [tok([(0,-.016),(.032,-.016),(.032,.012),(0,.016)],x+s*.062,y+.278,z-.01,'z',C,c) for s in (-1,1)]
    [tok([(0,-.09),(.034,-.09),(.040,-.03),(.036,.055),(.024,.070),(0,.072)],x+s*.060,y+.034,z-.075,'z',C,c,8,60) for s in (-1,1)]; [rurka([(x+s*.060,y+.130,z-.01),(x+s*.108,y+.085,z-.05),(x+s*.095,y+.050,z-.09)],[.030,.030,.026],C,c,6) for s in (-1,1)]; tok([(0,0),(.034,0),(.026,.028),(0,.032)],x,y+.200,z-.082,'z',C,K['krem'])
@mebel
def c_regal_dz(): # niski regał: dwa pojemniki z wyciętym chwytem, klocki, książki i miś
    Y=[.12,.53]; _regal(1.2,.38,.95,Y); bd([(-.135,.115),(-.135,.885),(.15,.885),(.15,.115)],-.03,.034,D,None,.004)
    for x,k in ((-.415,'cegla'),(-.17,'musztarda')): warstwy([(p+x,q-.015) for p,q in obrys(.105,.130,.02)],[(.113,.008),(.122,0),(.325,-.006),(.345,-.006),(.352,0)],C,K[k]); dw(osm(x,.275,.045,.018,.010),-.148,.010,C,SZ,0)
    for x,y,k,a in ((.15,.112,'niebieski',8),(.32,.112,'cegla',-6),(.235,.248,'musztarda',14)): 
        with gr(obrot_y(a,x,0,-.03)): warstwy(obrys(.070,.070,.012),[(y,.004),(y+.006,0),(y+.134,0),(y+.142,.008)],C,K[k])
    x=.045
    for w,h,k in ((.075,.27,'niebieski'),(.06,.305,'krem'),(.085,.25,'cegla'),(.07,.30,'granat')): prf([(-.125+.002*w*100,.525),(-.125+.002*w*100,.53+h),(.11,.53+h),(.11,.525)],x,x+w+.004,C,K[k],.004); x+=w
    mis(-.31,.525,-.005,K['piasek2'])
@mebel
def c_sztaluga(): # cecha: smukła litera A z wysokim nosem, obraz stoi na szerokiej półeczce
    P=lambda v:(v[0],v[1],v[2]-.30+.21*v[1])
    with gr(P):
        for s in (-1,1): loft3([[(s*a+u*.024,y,v*.020) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))] for y,a in ((0,.300),(1.50,.045))],D,None,30)
        dw([(-.055,1.40),(.055,1.40),(.060,1.58),(.035,1.64),(-.035,1.64),(-.060,1.58)],.0,.050,D,None,.008); prf([(-.125,.50),(-.130,.575),(-.105,.58),(-.095,.545),(.026,.545),(.026,.50)],-.32,.32,D,None,.006); dw([(-.13,1.17),(.13,1.17),(.13,1.225),(-.13,1.225)],-.015,.045,D,None,.006); dw([(-.026,1.165),(.026,1.165),(.026,1.24),(-.026,1.24)],-.055,.060,D,None,.005)
        dw([(-.30,.54),(.30,.54),(.30,1.185),(-.30,1.185)],-.048,.040,C,K['biel'],.004); dw([(-.265,.575),(.265,.575),(.265,1.15),(-.265,1.15)],-.066,.012,'c1-obrazki',None,0); mal(obrazek(3,0,.8625,.60))
    loft3([[(u*.026,y,z+v*.020) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))] for y,z in ((0,.355),(1.50,.025))],D,None,30)
@mebel
def c_stojak_gazet(): # cecha: trzy schodkowe półki w bokach o falistym przodzie
    for s in (-1,1): bd([(-.205,0),(-.21,.10),(-.205,.40),(-.165,.52),(-.13,.74),(-.09,.86),(-.055,1.08),(-.015,1.20),(.015,1.38),(.05,1.45),(.12,1.45),(.145,1.40),(.205,.10),(.205,0),(.12,0),(.09,.055),(-.09,.055),(-.12,0)],s*.415,.062,D,None,.010)
    bd([(.105,.10),(.075,1.40),(.100,1.41),(.165,.10)],0,.79,D,None,.0); dw([(-.39,.05),(-.28,.075),(.28,.075),(.39,.05),(.39,.18),(-.39,.18)],-.155,.026,D,None,.005)
    for j in range(3):
        y=.30+j*.37; z=-.170+j*.077; prf([(z-.022,y),(z-.028,y+.09),(z-.006,y+.095),(z+.004,y+.035),(.125-j*.012,y+.035),(.125-j*.012,y)],-.392,.392,D,None,.005)
        with gr(rx(y+.03,z+.02,(.24,.22,.16)[j])):
            for i in range(2): x=(-.19,.19)[i]; dw([(x-.155,y+.022),(x+.155,y+.022),(x+.155,y+.355),(x-.155,y+.355)],z+.024,.034,'c1-obrazki',None,.004); mal(obrazek(6+j*2+i,x,y+.1885,.35))
DOKL=('c_stopien','c_podest','c_tor','c_parkiet','c_estrada','c_scena') # wymiary co do milimetra
if __name__=='__main__': braki('C1'); arkusz('C1')
