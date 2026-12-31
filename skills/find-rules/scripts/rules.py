"""Mine one threshold on discovery data, score once, maintain World Formula indexes."""
import argparse
from datetime import date
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit

START = '<!-- world-formula:index -->'
END = '<!-- /world-formula:index -->'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def validate(data):
    for field in ('domain', 'target', 'scope', 'limits', 'method'):
        value = data[field]
        require(isinstance(value, str) and value.strip() and len(value) <= 1000
                and not any(c in value for c in '\r\n<>|[]`'), field)
    require(isinstance(data['cases'], list) and data['cases'], 'empty cases')
    sources = data['sources']
    require(sources and isinstance(sources, dict), 'sources')
    for name, url in sources.items():
        require(re.fullmatch(r'[\w.-]{1,80}', name) and isinstance(url, str), 'source')
        parsed = urlsplit(url)
        require(parsed.scheme == 'https' and parsed.hostname and not parsed.username
                and not parsed.password and not parsed.query and not re.search(r'[\s<>]', url), 'source URL')
    ids, groups = set(), {}
    train, test = [], []
    features = set(data['cases'][0]['x'])
    require(0 < len(features) <= 100 and all(re.fullmatch(r'[\w.-]{1,64}', k) for k in features), 'features')
    for row in data['cases']:
        part = row['split']
        require(part in ('train', 'test'), 'split')
        for f in ('id', 'group', 'source'):
            require(re.fullmatch(r'[\w.-]{1,80}', row[f]), f)
        key = (sources[row['source']].split('#')[0], row['id'])
        require(key not in ids, 'duplicate source record')
        ids.add(key)
        require(groups.setdefault(row['group'], part) == part, 'group crosses split')
        require(type(row['y']) is int and row['y'] in (0, 1), 'binary y')
        x = row['x']
        require(set(x) == features and all(type(v) in (float, int) and math.isfinite(v)
                                           for v in x.values()), 'numeric x')
        (train if part == 'train' else test).append(row)
    require(len(train) >= 30 and len(test) >= 20, 'need >=30 train and >=20 test')
    require(len({r['y'] for r in train}) == 2, 'need both training classes')
    return train, test


