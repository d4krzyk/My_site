// Scenki między maskami na ekranie wyboru person: co trzecia emotka to krótka gra całej trójki. Układ przycisków się nie rusza, tylko rysunek.
// Każda scenka to czysta funkcja czasu (e, sekundy): wypełnia „pozy” masek (przesunięcie, obrót, światło, kawałki, rogi). Dzięki temu przerwanie jest proste:
// czas staje, a siła k całej scenki gaśnie w 0,3 s, więc maski bez przeskoku wracają do zwykłego ruchu (śledzenie kursora liczy się cały czas pod spodem).
// Położenia są w jednostkach maski (ok. połowa jej wysokości), liczone z prawdziwych miejsc masek na ekranie: rząd (komputer) albo słupek (telefon).
// Odgłosy (tylko przy włączonym dźwięku strony) są w scenkiglos.js.
import { cl, mix, ez, hs, anxParts } from '../../public/krzyk/anxtan/maska.js';
import { RM } from './core';
import { bay } from './nokia';
import { glosy } from './scenkiglos';

const S = Math.sin, C = Math.cos, PI = Math.PI, A = 0, N = 1, T = 2;                       // Anxtan, Nugis, Stoir (kolejność z KINDS)
const EXT = [[.95, 1.25], [1.15, 1.35], [.9, 1.3]];                                        // pół szerokości i wysokości maski (z rogami i kawałkami), do trzymania się kadru
const POZA = () => ({ w: 0, rx: 0, ry: 0, rz: 0, x: 0, y: 0, s: 1, sq: 0, zwis: 0, drzy: 0, cisza: 0, kaw: null, say: null, hot: 0, lum: 1, spot: 0, oczy: 0 });
// w: siła obrotu ze scenki (0 = maska patrzy po swojemu), x, y: przesunięcie, s: skala, sq: przysiad (Nugis), zwis: opadnięte rogi (Nugis), drzy: drżenie (Anxtan),
// cisza: wygaszenie własnego kołysania, kaw: przesunięcia kawałków (Anxtan), say: ruch jak przy mówieniu, hot: jasność jak po obudzeniu, lum: przygaszenie,
// spot: reflektor z zewnątrz, oczy: światło za otworami oczu

/* ---------- pomocnicze ---------- */
const K = (e, l) => { if (e <= l[0]) return l[1]; for (let i = 2; i < l.length; i += 2) if (e < l[i]) return mix(l[i - 1], l[i + 1], ez(l[i - 2], l[i], e)); return l[l.length - 1]; };   // tor: t0, v0, t1, v1…
const hop = (e, t, d, h) => (e > t && e < t + d ? h * S((e - t) / d * PI) : 0);             // podskok
let SZ = 1;                                                                                  // tempo chwili (scenka zwolniona, a szarpnięcia nie): ustawia tick
// ruch manekina: kolejne ustawienia, między nimi jedno szarpnięcie (0,08 s) i krótkie dobujanie; nigdy płynnie
function szarp(p, e, keys) {
  let a = POZA(), b = a, t0 = -9; for (const [t, q] of keys) { if (e < t) break; a = b; b = { ...b, ...q }; t0 = t; }
  const z = SZ, k = cl((e - t0) / (.08 * z)), s = (e - t0) / z - .08, q = s > 0 ? Math.exp(-s * 11) * S(s * 70) * .06 : 0;
  for (const n of ['w', 'rx', 'ry', 'rz', 'x', 'y', 's', 'hot']) p[n] = mix(a[n], b[n], k); p.ry += q; p.rz += q * .6;
}
// kąty spojrzenia z miejsca (x, y) w punkt (tx, ty)
const kier = (x, y, tx, ty) => ({ ry: cl(Math.atan((tx - x) / 1.5), -.86, .86), rx: cl(-Math.atan((ty - y) / 3.2), -.52, .52) });
const gdzie = (L, p, i) => [L.p[i][0] + p[i].x, L.p[i][1] + p[i].y];
const wzrok = (L, p, i, tx, ty, k = 1) => { const v = kier(...gdzie(L, p, i), tx, ty); p[i].ry = mix(p[i].ry, v.ry, k); p[i].rx = mix(p[i].rx, v.rx, k); };
const cen = Object.fromEntries(anxParts().map(q => [q.k, q.c]));
// kawałki dociśnięte do twarzy (strach): cofają zwykłe odsunięcie
const sciska = (a, k) => { a.kaw = { A: [-.04 * k, -.12 * k, -.05 * k, .14 * k, -.08 * k, 0], B: [-.09 * k, 0, 0, .06 * k, -.1 * k, 0], G: [.06 * k, .08 * k, 0, -.09 * k, .05 * k, 0] }; };

