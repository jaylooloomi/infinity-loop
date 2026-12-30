# Burn Token to Build

**把剩餘 AI 額度變成可驗證、可複用的成果，而不是無止境的對話。**

[English](README.md) · [架構](docs/architecture.md) · [Agent-Reach](docs/agent-reach.md) · [開發待辦](docs/todo.md) · [Prompt 索引](archive/prompts/README.md) · [通用 Prompt](archive/prompts/template.md)

當人把注意力留給真正需要人的事情，Agent 可以在清楚的預算與授權內自主完成開發、測試、研究及改善，最後交付能驗收的成果。不要為了消耗額度而製造工作。

## 核心價值
1. **結果優先**：用測試、基準、可重現的證據確認增量，不以 Token 數或檔案數衡量價值。
2. **自主執行**：使用者一次提供目標、工作區、授權、上限與驗收條件；Agent 自己處理可逆步驟，只在必須決策時詢問。
3. **可停止、續跑及回復**：分批平行執行，互不覆寫，定期存 Checkpoint；到達額度、時間、成本或權限門檻立即停止。**每個適用的額度週期至少保留總額的 10%**，提前預留執行中任務與收尾消耗；額度不明就停止，不能猜測或燒完。
4. **獨立驗收**：先固定基準與獨立測試，禁止以降低門檻、修改測試或假造結果宣稱成功。
5. **累積複利**：留下可重用的程式、測試、基準、Skill 及研究，而非只有聊天紀錄。

## 核心功能（規劃）
- 低／中／重工作量分級及預算控制。
- 調度多 Agent、隔離工作區、任務所有權、Checkpoint、可重現驗收。
- 可選接入 Agent-Reach，從近期公開討論發現專案；核對來源、熱門證據及授權後，建立自己的良性原型或合理的相容整合。
- Windows、macOS、Linux 能力偵測及 Agent/執行環境介面，支援符合權限的本機或沙盒環境。
- 最終交付成果、真實測試證據與限制；不要求人逐次閱讀例行工作報告。

**目前狀態：** 本倉庫為 README、架構、規格及可複製 Prompt 的初版，尚無實作的排程器、跨平台 Runtime、Agent-Reach 安裝、爬取、驗收引擎或自動執行。Prompt 是供現有 Agent 使用的指令，非可執行程式。

## 研究素材

先前的研究成果和對話紀錄原文放在 [`research/raw/`](research/raw/README.md)，放檔前請先看裡面的規則。

## Prompt 資料庫

> **已封存（2026-12-30）。** 8 份 Prompt（L01–L02、M01–M02、H01–H04）、通用模板與索引已原封不動移到 [`archive/prompts/`](archive/prompts/README.md)，保留參考，不再維護。

每一個可執行的長 Prompt 都有自己的 Markdown 檔案，不塞進 README。先從[總索引](archive/prompts/README.md)依工作量、場景、產出及前置條件挑選，或直接看 [Low](archive/prompts/low/README.md)、[Medium](archive/prompts/medium/README.md)、[Heavy](archive/prompts/heavy/README.md) 專屬索引，再打開對應的完整 Prompt 複製使用。

## 如何開始
1. 閱讀 [AGENTS.md](AGENTS.md) 與 [架構](docs/architecture.md)。
2. 選取下方一項，或填寫 [通用 Prompt](archive/prompts/template.md)。
3. 指定工作區、允許工具、時限、使用量及成本上限、可測驗收條件。
4. 讓 Agent 在隔離工作區執行；先固定基準、獨立測試及安全邊界。
5. 完成後只看可用成果、驗收證據、失敗原因及續跑位置。部署、公開、對外寫入、付費或登入依明確授權，不默認允許。

| 工作量（相對） | 使用情境 | 可複製範本 |
| --- | --- | --- |
| Low | 小範圍、低風險 | [測試覆蓋](archive/prompts/low/test-coverage.md)、[文件驗證](archive/prompts/low/doc-verification.md) |
| Medium | 需要比較實測與迭代 | [效能優化](archive/prompts/medium/benchmark-optimization.md)、[Skill 演進](archive/prompts/medium/skill-evolution.md) |
| Heavy | 多來源／獨立任務／大量驗收 | [熱門 Reddit 專案發現與原型](archive/prompts/heavy/viral-projects.md)、[歷史回放](archive/prompts/heavy/historical-replay.md)、[遊戲模擬](archive/prompts/heavy/game-simulation.md)、[跨平台整合](archive/prompts/heavy/cross-platform-integration.md) |

分級是相對工作範圍，不是已測量的 Token 保證。Agent-Reach 為可選依賴，詳細來源、通路與限制見[說明](docs/agent-reach.md)。

## 安全界線
不預設對外發文、部署、付費 API、登入帳戶、取得憑證或執行陌生程式；禁止讀取私人或無關資料。固定依賴版本、先查來源及授權，避免複製未授權程式、圖片、影音或貼文。只在合理、安全、合法的範圍內做原型。此私有文件倉庫並未授予整個專案新的散布授權；第三方授權另行遵守。
