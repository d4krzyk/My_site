S=/tmp/claude-0/s/111232509825/scratchpad; cd $S/hol3; python3 uklad.py|tail -1; cd ../test; timeout 110 ../bl/v/bin/python t_pokoj.py 0/1 '^hol$' ../h | tail -1; python3 -c "
import json
for k,v in json.load(open('d/p-0.json')).items():
    for u in v: print(k,str(u)[:260])"
python3 - <<'P'   # druga próba: bramka w ladzie otwarta
import json
p='/tmp/claude-0/s/111232509825/scratchpad/pok/pokoje.json'; J=json.load(open(p)); h=[r for g in J if g[0]=='Parter' for r in g[1] if r['id']=='hol'][0]; h['m']=[m for m in h['m'] if m[0]!='p_lada_b']; json.dump(J,open(p.replace('.json','-br.json'),'w'))
P
sed 's#pok/pokoje.json#pok/pokoje-br.json#; s#test/d/p-#test/d/br-#' t_pokoj.py > t_br.py; echo "bramka otwarta:"; timeout 100 ../bl/v/bin/python t_br.py 0/1 '^hol$' | tail -1