/* ---------- 1. „Bu!” ---------- */
const BU = 1.62;
function bu(e, L, p) {
  const a = p[A], n = p[N], sd = L.kol ? 1 : Math.sign(L.p[N][0] - L.p[A][0]) || 1, B = BU;
  // cel Nugis: tuż obok Anxtan (rząd: od swojej strony; słupek: z boku, bo tam jest miejsce)
  const ax = L.kol ? -.75 : 0, tx = L.p[A][0] + ax + sd * (L.kol ? 2.05 : 1.85) - L.p[N][0], ty = L.p[A][1] - (L.kol ? .25 : 0) - L.p[N][1];
  const W0 = [0, .32, .66, 1], st = Math.min(2, Math.floor(e / .45)), f = (e % .45) / .45, kr = e < 1.35 ? 1 : 0;
  const d = kr ? mix(W0[st], W0[st + 1], ez(.1, .75, f)) : K(e, [3.55, 1, 4.25, 0]);                                                            // trzy skradane kroki, potem powrót
  n.w = K(e, [0, 0, .25, 1, 4.1, 1, 4.6, 0]); n.hot = n.w * .8;
  n.x = tx * d + (L.kol ? S(d * PI) * .35 : 0); n.y = ty * d - .16 * K(e, [0, 0, .3, 1, B, 1, B + .05, 0]) + kr * .10 * S(cl(f / .75) * PI);    // słupek: łukiem przez bok
  n.sq = .10 * K(e, [0, 0, .3, 1, 1.3, 1, 1.42, 1.9, B, 1.9, B + .06, -1.2, B + .4, 0]);
  wzrok(L, p, N, L.p[A][0] + ax, L.p[A][1], K(e, [0, 0, .3, 1, 3.5, 1, 4.1, 0]));
  n.rz = -sd * .16 * K(e, [0, 0, .3, 1, 1.4, 1, 1.6, -1.2, B + .2, 1.8, 2.5, 0]) + kr * .08 * S(e / .45 * PI);
  const bum = K(e, [B, 0, B + .12, 1, B + .35, 1, B + .75, 0]); n.y += .55 * hop(e, B, .55, 1); n.x -= sd * .22 * bum; n.s = 1 + .20 * bum; n.rx += .12 * bum;
  const sm = K(e, [2.25, 0, 2.5, 1, 3.7, 1, 4.1, 0]); n.rz += .26 * sm * S(e * 17); n.y += .16 * sm * Math.abs(S(e * 17 + .6)); n.rx -= .18 * sm; n.sq += .05 * sm * S(e * 34); n.y += hop(e, 3.6, .3, .2) + hop(e, 3.95, .3, .16);   // śmiech: kiwanie i podrygi
  // Anxtan: patrzy w drugą stronę, nic nie wie; potem odskok i rozsypka, kawałki wracają po kolei
  a.w = K(e, [0, 0, .35, 1, 4.9, 1, 5.5, 0]); a.hot = .8 * a.w; a.x = ax * K(e, [0, 0, .9, 1, 4.4, 1, 5.1, 0]);
  const X = B + .1, od = K(e, [X, 0, X + .14, 1, 2.9, .75, 4.2, .35, 5.1, 0]), pan = K(e, [X, 0, X + .1, 1, 3.6, .7, 4.8, .25, 5.4, 0]), nie = K(e, [0, 0, .4, 1, X, 1, X + .1, 0]);
  a.ry = -sd * .62 * nie; a.rx = -.12 * nie; wzrok(L, p, A, ...gdzie(L, p, N), K(e, [X, 0, X + .12, .8, 4, .8, 5, 0]));
  a.x -= sd * .55 * od; a.y = .38 * hop(e, X, .5, 1) - .10 * od; a.rz = sd * .22 * od; a.drzy = .02 + .11 * pan;
  const wr = { A: 3.35, B: 2.85, G: 3.85 }, r0 = { A: 1.45, B: .15, G: 3.7 }; a.kaw = {};
  for (const k of ['A', 'B', 'G']) { const w = ez(X, X + .2, e) * (1 - ez(wr[k], wr[k] + .16, e)), q = r0[k] + (e - X) * 2.6, c = cen[k];              // kawałki krążą szeroko wokół twarzy
    a.kaw[k] = [(C(q) * 1.35 - c[0]) * w, (S(q) * 1.05 + .1 - c[1]) * w, (.5 - c[2]) * w, (e - X) * 5 * w, (e - X) * 3 * w, 0]; a.y += hop(e, wr[k] + .12, .16, .07); a.rz += (k === 'G' ? -1 : 1) * hop(e, wr[k] + .1, .2, .10); }
  // Stoir: dopiero teraz się odwraca; patrzy z góry i kręci głową
  const v = kier(...L.p[T], (L.p[A][0] + L.p[N][0]) / 2, (L.p[A][1] + L.p[N][1]) / 2), g = L.kol ? -.36 : -.24, z = L.kol ? -.34 : v.ry;
  szarp(p[T], e, [[3.95, { w: 1, ry: z, hot: 1 }], [4.3, { rx: g, y: .16, rz: -.05 }], [4.72, { ry: z + .26, rz: .06 }], [5.0, { ry: z - .20, rz: -.08 }], [5.28, { ry: z + .22, rz: .05 }], [5.56, { ry: z, rz: 0 }], [6.3, POZA()]]);
  return { gora: e < 3.6 ? A : null };
}

