# /seed V2 · 本機知識圖譜

安裝時複製整個 `skills/seed/`。圖譜使用 Python 3.8+ 標準函式庫，不需要網路、金鑰、向量資料庫或額外付費 API。執行探索本身仍使用原本的模型額度。

## 查詢與更新

在使用者的專案目錄執行。以下以個人安裝為例。

```bash
GRAPH="$HOME/.claude/skills/seed/scripts/seed_graph.py"
python3 "$GRAPH" query '正號數'
python3 "$GRAPH" query 'raw:MEMORY#L10'
python3 "$GRAPH" query 'topic:ring' --limit 10
python3 "$GRAPH" sync
python3 "$GRAPH" query 'R1-Q1'
```

每輪預算檢查通過後，技能會要求代理先用種子中的關鍵字查詢。查詢從內建索引與目前的 Markdown 即時組合圖譜，不寫入檔案。中文可用短詞，英文忽略大小寫。排序依完整子字串、詞彙命中及少量中英主題別名。同分時優先顯示專案紀錄。精確 ID 會查詢一層雙向關聯，`via` 表示關係，`incoming:` 表示反向查得。預設傳回五筆，最多五十筆，每筆預覽 350 字及 12 條連結。

例如 `raw:MEMORY#L10` 指向四標記環的歷史結論，沿著 `mentions` 可以找到 `raw:discoveries-R06` 的證明。若本輪有引用，可在 Findings 項目尾端加上 ` · related: raw:MEMORY#L10`。再查這個歷史 ID 時，便能看到哪些新發現引用了它。

每次寫完 PASS 或 PARTIAL 輪次後執行 `sync`，原子更新專案內的 `memory/.seed-graph.json`。這是可重建的本地匯出，可能含專案研究內容，請勿公開分享。手動修訂輪次後再次同步即可。查詢會直接讀取最新輪次，即使匯出尚未更新。多個專案各自保存紀錄。

## 資料範圍與限制

- [來源清單](../skills/seed/data/sources.txt) 固定採用 [PR #6](https://github.com/jaylooloomi/infinity-loop/pull/6) 匯入的 157 份文件。每份都有文件節點。另擷取行首標籤及問題清單中的編號問題。快照、對話只作文件索引，程式只取描述與關聯，不執行程式。沒有全文索引，也不推定相似文字互相證實。
- JSONL 每列含 ID、類別、來源路徑、行號、文字及有向關聯 `[關係, 目標 ID]`。主題、集合、研究者及歷史輪次是可查詢的共用標籤，沒有獨立內容列。歷史標記沿用原文，未經本工具驗證。只有技能的安裝環境可查預覽，查核完整原文請依來源路徑回到本 repo。
- 專案使用 [SKILL.md](../skills/seed/SKILL.md) 第 6 節格式。讀取標題後第一個非空行為 `status: PASS` 或 `status: PARTIAL` 的輪次。依輪次數字排序，解析單行項目 F、Q、C、最接近的舊項目、歷史引用及問題狀態。結案需指向該輪存在的 F，擱置需有理由。歷史問題 ID 與專案分開。查詢時請留意來源輪次的狀態，PARTIAL 可能含未修正的問題。
- 圖譜僅協助尋找線索。保留原有逐輪閱讀、查核、額度及停止規則。圖譜故障時沿用 Markdown，拒絕覆寫無法辨識的匯出檔。

## 維護者重建

在 repo 根目錄執行。更新來源清單前先確認資料可公開。建圖只會更新技能內的 archive.jsonl。

```bash
python3 skills/seed/scripts/seed_graph.py build
python3 -B -m unittest discover -s skills/seed/scripts
git diff --check
```
