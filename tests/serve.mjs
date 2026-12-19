// prosty serwer plików ze zbudowanej strony (out/) do testów; przedrostek /My_site (budowa z PAGES=1) jest zdejmowany,
// więc działa i budowa na GitHub Pages, i zwykła lokalna
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { join, extname, normalize } from 'node:path';

const ROOT = join(process.cwd(), 'out'), PORT = +(process.env.PORT || 4173);
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.otf': 'font/otf', '.glb': 'model/gltf-binary', '.txt': 'text/plain', '.mp3': 'audio/mpeg' };

createServer(async (req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/^\/My_site(?=\/|$)/, '') || '/';
  let f = join(ROOT, normalize(p));
  if (!f.startsWith(ROOT)) { res.writeHead(403).end(); return; }
  try { if ((await stat(f)).isDirectory()) f = join(f, 'index.html'); } catch (e) {}
  try { const b = await readFile(f); res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }).end(b); }
  catch (e) { res.writeHead(404).end('404'); }
}).listen(PORT, () => console.log(`serwer testów: http://localhost:${PORT}`));
