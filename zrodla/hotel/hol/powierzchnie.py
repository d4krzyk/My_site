"""Nakładanie tekstur na ściany, podłogi i sufity hotelu. Sam Python, bez bpy.
Samosprawdzenie: python3 powierzchnie.py     Zasady i tabela pokoi: POWIERZCHNIE.md

Dwa rodzaje powierzchni:
  'kamien'  płyty na mijankę (piask): układ liczy uklad_kamieni(), każda płyta dostaje własny kawałek tekstury,
            więc spoina jest zawsze na krawędzi płyty, płyta zawija się za narożnik i nie ma wąskich pasków
  'siatka'  wszystko, co powtarza się równo (posadzka, płytki, parkiet, boazeria, deski, tapeta, tynk):
            kafle() dobiera punkt zero i symetryczne docinki
Układ współrzędnych: s = droga po obwodzie pomieszczenia w metrach, y = wysokość. Wynik: wielokąty (s, y) z UV.
"""
import math, zlib
# nazwa: rodzaj, metry na całą teksturę (u, v), podziałka płyty (u, v; None = brak spoin), tekseli na bok
TEKST={   # mij=1: rzędy na przemian, co drugi przesunięty o pół płyty (tekstura ma już oba rzędy); plik: gdy nazwa pliku jest inna
 'piask':   dict(typ='kamien',L=1.2,h=.75),
 'posadzka':dict(typ='siatka',m=(2.4,2.4),p=(1.2,.6),mij=1),        # marmur 1,2 x 0,6, dłuższy bok w poprzek osi
 'lastryko-plyty':dict(typ='siatka',m=(1.6,1.6),p=(.4,.4),mij=1),
 'plytki':  dict(typ='siatka',m=(1.2,1.2),p=(.15,.15),mij=1),        # ściany: kość słoniowa
 'plytki-zielone':dict(typ='siatka',m=(1.2,1.2),p=(.15,.15),mij=1),  # basen, sauna, łazienka VIP
 'gres':    dict(typ='siatka',m=(1.6,1.6),p=(.20,.20),mij=1),        # podłogi mokre i kuchenne
 'kaseton': dict(typ='siatka',m=(1.2,1.2),p=(.60,.60),mij=1),        # sufit podwieszony
 'parkiet': dict(typ='siatka',m=(1.6,1.6),p=(.20,.20)),              # mozaika: kwadraty 20 cm na przemian wzdłuż i w poprzek
 'jodelka': dict(typ='siatka',m=(1.6,1.6),p=(.20,None)),             # jodełka; słupki biegną wzdłuż v
 'boazeria':dict(typ='siatka',m=(1.2,1.2),p=(.30,None),plik='drewno'),
 'deski':   dict(typ='siatka',m=(2.4,2.4),p=(None,.15)),             # odcisk szalunku, poziomo; styki desek mijają się w samej teksturze
 'deski-sosna':dict(typ='siatka',m=(1.2,1.2),p=(.10,None)),
 'tapeta':  dict(typ='siatka',m=(.60,.60),p=(.20,.20)),              # raport 20 cm, bryt 60 cm
 'wykladzina':dict(typ='siatka',m=(1.6,1.6),p=(.40,.20),mij=1),      # wachlarze na przemian
 'wykladzina-gladka':dict(typ='siatka',m=(1.6,1.6),p=(None,None)),
 'tynk':    dict(typ='siatka',m=(2.4,2.4),p=(None,None)),
 'beton':   dict(typ='siatka',m=(2.4,2.4),p=(None,None)),
}
# płyty w piask.png: 3 rzędy po 2, środkowy przesunięty o pół (u0,v0 = lewy dolny róg)
PLYTY=[(u+(.25 if r==1 else 0),1-(r+1)/3) for r in range(3) for u in (0,.5)]
MIN=1/3   # najwęższy dopuszczalny docinek, jako część płyty