/* ---------- 2. „Karcące spojrzenie” ---------- */
function karc(e, L, p) {
  const a = p[A], n = p[N], o = L.p[T], R = 2.05, dx = o[0] - L.p[N][0], dy = o[1] - L.p[N][1], l = Math.hypot(dx, dy) || 1;
  // Nugis: coraz mocniejsze wiercenie, potem nagłe znieruchomienie
  const g = K(e, [.1, 0, 1.0, .5, 1.95, 1]), ff = Math.min(e, R + .05), ph = 7 * ff + 2.6 * ff * ff, stop = K(e, [R + .05, 0, R + .1, 1]), smut = K(e, [2.45, 0, 3.1, 1, 4.15, 1, 4.5, 0]), kon = (1 - smut) * K(e, [4.2, 1, 4.5, 0]);
  n.w = K(e, [0, 0, .3, 1, 5.1, 1, 5.5, 0]); n.hot = n.w; n.rz = .42 * g * S(ph) * kon; n.ry = .45 * g * S(ph * .5) * (1 - stop); n.x = .22 * g * S(ph * .5) * kon;
  n.y = .34 * g * Math.abs(S(ph)) * (1 - ez(R + .05, R + .3, e)) - .22 * smut; n.sq = .07 * g * S(ph * 2) * (1 - stop) + .06 * smut; n.s = 1 - .07 * smut; n.zwis = smut;
  wzrok(L, p, N, ...o, K(e, [R + .05, 0, R + .15, 1, 4.2, 1, 4.45, .6, 4.7, .4, 5.1, 0])); n.rx += .20 * smut;
  n.y += hop(e, 4.62, .34, .36); n.sq += .10 * (hop(e, 4.5, .12, 1) + hop(e, 4.96, .16, 1)); n.rz += hop(e, 4.62, .34, .16);                       // jeszcze jeden mały podskok
  // Stoir: jedno szarpnięcie, spojrzenie z góry, przysuwa się; reflektor pada na Nugis
  const v = kier(...o, ...L.p[N]), ry = L.kol ? -.30 : v.ry, rx = L.kol ? -.50 : -.20;
  szarp(p[T], e, [[R, { w: 1, ry, rx, y: .12, hot: 1 }], [2.85, { x: -dx / l * .32, y: .22 - (L.kol ? dy / l * .5 : 0), s: L.kol ? 1.22 : 1.14, rx: rx - .05 }], [4.0, { x: 0, y: 0, s: 1, ry: L.kol ? .55 : -v.ry * .6, rx: .05 }], [5.35, POZA()]]);
  const sp = e < R + .12 ? 0 : e < R + .2 ? .5 : e < 3.98 ? 1 : e < 4.06 ? .4 : 0;                                                                  // światło zapala się i gaśnie skokiem
  n.spot = sp; a.lum = 1 - .35 * sp; p[T].lum = 1 - .15 * sp;
  // Anxtan: zerka na Nugis, a potem boi się Stoira
  const st = K(e, [R + .15, 0, R + .4, 1, 4.1, 1, 5.0, 0]), bx = L.p[A][0] - o[0], by = L.p[A][1] - o[1], bl = Math.hypot(bx, by) || 1;
  a.w = K(e, [.4, 0, .9, 1, 4.9, 1, 5.4, 0]); a.hot = a.w * .9; wzrok(L, p, A, ...L.p[N], K(e, [.4, 0, .9, 1, R + .2, 1, R + .35, 0])); wzrok(L, p, A, ...o, st);
  a.x = bx / bl * .55 * st - (L.kol ? .5 * st : 0); a.y = by / bl * .3 * st - (L.kol ? 0 : .15 * st); a.s = 1 - .16 * st; a.drzy = .012 + .075 * st; a.rz = (L.kol ? .16 : -.14 * Math.sign(dx)) * st; sciska(a, st);
  const from = L.kol ? [L.hw * .98, L.p[N][1] + 2.3] : [mix(L.p[N][0], o[0], .55), L.hh * .99];
  return { snop: sp ? { k: sp, from, to: [L.p[N][0] + n.x, L.p[N][1] - .1], r: 1.45 } : null };
}

