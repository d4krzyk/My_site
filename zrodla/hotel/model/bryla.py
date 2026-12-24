# Hotel: jedna czysta bryła -> hotel.blend + części w wyp/.  ../v/bin/python bryla.py
import sys,json,time,os
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_)
import bpy,bmesh,math
from math import pi,sin,cos
from rdzen import *; from dane import *
T0=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); PL=json.load(open(K_+'plan.json')); LOG=[]; g=lambda *a:print(*a,'%.1fs'%(time.time()-T0),flush=True)
B=Bryly(); SZ_=[]; RAMY=Bryly(); STAL=Bryly(); OTW=[]   # beton; szyby [(wielokąt 3D, rodzaj)]; ramy; stal; wszystkie otwory drzwi i przejść
# ---------- ŚCIANY I STROPY PIĘTER ----------
def konce(p,W):
    """dociąga końce ścian działowych do osi ściany, do której dochodzą (narożnik: do jej dalszego lica); zgłasza końce w powietrzu i w otworach"""
    for w in W:
        if w['e'] or w['win']: continue
        for k,s in (('a',-1),('b',1)):
            if k=='b' and w['sko']: continue
            u=w[k]; kand=[]; nis=0
            for q in W:
                if q is w or q['o']==w['o']: continue
                if abs(q['c']-u)<=q['t']/2+.14 and q['a']-w['t']/2-.12<=w['c']<=q['b']+w['t']/2+.12:
                    if q['v1']<w['v1']-.02: nis=1
                    else: kand.append((abs(q['c']-u),q))
            if not kand and nis and p==33: w['n'+k]=R(u+s*.1); continue   # dochodzi do ściany niecki stojącej na niższej ścianie
            if not kand: LOG.append((p,'koniec ściany bez podparcia'+(' (przy niższej)' if nis else ''),w['o'],w['c'],w['a'],w['b'],'koniec',u)); continue
            q=min(kand,key=lambda r:r[0])[1]; naroz=min(abs(q['a']-w['c']),abs(q['b']-w['c']))<w['t']/2+.13 and not q['e']
            for h in q['h']:
                if h[0]-w['t']/2+.005<w['c']<h[1]+w['t']/2-.005 and h[2]<w['v1']-.01 and not any(r is not w and r['o']==w['o'] and r['c']==w['c'] and min(abs(r['a']-u),abs(r['b']-u))<q['t']+.3 for r in W): LOG.append((p,'ściana dochodzi do otworu',w['o'],w['c'],u,'otwór w',q['o']+str(q['c']),h))
            w['n'+k]=R(q['c']+(s*q['t']/2 if naroz else 0))
    for w in W: w['a']=w.get('na',w['a']); w['b']=w.get('nb',w['b'])
CZ_ZEW={('x',.15):'sciana-front|plyty',('x',33.45):'sciana-tyl|plyty',('z',.2):'sciana-lewa|plyty',('z',25):'sciana-prawa|plyty'}
def rodzaj(o,c,q):
    s=q[1]-q[0]
    if o=='x': return 'szczelina' if s<1 and c<1 else 'szerokie'
    if c<1: return 'szczelina-k' if s<1.4 else 'zwykle'
    return 'loggia' if s>2 else 'zwykle'
def okno(o,c,q,y,rodz):
    u0,u1,v0,v1=q[0],q[1],y+q[2],y+q[3]; SZ_.append(([(u0,c,v0),(u1,c,v0),(u1,c,v1),(u0,c,v1)] if o=='x' else [(c,u0,v0),(c,u1,v0),(c,u1,v1),(c,u0,v1)],rodz))
def prog(o,c,q,y,t):
    """próg: listwa ze ściętymi brzegami w osi ściany; dzieli podłogi dwóch pomieszczeń na osobne ścianki"""
    s,w,f_=PROG['szer']/2,PROG['wys'],PROG['faz']; P=[(c-s,y-.05),(c+s,y-.05),(c+s,y),(c+s-f_,y+w),(c-s+f_,y+w),(c-s,y)]
    if o=='x': B.pryzmat(P,q[0]-.02,q[1]+.02,'x','prog|detale')
    else: B.pryzmat(P,q[0]-.02,q[1]+.02,'z','prog|detale')
