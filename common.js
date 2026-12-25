/* 西語 DELE B2 學習站 — shared helpers: nav, SRS, speech, shuffle, matching board, wrong-word book & Fish Burger cloud sync.
 * 對標魚堡日檢 N3 學習站（/jlpt/）與印尼語學習站（/indonesian/）架構。 */
(function(){
const J = window.J = {};
J.$ = (s, r) => (r || document).querySelector(s);
J.$$ = (s, r) => [...(r || document).querySelectorAll(s)];
J.esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
J.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
J.sample = (a, n) => J.shuffle(a).slice(0, n);
J.load = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
J.save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
J.data = name => fetch("data/" + name + ".json").then(r => { if (!r.ok) throw new Error(name); return r.json(); });
/* short meaning for quiz options: first two senses, at most ~22 chars */
J.short = m => { const p = String(m).split(/[；;，,、／]/).map(s => s.trim()).filter(Boolean); let s = p.slice(0, 2).join("、"); if (s.length > 22) s = p[0]; return s.length > 26 ? s.slice(0, 25) + "…" : s; };
J.key = w => w.e + "|" + w.r;
J.hasKanji = () => false;
J.norm = s => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
J.today = () => { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
J.EXAM = "2027-07-09";
J.daysTo = iso => Math.ceil((new Date(iso + "T00:00:00") - new Date(J.today() + "T00:00:00")) / 864e5);

/* wrong-word book, grammar wrong book, 31-week plan & personal notes (with timestamps for cross-device cloud sync) */
const WK = "es.wrong.v1";
const GWK = "es.gwrong.v1";
const PK = "es.plan.done.v1";
const NK = "es.notes.v1";
function readWrongRaw(key) { return J.load(key, {}); }
function activeWrong(key) {
  const raw = readWrongRaw(key), out = {};
  for (const k in raw) if (raw[k] && (Number(raw[k].c) || 0) > 0) out[k] = raw[k];
  return out;
}
function mergeWrongStore(key, remote) {
  if (!remote || typeof remote !== "object") return false;
  const raw = readWrongRaw(key); let changed = false;
  for (const k in remote) {
    const r = remote[k]; if (!r || typeof r !== "object") continue;
    const cur = raw[k];
    const ru = Number(r.u) || 0, cu = Number(cur?.u) || 0;
    if (!cur || ru > cu || (ru === cu && (Number(r.c) || 0) > (Number(cur.c) || 0))) {
      if (JSON.stringify(cur || null) !== JSON.stringify(r)) { raw[k] = r; changed = true; }
    }
  }
  if (changed) J.save(key, raw);
  return changed;
}
J.wrong = () => activeWrong(WK);
J.wrongRaw = () => readWrongRaw(WK);
J.markWrong = w => { const b = readWrongRaw(WK), k = J.key(w), prev = Number(b[k]?.c) || 0; b[k] = { e: w.e, r: w.r, m: w.m, l: w.l || "", c: prev + 1, u: Date.now() }; J.save(WK, b); };
J.markRight = w => { const b = readWrongRaw(WK), k = J.key(w); if (!b[k] || (Number(b[k].c) || 0) <= 0) return; const c = Math.max(0, (Number(b[k].c) || 0) - 1); b[k] = { ...b[k], c, u: Date.now() }; J.save(WK, b); };

/* grammar wrong book */
J.gwrong = () => activeWrong(GWK);
J.gwrongRaw = () => readWrongRaw(GWK);
J.markGramWrong = g => { if (!g || !g.id) return; const b = readWrongRaw(GWK), k = g.id, prev = Number(b[k]?.c) || 0; b[k] = { e: g.p || g.id, r: g.id, m: g.m || "", l: g.l || "", c: prev + 1, u: Date.now() }; J.save(GWK, b); };
J.markGramRight = g => { if (!g || !g.id) return; const b = readWrongRaw(GWK), k = g.id; if (!b[k] || (Number(b[k].c) || 0) <= 0) return; const c = Math.max(0, (Number(b[k].c) || 0) - 1); b[k] = { ...b[k], c, u: Date.now() }; J.save(GWK, b); };

/* 31-week plan checkmarks (backward-compatible with legacy { "1": 1 } and timestamped { "1": { v: 1, u: ts } }) */
J.planDoneRaw = () => J.load(PK, {});
J.planDone = () => {
  const raw = J.planDoneRaw(), out = {};
  for (const k in raw) {
    const x = raw[k];
    if (x && typeof x === "object" ? x.v : x) out[k] = 1;
  }
  return out;
};
J.setPlanWeek = (week, checked) => {
  const raw = J.planDoneRaw();
  raw[String(week)] = { v: checked ? 1 : 0, u: Date.now() };
  J.save(PK, raw);
};
function mergePlanStore(remote) {
  if (!remote || typeof remote !== "object") return false;
  const raw = J.planDoneRaw(); let changed = false;
  const norm = x => (x && typeof x === "object") ? { v: x.v ? 1 : 0, u: Number(x.u) || 0 } : { v: x ? 1 : 0, u: 0 };
  for (const k in remote) {
    const r = norm(remote[k]), c = norm(raw[k]);
    if (!raw[k] || r.u > c.u || (r.u === c.u && r.v > c.v)) {
      if (c.v !== r.v || c.u !== r.u) { raw[k] = r; changed = true; }
    }
  }
  if (changed) J.save(PK, raw);
  return changed;
}

/* 個人「我的筆記」生字庫（支援新增／刪除、七次 SRS 與跨裝置雲端同步） */
J.notesRaw = () => J.load(NK, {});
J.notes = () => {
  const raw = J.notesRaw();
  return Object.entries(raw)
    .filter(([, v]) => v && !v.del && v.e && v.m)
    .sort((a, b) => (Number(b[1].u) || 0) - (Number(a[1].u) || 0))
    .map(([id, v]) => ({ id, e: v.e, r: v.r || "loc.", m: v.m, l: "note", x: v.x || "", xz: v.xz || "", n: v.n || "", g: v.g || "我的筆記", u: v.u || 0 }));
};
J.addNote = item => {
  if (!item || !item.e || !item.m) return null;
  const raw = J.notesRaw();
  const id = item.id || ("n_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5));
  raw[id] = {
    e: String(item.e).trim(),
    r: String(item.r || "loc.").trim(),
    m: String(item.m).trim(),
    x: String(item.x || "").trim(),
    xz: String(item.xz || "").trim(),
    n: String(item.n || "").trim(),
    g: String(item.g || J.today().slice(5)).trim(),
    u: Date.now()
  };
  J.save(NK, raw);
  J.fish && J.fish.scheduleCloudSync();
  return id;
};
J.delNote = id => {
  const raw = J.notesRaw();
  if (!raw[id]) return;
  raw[id] = { del: 1, u: Date.now() };
  J.save(NK, raw);
  J.fish && J.fish.scheduleCloudSync();
};
function mergeNotesStore(remote) {
  if (!remote || typeof remote !== "object") return false;
  const raw = J.notesRaw(); let changed = false;
  for (const k in remote) {
    const r = remote[k]; if (!r || typeof r !== "object") continue;
    const cur = raw[k];
    const ru = Number(r.u) || 0, cu = Number(cur?.u) || 0;
    if (!cur || ru > cu) {
      if (JSON.stringify(cur || null) !== JSON.stringify(r)) { raw[k] = r; changed = true; }
    }
  }
  if (changed) J.save(NK, raw);
  return changed;
}

/* 七次間隔複習（srs.js）：單字 + 文法雙軌 SRS */
J.srs = window.SRS ? SRS.create("es") : null;
J.gsrs = window.SRS ? SRS.create("es.g") : null;
J.srsRecord = (w, ok) => J.srs ? J.srs.record(J.key(w), ok, { e: w.e, r: w.r, m: w.m, l: w.l || "", x: w.x || "", xz: w.xz || "", n: w.n || "" }) : null;
J.gsrsRecord = (g, ok) => (J.gsrs && g && g.id) ? J.gsrs.record(g.id, ok, { id: g.id, p: g.p || g.id, m: g.m || "", l: g.l || "" }) : null;
J.srsMsg = res => ({ learned: "第一次答對，算背過了！明天第 1 次複習", review: "完成一輪複習", graduate: "7 次複習完成，移到「溫故知新」", miss: "到期答錯：這次不算，明天再考" })[res] || "";
J.srsPrompt = () => {
  if (!J.srs && !J.gsrs) return;
  const vn = J.srs ? J.srs.counts().due : 0;
  const gn = J.gsrs ? J.gsrs.counts().due : 0;
  if (!vn && !gn) return;
  if (location.pathname.endsWith("vocab.html") && location.hash === "#due") return;
  if (location.pathname.endsWith("grammar.html") && location.hash === "#due") return;
  try { if (sessionStorage.getItem("es.srs.prompted") === J.today()) return; sessionStorage.setItem("es.srs.prompted", J.today()); } catch (e) {}
  const parts = [];
  if (vn) parts.push(`${vn} 個單字`);
  if (gn) parts.push(`${gn} 條文法`);
  const d = document.createElement("div"); d.className = "srs-pop"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "今日複習");
  d.innerHTML = `<div class="srs-card"><b>今天有 ${parts.join("、")}要複習</b><p>背過的內容會在第 1、2、3、7、14、21、30 天各複習一次，完成 7 次就移到「溫故知新」。</p>
  <div class="btns">${vn ? `<a class="btn p" href="vocab.html#due">單字複習 (${vn})</a>` : ""}${gn ? `<a class="btn ${vn ? "" : "p"}" href="grammar.html#due">文法複習 (${gn})</a>` : ""}<button type="button" class="btn" data-x>稍後</button></div></div>`;
  d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-x]")) d.remove(); });
  document.body.appendChild(d);
};

/* 七次精熟系統：統計各 CEFR 級別掌握單字量與 8 階段記憶漏斗 */
J.vocabMasteryStats = vocabList => {
  const list = Array.isArray(vocabList) ? vocabList : [];
  const db = J.srs ? J.srs.all() : {};
  const t = J.today();
  const byLv = { A1: { total: 0, grad: 0, learning: 0, due: 0 }, A2: { total: 0, grad: 0, learning: 0, due: 0 }, B1: { total: 0, grad: 0, learning: 0, due: 0 }, B2: { total: 0, grad: 0, learning: 0, due: 0 }, C1: { total: 0, grad: 0, learning: 0, due: 0 }, C2: { total: 0, grad: 0, learning: 0, due: 0 } };
  let grad = 0, learning = 0, due = 0;
  for (const w of list) {
    const lv = byLv[w.l] ? w.l : "A1";
    byLv[lv].total++;
    const s = db[J.key(w)];
    if (!s) continue;
    if (s.g) { grad++; byLv[lv].grad++; }
    else { learning++; byLv[lv].learning++; if (s.d <= t) { due++; byLv[lv].due++; } }
  }
  const total = list.length;
  const touched = grad + learning;
  return {
    total, grad, learning, due, touched,
    unseen: Math.max(0, total - touched),
    masterPct: total ? Math.round((grad / total) * 100) : 0,
    touchPct: total ? Math.round((touched / total) * 100) : 0,
    byLv,
    buckets: J.srs ? J.srs.buckets() : [0, 0, 0, 0, 0, 0, 0, 0]
  };
};

/* toast + tapRate + mic helper */
J.toast = msg => {
  let t = document.getElementById("j-toast");
  if (!t) { t = document.createElement("div"); t.id = "j-toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
  t.textContent = msg; t.classList.add("show"); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove("show"), 3600);
};
const SLOW = 0.68;
J.tapRate = el => { const now = Date.now(), slow = el._tap && now - el._tap < 350; el._tap = slow ? 0 : now; return slow ? SLOW : undefined; };
J.icon = {
  mic: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="2.5" width="6" height="12" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0"/><path d="M12 17.5V21"/><path d="M8.5 21h7"/></svg>',
  play: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M19 5a10 10 0 0 1 0 14"/></svg>'
};
J.mic = (attrs, label) => `<button type="button" class="mic" ${attrs} aria-label="${J.esc(label || "播放發音")}（點兩下慢速）" title="點一下播放・點兩下慢速">${J.icon.mic}</button>`;
document.addEventListener("click", e => {
  const b = e.target.closest(".mic[data-say-es]");
  if (!b) return;
  e.stopPropagation();
  const isSent = b.dataset.sent === "1";
  const rate = J.tapRate(b);
  if (isSent) J.saySentence(b.dataset.sayEs, rate);
  else J.say(b.dataset.sayEs, null, b.dataset.sayEs, rate);
}, true);

/* ---------- 零卡頓標準西語多引擎語音（Gemini 3.8 Flash TTS 四聲線 ＋ 預錄雙口音神經 MP3 ＋ Web Audio API 無縫播放） ---------- */
const TTS_ENDPOINT = "https://pcarafriddjfkzkxrvhw.supabase.co/functions/v1/spanish-tts";
const TTS_ANON = "sb_publishable_pAtFJy33FOU21E3jnNAKOA_Oj1QmaUo";
const VOICE_ID_KEY = "es.voiceId";
const AK = "es.accent";
const VK = "es.voiceName";

J.VOICES = [
  { id: "gemini:Kore",   engine: "gemini", voice: "Kore",   accent: "es", demo: "audio/gemini/demo_kore.wav",   label: "✨ Gemini 3.8 西班牙女聲・Kore" },
  { id: "gemini:Orus",   engine: "gemini", voice: "Orus",   accent: "es", demo: "audio/gemini/demo_orus.wav",   label: "✨ Gemini 3.8 西班牙男聲・Orus" },
  { id: "gemini:Zephyr", engine: "gemini", voice: "Zephyr", accent: "mx", demo: "audio/gemini/demo_zephyr.wav", label: "✨ Gemini 3.8 拉美女聲・Zephyr" },
  { id: "gemini:Charon", engine: "gemini", voice: "Charon", accent: "mx", demo: "audio/gemini/demo_charon.wav", label: "✨ Gemini 3.8 拉美男聲・Charon" },
  { id: "pack:es",       engine: "pack",   voice: "Elvira", accent: "es", demo: "",                              label: "⚡ 預錄西班牙女聲（Elvira・離線極速）" },
  { id: "pack:mx",       engine: "pack",   voice: "Dalia",  accent: "mx", demo: "",                              label: "⚡ 預錄拉美女聲（Dalia・離線極速）" }
];
const ACCENT_PAIR = {
  "gemini:Kore": "gemini:Zephyr", "gemini:Zephyr": "gemini:Kore",
  "gemini:Orus": "gemini:Charon", "gemini:Charon": "gemini:Orus",
  "pack:es": "pack:mx", "pack:mx": "pack:es"
};
let curVoiceId = J.load(VOICE_ID_KEY, "gemini:Kore");
if (!J.VOICES.some(v => v.id === curVoiceId)) curVoiceId = "gemini:Kore";
J.getVoice = () => J.VOICES.find(v => v.id === curVoiceId) || J.VOICES[0];
J.accent = () => {
  const v = J.getVoice();
  const saved = J.load(AK, v.accent);
  return saved === "mx" ? "mx" : "es";
};
J.setVoiceId = id => {
  const v = J.VOICES.find(x => x.id === id);
  if (!v) return;
  curVoiceId = v.id;
  J.save(VOICE_ID_KEY, curVoiceId);
  J.save(AK, v.accent);
  J.$$(".vpick-sel").forEach(s => { if (s.value !== curVoiceId) s.value = curVoiceId; });
  document.dispatchEvent(new CustomEvent("es-voice", { detail: v }));
  document.dispatchEvent(new Event("es-accent"));
};
J.setAccent = a => {
  const target = a === "mx" ? "mx" : "es";
  J.save(AK, target);
  const v = J.getVoice();
  if (v.accent !== target && ACCENT_PAIR[v.id]) {
    curVoiceId = ACCENT_PAIR[v.id];
    J.save(VOICE_ID_KEY, curVoiceId);
    J.$$(".vpick-sel").forEach(s => { if (s.value !== curVoiceId) s.value = curVoiceId; });
    document.dispatchEvent(new CustomEvent("es-voice", { detail: J.getVoice() }));
  }
  document.dispatchEvent(new Event("es-accent"));
};

let voiceOn = J.load("es.voice", true), esVoice = null, esVoices = [];
const clampVol = v => { const n = Number(v); return Number.isFinite(n) ? Math.max(0, Math.min(1, Math.round(n * 100) / 100)) : 0.85; };
let voiceVol = clampVol(J.load("es.vol", 0.85));
let prevVoiceVol = voiceVol > 0.05 ? voiceVol : 0.85;
const effVol = () => (voiceOn ? voiceVol : 0);
const boundAudios = new Set();
const voiceBtnSyncers = [];
const VOL_SVG_ON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M19 5a10 10 0 0 1 0 14"/></svg>';
const VOL_SVG_OFF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="22" y1="9" x2="16" y2="15"/><line x1="16" y1="9" x2="22" y2="15"/></svg>';
function syncAudioOutputs() {
  const v = effVol();
  if (masterGain && audioCtx) {
    try { masterGain.gain.setTargetAtTime(v, audioCtx.currentTime, 0.012); } catch (e) { masterGain.gain.value = v; }
  }
  boundAudios.forEach(a => { try { a.volume = v; a.muted = v <= 0.001; } catch (e) {} });
}
function syncVolUI() {
  const pct = Math.round(effVol() * 100);
  const muted = !voiceOn || voiceVol <= 0.001;
  J.$$(".vol-ctl").forEach(box => {
    box.classList.toggle("muted", muted);
    const mb = box.querySelector(".vol-mute");
    if (mb) {
      mb.innerHTML = muted ? VOL_SVG_OFF : VOL_SVG_ON;
      mb.setAttribute("aria-pressed", String(!muted));
      mb.title = muted ? "點擊取消靜音" : "點擊靜音";
    }
    const rg = box.querySelector(".vol-range");
    if (rg && Number(rg.value) !== pct) rg.value = String(pct);
    const lb = box.querySelector(".vol-pct");
    if (lb) lb.textContent = pct + "%";
  });
  voiceBtnSyncers.forEach(fn => { try { fn(); } catch (e) {} });
}
J.bindAudio = a => { if (a) { boundAudios.add(a); try { a.volume = effVol(); a.muted = effVol() <= 0.001; } catch (e) {} } return a; };
J.getVolume = () => effVol();
J.setVolume = v => {
  voiceVol = clampVol(v);
  if (voiceVol > 0.02) { prevVoiceVol = voiceVol; if (!voiceOn) { voiceOn = true; J.save("es.voice", true); } }
  J.save("es.vol", voiceVol);
  if (voiceVol <= 0.001 && window.speechSynthesis) { try { speechSynthesis.cancel(); } catch (e) {} }
  syncAudioOutputs();
  syncVolUI();
  return effVol();
};
J.toggleVoice = () => {
  if (voiceOn && voiceVol > 0.001) {
    prevVoiceVol = voiceVol;
    voiceOn = false;
    J.save("es.voice", false);
    ++playSeq; stopAudio();
  } else {
    voiceOn = true;
    if (voiceVol <= 0.001) { voiceVol = prevVoiceVol || 0.85; J.save("es.vol", voiceVol); }
    J.save("es.voice", true);
  }
  syncAudioOutputs();
  syncVolUI();
  return voiceOn;
};
J.volControlHTML = () => {
  const pct = Math.round(effVol() * 100);
  const muted = !voiceOn || voiceVol <= 0.001;
  return `<div class="vol-ctl${muted ? " muted" : ""}" role="group" aria-label="音量大小調節"><button type="button" class="vol-mute" data-vol-mute aria-label="語音靜音開關" aria-pressed="${!muted}" title="${muted ? "點擊取消靜音" : "點擊靜音"}">${muted ? VOL_SVG_OFF : VOL_SVG_ON}</button><button type="button" class="vol-step" data-vstep="-10" aria-label="降低音量">−</button><input type="range" class="vol-range" min="0" max="100" step="1" value="${pct}" aria-label="音量大小"><button type="button" class="vol-step" data-vstep="10" aria-label="提高音量">＋</button><span class="vol-pct" aria-live="polite">${pct}%</span></div>`;
};
document.addEventListener("click", e => {
  if (e.target.closest("[data-vol-mute]")) { J.toggleVoice(); return; }
  const sb = e.target.closest("[data-vstep]");
  if (sb) {
    const base = voiceOn ? Math.round(voiceVol * 100) : 0;
    J.setVolume((base + Number(sb.dataset.vstep || 0)) / 100);
  }
});
document.addEventListener("input", e => {
  const rg = e.target.closest(".vol-range");
  if (rg) J.setVolume(Number(rg.value) / 100);
});
const voiceScore = v => {
  const n = v.name || "", l = (v.lang || "").replace("_", "-");
  let s = /^es-ES/i.test(l) ? 30 : /^es-(MX|US|419|AR|CO)/i.test(l) ? 22 : /^es/i.test(l) ? 15 : -999;
  if (/natural|neural/i.test(n)) s += 60;
  if (/online/i.test(n)) s += 25;
  if (/premium|enhanced|mejorad/i.test(n)) s += 40;
  if (/google/i.test(n)) s += 20;
  if (/elvira|alvaro|ximena|dalia|jorge|monica|mónica|paulina|marisol|lucia|lucía/i.test(n)) s += 8;
  if (/espeak|compact/i.test(n)) s -= 40;
  return s;
};
const pick = () => {
  try {
    esVoices = speechSynthesis.getVoices().filter(v => /^es/i.test(v.lang)).sort((a, b) => voiceScore(b) - voiceScore(a));
    const want = J.load(VK, "");
    esVoice = (want && esVoices.find(v => v.name === want)) || esVoices[0] || null;
    document.dispatchEvent(new Event("es-voices"));
  } catch (e) {}
};
if (window.speechSynthesis) { pick(); try { speechSynthesis.addEventListener("voiceschanged", pick); } catch (e) {} setTimeout(pick, 600); }

const SPOKEN_OVERRIDES = {
  "Estimado/a señor/a:": "Estimado señor",
  "no solo... sino también": "no solo, sino también",
  "por un lado... por otro": "por un lado, por otro",
  "Atentamente,": "Atentamente"
};
function toSpokenSpanish(raw) {
  let s = String(raw || "").trim();
  if (!s) return "";
  if (SPOKEN_OVERRIDES[s]) return SPOKEN_OVERRIDES[s];
  s = s.replace(/[（(][^)）]*[)）]/g, " ");
  s = s.replace(/\+\s*(inf\.|gerundio|時間|[^\s]*[㐀-鿿][^\s]*)/gi, " ");
  s = s.replace(/[㐀-鿿]+/g, " ");
  s = s.replace(/[～〜_]+/g, " ");
  s = s.replace(/\.{3,}|…/g, ", ");
  s = s.replace(/\s*\/\s*/g, ", ");
  s = s.replace(/\bONG\b/g, "o ene ge");
  s = s.replace(/\bCO2\b/g, "ce o dos");
  s = s.replace(/\bDELE\s+A1\b/g, "DELE a uno");
  s = s.replace(/\bDELE\s+A2\b/g, "DELE a dos");
  s = s.replace(/\bDELE\s+B1\b/g, "DELE be uno");
  s = s.replace(/\bDELE\s+B2\b/g, "DELE be dos");
  s = s.replace(/\bDELE\s+C1\b/g, "DELE ce uno");
  s = s.replace(/\bDELE\s+C2\b/g, "DELE ce dos");
  s = s.replace(/\bsiglo\s+XV\b/gi, "siglo quince");
  s = s.replace(/\bsiglo\s+XIX\b/gi, "siglo diecinueve");
  return s.replace(/\s+/g, " ").replace(/^[,;:\s]+|[,;:\s]+$/g, "").trim();
}
J.toSpoken = toSpokenSpanish;

/* SHA-1 16 碼檔名計算（支援 HTTPS crypto.subtle 與純 JS 備援，對應 data/audio_index.json） */
function sha1HexJs(str) {
  const bytes = new TextEncoder().encode(str);
  const len = bytes.length;
  const words = [];
  for (let i = 0; i < len; i++) words[i >> 2] = (words[i >> 2] || 0) | (bytes[i] << (24 - (i % 4) * 8));
  words[len >> 2] = (words[len >> 2] || 0) | (0x80 << (24 - (len % 4) * 8));
  const totalWords = (((len + 8) >> 6) + 1) << 4;
  while (words.length < totalWords) words.push(0);
  words[totalWords - 1] = len * 8;
  let h0 = 0x67452301, h1 = 0xefcdab89, h2 = 0x98badcfe, h3 = 0x10325476, h4 = 0xc3d2e1f0;
  const w = new Int32Array(80);
  const rotl = (n, s) => (n << s) | (n >>> (32 - s));
  for (let i = 0; i < words.length; i += 16) {
    for (let j = 0; j < 16; j++) w[j] = words[i + j] | 0;
    for (let j = 16; j < 80; j++) w[j] = rotl(w[j - 3] ^ w[j - 8] ^ w[j - 14] ^ w[j - 16], 1);
    let a = h0, b = h1, c = h2, d = h3, e = h4;
    for (let j = 0; j < 80; j++) {
      let f, k;
      if (j < 20) { f = (b & c) | (~b & d); k = 0x5a827999; }
      else if (j < 40) { f = b ^ c ^ d; k = 0x6ed9eba1; }
      else if (j < 60) { f = (b & c) | (b & d) | (c & d); k = 0x8f1bbcdc; }
      else { f = b ^ c ^ d; k = 0xca62c1d6; }
      const tmp = (rotl(a, 5) + f + e + k + w[j]) | 0;
      e = d; d = c; c = rotl(b, 30); b = a; a = tmp;
    }
    h0 = (h0 + a) | 0; h1 = (h1 + b) | 0; h2 = (h2 + c) | 0; h3 = (h3 + d) | 0; h4 = (h4 + e) | 0;
  }
  return [h0, h1, h2, h3, h4].map(n => (n >>> 0).toString(16).padStart(8, "0")).join("");
}
const hashCache = new Map();
async function clipHash(text) {
  const k = "f|" + text;
  if (hashCache.has(k)) return hashCache.get(k);
  let h = "";
  try {
    if (window.crypto && crypto.subtle) {
      const buf = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(k));
      h = [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, "0")).join("").slice(0, 16);
    }
  } catch (e) {}
  if (!h) h = sha1HexJs(k).slice(0, 16);
  hashCache.set(k, h);
  return h;
}
J.clipHash = clipHash;