/* ---------- 3. „Zgubiony kawałek” ---------- */
function kawalek(e, L, p) {
  const a = p[A], n = p[N], [pa, pn, ps] = L.p, k = L.kol, sd = k ? 1 : Math.sign(pn[0] - pa[0]) || 1;
  const H0 = [pa[0] + .3, pa[1] + .85], H1 = [pa[0] + (k ? .95 : .7 * sd), pa[1] + (k ? .75 : 1.35)];                                                // z czoła
  const R1 = [pn[0] + (k ? .75 : -.55 * sd), pn[1] + (k ? 1.5 : 1.45)];                                                                          // nad rogiem Nugis
  const F = k ? [ps[0] + 1.5, ps[1] + 1.15] : [mix(pn[0], ps[0], .52), ps[1] + 1.25];                                                              // tu zatrzymuje go Stoir
  const hit = 1.95, stop = 2.75, back = 3.95, lap = 4.5, q = (u, v, w) => [mix(u[0], v[0], w), mix(u[1], v[1], w)], drg = i => (hs(Math.floor(e * 24), i) - .5) * .05;
  let P;
  if (e < 1.1) P = q(H0, H1, ez(.5, 1.1, e));
  else if (e < hit) { const w = (e - 1.1) / (hit - 1.1); P = q(H1, R1, w); P[k ? 0 : 1] += (k ? .35 : .45) * S(w * PI); }
  else if (e < stop) { const w = 1 - Math.pow(1 - (e - hit) / (stop - hit), 1.4); P = q(R1, F, w); P[1] += (k ? .5 : .75) * S(w * PI); if (k) P[0] += .9 * S(w * PI); }
  else if (e < back) P = [F[0] + drg(1), F[1] + drg(2)];
  else { const w = cl((e - back) / (lap - back)); P = q(F, H0, w); P[k ? 0 : 1] += (k ? 1 : .35) * S(w * PI); }
  P[0] = cl(P[0], .5 - L.hw, L.hw - .5); P[1] = cl(P[1], .5 - L.hh, L.hh - .5);
  const r1 = 2.4 * (hit - .5), r2 = 4 * PI + .5, w3 = cl((e - back) / (lap - back)), rz = e < hit ? 2.4 * (e - .5) : e < stop ? mix(r1, r2, (e - hit) / (stop - hit)) : mix(r2, 6 * PI, w3);
  const ry = e < hit ? .5 * S((e - .5) * 3) : e < stop ? mix(.5 * S((hit - .5) * 3), 2 * PI + .3, (e - hit) / (stop - hit)) : mix(2 * PI + .3, 4 * PI, w3);   // w powietrzu przed Stoirem widać go licem do widza
  const odlot = e > .5 && e < lap ? { w: K(e, [.5, 0, .75, 1, lap - .06, 1, lap, 0]), p: P, r: [0, ry, rz], s: K(e, [.5, 1, 1.1, 1.7, back, 1.7, lap, 1]) } : null;
  // Anxtan: drży, kawałek odpada, sięga za nim wzrokiem i całą sobą, a potem wciska go na miejsce
  a.w = K(e, [0, 0, .3, 1, 5.3, 1, 5.8, 0]); a.hot = a.w; const zg = K(e, [.75, 0, .95, 1, lap, 1, lap + .2, 0]); wzrok(L, p, A, ...P, zg); a.rx *= 1 - .3 * zg;
  a.x = sd * (k ? .2 : .45) * K(e, [.8, 0, 1.3, 1, 1.9, .6, back, .5, lap, .3, 5.2, 0]); a.y = .12 * Math.abs(S(e * 9)) * zg; a.drzy = .02 + .05 * zg + .05 * K(e, [lap, 0, lap + .1, 1, 5.5, 0]);
  const ud = hop(e, lap - .04, .28, 1), sc = K(e, [lap, 0, lap + .1, 1, 5.2, .8, 5.7, 0]); a.y -= .22 * ud; a.rz = -.16 * sd * ud; a.rx += .22 * ud; sciska(a, sc); a.s = 1 - .08 * sc; a.ry += .5 * sc * K(e, [4.75, 0, 4.85, -1, 5.05, -1, 5.15, 1, 5.35, 1, 5.5, 0]);   // rozgląda się, czy ktoś widział
  // Nugis: przysiad i główka rogiem, potem gapi się na kawałek
  n.w = K(e, [.7, 0, 1.1, 1, 5.0, 1, 5.5, 0]); n.hot = n.w * .9; wzrok(L, p, N, ...P, K(e, [.8, 0, 1.2, .8, lap, .8, 5, 0])); n.rx = Math.max(n.rx, -.4);
  n.sq = .15 * K(e, [1.45, 0, 1.72, 1, 1.82, 1, hit, -.6, 2.3, 0]); n.y = -.16 * K(e, [1.45, 0, 1.72, 1, 1.82, 1, hit, 0]) + hop(e, hit - .13, .42, .42); n.rz = (k ? -1 : 1) * sd * .42 * K(e, [1.4, 0, 1.75, .6, hit, -1, 2.4, 0]);
  n.y += hop(e, 2.55, .26, .16) - .2 * K(e, [back, 0, back + .15, 1, 4.3, 1, 4.7, 0]);                                                              // uchyla się, gdy kawałek wraca
  // Stoir: samym spojrzeniem
  const v = kier(...ps, ...F), va = kier(...ps, ...pa); if (k) { v.ry = .62; v.rx = -.26; va.ry = -.35; va.rx = -.5; }
  szarp(p[T], e, [[stop - .06, { w: 1, ry: v.ry, rx: v.rx - .1, hot: 1 }], [3.3, { rx: v.rx - .16, y: .12, s: 1.08 }], [back - .16, { ry: v.ry * .2, rx: .14 }], [back, { ry: va.ry, rx: va.rx - .08, rz: k ? 0 : .12, y: .2 }], [4.75, { y: 0, s: 1, rz: 0, ry: 0, rx: -.1 }], [5.5, POZA()]]);
  return { odlot };
}

