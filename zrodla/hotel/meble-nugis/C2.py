# część C2 świata Nugis (przebieg 2, „ręczna robota”): kuchnia główna, restauracja, sala balowa, klub, gry stolikowe, toalety, zaplecze i instalacje pięter
from stolarka import *
import W, uvm
# ---------- własne malunki (tek/mal_C2.py) i układ tekstury ----------
uvm.KAFEL.update({'c2-szachownica':.5625,'c2-dywan':3.06,'c2-obrus':1.0,'c2-obrus-n':1.0,'c2-plecionka':.32,'c2-plomien':.45,'c2-tablica':1.8,'c2-ciasto':.25,'c2-karty':.172,'c2-rysunki':.768,'c2-sukno':.5})
def _norm(P,f): q=P[f]; n=sum((np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0]) for a in range(len(f))),np.zeros(3)); return n/max(1e-12,np.linalg.norm(n))
def ustaw(k,uv): P,F,m,_,kat,kol=CZ[k]; CZ[k]=(np.asarray(P,float),F,m,uv,kat,kol)
def zgory(k,s,cu=.5,cv=.5,M=None):   # malunek leży na wierzchu, boczne ścianki odwinięte na zewnątrz jak brzeg obrusa; M: dopiero potem obrót/przesunięcie części
    P,F,m,_,kat,kol=CZ[k]; P=np.asarray(P,float); g=P[:,1].max(); U=[]
    for f in F:
        n=_norm(P,f); b=np.array([n[0],n[2]]); l=np.linalg.norm(b); b=b/l if l>.3 else b*0; U.append([(cu-(P[v][0]+b[0]*(g-P[v][1]))/s,cv+(P[v][2]+b[1]*(g-P[v][1]))/s) for v in f])
    CZ[k]=(np.array([M(p) for p in P]) if M else P,F,m,U,kat,kol)
def zprzodu(k,s,cu=.5,cv=0): P,F,*_=CZ[k]; P=np.asarray(P,float); ustaw(k,[[(cu-(P[v][0]+_norm(P,f)[0]*P[v][2])/s,cv+(P[v][1]+_norm(P,f)[1]*P[v][2])/s) for v in f] for f in F])
def drzwi_pion(k):   # drzwiczki z jednej deski: słój pionowo, wzór przechodzi przez fazę bez przeskoku
    P,F,*_=CZ[k]; P=np.asarray(P,float); c=P.mean(0); w=min(1.68,max(1.2,np.ptp(P[:,0])*3.5)); st=c[0]>0; U=[]
    for f in F: n=_norm(P,f); b=[np.sign(q)*(abs(q)>.7) for q in n[:2]]; U.append([(.125+.5*st+(P[v][0]+b[0]*(P[v][2]-c[2])-c[0])/w,(P[v][1]+b[1]*(P[v][2]-c[2]))/1.2+.3*st) for v in f])
    ustaw(k,U)
def sloj(kier=(0,1,0)):       # drewno ostatniej części: słój każdej ścianki dokładnie wzdłuż kier (nogi toczone, żłobki, ramiona ustawione na ukos)
    P,F,*_=CZ[-1]; P=np.asarray(P,float); d=np.asarray(kier,float); d=d/np.linalg.norm(d); U=[]; i=len(CZ)
    for f in F: L=uvm._rzut2(P[f],_norm(P,f),d); x=(L[:,0].max()+L[:,0].min())/2; U.append([(.125+.25*(i%4)+(a-x)/1.2,b/1.2+(i*.37)%1) for a,b in L])
    ustaw(-1,U)
# ---------- pomocnicze ----------
def kl(x0,x1,y0,y1,z0,z1,barwa,r=.03,f=None,**k): bryla(x0,x1,y0,y1,z0,z1,'kolory',r,f,kolor=K[barwa],**k)
def mk(b): return ('metal',None) if b is None else ('metal',b) if isinstance(b,int) else (b,None) if b in('drewno','listwa','obicie','lastryko','szklo','swiatlo') or str(b)[:3]=='c2-' else ('kolory',K[b])   # barwa → materiał
def prz(x=0,y=0,z=0,st=0): return obrot_y(st,x,y,z)
def Fz(z,x=0,y=0): return lambda p:(x+p[0],y+p[2],z-p[1])            # pierścienie rysowane w płaszczyźnie frontu, głębokość ku widzowi (−z)
def os_x(x,y,z): return lambda p:(x+p[1],y-p[0],z+p[2])
def okt(w,h,cx=0,cy=0,r=.03,rg=None):                                # ośmiobok frontu: pół szer., pół wys., ścięcie dołu i góry
    g=r if rg is None else rg; return [(cx+w,cy-h+r),(cx+w,cy+h-g),(cx+w-g,cy+h),(cx-w+g,cy+h),(cx-w,cy+h-g),(cx-w,cy-h+r),(cx-w+r,cy-h),(cx+w-r,cy-h)]
def przod(R,b,z=0,kat=32,dol=True,gora=True): m,c=mk(b); loft(R,m,c,kat,Fz(z),dol,gora)   # bryła z frontu: [(głębokość, obrys)…]
def ramka(R,b,z=0,kat=28):   # zamknięty pierścień z frontu: przekrój [(głębokość, obrys)…] wraca do początku
    m,c=mk(b); n=len(R[0][1]); k=len(R); V=[(x,y,z-d) for d,O in R for x,y in O]
    L=[[i*n+j,i*n+(j+1)%n,((i+1)%k)*n+(j+1)%n,((i+1)%k)*n+j] for i in range(k) for j in range(n)]
    W=np.array(V); vol=sum(np.dot(W[f[0]],np.cross(W[f[1]],W[f[2]]))+np.dot(W[f[0]],np.cross(W[f[2]],W[f[3]])) for f in L)
    dodaj(V,L if vol>0 else [f[::-1] for f in L],m,None,kat,c)
    if m in('drewno','listwa'):   # słój wzdłuż każdej listwy ramy, łączenie na ucios
        U=[]; X=[0]
        for i in range(k): X.append(X[-1]+math.dist(V[i*n],V[((i+1)%k)*n]))
        for q,f in enumerate(CZ[-1][1]):
            j=q%n; i=q//n; e=np.subtract(V[(j+1)%n],V[j]); e=e/np.linalg.norm(e); a0=np.array(V[i*n+j]); w=np.array(V[((i+1)%k)*n+j])-a0; w=w-e*(w@e); l=np.linalg.norm(w); w=w/max(l,1e-9); U.append([(.125+.25*(j%4)+(X[i]-X[-1]/2+(np.array(V[v])-a0)@w)/1.2,(np.array(V[v])@e)/1.2+j*.29) for v in f])
        ustaw(-1,U)
def drzwi(x0,x1,y0,y1,z,b='biel',r=.03,rg=None,g=.04,zaw='l',s=.007,wys=None): # drzwi urządzenia: ciemna uszczelka, skorupa z fazą, dwa zawiasy
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; O=okt(w,h,cx,cy,r,rg); przod([(-.006,odsun(O,-s)),(.006,odsun(O,-s))],'czern',z); przod([(.004,odsun(O,.004)),(.011,O),(g-.012,O),(g,odsun(O,.016))],b,z)
    if zaw in('l','p'):
        x=x0-.004 if zaw=='l' else x1+.004
        for y in (y0+.18*(y1-y0),y1-.18*(y1-y0)): toczone([(.015,-.035),(.015,.035)],'metal',None,6,x,z-.016,y); klocek(min(x,x+(.05 if zaw=='l' else -.05)),max(x,x+(.05 if zaw=='l' else -.05)),y-.022,y+.022,z-g-.004,z-g+.012,'metal')
    return z-g
def panel(x0,x1,y0,y1,z,b='czern',r=.03,ram=None,g=.016,sz=.018):    # wpuszczona tafla: wystająca ramka zawija się do środka
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; O=okt(w,h,cx,cy,r); ramka([(-.010,O),(g,O),(g,odsun(O,-sz*.6)),(g*.6,odsun(O,-sz)),(-.004,odsun(O,-sz))],ram,z,28); przod([(-.006,odsun(O,-.004)),(.004,odsun(O,-.004)),(.0065,odsun(O,.014))],b,z,60)
def rekojesc(x0,x1,y,z,r=.013,od=.045,b=None):                       # reling na dwóch wspornikach
    m,c=mk(b)
    for x in (x0+.03,x1-.03): klocek(x-.011,x+.011,y-.014,y+.014,z-od,z+.004,m,c)
    rurka([(x0,y,z-od),(x1,y,z-od)],r,m,c,6)
def pokretlo(x,y,z,b='bordo',r=.034,st=0): toczone([(r*1.22,-.004),(r*1.22,.004),(r,.007),(r*.85,.030),(0,.032)],*mk(b),8,mac=lambda p:(x+p[0],y+p[2],z-p[1]),kat=35); a=math.radians(st); klocek(-.005,.005,.008,r*.8,-.036,-.028,'kolory',K['krem'] if b!='krem' else K['granat'],lambda p:(x+p[0]*cos(a)-p[1]*sin(a),y+p[0]*sin(a)+p[1]*cos(a),z+p[2]))
def zegar(x,y,z,r=.09,a=60,b='biel'):                                # zegar na kołnierzu, tarcza cofnięta w obręczy, gruba wskazówka
    toczone([(r*1.02,-.006),(r*1.02,.008),(r,.026),(r*.86,.030),(r*.82,.016),(0,.016)],'metal',None,8,mac=Fz(z,x,y),kat=30); toczone([(r*.80,.015),(r*.78,.0185),(0,.0185)],'kolory',K[b],8,mac=Fz(z,x,y))
    c,s=cos(math.radians(a)),sin(math.radians(a)); P=[(-s*r*.11-c*r*.22,c*r*.11-s*r*.22),(c*r*.68,s*r*.68),(s*r*.11-c*r*.22,-c*r*.11-s*r*.22)]; V=[(x+u,y+v,z-q) for q in (.018,.027) for u,v in P]; dodaj(V,[[3,4,5],[0,3,5,2],[2,5,4,1],[1,4,3,0]],'kolory',None,20,K['bordo'])
def torus(M,r,g,b='bordo2',n=8,ny=4):
    V=[];F=[]
    for i in range(n):
        a=2*pi*(i+.5)/n
        for q in range(ny): t=2*pi*(q+.5)/ny; R=r+cos(t)*g; V.append(M((cos(a)*R,sin(t)*g,sin(a)*R)))
    for i in range(n):
        for q in range(ny): j=(i+1)%n; c=(q+1)%ny; F.append([i*ny+q,i*ny+c,j*ny+c,j*ny+q])
    m,c=mk(b); dodaj(V,F,m,None,50,c)
def kolo(M,r,b='bordo2',g=.014,osr=.05):                             # koło zaworu na trzpieniu: wieniec, trzy ramiona, piasta. M: oś koła wzdłuż y
    torus(M,r,g,b)
    for i in range(3): a=2*pi*i/3+.5; m,c=mk(b); rurka([M((0,0,0)),M((cos(a)*r,0,sin(a)*r))],g*.6,m,c,4,False)
    toczone([(.016,-osr),(.016,-.012),(.030,-.010),(.026,.014),(0,.018)],'metal',None,6,mac=M)
def kolko(x,z,r=.055,y=None):                                        # kółko w widełkach pod płytką obrotową; y: spód wózka
    y=r*2+.03 if y is None else y; toczone([(r*.55,-.021),(r,-.016),(r,.016),(r*.55,.021)],'kolory',K['czern'],8,mac=os_x(x,r,z),kat=35)
    for s in (-1,1): deska([(-.012,r-.014),(.012,r-.014),(.024,y-.012),(-.020,y-.012)],.007,'metal',42,0,lambda p,s=s:(x+s*.022+p[2],p[1],z+p[0]))
    klocek(x-.036,x+.036,y-.014,y+.004,z-.03,z+.03,'metal',42)
def talerz(x,y,z,r=.105,b='niebieski',M=None): y-=.004*(M is None); toczone([(r*.55,0),(r,.018),(r*.97,.025),(r*.66,.013),(r*.62,.010)],'kolory',K[b],8,x,z,y,kat=40,mac=M); toczone([(r*.66,.006),(r*.645,.0135),(0,.0135)],'kolory',K['biel' if b!='biel' else 'krem'],8,x,z,y,mac=M)
def szklanka(x,y,z,r=.032,h=.10): y-=.004; toczone([(r*.72,0),(r*.80,.012),(r,h),(r*.86,h),(r*.66,h*.5),(0,h*.5)],'szklo',None,6,x,z,y,kat=40)
def gz(x,y,z,r=.024,b='czern'): toczone([(r*1.05,-.004),(r*1.0,.004),(r*.5,.007),(r*.5,.015),(r,.024),(r*.75,.040),(0,.042)],*mk(b),6,x,z,y,kat=45)
def garnek(x,y,z,r=.13,h=.17,b=None,st=0,pokr=True):                 # garnek: denko, zawinięty rant, pokrywa schodząca do gałki, dwa pałąki przynitowane do ścianki
    y-=.004; m,c=mk(b); toczone([(r*.90,0),(r*.98,.014),(r,h-.022),(r*1.055,h-.012),(r*1.055,h)]+([(r*.93,h+.002),(r*.80,h+.026),(r*.22,h+.042),(0,h+.042)] if pokr else [(r*.96,h),(r*.92,h*.5),(0,h*.5)]),m,c,8,x,z,y,kat=35)
    if pokr: gz(x,y+h+.042,z,.024)
    M=prz(x,y+h*.74,z,st)
    for s in (-1,1): rurka([M((s*r*.84,0,-.05)),M((s*(r+.045),.012,-.042)),M((s*(r+.045),.012,.042)),M((s*r*.84,0,.05))],.012,'kolory',K['czern'],4,False)
def kopula(x,y,z,r=.15): y-=.004; toczone([(r*1.02,0),(r*1.18,.010),(r*1.18,.018),(r*1.0,.014)],'metal',None,8,x,z,y,kat=35); toczone([(r*1.0,.010),(r*1.03,.026),(r*.97,.034),(r*.93,r*.46),(r*.66,r*.80),(r*.22,r*.95),(0,r*.95)],'metal',41,8,x,z,y,kat=45); gz(x,y+r*.94,z,.022)
def butelka(x,y,z,b='granat',h=.30,r=.045,M=None): y-=.004*(M is None); m,c=mk(b); toczone([(r*.88,0),(r,.012),(r,h*.50),(r*.80,h*.62),(r*.36,h*.74),(r*.34,h*.90)],m,c,8,x,z,y,kat=42,mac=M); toczone([(r*.42,h*.86),(r*.46,h*.89),(r*.42,h),(0,h)],'kolory',K['krem'],6,x,z,y,mac=M)
def dzban(x,y,z,b='niebieski',h=.20,r=.075): y-=.004; m,c=mk(b); toczone([(r*.72,0),(r*.78,.010),(r,h*.32),(r*.90,h*.50),(r*.56,h*.74),(r*.60,h*.90),(r*.74,h),(r*.60,h*.98),(r*.46,h*.76),(0,h*.70)],m,c,8,x,z,y,kat=42); pasek([(x+r*.55,y+h*.92,z),(x+r*1.25,y+h*.90,z),(x+r*1.45,y+h*.62,z),(x+r*.86,y+h*.38,z)],.02,.018,m,c,.004)
def lampka(x,y,z,h=.17): y-=.004; toczone([(.044,0),(.046,.010),(.020,.018),(.013,.030),(.013,h*.5)],'metal',None,8,x,z,y,kat=35); toczone([(.058,h*.42),(.064,h*.42),(.036,h),(0,h*.97)],'swiatlo',None,8,x,z,y); toczone([(.060,h*.40),(.067,h*.41),(.064,h*.49),(.058,h*.48)],'kolory',K['piasek'],8,x,z,y)
def zlozone(x0,x1,y0,y1,z0,z1,b,M=None):                             # złożona tkanina: dwie warstwy z rowkiem zagięcia
    y0-=.004; h=y1-y0; q=lambda o,p=0:[(x1-o,z1-o-p),(x0+o,z1-o-p),(x0+o,z0+o),(x1-o,z0+o)]; loft([(y0,q(.020)),(y0+h*.16,q(0)),(y0+h*.40,q(0)),(y0+h*.50,q(.016)),(y0+h*.60,q(.002)),(y0+h*.84,q(.004)),(y1,q(.026))],'kolory',K[b],60,M)
def katL(px,pz,h,a=.055,g=.014,b=None,y0=0,wezel=True,stopka=False,gw=.12):   # noga z kątownika: narożnik na zewnątrz w (px,pz), nakładka węzła u góry, stopka na śrubie
    sx=1 if px>0 else -1; sz=1 if pz>0 else -1; m,c=mk(b); y1=y0+.03 if stopka else y0
    deska([(px-sx*x,pz-sz*z) for x,z in ((0,0),(a,0),(a,g),(g,g),(g,a),(0,a))],h-(y1-y0),m,c,0,lambda p:(p[0],y1+(h-(y1-y0))/2+p[2],p[1]))
    if stopka: toczone([(.030,0),(.030,.010),(.014,.016),(.014,.045)],m,41,6,px-sx*a*.42,pz-sz*a*.42,y0,kat=35)
    if wezel:
        deska([(.004,0),(-gw,0),(-gw,-.03),(-a*1.05,-gw*.95),(.004,-gw*.95)],.012,m,41,0,lambda p:(px+sx*p[0],y0+h+p[1]-.002,pz+sz*(.003+p[2])))