/* IndexedDB 持久快取（避免同一西語單字或例句重複呼叫 Gemini 3.8 TTS API） */
let idbPromise = null;
function openTtsDb() {
  if (idbPromise) return idbPromise;
  if (typeof indexedDB === "undefined") return Promise.resolve(null);
  idbPromise = new Promise(resolve => {
    try {
      const req = indexedDB.open("spanish-tts-cache-v1", 1);
      req.onupgradeneeded = () => { if (!req.result.objectStoreNames.contains("clips")) req.result.createObjectStore("clips"); };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => resolve(null);
    } catch (e) { resolve(null); }
  });
  return idbPromise;
}
async function idbGet(key) {
  const db = await openTtsDb(); if (!db) return null;
  return new Promise(res => {
    try {
      const r = db.transaction("clips", "readonly").objectStore("clips").get(key);
      r.onsuccess = () => res(r.result || null); r.onerror = () => res(null);
    } catch (e) { res(null); }
  });
}
async function idbPut(key, val) {
  const db = await openTtsDb(); if (!db) return;
  try { db.transaction("clips", "readwrite").objectStore("clips").put(val, key); } catch (e) {}
}

/* Web Audio API 零爆音零卡頓播放核心（正常倍速直解 AudioBuffer ＋ 慢速採保留音高 HTML5 Audio） */
const player = new Audio();
player.preload = "auto";
let audioCtx = null, masterGain = null;
J.bindAudio(player);
let activeNodes = [];
function getCtx() {
  if (!audioCtx) {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (AC) {
      try {
        audioCtx = new AC();
        masterGain = audioCtx.createGain();
        masterGain.gain.value = effVol();
        masterGain.connect(audioCtx.destination);
      } catch (e) {}
    }
  }
  if (audioCtx && audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
  return audioCtx;
}
const unlockAudio = () => { getCtx(); document.removeEventListener("pointerdown", unlockAudio); };
document.addEventListener("pointerdown", unlockAudio, { passive: true });

function b64ToAb(b64) {
  const bin = atob(b64), u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  return u8.buffer;
}

const audioBufCache = new Map();
const decodeInflight = new Map();
const clipBlobCache = new Map();
const clipAbCache = new Map();
const clipMissing = new Set();
const gemMem = new Map();
const gemInflight = new Map();
let gemCooldownUntil = 0;
let quotaWarnedAt = 0;

function decodeAudioBuffer(cacheKey, ab) {
  if (audioBufCache.has(cacheKey)) return Promise.resolve(audioBufCache.get(cacheKey));
  if (decodeInflight.has(cacheKey)) return decodeInflight.get(cacheKey);
  const ctx = getCtx(); if (!ctx) return Promise.resolve(null);
  const copy = ab.slice(0);
  const pr = ctx.decodeAudioData(copy).then(buf => {
    if (audioBufCache.size > 240) {
      const firstKey = audioBufCache.keys().next().value;
      if (firstKey) audioBufCache.delete(firstKey);
    }
    audioBufCache.set(cacheKey, buf);
    decodeInflight.delete(cacheKey);
    return buf;
  }).catch(() => { decodeInflight.delete(cacheKey); return null; });
  decodeInflight.set(cacheKey, pr);
  return pr;
}

let audioIndex = null, audioIndexPromise = null;
function loadAudioIndex() {
  if (audioIndex) return Promise.resolve(audioIndex);
  if (!audioIndexPromise) {
    audioIndexPromise = fetch("data/audio_index.json")
      .then(r => (r.ok ? r.json() : null))
      .catch(() => null)
      .then(d => {
        const dirs = (d && Array.isArray(d.dirs)) ? d.dirs : [];
        const files = (d && d.files && typeof d.files === "object") ? d.files : {};
        const mx = (d && d.mx && typeof d.mx === "object") ? d.mx : {};
        audioIndex = { dirs, files, mx };
        return audioIndex;
      });
  }
  return audioIndexPromise;
}
J.audioIndex = loadAudioIndex;
function resolveClipPath(h, idx, useMx) {
  const map = useMx ? (idx && idx.mx) : (idx && idx.files);
  const rec = map && map[h];
  if (!rec) return null;
  const dir = idx.dirs[rec[0]];
  if (!dir) return null;
  return "audio/" + dir + "/" + rec[1] + "_" + h.slice(0, 8) + ".mp3";
}

async function fetchRelArrayBuffer(relPath, ck) {
  if (!relPath || clipMissing.has(ck)) return null;
  if (clipAbCache.has(ck)) return clipAbCache.get(ck);
  try {
    const res = await fetch(relPath);
    if (!res.ok) { clipMissing.add(ck); return null; }
    const ab = await res.arrayBuffer();
    if (ab.byteLength < 400) { clipMissing.add(ck); return null; }
    if (clipAbCache.size > 160) {
      const fk = clipAbCache.keys().next().value;
      if (fk) clipAbCache.delete(fk);
    }
    clipAbCache.set(ck, ab);
    return ab;
  } catch (e) { return null; }
}
async function fetchClipUrl(h, idx, useMx) {
  const ck = (useMx ? "mx:" : "es:") + h;
  if (!h || clipMissing.has(ck)) return null;
  const cached = clipBlobCache.get(ck);
  if (cached) return cached;
  const relPath = resolveClipPath(h, idx, useMx);
  const ab = await fetchRelArrayBuffer(relPath, ck);
  if (!ab) return null;
  const url = URL.createObjectURL(new Blob([ab], { type: "audio/mpeg" }));
  clipBlobCache.set(ck, url);
  return url;
}

function playUrlHtml5(url, speed, mySeq) {
  return new Promise((resolve, reject) => {
    if (mySeq !== playSeq) return resolve(false);
    player.onended = () => resolve(true);
    player.onerror = () => reject(new Error("audio error"));
    player.src = url;
    player.currentTime = 0;
    try { player.preservesPitch = true; player.webkitPreservesPitch = true; } catch (e) {}
    player.playbackRate = speed;
    player.defaultPlaybackRate = speed;
    const p = player.play();
    if (p && p.catch) p.catch(err => {
      if (err && (err.name === "AbortError" || err.name === "NotAllowedError")) resolve(false);
      else reject(err);
    });
  });
}

function playDecodedBuffer(buf, mySeq, isWav) {
  const ctx = getCtx();
  if (!ctx || !buf || mySeq !== playSeq) return Promise.resolve(false);
  return new Promise(resolve => {
    try {
      const src = ctx.createBufferSource(), gain = ctx.createGain();
      src.buffer = buf;
      const trimStart = isWav ? 0 : (buf.duration > 0.28 ? 0.022 : 0);
      const playDur = Math.max(0.05, buf.duration - trimStart);
      const t0 = ctx.currentTime + 0.004;
      const fadeOut = Math.min(0.012, playDur * 0.15);
      gain.gain.setValueAtTime(0.001, t0);
      gain.gain.linearRampToValueAtTime(1.0, t0 + 0.005);
      if (playDur > fadeOut + 0.01) {
        gain.gain.setValueAtTime(1.0, t0 + playDur - fadeOut);
        gain.gain.linearRampToValueAtTime(0.001, t0 + playDur);
      }
      src.connect(gain); gain.connect(masterGain || ctx.destination);
      const entry = { src, gain };
      activeNodes.push(entry);
      src.onended = () => {
        activeNodes = activeNodes.filter(x => x !== entry);
        resolve(true);
      };
      src.start(t0, trimStart);
    } catch (e) { resolve(false); }
  });
}

async function playBufferOrHtml5(cacheKey, ab, mime, speed, mySeq) {
  const isWav = mime === "audio/wav";
  const isNormalSpeed = Math.abs(speed - 1.0) < 0.02;
  const ctx = getCtx();
  if (ctx && isNormalSpeed) {
    const buf = await decodeAudioBuffer(cacheKey, ab);
    if (mySeq !== playSeq) return true;
    if (buf) {
      const ok = await playDecodedBuffer(buf, mySeq, isWav);
      if (ok) return true;
    }
  }
  if (mySeq !== playSeq) return true;
  let url = clipBlobCache.get(cacheKey);
  if (!url) {
    url = URL.createObjectURL(new Blob([ab], { type: mime || "audio/mpeg" }));
    clipBlobCache.set(cacheKey, url);
  }
  try {
    await playUrlHtml5(url, speed, mySeq);
    return true;
  } catch (e) { return false; }
}

J.fetchGeminiAudio = async (rawText, voiceName, accent, slow) => {
  const text = toSpokenSpanish(rawText);
  if (!text) return null;
  const v = J.getVoice();
  const vName = voiceName || (v.engine === "gemini" ? v.voice : "Kore");
  const acc = accent === "mx" ? "mx" : "es";
  const k = `${vName}::${acc}::${slow ? "s" : "n"}::${text}`;
  if (gemMem.has(k)) return gemMem.get(k);
  const cached = await idbGet(k);
  if (cached) { gemMem.set(k, cached); return cached; }
  if (Date.now() < gemCooldownUntil) return null;
  if (gemInflight.has(k)) return gemInflight.get(k);
  const pr = fetch(TTS_ENDPOINT, {
    method: "POST",
    headers: { "Content-Type": "application/json", "apikey": TTS_ANON },
    body: JSON.stringify({ text, voice: vName, accent: acc, slow: !!slow })
  }).then(async r => {
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.audio) {
      if (r.status === 404 || r.status >= 500) gemCooldownUntil = Date.now() + 45000;
      if (r.status === 429 && Date.now() - quotaWarnedAt > 30000) {
        quotaWarnedAt = Date.now();
        J.toast("Gemini 3.8 語音速率暫滿，已自動無縫切換預錄神經語音");
      }
      return null;
    }
    gemMem.set(k, j.audio);
    idbPut(k, j.audio);
    return j.audio;
  }).catch(() => { gemCooldownUntil = Date.now() + 30000; return null; })
    .finally(() => gemInflight.delete(k));
  gemInflight.set(k, pr);
  return pr;
};

