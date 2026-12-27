# TEKSTURY W GĘSTOŚCI POSTACI (2026-12-27): postać ma teksturę 256 x 256, ok. 1 piksel na centymetr, szerokie miękkie cienie i jedną-dwie kreski na część.
# Tak samo maluje się tu meble: od razu w docelowej, małej rozdzielczości, a nie przez zmniejszanie dużego obrazu. Wygładza je filtr liniowy karty, jak na Dreamcaście.
import sys,json; import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
KAT='/tmp/hotel/tek/t/'; STARE=KAT.replace('/t/','/t0/'); GEST=107   # pikseli na metr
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
def mahon(): drewno('p-mahon','#601e17','#3f1310','#83342a',1,.075,4,1)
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
    for n in [x for x in uvm.BARWIONE if x!='lisc']+[os.path.basename(f)[:-4] for f in sorted(glob.glob(STARE+'s-*.png')+glob.glob(STARE+'d-*.png')) if 'd2-' not in f]:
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
L='mahon oliwka plecionka meble reszta plytki ceratka'.split()
if __name__=='__main__':
    for n in sys.argv[1:] or L: globals()[n]()
