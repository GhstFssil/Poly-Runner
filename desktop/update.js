// The Update button (Tavern step 2): reads latest.json on the Downloads page, fetches that release's game zip from the same page,
// unpacks it and merges it into the update folder (~/.config/PolyRunner/game). Files the zip does not have are left alone.
// Only the Downloads page is ever read, and only a file named like a game zip is fetched from it.
const path = require('path');
const fs = require('fs');
const zlib = require('zlib');

const SITE = 'https://poly-runner.theunassumingtavern.dev/';

async function getJSON(fetcher, url) {
  const r = await fetcher(url, { cache: 'no-store' });
  if (!r.ok) throw new Error('the Downloads page answered ' + r.status);
  return r.json();
}

async function latest(fetcher) {                                  // { version: 'v201', game: { name, size } }
  const j = await getJSON(fetcher, SITE + 'latest.json');
  if (!j || typeof j.version !== 'string' || !j.game || !/^polyrunner-game-[\w.-]+\.zip$/.test(j.game.name || '')) throw new Error('latest.json does not name a game zip');
  return { version: j.version, game: { name: j.game.name, size: j.game.size || 0 } };
}

// A small zip reader (stored or deflated entries, no Zip64: the game zip is a few MB). Returns [{ name, data }] for files only.
function unzip(buf) {
  let eocd = -1;
  for (let i = buf.length - 22; i >= Math.max(0, buf.length - 22 - 65535); i--) if (buf.readUInt32LE(i) === 0x06054b50) { eocd = i; break; }
  if (eocd < 0) throw new Error('not a zip file');
  const count = buf.readUInt16LE(eocd + 10); let p = buf.readUInt32LE(eocd + 16); const out = [];
  for (let n = 0; n < count; n++) {
    if (buf.readUInt32LE(p) !== 0x02014b50) throw new Error('damaged zip directory');
    const method = buf.readUInt16LE(p + 10), csize = buf.readUInt32LE(p + 20), usize = buf.readUInt32LE(p + 24);
    const nl = buf.readUInt16LE(p + 28), el = buf.readUInt16LE(p + 30), cl = buf.readUInt16LE(p + 32), lo = buf.readUInt32LE(p + 42);
    const name = buf.toString('utf8', p + 46, p + 46 + nl); p += 46 + nl + el + cl;
    if (name.endsWith('/')) continue;
    if (buf.readUInt32LE(lo) !== 0x04034b50) throw new Error('damaged zip entry ' + name);
    const start = lo + 30 + buf.readUInt16LE(lo + 26) + buf.readUInt16LE(lo + 28), raw = buf.subarray(start, start + csize);
    const data = method === 0 ? Buffer.from(raw) : method === 8 ? zlib.inflateRawSync(raw) : null;
    if (!data) throw new Error('unsupported packing in ' + name);
    if (data.length !== usize) throw new Error('wrong size for ' + name);
    out.push({ name, data });
  }
  return out;
}

// Unpacks the zip's game/ folder into a fresh folder beside dst, checks it, then copies it over dst.
function install(buf, dst) {
  const files = unzip(buf).filter((f) => f.name.startsWith('game/')).map((f) => ({ rel: f.name.slice(5), data: f.data }));
  if (!files.some((f) => f.rel === 'index.html')) throw new Error('the zip has no game/index.html');
  const tmp = dst + '-new-' + Date.now(), root = path.resolve(tmp);
  try {
    for (const f of files) {
      const t = path.resolve(tmp, f.rel);
      if (!f.rel || path.isAbsolute(f.rel) || !t.startsWith(root + path.sep)) throw new Error('unsafe path in the zip: ' + f.rel);
      fs.mkdirSync(path.dirname(t), { recursive: true }); fs.writeFileSync(t, f.data);
    }
    fs.cpSync(tmp, dst, { recursive: true, force: true });
  } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
  return files.length;
}

async function download(fetcher, name) {
  const r = await fetcher(SITE + 'files/' + encodeURIComponent(name), { cache: 'no-store' });
  if (!r.ok) throw new Error('the download answered ' + r.status);
  return Buffer.from(await r.arrayBuffer());
}

module.exports = { SITE, latest, download, unzip, install };