let speakTimer = 0;
let noVoiceWarned = false;
J.speak = (t, rate, opt) => {
  if (!voiceOn || effVol() <= 0.001 || !window.speechSynthesis || !t) return;
  if (!esVoice) pick();
  const text = toSpokenSpanish(t); if (!text) return;
  if (!esVoice && !noVoiceWarned) {
    noVoiceWarned = true;
    J.toast("這句真人語音尚在載入，且裝置未偵測到專用西語語音，將嘗試預設 es-ES 發音。");
  }
  try {
    speechSynthesis.cancel(); clearTimeout(speakTimer);
    speakTimer = setTimeout(() => {
      const u = new SpeechSynthesisUtterance(text);
      u.lang = esVoice ? esVoice.lang : (J.accent() === "mx" ? "es-MX" : "es-ES");
      if (esVoice) u.voice = esVoice;
      const natural = esVoice && /natural|neural|premium|enhanced|google/i.test(esVoice.name);
      u.rate = rate || ((opt && opt.sentence) ? (natural ? 0.95 : 0.9) : (natural ? 0.9 : 0.85));
      u.pitch = 1; u.volume = effVol();
      if (opt && opt.onend) u.onend = opt.onend;
      speechSynthesis.resume(); speechSynthesis.speak(u);
    }, 40);
  } catch (e) {}
};
J.hasEsVoice = () => !!esVoice;
J.voiceName = () => esVoice ? esVoice.name : "";
J.esVoices = () => esVoices.slice();
J.setVoice = name => { J.save(VK, name || ""); pick(); };