def warstwy(y0,y1,h):
    "spoiny poziome y0..y1: całkowita liczba równych warstw, jak najbliżej h"
    n=max(1,round((y1-y0)/h)); return [y0+(y1-y0)*i/n for i in range(n+1)]

def rzad(a,b,L,kryt=(),ukr=(),pod=(),krok=.01,pol=0):
    """Spoiny pionowe jednej warstwy między narożnikami wewnętrznymi a i b.
    kryt: miejsca, od których widoczna spoina ma być dalej niż MIN*L (krawędzie otworów, narożniki zewnętrzne)
    ukr:  odcinki całkiem zasłonięte w tej warstwie (pilaster, drzwi), w nich spoinę wolno schować
    pod:  widoczne spoiny warstwy niżej; wiązanie odsuwa od nich nowe o co najmniej ćwierć płyty"""
    Li=(b-a)/(max(2,round(2*(b-a)/L))/2)      # płyta odrobinę dłuższa lub krótsza, żeby warstwy kończyły się całą albo połówką
    n=max(1,round((b-a)/krok)); X=[a+(b-a)*i/n for i in range(n+1)]; d=X[1]-X[0]
    chow=lambda x: any(p+.02<=x<=q-.02 for p,q in ukr); K=[]
    for x in X:
        if chow(x): K.append(0.); continue
        r=((x-a)/Li-pol/2)%1; r=min(r,1-r); k=30*r*r   # pol=0/1: co druga warstwa przesunięta dokładnie o pół płyty
        for p in kryt:
            if abs(x-p)<MIN*L*1.04: k+=50
        for p in pod:
            r=abs(x-p)/L
            if r<.25: k+=6*(1-r/.25)+2
            elif r<.45: k+=.5*(.45-r)
        K.append(k)
    lo,hi=max(1,math.ceil(.46*L/d)),max(2,int(1.75*L/d)); INF=1e18; C=[INF]*(n+1); O=[-1]*(n+1); C[0]=0
    if (b-a)<.95*L: return [a,b]
    for i in range(1,n+1):
        ki=0 if i==n else K[i]; best=INF; o=-1
        for j in range(max(0,i-hi),i-lo+1):
            if C[j]>=INF: continue
            w=(i-j)*d/L; e=(w-1)**2*(9 if w>1 else 3)
            if abs(w-.5)<.06 and (j==0 or i==n): e*=.35     # połówka przy ścianie jest naturalna
            c=C[j]+e+ki
            if c<best: best=c; o=j
        C[i]=best; O[i]=o
    if C[n]>=INF: return [a,b]
    R=[n]
    while R[-1]>0: R.append(O[R[-1]])
    return [X[i] for i in reversed(R)]

def uklad_kamieni(a,b,ys,L=1.2,otwory=(),narozniki=(),ziarno=''):
    """Układ płyt na odcinku a..b (między narożnikami WEWNĘTRZNYMI; zewnętrzne podaj w narozniki).
    otwory: (s0,s1,y0,y1) razem z ramą. Wynik: lista warstw (y0,y1,[spoiny],[numery płyt tekstury])"""
    W=[]; pod=[]
    for i,(y0,y1) in enumerate(zip(ys,ys[1:])):
        kr=list(narozniki); uk=[]
        for s0,s1,v0,v1 in otwory:
            z=min(v1,y1)-max(v0,y0)
            if z>.06*1: kr+=[s0,s1]
            if z>(y1-y0)*.93: uk.append((s0,s1))
        J=rzad(a,b,L,[k for k in kr if a+.02<k<b-.02],uk,pod,pol=i%2); pod=[j for j in J[1:-1] if not any(p<j<q for p,q in uk)]
        q=zlib.crc32(f'{ziarno}{i}'.encode()); N=[]
        for k in range(len(J)-1):
            q=(q*1103515245+12345)&0x7fffffff; w=(q>>16)%12
            if N and w%6==N[-1]%6: w=(w+1)%12
            if W and k<len(W[-1][3]) and w%6==W[-1][3][k]%6: w=(w+2)%12
            N.append(w)
        W.append((y0,y1,J,N))
    return W

