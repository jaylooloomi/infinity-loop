"""Publish the landing page only, without copying study cards or case records."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import sys

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1])
out.mkdir(exist_ok=False)
(out/'site').mkdir()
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

# Version the final assets, including data embedded in JS during this build.
html = (root/'index.html').read_text(encoding='utf8')
for asset in ('site/main.css', 'site/main.js'):
    version = hashlib.sha256((out/asset).read_bytes()).hexdigest()[:12]
    html = html.replace(f'"{asset}"', f'"{asset}?v={version}"')
(out/'index.html').write_text(html, encoding='utf8')

# Keep the default page intact. Build the WebGL edition from the same markup.
cosmos = out/'site/cosmos'
cosmos.mkdir()
for name in ('three.module.min.js','LICENSE','space.js','ui.js','layout.css'):
    shutil.copyfile(root/'site/cosmos'/name, cosmos/name)
for item, source in zip(display[catalog], read(catalog)):
    item['en'] = source['en'][:3]
(cosmos/'data.js').write_text('export const data = '+json.dumps(dict(
    candidates=display[catalog], baseball=display['principles/studies/mlb-win.json'],
    air=display['principles/studies/nyc-air-1973.json'], summary=summary))+';', encoding='utf8')
version = hashlib.sha256(b''.join(p.read_bytes() for p in sorted(cosmos.iterdir()))).hexdigest()[:12]
for module in ('ui.js','space.js'):
    text = (cosmos/module).read_text(encoding='utf8')
    for dep in ('data.js','space.js','three.module.min.js'):
        text = text.replace('./'+dep, './'+dep+'?v='+version)
    (cosmos/module).write_text(text, encoding='utf8')
html = html.replace('<link rel="preload" as="image" href="site/mirror.webp">','')
html = html[:html.index('<script defer')] + f"""
<link rel="stylesheet" href="site/cosmos/layout.css?v={version}">
<script type="module" src="site/cosmos/ui.js?v={version}"></script>
""" + html[html.index('</head>'):]
html = html.replace('<a class="git"', '''<select id="language" aria-label="Language">
<option value="zh-Hant">繁中</option><option value="en">EN</option>
<option value="ja">日本語</option><option value="ko">한국어</option>
</select><a class="git"''')
html = html[:html.index('<div id="art"')] + '''
<div id="art" aria-hidden="true"><canvas id="sky"></canvas></div>
<div class="edition"><button id="motion" aria-label="Pause">Ⅱ</button><a href="./" id="classic">原版</a></div>
''' + html[html.index('<div class="heroCopy"'):]
(out/'three.html').write_text(html,encoding='utf8')
