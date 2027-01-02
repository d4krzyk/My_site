# układ parteru i testy: bash par.sh [wzorzec]
S=/tmp/claude-0/s/111232509825/scratchpad; cd $S/pok; export OMP_NUM_THREADS=1; ../bl/v/bin/python parter.py || exit 1; cd ../test; W="${1:-^(szatnia|kiosk|wymiana|kasa|biuro|kierownik|bar|kawiarnia|fryzjer|wc_m|wc_k|kuchnia_b)$}"
for i in 0 1 2 3; do timeout 110 ../bl/v/bin/python t_pokoj.py $i/4 "$W" >/tmp/p$i.txt 2>&1 & done; wait; grep -h Error /tmp/p?.txt
python3 - <<'P'
import json
for i in range(4):
    for k,v in json.load(open(f'd/p-{i}.json')).items():
        if v: print(k); [print('   ',str(u)[:230]) for u in v]
P
