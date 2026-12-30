# /seed 知識圖譜

<p><a href="graph.md">English</a> · <b>繁體中文</b> · <a href="graph.ja.md">日本語</a> · <a href="graph.ko.md">한국어</a></p>

`/seed` 會替自己的輪次建一份小小的本機圖譜，讓後面的輪次找得到前面的發現、還沒結案的題，以及每輪接了哪一題。只用 Python 3.8 以上的標準函式庫，不需要網路、金鑰、向量資料庫或付費 API。探索本身照樣用你的模型額度。

## 預設：只看你自己的輪次

預設只讀這個專案 `memory/` 裡的輪次檔。第 1 輪只從種子出發，不讀任何舊結論；從第 2 輪起，每輪查的是這個專案自己已經寫下的東西。

skill 裡另外附了一份舊研究的索引：[`research/raw/`](../research/raw/) 全部 297 份文件（之前 Project INFINITY 的輪次和筆記，以及其他匯入的資料）。除非你在口令裡加 `含舊資料`（或 `with archive`），否則不會打開：

```
/seed 探索·存在·意義 含舊資料 額度上限 30%
```

這個開關只對那一次有效。每個輪次檔都會寫 `archive: off` 或 `archive: on`。

## 指令

在你的專案資料夾裡執行。以個人安裝為例：

```bash
GRAPH="$HOME/.claude/skills/seed/scripts/seed_graph.py"
python3 "$GRAPH" query '意義'               # 只查你自己的輪次
python3 "$GRAPH" query 'R1-Q1'              # 查一個項目和它前後的關聯
python3 "$GRAPH" sync                       # 更新 memory/.seed-graph.json
python3 "$GRAPH" query --archive 'raw:MEMORY#L10'   # 只有開了舊資料才用
python3 "$GRAPH" sync --archive
```

查詢會直接讀最新的輪次檔，即使匯出檔還沒更新。預設回傳 5 筆，最多 50 筆。查精確 ID 時會列出兩個方向的關聯：`via` 是關係名稱，`incoming:` 表示是別的項目指向它。`picked_up` 關聯表示某一輪接了前面哪一題。主題標籤只有開了舊資料才會貼。

每輪寫完 PASS 或 PARTIAL 後執行 `sync`，原子更新 `memory/.seed-graph.json`。這個檔可以重建，也可能含你的研究內容，請不要公開分享。遇到認不得的檔，它不會覆寫。

## 演化圖

`sync` 也會寫 `memory/evolution.html`，一份不連任何外部資源的離線頁面。用 `--lang zh-TW`、`ja`、`ko` 或 `en` 選標籤語言。內容有種子路徑和被放棄的候選、`## Values & goals` 怎麼變、目標、價值和重新定義、被接、擱置和結案的題、換方向，以及每一項的來源檔。執行為什麼停（例如達到輪數上限）會標在最後一輪。不是它寫的 `evolution.html` 不會被覆寫。

## 它讀什麼

- **輪次檔：** 標題後第一行是 `status: PASS` 或 `status: PARTIAL` 的檔。讀 F、Q、C、G、V、D 項目、`## Values & goals`、`## Next seed` 裡選中和候選的種子、一行換方向的紀錄、`closest earlier`、`related: raw:…` 引用（只有開了舊資料才保留）、結案和擱置的題，以及 `## Picked up`（`picked up R1-Q2` 或 `none · why: …`）。
- **舊資料（開關打開才讀）：** [`sources.txt`](../skills/seed/data/sources.txt) 裡每份文件一個節點，另外擷取 `[FACT]` 這類標籤行和編號問題。對話和快照只索引標題，程式不執行。舊資料的標籤是原作者的說法，這個工具沒有驗證。
- 圖譜只幫忙找線索。Markdown 輪次檔才是準，/seed 的其他規則全部照舊。

## 重建（維護者）

在 repo 根目錄執行。新資料列進清單前，先確認可以公開。

```bash
ls research/raw | grep -v '^README.md$' | sed 's#^#research/raw/#' | LC_ALL=C sort > skills/seed/data/sources.txt
python3 skills/seed/scripts/seed_graph.py build
python3 -B -m unittest discover -s skills/seed/scripts
git diff --check
```