/* ---------- 4. „Szept” ---------- */
function szept(e, L, p) {
  const a = p[A], n = p[N], [pa, pn, ps] = L.p, k = L.kol, sd = k ? 1 : Math.sign(pn[0] - pa[0]) || 1, zl = 3.65;                                    // zl: przyłapane
  // miejsce spotkania: w połowie drogi, głowa przy głowie (w słupku ukosem obok siebie)
  const mx = (pa[0] + pn[0]) / 2, my = (pa[1] + pn[1]) / 2, ca = k ? [mx - .85, my + .55] : [mx - sd * .92, my], cn = k ? [mx + .95, my - .35] : [mx + sd * .95, my - .05];
  const raz = K(e, [.05, 0, .85, 1, zl, 1, zl + .16, 0]);
  a.x = (ca[0] - pa[0]) * raz; a.y = (ca[1] - pa[1]) * raz; n.x = (cn[0] - pn[0]) * raz; n.y = (cn[1] - pn[1]) * raz;
  const zerk = Math.max(K(e, [1.45, 0, 1.55, 1, 1.95, 1, 2.05, 0]), K(e, [2.65, 0, 2.75, 1, 3.05, 1, 3.15, 0])), ob = K(e, [.1, 0, .6, 1, zl, 1, zl + .08, 0]);   // zerkanie na widza
  a.w = n.w = K(e, [0, 0, .3, 1, 5.5, 1, 5.95, 0]); a.hot = n.hot = a.w * .75;
  a.ry = sd * .80 * ob * (1 - zerk * .95); n.ry = -sd * .80 * ob * (1 - zerk * .95); a.rz = -sd * .20 * ob; n.rz = sd * .24 * ob; a.rx = .10 * ob; n.rx = .08 * ob;
  if (e > .8 && e < zl && zerk < .3) { const m = Math.floor(e / .55) % 2, q = (e * 7) % 1, mo = m ? a : n; mo.say = { k: q }; mo.y += .05 * S(q * PI); (m ? n : a).rx += .10 * Math.abs(S(e * 8)); }   // mówią na zmianę, druga kiwa głową
  // przyłapane: gwałtownie prosto, każda patrzy gdzie indziej
  const uda = K(e, [zl, 0, zl + .12, 1, 5.4, 1, 5.9, 0]); a.y += hop(e, zl, .24, .28); n.y += hop(e, zl + .04, .26, .34); n.sq = hop(e, zl + .3, .2, .10);
  a.ry += -sd * .55 * uda * K(e, [4.5, 1, 4.6, .2, 4.9, .2, 5.0, 1]); a.rx += -.14 * uda; a.drzy = .012 + .02 * ob + .055 * uda; sciska(a, uda); n.ry += sd * .60 * uda; n.rx += -.30 * uda; n.rz += .10 * uda * S(e * 5); n.y += .04 * uda * S(e * 10);
  // Stoir: trzema szarpnięciami wychodzi do przodu, patrzy na widza, wskazuje głową na tamtą dwójkę i znów patrzy na widza
  const v = kier(...ps, mx, my), dx = k ? 0 : .10, dy = k ? .45 : -.10, ry = k ? -.50 : v.ry, rx = k ? -.52 : .04, rz = k ? -.22 : -Math.sign(v.ry) * .20;
  szarp(p[T], e, [[1.9, { w: 1, hot: 1, s: 1.16, x: dx * .4, y: dy * .4 }], [2.25, { s: 1.34, x: dx * .8, y: dy * .8, rz: -.04 }], [2.6, { s: 1.5, x: dx, y: dy, rz: 0, rx: .04 }],
    [3.3, { ry: ry * -.25, rx: k ? .12 : 0, rz: 0 }], [3.44, { ry, rx, rz, x: dx + (k ? 0 : Math.sign(v.ry) * .10) }], [4.3, { ry: 0, rx: 0, rz: 0, x: dx }], [4.72, { rx: .20 }], [4.9, { rx: -.04 }], [5.45, { s: 1.2, x: dx * .4, y: dy * .4 }], [5.75, POZA()]]);
  return { gora: T };
}

