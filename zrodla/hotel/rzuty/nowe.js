// NOWE UKŁADY POKOI (2026-12-26): doklejane do wnętrza B.js, korzysta z jego p, W, G, loz, tv, biur, umy, zas
KATALOG.b_pietrowe=k(1,2.1,1.7,O); KATALOG.n_lawa=k(3,3.6,1); KATALOG.n_barierka=k(1.05,1,.9); KATALOG.n_wiadro=k(.34,.34,.4); KATALOG.n_balia=k(1.2,1.2,.75,U);
Object.assign(KATALOG,{n_dywan:k(2.4,2.4,.02,PL),c_fortepian:k(1.5,1.9,1.05,U),c_taboret:k(.5,.36,.5,WS),c_mikrofon:k(.44,.44,1.6),c_pulpit:k(.5,.42,1.2),c_perkusja:k(1.5,1.3,1.15,U),c_wzmacniacz:k(.6,.4,.7),c_krzeslo:k(.46,.52,.84,WS),c_sofa:k(1.9,.86,.8,U),c_regal_plyt:k(1.2,.4,1.6,U),c_dywan_okr:k(2.6,2.6,.01,PL),c_donica:k(.6,.6,1.45),c_szafa_grajaca:k(.9,.7,1.5,U),a_walizka:k(.6,.22,.46),d_materace:k(2,1,1,U)});
const pole=(i,f)=>{ const a=POLA[i]; G(17.9,i%2?a+.09:a+2.985,0,i%2?0:1,()=>f(2.895+(i===7?.09:0))); zas(24.8,0,90,...OKN[i]); };
// n_dywan: dywan pokojowy na wymiar (w × d), rysowany z b_dywanD
const dyw=(x,z,w,d)=>{ p('n_dywan',x,z); L[L.length-1].s=[w,d]; };
const tvm=(x,z,o)=>G(x,z,o,0,()=>{ W('b_szafka_tv',0,0); p('b_tv',0,-.23,0,.72); });
const fot2=(x,z,r=1.12)=>{ p('fotel',x-r,z,270); p('fotel',x+r,z,90); p('b_stolik_m',x,z); }; // dwa fotele prosto naprzeciw siebie, stolik pośrodku
const lazP=V=>{ p('b_wanna',.37,V-.82,270); W('b_wc',1.12,V,0); umy(1.8,V,0); W('b_recznik',2.13,V-1.1,90,.95); p('b_dywanik',1.2,V-.95); W('b_wieszak',1.75,.01,180,1.6); };
// jednoosobowy: łóżko i telewizor w jednej linii, naprzeciw szafa, biurko i fotel prosto pod ścianą
const jedno=i=>pole(i,V=>{ lazP(V); W('b_lozko1',2.25,V-.49,270); W('b_szafa',3.36,0,180); biur(4.46,0,180); W('fotel',5.62,0,180); p('b_stolik_m',6.36,.27); p('b_lampka',6.36,.27,0,.5); tvm(6.9,V-.49,90); p('b_dywan',5.3,1.45); });
// dwuosobowy: dwa równoległe łóżka, przejście z dywanem pośrodku, telewizor na wprost przejścia
const dwa=i=>pole(i,V=>{ lazP(V); p('b_szafa',3.37,.485,90); p('b_lozko1',4.75,.485,270); p('b_lozko1',4.75,V-.485,270); G(0,0,0,0,()=>biur(2.88,V,0)); tv(6.9,V/2,90); p('b_dywan',4.7,V/2); });
const duzy=(m,f)=>G(17.9,m,0,0,f);
const lazD=(s,v0)=>G(0,0,0,s>0?0:1,()=>{ const V=2.985; p('b_wanna',.37,V-.82,270); W('b_wc',1.12,V,0); umy(1.8,V,0); p('b_dywanik',1.2,V-1.0); W('b_recznik',.4,v0,180,.95); });
const podw=()=>{ W('b_lozko2',2.25,-2.1,270); W('b_nocny',2.25,-1.03,270); p('b_lampka',2.45,-1.03,0,.5); };
const trojka=()=>{ duzy(POLA[3],()=>{ lazD(-1,.87); podw(); W('b_lozko1',2.25,2.45,270); tvm(6.9,0,90); W('b_sofa2',5.55,-2.985,180); p('stolik',5.55,-1.4); biur(5.5,2.985,0); dyw(5.4,-1.2,2.1,1.9);
  W('b_szafa',.6,2.985,0); W('b_szafa',1.58,2.985,0); W('b_lustro_d',.55,1.33,180,.2); W('b_wieszak',1.0,-.77,180,1.6); }); zas(24.8,0,90,...OKN[2]); zas(24.8,0,90,...OKN[3]); };