let playSeq = 0;
const extAudioStoppers = [];
J.registerAudioStopper = fn => { if (typeof fn === "function") extAudioStoppers.push(fn); };
function stopAudio(skipExt) {
  try { if (window.speechSynthesis) speechSynthesis.cancel(); } catch (e) {}
  try { player.pause(); player.onended = null; player.onerror = null; } catch (e) {}
  clearTimeout(speakTimer);
  if (activeNodes.length) {
    const nodes = activeNodes;
    activeNodes = [];
    const ctx = audioCtx;
    nodes.forEach(({ src, gain }) => {
      try {
        src.onended = null;
        if (ctx && gain) {
          const now = ctx.currentTime;
          gain.gain.cancelScheduledValues(now);
          gain.gain.setValueAtTime(Math.max(0.001, gain.gain.value || 1), now);
          gain.gain.linearRampToValueAtTime(0.0001, now + 0.008);
          src.stop(now + 0.01);
        } else src.stop();
      } catch (e) {}
    });
  }
  if (!skipExt) extAudioStoppers.forEach(fn => { try { fn(); } catch (e) {} });
}
J.stopAudio = stopAudio;

async function playLocalDemo(v, mySeq) {
  if (!v || !v.demo) return false;
  const ab = await fetchRelArrayBuffer(v.demo, "demo:" + v.id);
  if (!ab || mySeq !== playSeq) return false;
  return playBufferOrHtml5("demo:" + v.id, ab, "audio/wav", 1.0, mySeq);
}

J.say = async (key, pack, text, rate, opt) => {
  const raw = text || key;
  if (!voiceOn || effVol() <= 0.001 || !raw) return;
  const spoken = toSpokenSpanish(raw);
  if (!spoken) return;
  const mySeq = ++playSeq;
  stopAudio();

  const customVoice = J.load(VK, "");
  if (customVoice) {
    if (mySeq === playSeq) J.speak(spoken, rate, opt);
    return;
  }

  const v = J.getVoice();
  const speed = (rate && rate < 0.85) ? 0.78 : (rate && rate > 1.05 ? rate : 1.0);
  const isSlow = speed < 0.9;
  const acc = (opt && opt.accent) ? (opt.accent === "mx" ? "mx" : "es") : J.accent();

  /* 1. 若選用 Gemini 3.8 Flash TTS 四聲線，優先使用（含本地極速試聽 WAV ＋ IndexedDB 持久快取） */
  if (v.engine === "gemini") {
    if (!isSlow && spoken === "Hola, ¿qué tal? Me alegro mucho de verte." && v.demo) {
      const okDemo = await playLocalDemo(v, mySeq);
      if (okDemo || mySeq !== playSeq) return;
    }
    const wavB64 = await J.fetchGeminiAudio(spoken, v.voice, acc, isSlow);
    if (mySeq !== playSeq) return;
    if (wavB64) {
      const ck = `gem::${v.voice}::${acc}::${isSlow ? "s" : "n"}::${spoken}`;
      const ok = await playBufferOrHtml5(ck, b64ToAb(wavB64), "audio/wav", 1.0, mySeq);
      if (ok || mySeq !== playSeq) return;
    }
  }

  /* 2. 離線預錄神經語音 MP3（4,859 支雙口音音檔，Web Audio API 零卡頓播放，亦為 Gemini 速率滿時之無縫備援） */
  const idx = await loadAudioIndex();
  if (mySeq !== playSeq) return;
  const wantMx = acc === "mx";
  const cands = [...new Set([spoken, spoken.toLowerCase(), spoken.charAt(0).toUpperCase() + spoken.slice(1)])];
  const order = wantMx ? [true, false] : [false];
  for (const useMx of order) {
    const map = useMx ? (idx && idx.mx) : (idx && idx.files);
    if (!map) continue;
    for (const c of cands) {
      const h = await clipHash(c);
      if (mySeq !== playSeq) return;
      if (map[h]) {
        const ck = (useMx ? "mx:" : "es:") + h;
        const rel = resolveClipPath(h, idx, useMx);
        const ab = await fetchRelArrayBuffer(rel, ck);
        if (mySeq !== playSeq) return;
        if (ab) {
          const ok = await playBufferOrHtml5(ck, ab, "audio/mpeg", speed, mySeq);
          if (ok || mySeq !== playSeq) return;
        }
      }
    }
  }

  /* 3. 若在預錄極速模式遇到動態變位或個人筆記生字（不在預錄清單內），改用 Gemini 3.8 即時合成 */
  if (v.engine !== "gemini") {
    const gemVoice = wantMx ? "Zephyr" : "Kore";
    const wavB64 = await J.fetchGeminiAudio(spoken, gemVoice, acc, isSlow);
    if (mySeq !== playSeq) return;
    if (wavB64) {
      const ck = `gem::${gemVoice}::${acc}::${isSlow ? "s" : "n"}::${spoken}`;
      const ok = await playBufferOrHtml5(ck, b64ToAb(wavB64), "audio/wav", 1.0, mySeq);
      if (ok || mySeq !== playSeq) return;
    }
  }

  /* 4. 最終備援：瀏覽器原生西語語音 */
  if (mySeq === playSeq) J.speak(spoken, rate, opt);
};

