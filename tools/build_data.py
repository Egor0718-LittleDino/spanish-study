import json, datetime, os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = lambda n: open(os.path.join(here, n), encoding='utf-8').read()
# vocab：A1–A2 與 B 級補充先載入（同字以先出現者為準），再載入原本的 B1–B2，最後合併例句
T = []
def t(l, w, name, s): T.append((l, w, name, [x.strip() for x in s.strip().split("\n") if x.strip()]))
exec(src('vocab_extra_src.py'))
EXTRA_B = {x[2] for x in T if x[0] in ('B1', 'B2')}
exec(src('vocab_src.py').replace("T = []\ndef t(", "def _unused_t("))
exec(src('examples_src.py'))
exec(src('grammar_src.py'))
exec(src('grammar_a_src.py'))
exec(src('topics_src.py'))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..", "web", "spanish", "data")
LV = ["A1", "A2", "B1", "B2"]
TOPICS = []
t_seen = set()
for cat, lv, rows in TOPICS_RAW:
  for r in rows:
    p = r.split('|')
    e, pos, m, x, xz = p[0], p[1], p[2], p[3], p[4]
    n = p[5] if len(p) > 5 else ""
    if e in t_seen: continue
    t_seen.add(e)
    o = {"e": e, "r": pos, "m": m, "l": lv, "t": cat, "x": x, "xz": xz}
    if n: o["n"] = n
    TOPICS.append(o)
# 同一週內：原本的 B 級主題排前面，補充主題（續）排後面
order = {x[2]: i + (10000 if x[2] in EXTRA_B else 0) for i, x in reversed(list(enumerate(T)))}
V = []; seen = set(); missing = []
for l, w, name, rows in sorted(T, key=lambda x: (LV.index(x[0]), x[1], order[x[2]])):
  for r in rows:
    p = r.split('|'); e, pos, m = p[0], p[1], p[2]
    if e in seen: continue
    seen.add(e)
    x, xz, n = (p[3], p[4], p[5] if len(p) > 5 else "") if len(p) >= 5 else EX.get(e, ("", "", ""))
    if not x: missing.append(e)
    o = {"e": e, "r": pos, "m": m, "l": l, "w": w, "c": name, "x": x, "xz": xz}
    if n: o["n"] = n
    V.append(o)
if missing: sys.exit("缺例句：" + "、".join(missing))
cards = []; cnt = {k: 0 for k in LV}
for l, w, c, p, m, k, es, zh in C:
  cnt[l] += 1; cards.append({"id": f"{l}-G{cnt[l]:02d}", "l": l, "c": c, "p": p, "m": m, "k": k, "es": es, "zh": zh, "w": str(w)})
cloze = {k: [] for k in LV}
for l, q, h, a, gi in Z:
  cloze[l].append({"q": q, "hint": h, "a": a, "g": cards[gi - 1]["id"]})
contrast = [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in X]
G = {"cards": cards, "cloze": cloze, "contrast": contrast}
PH = [(4, "P1 入門：A1 基礎"), (8, "P2 初級：A2 生活溝通"), (16, "P3 中級：B1 打底"), (24, "P4 中高級：B2 單字與虛擬式"), (30, "P5 衝刺：DELE B2 模擬與弱點"), (31, "考試週")]
tn = [x[2] for x in sorted(T, key=lambda x: (LV.index(x[0]), x[1], order[x[2]]))]
start = datetime.date(2026, 12, 7); W = []
for n in range(1, 32):
  s = start + datetime.timedelta(days=7 * (n - 1)); e = s + datetime.timedelta(days=6)
  ph = next(t for lim, t in PH if n <= lim)
  themes = sorted({v["c"] for v in V if v["w"] == n}, key=tn.index)
  vn = sum(1 for v in V if v["w"] == n)
  g = [c["id"] for c in cards if c["w"] == str(n)]
  if n <= 8:
    td = "Todaii 先看標題與圖片，認出學過的字就好；每週挑 1 篇跟著念" if n <= 4 else "每週讀 2–3 篇 Todaii 簡單新聞，把認得的字圈出來"
    duo = "每天 1–2 課（A1–A2 主線，跟讀發音）"
  elif n <= 24:
    td = "每天在 Todaii 讀 1 篇西語新聞，把生字加入單字本" if n <= 16 else "每天讀 1 篇 Todaii 一般新聞，摘要 3 句西文"
    duo = "每天 1 課（維持連勝，當聽讀暖身）"
  elif n <= 30:
    mock = {25: "閱讀理解（Prueba 1）", 26: "聽力理解（Prueba 2）", 27: "寫作（Prueba 3：信件＋評論文）", 28: "口說（Prueba 4：獨白＋對話＋圖片）", 29: "全套模擬考（計時）", 30: "錯題總複習＋口說演練"}[n]
    td = f"DELE 模擬：{mock}；Todaii 每天 1 篇"; duo = "每天 1 課（維持連勝）"
  else:
    td = "考前調整作息；考試日以 Instituto Cervantes 公告為準"; duo = "輕量複習"
  W.append({"n": n, "s": s.isoformat(), "e": e.isoformat(), "ph": ph, "v": "、".join(themes) if themes else ("錯字本＋全部單字複習" if n > 24 else ""), "vn": str(vn), "g": g, "duo": duo, "td": td})
M = {"vocab": {k: sum(v["l"] == k for v in V) for k in LV}, "grammar": cnt, "cloze": sum(len(x) for x in cloze.values()), "contrast": len(contrast), "topics": len(TOPICS), "news_days": 0, "news_words": 0, "news_latest": "", "weeks": len(W)}
os.makedirs(out, exist_ok=True)
for name, obj in [("vocab", V), ("topics", TOPICS), ("grammar", G), ("plan", W), ("meta", M)]:
  json.dump(obj, open(os.path.join(out, name + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
if not os.path.exists(os.path.join(out, "news.json")):
  json.dump([], open(os.path.join(out, "news.json"), "w", encoding="utf-8"))
print(M)
