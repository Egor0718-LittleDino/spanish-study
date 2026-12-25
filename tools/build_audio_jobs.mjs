// Canonical Spanish pronunciation normalizer + dual-accent audio_jobs.json & audio_index.json builder.
// Supports both Spain Castilian (es-ES-ElviraNeural) and Latin American (es-MX-DaliaNeural).
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..', '..');
const webDir = path.join(rootDir, 'web', 'spanish');
const dataDir = path.join(webDir, 'data');

export const SPOKEN_OVERRIDES = {
  'Estimado/a señor/a:': 'Estimado señor',
  'no solo... sino también': 'no solo, sino también',
  'por un lado... por otro': 'por un lado, por otro',
  'Atentamente,': 'Atentamente'
};

export function toSpokenSpanish(raw) {
  let s = String(raw || '').trim();
  if (!s) return '';
  if (SPOKEN_OVERRIDES[s]) return SPOKEN_OVERRIDES[s];
  s = s.replace(/[（(][^)）]*[)）]/g, ' ');
  s = s.replace(/\+\s*(inf\.|gerundio|時間|[^\s]*[\u3400-\u9fff][^\s]*)/gi, ' ');
  s = s.replace(/[\u3400-\u9fff]+/g, ' ');
  s = s.replace(/[～〜_]+/g, ' ');
  s = s.replace(/\.{3,}|…/g, ', ');
  s = s.replace(/\s*\/\s*/g, ', ');
  s = s.replace(/\bONG\b/g, 'o ene ge');
  s = s.replace(/\bCO2\b/g, 'ce o dos');
  s = s.replace(/\bDELE\s+A1\b/g, 'DELE a uno');
  s = s.replace(/\bDELE\s+A2\b/g, 'DELE a dos');
  s = s.replace(/\bDELE\s+B1\b/g, 'DELE be uno');
  s = s.replace(/\bDELE\s+B2\b/g, 'DELE be dos');
  s = s.replace(/\bDELE\s+C1\b/g, 'DELE ce uno');
  s = s.replace(/\bDELE\s+C2\b/g, 'DELE ce dos');
  s = s.replace(/\bsiglo\s+XV\b/gi, 'siglo quince');
  s = s.replace(/\bsiglo\s+XIX\b/gi, 'siglo diecinueve');
  s = s.replace(/\s+/g, ' ').replace(/^[,;:\s]+|[,;:\s]+$/g, '').trim();
  return s;
}

const VOICE_KEY = 'f';
const VOICE_ES = 'es-ES-ElviraNeural';
const VOICE_MX = 'es-MX-DaliaNeural';

function clipHash(text) {
  return crypto.createHash('sha1').update(`${VOICE_KEY}|${text}`, 'utf8').digest('hex').slice(0, 16);
}

function slugify(text) {
  const s = String(text || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 28)
    .replace(/-+$/, '');
  return s || 'clip';
}

const AUDIO_DIRS = [
  'vocab/a1',
  'vocab/a2',
  'vocab/b1',
  'vocab/b2',
  'vocab/c1',
  'vocab/c2',
  'examples/a1',
  'examples/a2',
  'examples/b1',
  'examples/b2',
  'examples/c1',
  'examples/c2',
  'topics',
  'grammar',
  'numbers',
  'practice',
  'dele',
  'news',
  'verbs',
  'books',
  'exams',
  'system',
  'latam/numbers',
  'latam/practice',
  'latam/news',
  'latam/books',
  'latam/exams',
  'latam/vocab'
];
const DIR_INDEX = new Map(AUDIO_DIRS.map((d, i) => [d, i]));

const vocab = JSON.parse(fs.readFileSync(path.join(dataDir, 'vocab.json'), 'utf8'));
const topics = JSON.parse(fs.readFileSync(path.join(dataDir, 'topics.json'), 'utf8'));
const grammar = JSON.parse(fs.readFileSync(path.join(dataDir, 'grammar.json'), 'utf8'));
const practice = JSON.parse(fs.readFileSync(path.join(dataDir, 'practice.json'), 'utf8'));
const dele = JSON.parse(fs.readFileSync(path.join(dataDir, 'dele.json'), 'utf8'));
const news = JSON.parse(fs.readFileSync(path.join(dataDir, 'news.json'), 'utf8'));
const booksPath = path.join(dataDir, 'books.json');
const books = fs.existsSync(booksPath) ? JSON.parse(fs.readFileSync(booksPath, 'utf8')) : [];
const examsPath = path.join(dataDir, 'exams.json');
const exams = fs.existsSync(examsPath) ? JSON.parse(fs.readFileSync(examsPath, 'utf8')) : [];

// Load verbs.js to extract core conjugated forms (pres1, pret1, subj1) for all 188 verbs
const vCtx = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(webDir, 'verbs.js'), 'utf8'), vCtx);
const V = vCtx.window.V;

const esMap = new Map();
const mxMap = new Map();

function addClip(map, voiceName, raw, cat, rateOverride) {
  const spoken = toSpokenSpanish(raw);
  if (!spoken || /[\u3400-\u9fff]/.test(spoken)) return;
  const wordCount = spoken.split(/\s+/).filter(Boolean).length;
  const rate = rateOverride || (wordCount <= 3 ? '-8%' : '-4%');
  if (!map.has(spoken)) {
    const h = clipHash(spoken);
    const s = slugify(spoken);
    const dir = DIR_INDEX.has(cat) ? cat : 'system';
    map.set(spoken, {
      h,
      c: dir,
      s,
      f: `${dir}/${s}_${h.slice(0, 8)}.mp3`,
      t: spoken,
      r: rate,
      v: voiceName
    });
  }
}