/* 循序無縫播放多個音檔片段（Web Audio API 精準時間軸排程，徹底消除 0–1,000,000 數字與時間聽力停頓卡頓） */
J.saySeq = async (parts, rate, opt) => {
  if (!voiceOn || effVol() <= 0.001 || !Array.isArray(parts) || !parts.length) return;
  const mySeq = ++playSeq;
  stopAudio();
  const speed = (rate && rate < 0.85) ? 0.8 : 1.0;
  const acc = (opt && opt.accent) ? (opt.accent === "mx" ? "mx" : "es") : J.accent();
  const v = J.getVoice();

  /* 若選用 Gemini 3.8，整句自然合成數字與時間更流暢；失敗時自動無縫接軌離線預錄積木音檔 */
  if (v.engine === "gemini" && !J.load(VK, "")) {
    const fullText = parts.join(" ");
    const wavB64 = await J.fetchGeminiAudio(fullText, v.voice, acc, speed < 0.9);
    if (mySeq !== playSeq) return;
    if (wavB64) {
      const ck = `gem::${v.voice}::${acc}::${speed < 0.9 ? "s" : "n"}::${fullText}`;
      const ok = await playBufferOrHtml5(ck, b64ToAb(wavB64), "audio/wav", 1.0, mySeq);
      if (ok || mySeq !== playSeq) return;
    }
  }

  const idx = await loadAudioIndex();
  if (mySeq !== playSeq) return;
  const wantMx = acc === "mx";
  const items = await Promise.all(parts.map(async part => {
    const sp = toSpokenSpanish(part);
    const h = await clipHash(sp);
    if (!h || !idx) return null;
    for (const useMx of (wantMx ? [true, false] : [false])) {
      const rel = resolveClipPath(h, idx, useMx);
      if (!rel) continue;
      const ck = (useMx ? "mx:" : "es:") + h;
      const ab = await fetchRelArrayBuffer(rel, ck);
      if (ab) return { ck, ab };
    }
    return null;
  }));
  if (mySeq !== playSeq) return;
  if (items.some(x => !x)) {
    if (mySeq === playSeq) J.speak(parts.join(" "), rate, opt);
    return;
  }

  /* 正常倍速使用 Web Audio API 預解碼＋精準時間軸無縫排程（零斷訊、零爆音） */
  const ctx = getCtx();
  if (ctx && Math.abs(speed - 1.0) < 0.02) {
    const bufs = await Promise.all(items.map(it => decodeAudioBuffer(it.ck, it.ab)));
    if (mySeq !== playSeq) return;
    if (bufs.every(Boolean)) {
      let t = ctx.currentTime + 0.01;
      for (const buf of bufs) {
        const trimStart = buf.duration > 0.28 ? 0.022 : 0;
        const playDur = Math.max(0.05, buf.duration - trimStart);
        const src = ctx.createBufferSource(), gain = ctx.createGain();
        src.buffer = buf;
        const fadeOut = Math.min(0.012, playDur * 0.15);
        gain.gain.setValueAtTime(0.001, t);
        gain.gain.linearRampToValueAtTime(1.0, t + 0.005);
        if (playDur > fadeOut + 0.01) {
          gain.gain.setValueAtTime(1.0, t + playDur - fadeOut);
          gain.gain.linearRampToValueAtTime(0.001, t + playDur);
        }
        src.connect(gain); gain.connect(masterGain || ctx.destination);
        const entry = { src, gain };
        activeNodes.push(entry);
        src.onended = () => { activeNodes = activeNodes.filter(x => x !== entry); };
        src.start(t, trimStart);
        t += playDur + 0.032;
      }
      return;
    }
  }

  /* 慢速模式保留音高逐段播放 */
  for (const it of items) {
    if (mySeq !== playSeq) return;
    let url = clipBlobCache.get(it.ck);
    if (!url) { url = URL.createObjectURL(new Blob([it.ab], { type: "audio/mpeg" })); clipBlobCache.set(it.ck, url); }
    try { await playUrlHtml5(url, speed, mySeq); } catch (e) { break; }
  }
};
J.saySentence = (t, rate, opt) => J.say(t, null, t, rate, { ...(opt || {}), sentence: true });
J.sayWord = (w, rate, opt) => J.say(w.e, null, w.e, rate, opt);

/* 頂部多聲線選擇器（對標日檢站 .vpick，提供 4 款 Gemini 3.8 Flash TTS 男女聲 ＋ 2 款離線神經口音包） */
J.voicePickerHTML = () => `<div class="top-tools"><label class="vpick" title="切換西語發音模型（Gemini 3.8 Flash TTS 四聲線／離線預錄神經音檔）"><span aria-hidden="true">🎙️</span><select class="vpick-sel" aria-label="選擇西語語音聲線">${J.VOICES.map(v => `<option value="${v.id}"${v.id === curVoiceId ? " selected" : ""}>${J.esc(v.label)}</option>`).join("")}</select></label>${J.volControlHTML()}</div>`;
document.addEventListener("change", e => {
  const s = e.target.closest(".vpick-sel");
  if (!s) return;
  J.setVoiceId(s.value);
  const v = J.getVoice();
  J.toast(`已切換語音：${v.label}`);
  if (voiceOn) J.saySentence("Hola, ¿qué tal? Me alegro mucho de verte.");
});

J.voiceBtn = el => {
  const set = () => { const on = voiceOn && voiceVol > 0.001; el.textContent = "發音：" + (on ? `開 (${Math.round(voiceVol * 100)}%)` : "關"); el.setAttribute("aria-pressed", on); };
  voiceBtnSyncers.push(set);
  set(); el.addEventListener("click", () => { J.toggleVoice(); });
  const test = document.createElement("button"); test.type = "button"; test.className = "btn sm"; test.textContent = "試聽目前聲線";
  test.addEventListener("click", () => J.saySentence("Hola, ¿qué tal? Me alegro mucho de verte."));
  const sel = document.createElement("select"); sel.className = "voice-pick"; sel.setAttribute("aria-label", "裝置備援語音");
  const fill = () => {
    const vs = esVoices, want = J.load(VK, "");
    sel.innerHTML = `<option value="">使用上方主聲線（Gemini 3.8／預錄神經音檔）</option>` +
      vs.map(v => `<option value="${J.esc(v.name)}"${v.name === want ? " selected" : ""}>改用裝置語音：${J.esc(v.name.replace(/^Microsoft\s+/, ""))}（${J.esc(v.lang)}）</option>`).join("");
  };
  fill(); document.addEventListener("es-voices", fill);
  sel.addEventListener("change", () => { J.setVoice(sel.value); J.saySentence("Hola, ¿qué tal? Me alegro mucho de verte."); });
  el.after(test, sel);
};

/* word detail: 詞性說明＋例句（含播放鈕） */
J.posInfo = w => {
  const e = String(w.e || ""), r = String(w.r || "");
  const art = /^(el|la|los|las) /.exec(e);
  if (/^m\.pl/.test(r)) return "陽性名詞（複數）";
  if (/^f\.pl/.test(r)) return "陰性名詞（複數）";
  if (/^m\./.test(r)) return "陽性名詞" + (art ? "，冠詞 el／un" : "");
  if (/^f\./.test(r)) return "陰性名詞" + (art ? "，冠詞 la／una" : "");
  if (r === "v.") {
    const head = e.split(" ")[0];
    const refl = /se$/.test(head) && /(ar|er|ir|ír)se$/.test(head);
    const base = refl ? head.slice(0, -2) : head;
    const end = /ar$/.test(base) ? "-ar" : /(er)$/.test(base) ? "-er" : /(ir|ír)$/.test(base) ? "-ir" : "";
    return (refl ? "反身動詞" : "動詞") + (end ? `（${end} 動詞）` : "");
  }
  if (r === "adj.") return /o$/.test(e) ? "形容詞（陰性改 -a，複數加 -s）" : "形容詞";
  return { "adv.": "副詞", "loc.": "片語", "conj.": "連接詞", "prep.": "介系詞", "interj.": "感嘆詞", "num.": "數字", "pron.": "疑問詞／代名詞" }[r] || r;
};
J.wordDetail = (w, opt = {}) => `<div class="wd">
  <div class="wd-h">${J.mic(`data-say-es="${J.esc(w.e)}"`, "播放單字 " + w.e)}
    <span class="wd-e" lang="es">${J.esc(w.e)}</span><span class="tag">${J.esc(J.posInfo(w))}</span>${w.l ? `<span class="tag lv ${J.esc(w.l)}">${J.esc(w.l)}</span>` : ""}${w.bk ? `<span class="tag">${J.esc(w.bk)}</span>` : ""}</div>
  <p class="wd-m">${J.esc(w.m)}</p>
  ${w.n ? `<p class="wd-n">💡 ${J.esc(w.n)}</p>` : ""}
  ${w.x ? `<div class="wd-x">${J.mic(`data-say-es="${J.esc(w.x)}" data-sent="1"`, "播放例句")}
    <div><p class="es" lang="es">${J.esc(w.x)}</p><p class="zh">${J.esc(w.xz || "")}</p></div>
    <button type="button" class="btn sm" data-say="xs">慢速</button></div>` : ""}
  ${opt.extra || ""}</div>`;
J.bindDetail = (root, getWord) => root.addEventListener("click", e => {
  const b = e.target.closest("[data-say]"); if (!b || !root.contains(b)) return;
  const w = getWord(b); if (!w) return;
  if (b.dataset.say === "w") J.sayWord(w); else J.saySentence(w.x, b.dataset.say === "xs" ? 0.68 : undefined);
});

/* nav */
J.nav = active => {
  const items = [["index.html", "首頁"], ["books.html", "教材"], ["vocab.html", "單字"], ["grammar.html", "文法"], ["practice.html", "聽力排序"], ["exam.html", "考題專區"], ["dele.html", "DELE實戰"], ["news.html", "新聞"], ["plan.html", "計畫"]];
  const el = document.createElement("header"); el.className = "top";
  el.innerHTML = `<a class="brand" href="index.html"><span class="seal" lang="es">Ñ</span><span>西語 DELE B2 學習站</span></a>
  <nav class="nav" aria-label="主選單">${items.map(([h, t]) => `<a href="${h}"${h === active ? ' aria-current="page"' : ""}>${t}</a>`).join("")}</nav>
  ${J.voicePickerHTML()}`;
  const wrap = document.querySelector(".wrap");
  wrap.prepend(el);
  if (J.fish && J.fish.mount) J.fish.mount(el);
  setTimeout(J.srsPrompt, 400);
};

/* segmented control helper */
J.seg = (el, items, cur, onPick) => {
  el.innerHTML = items.map(([v, t]) => `<button type="button" data-v="${J.esc(v)}" aria-pressed="${String(v) === String(cur)}">${t}</button>`).join("");
  el.onclick = e => { const b = e.target.closest("button"); if (!b) return; J.$$("button", el).forEach(x => x.setAttribute("aria-pressed", x === b)); onPick(b.dataset.v); };
};

