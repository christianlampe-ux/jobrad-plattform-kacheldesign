"""Screenshots der wichtigsten Seiten (mobil + Desktop) mit Playwright.

Vorher im Repo-Root einen Server starten:  python3 -m http.server 8765
Aufruf:  python3 tools/screenshot.py   -> Bilder landen in shots/ (nicht einchecken)
Ablauf im Prototyp: Startseite -> "Leasing starten" -> Demo-Login "Lena Berger" -> Kacheln -> Detailseiten.
"""
import os
from playwright.sync_api import sync_playwright
URL = os.environ.get('URL', 'http://127.0.0.1:8765/index.html')
OUT = 'shots'; os.makedirs(OUT, exist_ok=True)
PAGES = [('freigabe', 'Dein Arbeitgeber gibt'), ('warenkorb', 'Angebote warten'), ('zusatz', 'Wähle Service'), ('vertrag', 'Der letzte Schritt')]
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, tag in [(390, 844, 'm'), (1280, 860, 'd')]:
        pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(URL, wait_until='networkidle'); pg.wait_for_timeout(1200)
        pg.screenshot(path=f'{OUT}/{tag}_start.png')
        pg.get_by_text('Leasing starten').first.click(); pg.wait_for_timeout(800)
        pg.get_by_text('Lena Berger').first.click(); pg.wait_for_timeout(1500)
        pg.screenshot(path=f'{OUT}/{tag}_kacheln.png')
        for name, key in PAGES:
            pg.get_by_text(key).first.click(); pg.wait_for_timeout(1300)
            pg.screenshot(path=f'{OUT}/{tag}_{name}.png', full_page=True)
            if tag == 'm': pg.get_by_role('button', name='Zurück zu Dein Leasing').first.click()
            else: pg.get_by_text('Dein Leasing').first.click()
            pg.wait_for_timeout(1200)
        print(tag, 'Fehler:', errs or 'keine')
    b.close()
