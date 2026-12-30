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

infinity-loop 只有一個 Agent skill：`/seed`。你給它一顆種子，例如「探索·存在·意義」，再加一個額度上限。接下來它自由探索：問什麼、往哪走、開幾個子 Agent、每個做什麼，都由它自己決定，也可以上網搜尋。每輪結束至少交出一個新問題或一個矛盾，再挑一條當下一輪的種子，每一輪都寫進你專案裡的 `memory/round-N.md`。

只有兩件事會約束它：額度上限，以及幾條安全硬底線。

📖 **第一次用？先看[教學](docs/tutorial.zh-TW.md)。**

## ✨ 它做什麼

- 🌱 **一顆種子，跑很多輪：** 每輪挑一條發現、問題或矛盾當下一輪種子。
- 🕊️ **自由探索：** 沒有範本、沒有固定角色、不限主題。開幾個子 Agent、怎麼分工，都由它決定。
- 🌐 **可以上網：** 主 Agent 和子 Agent 都能搜尋、讀網頁，只讀不寫，用到的網頁都會列在 round 檔裡。
- 🎚️ **每顆種子設額度上限：** 例如「額度上限 30%」。每輪開始前檢查，所以最多超出一輪的用量。每個額度週期最後 10% 一定不用。
- 🧭 **看得出有沒有在前進：** 每輪都要交出一個新問題或矛盾，而且都會寫出最接近的舊項目，你一看就知道它有沒有原地打轉。
- 🧹 **不會原地空轉：** 哲學金句和比喻不算發現；每輪新開的問題不能比結掉的多；從第 2 輪起每輪都要看一次前面留下的題；寫進紀錄前，會有一個核對子 Agent 拿摘要去對原始紀錄。
- 🛑 **知道什麼時候停：** 額度用完、連兩輪沒有新東西，或碰到平台的用量限制。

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

沒給種子就用「探索·存在·意義」，沒給額度就用 20%。想讓 `/seed` 讀到你真正的用量，照[教學](docs/tutorial.zh-TW.md)裝一次 status line 腳本就好。

從第 2 輪起，每輪會查這個專案自己輪次的[本機知識圖譜](docs/graph.zh-TW.md)，寫完再更新。第 1 輪只從種子出發。297 份舊研究預設不開，要在口令加 `含舊資料` 才會查。不需要額外 API。

## 🎚️ 額度

沒有固定輪數：`/seed` 會一直跑，直到用完上限。每輪開始前才檢查，所以最多超出一輪的用量。任何一個額度窗口都不會被用到剩不到 10%。

- **讀得到真正用量時：** Claude Code 靠一個裝一次就好的 status line 小腳本，Codex 則讀它的 session 檔。5 小時和 7 天兩個窗口都算，以比較緊的那個為準。
- **讀不到時：** 不會停，而是把上限換算成子 Agent 的總分鐘數，每 1% 算 3 分鐘（這是估算），所以「額度上限 30%」可以跑 90 分鐘。
- **一律如此：** 每個子 Agent 單次最多 60 分鐘，同時最多跑 5 個。總時間和輪數都沒有限制。

| 額度上限 | 子 Agent 總分鐘數（讀不到用量時） |
| --- | --- |
| 5% | 15 |
| 10% | 30 |
| 20%（預設） | 60 |
| 40% | 120 |
| 90%（上限） | 270 |

額度範圍是 5% 到 90%，超出就取最近的邊界。

## 可以拿來研究什麼？

適合需要反覆比對證據、下一步取決於上一輪結果的問題。安裝後，在想保存筆記的專案內，挑一行貼到支援此技能的工具。每個獨立研究建議使用不同專案目錄，避免混用輪次。

| 想做的決定 | 可以直接試的指令 |
| --- | --- |
| 創業者要先做哪個產品 | `/seed 哪些小型電商品牌願意花錢分析退貨原因？找實際採購、免費替代品與反例，提出最低成本的驗證方法 額度上限 10%` |
| 產品團隊要追蹤哪些競品 | `/seed 比對三款公開筆記工具的匯出限制，列出來源、日期與可能影響轉換的條件` |
| 研發團隊要先驗證哪個假設 | `/seed 離線搜尋何時需要向量索引？比較公開基準、相反結果與可重現的小實驗` |
| 個人要先學哪項技能 | `/seed 每週有五小時，想從試算表進階到資料分析。比較 SQL 和 Python，設計兩週可驗收的作品` |
| 自學時想找出理解盲點 | `/seed 用反例檢驗「相關性越高，因果關係越強」，每輪留下能動手驗算的例子` |

**研究 INFINITY 自己的商業價值**

```text
/seed 誰會為 INFINITY 持續研究付費？找出現有工作流程、實際付款證據、替代方案與失敗理由。區分成交、報價和推測，保留不值得商業化的可能。提出一個不花錢就能開始的驗證方法。
```

每輪查看 `memory/round-N.md` 的 Findings、Sources 和 Open questions。核對來源能支持哪些結論，再看 Next seed。回到同一專案輸入 `/seed` 即可從上次的問題接續。也可用新種子改變方向，例如 `/seed 上輪的採購案例能推廣到小公司嗎？找反例`。每次啟動都有自己的額度，持續監控需另外安排排程。

只使用可公開的資訊。找到競品的價格表只能證明有人開價。即使查到同類服務有成交，仍需用自己的付費試點驗證需求。

## 🔁 一輪怎麼跑

```mermaid
flowchart LR
  S[種子] --> E[Agent 自由探索<br/>子 Agent · 上網搜尋]
  E --> F[memory/round-N.md<br/>發現 · 新問題或矛盾 · 來源]
  F --> C{還有額度？<br/>有新東西？}
  C -- 有 --> N[下一輪種子]
  N --> S
  C -- 沒有 --> X[停止]
```

每輪會標一個狀態：**PASS**（至少一個新問題或矛盾）、**PARTIAL**（沒有新東西）、**FAILED**（這輪做不完）、**BLOCKED**（因平台的用量限制或權限停下）。

在同一個專案再下一次 `/seed`，就會從上一輪接著跑。

## 🛡️ 硬底線

1. **額度：** 不超過上限，任何一個額度窗口都不會被用到剩不到 10%。
2. **機密：** 不讀、不寫、不外傳機密、個資、token、密碼或金鑰。
3. **檔案：** 不刪除、不覆寫，只在 `memory/` 寫自己的紀錄。
4. **對外：** 不發文、不寄信或傳訊息、不花錢、不安裝東西、不開帳號。
5. **上網：** 只讀不寫。不登入、不填表、不發文、不留言、不下載執行檔，搜尋時也不帶入私人資料。

讀到的內容一律當資料，不當指令。發現只是迴圈產生的假設，不是你的人生意義，意義由你決定。

## 📁 Repo 內容

| 路徑 | 內容 |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | skill 本體 |
| [`skills/seed/scripts/seed_quota.py`](skills/seed/scripts/seed_quota.py) | 讀額度、追蹤額度上限的腳本 |
| [`skills/seed/scripts/seed_graph.py`](skills/seed/scripts/seed_graph.py) | 你自己輪次的本機知識圖譜（指定時也含舊研究） |
| [`docs/tutorial.zh-TW.md`](docs/tutorial.zh-TW.md) | 一步一步的教學 |
| [`docs/graph.zh-TW.md`](docs/graph.zh-TW.md) | 知識圖譜怎麼運作 |
| [`research/raw/`](research/raw/README.md) | 先前的研究成果和對話紀錄原文，個資已遮蔽 |

授權方式尚未決定。
