"""Replay recorded AI answers. Write all formula predictions before looking up outcomes."""
import csv
from contextlib import closing
import hashlib
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from replay import ROOT, HERE, YEARS, packet, outcome, URL

sys.path.insert(0, str(ROOT/'skills/predict/scripts'))
import forecast


def answers(arm):
    bits = ''.join((HERE/f'{arm}.txt').read_text().split())
    assert len(bits) == 90 and set(bits) <= set('01')
    return list(map(int, bits))


def replay(rows, data, quiz, card):
    assert hashlib.sha256(packet(data, quiz).encode()).hexdigest() == 'e7c4da4010d8cecc4997b7142ec2149c1b3e83e3d1fa2f336d41517461acc4f2'
    assert card == json.loads((ROOT/'principles/studies/mlb-win.json').read_text())
    a, b = answers('A'), answers('B')
    scores = []
    with TemporaryDirectory() as directory, closing(forecast.connect(Path(directory)/'replay.db')) as db:
        for i, (year, team, x) in enumerate(quiz):
            request = dict(id=str(i+1), as_of=f'{year-1}-12-31', target_date=f'{year}-12-31',
                           horizon='next season', x=x, assumptions='Stable league and comparable schedule',
                           input_source=f'{URL} {year-1} {team}')
            c = forecast.record(db, card, request, historical=True)['prediction']
            scores.append([i+1, year, team, a[i], b[i], c, int(x['win_pct']>50), card['rule']['baseline']])
        assert len(forecast.report(db)['backtest']['pending']) == 90
        for row in scores:
            i, year, team = row[:3]
            y = outcome(rows[year,team])
            forecast.resolve(db,str(i),y,f'{URL} {year} {team}')
            row.append(y)
        print(forecast.report(db))
    with open('scores.csv','w',newline='') as file:
        writer = csv.writer(file,lineterminator='\n')
        writer.writerow(['id','year','franchise','A','B','C','D','E','actual'])
        writer.writerows(scores)
    for j, arm in enumerate('ABCDE',3):
        hits = [sum(row[j]==row[-1] for row in scores if row[1]==year) for year in YEARS]
        w = sum(r[j]==r[-1]!=r[3] for r in scores)
        l = sum(r[j]!=r[-1]==r[3] for r in scores)
        p = min(1, 2*sum(math.comb(w+l,i) for i in range(min(w,l)+1))/2**(w+l))
        print(arm, hits, sum(hits), w,l,p)
