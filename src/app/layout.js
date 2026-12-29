import { BASE } from '@/lib/base';
import './globals.css';
import CursorInit from '@/components/CursorInit';
import LangKeys from '@/components/LangKeys';
import SoundIcon from '@/components/SoundIcon';
import LayoutEditor from '@/components/LayoutEditor';

export const metadata = {
  title: 'KRZYK',
  description: 'Krzyk i Maszynologia: sztuka z chaosu, muzyka, obraz i maszyny.',
  other: { 'strix-verification': 'strix-verify-7b0d7e00f9e7ea5d1bcab82870b351d7', },
};

// wszystkie kroje leżą w repozytorium (public/fonts) i mają stałe nazwy, bo rysuje nimi też canvas
// (tunel bramy, ekran i wyświetlacz telewizora); bez Google Fonts, więc budowa nie zależy od ich pobierania.
// Martian Mono: zmienny 300–600, szerokość 112,5 jak w Google Fonts; oba z podzbiorem łacińskim z rozszerzeniem.
const faces = `
@font-face{font-family:"Martian Mono";src:url(${BASE}/fonts/martian-mono.woff2) format("woff2");font-weight:300 600;font-display:swap}
@font-face{font-family:"VT323";src:url(${BASE}/fonts/vt323.woff2) format("woff2");font-display:swap}
:root{--font-martian:"Martian Mono",monospace;--font-vt:"VT323",monospace}
@font-face{font-family:"Alagard PL";src:url(${BASE}/fonts/alagard-pl.otf) format("opentype");font-display:block}
@font-face{font-family:"Krzyk DOS";src:url(${BASE}/fonts/krzyk-dos.otf) format("opentype");font-display:block}
@font-face{font-family:"Liberation Serif K";src:url(${BASE}/fonts/liberation-serif.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Reenie Beanie K";src:url(${BASE}/fonts/reenie-beanie.woff2) format("woff2");font-display:block}
@font-face{font-family:"Special Elite K";src:url(${BASE}/fonts/special-elite.woff2) format("woff2");font-display:block}`;

export default function RootLayout({ children }) {
  return (
    <html lang="pl">
      <head><link rel="preload" href={`${BASE}/fonts/martian-mono.woff2`} as="font" type="font/woff2" crossOrigin="" /><link rel="preload" href={`${BASE}/fonts/vt323.woff2`} as="font" type="font/woff2" crossOrigin="" /><style dangerouslySetInnerHTML={{ __html: faces }} /></head>
      <body>{children}<LangKeys /><SoundIcon /><CursorInit /><LayoutEditor /><div id="veil" aria-hidden="true" /></body>
    </html>
  );
}
