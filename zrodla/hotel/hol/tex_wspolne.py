"""Wspólne narzędzia tekstur. Kolejność pracy: 1) materiał liczony w 1024 px tak, jak powstaje naprawdę (skała, słoje, odcisk desek),
2) styl(): sprowadzenie do wyglądu gry (wczesne PS2): pomniejszenie, zmiękczenie drobiazgu, barwy ściągnięte do krótkiej, bliskiej palety, na końcu delikatny ton pędzla."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, median_filter
def G(a,s,mode='wrap'):   # rozmycie Gaussa z zawijaniem, przez FFT (duże promienie bez kosztu)
    s=np.broadcast_to(s,(a.ndim,)); F=np.fft.rfftn(a); n=a.shape
    for i in range(a.ndim): f=(np.fft.rfftfreq if i==a.ndim-1 else np.fft.fftfreq)(n[i]); F=F*np.exp(-2*(np.pi*f*s[i])**2).reshape([-1 if j==i else 1 for j in range(a.ndim)])
    return np.fft.irfftn(F,n,axes=range(a.ndim))
c=lambda h:np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def szum(n,s,seed,ay=1.0):
    r=np.random.default_rng(seed).normal(size=(n,n)); a=G(r,(s*ay,s),mode='wrap'); return (a-a.mean())/a.std()
def fbm(n,s,seed,ay=1.0,okt=4): return sum(szum(n,max(s/2**i,.5),seed+i,ay)*.55**i for i in range(okt))/1.25
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return np.array(a)*(1-t)+np.array(b)*t
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
siatka=lambda n:np.mgrid[0:n,0:n].astype(float)+.5
def wez(a,dy,dx): y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(float); return map_coordinates(a,[y+dy,x+dx],order=1,mode='grid-wrap')
def cegielka(n,pw,ph,przes=.5,okres=None):
    "rząd, numer płyty i odległość od spoiny w układzie na mijankę (rzędy od dołu obrazu)"
    y,x=siatka(n); yo=n-y; r=(yo//ph).astype(int); xx=(x-np.where(r%2,pw*przes,0))%n; k=(xx//pw).astype(int); dx=xx%pw; dy=yo%ph
    return r,k,np.minimum(np.minimum(dx,pw-dx),np.minimum(dy,ph-dy)),dx,dy
def zylki(n,k,seed,szer,falo=1.0,gest=.28):
    """Żyły: wypełnione pęknięcia. k=(kx,ky): kierunek i liczba żył na teksturę; pęknięcia jednej rodziny biegną z grubsza równolegle,
    załamują się i rozchodzą (wygięcie w trzech skalach). Grubość zmienia się wzdłuż żyły aż do zera, po jednej stronie zostaje smuga minerału."""
    y,x=siatka(n); l=n/np.hypot(*k); f=2*np.pi*(k[0]*x+k[1]*y)/n+falo*(1.05*szum(n,l*.75,seed)+.42*szum(n,l*.22,seed+1)+.10*szum(n,l*.07,seed+2))
    a=np.sin(f); gy=(np.roll(a,-1,0)-np.roll(a,1,0))/2; gx=(np.roll(a,-1,1)-np.roll(a,1,1))/2; d=a/np.maximum(np.hypot(gy,gx),.35*2*np.pi/l*.5)
    g=np.clip(szum(n,l*.4,seed+4)*.55+szum(n,9,seed+5)*.16+gest,0,1.6); w=szer*g**1.5; rd=np.exp(-(d/(w+.35))**2)*np.clip(g*1.6,0,1); smuga=np.exp(-np.clip(d,0,None)/(szer*8*g+1))*(d>0)*np.clip(g*1.2-.2,0,1)
    dy,dx=[szum(n,11,seed+6+i)*3.6+szum(n,3.2,seed+8+i)*1.3 for i in (0,1)]; return wez(rd,dy,dx),wez(smuga,dy,dx)   # nierówny, lekko poszarpany brzeg
def styl(a,n,ile=9,sila=.55,miek=.55,ziarno=1):
    "a: obraz 0..1; n: docelowy bok; ile: liczba tonów palety; sila: ile z obrazu przechodzi na paletę"
    m=a.shape[0]//n; b=a.reshape(n,m,n,m,3).mean((1,3)); med=np.stack([median_filter(b[...,k],3,mode='wrap') for k in range(3)],2); b=b*(1-miek)+med*miek
    P=b.reshape(-1,3); L=P@np.array([.3,.59,.11]); o=np.argsort(L); C=np.stack([P[q].mean(0) for q in np.array_split(o,ile)]); X=C@np.array([.3,.59,.11]); l=b@np.array([.3,.59,.11])
    i=np.clip(np.searchsorted(X,l)-1,0,ile-2); t=np.clip((l-X[i])/np.maximum(X[i+1]-X[i],1e-5),0,1); t=gl(.22,.78,t); pal=C[i]*(1-t[...,None])+C[i+1]*t[...,None]
    r=b*(1-sila)+pal*sila; pe=szum(n,n/40,900+ziarno,.55); return np.clip(r*(1+.012*pe[...,None]),0,1)
def zap(a,p): Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save('t/'+p+'.png')