const czworkaL=i=>{ duzy(POLA[5],()=>{ lazD(-1,.87); podw(); tv(6.9,0,90); W('b_prysznic',.47,2.985,0); W('b_wc',1.2,2.985,0); umy(1.8,2.985,0); W('b_wieszak',1.0,-.77,180,1.6);
  if(i){ W('b_pietrowe',2.25,2.4,270); for(const u of [5.0,5.96]) W('b_szafa',u,-2.985,180); stol4(5.35,1.72); dyw(5.41,1.72,2.06,2.2); }
  else { W('b_lozko1',2.25,2.47,270); W('b_lozko1',2.25,1.15,270); W('b_sofa2',5.5,-2.985,180); p('stolik',5.5,-1.4); dyw(5.4,-1.2,2.1,1.9); for(const u of [5.0,5.96]) W('b_szafa',u,2.985,0); } }); zas(24.8,0,90,...OKN[4]); zas(24.8,0,90,...OKN[5]); };
const prawa=w=>{ jedno(0); dwa(1); trojka(); czworkaL(w); dwa(6); jedno(7); };
// narożny dla dwóch: przy wejściu szafy i łazienka, z lewej salonik, z prawej sypialnia; dwa telewizory plecami do siebie na jednej ściance
const naroznyN=vip=>{ W('b_sofa2',17.9,2.1,270); p('stolik',19.45,2.1); tv(21.425,2.1,90); dyw(19.5,2.1,2.0,3.0); p('lampa_stojaca',18.2,3.3); if(!vip) zas(0,.3,180,18.2,21.35,.1);
 p('b_wanna',18.27,5.45,270); W('b_wc',19.1,4.55,180); umy(19.85,4.55,180); W('b_recznik',18.9,6.6,0,.95); p('b_dywanik',19.2,5.75);
 W('b_szafa',19.7,8.61,0); W('b_szafa',20.66,8.61,0); W('b_wieszak',18.4,8.61,0,1.6);
 loz(24.8,2.1,90); tv(21.575,2.1,270); G(0,0,0,0,()=>biur(24.8,4.65,90)); W('b_komoda',23.0,8.61,0); W('b_lustro',23.0,8.61,0,1.15); W('b_puf',24.2,8.61,0); dyw(22.6,5.6,2.0,1.4); zas(24.8,0,90,3.9,5.4); };
// apartament rodzinny: jedno długie pomieszczenie bez ścianki, łóżka głowami do jednej ściany, salonik przy oknie, łazienka przy wejściu
const rodzN=()=>{ for(const b of [0,1]){ const X=b?15.7:7.325, M=b?11.275:11.125, s=b?-1:1, o=b?90:270, r=b?270:90;
 W('b_wanna',X+s*(b?1.3:1.06),9.25,180); umy(X,10.65,o); umy(X,11.3,o); W('b_wc',X+s*1.35,12.5,0); W('b_recznik',X,9.98+.05,o,.95); p('b_dywanik',X+s*1.1,10.25);
 W('b_wieszak',M,11.9,r,1.6); W('b_lustro_d',M,10.6,r,.2); W('b_szafa',M,8.6,r); W('b_szafa',M,7.64,r);
 W('b_lozko1',X,8.66,o); W('b_lozko1',X,7.35,o); loz(X,5.55,o); tv(M,6.2,r);
 W('b_sofa2',X,2.2,o); p('stolik',X+s*1.62,2.2); tvm(M,2.2,r); dyw(X+s*1.62,2.2,1.9,2.9); p('lampa_stojaca',X+s*.3,3.4); }
 zas(0,.3,180,10.12,10.88); zas(0,.3,180,12.12,12.88); zas(0,.3,180,14.12,14.88); };