def pietro(p):
    d=PL['pietra'][str(p)]; y=Y(p); V_=[dict(o=o,c=c,a=a,b=b_,t=.35,v1=9,h=[],e=1,win=0,sko=0,wir=1) for o,c,a,b_ in (('x',8.575,25,KON),('x',33.425,25,KON),('z',KON-.175,8.4,33.6))] if p>=30 else []   # ściany wysunięcia (stawia je wysuniecie())
    W=V_+[dict(w) for w in d['sciany'] if w['b']-w['a']>.1 and not(p==0 and abs(w['v1']-3.4)<.001)]; konce(p,W); hol=lambda x,z:p==0 and 7.3<x<17.7 and .2<z<22.7
    for w in W:
        if w.get('wir'): continue
        if p>1 and w['e'] and (w['o'],w['c'])==('x',33.45): w['a'],w['b']=max(w['a'],.2),min(w['b'],25.0)     # narożnik należy do ściany bocznej (z tyłu zakrywa go filar)
        o,c,t=w['o'],w['c'],w['t']; tag=CZ_ZEW.get((o,c),'sciana|tynk'); v1=w['v1']; h=[q[:4] for q in w['h']]
        if p==0 and o=='x' and c==.15 and w['a']==7.2: x0,x1,hh=WEJSCIE['otwor']; h=[[x0-.3,x1+.3,0,hh+.15]]      # większy otwór: ościeże i nadproże są częścią bryły wejścia D
        if o=='x' and c==33.45 and p==18: h+=[[a,b,y0-y,y1-y] for a,b,y0,y1 in KRATKI]
        if w['e'] and p==-1: tag='piwnica-zewn|beton'
        gb=min(KON-.2,w['b']+v1*.88) if w['sko'] else None
        if v1<2.06 and not w['e']: tag='scianka-niska|tynk'
        h=[[a,b,v0,min(v,v1-.04)] for a,b,v0,v in h]; B.sciana(o,c,w['a'],w['b'],t,y,y+v1,h,tag,gb)
        for q in w['h']:
            if q[2]<=0 and q[4] in 'dp' and v1>2.06:
                zewn=w['e'] and (o,c) in CZ_ZEW; m=(q[0]+q[1])/2
                if not(p==0 and o=='x' and c==.15): OTW.append(dict(p=p,o=o,c=c,a=q[0],b=q[1],h=min(q[3],v1-.04),t=t,typ=q[4],zewn=zewn)); prog(o,c,q,y,t)
            if q[4] not in 'ob': continue
            zew=w['e'] and (o,c) in CZ_ZEW; cs={('x',.15):.22,('x',33.45):33.38,('z',.2):.22,('z',25):24.98}[(o,c)] if zew else c
            okno(o,cs,q,y,rodzaj(o,c,q) if zew else 'wewnetrzne')
        if p==18 and o=='x' and c==33.45:
            for a,b,y0,y1 in KRATKI: B.pud(a-.05,b+.05,y0-.05,y1+.05,33.31,33.5,'kratka|detale')
    if p>=0:
        O=[tuple(q) for q in d['strop']]; D_=[[tuple(q) for q in o] for o in d['otw']]; gr=ST; tag='strop|tynk'
        if p==0: O=[(-.05 if x<.01 else 25.25 if x>25.1 else x,-.05 if z<.01 else 33.65 if z>33.5 else z) for x,z in O]; gr=.6; tag='cokol|taras'
        O=[(47.0 if x>46.7 else x,8.6 if z==8.75 else 33.4 if z==33.25 else z) for x,z in O]
        D_+=[[(a,c),(b,c),(b,e),(a,e)] for _,a,b,c,e,q0,q1 in SZACHTY if q0<=p<=q1]; a,b,c,e,q0,q1=WINDA_KUCH
        if q0<=p<=q1: D_.append([(a,c),(b,c),(b,e),(a,e)])
        B.pryzmat(O,y-gr,y,'y',tag,D_); x0,x1,z0,z1=WIEZA['wew']; B.pud(x0-.2,x1+.2,y-ST,y,33.4,35.7,'strop|tynk')
def bieg(x0,x1,zs,zl,ys,n,gr,tag):
    """bieg z prawdziwymi stopniami od (zs, ys) w stronę zl; ostatnia podstopnica w zl"""
    r=H/2/n; t=(zl-zs)/(n-1); P=[]
    for i in range(n): P+=[(zs+i*t,ys+i*r),(zs+i*t,ys+(i+1)*r)]
    s=(zl-zs)/abs(zl-zs); P+=[(zl+s*.05,ys+n*r),(zl+s*.05,ys+(n-1)*r-gr),(zl,ys+(n-1)*r-gr),(zs,ys-gr)]; B.pryzmat(P,x0,x1,'x',tag)
def schody(p,q,tag='schody|lastryko'):
    x0,x1,z0,z1,zl=q; y=Y(p); S=SCHODY; m=(x0+x1)/2; du=S['dusza']/2
    bieg(x0-.05,m-du,z0,zl,y,S['ile'],S['plyta'],tag); B.pud(x0-.05,x1+.05,y+H/2-S['gr_sp'],y+H/2,zl,z1+.01,tag); bieg(m+du,x1+.05,zl,z0,y+H/2,S['ile'],S['plyta'],tag)
# ---------- ELEWACJA ----------
def luk(w,o=0):
    P=[]; c=(w['a']+w['b'])/2; A=(w['b']-w['a'])/2-o; Bq=w['w']-o; N=WYK['N']; e=WYK['wykl']
    for i in range(N+1): t=pi*i/N; x=-cos(t); q=max(0,sin(t)); P.append((R(c+math.copysign(abs(x)**e,x)*A),R(q**e*Bq) if 0<i<N else 0.))
    return [(a,-b) for a,b in P] if w['n']=='front' else [(-b,a) for a,b in P]