/* ---------- 5. „Lustro” ---------- */
function lustro(e, L, p) {
  const a = p[A], n = p[N], [, pn, ps] = L.p, k = L.kol, LAG = .30, wid = 3.75;
  const ruch = [[.25, { ry: -.55 }], [.95, { ry: .55 }], [1.6, { ry: 0, rz: .34 }], [2.2, { rz: -.34 }], [2.8, { rz: 0, rx: -.34, y: .3 }], [3.3, { rx: .30, y: -.1 }]];
  const v = kier(...ps, ...pn), ry = k ? -.26 : v.ry, rx = k ? -.40 : -.14;
  szarp(p[T], e, [...ruch.map(([t, q], i) => [t, i ? q : { w: 1, hot: 1, ...q }]), [wid, { ry, rx, rz: 0, y: .12 }], [4.6, { s: 1.12, rx: rx - .06, y: .2 }], [5.9, POZA()]]);
  // Nugis: to samo z opóźnieniem i przesadą; ostatni ruch też powtarza, dopiero potem widzi, że Stoir na nią patrzy
  szarp(n, e, [...ruch.map(([t, q], i) => [t + LAG, { ...Object.fromEntries(Object.entries(q).map(([m, u]) => [m, u * 1.25])), ...(i ? {} : { w: 1, hot: 1 }) }]), [wid + LAG, { ry: k ? -.4 : -.75, rx: -.16, rz: 0, y: .15 }]]);
  const zob = K(e, [4.45, 0, 4.62, 1]), wst = K(e, [4.75, 0, 5.2, 1, 5.7, 1, 6.0, 0]); wzrok(L, p, N, ...ps, zob); n.y = n.y * (1 - zob) - .16 * wst; n.rx += .14 * wst; n.zwis = .9 * wst; n.s = 1 - .06 * wst; n.w *= K(e, [5.75, 1, 6.1, 0]); n.hot = n.w;
  // Anxtan: patrzy to na jedno, to na drugie, kawałki powoli się obracają; w końcu się kuli
  let c = 0; a.w = K(e, [.3, 0, .6, 1, 5.6, 1, 6.1, 0]); a.hot = a.w;
  [[.5, T], [1.05, N], [1.75, T], [2.4, N], [3.0, T], [3.55, N], [4.0, T], [4.7, N], [5.2, T]].forEach(([t, j]) => { const w = ez(t, t + .16, e); if (!w) return; const g = kier(...L.p[A], ...L.p[j]);
    a.ry = mix(a.ry, k ? (j === T ? -.34 : .38) : j === T ? .8 : g.ry * .45, w); a.rx = mix(a.rx, k ? (j === T ? .5 : .24) : 0, w); c = mix(c, j === T ? 1 : -1, w); });
  const nie = K(e, [.6, 0, 3.4, 1, 5.3, 1, 6.0, 0]), kul = K(e, [3.2, 0, 4.4, 1, 5.4, 1, 6.0, 0]), ob = K(e, [.5, 0, 5.9, 1]) * 2 * PI;
  a.rz = .20 * c * nie * (1 - .5 * kul); a.x = (k ? -.2 : Math.sign(L.p[A][0] - pn[0]) * .4) * kul; a.y = -.16 * kul; a.s = 1 - .17 * kul; a.drzy = .012 + .055 * nie;
  a.kaw = { A: [.05 * nie, .20 * nie, .1 * nie, ob, 0, 0], B: [.22 * nie, .05 * nie, .05 * nie, -ob, 0, 0], G: [-.2 * nie, -.12 * nie, .1 * nie, ob, 0, 0] };
}

