import sys; sys.path.insert(0,'/tmp/hotel/meb2'); A=sys.argv[1:]; sys.argv=['x']
import P1; from baza2 import *
for n in A or [n for n in MEBLE if n[:2]=='p_']:
    a,u=sprawdz(n); 
    if u or A: print(n,a,'!!! '+'; '.join(u)[:400] if u else '')
print('IDS',' '.join(n for n in MEBLE if n[:2]=='p_'))