def uv_kamienia(w,k,s,y,kryj=.0):
    "UV punktu (s,y) leżącego w płycie k warstwy w; poza płytą obcina do jej brzegu"
    y0,y1,J,N=w; f=min(1,max(0,(s-J[k])/(J[k+1]-J[k]))); g=min(1,max(0,(y-y0)/(y1-y0))); n=N[k]
    if n>=6: f=1-f
    u0,v0=PLYTY[n%6]; return (u0+f*.5,v0+(kryj+(1-kryj)*g)/3)

def szukaj(W,s,y):
    i=next((i for i,w in enumerate(W) if y<w[1]),len(W)-1); J=W[i][2]; k=next((k for k in range(len(J)-1) if s<J[k+1]),len(J)-2); return W[i],k

def mijanka(a,b,p):
    "podziałka i zero dla układu na mijankę: na szerokości mieści się całkowita liczba POŁÓWEK, więc rzędy kończą się na przemian całą płytą i połówką"
    n=max(2,round(2*(b-a)/p)); return (b-a)/n*2,a
def kafle(a,b,p,os=None):
    """Punkt zero siatki o podziałce p na odcinku a..b. os: oś symetrii (np. oś holu albo drzwi), domyślnie środek.
    Zwraca (zero, docinek_z_lewej, docinek_z_prawej); spoina wypada na osi albo oś w środku płyty, co daje szersze docinki."""
    o=(a+b)/2 if os is None else os; best=None
    for z in (o,o+p/2):
        l=(z-a)%p; r=(b-z)%p; l=p if l<1e-6 or p-l<1e-6 else l; r=p if r<1e-6 or p-r<1e-6 else r
        q=min(l,r)
        if best is None or q>best[0]+1e-9: best=(q,z,l,r)
    return best[1:]

def _wycinki(s0,s1,y0,y1,otw):
    "prostokąt minus otwory -> prostokąty"
    U=sorted({s0,s1,*[min(s1,max(s0,v)) for o in otw for v in o[:2]]}); V=sorted({y0,y1,*[min(y1,max(y0,v)) for o in otw for v in o[2:4]]}); R=[]
    for c,d in zip(V,V[1:]):
        akt=None
        for a,b in zip(U,U[1:]):
            pel=not any(o[0]<(a+b)/2<o[1] and o[2]<(c+d)/2<o[3] for o in otw)
            if pel: akt=[a if akt is None else akt[0],b]
            if (not pel or b==U[-1]) and akt: R.append((akt[0],akt[1],c,d)); akt=None
    return R

def sciana(a,b,y0,y1,tekst,otwory=(),narozniki=(),ramy=.10,os=None,cokol=0,ziarno=''):
    """Ściana a..b (s po obwodzie) od y0 do y1 z otworami (s0,s1,y0,y1). Zwraca [(wielokąt [(s,y)], [(u,v)])].
    Narożniki zewnętrzne w środku a..b: podaj w `narozniki`, potem zegnij wynik funkcją na_obwod()."""
    T=TEKST[tekst]; W=[]
    if T['typ']=='kamien':
        otwory=[o[:4] for o in otwory]; ys=warstwy(y0,y1,T['h']); U=uklad_kamieni(a,b,ys,T['L'],[(p-ramy,q+ramy,c,d+ramy) for p,q,c,d in otwory],narozniki,ziarno)
        for w in U:
            for k,(s0,s1) in enumerate(zip(w[2],w[2][1:])):
                for t0,t1 in _podziel(s0,s1,narozniki):
                    for r in _wycinki(t0,t1,w[0],w[1],otwory): P=[(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])]; W.append((P,[uv_kamienia(w,k,*p) for p in P]))
        return W
    mu,mv=T['m']; pu,pv=T['p']; z=kafle(a,b,pu,os)[0] if pu else a
    if otwory and pu: q,z,_,_=przy_drzwiach(a,b,pu,otwory,T.get('mij')); mu*=q/pu      # drzwi ustalają podziałkę; opaski: przy_drzwiach()[2]
    elif T.get('mij'): q,z=mijanka(a,b,pu); mu*=q/pu
    yz=y0+cokol if pv and cokol else y0
    for t0,t1 in _podziel(a,b,narozniki):
        for r in _wycinki(t0,t1,y0,y1,otwory): P=[(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])]; W.append((P,[((s-z)/mu,(y-yz)/mv) for s,y in P]))
    return W

