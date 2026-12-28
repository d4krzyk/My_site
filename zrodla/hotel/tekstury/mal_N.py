# TEKSTURY W GĘSTOŚCI POSTACI (2026-12-27): postać ma teksturę 256 x 256, ok. 1 piksel na centymetr, szerokie miękkie cienie i jedną-dwie kreski na część.
# Tak samo maluje się tu meble: od razu w docelowej, małej rozdzielczości, a nie przez zmniejszanie dużego obrazu. Wygładza je filtr liniowy karty, jak na Dreamcaście.
import sys,json; import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
KAT='/tmp/claude-0/s/111232509825/scratchpad/tek/t/'; STARE=KAT.replace('/t/','/t0/'); GEST=107   # pikseli na metr
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)])/255
def zapisz(n,C): Image.fromarray((np.clip(C,0,1)*255+.5).astype('uint8')).save(KAT+n+'.png')
class P:
    def __init__(s,w,h,k,z): s.w,s.h=w,h; s.r=np.random.default_rng(z); s.C=np.ones((h,w,3))*rgb(k); s.Y,s.X=np.mgrid[0:h,0:w].astype(float)
    def szum(s,a,b): n=gf(s.r.standard_normal((s.h,s.w)),(a,b),mode='wrap'); return n/n.std()
    def kl(s,A,k): A=np.clip(A,0,1)[...,None]; s.C=s.C*(1-A)+rgb(k)*A
    def ton(s,A): s.C=s.C*(1+A[...,None])
def kreska(p,xs,kd,kj,a=.55,b=.25):   # słój: piksel ciemny, obok jaśniejszy, jak szew na spodniach postaci; xs(y) zmienia się skokami
    y=np.arange(p.h); x=np.round(xs(y)).astype(int)%p.w; m=p.r.random()
    A=np.zeros((p.h,p.w)); A[y,x]=a*np.clip(.45+.9*np.sin(2*np.pi*(y/p.h+m)),0,1); p.kl(A,kd); p.kl(np.roll(A,1,1)*b/a,kj)
def drewno(n,k,kd,kj,z,pasma=.055,ile=5,fala=1.5,S=128,fun=None):
    p=P(S,S,k,z); q=p.szum(26,6); p.ton(q*pasma); p.kl(np.clip(p.szum(40,3)-.9,0,1)*.35,kd)   # szerokie, miękkie pasma wzdłuż deski
    if fun: fun(p)
    for i in range(ile):
        x0=(i+p.r.uniform(.15,.85))*S/ile; f=p.r.uniform(0,6.28); g=p.r.uniform(.4,1)*fala; kreska(p,lambda y:x0+g*np.sin(2*np.pi*y/S+f),kd,kj)
    zapisz(n,p.C)
def mahon(): drewno('p-mahon','#601e17','#4c1813','#83342a',1,.060,0)   # same szerokie, miękkie pasma: pojedyncze ciemne słoje wyglądały jak pęknięcia (uwaga autora)
def oliwka():   # duży romb z jednym kwiatkiem; barwy blisko siebie, więc z daleka obicie jest prawie gładkie
    S=64; p=P(S,S,'#746430',15); p.ton(p.szum(9,14)*.035); m=32; x=np.minimum(p.X%m,m-p.X%m); y=np.minimum(p.Y%m,m-p.Y%m); p.kl((np.abs(x+y-m/2)<.6)*.55,'#565030')
    for a,b in ((0,0),(16,16)):
        X=(p.X-a+m/2)%m-m/2; Y=(p.Y-b+m/2)%m-m/2; R=np.hypot(X,Y); p.kl(((np.maximum(abs(X),abs(Y))<=3)&(np.minimum(abs(X),abs(Y))<=1))*.75,'#a89a62'); p.kl((R<1.2)*.8,'#5a5030')
    zapisz('p-oliwka',p.C)
