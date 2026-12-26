// NOWE UKŁADY POKOI (2026-12-26): doklejane do wnętrza B.js, korzysta z jego p, W, G, loz, tv, biur, umy, zas
KATALOG.b_pietrowe=k(1,2.1,1.7,O); KATALOG.n_lawa=k(3,3.6,1); KATALOG.n_barierka=k(1.05,1,.9); KATALOG.n_wiadro=k(.34,.34,.4); KATALOG.n_balia=k(1.2,1.2,.75,U);
Object.assign(KATALOG,{c_fortepian:k(1.5,1.9,1.05,U),c_taboret:k(.5,.36,.5,WS),c_mikrofon:k(.44,.44,1.6),c_pulpit:k(.5,.42,1.2),c_perkusja:k(1.5,1.3,1.15,U),c_wzmacniacz:k(.6,.4,.7),c_krzeslo:k(.46,.52,.84,WS),c_sofa:k(1.9,.86,.8,U),c_regal_plyt:k(1.2,.4,1.6,U),c_dywan_okr:k(2.6,2.6,.01,PL),c_donica:k(.6,.6,1.45),c_szafa_grajaca:k(.9,.7,1.5,U),a_walizka:k(.6,.22,.46),d_materace:k(2,1,1,U)});
const pole=(i,f)=>{ const a=POLA[i]; G(17.9,i%2?a+.09:a+2.985,0,i%2?0:1,()=>f(2.895+(i===7?.09:0))); zas(24.8,0,90,...OKN[i]); };
const lazP=V=>{ p('b_wanna',.37,V-.82,270); W('b_wc',1.12,V,0); umy(1.8,V,0); W('b_recznik',2.13,V-1.1,90,.95); p('b_dywanik',1.2,V-.95); W('b_wieszak',1.75,.01,180,1.6); };
const jedno=i=>pole(i,V=>{ lazP(V); W('b_lozko1',2.25,V-.49,270); W('b_szafa',3.35,0,180); biur(4.95,0,180); W('b_szafka_tv',6.9,V-.4,90); p('b_tv',6.67,V-.4,90,.72); p('fotel',6.32,.63,70); p('b_stolik_m',6.55,1.48); p('b_dywan',5.2,1.42); });
const dwa=i=>pole(i,V=>{ lazP(V); W('b_lozko1',2.25,V-.49,270); p('b_szafa',3.35,.485,90); p('b_lozko1',4.73,.485,270); W('b_puf',5.05,V,0); p('b_szafka_tv',6.5,V-.42,70); p('b_tv',6.5,V-.42,70,.72); p('fotel',6.4,.6,80); p('b_dywan',4.75,1.43); });
const duzy=(m,f)=>G(17.9,m,0,0,()=>{ for(const s of [-1,1]) W('b_szafa',.56,s*1.19,s>0?0:180); W('b_szafka_tv',6.9,0,90); p('b_tv',6.67,0,90,.72); f(); });
const lazD=(s)=>{ const V=2.985; G(0,0,0,s>0?0:1,()=>{ p('b_wanna',.37,V-.82,270); W('b_wc',1.12,V,0); umy(1.8,V,0); W('b_recznik',2.13,V-1.1,90,.95); p('b_dywanik',1.2,V-.95); }); };
const trojka=()=>{ duzy(POLA[3],()=>{ lazD(-1); loz(4.4,-2.985,180); W('b_komoda',2.25,-2.1,270); W('b_lozko1',4.2,2.985,0); W('b_nocny',4.95,2.985,0); p('b_lampka',4.95,2.78,0,.5); biur(2.25,2.1,270); p('fotel',6.2,2.35,50); p('b_dywan',4.6,0);
  W('b_regal',.75,2.985,0); W('b_puf',1.72,2.985,0); p('a_walizka',.15,2.3,90); W('b_lustro_d',2.13,2.35,90,.2); }); zas(24.8,0,90,...OKN[2]); zas(24.8,0,90,...OKN[3]); };
