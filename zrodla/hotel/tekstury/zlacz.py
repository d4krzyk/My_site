# łączy pr-V2/V2-0..3 w kon/V2.bin + kon/V2.json
import json
B=bytearray(); J={}
for i in range(4):
    while len(B)%4: B.append(0)
    o=len(B); B+=open(f'pr-V2/V2-{i}.bin','rb').read()
    for n,(sk,bb,tr,Q,ci) in json.load(open(f'pr-V2/V2-{i}.json')).items(): J[n]=[sk,bb,tr,[[m,k,vo+o,nv,io+o,ni,*r] for m,k,vo,nv,io,ni,*r in Q],[ci[0]+o,*ci[1:]]]
open('kon/V2.bin','wb').write(B); json.dump(J,open('kon/V2.json','w'),separators=(',',':')); print(len(J),'rzeczy',len(B)//1024,'KB')