def blacha(w,d,y,h=.045,r=.035,b=None,luk=(0,0,0),M=None): warstwy(obrys(w/2,d/2,r,luk=luk),[(y-h,.016),(y-h+.008,0),(y-.010,0),(y,.010)],*mk(b),30,M)  # stalowy blat z zagiętym w dół rantem
def zlob(x0,x1,y0,y1,z,n,g=.03,mac=None,tyl=.02):   # żłobkowana płyta: jedna zamknięta bryła
    X=[]; s=(x1-x0)/n
    for i in range(n): X+=[(x0+s*(i+.03),z),(x0+s*(i+.22),z-g),(x0+s*(i+.78),z-g),(x0+s*(i+.97),z)]
    V=[(x,y,q) for x,f in X for y,q in ((y0,f),(y1,f),(y1,z+tyl),(y0,z+tyl))]
    if mac: V=[mac(v) for v in V]
    k=len(X); dodaj(V,[[4*i+a,4*i+(a+1)%4,4*i+4+(a+1)%4,4*i+4+a] for i in range(k-1) for a in range(4)]+[[3,2,1,0],[4*k-4,4*k-3,4*k-2,4*k-1]],'drewno',None,30,None); sloj()
def komora(x0,x1,z0,z1,y0,y1,dno,b=None,r=.06,g=.045,ukos=.03):      # komora zlewu: zawinięty rant, ścianki schodzą się ku dołowi, odpływ
    m,c=mk(b); w,d,cx,cz=(x1-x0)/2,(z1-z0)/2,(x0+x1)/2,(z0+z1)/2; O=[(a+cx,q+cz) for a,q in obrys(w,d,r)]; S=lambda o:odsun(O,o)
    loft([(y0,S(ukos+.03)),(y0+.03,S(ukos)),(y1-.075,S(.018)),(y1-.06,S(0)),(y1-.012,S(0)),(y1,S(.010)),(y1,S(g-.008)),(y1-.012,S(g)),(dno+.035,S(g+ukos)),(dno,S(g+ukos+.05))],m,c,35); toczone([(.032,0),(.028,.004),(0,.002)],'metal',42,8,cx,cz,dno)
def kran(x,y,z,h=.24,l=.18,zaw=True):
    toczone([(.034,-.004),(.034,.010),(.022,.018),(.020,.05)],'metal',None,8,x,z,y,kat=35); rurka([(x,y+.03,z),(x,y+h*.78,z),(x,y+h,z-l*.30),(x,y+h*.96,z-l*.80),(x,y+h*.76,z-l)],[.017,.017,.017,.016,.019],n=6)
    if zaw:
        for s,c in ((-1,'bordo2'),(1,'niebieski')):
            toczone([(.026,-.004),(.026,.008),(.013,.013),(.013,.034)],'metal',None,8,x+s*.125,z,y); [deska([(-.036,-.009),(.036,-.009),(.036,.009),(-.036,.009)],.015,'metal',None,0,lambda p,q=q:(x+s*.125+p[0]*cos(q)-p[1]*sin(q),y+.038+p[2],z+p[0]*sin(q)+p[1]*cos(q))) for q in (.4,.4+pi/2)]; toczone([(.014,.044),(.012,.052),(0,.054)],'kolory',K[c],6,x+s*.125,z,y)
def korpusC(x,z0,z1,P,b='biel',g=None,f=.02,kat=38): m,c=mk(b); deska(P,g,m,c,f,lambda p:(x-p[2],p[1],p[0]),kat)
def odlew(P,g,b,f=.02,x=0,kat=38,zw=None): m,c=mk(b); deska(P,g,m,c,f,lambda p:(x-p[2]*(zw(p[1]) if zw else 1),p[1],p[0]),kat)   # bryła o DOWOLNYM profilu bocznym [(z,y)…], szerokość g, zw(y): zwężenie

# ================= KUCHNIA GŁÓWNA =================
@mebel
def c_trzon():  # cecha: szeroki pulpit z gałkami pochylony do kucharza i gruby reling dookoła płyty
    warstwy(obrys(.40,.38,.03),[(0,.012),(.085,0)],'kolory',SZ); skrzynia(-.43,.43,.08,.80,-.395,.42,[(-.39,.39,.255,.645),(-.39,.39,.105,.235)],'kolory',K['biel'],r=.03)
    szuflada(-.39,.39,.105,.235,-.395,'kolory',K['biel'],None); muszla(0,.175,-.404,.13,K['szary3']); szuflada(-.39,.39,.255,.645,-.395,'kolory',K['biel'],None,wyp=.026)
    panel(-.23,.23,.31,.50,-.421,'szklo',.045); rekojesc(-.31,.31,.585,-.418,.017,.05)
    odlew([(-.35,.66),(-.415,.672),(-.462,.71),(-.462,.735),(-.425,.845),(-.35,.845)],.855,'biel',.008); n=np.array([0,.32,-.947]); v=np.array([0,.947,.32])
    for i in range(5): c=np.array([-.33+i*.165,.788,-.4445]); T=lambda p,c=c:tuple(c+np.array([1,0,0])*p[0]+v*p[2]+n*p[1]); toczone([(.047,-.004),(.047,.005),(.038,.009),(.032,.036),(0,.038)],'kolory',K['bordo'] if i!=2 else SZ,8,mac=T,kat=35); klocek(-.005,.005,.036,.042,0,.030,'kolory',K['krem'],T)
    blacha(.90,.86,.90,.06,.05,M=lambda p:(p[0],p[1],p[2]+.012))
    for sx in (-1,1):
        for z,r in ((-.18,.150),(.20,.125)): toczone([(r+.028,0),(r+.028,.007),(r+.004,.010)],'metal',42,8,sx*.205,z+.012,.899,kat=30); toczone([(r,.002),(r,.024),(r*.88,.032),(r*.46,.032),(r*.40,.024),(0,.024)],'kolory',SZ,8,sx*.205,z+.012,.899,kat=35)
@wisi
@mebel
def c_okap():   # cecha: kaptur opada łukiem jak dzwon, krawędzie zszyte grubymi szwami, od spodu trzy lampy w koszach
    R=lambda w,d,r:odsun(obrys(w,d,r),0); H=[(.20,1.98,1.08,.17),(.26,1.90,1.02,.16),(.40,1.50,.80,.14),(.56,1.10,.60,.12),(.72,.78,.47,.10),(.84,.58,.38,.08),(.90,.50,.35,.06)]
    loft([(.13,R(1.78,.90,.10)),(.04,R(1.86,.97,.13)),(0,R(1.88,.99,.14)),(0,R(1.96,1.06,.17)),(.03,R(1.98,1.08,.17)),*[(y,R(w,d,r)) for y,w,d,r in H]],'metal',None,38)
    warstwy(obrys(.45,.32,.05),[(.86,0),(1.28,0)],'metal'); [warstwy(obrys(.45,.32,.05),[(y,-.05),(y+.012,-.065),(y+.045,-.065),(y+.055,-.05)],'metal',41) for y in (.875,1.245)]
    for x in (-1.1,0,1.1):
        warstwy([(a+x,b) for a,b in obrys(.36,.13,.05)],[(.035,.018),(.075,0),(.135,0)],'swiatlo')
    for s in (-1,1): pasek([(-1.72,.115,s*1.088),(0,.115,s*1.093),(1.72,.115,s*1.088)],.055,.03,'listwa',None,.008)
@mebel
def c_kociol(): # cecha: kocioł uchylny zawieszony na dwóch słupach, z dziobkiem i kołem do przechylania
    for s in (-1,1):   # słupy: jednoczęściowe odlewy z szeroką stopą
        odlew([(-.36,0),(-.36,.045),(-.24,.085),(-.105,.16),(-.085,.52),(-.105,.70),(-.06,.765),(.06,.765),(.105,.70),(.085,.52),(.115,.16),(.25,.085),(.36,.045),(.36,0)],.105,'biel',.014,s*.385); toczone([(.045,-.18),(.045,-.06),(.062,-.055),(.062,.018),(.045,.026),(0,.028)],'metal',41,8,mac=lambda p,s=s:(s*(.437+p[1]),.655-p[0]*s,p[2]))
    pasek([(-.36,.055,.25),(.36,.055,.25)],.07,.05,'kolory',K['biel'])
    toczone([(.10,.17),(.21,.20),(.285,.30),(.305,.45),(.300,.70),(.335,.71),(.335,.755),(.30,.765),(.285,.72),(.24,.60),(0,.60)],'metal',None,8,kat=38); toczone([(.306,.44),(.318,.45),(.316,.53),(.304,.54)],'listwa',None,8)
    deska([(-.075,.765),(-.105,.70),(-.03,.60),(.03,.60),(.105,.70),(.075,.765)],.075,'metal',None,.012,lambda p:(p[0]*(1-.0),p[1]+(-p[2])*.35,p[2]-.318))  # dziobek
    toczone([(.30,.0),(.325,.008),(.325,.024),(.27,.055),(.09,.095),(0,.095)],'metal',41,8,0,.012,.757,kat=40); rurka([(-.075,.845,.012),(-.065,.92,.012),(.065,.92,.012),(.075,.845,.012)],.017,'kolory',K['czern'],6,False)
    toczone([(.030,-.02),(.030,.02),(.02,.028),(.02,.05)],'metal',41,8,mac=lambda p:(.385+p[0],.42+p[2],-.10-p[1])); kolo(lambda p:(.385+p[0],.42+p[2],-.175-p[1]),.115,'bordo2',.015,.05)
@mebel
def c_stol_metal():  # cecha: blat z podniesionym tyłem i nogi z kątownika z trójkątnymi nakładkami
    for sx in (-1,1):
        for sz in (-1,1): katL(sx*.755,sz*.31,.85)
    blacha(1.58,.69,.885,.05); deska([(-.79,.87),(.79,.87),(.79,.945),(.755,.975),(-.755,.975),(-.79,.945)],.026,'metal',None,.007,lambda p:(p[0],p[1],p[2]+.330)) 
    blacha(1.49,.604,.27,.035,.02)
    garnek(-.34,.27,0,.17,.24); garnek(.10,.27,.03,.15,.17,'cegla',25)
def W_skrz(x,y,z,w,h,d,b='piasek2'):     # drewniana albo tekturowa skrzynka z wyciętym uchwytem
    y-=.004; m,c=mk(b); O=[(a+x,q+z) for a,q in obrys(w,d,.012)]; loft([(y,odsun(O,.012)),(y+.012,odsun(O,.006)),(y+h-.006,O),(y+h,odsun(O,.005)),(y+h,odsun(O,.022)),(y+h*.62,odsun(O,.028))],m,c,30)
    if m[:3]=='c2-': ustaw(-1,[(u/uvm.KAFEL[m]).tolist() for u in uvm.rozwin(CZ[-1][0],CZ[-1][1],30,np.array([0,1.,0]))])   # sploty zawsze poziomo
    przod([(.0,okt(.055,.016,x,y+h*.76,.010)),(.004,okt(.055,.016,x,y+h*.76,.010))],'czern',z-d-.0005+.003)
@mebel
def c_stol_roboczy():  # cecha: gruby kloc z klejonych listew na ramie, szuflada na wałek i ścierka przez reling
    rama(.735,.30,.60,.775,a=.095,g=.03,luk=.03,kop=.03,boki='tlr'); skrzynia(-.645,.645,.60,.775,-.30,-.02,[(-.56,-.06,.625,.755),(.06,.56,.625,.755)],gr=.026); [szuflada(a,b,.625,.755,-.30) for a,b in ((-.56,-.06),(.06,.56))]
    n=5; [warstwy([(x-.80+.16+i*.32,z) for x,z in obrys(.1595,.35,.012 if 0<i<n-1 else .02)],[(.775,.014),(.79,0),(.865,0),(.88,.012)],'drewno' if i%2==0 else 'kolory',None if i%2==0 else K['miod'],30) for i in range(n)]
    for z in (-.20,0,.20): pasek([(-.70,.215,z),(.70,.215,z)],.03,.12)
    for s in (-1,1): pasek([(s*.70,.185,-.27),(s*.70,.185,.27)],.05,.03)
    toczone([(.13,0),(.14,.010),(.20,.12),(.215,.125),(.21,.15),(.185,.145),(.12,.04),(0,.035)],'kolory',K['krem'],8,-.34,0,.23,kat=38)
    toczone([(.012,-.25),(.026,-.24),(.024,-.17),(.014,-.16),(.047,-.148),(.050,0),(.047,.148),(.014,.16),(.024,.17),(.026,.24),(.012,.25)],'kolory',K['krem'],8,mac=lambda p:(lambda q:(.12+q[0]*.97+q[2]*.24,q[1],-.02+q[2]*.97-q[0]*.24))(os_x(0,.921,0)(p)),kat=40)
@mebel
def c_zlew_kuchenny():  # cecha: dwie głębokie komory wiszące w ramie, syfony schodzą się w jedną rurę do podłogi
    for sx in (-1,1):
        for sz in (-1,1): katL(sx*.786,sz*.29,.86,wezel=False)
    for a,b in ((-.795,-.012),(.012,.795)): komora(a,b,-.345,.235,.56,.905,.645,None,.05,.045,.05)
    klocek(-.016,.016,.80,.895,-.33,.22,'metal',41); deska([(-.795,.80),(.795,.80),(.795,1.17),(.745,1.23),(-.745,1.23),(-.795,1.17)],.03,'metal',None,.009,lambda p:(p[0],p[1],p[2]+.330)); klocek(-.78,.78,.86,.90,.225,.325,'metal')
    kran(0,.899,.275,.27,.24)
    for s in (-1,1): toczone([(.055,.53),(.055,.545),(.034,.555),(.034,.575)],'metal',41,8,s*.40,-.055,0,kat=35); rurka([(s*.40,.555,-.055),(s*.40,.44,-.055),(s*.32,.38,-.055),(0,.38,-.055)],.028,'metal',42,6)
    toczone([(.040,.33),(.046,.34),(.046,.43),(.040,.44)],'metal',41,8,0,-.055,0); rurka([(0,.34,-.055),(0,.03,-.055)],.030,'metal',42,6); toczone([(.07,0),(.07,.012),(.045,.03),(.034,.032)],'metal',41,8,0,-.055)
    for z in (-.268,.268): pasek([(-.776,.135,z),(.776,.135,z)],.045,.022,'metal',None,.005)
    klocek(-.775,.775,.139,.1525,-.265,.265,'metal'); toczone([(.125,0),(.135,.010),(.165,.180),(.178,.185),(.176,.207),(.158,.205),(.125,.055),(0,.045)],'kolory',K['niebieski'],8,-.55,0,.148,kat=38)
def regal_st(w,h,d,Y):                         # cecha: słupki z kątownika z nakładkami przy każdej półce, z tyłu krzyżulec
    for sx in (-1,1):
        for sz in (-1,1): katL(sx*(w/2-.004),sz*(d/2-.004),h,.05,.012,wezel=False)
    for y in Y:
        warstwy(obrys(w/2-.011,d/2-.011,.012),[(y-.042,.014),(y-.034,0),(y-.006,0),(y,.008)],'metal',None,30)
        for sx in (-1,1):
            for sz in (-1,1): deska([(0,.03),(-.09,-.002),(-.09,-.045),(-.052,-.075),(0,-.075)],.011,'metal',41,0,lambda p,sx=sx,sz=sz,y=y:(sx*(w/2-.001+p[0]),y+p[1],sz*(d/2+.0005+p[2])))
    for s in (-1,1): pasek([(-s*(w/2-.05),Y[0]+.05,d/2-.036+.007*s),(s*(w/2-.05),Y[-1]-.08,d/2-.036+.007*s)],.032,.008,'metal',42,.002)
@mebel
def c_regal_metal():
    regal_st(1.2,1.9,.46,(.17,.70,1.22,1.82)); garnek(-.31,.17,0,.17,.28); garnek(.22,.17,0,.17,.19,'cegla',20)
    garnek(0,.70,0,.18,.26,'krem',-15)
    W_skrz(-.31,1.22,0,.20,.22,.16,'c2-plecionka'); garnek(.24,1.22,0,.17,.21)
@mebel
def c_wydawka():  # cecha: wygięty pałąk, z którego wiszą trzy lampy grzejne wprost nad talerzami
    warstwy(obrys(.83,.29,.03),[(0,.012),(.085,0)],'kolory',SZ); D=[(-.83,-.012,.13,.755),(.012,.83,.13,.755)]; skrzynia(-.87,.87,.08,.825,-.31,.32,D,'kolory',K['biel'])
    for i,(a,b,c,d) in enumerate(D): szuflada(a,b,c,d,-.31,'kolory',K['biel'],None); przod([(-.002,odsun(okt((b-a)/2-.07,.23,(a+b)/2,.44,.05),0)),(.008,okt((b-a)/2-.07,.23,(a+b)/2,.44,.05)),(.012,odsun(okt((b-a)/2-.07,.23,(a+b)/2,.44,.05),.02))],'biel',-.320); listewka((b-.045) if i==0 else a+.045,.45,-.320,.11,K['szary3'])
    blacha(1.80,.71,.885,.075,.05,luk=(.012,0,0))
    rurka([(-.80,.87,.22),(-.80,1.36,.20),(-.74,1.47,.10),(-.62,1.50,-.02),(.62,1.50,-.02),(.74,1.47,.10),(.80,1.36,.20),(.80,.87,.22)],.024,n=6)
    for x in (-.52,0,.52):
        rurka([(x,1.49,-.02),(x,1.40,-.02)],.010,'kolory',SZ,5); toczone([(.135,1.215),(.140,1.222),(.115,1.30),(.060,1.36),(.034,1.375),(.030,1.415),(0,1.418)],'kolory',K['cegla'],8,x,-.02,0,kat=38); toczone([(.125,1.218),(.055,1.185),(0,1.18)][::-1],'swiatlo',None,8,x,-.02,0)
        kopula(x,.884,-.03,.150)