def do_sciany(w,L,g=.15): a,b=L[0],L[-1]; return L+([(b[0],g),(a[0],g)] if w['n']=='front' else [(g,b[1]),(g,a[1])])
def wykusz(w):
    y0=Y(w['p0'])
    if w['n']=='front':
        B.pryzmat(do_sciany(w,luk(w)),*PAS['y'],'y','pas|beton')     # pas wygina się łukiem wykusza i jest jego podstawą: jedno lico od spodu pasa po balustradę
    else:   # boczny wisi tuż nad oknami piętra 12: wsporniki węższe od filarów, pośrodku między oknami, od spodu wycięte łukiem
        q=WYK['wsp_bok']; n=q['N']; u0=.12; LK=[(-q['x']+(q['x']-u0)*math.cos(math.pi/2*i/n),y0-q['scian']+(q['scian']-q['koniec'])*math.sin(math.pi/2*i/n)) for i in range(n+1)]
        for z in q['z']: B.pryzmat([(.15,LK[0][1])]+LK+[(-q['x'],y0-.25),(.15,y0-.25)],R(z-q['szer']/2),R(z+q['szer']/2),'z','wykusz|beton')
    Z=luk(w); I=luk(w,WYK['gr']); G=luk(w,WYK['szyba']); e=.15; kon=lambda q:(q[0],e) if w['n']=='front' else (e,q[1]); PIER=[kon(Z[0])]+Z+[kon(Z[-1]),kon(I[-1])]+I[::-1]+[kon(I[0])]
    for p in range(w['p0'],w['p1']+1):
        y=Y(p); ost=p==w['p1']; pas_=p==w['p0'] and w['n']=='front'
        if not pas_: B.pryzmat(do_sciany(w,Z),y-(.3 if p==w['p0'] else WYK['plyta']),y,'y','wykusz|beton')
        B.pryzmat(PIER,y-(0 if pas_ else .05),y+(WYK['attyka'] if ost else WYK['pas']),'y','wykusz|beton')
        if ost: continue
        v0,v1=y+WYK['pas'],y+H-WYK['plyta']
        for i in range(WYK['N']): a,b=G[i],G[i+1]; SZ_.append(([(a[0],a[1],v0),(b[0],b[1],v0),(b[0],b[1],v1),(a[0],a[1],v1)],'wykusz'))
        s=WYK['slupek']/2
        for i in (5,10,15): a,b=G[i-1],G[i+1]; L=math.hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/L*s,(b[1]-a[1])/L*s); n=(-d[1],d[0]); q=G[i]; RAMY.pryzmat([(q[0]+d[0]*i_+n[0]*j,q[1]+d[1]*i_+n[1]*j) for i_,j in ((-1,-1),(1,-1),(1,1),(-1,1))],v0-.04,v1+.04,'y','slupek|detale-grafit')
def elewacja():
    y0,y1=PAS['y']; B.pryzmat(PAS['obrys'],y0,y1,'y','pas|beton'); Z=ZEBRA_F
    for x,p in zip(Z['x'],Z['dol']): B.pud(x,x+Z['szer'],Y(p),y0+.1,-Z['wys'],.1,'zebro|beton'); B.pud(x,x+Z['szer'],Y(Z['gora_od']),D-2.3,-Z['wys2'],.1,'zebro|beton')
    Z=ZEBRA_L
    for a,b in Z['okna']:
        for u in (a-Z['szer'],b): B.pud(-Z['wys'],.1,y1-.1,D-2.3,R(u),R(u+Z['szer']),'zebro|beton')
    for q in BELKI: B.pud(*q,'belka-gorna|beton')
    for w in WYKUSZE: wykusz(w)
    L=LOGGIE; z0,z1=L['z']; x=L['x']
    for a,b in L['p']:
        for p in range(a,b): B.pud(25.1,x,Y(p)-.1,Y(p)+.1,z0,z1,'loggia|beton'); B.pud(x-.17,x,Y(p),Y(p)+1.05,z0,z1,'loggia|beton')
        B.pud(25.1,x,Y(b)-.1,Y(b)+.2,z0,z1,'loggia|beton')
        for z in L['slupy']: B.pud(25.1,x-.05,Y(a),Y(b),z,R(z+.25),'loggia|beton')
    F_=TYL_FILARY; y0,y1=F_['y']
    def filar(a,b,u,v):   # w ścianę wchodzi 15 cm, ale nie w płaszczyźnie boku budynku
        a_,b_=(a+.1 if a==0 else a),(b-.1 if b==25.2 else b); P=[(a_,33.45),(b_,33.45)]+([(b_,33.6),(b,33.6)] if b_<b else [])+[(b,F_['z']),(a,F_['z'])]+([(a,33.6),(a_,33.6)] if a_>a else []); B.pryzmat(P,u,v,'y','filar-tyl|beton')
    for a,b in F_['x']: filar(a,b,y0,y1+.1)
    for a,b in ((0,14.5),(20.7,25.2)): filar(a,b,y1,D)
