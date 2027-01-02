cd /tmp/hotel; export OMP_NUM_THREADS=1
timeout 90 bash tek/p.sh; (cd pok; python3 prl.py); cd test; ../bl/v/bin/python dump.py P1; ../bl/v/bin/python t_model.py P1|tail -1; node zrzut-scian.cjs|tail -1
cp d/p-0.json ../p0.bak
(timeout 100 ../bl/v/bin/python t_otwory.py >/dev/null)& timeout 100 ../bl/v/bin/python t_pokoj.py 0/1 '^prl_(pokoj|lazienka)' >/dev/null; wait; cp d/p-0.json ../prl-p.json; cp ../p0.bak d/p-0.json
python3 -c "
import json
o=json.load(open('d/o.json')); p=json.load(open('../prl-p.json'))
for D in (p,o):
  for k in D:
    if k[:3]=='prl' and D[k]: print(k,*D[k],sep='\n ')
"
python3 - <<'P'   # model z pokoju, którego nie ma w eksporcie, znikał bez śladu
import json,glob
K=set(); [K.update(json.load(open(f))) for f in glob.glob('../tek/kon/*.json')]
for g in json.load(open('../pok/pokoje.json')):
    for r in g[1]:
        b={m[0] for m in r['m']}-K
        if b: print(r['id'],'BRAK MODELI',*b)
P