# ---------- otwory drzwiowe ----------
DRZWI=dict(szer=1.05,min=.95,wys=2.10,futryna=.05,opaska=(.06,.12),prog=.08)   # metry; szer i min w świetle futryny
def _resztki(s,z,p,mij,lewo):
    "szerokości kawałków płyty stykających się z krawędzią s: mur po lewej (lewo=1) albo po prawej; mijanka daje dwa różne rzędy"
    R=[]
    for d in ((0,p/2) if mij else (0,)): q=((s-z-d) if lewo else (z+d-s))%p; R.append(p if q<1e-6 or p-q<1e-6 else q)
    return R
def przy_drzwiach(a,b,p,otwory,mij=0):
    """Podziałka ściany ustalana od drzwi: (podziałka, zero, [szerokość opaski każdego otworu], najwęższy kawałek/podziałka).
    otwory: zewnętrzny obrys futryny (s0,s1,y0,y1); przejście bez futryny: (s0,s1,y0,y1,'goly'). Kończymy na opasce, a jej szerokość (6-12 cm, ta sama z obu stron drzwi) i zmiana podziałki do 5% dają docinki >= 1/3."""
    best=None; lo,hi=[round(v*100) for v in DRZWI['opaska']]
    for dp in sorted((i*.005 for i in range(-10,11)),key=abs):
        q=p*(1+dp)
        for i in range(60):
            z=a+q*i/60; m=min(_resztki(a,z,q,mij,0)+_resztki(b,z,q,mij,1))/q
            if best and m<=best[3]+1e-9: continue
            op=[]
            for o in otwory:
                k=max(((min(_resztki(o[0]-w/100,z,q,mij,1)+_resztki(o[1]+w/100,z,q,mij,0))/q,-abs(w-8),w/100) for w in ((0,) if o[4:]==('goly',) else range(lo,hi+1)))); op.append(k[2]); m=min(m,k[0])
            if best is None or m>best[3]+1e-9: best=(q,z,op,m)
        if best[3]>=MIN+1e-9: break
    return best
def oscieze(o,grub,tekst,z=0,pu=None,yz=0):
    """Ościeże bez futryny (przejście): tekstura ZAWIJA SIĘ z lica w głąb. Zwraca {'lewe','prawe','nad'}: [(wielokąt [(głębokość, y albo s)], uv)].
    Spoiny idą dalej na tej samej wysokości, a za krawędzią trwa ta sama płyta (rozwinięcie: s0+głębokość, s1-głębokość, y1-głębokość)."""
    T=TEKST[tekst]; mu,mv=T['m']; mu*=(pu/T['p'][0]) if pu else 1; s0,s1,y0,y1=o[:4]; f=lambda s,y:((s-z)/mu,(y-yz)/mv); g=grub
    return {'lewe':[([(0,y0),(g,y0),(g,y1),(0,y1)],[f(s0,y0),f(s0+g,y0),f(s0+g,y1),f(s0,y1)])],
            'prawe':[([(0,y0),(g,y0),(g,y1),(0,y1)],[f(s1,y0),f(s1-g,y0),f(s1-g,y1),f(s1,y1)])],
            'nad':[([(0,s0),(g,s0),(g,s1),(0,s1)],[f(s0,y1),f(s0,y1-g),f(s1,y1-g),f(s1,y1)])]}