def szyb():
    S=SZYB; t=S['gr']; k=t*math.sqrt(2)
    def wew(P,lustro):
        s=22.6+29.8; Q=[(x,s-z) for x,z in P][::-1] if lustro else P; x0,z0=Q[0]; su=Q[1][0]+Q[1][1]+k
        I=[(x0,z0+t),(su-(z0+t),z0+t),(Q[2][0]+t,su-(Q[2][0]+t)),(Q[2][0]+t,Q[3][1])]; W_=Q+I[::-1]; return [(x,s-z) for x,z in W_] if lustro else W_
    y0=S['dno'][0]-.1; A=Bryly(); A.pryzmat(wew(S['A'],False),y0,S['hA'],'y','szyb|deski'); o=S['otwor']; q=(o['R']-o['r'])/t; os_=lambda r:[(o['x']+cos((i+.5)*pi/4)*r,o['y']+sin((i+.5)*pi/4)*r) for i in range(8)]
    V=[(a,22.5,b) for a,b in os_(o['R']+.1*q)]+[(a,22.6+t+.1,b) for a,b in os_(o['r']-.1*q)]; F=[tuple(range(8)),tuple(range(8,16))[::-1]]+[(i,i+8,(i+1)%8+8,(i+1)%8) for i in range(8)]; F=[x[::-1] for x in F] if WL(V,F)<0 else F
    A.dodaj(V,F,'szyb-otwor|beton'); B.dodaj(*z_siatki(suma(A,'skorupa','DIFFERENCE')))
    B.pryzmat(wew(S['B'],True),y0,S['hB'],'y','szyb|deski'); B.pud(-4.7,.1,S['dno'][1],S['dno'][0],22.5,29.9,'fundament|beton')
    M=MASZYNOWNIA; B.sciana('z',.2,M['z'][0],M['z'][1],.3,D-.05,M['y'],[(WINDY[1][0],WINDY[1][1],0,2.25)],'maszynownia|beton'); B.pud(-4.0,.35,M['y']-.3,M['y'],23.2,29.2,'maszynownia|beton')
    for z in (25.5,26.7):
        STAL.pud(-3.2,-3.0,S['dno'][0]-.05,D+2,z,z+.2,'prowadnica|detale-stal')
        for p in range(1,34): STAL.pud(-3.95,-3.15,Y(p)-.1,Y(p)+.1,z+.05,z+.15,'prowadnica|detale-stal')
    for z0,p in ((23.5,1),(26.6,15)): STAL.pud(-2.9,-.1,Y(p),Y(p)+2.5,z0,z0+2.4,'kabina|detale-stal')
def WL(V,F):
    s=0
    for f in F:
        a=Vector(V[f[0]])
        for i in range(1,len(f)-1): s+=a.dot(Vector(V[f[i]]).cross(Vector(V[f[i+1]])))
    return s
