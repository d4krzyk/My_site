# UKŁAD HOLU: jedno źródło dla sceny (hol.py) i dla testów pokoi (wpis „hol” w pokoje.json). Rzecz: [id, x, y, z, obrót]; przód mebla patrzy w −z, obrót 90 w −x, 180 w +z, 270 w +x
# Oś wejścia (x 10,9–14,1) jest pusta od drzwi aż do wind. Z prawej lada, z lewej fotele, prasa i kiosk.
import json,math,random,os
S='/tmp/claude-0/s/111232509825/scratchpad/'; WY=json.load(open(S+'pok/wym.json')); M=[]
XL,XP,ZN=7.35,17.65,.30; CX,CZ=9.90,8.40   # środek dywanu
def d(id,x,z,r,y=0): M.append([id,round(x,3),round(y,4),round(z,3),r%360])
def lok(x0,y0,z0,r):   # punkt w układzie mebla -> w holu
    c,s=math.cos(math.radians(r)),math.sin(math.radians(r)); return lambda x,y,z:(round(x0+x*c+z*s,3),round(y0+y,4),round(z0-x*s+z*c,3))
def sc(id,s,t,y=0,luz=.05):   # plecami do ściany s, t: środek wzdłuż ściany
    b=WY[id][5]+luz; x,z,r={'n':(t,ZN+b,180),'e':(XP-b,t,90),'w':(XL+b,t,270)}[s]; d(id,x,z,r,y); return x,z,r
# ---------- recepcja ----------
LX=15.18; LZ=(5.10,11.90); HL=1.112; TK=(1.0,)
for z in (6.60,8.50,10.40): d('p_lada_r',LX+.20,z,90)
d('p_lada_n',LX+.275,LZ[0]+.275,0); d('p_lada_n',LX+.275,LZ[1]-.275,90); d('p_lada_r',LX+1.50,LZ[0]+.20,0); d('p_lada_b',LX+1.00,LZ[1]-.20,180); d('p_lada_k',LX+1.95,LZ[1]-.20,180)
for z in (7.86,9.76): d('p_pulpit_r',LX+.71,z,90)
d('p_fotel_b',16.24,7.95,86); d('p_fotel_b',16.23,9.62,93)
sc('p_szafka_r','e',8.80); KX,KY,KZ=XP-.002,1.12,8.80; d('p_tablica_k',KX,KZ,90,KY)
n,m,a,b=10,5,.216,.236; L=lok(KX,KY,KZ,90); R=random.Random(11); WL,TY=a/2-.009,-.028   # WL: od środka przegródki do ścianki, TY: plecy
LI={'a':(.010,.115,.132),'b':(.012,.090,.124),'c':(.012,.165,.132)}   # listy: grubość, wysokość, długość
def list_(k,x,y,z,r,kat): X,Y,Z=L(x,y,z); d('p_list_'+k,X,Z,90+r,Y+.0004); M[-1].append(round(kat,2))
def oparty(k,x,y,z,s,kat,r=0):   # dolna krawędź na półce, górna dotyka ścianki po stronie s (-1 lewa, 1 prawa)
    f=math.radians(kat); list_(k,x+s*(WL-LI[k][1]*math.sin(f)-.0006),y,z,0 if s<0 else 180,kat)
def na_nim(k,k0,x,y,z,s,kat0,kat):   # drugi list opiera się o górną krawędź pierwszego, więc stoi bardziej pochylony
    t,h,_=LI[k0]; f,g=math.radians(kat0),math.radians(kat); px=t*math.cos(f)-h*math.sin(f); py=t*math.sin(f)+h*math.cos(f); o0=WL-h*math.sin(f)-.0006
    list_(k,x+s*(o0-px-py*math.tan(g)-.0008),y,z,0 if s<0 else 180,kat)
def o_plecy(k,x,y,kat,skos=0): list_(k,x+skos,y,TY-LI[k][1]*math.sin(math.radians(kat))-.001,90,kat)   # przodem do nas, oparty o plecy
def plasko(k,x,y,z,r): h=LI[k][1]/2; q=math.radians(r); list_(k,x+h*math.cos(q),y,z-h*math.sin(q),r,90)   # leży na półce, trochę wysunięty
# każda przegródka z listem ułożona osobno: kolumna, rząd od dołu, czy wisi klucz
LS={(8,4):(0,lambda x,y:oparty('a',x,y,-.103,1,17)),(9,4):(1,lambda x,y:oparty('b',x,y,-.100,-1,19)),
    (3,4):(0,lambda x,y:plasko('a',x,y,-.104,76)),(1,3):(0,lambda x,y:(oparty('b',x,y,-.104,-1,11),na_nim('a','b',x,y,-.102,-1,11,28))),
    (2,3):(1,lambda x,y:oparty('c',x,y,-.100,1,13)),(6,3):(0,lambda x,y:o_plecy('c',x,y,14,.018)),
    (4,2):(0,lambda x,y:(plasko('b',x,y,-.104,14),)),(8,2):(1,lambda x,y:plasko('b',x,y,-.106,-70)),
    (0,1):(0,lambda x,y:oparty('c',x,y,-.103,-1,27)),(5,1):(0,lambda x,y:(o_plecy('a',x,y,21,-.016),)),
    (7,0):(0,lambda x,y:oparty('b',x,y,-.092,1,38)),(3,0):(1,lambda x,y:oparty('a',x,y,-.100,-1,15))}