def drzwi(sr,szer=None,wys=None):
    "sr: środek; wymiary w świetle. Zwraca obrys otworu w murze (z futryną), światło i elementy futryny z UV: słoje ZAWSZE wzdłuż elementu"
    w=szer or DRZWI['szer']; h=wys or DRZWI['wys']; f=DRZWI['futryna']; assert w>=DRZWI['min']-1e-9 and h>=DRZWI['wys']-1e-9,('drzwi za małe',w,h)
    a,b=sr-w/2,sr+w/2; m=TEKST['boazeria']['m'][0]; R=lambda x0,x1,y0,y1,poz,d:([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],[((y+d)/m,x/m) if poz else ((x+d)/m,y/m) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
    return {'otwor':(a-f,b+f,0,h+f),'swiatlo':(a,b,0,h),'stojaki':[R(a-f,a,0,h+f,0,.03),R(b,b+f,0,h+f,0,.41)],'nadproze':[R(a,b,h,h+f,1,.07)],'skrzydlo':[R(a,b,.005,h,0,.15)]}
def cokol(a,b,otwory,opaski):
    "odcinki cokołu: kończą się równo na zewnętrznej krawędzi opaski, nigdy pod nią ani przed nią"
    R=[]; s=a
    for o,w in sorted(zip(otwory,opaski)):
        if o[0]-w>s+1e-6: R.append((s,o[0]-w))
        s=o[1]+w
    if b>s+1e-6: R.append((s,b))
    return R
def prog(swiatlo,z_granica):
    "listwa progowa (x0,x1,z0,z1): w świetle drzwi, jej ŚRODEK leży na granicy podłóg; obie podłogi dochodzą do granicy pod nią"
    p=DRZWI['prog']/2; return swiatlo[0],swiatlo[1],z_granica-p,z_granica+p
def zamek(otw,narozniki=()):
    "miejsce drzwi: od narożnika do opaski co najmniej 10 cm, żeby zmieścił się docinek i cokół"
    return all(abs(e-n)>=DRZWI['opaska'][1]+.10 for o in otw for e in o[:2] for n in narozniki)

def plaszczyzna(x0,x1,z0,z1,tekst,osx=None,osz=None,fryz=0,obrot=False,otwory=()):
    """Podłoga albo sufit. osx, osz: osie symetrii (dla parteru osx=12.5). fryz: szerokość pasa przy ścianach (0 = brak).
    Zwraca (pole, pasy fryzu): pole jak w sciana(), pasy to prostokąty (x0,x1,z0,z1) do położenia z materiału 'listwa'."""
    T=TEKST[tekst]; mu,mv=T['m']; pu,pv=T['p']; f=fryz
    if fryz=='auto' and T.get('mij'):    # fryz: w polu całe i połówki w szerz, same całe rzędy w głąb
        n=int((x1-x0-.30)/pu*2); fx=(x1-x0-n*pu/2)/2; m=int((z1-z0-.30)/pv); fz=(z1-z0-m*pv)/2
    elif fryz=='auto' and pu and pv:       # fryz tak szeroki, żeby w polu mieściły się same całe płyty
        n=int((x1-x0-.30)/pu); fx=(x1-x0-n*pu)/2; m=int((z1-z0-.30)/pv); fz=(z1-z0-m*pv)/2
    else: fx=fz=0 if fryz=='auto' else f
    if not (pu and pv) and fryz=='auto': fx=fz=0
    a,b,c,d=x0+fx,x1-fx,z0+fz,z1-fz; zx=kafle(a,b,pu,osx)[0] if pu else a
    if T.get('mij'): q,zx=mijanka(a,b,pu); mu*=q/pu
    zz=kafle(c,d,pv,osz)[0] if pv else c; W=[]
    for r in _wycinki(a,b,c,d,otwory):
        P=[(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])]; W.append((P,[(((z-zz)/mv,(x-zx)/mu) if obrot else ((x-zx)/mu,(z-zz)/mv)) for x,z in P]))
    F=[] if not fx else [(x0,x1,z0,c),(x0,x1,d,z1),(x0,a,c,d),(b,x1,c,d)]
    return W,F

def _podziel(a,b,nar):
    L=[a,*sorted(n for n in nar if a+1e-6<n<b-1e-6),b]; return list(zip(L,L[1:]))

def obwod(P):
    """Obwód pokoju, punkty (x,z) idące tak, że wnętrze jest po lewej. Zwraca odcinki między narożnikami wewnętrznymi:
    [(s0,s1,[narożniki zewnętrzne],funkcja s->(x,z))]"""
    n=len(P); kat=[]
    for i in range(n): (a,b),(c,d),(e,f)=P[i-1],P[i],P[(i+1)%n]; kat.append((c-a)*(f-d)-(d-b)*(e-c))
    st=next((i for i in range(n) if kat[i]>0),0); Q=[P[(st+i)%n] for i in range(n)]+[P[st]]; K=[kat[(st+i)%n] for i in range(n)]+[1]; S=[0]
    for (a,b),(c,d) in zip(Q,Q[1:]): S.append(S[-1]+math.hypot(c-a,d-b))
    def gdzie(s):
        i=max(0,min(n-1,next((i for i in range(n) if s<=S[i+1]+1e-9),n-1))); t=(s-S[i])/(S[i+1]-S[i]); return (Q[i][0]+(Q[i+1][0]-Q[i][0])*t,Q[i][1]+(Q[i+1][1]-Q[i][1])*t)
    R=[]; p=0
    for i in range(1,n+1):
        if K[i]>0: R.append((S[p],S[i],S[p+1:i],gdzie)); p=i
    return R

def sprawdz(W,L=1.2,zewn=(),ukryte=(),mijanka=True,otwory=()):
    "zwraca listę błędów układu kamieni"
    E=[]
    for i,(y0,y1,J,N) in enumerate(W):
        for a,b in zip(J,J[1:]):
            if b-a<MIN*L-1e-6 and len(J)>2: E.append(('wąska płyta',i,round(a,2),round(b-a,2)))
        for p in zewn:
            if any(abs(j-p)<MIN*L-1e-6 for j in J[1:-1]) : E.append(('spoina przy narożniku zewnętrznym',i,p))
        for p,q,v0,v1 in otwory:       # pasek muru między krawędzią otworu a najbliższą widoczną spoiną
            if min(v1,y1)-max(v0,y0)>.06:
                for j in J[1:-1]:
                    if not p<j<q and min(abs(j-p),abs(j-q))<MIN*L-1e-6: E.append(('wąski pasek przy otworze',i,round(j,2)))
        if mijanka and i:
            for j in J[1:-1]:
                if any(abs(j-k)<.12*L for k in W[i-1][2][1:-1]) and not any(p<j<q for p,q in ukryte): E.append(('spoina nad spoiną',i,round(j,2)))
    return E

if __name__=='__main__':
    # pokój w kształcie L z drzwiami i oknem: spoiny poziome spotykają się w każdym narożniku, brak pasków, narożnik zewnętrzny zawinięty
    P=[(0,0),(7.3,0),(7.3,4.1),(4.05,4.1),(4.05,6.7),(0,6.7)]; ys=warstwy(0,3.05,.75); zle=0; W=[]
    for s0,s1,nar,g in obwod(P):
        otw=[(s0+1.3,s0+2.3,0,2.15)] if s1-s0>3 else []; U=uklad_kamieni(s0,s1,ys,1.2,otw,nar); E=sprawdz(U,1.2,nar,[o[:2] for o in otw],True,otw); zle+=len(E); print(f'odcinek {s0:.2f}-{s1:.2f} zewn. {[round(n,2) for n in nar]} płyty {[len(w[3]) for w in U]} błędy {E}')
        assert all(w[2][0]==s0 and abs(w[2][-1]-s1)<1e-9 for w in U); W.append([(w[0],w[1]) for w in U])
        F=sciana(s0,s1,0,3.05,'piask',otw,nar); pole=sum((p[1][0]-p[0][0])*(p[2][1]-p[1][1]) for p,_ in F); ma=(s1-s0)*3.05-sum((o[1]-o[0])*(o[3]-o[2]) for o in otw); assert abs(pole-ma)<1e-6,(pole,ma)
        for p,u in F:   # spoina tekstury (u co .25/.5) nigdy w środku wielokąta
            assert max(c[0] for c in u)-min(c[0] for c in u)<=.5+1e-9
    assert all(w==W[0] for w in W)   # te same wysokości spoin dookoła pokoju
    import random; r=random.Random(1); n=0; zk=0
    for i in range(60):              # przypadkowe ściany z drzwiami: brak pasków i spoin jedna nad drugą
        a=r.uniform(3,13); d=r.uniform(.9,a-2); o=[(d,d+.95,0,2.15)]; e=sprawdz(uklad_kamieni(0,a,ys,1.2,o,(),str(i)),1.2,(),[(d,d+.95)],True,o); zk+=len(e)
    zle+=zk; print('60 przypadkowych ścian z drzwiami, błędów:',zk)
    for _ in range(400):             # przypadkowe wymiary: żaden docinek nie jest węższy niż 1/4 (tyle gwarantuje sam wybór osi), z fryzem auto same całe płyty
        a=r.uniform(1.6,14); p=r.choice([.15,.2,.4,.6,1.2]); z,l,q=kafle(0,a,p); assert abs(l-q)<1e-6 and l>=p/4-1e-9,(a,p,l,q); n+=l<p*MIN
        F,B=plaszczyzna(0,a,0,r.uniform(1.6,14),'posadzka' if a>3 else 'gres',fryz='auto'); uu=[c[0]/(.25 if a>3 else 1/16) for c in F[0][1]]; assert all(abs(x-round(x))<1e-6 for x in uu)
    zd=0; naj=1                      # drzwi: docinki przy opasce i w narożnikach, cokół, próg, zawinięcie tekstury
    for _ in range(400):
        a=r.uniform(2.2,12); T_=r.choice(['plytki','plytki-zielone','boazeria','deski-sosna']); D=drzwi(r.uniform(.85,a-.85),r.choice([.95,1.05])); o=[D['otwor']]
        q,z,op,m=przy_drzwiach(0,a,TEKST[T_]['p'][0],o,TEKST[T_].get('mij')); naj=min(naj,m); zd+=m<1/3-1e-9 or not zamek(o,(0,a))
        C=cokol(0,a,o,op); assert abs(C[0][1]-(o[0][0]-op[0]))<1e-9 and abs(C[-1][0]-(o[0][1]+op[0]))<1e-9
        O=oscieze(o[0],.2,T_,z,q); F=sciana(0,a,0,2.7,T_,o); lic={(round(p[0],6),round(p[1],6)):c for P_,U_ in F for p,c in zip(P_,U_)}
        for bok,s in (('lewe',o[0][0]),('prawe',o[0][1])):   # UV na krawędzi lica i ościeża są identyczne
            c=O[bok][0][1][3]; e=lic.get((round(s,6),round(o[0][3],6))); assert e and max(abs(e[0]-c[0]),abs(e[1]-c[1]))<1e-6,(bok,e,c)
        p=prog(D['swiatlo'],.1); assert abs((p[2]+p[3])/2-.1)<1e-9
    zle+=zd; print('400 losowych drzwi: docinki węższe niż 1/3:',zd,' najwęższy:',round(naj,3))
    print('kafle: symetryczne docinki zawsze, węższe niż pół płyty:',n,'z 400'); print('BŁĘDY' if zle else 'WSZYSTKO SIĘ ZGADZA',zle); raise SystemExit(1 if zle else 0)
