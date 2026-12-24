# Próbka „po 50 latach”: mapa zużycia ściany frontowej 28,8 x 14,4 m, 1024 x 512 (36 px/m) -> stara/luszcz.png.  R = farba (powyżej połowy jest), G = zacieki, B = zieleń
import numpy as np,json,os
from PIL import Image
from scipy.ndimage import gaussian_filter as G
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('stara',exist_ok=True); H,W=512,1024; p=W/28.8; r=np.random.default_rng(74)
def sz(sy,sx): a=G(r.normal(size=(H,W)),(sy*p,sx*p),mode='wrap'); return a/a.std()
gl=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
y,x=np.mgrid[0:H,0:W]+.5; X=x/p-14.4+12.5; Y=14.4-y/p-.6      # układ hotelu
Z=np.zeros((H,W)); O=[w for w in json.load(open('rob/otwory.json'))['front'] if w[2]<14]
for a,b,y0,y1 in O:      # zacieki pod parapetem: kilka szerokich smug, najsilniej przy końcach parapetu
    if y0<.5: continue
    for k in range(int((b-a)/.42)+2):
        c=r.uniform(a,b) if k>1 else (a+.08,b-.08)[k]; d=r.uniform(.9,2.3); s=r.uniform(.05,.13); t=(y0-Y)/d; Z=np.maximum(Z,np.exp(-((X-c-.03*np.sin(Y*3+k))/(s*(1+.5*np.clip(t,0,1))))**2)*(t>0)*np.clip(1-t,0,1)**.8*r.uniform(.45,.9))
for a,b,y0,d0 in ((7.8,17.2,4.55,1.35),(7.55,17.45,0,.6)):      # brzeg daszku i podest
    for k in range(26): c=r.uniform(a,b); d=r.uniform(.4,1.)*d0; t=(y0-Y)/d; Z=np.maximum(Z,np.exp(-((X-c)/r.uniform(.06,.16))**2)*(t>0)*np.clip(1-t,0,1)*r.uniform(.3,.7))
wil=np.exp(-np.clip(Y+.6,0,99)/1.0)      # wilgoć od ziemi
# odpryski: kanciaste łuski farby (komórki Voronoi ok. 16 cm), które odpadają całymi grupami tam, gdzie jest mokro
S=5.6; n=int(W*H/S**2); P=np.stack([r.uniform(0,W,n),r.uniform(0,H,n)],1); from scipy.spatial import cKDTree as KD
wx,wy=sz(.10,.10)*1.3,sz(.10,.10)*1.3; ix=KD(P,boxsize=(W+1e-6,H+1e-6)).query(np.stack([(x+wx)%W,(y+wy)%H],-1))[1]
D=np.minimum(np.abs((X)%99-X),9); pole=.80*sz(.75,.62)+.42*sz(.28,.25); fug=np.exp(-np.abs((Y+1.8)%3.6-1.8)/.30)      # fugi poziome co 3,6 m
pa=np.zeros((H,W))
for a,b,y0,y1 in O:
    if y0>.5: pa=np.maximum(pa,np.exp(-np.clip(y0-Y,0,99)/.9)*(Y<y0)*np.exp(-np.clip(np.maximum(a-X,X-b),0,99)/.25))
q=pole+1.30*wil+.55*fug+.95*pa-1.22; v=q[P[:,1].astype(int),P[:,0].astype(int)]+r.normal(size=n)*.16; F=np.where(v[ix]>0,0.,1.); F=G(F,.55,mode='wrap')
zi=np.clip(gl(.2,1.5,sz(.35,.5)+2.3*wil+.25),0,1)*np.exp(-(np.clip(Y+.5,0,99)/1.05)**2)
zi=gl(.30,.62,zi+.10*sz(.09,.09)-.02)*.8      # czytelne kępy nalotu, nie mgiełka
A=np.stack([F,np.clip(Z+.10*gl(0,1.5,sz(1.2,.25)),0,1),zi],-1); Image.fromarray((A*255+.5).astype('uint8')).save('stara/luszcz.png',optimize=True); print('farby zostało',(F>.5).mean().round(2))
