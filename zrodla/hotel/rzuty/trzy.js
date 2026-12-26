// TRZY POKOJE NA PRÓBĘ (wersja 3): od funkcji do mebla. Meble 5 cm od ściany, sanitariaty przy ścianie.
const M5=(id,x,z,o=0,y=0,g=.05)=>G(x,z,o,0,()=>p(id,0,-KATALOG[id].d/2-g,0,y));
const loz5=(x,z,o,boki=[-1,1])=>G(x,z,o,0,()=>{ M5('b_lozko2',0,0); for(const i of boki){ M5('b_nocny',i*1.1,0); p('b_lampka',i*1.1,-.24,0,.5); } });
const tv5=(x,z,o)=>G(x,z,o,0,()=>{ M5('b_komoda',0,0); p('b_tv',0,-.26,0,.72); });
// 1. trzyosobowy z loggią: garderoba przy wejściu, łóżka wzdłuż spokojnej ściany, naprzeciw telewizor, stół przy oknie
const nTrojka=()=>{
 p('b_wanna',18.27,15.76,270); W('b_wc',19.08,14.94,180); umy(19.72,14.94,180); p('b_dywanik',19.05,15.95); W('b_recznik',18.5,17.05,0,.95);
 M5('b_szafa',18.42,20.91,0); M5('b_puf',19.55,20.91,0); W('b_wieszak',19.55,20.91,0,1.6); W('b_lustro_d',17.9,19.75,270,.2);
 loz5(21.62,14.94,180); M5('b_lozko1',23.5,14.94,180);
 tv5(22.0,20.91,0); p('b_stol_ok',23.6,19.0); p('b_krzeslo',23.6,18.2,180); p('b_krzeslo',23.6,19.8,0); p('b_krzeslo',22.8,19.0,270); dyw(23.55,19.0,2.3,2.3);
 zas(24.8,0,90,...OKN[2]); zas(24.8,0,90,...OKN[3]); };
// 2. narożny dla dwóch: wejście, salonik przy oknie, sypialnia w głębi
const nNarozny=()=>{
 p('b_wanna',18.27,5.42,270); W('b_wc',19.15,6.6,0); W('b_umywalka',20.7,5.08,90); W('b_lustro',20.7,5.08,90,1.15); p('b_dywanik',19.05,5.4,90); W('b_recznik',19.5,4.55,180,.95);
 M5('b_puf',18.5,8.61,0); W('b_wieszak',18.5,8.61,0,1.6); M5('b_szafa',19.75,8.61,0); M5('b_szafa',20.95,8.61,0); W('b_lustro_d',20.8,5.75,270,.2);
 loz5(19.45,4.45,0); M5('b_komoda',19.45,.3,180); dyw(19.45,2.45,2.6,1.7);
 M5('b_sofa2',24.8,1.95,90); tv5(21.58,1.95,270); p('stolik',23.05,1.95); dyw(23.12,1.95,2.0,2.5); p('lampa_stojaca',24.42,.75);
 p('b_stol4',24.05,4.65); p('b_krzeslo',24.05,3.98,180); p('b_krzeslo',24.05,5.32,0);
 M5('b_biurko',23.6,8.61,0); p('b_krzeslo',23.6,7.86,180); p('b_lampka',23.2,8.36,0,.75); p('b_telefon',23.98,8.36,0,.75); W('b_lustro',23.6,8.61,0,1.2); p('b_kwiat',22.25,8.2);
 zas(24.8,0,90,3.9,5.4); zas(0,.3,180,18.2,21.35,.1); };
// 3. wykusz z boku, rodzina: rodzice na północy, salon z całym wykuszem, dzieci w alkowie
const nWykusz=()=>{ frontN();
 // przedpokój, garderoba, jedna łazienka
 M5('b_puf',6.15,18.53,0); W('b_wieszak',6.15,18.53,0,1.6); W('b_lustro_d',7.04,16.65,90,.2);
 M5('b_szafa',7.85,18.53,0); M5('b_szafa',9.05,18.53,0);
 W('b_wanna',8.82,14.3,180); W('b_wc',9.67,16.05,90); umy(8.45,16.65,0); p('b_dywanik',8.82,15.32); W('b_recznik',7.55,14.3,180,.95);
 // rodzice: łóżko z widokiem na wykusz, za ścianką
 loz5(5.12,9.05,90); M5('b_szafa',.95,7.16,180); M5('b_komoda',2.25,7.16,180); W('b_lustro',2.25,7.16,180,1.15);
 // salon
 tv5(3.65,10.97,180); M5('b_sofa3',3.65,14.5,0); p('stolik',3.65,12.75); dyw(3.65,12.7,2.6,2.2); G(3.65,14.5,180,0,()=>W('b_konsola',0,0)); p('b_lampka',3.3,14.68,0,.78);
 p('b_fotel_ob',-1.5,11.0,180); p('b_fotel_ob',-1.5,12.9,0); p('b_stolik_m',-1.5,11.95); dyw(-1.5,11.95,1.7,2.5);
 p('b_stol_ok',-1.32,15.8); for(const [x,z,o] of [[0,-.8,180],[0,.8,0],[.8,0,90],[-.8,0,270]]) p('b_krzeslo',-1.32+x,15.8+z,o); dyw(-1.32,15.8,2.2,2.3);
 p('b_kwiat',-.45,9.05); p('b_kwiat',-.45,17.85); M5('b_regal',1.35,18.53,0);
 // dzieci
 M5('b_lozko1',.4,19.75,270); M5('b_lozko1',.4,21.42,270); M5('b_nocny',.4,20.585,270); p('b_lampka',.65,20.585,0,.5);
 M5('b_szafa',5.12,19.75,90); M5('b_biurko',5.12,21.3,90); p('b_krzeslo',4.38,21.3,270); p('b_lampka',4.85,21.65,0,.75); dyw(3.35,20.6,1.4,2.0); };
NOWE.T=nowy(nTrojka,nNarozny); NOWE.U=nowy(nWykusz);
