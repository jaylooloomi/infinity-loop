現在 INFINITY 自主萃取出的研究方法，可以進一步嘗試表達成：

> **測、差、拆、猜、辨、驗、修、合。**

這八個字是我根據兩次實驗結果提出的新候選口訣，尚未獨立測試。

| 底層操作 | 科學研究 | 商業     | 學習     | 程式設計 |
| ---- | ---- | ------ | ------ | ---- |
| 測    | 觀察現象 | 了解需求   | 測試程度   | 重現問題 |
| 差    | 找異常  | 找市場落差  | 找知識缺口  | 比較輸出 |
| 拆    | 控制變量 | 拆解成本   | 拆解概念   | 隔離模組 |
| 猜    | 提出假設 | 提出方案   | 建立理解   | 推測原因 |
| 辨    | 區分理論 | 比較方案   | 區分概念   | 定位錯誤 |
| 驗    | 執行實驗 | 市場測試   | 實際練習   | 執行測試 |
| 修    | 修正模型 | 修正產品   | 修正理解   | 修復程式 |
| 合    | 整合理論 | 整合商業模式 | 建立知識體系 | 系統整合 |

如果再把它轉換為程式：
```python
def explore(problem, knowledge, budget):

    while budget.available():

        observation = observe(problem)
        difference = compare(observation, knowledge)

        parts = decompose(difference)
        hypotheses = generate(parts)

        experiment = distinguish(hypotheses)
        evidence = verify(experiment)

        knowledge = update(knowledge, evidence)

    return integrate(knowledge)
```

我認為接下來真正值得研究的是這些操作能否被繼續拆解、合併，以及它們在不同問題中的必要性。
