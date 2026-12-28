# testy pokoi: TAG=x bash tst.sh wzorzec [ile części]; kilka naraz może działać z innym TAG
cd /tmp/claude-0/s/111232509825/scratchpad/test; export OMP_NUM_THREADS=1 TAG; N=${2:-4}; rm -f d/p-$TAG[0-9].json
for i in $(seq 0 $((N-1))); do timeout 110 ../bl/v/bin/python t_pokoj.py $i/$N "$1" >/tmp/p$TAG$i.txt 2>&1 & done; wait; grep -h Error /tmp/p$TAG?.txt
TAG=$TAG N=$N python3 - <<'P'
import json,os
for i in range(int(os.environ['N'])):
    try: D=json.load(open(f"d/p-{os.environ['TAG']}{i}.json"))
    except Exception: print('CZĘŚĆ',i,'NIE SKOŃCZONA'); continue
    for k,v in D.items():
        if v: print(k); [print('   ',str(u)[:200]) for u in v]
P