const czworkaL=i=>{ duzy(POLA[5],()=>{ lazD(-1); loz(4.4,-2.985,180); W('b_komoda',2.25,-2.1,270); G(0,0,0,0,()=>{ W('b_prysznic',.47,2.985,0); W('b_wc',1.2,2.985,0); umy(1.8,2.985,0); });
  if(i){ W('b_pietrowe',3.6,2.985,0); p('b_stol4',5.55,1.95); p('b_krzeslo',5.55,1.35,180); p('b_krzeslo',5.55,2.55,0); p('b_krzeslo',4.95,1.95,270); p('b_krzeslo',6.15,1.95,90); p('fotel',6.35,-2.3,110); }
  else { biur(2.25,2.1,270); W('b_lozko1',4.15,2.985,0); W('b_nocny',4.88,2.985,0); p('b_lampka',4.88,2.78,0,.5); W('b_lozko1',5.6,2.985,0); p('fotel',6.35,-2.3,110); } p('b_dywan',4.6,0); }); zas(24.8,0,90,...OKN[4]); zas(24.8,0,90,...OKN[5]); };
const prawa=w=>{ jedno(0); dwa(1); trojka(); czworkaL(w); dwa(6); jedno(7); };
const naroznyN=vip=>{ W('b_sofa2',21.525,1.3,90); p('stolik',19.85,1.3); W('b_szafka_tv',17.9,1.3,270); p('b_tv',18.13,1.3,270,.72); p('b_dywanD',19.75,1.7); p('lampa_stojaca',18.2,2.8); if(!vip) zas(0,.3,180,18.2,21.4,.1);
 p('b_wanna',18.27,4.35,270); W('b_wc',19.0,5.45,0); umy(19.7,5.45,0); W('b_recznik',19.2,3.25,180,.95); p('b_dywanik',19.15,4.3);
 W('b_szafa',18.6,8.61,0); W('b_szafa',19.56,8.61,0); W('b_lustro_d',20.45,8.61,0,.2);
 loz(21.675,4.4,270); tv(24.8,2.1,90); W('b_szafa',24.3,8.61,0); biur(23,.3,180); zas(24.8,0,90,3.9,5.4); };
const lewyFrontN=()=>{ // trzyosobowy z wnęką przy oknie
 loz(.4,4.2,270); W('b_lozko1',.95,.3,180); W('b_nocny',1.68,.3,180); p('b_lampka',1.68,.5,0,.5); biur(2.95,.3,180); tv(5.125,3.95,90); W('b_sofa2',6.18,.45,180); p('stolik',6.18,1.95); W('b_szafa',.95,6.55,0); W('b_szafa',1.91,6.55,0); p('b_dywan',3.5,4.2,90); zas(0,.3,180,3.8,5.1); zas(0,.3,180,5.3,7);
 W('b_wanna',4.3,9.325,0); W('b_wc',5.125,7.75,90); umy(2.65,8.4,270); W('b_recznik',2.65,9.03,270,.95); p('b_dywanik',4.2,8.35);
 p('b_lozko1',3.32,9.97,90); p('b_lozko1',3.02,12.01,90); W('b_szafa',4.62,12.5,0); p('b_szafka_tv',.79,9.86,225); p('b_tv',.79,9.86,225,.72); p('fotel',.95,12.02,0); p('b_stolik_m',1.68,12.22); p('b_lampka',1.68,12.22,0,.5); p('b_dywan',3.1,10.98); zas(.4,0,270,10.2,11.8);
 W('b_wanna',1.7,6.65,180); W('b_wc',2.55,7.82,90); umy(2.55,8.45,90); p('b_dywanik',1.6,7.7); zas(.4,0,270,7.2,8.8);
 W('b_konsola',7.075,8.6,90); W('b_lustro',7.075,8.6,90,1.15); p('b_kwiat',6.7,3.0); };
const lewySrodekN=()=>{
 loz(5.75,14.3,180); W('b_szafa',3.94,14.3,180); W('b_sofa2',1.7,14.3,180); p('b_stolik_m',2.85,14.6); p('b_lampka',2.85,14.6,0,.5); p('b_dywan',1.95,15.75); tv(3.5,17.325,0); W('b_konsola',5.3,17.325,0); W('b_lustro',5.3,17.325,0,1.15); W('b_wieszak',8.6,17.325,0,1.6); zas(.4,0,270,14.9,16.5);
 p('b_prysznic',9.44,14.77,90); umy(7.35,14.8,270); W('b_wc',9.9,15.52,90); W('b_recznik',9.2,15.9,0,.95);
 loz(5.6,22.475,0); tv(5.0,17.475,180); W('b_szafa',8.0,17.475,180); W('b_szafa',8.96,17.475,180); biur(2.2,17.475,180); W('b_lozko1',1.6,22.475,0); W('b_nocny',2.33,22.475,0); p('b_lampka',2.33,22.27,0,.5); p('fotel',.95,18.9,290); p('b_stolik_m',.72,19.74); p('b_dywan',3.6,20.4,90); zas(.4,0,270,17.9,19.5);
 W('b_wanna',9.05,22.475,0); W('b_wc',9.9,21.25,90); umy(7.35,21.45,270); W('b_recznik',7.35,22.1,270,.95); p('b_dywanik',8.75,21.45); };
