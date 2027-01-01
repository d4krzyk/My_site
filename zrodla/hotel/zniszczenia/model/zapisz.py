# zapis: ruina.bin + ruina.json (materiał: przesunięcia), światło z cien-*.pkl, tekstury
import pickle,json,numpy as np,glob,os,sys
from PIL import Image,ImageFilter
S='/tmp/claude-0/s/111232509825/scratchpad/'; D=pickle.load(open('bufory.pkl','rb')); C=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('cien-*.pkl'))]; cel=sys.argv[1]; J={}; b=b''; tot=0
for m,d in D.items():
    sw=np.full(len(d['v']),.75) if m=='pret' else sum(c[m][0] for c in C)[C[0][m][1]]; n=len(d['v']); tot+=n//3
    v=np.round(d['v']*200).clip(-32767,32767).astype(np.int16); v=np.c_[v,d['g'].astype(np.int16)]; nr=np.c_[np.round(d['n']*127).astype(np.int8),np.zeros(n,np.int8)]; kol=np.c_[np.round(d['k'].clip(0,1)*255),np.round(sw.clip(0,1)*255)].astype(np.uint8); u=d['u'].astype(np.float32); u=u-np.repeat(np.floor(u.reshape(-1,3,2).min(1)),3,0); uv=np.round(u*1024).clip(0,65535).astype(np.uint16)
    R=np.concatenate([np.ascontiguousarray(a).view(np.uint8).reshape(n,-1) for a in(v,nr,kol,uv.astype(np.uint16))],1); X,inv=np.unique(R,axis=0,return_inverse=True); inv=inv.ravel(); 
    i=inv.astype(np.uint32); J[m]=dict(o=len(b),n=len(X),i=len(b)+X.size,ni=len(i)); b+=X.tobytes()+i.tobytes()
import gzip; open(cel+'/ruina.bin','wb').write(gzip.compress(b,9)); print('po spakowaniu MB',round(os.path.getsize(cel+'/ruina.bin')/1e6,1)); os.makedirs(cel+'/tr',exist_ok=True)
rng=np.random.default_rng(3)
def sz(n,ok):
    a=np.zeros((n,n))
    for o,w in ok: q=rng.random((o,o)); a+=w*np.asarray(Image.fromarray((np.tile(q,(3,3))*255).astype(np.uint8)).resize((n*3,n*3),Image.BICUBIC),float)[n:2*n,n:2*n]/255
    return a/sum(w for _,w in ok)
n=128; a=sz(n,[(6,1),(14,.8),(40,.6)]); p=np.stack([a*.34+.52]*3,-1)*[1,.985,.95]   # przełom: szary beton z kruszywem
for _ in range(330):
    x,y=rng.integers(0,n,2); r=rng.choice([1,1,1.6,2.2]); k=rng.choice([.50,.60,.78,.86])*np.array([1,.97,.92]); yy,xx=np.ogrid[:n,:n]; dx=(xx-x+n//2)%n-n//2; dy=(yy-y+n//2)%n-n//2; m=dx*dx+dy*dy*1.5<r*r; p[m]=k; s_=(dx-1)**2+(dy-1)**2*1.5<r*r; p[s_&~m]*=.82
Image.fromarray((p.clip(0,1)*255).astype(np.uint8)).save(cel+'/tr/przelom.png')
a=sz(n,[(4,1),(9,.9),(24,.7),(64,.35)]); c=sz(n,[(8,1),(32,.6)]); z=np.ones((n,n,3))*[.96,.955,.94]*(.90+.14*c[...,None]); m=a<.40; rant=(a>=.40)&(a<.425); z[m]=(np.array([.66,.655,.63])*(.80+.34*c[...,None]))[m]; z[rant]*=.80
Image.fromarray((z.clip(0,1)*255).astype(np.uint8)).save(cel+'/tr/zew.png')
for m in J:
    if m.startswith('s-'): Image.open(S+f'tek/t/{m}.png').convert('RGB').resize((96,96),Image.BOX).save(cel+f'/tr/{m}.png')
    if m=='deski': Image.open(S+'tek/t/s-deski-beton.png').convert('RGB').resize((128,128),Image.BOX).save(cel+'/tr/deski.png')
json.dump(J,open(cel+'/ruina.json','w'),separators=(',',':')); print('trójkątów',tot,'MB',round(len(b)/1e6,1))