@mebel
def c_zmywarka():  # cecha: kaptur ze ściętym czołem wisi na tylnym słupie, podnosi go wielka rama uchwytu
    warstwy(obrys(.31,.31,.03),[(0,.012),(.085,0)],'kolory',SZ); skrzynia(-.355,.355,.08,.79,-.345,.355,[(-.31,.31,.12,.56)],'kolory',K['biel']); szuflada(-.31,.31,.12,.56,-.345,'kolory',K['biel'],None); listewka(.245,.34,-.356,.09,K['szary3'])
    odlew([(-.33,.58),(-.352,.592),(-.385,.625),(-.385,.645),(-.355,.755),(-.33,.755)],.70,'szary1',.008); n=np.array([0,.28,-.96]); v=np.array([0,.96,.28])
    zegar(-.18,.69,-.368,.052,140); pokretlo(.18,.69,-.366,'bordo',.036,30)
    blacha(.74,.74,.855,.07,.05); warstwy(obrys(.30,.29,.04),[(.85,0),(.875,0)],'kolory',SZ)
    odlew([(-.325,.875),(-.335,.89),(-.335,1.16),(-.27,1.36),(-.15,1.46),(.05,1.49),(.24,1.47),(.30,1.38),(.30,.89),(.29,.875)],.66,'biel',.035); klocek(-.342,.342,.883,.915,-.345,.305,'metal',41)
    odlew([(.29,.85),(.29,1.56),(.32,1.60),(.375,1.60),(.375,.85)],.15,None,.010)
    for s in (-1,1): toczone([(.030,-.012),(.030,.012),(.018,.022),(0,.022)],'metal',41,8,mac=lambda p,s=s:(s*(.338+p[1]),1.16-s*p[0],.10+p[2])); pasek([(s*.360,1.16,.10),(s*.366,1.10,-.10),(s*.366,1.02,-.385)],.03,.016,'metal',None,.004)
    rurka([(-.375,1.02,-.385),(.375,1.02,-.385)],.019,'kolory',SZ,6)
@mebel
def c_wozek_kelnerski():  # cecha: boki z jednej wygiętej rury, wyższej tam, gdzie się pcha; tace z rantem
    def taca(y): warstwy(obrys(.395,.215,.04),[(y-.028,.012),(y-.016,0),(y+.028,-.004),(y+.034,.004),(y+.030,.016),(y,.022)],'drewno',None,30)
    for s,h in ((-1,.86),(1,.97)): rurka([(s*.38,.12,-.20),(s*.40,h-.09,-.205),(s*.415,h,-.13),(s*.415,h,.13),(s*.40,h-.09,.205),(s*.38,.12,.20)],.017,n=6)
    for y in (.25,.68): taca(y)
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.38,sz*.20,.05,.13)
    kopula(-.18,.68,0,.135); toczone([(.058,0),(.062,.010),(.095,.055),(.090,.10),(.050,.135),(.040,.135)],'kolory',K['krem'],8,.16,.03,.68,kat=42); toczone([(.052,.130),(.050,.142),(0,.156)],'kolory',K['krem'],8,.16,.03,.68); gz(.16,.835,.03,.016,'bordo'); rurka([(.085,.735,-.0),(.045,.765,-.02),(.015,.825,-.03)],[.024,.017,.013],'kolory',K['krem'],6); pasek([(.225,.795,.045),(.29,.79,.055),(.295,.745,.055),(.245,.715,.05)],.018,.016,'kolory',K['krem'],.004)
    [talerz(-.17,.252+i*.012,0,.125,'niebieski') for i in range(3)]; zlozone(.05,.31,.248,.335,-.13,.13,'cegla')
@mebel
def c_regal_win():  # cecha: skośna krata, butelki leżą w rombach po kilka
    for s in (-1,1): deska([(-.20,0),(-.20,1.76),(-.15,1.86),(.20,1.86),(.20,0),(.12,0),(.08,.045),(-.08,.045),(-.12,0)],.045,'drewno',None,.007,lambda p,s=s:(s*.565-p[2],p[1],p[0]))
    klocek(-.545,.545,.08,1.85,.165,.185,'drewno'); blat(obrys(.60,.205,.03,luk=(.012,0,0)),1.85,1.90); klocek(-.545,.545,.06,.10,-.18,.17,'drewno'); deska([(-.545,.10),(-.545,.02),(-.44,.02),(-.38,.05),(.38,.05),(.44,.02),(.545,.02),(.545,.10)],.022,'listwa',None,.005,lambda p:(p[0],p[1],p[2]-.178))
    U,V0,H=.2725,.10,1.75/6
    for m in range(-1,8):     # listwy kraty: u±v=2m, przycięte do wnętrza
        for sg in (1,-1):
            c=2*m-(0 if sg>0 else 4); f=lambda v:(c-v) if sg>0 else (c+v); vs=sorted((max(0,min(6,(c-2) if sg>0 else (-2-c))),max(0,min(6,(c+2) if sg>0 else (2-c)))))
            if vs[1]-vs[0]<.5: continue
            a,b=[np.array([f(v)*U,V0+v*H]) for v in vs]; d=(b-a)/np.linalg.norm(b-a); q=np.array([-d[1],d[0]])*.012; dodaj([(*(p+s*q),z) for z in (-.165+(.004 if sg>0 else 0),.17) for p,s in ((a,-1),(b,-1),(b,1),(a,1))],[[3,2,1,0],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]] if sg*1>0 else [[3,2,1,0],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],'drewno',None,20)
    r=.052; k=r*1.58; B=('granat','bordo','piasek2'); q=0
    for u,v,n in ((0,1,3),(-1,2,1),(1,2,1),(0,3,1),(-1,4,3),(1,4,1),(0,5,1)):
        x,y=u*U,V0+(v-1)*H
        for dx,dy in ((0,k),(-r*1.13,k+r*1.20),(r*1.13,k+r*1.20))[:n]: butelka(0,0,0,B[(q)%3],.33,r,M=lambda p,x=x+dx,y=y+dy:(x+p[0],y+p[2],.15-p[1])); q+=1
@mebel
def c_beczka():  # cecha: beczka leży na kozłach, kran od przodu i miska pod nim
    P=lambda t:float(np.interp(abs(t),(0,.17,.30),(.28,.259,.215))); T=lambda p:(p[0],.578+p[2],-p[1]); toczone([(P(.30)-.03,-.27),(P(.30)-.025,-.30),(P(.30),-.30),(P(.17),-.17),(P(0),0),(P(.17),.17),(P(.30),.30),(P(.30)-.025,.30),(P(.30)-.03,.27),(0,.27)],'drewno',None,8,mac=T,kat=32)
    Q,F,*_=CZ[-1]; Q=np.asarray(Q,float); U=[]   # klepki: każda z innej deski (bez sęków w rzędzie), słój wzdłuż beczki; dna z desek pionowych
    for f in F:
        n=_norm(Q,f); dno=abs(n[2])>.75; L=uvm._rzut2(Q[f],n,np.array([0,1.,0]) if dno else np.array([0,0,1.])); a=int(round((math.atan2(n[1],n[0])+pi)/(pi/4)))%8; x=0 if dno else (L[:,0].max()+L[:,0].min())/2; U.append([((.5 if dno else (.125,.375,.875)[a*2%3])+(u-x)/1.2,w/1.2+(0 if dno else a*.37%1)) for u,w in L])
    ustaw(-1,U)
    for a in (-.285,-.12,.075,.24): toczone([(P(a)-.004,a-.002),(P(a)+.010,a),(P(a+.045)+.010,a+.045),(P(a+.045)-.004,a+.047),(P(a)-.004,a-.002)],'metal',42,8,mac=T)
    for z in (-.17,.17):   # kozioł z wycięciem na beczkę
        deska([(-.29,0),(-.20,0),(-.15,.13),(.15,.13),(.20,0),(.29,0),(.245,.42),(.205,.44),(.115,.345),(-.115,.345),(-.205,.44),(-.245,.42)],.065,'drewno',None,.010,lambda p,z=z:(p[0],p[1],p[2]+z))
    for s in (-1,1): pasek([(s*.215,.16,-.24),(s*.215,.16,.24)],.06,.035)
    toczone([(.040,-.03),(.040,.012),(.024,.02),(.024,.085),(.030,.09),(.028,.11),(0,.112)],'metal',None,8,mac=lambda p:(p[0],.443+p[2],-.27-p[1]),kat=35); rurka([(0,.443,-.345),(0,.388,-.345)],.017,'metal',None,6); toczone([(.012,.02),(.012,.05),(.02,.055)],'metal',None,6,0,-.345,.443); deska([(-.045,-.010),(.045,-.010),(.055,.012),(-.055,.012)],.018,'listwa',None,.004,lambda p:(p[0],.508+p[1],p[2]-.345))
@mebel
def c_regal_naczyn():  # cecha: kredens z głębszą szafką u dołu; talerze stoją na sztorc za listwą, kubki wiszą na hakach
    rama(.565,.21,.09,.145,a=.075,luk=.018,kop=.02,cof=.004); D=[(-.55,-.008,.175,.655),(.008,.55,.175,.655)]; skrzynia(-.585,.585,.145,.69,-.215,.225,D); [(szuflada(*D[i],-.215,uch=u),[drzwi_pion(k) for k in range(len(CZ)-6,len(CZ)) if CZ[k][2]=='drewno' and np.ptp(np.asarray(CZ[k][0])[:,2])<.05 and np.ptp(np.asarray(CZ[k][0])[:,0])>.4 and CZ[k][3] is None]) for i,u in enumerate(('pion','pionl'))]; blat(obrys(.60,.235,.03,luk=(.012,0,0)),.685,.74)
    for s in (-1,1): deska([(.05-.17,.735),(-.045,.86),(-.06,1.05),(-.115,1.14),(-.115,1.80),(-.08,1.845),(.215,1.845),(.215,.735)],.04,'drewno',None,.007,lambda p,s=s:(s*.545-p[2],p[1],p[0]))
    klocek(-.53,.53,.735,1.84,.195,.215,'drewno'); blat([(x,z+.045) for x,z in obrys(.595,.185,.03,luk=(.010,0,0))],1.84,1.90)
    for y in (1.16,1.50): klocek(-.527,.527,y,y+.03,-.105,.20,'drewno'); deska([(-.527,-.022),(.527,-.022),(.527,.022),(-.527,.022)],.016,'drewno',None,.005,lambda p,y=y:(p[0],y+.013+p[1],p[2]-.108))
    for i in range(3): x=-.32+i*.32; talerz(0,0,0,.135,('biel','niebieski')[i%2],M=lambda p,x=x:(x+p[0],1.637+p[2]*.96+p[1]*.28,.125-p[1]*.96+p[2]*.28))
    for i in range(3):   # kubki stoją na półce
        b=('krem','cegla','krem','niebieski')[i]; x=-.32+i*.31; m=lambda p,x=x:(x+p[0],1.261+p[1],.0+p[2]); toczone([(.042,-.075),(.052,-.065),(.058,.045),(.048,.045),(.044,-.03),(0,-.03)],'kolory',K[b],8,mac=m,kat=38); pasek([(x+.040,1.286,0),(x+.095,1.286,0),(x+.095,1.226,0),(x+.040,1.216,0)],.016,.014,'kolory',K[b],.003)
    toczone([(.075,0),(.080,.010),(.135,.10),(.142,.12),(.128,.12),(.08,.04),(0,.035)],'kolory',K['cegla'],8,-.26,.02,.74,kat=38); garnek(.27,.74,.04,.12,.13,'krem')
@mebel
def c_piec_cukierniczy():  # cecha: trzy osobne komory ustawione jedna na drugiej, każda z klapą opadającą w dół
    for sx in (-1,1):
        for sz in (-1,1): katL(sx*.43,sz*.36,.24,.06,gw=.10)
    for z in (-.325,.325): pasek([(-.40,.205,z),(.40,.205,z)],.045,.02,'metal',None,.004)
    for i in range(3):
        y=.235+i*.465; klocek(-.42,.42,y-.019,y+.019,-.345,.35,'kolory',SZ); O=obrys(.465,.40,.05); warstwy(O,[(y,.014),(y+.016,0),(y+.432,0),(y+.452,.016)],'kolory',K['biel'],32)
        przod([(-.004,okt(.335,.175,-.09,y+.225,.03)),(.006,okt(.335,.175,-.09,y+.225,.03))],'czern',-.40); O=okt(.325,.165,-.09,y+.225,.028); przod([(.003,O),(.026,O),(.036,odsun(O,.018))],'biel',-.40)
        panel(-.30,.12,y+.13,y+.265,-.436,'szklo',.03); rekojesc(-.36,.18,y+.335,-.434,.016,.045)
        pokretlo(.355,y+.30,-.40,'bordo',.040,-30+i*40)
    toczone([(.10,1.60),(.10,1.635),(.075,1.65),(.075,1.70),(.09,1.705),(.09,1.725),(0,1.725)],'metal',41,8,.18,.18,0,kat=35)
@mebel
def c_mikser():  # cecha: kolumna i głowica odlane w jednym łuku, dzieża trzyma się w widełkach na ramieniu
    deska([(-.20,-.31),(.20,-.31),(.245,-.22),(.17,.02),(.17,.26),(.13,.31),(-.13,.31),(-.17,.26),(-.17,.02),(-.245,-.22)],.075,'kolory',K['biel'],.016,lambda p:(p[0],.0375-p[2],p[1]))
    odlew([(.07,.07),(.105,.20),(.075,.46),(.06,.72),(.0,.80),(-.16,.815),(-.27,.835),(-.30,.90),(-.285,1.00),(-.20,1.085),(-.02,1.13),(.15,1.10),(.265,.98),(.295,.80),(.27,.50),(.275,.20),(.30,.07)],.26,'biel',.036,kat=42,zw=lambda y:.80+.32*max(0,min(1,(y-.55)/.35)))
    toczone([(.09,.10),(.095,.108),(.085,.125),(.13,.165),(.185,.28),(.198,.405),(.215,.41),(.215,.432),(.195,.43),(.17,.29),(0,.24)],'metal',None,8,0,-.115,0,kat=40)
    odlew([(.10,.30),(.070,.31),(.070,.36),(.10,.40)],.11,'biel',.006); [pasek([(s*.05,.335,.05),(s*.215,.335,.04),(s*.232,.335,-.08),(s*.222,.335,-.15)],.04,.022,'metal',41,.004) for s in (-1,1)]
    toczone([(.075,.735),(.075,.80),(.062,.83)],'metal',None,8,0,-.115,0); rurka([(0,.74,-.115),(0,.62,-.115)],.02,'metal',None,6); pasek([(-.008,.645,-.115),(-.115,.55,-.115),(-.105,.42,-.115),(0,.36,-.115),(.105,.42,-.115),(.115,.55,-.115),(.008,.645,-.115)],.02,.02,'metal',41,.004) 
    pokretlo(0,.955,-.292,'bordo',.042,20)
@mebel
def c_worki():  # cecha: z przodu worek otwarty, z wywiniętym brzegiem i mąką; za nim dwa zawiązane
    q=[2*pi*i/10 for i in range(10)]
    def worek(M,k,R,F=1): loft3([[M((cos(a)*r*(1+w*cos(2*a+.6)),y+(.012*sin(3*a) if 0<j<len(R)-1 else 0),sin(a)*r*.86*(1+w*cos(2*a+.6)))) for a in q[::-1]] for j,(y,r,w) in enumerate(R)],'kolory',K[k],48)
    Z=[(0,.155,.04),(.045,.205,.05),(.17,.222,.03),(.30,.200,.0),(.395,.135,.04),(.445,.060,.0),(.462,.056,.0),(.50,.095,.12),(.545,.118,.18),(.535,.05,.0)]
    for M,k in ((prz(-.225,0,.13,20),'piasek'),(prz(.225,0,.14,-50),'piasek2')): worek(M,k,Z); torus(lambda p,M=M:M((p[0],.452+p[1],p[2])),.058,.013,'cegla',8)
    M=prz(.0,0,-.17,75); worek(M,'piasek',[(0,.13,.05),(.04,.172,.06),(.13,.182,.03),(.215,.168,.02),(.195,.190,.02),(.215,.205,.02),(.255,.196,.02),(.268,.172,.02),(.245,.150,.02),(.222,.146,.02)]); loft3([[M((cos(a)*r,y,sin(a)*r*.86)) for a in q[::-1]] for y,r in ((.20,.15),(.235,.150),(.275,.075),(.28,.02))],'kolory',K['papier'],60)
    rurka([M((.02,.27,.02)),M((.10,.36,.12))],.014,'drewno',None,6); 
def jaks(id,wz,sk=1,**k): return jak(id,wz,sk=(sk,sk,sk) if not hasattr(sk,'__len__') else sk,**k)
jaks('c_kuchenka','w_kuchenka',(1,.97,1))
@mebel
def c_waga():  # cecha: wielka tarcza na smukłym odlewie rozszerzającym się w stopę, platforma ze stalową płytą
    warstwy([(x,z-.03) for x,z in obrys(.285,.32,.06)],[(0,.02),(.02,0),(.085,0),(.105,.012)],'kolory',K['szalwia'],32); warstwy([(x,z-.10) for x,z in obrys(.25,.235,.04)],[(.10,-.004),(.125,-.004),(.133,.006)],'metal',None,30)
    deska([(-.17,.07),(-.15,.13),(-.075,.22),(-.050,.50),(-.062,.78),(.062,.78),(.050,.50),(.075,.22),(.15,.13),(.17,.07)],.11,'kolory',K['szalwia'],.016,lambda p:(p[0],p[1],p[2]+.235))
    toczone([(.10,-.06),(.18,-.055),(.212,-.025),(.212,.045),(.19,.056)],'kolory',K['szalwia'],8,mac=Fz(.235,0,.945),kat=35); zegar(0,.945,.180,.178,70); rurka([(-.13,.60,.170),(.13,.60,.170)],.016,'metal',None,6)