def wieza():
    W=WIEZA; x0,x1,z0,z1=W['wew']; S1=W['S1']; top=W['top']; tag='wieza|plyty'; a,b,h=W['dostawy']; u0,u1,v0,v1=W['kratka']
    B.pryzmat(S1,FUND,Y(-1),'y','fundament|beton'); lew=[(14.4,33.5),(14.4,40.5),(15.2,41.3),(15.7,41.3),(15.7,40.2),(x0,40.2),(x0,33.5)]; pra=[(16.7,40.2),(16.7,41.3),(20,41.3),(20.8,40.5),(20.8,39.9),(x1-.1,39.9),(x1-.1,40.2)]
    B.pryzmat(lew,-3.65,top,'y',tag); X=Bryly(); X.pryzmat(pra,-3.65,top,'y',tag); X.pud(u0,u1,v0,v1,41.15,41.5,'kratka|detale'); B.dodaj(*z_siatki(suma(X,'wneka','DIFFERENCE')))
    B.pryzmat([(33.5,-3.65),(40.0,-3.65),(40.0,top),(33.5,top)],x1,20.8,'x',tag,[[(a,0),(b,0),(b,h),(a,h)]],lambda p,q:min(p[1],q[1])>=0 and max(p[1],q[1])<=h); prog('z',20.6,(a,b),0,.4); OTW.append(dict(p=0,o='z',c=20.6,a=a,b=b,h=h,t=.4,typ='w',zewn=True))
    y0,yk=W['okna']; ok=[]; pp=PAS['y']; c0,c1=W['szcz']   # szczelina: okna między pasami na wysokości spoczników (spocznik chowa się za betonem)
    for p in range(-1,35):
        a=max(y0,Y(p)+H/2+.25); b=min(yk,Y(p+1)+H/2-.45)
        for u,v in ((a,min(b,pp[0]-.2)),(max(a,pp[1]+.2),b)):
            if v-u>.7 and (not ok or u>ok[-1][1]+.01): ok.append((R(u),R(v)))
    for a,b in ((c0-.1,c0),(c1,c1+.1)): B.pryzmat([(a,40.2),(b,40.2),(b,40.6),(a,40.6)],-3.65,top,'y',tag,osc=lambda p,q:p[0]==q[0] and R(p[0]) in (R(c0),R(c1)))
    v=-3.65
    for a,b in ok+[(top,0)]: B.pryzmat([(c0,v),(c1,v),(c1,a),(c0,a)],40.2,40.6,'z',tag,osc=lambda p,q:p[1]==q[1]); v=b
    for a,b in ok: SZ_.append(([(c0,40.38,a),(c1,40.38,a),(c1,40.38,b),(c0,40.38,b)],'wieza'))
    for p in range(-1,34):
        y=Y(p)+H/2
        if y-.45>y0-.5 and not(y+.25>pp[0]-.1 and y-.45<pp[1]+.1): B.pud(c0-.05,c1+.05,y-.45,y+.25,40.5,41.15,'wieza-pas|beton')
    B.pud(x0-.2,x1+.2,D-ST,D,33.4,35.7,'strop|tynk')   # przedsionek na dachu
    B.pryzmat(S1,top,top+W['dach'],'y','wieza-dach|beton'); B.sciana('x',33.75,x0-.1,x1+.1,.3,D-.05,top+.05,[(15.3,16.9,0,2.25)],tag)
    sx0,sx1,sz0,sz1=W['szyb']; dx0,dx1,dh=W['drzwi']; ot=[(dx0,dx1,R(Y(p)),R(Y(p)+dh)) for p in range(-1,35)]
    B.pryzmat([(18.1,-3.65),(x1+.1,-3.65),(x1+.1,top+.05),(18.1,top+.05)],35.6,35.8,'z','sciana|tynk',[[(a,b),(c,b),(c,e),(a,e)] for a,c,b,e in ot],lambda p,q:dx0-.01<=min(p[0],q[0]) and max(p[0],q[0])<=dx1+.01)
    for p in range(-1,35): B.pud(dx0-.02,dx1+.02,Y(p)-ST,Y(p),35.5,35.8,'prog|detale'); OTW.append(dict(p=p,o='x',c=35.7,a=dx0,b=dx1,h=dh,t=.2,typ='winda',zewn=False))
    B.pud(18.1,18.3,-3.65,top+.05,35.6,40.3,'sciana|tynk'); B.pud(18.2,x1+.1,-3.65,top+.05,38.5,38.7,'sciana|tynk'); STAL.pud(18.45,20.25,Y(3),Y(3)+2.4,36.0,38.35,'kabina|detale-stal')
def rama(P,c,os,s=.06,w=.04):
    """rama wielkiej szyby: 6 cm w świetle otworu i 4 cm wpuszczone w beton"""
    n=len(P); P=P if pole(P)>0 else P[::-1]
    def odsun(d):
        O=[]
        for i in range(n):
            a,b,e=P[i-1],P[i],P[(i+1)%n]; u=(b[0]-a[0],b[1]-a[1]); v=(e[0]-b[0],e[1]-b[1]); lu,lv=math.hypot(*u),math.hypot(*v); n1=(-u[1]/lu,u[0]/lu); n2=(-v[1]/lv,v[0]/lv); k=1+n1[0]*n2[0]+n1[1]*n2[1]; O.append((b[0]+(n1[0]+n2[0])/k*d,b[1]+(n1[1]+n2[1])/k*d))
        return O
    A,I=odsun(-w),odsun(s)
    if abs(pole(I))<.02 or pole(I)<0: LOG.append(('rama za duża',P)); return
    if os=='skos': X=Bryly(); X.pryzmat(A,0,.06,'y','rama|detale-grafit',[I]); V,F,t=X[0]; RAMY.dodaj([(x,z,f(x)+.22+y) for x,z,y in V],F,t)
    else: RAMY.pryzmat(A,c-.03,c+.03,os,'rama|detale-grafit',[I])
