"""Bundle a single offline preview without changing the checked-in page."""
import base64
import json
from pathlib import Path
import sys

site = Path(__file__).resolve().parent
root = site.parent
html = (root/'index.html').read_text()
css = (site/'main.css').read_text()
js = (site/'main.js').read_text()
data = {path: (root/path).read_text() for path in (
    'principles/candidates.json', 'principles/studies/mlb-win.json',
    'principles/studies/nyc-air-1973.json', 'research/forecast/scores.csv')}
js = 'const snapshot = '+json.dumps(data).replace('<', r'\u003c')+';\n'+js.replace(
    'await fetch(path)', 'new Response(snapshot[path])')
html = html.replace('<link rel="stylesheet" href="site/main.css">', '<style>'+css+'</style>')
html = html.replace('<script defer src="site/main.js"></script>', '')
html = html.replace('</body>', '<script>'+js+'</script></body>')
for name, mime in [('Cinzel.ttf','font/ttf'), ('mark.svg','image/svg+xml'),
                   ('mirror.webp','image/webp'), ('library.webp','image/webp'), ('future.webp','image/webp')]:
    url = 'data:'+mime+';base64,'+base64.b64encode((site/name).read_bytes()).decode()
    html = html.replace('site/'+name,url).replace('url('+name+')','url('+url+')')
html += '<!-- '+(site/'OFL.txt').read_text()+' -->'
Path(sys.argv[1]).write_text(html)