@mebel
def c_chlodnia():  # cecha: ściany z grubych paneli w stalowych narożnikach, drzwi na dwóch pasowych zawiasach z wielką dźwignią, próg-pochylnia
    warstwy([(x,z+.05) for x,z in obrys(1.08,1.03,.06)],[(0,.02),(.09,0)],'kolory',K['szary3']); warstwy([(x,z+.05) for x,z in obrys(1.12,1.06,.09)],[(.08,.01),(.10,0),(2.02,0),(2.07,.04)],'kolory',K['biel'],32)
    for sx in (-1,1):
        for z in (-1.012,1.112): klocek(sx*1.02-.035,sx*1.02+.035,.10,2.02,z-.012,z+.012,'metal',41)
    O=okt(.54,.93,-.12,1.04,.03,.10); ramka([(-.02,O),(.055,odsun(O,-.012)),(.055,odsun(O,-.055)),(.035,odsun(O,-.075)),(-.01,odsun(O,-.075))],None,-1.01,30); przod([(.018,odsun(O,-.01)),(.022,O)],'czern',-1.01); przod([(.02,odsun(O,.006)),(.085,odsun(O,.004)),(.115,odsun(O,.045))],'krem',-1.01); 
    przod([(.112,okt(.33,.62,-.12,1.08,.08)),(.122,okt(.33,.62,-.12,1.08,.08)),(.130,odsun(okt(.33,.62,-.12,1.08,.08),.03))],'krem',-1.01)
    for y in (.42,1.66): deska([(-.80,-.055),(-.66,-.055),(-.62,-.032),(-.28,-.026),(-.24,0),(-.28,.026),(-.62,.032),(-.66,.055),(-.80,.055)],.026,'metal',42,.006,lambda p,y=y:(p[0],y+p[1],p[2]-1.135)); klocek(-.80,-.69,y-.05,y+.05,-1.13,-1.0,'metal',42)
    deska([(-.05,-.13),(.05,-.13),(.06,-.05),(.05,.13),(-.05,.13),(-.06,.0)],.03,'metal',41,.007,lambda p:(.29+p[0],1.05+p[1],p[2]-1.14)); pasek([(.29,1.11,-1.15),(.29,1.10,-1.20),(.275,.98,-1.205),(.25,.80,-1.195)],.03,.034,'metal',None,.007,H=[.04,.05,.04,.03]); klocek(.40,.50,1.00,1.10,-1.13,-1.05,'metal',42)
    zegar(.76,1.50,-1.008,.13,200)
    odlew([(-.20,2.05),(-.20,2.10),(-.13,2.30),(-.05,2.35),(.56,2.35),(.66,2.28),(.66,2.05)],.86,'krem',.02,-.12)
    for i in range(3): klocek(-.46,.22,-.012,.012,-.012,.006,'kolory',K['szary3'],lambda p,i=i:(p[0],2.135+i*.055+p[1],-.195+i*.019+p[2]))
    odlew([(-1.10,0),(-1.10,.012),(-1.02,.085),(-1.0,.085),(-1.0,0)],1.02,'szary2',.003,-.12)
@mebel
def c_winda_kuchenna():  # cecha: szeroka lada z okienkiem, nad nią węższy szyb do stropu; drzwiczki gilotynowe idą po dwóch szynach
    warstwy([(x,z+.03) for x,z in obrys(.72,.48,.03)],[(0,.01),(.10,0)],'listwa'); warstwy([(x,z+.03) for x,z in obrys(.74,.495,.05)],[(.09,0),(.80,0)],'kolory',K['krem']); [przod([(-.003,okt(.29,.25,x,.44,.05)),(.012,okt(.29,.25,x,.44,.05)),(.018,odsun(okt(.29,.25,x,.44,.05),.02))],'krem',-.465) for x in (-.345,.345)]
    warstwy([(x,z+.0) for x,z in obrys(.77,.53,.06,luk=(.012,0,0))],[(.79,.03),(.82,.004),(.86,0),(.885,.014)],'lastryko',None,30)
    odlew([(-.37,.87),(-.37,2.42),(-.30,2.52),(-.30,3.28),(.525,3.28),(.525,.87)],1.22,'krem',.02); warstwy([(x,z+.11) for x,z in obrys(.63,.43,.05)],[(3.18,0),(3.20,-.03),(3.28,-.03),(3.30,-.018)],'metal',41)
    O=okt(.43,.55,0,1.47,.02,.06); ramka([(-.016,O),(.060,odsun(O,-.004)),(.060,odsun(O,-.06)),(.045,odsun(O,-.075)),(-.006,odsun(O,-.075))],None,-.37,30); przod([(.003,odsun(O,-.004)),(.005,odsun(O,.0))],'szary3',-.37)
    for s in (-1,1): klocek(s*.415-.012,s*.415+.012,.93,2.0,-.425,-.37,'metal',42)
    D=okt(.40,.245,0,1.745,.012,.03); przod([(-.004,D),(.040,D),(.048,odsun(D,.012))],None,-.37); przod([(.046,okt(.31,.15,0,1.765,.02)),(.054,odsun(okt(.31,.15,0,1.765,.02),.01))],41,-.37); rekojesc(-.17,.17,1.545,-.418,.014,.035,'listwa')
    toczone([(.17,0),(.195,.010),(.195,.018),(.165,.014)],'metal',None,8,0,-.43,.885,splaszcz=.55); toczone([(.165,.010),(.160,.05),(.115,.135),(.035,.165),(0,.165)],'metal',41,8,0,-.43,.885,kat=50,splaszcz=.55); gz(0,1.048,-.43,.022)
    klocek(.535,.605,1.30,1.62,-.388,-.366,'metal',41); [pokretlo(.57,y,-.388,b,.024) for y,b in ((1.54,'krem'),(1.40,'bordo2'))]
    n=6; P=[(cos(pi*i/n)*.30,2.64+sin(pi*i/n)*.30) for i in range(n+1)]; Pq=[(x,y-.03) for x,y in P[:1]]+P+[(P[-1][0],P[-1][1]-.03)]; przod([(-.004,Pq),(.028,Pq),(.036,odsun(Pq,.012)),(.036,odsun(Pq,.034)),(.014,odsun(Pq,.036))],None,-.30,30); przod([(.006,odsun(Pq,.030)),(.019,odsun(Pq,.032))],'biel',-.30)
    [klocek(-.008,.008,.19,.235,-.324,-.312,'kolory',SZ,lambda p,a=a:(p[0]*cos(a)-p[1]*sin(a),2.645+p[0]*sin(a)+p[1]*cos(a),p[2])) for a in (-1.1,-.55,0,.55,1.1)]; a=.45; klocek(-.012,.012,-.02,.20,-.330,-.316,'kolory',K['bordo'],lambda p:(p[0]*cos(a)-p[1]*sin(a),2.645+p[0]*sin(a)+p[1]*cos(a),p[2])); toczone([(.03,-.0),(.026,.012),(0,.014)],'metal',None,8,mac=Fz(-.322,0,2.645))