for j in range(m):
    for i in range(n):
        x,y=-n*a/2+(i+.5)*a,.030+j*b+(.0095 if j else .0065); q=R.random(); l=LS.get((i,j))
        if (l[0] if l else q<.66): X,Y,Z=L(x,y,-.028); d('p_klucz',X,Z,90,Y)
        if l: l[1](x,y)
d('p_zegar_d',KX,KZ,90,4.35)
for z in (6.15,10.85): d('p_lampka_h',LX+.21,z,90,HL)
d('p_ksiega',LX+.20,8.00,90,HL); d('p_dlugopis',LX+.17,8.40,75,HL); d('p_dzwonek_r',LX+.14,8.95,90,HL); d('p_telefon',LX+.66,10.45,325,.758); d('p_telefon',LX+.66,7.15,215,.758); d('p_kubek',LX+.70,9.05,20,.758); d('p_ks5',LX+.70,7.90,95,.758) if 0 else None
d('p_walizka_g',14.80,9.55,88)
# ---------- fotele na dywanie ----------
d('a_dywan_okragly',CX,CZ,0)
D=.0265-.003   # nogi stoją na dywanie
for x,z,r in ((-.47,-1.12,173),(.47,-1.12,187),(-.47,1.12,7),(.47,1.12,353)): d('p_fotel2_g',CX+x,CZ+z,r,.022)
d('p_lawa_o',CX,CZ,0,.022); d('p_gazeta_b',CX-.25,CZ+.02,0,.022) if 0 else None
d('p_lampa_p',7.80,8.95,0)
# ---------- przy ścianach ----------
sg=sc('p_stojak_g','w',7.86,luz=.075); L=lok(sg[0],0,sg[1],270)
for i in range(4):   # gazeta stoi na półce za listwą i opiera się o półkę wyżej, a najwyższa o plecy stojaka
    f=math.radians(6.6 if i<3 else 17.0); y=.130+i*.280+.0186+.008*math.sin(f); z=-.150+i*.070+.0025+.008*math.cos(f)
    for j,x in enumerate((-.19,.19)):
        if (i,j)==(2,1): continue   # jedną ktoś już wziął
        X,Y,Z=L(x,y,z); d('p_gazeta_'+'abc'[(i+2*j)%3],X,Z,180,Y); M[-1].append(-round(math.degrees(f),2))
d('p_tablica_h',XL+.002,11.28,270,1.15)
d('p_drazki',7.40,29.698,0,1.08); L=lok(7.40,1.08,29.698,0)   # gazety na drążkach na tylnej ścianie, między bagażownią a sprzątaniem; jeden drążek jest wolny
for i,g in ((0,'a'),(1,'b'),(3,'a')): X,Y,Z=L(0,.800-i*.180+.0140,-.077-i*.055); d('p_drazek_'+g,X,Z,270,Y)
d('p_panorama',XP-.002,KZ,90,2.425)   # nad tablicą kluczy
d('p_polka_t',XL,1.65,270); d('p_polka_t',XL,6.10,270)   # na torby, pod okienkami szatni i kiosku
d('p_kwiat',7.80,.76,30); d('p_kwiat',17.20,.76,200); d('p_kwiat',17.18,3.72,100); d('p_kwiat',17.25,22.05,40)
for x in (8.72,9.56): d('p_wozek_b',x,.95,180)
d('p_walizka',8.63,.95,90,.230); d('p_walizka_m',8.86,.90,90,.230); d('p_kosz_h',10.28,.58,0)
sc('p_sofa2_g','n',15.70)
bx,bz,_=sc('p_budka','e',19.30,luz=.045); X,Y,Z=lok(bx,.996,bz,90)(0,0,.20); d('p_telefon',X,Z,90,Y)
sc('p_sofa2_g','e',20.95); sc('p_sofa2_g','w',21.30)
# ---------- to, co widać przez okienka: te same meble i rzeczy co w pokojach parteru ----------
WLASNE=len(M)
for g in json.load(open(S+'pok/pokoje.json')):
    for r in g[1]:
        w={'szatnia':lambda x:True,'kiosk':lambda x:x>2.80,'wymiana':lambda x:True}.get(r['id'])
        if w: M+=[q for q in r['m'] if w(q[1]-(.95 if q[0]=='p_stojak_p' else .62 if q[0]=='p_polka_k' else 0))]
json.dump(M,open(S+'hol3/uklad.json','w'))
if __name__=='__main__':
    p=S+'pok/pokoje.json'; J=json.load(open(p)); g=[g for g in J if g[0]=='Parter'][0][1]; h=[r for r in g if r['id']=='hol'][0]; print({k:(v if k!='m' else len(v)) for k,v in h.items() if k!='S'})
    h['m']=[q for q in M[:WLASNE] if 3.4<q[3]<12.6]; o=h['o']; o.update(lt='p-orzech',oram='p-orzech',dr='d-plycina'); print(len(M),len(h['m'])); json.dump(J,open(p,'w'),ensure_ascii=False,separators=(',',':'))
