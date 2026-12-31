# 原理庫 · Principles library

[候選公式與留出測試](../README.zh-TW.md#principles) · [English index](../README.md#principles) · [日本語](../README.ja.md#principles) · [한국어](../README.ko.md#principles) · [研究流程](../skills/find-rules/SKILL.md)

`candidates.json` 保存四語口訣和衡量方式。`studies/*.json` 保存各次獨立研究的條件、來源、資料指紋、適用範圍、反例與結果。候選口訣與測得的規則分開記錄。新研究用新 ID，舊結果留存。

## 重現公開案例

在 repo 根目錄使用 Python 3.9+，無需額外套件或模型。下載一次後可離線重跑。

```bash
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/datasets/airquality.csv -o /tmp/airquality.csv
python3 principles/airquality.py /tmp/airquality.csv > /tmp/nyc.json
python3 skills/find-rules/scripts/rules.py evaluate /tmp/nyc.json
python3 skills/find-rules/scripts/rules.py publish /tmp/nyc.json --id nyc-air-1973
python3 skills/find-rules/scripts/rules.py check
```

資料來自 [R airquality](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html)。153 天排除 37 天臭氧缺值。以 1973 年 5–7 月的 61 天選出條件「當日最高溫高於 82°F」，用來判別當日平均臭氧是否超過 50 ppb。8–9 月共 55 天，命中 48 天。永遠猜未超標命中 38 天。第 97 筆等 7 天構成反例。切點由程式探索，50 ppb 是研究設定。這只描述同期關聯，不能推論高溫造成臭氧升高或當作預報。應用其他年份和地點做複驗。

## 資料格式

One JSON object per study. All metadata and example locators below are illustrative. Supply real source records for evaluation.

```json
{
  "domain": "Domain",
  "target": "Observed event when y equals 1",
  "scope": "Population and time window",
  "method": "Source fields, exclusions, coding, units and split",
  "limits": "Biases and possible confounders",
  "sources": {"src": "https://example.org/data.csv"},
  "cases": [
    {"source":"src","id":"row1","group":"period1","split":"train","x":{"v":2.5},"y":0},
    {"source":"src","id":"row2","group":"period2","split":"test","x":{"v":8.0},"y":1}
  ]
}
```

Use stable public HTTPS sources without credentials or query strings. A locator is a source URL plus row ID. Each group belongs to one split. All records need the same finite numeric features and an integer 0 or 1 outcome. Use only public metadata. The helper cannot certify authenticity, independence or absence of label leakage. The researcher checks those separately.

The first implementation searches single-feature thresholds in both directions. It sorts each predictor and scans distinct boundaries with at least five cases and at least floor(10% of training rows) per side. Ties keep the first rule in sorted feature and threshold order. Minimums of 30 train and 20 test are input checks only. Training must have both classes. Majority ties predict 0.

- `observed-gain` means higher accuracy on both splits than the fixed training-majority prediction.
- `no-gain` includes ties and inconsistent gains. `inconclusive` marks a single-class test.
- Wins and losses compare predictions on the same held-out records. Up to five misses are listed. No significance, causal or replication claim follows from a status. Avoid accuracy alone for highly imbalanced outcomes.

`evaluate` prints the card without writing. `publish` computes it again and writes the same result plus the indexes. Use `sync` to regenerate the marked blocks after editing the library, then `check` to detect drift. Keep other README content outside the markers. Run one publisher at a time. Do not commit private data or raw source dumps.