/* ---------- 6. „Wpatrzone”: powoli podchodzą na wprost, w oczach zapala się cyjan, z bliska nieruchomieją i gapią się, dopóki ktoś się nie ruszy ---------- */
const DOJ = 9;                                                                              // tyle trwa podchodzenie, s
const STOI = DOJ + .5;                                                                       // od tej chwili nic się nie zmienia: masek nie rysujemy od nowa
function wpatrzone(e, L, p) {
  const d = K(e, [.3, 0, DOJ, 1]), s = L.kol ? Math.min(2 * L.hh / 3 / 2.42, L.hw * .94 / 1.12) : Math.min(2 * L.hw / 3 / 2.12, L.hh * .94 / 1.3), kr = L.kol ? Math.min(2 * L.hh / 3, 2.5 * s) : Math.min(2 * L.hw / 3, 2.2 * s);
  p.forEach((q, j) => { const cel = L.kol ? [0, (1 - j) * kr] : [(j - 1) * kr, 0];
    q.w = K(e, [0, 0, 1.6, 1]); q.cisza = K(e, [3, 0, DOJ - .8, 1]); q.x = (cel[0] - L.p[j][0]) * d; q.y = (cel[1] - L.p[j][1]) * d; q.s = 1 + (Math.max(1, s) - 1) * d; q.drzy = 0; q.lum = 1 - .30 * d;
    q.oczy = Math.floor(5 * cl((e - 2.6 - j * .45) / 5)) / 5; });                             // skokowe jasności, każda maska chwilę po poprzedniej
  return { mrok: Math.floor(6 * d) / 6 };
}

// dur, czasy w scenkach i odgłosy są w czasie scenki; tempo: jego prędkość (t0, v0, t1, v1…), przez co pozy i spojrzenia trwają dłużej na żywo (Karcące ok. 9,5 s, Szept 11 s, Lustro 11 s)
export const SCENKI = [
  { nazwa: 'Bu!', dur: 6.4, waga: 3, graj: bu, tempo: [3.6, 1, 4, .7] },
  { nazwa: 'Karcące spojrzenie', dur: 5.6, waga: 3, graj: karc, tempo: [0, .75, 2.1, .75, 2.4, .4, 3.8, .4, 4.1, .65] },
  { nazwa: 'Zgubiony kawałek', dur: 5.9, waga: 3, graj: kawalek, tempo: [0, .8] },
  { nazwa: 'Szept', dur: 6, waga: 1, graj: szept, tempo: [0, .6, .8, .6, 1, .45, 3.3, .5, 3.6, .7, 4, .5, 5.2, .55, 5.5, .65] },
  { nazwa: 'Lustro', dur: 6.2, waga: 1, graj: lustro, tempo: [0, .58, 3.7, .58, 4, .48, 5.2, .48, 5.6, .65] },
  { nazwa: 'Wpatrzone', dur: Infinity, waga: .4, graj: wpatrzone, cisza: 20, stoi: STOI, powrot: .65 },   // cisza: tyle sekund bezruchu gościa potrzeba, żeby mogła się zacząć
];

/* ---------- rysunek 2D w pikselach sceny: snop reflektora za maską, przygaszenie tła i poświata oczu (wszystko progiem Bayera) ---------- */
let sc = null;
function lata(x, W, H, x0, y0, x1, y1, f, op) {                                               // f(x, y, out) zwraca krycie 0..255, barwę wpisuje do out
  x0 = Math.max(0, Math.floor(x0)); y0 = Math.max(0, Math.floor(y0)); x1 = Math.min(W, Math.ceil(x1)); y1 = Math.min(H, Math.ceil(y1)); if (x1 <= x0 || y1 <= y0) return;
  sc = sc || document.createElement('canvas'); if (sc.width !== W || sc.height !== H) { sc.width = W; sc.height = H; }
  const g = sc.getContext('2d'), w = x1 - x0, h = y1 - y0, im = g.createImageData(w, h), D = im.data, c = [0, 0, 0];
  for (let y = y0, o = 0; y < y1; y++) for (let q = x0; q < x1; q++, o += 4) { const v = f(q, y, c); if (v) { D[o] = c[0]; D[o + 1] = c[1]; D[o + 2] = c[2]; D[o + 3] = v; } }
  g.putImageData(im, x0, y0); x.save(); x.globalCompositeOperation = op; x.drawImage(sc, x0, y0, w, h, x0, y0, w, h); x.restore();
}
function rysSnop(x, W, H, k, a, b, r) {
  const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l;
  lata(x, W, H, Math.min(a[0], b[0] - r), Math.min(a[1], b[1] - r), Math.max(a[0], b[0] + r), Math.max(a[1], b[1] + r), (c, y, o) => { const px = c - a[0], py = y - a[1], q = (px * ux + py * uy) / l, n = Math.abs(px * uy - py * ux), hw = r * mix(.12, 1, cl(q));
    let v = q < 0 || q > 1 ? 0 : .42 * cl((1 - n / hw) * 2.2); const d = Math.hypot(c - b[0], y - b[1]) / r; if (d < 1) v = Math.max(v, .62 * cl((1 - d) * 3));
    o[0] = 236; o[1] = 226; o[2] = 238; return v * k > bay(c, y) ? 120 : 0; }, 'source-over');
}
const CYJ = [[0, 60, 72], [10, 130, 150], [63, 224, 240], [190, 250, 255]];
export function rysBlask(x, W, H, cx, cy, r, k) {
  if (k <= 0) return; lata(x, W, H, cx - r, cy - r, cx + r, cy + r, (c, y, o) => { const d = Math.hypot(c + .5 - cx, (y + .5 - cy) * 1.15) / r; if (d >= 1) return 0;
    const v = Math.min(3.99, (Math.exp(-d * d * 7) * 2.6 * (1 - d) + Math.exp(-d * d * 60) * 2) * k + bay(c, y) - 1), n = Math.floor(v); if (n < 0) return 0; const q = CYJ[n]; o[0] = q[0]; o[1] = q[1]; o[2] = q[2]; return n ? 200 : 130; }, 'lighter');
}

