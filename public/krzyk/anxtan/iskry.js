// Iskry po kliknięciu: kilka kwadratowych pikseli odskakuje od miejsca kliku, żeby było wiadomo, że klik dotarł (ulica i komora).
// Osobne płótno nad sceną, w tej samej siatce pikseli co scena. kind: 'hit' (coś działa), 'metal' (pokrywa włazu), 'miss' (nic tu nie ma).
// Przy ograniczeniu animacji: jeden nieruchomy krzyżyk przez 0,25 s.
window.Iskry = (after, dims) => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const c = document.createElement('canvas'), x = c.getContext('2d'); c.setAttribute('aria-hidden', 'true');
  c.style.cssText = 'position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);image-rendering:pixelated;pointer-events:none'; after.after(c);
  const KIND = { hit: { n: 18, v: 74, c: ['#ffffff', '#9ff6ff', '#3ff0ff', '#0e7c8a'], ring: 9 }, metal: { n: 14, v: 66, c: ['#fff4d8', '#ffc46a', '#d9782a', '#6b3414'], ring: 6 }, miss: { n: 7, v: 34, c: ['#aeb6ba', '#7d868b', '#4b5257', '#2c3134'], ring: 0 } };
  let P = [], rings = [], raf = 0, last = 0;
  const step = now => { const dt = (now - last) / 1000; if (dt < 1 / 26) { raf = requestAnimationFrame(step); return; } last = now; const d = Math.min(dt, .1);   // 25 kl./s jak scena
    x.clearRect(0, 0, c.width, c.height);
    rings = rings.filter(q => (q.t += d) < (RM ? .25 : .32)); rings.forEach(q => { const u = q.t / .32, r = RM ? 4 : Math.round(2 + (q.r - 2) * u); x.fillStyle = q.c[RM ? 1 : Math.min(3, 1 + Math.floor(u * 3))];   // romb z czterech kresek
      const L = RM ? 3 : 2; for (let k = 0; k < L; k++) { x.fillRect(q.x + r + k, q.y, 1, 1); x.fillRect(q.x - r - k, q.y, 1, 1); x.fillRect(q.x, q.y + r + k, 1, 1); x.fillRect(q.x, q.y - r - k, 1, 1); } });
    P = P.filter(p => (p.t += d) < p.l); P.forEach(p => { p.vy += 150 * d; p.x += p.vx * d; p.y += p.vy * d; const u = p.t / p.l; x.fillStyle = p.c[Math.min(3, Math.floor(u * 4))]; const s = u < .35 ? 2 + p.s : u < .75 ? 1 + p.s : 1; x.fillRect(Math.round(p.x), Math.round(p.y), s, s); });
    if (P.length || rings.length) raf = requestAnimationFrame(step); else raf = 0; };
  return { hit(px, py, kind = 'hit') { const K = KIND[kind], { W, H, PX } = dims();
      if (c.width !== W || c.height !== H) { c.width = W; c.height = H; } c.style.width = W * PX + 'px'; c.style.height = H * PX + 'px';
      const X = Math.round(px), Y = Math.round(py); if (K.ring || RM) rings.push({ x: X, y: Y, t: 0, r: K.ring, c: K.c });
      if (!RM) for (let i = 0; i < K.n; i++) { const a = Math.random() * Math.PI * 2, v = K.v * (.35 + .65 * Math.random()); P.push({ x: X, y: Y, vx: Math.cos(a) * v, vy: Math.sin(a) * v * .8 - K.v * .35, t: 0, l: .4 + Math.random() * .4, s: Math.random() < .4 ? 1 : 0, c: K.c }); }
      this.n = (this.n || 0) + 1; if (!raf) { last = performance.now() - 40; raf = requestAnimationFrame(step); } },
    remove() { cancelAnimationFrame(raf); c.remove(); } };
};
