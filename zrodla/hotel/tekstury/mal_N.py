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
def panorama():   # podłużny widok nad tablicą kluczy (2,2 x 0,42 m): zmyślona okolica jak stara, podbarwiona rycina: jezioro, wieś, las, hotel i elektrownia w oddali
    w,h=224,44
    def F(d,g,r):
        q=lambda P,c,m=.35:d.polygon(g([tuple(map(float,p)) for p in P],m),fill=c); xs=np.linspace(-3,w+3,60)
        d.rectangle((0,0,w*8,h*8),fill='#e3d6b6')
        for x,y,l in ((20,8,34),(66,5,26),(120,9,30),(176,6,38)): q([(x,y),(x+l*.3,y-2.2),(x+l*.7,y-1.6),(x+l,y+.6),(x+l*.5,y+1.8)],'#efe6cd')
        for y0,a,f,k,c in ((21,4.2,.040,.6,'#b9bda6'),(25,3.4,.062,2.2,'#98a18a')): q([(x,y0-a*(np.sin(x*f+k)+.35*np.sin(x*f*2.7+k*2))) for x in xs]+[(w+3,h),(-3,h)],c)
        for x,s in ((186,1.),(199,.92)):   # chłodnie kominowe, małe i blade
            q([(x-5*s,28),(x-3.1*s,20),(x-3.5*s,13.5),(x+3.5*s,13.5),(x+3.1*s,20),(x+5*s,28)],'#cdbf9d'); q([(x+.8*s,28),(x+.8*s,14),(x+3.5*s,13.5),(x+3.1*s,20),(x+5*s,28)],'#ab9c7c'); q([(x-2.6,13),(x-4,9.6),(x+1,7),(x+7,4.8),(x+8.5,7.4),(x+3,10.6),(x+2.4,13)],'#f1ead6')
        q([(207,28),(207,17),(209,17),(209,28)],'#8d5a45',.1); q([(171,28),(171,23.4),(181,23.4),(181,28)],'#a9987a',.15)
        for x in np.arange(-2,w+4,3.1):   # las: nierówny grzbiet świerków
            if 96<x<128 or 30<x<70: continue
            t=r.uniform(3.6,7.4); q([(x-2.3,30.5),(x+r.uniform(-.3,.3),30-t),(x+2.4,30.5)],('#66745a','#5a6850','#74806a')[int(r.integers(3))],.25)
        q([(-3,29.4),(60,28.6),(120,29.3),(w+3,28.8),(w+3,h),(-3,h)],'#8f9668')
        x=112; q([(x-6.5,29.6),(x-6.5,8.5),(x-.8,8.5),(x-.8,29.6)],'#efe5cb',.1); q([(x+.8,29.6),(x+.8,5.2),(x+7,5.2),(x+7,29.6)],'#f4ecd6',.1); q([(x-.8,29.6),(x-.8,10),(x+.8,10),(x+.8,29.6)],'#7d3a3a',.05); q([(x+7,12.4),(x+7,6.6),(x+16,6.6),(x+16,8.6)],'#d9ccac',.1); q([(x+7,29.6),(x+7,13),(x+10,13),(x+10,29.6)],'#c9bb9a',.1)   # hotel
        for a in (x-5.2,x-3.2,x+2.4,x+4.8): d.rectangle((a*8,(11 if a<x else 8)*8,(a+1)*8,27*8),fill='#8b8f8c')
        for x,s,c in ((33,1.05,'#8d5240'),(40,.9,'#a0644c'),(47,1.15,'#8d5240'),(55,.95,'#9a5a45'),(62,.85,'#a0644c')):   # wieś
            q([(x-3*s,31),(x-3*s,27.4),(x+3*s,27.4),(x+3*s,31)],'#e6d9b9',.12); q([(x-3.7*s,27.7),(x-2.3*s,24.6),(x+2.3*s,24.6),(x+3.7*s,27.7)],c,.12); d.rectangle(((x-.6)*8,28.4*8,(x+.7)*8,30*8),fill='#6f6250')
        q([(14,33.4),(50,31.8),(104,32.6),(150,32),(196,33.6),(232,33.2),(232,39.6),(170,40.8),(110,39.4),(52,41),(6,38.6)],'#8fa6ab',.5); q([(30,34.6),(90,33.8),(150,34.4),(120,35.2),(60,35.4)],'#b4c3c0',.3); q([(120,37.4),(170,36.6),(205,37.4),(160,38.4)],'#7d959b',.3)
        for x,y in ((78,36.4),(146,35.4)): q([(x-3.4,y),(x+3.6,y),(x+2.4,y+1.5),(x-2.4,y+1.5)],'#6d4a38',.12); q([(x-.2,y-.4),(x-.2,y-6),(x+3,y-1)],'#efe5cb',.12); q([(x-.7,y-.5),(x-.7,y-5),(x-2.8,y-.9)],'#d8c9a5',.12)
        q([(-3,h+1),(-3,38.4),(30,40.4),(74,42),(130,40.8),(180,42),(w+3,39),(w+3,h+1)],'#6e7649')
        for x in (9,16,213,219): q([(x-.35,43),(x-.35,31),(x+.4,31),(x+.4,43)],'#5b4b3a',.05); q([(x-3.2,33.5),(x-2.6,27.5),(x,24.8),(x+2.8,27.4),(x+3.3,33),(x,35)],'#59663f' if x%2 else '#6b784c',.5)
    p=P(w,h,'#ffffff',61); p.C=plama(w,h,'#ffffff',F,62); m=p.C.mean(-1,keepdims=True); p.C=m*np.array([1.04,1.0,.90])*.28+p.C*.72; p.ton(p.szum(3,4)*.022); zapisz('p-panorama',p.C)