// === 1. Primary Spain Castilian (es-ES-ElviraNeural) ===
for (const w of vocab) {
  const lv = String(w.l || 'A1').toLowerCase();
  addClip(esMap, VOICE_ES, w.e, 'vocab/' + lv);
  if (w.x) addClip(esMap, VOICE_ES, w.x, 'examples/' + lv);
}
for (const tp of topics) {
  addClip(esMap, VOICE_ES, tp.e, 'topics');
  if (tp.x) addClip(esMap, VOICE_ES, tp.x, 'topics');
}
for (const g of grammar.cards) {
  if (g.es) addClip(esMap, VOICE_ES, g.es, 'grammar');
}
for (const arr of Object.values(grammar.cloze || {})) {
  for (const q of arr) addClip(esMap, VOICE_ES, q.q.replace(/（[\s　]*）/, q.a), 'grammar');
}
for (const c of (grammar.contrast || [])) {
  addClip(esMap, VOICE_ES, c.q.replace(/（[\s　]*）/, c.o[c.a]), 'grammar');
}
for (const nb of practice.numBlocks) addClip(esMap, VOICE_ES, nb, 'numbers', '-5%');
for (const s of practice.sentences) addClip(esMap, VOICE_ES, s.es, 'practice', '-4%');
for (const t of dele.tasks) addClip(esMap, VOICE_ES, t.modelEs, 'dele', '-4%');
for (const a of news) {
  if (a.rp) addClip(esMap, VOICE_ES, a.rp, 'news', '-3%');
  for (const w of (a.v || [])) addClip(esMap, VOICE_ES, w.e, 'news', '-8%');
}
for (const b of books) {
  for (const u of (b.units || [])) {
    for (const s of (u.samples || [])) {
      if (s.es) addClip(esMap, VOICE_ES, s.es, 'books', '-4%');
    }
  }
}
for (const ex of exams) {
  const txt = ex.passageFull || ex.passage;
  if (txt) addClip(esMap, VOICE_ES, txt, 'exams', '-3%');
  for (const q of (ex.questions || [])) {
    for (const o of (q.opts || [])) {
      if (o && o.t) addClip(esMap, VOICE_ES, o.t, 'exams');
    }
  }
}
for (const w of vocab.filter(x => x.r === 'v.')) {
  const conj = V.conjugate(w);
  if (!conj) continue;
  for (const fk of ['pres1', 'pret1', 'subj1']) {
    addClip(esMap, VOICE_ES, conj.forms[fk][0], 'verbs', '-8%');
  }
}
addClip(esMap, VOICE_ES, 'Hola, ¿qué tal? Me alegro mucho de verte.', 'system', '-4%');

// === 2. Latin American Accent Pack (es-MX-DaliaNeural) ===
for (const nb of practice.numBlocks) addClip(mxMap, VOICE_MX, nb, 'latam/numbers', '-5%');
for (const s of practice.sentences) addClip(mxMap, VOICE_MX, s.es, 'latam/practice', '-4%');
for (const a of news) {
  if (a.rp) addClip(mxMap, VOICE_MX, a.rp, 'latam/news', '-3%');
}
for (const b of books) {
  for (const u of (b.units || [])) {
    for (const s of (u.samples || [])) {
      if (s.es) addClip(mxMap, VOICE_MX, s.es, 'latam/books', '-4%');
    }
  }
}
for (const ex of exams) {
  const txt = ex.passageFull || ex.passage;
  if (txt) addClip(mxMap, VOICE_MX, txt, 'latam/exams', '-3%');
}
addClip(mxMap, VOICE_MX, 'Hola, ¿qué tal? Me alegro mucho de verte.', 'latam/vocab', '-4%');
// Top 100 high-frequency B1/B2 listening words in LatAm accent
for (const w of vocab.filter(x => x.l === 'B1' || x.l === 'B2').slice(0, 100)) {
  addClip(mxMap, VOICE_MX, w.e, 'latam/vocab', '-8%');
}

const esJobs = [...esMap.values()].sort((a, b) => a.f.localeCompare(b.f));
const mxJobs = [...mxMap.values()].sort((a, b) => a.f.localeCompare(b.f));
const jobs = [...esJobs, ...mxJobs];

const seenPaths = new Set();
for (const j of jobs) {
  if (seenPaths.has(j.f)) throw new Error(`Audio path collision: ${j.f}`);
  seenPaths.add(j.f);
}

const payload = {
  voiceKey: VOICE_KEY,
  voiceName: VOICE_ES,
  voiceNameMx: VOICE_MX,
  dirs: AUDIO_DIRS,
  jobs
};
const outPath = path.join(dataDir, 'audio_jobs.json');
fs.writeFileSync(outPath, JSON.stringify(payload), 'utf8');

const filesIndex = {};
for (const j of [...esJobs].sort((a, b) => a.h.localeCompare(b.h))) {
  filesIndex[j.h] = [DIR_INDEX.get(j.c), j.s];
}
const mxIndex = {};
for (const j of [...mxJobs].sort((a, b) => a.h.localeCompare(b.h))) {
  mxIndex[j.h] = [DIR_INDEX.get(j.c), j.s];
}
const indexPayload = {
  v: 2,
  voice: VOICE_ES,
  voiceMx: VOICE_MX,
  dirs: AUDIO_DIRS,
  files: filesIndex,
  mx: mxIndex
};
const indexPath = path.join(dataDir, 'audio_index.json');
fs.writeFileSync(indexPath, JSON.stringify(indexPayload), 'utf8');

console.log(`Generated Spanish dual-accent audio_jobs.json (${esJobs.length} es-ES + ${mxJobs.length} es-MX = ${jobs.length} total clips) & audio_index.json (${fs.statSync(indexPath).size} bytes)`);
