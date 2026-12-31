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

# Both editions share the same localized UI and public data.
html = (root/'index.html').read_text(encoding='utf8')
css = 'site/main.css'
version = hashlib.sha256((out/css).read_bytes()).hexdigest()[:12]
html = html.replace(f'"{css}"', f'"{css}?v={version}"')
cosmos = out/'site/cosmos'
cosmos.mkdir()
for name in ('three.module.min.js','LICENSE','space.js','ui.js','layout.css'):
    shutil.copyfile(root/'site/cosmos'/name, cosmos/name)
for item, source in zip(display[catalog], read(catalog)):
    for lang in ('en','ja','ko'):
        item[lang] = source[lang][:3]
(cosmos/'data.js').write_text('export const data = '+json.dumps(dict(
    candidates=display[catalog], baseball=display['principles/studies/mlb-win.json'],
    air=display['principles/studies/nyc-air-1973.json'], summary=summary))+';', encoding='utf8')
version = hashlib.sha256(b''.join(p.read_bytes() for p in sorted(cosmos.iterdir()))).hexdigest()[:12]
for module in ('ui.js','space.js'):
    text = (cosmos/module).read_text(encoding='utf8')
    for dep in ('data.js','space.js','three.module.min.js'):
        text = text.replace('./'+dep, './'+dep+'?v='+version)
    (cosmos/module).write_text(text, encoding='utf8')
html = html[:html.index('<script defer')] + f"""
<link rel="stylesheet" href="site/cosmos/layout.css?v={version}">
<script type="module" src="site/cosmos/ui.js?v={version}"></script>
""" + html[html.index('</head>'):]
html = html.replace('<a class="git"', '''<select id="language" aria-label="Language">
<option value="zh-Hant">繁中</option><option value="en">EN</option>
<option value="ja">日本語</option><option value="ko">한국어</option>
</select><a class="git"''')
hero = html.index('<div class="heroCopy"')
classic = html[:hero] + '<div class="edition"><a href="./" id="editionLink" lang="en">Three.js</a></div>' + html[hero:]
(out/'classic.html').write_text(classic, encoding='utf8')

html = html.replace('<link rel="preload" as="image" href="site/mirror.webp">','')
html = html.replace('class="active" fetchpriority="high"', 'loading="lazy"')
html = html.replace('src="site/future.webp" alt=""></div>', 'src="site/future.webp" alt=""><canvas id="sky"></canvas></div>')
html = html.replace('<div class="heroCopy">', """
<div class="edition"><button id="motion" aria-label="Pause">Ⅱ</button><a href="classic.html" id="editionLink">原版</a></div>
<div class="heroCopy">""")
html = html.replace('<div id="steps">', '<div id="steps"><button aria-label="Earth"></button>')
html = html.replace('<span>03</span>', '<span>04</span>')
(out/'index.html').write_text(html,encoding='utf8')
# Preserve links to the earlier preview.
(out/'three.html').write_text(html,encoding='utf8')
