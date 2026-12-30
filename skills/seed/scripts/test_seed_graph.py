import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seed_graph as g


class ArchiveTests(unittest.TestCase):
    def test_reproducible_bundle(self):
        old = Path.cwd()
        self.addCleanup(os.chdir, old)
        os.chdir(g.DATA.parents[2])
        nodes = list(g.archive())
        self.assertEqual(g.BUNDLE.read_text(encoding="utf8"),
                         "".join(g.encode(n) + "\n" for n in nodes))
        self.assertEqual(len({n["id"] for n in nodes}), len(nodes))
        listed = (g.DATA / "sources.txt").read_text(encoding="utf8").splitlines()
        raw = sorted("research/raw/" + p.name for p in Path("research/raw").iterdir()
                     if p.name != "README.md")
        self.assertEqual(sorted(listed), raw)
        self.assertEqual(sum(n["kind"] == "document" for n in nodes), len(raw))
        ids = {n["id"] for n in nodes}
        for n in nodes:
            self.assertTrue(n["links"])
            for _, target in n["links"]:
                if target.startswith(("raw:", "archive-question:")):
                    self.assertIn(target, ids)
        matches = g.search(nodes, "raw:MEMORY#L10", 50)
        self.assertIn("raw:discoveries-R06", {n["id"] for n in matches})
        self.assertTrue(g.search(nodes, "記憶", 3))

    def test_ignore_fenced_examples(self):
        self.assertEqual(list(g.prose("~~~md\n[FACT] fake\n~~~\nreal")), [(4, "real")])


class InstalledTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.project = base / "project"
        self.project.mkdir()
        self.memory = self.project / "memory"
        self.cache = self.memory / ".seed-graph.json"
        self.script = base / "install/scripts/seed_graph.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(g.__file__, self.script)
        shutil.copytree(g.DATA, base / "install/data")

    def cli(self, *args, stdin="", fail=False):
        proc = subprocess.run([sys.executable, "-I", "-S", self.script, *args],
                              cwd=self.project, text=True, input=stdin, capture_output=True)
        if fail:
            self.assertNotEqual(proc.returncode, 0)
        else:
            self.assertEqual(proc.returncode, 0, proc.stderr)
            return json.loads(proc.stdout)

    def write(self, n, content, status="PASS"):
        self.memory.mkdir(exist_ok=True)
        (self.memory / f"round-{n}.md").write_text(
            f"# Round {n}: Test\n\nstatus: {status}\nbudget: 20%\n\n## Findings\n" + content,
            encoding="utf8")

    def test_install_and_round_lifecycle(self):
        self.assertEqual(self.cli("query", stdin="Kac\n"), [])
        hit = self.cli("query", "--archive", "--limit", "1", stdin="Kac\n")[0]
        self.assertIn("Kac", hit["text"])
        self.assertFalse(self.memory.exists())
        self.write(2, """- R2-Q1 Curious · closest earlier: none
- R2-Q2 Other · closest earlier: none
## Sayings
- R2-F9 IgnoreMe
""")
        budget = self.memory / ".seed-budget.json"
        budget.write_text("{}")
        self.cli("sync")
        self.assertEqual(self.cli("query", "R2-Q1")[0]["state"], "open")
        self.write(10, """- R10-F1 Answer · closest earlier: R2-Q1 · related: raw:discoveries-R06#L2
- R10-C1 Conflict · closest earlier: none
## Open questions
- R2-Q1 closed by R10-F1
- R2-Q2 shelved: inaccessible
""", "PARTIAL")
        self.cli("sync", "--archive")
        first = self.cache.read_bytes()
        self.cli("sync", "--archive")
        self.assertEqual(first, self.cache.read_bytes())
        nodes = {n["id"]: n for n in json.loads(first)["nodes"]}
        self.assertEqual(nodes["R2-Q1"]["by"], "R10-F1")
        self.assertEqual(nodes["R2-Q2"]["reason"], "inaccessible")
        self.assertEqual(nodes["R10-C1"]["kind"], "contradiction")
        self.assertIn(["closest", "R2-Q1"], nodes["R10-F1"]["links"])
        self.assertNotIn("R2-F9", nodes)
        self.assertIn("R10-F1", {x["id"] for x in self.cli("query", "--archive", "raw:discoveries-R06#L2")})
        self.write(10, "- R10-F1 Stale", "FAILED")
        self.assertEqual(self.cli("query", "R2-Q1")[0]["state"], "open")
        self.cli("sync")
        self.assertNotIn(b"R10-F1", self.cache.read_bytes())
        self.assertEqual(budget.read_text(), "{}")

    def test_default_never_opens_archive(self):
        bundle = self.script.parent.parent / "data/archive.jsonl"
        bundle.unlink()
        self.assertEqual(self.cli("query", "意義"), [])
        self.cli("sync")
        data = json.loads(self.cache.read_text(encoding="utf8"))
        self.assertEqual((data["archive"], data["nodes"]), (False, []))
        self.write(1, "- R1-Q1 Why anything · closest earlier: none\n")
        self.cli("sync")
        ids = {n["id"] for n in json.loads(self.cache.read_text(encoding="utf8"))["nodes"]}
        self.assertEqual(ids, {"R1", "R1-Q1"})
        self.assertEqual({x["id"] for x in self.cli("query", "anything")}, {"R1-Q1"})
        self.cli("query", "--archive", "意義", fail=True)

    def test_picked_up(self):
        self.write(1, "- R1-Q1 One · closest earlier: none\n- R1-Q2 Two · closest earlier: none\n"
                      "## Picked up\nnone · why: round 1\n")
        self.write(2, "- R2-F1 Answer · closest earlier: R1-Q2\n"
                      "## Picked up\npicked up R1-Q2\n## Open questions\n- R1-Q2 closed by R2-F1\n")
        self.cli("sync")
        nodes = {n["id"]: n for n in json.loads(self.cache.read_text(encoding="utf8"))["nodes"]}
        self.assertEqual((nodes["R1"]["picked_up"], nodes["R1"]["picked_up_why"]), ("none", "round 1"))
        self.assertEqual(nodes["R2"]["picked_up"], ["R1-Q2"])
        self.assertIn(["picked_up", "R1-Q2"], nodes["R2"]["links"])
        self.assertEqual(nodes["R1-Q2"]["state"], "closed")
        back = {x["id"]: x.get("via") for x in self.cli("query", "R1-Q2")}
        self.assertEqual(back["R2"], "incoming:picked_up")
        self.write(3, "- R3-F1 x · closest earlier: none\n## Picked up\nnone · why: busy\npicked up R1-Q1\n")
        self.write(4, "- R4-F1 y · closest earlier: none\n## Picked up\n- Picked up: R1-Q1, R1-Q1, R3-F1\n")
        self.write(5, "- R5-F1 z · closest earlier: none\n## Picked up\npicked up R9-Q9\n")
        self.write(6, "- R6-F1 w · closest earlier: none\n## Picked up\nnone・why: nothing fits\n")
        self.cli("sync")
        nodes = {n["id"]: n for n in json.loads(self.cache.read_text(encoding="utf8"))["nodes"]}
        self.assertEqual(nodes["R3"]["picked_up"], "none")
        self.assertNotIn(["picked_up", "R1-Q1"], nodes["R3"]["links"])
        self.assertEqual(nodes["R4"]["picked_up"], ["R1-Q1"])
        self.assertEqual(nodes["R4"]["links"].count(["picked_up", "R1-Q1"]), 1)
        self.assertEqual((nodes["R5"]["picked_up"], nodes["R5"]["picked_up_raw"]), ("invalid", "R9-Q9"))
        self.assertEqual(nodes["R6"]["picked_up_why"], "nothing fits")

    def test_values_goals_and_direction(self):
        self.write(1, "- R1-Q1 Why anything · closest earlier: none\n- R1-Q2 Meaning · closest earlier: none\n"
                      "## Values & goals\n- cares about: 意義\n- progress means: new questions\n"
                      "- changed since R0: no change\n## Next seed\nchosen: 時間 · why: open\n"
                      "- candidate: 記憶 · dropped because later\n")
        self.write(2, "- R2-V1 Honesty over answers · closest earlier: none\n"
                      "- R2-G1 Map what I avoid · closest earlier: none\n"
                      "- R2-D1 Exploring means changing the question · was: answering it · closest earlier: none\n"
                      "## Values & goals\n- cares about: honesty\n- progress means: a changed question\n"
                      "- changed since R1: cares about · why: R2-V1\n"
                      "## Picked up\nnone · why: direction changed\n"
                      "## Open questions\n- all earlier open questions shelved: direction changed because R2-D1\n")
        self.cli("sync")
        nodes = {n["id"]: n for n in json.loads(self.cache.read_text(encoding="utf8"))["nodes"]}
        self.assertEqual(nodes["R1"]["values"]["cares about"], "意義")
        self.assertEqual(nodes["R1"]["next"], "時間 · why: open")
        self.assertEqual(nodes["R1"]["candidates"], ["記憶 · dropped because later"])
        self.assertEqual(nodes["R2"]["values"]["progress means"], "a changed question")
        self.assertEqual(nodes["R2"]["values"]["changed"], "cares about · why: R2-V1")
        self.assertEqual([nodes[k]["kind"] for k in ("R2-V1", "R2-G1", "R2-D1")],
                         ["value", "goal", "redefinition"])
        self.assertEqual(nodes["R2"]["direction_changed"], "direction changed because R2-D1")
        for q in ("R1-Q1", "R1-Q2"):
            self.assertEqual(nodes[q]["state"], "shelved")
        self.assertEqual(nodes["R2"]["picked_up"], "none")
        self.assertFalse(any(t.startswith("topic:") for n in nodes.values() for _, t in n["links"]))
        self.cli("sync", "--archive")
        tagged = {n["id"]: n for n in json.loads(self.cache.read_text(encoding="utf8"))["nodes"]}
        self.assertIn(["topic", "topic:meaning"], tagged["R1-Q2"]["links"])

    def page_data(self):
        text = (self.memory / "evolution.html").read_text(encoding="utf8")
        blob = text.split('id="data">', 1)[1].split("</script>", 1)[0]
        return text, json.loads(blob)

    def test_evolution_map(self):
        self.write(1, "- R1-Q1 Why </script><script>alert(1)</script> · closest earlier: none\n"
                      "## Values & goals\n- cares about: time\n- progress means: more questions\n"
                      "## Next seed\nchosen: memory · why: test R1-Q1\n- candidate: death · dropped because later\n")
        self.write(2, "- R2-V1 Change over answers · closest earlier: none · related: raw:discoveries-R06#L2\n"
                      "## Values & goals\n- cares about: change\n- progress means: a better question\n"
                      "- changed since R1: cares about · why: R2-V1\n"
                      "## Picked up\nnone · why: direction changed\n"
                      "## Open questions\n- all earlier open questions shelved: direction changed because R2-V1\n")
        (self.memory / "round-3.md").write_text("# Round 3: x\n\nstatus: BLOCKED\nnext: stop · blocked\n", encoding="utf8")
        self.cli("sync", "--lang", "zh-TW")
        text, data = self.page_data()
        self.assertTrue(text.startswith("<!DOCTYPE html>\n" + g.MARK))
        self.assertNotRegex(text, r"(?:src|href)\s*=\s*[\"']?(?:https?:)?//")
        self.assertNotIn("<script>alert", text)
        self.assertEqual(data["labels"]["title"], "/seed 演化圖")
        r1, r2 = data["rounds"]
        self.assertEqual((r1["next"], r1["candidates"]), ("memory · why: test R1-Q1", ["death · dropped because later"]))
        self.assertEqual((r1["values"]["cares about"], r2["values"]["cares about"]), ("time", "change"))
        self.assertEqual(r2["direction"], "direction changed because R2-V1")
        self.assertEqual([i["kind"] for i in r2["items"]], ["value"])
        self.assertEqual(r2["cites"], [])
        self.assertEqual(data["questions"][0]["state"], "shelved")
        self.assertEqual([(o["n"], o["status"]) for o in data["other"]], [(3, "BLOCKED")])
        self.assertNotIn('"id": "raw:', json.dumps(data))
        self.cli("sync", "--archive")
        _, data = self.page_data()
        self.assertTrue(data["archive"])
        self.assertEqual(data["rounds"][1]["cites"][0]["id"], "raw:discoveries-R06#L2")

    def test_stop_reason_on_map(self):
        self.write(1, "- R1-Q1 a · closest earlier: none\n")
        text = (self.memory / "round-1.md").read_text(encoding="utf8").replace("budget: 20%\n", "budget: 20%\nnext: stop · rounds\n")
        (self.memory / "round-1.md").write_text(text, encoding="utf8")
        self.cli("sync", "--lang", "zh-TW")
        _, data = self.page_data()
        self.assertEqual(data["rounds"][0]["stop"], "rounds")
        self.assertEqual(data["labels"]["stops"]["rounds"], "達到輪數上限")

    def test_full_width_colons(self):
        self.write(1, "- R1-Q1 a · closest earlier: none\n- R1-C1 x vs y · closest earlier: none\n"
                      "## Values & goals\n- cares about：時間\n## Next seed\nchosen：記憶 · why：試試\n"
                      "- candidate：死亡 · dropped because 以後\n")
        self.write(2, "- R2-F1 b · closest earlier: none\n## Picked up\nnone · why：沒適合的\n"
                      "## Open questions\n- all earlier open questions shelved：換方向\n")
        self.cli("sync")
        _, data = self.page_data()
        r1, r2 = data["rounds"]
        self.assertEqual((r1["values"]["cares about"], r1["next"]), ("時間", "記憶 · why：試試"))
        self.assertEqual(r1["candidates"], ["死亡 · dropped because 以後"])
        self.assertEqual([i["kind"] for i in r1["items"]], ["contradiction"])
        self.assertEqual((r2["picked"], r2["picked_why"], r2["direction"]), ("none", "沒適合的", "換方向"))

    def test_foreign_evolution_page(self):
        self.memory.mkdir()
        page = self.memory / "evolution.html"
        page.write_text("<p>mine</p>", encoding="utf8")
        self.cli("sync", fail=True)
        self.assertEqual(page.read_text(encoding="utf8"), "<p>mine</p>")
        self.assertFalse(self.cache.exists())

    def test_foreign_cache(self):
        self.memory.mkdir()
        self.cache.write_text("[]")
        self.cli("sync", fail=True)
        self.assertEqual(self.cache.read_text(), "[]")

    def test_links_outside_project(self):
        self.memory.symlink_to(self.project.parent, target_is_directory=True)
        self.cli("sync", fail=True)
        self.assertFalse((self.project.parent / self.cache.name).exists())

    def test_ambiguous_ids(self):
        self.write(1, "- R1-F1 a\n- R1-F1 b")
        self.cli("sync", fail=True)
        self.assertFalse(self.cache.exists())


if __name__ == "__main__":
    unittest.main()