def plecionka():
    S=32; p=P(S,S,'#b08d3e',16); I=(p.X//4+p.Y//4)%2; p.ton((I-.5)*.10); p.ton(np.where(I==0,(p.Y%4==3),(p.X%4==3))*-.13); p.ton(np.where(I==0,(p.Y%4==0),(p.X%4==0))*.07); zapisz('p-plecionka',p.C)
def zmniejsz(n,w,h,sila=1,barw=0,skad=None):   # jak w starych grach: gotowy obraz zmniejszony do kilkudziesięciu pikseli i zapisany w małej palecie
    i=Image.open((skad or STARE)+n+'.png').convert('RGB').resize((w,h),Image.BOX); C=np.asarray(i,float)/255; m=C.mean((0,1)); C=m+(C-m)*sila
    if barw: q=Image.fromarray((np.clip(C,0,1)*255+.5).astype('uint8')).quantize(barw,Image.MEDIANCUT,dither=Image.NONE); C=np.asarray(q.convert('RGB'),float)/255
    zapisz(n,C)
def reszta():   # ściany, podłogi i szare podkłady pod barwę: ta sama gęstość, mniejszy kontrast
    import glob,os; sys.path.insert(0,KAT+'../../meb2'); import uvm; K={}
    for d in glob.glob(KAT+'../../pok/kafle*.json'): K.update(json.load(open(d)))
    B=dict(uvm.KAFEL); sil={'s-pcv-plecionka':.55,'s-tapeta-prl-paski':.7,'s-olejna-prl':.4}
    for n in [x for x in uvm.BARWIONE if x!='lisc']+[os.path.basename(f)[:-4] for f in sorted(glob.glob(STARE+'s-*.png')+glob.glob(STARE+'d-*.png')) if 'd2-' not in f and '/d-' not in f and 's-szklo' not in f]:
        if not os.path.exists(STARE+n+'.png'): continue
        q=K.get(n,B.get(n,1.2)); W,H=Image.open(STARE+n+'.png').size; drz=n[:2]=='d-'
        w=round(W*256/H/4)*4 if drz else max(16,round(q*GEST/4)*4); h=max(16,round(w*H/W/4)*4)
        if w>=W: w,h=W,H
        zmniejsz(n,w,h,sil.get(n,.9 if n[:2] in('s-','d-') else .35),32)
def plytki():   # białe płytki 15 x 15 cm: 16 pikseli na płytkę, fuga na jeden piksel; czyste, tylko co któraś odrobinę cieplejsza
    p=P(128,128,'#eeebe2',21); k=np.kron(p.r.normal(0,.010,(8,8)),np.ones((16,16))); p.ton(k); u,v=p.X%16,p.Y%16; p.ton(((u==1)|(v==1))*.03); p.kl(((u==0)|(v==0))*.9,'#b9b6b0'); p.kl(((u==15)|(v==15))*.35,'#cfccc4'); zapisz('s-plytki-prl',p.C)
def ceratka():   # ceratka zasłonki: mleczna, w szachownicę dużych kół z lat 70.: granatowy pierścień i niebieski środek, na zmianę z małymi kropkami
    p=P(64,64,'#e9ebe6',31); p.ton(p.szum(9,2)*.012)
    for cx,cy,d in ((16,16,0),(48,48,1)):
        r=np.hypot(p.X-cx+.5,p.Y-cy+.5); p.kl(np.clip(13.2-r,0,1),'#33507a' if d else '#6f9cc0'); p.kl(np.clip(9.2-r,0,1),'#e9ebe6'); p.kl(np.clip(5.6-r,0,1),'#6f9cc0' if d else '#33507a')
    for cx,cy in ((48,16),(16,48)): p.kl(np.clip(3.4-np.hypot(p.X-cx+.5,p.Y-cy+.5),0,1),'#a9c0cf')
    zapisz('p-ceratka',p.C)
def meble():   # forniry, obicia, narzuty i dywany: zmniejszone; siła < 1 uspokaja rysunek, który z daleka robił się plamą albo pasami
    for n,w,h,s in (('p-orzech',128,128,.9),('p-orzech-c',128,128,.9),('p-tek',128,128,.5),('p-jesion',128,128,.85),('p-brzoza',128,128,.8),('p-cytryna',128,128,.7),('p-czeczota',64,64,.55),
        ('p-wino',64,64,.8),('p-zielen',64,64,.75),('p-rdza',64,64,.75),('p-obicie-siwe',64,64,.75),('p-skaj',64,64,.8),('p-zaslona',96,96,.9),('p-adamaszek',64,96,.72),('p-ostroluk',96,96,.95),
        ('p-narzuta',228,152,.95),('p-kapa',228,152,.95),('p-krata',228,152,.9),('p-zygzak',180,120,.95),('p-gobelin',204,138,1),('p-chodnik',288,90,.95),('p-obraz',64,64,1)): zmniejsz(n,w,h,s,16 if n!='p-gobelin' else 24)
    for k in 'krem braz bordo wino schodki kilim kola ramka'.split(): zmniejsz('p-dywan-'+k,240,160,.95,24)
def plama(w,h,tlo,F,z,s=8,drg=.6):   # malowane szkliwo i blacha: figury z ręki na dużym płótnie, zmniejszone do pikseli postaci; F(d,g,r): d rysuje, g(punkty) lekko psuje brzeg
    from PIL import ImageDraw
    r=np.random.default_rng(z); i=Image.new('RGB',(w*s,h*s),tlo); d=ImageDraw.Draw(i)
    def g(P,m=drg):
        O=[]
        for a,b in zip(P,P[1:]+P[:1]): n=max(1,int(np.hypot(b[0]-a[0],b[1]-a[1])/3)); O+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n)]
        J=gf(r.normal(0,1,(len(O),2)),(1.2,0),mode='wrap')*m*1.6; return [tuple((np.array(p)+j)*s) for p,j in zip(O,J)]
    F(d,g,r); return np.asarray(i.resize((w,h),Image.BOX),float)/255
