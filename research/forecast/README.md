# 下一季會是勝多敗少嗎？ · Baseball replay

[資料來源](https://github.com/vincentarelbundock/Rdatasets/blob/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/Lahman/Teams.csv) · [比較設計與原始提示](protocol.md) · [逐題結果](scores.csv) · [A 原始回答](A.txt) · [B 原始回答](B.txt)

採用 Lahman Teams 例行賽紀錄，以 franchID 跨年配對。預測目標是下一季勝場多於敗場，平手算否。兩個同模型新 Agent 各讀一次相同的 480 筆訓練資料和 90 筆匿名題目，每筆給前一年勝率、得分、失分與分差，打亂順序並遮蔽隊名、年份和結果。B 多收到從 1,274 個候選中選出的規則「上季勝率超過 51.55% 就猜是」。1999–2014 年為訓練目標季，2015–2017 年另做初步驗證（60/90）。兩個 Agent 都沒有拿到初驗結果。

| 方法 | 2019 | 2022 | 2025 | 合計 | 正確率 |
|---|---:|---:|---:|---:|---:|
| A 原生 AI | 27 | 20 | 23 | 70/90 | 77.78% |
| B 同模型加規律 | 27 | 20 | 24 | 71/90 | 78.89% |
| C 執行規律 | 24 | 21 | 23 | 68/90 | 75.56% |
| D 沿用上季勝負類別 | 25 | 21 | 22 | 68/90 | 75.56% |
| E 一律猜訓練多數類別 | 15 | 16 | 15 | 46/90 | 51.11% |

B 相對 A 淨增 1 題。兩組僅在第 9、25、33 題分歧，B 改對前兩題、改錯第三題。配對雙側精確 McNemar p=1。純規則與沿用上季同分，較 A 少對 2 題。沒有足夠證據支持穩定提升。球隊重複且同季賽果相關，僅三季、一次模型抽樣。公開資料可能進入預訓練，使用事後彙整的歷史資料，沒有逐年當時版本。回測無法替代事前登記，亦未測得各組實際 token 成本。此處沒有驗證任何干預策略。

## Replay

From the repository root, download the pinned CSV once. Run the scorer in a scratch directory. It rebuilds the rule, checks the masked packet digest, replays the saved model answers and records all 90 rule forecasts in a temporary ledger before settling them. The CSV persists. No new AI call is made.

```bash
ROOT=$PWD
WORK=$(mktemp -d)
cd "$WORK"
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/Lahman/Teams.csv -o teams.csv
python3 -B "$ROOT/research/forecast/replay.py" teams.csv score
diff -u "$ROOT/research/forecast/scores.csv" scores.csv
```
