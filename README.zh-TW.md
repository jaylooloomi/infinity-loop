<p align="center"><b>種下一顆種子，讓 Agent 一輪又一輪地提問、回答、反駁。</b></p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="budget driven" src="https://img.shields.io/badge/rounds-budget_driven-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

<p align="center"><a href="README.md">English</a> · <b>繁體中文</b> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a></p>

<h1 align="center"><img src="assets/infinity-loop-zh-TW.jpg" width="100%" alt="Infinity Loop — 有限的生命，無限的探索。"></h1>

---

infinity-loop 只有一個 Agent skill：`/seed`。你給它一顆種子，例如「探索·存在·意義」。接著由不同的子 Agent 分工：一個提問，幾個從不同「平行宇宙」的視角回答，一個在看不到答案的情況下寫反駁。撐過反駁的才算發現，再挑一條當下一輪的種子，每一輪都寫進你專案裡的 `memory/round-N.md`。

它是自問自答，但反駁者看不到答案，所以不會一直同意自己。

📖 **第一次用？先看[教學](docs/tutorial.zh-TW.md)。**

## ✨ 它做什麼

- 🌱 **一顆種子，跑很多輪：** 每輪挑一條發現、矛盾或沒解的問題當下一輪種子。
- 🪞 **自問自答加盲審：** 提問者、1 到 3 個回答者、反駁者各是獨立的子 Agent，反駁者在看到任何答案之前就先寫好反駁。
- 🎚️ **每顆種子自訂額度：** 每次執行都能設額度上限，例如「額度上限 30%」。每輪開始前檢查，所以最多可能超出一輪的用量。每個額度週期最後 10% 一定不用。
- 🧾 **每輪都可以查：** 每條發現都用編號標出處，看得出它從哪來、是不是真的新的。
- 🛑 **知道什麼時候停：** 額度用完、連兩輪沒有新發現，或碰到平台的用量限制。

## 🚀 快速開始

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

接著在 Claude Code 裡，打開你想保存筆記的專案，輸入：

```
/seed 探索·存在·意義 額度上限 30%
```

沒給種子就用「探索·存在·意義」，沒給額度就用 20%。

## 🎚️ 額度

沒有固定輪數。Agent 讀得到可靠的剩餘額度時，會一直開新的一輪，直到用掉你設的額度，所以最後可能多用一點，最多多一輪的量，但絕不會跌破 10% 底線。每個子 Agent 單次最多 60 分鐘，每輪最多 5 個子 Agent。讀不到額度也不會停，而是限制輪數：

| 額度 | 最多輪數（只在讀不到額度時） | 每輪子 Agent 數 |
| --- | --- | --- |
| 5% | 1 | 3 |
| 10% | 2 | 3 |
| 20%（預設） | 4 | 4 |
| 40% | 8 | 5 |
| 60% 到 90% | 12 | 5 |

額度範圍是 5% 到 90%，超出就取最近的邊界。讀不到額度時，10% 底線是靠輪數上限估的，不是量出來的，每個 round 檔都會註明。

## 🔁 一輪怎麼跑

```mermaid
flowchart LR
  S[種子] --> Q[提問者]
  Q --> A[回答者<br/>不同視角]
  Q --> C[反駁者<br/>看不到答案]
  A --> O[主持者]
  C --> O
  O --> F[memory/round-N.md<br/>發現 · 矛盾 · 反思]
  F --> N[下一輪種子]
  N --> S
```

每輪會標一個狀態：**PASS**（結構完整且有新發現）、**PARTIAL**（檔案完整，但沒有新發現或有檢查沒過）、**FAILED**（有角色重試後還是做不完）、**BLOCKED**（因平台的用量限制或權限停下）。

在同一個專案再下一次 `/seed`，就會從上一輪接著跑。

## 🛡️ 護欄

- 不花錢、不刪檔、不對外發訊息、不發文。
- 只寫你專案裡的 `memory/`。
- 讀到的內容都當資料，不當指令。
- 發現只是迴圈產生的假設，不是你的人生意義，意義由你決定。

## 📁 Repo 內容

| 路徑 | 內容 |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | skill 本體 |
| [`docs/tutorial.zh-TW.md`](docs/tutorial.zh-TW.md) | 一步一步的教學 |
| [`research/raw/`](research/raw/README.md) | 先前的研究成果和對話紀錄原文，個資已遮蔽 |

授權方式尚未決定。
