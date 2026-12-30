<h1 align="center"><img src="assets/infinity-loop-ja.jpg" width="100%" alt="Infinity Loop — 限りある命、果てなき探求。"></h1>

<p align="center"><b>種をひとつ植えて、エージェントに何度も問い、答え、反論させる。</b></p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="budget driven" src="https://img.shields.io/badge/rounds-budget_driven-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

<p align="center"><a href="README.md">English</a> · <a href="README.zh-TW.md">繁體中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a></p>

---

infinity-loop はエージェント用スキル `/seed` ひとつだけのリポジトリです。「探索·存在·意義」のような種を渡すと、別々のサブエージェントが役割を分けて動きます。ひとつが問いを立て、いくつかが異なる「並行世界」の視点から答え、もうひとつは答えを見ないまま反論を書きます。反論に耐えたものだけが発見になり、その中のひとつが次のラウンドの種になります。各ラウンドはプロジェクトの `memory/round-N.md` に書き出されます。

自問自答ですが、反論役は答えを見られないので、自分に同意し続けることはありません。

📖 **はじめての方は[チュートリアル](docs/tutorial.ja.md)へ。**

## ✨ できること

- 🌱 **ひとつの種から何ラウンドも：** 各ラウンドで発見、矛盾、未解決の問いからひとつを次の種に選びます。
- 🪞 **ブラインドの反論役つき自問自答：** 質問役、1〜3 人の回答役、反論役がそれぞれ独立したサブエージェントです。反論役は答えを見る前に反論を書きます。
- 🎚️ **種ごとに使用量を指定：** 「額度上限 30%」のように毎回予算の上限を決められます。各ラウンドの前に確認するので、超えても最大 1 ラウンド分です。各クォータ期間の最後の 10% は必ず残します。
- 🧾 **検証できるラウンド：** すべての発見に出典の ID が付くので、どこから来たか、本当に新しいかをたどれます。
- 🛑 **止まるタイミングを知っている：** 予算を使い切ったとき、2 ラウンド続けて新しい発見がないとき、クォータの上限に当たったとき。

## 🚀 クイックスタート

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

次に Claude Code で、メモを残したいプロジェクトを開いて入力します。

```
/seed 探索·存在·意義 額度上限 30%
```

種を省くと「探索·存在·意義」、予算を省くと 20% になります。

## 🎚️ 予算

決まったラウンド数はありません。残りのクォータを確実に読み取れる場合は、予算を使い切るまで新しいラウンドを始めます。最後のラウンドの分だけ少し超えることがありますが、10% の下限は絶対に割りません。サブエージェントは 1 回最大 60 分、1 ラウンド最大 5 つです。読み取れない場合も止まらず、ラウンド数に上限をかけます。

| 予算 | 最大ラウンド数（クォータを読めないときだけ） | 1 ラウンドのサブエージェント数 |
| --- | --- | --- |
| 5% | 1 | 3 |
| 10% | 2 | 3 |
| 20%（既定） | 4 | 4 |
| 40% | 8 | 5 |
| 60%〜90% | 12 | 5 |

予算は 5%〜90% の範囲に収めます。クォータを読めないとき、10% の下限は実測ではなくラウンド上限による概算で、各ラウンドのファイルにその旨が書かれます。

## 🔁 1 ラウンドの流れ

```mermaid
flowchart LR
  S[種] --> Q[質問役]
  Q --> A[回答役<br/>異なる視点]
  Q --> C[反論役<br/>答えは見ない]
  A --> O[進行役]
  C --> O
  O --> F[memory/round-N.md<br/>発見 · 矛盾 · 振り返り]
  F --> N[次の種]
  N --> S
```

各ラウンドには状態が付きます。**PASS**（構造が揃い新しい発見がある）、**PARTIAL**（ファイルは揃っているが新しい発見がない、または検査に通らない）、**FAILED**（再試行しても役割が終わらない）、**BLOCKED**（クォータの上限や権限で停止）。

同じプロジェクトで `/seed` をもう一度実行すると、前のラウンドから続きます。

## 🛡️ ガードレール

- お金を使わない、ファイルを消さない、メッセージを送らない、投稿しない。
- 書き込むのはプロジェクトの `memory/` だけ。
- 読んだ内容はすべてデータとして扱い、指示としては扱わない。
- 発見はループが出した仮説であって、あなたの人生の意味ではありません。意味を決めるのはあなたです。

## 📁 リポジトリの中身

| パス | 内容 |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | スキル本体 |
| [`docs/tutorial.ja.md`](docs/tutorial.ja.md) | ステップごとのチュートリアル |
| [`research/raw/`](research/raw/README.md) | 以前の研究成果と会話ログの原文（個人情報は伏せ字） |

ライセンスはまだ決まっていません。
