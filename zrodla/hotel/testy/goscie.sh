cd /tmp/claude-0/s/111232509825/scratchpad/test
bash ../g.sh
node zrzut-scian.cjs|tail -1; timeout 100 ../bl/v/bin/python t_otwory.py|tail -1
python3 -c "
import json
o=json.load(open('d/o.json'))
for k in o:
    for u in o[k]:
        if k[:3]=='go_': print(k,str(u)[:170])"
