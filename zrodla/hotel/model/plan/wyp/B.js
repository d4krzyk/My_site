// Projektant B: piętra z pokojami (kody 6.5, 7–11, 13–20). Każdy różny plan ułożony raz, reszta z funkcji i odbić.
// DLA MODELARZA (przód −z): łóżka: wezgłowie z tyłu (+z), nogi z przodu; b_lozko1 ma w wezgłowiu płytką półkę z lampką (nie ma szafki nocnej).
// b_wanna, b_wannaV, b_umywalka, b_wc: symetryczne (układ je odbija), bateria pośrodku od ściany; b_biurko też symetryczne.
// b_sofaL: łuk otwarty do przodu, boki wysunięte, pośrodku przodu wolne miejsce na stolik. b_luneta: gość stoi z tyłu (+z), obiektyw do przodu.
// b_fortepian: klawiatura z przodu, klapa zamknięta. b_biurkoD: gospodarz siedzi z przodu, od tyłu widać pełną ściankę. b_lada_et i b_wydawka: gość z przodu, obsługa z tyłu.
// b_wieszak: półka i haki, wisi 1,6 m nad podłogą. b_zaslona: jedna zebrana połać od szyny pod sufitem. b_plafon, b_zyrandol: wiszą na stropie (3,33 m).
// b_zsyp, b_piony, b_kanal: od podłogi do stropu. b_basenik: niecka nad posadzką, stopnie z przodu. b_lezanka, b_szezlong: oparcie z tyłu. b_taboret, b_taboret_f, b_krzeslo wsuwa się pod blat.
const WYPB=(()=>{
const k=(w,d,h,o={})=>({w,d,h,...o}), U={uz:1}, O={uz:2}, PL={plaski:1}, WI={wisi:1}, WS={wsuw:1};
const KATALOG={
 fotel:k(.86,.86,.84,U),stolik:k(.8,.8,.44),lampa_stojaca:k(.44,.44,1.64),
 b_lozko1:k(.95,2.1,.95,O),b_lozko2:k(1.7,2.1,1,O),b_lozkoV:k(1.9,2.1,1.15,O),b_nocny:k(.42,.38,.5),b_lampka:k(.24,.24,.36),b_telefon:k(.22,.2,.12),
 b_szafa:k(.95,.6,2.1,U),b_biurko:k(1.1,.5,.75),b_krzeslo:k(.46,.5,.82,WS),b_stolik_m:k(.45,.45,.5),b_komoda:k(1.2,.4,.72,U),b_szafka_tv:k(.5,.44,.72),b_tv:k(.48,.4,.42),
 b_wieszak:k(.7,.2,.35,WI),b_wanna:k(1.6,.7,.58,U),b_wannaV:k(1.9,1.1,.62,U),b_wc:k(.38,.64,.8,U),b_umywalka:k(.52,.42,.85,U),b_lustro:k(.5,.12,.8,WI),b_recznik:k(.6,.1,.6,WI),b_prysznic:k(.9,.9,2.1,U),
 b_dywan:k(1.8,.9,.02,PL),b_dywanD:k(3.2,2.4,.02,PL),b_dywanik:k(.7,.45,.02,PL),b_chodnik:k(1.1,4,.02,PL),
 b_zaslona:k(.34,.12,3.2,WI),b_plafon:k(.44,.44,.16,WI),b_zyrandol:k(.9,.9,.8,WI),b_kinkiet:k(.22,.16,.3,WI),
 b_sofa2:k(1.6,.84,.8,U),b_sofa3:k(2.2,.88,.8,U),b_sofaL:k(2.8,1.25,.8),b_fotel_ob:k(.8,.8,.9),b_szezlong:k(.7,1.6,.85),b_luneta:k(.7,.9,1.5),b_kwiat:k(.6,.6,1.3),
 b_fortepian:k(1.5,1.8,1,U),b_taboret_f:k(.6,.35,.48,WS),b_stol6:k(1.9,1,.75,O),b_stol_ok:k(1.1,1.1,.75),b_stol4:k(.85,.85,.75,O),b_barek:k(1.2,.42,1.15,U),
 b_biurkoD:k(1.7,.85,.75,U),b_fotel_biur:k(.62,.62,1,WS),b_regal:k(1,.34,2.1,U),b_lustro_d:k(.7,.06,1.7,WI),b_puf:k(.9,.45,.42),b_konsola:k(1,.34,.78),b_popiel:k(.3,.3,.6),
 b_lada_et:k(1.5,.7,1.05,U),b_tablica:k(1.1,.08,.8,WI),b_hydrant:k(.65,.2,.75,WI),
 b_lodowka:k(.6,.62,1.5,U),b_kuchenka:k(.6,.6,.86,U),b_szafka_k:k(.6,.6,.86,U),b_zlew:k(.8,.6,1.05,U),b_szafka_w:k(.8,.32,.6,WI),b_wozek_sn:k(.8,.5,.9),b_stol_r:k(1.2,.7,.8,O),b_regal_m:k(1,.45,1.9,U),b_taboret:k(.36,.36,.48,WS),
 b_zsyp:k(.5,.7,3.3,U),b_szafka_ub:k(.4,.5,1.8,U),b_regal_p:k(1.2,.5,2,U),b_wozek:k(1.2,.55,1.05,O),b_piony:k(2.2,.5,3.3),b_rozdz:k(1,.4,2,U),b_kanal:k(.9,.7,3.3),
 b_drabinki:k(.9,.16,2.4,U),b_mata:k(1,1.9,.06,PL),b_rower:k(.55,1.1,1.1,O),b_stol_mas:k(.7,1.95,.75,O),b_parawan:k(1.6,.35,1.75),b_szafka_med:k(.8,.4,1.7,U),b_lawka:k(1.4,.4,.45),
 b_lawa_s:k(2.4,1.2,.95,U),b_piec_s:k(.7,.6,.95),b_basenik:k(4,2.6,.62,U),b_lezanka:k(.7,1.95,.85,O),
 b_wydawka:k(2.4,.75,1.1,U),b_centrala:k(3.6,1.6,2.1,U),b_wentyl:k(1.2,1.2,1.5)};
let L=[],F=(x,z,o)=>[x,z,o];
const rr=v=>Math.round(v*1000)/1000;
const p=(id,x,z,o=0,y=0)=>{ const q=F(x,z,o); L.push({id,x:rr(q[0]),z:rr(q[1]),y:rr(y),obr:((Math.round(q[2])%360)+360)%360}); };
// układ lokalny: przesunięcie, obrót, odbicie w z (m=1)
const G=(x,z,o,m,f)=>{ const s=F,a=o*Math.PI/180,c=Math.cos(a),n=Math.sin(a); F=(u,v,q)=>{ if(m){ v=-v; q=180-q; } return s(x+u*c+v*n,z-u*n+v*c,q+o); }; f(); F=s; };
// przy ścianie: (x,z) leży na licu ściany, o = kierunek przodu (0: ściana z tyłu budynku, 180: od frontu, 270: z lewej, 90: z prawej)
const W=(id,x,z,o=0,y=0)=>G(x,z,o,0,()=>p(id,0,-KATALOG[id].d/2-.01,0,y));
const loz=(x,z,o,id='b_lozko2')=>G(x,z,o,0,()=>{ const s=KATALOG[id].w/2+.25; W(id,0,0); for(const i of [-1,1]){ W('b_nocny',i*s,0); p('b_lampka',i*s,-.2,0,.5); } });
const tv=(x,z,o)=>G(x,z,o,0,()=>{ W('b_komoda',0,0); p('b_tv',0,-.22,0,.72); });
const biur=(x,z,o,l=1)=>G(x,z,o,0,()=>{ W('b_biurko',0,0); p('b_krzeslo',0,-.68,180); p('b_lampka',-.4,-.2,0,.75); p('b_telefon',.38,-.2,0,.75); if(l) W('b_lustro',0,0,0,1.2); });
const umy=(x,z,o)=>{ W('b_umywalka',x,z,o); W('b_lustro',x,z,o,1.15); };
const zas=(x,z,o,a,b,y=.1)=>{ for(const u of [a+.15,b-.15]) W('b_zaslona',o%180?x:u,o%180?u:z,o,y); };
const plaf=(...a)=>a.forEach(([x,z])=>p('b_plafon',x,z,0,3.17));
const stol4=(x,z)=>{ p('b_stol4',x,z); p('b_krzeslo',x,z-.62,180); p('b_krzeslo',x,z+.62,0); p('b_krzeslo',x-.62,z,270); p('b_krzeslo',x+.62,z,90); };

// ZWYKŁY POKÓJ: u od korytarza do okna, v od ściany z drzwiami do ściany łazienki; parzyste są odbite
const POLA=[...Array(9)].map((_,i)=>8.7+i*3.075), OKN=[[9.975,11.475],[12.425,13.925],[15.55,17.625],[18.225,20.3],[22.175,23.675],[24.475,25.975],[28.225,29.725],[30.525,32.025]];
const pokoj=i=>{ const a=POLA[i], g=i===7?.09:0, V=2.895+g; // ostatni pokój ma ścianę budynku 9 cm dalej
 G(17.9,i%2?a+.09:a+2.985,0,i%2?0:1,()=>{
  W('b_wieszak',1.35,.01,180,1.6); plaf([1.1,.55],[4.6,1.45],[1.1,2.05]);
  // łazienka: wanna przy ścianie korytarza, sedes i umywalka na ścianie z pionem
  p('b_wanna',.37,V-.82,270); W('b_wc',1.06,V,0); umy(1.76,V,0); W('b_recznik',1.1,1.3,180,.95); p('b_dywanik',1.1,V-1.0);
  // sypialnia: szafa zamyka przedpokój, dwa łóżka z przejściem pośrodku, przy oknie fotel, biurko i telewizor
  p('b_szafa',3.31,.485,90); p('b_lozko1',4.68,.485,270); p('b_lozko1',4.06,V-.485,270); p('b_dywan',4.5,1.45);
  biur(5.71,V,0,i!==7); p('b_szafka_tv',6.66,V-.265-g,90); p('b_tv',6.66,V-.265-g,90,.72); p('fotel',6.23,.47,180); });
 zas(24.8,0,90,...OKN[i]); };

// APARTAMENT RODZINNY: wejście i łazienka, pokój dzieci (przejście przy ścianie środkowej), z przodu rodzice i salonik przy oknie
const rodzinny=(b)=>{ const X=b?15.7:7.325, M=b?11.275:11.125, s=b?-1:1, o=b?90:270, r=b?270:90, S=b?-2.65:2.125; // X lico zewnętrzne, M lico ściany środkowej
 // łazienka 9,25–12,5
 const xl=X+(b?-1.05:1.0); W('b_wanna',xl,9.25,180); W('b_wc',X,10.65,o); umy(X,11.5,o); W('b_recznik',X+s*.95,12.5,0,.95); p('b_dywanik',X+s*1.2,10.2);
 W('b_wieszak',M,11.3,r,1.6); W('b_konsola',M,10.2,r); W('b_lustro',M,10.2,r,1.15);
 // dzieci
 for(const z of [6.15,8.65]) p('b_lozko1',X+s*1.07,z,o); W('b_szafa',X,7.4,o); W('b_komoda',M,7.6,r); p('b_dywan',X+s*1.75,7.4);
 // rodzice
 loz(X,4.12,o); W('b_sofa2',X,1.45,o); p('stolik',X+s*1.88,1.45); p('b_dywanD',X+s*1.75,1.95,90); tv(M,2.3,r); p('lampa_stojaca',X+s*.3,2.52);
 zas(0,.3,180,b?12.12:10.12,b?12.88:10.88); if(b) zas(0,.3,180,14.12,14.88);
 plaf([M-s*.75,11],[X+s*1.1,10.9],[X+s*2,7.4],[X+s*2,3.2]); };

// POKÓJ NAROŻNY z salonikiem (6.5 i 7–11)
const sypNar=()=>{ loz(21.675,3.35,270); biur(23.25,.3,180); W('fotel',24.65,6.15,90); p('b_stolik_m',24.4,5.35); p('b_lampka',24.4,5.35,0,.5); W('b_szafa',24.3,8.61,0); W('b_komoda',23.1,8.61,0); zas(24.8,0,90,3.9,5.4); plaf([23.2,3],[23.2,6.6]); };
const narozny=(vip=0)=>{ W('b_sofa3',19.05,3.15,0); p('stolik',19.05,1.24); W('fotel',21.52,1.7,90); W('b_szafka_tv',17.9,1.2,270); p('b_tv',18.13,1.2,270,.72); p('b_dywanD',19.6,1.6); p('lampa_stojaca',21.25,2.55); if(!vip) zas(0,.3,180,18.2,21.4,.1);
 // łazienka 3,25–5,45
 p('b_wanna',18.27,4.35,270); W('b_wc',19.0,5.45,0); umy(19.7,5.45,0); W('b_recznik',19.2,3.25,180,.95); p('b_dywanik',19.15,4.3);
 W('b_szafa',18.6,8.61,0); W('b_szafa',19.56,8.61,0); W('b_lustro_d',20.45,8.61,0,.2);
 sypNar();
 plaf([19.4,1.7],[19,4.3],[19.6,7],[20.8,4.4]); };

// LEWY FRONT na 6.5: dwa pokoje z łazienkami i wspólny przedpokój z oknem
const lewyFront=()=>{
 // pokój pierwszy: łóżko naprzeciw telewizora, przy oknie fotele i biurko
 loz(.4,3.95,270); biur(1.25,.3,180); p('fotel',2.16,1.5,270); p('fotel',4.68,1.5,90); p('b_stolik_m',3.42,1.5); tv(5.125,3.6,90); W('b_szafa',1.75,6.55,0); p('b_dywan',3.6,3.95,90); zas(0,.3,180,3.8,5.1);
 W('b_wanna',4.3,9.325,0); W('b_wc',5.125,7.75,90); umy(2.65,8.4,270); W('b_recznik',2.65,9.03,270,.95); p('b_dywanik',4.2,8.35);
 // pokój drugi: łóżka po obu stronach, przejście w osi drzwi
 p('b_lozko1',3.32,9.97,90); p('b_lozko1',3.02,12.01,90); W('b_szafa',4.62,12.5,0); p('b_szafka_tv',.79,9.86,225); p('b_tv',.79,9.86,225,.72); p('fotel',.95,12.02,0); p('b_stolik_m',1.68,12.22); p('b_lampka',1.68,12.22,0,.5); p('b_dywan',3.1,10.98); zas(.4,0,270,10.2,11.8);
 W('b_wanna',1.7,6.65,180); W('b_wc',2.55,7.82,90); umy(2.55,8.45,90); p('b_dywanik',1.6,7.7); zas(.4,0,270,7.2,8.8);
 // przedpokój
 W('b_sofa2',6.18,.45,180); p('b_stolik_m',6.8,2.25); W('b_konsola',7.075,8.6,90); W('b_lustro',7.075,8.6,90,1.15); W('b_wieszak',7.075,10.6,90,1.6); p('b_kwiat',6.7,3.3); p('b_chodnik',6.1,6.2); p('b_chodnik',6.1,10.2); zas(0,.3,180,5.3,7);
 plaf([2.8,2],[3,5],[3.9,8],[1.5,8],[3,11],[6.2,3],[6.2,9]); };

// LEWY ŚRODEK: dwa pokoje z salonikiem (6.5 i piętra z VIP od frontu)
const lewySrodek=()=>{
 // węższy, 14,3–17,3: przedpokój, łóżko, szafa, przy oknie sofa naprzeciw telewizora
 loz(5.75,14.3,180); W('b_szafa',3.94,14.3,180); W('b_sofa2',1.7,14.3,180); p('b_stolik_m',2.85,14.6); p('b_lampka',2.85,14.6,0,.5); p('b_dywan',1.95,15.75); tv(1.95,17.325,0); W('b_konsola',4.9,17.325,0); W('b_lustro',4.9,17.325,0,1.15); W('b_wieszak',8.6,17.325,0,1.6); zas(.4,0,270,14.9,16.5);
 p('b_prysznic',9.44,14.77,90); umy(7.35,14.8,270); W('b_wc',9.9,15.52,90); W('b_recznik',9.2,15.9,0,.95);
 // szerszy, 17,5–22,5
 loz(5.6,22.475,0); tv(5.0,17.475,180); W('b_szafa',8.0,17.475,180); W('b_szafa',8.96,17.475,180); biur(2.2,17.475,180); W('b_sofa2',.4,21.1,270); p('stolik',2.26,21.1); p('fotel',3.7,21.1,90); p('b_dywan',1.95,21.1,90); p('lampa_stojaca',.7,20.0); p('b_dywan',5.6,19.85); zas(.4,0,270,17.9,19.5);
 W('b_wanna',9.05,22.475,0); W('b_wc',9.9,21.25,90); umy(7.35,21.45,270); W('b_recznik',7.35,22.1,270,.95); p('b_dywanik',8.75,21.45);
 plaf([1.9,15.8],[5.7,16.4],[8.6,15.1],[8.8,16.7],[2,20],[5.8,19.3],[8.7,18.9],[8.6,21.3]); };

// VIP Z BOKU (7–11): wykusz otwarty na salon i gabinet
const vipBok=()=>{
 p('b_sofa3',3.15,10.5,270); p('stolik',4.65,10.5); p('fotel',4.55,9.06,180); p('fotel',4.65,11.94,0); p('b_dywanD',4.5,10.5,90); tv(7.075,10.5,90); p('lampa_stojaca',3.1,9.1); p('b_kwiat',6.72,12.1);
 W('b_barek',7.6,14.32,0); W('b_wieszak',8.75,14.32,0,1.6); W('b_puf',8.75,14.32,0); W('b_lustro_d',8.3,12.7,180,.2); p('b_zyrandol',4.65,10.5,0,2.5); plaf([8.5,13.5],[2,13.3]);
 // wykusz: stół śniadaniowy, łukowa sofa przodem do szyby, szezlong i luneta
 p('b_stol_ok',-1.5,10.0); for(const [x,z,o] of [[0,-.76,180],[0,.76,0],[.68,0,90]]) p('b_krzeslo',-1.5+x,10+z,o);
 p('b_sofaL',-1.24,13.4,90); p('b_stolik_m',-2.16,13.4); p('b_luneta',-2.3,15.25,90); p('b_szezlong',-1.4,16.2,90); p('b_kwiat',-.95,17.55); plaf([-1.5,10],[-1.4,13.4],[-1.4,16.2]);
 // sypialnia i jej łazienka
 loz(7.075,2.45,90,'b_lozkoV'); tv(3.26,2.45,270); W('b_szafa',7.075,4.9,90); W('b_szafa',7.075,5.86,90); p('b_dywan',4.3,2.45,90); biur(3.26,6.35,270); zas(0,.3,180,3.8,7);
 W('b_wannaV',1.75,.3,180); W('b_prysznic',3.135,2.9,90); umy(.4,3.1,270); umy(.4,3.9,270); W('b_puf',.4,5.1,270); W('b_wc',.4,6.2,270); W('b_recznik',.4,2.2,270,.95); p('b_dywanik',1.6,1.75); p('b_dywanik',1.2,3.5,90);
 // gabinet: gospodarz patrzy przez biurko na wykusz, goście siedzą naprzeciw
 p('b_biurkoD',3.5,16.4,270); p('b_fotel_biur',4.4,16.4,90); p('b_krzeslo',2.6,15.95,270); p('b_krzeslo',2.6,16.85,270); p('b_lampka',3.4,15.8,270,.75); p('b_telefon',3.4,17,270,.75); for(const x of [1.6,2.61,3.62]) W('b_regal',x,18.51,0); W('b_komoda',5.2,14.475,180); p('b_dywanD',3.6,16.4,90);
 // biblioteka za gabinetem
 for(const x of [7.165,8.165,9.165]) W('b_regal',x,14.475,180); for(const z of [15.5,16.51]) W('b_regal',9.67,z,90); W('fotel',7.3,18.5,0); W('fotel',8.95,18.5,0); p('b_stolik_m',8.12,18.15); p('b_lampka',8.12,18.15,0,.5); p('b_dywan',8.2,16.7);
 // pokój kąpielowy i garderoba
 W('b_wannaV',.4,20.6,270); W('b_wc',.4,22.0,270); umy(2.6,22.475,0); umy(3.4,22.475,0); W('b_prysznic',5.2,22.475,0); W('b_recznik',4.2,22.475,0,.95); W('b_lawka',1.7,18.7,180); W('b_szafka_med',3.3,18.7,180); p('b_dywanik',1.9,20.6,90); p('b_dywanik',3,21.7);
 for(const z of [19.25,20.21,21.17]) W('b_szafa',9.67,z,90); W('b_szafa',7.15,22.475,0); W('b_szafa',8.11,22.475,0); W('b_lustro_d',8,18.7,180,.2); p('b_puf',8.0,20.45,90);
 plaf([4.5,2.4],[5,6.2],[1.7,2],[1.7,5.6],[3.6,16.4],[8.3,16.5],[3.4,20.6],[8.3,20.6]); };

// VIP OD FRONTU (13–20)
const vipFront=()=>{
 // wykusz: łukowa sofa pośrodku przodem do szyby, po bokach obrotowe fotele zwrócone do widoku
 p('b_sofaL',12.6,-1.24,0); p('b_stolik_m',12.6,-2.16); for(const s of [-1,1]) p('b_fotel_ob',12.6+s*2.8,-1.5,s*20); p('b_luneta',8.9,-1.04,0); p('b_kwiat',16.4,-.95); plaf([10.2,-1.4],[12.6,-1.4],[15,-1.4]);
 // rozmowa i telewizor
 p('b_sofa3',13.1,4.85,180); p('stolik',13.1,6.3); p('fotel',11.66,6.3,270); p('fotel',14.54,6.3,90); p('b_dywanD',13.1,6.2); tv(13.1,8.9,0); p('lampa_stojaca',14.5,4.8); p('b_zyrandol',13.1,6.3,0,2.5);
 // stół dla sześciu, barek; fortepian po drugiej stronie, pianista ma światło z wykusza z lewej
 p('b_stol6',9.9,3.2,90); for(const z of [2.75,3.65]){ p('b_krzeslo',9.25,z,270); p('b_krzeslo',10.55,z,90); } p('b_krzeslo',9.9,2.1,180); p('b_krzeslo',9.9,4.3,0); W('b_barek',7.325,3.2,270); p('b_zyrandol',9.9,3.2,0,2.5);
 p('b_fortepian',15.7,2.3,90); p('b_taboret_f',14.5,2.3,270); p('b_kwiat',7.75,1.3); W('b_konsola',17.7,5.2,90); W('b_lustro',17.7,5.2,90,1.15); plaf([16.8,7.4],[8.5,7.4]);
 // sypialnie
 loz(3.2,5.475,180,'b_lozkoV'); tv(3.2,8.925,0); p('fotel',1.0,6.2,250); zas(.4,0,270,7.2,8.8);
 loz(3.2,9.075,180,'b_lozkoV'); tv(3.2,12.5,0); p('fotel',1.12,11.9,290); zas(.4,0,270,10.2,11.8);
 // toaletka z szafami i łazienka
 biur(5.4,.3,180); for(const z of [1.5,2.46,3.42]) W('b_szafa',7.075,z,90); W('b_puf',3.76,4.4,270); W('b_lustro_d',3.76,1.6,270,.2); p('b_dywan',5.3,2.6,90);
 W('b_wannaV',2.0,5.325,0); umy(1.7,.3,180); umy(2.5,.3,180); W('b_wc',.4,1.5,270); W('b_prysznic',.4,2.9,270); W('b_recznik',.4,3.75,270,.95); p('b_dywanik',2.0,3.95); p('b_dywanik',2.1,1.1);
 // wejście z garderobą
 for(let i=0;i<5;i++) W('b_szafa',10.75+i*.96,9.1,180); W('b_lustro_d',8.3,9.1,180,.2); W('b_konsola',13.6,12.5,0); W('b_lustro',13.6,12.5,0,1.15); W('b_wieszak',14.7,12.5,0,1.6); W('b_puf',11.2,12.5,0); p('b_chodnik',11.8,11.1,90);
 // pokój narożny: osobny pokój gościnny z łazienką, wejście z korytarza
 narozny(1);
 plaf([3.2,7.2],[3.2,10.8],[5.4,2.8],[2,2.8],[9.4,10.9],[13,10.9]); };

// CZĘŚĆ WSPÓLNA: hol wind z etażową, kuchenka, pokojowe, pościel, piony, korytarze
const wspolne=(front,bok)=>{
 W('b_sofa3',5,22.725,180); p('stolik',5,24.65); p('fotel',3.55,24.65,270); p('fotel',6.45,24.65,90); p('b_dywanD',5,24.5); p('b_kwiat',7.2,23.1); W('b_konsola',.4,26.2,270); W('b_lustro',.4,26.2,270,1.15);
 p('b_lada_et',7.2,28.35,0); p('b_krzeslo',7.2,29.15,0); p('b_telefon',7.7,28.4,180,1.05); W('b_tablica',7.2,29.7,0,1.3); W('b_hydrant',14.525,28.6,270,.7);
 // kuchenka: ciąg przy ścianie z pionem, pośrodku stół do układania tac, wózki przy wyjściu
 W('b_lodowka',.75,33.3,0); W('b_szafka_k',1.4,33.3,0); W('b_kuchenka',2.01,33.3,0); W('b_szafka_k',2.62,33.3,0); W('b_zlew',3.33,33.3,0); W('b_szafka_k',4.04,33.3,0); for(const x of [1.6,2.45,3.3]) W('b_szafka_w',x,33.3,0,1.45);
 W('b_regal_m',.4,31.0,270); p('b_stol_r',2.6,31.15); p('b_taboret',2.3,30.7); p('b_taboret',2.9,30.7); p('b_wozek_sn',6.28,30.5,90); p('b_wozek_sn',6.28,32.85,90);
 W('b_wc',7.3,33.3,0); W('b_umywalka',8.01,30.5,90); W('b_lustro',8.01,30.5,90,1.15);
 biur(9.1,33.3,0,0); W('b_zsyp',10.4,33.3,0); for(const z of [30.9,31.31,31.72]) W('b_szafka_ub',8.19,z,270); W('b_puf',10.675,31.5,90);
 // pościel i wózki
 for(const z of [15.0,16.25,17.5]) W('b_regal_p',15.675,z,90); for(const x of [13.2,14.42]){ W('b_regal_p',x,14.3,180); W('b_regal_p',x,18.3,0); } p('b_wozek',13.5,16.02); p('b_wozek',13.5,16.6);
 W('b_piony',13.7,18.5,180); W('b_rozdz',15.675,20.4,90); W('b_kanal',14.9,22.475,0); W('b_kanal',13.4,22.475,0);
 // korytarze
 p('b_chodnik',10.9,16.5); p('b_chodnik',10.9,20.5); for(let i=front?2:0;i<7;i++) p('b_chodnik',16.8,4.3+i*4); if(!bok){ p('b_chodnik',2.9,13.4,90); p('b_chodnik',6.9,13.4,90); }
 for(const z of [15.5,18.5,21.5]) W('b_kinkiet',15.925,z,270,1.9); for(const z of [14.9,18,21.6]) W('b_kinkiet',11.7,z,90,1.9);
 if(!front){ W('b_konsola',16.8,.3,180); W('b_lustro',16.8,.3,180,1.15); p('b_kwiat',16.3,1.3); for(const z of [3,6.5,10]) W('b_kinkiet',15.9,z,270,1.9); }
 plaf([3,26],[7,26],[11,24.8],[15,24.8],[10.9,16.5],[10.9,20.5],[16.8,12],[16.8,18],[16.8,23],[16.8,28],[3.5,31.5],[7.3,31.5],[9.4,31.4],[13.6,16.3],[13.6,20.5],[16.1,32.5],...(bok?[]:[[5,13.4]]),[12.8,13.4],...(front?[]:[[16.8,3],[16.8,7.5]])); };

// MASAŻE (18)
const masaze=()=>{
 // gimnastyka lecznicza
 for(let i=0;i<5;i++) W('b_drabinki',24.8,9.5+i*.92,90); for(const z of [9.7,11.1,12.5]) p('b_mata',23.4,z,90); for(const x of [19.2,20.2,21.2]) p('b_rower',x,16.2,0); p('b_stol_mas',23.7,15.9,0); biur(19.3,8.79,180,0); W('b_szafka_med',20.7,8.79,180); W('b_lustro_d',21.7,8.79,180,.2); W('b_lustro_d',22.4,8.79,180,.2); W('b_lawka',18.7+.6,17.83,0); W('b_wieszak',19.3,17.83,0,1.6);
 // dwa gabinety: kąpiel przy wejściu, dwa stoły rozdzielone parawanem
 for(const [a,b] of [[18.02,23.98],[24.17,30.13]]){ const c=(a+b)/2; W('b_wannaV',19.4,a,180); for(const z of [a+1.2,b-1.2]){ p('b_stol_mas',22.6,z,90); p('b_taboret',21.3,z); } p('b_parawan',22.6,c); umy(18.7,b,0); W('b_szafka_med',19.6,b,0); W('b_puf',24.8,c-.6,90); W('b_wieszak',24.8,c-.6,90,1.6); W('b_puf',24.8,c+.6,90); W('b_wieszak',24.8,c+.6,90,1.6); W('b_recznik',20.75,a,180,.95); p('b_dywanik',19.4,a+1.45); plaf([20,c],[23,c]); }
 // dyżurka
 biur(23.4,33.3,0,0); W('b_regal',21.3,33.3,0); for(const x of [18.8,19.21,19.62]) W('b_szafka_ub',x,33.3,0); W('b_sofa2',21.2,30.32,180); umy(24.8,31,90); plaf([20,12],[20,15],[23,11],[23,15],[21,31.8]); };

// SAUNA (19)
const sauna=()=>{
 W('b_lawa_s',22.35,8.79,180); W('b_lawa_s',24.8,10.1,90); W('b_lawa_s',24.8,12.52,90); W('b_piec_s',17.9,13.6,270); W('b_wieszak',17.9,9.6,270,1.6); W('b_lawka',18.85,14.76,0);
 p('b_basenik',22.79,16.32,180); for(const x of [18.5,19.42,20.34]) W('b_prysznic',x,20.91,0); W('b_lawka',24.8,19.6,90); W('b_wieszak',24.8,19.6,90,1.6); W('b_recznik',18.6,14.95,180,.95); W('b_recznik',19.3,14.95,180,.95);
 for(const z of [23.2,24.9,26.6,28.3]) W('b_lezanka',24.8,z,90); for(const z of [24.05,25.75,27.45]) p('b_stolik_m',24.4,z); W('b_barek',19.4,21.09,180); W('b_szafka_k',20.4,21.09,180); W('fotel',17.9,28.2,270); p('stolik',19.78,28.2); p('fotel',21.22,28.2,90); W('fotel',19.78,30.13,0); p('b_dywanD',19.7,28.2); p('b_kwiat',18.4,29.7); p('b_kwiat',24.3,21.7); p('b_kwiat',18.4,23.6);
 for(const x of [18.9,19.82,20.74,21.66]) W('b_prysznic',x,33.3,0); W('b_lawka',20.2,30.32,180); W('b_wieszak',20.2,30.32,180,1.6); for(let i=0;i<3;i++) W('b_szafka_ub',23.35+i*.41,30.32,180); umy(24.8,31.5,90); umy(24.8,32.4,90); W('b_recznik',21.4,30.32,180,.95);
 plaf([20,11.5],[22.5,12],[19.5,18.3],[23,18.8],[20,25.5],[22.8,25.5],[20,31.8],[23.5,31.8]); };

// BUFOR POD KUCHNIĄ (20): biuro gastronomii, stołówka obsługi, wentylacja
const bufor=()=>{
 biur(19.7,8.8,180,0); biur(21.9,8.8,180,0); W('b_szafka_med',23.4,8.8,180); for(let i=0;i<4;i++) W('b_regal',19+i*1.01,14.31,0); p('b_kwiat',23.6,13.8);
 p('b_stol6',27.6,11.6,90); for(const z of [11.15,12.05]){ p('b_krzeslo',26.95,z,270); p('b_krzeslo',28.25,z,90); } p('b_krzeslo',27.6,10.5,180); p('b_krzeslo',27.6,12.7,0);
 for(const x of [19.9,22.5]) for(const z of [15.9,18.3,22.3]) stol4(x,z); for(const z of [16.2,18.8,21.4,24]) stol4(27.4,z);
 p('b_wydawka',20.9,24.55,0); W('b_lodowka',19.4,26.5,0); W('b_szafka_k',20.02,26.5,0); W('b_kuchenka',20.63,26.5,0); W('b_zlew',21.34,26.5,0); W('b_szafka_k',22.05,26.5,0); W('b_szafka_w',20.6,26.5,0,1.45); W('b_szafka_w',21.45,26.5,0,1.45); W('b_wieszak',17.9,18.4,270,1.6);
 p('b_centrala',21.4,27.6,180); p('b_centrala',21.4,32.3,0); W('b_rozdz',18.6,33.3,0); p('b_wentyl',27.2,28.2); p('b_wentyl',27.2,31.4);
 plaf([20.5,11.5],[23,11.5],[27.6,11.6],[21.2,17],[21.2,22],[27.4,17.5],[27.4,22.7],[20,29.9],[23.5,29.9]); };

const plan=(...f)=>{ L=[]; for(const q of f) q(); return L; }, pok=()=>{ for(let i=0;i<8;i++) pokoj(i); }, rodz=()=>{ rodzinny(0); rodzinny(1); };
const UKLAD={}; UKLAD[6.5]=plan(()=>wspolne(0,0),pok,narozny,rodz,lewyFront,lewySrodek);
for(let n=7;n<12;n++) UKLAD[n]=plan(()=>wspolne(0,1),pok,narozny,rodz,vipBok);
for(let n=13;n<18;n++) UKLAD[n]=plan(()=>wspolne(1,0),pok,vipFront,lewySrodek);
UKLAD[18]=plan(()=>wspolne(1,0),masaze,vipFront,lewySrodek); UKLAD[19]=plan(()=>wspolne(1,0),sauna,vipFront,lewySrodek); UKLAD[20]=plan(()=>wspolne(1,0),bufor,vipFront,lewySrodek);
return {KATALOG,UKLAD}; })();

/* mebel idzie za ścianką 8,1 -> 7,79 */;{const K=WYPB.KATALOG,U=WYPB.UKLAD;for(const n in U)U[n].forEach(m=>{if(m.z>29.9&&m.z<33.3&&m.x>7&&m.x<8.7){ if(/_wc$/.test(m.id)) m.x=7.19; else if(m.id==='c_umywalka'){ m.x=7.4; m.z=33.06; m.obr=0; } else if(m.x>7.6) m.x=+(m.x-.31).toFixed(3); } if(m.id==='b_plafon'&&m.x===7.3&&m.z===31.5) m.x=7.19; }); }