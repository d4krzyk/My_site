// filmy z kanału jako lokalne pliki dla telewizora w sekcji muzyki (zamiast YouTube).
// Użycie: node scripts/klipy.mjs <folder z oryginałami> [--force]
// Każdy plik wideo z folderu dopasowuje się do filmu z public/krzyk/clips.json po id YouTube w nazwie pliku albo po tytule
// (bez „Krzyk -”, wielkości liter, polskich znaków i interpunkcji), potem ffmpeg robi z niego mały plik public/krzyk/klipy/<id>.mp4:
// szerokość 480 px, H.264 (gra wszędzie, też na iPhonie), dźwięk AAC 128 kb/s, „faststart”, żeby film ruszał przed pobraniem całości.
// Na koniec przelicza clips.json (pole „f”), więc telewizor od razu gra pliki lokalne. Istniejące pliki pomija (chyba że --force).
import { readdirSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { readFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { join, extname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';

const [src, ...flags] = process.argv.slice(2), force = flags.includes('--force');
if (!src || !existsSync(src)) { console.error('podaj folder z filmami: node scripts/klipy.mjs <folder> [--force]'); process.exit(1); }
const root = fileURLToPath(new URL('..', import.meta.url)), out = join(root, 'public/krzyk/klipy');
mkdirSync(out, { recursive: true });
const { clips } = JSON.parse(await readFile(join(root, 'public/krzyk/clips.json'), 'utf8'));
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l').replace(/Ł/g, 'L').toLowerCase().replace(/^krzyk\s*[-–]\s*/, '').replace(/[^a-z0-9]+/g, '');
const VID = /\.(mp4|mov|mkv|webm|avi|m4v)$/i;
const files = readdirSync(src).filter(f => VID.test(f));
let done = 0, size = 0; const miss = [];
for (const f of files) {
  const name = basename(f, extname(f)), n = norm(name.replace(/^krzyk\s*[-–]\s*/i, ''));
  const c = clips.find(c => name.includes(c.id)) || clips.find(c => norm(c.title) === n) || clips.find(c => n && (n.includes(norm(c.title)) || norm(c.title).includes(n)));
  if (!c) { miss.push(f); continue; }
  const dst = join(out, c.id + '.mp4');
  if (existsSync(dst) && !force) { console.log(`= ${c.title} (jest już)`); size += statSync(dst).size; continue; }
  console.log(`> ${c.title}  ←  ${f}`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', join(src, f),
    '-vf', 'scale=480:-2:flags=lanczos,fps=30', '-c:v', 'libx264', '-profile:v', 'main', '-preset', 'slow', '-crf', '28', '-maxrate', '600k', '-bufsize', '1200k', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '128k', '-ac', '2', '-movflags', '+faststart', dst], { stdio: 'inherit' });
  size += statSync(dst).size; done++;
}
console.log(`\ngotowe: ${done} nowych, razem ${(size / 1048576).toFixed(1)} MB w public/krzyk/klipy`);
if (miss.length) console.log('nie dopasowane do żadnego filmu z kanału (zmień nazwę pliku na tytuł albo id YouTube):\n  ' + miss.join('\n  '));
const left = clips.filter(c => !existsSync(join(out, c.id + '.mp4')));
if (left.length) console.log('bez lokalnego pliku (grają z YouTube):\n  ' + left.map(c => c.title).join('\n  '));
execFileSync('node', [join(root, 'scripts/clips.mjs')], { stdio: 'inherit' });