def wysuniecie():
    Q=SZ; k=KON; W=WYS; q0=25.1; PF=[(q0,f(q0)),(k,f(k)),(k,D),(q0,D)]; OK_=PL['TRO']+PL['WSZ']; wsz=lambda p,q:True
    def wys_sciana(z0,z1,tag,O):   # pełna tarcza minus okna (ścianki okien = ościeże)
        X=Bryly(); X.pryzmat(PF,z0,z1,'z',tag)
        for P in O: X.pryzmat(P,z0-.1,z1+.1,'z','oscieze|beton')
        B.dodaj(*z_siatki(suma(X,'wys','DIFFERENCE')))
    wys_sciana(8.4,8.75,'wys-front|beton',OK_); wys_sciana(33.25,33.6,'wys-tyl|beton',PL['TYL'])
    o=[[(a,Y(32)+.5),(b,Y(32)+.5),(b,Y(32)+3),(a,Y(32)+3)] for a,b in PL['OKK']]; B.pryzmat([(8.6,D-9),(33.4,D-9),(33.4,D),(8.6,D)],k-.35,k,'x','wys-koniec|beton',o,lambda p,q:D-8.9<min(p[1],q[1]) and max(p[1],q[1])<D-.1)
    for i,P in enumerate(OK_): SZ_.append(([(x,8.6,y) for x,y in P],'wysuniecie-skos' if i<len(PL['TRO']) else 'wysuniecie-szczelina'))
    for P in PL['TRO']: rama(P,8.6,'z')
    for P in PL['TYL']: SZ_.append(([(x,33.4,y) for x,y in P],'wysuniecie-tyl'))
    for P in o: SZ_.append(([(k-.2,z,y) for z,y in P],'wielkie')); rama(P,k-.2,'x')
    for a,b in W['plyty']: a_=a-.1 if a==0 else a; B.pryzmat([(Q+a_,f(Q+a_)),(Q+b,f(Q+b)),(Q+b,f(Q+b)+.5),(Q+a_,f(Q+a_)+.5)],8.6,33.4,'z','wys-spod|beton')
    for z in W['belki']: z0=8.6 if z==8.75 else z; z1=33.4 if z>32 else z+.9; B.pryzmat([(q0,f(q0)+.5),(k,f(k)+.5),(k,D-9.9),(k-1.2,D-11.6),(Q+4,D-32.6),(q0,D-41.2)],z0,z1,'z','wys-belka|deski')
    for u in W['poprz']: B.pryzmat([(Q+u,f(Q+u)+.1),(Q+u+.7,f(Q+u+.7)+.1),(Q+u+.7,f(Q+u+.7)-.8),(Q+u,f(Q+u)-.8)],8.9,33.1,'z','wys-poprzeczka|beton')
    for a,b in W['listwy']: B.pryzmat([(q0,f(q0)+a),(k,f(k)+a),(k,f(k)+b),(q0,f(q0)+b)],7.8,8.5,'z','wys-listwa|deski')
    s=W['zebro']
    for x in PL['ZX']:
        y=f(x)+6.6
        if D-1.8-y>.6: B.pryzmat([(x,y),(x+s,f(x+s)+6.6),(x+s,D-1.7),(x,D-1.7)],7.25,8.5,'z','zebro|beton')
    B.pud(q0,k,D-1.8,D+.9,7.1,8.5,'belka-gorna|beton'); zb=[(R(a+.9),b) for a,b in zip(W['belki'],W['belki'][1:])]
    for a,b in W['szyby']:
        for z0,z1 in zb: P=[(Q+a,z0),(Q+b,z0),(Q+b,z1),(Q+a,z1)]; SZ_.append(([(x,z,f(x)+.25) for x,z in P],'wielkie')); rama(P,None,'skos')
# ---------- PARTER, PIWNICA, DOSTAWY ----------
def parter():
    b=BELKI_HOLU; u2,u1=Y(2)-ST,Y(1)-ST
    for i,(z0,z1) in enumerate(b['dol']): B.pud(7.2,17.8,u2-(.75 if i in(1,3) else .55),u2+.05,R(z0),R(z1),'belka-holu|beton')
    for x in b['podl']: B.pud(x,x+.2,u2-.35,u2+.05,.2,12.5,'belka-holu|beton'); B.pud(x,x+.2,u1-.25,u1+.05,12.5,22.6,'belka-holu|beton')
    for z0,z1 in b['pas']: B.pud(7.2,17.8,u1-.4,u1+.05,R(z0),R(z1),'belka-holu|beton')
    W=WIDOWNIA; B.pud(7.15,15.75,Y(3)-ST,Y(3),W['podest'],12.55,'widownia|deski')
    for z0,z1,h in W['stopnie']: B.pud(7.15,15.75,Y(2)-.05,Y(2)+h,z0,z1+.02,'widownia|deski')
    q=PODCIAG; B.pud(*q['x'],*q['y'],*q['z'],'podciag|beton')
    for z0,z1 in q['slupy']: B.pud(*q['x'],Y(-1)-.05,q['y'][1],z0,z1,'slup|beton')
    B.pud(0,25.2,FUND,Y(-1),0,33.6,'fundament|beton'); d=DOSTAWY; x0,x1=d['x']
    B.pud(x0,x1,-1.0,0,33.5,d['z'],'dostawy|taras'); B.pryzmat([(d['z']-.1,0),(d['z'],0),(d['rampa'],TEREN),(d['rampa'],-1.0),(d['z']-.1,-1.0)],x0+.1,x1,'x','dostawy|taras')
    a,b_,y0,y1,z=d['daszek']; B.pud(a,b_,y0,y1,33.5,z,'dostawy-daszek|beton'); x0,x1,S=STOPNIE_T
    for z0,z1,t in S: B.pud(x0,x1,-1.0,t,z0-.1,z1,'stopnie|taras')
