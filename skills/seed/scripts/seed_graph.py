"""Offline, directed adjacency lists for /seed. Markdown remains authoritative.

By default only this project's own round files are read. The bundled archive
of earlier research is opened only with --archive.
"""
import argparse
import json
import os
from pathlib import Path
import re
import tempfile

DATA = Path(__file__).resolve().parents[1] / "data"
BUNDLE = DATA / "archive.jsonl"
MEMORY = Path("memory")
CACHE = MEMORY / ".seed-graph.json"
FORMAT = "seed-graph-v2"
PICK = re.compile(r"(?:[-*] )?picked up\s*[:：]?\s*(.+)", re.I)
NONE = re.compile(r"(?:[-*] )?none\s*[·・•—–-]\s*why\s*[:：]\s*(.*)", re.I)
ITEM = r"R[0-9]+-[FQCGVD][0-9]+"
KINDS = {"F": "finding", "Q": "question", "C": "contradiction",
         "G": "goal", "V": "value", "D": "redefinition"}
SHELVE_ALL = re.compile(r"(?:[-*] )?all earlier open questions shelved\s*[:：]\s*(.+)", re.I)
FIELD = re.compile(r"(?:[-*] )?([^:：]{1,40})[:：]\s*(.*)")
TOPICS = {
    "ring": ("kac", "標記環", "正號數", "ring"),
    "memory": ("記憶", "遺忘", "memory"),
    "meaning": ("存在", "意義", "meaning", "existence"),
    "evidence": ("證據", "證詞", "底稿", "evidence"),
    "uncertainty": ("不確定", "誤差", "uncertainty", "noise"),
    "sampling": ("取樣", "抽樣", "採樣", "sampling"),
    "privacy": ("隱私", "privacy"),
}


def topics(text):
    for name, aliases in TOPICS.items():
        if any(re.search(r"\b" + word + r"\b", text, re.I) if word.isascii()
               else word in text for word in aliases):
            yield "topic:" + name


def node(key, kind, source, line, text, links=(), tag=True):
    edges = set(links)
    if tag:
        edges.update(("topic", t) for t in topics(text))
    return dict(id=key, kind=kind, source=str(source), line=line,
                text=text, links=sorted(edges))


def prose(text):
    """Skip fenced examples, keeping original line numbers."""
    fence = None
    for i, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(fence[0] + "{%d,}" % len(fence), line.strip()):
                fence = None
        elif match := re.match(r"^\s*(`{3,}|~{3,})", line):
            fence = match[1]
        elif line.strip():
            yield i, line.strip()


def archive():
    paths = (DATA / "sources.txt").read_text(encoding="utf8").splitlines()
    docs = {Path(p).stem[11:]: Path(p) for p in paths}
    if len(docs) != len(paths):
        raise ValueError("duplicate archive ID")
    scripts = {}
    for name in docs:
        if name.endswith(".py"):
            scripts.setdefault(name.split("-")[-1], []).append(name)
    for name, path in docs.items():
        key = "raw:" + name
        text = path.read_text(encoding="utf8")
        group = name.split("-")[0] if "-" in name else "project"
        links = {("collection", "group:" + group)}
        if name.startswith("snapshot-"):
            original = name.split("-", 2)[-1]
            if original in docs:
                links.add(("snapshot_of", "raw:" + original))
        if name.startswith("agents-"):
            links.add(("agent", "agent:" + name.split("-")[1]))
        lines = list(prose(text))
        title = lines[0][1] if lines else name
        if name.endswith(".py"):
            for lineno, code in enumerate(text.splitlines()[1:], 2):
                if code.startswith(('"""', '# ')) and code.strip(' "#'):
                    title = code.strip(' "#')
                    lines = [(lineno, title)]
                    break
        for n in re.findall(r"R(\d+)", name):
            links.add(("mentions", "archive-round:" + str(int(n))))
        for i, line in lines:
            refs = set()
            for md in re.findall(r"[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)+\.md", line):
                target = md[:-3].replace("/", "-")
                if target in docs and target != name:
                    refs.add(("mentions", "raw:" + target))
            for n in re.findall(r"(?<![A-Za-z])R(\d+)", line):
                refs.add(("mentions", "archive-round:" + str(int(n))))
            for script in re.findall(r"[\w]+\.py\b", line, re.ASCII):
                matches = scripts.get(script, [])
                if len(matches) == 1:
                    refs.add(("mentions", "raw:" + matches[0]))
            for q in re.findall(r"([HNOU]\d+[ab])\b", line):
                refs.add(("mentions", "archive-question:" + q))
            refs.discard(("mentions", key))
            links.update(refs)
            if name.startswith(("snapshot-", "conversation-", "對話-")):
                continue
            tag = re.match(r"^(?:- )?\[([A-Z]+)\]\s*(.+)", line)
            question = re.match(r"^([HNOU]\d+[ab])\s+(.+)", line)
            if question and name.startswith("questions-"):
                yield node("archive-question:" + question[1], name, path, i,
                           question[2], [("in", key)])
            elif tag:
                yield node(f"{key}#L{i}", tag[1], path, i, tag[2], refs | {("in", key)})
        yield node(key, "document", path, lines[0][0] if lines else 1,
                   title[:180], links)


