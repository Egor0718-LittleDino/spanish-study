// Canonical Spanish pronunciation normalizer + audio_jobs.json & audio_index.json builder.
// Uses Microsoft Studio Castilian Spanish Neural voice (es-ES-ElviraNeural), mirroring /indonesian/.
import fs from 'node:fs';
import path from 'node:path';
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
  s = s.replace(/\s+/g, ' ').replace(/^[,;:\s]+|[,;:\s]+$/g, '').trim();
  return s;
}

const VOICE_KEY = 'f';
const VOICE_NAME = 'es-ES-ElviraNeural';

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
  'examples/a1',
  'examples/a2',
  'examples/b1',
  'examples/b2',
  'topics',
  'grammar',
  'system'
];
const DIR_INDEX = new Map(AUDIO_DIRS.map((d, i) => [d, i]));

const vocab = JSON.parse(fs.readFileSync(path.join(dataDir, 'vocab.json'), 'utf8'));
const topics = JSON.parse(fs.readFileSync(path.join(dataDir, 'topics.json'), 'utf8'));
const grammar = JSON.parse(fs.readFileSync(path.join(dataDir, 'grammar.json'), 'utf8'));

const jobsMap = new Map();
function addText(raw, cat) {
  const spoken = toSpokenSpanish(raw);
  if (!spoken || /[\u3400-\u9fff]/.test(spoken)) return;
  const wordCount = spoken.split(/\s+/).filter(Boolean).length;
  const rate = wordCount <= 3 ? '-8%' : '-4%';
  if (!jobsMap.has(spoken)) {
    const h = clipHash(spoken);
    const s = slugify(spoken);
    const dir = DIR_INDEX.has(cat) ? cat : 'system';
    jobsMap.set(spoken, {
      h,
      c: dir,
      s,
      f: `${dir}/${s}_${h.slice(0, 8)}.mp3`,
      t: spoken,
      r: rate
    });
  }
}

// 1. All 1,059 vocab words & examples grouped by CEFR level
for (const w of vocab) {
  const lv = String(w.l || 'A1').toLowerCase();
  addText(w.e, 'vocab/' + lv);
  if (w.x) addText(w.x, 'examples/' + lv);
}

// 2. All DELE B2 topics & examples
for (const tp of topics) {
  addText(tp.e, 'topics');
  if (tp.x) addText(tp.x, 'topics');
}

// 3. All grammar examples, filled cloze sentences, and filled contrast sentences
for (const g of grammar.cards) {
  if (g.es) addText(g.es, 'grammar');
}
for (const arr of Object.values(grammar.cloze || {})) {
  for (const q of arr) addText(q.q.replace(/（[\s　]*）/, q.a), 'grammar');
}
for (const c of (grammar.contrast || [])) {
  const filled = c.q.replace(/（[\s　]*）/, c.o[c.a]);
  addText(filled, 'grammar');
}

// 4. Demo greeting for the Test button
addText('Hola, ¿qué tal? Me alegro mucho de verte.', 'system');

const jobs = [...jobsMap.values()].sort((a, b) => a.f.localeCompare(b.f));

const seenPaths = new Set();
for (const j of jobs) {
  if (seenPaths.has(j.f)) throw new Error(`Audio path collision: ${j.f}`);
  seenPaths.add(j.f);
}

const payload = {
  voiceKey: VOICE_KEY,
  voiceName: VOICE_NAME,
  dirs: AUDIO_DIRS,
  jobs
};

const outPath = path.join(dataDir, 'audio_jobs.json');
fs.writeFileSync(outPath, JSON.stringify(payload), 'utf8');

const filesIndex = {};
const byHash = [...jobs].sort((a, b) => a.h.localeCompare(b.h));
for (const j of byHash) {
  filesIndex[j.h] = [DIR_INDEX.get(j.c), j.s];
}
const indexPayload = {
  v: 2,
  voice: VOICE_NAME,
  dirs: AUDIO_DIRS,
  files: filesIndex
};
const indexPath = path.join(dataDir, 'audio_index.json');
fs.writeFileSync(indexPath, JSON.stringify(indexPayload), 'utf8');

console.log(`Generated Spanish audio_jobs.json (${jobs.length} clips, ${fs.statSync(outPath).size} bytes) & audio_index.json (${fs.statSync(indexPath).size} bytes)`);
