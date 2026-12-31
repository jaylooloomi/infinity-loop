from datetime import datetime, timezone
import json
import sqlite3
import sys
import unittest
from unittest.mock import patch

from test_find_rules import fixture, rules, ROOT

sys.path.insert(0, str(ROOT/'skills/predict/scripts'))
import forecast as f


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.db = f.connect(':memory:')
        self.addCleanup(self.db.close)
        clock = patch.object(f, 'now', return_value=datetime(2024,12,31,tzinfo=timezone.utc))
        clock.start()
        self.addCleanup(clock.stop)
        self.card = json.loads((ROOT/'principles/studies/mlb-win.json').read_text())
        self.req = dict(id='try', as_of='2024-12-31', target_date='2025-12-31',
                        horizon='next season', x={'win_pct':51.55},
                        assumptions='no changes', input_source='test fixture',
                        goal=1, budget=2, scenarios=[
                            {'name':'a', 'cost':3, 'set':{'win_pct':60}},
                            {'name':'b', 'cost':2, 'set':{'win_pct':52}}])

    def test_simulation_and_optimum(self):
        result = f.scenarios(self.card,self.req,True)
        self.assertEqual(result['baseline'],0)
        self.assertEqual(result['best']['name'],'b')
        self.assertIsNone(f.scenarios(self.card,self.req | {'budget':1}, True)['best'])
        self.assertEqual(f.scenarios(self.card,self.req | {'goal':0}, True)['best']['cost'],0)

    def test_inputs(self):
        for value in [True, float('inf'), 'bad']:
            with self.assertRaises(ValueError):
                f.predict(self.card,{'win_pct':value})
        self.req['scenarios'][0]['cost'] = -1
        with self.assertRaises(ValueError):
            f.scenarios(self.card,self.req)

    def test_dates(self):
        for changes in [dict(target_date='2024-12-31'),dict(as_of='2025-01-01'),
                        dict(as_of='2016-12-31',target_date='2017-12-31'),
                        dict(horizon='month'),dict(target_date='2027-12-31')]:
            with self.assertRaises(ValueError):
                f.record(self.db,self.card,self.req | changes)
        self.assertEqual(f.report(self.db),{})

    def test_ledger(self):
        f.record(self.db,self.card,self.req)
        with self.assertRaises(sqlite3.IntegrityError):
            f.record(self.db,self.card,self.req)
        with self.assertRaises(ValueError):
            f.resolve(self.db,'try',1,'premature')
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE predictions SET payload='{}'")
        self.db.rollback()
        historical = self.req | dict(id='past',as_of='2019-12-31',target_date='2020-12-31')
        f.record(self.db,self.card,historical,True)
        f.resolve(self.db,'past',0,'fixture')
        with self.assertRaises(sqlite3.IntegrityError):
            f.resolve(self.db,'past',1,'changed')
        self.assertEqual(f.report(self.db)['live']['pending'], ['try'])
        self.assertEqual(f.report(self.db)['backtest']['hits'], 1)

    def test_timing(self):
        d = fixture() | dict(timing='forward', horizon='one year',lead_days=[365,366])
        for r in d['cases']:
            year = 2017 if r['split']=='train' else 2018
            r.update(as_of=f'{year}-01-01',target_date=f'{year+1}-01-01')
        self.assertEqual(rules.study(d)['known_by'],'2019-01-01')
        d['cases'][-1].update(as_of='2017-01-01',target_date='2018-01-01')
        with self.assertRaises(ValueError):
            rules.study(d)

    def test_contemporaneous(self):
        air = json.loads((ROOT/'principles/studies/nyc-air-1973.json').read_text())
        with self.assertRaises(ValueError):
            f.record(self.db,air,self.req)
