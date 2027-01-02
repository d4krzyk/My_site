// Części budynku do wskazywania: [nazwa, czy to malowany beton]. Numer części trafia do atrybutu cz każdego trójkąta.
const CZESCI=[['Ściana od frontu',1],['Lewy bok, ściana',1],['Prawy bok, ściana',1],['Tył, ściana',1],['Pionowe żebra od frontu',1],['Wnęki między żebrami od frontu',1],['Pionowe żebra na lewym boku',1],['Wnęki na lewym boku',1],['Pionowe żebra na wysunięciu',1],['Wysunięcie, ściany',1],['Wysunięcie, belki od spodu',1],['Wieża wind',1],['Wieża schodów z tyłu',1],['Pas dookoła budynku',1],['Górne belki',1],['Wykusz od frontu',1],['Wykusz boczny',1],['Loggie z prawej',1],['Pionowe pasy z tyłu',1],['Wnęki z tyłu',1],['Wejście, dach i ściany',1],['Kamień przy wejściu',0],['Schody i podest',0],['Okna i ramy',0],['Drzwi wejściowe i lampy',0],['Posadzka na dachu',0],['Murki, pawilony i donice na dachu',1],['Basen',0],['Wyposażenie dachu',0],['Cokół',1],['Wnęki między żebrami na wysunięciu',1]];
const TEKST={plyty:'płyty betonowe',beton:'beton malowany',gladki:'gładki beton',deski:'beton z odciskiem desek','deski-w':'beton z odciskiem desek',taras:'płyty tarasowe',basen:'kafle basenu',woda:'woda',okna:'okna, ramy i drzwi',szklo:'szyby',stopnie:'kamienne stopnie','kamien-w':'piaskowiec','wejscie-metal':'brązowy metal','wejscie-szyba':'szyba'};
const CZ_ZEBRA=[4,6,8,18], CZ_WNEKI=[5,7,17,19,30];
function ktoraCzesc(n,m,x,y,z,nx,ny,nz,s){ // x,y,z w układzie hotelu, normalna w układzie hotelu
 const D=122.4, w=(v,a,b)=>v>a&&v<b;
 if(n==='wejscie')return 24; if(m==='kamien-w')return 21; if(m==='stopnie')return 22; if(m==='basen'||m==='woda')return 27;
 if(m==='taras')return y>100?25:22; if(m==='szklo')return 23; if(m==='okna')return y>D-1.5&&n==='dach'?28:23;
 if(x<.12&&w(z,22.4,30)&&(x<-.02||y>D))return 11;
 if(z>33.61&&w(x,14.3,20.9)&&!w(y,65.9,68.5))return y>6||z>33.7?12:3;
 if(w(y,65.98,68.42)&&(x<-.02||x>25.22||z<-.02||z>33.62))return 13; /* tylko to, co wystaje */
 if(w(y,D-2.45,D+1.45)&&(z<-.02&&w(x,7,18)||x<-.02&&w(z,6.2,20.5)))return 14;
 if(z<-.02&&y<7)return w(x,7,18)&&y>2.9?20:29;
 if(z<-.02&&w(x,7.7,17.3)&&w(y,66,97.6)&&!(y>97.2&&z>-1.1&&w(x,9.1,15.9)))return 15;
 if(x<.0&&w(z,8,18.8)&&w(y,44,66))return 16;
 if(y>D+.02)return 26;
 if(z<.2){ for(let i=0;i<4;i++)if(z<.0&&w(x,[9.2,11.2,13.2,15.2][i]-.02,[9.8,11.8,13.8,15.8][i]+.02))return 4; if(s===4)return 5; /* strefa 4 z modelu: krawędzie są tam docięte */ return y<0?29:0 }
 if(x<.2){ if(x<-.02&&y>68)return 6; if(y>68.4)for(const[a,b]of[[7.2,8.8],[10.2,11.8],[14.9,16.5],[17.9,19.5]])if(w(z,a-.03,b+.03))return 7; return y<0?29:1 }
 if(z>33.3&&z<33.62&&Math.abs(nx)>.9&&(x<.05||x>25.15&&x<25.25&&y<86))return y<0?29:x<1?1:2; /* boczne ściany przy tylnym narożniku */
 if(z>33.3){ if(z>33.62)return 18; if(x<25.21){if(w(y,7.2,D-.6)&&!w(x,14.3,20.8))return 19; return y<0?29:3} return 9 }
 if(x>25.22&&y>86){ if(z<8.38&&y>88.4&&Math.abs(nx)+Math.abs(nz)>.9&&!(Math.abs(ny)>.1))return 8; if(z<9.2&&nz<-.9&&y>88.4+25*(x-25.2)/22+6.6)return 30; if(y<88.4+25*(x-25.2)/22+.05)return 10; if(ny<-.3)return 10; return 9 }
 if(x>25.1){ if(w(z,15.25,20.6)&&y<86.5&&y>3.5)return 17; return y<0?29:2 }
 if(z>8.3&&z<8.5&&x>20)return 9; if(ny<-.3&&y<8)return 20; return y<0?29:x<12?1:2 }
