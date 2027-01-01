# bash p.sh [id…]: eksport P1 w czterech procesach -> kon/P1
cd /tmp/claude-0/s/111232509825/scratchpad/tek; export OMP_NUM_THREADS=1; mkdir -p pr-P1; ids="${@:-$(grep IDS z/pspr.txt | cut -d' ' -f2-)}"; for i in ${CZ:-0 1 2 3}; do (for p in 1 2 3; do timeout 280 ../bl/v/bin/python eksport.py P1 -o pr-P1 -c $i/4 $ids > z/p1-$i.txt 2>&1 && break; done) & done; wait; grep -h '!!!\|Error' z/p1-?.txt | cut -c1-400
python3 - <<'P'
import json
B=bytearray(); J={}
for i in range(4):
    while len(B)%4: B.append(0)
    o=len(B); B+=open(f'pr-P1/P1-{i}.bin','rb').read()
    for n,(sk,bb,tr,Q,ci) in json.load(open(f'pr-P1/P1-{i}.json')).items(): J[n]=[sk,bb,tr,[[m,k,vo+o,nv,io+o,ni,*r] for m,k,vo,nv,io,ni,*r in Q],[ci[0]+o,*ci[1:]]]
open('kon/P1.bin','wb').write(B); json.dump(J,open('kon/P1.json','w'),separators=(',',':')); print(len(J),'rzeczy',len(B)//1024,'KB')
P