const zBoku=()=>{ // dawny VIP z boku: czteroosobowy i trzyosobowy, wykusz na pół
 loz(7.075,2.2,90); tv(3.26,2.2,270); W('b_szafa',7.075,4.9,90); W('b_szafa',7.075,5.86,90); p('b_dywan',4.4,2.2,90); biur(3.26,6.6,270); zas(0,.3,180,3.8,7);
 W('b_wanna',1.75,.3,180); W('b_prysznic',3.135,2.9,90); umy(.4,3.1,270); umy(.4,3.9,270); W('b_puf',.4,5.1,270); W('b_wc',.4,6.2,270); W('b_recznik',.4,2.2,270,.95); p('b_dywanik',1.6,1.55); p('b_dywanik',1.2,3.5,90);
 W('b_lozko1',7.075,9.6,90); W('b_lozko1',7.075,11.5,90); W('b_nocny',7.075,10.55,90); p('b_lampka',6.87,10.55,0,.5); p('b_sofa3',2.4,10.9,180); p('stolik',2.4,12.15); tv(2.4,14.32,0); p('b_dywanD',2.4,12.1); W('b_szafa',7.8,14.32,0); W('b_szafa',6.84,14.32,0); W('b_wieszak',8.9,14.32,0,1.6);
 p('b_stol_ok',-1.5,11.2); for(const [x,z,o] of [[0,-.76,180],[0,.76,0],[.76,0,90],[-.76,0,270]]) p('b_krzeslo',-1.5+x,11.2+z,o); p('b_kwiat',-.75,9.1); p('b_szezlong',-1.7,13.35,90);
 loz(4.95,14.475,180); W('b_lozko1',1.9,14.475,180); W('b_nocny',2.65,14.475,180); p('b_lampka',2.65,14.68,0,.5); tv(3.2,18.51,0); p('b_dywan',3.4,17.2);
 p('b_sofa2',-2,16.2,270); p('stolik',-.75,16.2); p('b_kwiat',-.75,17.55);
 W('b_szafa',7.4,14.475,180); W('b_szafa',8.36,14.475,180); W('b_konsola',8.2,18.51,0); W('b_lustro',8.2,18.51,0,1.15); W('b_wieszak',9.67,15.6,90,1.6); W('fotel',7.15,18.5,0);
 W('b_wanna',.4,20.6,270); W('b_wc',.4,22.0,270); umy(2.6,22.475,0); umy(3.4,22.475,0); W('b_prysznic',5.2,22.475,0); W('b_recznik',4.2,22.475,0,.95); W('b_lawka',1.7,18.7,180); W('b_szafka_med',3.3,18.7,180); p('b_dywanik',1.6,20.6,90); p('b_dywanik',3,21.7);
 for(const x of [7.35,8.6]) W('b_regal_p',x,18.7,180); W('d_materace',8.1,22.475,0); };
