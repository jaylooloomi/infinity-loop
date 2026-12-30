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
PICK = re.compile(r"(?:[-*] )?picked up\s*:?\s*(.+)", re.I)
NONE = re.compile(r"(?:[-*] )?none\s*[·・•—–-]\s*why:\s*(.*)", re.I)
ITEM = r"R[0-9]+-[FQCGVD][0-9]+"
KINDS = {"F": "finding", "Q": "question", "C": "contradiction",
         "G": "goal", "V": "value", "D": "redefinition"}
SHELVE_ALL = re.compile(r"(?:[-*] )?all earlier open questions shelved:\s*(.+)", re.I)
FIELD = re.compile(r"(?:[-*] )?([^:]{1,40}):\s*(.*)")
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build", help="maintainer only: rebuild bundled archive from repo root")
    sync = commands.add_parser("sync", help="refresh this project's graph")
    query = commands.add_parser("query")
    for sub in (sync, query):
        sub.add_argument("--archive", action="store_true",
                         help="also read the bundled archive of earlier research (off by default)")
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
            save(CACHE, encode(dict(format=FORMAT, archive=args.archive, nodes=nodes)) + "\n")
        print(encode(dict(nodes=len(nodes), edges=sum(len(n["links"]) for n in nodes))))
    except (OSError, ValueError, EOFError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