def plakieta():   # trzy płyty obok siebie na 0,90 x 0,545 m: słońce nad polem, gałąź, fale; barwy jak w hotelu, brzeg każdej plamy nierówny
    w,h=96,58; m=w/.90
    def F(d,g,r):
        d.rectangle((0,0,32*8,h*8),fill='#d0a04a'); d.rectangle((32*8,0,64*8,h*8),fill='#e6d8b8'); d.rectangle((64*8,0,w*8,h*8),fill='#8f3f2b')   # uv odwraca strony: z lewej fale, z prawej słońce
        for k,(y,c) in enumerate(((12,'#9c4630'),(25,'#7c3325'),(38,'#9c4630'),(50,'#7c3325'))): xs=np.linspace(-1,33,12); up=[(x,y+2.6*np.sin(x*.40+k*1.7)) for x in xs]; d.polygon(g(up+[(x,yy+6.0-abs(x-16)*.06) for x,yy in up[::-1]]),fill=c)
        d.line([tuple(np.array(p)*8) for p in ((47,53),(48.5,40),(47.5,26),(49,9))],fill='#4d5b38',width=14)
        for y,q,c in ((44,1,'#5f6f44'),(40,-1,'#78875a'),(31,1,'#78875a'),(27,-1,'#5f6f44'),(19,1,'#5f6f44'),(15,-1,'#78875a')): d.polygon(g([(48,y),(48+q*4,y-5),(48+q*10,y-9),(48+q*10.5,y-4),(48+q*6,y+.5)],.35),fill=c)
        cx,cy=80,21
        for k in range(9): a=k*2*np.pi/9+r.normal(0,.10); l=11.5+r.uniform(-1.4,1.6); d.polygon(g([(cx+np.cos(a-.24)*7,cy+np.sin(a-.24)*7),(cx+np.cos(a-.10)*l,cy+np.sin(a-.10)*l),(cx+np.cos(a+.12)*l*.97,cy+np.sin(a+.12)*l*.97),(cx+np.cos(a+.26)*7,cy+np.sin(a+.26)*7)],.3),fill='#d59a45')
        d.polygon(g([(cx+np.cos(a)*7.4,cy+np.sin(a)*6.9) for a in np.linspace(0,2*np.pi,12)[:-1]]),fill='#ecd9a8')
        for y,c in ((43,'#c4813c'),(50,'#6e2c20')): d.polygon(g([(63,y+1),(72,y-1.5),(84,y+.8),(97,y-1),(97,y+5),(80,y+5.5),(63,y+4.6)]),fill=c)
    p=P(w,h,'#ffffff',51); p.C=plama(w,h,'#ffffff',F,52); p.ton(p.szum(4,5)*.030); p.ton((.5-p.Y/h)*.12); zapisz('p-plakieta',p.C)
