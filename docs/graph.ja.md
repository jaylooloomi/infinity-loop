# /seed ナレッジグラフ

<p><a href="graph.md">English</a> · <a href="graph.zh-TW.md">繁體中文</a> · <b>日本語</b> · <a href="graph.ko.md">한국어</a></p>

`/seed` は自分のラウンドを小さなローカルグラフにまとめ、後のラウンドが前の発見、未解決の問い、各ラウンドが引き受けた問いを見つけられるようにします。Python 3.8 以上の標準ライブラリだけを使い、ネットワーク、キー、ベクトルデータベース、有料 API は不要です。探索そのものは通常どおりモデルのクォータを使います。

## 既定：自分のラウンドだけ

既定では、このプロジェクトの `memory/` にあるラウンドファイルだけを読みます。ラウンド 1 は種だけから始まり、以前の結論は読みません。ラウンド 2 からは、このプロジェクトがすでに書いたものを検索します。

スキルには以前の研究の索引も入っています。[`research/raw/`](../research/raw/) の 297 件すべて（以前の Project INFINITY のラウンドとメモ、その他の取り込み資料）です。コマンドに `含舊資料`（または `with archive`）を入れない限り、開きません。

```
/seed 探索·存在·意義 含舊資料 額度上限 30%
```

このスイッチはその実行にだけ効きます。各ラウンドファイルには `archive: off` か `archive: on` が書かれます。

## コマンド

プロジェクトのフォルダで実行します。個人インストールの例：

```bash
GRAPH="$HOME/.claude/skills/seed/scripts/seed_graph.py"
python3 "$GRAPH" query 'meaning'            # 自分のラウンドだけ
python3 "$GRAPH" query 'R1-Q1'              # 1 項目と前後のつながり
python3 "$GRAPH" sync                       # memory/.seed-graph.json を更新
python3 "$GRAPH" query --archive 'raw:MEMORY#L10'   # スイッチを入れたときだけ
python3 "$GRAPH" sync --archive
```

検索はエクスポートが古くても最新のラウンドファイルを直接読みます。既定で 5 件、最大 50 件を返します。正確な ID を指定すると両方向のつながりを返します。`via` は関係の名前、`incoming:` はほかの項目からそれを指すつながりです。`picked_up` のつながりは、あるラウンドが前のどの問いを引き受けたかを示します。トピックのタグはスイッチを入れたときだけ付きます。

`sync` は PASS か PARTIAL のラウンドを書いた後に実行し、`memory/.seed-graph.json` を安全に書き換えます。このファイルは作り直せますが、研究内容を含むことがあるので公開しないでください。見覚えのないファイルは上書きしません。

## 進化マップ

`sync` は `memory/evolution.html` も書きます。外部リソースを使わないオフラインのページです。ラベルの言語は `--lang zh-TW`、`ja`、`ko`、`en` で選びます。種の道のりと見送った候補、`## Values & goals` の変化、目標・価値・再定義、引き受け・保留・解決した問い、方向転換、各項目の出典ファイルを示します。止まった理由（ラウンド数の上限に到達など）は最後のラウンドに表示されます。自分が書いていない `evolution.html` は上書きしません。

## 読むもの

- **ラウンドファイル：** タイトルの次の行が `status: PASS` か `status: PARTIAL` のファイル。F・Q・C・G・V・D 項目、`## Values & goals`、`## Next seed` の選んだ種と候補、1 行の方向転換、`closest earlier`、`related: raw:…` の引用（スイッチを入れたときだけ保持）、解決済み・保留の問い、`## Picked up`（`picked up R1-Q2` または `none · why: …`）を読みます。
- **以前の研究（スイッチを入れたときだけ）：** [`sources.txt`](../skills/seed/data/sources.txt) の文書ごとに 1 ノード、さらに `[FACT]` などのタグ行と番号付きの問い。会話とスナップショットはタイトルだけを索引し、スクリプトは実行しません。ラベルは原著者の主張で、このツールは検証していません。
- グラフは手がかり探しの補助です。正しいのは Markdown のラウンドファイルで、/seed のほかのルールはすべてそのままです。

## 作り直し（メンテナー向け）

リポジトリのルートで実行します。新しい資料を一覧に加える前に、公開してよいか確認してください。

```bash
ls research/raw | grep -v '^README.md$' | sed 's#^#research/raw/#' | LC_ALL=C sort > skills/seed/data/sources.txt
python3 skills/seed/scripts/seed_graph.py build
python3 -B -m unittest discover -s skills/seed/scripts
git diff --check
```
