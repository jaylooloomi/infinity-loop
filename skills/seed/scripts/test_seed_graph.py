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
        self.assertEqual(sum(n["kind"] == "document" for n in nodes), 157)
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
        hit = self.cli("query", "--limit", "1", stdin="Kac\n")[0]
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
        self.cli("sync")
        first = self.cache.read_bytes()
        self.cli("sync")
        self.assertEqual(first, self.cache.read_bytes())
        nodes = {n["id"]: n for n in json.loads(first)["nodes"]}
        self.assertEqual(nodes["R2-Q1"]["by"], "R10-F1")
        self.assertEqual(nodes["R2-Q2"]["reason"], "inaccessible")
        self.assertEqual(nodes["R10-C1"]["kind"], "contradiction")
        self.assertIn(["closest", "R2-Q1"], nodes["R10-F1"]["links"])
        self.assertNotIn("R2-F9", nodes)
        self.assertIn("R10-F1", {x["id"] for x in self.cli("query", "raw:discoveries-R06#L2")})
        self.write(10, "- R10-F1 Stale", "FAILED")
        self.assertEqual(self.cli("query", "R2-Q1")[0]["state"], "open")
        self.cli("sync")
        self.assertNotIn(b"R10-F1", self.cache.read_bytes())
        self.assertEqual(budget.read_text(), "{}")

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