# ================= STOŁY =================
def wsp(P,z=1): return [(a,b*z) for a,b in P]
def obrus(w,d,y,zw=.21,b='c2-obrus',r=.09,rog=.055,cof=.012):            # obrus: ostre, opuszczone rogi, między nimi krawędź lekko wciągnięta pod blat
    O=obrys(w/2,d/2,r); R=[abs(x)>w*.28 and abs(z)>d*.28 for x,z in O]; H=odsun(O,cof); G=[(x*1.045,z*1.045) if q else h for (x,z),h,q in zip(O,H,R)]
    RB=[(x,y-zw-(rog if q else 0)+(0 if q else .012*sin(5*x+3*z)),z) for (x,z),q in zip(G,R)]   # płótno ma grubość: od spodu jest puste aż pod blat
    loft3([[(x,y-.034,z) for x,z in odsun(O,.012)],[(x*.978,h,z*.978) for x,h,z in RB],[(x,y-zw-(rog if q else 0)+(.0 if q else .012*sin(5*x+3*z)),z) for (x,z),q in zip(G,R)],[(x*(1.02 if q else 1),y-zw*.45,z*(1.02 if q else 1)) for (x,z),q in zip(O,R)],[(x,y-.014,z) for x,z in O],[(x,y,z) for x,z in odsun(O,.022)]],b,None,62)
    s=uvm.KAFEL[CZ[-1][2]]; P,F,*_=CZ[-1]; m=len(O); L=np.r_[0,np.cumsum([math.dist(O[i],O[(i+1)%m]) for i in range(m)])]; U=[]   # wierzch z płaskiego płótna, opadający brzeg to jeden pas dookoła: splot się nie rozciąga
    for f in F:
        if len(f)==m: U.append([(P[v][0]/s+.5,P[v][2]/s+.565) for v in f]); continue
        kk=[v%m for v in f]; kk=[m if q==0 and m-1 in kk else q for q in kk]; U.append([(L[q]/s,.225-(y-float(P[v][1])-(.022 if v//m==5 else 0)+(.012 if v//m<2 else 0))/s) for q,v in zip(kk,f)])
    ustaw(-1,U)
def osm(R): O=[(cos(pi*(i+.5)/4)*R,sin(pi*(i+.5)/4)*R) for i in range(8)]; return O if abs(odsun(O,.05)[0][0])<abs(O[0][0]) else O[::-1]   # ośmiokąt w orientacji jak obrys
def krzyzak(r,h,b=.045,g=.05,n=4,a0=pi/4,m='drewno',top=None):       # stopa słupa: ramiona z jednej deski, wyższe przy słupie
    for i in range(n): a=a0+2*pi*i/n; c,q=cos(a),sin(a); deska([(.0,.036+.004*i),(r*.62,.025),(r*.72,0),(r,0),(r,.035),(r*.80,.065),(r*.35,h*.55),(.02,h-.004*i),(0,h-.004*i)],g,m,None,.008,lambda p,c=c,q=q:(c*p[0]-q*p[2],p[1],q*p[0]+c*p[2])); sloj((c,0,q))
jaks('c_stol4','w_stol',(1.02,1,1.02))
@mebel
def c_stol_nakryty():  # cecha: obrus opada w ostre rogi, każdy talerz ma swoją szklankę
    rama(.355,.355,.585,.69,a=.075,luk=.03,kop=.045); blat(obrys(.43,.43,.10),.68,.75); obrus(.89,.89,.758,b='c2-obrus')
    for i in range(4): a=i*pi/2; c,q=cos(a),sin(a); talerz(q*.27,.758,-c*.27,.115); szklanka(q*.27+c*.165-q*.06,.758,-c*.27+q*.165+c*.06,.034,.105)
    lampka(0,.758,0)
@mebel
def c_stol2():  # cecha: jedna toczona noga na krzyżaku, stolik na dwoje
    krzyzak(.29,.20); toczone([(.050,.10),(.058,.17),(.040,.20),(.050,.32),(.052,.44),(.034,.60),(.050,.625),(.050,.65),(.13,.665),(.16,.70)],'drewno',None,8); sloj(); blat(obrys(.32,.32,.11),.685,.745); obrus(.67,.67,.755,.15,'c2-obrus-n',.10,.045)
    for s in (-1,1): talerz(s*.02,.755,s*.19,.115,'granat'); szklanka(-s*.17,.755,s*.13,.033,.10)
@mebel
def c_stol_okragly():  # cecha: obrus do samej ziemi w ośmiu szerokich fałdach
    n=16; q=lambda y,r,k,dy=0:[(cos(2*pi*(i+.5)/n)*(r+(k if i%2 else -k)),y+(dy if i%2 else 0),sin(2*pi*(i+.5)/n)*(r+(k if i%2 else -k))) for i in range(n)][::-1]
    toczone([(.38,0),(.40,.02),(.40,.10),(.30,.14)],'drewno',None,8); loft3([q(.075,.715,.035),q(.36,.680,.024),q(.62,.680,.010),q(.735,.700,0),q(.758,.680,0)],'kolory',K['biel'],58)
    for i in range(6): a=i*pi/3; c,s=cos(a),sin(a); talerz(s*.50,.758,-c*.50,.125); szklanka(s*.39+c*.18,.758,-c*.39+s*.18,.035,.11)
    lampka(0,.758,0,.19)
@mebel
def c_stol_jadalny():  # cecha: blat wygięty jak łódź i bieżnik spływający z obu końców
    rama(.88,.33,.575,.685,a=.095,g=.032,luk=.045,kop=.05); blat(obrys(1.085,.46,.12,luk=(.035,.035,.012)),.68,.75)
    X=[-1.090,-1.090,-1.07,1.07,1.090,1.090]; Y=[.52,.738,.756,.756,.738,.52]; loft3([[(x+(1 if x>0 else -1)*((h*1.6 if y<.75 else 0)+(0 if z==0 or abs(x)<1.08 else -.006)),y+((-.011 if h==0 else .003) if y>.75 else 0),z) for h,z in ((0,-.17),(.008,-.17),(.008,0),(.008,.17),(0,.17),(0,0))][::-1] for x,y in zip(X,Y)],'kolory',K['cegla'],30)   # przylega do wygiętego końca blatu
    for x in (-.66,0,.66):
        for s in (-1,1): talerz(x,.75,s*.315,.125); szklanka(x+.19,.75,s*.25,.034,.105)
    toczone([(.075,0),(.080,.010),(.060,.022),(.135,.060),(.150,.095),(.130,.108),(.060,.135),(0,.138)],'kolory',K['krem'],8,0,0,.757,kat=40); gz(0,.890,0,.022,'bordo')
def karta(x,z,a,y=.757,b='niebieski'):   # b: 'niebieski' = tyłem do góry, inaczej lico z karo
    klocek(-.043,.043,0,.005,-.062,.062,'c2-karty'); zgory(-1,.172,.25 if b=='niebieski' else .75,.361,obrot_y(a,x,y,z))
@mebel
def c_stol_karciany():  # cecha: ośmiokątny blat z podniesionym obrzeżem, sukno leży niżej
    rama(.285,.285,.58,.67,a=.07,luk=.025,kop=.075); O=osm(.478); o=lambda q:odsun(O,q)
    loft([(.660,o(.075)),(.695,o(.010)),(.735,o(0)),(.757,o(.012)),(.757,o(.058)),(.742,o(.066))],'drewno',None,30); loft([(.730,o(.060)),(.7465,o(.0615))],'c2-sukno',None,30)
    for i in range(4):
        a=i*90; c,q=cos(math.radians(a)),sin(math.radians(a))
        for j in (-1,0,1): karta(q*-.27+c*j*.085,c*-.27-q*j*.085,a-j*14,.745+.0035*(j+1),'biel' if i==0 else 'niebieski')
    klocek(-.043,.043,.740,.785,-.062,.062,'c2-karty'); P,F,*_=CZ[-1]; P=np.array(P); zgory(-1,.172,.25,.361); ustaw(-1,[u if abs(_norm(P,f)[1])>.5 else [((P[v][0]*abs(_norm(P,f)[2])+P[v][2]*abs(_norm(P,f)[0]))/.172+.5,.80+(P[v][1]-.74)/.172/2) for v in f] for u,f in zip(CZ[-1][3],F)])   # talia: boki to jasne brzegi kart
@mebel
def c_stol_szachowy():  # cecha: szachownica wpuszczona w gruby blat, pod nią szufladka na figury
    rama(.255,.255,.56,.675,a=.075,luk=.0,kop=.04,boki='tlr'); deska([(-.24,.675),(-.24,.555),(.24,.555),(.24,.675)],.026,'drewno',None,.005,lambda p:(p[0],p[1],p[2]-.236)); przod([(.002,okt(.145,.042,0,.617,.004)),(.004,okt(.145,.042,0,.617,.004))],'czern',-.249); deska([(-.137,.583),(.137,.583),(.137,.651),(-.137,.651)],.02,'drewno',None,.006,lambda p:(p[0],p[1],p[2]-.254)); muszla(0,.628,-.264,.09)
    O=obrys(.345,.345,.09,luk=(.012,.012,.012)); q=lambda r:[(x,z) for x,z in obrys(r,r,.02)]; loft([(.670,odsun(O,.045)),(.700,odsun(O,.006)),(.735,O),(.750,odsun(O,.014)),(.750,q(.275)),(.744,q(.268))],'drewno',None,30); klocek(-.271,.271,.73,.7485,-.271,.271,'c2-szachownica'); zgory(-1,.5625); c=.0625
    def fig(i,j,k,t):
        x,z=-.25+(i+.5)*c,-.25+(j+.5)*c; kk=K[k]
        if t=='p': toczone([(.027,0),(.025,.014),(.011,.030),(.012,.045),(.021,.062),(.016,.080),(0,.084)],'kolory',kk,8,x,z,.745,kat=50)
        elif t=='w': toczone([(.030,0),(.028,.016),(.018,.032),(.017,.075),(.027,.085),(.027,.112),(.016,.112),(.016,.100),(0,.100)],'kolory',kk,8,x,z,.745,kat=40)
        else: toczone([(.030,0),(.028,.016),(.015,.036),(.014,.090),(.024,.102),(.030,.130),(.008,.140),(.010,.155),(0,.160)],'kolory',kk,8,x,z,.745,kat=45)
    for i,j,k,t in ((1,1,'biel','p'),(3,2,'biel','p'),(4,0,'biel','k'),(0,0,'biel','w'),(2,4,'granat','p'),(5,5,'granat','p'),(3,7,'granat','k'),(7,7,'granat','w')): fig(i,j,k,t)
@mebel
def c_stol_narad():  # cecha: długi blat zwężany ku końcom jak łódź, na trzech rzeźbionych tarczach spiętych belką
    for x in (-1.15,0,1.15): deska([(-.36,0),(-.36,.05),(-.23,.10),(-.14,.24),(-.13,.42),(-.20,.58),(-.36,.63),(-.36,.68),(.36,.68),(.36,.63),(.20,.58),(.13,.42),(.14,.24),(.23,.10),(.36,.05),(.36,0),(.22,0),(.18,.025),(-.18,.025),(-.22,0)],.11,'drewno',None,.014,lambda p,x=x:(x-p[2],p[1],p[0]))
    pasek([(-1.32,.34,0),(1.32,.34,0)],.12,.045); [klocek(s*1.27-.02,s*1.27+.02,.30,.38,-.04,.04,'listwa') for s in (-1,1)]
    P=[(1.80,-.36),(1.80,.36),(1.74,.42),(1.1,.545),(0,.595),(-1.1,.545),(-1.74,.42),(-1.80,.36),(-1.80,-.36),(-1.74,-.42),(-1.1,-.545),(0,-.595),(1.1,-.545),(1.74,-.42)]; blat(P,.675,.75)
    for x in (-1.0,-.33,.33,1.0):
        for s in (-1,1): klocek(x-.19,x+.19,.745,.757,s*.37-.12,s*.37+.12,'kolory',K['granat'])
    for x,s in ((-1.0,-1),(.33,-1),(-.33,1),(1.0,1)): klocek(x-.09,x+.09,.755,.764,s*.37-.085,s*.37+.085,'kolory',K['biel'])
    szklanka(.10,.749,-.04,.038,.09); szklanka(-.08,.749,.05,.038,.09)
@mebel
def c_stol_wysoki():  # cecha: smukła toczona noga z obręczą na stopy
    krzyzak(.27,.17,g=.055); toczone([(.052,.09),(.060,.16),(.040,.19),(.046,.40),(.056,.44),(.036,.48),(.034,.90),(.050,.925),(.050,.955),(.16,1.0),(.19,1.035)],'drewno',None,8); sloj()
    torus(lambda p:(p[0],.32+p[1],p[2]),.165,.014,None,8); [rurka([(cos(a)*.03,.32,sin(a)*.03),(cos(a)*.165,.32,sin(a)*.165)],.011,n=5) for a in [pi/4+i*pi/2 for i in range(4)]]
    O=osm(.318); blat(O,1.025,1.095)
@mebel
def c_stoliczek():  # cecha: trzy wygięte nogi zbiegają się pod okrągłym blatem, między nimi mała półka
    O=osm(.262); blat(O,.435,.50); blat([(x*.55,z*.55) for x,z in O],.165,.195)
    toczone([(.17,.395),(.185,.405),(.185,.442)],'drewno',None,8)
    for k in range(3): a=2*pi*k/3-pi/2; c,s=cos(a),sin(a); loft3([[(c*(r+q*e)-s*b*t,y,s*(r+q*e)+c*b*t) for q,t in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,r,b,e in ((0,.215,.018,.017),(.05,.195,.018,.018),(.18,.150,.022,.022),(.32,.155,.025,.026),(.436,.165,.028,.030))][::1],'drewno',None,32)
@mebel
def c_stolik_dz():  # cecha: blat w kształcie chmurki na krótkich, grubych nogach
    rama(.27,.27,.36,.425,a=.095,luk=.018,kop=.04,stopka='listwa')
    blat([(.45,-.20),(.45,.20),(.36,.27),(.27,.36),(.20,.45),(-.20,.45),(-.27,.36),(-.36,.27),(-.45,.20),(-.45,-.20),(-.36,-.27),(-.27,-.36),(-.20,-.45),(.20,-.45),(.27,-.36),(.36,-.27)],.405,.48,'kolory',K['blekit'])
    for x,z,b,st in ((.06,-.02,'cegla',10),(.20,.03,'musztarda',-14)): kl(-.052,.052,0,.104,-.052,.052,b,.012,.010,n=1,mac=obrot_y(st,x,.479,z))
    M=obrot_y(14,-.16,.4795,-.10); klocek(-.128,.128,0,.006,-.09,.09,'c2-rysunki'); zgory(-1,.364,.3515,.247,M)
@mebel
def c_krzeselko():  # cecha: boki wycięte z jednej deski, w oparciu otwór na dłoń
    for s in (-1,1): deska([(-.155,0),(-.155,.03),(-.120,.27),(-.10,.30),(.060,.30),(.085,.33),(.115,.55),(.15,.575),(.165,.55),(.145,.27),(.165,0),(.105,0),(.075,.13),(-.055,.13),(-.095,0)],.034,'drewno',None,.007,lambda p,s=s:(s*.132-p[2],p[1],p[0]))
    warstwy([(x,z-.03) for x,z in obrys(.165,.145,.035,luk=(.012,0,0))],[(.285,.012),(.298,0),(.318,0),(.330,.012)],'kolory',K['musztarda'],35)
    O=okt(.125,.108,0,.480,.022); Q=okt(.052,.024,0,.515,.010); ramka([(-.014,O),(.014,O),(.014,Q),(-.014,Q)],'musztarda',.120)   # oparcie z jednej deski z otworem
@mebel
def c_stol_plast():  # cecha: gruby jasny blat na dwóch kozłach, na nim wielki obrazek i słój z pędzlami
    for s in (-1,1):
        deska([(-.40,0),(-.33,0),(-.235,.30),(.235,.30),(.33,0),(.40,0),(.265,.60),(.30,.655),(.30,.69),(-.30,.69),(-.30,.655),(-.265,.60)],.06,'drewno',None,.009,lambda p,s=s:(s*(.70+.10*(1-p[1]/.7))-p[2],p[1],p[0]))
    pasek([(-.76,.34,0),(.76,.34,0)],.09,.035); blat(obrys(.995,.49,.09),.675,.75,'kolory',K['krem'])
    for x,z,a,q in ((-.50,-.10,8,0),(.36,-.14,-10,1)):
        M=obrot_y(a,x,.7495,z); klocek(-.27,.27,0,.006,-.19,.19,'c2-rysunki'); zgory(-1,.768,.3515,.753 if q else .247,M)
    toczone([(.052,0),(.058,.010),(.062,.09),(.068,.095),(.066,.105),(.054,.105),(.050,.06),(0,.06)],'kolory',K['blekit'],8,-.02,.28,.7495,kat=38)
    for i,k in enumerate(('cegla','musztarda','granat')): a=i*2.1; c,s=cos(a),sin(a); rurka([(-.02+c*.01,.79,.28+s*.01),(-.02+c*.055,.895,.28+s*.055)],.009,'drewno',None,5); toczone([(.010,-.005),(.017,.012),(.013,.035),(0,.055)],'kolory',K[k],6,-.02+c*.056,.28+s*.056,.893)
@mebel
def c_bufet():  # cecha: żłobkowana, wygięta do przodu lada i szklana półka na dwóch esowatych wspornikach
    B=obrys(.90,.385,.05,luk=(.03,0,0)); warstwy(odsun(B,.045),[(0,0),(.10,0)],'listwa'); warstwy(odsun(B,.03),[(.085,.012),(.10,0),(.84,0)],'drewno',None,30); zlob(-.86,.86,.12,.79,-.377,11,.030,lambda p:(p[0],p[1],p[2]-.010-.024*(1-abs(p[0])/.86)),tyl=.06); pasek([(-.86,.795,-.40),(0,.795,-.43),(.86,.795,-.40)],.05,.055); blat(obrys(.955,.45,.09,luk=(.03,0,0)),.825,.90,'listwa')
    for s in (-1,1): deska([(.16,.895),(.02,.895),(.02,.925),(.055,.95),(.075,1.05),(.045,1.16),(-.02,1.235),(-.10,1.265),(-.10,1.30),(.10,1.30),(.125,1.20),(.135,1.05),(.125,.95),(.16,.925)],.045,'drewno',None,.008,lambda p,s=s:(s*.80-p[2],p[1],p[0]+.10))
    warstwy([(x,z+.02) for x,z in obrys(.90,.23,.06,luk=(.02,0,0))],[(1.292,.008),(1.300,0),(1.318,0),(1.326,.010)],'szklo',None,30)
    for s in (-1,1): kopula(s*.47,.899,-.10,.19)
    toczone([(.075,0),(.085,.012),(.055,.028),(.16,.085),(.205,.125),(.195,.135),(.12,.09),(0,.085)],'kolory',K['krem'],8,0,-.12,.899,kat=40)
    for i,(x,y,z) in enumerate(((-.085,0,-.02),(.085,0,-.03),(.0,0,.075),(.0,0,-.105),(.0,.050,-.01))): toczone([(0,-.050),(.035,-.045),(.056,-.012),(.052,.022),(.030,.046),(0,.040)],'kolory',K[('musztarda','cegla2')[i%2]],8,x,z-.12,1.030+y,kat=55)

# ================= MEBLE =================
@mebel
def c_pomocnik():  # cecha: kredensik z wyciętą falą ścianką z tyłu blatu; dwie szuflady na sztućce nad drzwiczkami
    rama(.555,.20,.125,.18,a=.065,luk=.02,kop=.045,cof=.004); D=[(-.545,-.014,.545,.70),(.014,.545,.545,.70),(-.545,-.014,.215,.517),(.014,.545,.215,.517)]; skrzynia(-.575,.575,.18,.735,-.215,.215,D)
    for i,d in enumerate(D): szuflada(*d,-.215,uch=('pol','pol','pion','pionl')[i])
    blat(obrys(.605,.25,.05,luk=(.018,0,0)),.725,.795); deska([(-.57,.785),(.57,.785),(.57,.83),(.40,.86),(.22,.92),(-.22,.92),(-.40,.86),(-.57,.83)],.028,'drewno',None,.007,lambda p:(p[0],p[1],p[2]+.215))
    [talerz(-.36,.794+i*.012,-.02,.145,'niebieski') for i in range(3)]; zlozone(-.12,.12,.794,.875,-.13,.09,'cegla'); dzban(.36,.794,-.02,'niebieski',.21,.078)
@mebel
def c_komoda(): W.komoda(.615,.195,.80,2,3)
jaks('_krzeslo','w_krzeslo')
@mebel
def c_krzeslo():   # gięta deska oparcia: słój poziomo, bez przeskoku na załamaniach
    MEBLE['_krzeslo']()
    for k,(P,F,m,*_) in enumerate(CZ):
        P=np.asarray(P,float); w=np.ptp(P,axis=0)
        if m=='drewno' and w[0]>.3 and P[:,1].min()>.5: c=P.mean(0); ustaw(k,[[(.125+(P[v][1 if abs(_norm(P,f)[1])<.7 else 2]-c[1 if abs(_norm(P,f)[1])<.7 else 2])/1.2,P[v][0]/1.2+c[1]) for v in f] for f in F])
@mebel
def c_hoker():  # cecha: nogi schodzą się ku górze, z przodu poprzeczka na stopy z metalową nakładką, niskie wygięte oparcie
    rama(.145,.145,.60,.665,a=.055,luk=.015,kop=.042,boki='ptlr'); f=lambda y:.145+.042*(1-y/.62)-.022
    for y,z0 in ((.25,-1),(.31,1)): pasek([(-f(y),y,z0*(f(y)-.004)),(f(y),y,z0*(f(y)-.004))],.038,.026,*(('listwa',None) if z0<0 else ('drewno',None)))
    for s in (-1,1): pasek([(s*f(.28),.28,-f(.28)),(s*f(.28),.28,f(.28))],.034,.024)
    O=obrys(.185,.185,.055,.175,(.012,0,0)); blat(O,.655,.692); siedzisko(odsun(O,.014),.688,.735,puch=.022,szew=False)
    for s in (-1,1): loft3([[(s*.135+a*sx,y,z+b*sz) for sx,sz in ((1,-1),(1,1),(-1,1),(-1,-1))] for y,z,a,b in ((.66,.165,.016,.012),(.76,.178,.015,.012),(.88,.205,.013,.010))],'drewno',None,30)
    pasek([(-.175,.86,.170),(-.10,.865,.193),(0,.868,.200),(.10,.865,.193),(.175,.86,.170)],.09,.026,H=[.065,.085,.092,.085,.065])
@mebel
def c_sofa():  # szeroka kanapa w holu: rodzina foteli, trzy poduszki, niższe oparcie
    W.tapicerowane(.915,3); N=list(CZ); CZ.clear(); CZ.extend((np.array([(p[0],p[1] if p[1]<.45 else .45+(p[1]-.45)*.86,p[2]*.97) for p in c[0]]),*c[1:]) for c in N)
@mebel
def c_fotel_biurowy():  # cecha: szeroka wstęga wychodzi spod siedziska i niesie oparcie; gwiazda z pięciu zwężanych ramion
    kb=K['czern']; toczone([(.060,.066),(.068,.076),(.066,.135),(.050,.165),(0,.165)],'kolory',kb,8)
    for i in range(5):
        a=i*2*pi/5+pi/2; c,s=cos(a),sin(a); loft3([[(c*r-s*b*t,y+h*q,s*r+c*b*t) for q,t in ((0,1),(1,.7),(1,-.7),(0,-1))] for r,y,b,h in ((.0,.075,.045,.075),(.10,.075,.036,.060),(.255,.060,.022,.030))],'kolory',kb,30); toczone([(.016,.03),(.016,.072)],'metal',None,6,c*.238,s*.238); toczone([(.018,0),(.032,.012),(.034,.032),(.020,.048),(0,.05)],'kolory',kb,8,c*.238,s*.238,kat=45)
    toczone([(.046,.14),(.046,.25),(.028,.255),(.028,.39)],'metal',None,8,kat=30); warstwy(obrys(.14,.14,.03),[(.375,.05),(.395,0),(.415,0)],'kolory',kb)
    O=obrys(.255,.245,.07,.235,(.022,0,0)); warstwy(O,[(.408,.02),(.42,0),(.432,0)],'kolory',kb); siedzisko(odsun(O,.004),.43,.505,puch=.028)
    loft3([[(b*u,y+dy*v,z+dz*v) for u,v in ((1,0),(1,1),(-1,1),(-1,0))] for y,z,b,dy,dz in ((.392,.05,.055,.022,0),(.392,.235,.055,.022,0),(.415,.292,.05,.016,-.016),(.48,.305,.05,.0,-.022),(.72,.281,.045,0,-.022))],'kolory',kb,30)
    G=lambda p:(p[0],.765+p[2],.268-p[1]+.10*(p[2])); siedzisko(obrys(.215,.205,.075,.185,(0,.015,.0)),0,.075,'obicie',None,G,.030)
    for s in (-1,1): [rurka([(s*.13,.402,.02),(s*.268,.402,.02),(s*.288,.43,.02),(s*.288,.63,.02)],.017,'kolory',kb,6),deska([(-.15,.620),(-.165,.638),(-.145,.662),(.10,.662),(.135,.645),(.13,.620)],.055,'kolory',kb,.010,lambda p,s=s:(s*.288-p[2],p[1],p[0]+.01))]
jaks('c_biurko','w_biurko',st=180)   # w planie hotelu szuflady i krzesło są od strony +z (stały obrót dawnego modelu)
jaks('c_lampka','w_lampka')
jaks('c_telefon','w_telefon',(.90,.94,.98))
@mebel
def c_donica():  # cecha: donica z lastryka rozchylona ku górze, na niskim drewnianym krzyżaku; liście w trzech piętrach
    for a in (pi/4,-pi/4): c,s=cos(a),sin(a); deska([(-.24,0),(-.24,.055),(-.13,.065),(.13,.065),(.24,.055),(.24,0),(.17,0),(.13,.028),(-.13,.028),(-.17,0)],.05,'drewno',None,.007,lambda p,c=c,s=s:(c*p[0]-s*p[2],p[1]+(.0006 if s>0 else 0),s*p[0]+c*p[2]))
    O=obrys(.25,.25,.08); loft([(.058,odsun(O,.095)),(.09,odsun(O,.070)),(.36,odsun(O,.022)),(.375,O),(.435,O),(.445,odsun(O,.010)),(.445,odsun(O,.036)),(.405,odsun(O,.042))],'lastryko',None,32); warstwy(odsun(O,.040),[(.395,0),(.415,0)],'kolory',18 if 'ziemia' not in K else K['ziemia'])
    rurka([(0,.40,0),(.02,.70,.01),(-.01,1.0,0),(0,1.12,.0)],[.032,.028,.022,.016],'kolory',K['lisc3'],6)
    for i in range(12): t=i/11; a=i*2.4; y=.60+.50*t; lisc_duzy((cos(a)*.015,y,sin(a)*.015),a,.42+.75*t,.33-.03*t,.115,16)
@mebel
def c_wieszak():  # cecha: toczony słup na trzech wygiętych nogach, haki jak rozłożone palce
    for k in range(3): a=2*pi*k/3+.5; c,s=cos(a),sin(a); loft3([[(c*r-s*b*q,y+h*t,s*r+c*b*q) for q,t in ((1,0),(1,1),(-1,1),(-1,0))] for r,y,b,h in ((.255,0,.016,.032),(.19,.065,.020,.045),(.11,.17,.022,.06),(.03,.235,.024,.085))],'drewno',None,30)
    toczone([(.036,.20),(.050,.225),(.050,.33),(.030,.365),(.034,.80),(.026,1.36),(.044,1.39),(.044,1.47),(.028,1.50),(.030,1.64),(.044,1.665),(.036,1.715),(.016,1.745),(0,1.75)],'drewno',None,8,kat=36); sloj(); toczone([(.046,1.40),(.052,1.41),(.052,1.45),(.046,1.46)],'listwa',None,8)
    for i in range(4): a=i*pi/2; c,q=cos(a),sin(a); loft3([[(c*r-q*b*t,y+h*u,q*r+c*b*t) for t,u in ((1,-1),(1,1),(-1,1),(-1,-1))] for r,y,b,h in ((.02,1.43,.016,.022),(.10,1.425,.016,.020),(.165,1.46,.015,.017),(.205,1.54,.014,.013))],'drewno',None,30); toczone([(0,-.022),(.022,-.004),(.018,.014),(0,.022)],'drewno',None,6,c*.207,q*.207,1.55)
    M=lambda p:(-.185+p[0]*.94*.9+p[1]*.34,1.535+p[1]*.94-p[0]*.34,p[2]*.94); toczone([(.075,.004),(.140,-.012),(.150,-.004),(.145,.006),(.084,.022),(.080,.095),(.060,.125),(0,.112)],'kolory',K['granat'],8,mac=M,kat=42); toczone([(.082,.020),(.088,.024),(.086,.050),(.080,.052)],'kolory',K['krem'],8,mac=M)
    deska([(-.045,1.02),(.01,1.02),(.012,1.10),(.055,1.09),(.045,1.44),(.020,1.475),(-.02,1.475),(-.042,1.44)],.045,'kolory',K['cegla'],.010,lambda p:(.150-p[2],p[1],p[0]))
def karton(x,y,z,w,h,d,b='piasek2'):  # karton: korpus i nasunięte wieko
    y-=.004; O=[(a+x,q+z) for a,q in obrys(w,d,.012)]; warstwy(O,[(y,.006),(y+.006,0),(y+h*.66,.0)],'kolory',K[b],30); warstwy(odsun(O,-.010),[(y+h*.64,.006),(y+h*.655,0),(y+h-.006,0),(y+h,.008)],'kolory',K[b],30)
@mebel
def c_regal():
    regal_st(1.2,1.9,.42,(.17,.70,1.23,1.82)); [karton(*q) for q in ((-.32,.17,0,.20,.34,.150,'piasek2'),(.24,.17,0,.25,.26,.150,'cegla'),(-.18,.70,0,.30,.28,.150,'piasek'),(.34,.70,0,.17,.40,.150,'piasek2'),(-.30,1.23,0,.21,.38,.150,'cegla'),(.27,1.23,0,.24,.26,.150,'piasek2'))]
jaks('c_regal_ksiazki','w_regal',(1.2,1.05,1.0))
@mebel
def c_regal_posciel():  # cecha: półki z listwą zsuniętą, z pękatymi kołdrami i zrolowanymi kocami
    for s in (-1,1): deska([(-.215,0),(-.215,1.72),(-.15,1.85),(.215,1.85),(.215,0),(.13,0),(.08,.05),(-.08,.05),(-.13,0)],.045,'drewno',None,.007,lambda p,s=s:(s*.565-p[2],p[1],p[0]))
    klocek(-.545,.545,.08,1.84,.19,.21,'drewno'); deska([(-.545,.105),(-.545,.02),(-.44,.02),(-.38,.055),(.38,.055),(.44,.02),(.545,.02),(.545,.105)],.022,'listwa',None,.005,lambda p:(p[0],p[1],p[2]-.18)); blat([(x,z+.012) for x,z in obrys(.60,.215,.03,luk=(.012,0,0))],1.84,1.90)
    for y in (.10,.68,1.26): klocek(-.545,.545,y,y+.034,-.19,.192,'drewno'); deska([(-.545,-.022),(.545,-.022),(.545,.022),(-.545,.022)],.016,'drewno',None,.005,lambda p,y=y:(p[0],y+.014+p[1],p[2]-.197))
    for x0,x1,y,L in ((-.51,-.03,.133,('biel','niebieski','biel')),(-.51,-.03,.713,('blekit','biel')),(.03,.51,.713,('biel','cegla','biel')),(.03,.51,1.293,('biel','niebieski'))): [zlozone(x0,x1,y+i*.125,y+i*.125+.126,-.175,.16,b) for i,b in enumerate(L)]
    def rolka(x,y,b): toczone([(.03,-.166),(.075,-.170),(.108,-.150),(.110,.0),(.108,.150),(.03,.16)],'kolory',K[b],8,mac=lambda p:(x+p[0],y-p[2],-.01+p[1]),kat=45); toczone([(.05,.166),(.05,.171),(0,.171)],'kolory',K['krem' if b!='krem' else 'cegla'],8,mac=lambda p:(x+p[0],y+p[2],-.01-p[1]))
    for x,y,b in ((.155,.230,'cegla'),(.385,.230,'krem'),(.27,.399,'cegla'),(-.39,1.393,'krem'),(-.16,1.393,'cegla')): rolka(x,y,b)
jaks('_szafa','w_szafa',(1.18,.98,1.0))
@mebel
def c_szafa():   # duże drzwi: jedna deska z przodu, wzór przechodzi przez fazę bez przeskoku
    MEBLE['_szafa']()
    for k,(P,F,m,*_) in enumerate(CZ):
        w=np.ptp(np.asarray(P),axis=0)
        if m=='drewno' and w[1]>1.2 and .4<w[0]<.6 and w[2]<.05: drzwi_pion(k)
def dywan(P,B,h=.010):  # tkany dywan: każda barwa to wypukła warstwa na poprzedniej, 3 mm wyżej
    for j,(p,b) in enumerate(zip(P,B)): loft([(.003*j,p),(h+.0032*j,odsun(p,.006))],'kolory',K[b],20)
@mebel
def c_dywan(): q=lambda o:pierscien(1.5-o,1.1-o,.26-o*.3,1); loft([(0,q(.004)),(.010,q(0)),(.018,q(.012))],'c2-dywan',None,40); zgory(-1,3.06)  # cecha: szerokie, równe ramy i mocno ścięte rogi
@mebel
def c_dywan_okr():      # ten sam dywan ze słońcem co w holu
    n=16; P=[(cos(2*pi*(i+.5)/n),sin(2*pi*(i+.5)/n)) for i in range(n)]; q=lambda r:[(x*r,z*r) for x,z in P]; loft([(0,q(1.3)),(.010,q(1.285))],'kolory',K['granat'],20); a,b=q(1.268),q(1.265); s=.475/1.3; u=lambda p:(.5+p[0]*s,.5+p[1]*s)
    dodaj([(x,.004,z) for x,z in a]+[(x,.016,z) for x,z in b],[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)]+[list(range(n)),list(range(n,2*n))[::-1]],'dywan',[[u(a[i]),u(b[i]),u(b[(i+1)%n]),u(a[(i+1)%n])] for i in range(n)]+[[u(p) for p in a],[u(p) for p in b][::-1]],20)

# ================= TOALETY I SZATNIA =================
def lustro(x0,x1,y0,y1,z,sz=.05,gl=.05,r=.10,ram='drewno',tafla='szklo'):   # rama jako jedna skorupa zawinięta do środka, tafla cofnięta; z: ściana
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; O=okt(w,h,cx,cy,r*.55,r); ramka([(0,O),(gl-.012,O),(gl,odsun(O,.012)),(gl,odsun(O,sz-.012)),(gl*.45,odsun(O,sz))],ram,z,28); przod([(gl*.25,odsun(O,sz-.006)),(gl*.45+.0045,odsun(O,sz-.004))],tafla,z,28)
jaks('c_wc','w_wc',(.96,1,1))
@mebel
def c_umywalka(): MEBLE['w_umywalka'](); lustro(-.27,.27,1.18,1.90,.228)
@wisi
@mebel
def c_pisuar():  # cecha: misa wychyla się z płyty jak dzioby kielicha
    k='porcelana'; O=[(.10,.03),(.155,.10),(.18,.30),(.18,.58),(.14,.68),(.06,.72),(-.06,.72),(-.14,.68),(-.18,.58),(-.18,.30),(-.155,.10),(-.10,.03)][::1]; przod([(0,O),(.055,O),(.075,odsun(O,.022))],k,.17,45)
    R=lambda w,p,r:[(x,z+(.115-p)/2+.0) for x,z in obrys(w*.72,(p+.115)/2,r,w,(w*.20,0,0))]; loft([(.0,R(.055,-.02,.03)),(.04,R(.095,.03,.03)),(.15,R(.125,.09,.04)),(.27,R(.158,.150,.05)),(.345,R(.168,.170,.055)),(.365,R(.162,.163,.055)),(.360,odsun(R(.162,.163,.055),.030)),(.27,odsun(R(.158,.150,.05),.040)),(.20,odsun(R(.14,.10,.045),.055))],'kolory',K[k],50)
    toczone([(.05,-.003),(.045,.012),(.022,.016),(.022,.035),(.032,.038),(.028,.052),(0,.055)],'metal',None,8,mac=Fz(.095,0,.60),kat=35)
@mebel
def c_wieszak_szatnia():  # cecha: płaszcze wiszą rzędem pod półką, boki stoją na szerokich, wygiętych stopach
    for s in (-1,1): deska([(-.275,0),(-.275,.035),(-.12,.095),(-.065,.20),(-.055,1.45),(-.13,1.60),(-.235,1.66),(-.235,1.70),(.235,1.70),(.235,1.66),(.13,1.60),(.055,1.45),(.065,.20),(.12,.095),(.275,.035),(.275,0),(.20,0),(.15,.025),(-.15,.025),(-.20,0)],.055,'drewno',None,.009,lambda p,s=s:(s*.825-p[2],p[1],p[0]))
    blat(obrys(.905,.265,.05,luk=(.010,.010,0)),1.695,1.75); rurka([(-.81,1.52,0),(.81,1.52,0)],.021,n=6); pasek([(-.81,.22,0),(.81,.22,0)],.08,.032)
    for i,(b,l,w) in enumerate((('granat',.58,.25),('piasek2',.72,.23),('cegla',.50,.24),('niebieski',.64,.23),('krem',.56,.25))):
        x=-.60+i*.30; Q=lambda t,v:[(x+a,q) for a,q in obrys(t,v,t*.55)]; loft([(l,Q(.082,w*.96)),(l+.02,Q(.090,w)),(.98,Q(.066,w*.86)),(1.22,Q(.072,w*.95)),(1.33,Q(.060,w*.92)),(1.385,Q(.045,w*.60)),(1.41,Q(.042,w*.32)),(1.445,Q(.050,w*.34)),(1.45,Q(.030,w*.22))],'kolory',K[b],42); rurka([(x,1.44,0),(x,1.505,0),(x,1.548,-.012),(x,1.535,-.035)],.008,'metal',42,5)
@mebel
def c_umywalki2():  # cecha: dwie głębokie misy stoją na lastrykowym blacie, nad nimi jedno szerokie lustro
    rama(.62,.20,.12,.17,a=.065,luk=.018,kop=.03,cof=.004); D=[(-.62,-.014,.20,.72),(.014,.62,.20,.72)]; skrzynia(-.65,.65,.17,.76,-.215,.24,D); [(szuflada(*D[i],-.215,uch=u),[drzwi_pion(k) for k in range(len(CZ)-6,len(CZ)) if CZ[k][2]=='drewno' and np.ptp(np.asarray(CZ[k][0])[:,2])<.05 and np.ptp(np.asarray(CZ[k][0])[:,0])>.4 and CZ[k][3] is None]) for i,u in enumerate(('pion','pionl'))]; blat([(x,z+.003) for x,z in obrys(.70,.247,.06,luk=(.018,0,0))],.75,.815,'lastryko')
    for s in (-1,1):
        R=lambda a,b,c:[(x+s*.35,z-.055) for x,z in obrys(a,b,c,luk=(.012,0,0))]; loft([(.812,R(.15,.095,.04)),(.83,R(.15,.095,.04)),(.90,R(.225,.150,.06)),(.945,R(.240,.165,.07)),(.955,R(.232,.157,.066)),(.955,R(.212,.137,.058)),(.90,R(.185,.112,.05)),(.86,R(.12,.07,.03))],'kolory',K['porcelana'],45); kran(s*.35,.814,.185,.27,.20,False); toczone([(.028,-.004),(.028,.02),(.034,.024),(.030,.045),(0,.048)],'kolory',K['bordo2' if s<0 else 'niebieski'],8,s*.35+.14,.185,.815)
    lustro(-.67,.67,1.17,1.80,.248,.05,.05,.12); przod([(0,okt(.40,.066,0,1.854,.012)),(.045,okt(.40,.066,0,1.854,.012))],None,.244); warstwy([(x,z+.165) for x,z in obrys(.44,.045,.02)],[(1.845,.012),(1.86,0),(1.905,0),(1.925,.014)],'swiatlo')
@wisi
@mebel
def c_lustro():  # cecha: trzy tafle w jednej ramie o ściętych górnych rogach, na bordowej listwie
    O=okt(1.0,.93,0,.97,.03,.16); ramka([(0,O),(.045,O),(.055,odsun(O,.012)),(.055,odsun(O,.062)),(.02,odsun(O,.072))],'drewno',.028,28); przod([(.010,odsun(O,.066)),(.0245,odsun(O,.069))],'szklo',.028)
    for x in (-.32,.32): deska([(x-.03,.09),(x+.03,.09),(x+.03,1.85),(x-.03,1.85)],.036,'drewno',None,.008,lambda p:(p[0],p[1],p[2]-.004))
    klocek(-1.0,1.0,0,.055,-.032,.022,'listwa')
@mebel
def c_kabina_wc():  # cecha: ściany z jednej płyty z wyciętymi u dołu nogami, drzwi ze ściętymi rogami, uchylone do środka
    for s in (-1,1): deska([(-.70,0),(-.70,1.98),(.715,1.98),(.715,0),(.60,0),(.53,.16),(-.51,.16),(-.58,0)],.05,'kolory',K['szalwia'],.008,lambda p,s=s:(s*.445-p[2],p[1],p[0]))
    deska([(-.42,.16),(.42,.16),(.42,1.98),(-.42,1.98)],.04,'kolory',K['szalwia'],.006,lambda p:(p[0],p[1],p[2]+.69)); deska([(-.475,1.92),(-.36,1.92),(-.30,1.965),(.30,1.965),(.36,1.92),(.475,1.92),(.475,2.05),(-.475,2.05)],.06,'drewno',None,.010,lambda p:(p[0],p[1],p[2]-.690)); 
    H=obrot_y(-50,-.405,0,-.665); deska([(0,.18),(.70,.18),(.76,.24),(.76,1.80),(.66,1.90),(0,1.90)],.045,'kolory',K['krem'],.010,H); [toczone([(.018,-.05),(.018,.05)],'metal',None,6,-.41,-.665,y) for y in (.45,1.62)]
    for q in (-1,1): toczone([(.036,-.003),(.036,.005),(.014,.009),(.014,.024),(.033,.030),(.033,.046),(.022,.054),(0,.055)],'listwa',None,8,mac=lambda p,q=q:H((.675-q*p[0],1.02+p[2],q*(.0225+p[1]))),kat=45)
    wstaw('w_wc',0,0,.357,sk=.96)

# ================= OBSŁUGA PIĘTRA I INSTALACJE =================
@mebel
def c_wozek_pokojowy():  # cecha: płócienny worek rozpięty na wysuniętej ramie, półki na pościel w środku
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.31,sz*.18,.055,.145)
    warstwy(obrys(.385,.245,.04),[(.14,.012),(.152,0),(.185,0),(.197,.012)],'drewno',None,30); klocek(-.36,.36,.53,.56,-.215,.215,'drewno'); blat(obrys(.41,.26,.05,luk=(.012,.012,0)),.885,.94)
    for s in (-1,1): deska([(-.225,.19),(-.225,.87),(-.19,.90),(.19,.90),(.225,.87),(.225,.19)],.035,'drewno',None,.007,lambda p,s=s:(s*.355-p[2],p[1],p[0]))
    for x0,x1,y,L in ((-.32,-.02,.196,('biel','niebieski')),(.02,.32,.196,('krem','biel')),(-.32,-.02,.559,('biel','biel')),(.02,.32,.559,('niebieski',))): [zlozone(x0,x1,y+i*.13,y+i*.13+.132,-.19,.19,b) for i,b in enumerate(L)]
    rurka([(-.355,.907,.156),(-.565,.907,.156),(-.585,.907,.12),(-.585,.907,-.12),(-.565,.907,-.156),(-.355,.907,-.156)],.013,'metal',None,5)
    Q=lambda w,d,o=0:[(x-.478,z) for x,z in odsun(obrys(w,d,.03),o)]; loft([(.24,Q(.065,.10)),(.30,Q(.082,.135)),(.60,Q(.095,.150)),(.86,Q(.098,.150)),(.90,Q(.124,.172)),(.935,Q(.122,.170)),(.93,Q(.092,.140)),(.80,Q(.08,.130))],'kolory',K['piasek'],48); zlozone(-.555,-.40,.80,.975,-.115,.095,'biel')
    rurka([(.36,.70,-.18),(.45,.88,-.18),(.50,1.02,-.17),(.51,1.05,-.13),(.51,1.05,.13),(.50,1.02,.17),(.45,.88,.18),(.36,.70,.18)],.017,n=6)
    butelka(-.22,.938,.05,'niebieski',.20,.05); butelka(-.09,.938,.0,'krem',.18,.05); zlozone(.06,.30,.938,1.02,-.14,.12,'cegla')
@mebel
def c_zsyp():  # cecha: uchylony lej z trójkątnymi policzkami, przez jego brzeg zwisa prześcieradło
    warstwy([(x,z+.05) for x,z in obrys(.31,.12,.02)],[(0,0),(.11,0)],'listwa'); odlew([(-.10,.095),(-.10,1.16),(-.04,1.28),(.18,1.28),(.18,.095)],.69,'biel',.016)
    O=okt(.275,.315,0,.83,.03,.05); ramka([(0,O),(.020,O),(.028,odsun(O,.010)),(.028,odsun(O,.040)),(.004,odsun(O,.046))],None,-.10,28); przod([(-.004,odsun(O,.03)),(.008,odsun(O,.043))],'czern',-.10)
    P=[(-.108,.585),(-.140,.580),(-.255,1.00),(-.235,1.02),(-.112,.79)]   # przekrój leja (z,y)
    for s in (-1,1): deska([(-.100,.600),(-.140,.600),(-.250,1.0),(-.100,.96)],.014,'metal',41,.0,lambda p,s=s:(s*.208-p[2],p[1],p[0]))
    H=lambda p:(p[0],.585+p[1]*.965,-.137-p[1]*.262+p[2]); deska([(-.222,0),(.222,0),(.222,.40),(.19,.435),(-.19,.435),(-.222,.40)],.024,'metal',None,.006,H); rurka([H((-.10,.33,-.012)),H((-.10,.33,-.042)),H((.10,.33,-.042)),H((.10,.33,-.012))],.013,'kolory',K['czern'],5,False)
    X=[(-.13,.80),(-.135,.98),(-.200,1.045),(-.248,1.045),(-.282,.99),(-.262,.86)]; Y2=[(-.115,.80),(-.118,.965),(-.190,1.022),(-.240,1.020),(-.262,.985),(-.248,.875)]
    loft3([[(-.02,a[1]+(.015 if i==5 else 0),a[0]),(.15,a[1]-(.02 if i==5 else 0),a[0]),(.15,b[1]-(.02 if i==5 else 0),b[0]),(-.02,b[1]+(.015 if i==5 else 0),b[0])] for i,(a,b) in enumerate(zip(X,Y2))],'kolory',K['krem'],70)
@mebel
def c_zlew_gosp():  # cecha: głęboka porcelanowa niecka z wysokim oparciem na szerokim cokole; obok mop i wiadro w środku
    k='porcelana'; loft([(y,[(x,z+.02) for x,z in obrys(a,b,.05)]) for y,a,b in ((0,.20,.17),(.04,.19,.16),(.10,.155,.135),(.17,.165,.145))],'kolory',K[k],40); komora(-.30,.30,-.25,.20,.16,.52,.24,k,.07,.045,.045)
    O=[(.30,.44),(.30,1.02),(.25,1.12),(.10,1.16),(-.10,1.16),(-.25,1.12),(-.30,1.02),(-.30,.44)][::1]; przod([(0,O),(.050,O),(.062,odsun(O,.012))],k,.25,30)
    toczone([(.036,-.004),(.036,.010),(.022,.016)],'metal',41,8,mac=Fz(.188,0,.92)); rurka([(0,.92,.18),(0,.93,.06),(0,.91,-.02),(0,.84,-.035)],[.020,.020,.019,.022],n=6); [pokretlo(s*.13,.92,.188,b,.030) for s,b in ((-1,'bordo2'),(1,'niebieski'))]
    toczone([(.080,0),(.086,.010),(.115,.195),(.128,.20),(.126,.222),(.108,.220),(.085,.06),(0,.05)],'kolory',K['niebieski'],8,-.10,-.03,.240,kat=38); rurka([(-.215,.445,-.03),(-.19,.55,-.03),(-.01,.55,-.03),(.015,.445,-.03)],.010,'metal',42,5)
    toczone([(.055,.24),(.075,.27),(.062,.33),(.030,.40),(.026,.43),(0,.43)],'kolory',K['krem'],8,.15,-.05,0,kat=40); rurka([(.15,.40,-.05),(.195,1.24,.165)],.016,'drewno',n=6)
def rura(x,r,b,h=3.2,z=.02,op=()): m,c=mk(b); P=[(r+.045,0),(r+.045,.045),(r+.012,.075),(r,.08),(r,h-.08),(r+.012,h-.075),(r+.045,h-.045),(r+.045,h)]; toczone(P,m,c,8,x,z,kat=32)   # rura i jej kołnierze to jedna bryła
@mebel
def c_rury():  # cecha: cztery piony wyraźnie różnej grubości na dwóch wspólnych wspornikach, jeden wielki zawór
    X=((-.90,.12,'krem'),(-.30,.075,'niebieski'),(.24,.075,'cegla'),(.88,.15,None))
    for x,r,b in X: rura(x,r,b)
    for y in (.62,2.45):
        deska([(-1.12,-.03),(-1.08,-.05),(1.08,-.05),(1.12,-.03),(1.12,.03),(1.08,.05),(-1.08,.05),(-1.12,.03)],.03,'metal',42,.005,lambda p,y=y:(p[0],y+p[1],p[2]+.183))
        for x,r,b in X: toczone([(r-.004,-.04),(r+.018,-.036),(r+.018,.036),(r-.004,.04)],'metal',41,8,x,.02,y,kat=30); klocek(x-.045,x+.045,y-.03,y+.03,.02+r*.9,.175,'metal',41)
    toczone([(.07,-.17),(.125,-.165),(.125,-.135),(.098,-.12),(.115,-.05),(.115,.05),(.098,.12),(.125,.135),(.125,.165),(.07,.17)],'metal',None,8,.24,.02,1.25,kat=35); toczone([(.062,-.06),(.062,.0),(.045,.012),(.024,.02),(.024,.07)],'metal',41,8,mac=Fz(-.085,.24,1.25),kat=35); kolo(lambda p:(.24+p[0],1.25+p[2],-.165-p[1]),.135,'bordo2',.018,.03)
@mebel
def c_rozdzielnica():  # cecha: szafa pod skośnym daszkiem, dwa wielkie zegary jak oczy i jedna gruba dźwignia
    warstwy([(x,z+.01) for x,z in obrys(.56,.155,.02)],[(0,0),(.12,0)],'kolory',SZ); odlew([(-.165,.10),(-.165,1.86),(.18,1.86),(.18,.10)],1.18,'niebieski',.018); odlew([(-.205,1.845),(-.205,1.885),(.195,1.99),(.195,1.845)],1.24,'niebieski',.010)
    for s in (-1,1): drzwi(min(s*.008,s*.55),max(s*.008,s*.55),.17,1.80,-.165,'niebieski',.03,.03,.035,None); zegar(s*.28,1.50,-.198,.155,130 if s<0 else 60)
    listewka(.06,.95,-.199,.12,K['krem'])
    przod([(0,okt(.115,.20,-.28,1.02,.03)),(.014,okt(.115,.20,-.28,1.02,.03)),(.022,odsun(okt(.115,.20,-.28,1.02,.03),.012))],41,-.198); klocek(-.30,-.26,.92,1.12,-.226,-.216,'kolory',SZ); toczone([(.018,0),(.018,.012),(.036,.022),(.036,.10),(.020,.115),(0,.115)],'kolory',K['bordo2'],8,mac=lambda p:(-.28+p[0],1.06+p[1]*.75,-.215-p[1]*.22+p[2]),kat=42)
    T=[(.44,.90),(.28,1.18),(.12,.90)]; przod([(0,T),(.007,T)],'musztarda',-.199); D=[(.30,1.09),(.235,.995),(.275,.995),(.255,.92),(.325,1.02),(.285,1.02)]; plakietka(D,-.196,-.2095,'czern')
def plakietka(P,z0,z1,b):   # płaska figura z grubością (z0 w głębi, z1 z przodu)
    A=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))); deska(P if A>0 else P[::-1],abs(z1-z0),'kolory',K[b],0,lambda p:(p[0],p[1],p[2]+(z0+z1)/2))
def lamele(x0,x1,y0,y1,z,n,b='krem',ram='biel',mac=None,gr=.05):   # kratka: rama zawinięta do środka, za skośnymi lamelami ciemność
    w,h,cx,cy=(x1-x0)/2,(y1-y0)/2,(x0+x1)/2,(y0+y1)/2; O=okt(w,h,cx,cy,.04); k=len(CZ); ramka([(0,O),(.022,O),(.030,odsun(O,.010)),(.030,odsun(O,gr-.008)),(.003,odsun(O,gr))],ram,z,28); przod([(-.003,odsun(O,gr-.01)),(.0075,odsun(O,gr-.004))],'czern',z); p=(y1-y0-2*gr)/n; m,c=mk(b)
    for i in range(n): y=y0+gr+p*(i+.5); V=[(x,y+a,z-q) for x in (x0+gr+.002,x1-gr-.002) for a,q in ((p*.28,.005),(p*.40,.009),(-p*.22,.027),(-p*.34,.023))]; dodaj(V,[[4,5,1,0],[5,6,2,1],[6,7,3,2],[7,4,0,3],[0,1,2,3],[7,6,5,4]],m,None,30,c)
    if mac:
        for j in range(k,len(CZ)): P,*q=CZ[j]; CZ[j]=(np.array([mac(v) for v in P]),*q)
@mebel
def c_klimatyzator():  # cecha: ścięte czoło jak pulpit, pod nim wielka kratka wlotu, u góry króciec do kanału
    warstwy([(x,z+.01) for x,z in obrys(.90,.34,.03)],[(0,0),(.12,0)],'kolory',SZ); odlew([(-.375,.10),(-.375,1.30),(-.20,1.66),(-.12,1.71),(.39,1.71),(.39,.10)],1.88,'biel',.026)
    lamele(-.84,.14,.62,1.26,-.375,5); [drzwi(a,b,.18,.54,-.375,'biel',.03,.03,.03,None) for a,b in ((-.84,.14),)]; drzwi(.24,.84,.18,1.26,-.375,'biel',.03,.03,.03,None); listewka(.32,.72,-.403,.12,K['szary3']); listewka(.04,.36,-.403,.09,K['szary3'])
    n=np.array([0,.437,-.899]); v=np.array([0,.899,.437]); C=np.array([0,1.48,-.2875]); T=lambda x0:lambda p:tuple(C+np.array([1,0,0])*(x0+p[0])+v*p[1]+n*(-p[2])); 
    def na(x0,f):
        k=len(CZ); f(); M=T(x0)
        for j in range(k,len(CZ)): P,*q=CZ[j]; CZ[j]=(np.array([M(u) for u in P]),*q)
    na(-.45,lambda:zegar(0,0,0,.135,110)); [na(x,lambda b=b:pokretlo(0,0,0,b,.055,20)) for x,b in ((.10,'bordo'),(.38,'niebieski'))]
    O=[(x,z+.10) for x,z in obrys(.34,.22,.05)]; loft([(1.70,odsun(O,-.045)),(1.72,odsun(O,-.04)),(1.735,O),(1.83,O),(1.845,odsun(O,-.045)),(1.885,odsun(O,-.045)),(1.90,odsun(O,-.030))],'metal',None,30)
def KOL(P,o,e,f=.05): return [(e,odsun(P,0)),(e+.012,odsun(P,-o)),(e+f-.012,odsun(P,-o)),(e+f,odsun(P,0))]
@mebel
def c_pion_went():  # cecha: kanał z trzech odcinków skręconych grubymi kołnierzami, z jedną klapą rewizyjną
    O=obrys(.17,.17,.05); loft([(0,odsun(O,-.045)),(.045,odsun(O,-.045)),(.06,O),*[q for y in (1.13,2.27) for q in ((y,O),(y+.012,odsun(O,-.045)),(y+.085,odsun(O,-.045)),(y+.097,O))],(3.44,O),(3.455,odsun(O,-.045)),(3.50,odsun(O,-.045))],'metal',None,30)
    Q=okt(.115,.17,0,1.72,.03); przod([(0,Q),(.012,Q),(.018,odsun(Q,.012))],41,-.170); listewka(.075,1.72,-.186,.07,K['czern'])
@mebel
def c_kanal_went():  # cecha: kanał z odcinków z grubymi kołnierzami, wisi w pałąkach podkutych pod spodem
    O=[(z,y) for z,y in okt(.23,.23,0,.28,.08)]; R=[(-4.80,-.045),(-4.75,-.045),(-4.735,0)]+[q for x in (-2.4,0,2.4) for q in ((x-.055,0),(x-.042,-.045),(x+.042,-.045),(x+.055,0))]+[(4.735,0),(4.75,-.045),(4.80,-.045)]
    lo=[(x,odsun(O,o)) for x,o in R]; loft(lo,'metal',None,30,lambda p:(p[1],p[2],p[0])); P0,F0,*q0=CZ[-1]; g=0
    g=sum(float(np.dot(np.cross(P0[f[1]]-P0[f[0]],P0[f[2]]-P0[f[0]]),P0[f[0]]-np.array([0,.28,0]))) for f in F0)
    if g<0: CZ[-1]=(P0,[list(f)[::-1] for f in F0],*q0)
    for x in (-3.2,3.2):
        for s in (0,180): lamele(-.50,.50,.12,.44,-.228,3,'krem','biel',obrot_y(s,x,0,0),.04)
    for x in (-4.0,-1.2,1.2,4.0): loft3([[(x+a*.04,y+b*ny,z+b*nz) for a,b in ((-1,0),(1,0),(1,1),(-1,1))] for z,y,nz,ny in ((-.232,1.80,-.022,0),(-.232,.19,-.022,0),(-.155,.046,-.012,-.026),(.155,.046,.012,-.026),(.232,.19,.022,0),(.232,1.80,.022,0))],'metal',42,30)

# ================= SALE, KLUB, ZAPLECZE =================
@wisi
@mebel
def c_tablica():  # cecha: gruba rama, u dołu szeroka rynienka na kredę wygięta jak półka
    O=okt(.90,.52,0,.56,.03,.05); ramka([(0,O),(.042,O),(.054,odsun(O,.012)),(.054,odsun(O,.062)),(.026,odsun(O,.072))],'drewno',.04,28); przod([(.010,odsun(O,.066)),(.0305,odsun(O,.069))],'c2-tablica',.04); zprzodu(-1,1.8); P,F,_,U,*_=CZ[-1]; ustaw(-1,[[(.5+P[v][0]/2.4,.785+(P[v][1]-.56)/2.4) for v in f] if _norm(P,f)[2]>.9 else u for f,u in zip(F,U)])   # odwrót: czysta część tekstury, bez rysunku
      # rysunek kredą jest na teksturze (plan stołów na sali)
    deska([(.04,0),(-.05,.0),(-.075,.018),(-.085,.052),(-.070,.052),(-.056,.024),(.0,.020),(.0,.055),(.04,.055)],1.50,'drewno',None,.005,lambda p:(-p[2],p[1],p[0]-.004) ) ; klocek(.30,.47,.022,.068,-.050,-.008,'kolory',K['granat']); [klocek(x,x+.09,.022,.040,-.040,-.020,'kolory',K[b]) for x,b in ((-.45,'biel'),(-.28,'musztarda'))]
@wisi
@mebel
def c_gablota():  # cecha: trzy wielkie plakaty (słońce, wieża hotelu, żaglówka) w ramie z gzymsem
    O=okt(.48,.665,0,.695,.02,.02); ramka([(0,O),(.045,O),(.057,odsun(O,.012)),(.057,odsun(O,.050)),(.022,odsun(O,.058))],'drewno',.035,28); przod([(.010,odsun(O,.05)),(.0265,odsun(O,.055))],'piasek2',.035); deska([(-.49,1.33),(.49,1.33),(.50,1.365),(.47,1.40),(-.47,1.40),(-.50,1.365)],.076,'drewno',None,.010,lambda p:(p[0],p[1],p[2]+.0)); 
    def ark(x0,x1,y0,y1,b): klocek(x0,x1,y0,y1,.0045,.012,'kolory',K[b])
    def fig(P,b,z=.0010): plakietka([(min(max(x,-.386),.386),max(y,.124 if y<.6 else y+.004 if y in(.69,.62) else y)) for x,y in P],.0065,z,b)
    ark(-.39,.03,.69,1.26,'krem'); S=(-.18,1.0); fig([(S[0]+cos(pi/4*i+pi/8)*.095,S[1]+sin(pi/4*i+pi/8)*.095) for i in range(8)],'cegla2')
    for i in range(8): a=pi/4*i; fig([(S[0]+cos(a+q)*r,S[1]+sin(a+q)*r) for q,r in ((-.24,.118),(-.18,.182),(.18,.182),(.24,.118))],'musztarda')
    fig([(-.39,.69),(.03,.69),(.03,.78),(-.39,.78)],'niebieski')
    ark(.09,.39,.62,1.22,'blekit'); fig([(.16,.62),(.31,.62),(.31,1.02),(.16,1.02)],'biel'); fig([(.16,1.0),(.31,1.0),(.355,1.05),(.355,1.14),(.16,1.14)],'biel',-.0025); [fig([(.19,y),(.28,y),(.28,y+.06),(.19,y+.06)],'bordo',-.0025) for y in (.70,.82,.94)]
    ark(-.39,.39,.12,.55,'niebieski'); fig([(-.39,.12),(.39,.12),(.39,.21),(-.39,.21)],'granat'); fig([(-.14,.21),(.10,.21),(.17,.28),(-.21,.28)],'cegla',-.0025); fig([(-.03,.30),(.14,.30),(-.03,.51)],'biel'); fig([(-.05,.30),(-.05,.46),(-.17,.30)],'krem')
@mebel
def c_witryna():  # cecha: szklane boki wygięte jak dziób, żłobkowany dół, na półkach wielkie ciasta
    warstwy([(x,z+.005) for x,z in obrys(.60,.27,.03)],[(0,0),(.10,0)],'listwa'); warstwy([(x,z+.015) for x,z in obrys(.635,.300,.03)],[(.085,.010),(.095,0),(.70,0)],'drewno',None,30); zlob(-.61,.61,.115,.70,-.279,8,.030); blat([(x,z-.008) for x,z in obrys(.665,.345,.05,luk=(.02,0,0))],.685,.755,'listwa')
    for s in (-1,1): odlew([(-.30,.75),(-.315,.90),(-.27,1.09),(-.16,1.25),(.30,1.25),(.30,.75)],.026,'szklo',.004,s*.615); loft3([[(s*.615+a*.018,y+b*ny,z+b*nz) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))] for z,y,nz,ny in ((-.312,.752,.014,0),(-.327,.90,.014,-.003),(-.281,1.093,.012,-.006),(-.168,1.255,.010,-.008))],'metal',None,40)
    klocek(-.60,.60,.75,1.25,.285,.305,'drewno'); blat([(x,z+.075) for x,z in obrys(.665,.255,.05)],1.24,1.315); klocek(-.60,.60,1.005,1.035,-.02,.29,'drewno'); warstwy([(x,z-.06) for x,z in obrys(.52,.035,.012)],[(1.222,.008),(1.248,0)],'swiatlo')
    def ciasto(x,z,y,b,g,r=.115): toczone([(r*1.15,0),(r*1.25,.012),(r*1.0,.016)],'kolory',K['biel'],8,x,z,y); toczone([(r*.96,.010),(r,.020),(r,.066),(r*1.04,.070),(r*1.02,.105),(r*.86,.120),(0,.120)],'kolory',K[b],8,x,z,y,kat=40); toczone([(r*.80,.108),(r*.80,.1245),(r*.70,.132),(0,.132)],'kolory',K[g],8,x,z,y); toczone([(.018,0),(.030,.020),(.018,.040),(0,.044)],'kolory',K['bordo2'],8,x,z,y+.128,kat=60)
    for x,b,g in ((-.40,'cegla','biel'),(0,'musztarda','krem'),(.40,'piasek2','cegla')): ciasto(x,-.13,.750,b,g)
    for x,b,g in ((-.32,'krem','musztarda'),(.02,'cegla2','biel')): ciasto(x,.13,1.030,b,g,.095)
    warstwy([(x+.37,z+.13) for x,z in obrys(.13,.09,.02)],[(1.030,.0),(1.10,.0),(1.115,.012)],'kolory',K['cegla'])
