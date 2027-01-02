# zrzut części wszystkich mebli jednego pliku razem z tym, KTO je zbudował (funkcja, linia, wywołanie) -> d/PLIK.pkl
import sys,os,pickle,importlib,json; S='/tmp/hotel/'; f=sys.argv[1]; I=sys.argv[2:]; sys.argv=['x']; sys.path[:0]=[S+'meb2',S+'bl/meble']
import baza as b, numpy as np
TAG={}; RAM=[]   # znacznik wisi na liście ścian (jej obiekt przechodzi przez obroty i przesunięcia bez kopii)
POM={'dodaj','czesci','z_bm','<module>','<lambda>','<listcomp>','loft','loft3','toczone','rurka','klocek','pud','deska','warstwy','bryla','plyta','pasek','ringi','zam','cap','mocuj','lico','mocuj'}
class L(list):
    def append(s,t):
        k=[]; g=sys._getframe(1)
        while g and g.f_code.co_name not in('czesci','main_'):
            RAM.append(g); k.append((g.f_code.co_name,g.f_lineno,id(g),os.path.basename(g.f_code.co_filename))); g=g.f_back
        if id(t[1]) not in TAG: TAG[id(t[1])]=(k,t[1])
        list.append(s,t)
b.CZ=L(); mod=importlib.import_module(f); import baza2; O={}
def main_(n): b.CZ.clear(); baza2.MEBLE[n](); return list(b.CZ)
J=[x[0] for g in json.load(open(S+'kat/lista.json')) for x in g[1]]+['w_fotel','w_stolik','w_lampa']
J=list(dict.fromkeys(J+[m[0] for g in json.load(open(S+'pok/pokoje.json')) for r in g[1] for m in r['m']]))
import inspect
if f=='P1': J=[n for n in baza2.MEBLE if n[:2]=='p_']
for n in J:
    if n not in baza2.MEBLE or (I and n not in I): continue
    p='P1' if n[0]=='p' else 'W' if n[0]=='w' else 'V2' if n[0] in 'ng' or n[-2:] in('_o','_l') or n=='b_pietrowe' else {'a':'A2','b':'B2','d':'D2'}.get(n[0],'C')
    if (p!='C' and p!=f) or (p=='C' and f not in('C1','C2')) : continue
    C=main_(n); P=[]
    for q in C:
        k=TAG.get(id(q[1]),([],))[0]; P.append(dict(V=np.asarray(q[0],float),F=[[int(v) for v in h] for h in q[1]],m=q[2],kol=q[5],kat=q[4],tag=k))
    O[n]=dict(cz=P,wisi=getattr(baza2.MEBLE[n],'wisi',0)); RAM.clear(); TAG.clear()
pickle.dump(O,open(S+f'test/d/{f}.pkl','wb')); print(f,len(O),sum(len(o['cz']) for o in O.values()))
