# podgląd 2D: elewacje i stropy po pęknięciu
import pickle,sys
from PIL import Image,ImageDraw
D=pickle.load(open('pek.pkl','rb'))['PL']
def rys(L,b,sk,plik):
    im=Image.new('RGB',(int((b[2]-b[0])*sk),int((b[3]-b[1])*sk)),(25,28,34)); d=ImageDraw.Draw(im); f=lambda c:[((x-b[0])*sk,(b[3]-y)*sk) for x,y in c]
    for q in L:
        for k in q['K']:
            d.polygon(f(k['g'].exterior.coords),fill=(205,203,196) if k['na'] else (120,45,40) if k.get('spad') else (70,40,40),outline=(120,118,112) if k['na'] else (40,25,25))
    im.save(plik); return im
a=rys([q for q in D if q['r']=='fr' and q['s']=='G'],(9,3,25.3,33),14,'x1.png'); b=rys([q for q in D if q['r']=='pr' and q['s']=='G'],(0,3,18.5,33),14,'x2.png'); c=rys([q for q in D if q['r']=='fr' and q['s']=='R'],(0,88,25.3,123),12,'x3.png'); e=rys([q for q in D if q['r']=='le' and q['s']=='R'],(0,88,23,123),12,'x4.png')
im=Image.new('RGB',(a.width+b.width+c.width+e.width+30,440)); x=0
for i in(a,b,c,e): im.paste(i,(x,0)); x+=i.width+10
im.save('x-el.png')
S=[rys([q for q in D if q['r']=='s' and q['p']==p and q['s']==s],(9,0,25.3,18.6) if s=='G' else (0,0,25.3,22.7),9,'x0.png') for s,R in(('G',range(1,10)),('R',range(26,35))) for p in R]
im=Image.new('RGB',(9*232,400))
for i,q in enumerate(S): im.paste(q,((i%9)*232,(i//9)*190))
im.save('x-st.png')
Q=[q for q in D if q['r']=='szyb']; o=[0,4.2,5.4]
import shapely.affinity as af
L=[dict(K=[dict(k,g=af.translate(k['g'],o[q['p']],0)) for k in q['K']]) for q in Q]
c=rys(L,(-.2,0,8,97),7,'x0.png'); d=rys([q for q in D if q['r']=='wyk'],(0,65,15,77),14,'x0.png'); im=Image.new('RGB',(900,700)); im.paste(c,(0,0)); im.paste(d,(80,0)); im.paste(a,(310,0)); im.paste(b,(560,0)); im.save('x-sz.png')
