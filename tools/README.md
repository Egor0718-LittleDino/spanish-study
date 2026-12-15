# 西語 DELE B2 學習站資料

`web/spanish/data/*.json` 由這裡的原始檔產生：

- `vocab_extra_src.py`：A1／A2 單字與 B1／B2 補充字（`西文|詞性|中文|例句|例句中文|補充說明`），先載入，同字以先出現者為準
- `vocab_src.py`：原本的 B1／B2 主題單字（`西文|詞性|中文`）
- `examples_src.py`：`vocab_src.py` 每個字的例句與補充說明；缺例句時 build 會失敗
- `grammar_src.py`：B1／B2 文法條目、句型填空、易混辨析
- `grammar_a_src.py`：A1／A2 文法條目與句型填空
- `build_data.py`：產生 vocab／grammar／plan／meta.json（不會覆蓋 news.json）

31 週計畫：第 1–4 週 A1、5–8 週 A2、9–16 週 B1、17–24 週 B2、25–30 週 DELE 模擬、31 週考試週。

```bash
python3 fish-app/tools/spanish/build_data.py
```