// front z własnym przedpokojem (piętra 8–17): trzy osoby
const frontN=()=>{ G(0,4.88,0,0,()=>{ W('b_lozko2',1.95,0,0); for(const x of [.85,3.05]){ W('b_nocny',x,0,0); p('b_lampka',x,-.2,0,.5); } W('b_lozko1',3.8,0,0); }); tv(2.4,.3,180);
 fot2(5.55,1.5,1.05); dyw(5.55,1.5,2.4,1.7); biur(7.075,3.7,90); zas(0,.3,180,3.8,7);
 W('b_wanna',.4,6.05,270); W('b_wc',1.75,7.04,0); umy(2.6,7.04,0); umy(3.3,7.04,0); W('b_recznik',2.0,5.02,180,.95); p('b_dywanik',1.5,5.85);
 for(const z of [7.5,8.46,9.42]) W('b_szafa',7.075,z,90); W('b_puf',7.075,10.6,90); W('b_wieszak',7.075,10.6,90,1.6); W('b_lustro_d',5.28,7.6,270,.2); };
// tył od lewej: dwie osoby, łazienka z oknem
const lewyFrontN=()=>{ frontN(); loz(1.9,9.12,180); tv(1.9,12.5,0); W('b_szafa',5.12,10.75,90); zas(.4,0,270,10.2,11.8);
 W('b_wanna',.4,8.05,270); W('b_wc',1.75,7.16,180); umy(2.6,7.16,180); W('b_recznik',2.4,9.0,0,.95); p('b_dywanik',1.5,8.2); };
const lewySrodekN=()=>{
 loz(5.35,14.3,180); tv(5.35,17.74,0); W('b_szafa',7.95,17.74,0); W('b_szafa',8.91,17.74,0); fot2(1.95,15.7); dyw(1.95,15.7,2.4,1.8); biur(2.6,17.74,0); zas(.4,0,270,14.9,16.5);
 p('b_prysznic',9.44,14.77,90); umy(7.42,14.72,270); W('b_wc',8.45,14.3,180); W('b_recznik',9.2,15.9,0,.95);
 W('b_lozko2',5.75,22.475,0); for(const x of [6.85,4.65]){ W('b_nocny',x,22.475,0); p('b_lampka',x,22.27,0,.5); } W('b_lozko1',3.9,22.475,0); tv(4.6,17.87,180); W('b_szafa',7.9,17.87,180); W('b_szafa',8.86,17.87,180);
 W('b_sofa2',1.6,22.475,0); p('stolik',1.6,20.85); dyw(1.6,20.9,2.2,2.0); biur(2.2,17.87,180); zas(.4,0,270,17.9,19.5);
 W('b_wanna',9.05,22.475,0); W('b_wc',9.9,21.25,90); umy(7.42,21.45,270); W('b_recznik',7.42,22.1,270,.95); p('b_dywanik',8.75,21.45); };
// piętra 13–17: front dla trzech osób i jeden duży pokój z całym wykuszem dla czterech
const zBoku=()=>{ frontN();
 loz(5.12,8.75,90); tvm(.4,7.85,270); W('b_szafa',2.6,7.16,180); W('b_szafa',1.64,7.16,180);
 W('b_sofa3',5.12,13.6,90); p('stolik',3.35,13.6); tv(.5,14.4,270); dyw(3.15,13.6,2.2,3.0); W('b_nocny',5.12,12.1,90); p('b_lampka',4.9,12.1,0,.5);
 W('b_lozko1',5.12,16.75,90); W('b_lozko1',5.12,18.03,90);
 p('b_stol_ok',-1.35,11.4); for(const [x,z,o] of [[0,-.76,180],[0,.76,0],[.76,0,90],[-.76,0,270]]) p('b_krzeslo',-1.35+x,11.4+z,o); dyw(-1.35,11.4,2.4,2.4);
 p('b_fotel_ob',-1.5,15.0,90); p('b_fotel_ob',-1.5,16.7,90); p('b_stolik_m',-1.6,15.85); p('b_kwiat',-.6,9.2); p('b_kwiat',-.6,17.6);
 // przedpokój, natrysk, duża łazienka, składzik
 W('b_szafa',5.8,18.53,0); W('b_wieszak',7.0,14.9,90,1.6);
 W('b_prysznic',9.67,17.9,90); W('b_wc',8.3,18.53,0); umy(9.67,16.6,90); W('b_puf',8.4,14.32,180); W('b_recznik',9.67,15.5,90,.95);
 W('b_wannaV',.4,20.8,270); W('b_wc',3.0,22.475,0); umy(5.12,20.2,90); umy(5.12,20.95,90); W('b_recznik',5.12,21.9,90,.95); p('b_dywanik',2.2,20.8,90); W('b_szafka_med',3.4,18.7,180);
 for(const x of [6.0,7.25,8.5]) W('b_regal_p',x,22.475,0); W('d_materace',7.0,18.7,180); };