def discover(train):
    n = len(train)
    ones = sum(r['y'] for r in train)
    baseline = int(ones * 2 > n)
    best = None
    tested = 0
    for key in sorted(train[0]['x']):
        ordered = sorted((r['x'][key], r['y']) for r in train)
        left = 0
        for i, (v, y) in enumerate(ordered[:-1], 1):
            left += y
            if min(i, n-i) < max(5, n//10) or ordered[i][0] == v:
                continue
            correct = (i-left) + (ones-left)
            for op, hits in [('>', correct), ('<=', n-correct)]:
                tested += 1
                if best is None or hits > best['hits']:
                    best = dict(feature=key, op=op, threshold=v, hits=hits)
    require(best, 'no eligible threshold')
    return dict(**best, candidates=tested, baseline=baseline, n=n,
                baseline_hits=max(ones, n-ones))


def score(rule, test):
    wins = losses = hits = 0
    misses = []
    for r in test:
        above = r['x'][rule['feature']] > rule['threshold']
        pred = above if rule['op'] == '>' else not above
        correct = pred == r['y']
        base = rule['baseline'] == r['y']
        wins += correct and not base
        losses += base and not correct
        hits += correct
        if not correct and len(misses) < 5:
            misses.append([r['source'], r['id']])
    status = 'no-gain'
    if rule['hits'] > rule['baseline_hits'] and wins > losses:
        status = 'observed-gain'
    if len({r['y'] for r in test}) < 2:
        status = 'inconclusive'
    return dict(n=len(test), hits=hits, baseline_hits=hits-wins+losses,
                wins=wins, losses=losses, examples=misses, status=status)


def study(data):
    train, test = validate(data)
    timing = {}
    if data.get('timing') == 'forward':
        bounds = data['lead_days']
        require(len(bounds) == 2 and all(type(v) is int for v in bounds)
                and 0 < bounds[0] <= bounds[1], 'lead_days')
        require(isinstance(data['horizon'], str) and data['horizon'].strip(), 'horizon')
        last = {}
        for part, rows in [('train', train), ('test', test)]:
            dates = [(date.fromisoformat(r['as_of']), date.fromisoformat(r['target_date'])) for r in rows]
            require(all(bounds[0] <= (b-a).days <= bounds[1] for a,b in dates), 'invalid time order')
            last[part] = max(b for a,b in dates)
        require(last['train'] <= min(date.fromisoformat(r['as_of']) for r in test), 'temporal overlap')
        timing = dict(timing='forward', horizon=data['horizon'], lead_days=bounds,
                      known_by=last['test'].isoformat())
    rule = discover(train)
    return timing | {k: data[k] for k in ('domain','target','scope','limits','method','sources')} | {
        'data_sha256': digest(data), 'rule': rule, 'holdout': score(rule, test)}


def formula(r):
    return f"{r['feature']} {r['op']} {r['threshold']}"


INDEX_TEXT = {
    'en': ('| ID | Domain | Candidate formula | Measure |', 'Held-out evaluations',
           '| Study | Condition → prediction | Hits / total | Baseline hits | Outcome |', {}),
    'zh': ('| ID | 領域 | 候選公式 | 可驗證指標 | 潛在應用 |', '留出測試紀錄',
           '| 研究 | 條件 → 預測 | 命中 / 總數 | 基準命中 | 觀察結果 |',
           {'observed-gain':'本批有提升','no-gain':'未見穩定提升','inconclusive':'無法判斷'}),
    'ja': ('| ID | 分野 | 法則の候補 | 評価指標 |', '未使用データでの検証',
           '| 研究 | 条件 → 予測 | 正解数 / 総数 | 基準の正解数 | 結果 |',
           {'observed-gain':'今回の標本で改善','no-gain':'安定した改善なし','inconclusive':'判定不能'}),
    'ko': ('| ID | 분야 | 후보 공식 | 평가 지표 |', '별도 검증 데이터로 평가한 결과',
           '| 연구 | 조건 → 예측 | 정답 수 / 전체 | 기준 정답 수 | 결과 |',
           {'observed-gain':'이번 표본에서 개선','no-gain':'일관된 개선 없음','inconclusive':'판단 불가'}),
}

STUDY_TEXT = {
    'zh': {'mlb-win': ('職棒','下一季勝場多於敗場'), 'nyc-air-1973': ('紐約空氣品質','同日臭氧高於 50 ppb')},
    'ja': {'mlb-win': ('野球','来季は勝ち越し'), 'nyc-air-1973': ('ニューヨークの大気質','同日のオゾン濃度が 50 ppb を超える')},
    'ko': {'mlb-win': ('야구','다음 시즌 승리가 패배보다 많음'), 'nyc-air-1973': ('뉴욕 대기질','당일 오존 농도가 50 ppb 초과')},
}


def render(root, extra=None):
    library = root/'principles'
    catalog = json.loads((library/'candidates.json').read_text())
    studies = {p.stem: json.loads(p.read_text()) for p in (library/'studies').glob('*.json')}
    if extra:
        name, result = extra
        require(name not in studies or studies[name] == result, 'use a new study ID for a revision')
        require(all(k == name or v['data_sha256'] != result['data_sha256']
                    for k,v in studies.items()), 'study already exists')
        studies[name] = result
    outputs = {}
    pages = {'en':'README.md','zh':'README.zh-TW.md','ja':'README.ja.md','ko':'README.ko.md'}
    for filename in (*pages.values(),'principles','principles/studies'):
        require(not (root/filename).is_symlink(), 'refusing symlink output')
    require(len({item['id'] for item in catalog}) == len(catalog), 'duplicate principle ID')
    for lang, file in pages.items():
        path = root/file
        old = path.read_text()
        require(old.count(START) == old.count(END) == 1 and old.index(START)<old.index(END), file)
        header, title, results, statuses = INDEX_TEXT[lang]
        rows = [header, '|' + '---|' * (header.count('|') - 1)]
        for item in catalog:
            rows.append('| ' + ' | '.join([item['id']] + item[lang]) + ' |')
        if studies:
            rows.extend(['', '#### ' + title, '', results, '|---|---|---|---|---|'])
        for name, d in sorted(studies.items()):
            require(re.fullmatch('[a-z0-9-]+', name), 'study ID')
            h = d['holdout']
            label = statuses.get(h['status'], h['status'])
            domain, target = STUDY_TEXT.get(lang, {}).get(name, (d['domain'], d['target']))
            rows.append(f"| [{domain} · {name}](principles/studies/{name}.json) | "
                        f"`{formula(d['rule'])}` → {target} | {h['hits']} / {h['n']} | {h['baseline_hits']} | {label} |")
        outputs[path] = old.split(START)[0]+START+'\n\n'+'\n'.join(rows)+'\n\n'+END+old.split(END)[1]
    return outputs


def save(path, content):
    if path.exists() and path.read_text() == content:
        return
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf8') as t:
        t.write(content)
    os.chmod(t.name, 0o644)
    os.replace(t.name, path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['evaluate','publish','sync','check'])
    parser.add_argument('dataset', nargs='?', type=Path)
    parser.add_argument('--id')
    args = parser.parse_args()
    root = Path.cwd()
    if args.action in ('sync','check'):
        for path, text in render(root).items():
            if args.action == 'check':
                require(path.read_text() == text, f'stale {path}')
            else:
                save(path, text)
        return
    require(args.dataset, 'dataset path required')
    result = study(json.loads(args.dataset.read_text()))
    content = json.dumps(result, ensure_ascii=False, indent=2)+'\n'
    print(content)
    if args.action == 'publish':
        require(re.fullmatch('[a-z0-9][a-z0-9-]{0,63}', args.id or ''), 'study ID')
        outputs = render(root, (args.id, result))
        path = root/'principles'/'studies'/(args.id+'.json')
        require(not path.is_symlink(), 'refusing symlink output')
        if not path.exists():
            with path.open('x', encoding='utf8') as f:
                f.write(content)
        for path, text in outputs.items():
            save(path, text)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, IndexError, TypeError, OSError, OverflowError) as exc:
        raise SystemExit(f'find-rules: {exc}')