jaks('c_lodowka','w_lodowka',(1.1,1.14,1.02))
@mebel
def c_warsztat():  # cecha: ciężkie nogi rozstawione jak kozioł, wielkie imadło, na ściance trzy narzędzia
    rama(.735,.315,.62,.785,a=.115,g=.035,luk=.03,kop=.04,boki='tlr'); skrzynia(.06,.64,.52,.785,-.31,.27,[(.09,.61,.55,.76)]); szuflada(.09,.61,.55,.76,-.31); klocek(-.64,.06,.67,.785,-.305,-.275,'drewno'); blat(obrys(.80,.35,.05),.775,.86)
    klocek(-.69,.69,.20,.235,-.27,.27,'drewno'); [pasek([(s*.72,.20,-.28),(s*.72,.20,.28)],.06,.035) for s in (-1,1)]
    deska([(-.76,.85),(.76,.85),(.76,1.36),(.68,1.45),(-.68,1.45),(-.76,1.36)],.036,'kolory',K['krem'],.008,lambda p:(p[0],p[1],p[2]+.322))
    # imadło: podstawa i szczęka stała to jeden odlew, ruchoma jedzie na śrubie
    odlew([(-.02,.855),(-.02,.885),(-.09,.91),(-.10,.955),(-.125,.965),(-.125,1.035),(-.055,1.035),(.02,.99),(.04,.92),(.09,.885),(.09,.855)],.17,'granat',.012,-.50); odlew([(-.235,.90),(-.245,1.0),(-.215,1.035),(-.155,1.035),(-.155,.965),(-.175,.955),(-.17,.90)],.17,'granat',.012,-.50); rurka([(-.50,.935,-.05),(-.50,.935,-.36)],.022,n=6); rurka([(-.59,.935,-.345),(-.41,.935,-.345)],.012,n=5); klocek(-.575,-.425,.985,1.03,-.158,-.121,'metal',42)
    deska([(-.014,0),(.014,0),(.018,.22),(-.018,.22)],.028,'drewno',None,.005,lambda p:(-.45+p[0],1.03+p[1],p[2]+.294)); deska([(-.095,0),(-.10,.025),(-.045,.075),(.06,.078),(.095,.065),(.095,.005),(.055,0)],.045,'metal',42,.008,lambda p:(-.45+p[0],1.245+p[1],p[2]+.286))
    deska([(-.022,0),(.022,0),(.026,.20),(.055,.24),(.055,.31),(.025,.335),(.022,.27),(-.022,.27),(-.025,.335),(-.055,.31),(-.055,.24),(-.026,.20)],.024,'metal',None,.005,lambda p:(-.13+p[0],1.02+p[1],p[2]+.297))
    deska([(0,0),(.36,.10),(.36,.185),(0,.045)],.012,'metal',None,.0,lambda p:(.12+p[0],1.08+p[1],p[2]+.301)); deska([(0,0),(.12,.0),(.15,.05),(.14,.15),(.03,.16),(0,.11)],.034,'drewno',None,.008,lambda p:(.45+p[0],1.155+p[1],p[2]+.297))
    W_skrz(-.34,.234,0,.20,.20,.17,'piasek2'); warstwy([(x+.25,z) for x,z in obrys(.20,.11,.02)],[(.858,.006),(.866,0),(.98,0),(.988,.004)],'kolory',K['cegla'],30); warstwy([(x+.25,z) for x,z in obrys(.208,.118,.022)],[(.984,0),(1.012,0),(1.03,.022)],'kolory',K['cegla'],30); rurka([(.16,1.02,0),(.18,1.09,0),(.32,1.09,0),(.34,1.02,0)],.015,'kolory',K['czern'],5)
