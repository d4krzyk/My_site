# Mozaika na lewej ścianie (5,9 x 50,4 m): malowana dużymi płaszczyznami, potem ułożona z kostek. Od dołu: woda, zboże, dwa profile, ptaki, atom, słońce.
import numpy as np, math, sys
from PIL import Image, ImageDraw
S=2; W,H=236,2016; im=Image.new('RGB',(W*S,H*S)); d=ImageDraw.Draw(im); rng=np.random.default_rng(7)
BO,MU,KR,GR,NI,JA,OL,KO,BR=(150,48,48),(236,176,62),(248,236,208),(38,54,112),(58,122,196),(142,192,226),(120,142,62),(226,104,72),(110,58,44)
P=lambda L,c:d.polygon([(x*S,y*S) for x,y in L],fill=c)
def el(x,y,a,b,c): d.ellipse([(x-a)*S,(y-b)*S,(x+a)*S,(y+b)*S],fill=c)
def luk(x,y,a,b,rot,g,c):
    t=np.linspace(0,2*math.pi,90); q=[(x+a*math.cos(u)*math.cos(rot)-b*math.sin(u)*math.sin(rot),y+a*math.cos(u)*math.sin(rot)+b*math.sin(u)*math.cos(rot)) for u in t]
    d.line([(u*S,v*S) for u,v in q],fill=c,width=int(g*S),joint='curve')
def krz(L,n=10): # gładka krzywa przez punkty
    L=np.array(L,float); o=[]
    for i in range(len(L)-1):
        a,b,c,e=L[max(i-1,0)],L[i],L[i+1],L[min(i+2,len(L)-1)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3)))
    return o+[tuple(L[-1])]
# tło: ukośne pasy nieba od granatu po błękit
for i,c in enumerate([MU,KO,JA,JA,NI,JA,NI,NI,GR,NI,GR]):
    y=i*185; P([(0,y+(60 if i else -200)),(W,y-40-(200 if not i else 0)),(W,H),(0,H)],c)
# słońce z promieniami
for k in range(20):
    a=k/20*2*math.pi; r=300 if k%2 else 210
    P([(118,190),(118+math.cos(a-.09)*r,190+math.sin(a-.09)*r),(118+math.cos(a+.09)*r,190+math.sin(a+.09)*r)],KR if k%2 else MU)
for r,c in((92,BO),(78,MU),(58,KO),(38,KR)): el(118,190,r,r,c)
# atom
for k in range(3): luk(118,560,104,40,k*math.pi/3+.5,9,[KR,MU,KR][k])
el(118,560,22,22,BO); el(118,560,11,11,MU)
for a in(.2,2.4,4.5): el(118+96*math.cos(a),560+70*math.sin(a),9,9,KO)
# ptaki
for x,y,s,c in((78,760,1.0,KR),(168,850,.8,KR),(66,935,.7,JA)):
    q=lambda L:[(x+u*s,y+v*s) for u,v in L]
    P(q([(-58,8),(-20,-8),(0,2),(40,-10),(62,-2),(40,8),(6,22),(-26,16)]),c); P(q([(-10,2),(-46,-62),(-22,-58),(22,0)]),c); P(q([(6,0),(34,-66),(50,-52),(30,2)]),MU if c==KR else KR)
# dwa profile: mężczyzna w lewo, kobieta w prawo (jedna duża płaszczyzna, włosy, szyja, cień na policzku)
def profil(ox,oy,k,z,sk,ci,wl,ub,ok):
    q=lambda L:[(ox+z*u*k,oy+v*k) for u,v in L]
    P(q([(-6,150),(-2,212),(-60,240),(-70,560),(150,560),(140,236),(92,206),(94,120)]),ub); P(q([(0,120),(2,214),(44,246),(92,208),(94,90)]),ci)
    tw=krz([(20,0),(2,22),(-4,46),(-1,62),(-9,80),(-21,99),(-19,106),(-6,109),(-11,118),(-10,125),(-6,128),(-10,134),(-7,142),(0,147),(-3,158),(4,170),(20,174),(48,164),(70,146),(90,120),(96,70),(80,10),(50,-10),(20,0)]); P(q(tw),sk)
    P(q([(34,172),(52,120),(50,84),(96,60),(92,120),(70,147),(48,165)]),ci)
    P(q(krz(wl)),ub if ub==BR else GR); P(q(krz([(6,66),(17,60),(32,67),(18,73),(6,66)])),KR); el(*q([(15,67)])[0],4.6*k,5*k,ok); P(q([(1,52),(16,45),(36,51),(36,56),(16,51),(2,57)]),BR); P(q([(-10,125),(12,123),(16,127),(12,131),(-8,132)]),BO)
    P(q([(58,84),(68,78),(74,88),(70,104),(60,102)]),sk)
profil(70,1010,1.0,1,(238,186,142),(206,136,100),[(20,4),(8,20),(24,30),(48,36),(56,60),(60,80),(78,76),(80,112),(100,96),(112,50),(94,-2),(54,-26),(18,-14),(20,4)],BO,GR)
profil(158,1300,1.0,-1,(246,204,164),(222,152,116),[(18,6),(8,24),(30,26),(50,46),(54,82),(52,112),(62,140),(66,190),(100,214),(128,180),(124,60),(100,0),(56,-26),(20,-12),(18,6)],KO,NI)
# zboże przed postaciami
for i,x in enumerate(range(8,W,22)):
    y=1545+(i*53)%90; P([(x-2,y),(x+2,y),(x+4,2016),(x-4,2016)],OL if i%2 else MU)
    for j in range(9):
        for s in(-1,1): P([(x,y+j*17+12),(x+s*11,y+j*17-6),(x+s*4,y+j*17-14),(x,y+j*17-2)],MU if (i+j)%3 else KR)
    P([(x-5,y-2),(x,y-26),(x+5,y-2)],KR)
# ziemia i woda
P([(0,1800),(W,1760),(W,1850),(0,1880)],OL); P([(0,1850),(W,1815),(W,H),(0,H)],BR)
for j,c in enumerate([GR,NI,JA,NI,GR]):
    y=1868+j*30; P([(0,H)]+[(x,y+9*math.sin(x/19+j*1.7)) for x in range(0,W+4,4)]+[(W,H)],c)
a=np.asarray(im.resize((W,H),Image.BOX)).astype(float); K=4
h,w=H//K,W//K; m=a[:h*K,:w*K].reshape(h,K,w,K,3)[:,1:3,:,1:3].mean((1,3)); m*=(1+rng.normal(0,.075,(h,w,1))); m+=rng.normal(0,5,(h,w,3))
o=np.repeat(np.repeat(m,K,0),K,1); g=np.ones((h*K,w*K,1)); g[::K]*=.80; g[:,::K]*=.80; o=np.clip(o*g+8,0,255).astype('uint8')
Image.fromarray(o).save(sys.argv[1],quality=82,method=6); Image.fromarray(o).rotate(90,expand=True).save('mozaika-podglad.png')