def ryba():   # miedziana blacha: jasny grzbiet, ciemny brzuch, płytkie wgniecenia od młotka, jedna kreska skrzela i trzy na ogonie
    w,h=68,34; p=P(w,h,'#a9633a',53); p.kl(np.clip(.62-p.Y/h*1.5,0,1)*.75,'#cf8d58'); p.kl(np.clip(p.Y/h*1.7-.80,0,1)*.80,'#6d3622'); p.ton(np.sign(p.szum(1.5,1.7))*.035); X=w-1-p.X   # głowa po prawej stronie obrazka, bo uv odwraca strony
    r=np.hypot((X-9.5)*1.0,(p.Y-17)*.62); p.kl((np.abs(r-8.2)<.6)*(X>9.5)*.75,'#5a2a1a'); p.kl((np.abs(r-9.3)<.55)*(X>9.5)*.40,'#e0a878')
    for q in (-.30,0,.30): p.kl((np.abs(p.Y-17-(X-50)*q)<.6)*(X>54)*.45,'#5a2a1a')
    zapisz('p-ryba',p.C)
def szklo():   # trzy rodzaje szkła w całym hotelu, duży wzór i kilka tonów: bursztynowe w nieregularne bryłki, żłobkowane, mleczne w grubą kratkę
    S=32; p=P(S,S,'#bd7228',54); R=np.random.default_rng(6)   # bursztyn: miękkie bąble w szachownicę, każdy z jednym jaśniejszym bokiem; bez ciemnych linii, bo z nimi szyba wyglądała jak kamienny bruk
    C=[(i*8+4+R.uniform(-1.3,1.3)+(j%2)*4,j*8+4+R.uniform(-1.3,1.3)) for j in range(4) for i in range(4)]; X=np.stack([(p.X-x+16)%32-16 for x,y in C]); Y=np.stack([(p.Y-y+16)%32-16 for x,y in C]); r=np.hypot(X,Y); k=np.argmin(r,0)[None]; w=lambda A:np.take_along_axis(A,k,0)[0]
    p.ton(R.uniform(-.06,.06,16)[k[0]]); p.kl(np.clip(w(r)/5.2-.35,0,1)*.42,'#8f4e1f'); p.kl(np.clip(1-np.hypot(w(X)+1.4,w(Y)+1.4)/3.4,0,1)*.75,'#ecb565')
    zapisz('s-szklo-luska',p.C)
    p=P(S,S,'#a9b8b6',55); q=p.X%8; p.kl((q<2)*.55,'#7f9293'); p.kl(((q>=4)&(q<6))*.60,'#ccd6d1'); p.ton(np.kron(np.random.default_rng(7).normal(0,.03,(1,4)),np.ones((S,8)))+p.szum(7,.1)*.012); zapisz('s-szklo-prazki',p.C)
    p=P(S,S,'#c3d0cc',56); a,b=p.X%8,p.Y%8; p.kl(((a>=6)|(b>=6))*.55,'#93a7a7'); p.kl(((a<2)&(b<6)|(b<2)&(a<6))*.55,'#e2e9e3'); p.ton(np.kron(np.random.default_rng(8).normal(0,.018,(4,4)),np.ones((8,8)))); zapisz('s-szklo-kratka',p.C)
