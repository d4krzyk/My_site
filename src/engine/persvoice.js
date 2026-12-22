// głos persony na ekranie wyboru: po najechaniu na maskę (albo pierwszym dotknięciu, albo fokusie z klawiatury) persona wypowiada swoje imię,
// litera po literze, a każda litera gra „blip" jej głosu (engine/voices). Opisów person już nie ma (ekran wyboru zamiast części z tekstem).
// Głos gra tylko przy włączonym dźwięku (ikonka oscyloskopu w rogu, lib/sound); bez dźwięku zostaje samo dukanie maski (setPersonaTalk).
// Przy ograniczeniu animacji nic się nie dzieje.
import { RM } from './core';
import { blip, VOICE_MS, VOICE_NAMES } from './voices';
import { setPersonaTalk } from './psx';
import { soundOn, audio, glowny } from '@/lib/sound';

const until = [0, 0, 0];   // imię nie powtarza się, dopóki trwa poprzednie (i chwilę po nim)
export function sayName(k) {
  if (RM || !VOICE_NAMES[k]) return;
  const now = performance.now(); if (now < until[k]) return;
  const name = [...VOICE_NAMES[k]], step = VOICE_MS[k] * 1.3 + (k === 0 ? 14 : 0);
  until[k] = now + name.length * step + 600;
  const au = soundOn() ? audio() : null; if (au) glowny(name.length * step / 1000 + .5);   // niebo schodzi pod imię, a po nim wraca z akordem persony
  name.forEach((c, i) => setTimeout(() => {
    setPersonaTalk(k, i + 1);
    if (au && soundOn() && au.ctx.state === 'running') blip(au.ctx, au.master, k, c, i, i === name.length - 1, au.ctx.currentTime + .005);
    if (i === name.length - 1) setTimeout(() => setPersonaTalk(-1, 0), 170);
  }, i * step));
}