def rounds(tag=False):
    """Read this project's PASS and PARTIAL round files. Topic tags only with tag=True."""
    if MEMORY.is_symlink():
        raise ValueError("refusing symlinked memory")
    files = {}
    for path in MEMORY.glob("round-*.md"):
        match = re.fullmatch(r"round-(\d+)\.md", path.name)
        if not match:
            continue
        number = int(match[1])
        if path.is_symlink() or not path.is_file() or number in files:
            raise ValueError(f"unsafe or ambiguous round: {path}")
        files[number] = path
    nodes = {}
    for number, path in sorted(files.items()):
        lines = list(prose(path.read_text(encoding="utf8")))
        if len(lines) < 2 or not re.fullmatch("status: (PASS|PARTIAL)", lines[1][1]):
            continue
        key = f"R{number}"
        root = node(key, "round", path, *lines[0], tag=tag)
        root["status"] = lines[1][1].split()[-1]
        nodes[key] = root
        section = ""
        for i, line in lines:
            if line.startswith("#"):
                section = line
                continue
            if section.lower().startswith("## values"):
                field = FIELD.fullmatch(line)
                if field:
                    name = field[1].strip()
                    if name.lower().startswith("changed since"):
                        name = "changed"
                    root.setdefault("values", {})[name] = field[2].strip()
                continue
            if section.lower().startswith("## next seed"):
                field = FIELD.fullmatch(line)
                if field and field[1].strip().lower() in ("chosen", "candidate"):
                    value = field[2].strip()
                    if field[1].strip().lower() == "chosen":
                        root["next"] = value
                    else:
                        root.setdefault("candidates", []).append(value)
                continue
            if section == "## Open questions":
                every = SHELVE_ALL.fullmatch(line)
                if every:
                    root["direction_changed"] = every[1].strip()
                    for q in nodes.values():
                        if (q.get("state") == "open" and q["kind"] == "question"
                                and not q["id"].startswith(key + "-")):
                            q.update(state="shelved", reason=every[1].strip(),
                                     state_source=str(path), state_line=i)
                            q["links"].append(("shelved_in", key))
                    continue
            if section.lower().startswith("## picked up"):
                if "picked_up" in root:  # the first valid line wins
                    continue
                pick = PICK.fullmatch(line)
                none = NONE.fullmatch(line)
                if pick:
                    refs = list(dict.fromkeys(
                        r for r in re.findall(ITEM, pick[1])
                        if "-Q" in r and r in nodes and not r.startswith(key + "-")))
                    if refs:
                        root["picked_up"] = refs
                        root["links"].extend(("picked_up", r) for r in refs)
                    else:
                        root["picked_up"] = "invalid"
                        root["picked_up_raw"] = pick[1].strip()
                elif none:
                    root["picked_up"] = "none"
                    root["picked_up_why"] = none[1].strip()
                continue
            match = re.fullmatch(r"- (" + ITEM + r")\s+(.+)", line)
            if not match:
                continue
            uid, body = match.groups()
            if section == "## Open questions":
                if uid not in nodes or "-Q" not in uid or uid.startswith(key + "-"):
                    continue
                q = nodes[uid]
                close = re.fullmatch(r"closed by (" + key + r"-F\d+)", body)
                if q["state"] != "open":
                    continue
                if close and close[1] in nodes:
                    q.update(state="closed", by=close[1])
                    q["links"].append(("closed_by", close[1]))
                elif body.startswith("shelved: ") and body[9:].strip():
                    q.update(state="shelved", reason=body[9:])
                    q["links"].append(("shelved_in", key))
                else:
                    continue
                q.update(state_source=str(path), state_line=i)
            elif section in ("## Findings", "## Questions", "## Contradictions"):
                if not uid.startswith(key + "-") or uid in nodes:
                    raise ValueError(f"invalid item ID at {path}:{i}")
                links = [("in", key)]
                for ref in re.findall(r"closest earlier:\s*(" + ITEM + ")", body):
                    if ref in nodes and not ref.startswith(key + "-"):
                        links.append(("closest", ref))
                for ref in re.findall(r"raw:[\w.-]+(?:#L\d+)?|archive-question:[HNOU]\d+[ab]", body, re.ASCII):
                    links.append(("cites", ref.rstrip(".")))
                kind = KINDS[uid.split("-")[1][0]]
                nodes[uid] = node(uid, kind, path, i, body, links, tag=tag)
                nodes[uid]["status"] = root["status"]
                if kind == "question":
                    nodes[uid]["state"] = "open"
    return list(nodes.values())


