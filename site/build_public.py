"""Publish the landing page only, without copying study cards or case records."""
import csv
import json
from pathlib import Path
import shutil
import sys

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1])
out.mkdir(exist_ok=False)
(out/'site').mkdir()
shutil.copyfile(root/'index.html', out/'index.html')
for name in ('main.css', 'mark.svg', 'Cinzel.ttf', 'OFL.txt', 'mirror.webp', 'library.webp', 'future.webp'):
    shutil.copyfile(root/'site'/name, out/'site'/name)


def read(path):
    return json.loads((root/path).read_text(encoding='utf8'))


# Only the text and numbers displayed by the landing page.
catalog = 'principles/candidates.json'
display = {catalog: [dict(id=r['id'], zh=r['zh'][:4]) for r in read(catalog)]}
for name in ('mlb-win', 'nyc-air-1973'):
    path = f'principles/studies/{name}.json'
    card = read(path)
    display[path] = dict(rule=dict(op=card['rule']['op'], threshold=float(card['rule']['threshold'])),
                         holdout={k:int(card['holdout'][k]) for k in ('hits','n')})
with (root/'research/forecast/scores.csv').open() as file:
    rows = list(csv.DictReader(file))
summary = dict(total=len(rows), hits=[sum(r[k]==r['actual'] for r in rows) for k in 'ABCDE'])
js = (root/'site/main.js').read_text()
start = js.index('get(file).then')
end = js.index('for(const [cmd',start)
render = js[js.index("  ['原生 AI'",start):js.index('}).catch(',start)]
render = render.replace('rows.filter(r=>r[3+i]===r[8]).length','summary.hits[i]').replace('rows.length','summary.total')
js = js[:start] + 'const summary = ' + json.dumps(summary) + ';\n' + render + js[end:]
js = 'const display = ' + json.dumps(display) + ';\n' + js.replace('await fetch(path)', 'new Response(JSON.stringify(display[path]))')
(out/'site/main.js').write_text(js,encoding='utf8')
