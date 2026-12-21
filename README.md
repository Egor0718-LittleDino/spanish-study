# 西語 DELE 學習站（spanish-study）— A1 → C1 全方位系統化平台

比照魚堡日檢學習站（`jlpt-study`）與印尼語學習站（`indonesian-study`）打造的全方位西班牙語學習平台，完整整合三本官方 DELE 備考教材（**Edelsa DELE A1**、**Edelsa DELE B2 新版**、**NUEVO DELE C1**），涵蓋 **1,309 個 A1–C1 核心與教材單字**、**121 筆 DELE 專題**、**94 條 A1–C1 文法**、**30 題 A1/B2/C1 寫作與口說實戰**、**Gemini 3.8 Flash TTS 4 聲線 ＋ 4,254 段西班牙／拉美雙口音預錄神經語音 MP3**。

- **魚堡內建站**：<https://goldeeeefish.vercel.app/spanish/>
- **GitHub Pages 備用站**：<https://egor0718-littledino.github.io/spanish-study/>

## 核心頁面一覽（8 大模組）

| 頁面 | 功能亮點 |
|---|---|
| `index.html` 首頁 | 2027 DELE 倒數、本週任務卡、**5 步今日學習動線（Daily Quest）**、**七次精熟系統 × CEFR A1–C1 五級掌握單字量儀表板** |
| `books.html` 教材 | **DELE 分級教材精讀（A1 / B2 / C1 三冊・19 單元）**：含每單元文法／文體攻略、西班牙 vs. 拉美區域用語對照、可點擊雙口音語音範例句與單元單字展開 |
| `vocab.html` 單字 | **1,309 核心與教材詞彙（A1–C1）＋ 121 筆 DELE 專題 ＋ 個人「我的筆記（`#notes`）」**、**7 種模式**（連連看／西選中／中選西／例句填空／聽音選字／動詞 6 人稱表＋選擇＆手打重音特訓／單字區）、今日新字 25 字防爆量節奏提示 |
| `grammar.html` 文法 | **94 條系統文法（A1–C1）**、99 題句型填空、意思配對、**26 題 B2/C1 高頻易混辨析**，全面納入七次 SRS 與錯題本 |
| `practice.html` 聽力排序 | **90 句核心語序特訓（LCS 逐字糾錯）**、**0–100 萬數字／年份／時間聽力**、**西班牙／拉美雙口音句子聽寫（Dictado）** |
| `dele.html` DELE 實戰 | **30 題 DELE 分級寫作（Prueba 3）與口說（Prueba 4）工作坊**（A1 6 題＋B2 16 題＋C1 8 題）：倒數計時器、各級字數檢核、一鍵插入高分句型、評分自檢表與神經語音範文 |
| `news.html` 新聞 | **8 篇精選 B1/B2 西語新聞語音報導**（0.75×–1.5× 倍速、進度拖拉、西班牙／拉美雙口音、**🎧 一鍵盲聽模式**）＋ Todaii 西語新聞打卡 |
| `plan.html` 計畫 | **31 週系統化讀書計畫**（A1 → A2 → B1 → B2 → DELE 模擬與 C1 衝刺），跨裝置雲端打勾同步 |

## 語音、記憶與雲端引擎

- **Gemini 3.8 Flash TTS 四聲線 ＋ 預錄雙口音神經語音（共 6 種可選聲音）**：
  - ✨ 雲端 Gemini 3.8 Flash TTS（`Kore` 西班牙女聲、`Orus` 西班牙男聲、`Zephyr` 拉美女聲、`Charon` 拉美男聲），附 4 支本地錄音室試聽 WAV 與 IndexedDB 持久快取。
  - ⚡ 離線預錄神經語音（**4,254 段獨立 MP3**：🇪🇸 `es-ES-ElviraNeural` 3,956 段 ＋ 🇲🇽 `es-MX-DaliaNeural` 298 段），Web Audio API 零爆音無縫播放，全數通過 `ffmpeg` 解碼與波形稽核。
- **雙軌七次間隔複習（`srs.js`）**：單字＋文法依第 `1 / 2 / 3 / 7 / 14 / 21 / 30` 天自動排程，滿 7 次畢業至「溫故知新」。
- **魚堡跨裝置雲端同步（`spanish-sync`）**：自動合併七次 SRS、錯字本、文法錯題本、個人筆記本與 31 週計畫，並產出 8 階段 SRS 月度學習報告圖卡。

## 本機預覽

```bash
python -m http.server 8000
# 開啟 http://localhost:8000
```
