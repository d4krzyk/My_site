// Iskry po kliknięciu na ekranie wyboru person: ten sam efekt co na ulicy i w komorze Anxtan (public/krzyk/anxtan/iskry.js).
// Cyjanowe: coś się dzieje (maska z gotową lokacją albo dotyk, który budzi maskę), szare: nic tu jeszcze nie ma.
import '../../public/krzyk/anxtan/iskry.js';

export function initKlikniecia(host, cv) {
  const px = () => innerWidth <= 700 ? 3 : 4;   // piksel jak w scenie z maskami (PXM w psx.js)
  const isk = window.Iskry(cv, () => ({ W: Math.ceil(host.clientWidth / px()), H: Math.ceil(host.clientHeight / px()), PX: px() }), { edge: '#05070a', miss: { n: 14, v: 60 } });   // jasne maski: więcej szarego pyłu, z ciemnym cieniem
  cv.nextElementSibling.style.zIndex = 3;       // nad maskami i imionami, pod ściemnianiem
  let last = null, at = 0, type = 'mouse';
  const down = e => { type = e.pointerType; };
  const click = e => {
    if (!e.detail) return;                      // Enter z klawiatury: nie ma miejsca kliknięcia
    const r = host.getBoundingClientRect(), b = e.target.closest('.kp-hit'), now = performance.now();
    const wakes = b && type === 'touch' && !(b === last && now - at < 4000);
    if (wakes) { last = b; at = now; }
    isk.hit((e.clientX - r.left) / px(), (e.clientY - r.top) / px(), b && (wakes || b.getAttribute('aria-disabled') !== 'true') ? 'hit' : 'miss');
  };
  host.addEventListener('pointerdown', down, true); host.addEventListener('click', click, true);
  if (window.__krzykTest) window.__krzykTest.iskry = isk;   // hak testowy: n = liczba kliknięć z iskrami
  return () => { host.removeEventListener('pointerdown', down, true); host.removeEventListener('click', click, true); isk.remove(); };
}
