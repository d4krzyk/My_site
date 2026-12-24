# składa bryla-1.png i bryla-2.png z rob/w-*.png
import os
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__))+'/'
try: F=ImageFont.truetype('DejaVuSans.ttf',26)
except OSError: F=ImageFont.load_default(26)
def rzad(L,W):
    I=[(Image.open(K+'rob/w-%s.png'%n).convert('RGB'),t) for n,t in L]; g=10; h=(W-g*(len(I)+1))/sum(i.width/i.height for i,_ in I); R=Image.new('RGB',(W,int(h)+48),(28,28,32)); x=g; d=ImageDraw.Draw(R)
    for i,t in I: w=int(i.width*h/i.height); R.paste(i.resize((w,int(h)),3),(x,44)); d.text((x+4,7),t,font=F,fill=(235,232,225)); x+=w+g
    return R
def plansza(n,Rz,W=2600):
    R=[rzad(r,W) for r in Rz]; A=Image.new('RGB',(W,sum(r.height for r in R)+10),(28,28,32)); y=0
    for r in R: A.paste(r,(0,y)); y+=r.height
    A.save(K+n); print(n,A.size)
plansza('bryla-1.png',[[('fl','Front i lewy bok'),('fp','Front i prawy bok'),('tp','Tył i prawy bok'),('tl','Tył i lewy bok')],[('dachs','Dach'),('wys','Wysunięcie od spodu'),('wykb','Boczny wykusz, piętra 13–17')],[('wej','Wejście (moduł wymienny)'),('tylb','Tył: dostawy i wieża schodów'),('dol','Lewy bok przy ziemi')]])
plansza('bryla-2.png',[[('px','Przekrój podłużny, z = 16,9'),('pxf','Przekrój przez klatkę, z = 30,8'),('pz','Przekrój poprzeczny, x = 12,5')],[('p-1','Piwnica'),('p0','Parter'),('p1','Piętro 1'),('p3','Piętro 3, kino')],[('p12','Piętro 12'),('p26','Piętro 26'),('p33','Piętro 33'),('p34','Dach')]])