const odFrontu=()=>{ // dawny VIP od frontu: czteroosobowy z lewej, trzyosobowy z prawej
 loz(3.2,5.475,180); tv(3.2,8.925,0); p('fotel',1.0,6.2,250); zas(.4,0,270,7.2,8.8);
 W('b_lozko1',2.35,9.075,180); W('b_nocny',3.15,9.075,180); p('b_lampka',3.15,9.28,0,.5); W('b_lozko1',3.95,9.075,180); tv(3.2,12.5,0); p('fotel',1.0,11.9,290); W('b_szafa',5.6,9.075,180); zas(.4,0,270,10.2,11.8);
 biur(5.4,.3,180); for(const z of [1.5,2.46,3.42]) W('b_szafa',7.075,z,90); W('b_puf',3.76,4.4,270); W('b_lustro_d',3.76,1.6,270,.2); p('b_dywan',5.3,2.6,90);
 W('b_wanna',2.0,5.325,0); umy(1.7,.3,180); umy(2.5,.3,180); W('b_wc',.4,1.5,270); W('b_prysznic',.4,2.9,270); W('b_recznik',.4,3.75,270,.95); p('b_dywanik',2.0,4.2); p('b_dywanik',2.1,1.1);
 tv(7.325,3,270); W('b_sofa3',12.42,3,90); p('stolik',10.6,3); p('b_dywanD',10.3,3,90); stol4(10.9,6.6); p('b_fotel_ob',9.6,-1.3,10); p('b_fotel_ob',11.4,-1.7,-10); p('b_stolik_m',10.5,-1.75); p('b_kwiat',7.75,.8);
 W('b_szafa',10.9,9.1,180); W('b_szafa',11.86,9.1,180); W('b_konsola',8.1,12.5,0); W('b_lustro',8.1,12.5,0,1.15); W('b_wieszak',11.6,12.5,0,1.6); W('b_puf',11.6,12.5,0);
 loz(12.58,4.7,270); W('b_lozko1',12.58,2.35,270); tv(17.7,4.6,90); biur(17.7,2.2,90); W('b_szafa',13.07,8.9,0); W('b_szafa',14.03,8.9,0); p('b_dywan',15.7,4.4,90); p('b_fotel_ob',13.6,-1.7,10); p('b_fotel_ob',15.4,-1.3,-10); p('b_stolik_m',14.5,-1.75); p('b_kwiat',13.05,.75); p('fotel',17.05,5.95,40);
 W('b_wanna',13.44,9.1,180); W('b_wc',12.58,10.6,270); umy(12.58,11.5,270); W('b_recznik',13.4,12.5,0,.95); p('b_dywanik',13.5,10.3); W('b_wieszak',15.0,12.5,0,1.6); };
const saunaN=()=>{ sauna(); const ok=q=>!(q.x>17&&q.z>8.7&&q.z<14.8); L=L.filter(ok);
 p('n_lawa',23.3,10.6); p('b_piec_s',21.5,9.25,180); p('n_barierka',21.55,9.35); p('n_wiadro',22.05,10.55); W('b_wieszak',17.9,9.7,270,1.6); W('b_lawka',17.9,9.7,270); W('b_lawka',20.88,9.9,90); W('b_wieszak',20.88,9.9,90,1.6);
 p('n_balia',21.7,14.1); W('b_prysznic',23.35,14.76,0); W('b_prysznic',24.3,14.76,0); W('b_recznik',22.4,12.53,180,.95); W('b_recznik',23.1,12.53,180,.95); W('b_puf',24.3,12.53,180); p('b_dywanik',21.75,12.85); p('b_kwiat',18.3,14.35); };
const muzyczny=()=>{ p('c_dywan_okr',3.7,1.65); p('c_fortepian',5.95,1.45,90); p('c_taboret',4.68,1.45,270); p('c_mikrofon',3.5,1.2,180); p('c_pulpit',3.0,1.75,0); p('c_perkusja',1.35,1.15,180); W('c_wzmacniacz',4.4,.3,180); for(const z of [3.85,4.8]) for(let i=0;i<4;i++) p('c_krzeslo',1.75+i*.62,z,0); W('c_regal_plyt',.4,3.2,270); W('c_szafa_grajaca',2.85,6.55,0); W('c_sofa',1.4,6.55,0); };
// chodniki: ciągłe pasy [x0,z0,x1,z1] i płytki łączące na zakrętach; końce z frędzlami tam, gdzie pas się kończy
const CH={ prawy:(a,b,g=[])=>({o:'z',c:16.815,a,b,g}), };
const wsp=(f,b)=>()=>{ wspolne(f,b); L=L.filter(q=>q.id!=='b_chodnik').map(q=>q.z>29.9&&q.z<33.3&&q.x>7.6&&q.x<8.7?{...q,x:q.x-.31}:q); };
const nowy=(...f)=>plan(...f).filter(q=>!/plafon|zyrandol|kinkiet/.test(q.id));
const NOWE={ A:nowy(wsp(0,0),()=>prawa(0),naroznyN,rodz,lewyFrontN,lewySrodekN), B:nowy(wsp(0,1),()=>prawa(1),naroznyN,rodz,zBoku), C:nowy(wsp(1,0),()=>prawa(0),()=>naroznyN(1),lewySrodekN,odFrontu), S:nowy(saunaN), M:nowy(muzyczny), V:nowy(wsp(1,0),()=>prawa(1),vipFront,lewySrodekN).filter(q=>!(q.x>17.8&&q.z<8.7)).concat(nowy(()=>naroznyN(1))), P:nowy(()=>prawa(1)) };