# ---------- DACH ----------
def dach():
    B.pud(12.5,12.75,D-2.1,D-.3,4.75,4.95,'sciana|tynk')   # domknięcie ściany x 12,45 do narożnika niecki
    B.pryzmat([(0,0),(SZ,0),(SZ,ZW),(KON,ZW),(KON,GL),(0,GL)],D-.4,D,'y','dach|taras',[BAS,KL_DACH])
    B.pryzmat(BAS_Z,D-2.05,D-1.8,'y','niecka|basen'); B.pryzmat(BAS_Z,D-1.9,D+.3,'y','niecka|basen',[BAS]); B.pud(12.9,22.1,D-1.9,D-.75,4.9,12.2,'niecka|basen')
    for i in range(3): B.pud(12.9,22,D-1.9,R(D-1-i*.26),12.1,R(12.75+i*.55),'niecka|basen')
    for x,z in FILARKI: B.pud(R(x-.25),R(x+.25),D-3.65,D-2.0,R(z-.25),R(z+.25),'filarek|beton')
    for a,b,c,e in ATTYKI: B.pud(a,b,D,D+1.1,c,e,'attyka|beton')
    for o,c,a,b,t,h in PAW:
        B.sciana(o,c,a,b,t,D,D+2.45,h,'pawilon|beton')
        for q in h:
            if q[2]>0: okno(o,c,q,D,'pawilon')
            else: OTW.append(dict(p=34,o=o,c=c,a=q[0],b=q[1],h=q[3],t=t,typ='d',zewn=True)); prog(o,c,q,D,t)
    for a,b,c,e,y0,y1 in PAW_DACHY: B.pud(a,b,D+y0,D+y1,c,e,'pawilon-dach|beton')
    for a,b,m in KABINY:
        for u,v in ((a-.05,m-.85),(m-.15,m+.15),(m+.85,b+.05)): B.pud(u,v,D,D+2.05,31.6,31.68,'scianka-niska|tynk')
        B.pud(m-.04,m+.04,D,D+2.05,31.64,33.4,'scianka-niska|tynk')
    for a,b,c,e,h in DONICE: B.pud(a,b,D-.05,D+h,c,e,'donica|beton')
    q=PERGOLA
    for x in q['x']:
        for z in q['z']: B.pud(R(x),R(x+.32),D-.05,D+2.65,z-.16,z+.16,'pergola|beton')
    for z in q['z']: B.pud(q['konc'][0],q['konc'][1],D+2.6,D+2.95,z-.18,z+.18,'pergola|beton')
    for x in q['listwy']: B.pud(x,R(x+.16),D+2.9,D+3.2,26.5,33.3,'pergola|beton')
    q=BAR
    for x in q['x']:
        for z in q['z']: B.pud(x,x+.28,D-.05,D+2.75,z,z+.28,'bar|beton')
    a,b,c,e=q['dach']; B.pud(a,b,D+2.7,D+2.95,c,e,'bar|beton')
    for x,s in ((25,1),(38.6,1),(25,-1),(38.6,-1)):   # drabinki: słupek w brzegu, poręcz nad brzegiem, noga w wodzie
        for u in (0,.5):
            X=x+u; z=24.15 if s>0 else 12.05; w=23.8 if s>0 else 12.4; a,b=sorted((z,w)); STAL.pud(X,X+.05,D+.25,D+1.0,z-.025,z+.025,'drabinka|detale-stal'); STAL.pud(X,X+.05,D+1.0,D+1.05,a-.025,b+.025,'drabinka|detale-stal'); STAL.pud(X,X+.05,D-1.1,D+1.0,w-.025,w+.025,'drabinka|detale-stal')
        for i in range(4): STAL.pud(x+.05,x+.5,R(D-1.0+i*.3),R(D-.96+i*.3),w-.02,w+.02,'drabinka|detale-stal')
def podciagi():
    a,c,y=ANTRESOLA; B.pud(a,c,y,Y(31)-.05,8.7,33.3,'podciag|beton'); q=MASZ_PODC
    for x in q['x']: B.pud(R(x-q['szer']/2),R(x+q['szer']/2),Y(19)-ST-q['wys'],Y(19)-.05,.25,12.55,'podciag|beton')
    for x0,x1,y0,y1,z0,z1,p in KANAL: B.pud(x0,x1,R(Y(p)+y0),R(Y(p)+y1),z0,z1,'kanal|tynk')
