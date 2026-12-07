"""Baut index.html (GitHub Pages) aus der Kacheldesign-Quelldatei.

Aufruf im Repo-Root:  python3 tools/build.py
- haengt die lokalen React/ReactDOM-Kopien aus vendor/ ein
- stellt Leaflet von unpkg auf vendor/leaflet um
- ersetzt die 4 Calmetta-@font-face-Regeln durch Fira Sans (OFL), weil Calmetta
  lizenzbedingt nicht oeffentlich ausgeliefert werden darf
- ergaenzt PWA-Meta-Tags (Standalone ohne Browserleisten)
"""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'source', 'Leasing Plattform 3 - responsive - Kacheldesign.dc.html')
src = open(SRC, encoding='utf-8').read()
a='<script src="./support.js"></script>'
src=src.replace(a,'<title>JobRad Leasing – Prototyp</title>\n<script src="./vendor/react.production.min.js"></script>\n<script src="./vendor/react-dom.production.min.js"></script>\n'+a,1)
for x,y in [('https://unpkg.com/leaflet@1.9.4/dist/leaflet.css','./vendor/leaflet/leaflet.css'),('https://unpkg.com/leaflet@1.9.4/dist/leaflet.js','./vendor/leaflet/leaflet.js')]:
    assert src.count(x)==1; src=src.replace(x,y)
old=re.findall(r"  @font-face\{font-family:Calmetta;[^\n]*\n",src); assert len(old)==4
new=''.join("  @font-face{font-family:Calmetta;src:url('assets/fonts/fira-sans-latin-%d-normal.woff2') format('woff2');font-weight:%d;font-style:normal;font-display:swap}\n"%(w,w) for w in [300,400,500,600,700,800])
i=src.index(old[0]); j=src.index(old[-1])+len(old[-1]); src=src[:i]+new+src[j:]

head_extra = """<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="JobRad">
<meta name="theme-color" content="#ffffff">
<link rel="manifest" href="./manifest.webmanifest">
<link rel="apple-touch-icon" href="./assets/apple-touch-icon.png">
"""
vp='<meta name="viewport" content="width=device-width, initial-scale=1">'
assert src.count(vp)==1
src=src.replace(vp,'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'+head_extra)
# Logik zusaetzlich als normales Skript einbetten: Gears erlaubt kein new Function/eval (CSP).
m=re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>',src,re.S); assert m
factory='<script>window.__dcLogicFactory=function(DCLogic,StreamableLogic,React){\n'+m.group(1)+'\n;return (typeof Component!=="undefined"&&Component)||undefined;};</script>\n'
sup='<script src="./support.js"></script>'; assert src.count(sup)==1
src=src.replace(sup,factory+sup,1)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(src)
print('index.html gebaut')