/* single-choice question renderer (supports post-answer Chinese glosses & clickable option inspection) */
J.mcq = cfg => {
  const { box } = cfg; let done = false, chosenIdx = -1, inspectIdx = -1;
  box.innerHTML = `<div class="prompt">${cfg.promptHTML}</div>
    <div class="opts ${cfg.long ? "long" : ""}" role="group" aria-label="選項">${cfg.options.map((o, i) => `<button type="button" class="opt ${cfg.jp ? "jp" : ""}" data-i="${i}"><kbd>${i + 1}</kbd><span class="opt-body"><span class="opt-main">${o}</span></span></button>`).join("")}</div>
    <div class="opt-detail" hidden aria-live="polite"></div>
    <div class="fb" hidden aria-live="polite"></div>`;
  const fb = J.$(".fb", box), det = J.$(".opt-detail", box);
  const openDetail = idx => {
    if (!cfg.optionDetail) return;
    if (inspectIdx === idx && !det.hidden) {
      det.hidden = true; inspectIdx = -1;
      J.$$(".opt", box).forEach(b => { b.classList.remove("inspecting"); b.setAttribute("aria-expanded", "false"); });
      return;
    }
    const html = cfg.optionDetail(idx, idx === cfg.answer, idx === chosenIdx);
    if (!html) return;
    inspectIdx = idx;
    det.innerHTML = html;
    det.hidden = false;
    J.$$(".opt", box).forEach((b, k) => { b.classList.toggle("inspecting", k === idx); b.setAttribute("aria-expanded", String(k === idx)); });
    cfg.onInspect && cfg.onInspect(idx);
  };
  det.addEventListener("click", e => {
    if (e.target.closest("[data-close-detail]")) {
      det.hidden = true; inspectIdx = -1;
      J.$$(".opt", box).forEach(b => { b.classList.remove("inspecting"); b.setAttribute("aria-expanded", "false"); });
    }
  });
  const choose = i => {
    if (done) return;
    done = true; chosenIdx = i;
    const ok = i === cfg.answer;
    const subs = typeof cfg.optionSub === "function" ? cfg.optionSub(ok, i) : cfg.optionSub;
    const hasInspect = typeof cfg.optionDetail === "function";
    J.$$(".opt", box).forEach((b, k) => {
      if (hasInspect) {
        b.classList.add("inspectable");
        b.setAttribute("aria-expanded", "false");
        b.title = k === cfg.answer ? "點擊聽發音與檢視本題正確答案詳解" : "點擊聽發音與檢視此錯誤選項的詳細中文意思與例句";
      } else {
        b.disabled = true;
      }
      if (k === cfg.answer) b.classList.add("ok");
      else if (k === i) b.classList.add("bad");
      const subText = Array.isArray(subs) ? subs[k] : "";
      const body = J.$(".opt-body", b);
      if (body && (subText || hasInspect)) {
        if (subText) {
          const sm = document.createElement("small");
          sm.className = "opt-sub";
          sm.textContent = (k === cfg.answer ? "✓ " : "✗ ") + subText;
          body.appendChild(sm);
        }
        if (hasInspect) {
          const ht = document.createElement("span");
          ht.className = "opt-hint";
          ht.textContent = k === i && !ok ? "🔍 點我看這題錯在哪・詳解" : "🔍 點看詳解與發音";
          body.appendChild(ht);
        }
      }
    });
    fb.hidden = false; fb.className = "fb " + (ok ? "ok" : "bad"); fb.innerHTML = cfg.feedback(ok, i);
    cfg.onAnswer && cfg.onAnswer(ok, i);
  };
  J.$(".opts", box).addEventListener("click", e => {
    const b = e.target.closest(".opt");
    if (!b) return;
    const idx = +b.dataset.i;
    if (!done) choose(idx);
    else if (cfg.optionDetail) openDetail(idx);
  });
  return { choose, inspect: openDetail, get done() { return done; } };
};
/* keyboard: 1-4 choose, Enter/→ next */
J.keys = (getQ, next) => document.addEventListener("keydown", e => {
  if (e.target.matches("input,select,textarea")) return; const q = getQ(); if (!q) return;
  if (/^[1-4]$/.test(e.key) && !q.done) q.choose(+e.key - 1);
  else if ((e.key === "Enter" || e.key === "ArrowRight") && q.done) { e.preventDefault(); next(); } });

/* matching board: pairs [{l:html, r:html, item}] */
J.match = (root, pairs, opt) => {
  opt = opt || {};
  root.innerHTML = `<div class="heads"><div>${opt.lh || "西文"}</div><div></div><div>${opt.rh || "中文意思"}</div></div>
   <div class="board"><svg class="lines" aria-hidden="true"></svg><div class="col l"></div><div class="col r"></div></div>
   <div class="win" hidden><p></p><div class="btns"><button type="button" class="btn p" data-a="next">再來一組</button><button type="button" class="btn" data-a="again">這組再玩一次</button></div></div>`;
  const board = J.$(".board", root), L = J.$(".l", root), R = J.$(".r", root), svg = J.$("svg", root), win = J.$(".win", root);
  let sel = null, matched = {}, miss = 0, flash = null;
  const ix = pairs.map((_, k) => k); let o; do { o = J.shuffle(ix); } while (ix.length > 1 && o.every((v, i) => v === ix[i]));
  L.innerHTML = pairs.map((p, k) => `<button type="button" class="mc ${opt.ljp === false ? "" : "jp"}" data-s="l" data-i="${k}">${p.l}</button>`).join("");
  R.innerHTML = o.map(k => `<button type="button" class="mc ${opt.rjp ? "jp" : ""}" data-s="r" data-i="${k}">${pairs[k].r}</button>`).join("");
  const pt = (el, side) => { const b = board.getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: (side === "l" ? r.right : r.left) - b.left, y: r.top + r.height / 2 - b.top }; };
  const draw = () => { let h = "";
    for (const i in matched) { const a = J.$(`[data-i="${i}"]`, L), b = J.$(`[data-i="${i}"]`, R); if (!a || !b) continue; const p = pt(a, "l"), q = pt(b, "r"), m = (p.x + q.x) / 2;
      h += `<path d="M${p.x} ${p.y} C${m} ${p.y} ${m} ${q.y} ${q.x} ${q.y}" fill="none" stroke="var(--ok)" stroke-width="3" stroke-linecap="round"/>`; }
    if (flash) { const p = pt(flash[0], "l"), q = pt(flash[1], "r"); h += `<path d="M${p.x} ${p.y} L${q.x} ${q.y}" fill="none" stroke="var(--bad)" stroke-width="3" stroke-dasharray="6 5" stroke-linecap="round"/>`; }
    svg.innerHTML = h; };
  if (window.ResizeObserver) new ResizeObserver(draw).observe(board);
  board.addEventListener("click", e => {
    const c = e.target.closest(".mc"); if (!c) return;
    opt.onCardClick && opt.onCardClick(pairs[+c.dataset.i], c.dataset.s);
    if (c.classList.contains("ok")) return;
    if (!sel || sel.dataset.s === c.dataset.s) { if (sel) sel.classList.remove("sel"); if (sel === c) { sel = null; return; } sel = c; c.classList.add("sel"); return; }
    const a = sel.dataset.s === "l" ? sel : c, b = sel.dataset.s === "l" ? c : sel; sel.classList.remove("sel"); sel = null;
    const p = pairs[+a.dataset.i];
    if (a.dataset.i === b.dataset.i) { a.classList.add("ok"); b.classList.add("ok"); matched[a.dataset.i] = 1; draw(); opt.onMatch && opt.onMatch(p, true, c.dataset.s);
      if (Object.keys(matched).length === pairs.length) { J.$("p", win).textContent = miss ? `完成！這組連錯 ${miss} 次。` : "全對，一次都沒連錯！"; win.hidden = false; opt.onDone && opt.onDone(miss); }
    } else { miss++; opt.onMatch && opt.onMatch(p, false, pairs[+b.dataset.i]); a.classList.add("bad"); b.classList.add("bad"); flash = [a, b]; draw();
      setTimeout(() => { a.classList.remove("bad"); b.classList.remove("bad"); flash = null; draw(); }, 650); }
  });
  win.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.a === "next") opt.next(); else { const m2 = J.match(root, pairs, opt); opt.again && opt.again(m2); } });
  return { reveal() { pairs.forEach((_, k) => matched[k] = 1); J.$$(".mc", root).forEach(c => c.classList.add("ok")); draw(); }, redraw: draw };
};

/* ---------- 魚堡（西文堡）自動同步與跨裝置雲端 SRS 橋接 ---------- */
const FISH_ENDPOINT = "https://pcarafriddjfkzkxrvhw.supabase.co/functions/v1/spanish-sync";
const FISH_ANON = "sb_publishable_pAtFJy33FOU21E3jnNAKOA_Oj1QmaUo";
const FISH_APP = "https://goldeeeefish.vercel.app";
const FK_CFG = "es.fish.v1";
const FK_DAY = "es.daily.v1";

function loadDaily() {
  const all = J.load(FK_DAY, {});
  const t = J.today();
  if (!all[t]) all[t] = { vocab: 0, vocabCorrect: 0, grammar: 0, grammarCorrect: 0, matchGroups: 0, news: 0, newsIds: [], planWeeks: [], studiedWords: [], studiedGram: [] };
  return { all, t, cur: all[t] };
}
function saveDaily(all) {
  const keys = Object.keys(all).sort().slice(-30);
  const slim = {}; keys.forEach(k => { slim[k] = all[k]; });
  J.save(FK_DAY, slim);
}
function fishToast(msg) {
  let el = document.querySelector(".fish-toast");
  if (!el) { el = document.createElement("div"); el.className = "fish-toast"; el.setAttribute("role", "status"); document.body.appendChild(el); }
  el.textContent = msg; el.hidden = false;
  clearTimeout(el._t); el._t = setTimeout(() => { el.hidden = true; }, 4200);
}