# ---------- WEJŚCIE (moduł wymienny) ----------
def wejscie():
    # WEJŚCIE D: jedna bryła z budynkiem. Wymiary z ../../surowa/wejscie_d.py; wszystkie części wchodzą w mur i w siebie nawzajem, więc suma nie zostawia ścianek w środku.
    q=WEJSCIE; x0,x1,h=q['otwor']; F_=.03; lus=lambda P:[(R(25-x),z) for x,z in P]
    def zaok(a,b_,zf,r,n=5): return [(a,.15)]+[(a+r-r*cos(pi/2*i/n),zf+r-r*sin(pi/2*i/n)) for i in range(n+1)]+[(b_-r+r*sin(pi/2*i/n),zf+r-r*cos(pi/2*i/n)) for i in range(n+1)]+[(b_,.15)]
    def stos(RI,tag):      # bryła z pierścieni [(obrys, wysokość)] od dołu do góry
        n=len(RI[0][0]); V=[(R(x),R(z),R(y)) for P,y in RI for x,z in P]; s_=1 if pole(RI[0][0])>0 else -1; t=kawalki([[tuple(p) for p in (RI[0][0] if s_>0 else RI[0][0][::-1])]]); ix=(lambda i:i) if s_>0 else (lambda i:n-1-i); K=(len(RI)-1)*n
        t2=kawalki([[tuple(p) for p in (RI[-1][0] if s_>0 else RI[-1][0][::-1])]]); FF=[(ix(a),ix(c),ix(b_)) for a,b_,c in t]+[(K+ix(a),K+ix(b_),K+ix(c)) for a,b_,c in t2]
        for k in range(len(RI)-1):
            for i in range(n): j_=(i+1)%n; f_=(k*n+i,k*n+j_,k*n+n+j_,k*n+n+i); FF.append(f_ if s_>0 else f_[::-1])
        B.dodaj(V,FF,[tag]*len(FF))
    for w_ in (lambda P:P,lus): B.pryzmat(w_([(9.5,.12),(9.5,-3.15),(10.1,-3.15),(10.1,-.30),(x0,-.30),(x0,.30),(10.55,.30),(10.55,.12)]),-.08,h+.15,'y','wej-mur|kamien')
    d=zaok(8.25,16.75,-3.45,1.05); d_=zaok(8.25+F_,16.75-F_,-3.45+F_,1.05-F_); stos([(d_,h),(d,h+F_),(d,h+.55)],'wej-dach|beton')
    d=zaok(7.8,17.2,-3.9,1.5); d_=zaok(7.8+F_,17.2-F_,-3.9+F_,1.5-F_); stos([(d_,3.6),(d,3.6+F_),(d,4.55-F_),(d_,4.55)],'wej-dach|beton')
    B.pud(x0-.35,x1+.35,h,h+.4,-.4,.30,'wej-dach|beton')
    B.pud(7.97,17.03,-1.0,0,-4.5,.05,'wej-schody|stopnie')
    for k in (1,2,3): B.pud(7.97,17.03,-1.0,R(-.15*k),R(-4.5-.36*k),-4.4,'wej-schody|stopnie')
    zf=-4.5-1.08-.15; o_=[(7.55,.05),(7.55,zf),(8.0,zf),(8.0,.05)]; i_=[(7.55+F_,.05),(7.55+F_,zf+F_),(8.0,zf+F_),(8.0,.05)]
    for w_ in (lambda P:P,lus): stos([(w_(o_),-1.0),(w_(o_),-F_),(w_(i_),0.)],'wej-policzek|beton')
    P=Bryly(); r=q['przedsionek']; X0,X1=r['x']; W_=[w for w in PL['pietra']['0']['sciany'] if abs(w['v1']-3.4)<.001]
    for w in W_:
        P.sciana(w['o'],w['c'],w['a'] if w['o']=='x' else .3,w['b'] if w['o']=='x' else r['z']-.1,w['t'],0,r['h'],[k[:4] for k in w['h']],'przedsionek|kamien')
        for k in w['h']:
            if k[4]=='o': okno(w['o'],w['c'],k,0,'przedsionek')
    P.pud(X0,X1,r['h'],r['h']+r['strop'],.3,r['z'],'przedsionek|kamien'); m2=suma(P,'przedsionek')
    for z in (3.3,):   # wewnętrzna para drzwi przedsionka (zewnętrzne drzwi D: hotel-wejscie.glb): szkło w ramie, dwa skrzydła pośrodku
        c=(x1-x0)/4; O=[(x0-.04,-.03),(x1+.04,-.03),(x1+.04,h+.04),(x0-.04,h+.04)]; pr=2.3; pola=[]
        for i in range(4): A=x0+i*c+(.06 if i==0 else .03); E=x0+(i+1)*c-(.06 if i==3 else .03); pola+=[[(A,.05),(E,.05),(E,pr),(A,pr)],[(A,pr+.06),(E,pr+.06),(E,h-.06),(A,h-.06)]]
        RAMY.pryzmat(O,z-.03,z+.03,'z','rama-wejscia|detale-grafit',pola); SZ_.append(([(x0,z,0),(x1,z,0),(x1,z,h),(x0,z,h)],'wejscie'))
    return None,m2
if __name__=='__main__': exec(open(K_+'zloz.py',encoding='utf8').read())