/* ---------- prowadzenie scenek ----------
   start(i): od razu wskazana, losuj(bezruch): z wagami, nigdy dwa razy ta sama; stop(): przerwanie. tick(dt, L) zwraca pozy masek (już z siłą k) i dodatki albo null.
   L = { p: [[x, y]…] środki masek, hw, hh: pół kadru (jednostki maski, y w górę), kol: słupek } */
export function scenki() {
  let i = -1, e = 0, k = 0, last = -1, off = false; const G = glosy();
  const api = {
    get gra() { return i >= 0; }, get id() { return i; }, get przerwana() { return off; },
    get stoi() { return i >= 0 && !off && e > (SCENKI[i].stoi || Infinity); },                  // nic się już nie rusza: nie ma czego rysować
    stan: () => ({ i, e, k, off, nazwa: i < 0 ? null : SCENKI[i].nazwa }),
    start(n) { if (RM || !SCENKI[n]) return false; G.ucisz(); i = last = n; e = 0; k = 1; off = false; return true; },
    losuj(bezruch) { const l = SCENKI.map((s, n) => (n === last || bezruch < (s.cisza || 0) ? 0 : s.waga)); let r = Math.random() * l.reduce((a, b) => a + b, 0), n = 0; while ((r -= l[n]) >= 0 && n < l.length - 1) n++; return api.start(n); },
    stop() { if (i >= 0 && !off) { off = true; G.ucisz(); } },
    ucisz: () => G.ucisz(),
    koniec() { G.koniec(); },
    tick(dt, L) {
      if (i < 0) return null; const s = SCENKI[i], e0 = e;
      if (off) { k -= dt / (s.powrot || .3); if (k <= 0) { i = -1; return null; } } else { SZ = s.tempo ? K(e, s.tempo) : 1; e += dt * SZ; if (e >= s.dur) { i = -1; return null; } G.graj(i, e0, e); }
      const p = [POZA(), POZA(), POZA()], x = s.graj(e, L, p) || {}, q = s.powrot ? k * k : k * k * (3 - 2 * k);                                     // spłoszony powrót rusza od razu z pełną prędkością
      p.forEach((a, j) => { [L.hw, L.hh].forEach((h, c) => { const m = L.p[j][c], lim = Math.max(Math.abs(m), h - EXT[j][c] * a.s * (s.powrot ? .9 : 1)), n = c ? 'y' : 'x'; a[n] = cl(m + a[n], -lim, lim) - m; });     // nikt nie wyjeżdża poza kadr
        ['w', 'x', 'y', 'sq', 'zwis', 'drzy', 'cisza', 'hot', 'spot'].forEach(n => { a[n] *= q; }); a.s = 1 + (a.s - 1) * q; a.lum = 1 + (a.lum - 1) * q; if (off) { a.say = null; a.oczy = k > .55 ? Math.floor(a.oczy * 5 * (k - .5) * 2) / 5 : 0; }
        if (a.kaw) for (const n in a.kaw) a.kaw[n] = a.kaw[n].map(v => v * q); });
      const { odlot, snop, mrok, gora } = x;
      return { p, gora, odlot: odlot && { ...odlot, w: odlot.w * q, s: 1 + (odlot.s - 1) * q },
        // pod maskami: przygaszone tło albo snop światła; u: punkt w jednostkach masek → piksel sceny
        tlo: snop || mrok ? (g, W, H, u) => { if (mrok) { g.save(); g.fillStyle = `rgba(2,3,8,${(.55 * mrok * q).toFixed(3)})`; g.fillRect(0, 0, W, H); g.restore(); }
          if (snop) rysSnop(g, W, H, snop.k * q, u(snop.from), u(snop.to), Math.abs(u([snop.r, 0])[0] - u([0, 0])[0])); } : null };
    },
  };
  return api;
}
