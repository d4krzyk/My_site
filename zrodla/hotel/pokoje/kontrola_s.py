# KONTROLA tekstur pokoi s-*: python pok/kontrola_s.py [nazwy]. Kolumny (próg w nawiasie; '!' = przekroczony):
#  szewX, szewY: różnica przez szew / typowa różnica wewnątrz (1,6 i zarazem o 25% ponad najmocniejszą fugę wewnątrz; fuga leżąca na brzegu kafla nie jest błędem); plama: rozrzut jasności po rozmyciu 1/12 kafla, w % (3,2);
#  wyb: najmocniejsza pojedyncza plama w odchyleniach (4,2, liczy się tylko przy plamie > 1,5); zolty: R-B najżółtszego 1% białej powierzchni, lekko rozmytej (18); jasn: średnia luminancja 0-255;
#  proste: % wierszy i kolumn o stałej barwie albo ostrych, idealnie prostych krawędzi przez cały kafel (2)
import sys,glob,os; import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tek/t/'); BIEL='tynk boazeria kaseton glazura-biala'.split()
def szew(C,os_): # różnice sąsiednich kolumn/wierszy, zawijane; [-1] to szew
    D=np.abs(np.roll(C,-1,os_)-C).mean(2).mean(1-os_); w=D[:-1]; return D[-1]/np.median(w),D[-1]>w.max()*1.25
def proste(L):
    n=0
    for A in (L,L.T):
        n+=(A.std(1)<.35).sum()                                    # cały wiersz jednej barwy
        d=np.roll(A,-1,0)-A; m=np.abs(d.mean(1)); r=d.std(1); n+=((m>2.5)&(r<.35*m)).sum() # skok w tym samym miejscu na całej długości = linia od linijki
    return 100*n/(sum(L.shape))
def mierz(f):
    C=np.asarray(Image.open(f).convert('RGB')).astype(float); L=C@[.2126,.7152,.0722]; n=os.path.basename(f)[2:-4]; h,w=L.shape
    (sx,bx),(sy,by)=szew(C,1),szew(C,0); G=gaussian_filter(L,(h/12,w/12),mode='wrap'); pl=100*G.std()/L.mean(); wy=np.abs(G-G.mean()).max()/(G.std()+1e-9); m=C.mean((0,1)); z=np.quantile(gaussian_filter(C[...,0]-C[...,2],h/64,mode='wrap'),.99) if n in BIEL else 0; pr=proste(L)
    B=[sx>1.6 and bx,sy>1.6 and by,pl>3.2,wy>4.2 and pl>1.5,z>18,pr>2]; return n,[sx,sy,pl,wy,z,pr],B,L.mean(),h==w
if __name__=='__main__':
    F=[K+'s-'+a.removeprefix('s-')+'.png' for a in sys.argv[1:]] or sorted(glob.glob(K+'s-*.png')); zle=0; print('%-20s'%'tekstura',*['%7s'%a for a in 'szewX szewY plama wyb zolty proste jasn'.split()])
    for f in F: n,V,B,j,kw=mierz(f); zle+=any(B); print('%-20s'%n,*['%6.2f%s'%(v,'!' if b else ' ') for v,b in zip(V,B)],'%6.0f'%j,'' if kw else 'niekwadratowa')
    print('błędów:',zle,'z',len(F))
