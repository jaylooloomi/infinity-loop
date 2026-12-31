import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'skills/find-rules/scripts/rules.py'
sys.path.insert(0, str(SCRIPT.parent))
import rules


def fixture():
    return dict(domain='fixture', target='event', scope='tests only', limits='synthetic',
                method='two groups', sources={'a': 'https://example.org/data'},
                cases=[dict(source='a', id=str(i), group=str(i//40),
                            split='train' if i < 40 else 'test',
                            x={'v': i % 40}, y=int(i % 40 >= 20)) for i in range(80)])


class RuleTests(unittest.TestCase):
    def test_frozen(self):
        d = fixture()
        before = rules.study(d)
        self.assertEqual(before['rule']['threshold'], 19)
        self.assertEqual(before['holdout']['hits'], 40)
        for r in d['cases'][40:]:
            r['y'] ^= 1
        after = rules.study(d)
        self.assertEqual(before['rule'], after['rule'])
        self.assertEqual(after['holdout']['status'], 'no-gain')
        self.assertEqual(after['holdout']['losses'], 20)
        self.assertEqual(len(after['holdout']['examples']), 5)

    def test_reverse(self):
        d = fixture()
        for r in d['cases']:
            r['y'] ^= 1
        self.assertEqual(rules.study(d)['rule']['op'], '<=')

    def test_single_class(self):
        d = fixture()
        for r in d['cases'][40:]:
            r['y'] = 1
        self.assertEqual(rules.study(d)['holdout']['status'], 'inconclusive')

    def test_bad_rows(self):
        for field, value in [('group','0'), ('id','1'), ('y',True),
                             ('x',{'v':float('nan')}), ('split','other')]:
            d = fixture()
            d['cases'][-1][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                rules.study(d)

    def test_insufficient(self):
        d = fixture()
        del d['cases'][55:]
        with self.assertRaises(ValueError):
            rules.study(d)

    def test_constant(self):
        d = fixture()
        for r in d['cases']:
            r['x']['v'] = 2
        with self.assertRaises(ValueError):
            rules.study(d)

    def test_unsafe_metadata(self):
        d = fixture()
        d['domain'] = 'hello | <img>'
        with self.assertRaises(ValueError):
            rules.study(d)

    def test_indexes(self):
        with tempfile.TemporaryDirectory() as folder:
            cwd = Path(folder)
            (cwd/'principles/studies').mkdir(parents=True)
            (cwd/'principles/candidates.json').write_text('[]')
            pages = [cwd/'README.md',cwd/'README.zh-TW.md',cwd/'README.ja.md',cwd/'README.ko.md']
            for p in pages:
                p.write_text('head'+rules.START+rules.END+'tail')
            d = fixture()
            (cwd/'data').write_text(json.dumps(d))

            def run(*args, ok=True):
                r = subprocess.run([sys.executable, SCRIPT, *args], cwd=cwd, capture_output=True)
                self.assertEqual(r.returncode == 0, ok, r.stderr)

            run('publish','data','--id','../bad',ok=False)
            publish = ('publish','data','--id','demo')
            run(*publish)
            run('check')
            first = [p.read_text() for p in pages]
            for text in first:
                self.assertTrue(text.startswith('head') and text.endswith('tail'))
                self.assertIn('demo.json', text)
            run(*publish)
            self.assertEqual(first, [p.read_text() for p in pages])
            d['target'] = 'changed'
            (cwd/'data').write_text(json.dumps(d))
            run(*publish, ok=False)
            pages[1].write_text('missing markers')
            run('publish','data','--id','new',ok=False)
            self.assertFalse((cwd/'principles/studies/new.json').exists())
            self.assertEqual(first[0], pages[0].read_text())

    def test_seed_query_read_only(self):
        with tempfile.TemporaryDirectory() as folder:
            m = Path(folder)/'memory'
            m.mkdir()
            p = m/'round-1.md'
            p.write_text('# Round 1: ozone\n\nstatus: PASS\nbudget: 20%\n\n## Findings\n- R1-F1 ozone variation\n')
            result = subprocess.check_output([sys.executable, ROOT/'skills/seed/scripts/seed_graph.py',
                                              'query'], input=b'ozone\n', cwd=folder)
            self.assertTrue(json.loads(result))
            self.assertEqual(list(m.iterdir()), [p])