def ubrania():   # piętnaście ubrań do szatni, po 160×128 px: przód, tył, rękaw i kołnierz; prosto, barwy przygaszone, szwy i guziki jak na kurtce postaci
    U=dict(a=('#7b7872','jod','klapy',1,'#33302f'),b=('#38425a','','klapy',2,'#b08d45'),c=('#6f2f39','','klapy',1,'#2a2224'),d=('#4d5f4d','szt','klapy',1,'#2f2a26'),e=('#a9946f','kra','klapy',1,'#4a372a'),f=('#93703f','','futro',1,'#4a3323'),
        g=('#b7a27c','','klapy',2,'#5b4430'),h=('#9c8468','fut','futro',0,'#5a4031'),i=('#303a50','','klapy',2,'#b08d45'),j=('#7b8769','','okr',1,'#e6dcc2'),k=('#b8923f','','kapt',1,'#33405c'),l=('#8d4f3b','','okr',1,'#e6dcc2'),
        m=('#5c4437','','klapy',1,'#a8894e'),n=('#a45740','','kapt',1,'#33405c'),o=('#58433a','','futro',1,'#b39a72'))
    DL=dict(a=1.08,b=1.04,c=1.06,d=.78,e=.80,f=.84,g=1.12,h=.98,i=.76,j=1.02,k=.90,l=.98,m=.70,n=.84,o=.92); mn=lambda c,q:tuple(int(max(0,min(255,v*255*q))) for v in rgb(c))
    def F(d,g,r):
        for i,(lit,(k,wz,kr,rz,gz)) in enumerate(U.items()):
            ox,oy=i%3*160,i//3*128; dl=DL[lit]; X=lambda x,y,b=0:(ox+(96+x*106 if b else 32-x*106),oy+4-y*105); q=lambda P,c,m=.25,b=0:d.polygon(g([X(x,y,b) for x,y in P],m),fill=c); li=lambda P,c,w=.8,b=0:d.line([tuple(np.array(X(x,y,b))*8) for x,y in P],fill=c,width=int(w*8))
            d.rectangle((ox*8,oy*8,(ox+160)*8,(oy+128)*8),fill=mn(k,1)); c1,c2,c3=mn(k,.88),mn(k,.76),mn(k,1.12)
            if wz=='jod':
                for x in range(0,160,4):
                    for y in range(0,128,4): z=(x//4)%2; d.line([((ox+x+(4 if z else 0))*8,(oy+y)*8),((ox+x+(0 if z else 4))*8,(oy+y+4)*8)],fill=mn(k,1.13),width=10)
            if wz=='szt': [d.line([((ox+x)*8,oy*8),((ox+x)*8,(oy+128)*8)],fill=mn(k,.88),width=10) for x in range(1,160,3)]
            if wz=='kra':
                for v in range(4,160,11): d.rectangle(((ox+v)*8,oy*8,(ox+v+3)*8,(oy+128)*8),fill=mn(k,.86))
                for v in range(3,128,11): d.rectangle((ox*8,(oy+v)*8,(ox+160)*8,(oy+v+2)*8),fill=mn(k,.80)); d.line([(ox*8,(oy+v+5.5)*8),((ox+160)*8,(oy+v+5.5)*8)],fill=mn('#7a4434',1),width=6)
            if wz=='fut':
                for _ in range(520): x,y=r.uniform(2,158),r.uniform(0,126); d.line([((ox+x)*8,(oy+y)*8),((ox+x+r.uniform(-1,1))*8,(oy+y+r.uniform(2.5,4.5))*8)],fill=mn(k,r.uniform(.80,1.16)),width=11)
            for b in (0,1):   # fałdy od bioder w dół: kliny o jeden odcień ciemniejsze, tam gdzie bryła ma dolinę
                for x in (-.082,.082): t=-.50-r.uniform(0,.10); q([(x-.004,t),(x+.004,t),(x*1.35+.020,-dl),(x*1.35-.020,-dl)],c1,.3,b)
                li([(-.27,-dl+.028),(.27,-dl+.028)],c1,.7,b)
            li([(0,-.09),(0,-dl)],c1,.8,1)
            if lit in 'abcgij': q([(-.004,-dl+.30),(.004,-dl+.30),(.006,-dl),(-.006,-dl)],c2,.1,1)
            if lit in 'acl': q([(-.085,-.440),(.085,-.440),(.085,-.480),(-.085,-.480)],c3,.15,1); li([(-.085,-.482),(.085,-.482)],c2,.7,1); [d.ellipse([v*8 for v in (X(x,-.46,1)[0]-1,X(x,-.46,1)[1]-1,X(x,-.46,1)[0]+1,X(x,-.46,1)[1]+1)],fill=mn(gz,1)) for x in (-.066,.066)]
            if lit in 'gdkm': li([(-.19,-.215),(0,-.235),(.19,-.215)],c2,.8,1)
            br=.050 if rz==2 else .012; li([(-br,-.32),(-br,-dl)],c2,.9)   # brzeg zapięcia
            if kr=='klapy':
                kl=mn('#2b2426',1) if lit=='c' else c3 if wz!='kra' else mn(k,1.06); q([(-.040,-.05),(.040,-.05),(0,-.300)],mn('#2e2a2c',1),.1)
                for s in (-1,1): q([(s*.036,-.06),(s*.080,-.150),(s*.066,-.176),(s*.098,-.190),(s*.004,-.345),(s*.002,-.290)],kl,.15); li([(s*.080,-.150),(s*.066,-.176),(s*.098,-.190),(s*.004,-.345)],c2 if lit!='c' else mn('#4b1f28',1),.8)
            for y in ((-.40,-.54,-.68) if rz and lit not in 'dim' else (-.39,-.50,-.61) if rz else ()):
                if lit=='g' and y==-.54: y=-.62
                for x in ((-.045,.045) if rz==2 else (0,)): a,e=X(x,y); z=1.35; d.ellipse(((a-z)*8,(e-z+.5)*8,(a+z)*8,(e+z+.5)*8),fill=c2); d.ellipse(((a-z)*8,(e-z)*8,(a+z)*8,(e+z)*8),fill=mn(gz,1))
            yk=-.60 if dl>.85 else -.54
            for s in (-1,1):   # kieszenie
                if lit in 'abcehi': q([(s*.070,yk),(s*.150,yk+.006),(s*.150,yk-.036),(s*.070,yk-.042)],c3 if wz!='fut' else c1,.15); li([(s*.070,yk-.044),(s*.150,yk-.038)],c2,.9)
                elif lit in 'dmkn': q([(s*.066,yk),(s*.156,yk),(s*.156,yk-.105),(s*.066,yk-.105)],c1,.15); q([(s*.062,yk+.004),(s*.160,yk+.004),(s*.160,yk-.034),(s*.111,yk-.046),(s*.062,yk-.034)],c3,.15)
                elif lit in 'fgojl': li([(s*.090,yk+.03),(s*.125,yk-.095)],c2,1.4)
            if lit=='g':
                for b in (0,1): q([(-.29,-.425),(.29,-.425),(.29,-.468),(-.29,-.468)],mn('#6b5138',1),.1,b)
                a,e=X(-.02,-.4465); d.rectangle(((a-2.6)*8,(e-2.8)*8,(a+2.6)*8,(e+2.8)*8),outline=mn('#b89a55',1),width=8)
            RK=lambda a,b,c:d.rectangle(((ox+128)*8,(oy+a)*8,(ox+160)*8,(oy+b)*8),fill=c); re=4+.60*105
            FU='#e2d5b8' if lit=='f' else '#b9a179' if lit=='o' else '#5d4435'
            if kr=='futro':
                def fu(a,b,x0,x1):
                    d.rectangle(((ox+x0)*8,(oy+a)*8,(ox+x1)*8,(oy+b)*8),fill=mn(FU,1))
                    for _ in range(int((x1-x0)*(b-a)*.22)): x,y=r.uniform(x0+1,x1-1),r.uniform(a,b-1); d.line([((ox+x)*8,(oy+y)*8),((ox+x+r.uniform(-1,1))*8,(oy+y+2)*8)],fill=mn(FU,r.uniform(.84,1.10)),width=10)
                fu(76,128,128,160)
                if lit!='h': fu(4+(dl-.055)*105,4+dl*105+3,0,128); fu(re-7,re+3,128,160); fu(8,4+dl*105,30.6,33.4)
            else:
                RK(re-6,re-5,c2); RK(76,128,mn('#2b2426',1) if lit=='c' else mn(gz,1) if kr=='okr' else c3)
                if kr=='okr': [q([(s*.004,-.10),(s*.086,-.12),(s*.080,-.185),(s*.040,-.205),(s*.006,-.165)],mn(gz,1),.2) for s in (-1,1)]
            d.rectangle(((ox+136)*8,(oy+75)*8,(ox+144)*8,(oy+80)*8),fill=mn('#2e2a2c',1))
    w,h=480,640; p=P(w,h,'#ffffff',71); p.C=plama(w,h,'#ffffff',F,72)
    u=np.where(p.X%160<128,np.abs((p.X%160)%64-32)/32,np.abs(p.X%160-144)/16*.6); p.ton(-.10*np.clip(u-.45,0,1)); p.ton(p.szum(5,6)*.030+p.szum(1,1)*.016); zapisz('p-ubrania',p.C)
# HOL (2026-12-28): ściany w gęstości postaci. Układ fug i desek zostaje z poprzednich tekstur (HOLP), bo UV ścian jest do niego dopasowane; malowane od nowa jest wszystko w środku.
HOLP=KAT+'../../hol3/t-przed/'; HOLT=KAT+'../../hol3/t/'
def _hol(n,p): Image.fromarray((np.clip(p.C,0,1)*255+.5).astype('uint8')).save(HOLT+n+'.png')
def _stary(n,s): return np.asarray(Image.open(HOLP+n+'.png').convert('RGB').resize((s,s),Image.BOX),float)/255
def _wzdluz(p,z,a,b,ile,amp):   # miękkie, długie pociągnięcia pędzla w bok, każde z zanikającymi końcami
    for _ in range(ile):
        x,y,l=z.uniform(0,p.w),z.uniform(0,p.h),z.uniform(a,b); dx=(p.X-x+p.w/2)%p.w-p.w/2; dy=(p.Y-y-z.uniform(-1,1)*dx*.02+p.h/2)%p.h-p.h/2; p.ton(z.choice([-1,.8])*amp*np.exp(-(dx/l)**4-(dy/z.uniform(.6,1.5))**2))
def h_deski():   # beton odciśnięty w szorstkich deskach i pomalowany na biało: szew to wąski, wystający grzebyk, słoje są miękkie
    S=256; p=P(S,S,'#ddd6c9',201); O=np.asarray(Image.open(HOLP+'deski.png').convert('RGB'),float).mean(2)/255; r=p.r; p.ton(p.szum(18,26)*.018)
    for i in range(16):
        y=(p.Y-i*16)%S; W=y<16; L=O[i*32+8:i*32+26].mean(0); jj=[j for j in range(512) if L[j]<np.median(L)-.09]; J=sorted({round(j/2)%S for j in jj}); J=[j for k,j in enumerate(J) if k==0 or j-J[k-1]>3] or [0]
        T=np.zeros((S,S))
        for k,j in enumerate(J): T+=((p.X>=j)&(p.X<(J+[S+J[0]])[k+1]))*r.uniform(-.040,.032)
        if J[0]>0: T+=(p.X<J[0])*r.uniform(-.040,.032)
        p.ton(T*W); f=r.uniform(0,6.28); g=r.uniform(5,11)   # słoje: szerokie pasma płynące wzdłuż deski, w jednym miejscu wokół sęka
        sx,sy=r.uniform(0,S),r.uniform(5,11); dx=(p.X-sx+S/2)%S-S/2; w=y+2.6*np.exp(-(dx/9)**2)*np.sign(y-sy)*np.exp(-abs(y-sy)/5)+.9*np.sin(2*np.pi*p.X/S*r.integers(1,3)+f)
        p.ton(W*np.sin(w*2*np.pi/g*1.6+f)*.020*(.5+.5*np.sin(2*np.pi*p.X/S*r.integers(1,4)+f*2)))
        p.ton(W*((y<1)*.055-(y>=15)*.135-((y>=14)&(y<15))*.045))
        for j in J: p.ton(W*((p.X==j)*-.085+(p.X==(j+1)%S)*.03)*((y>=1)&(y<15)))
    for _ in range(26): x,y=r.integers(0,S),r.integers(0,S); p.C[y,x]*=.80; p.C[(y+1)%S,x]*=1.03   # pory po bąblach powietrza
    _hol('deski',p)
def h_piask():   # ciosany piaskowiec: warstwy osadu idą łagodną falą, krawędzie są lekko obite, fuga jest cofnięta
    from scipy.ndimage import label,distance_transform_edt as dt
    S=256; O=np.asarray(Image.open(HOLP+'piask.png').convert('RGB'),float)/255; F=(np.abs(O-rgb('#b39c8f')).max(2)<.075); from scipy.ndimage import binary_opening as bo; F=bo(F,np.ones((3,3)))|(np.roll(F,1,0)&np.roll(F,-1,0)&F); F=np.asarray(Image.fromarray((F*255).astype('uint8')).resize((S,S),Image.BOX))>110
    N,_=label(~np.tile(F,(3,3))); D=np.minimum(dt(~np.tile(F,(3,3)))[S:2*S,S:2*S],9); N=N[S:2*S,S:2*S].copy(); [N.__setitem__(N==N[y,-1],N[y,0]) for y in range(S) if N[y,0] and N[y,-1]]; [N.__setitem__(N==N[-1,x],N[0,x]) for x in range(S) if N[0,x] and N[-1,x]]; p=P(S,S,'#d9cbb4',202); r=p.r; fala=p.szum(20,30)*5; osad=p.szum(1.6,16)
    for i in np.unique(N[~F]):
        W=(N==i)&~F
        if W.sum()<60: continue
        p.C[W]=rgb(('#ddd2c0','#d8cab6','#e1d8c9','#d6c8b8','#dccfbf')[int(r.integers(5))]); g=r.uniform(17,27); f=r.uniform(0,6.28); w=p.Y+fala*r.uniform(.5,1.2)
        p.ton(W*(np.sin(w*2*np.pi/g+f)*.014+osad*r.uniform(.014,.022)))
    ob=p.szum(3,3); p.ton(p.szum(2,3)*.010*~F); p.ton(((D<=1.5)*(ob>-.2)*.045+(D<=1)*(ob<-.9)*-.10)*~F); up=np.roll(F,1,0)&~F; dn=np.roll(F,-1,0)&~F; p.ton(up*.06-dn*.09); p.C[F]=rgb('#a08c7b'); p.ton(F*p.szum(3,5)*.03)
    print('fuga %.3f kamieni %d'%(F.mean(),len(np.unique(N[~F])))); _hol('piask',p)
def h_boazeria():   # olejna biel na deskach: pędzel szedł wzdłuż, w rowkach zebrał się ciepły cień, a na krawędziach farba jest grubsza
    S=128; p=P(S,S,'#ebe4d6',203); r=p.r; x=p.X%16
    for i in range(8): p.ton((p.X//16==i)*r.uniform(-.022,.016))
    p.ton(p.szum(30,.9)*.012+p.szum(16,8)*.012); O=_stary('boazeria',S).mean(2).mean(0); c=int(np.argmin([O[k::16].mean() for k in range(16)])); d=(p.X-c)%16
    p.ton((d==0)*-.24+(d==1)*.045+(d==15)*-.075+(d==14)*-.025); _hol('boazeria',p)
def h_tynk():   # gładź: duże, ledwo widoczne łaty od pacy, bez fioletowych plam
    S=256; p=P(S,S,'#efe7d8',204); p.ton(p.szum(26,34)*.012); 
    for _ in range(26):
        x,y,a=p.r.uniform(0,S),p.r.uniform(0,S),p.r.uniform(0,3.14); X=(p.X-x+S/2)%S-S/2; Y=(p.Y-y+S/2)%S-S/2; u,v=X*np.cos(a)+Y*np.sin(a),Y*np.cos(a)-X*np.sin(a); e=np.exp(-(u/30)**4-(v/11)**4); p.ton(e*p.r.uniform(-.014,.012)); p.ton(np.exp(-(u/26)**4-((v-11)/.8)**2)*.012)
    _hol('tynk',p)
def h_beton():   # gładki beton belek pod białą farbą: chłodniejszy od tynku, ze słabym śladem sklejki i kilkoma porami
    S=256; p=P(S,S,'#dcd5c9',205); p.ton(p.szum(22,22)*.018+p.szum(3,5)*.008); _wzdluz(p,p.r,14,46,20,.012)
    for _ in range(34): x,y=p.r.integers(0,S),p.r.integers(0,S); p.C[y,x]*=.82; p.C[(y+1)%S,x]*=1.03
    _hol('beton',p)
def h_listwa():   # bordowa farba olejna na drewnie: pociągnięcia wzdłuż listwy, spod farby lekko widać słój
    S=128; p=P(S,S,'#5f262b',206); p.ton(p.szum(24,9)*.055); p.ton(p.szum(22,1.1)*.032); p.kl(np.clip(p.szum(34,2.2)-1.1,0,1)*.30,'#7a3a3c'); p.kl(np.clip(p.szum(30,1.6)-1.3,0,1)*.35,'#46191f'); _hol('listwa',p)
def hol(): h_deski(); h_piask(); h_boazeria(); h_tynk(); h_beton(); h_listwa()
def pietro():   # szklane sople i cztery plakaty (góry, jezioro, jeleń, gruszka): grube plamy, dwie-trzy barwy
    p=P(24,48,'#ead9ae',311); p.ton(np.sin(p.X*2*np.pi/8)*.10+p.szum(3,10)*.06); p.kl((p.X%8<2)*.6,'#fff6da'); p.kl(np.clip(p.szum(5,9)-1,0,1)*.4,'#c9ab6c'); zapisz('p-sople',p.C)
    w,h=240,88
    def F(d,g,r):
        q=lambda P,c,m=.35:d.polygon(g([tuple(map(float,p)) for p in P],m),fill=c); K=lambda x,y,a,b,c,n=22:q([(x+np.cos(t)*a,y+np.sin(t)*b) for t in np.linspace(0,2*np.pi,n,endpoint=False)],c)
        for i,c in enumerate(('#e9e1cc','#d9c48f','#e4dcc8','#c9d0bd')): d.rectangle((i*60*8,0,(i+1)*60*8,h*8),fill=c)
        K(14,20,9,9,'#8f3f2b'); q([(0,74),(16,34),(24,46),(36,22),(60,66),(60,76),(0,76)],'#2c2b2e'); q([(36,22),(29.5,33.5),(35,31),(39,36),(43,34.6)],'#efe8d6',.2); q([(16,34),(12,44),(16,42),(20,46),(20.6,41)],'#efe8d6',.2); [q([(6,y),(54,y),(54,y+1.6),(6,y+1.6)],'#2c2b2e',.15) for y in (79,82.5)]
        x=60; K(x+42,18,8,8,'#a8452f'); q([(x+27,20),(x+27,55),(x+9,55)],'#f3ead2',.2); q([(x+30,14),(x+30,55),(x+46,55)],'#2f4a63',.2); q([(x+8,58),(x+50,58),(x+43,65),(x+14,65)],'#3a2c24',.2)
        for k,y in enumerate((66,71,76)): q([(x+t,y+1.6*np.sin(t*.45+k*2)) for t in np.linspace(0,60,40)]+[(x+60,y+4),(x,y+4)],('#2f4a63','#48708c','#2f4a63')[k],.1)
        x=120; q([(x+20,88),(x+25,66),(x+35,66),(x+40,88)],'#4a3527',.2); q([(x+21,44),(x+25,41),(x+35,41),(x+39,44),(x+37.5,54),(x+34.5,66),(x+32,69),(x+28,69),(x+25.5,66),(x+22.5,54)],'#2a2826',.2); q([(x+27,48),(x+33,48),(x+32,62),(x+28,62)],'#7a5438',.2); q([(x+27.4,64),(x+32.6,64),(x+31,67.6),(x+29,67.6)],'#0f0e0e',.1)
        for s_ in (-1,1): q([(x+30+s_*8,45),(x+30+s_*19,42),(x+30+s_*16,48),(x+30+s_*9,50)],'#2a2826',.2); K(x+30+s_*5.2,51.5,1.1,1.1,'#e9dcba',8)
        for s in (-1,1):
            for A in (((5,42),(9,30),(15,20),(14,8)),((9,30),(20,27),(24,18)),((12,24),(8,14)),((15,19),(23,12))):
                for (a,b),(c,e) in zip(A,A[1:]): n=np.hypot(c-a,e-b); u,v=-(e-b)/n*1.1,(c-a)/n*1.1; q([(x+30+s*(a+u),b+v),(x+30+s*(c+u*.7),e+v*.7),(x+30+s*(c-u*.7),e-v*.7),(x+30+s*(a-u),b-v)],'#2a2826',.15)
        x=180; q([(x+30,22),(x+37,30),(x+39,42),(x+47,54),(x+45,68),(x+35,75),(x+24,75),(x+14,68),(x+13,54),(x+21,42),(x+23,30)],'#5f7a43'); q([(x+30,22),(x+24,32),(x+22,44),(x+15,56),(x+17,66),(x+22,60),(x+25,44),(x+27,32)],'#87a05c',.3); q([(x+29,23),(x+28,12),(x+31.6,11),(x+31.6,23)],'#3a2c24',.2); q([(x+31,15),(x+40,8),(x+50,11),(x+42,18)],'#33432c',.3); K(x+36,58,1.7,2.1,'#2a2826',9); K(x+27,64,1.5,1.9,'#2a2826',9)
    p=P(w,h,'#ffffff',75); p.C=plama(w,h,'#ffffff',F,75); p.ton(p.szum(2,3)*.020); zapisz('p-plakaty',p.C)
def zaplecze():   # juta, karton i ryflowana guma
    p=P(64,64,'#a98f63',301); I=(p.X//2+p.Y//2)%2; p.ton((I-.5)*.085); p.ton(p.szum(9,1.2)*.022+p.szum(1.2,9)*.022+p.szum(10,10)*.030); p.kl((p.szum(1.3,1.3)>2.3)*.35,'#7d6540'); zapisz('p-juta',p.C)
    p=P(64,64,'#ab8457',302); p.ton(np.sin(p.Y*2*np.pi/4)*.012+p.szum(12,14)*.030+p.szum(1,5)*.012); p.kl(np.clip(p.szum(7,9)-1.6,0,1)*.25,'#8a6640'); zapisz('p-karton',p.C)
    p=P(128,128,'#c07f3c',304); v=p.szum(60,3)*.5+p.szum(90,9)*.6; p.ton(v*.050+p.szum(16,1.2)*.018); p.kl(np.clip(p.szum(40,2)-1.3,0,1)*.32,'#9a5c26'); p.kl(np.clip(p.szum(60,26)-.6,0,1)*.25,'#d2944c'); zapisz('p-winda',p.C)   # miodowa okleina kabiny
    p=P(32,32,'#343132',303); p.ton(np.where(p.X%8<3,.20,0)+np.where(p.X%8==3,-.22,0)+p.szum(6,6)*.05); zapisz('p-guma',p.C)
def dach():   # woda w basenie i betonowe płyty tarasu
    p=P(128,128,'#5b9fb8',401); p.ton(p.szum(14,14)*.035); a=p.szum(5,6.5); b=p.szum(6,5); p.kl(np.clip(1-np.abs(a)*5.5,0,1)*.34,'#a9d6de'); p.kl(np.clip(1-np.abs(b)*6.5,0,1)*.24,'#c4e4e6'); zapisz('p-woda',p.C)
    S=208; p=P(S,S,'#b9ae9c',402); m=52; I=(p.X//m).astype(int); J=(p.Y//m).astype(int); t=p.r.uniform(-.055,.055,(4,4)); p.ton(t[J,I]); p.kl(np.clip(p.szum(16,16)-.5,0,1)*.16,'#96897a'); p.kl((p.szum(.8,.8)>1.7)*.30,'#8f8474'); p.kl((p.szum(.8,.8)>1.8)*.34,'#d8cfbd')
    d=np.round(p.r.normal(0,.6,(4,4,2))); x=p.X-I*m+d[J,I,0]*.5; y=p.Y-J*m+d[J,I,1]*.5; p.kl(((x<1)|(y<1))*.55,'#7f7465'); p.kl((((x>=1)&(x<2))|((y>=1)&(y<2)))*.22,'#d9cfbc'); zapisz('s-plyty-taras',p.C)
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
def restauracja():   # restauracja i bary: zielona wykładzina w drobne kropki, kremowe i musztardowe obicie, biały obrus, butelkowe kafle na filar
    p=P(128,128,'#2f4a3a',501); p.ton(p.szum(18,18)*.022); p.ton(p.szum(.7,.7)*.030)
    for i in range(16):
        for j in range(16): x,y=(i*8+(j%2)*4)%128,j*8; A=np.zeros((128,128)); A[y:y+2,x:x+2]=.72 if (i+j)%5 else .5; p.kl(A,'#8ba079'); p.kl(np.roll(A,1,0)*.4,'#22382b')
    zapisz('s-wykladzina-zielen',p.C)
    C=np.asarray(Image.open(KAT+'p-wino.png').convert('RGB'),float)/255; g=C.mean(-1,keepdims=True); g=g/g.mean()
    for n,k,q in (('p-ecru','#d9ccb0',.45),('p-musz','#a97a30',.65),('p-obrus','#ece7db',.22)): zapisz(n,rgb(k)*(1+(g-1)*q))
    p=P(128,128,'#3f6457',503); K=['#35584c','#4a7263','#5b8272','#2f4d46','#6a8f7c']   # kafle 16 x 8 pikseli w przesunięte rzędy, każdy polany szkliwem trochę inaczej
    for j in range(16):
        for i in range(8):
            x,y=(i*16+(j%2)*8),j*8; k=K[p.r.integers(0,5)]; A=np.zeros((128,128)); A[y+1:y+8,(np.arange(x+1,x+16))%128]=.55; p.kl(A,k); A=np.zeros((128,128)); A[y+1:y+3,(np.arange(x+1,x+16))%128]=.16; p.kl(A,'#b9cdb9')
    u=(p.X+(p.Y//8%2)*8)%16; p.kl(((p.Y%8==0)|(u==0))*.8,'#24382f'); p.ton(p.szum(5,3)*.035); zapisz('p-kafle',p.C)
L='pokoje_g mahon oliwka plecionka meble reszta plytki ceratka plakieta ryba szklo drzwi kapa_j warianty granat mata linolea panorama ubrania restauracja'.split()
if __name__=='__main__':
    for n in sys.argv[1:] or L: globals()[n]()