@mebel
def c_balustrada():  # moduł 1,44 m, poręcz na styk; cecha: słupki rozchodzą się w widełki i trzymają poręcz
    m=lambda p:(p[2],p[1],p[0]); deska([(-.030,.965),(-.048,.985),(-.050,1.02),(-.034,1.048),(.034,1.048),(.050,1.02),(.048,.985),(.030,.965)],1.44,'drewno',None,.0,m); deska([(-.018,.12),(.018,.12),(.018,.165),(-.018,.165)],1.44,'metal',None,.0,m); deska([(-.018,.905),(.018,.905),(.018,.935),(-.018,.935)],1.44,'metal',None,.0,m)
    for x in (-.48,.48): deska([(-.05,0),(-.05,.022),(-.024,.05),(-.020,.86),(-.040,.968),(.040,.968),(.020,.86),(.024,.05),(.05,.022),(.05,0)],.05,'metal',42,.006,lambda p,x=x:(x+p[2],p[1],p[0]))
    for x in (-.64,-.32,-.16,0,.16,.32,.64): toczone([(.013,.16),(.013,.91)],'metal',None,6,x,0)
@mebel
def c_stos_krzesel():  # cecha: cztery takie same krzesła wsunięte jedno w drugie, stos lekko ucieka w przód
    for i in range(4):
        y=i*.175; z=-i*.030; T=lambda p:(p[0],p[1]+y,p[2]+z)
        for s in (-1,1): rurka([T((s*.232,0,-.215)),T((s*.218,.385,-.175)),T((s*.212,.405,-.14)),T((s*.215,.405,.174))],.016,n=5); rurka([T((s*.232,0,.275)),T((s*.216,.40,.175)),T((s*.198,.62,.200)),T((s*.180,.80,.262))],.017,n=5)
        siedzisko(obrys(.218,.195,.05,.208,(.014,0,0)),.403,.470,mac=lambda p:T((p[0],p[1],p[2]-.02)),puch=.018,szew=False)
        pasek([T((-.185,.735,.232)),T((-.09,.74,.258)),T((0,.742,.266)),T((.09,.74,.258)),T((.185,.735,.232))],.18,.040,'obicie',None,.012,H=[.14,.185,.20,.185,.14])
