// strona Maszynologia: cracktro (listing asm, copper, sine-scroller z dekodowaniem) i plik NFO z ornamentami; przeniesione z planszy
import { buildOrn, ornCanvas } from './nfoorn';
import { pixelDecode } from './pixdecode';
import { PROJECT_KEYS, openProject, projectBusy } from './projopen';
import { graj, initMaszGlos, najedz } from './maszglos';
import { pageReady } from './ready';
import { getLang } from '@/lib/lang';
import { RM, rnd, clamp, FONTS, loop, N, fbm, bth, oneBit, makeGlyph, drawGlyph } from './core';
export function initMaszyn(root, opts) {
  const $ = id => root.querySelector('#'+id);
  const ASSETS = opts.assets;
/* ===== NFO · MASZYNOLOGIA [IT] =====
   Pełny profil IT jako plik NFO. Układy: FULL (86 kol., tekst w kol. 23-62) z rycinami bocznymi na płótnie (engine/nfoorn)
   i COMPACT (31 kol., bez rycin), wybierany po szerokości wnętrza .nfo-wrap (ResizeObserver).
   Klasy znaków: s srebro, d przygaszony, h krew (nagłówki), A..H linki. */
{
  const pre = $('nfo');
  const wrap = pre && pre.closest('.nfo-wrap');
  // ryciny obrazkowe w rogach (tylko szerokie ekrany): odkodowują się z pikseli, lewa od dołu, prawa od góry
  const oL = $('ornL'), oR = $('ornR');
  const ornImgs = [oL && ASSETS.ornL && pixelDecode(oL, ASSETS.ornL, { dir: 'up' }), oR && ASSETS.ornR && pixelDecode(oR, ASSETS.ornR, { dir: 'down' })].filter(Boolean);
  if (pre && wrap) {
    const L = {};
    /* ---- pełny profil IT: treść złożona z bloków ---- */
    const BL_PL = [
      {kv: [['AUTOR', 'DANIEL KRZYKOWSKI'], ['TYTUŁ', 'MSc COMPUTER SCIENCE (AI)'], ['ROLA', 'PYTHON & ML ENGINEER'], ['UCZELNIA', 'UMK TORUŃ'], ['JĘZYKI', 'PL NATYWNY · EN B2']]},
      {h: 'PROFIL'},
      {p: 'Absolwent informatyki, student magisterski sztucznej inteligencji na UMK w Toruniu. Pracuję w centrum operacji sieciowych (NOC) w MSK TORMAN. Praca magisterska rozwija system Visual Echoes 2.0 (pierwotnie z Facebook AI Research): lepsza percepcja 3D dzięki dokładniejszemu modelowaniu orientacji w przestrzeni.'},
      {h: 'DOŚWIADCZENIE'},
      {e: ['OPERATOR NOC · MSK TORMAN', '10.2025 → TERAZ', 'Nadzór operacyjny nad siecią MSK TORMAN w środowisku NOC: monitoring sieci i systemów, rozpoznawanie i obsługa incydentów, eskalacja do zespołów technicznych, dokumentowanie zdarzeń.']},
      {e: ['STAŻ · PFEIFER & LANGEN POLSKA', '08.2023 – 09.2023', 'Helpdesk, pomoc przy zadaniach infrastruktury sieciowej, pierwsze prace z Power BI (wizualizacja i analiza danych).']},
      {e: ['SOFTWARE ENGINEER · LUXOLIS', '09.2023 – 10.2023', 'Przygotowanie danych, dobór modeli, projekt API, wdrożenie i utrzymanie rozwiązań opartych na AI.']},
      {h: 'PROJEKT WYBRANY'},
      {e: ['VISUAL ECHOES 2.0', 'PRACA MAGISTERSKA · 2025 →', 'System percepcji 3D dla agentów autonomicznych: echo jako sygnał nadzorujący przy estymacji głębi z obrazów RGB. Mój wkład: klasyfikacja 4 kierunków zastąpiona modelowaniem 36 orientacji (co 10°) dla drobniejszej rozdzielczości kątowej; krzywa nasyca się przy 9-12 orientacjach.']},
      {h: 'EDUKACJA'},
      {e: ['MAGISTER · INFORMATYKA (AI)', 'UMK TORUŃ · 10.2024 → TERAZ', '']},
      {e: ['INŻYNIER · INFORMATYKA', 'UMK TORUŃ · 10.2020 – 05.2024', '']},
      {h: 'UMIEJĘTNOŚCI'},
      {kv: [['JĘZYKI', 'Python · C / C++ · C# / .NET · JavaScript · PHP'], ['WEB', 'REST API · React · Selenium'], ['DANE', 'PostgreSQL / MySQL · NumPy · Pandas · scikit-learn · PyTorch'], ['SYSTEMY', 'Linux / Bash · Git · Docker'], ['IT OPS', 'Network Monitoring · Incident Management · IT Operations']]},
      {h: 'MIĘKKIE'},
      {p: 'Charyzma i komunikacja · współpraca · kreatywność · adaptacja do projektu · dbałość o szczegóły · rozwiązywanie problemów · myślenie analityczne i krytyczne · priorytetyzacja zadań i czasu'},
      {h: 'INNE RELEASY'},
      {c: ['WIKIROOMS ·÷· REMUZ.IO ·÷· MUSICCLUBAPP', 'SHADOWDETECTION ·÷· GAMEINJAVA']},
      {h: 'ZAINTERESOWANIA'},
      {c: ['IT · MUZYKA · FOTOGRAFIA · DIY · BIEGANIE']},
      {h: 'KONTAKT'},
      {kv: [['GITHUB', 'github.com/d4krzyk'], ['LINKEDIN', 'linkedin.com/in/d4krzyk']]},
    ];
    // wersja angielska: tłumaczone są opisy, nazwy własne (Visual Echoes, MSK TORMAN, repozytoria, UMK) zostają
    const BL_EN = [
      {kv: [['AUTHOR', 'DANIEL KRZYKOWSKI'], ['DEGREE', 'MSc COMPUTER SCIENCE (AI)'], ['ROLE', 'PYTHON & ML ENGINEER'], ['SCHOOL', 'UMK TORUŃ'], ['LANGUAGES', 'PL NATIVE · EN B2']]},
      {h: 'PROFILE'},
      {p: 'Computer science graduate, now a master\'s student in artificial intelligence at Nicolaus Copernicus University (UMK) in Toruń. I work in the network operations center (NOC) at MSK TORMAN. My thesis extends the Visual Echoes 2.0 system (originally from Facebook AI Research): better 3D perception through more precise modelling of spatial orientation.'},
      {h: 'EXPERIENCE'},
      {e: ['NOC OPERATOR · MSK TORMAN', '10.2025 → NOW', 'Operational oversight of the MSK TORMAN network in a NOC environment: network and systems monitoring, recognizing and handling incidents, escalation to technical teams, documenting events.']},
      {e: ['INTERNSHIP · PFEIFER & LANGEN POLSKA', '08.2023 – 09.2023', 'Helpdesk, assisting with network infrastructure tasks, first work with Power BI (data visualization and analysis).']},
      {e: ['SOFTWARE ENGINEER · LUXOLIS', '09.2023 – 10.2023', 'Data preparation, model selection, API design, deployment and maintenance of AI-based solutions.']},
      {h: 'SELECTED PROJECT'},
      {e: ['VISUAL ECHOES 2.0', 'MASTER\'S THESIS · 2025 →', 'A 3D perception system for autonomous agents: echo as a supervisory signal for depth estimation from RGB images. My contribution: the 4-direction classification replaced by modelling 36 orientations (every 10°) for finer angular resolution; the curve saturates at 9-12 orientations.']},
      {h: 'EDUCATION'},
      {e: ['MSc · COMPUTER SCIENCE (AI)', 'UMK TORUŃ · 10.2024 → NOW', '']},
      {e: ['BEng · COMPUTER SCIENCE', 'UMK TORUŃ · 10.2020 – 05.2024', '']},
      {h: 'SKILLS'},
      {kv: [['LANGUAGES', 'Python · C / C++ · C# / .NET · JavaScript · PHP'], ['WEB', 'REST API · React · Selenium'], ['DATA', 'PostgreSQL / MySQL · NumPy · Pandas · scikit-learn · PyTorch'], ['SYSTEMS', 'Linux / Bash · Git · Docker'], ['IT OPS', 'Network Monitoring · Incident Management · IT Operations']]},
      {h: 'SOFT SKILLS'},
      {p: 'Charisma and communication · teamwork · creativity · adapting to the project · attention to detail · problem solving · analytical and critical thinking · prioritizing tasks and time'},
      {h: 'OTHER RELEASES'},
      {c: ['WIKIROOMS ·÷· REMUZ.IO ·÷· MUSICCLUBAPP', 'SHADOWDETECTION ·÷· GAMEINJAVA']},
      {h: 'INTERESTS'},
      {c: ['IT · MUSIC · PHOTOGRAPHY · DIY · RUNNING']},
      {h: 'CONTACT'},
      {kv: [['GITHUB', 'github.com/d4krzyk'], ['LINKEDIN', 'linkedin.com/in/d4krzyk']]},
    ];
    let lang = getLang(), BLOCKS = lang === 'en' ? BL_EN : BL_PL;
    const TITLE = () => lang === 'en' ? '·─═≡ I T   P R O F I L E ≡═─·' : '·─═≡ P R O F I L   I T ≡═─·';
    // linki w NFO: słowo kluczowe w wierszu -> litera klasy (A..H) -> adres; po wciśnięciu napis zapala się na czerwono i otwiera repozytorium
    const GH = 'https://github.com/d4krzyk/';
    const LINKS = { A: GH + 'MasterWorkVE-2.0', B: GH + 'WikiRooms-Project', C: GH + 'Remuz-io', D: GH + 'MusicClubApp', E: GH + 'ShadowDetection', F: GH + 'GameInJava', G: 'https://github.com/d4krzyk', H: 'https://www.linkedin.com/in/d4krzyk' };
    const KEYS = [['VISUAL ECHOES 2.0', 'A'], ['WIKIROOMS', 'B'], ['REMUZ.IO', 'C'], ['MUSICCLUBAPP', 'D'], ['SHADOWDETECTION', 'E'], ['GAMEINJAVA', 'F'], ['github.com/d4krzyk', 'G'], ['linkedin.com/in/d4krzyk', 'H']];
    const linkify = rows => rows.map(([t, k]) => { const kk = [...k.padEnd(t.length, ' ')]; for (const [key, L] of KEYS) { let i = t.indexOf(key); while (i >= 0) { for (let j = 0; j < key.length; j++) kk[i + j] = L; i = t.indexOf(key, i + key.length); } } return [t, kk.join('')]; });
    const wrapText = (t, w) => { const out = []; let cur = ''; for (const wd of t.split(/\s+/)) { if (!wd) continue; if (!cur) cur = wd; else if ((cur + ' ' + wd).length <= w) cur += ' ' + wd; else { out.push(cur); cur = wd; } } if (cur) out.push(cur); return out; };
    // wiersze treści: [tekst, klasy] o szerokości do w
    const compose = (w, gap = 0) => {
      const rows = []; const add = (t, k) => rows.push([t, k || ' '.repeat(t.length)]);
      const mid = (t, k) => { const pad = Math.max(0, Math.floor((w - t.length) / 2)); add(' '.repeat(pad) + t, ' '.repeat(pad) + (k || 's'.repeat(t.length))); };
      for (const b of BLOCKS) {
        if (b.h) { for (let g = 0; g <= gap; g++) rows.push(['', '']); const t = `─═ ${b.h} ═─`; mid(t, 'dd' + 'd' + 'h'.repeat(b.h.length) + 'ddd'); rows.push(['', '']); }
        else if (b.p) wrapText(b.p, w).forEach(l => add(l, 's'.repeat(l.length)));
        else if (b.c) b.c.forEach(l0 => wrapText(l0, w).forEach(l => mid(l, 's'.repeat(l.length))));
        else if (b.kv) { const kc = Math.min(11, Math.floor(w * .34)); for (const [k, v] of b.kv) { if (Math.max(...v.split(' ').map(x => x.length)) > w - kc) { add(k, 'd'.repeat(k.length)); wrapText(v, w - 2).forEach(l => add('  ' + l, '  ' + 's'.repeat(l.length))); continue; } const vl = wrapText(v, w - kc - 1); vl.forEach((l, i) => { const key = i ? ' '.repeat(kc) : (k + ' ' + '.'.repeat(Math.max(1, kc - k.length - 2)) + ' ').padEnd(kc); const t = key + l; add(t.slice(0, w), (i ? ' '.repeat(kc) : 'd'.repeat(Math.min(kc, key.length))) + 's'.repeat(Math.max(0, t.length - kc))); }); } }
        else if (b.e) { const [t1, t2, tx] = b.e; wrapText(t1, w).forEach(l => add(l, 's'.repeat(l.length))); add('  ' + t2, '  ' + 'd'.repeat(t2.length)); wrapText(tx, w - 2).forEach(l => add('  ' + l, '  ' + 's'.repeat(l.length))); if (tx) rows.push(['', '']); }
      }
      return linkify(rows);
    };
    const layout = () => {
      const TW = 40, X0 = 23, ROW0 = 3;
      const body = compose(TW, 1); while (body.length && !body[0][0]) body.shift();
      const total = ROW0 + body.length + 2, ch = [], cl = [], heads = [2];
      for (let ri = 0; ri < total; ri++) {
        const r = new Array(X0 + TW).fill(' '), k = new Array(X0 + TW).fill(' '), ln = body[ri - ROW0];
        if (ri === 2) { const t = TITLE(); const pad = X0 + Math.floor((TW - t.length) / 2); [...t].forEach((c, i) => { r[pad + i] = c; k[pad + i] = c === ' ' ? ' ' : /[A-Z]/.test(c) ? 'h' : 'd'; }); }
        else if (ln) { [...ln[0]].forEach((c, i) => { r[X0 + i] = c; k[X0 + i] = ln[1][i] || ' '; }); if (ln[1].includes('h')) heads.push(ri); }
        ch.push(r.join('')); cl.push(k.join(''));
      }
      L.full = { cols: 86, ch, cl, heads };
      const cw = 31, cb = compose(cw); while (cb.length && !cb[0][0]) cb.shift();
      const ct = ' '.repeat(Math.max(0, Math.floor((cw - [...TITLE()].length) / 2))) + TITLE();
      L.compact = { cols: cw, ch: [ct, ...cb.map(r => r[0])], cl: [[...ct].map(c => c === ' ' ? ' ' : /[A-Z]/.test(c) ? 'h' : 'd').join('').padEnd(31, ' '), ...cb.map(r => r[1].padEnd(r[0].length, ' '))] };
      L.compact.ch = L.compact.ch.map(l => l.slice(0, cw)); L.compact.cl = L.compact.cl.map(l => l.slice(0, cw));
    };
    layout();
    const CLASS = {d: 'd', h: 'h'};
    const esc = g => g === '&' ? '&amp;' : g === '<' ? '&lt;' : g === '>' ? '&gt;' : g;
    let mode = null, dec = null, sv = null;   // sv: stan „czytelności" wierszy przy przewijaniu (0 zaszyfrowany, 1 czytelny)
    // rozkodowanie przy wczytaniu (jak w szczelinie): każdy znak przechodzi przez bloki ▓▒░, od góry ku dołowi, w rozrzuconej kolejności
    const BLK = '▓▒░', dh = (r, c) => { let n = (r * 7919 + c * 104729) ^ 0x5bd1e995; n = Math.imul(n ^ (n >>> 15), 0x2c1b3c6d); return ((n ^ (n >>> 13)) >>> 0) / 4294967296; };
    let bylo = null;
    const render = (fx) => {
      const G = L[mode];
      const ov = {};
      if (fx) for (const [r, c, g, k] of fx) ov[r * 1000 + c] = [g, k];
      const out = [];
      for (let r = 0; r < G.ch.length; r++) {
        const row = [...G.ch[r]], cls = G.cl[r];
        let html = '', run = '', k0 = null;
        const flush = () => {
          if (!run) return;
          const c = CLASS[k0];
          if (LINKS[k0]) { html += `<a class="lk" data-k="${k0}" href="${LINKS[k0]}" target="_blank" rel="noopener noreferrer">${run}</a>`; run = ''; return; }
          html += c ? `<span class="${c}">${run}</span>` : run;
          run = '';
        };
        const n = Math.max(row.length, fx ? G.cols : 0);
        for (let c = 0; c < n; c++) {
          let g = row[c] || ' ', k = cls[c] || ' ';
          const o = ov[r * 1000 + c];
          if (o) [g, k] = o;
          if (dec && g !== ' ') { const t = (dec.now - dec.t0 - (r / G.ch.length) * 900 - dh(r, c) * 420) / 150;
            if (t < 0) g = ' '; else if (t < 1) { g = BLK[Math.min(2, Math.floor(t * 3))]; k = 'd'; } }
          if (sv && !dec && g !== ' ' && sv[r] < 1 && sv.vis[r]) { const a0 = G.ch[r].search(/\S/), n = G.ch[r].trimEnd().length - a0, j = sv.dir[r] ? n - 1 - (c - a0) : c - a0, d = sv[r] * (n + 4) - j;
            if (d <= 0) g = ' '; else if (d <= 4) { g = SCR[(Math.floor(dh(r, c) * 97) + (sv.tick >> 2)) % SCR.length]; k = d < 1.2 ? 'h' : 'd'; } }
          if ((g === ' ' && !LINKS[k]) || k === 's') k = ' ';
          if (k !== k0) { flush(); k0 = k; }
          run += esc(g);
        }
        flush();
        // tekst wiersza (od pierwszego do ostatniego znaku) w jednym <span>: zaznaczenie barwi tylko jego, a wcięcia, puste wiersze i znaki nowego wiersza
        // leżą wprost w <pre>, które ma przezroczyste ::selection (globals.css), więc nie zasłaniają rycin
        const b = html.search(/[^ ]/), end = html.trimEnd().length;
        const line = b < 0 ? '' : `${html.slice(0, b)}<span>${html.slice(b, end)}</span>`;
        out.push(dec ? (b < 0 ? html : line + html.slice(end)) : line);     // w trakcie rozkodowania bez obcinania spacji: szerokość wierszy nie skacze
      }
      const h = out.join('\n'); if (h !== bylo) pre.innerHTML = bylo = h;     // bez zmian w tekście nie ruszamy DOM: taniej, a zaznaczenie zostaje
    };
    /* przewijanie: wiersz, który wjeżdża na ekran, rozszyfrowuje się od lewej krótkim frontem szyfru (4 znaki); wiersz, który dotyka
       krawędzi okna (pas jednej linii u góry i u dołu), szyfruje się od prawej. Animują się więc naraz najwyżej 1-2 wiersze przy krawędzi. */
    const SCR = '#$%&@01<>/|=+*ABCDEFXZ';
    const zone = () => { const G = L[mode], top = pre.getBoundingClientRect().top, lh = pre.offsetHeight / G.ch.length, H = innerHeight;
      if (sv) sv.vis = G.ch.map((_, r) => { const y = top + r * lh; return y + lh > 0 && y < H; });   // poza oknem tekst zostaje czytelny w DOM (kopiowanie, szukanie)
      return G.ch.map((_, r) => { const y = top + r * lh; return y >= 0 && y + lh <= H ? 1 : 0; }); };
    let sRaf = 0, sLast = 0, sY = scrollY;
    // tekst jest przerysowywany podczas animacji przewijania; gdyby wypadło to między wciśnięciem a puszczeniem przycisku myszy, element pod kursorem znikałby z DOM
    // i przeglądarka nie wysłałaby kliknięcia (link by nie zadziałał), więc na czas trzymania przycisku przerysowanie czeka
    let pressed = false; pre.addEventListener('pointerdown', () => { pressed = true; }); addEventListener('pointerup', () => { pressed = false; }, true); addEventListener('pointercancel', () => { pressed = false; }, true);
    const sStep = now => { if (pressed) { sLast = now; sRaf = requestAnimationFrame(sStep); return; } const dt = Math.min(64, now - sLast); sLast = now; const tg = zone(); let moving = false; sv.tick++;
      // szybkie przewijanie (rzut palcem) albo kolejka wierszy czekających na rozszyfrowanie: wiersze w oknie od razu stają się czytelne, inaczej w tekście zostawały puste pasy
      const vel = Math.abs(scrollY - sY) / Math.max(8, dt); sY = scrollY; let pend = 0; for (let r = 0; r < tg.length; r++) if (tg[r] > sv[r]) pend++; const burst = vel > .4 || pend > 3;
      const mid = innerHeight / 2 - pre.getBoundingClientRect().top, lh = pre.offsetHeight / tg.length;
      for (let r = 0; r < tg.length; r++) { if (sv[r] === tg[r]) continue; moving = true;
        // rozszyfrowanie po kolei, w kierunku czytania od krawędzi, którą wiersz wjechał: najwyżej ~2 wiersze naraz
        // wiersz głębiej niż 2 linie od krawędzi (duży skok: PageDown, kotwica, rzut palcem) od razu staje się czytelny
        const y = r * lh, edge = Math.min(y - (mid - innerHeight / 2), mid + innerHeight / 2 - y - lh) / lh; if (tg[r] && (edge > 2.5 || burst)) { sv[r] = 1; continue; }
        const nb = y > mid ? r - 1 : r + 1; if (tg[r] > sv[r] && tg[nb] && sv[nb] < .5 && sv.vis[nb]) continue;
        sv.dir[r] = tg[r] < sv[r]; sv[r] += Math.sign(tg[r] - sv[r]) * Math.min(Math.abs(tg[r] - sv[r]), dt / 200); }
      render(null); sRaf = moving ? requestAnimationFrame(sStep) : 0; };
    const onScroll = () => { if (!sv || dec || sRaf) return; sLast = performance.now(); sRaf = requestAnimationFrame(sStep); };
    const scrollFx = () => { if (RM) return; const z = zone(); sv = z.slice(); sv.dir = z.map(() => false); sv.vis = z.map(() => false); sv.tick = 0; zone(); addEventListener('scroll', onScroll, { passive: true }); };
    const avail = () => { const cs = getComputedStyle(wrap); let w = wrap.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      wrap.querySelectorAll(':scope > .orn-img').forEach(im => { if (getComputedStyle(im).display !== 'none') w -= im.offsetWidth + 6; }); return w; };
    const pick = () => avail() >= L.full.cols * parseFloat(getComputedStyle(pre).fontSize) * .5 ? 'full' : 'compact';   // znak DOS = pół wysokości kroju
    // ryciny boczne: płótno nad <pre> w siatce znaków (kolumna = 4 px, wiersz = 8 px)
    const cv = document.createElement('canvas'); cv.className = 'nfo-orn'; cv.setAttribute('aria-hidden', 'true');
    pre.parentNode.insertBefore(cv, pre);
    const orn = ornCanvas(cv);
    const intro = pageReady().then(() => performance.now());
    const buildO = () => {
      const G = L.full, W = G.cols * 4, H = G.ch.length * 8;
      orn.set(buildOrn(W, H, [
        { name: 'L', seed: 1911, grow: 'up', x: [4, 86], top: 62, motif: ['pendant', .76], bot: 46, cap: 'volute', clusters: [.1, .62, .88], crosses: [.36] },
        { name: 'R', seed: 666, grow: 'down', smooth: true, motif: ['moon', .44], x: [256, 340], top: 50, bot: 60, cap: 'pendants', clusters: [.28, .5, .9], crosses: [.72] }], G.heads.map(r => r * 8 + 4), opts.ornTone || 'white'));
    };
    buildO();
    const place = () => { const on = mode === 'full'; cv.style.display = on ? '' : 'none'; if (!on) return;
      Object.assign(cv.style, { left: pre.offsetLeft + 'px', top: pre.offsetTop + 'px', width: pre.offsetWidth + 'px', height: pre.offsetHeight + 'px' }); };
    // wspólna oś czasu po zejściu kurtyny (pageReady): 0 ms ramka (redframe), +250 tekst NFO rozkodowuje się znakami,
    // +600 ryciny wyrastają jak drzewo, +650/+850 ryciny w rogach odkodowują się z pikseli, po wzroście rusza krew
    const decode = () => {
      if (RM) { render(null); intro.then(at => { ornImgs.forEach(o => o.start(0)); orn.grow(at); }); return; }
      dec = { t0: Infinity, now: performance.now() };           // do startu tekst pusty (spacje trzymają szerokość wierszy)
      intro.then(at => { graj('start', Math.max(0, at - performance.now()) / 1000); dec.t0 = at + 250; orn.grow(at + 600); ornImgs.forEach((o, i) => o.start(Math.max(0, at + 650 + i * 200 - performance.now()))); });
      const step = now => { dec.now = now; render(null); if (!isFinite(dec.t0) || now - dec.t0 < 1600) requestAnimationFrame(step); else { dec = null; scrollFx(); render(null); } };
      requestAnimationFrame(step);
    };
    const update = () => {
      const m = pick();
      if (m !== mode) {
        const first = mode === null;
        mode = m;
        pre.classList.toggle('compact', m === 'compact');
        pre.style.width = m === 'full' ? L.full.cols * .5 + 'em' : '';   // znak DOS = pół em; trailing spacje są ucinane
        if (first) decode(); else { if (sv) { const z = zone(); sv.splice(0, sv.length, ...z); sv.dir = z.map(() => false); } render(null); }
      }
      place();
    };
    update();
    // zmiana języka: tekst CV rozkodowuje się od nowa (bloki ▓▒░ od góry ku dołowi, jak przy wejściu na stronę), a ryciny rosną znów pod nowy układ wierszy.
    // Gdy trwa jeszcze pierwsze rozkodowanie, wystarczy podmienić układ: kolejne klatki rysują już nowy tekst
    const resetSv = () => { if (sv) { const z = zone(); sv.splice(0, sv.length, ...z); sv.dir = z.map(() => false); } };
    const onLang = e => {
      if (!root.isConnected) { removeEventListener('krzyk-lang', onLang); return; }
      if (e.detail === lang) return; lang = e.detail; BLOCKS = lang === 'en' ? BL_EN : BL_PL;
      layout(); buildO(); requestAnimationFrame(place);
      import('./xlate').then(({ decodeSwap }) => root.querySelectorAll('[data-anim]').forEach((el, i) => decodeSwap(el, (lang === 'en' ? el.dataset.en : el.dataset.pl) || el.textContent, { delay: i * 80 })));   // nazwa działu (tytuł i prompt)
      if (dec) return;                                         // trwa pierwsze rozkodowanie: ono dokończy już po nowemu
      if (RM) { resetSv(); render(null); orn.grow(performance.now()); return; }
      const t0 = performance.now(); dec = { t0, now: t0 }; orn.grow(t0 + 250);
      const step = now => { dec.now = now; render(null); if (now - dec.t0 < 1700) requestAnimationFrame(step); else { dec = null; resetSv(); render(null); } };
      requestAnimationFrame(step);
    };
    addEventListener('krzyk-lang', onLang);
    if ('ResizeObserver' in window) new ResizeObserver(update).observe(wrap);
    else addEventListener('resize', update, {passive: true});
    initMaszGlos(); let nad = null; pre.addEventListener('pointerover', e => { if (e.pointerType === 'touch') return; const a = e.target.closest && e.target.closest('a.lk'), k = a ? a.dataset.k : null; if (k !== nad && k) najedz(PROJECT_KEYS[k]); nad = k; });
    pre.addEventListener('click', e => { const a = e.target.closest && e.target.closest('a.lk'); if (!a) return; e.preventDefault();
      const url = a.href, key = PROJECT_KEYS[a.dataset.k], at = { x: e.clientX, y: e.clientY };
      // projekty (A-F) i profil GitHub (G): animacja przejścia zaczyna się od razu, po niej repozytorium albo profil; dopóki trwa, kolejne kliknięcia są ignorowane.
      // linki bez animacji (LinkedIn) otwierają się po krótkim błysku
      if (key && !RM) { if (projectBusy()) return; a.classList.add('zap'); setTimeout(() => a.classList.remove('zap'), 260); openProject(key, url, at); return; }
      graj('enter'); a.classList.add('zap'); setTimeout(() => { a.classList.remove('zap'); window.open(url, '_blank', 'noopener'); }, RM ? 0 : 260); });
    // kopiowanie: sam tekst CV, bez wcięcia pod ryciny
    pre.addEventListener('copy', e => {
      const sel = getSelection(); if (!sel || sel.isCollapsed || !pre.contains(sel.anchorNode) && !pre.contains(sel.focusNode)) return;
      const box = document.createElement('div'); for (let i = 0; i < sel.rangeCount; i++) box.appendChild(sel.getRangeAt(i).cloneContents());
      let lines = box.textContent.split('\n').map(l => l.replace(/\s+$/, ''));
      const ind = Math.min(...lines.filter(l => l.trim()).map(l => l.match(/^ */)[0].length), 1e9);
      lines = lines.map(l => l.slice(Math.min(ind, l.length)));
      const txt = lines.join('\n').replace(/\n{3,}/g, '\n\n').replace(/^\n+|\n+$/g, '');
      e.clipboardData.setData('text/plain', txt); e.preventDefault();
    });
    // krew spływająca po rycinach
    if (!RM) loop(cv, 24, () => { if (mode === 'full') orn.tick(performance.now()); });
  }
}


FONTS().then(()=>{
  const c=$('demo'); if(!c) return;
  const x=c.getContext('2d',{willReadFrequently:true}); const W=320, COL=[196,18,29]; let H=200;
  const asm=`; KRZYK.COM — intro 256b
        org 100h
start:  mov al,13h
        int 10h          ; 320x200x256
        push 0a000h
        pop es
paleta: mov dx,3c8h
        xor ax,ax
        out dx,al
        inc dx
.p:     out dx,al        ; czerń → krew
        out dx,al
        out dx,al
        inc ax
        jnz .p
ogien:  mov cx,64000
.f:     mov al,[es:di+320]
        add al,[es:di+319]
        shr al,2
        stosb
        loop .f
        call sigen       ; ?
        in al,60h
        dec al
        jnz ogien
        ret
; greetz: wszystkim, którzy
; jeszcze piszą ręcznie
`.split('\n');

  /* komunikaty: wyłącznie IT */
  const MSGS=[
    'MASZYNOLOGIA [IT]',
    'PYTHON · PYTORCH · HABITAT',
    'DOCKER · LINUX · REST API · POSTGRESQL',
    'VISUAL ECHOES 2.0: GŁĘBIA Z ECHA',
    '36 ORIENTACJI CO 10° · NASYCENIE PRZY 9-12',
    'OPERATOR NOC · MSK TORMAN',
    'RELEASE GOTOWY DO URUCHOMIENIA'
  ];
  /* śmieci do dekodowania: CP437 z Krzyk DOS (¤ nie ma w foncie) */
  const JUNK=[...'░▒▓█▄▀■≡±÷·°▌▐╬╫╪┼╔╗╚╝═║╠╣╦╩┤├┬┴αßΓπΣσµτΦΘΩδ∞φ√≈§¶@#$%&*<>?/\\ABCDEFGHJKLMNPRSTUVWXYZ0123456789'];

  /* sigile: drawGlyph(makeGlyph()) wypalone do ostrych, 1-bitowych sprite'ów 13×13 (s=10) */
  const SIG=[];
  while(SIG.length<24){
    const g=makeGlyph(); if(g.st.length<2) continue;
    const sc=document.createElement('canvas'); sc.width=sc.height=13; const sx=sc.getContext('2d',{willReadFrequently:true});
    sx.strokeStyle='#fff'; sx.fillStyle='#fff'; sx.lineWidth=1; drawGlyph(g,sx,1.5,1.5,10);
    const id=sx.getImageData(0,0,13,13), dd=id.data; let on=0;
    for(let k=0;k<dd.length;k+=4){ const v=dd[k+3]>96; dd[k]=dd[k+1]=dd[k+2]=255; dd[k+3]=v?255:0; on+=v; }
    if(on<12) continue; sx.putImageData(id,0,0); SIG.push(sc);
  }

  const CW=8, GAP=13, SEP='·÷·';
  const hash=n=>{ n=Math.imul(n^0x5bd1e995,0x9E3779B1); n^=n>>>15; n=Math.imul(n,0x85ebca6b); n^=n>>>13; return (n>>>0); };
  const h01=n=>hash(n)/4294967296;

  /* taśma: komunikat, przerwa z separatorem, następny… */
  const cells=[], blocks=[];
  MSGS.forEach((m,mi)=>{
    const chars=[...m];
    blocks.push({mi, start:cells.length, len:chars.length});
    chars.forEach((ch,i)=>cells.push({ch, m:mi, i, ph:Math.floor(Math.random()*997)}));
    for(let g=0;g<GAP;g++){ const si=g-5; cells.push({ch: si>=0&&si<3 ? SEP[si] : ' ', m:-1}); }
  });
  const LT=cells.length*CW;
  const ss=v=>v<=0?0:v>=1?1:v*v*(3-2*v);

  /* tempo liczone w klatkach: stały, całkowity krok piksela na klatkę */
  const FPS = RM ? 12 : 25, FT = 1000/FPS;
  const SP  = 2;                                // px/klatkę scrollera (50 px/s; RM 24 px/s)
  const A0  = RM ? 0 : 10;                      // amplituda fali śmieci (px)
  const QF  = RM ? 5 : 2;                       // klatek na jedną zmianę znaku-śmiecia
  const FL  = RM ? 0 : 3*SP;                    // błysk zatrzaśnięcia: 3 klatki
  /* strefa dekodowania liczona od prawej krawędzi (px przebyte przez znak) */
  const DS=116, DE=200;                         // pełna fala do DS, wygaszanie w stronę DE
  const AF=1.5;                                 // poniżej tej amplitudy fala = 0 (bez 1-px załamań, które czytają się jak ogonki: A→Ą)
  const LA=40,  LB=172;                         // zakres zatrzaśnięć (rozrzucona kolejność), kończy się zanim linia się wyprostuje
  /* demo na całą stronę: szerokość logiczna 320, wysokość dopasowana do proporcji okna; pas ze scrollerem zostaje przy dolnej krawędzi, a nad nim biegnie dłuższy listing */
  let Y0=141, BT=120, BB=175, SY=180, LN=10;
  const layout=()=>{ H=Math.max(200,Math.round(W*(innerHeight||200)/(innerWidth||320))); c.width=W; c.height=H; const d=H-200; Y0=141+d; BT=120+d; BB=175+d; SY=180+d; LN=Math.ceil((BT-2)/16)+1; };
  layout(); let rt, lw=innerWidth, lh=innerHeight;
  // na telefonie pasek adresu chowa się i pokazuje podczas przewijania, co zmienia tylko innerHeight; przeliczanie płótna (czyści je i układa demo od nowa) przy każdej takiej zmianie
  // było widać jako dziwne ładowanie animacji przy szybkim przewijaniu, więc reagujemy na zmianę szerokości albo wyraźną zmianę wysokości (obrót, klawiatura)
  addEventListener('resize',()=>{ if(innerWidth===lw && Math.abs(innerHeight-lh)<lh*.22) return; clearTimeout(rt); rt=setTimeout(()=>{ lw=innerWidth; lh=innerHeight; layout(); },150); },{passive:true});
  const HOLD=Math.round(1300/FT)*SP;            // "KLUCZ OK" trzyma się ~1,3 s (w px drogi)

  /* każde przejście taśmy dekoduje w innej kolejności i z innymi sigilami */
  const lockD=(k,pass)=>LA+(LB-LA)*Math.pow(h01(k*7919+pass*104729+17),.62);
  const isSig=(k,pass)=>h01(k*3571+pass*7177+5)<.28;

  /* śmieci rysowane prosto na taśmie, potem gięte kolumna po kolumnie (klasyczny sine-scroller) */
  const SO=8, SH=40, ST=12;                     // margines X, wysokość taśmy, wiersz tekstu na taśmie
  const strip=document.createElement('canvas'); strip.width=W+2*SO; strip.height=SH;
  const sx=strip.getContext('2d');
  const amp=col=>{ const d=W-col, a=A0*(1-ss((d-DS)/(DE-DS))); return a<AF ? 0 : a; };   // obwiednia zależy tylko od X
  const AMP=new Float32Array(W); for(let i=0;i<W;i++) AMP[i]=amp(i);
  const DY=new Int8Array(W);                    // przesunięcie fali dla każdej kolumny (liczone co klatkę)

  let n=0;
  loop(c, FPS, ()=>{
    n++; const T=n*FT;
    x.fillStyle='#000'; x.fillRect(0,0,W,H);
    x.font='16px "Krzyk DOS"'; x.textBaseline='top';

    /* listing asm (jak w rev.03, przyciemniony do ~65% rastra), 1 px/klatkę */
    const ay=n%(asm.length*16);
    x.fillStyle='rgb(170,170,170)';
    for(let i=0;i<LN;i++){ const li=Math.floor(ay/16)+i; x.fillText(asm[li%asm.length],4,i*16-(ay%16)); }
    // rozpuszczanie listingu na górze i nad pasem
    let g=x.createLinearGradient(0,0,0,22); g.addColorStop(0,'rgba(0,0,0,1)'); g.addColorStop(1,'rgba(0,0,0,0)'); x.fillStyle=g; x.fillRect(0,0,W,22);
    g=x.createLinearGradient(0,BT-34,0,BT-2); g.addColorStop(0,'rgba(0,0,0,0)'); g.addColorStop(1,'rgba(0,0,0,1)'); x.fillStyle=g; x.fillRect(0,BT-34,W,32);
    x.fillStyle='#000'; x.fillRect(0,BT-2,W,H-BT+2);

    /* pasek copper: kropkowane linie rzednące ku górze, maszerujące; na dole jedna linia */
    const f=Math.floor(n/(RM?5:3));
    x.fillStyle='#fff';
    for(let k=f%2;k<W;k+=2) x.fillRect(k,BT,1,1);
    for(let k=(f>>1)%4;k<W;k+=4) x.fillRect(k,BT-3,1,1);
    for(let k=(f>>2)%8;k<W;k+=8) x.fillRect(k,BT-7,1,1);
    for(let k=(W+1-f%2)%2;k<W;k+=2) x.fillRect(k,BB,1,1);

    /* scroller: śmieci na fali → dekodowanie → prosta linia */
    const s=n*SP-8;
    sx.clearRect(0,0,strip.width,SH); sx.font='16px "Krzyk DOS"'; sx.textBaseline='top';
    const ph1=T/430, ph2=T/610;
    for(let col=0;col<W;col++){ const a=AMP[col]; DY[col]=a ? Math.round(a*(Math.sin(col/13+ph1)+.28*Math.sin(col/31-ph2))) : 0; }
    const flashes=[], sigs=[], solid=[]; let prevFlashK=-9;
    for(let k=0;k<cells.length;k++){
      const raw=s-k*CW; if(raw<0) continue; const d=raw%LT; if(d>W+CW) continue;
      const cl=cells[k], px=W-d+SO, pass=Math.floor(raw/LT);
      if(cl.m<0){ if(cl.ch!==' ') solid.push([cl.ch,px-SO,'rgb(175,175,175)']); continue; }
      const L=lockD(k,pass);
      if(d>=L){
        if(cl.ch===' ') continue;                 // spacja w komunikacie: po zatrzaśnięciu po prostu znika
        // błysk w odwróconym wideo tylko na pierwsze klatki po zatrzaśnięciu i nigdy dwa obok siebie
        if(d-L<FL && prevFlashK!==k-1){ flashes.push([cl.ch,px-SO]); prevFlashK=k; continue; }
        solid.push([cl.ch,px-SO,'#fff']);
      } else {
        const hn=hash(k*131+pass*31+Math.floor((n+cl.ph)/(QF+cl.ph%2)));
        if(isSig(k,pass) && (hn&1)===0) sigs.push([SIG[(hn>>>1)%SIG.length],px-SO]);   // sigil: sztywny, nie gięty
        else { sx.fillStyle=(hn&7)===0 ? 'rgb(150,150,150)' : 'rgb(222,222,222)'; sx.fillText(JUNK[(hn>>>3)%JUNK.length],px,ST); }
      }
    }
    // gięcie śmieci: każda kolumna przesunięta o falę (śmieci „topią się” na sinusie)
    if(!A0) x.drawImage(strip,SO,0,W,SH,0,Y0-ST,W,SH);
    else for(let col=0;col<W;col++) x.drawImage(strip,col+SO,0,1,SH,col,Y0-ST+DY[col],1,SH);
    // to, co już odkodowane, jest sztywne: litera jedzie na fali w całości, bez 1-px załamań (A nie udaje Ą),
    // i osiada razem z obwiednią, aż linia jest idealnie prosta. Sigile (drawGlyph/makeGlyph) też sztywne i ostre.
    const wy=px=>Y0+DY[clamp(px+4,0,W-1)];
    for(const [img,px] of sigs) x.drawImage(img,px-2,wy(px)+2);
    for(const [ch,px,col] of solid){ x.fillStyle=col; x.fillText(ch,px,wy(px)); }
    // błyski zatrzaśnięcia na wierzchu, w ramce glifu (wiersze 1–14), nigdy dwa obok siebie
    for(const [ch,px] of flashes){ const y=wy(px); x.fillStyle='#fff'; x.fillRect(px-1,y+1,CW,14); x.fillStyle='#000'; x.fillText(ch,px,y); }

    /* wskaźnik dekodowania: najstarszy nieodkodowany komunikat; po odkodowaniu krótkie "KLUCZ OK" */
    let st=null;
    for(const b of blocks){
      const raw=s-b.start*CW; if(raw<0) continue;
      const hd=raw%LT, pass=Math.floor(raw/LT);
      let done=0, locked=0;
      for(let i=0;i<b.len;i++){ const L=lockD(b.start+i,pass); done=Math.max(done,L+i*CW); if(hd-i*CW>=L) locked++; }
      if(hd>=done+HOLD) continue;
      if(!st || hd>st.hd) st={hd, p: hd>=done ? 1 : locked/b.len};
    }
    const blink=RM ? 1 : Math.floor(n/10)%2;
    const TX='rgb(150,150,150)';
    if(st && st.p<1){
      x.fillStyle=TX; x.fillText('DEKODOWANIE',4,SY);
      const NB=8, BX=4+12*CW, nf=st.p*NB;
      for(let i=0;i<NB;i++){ const bx=BX+i*CW;
        if(i<Math.floor(nf)){ x.fillStyle='rgb(205,205,205)'; x.fillRect(bx,SY+3,7,9); }          // ▓
        else if(i===Math.floor(nf) && !RM && n%4<2){ x.fillStyle='rgb(150,150,150)'; x.fillRect(bx,SY+3,7,9); }
        else { x.fillStyle='rgb(62,62,62)'; x.fillRect(bx,SY+3,7,9); } }                           // ░
      x.fillStyle=TX; x.fillText((String(Math.floor(st.p*100))+'%').padStart(4,' '),BX+NB*CW+4,SY);
      if(blink) x.fillRect(BX+NB*CW+4+4*CW+2,SY+2,6,10);
    } else if(st){
      x.fillStyle=TX; x.fillText('KLUCZ OK',4,SY);
    } else if(blink){
      x.fillStyle=TX; x.fillRect(4,SY+2,6,10);
    }

    oneBit(x,W,H,COL,{bias:0});
  });
});

}