def drzwi():   # skrzydła 108 x 256 px: jedna spokojna barwa, szerokie miękkie pasma, kilka słojów, ku podłodze odrobinę ciemniej
    W,H=108,256
    def d(n,k,z,F,dol=.10): p=P(W,H,k,z); F(p); p.ton(-dol*np.clip(p.Y/H-.45,0,1)); zapisz(n,p.C)
    def fornir(kd,kj,pasma,ile,lustro=False):
        def F(p):
            p.ton(p.szum(60,7)*pasma); p.kl(np.clip(p.szum(80,4)-1,0,1)*.30,kd)
            for i in range(ile): x0=(i+p.r.uniform(.2,.8))*W/ile; f=p.r.uniform(0,6.28); kreska(p,lambda y:x0+1.6*np.sin(np.pi*y/H+f),kd,kj,.42,.18)
        return F
    d('d-fornir','#6d402a',61,fornir('#4c2817','#8a583b',.045,5)); d('d-jesion','#d0a163',62,fornir('#a9743f','#e6c48e',.028,4))
    def pasy(p): fornir('#7a4122','#bd7a4a',.03,2)(p); [p.kl((np.abs(p.X-x*W)<q)*.72,'#5f301b') for x,q in ((.22,3.2),(.50,4.6),(.78,3.2))]
    d('d-pasy','#a15f34',63,pasy)
    def sosna(p):   # osiem szerokich desek w trzech tonach, bez sęków; między deskami jeden ciemny piksel
        s=W/8; k=(p.X//s).astype(int); p.ton(np.array([.02,-.05,.05,-.02,.06,-.04,.03,-.06])[np.clip(k,0,7)]); p.ton(p.szum(50,2.5)*.022); u=p.X-np.floor(p.X/s)*s; p.kl((u<1)*.75,'#8a4f1f'); p.kl(((u>=1)&(u<2))*.40,'#eab36a')
    d('d-sosna','#cc8439',64,sosna)
    bialy=lambda p:(p.ton(p.szum(40,14)*.010),None)[1]
    d('d-biale','#ebe5d8',65,bialy,.06)
    def laz(p): bialy(p); [p.kl(np.clip(4.2-np.hypot(p.X-(28+i*13),p.Y-240),0,1),'#8d8a84') for i in range(5)]; [p.kl(np.clip(4.2-np.hypot(p.X-(28+i*13),p.Y-240),0,1)*np.clip((p.Y-240)/3,0,1)*.6,'#cfcac0') for i in range(5)]
    d('d-lazienka','#ebe5d8',66,laz,.06)
    def skaj(p):   # pikowanie: jeden szew, jaśniejszy górny bok każdego rombu, guzik; bez plam
        a,b=p.X/27+p.Y/32,p.X/27-p.Y/32; f=lambda v:np.abs((v+1)%2-1); A,B=f(a),f(b); ya=((a+1)%2-1); yb=((b+1)%2-1); p.ton(((p.Y/32-1*(np.floor((a)/2)-np.floor(b/2)))-1.0)*0); s1=(a%2)/2; s2=1-(b%2)/2; p.ton((.5-(s1+s2)/2)*.30); p.kl(np.clip(1-np.minimum(A,B)*22,0,1)*.75,'#3f1f15')
        g=np.minimum(np.hypot((p.X-27+27)%54-27,(p.Y-32+32)%64-32),np.hypot((p.X+27)%54-27,(p.Y+32)%64-32)); p.kl((g<2.3)*.9,'#93614a')
    d('d-skaj','#75452f',67,skaj,.08)
def kapa_j():   # jasna odmiana kapy w kwiaty do mahoniu: ten sam rysunek, kremowe tło i ceglaste kwiaty
    C=np.asarray(Image.open(KAT+'p-kapa.png').convert('RGB'),float)/255; j=C.mean(2); j=np.clip((j-np.percentile(j,5))/(np.percentile(j,97)-np.percentile(j,5)),0,1)[...,None]; zapisz('p-kapa-j',rgb('#e2d5ba')*(1-j)+rgb('#96513f')*j)
def pokoje_g():   # do pokoi gości: narzuta w szerokie pasy z lat 70. i trzy dywaniki łazienkowe
    p=P(150,100,'#e3d8c0',81); x0=0; W=[(14,'#e3d8c0'),(7,'#b08a3a'),(13,'#9a4a2c'),(5,'#e3d8c0'),(9,'#6d6f4a'),(5,'#e3d8c0'),(13,'#9a4a2c'),(7,'#b08a3a')]; m=sum(w for w,_ in W); x=(p.X-75+W[4][0]/2+W[0][0]+7+13+5)%m; a=0
    for w,k in W: p.kl(((x>=a)&(x<a+w))*1.,k); a+=w
    p.ton(((p.Y%3)==0)*-.030); p.ton(p.szum(6,6)*.018); zapisz('p-kratka-r',p.C)
    w,h=72,46
    p=P(w,h,'#3b4a68',82); e=lambda q:np.maximum(np.abs(p.X-w/2+.5)/(w/2-q),np.abs(p.Y-h/2+.5)/(h/2-q)); r=lambda q:np.maximum(np.maximum(np.abs(p.X-w/2+.5)-(w/2-q),np.abs(p.Y-h/2+.5)-(h/2-q)),(np.abs(p.X-w/2+.5)+np.abs(p.Y-h/2+.5)-(w/2+h/2-q*2.6))*.7)
    p.kl((np.abs(r(8)+1.5)<1.6)*1.,'#d8cfba'); p.kl((np.abs(r(14)+1.2)<1.2)*1.,'#8fa3b8'); p.ton(np.sign(p.szum(.8,.8))*.028); zapisz('p-dywanik-a',p.C)
    p=P(w,h,'#7a2f2c',83); [p.kl(((np.minimum(p.X,w-1-p.X)>=a)&(np.minimum(p.X,w-1-p.X)<b))*1.,k) for a,b,k in ((6,9,'#dccfb4'),(11,13,'#dccfb4'),(16,21,'#a9803a'))]; p.ton(np.sign(p.szum(.8,.8))*.028); zapisz('p-dywanik-b',p.C)
    p=P(w,h,'#7c8562',84)
    for cx,cy,q in ((18,17,1),(37,30,0),(55,15,1),(4,36,0),(70,38,1)): d=np.hypot(p.X-cx,p.Y-cy); p.kl(np.clip(10.5-d,0,1),'#cfc6a6' if q else '#5d6646'); p.kl(np.clip(6-d,0,1),'#5d6646' if q else '#cfc6a6')
    p.ton(np.sign(p.szum(.8,.8))*.028); zapisz('p-dywanik-c',p.C)
def warianty():   # łazienki w czterech barwach (płytki, lastryko, farba nad płytkami, ceratka, dywanik) i te same tapety w spokojnych barwach na cały pokój
    odl=lambda C,k:np.sqrt(((C-rgb(k))**2).sum(-1))
    otw=lambda n:np.asarray(Image.open(KAT+n+'.png').convert('RGB'),float)/255
    for v,pl,fu,fu2,far,la in (('szalwia','#b9c6ae','#e4e8dc','#cdd6c4','#e6eadf','#b9bfae'),('blekit','#aebfd2','#e3e9ef','#c6d2df','#e4e9ee','#aab4bf'),('piasek','#dcc7a6','#f1e8d8','#e6d7be','#f1e8d8','#c4b196')):
        p=P(128,128,pl,21); k=np.kron(p.r.normal(0,.012,(8,8)),np.ones((16,16))); p.ton(k); u,w=p.X%16,p.Y%16; p.ton(((u==1)|(w==1))*.04); p.kl(((u==0)|(w==0))*.85,fu); p.kl(((u==15)|(w==15))*.35,fu2); zapisz('s-plytki-'+v,p.C)
        C=otw('s-lastryko-prl'); m=C.mean((0,1)); C=rgb(la)*(1+(C-m)/m*.8); zapisz('s-lastryko-'+v,C)
        p=P(128,128,far,33); p.ton(p.szum(12,12)*.008); zapisz('s-farba-'+v,p.C)
    for v,tlo,a,b,c in (('b','#efeae0','#7a2b30','#b8686a','#d9b9ae'),('s','#eceee4','#4f6448','#8fa583','#bccbb2'),('p','#f1e9da','#8f4a30','#c98d5c','#dfc3a0')):
        C=otw('p-ceratka'); T='#e9ebe6 #33507a #6f9cc0 #a9c0cf'.split(); D=np.stack([1/(odl(C,k)+.004)**3 for k in T],-1); D/=D.sum(-1,keepdims=True); zapisz('p-ceratka-'+v,sum(D[...,[i]]*rgb(k) for i,k in enumerate((tlo,a,b,c))))
    w,h=72,46; p=P(w,h,'#b98a5a',85); [p.kl(((np.minimum(p.Y,h-1-p.Y)>=a)&(np.minimum(p.Y,h-1-p.Y)<b))*1.,k) for a,b,k in ((4,7,'#8f4a30'),(9,11,'#ead9bb'),(15,20,'#ead9bb'),(20,26,'#8f4a30'))]; p.ton(np.sign(p.szum(.8,.8))*.028); zapisz('p-dywanik-p',p.C)
    def tapeta(n,nowa,tlo,wz,sila=1.):   # rysunek zostaje, zmienia się tylko grunt i barwa wzoru
        C=otw(n); g=C.sum(-1); a,b=np.percentile(g,3),np.percentile(g,62); A=np.clip((b-g)/(b-a),0,1)[...,None]*sila; F=1+(C.mean(-1,keepdims=True)-gf(C.mean(-1),6,mode='wrap')[...,None])*.12; zapisz(nowa,(rgb(tlo)*(1-A)+rgb(wz)*A)*F)
    for v,tlo,wz in (('n','#e9e5da','#8794a8'),('w','#ebe2d2','#a8716a'),('z','#e8e6d8','#93a084')):
        tapeta('s-tapeta-prl-galazki','s-tapeta-galazki-'+v,tlo,wz,.85); tapeta('s-tapeta-prl-paski','s-tapeta-paski-'+v,tlo,wz,.55)
    def plyc(n,rama,pole,c,j,z):   # drzwi z ramiakiem i dwiema wpuszczonymi płycinami: słój ramiaka wzdłuż listew, pola spokojne
        W,H=108,256; p=P(W,H,rama,z); p.ton(p.szum(50,5)*.045); v=1-p.Y/H; u=p.X/W
        for a,b in ((.075,.40),(.48,.94)): m=((u>.17)&(u<.83)&(v>a)&(v<b)); q=P(W,H,pole,z+3); q.ton(q.szum(70,9)*.07); p.C=np.where(m[...,None],q.C,p.C)
        for y in (.0375,.44,.97): m=(np.abs(v-y)<(.0375 if y<.1 else .04 if y<.9 else .03))&(u>.17)&(u<.83); q=P(W,H,rama,z+5); q.ton(q.szum(3,40)*.045); p.C=np.where(m[...,None],q.C,p.C)
        for x in (.17,.83): p.kl((np.abs(p.X-round(x*W))<.6)*((np.abs(v-.0375)<.0375)|(np.abs(v-.44)<.04)|(np.abs(v-.97)<.03))*.5,c)
        zapisz(n,p.C)
    plyc('d-plycina','#7d4c2f','#8f5a39','#4c2817','#a8734c',91); plyc('d-plycina-j','#c4935a','#d3a56b','#a9743f','#e6c48e',92)
def granat():   # obicie holu: splot jak w p-wino, stonowany granat
    C=np.asarray(Image.open(KAT+'p-wino.png').convert('RGB'),float)/255; g=C.mean(-1,keepdims=True); zapisz('p-granat',rgb('#34415f')*(1+(g/g.mean()-1)*.9))
def mata():   # mata ze słomki na ścianę biura: poziome źdźbła różnej długości, co kilkanaście centymetrów pionowa nitka
    S=128; p=P(S,S,'#c4b295',61); p.ton(p.szum(14,30)*.030); p.ton(np.repeat(p.r.normal(0,.055,(S//2,1)),2,0)[:S]*np.ones((1,S)))
    for i in range(S//2): x=p.r.integers(0,S); d=p.r.integers(18,60); A=np.zeros((S,S)); A[2*i:2*i+2,(np.arange(x,x+d))%S]=.28; p.kl(A,'#a4937a' if i%3 else '#d9ccb3')
    for x in (16,58,101): A=np.zeros((S,S)); A[:,x]=.36; p.kl(A,'#8d7c66'); p.kl(np.roll(A,1,1)*.5,'#dcc9a4')
    zapisz('s-mata',p.C)
def linolea():   # to samo linoleum w rdzy (fryzjer) i w szarej zieleni (biura parteru)
    C=np.asarray(Image.open(KAT+'s-linoleum.png').convert('RGB'),float)/255; g=C.mean(-1,keepdims=True); g=g/g.mean()
    for n,k in (('r','#94604a'),('s','#8d9580')): zapisz('s-linoleum-'+n,rgb(k)*(1+(g-1)*.8))
L='pokoje_g mahon oliwka plecionka meble reszta plytki ceratka plakieta ryba szklo drzwi kapa_j warianty granat mata linolea'.split()
if __name__=='__main__':
    for n in sys.argv[1:] or L: globals()[n]()