@mebel
def c_stoly_zlozone():  # cecha: trzy złożone blaty stoją na wózku jak karty w stojaku, między grubymi pałąkami
    for sx in (-1,1):
        for sz in (-1,1): kolko(sx*.60,sz*.22,.055,.145)
    warstwy(obrys(.72,.30,.05),[(.142,.010),(.150,0),(.185,0),(.193,.008)],'metal',41,30)
    for q in (-1,1): rurka([(-.70,.16,q*.275),(-.70,.60,q*.300),(-.64,.665,q*.303),(.64,.665,q*.303),(.70,.60,q*.300),(.70,.16,q*.275)],.019,n=6)
    for i in range(3):
        M=lambda p,i=i:(p[0],p[1],p[2]-.17+i*.155); deska([(-.80,.19),(.80,.19),(.88,.27),(.88,1.15),(.80,1.23),(-.80,1.23),(-.88,1.15),(-.88,.27)],.042,'drewno',None,.012,M)
        for s in (-1,1): rurka([M((s*.68,1.02,.016)),M((s*.68,.97,.052)),M((s*.68,.41,.052)),M((s*.63,.36,.052)),M((s*.13,.36,.052)),M((s*.08,.41,.052)),M((s*.08,.97,.052)),M((s*.08,1.02,.016))],.015,'metal',None,5)
@mebel
def c_toaletka():  # cecha: wielkie lustro o ściętych rogach obsypane żarówkami stoi na stoliku z dwiema szufladami
    rama(.485,.165,.545,.60,a=.07,luk=.012,kop=.045); D=[(-.485,-.014,.59,.685),(.014,.485,.59,.685)]; skrzynia(-.51,.51,.565,.705,-.19,.20,D,gr=.02); [szuflada(*d,-.19) for d in D]; blat(obrys(.55,.225,.06,luk=(.018,0,0)),.695,.755)
    lustro(-.45,.45,.75,1.60,.215,.115,.055,.14)
    for x,y in [(s*.392,.93+i*.17) for s in (-1,1) for i in range(4)]+[(-.17,1.543),(.17,1.543)]: toczone([(.028,-.003),(.028,.006),(.024,.010)],'metal',None,8,mac=Fz(.160,x,y)); toczone([(.022,.004),(.038,.022),(.036,.042),(.018,.056),(0,.058)],'swiatlo',None,8,mac=Fz(.160,x,y),kat=70)
    toczone([(.048,0),(.052,.010),(.052,.036),(.056,.038),(.054,.056),(.03,.068),(0,.068)],'kolory',K['krem'],8,-.32,-.06,.754,kat=40); butelka(-.17,.754,.03,'niebieski',.18,.042); warstwy([(x+.28,z-.03) for x,z in obrys(.12,.08,.02)],[(.754,.006),(.762,0),(.815,0),(.825,.010)],'kolory',K['cegla'])
@mebel
def c_kominek():  # cecha: wielki ceglasty kapelusz zawieszony na rurze nad lastrykową misą, w środku płomień
    toczone([(.40,0),(.42,.02),(.40,.08),(.34,.12),(.36,.17),(.60,.29),(.635,.36),(.625,.41),(.57,.425),(.52,.40),(.42,.31),(0,.30)],'lastryko',None,8,kat=36); toczone([(.45,.31),(.40,.335),(0,.345)],'kolory',K['czern'],8)
    for a,y,l in ((.35,.385,.32),(1.75,.395,.30),(1.05,.485,.27)): c,s=cos(a),sin(a); rurka([(c*l,y,s*l),(-c*l,y+.015,-s*l)],[.062,.056],'drewno',n=6); [toczone([(.046,-.006),(.046,.006),(0,.006)],'kolory',K['krem'],6,mac=lambda p,q=q,c=c,s=s,y=y,l=l:(q*c*(l+p[1])-q*s*p[2],y+(0 if q>0 else .015)-p[0],q*s*(l+p[1])+q*c*p[2])) for q in (-1,1)]
    for x,z,h,r,b in ((-.13,.08,.40,.11,'musztarda'),(.15,.05,.34,.10,'cegla2'),(.02,-.05,.52,.125,'swiatlo')):
        m,k='c2-plomien',None; loft3([[(x+q+cos(-2*pi*i/6)*t,.46+y,z+sin(-2*pi*i/6)*t) for i in range(6)] for y,t,q in ((0,r*.5,0),(h*.20,r,.005),(h*.42,r*.84,-.012),(h*.68,r*.48,.018),(h*.86,r*.22,.005),(h,r*.02,-.022))],m,k,50)
        P,F,*_=CZ[-1]; P=np.array(P); ustaw(-1,[[(x*3.1+q*.31+(u-L[:,0].mean())/.45,.03+.94*(P[v][1]-.46)/h) for v,u in zip(f,L[:,0])] for q,f in enumerate(F) for L in [uvm._rzut2(P[f],_norm(P,f),np.array([0,1.,0]))]])
    toczone([(.55,1.28),(.63,1.25),(.665,1.27),(.665,1.36),(.60,1.42),(.36,1.68),(.23,1.92),(.185,2.10),(.18,3.20),(.24,3.225),(.24,3.28),(.20,3.295)],'kolory',K['cegla2'],8,kat=34); toczone([(.655,1.284),(.680,1.290),(.680,1.340),(.655,1.346),(.655,1.284)],'kolory',K['krem'],8,kat=30); toczone([(.182,2.10),(.212,2.108),(.212,2.17),(.182,2.178),(.182,2.10)],'kolory',K['krem'],8,kat=30)
    for i in range(4): a=i*pi/2; rurka([(cos(a)*.555,.40,sin(a)*.555),(cos(a)*.575,1.30,sin(a)*.575)],.026,'metal',42,6)
@mebel
def c_telewizor():  # cecha: odbiornik siedzi na długiej, niskiej szafce, szerszej niż on sam
    rama(.50,.20,.135,.18,a=.06,luk=.012,kop=.055,cof=.004); D=[(-.49,-.012,.21,.375),(.012,.49,.21,.375)]; skrzynia(-.52,.52,.18,.405,-.22,.22,D); [szuflada(*d,-.22) for d in D]; blat(obrys(.55,.245,.05,luk=(.016,0,0)),.395,.45)
    n=len(CZ); wstaw('w_telewizor',0,.45-.235*1.02,0,sk=1.02); q=[c for c in CZ[n:] if c[0][:,1].min()>.445]; CZ[n:]=q     # bez nóżek odbiornika: stoi płasko na szafce
    klocek(-.24,.24,.448,.462,-.12,.13,'kolory',SZ)
@mebel
def c_koryto():  # cecha: długie, płytkie koryto z trzema barwnymi kuwetami w środku, nad nim czerwona lampa ciemni
    for sx in (-1,1):
        for sz in (-1,1): katL(sx*.90,sz*.27-.01,.66,wezel=False)
    komora(-1.0,1.0,-.345,.282,.58,.88,.665,None,.07,.05,.04); przod([(0,okt(.98,.15,0,.985,.02,.05)),(.045,okt(.98,.15,0,.985,.02,.05)),(.053,odsun(okt(.98,.15,0,.985,.02,.05),.010))],None,.325)
    warstwy(obrys(.894,.263,.02),[(.20,.01),(.208,0),(.232,0),(.24,.008)],'metal',None,30,lambda p:(p[0],p[1],p[2]-.01))
    for x,b in ((-.62,'krem'),(-.12,'niebieski'),(.38,'musztarda')): R=lambda a,d:[(u+x,v-.04) for u,v in obrys(a,d,.04)]; loft([(.662,R(.17,.185)),(.80,R(.195,.215)),(.808,R(.225,.245)),(.822,R(.225,.245)),(.822,R(.195,.212)),(.74,R(.175,.19))],'kolory',K[b],36)
    toczone([(.034,-.004),(.034,.010),(.020,.016)],'metal',41,8,mac=Fz(.272,.74,1.02)); rurka([(.74,1.02,.27),(.74,1.04,.12),(.74,1.02,.03),(.74,.95,.01)],[.018,.018,.017,.020],n=6); pokretlo(.62,1.02,.272,'niebieski',.028)
    klocek(-.55,-.51,1.10,1.16,.285,.315,'kolory',SZ); toczone([(.045,.0),(.075,.012),(.115,.075),(.125,.08),(.125,.092),(.10,.092),(.095,.10)],'kolory',K['szary3'],8,mac=lambda p:(-.53+p[0],1.12+p[2]*.9-p[1]*.35,.29-p[1]*.94-p[2]*.35)); toczone([(.09,.075),(.085,.105),(.05,.125),(0,.13)],'kolory',K['bordo2'],8,mac=lambda p:(-.53+p[0],1.12+p[2]*.9-p[1]*.35,.29-p[1]*.94-p[2]*.35))
    for x,b in ((-.60,'granat'),(-.40,'piasek2'),(-.20,'granat')): butelka(x,.239,0,b,.30,.07)
    W_skrz(.40,.239,0,.24,.19,.17,'piasek2')
if __name__=='__main__': braki('C2'); arkusz('C2')
