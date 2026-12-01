"""Prueba automática de Dino Chef: abre el juego en un móvil simulado, juega el
tutorial, abre todas las pantallas y falla si aparece cualquier error de JavaScript.
Uso: python3 tests/smoke.py [ruta/index.html] [ruta/chrome]"""
import sys, datetime, pathlib
from playwright.sync_api import sync_playwright

page_path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'index.html').resolve()
chrome = sys.argv[2] if len(sys.argv) > 2 else None
errors = []

def save(pg, data):
    pg.evaluate("d=>localStorage.setItem('dino-chef-v1',JSON.stringify(d))", data)
    pg.reload(); pg.wait_for_timeout(3500); pg.mouse.click(195, 400); pg.wait_for_timeout(900)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 800}, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(page_path.as_uri()); pg.wait_for_timeout(3500); pg.mouse.click(195, 400); pg.wait_for_timeout(900)
    if pg.is_visible('#bClaim'): pg.click('#bClaim', force=True); pg.wait_for_timeout(500)
    r = pg.eval_on_selector('#cv', 'e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.width,b.height]}')
    sc = r[2] / 450; ex = max(0, min(1000, r[3] / sc) - 800) * .5
    tap = lambda x, y: pg.mouse.click(r[0] + x * sc, r[1] + (y + ex) * sc)
    # Tutorial del día 1
    pg.click('#bPlay', force=True); pg.wait_for_timeout(800)
    # Introducción en viñetas (primera vez)
    for i in range(6):
        if not pg.is_visible('#story'): break
        pg.wait_for_timeout(700)
        if len(sys.argv) > 3: pg.screenshot(path=f'{sys.argv[3]}/story{i}.png')
        pg.click('#stNext', force=True)
    pg.wait_for_timeout(1500)
    tap(62, 722); pg.wait_for_timeout(3400); tap(62, 575); pg.wait_for_timeout(500); tap(135, 440); pg.wait_for_timeout(3000)
    tap(172, 722); pg.wait_for_timeout(500); tap(135, 440); pg.wait_for_timeout(1500)
    # Pantallas con progreso avanzado
    t = datetime.date.today().isoformat()
    save(pg, {'coins': 5000, 'day': 12, 'tut': True, 'xp': 900, 'daily': {'last': t, 'streak': 2}})
    for btn, close in [('#bDays', '#bCloseD'), ('#bShop', '#bClose'), ('#bMis', '#bCloseM'), ('#bRank', '#bCloseR'),
                       ('#bAlbum', '#bCloseA'), ('#bLvl', '#bCloseL'), ('#bPass', '#bClosePass')]:
        if pg.query_selector(btn):
            pg.click(btn, force=True); pg.wait_for_timeout(500); pg.click(close, force=True); pg.wait_for_timeout(300)
    for extra in ['#bLocal']:
        if pg.query_selector(extra) and pg.is_visible(extra):
            pg.click(extra, force=True); pg.wait_for_timeout(600)
            for tabsel in ['[data-ltab=staff]', '[data-ltab=local]', '[data-ltab=menu]']:
                if pg.query_selector(tabsel): pg.click(tabsel, force=True); pg.wait_for_timeout(300)
            if pg.query_selector('#bCloseLoc'): pg.click('#bCloseLoc', force=True); pg.wait_for_timeout(300)
    pg.click('#bKitchen', force=True); pg.wait_for_timeout(1200); tap(62, 585); pg.wait_for_timeout(400)
    pg.click('#bCloseU', force=True); pg.click('#bUpDone', force=True); pg.wait_for_timeout(1200)
    # Un día normal y un día de jefe
    for d in (12, 10):
        pg.click('.mnav #bDays', force=True); pg.wait_for_timeout(500)
        pg.click(f'.dy[data-d="{d}"]', force=True); pg.wait_for_timeout(1000); pg.click('#bGo', force=True); pg.wait_for_timeout(6000)
        tap(62, 722); tap(172, 722); pg.wait_for_timeout(3000); tap(62, 575); tap(225, 505); pg.wait_for_timeout(1500)
        pg.click('canvas', position={'x': 30, 'y': 30}, force=True); pg.wait_for_timeout(400)
        if pg.is_visible('#bQuit'): pg.click('#bQuit', force=True); pg.wait_for_timeout(1200)
    b.close()

if errors:
    print('ERRORES:'); [print(' -', e) for e in errors]; sys.exit(1)
print('OK: sin errores')