// wykusz od frontu: hol z łazienką, przejście na osi, salon z całym wykuszem
const holFrontu=()=>{ W('b_prysznic',10.42,12.5,0); W('b_wc',11.4,12.5,0); umy(12.2,12.5,0); W('b_recznik',13.32,11.5,90,.95); W('b_wieszak',14.6,12.5,0,1.6); W('b_puf',14.6,12.5,0); for(const x of [8.0,8.96]) W('b_szafa',x,12.5,0); W('b_szafa',14.9,9.1,180); };
const lazFrontu=v=>{ W(v?'b_wannaV':'b_wanna',2.0,5.325,0); umy(1.6,.3,180); umy(2.35,.3,180); W('b_wc',.4,1.5,270); W('b_prysznic',.4,2.9,270); W('b_recznik',.4,3.75,270,.95); p('b_dywanik',2.0,v?3.95:4.2); for(const z of [3.55,4.51]) W('b_szafa',7.075,z,90); };
const odFrontu=()=>{ holFrontu(); lazFrontu(0); W('b_komoda',5.4,.3,180); W('b_lustro',5.4,.3,180,1.15); p('b_dywan',5.3,1.5);
 loz(3.2,5.475,180); tv(3.2,9.43,0); W('b_lustro_d',.4,6.4,270,.2); zas(.4,0,270,7.2,8.8);
 p('b_lozko1',3.7,10.065,90); p('b_lozko1',3.7,12.005,90); tvm(.4,11.03,270); W('b_szafa',5.4,9.57,180); biur(5.5,12.5,0,0); p('b_dywan',3.6,11.03); zas(.4,0,270,10.2,11.8);
 tv(7.325,3.2,270); W('b_sofa3',11.3,3.2,90); p('stolik',9.6,3.2); p('fotel',9.6,1.65,180); p('fotel',9.6,4.75,0); dyw(9.5,3.2,2.6,3.4);
 stol4(15.6,3.2); dyw(15.6,3.2,2.6,2.6); W('b_konsola',17.7,3.2,90); W('b_lustro',17.7,3.2,90,1.15); W('b_regal',14.6,8.9,0); W('b_regal',9.8,8.9,0); W('b_regal',8.75,8.9,0);
 fot2(12.5,-1.5,1.2); dyw(12.5,-1.5,3.2,1.7); p('b_kwiat',8.7,-.6); p('b_kwiat',16.3,-.6); };
const vipN=()=>{ holFrontu(); lazFrontu(1); biur(5.4,.3,180); p('b_dywan',5.3,2.3);
 // jedna sypialnia z dwoma oknami: łóżko na osi, telewizor między oknami
 loz(7.075,9.5,90,'b_lozkoV'); tv(.4,9.5,270); dyw(3.9,9.5,1.9,3.4); W('fotel',1.0,5.475,180); W('b_stolik_m',1.75,5.475,180); W('b_komoda',3.0,12.5,0); W('b_lustro',3.0,12.5,0,1.15); zas(.4,0,270,7.2,8.8); zas(.4,0,270,10.2,11.8);
 tv(7.325,3.2,270); W('b_sofa3',11.3,3.2,90); p('stolik',9.6,3.2); p('fotel',9.6,1.6,180); p('fotel',9.6,4.8,0); dyw(9.5,3.2,2.6,3.6); p('lampa_stojaca',11.0,4.75);
 p('b_stol6',15.4,3.2,90); for(const z of [2.75,3.65]){ p('b_krzeslo',14.75,z,270); p('b_krzeslo',16.05,z,90); } p('b_krzeslo',15.4,2.1,180); p('b_krzeslo',15.4,4.3,0); dyw(15.4,3.2,2.6,3.4); W('b_barek',17.7,3.2,90);
 p('b_fortepian',9.9,-1.25,270); p('b_taboret_f',11.15,-1.25,90); fot2(14.2,-1.45,1.15); dyw(14.2,-1.45,2.9,1.6); p('b_luneta',12.05,-2.3,0); p('b_kwiat',16.25,-.35); W('b_regal',9.8,8.9,0); W('b_regal',8.75,8.9,0); W('b_regal',14.6,8.9,0); };