def encode(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def save(path, text):
    if path.is_symlink():
        raise ValueError(f"refusing symlink: {path}")
    if path.exists():
        old = path.read_text(encoding="utf8")
        if old == text:
            return
        if path == CACHE:
            prior = json.loads(old)
            if not isinstance(prior, dict) or prior.get("format") != FORMAT:
                raise ValueError("unrecognized graph cache")
    path.parent.mkdir(exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(text.encode())
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def graph(with_archive=False):
    base = []
    if with_archive:
        base = [json.loads(s) for s in BUNDLE.read_text(encoding="utf8").splitlines()]
    live = rounds(tag=with_archive)
    ids = {n["id"] for n in base}
    for n in live:
        n["links"] = [(rel, ref) for rel, ref in n["links"]
                      if rel != "cites" or ref in ids]
    return base + live


def search(nodes, query, limit):
    """Return exact IDs and both directions of one hop, or rank text/topic matches."""
    query = query.strip()
    if not query:
        raise ValueError("empty query")
    exact = {n["id"] for n in nodes}
    exact.update(target for n in nodes for _, target in n["links"])
    neighbors = {}
    if query in exact:
        for n in nodes:
            for rel, target in n["links"]:
                if n["id"] == query:
                    neighbors[target] = rel
                if target == query:
                    neighbors[n["id"]] = "incoming:" + rel
    terms = set(re.findall(r"[a-z0-9_]+|[\u3400-\u9fff]+", query.lower()))
    aliases = set(topics(query))
    ranked = []
    for n in nodes:
        uid = n["id"]
        if query in exact:
            score = 2 if query == uid else int(uid in neighbors)
        else:
            text = (uid + " " + n["text"]).lower()
            score = 10 * (query.lower() in text) + sum(t in text for t in terms)
            score += sum(target in aliases for _, target in n["links"])
        if score:
            row = dict(n, text=n["text"][:350], links=n["links"][:12])
            if uid in neighbors:
                row["via"] = neighbors[uid]
            ranked.append((-score, not uid.startswith("R"), uid, row))
    return [row for _, _, _, row in sorted(ranked)[:limit]]



# ---- evolution map ---------------------------------------------------------

EVOLUTION = MEMORY / "evolution.html"
MARK = "<!-- seed-evolution v1 -->"
LABELS = {
    "en": dict(title="/seed evolution map", rounds="Rounds", status="Status",
               chosen="Chosen next", dropped="Dropped", picked="Picked up", none="none",
               why="why", direction="Direction changed", values="Values & goals",
               items="New goals, values, redefinitions and contradictions", questions="Questions",
               closed="closed by", shelved="shelved in", open="open",
               source="source", archive="Earlier research (archive)", other="Other rounds",
               empty="No PASS or PARTIAL rounds yet.", changed="changed",
               path="Path of seeds", stop="Stopped", stops={"rounds": "round cap reached", "budget": "budget used", "no new findings": "no new findings", "blocked": "blocked", "failed": "failed"}, next="next", kinds=dict(goal="goal", value="value", redefinition="redefinition", contradiction="contradiction"), keys={"cares about": "cares about", "aims at": "aims at", "progress means": "progress means", "changed": "changed"}, note="Built from memory/round-*.md. Nothing here is loaded from the internet."),
    "zh-TW": dict(title="/seed 演化圖", rounds="輪次", status="狀態",
                  chosen="選了", dropped="放棄", picked="接題", none="沒接",
                  why="原因", direction="換方向", values="價值與目標",
                  items="新目標、價值、重新定義與矛盾", questions="問題",
                  closed="結案於", shelved="擱置於", open="未結案",
                  source="來源", archive="舊研究（含舊資料）", other="其他輪次",
                  empty="還沒有 PASS 或 PARTIAL 的輪次。", changed="有變",
                  path="種子路徑", stop="停止", stops={"rounds": "達到輪數上限", "budget": "額度用完", "no new findings": "沒有新發現", "blocked": "被擋下", "failed": "失敗"}, next="下一顆", kinds=dict(goal="目標", value="價值", redefinition="重新定義", contradiction="矛盾"), keys={"cares about": "在乎", "aims at": "想往哪走", "progress means": "進展標準", "changed": "改了什麼"}, note="由 memory/round-*.md 產生，沒有從網路載入任何東西。"),
    "ja": dict(title="/seed 進化マップ", rounds="ラウンド", status="ステータス",
               chosen="選んだ次の種", dropped="見送り", picked="引き受け", none="なし",
               why="理由", direction="方向転換", values="価値と目標",
               items="新しい目標・価値・再定義・矛盾", questions="問い",
               closed="解決", shelved="保留", open="未解決",
               source="出典", archive="以前の研究（アーカイブ）", other="その他のラウンド",
               empty="PASS か PARTIAL のラウンドはまだありません。", changed="変化",
               path="種の道のり", stop="停止", stops={"rounds": "ラウンド上限に到達", "budget": "予算を使い切った", "no new findings": "新しい発見なし", "blocked": "ブロック", "failed": "失敗"}, next="次", kinds=dict(goal="目標", value="価値", redefinition="再定義", contradiction="矛盾"), keys={"cares about": "大事にしていること", "aims at": "向かう先", "progress means": "進歩の基準", "changed": "変わったこと"}, note="memory/round-*.md から作成。インターネットからは何も読み込みません。"),
    "ko": dict(title="/seed 진화 지도", rounds="라운드", status="상태",
               chosen="고른 다음 씨앗", dropped="버림", picked="맡은 질문", none="없음",
               why="이유", direction="방향 전환", values="가치와 목표",
               items="새 목표·가치·재정의·모순", questions="질문",
               closed="닫은 곳", shelved="보류한 곳", open="열림",
               source="출처", archive="이전 연구(아카이브)", other="기타 라운드",
               empty="아직 PASS나 PARTIAL 라운드가 없습니다.", changed="바뀜",
               path="씨앗의 경로", stop="멈춤", stops={"rounds": "라운드 상한 도달", "budget": "예산 소진", "no new findings": "새 발견 없음", "blocked": "막힘", "failed": "실패"}, next="다음", kinds=dict(goal="목표", value="가치", redefinition="재정의", contradiction="모순"), keys={"cares about": "중요하게 여기는 것", "aims at": "가려는 곳", "progress means": "진전 기준", "changed": "바뀐 것"}, note="memory/round-*.md에서 만들었습니다. 인터넷에서 불러오는 것은 없습니다."),
}


def headers():
    """Status and next line of every round file, including FAILED and BLOCKED ones."""
    rows = []
    for path in sorted(MEMORY.glob("round-*.md")):
        match = re.fullmatch(r"round-(\d+)\.md", path.name)
        if not match or path.is_symlink() or not path.is_file():
            continue
        lines = list(prose(path.read_text(encoding="utf8")))
        head = {}
        for _, line in lines[1:]:
            if line.startswith("#"):
                break
            field = re.fullmatch(r"(status|next|archive):\s*(.*)", line)
            if field:
                head[field[1]] = field[2]
        rows.append(dict(n=int(match[1]), file=str(path), title=lines[0][1] if lines else path.name, **head))
    return sorted(rows, key=lambda r: r["n"])


def evolution(nodes, lang="en", with_archive=False):
    by_id = {n["id"]: n for n in nodes}
    project = [n for n in nodes if re.fullmatch(r"R\d+(-[FQCGVD]\d+)?", n["id"])]
    rounds_ = sorted((n for n in project if n["kind"] == "round"), key=lambda n: int(n["id"][1:]))
    heads = headers()
    stops = {}
    for h in heads:
        stop = re.match(r"stop\s*[·・:：-]\s*(.+)", h.get("next", ""), re.I)
        if stop:
            stops[h["n"]] = stop[1].strip()
    data = dict(labels=LABELS.get(lang, LABELS["en"]), archive=with_archive, rounds=[], questions=[],
                other=[h for h in heads if h.get("status", "").split()[:1] not in (["PASS"], ["PARTIAL"])])
    for r in rounds_:
        key = r["id"]
        items = [n for n in project if n["id"].startswith(key + "-")]
        cites = []
        if with_archive:
            for n in items:
                for rel, ref in n["links"]:
                    if rel == "cites" and ref in by_id:
                        a = by_id[ref]
                        cites.append(dict(id=ref, text=a["text"][:200], source=a["source"], line=a["line"], by=n["id"]))
        data["rounds"].append(dict(
            id=key, title=r["text"], status=r.get("status"), source=r["source"], line=r["line"],
            values=r.get("values", {}), next=r.get("next"), candidates=r.get("candidates", []),
            picked=r.get("picked_up"), picked_why=r.get("picked_up_why"), picked_raw=r.get("picked_up_raw"),
            direction=r.get("direction_changed"), stop=stops.get(int(key[1:])),
            items=[dict(id=n["id"], kind=n["kind"], text=n["text"], line=n["line"]) for n in items
                   if n["kind"] in ("goal", "value", "redefinition", "contradiction")],
            cites=cites))
    for n in project:
        if n["kind"] == "question":
            data["questions"].append(dict(id=n["id"], text=n["text"], state=n.get("state"),
                                          by=n.get("by"), by_text=by_id.get(n.get("by"), {}).get("text"),
                                          reason=n.get("reason"),
                                          where=n.get("state_source"), source=n["source"], line=n["line"]))
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return PAGE.replace("__LANG__", lang if lang in LABELS else "en").replace("__DATA__", blob)


def check_page():
    if EVOLUTION.is_symlink():
        raise ValueError(f"refusing symlink: {EVOLUTION}")
    if EVOLUTION.exists() and MARK not in EVOLUTION.read_text(encoding="utf8", errors="replace")[:200]:
        raise ValueError("refusing to overwrite an evolution.html this tool did not write")


def save_page(text):
    check_page()
    if EVOLUTION.is_symlink():
        raise ValueError(f"refusing symlink: {EVOLUTION}")
    if EVOLUTION.exists() and MARK not in EVOLUTION.read_text(encoding="utf8", errors="replace")[:200]:
        raise ValueError("refusing to overwrite an evolution.html this tool did not write")
    save(EVOLUTION, text)


PAGE = "<!DOCTYPE html>\n" + MARK + """
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:">
<title>/seed</title>
<style>
:root { --bg:#fbfaf7; --fg:#1d1d1b; --muted:#6b6a64; --line:#d9d6cc; --card:#ffffff; --accent:#5b4bd6; --warn:#b5651d; --ok:#1f7a4d; }
@media (prefers-color-scheme: dark) { :root { --bg:#16161a; --fg:#ecebe6; --muted:#a3a29b; --line:#34343a; --card:#1f1f25; --accent:#9d8fff; --warn:#e0a060; --ok:#5fc28f; } }
* { box-sizing:border-box; }
body { margin:0; font:15px/1.55 system-ui, -apple-system, "Segoe UI", "Noto Sans TC", "Noto Sans JP", "Noto Sans KR", sans-serif; background:var(--bg); color:var(--fg); }
main { max-width:1100px; margin:0 auto; padding:28px 20px 60px; }
h1 { font-size:24px; margin:0 0 4px; } h2 { font-size:18px; margin:32px 0 12px; }
.muted { color:var(--muted); font-size:13px; }
.path { overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:var(--card); padding:8px; }
.path svg text { fill:var(--fg); font-size:12px; } .path svg .sub { fill:var(--muted); font-size:11px; }
.path svg .chosen { stroke:var(--accent); stroke-width:2; fill:none; }
.path svg .drop { stroke:var(--muted); stroke-dasharray:4 4; fill:none; }
.path svg .node { fill:var(--card); stroke:var(--accent); stroke-width:2; }
.path svg .cand { fill:var(--bg); stroke:var(--muted); }
.cards { display:grid; gap:14px; }
.card { border:1px solid var(--line); border-radius:12px; background:var(--card); padding:14px 16px; }
.card h3 { margin:0 0 6px; font-size:16px; }
.tag { display:inline-block; font-size:12px; border:1px solid var(--line); border-radius:999px; padding:0 8px; margin-right:6px; }
.tag.dir { border-color:var(--warn); color:var(--warn); } .tag.ok { border-color:var(--ok); color:var(--ok); }
dl { display:grid; grid-template-columns:max-content 1fr; gap:2px 12px; margin:8px 0; } dt { color:var(--muted); } dd { margin:0; }
.chg { color:var(--warn); font-weight:600; }
ul { margin:6px 0; padding-left:20px; } li { margin:2px 0; }
table { border-collapse:collapse; width:100%; font-size:14px; } th, td { border-bottom:1px solid var(--line); text-align:left; padding:6px 8px; vertical-align:top; }
.src { font-family:ui-monospace, SFMono-Regular, Menlo, monospace; font-size:12px; color:var(--muted); }
.arch { border-left:3px solid var(--warn); padding-left:8px; }
.card, td, li, dd, p { overflow-wrap:anywhere; }
.path svg .gap { fill:var(--bg); stroke:var(--muted); stroke-dasharray:3 3; }
</style>
</head>
<body>
<main id="app"></main>
<script type="application/json" id="data">__DATA__</script>
<script>
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("data").textContent), L = D.labels;
  var app = document.getElementById("app");
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = String(text); return e; }
  function src(file, line) { return el("span", "src", " " + L.source + ": " + file + (line ? ":" + line : "")); }
  function split(s) { if (!s) return ["", ""]; var i = s.indexOf(" \u00b7 "); return i < 0 ? [s, ""] : [s.slice(0, i), s.slice(i + 3)]; }
  function reason(s, prefix) { return String(s || "").replace(prefix, "").trim(); }
  function key(k) { return (L.keys && L.keys[k]) || k; }
  function stopName(x) { var k = String(x || "").toLowerCase(); return (L.stops && L.stops[k]) || x; }
  document.title = L.title;
  app.appendChild(el("h1", null, L.title));
  app.appendChild(el("div", "muted", L.note));
  if (!D.rounds.length) { app.appendChild(el("p", null, L.empty)); }

  // Path of seeds: chosen seeds in a row, dropped candidates hanging below.
  if (D.rounds.length) {
    app.appendChild(el("h2", null, L.path));
    var box = el("div", "path"), NS = "http://www.w3.org/2000/svg", W = 190, maxC = 0;
    var seq = D.rounds.map(function (r) { return { n: +r.id.slice(1), r: r }; })
      .concat(D.other.map(function (o) { return { n: o.n, o: o }; }))
      .sort(function (a, b) { return a.n - b.n; });
    D.rounds.forEach(function (r) { maxC = Math.max(maxC, r.candidates.length); });
    var svg = document.createElementNS(NS, "svg"), width = 40 + W * seq.length, height = 110 + 46 * maxC;
    svg.setAttribute("width", width); svg.setAttribute("height", height); svg.setAttribute("role", "img");
    function s(tag, attrs, text) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; svg.appendChild(e); return e; }
    function short(t, n) {
      t = String(t || ""); var a = Array.from(t), w = 0;
      for (var i = 0; i < a.length; i++) { w += /[^\\x00-\\u024f]/.test(a[i]) ? 2 : 1; if (w > n) return a.slice(0, i).join("") + "\u2026"; }
      return t;
    }
    function tip(node, text) { var t = document.createElementNS(NS, "title"); t.textContent = text; node.appendChild(t); return node; }
    seq.forEach(function (it, i) {
      var x = 30 + i * W, y = 40, r = it.r;
      if (i) s("path", { d: "M" + (x - W + 150) + " " + (y + 18) + " L" + x + " " + (y + 18), "class": seq[i - 1].r ? "chosen" : "drop" });
      if (!r) {
        tip(s("rect", { x: x, y: y, width: 150, height: 36, rx: 8, "class": "gap" }), it.o.file);
        s("text", { x: x + 8, y: y + 15 }, "R" + it.n);
        s("text", { x: x + 8, y: y + 30, "class": "sub" }, it.o.status || "?");
        return;
      }
      tip(s("rect", { x: x, y: y, width: 150, height: 36, rx: 8, "class": "node" }), r.title + " \u00b7 " + r.source);
      s("text", { x: x + 8, y: y + 15 }, r.id + (r.direction ? "  \u21bb" : ""));
      s("text", { x: x + 8, y: y + 30, "class": "sub" }, short(r.title.replace(/^#\\s*/, ""), 22));
      if (r.stop) tip(s("text", { x: x + 8, y: y - 8, "class": "sub" }, "\u25a0 " + L.stop + ": " + short(stopName(r.stop), 24)), stopName(r.stop));
      else if (r.next) tip(s("text", { x: x + 8, y: y - 8, "class": "sub" }, "\u2192 " + short(split(r.next)[0], 26)), r.next);
      r.candidates.forEach(function (c, j) {
        var cy = y + 64 + j * 46;
        s("path", { d: "M" + (x + 20) + " " + (y + 36) + " L" + (x + 20) + " " + cy, "class": "drop" });
        tip(s("rect", { x: x + 30, y: cy - 14, width: 140, height: 28, rx: 6, "class": "cand" }), c);
        s("text", { x: x + 38, y: cy + 4, "class": "sub" }, "\u2715 " + short(split(c)[0], 20));
      });
    });
    box.appendChild(svg); app.appendChild(box);
  }

  // How values and goals change, round by round.
  var vkeys = [];
  D.rounds.forEach(function (r) { Object.keys(r.values).forEach(function (k) { if (vkeys.indexOf(k) < 0) vkeys.push(k); }); });
  if (vkeys.length) {
    app.appendChild(el("h2", null, L.values));
    var wrap = el("div", "path"), vt = el("table"), vh = el("tr");
    vh.appendChild(el("th", null, ""));
    D.rounds.forEach(function (r) { vh.appendChild(el("th", null, r.id)); });
    vt.appendChild(vh);
    vkeys.forEach(function (k) {
      var tr = el("tr"), last;
      tr.appendChild(el("th", null, key(k)));
      D.rounds.forEach(function (r, i) {
        var v = r.values[k], td = el("td", null, v == null ? "" : v);
        if (k !== "changed" && i && v != null && last != null && v !== last) td.className = "chg";
        if (v != null) last = v;
        tr.appendChild(td);
      });
      vt.appendChild(tr);
    });
    wrap.appendChild(vt); app.appendChild(wrap);
  }

  // One card per round.
  app.appendChild(el("h2", null, L.rounds));
  var cards = el("div", "cards"), prev = {};
  D.rounds.forEach(function (r) {
    var c = el("div", "card"), h = el("h3", null, r.id + "  " + r.title.replace(/^#\\s*/, ""));
    c.appendChild(h);
    var tags = el("div");
    tags.appendChild(el("span", "tag" + (r.status === "PASS" ? " ok" : ""), L.status + ": " + r.status));
    if (r.direction) tags.appendChild(el("span", "tag dir", L.direction));
    if (r.stop) tags.appendChild(el("span", "tag dir", L.stop + ": " + stopName(r.stop)));
    c.appendChild(tags);
    c.appendChild(src(r.source, r.line));
    var keys = Object.keys(r.values);
    if (keys.length) {
      c.appendChild(el("div", "muted", L.values));
      var dl = el("dl");
      keys.forEach(function (k) {
        var v = r.values[k], dd = el("dd", null, v);
        if (k !== "changed" && prev[k] !== undefined && prev[k] !== v) { dd.appendChild(el("span", "chg", "  (" + L.changed + ")")); }
        dl.appendChild(el("dt", null, key(k))); dl.appendChild(dd);
      });
      c.appendChild(dl);
      keys.forEach(function (k) { prev[k] = r.values[k]; });
    }
    if (r.direction) c.appendChild(el("p", null, L.direction + " \u00b7 " + L.why + ": " + reason(r.direction, /^direction changed because\\s*/i)));
    var p = el("p");
    if (Array.isArray(r.picked)) p.textContent = L.picked + ": " + r.picked.join(", ");
    else if (r.picked === "none") p.textContent = L.picked + ": " + L.none + (r.picked_why ? " \u00b7 " + L.why + ": " + r.picked_why : "");
    else if (r.picked === "invalid") p.textContent = L.picked + ": ? " + (r.picked_raw || "");
    if (p.textContent) c.appendChild(p);
    if (r.items.length) {
      c.appendChild(el("div", "muted", L.items));
      var ul = el("ul");
      r.items.forEach(function (it) { var li = el("li", null, it.id + " (" + ((L.kinds && L.kinds[it.kind]) || it.kind) + ") " + it.text.split(" \u00b7 closest earlier")[0]); li.appendChild(src(r.source, it.line)); ul.appendChild(li); });
      c.appendChild(ul);
    }
    if (r.next || r.candidates.length) {
      var ul2 = el("ul");
      if (r.next) { var nx = split(r.next); ul2.appendChild(el("li", null, L.chosen + ": " + nx[0] + (nx[1] ? " \u00b7 " + L.why + ": " + reason(nx[1], /^why\\s*[:：]\\s*/i) : ""))); }
      r.candidates.forEach(function (x) { var cx = split(x); ul2.appendChild(el("li", "muted", L.dropped + ": " + cx[0] + (cx[1] ? " \u00b7 " + L.why + ": " + reason(cx[1], /^dropped because\\s*/i) : ""))); });
      c.appendChild(ul2);
    }
    if (D.archive && r.cites.length) {
      var a = el("div", "arch"); a.appendChild(el("div", "muted", L.archive));
      r.cites.forEach(function (x) { var d = el("div", null, x.by + " \u2190 " + x.id + ": " + x.text); d.appendChild(src(x.source, x.line)); a.appendChild(d); });
      c.appendChild(a);
    }
    cards.appendChild(c);
  });
  app.appendChild(cards);

  if (D.questions.length) {
    app.appendChild(el("h2", null, L.questions));
    var t = el("table"), head = el("tr");
    [L.questions, L.status, L.source].forEach(function (x) { head.appendChild(el("th", null, x)); });
    t.appendChild(head);
    D.questions.forEach(function (q) {
      var tr = el("tr");
      tr.appendChild(el("td", null, q.id + " " + q.text.split(" \u00b7 closest earlier")[0]));
      var st = q.state === "closed" ? L.closed + " " + q.by + (q.by_text ? " \u00b7 " + q.by_text.split(" \u00b7 closest earlier")[0] : "") : q.state === "shelved" ? L.shelved + " " + (q.where || "") + (q.reason ? " \u00b7 " + q.reason : "") : L.open;
      tr.appendChild(el("td", null, st));
      var td = el("td"); td.appendChild(src(q.source, q.line)); tr.appendChild(td);
      t.appendChild(tr);
    });
    app.appendChild(t);
  }
  if (D.other.length) {
    app.appendChild(el("h2", null, L.other));
    var ul3 = el("ul");
    D.other.forEach(function (o) { var li = el("li", null, "R" + o.n + " " + (o.status || "?") + (o.next ? " \u00b7 " + (/^stop\\s*[\u00b7:\uff1a-]\\s*/i.test(o.next) ? L.stop + ": " + stopName(o.next.replace(/^stop\\s*[\u00b7:\uff1a-]\\s*/i, "")) : L.next + ": " + o.next) : "")); li.appendChild(src(o.file)); ul3.appendChild(li); });
    app.appendChild(ul3);
  }
})();
</script>
</body>
</html>
"""

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build", help="maintainer only: rebuild bundled archive from repo root")
    sync = commands.add_parser("sync", help="refresh this project's graph")
    query = commands.add_parser("query")
    for sub in (sync, query):
        sub.add_argument("--archive", action="store_true",
                         help="also read the bundled archive of earlier research (off by default)")
    sync.add_argument("--lang", choices=sorted(LABELS), default="en",
                      help="language of the labels in memory/evolution.html")
    query.add_argument("term", nargs="?", help="keyword or node ID (default: stdin)")
    query.add_argument("--limit", type=int, choices=range(1, 51), default=5)
    args = parser.parse_args()
    try:
        if args.command == "build":
            nodes = list(archive())
            save(BUNDLE, "".join(encode(n) + "\n" for n in nodes))
        else:
            nodes = graph(args.archive)
            if args.command == "query":
                print(encode(search(nodes, args.term or input(), args.limit)))
                return
            page = evolution(nodes, args.lang, args.archive)
            check_page()
            save(CACHE, encode(dict(format=FORMAT, archive=args.archive, nodes=nodes)) + "\n")
            save_page(page)
        print(encode(dict(nodes=len(nodes), edges=sum(len(n["links"]) for n in nodes))))
    except (OSError, ValueError, EOFError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
