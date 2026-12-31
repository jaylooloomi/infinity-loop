"""Binary projections, constrained scenario search and a local forecast ledger."""
import argparse
from contextlib import closing
from datetime import date, datetime, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
import sqlite3


def check(ok, message):
    if not ok:
        raise ValueError(message)


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)


def number(value):
    check(type(value) in (float, int) and math.isfinite(value), 'expected finite number')
    return value


def binary(value):
    check(type(value) is int and value in (0, 1), 'expected 0 or 1')
    return value


def predict(card, features):
    rule = card['rule']
    check(rule['op'] in ('>', '<='), 'unsupported operator')
    above = number(features[rule['feature']]) > number(rule['threshold'])
    return int(above if rule['op'] == '>' else not above)


def scenarios(card, request, optimize=False):
    feature = card['rule']['feature']
    base = request['x']
    result = {'baseline': predict(card, base), 'scenarios': []}
    names = set()
    for item in request['scenarios']:
        name = item['name']
        check(isinstance(name, str) and name.strip() and name not in names, 'bad scenario name')
        names.add(name)
        check(set(item['set']) == {feature}, 'change only the rule feature')
        cost = number(item['cost'])
        check(cost >= 0, 'negative cost')
        x = base | item['set']
        result['scenarios'].append(dict(name=name, cost=cost, x=x, prediction=predict(card,x)))
    check(names, 'no scenarios')
    if optimize:
        goal, budget = binary(request['goal']), number(request['budget'])
        check(budget >= 0, 'negative budget')
        options = [s for s in result['scenarios'] if s['cost'] <= budget and s['prediction'] == goal]
        if result['baseline'] == goal:
            result['best'] = {'name':'unchanged', 'cost':0, 'x':base, 'prediction':goal}
        else:
            result['best'] = min(options, key=lambda s:s['cost'], default=None)
    return result


SCHEMA = """
CREATE TABLE IF NOT EXISTS predictions(
 id TEXT PRIMARY KEY, created TEXT NOT NULL, mode TEXT NOT NULL, payload TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS outcomes(
 id TEXT PRIMARY KEY REFERENCES predictions(id), recorded TEXT NOT NULL,
 actual INTEGER NOT NULL, source TEXT NOT NULL);
"""


def connect(path):
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript(SCHEMA)
    for table in ('predictions', 'outcomes'):
        for op in ('DELETE','UPDATE'):
            db.execute(f"""CREATE TRIGGER IF NOT EXISTS block_{op}_{table} BEFORE {op} ON {table}
                BEGIN SELECT RAISE(ABORT,'append only'); END""")
    return db


def now():
    return datetime.now(timezone.utc)


def record(db, card, req, historical=False):
    created = now()
    issued, target = (date.fromisoformat(req[k]) for k in ('as_of', 'target_date'))
    check(issued < target, 'target must follow cutoff')
    if historical:
        check(target <= created.date(), 'backtest requires a past target')
    else:
        check(issued <= created.date() < target, 'live forecast requires known inputs and future target')
    for key in ('id', 'assumptions', 'input_source'):
        check(isinstance(req[key], str) and req[key].strip(), key)
    check(card.get('timing') == 'forward', 'study has no forward timing contract')
    check(date.fromisoformat(card['known_by']) <= issued, 'study uses later history')
    check(req['horizon'] == card['horizon'] and bool(card['horizon']), 'horizon mismatch')
    check(int(card['lead_days'][0]) <= (target-issued).days <= int(card['lead_days'][1]),
          'outside lead range')
    prediction = predict(card, req['x'])
    payload = dict(request=req, prediction=prediction, study=card,
                   version=sha256(encode(card).encode()).hexdigest())
    with db:
        db.execute('INSERT INTO predictions VALUES (?,?,?,?)',
                   (req['id'], created.isoformat(), 'backtest' if historical else 'live', encode(payload)))
    return dict(id=req['id'], prediction=prediction, version=payload['version'])


def resolve(db, key, actual, source):
    row = db.execute('SELECT payload FROM predictions WHERE id=?', (key,)).fetchone()
    check(row, 'unknown prediction')
    payload = json.loads(row[0])
    check(date.fromisoformat(payload['request']['target_date']) <= now().date(), 'not due')
    check(source.strip(), 'missing source')
    with db:
        db.execute('INSERT INTO outcomes VALUES (?,?,?,?)', (key,now().isoformat(),binary(actual),source))
    return dict(id=key, correct=actual == payload['prediction'])


def report(db):
    groups = {}
    for key, mode, raw, actual in db.execute(
            'SELECT id,mode,payload,actual FROM predictions LEFT JOIN outcomes USING(id) ORDER BY id'):
        p = json.loads(raw)
        group = groups.setdefault(mode, dict(pending=[], resolved=0, hits=0))
        if actual is None:
            group['pending'].append(key)
        else:
            group['resolved'] += 1
            group['hits'] += p['prediction'] == actual
    return groups


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='.world-formula/ledger.sqlite')
    sub = parser.add_subparsers(dest='action', required=True)
    for action in ('predict','simulate','optimize'):
        cmd = sub.add_parser(action)
        cmd.add_argument('card', type=Path)
        cmd.add_argument('request', type=Path)
        if action == 'predict':
            cmd.add_argument('--backtest', action='store_true')
    cmd = sub.add_parser('resolve')
    cmd.add_argument('id')
    cmd.add_argument('actual', type=int)
    cmd.add_argument('source')
    sub.add_parser('report')
    sub.add_parser('show').add_argument('id')
    args = parser.parse_args()
    if hasattr(args, 'card'):
        card, req = (json.loads(p.read_text(encoding='utf8')) for p in (args.card,args.request))
        if args.action != 'predict':
            print(encode(scenarios(card, req, args.action == 'optimize')))
            return
    path = Path(args.db)
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(connect(path)) as db:
        if args.action == 'report':
            out = report(db)
        elif args.action == 'show':
            row = db.execute('SELECT created,mode,payload,recorded,actual,source FROM predictions '
                             'LEFT JOIN outcomes USING(id) WHERE id=?', (args.id,)).fetchone()
            check(row, 'unknown prediction')
            out = dict(created=row[0], mode=row[1], forecast=json.loads(row[2]),
                       recorded=row[3], actual=row[4], source=row[5])
        elif args.action == 'resolve':
            out = resolve(db,args.id,args.actual,args.source)
        else:
            out = record(db,card,req,args.backtest)
        print(encode(out))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error, OverflowError) as exc:
        raise SystemExit(f'forecast: {exc}')