const fish = J.fish = {
  cfg: J.load(FK_CFG, { token: "" }),
  state: null,
  bar: null,
  busy: false,
  timer: null,
  captureUrlToken() {
    try {
      const sp = new URLSearchParams(location.search);
      const hp = new URLSearchParams((location.hash || "").replace(/^#/, ""));
      const tok = (sp.get("fish_sync") || hp.get("fish_sync") || "").trim();
      if (tok && tok.length >= 10) {
        this.cfg.token = tok;
        J.save(FK_CFG, this.cfg);
        if (history.replaceState) {
          sp.delete("fish_sync"); hp.delete("fish_sync");
          const qs = sp.toString() ? "?" + sp.toString() : "";
          const hs = hp.toString() ? "#" + hp.toString() : "";
          history.replaceState(null, "", location.pathname + qs + hs);
        }
        fishToast("🐟 已自動連結魚堡！達成今日目標會自動同步餵魚");
      }
    } catch (e) {}
  },
  async call(payload) {
    const r = await fetch(FISH_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", "apikey": FISH_ANON },
      body: JSON.stringify(payload)
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.error) throw new Error(j.error || ("連線失敗 " + r.status));
    return j;
  },
  daily() { return loadDaily().cur; },
  targets() { return (this.state && this.state.targets) || { dailyVocab: 20, dailyGrammar: 10, newsAuto: true, planAuto: true }; },
  reached(d) {
    const tg = this.targets();
    return (d.matchGroups || 0) >= 2 || d.vocab >= tg.dailyVocab || d.grammar >= tg.dailyGrammar || (tg.newsAuto && d.news >= 1) || (tg.planAuto && (d.planWeeks || []).length > 0);
  },
  exportCloud() {
    return {
      srs: J.srs ? J.srs.exportCompact() : {},
      gramSrs: J.gsrs ? J.gsrs.exportCompact() : {},
      wrong: J.wrongRaw(),
      gwrong: J.gwrongRaw(),
      planDone: J.planDoneRaw(),
      notes: J.notesRaw()
    };
  },
  applyCloud(cloud) {
    if (!cloud || typeof cloud !== "object") return false;
    let changed = false;
    if (J.srs && cloud.srs && J.srs.mergeRemote(cloud.srs)) changed = true;
    if (J.gsrs && cloud.gramSrs && J.gsrs.mergeRemote(cloud.gramSrs)) changed = true;
    if (cloud.wrong && mergeWrongStore(WK, cloud.wrong)) changed = true;
    if (cloud.gwrong && mergeWrongStore(GWK, cloud.gwrong)) changed = true;
    if (cloud.planDone && mergePlanStore(cloud.planDone)) changed = true;
    if (cloud.notes && mergeNotesStore(cloud.notes)) changed = true;
    if (changed) {
      try { window.dispatchEvent(new CustomEvent("es-cloud-sync")); } catch (e) {}
    }
    return changed;
  },
  scheduleCloudSync() {
    if (!this.cfg.token) return;
    clearTimeout(this.timer);
    this.timer = setTimeout(() => this.sync(false, "", false), 2500);
  },
  async refresh() {
    if (!this.cfg.token) { this.state = null; this.renderBar(); return; }
    try {
      const res = await this.call({ action: "status", token: this.cfg.token });
      this.state = res;
      if (res.todayLog) {
        const { all, cur } = loadDaily();
        cur.vocab = Math.max(cur.vocab || 0, res.todayLog.vocab || 0);
        cur.vocabCorrect = Math.max(cur.vocabCorrect || 0, res.todayLog.vocabCorrect || 0);
        cur.grammar = Math.max(cur.grammar || 0, res.todayLog.grammar || 0);
        cur.grammarCorrect = Math.max(cur.grammarCorrect || 0, res.todayLog.grammarCorrect || 0);
        cur.matchGroups = Math.max(cur.matchGroups || 0, res.todayLog.matchGroups || 0);
        cur.news = Math.max(cur.news || 0, res.todayLog.news || 0);
        cur.planWeeks = [...new Set([...(cur.planWeeks || []), ...(res.todayLog.planWeeks || [])])];
        saveDaily(all);
      }
      if (res.cloud) this.applyCloud(res.cloud);
      const hasLocal = (J.srs && Object.keys(J.srs.all()).length) || (J.gsrs && Object.keys(J.gsrs.all()).length) || Object.keys(J.wrong()).length || Object.keys(J.planDone()).length;
      if (hasLocal && (!res.cloud || !res.cloud.updatedAt)) {
        this.scheduleCloudSync();
      }
    } catch (e) {
      this.state = { error: e.message };
    }
    this.renderBar();
  },
  monthlySummary() {
    const ym = J.today().slice(0, 7);
    const all = J.load(FK_DAY, {});
    let mVocab = 0, mVOk = 0, mGram = 0, mGOk = 0, mNews = 0, mDays = 0;
    Object.entries(all).forEach(([k, v]) => {
      if (!k.startsWith(ym) || !v) return;
      const tot = (v.vocab || 0) + (v.grammar || 0);
      if (tot > 0 || (v.news || 0) > 0) mDays++;
      mVocab += v.vocab || 0; mVOk += v.vocabCorrect || 0;
      mGram += v.grammar || 0; mGOk += v.grammarCorrect || 0;
      mNews += v.news || 0;
    });
    const mTot = mVocab + mGram, mOk = mVOk + mGOk;
    const monthAcc = mTot ? Math.round((mOk / mTot) * 100) : 0;
    const vocabPct = mVocab ? Math.round((mVOk / mVocab) * 100) : 0;
    const sentPct = mGram ? Math.round((mGOk / mGram) * 100) : 0;
    const wrongList = Object.values(J.wrong() || {}).sort((a, b) => (b.c || 0) - (a.c || 0));
    const wrongSample = wrongList.slice(0, 6).map(w => w.e);
    const vSrs = J.srs ? J.srs.counts() : { due: 0, learning: 0, grad: 0, tomorrow: 0 };
    const gSrs = J.gsrs ? J.gsrs.counts() : { due: 0, learning: 0, grad: 0, tomorrow: 0 };
    const vBuckets = J.srs ? J.srs.buckets() : [0, 0, 0, 0, 0, 0, 0, 0];
    const gBuckets = J.gsrs ? J.gsrs.buckets() : [0, 0, 0, 0, 0, 0, 0, 0];
    const srsBuckets = vBuckets.map((v, i) => v + (gBuckets[i] || 0));
    return {
      ym, mVocab, mVOk, mGram, mGOk, mNews, mDays, mTot, mOk, monthAcc, vocabPct, sentPct,
      wrongCount: wrongList.length, wrongList, wrongSample,
      dueReview: vSrs.due + gSrs.due, vSrs, gSrs, srsBuckets,
      srsLearning: vSrs.learning + gSrs.learning,
      srsGrad: vSrs.grad + gSrs.grad
    };
  },
  renderReportCanvas(cv) {
    if (!cv) return;
    const sum = this.monthlySummary();
    cv.width = 640; cv.height = 420;
    const ctx = cv.getContext("2d");
    const rr = (x, y, rw, rh, r) => { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + rw, y, x + rw, y + rh, r); ctx.arcTo(x + rw, y + rh, x, y + rh, r); ctx.arcTo(x, y + rh, x, y, r); ctx.arcTo(x, y, x + rw, y, r); ctx.closePath(); };
    ctx.fillStyle = "#faf6f0"; ctx.fillRect(0, 0, 640, 420);
    ctx.fillStyle = "#b8121f"; ctx.fillRect(0, 0, 640, 64);
    ctx.fillStyle = "#ffffff"; ctx.font = '800 19px "Noto Sans TC",sans-serif';
    ctx.fillText(`西語 DELE B2 月度學習報告 ・ ${sum.ym.replace("-", " 年 ")} 月`, 20, 32);
    ctx.font = '600 11.5px "Noto Sans TC",sans-serif'; ctx.fillStyle = "rgba(255,255,255,.88)";
    ctx.fillText(`魚堡雲端同步圖卡 ・ 更新：${J.today()} ・ 本月練習 ${sum.mDays} 天 ・ 溫故知新畢業 ${sum.srsGrad} 筆`, 20, 51);
    const kpis = [
      { l: "本月答對率", v: sum.monthAcc + "%", s: `${sum.mOk}/${sum.mTot} 題`, c: "#11795a" },
      { l: "單字掌握度", v: sum.vocabPct + "%", s: `複習中 ${sum.vSrs.learning}・畢業 ${sum.vSrs.grad}`, c: "#b8121f" },
      { l: "文法熟悉度", v: sum.sentPct + "%", s: `複習中 ${sum.gSrs.learning}・畢業 ${sum.gSrs.grad}`, c: "#b8121f" },
      { l: "今日待複習", v: String(sum.dueReview), s: `錯字本 ${sum.wrongCount}・新聞 ${sum.mNews}`, c: sum.dueReview ? "#c22f3b" : "#11795a" }
    ];
    kpis.forEach((k, i) => {
      const x = 18 + i * 154, y = 76;
      rr(x, y, 146, 68, 10); ctx.fillStyle = "#ffffff"; ctx.fill(); ctx.strokeStyle = "#e6d9cb"; ctx.lineWidth = 1.5; ctx.stroke();
      ctx.fillStyle = "#6e5a52"; ctx.font = '700 11px "Noto Sans TC",sans-serif'; ctx.fillText(k.l, x + 10, y + 20);
      ctx.fillStyle = k.c; ctx.font = '800 21px sans-serif'; ctx.fillText(k.v, x + 10, y + 45);
      ctx.fillStyle = "#6e5a52"; ctx.font = '600 10px "Noto Sans TC",sans-serif'; ctx.fillText(k.s, x + 10, y + 60);
    });
    // 左卡：真實 8 階段 SRS 記憶漏斗分布圖
    rr(18, 156, 306, 228, 12); ctx.fillStyle = "#ffffff"; ctx.fill(); ctx.strokeStyle = "#e6d9cb"; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = "#2a1a17"; ctx.font = '800 13px "Noto Sans TC",sans-serif';
    ctx.fillText("📊 七次 SRS 真實記憶階段分布", 30, 179);
    const stages = ["初學", "1天", "2天", "3天", "7天", "14天", "21天", "畢業"];
    const colors = ["#b8121f", "#c9312a", "#d64e32", "#dc6d2f", "#c57c25", "#8a8532", "#478048", "#11795a"];
    const vals = sum.srsBuckets;
    const maxV = Math.max(1, ...vals);
    const gx = 30, gy = 200, gw = 282, gh = 132;
    const gap = 7, bw = (gw - gap * (stages.length - 1)) / stages.length;
    ctx.strokeStyle = "#f2ebe1"; ctx.lineWidth = 1;
    [0.25, 0.5, 0.75, 1].forEach(p => {
      const y = gy + gh - p * gh;
      ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke();
    });
    vals.forEach((v, i) => {
      const x = gx + i * (bw + gap);
      const h = v > 0 ? Math.max(8, (v / maxV) * (gh - 18)) : 3;
      const y = gy + gh - h;
      rr(x, y, bw, h, 5);
      ctx.fillStyle = v > 0 ? colors[i] : "#e6d9cb";
      ctx.fill();
      ctx.fillStyle = v > 0 ? "#2a1a17" : "#a08e84";
      ctx.font = '700 10px sans-serif';
      ctx.textAlign = "center";
      ctx.fillText(String(v), x + bw / 2, y - 4);
      ctx.fillStyle = i === 7 ? "#11795a" : "#6e5a52";
      ctx.font = i === 7 ? '700 10px "Noto Sans TC",sans-serif' : '600 9.5px "Noto Sans TC",sans-serif';
      ctx.fillText(stages[i], x + bw / 2, gy + gh + 14);
    });
    ctx.textAlign = "left";
    const totalTracked = sum.srsLearning + sum.srsGrad;
    ctx.fillStyle = totalTracked ? "#11795a" : "#6e5a52";
    ctx.font = '700 10.5px "Noto Sans TC",sans-serif';
    ctx.fillText(totalTracked ? `已納入 ${totalTracked} 筆（單字 ${sum.vSrs.learning + sum.vSrs.grad}・文法 ${sum.gSrs.learning + sum.gSrs.grad}）` : "第一次答對即自動排入 1→30 天七次複習", 30, 369);
    // 右卡：重點錯字本
    rr(336, 156, 286, 228, 12); ctx.fillStyle = "#ffffff"; ctx.fill(); ctx.strokeStyle = "#e6d9cb"; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = "#b8121f"; ctx.font = '800 13px "Noto Sans TC",sans-serif'; ctx.fillText("📝 西語重點錯字本（優先複習）", 348, 179);
    if (!sum.wrongList.length) {
      ctx.fillStyle = "#11795a"; ctx.font = '700 12px "Noto Sans TC",sans-serif'; ctx.fillText("太棒了！目前錯字本全清空 ✨", 348, 224);
    } else {
      sum.wrongList.slice(0, 7).forEach((w, i) => {
        const wy = 204 + i * 24;
        ctx.fillStyle = "#2a1a17"; ctx.font = '700 11.5px "Noto Sans TC",sans-serif';
        const label = `${w.e} — ${J.short(w.m || "").slice(0, 10)}`;
        ctx.fillText(label, 348, wy);
        ctx.fillStyle = "#b8121f"; ctx.textAlign = "right"; ctx.fillText(`錯 ${w.c || 1}`, 610, wy); ctx.textAlign = "left";
      });
    }
    ctx.fillStyle = "#6e5a52"; ctx.font = '600 10.5px "Noto Sans TC",sans-serif';
    ctx.fillText("🐟 魚堡西文長期目標結算圖卡 ・ 雲端同步 SRS・每月底自動結算成書", 20, 405);
  },
  reportDataUrl() {
    try { const cv = document.createElement("canvas"); this.renderReportCanvas(cv); return cv.toDataURL("image/jpeg", 0.76); } catch (e) { return ""; }
  },
  async sync(forceFeed = false, summary = "", includeReport = false) {
    if (!this.cfg.token || this.busy) return;
    this.busy = true; this.renderBar();
    const d = this.daily(), sum = this.monthlySummary();
    const sendImg = !!(forceFeed || includeReport || this.reached(d));
    const reportImg = sendImg ? this.reportDataUrl() : "";
    try {
      const res = await this.call({
        action: "sync",
        token: this.cfg.token,
        vocab: d.vocab || 0,
        vocabCorrect: d.vocabCorrect || 0,
        grammar: d.grammar || 0,
        grammarCorrect: d.grammarCorrect || 0,
        matchGroups: d.matchGroups || 0,
        news: d.news || 0,
        planWeeks: d.planWeeks || [],
        vocabReviewed: Math.max(d.vocab || 0, (d.studiedWords || []).length),
        wrongCount: sum.wrongCount,
        wrongSample: sum.wrongSample,
        mastery: {
          vocabPct: sum.vocabPct, sentPct: sum.sentPct, dueReview: sum.dueReview, monthAcc: sum.monthAcc,
          srsLearning: sum.srsLearning, srsGrad: sum.srsGrad, gramDue: sum.gSrs.due, gramGrad: sum.gSrs.grad
        },
        cloud: this.exportCloud(),
        reportImg,
        summary,
        forceFeed: !!forceFeed
      });
      this.state = res;
      if (res.cloud) this.applyCloud(res.cloud);
      if (res.fedNow) fishToast(res.message || "🎉 已自動同步餵食、SRS 與月報圖到魚堡！");
      else if (forceFeed || includeReport) fishToast(res.message || "已同步學習紀錄、雲端 SRS 與月報圖 ✓");
    } catch (e) {
      if (forceFeed || includeReport) fishToast("同步失敗：" + e.message);
    } finally {
      this.busy = false; this.renderBar();
    }
  },
  track(kind, data = {}) {
    const { all, cur } = loadDaily();
    const wasReached = this.reached(cur);
    let instant = false;
    if (kind === "vocab") {
      cur.vocab = (cur.vocab || 0) + 1;
      if (data.ok) cur.vocabCorrect = (cur.vocabCorrect || 0) + 1;
    } else if (kind === "grammar") {
      cur.grammar = (cur.grammar || 0) + 1;
      if (data.ok) cur.grammarCorrect = (cur.grammarCorrect || 0) + 1;
    } else if (kind === "matchGroup") {
      cur.matchGroups = (cur.matchGroups || 0) + 1;
      instant = true;
    } else if (kind === "studyWord" && data.key) {
      cur.studiedWords = Array.isArray(cur.studiedWords) ? cur.studiedWords : [];
      if (!cur.studiedWords.includes(data.key)) {
        cur.studiedWords.push(data.key);
        if (cur.studiedWords.length > 500) cur.studiedWords = cur.studiedWords.slice(-500);
        cur.vocab = (cur.vocab || 0) + 1;
        cur.vocabCorrect = (cur.vocabCorrect || 0) + 1;
      }
    } else if (kind === "studyGrammar" && data.id) {
      cur.studiedGram = Array.isArray(cur.studiedGram) ? cur.studiedGram : [];
      if (!cur.studiedGram.includes(data.id)) {
        cur.studiedGram.push(data.id);
        if (cur.studiedGram.length > 200) cur.studiedGram = cur.studiedGram.slice(-200);
        cur.grammar = (cur.grammar || 0) + 1;
        cur.grammarCorrect = (cur.grammarCorrect || 0) + 1;
      }
    } else if (kind === "news") {
      cur.newsIds = Array.isArray(cur.newsIds) ? cur.newsIds : [];
      if (data.id && !cur.newsIds.includes(data.id)) cur.newsIds.push(data.id);
      cur.news = Math.max((cur.news || 0) + (data.id ? 0 : 1), cur.newsIds.length);
      instant = true;
    } else if (kind === "plan" && data.week) {
      cur.planWeeks = [...new Set([...(cur.planWeeks || []), String(data.week)])];
      instant = true;
    }
    saveDaily(all);
    this.renderBar();
    if (!this.cfg.token) return;
    const nowReached = this.reached(cur);
    if (instant || (!wasReached && nowReached)) {
      clearTimeout(this.timer);
      this.sync(false, "", nowReached || instant);
    } else {
      clearTimeout(this.timer);
      this.timer = setTimeout(() => this.sync(false, "", false), 5000);
    }
  },
  finishStudy(summary) {
    if (!this.cfg.token) {
      fishToast("請先點「連結魚堡」貼上同步碼，即可背完自動餵魚！");
      this.openModal();
      return;
    }
    this.sync(true, summary || "", true);
  },
  isStudiedWord(k) { return (this.daily().studiedWords || []).includes(k); },
  isNewsRead(id) { return (this.daily().newsIds || []).includes(id); },
  mount(headerEl) {
    this.captureUrlToken();
    const bar = document.createElement("div");
    bar.className = "fish-bar";
    bar.setAttribute("aria-live", "polite");
    headerEl.insertAdjacentElement("afterend", bar);
    this.bar = bar;
    bar.addEventListener("click", e => {
      const b = e.target.closest("button[data-fa]");
      if (!b) return;
      const act = b.dataset.fa;
      if (act === "modal") this.openModal();
      else if (act === "sync") this.sync(true);
    });
    this.renderBar();
    if (this.cfg.token) this.refresh();
  },
  renderBar() {
    if (!this.bar) return;
    const d = this.daily(), tg = this.targets(), st = this.state;
    const pills = `<span class="fish-pills">
      <span class="fish-pill ${(d.matchGroups || 0) >= 2 ? "done" : ""}">連連看 ${d.matchGroups || 0}/2 組</span>
      <span class="fish-pill ${d.vocab >= tg.dailyVocab ? "done" : ""}">單字 ${d.vocab}/${tg.dailyVocab}</span>
      <span class="fish-pill ${d.grammar >= tg.dailyGrammar ? "done" : ""}">文法 ${d.grammar}/${tg.dailyGrammar}</span>
      ${d.news ? `<span class="fish-pill done">新聞 ${d.news} 篇</span>` : ""}
      ${(d.planWeeks || []).length ? `<span class="fish-pill done">計畫 W${d.planWeeks.join(",")}</span>` : ""}
    </span>`;
    if (!this.cfg.token) {
      this.bar.className = "fish-bar";
      this.bar.innerHTML = `<span class="fish-brand">🐟 魚堡同步</span>${pills}
        <span class="fish-acts"><button type="button" class="btn sm p" data-fa="modal">連結魚堡</button><a class="btn sm" href="${FISH_APP}" target="_blank" rel="noopener">開啟魚堡</a></span>`;
      return;
    }
    const fed = st && st.fedToday;
    const gName = st && st.goal ? (st.goal.fishName || st.goal.title) : "西文堡";
    const statusTxt = this.busy ? "同步中…" : (st && st.error) ? "⚠️ 連線異常" : fed ? "✓ 今日已自動餵魚" : (this.reached(d) ? "🎯 已達標" : "☁️ 雲端已連線");
    this.bar.className = "fish-bar " + (fed ? "fed" : "on");
    this.bar.innerHTML = `<span class="fish-brand">🐟 ${J.esc(gName)} <span class="tag">${statusTxt}</span></span>${pills}
      <span class="fish-acts"><button type="button" class="btn sm p" data-fa="sync" ${this.busy ? "disabled" : ""}>立即同步</button><button type="button" class="btn sm" data-fa="modal">設定</button><a class="btn sm" href="${FISH_APP}" target="_blank" rel="noopener">回魚堡</a></span>`;
  },
  openModal() {
    let ov = document.querySelector(".fish-modal");
    if (ov) ov.remove();
    const st = this.state, sum = this.monthlySummary();
    ov = document.createElement("div");
    ov.className = "fish-modal";
    ov.innerHTML = `<div class="fish-sheet" role="dialog" aria-modal="true" aria-label="魚堡同步設定">
      <h3>🐟 連結魚堡（西文堡自動同步）</h3>
      <p>貼上在 <b>魚堡 App → 西語學習站連動</b> 複製的「同步碼」，之後在這裡練單字、文法、讀新聞或勾選計畫達標時，會自動跨裝置同步 <b>七次 SRS、錯字本、週計畫</b> 與月報圖到魚堡！</p>
      <p style="font-size:13px;background:var(--bg,#faf6f0);padding:8px 10px;border-radius:10px">本月答對率 <b>${sum.monthAcc}%</b>・單字掌握 <b>${sum.vocabPct}%</b>・文法熟悉 <b>${sum.sentPct}%</b><br>SRS 複習中 <b>${sum.srsLearning}</b>・溫故知新畢業 <b>${sum.srsGrad}</b>・錯字本 <b>${sum.wrongCount}</b> 字</p>
      ${st && st.goal ? `<p style="color:var(--ok);font-weight:600">目前綁定：${J.esc(st.goal.title)}（已餵 ${st.goal.passCount}/${st.goal.total} 次・🐚 ${st.shells || 0}）</p>` : ""}
      ${st && st.error ? `<p style="color:var(--bad);font-weight:600">${J.esc(st.error)}</p>` : ""}
      <input type="text" id="fish-tok-in" value="${J.esc(this.cfg.token || "")}" placeholder="貼上魚堡同步碼（es_...）" autocomplete="off">
      <div class="btns">
        <button type="button" class="btn p" id="fish-tok-save">儲存並連線</button>
        ${this.cfg.token ? `<button type="button" class="btn" id="fish-rep-sync">📊 傳送月報圖</button>` : ""}
        <button type="button" class="btn" id="fish-rep-dl">📥 下載月報圖</button>
        ${this.cfg.token ? `<button type="button" class="btn" id="fish-tok-clear">解除連結</button>` : ""}
        <a class="btn" href="${FISH_APP}" target="_blank" rel="noopener">打開魚堡</a>
        <button type="button" class="btn" id="fish-tok-close">關閉</button>
      </div>
    </div>`;
    document.body.appendChild(ov);
    ov.addEventListener("click", e => { if (e.target === ov) ov.remove(); });
    ov.querySelector("#fish-tok-close").onclick = () => ov.remove();
    const rs = ov.querySelector("#fish-rep-sync");
    if (rs) rs.onclick = () => { this.sync(true, "", true); ov.remove(); };
    const rd = ov.querySelector("#fish-rep-dl");
    if (rd) rd.onclick = () => { const cv = document.createElement("canvas"); this.renderReportCanvas(cv); const a = document.createElement("a"); a.href = cv.toDataURL("image/png"); a.download = `dele-report-${sum.ym}.png`; a.click(); };
    ov.querySelector("#fish-tok-save").onclick = async () => {
      const tok = ov.querySelector("#fish-tok-in").value.trim();
      if (!tok || tok.length < 10) { fishToast("請貼上完整的魚堡同步碼"); return; }
      this.cfg.token = tok; J.save(FK_CFG, this.cfg);
      await this.refresh();
      if (this.state && !this.state.error) { fishToast("🐟 成功連結魚堡！"); ov.remove(); }
      else fishToast("連線失敗：" + ((this.state && this.state.error) || "請檢查同步碼"));
    };
    const clr = ov.querySelector("#fish-tok-clear");
    if (clr) clr.onclick = () => { this.cfg.token = ""; this.state = null; J.save(FK_CFG, this.cfg); this.renderBar(); fishToast("已解除魚堡連結"); ov.remove(); };
  }
};
})();
