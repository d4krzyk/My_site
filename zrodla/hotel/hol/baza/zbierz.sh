#!/bin/bash
# kopiuje tekstury, czcionki i postać do www/, pakuje bryłę do hol.js (zapas, gdyby .bin nie dał się pobrać)
cd "$(dirname "$0")" || exit 1
N=/home/user/My_site/public/krzyk/nugis; H=../hotel/pl14
for m in piask posadzka deski beton drewno obicie dywan listwa lastryko kolory zegar mozaika; do cp t/$m.png www/; done
cp $N/three.min.js $N/postac.js $N/emotki.js $H/josefin.woff2 $H/josefin-ext.woff2 $H/martian.woff2 www/
# ruch gracza bierzemy prosto z łąki
sed -n '/^const GRACZ=o=>/,/^ return {P,idz,stop,ustaw/p' $N/laka.html > www/gracz.js
python3 - <<'P'
import base64,json
j=json.load(open('www/hol.json')); open('www/hol.js','w').write('window.HOL='+json.dumps({'j':j,'b':base64.b64encode(open('www/hol.bin','rb').read()).decode()})+';')
P
ls -la www | awk '{print $5,$9}'
