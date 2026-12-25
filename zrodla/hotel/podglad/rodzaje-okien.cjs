// uruchamiać w tym katalogu; pokoje.json = pokój za każdym oknem z okna.json (piętro, ściana, nazwa z planu)
// rodzaj okna z planu: co jest w pokoju za szybą -> co widać z zewnątrz
const fs=require('fs');const R=JSON.parse(fs.readFileSync('pokoje.json')),O=JSON.parse(fs.readFileSync('okna.json'));
const N={0:{4:'z',5:'z',7:'z',14:'k',15:'m',18:'m'},1:{7:'z',8:'z',9:'z',11:'z',12:'z',13:'z',16:'m',17:'m'},33:{16:'m',7:'m',6:'m'}};
const f=(p,a)=>{ const n=a.match(/^nr (\d+)/); if(n)return N[p][n[1]]||'m'; if(a[0]==='?')return 'g';
 if(/VIP/.test(a))return 'v'; if(/^Pokój (z salonikiem|narożny|dwuosobowy)/.test(a))return 'p';
 if(/Automaty|Kręgielnia|Dansing|Palarnia|Bufet kina/.test(a)&&p<8)return 'r';
 if(/Sala narad|Kabiny|organizatora|Czytelnia|Fonoteka|Klub szachowy|Kierowniczka|trenerów|Dyżurka|Szef|personelu/.test(a))return 'z';
 if(/Siłownia|Tenis|gimnastyki|Świetlica|plastyczna/.test(a))return 's';
 if(/balowa|Restauracja|Gabinet|Salon|Bar kok|Kawiarnia|muzyczny|karciany|Palarnia/.test(a))return 'k';
 return 'm' };
const L={};O.forEach((o,i)=>{const [p,,a]=R[i];o[9]=f(p,a);(L[o[9]]=L[o[9]]||new Set()).add(a.replace(/\d+/,'#'))});
if(R.length!==O.length)throw 'liczba';for(const k in L)console.log(k,[...L[k]].join(', '));fs.writeFileSync('okna.json',JSON.stringify(O));
