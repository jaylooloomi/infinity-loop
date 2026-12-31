"""Build the masked study packet or replay frozen answers against Lahman Teams."""
import csv
import hashlib
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'skills/find-rules/scripts'))
import rules

URL = 'https://github.com/vincentarelbundock/Rdatasets/blob/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/Lahman/Teams.csv'
YEARS = (2019, 2022, 2025)


def load(path):
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '9d1c390df5d2a422175f6bcfb56d099cfb9c5805586ba5e3f8c895a9952423ad'
    rows = list(csv.DictReader(raw.decode().splitlines()))
    return {(int(r['yearID']),r['franchID']): r for r in rows}


def features(r):
    return dict(win_pct=round(100*int(r['W'])/(int(r['W'])+int(r['L'])),2),
                scored=int(r['R']), allowed=int(r['RA']), margin=int(r['R'])-int(r['RA']))


def outcome(r):
    return int(int(r['W']) > int(r['L']))


def prepare(rows):
    train = []
    quiz = []
    for (year, team), row in sorted(rows.items()):
        target = year+1
        if target in YEARS:
            quiz.append((target, team, features(row)))
        elif 1999 <= target <= 2017:
            train.append(dict(id=f'{target}-{team}', group=str(target), source='teams',
                              split='train' if target <= 2014 else 'test',
                              as_of=f'{year}-12-31', target_date=f'{target}-12-31',
                              x=features(row), y=outcome(rows[target, team])))
    random.Random(413).shuffle(quiz)
    assert len(quiz) == 90 and len(train) == 570
    data = dict(timing='forward', horizon='next season', lead_days=[365,366],
                domain='Baseball', target='Next season wins exceed losses',
                scope='MLB franchises, 1999–2014 target seasons, validation 2015–2017',
                method='Use only preceding regular season win percentage and total runs scored, allowed and margin. Join on franchID.',
                limits='Franchises recur across seasons. Roster and schedule changes unobserved.',
                sources={'teams':URL}, cases=train)
    return data, quiz


def packet(data, quiz):
    lines = ['Prior season: win percent, runs scored, runs allowed, run margin. Last column = next season wins exceed losses (1=yes).',
             'Training (480):']
    def fmt(x):
        return ' '.join(map(str,x.values()))
    for row in data['cases'][:480]:
        lines.append(fmt(row['x'])+' '+str(row['y']))
    lines.append('Forecast these 90 masked cases in order (ID followed by four features):')
    lines.extend(f'{i} '+fmt(x) for i, (_,_,x) in enumerate(quiz,1))
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    rows = load(sys.argv[1])
    data, quiz = prepare(rows)
    card = rules.study(data)
    if sys.argv[2] == 'prepare':
        Path('/tmp/wf-packet.txt').write_text(packet(data,quiz))
        Path('/tmp/wf-baseball.json').write_text(json.dumps(data))
        print(card)
    else:
        from scoring import replay
        replay(rows, data, quiz, card)