// sauna: szatnia, z kabiny wychodzi się wprost do balii i natrysków, ręczniki obok drzwi kabiny
const saunaN=()=>{ sauna(); const ok=q=>!(q.x>17&&q.z>8.7&&q.z<14.8); L=L.filter(ok);
 p('n_lawa',23.3,10.6); p('b_piec_s',21.5,9.25,180); p('n_barierka',21.55,9.35); p('n_wiadro',22.4,10.55); W('b_wieszak',17.9,9.7,270,1.6); W('b_lawka',17.9,9.7,270); W('b_lawka',20.88,9.7,90); W('b_wieszak',20.88,9.7,90,1.6); W('b_lustro_d',19.4,8.79,180,.2);
 p('n_balia',21.95,14.1); W('b_prysznic',23.35,14.76,0); W('b_prysznic',24.3,14.76,0); for(const x of [23.0,23.75,24.5]) W('b_recznik',x,12.53,180,.95); };
// sala muzyczna: scena na okrągłym dywanie, śpiewa się do słuchaczy, perkusja i fortepian skierowane do środka, krzesła w dwóch łukach
const muzyczny=()=>{ p('c_dywan_okr',3.05,1.62); p('c_fortepian',5.95,1.45,90); p('c_taboret',4.68,1.45,270); p('c_mikrofon',3.0,2.2,0); p('c_pulpit',3.62,2.25,20); p('c_perkusja',1.45,1.25,205); W('c_wzmacniacz',.4,2.35,270);
 const luk=(r,n,d)=>{ for(let i=0;i<n;i++){ const a=(i-(n-1)/2)*d*Math.PI/180; p('c_krzeslo',2.9+Math.sin(a)*r,1.35+Math.cos(a)*r,Math.round(a*180/Math.PI)); } }; luk(2.65,4,16); luk(3.55,5,12);
 W('c_regal_plyt',.4,3.35,270); W('c_szafa_grajaca',3.0,6.55,0); W('c_sofa',1.4,6.55,0); };
// hol: z windy prosto na korytarz, sofa z boku, etażowa naprzeciw
const wsp=(f,b)=>()=>{ wspolne(f,b); L=L.filter(q=>q.id!=='b_chodnik'&&!(q.x<8&&q.z>22.6&&q.z<25.9)).map(q=>q.z>29.9&&q.z<33.3&&q.x>7.6&&q.x<8.7?{...q,x:q.x-.31}:q);
 L=L.filter(q=>!(q.id==='b_kwiat'&&q.x>15.8&&q.z<4));
 if(f){ W('b_sofa3',6.3,22.725,180); p('stolik',6.3,24.2); p('fotel',4.75,24.2,270); p('fotel',7.85,24.2,90); dyw(6.3,24.15,2.6,2.2); p('b_kwiat',8.9,23.1); }
 else { W('b_sofa3',2.3,29.7,0); p('stolik',2.3,28.2); p('fotel',.9,28.2,270); p('fotel',3.7,28.2,90); dyw(2.3,28.2,2.3,2.2); p('b_kwiat',10.3,29.3); } };
const nowy=(...f)=>plan(...f).filter(q=>!/plafon|zyrandol|kinkiet/.test(q.id));
const NOWE={ A:nowy(wsp(0,0),()=>prawa(0),naroznyN,rodzN,lewyFrontN,lewySrodekN), B:nowy(wsp(0,1),()=>prawa(1),naroznyN,rodzN,zBoku), C:nowy(wsp(1,0),()=>prawa(0),()=>naroznyN(1),lewySrodekN,odFrontu), S:nowy(saunaN), M:nowy(muzyczny), V:nowy(wsp(1,0),()=>prawa(1),()=>naroznyN(1),vipN,lewySrodekN) };
