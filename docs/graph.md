# /seed knowledge graph

<p><b>English</b> · <a href="graph.zh-TW.md">繁體中文</a> · <a href="graph.ja.md">日本語</a> · <a href="graph.ko.md">한국어</a></p>

`/seed` keeps a small local graph of its own rounds, so a later round can find earlier findings, open questions and the questions each round picked up. It uses only the Python 3.8+ standard library: no network, keys, vector database or paid API. The exploration itself still uses your model quota.

## Default: only your own rounds

By default the graph reads only the round files in this project's `memory/`. Round 1 starts from the seed alone and reads no earlier conclusions. From round 2 on, each round searches what this project has already written.

The skill also bundles an index of earlier research: all 297 documents in [`research/raw/`](../research/raw/) (the earlier Project INFINITY rounds and notes, and other imported material). It stays closed unless you ask for it with `含舊資料` (or `with archive`) in the command:

```
/seed 探索·存在·意義 含舊資料 額度上限 30%
```

The switch holds for that invocation only. Each round file says `archive: off` or `archive: on`.

## Commands

Run them from your project folder. For a personal install:

```bash
GRAPH="$HOME/.claude/skills/seed/scripts/seed_graph.py"
python3 "$GRAPH" query 'meaning'            # your own rounds only
python3 "$GRAPH" query 'R1-Q1'              # one item and its links in both directions
python3 "$GRAPH" sync                       # refresh memory/.seed-graph.json
python3 "$GRAPH" query --archive 'raw:MEMORY#L10'   # only with the archive switch
python3 "$GRAPH" sync --archive
```

A query reads the latest round files directly, even if the export is out of date. It returns 5 hits by default and at most 50. An exact ID returns its links in both directions: `via` names the relation, and `incoming:` means the link points at it. `picked_up` links show which earlier question a round took on. Topic tags are added only with the archive switch.

`sync` runs after each PASS or PARTIAL round and atomically rewrites `memory/.seed-graph.json`. That file can be rebuilt and may hold your research, so don't share it publicly. It refuses to overwrite a file it doesn't recognize.

## Evolution map

`sync` also writes `memory/evolution.html`, an offline page with no outside resources. Pass `--lang zh-TW`, `ja`, `ko` or `en` for its labels. It shows the path of seeds and dropped candidates, how `## Values & goals` change, goals, values and redefinitions, picked-up, shelved and closed questions, changes of direction, and the source file of each item. Why the run stopped, such as reaching the round cap, is shown on the last round. It refuses to overwrite an `evolution.html` it didn't write.

## What it reads

- **Round files:** files whose first line after the title is `status: PASS` or `status: PARTIAL`. It reads the F, Q, C, G, V and D items, `## Values & goals`, the chosen and candidate seeds under `## Next seed`, a one-line change of direction, `closest earlier`, `related: raw:…` citations (kept only with the archive switch), closed and shelved questions, and `## Picked up` (`picked up R1-Q2` or `none · why: …`).
- **Archive (switch only):** one node per document in [`sources.txt`](../skills/seed/data/sources.txt), plus tagged lines such as `[FACT]` and numbered questions. Conversations and snapshots are indexed by title only. Scripts are never run. Archive labels are their authors' claims, unchecked by this tool.
- The graph only helps find leads. The Markdown round files stay authoritative, and every other /seed rule still holds.

## Rebuild (maintainers)

Run from the repository root. Check that new material may be published before listing it.

```bash
ls research/raw | grep -v '^README.md$' | sed 's#^#research/raw/#' | LC_ALL=C sort > skills/seed/data/sources.txt
python3 skills/seed/scripts/seed_graph.py build
python3 -B -m unittest discover -s skills/seed/scripts
git diff --check
```
