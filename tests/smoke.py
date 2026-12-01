"""Prueba automática de Dinovalle: abre el juego en ordenador, móvil en horizontal y
móvil en vertical (girado), compra y abre huevos, toca un dino, abre todas las
pantallas y falla si aparece cualquier error de JavaScript.
Uso: python3 tests/smoke.py [ruta/index.html] [ruta/chrome] [carpeta para capturas]"""
import sys, pathlib
from playwright.sync_api import sync_playwright

page_path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'index.html').resolve()
chrome = sys.argv[2] if len(sys.argv) > 2 else None
shots = sys.argv[3] if len(sys.argv) > 3 else None
errors = []

VIEWS = [
    ('pc', dict(viewport={'width': 1280, 'height': 720})),
    ('horizontal', dict(viewport={'width': 844, 'height': 390}, is_mobile=True, has_touch=True)),
    ('vertical', dict(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)),
]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch()
    for name, opts in VIEWS:
        pg = b.new_context(**opts).new_page()
        pg.on('pageerror', lambda e, n=name: errors.append(f'{n}: {e}'))
        pg.goto(page_path.as_uri()); pg.wait_for_timeout(800)
        # Comprar y abrir un huevo, llevar los dinos al valle
        pg.click('[data-t=huevos]'); pg.wait_for_timeout(300)
        pg.click('[data-act=buy][data-i="0"]'); pg.wait_for_timeout(300)
        assert pg.evaluate("JSON.parse(localStorage.getItem('dinovalle-v1')).inc.length") == 3, 'los huevos no fueron a la incubadora'
        if shots: pg.screenshot(path=f'{shots}/{name}-incubadora.png')
        # Abrir ya pagando, huevo a huevo
        for k in range(3):
            pg.click('#inc [data-act=egg]', force=True); pg.wait_for_timeout(250)
            if pg.is_visible('[data-act=skip]'): pg.click('[data-act=skip]', force=True); pg.wait_for_timeout(300)
            pg.click('[data-act=openall]', force=True); pg.wait_for_timeout(300)
            if k == 0 and shots: pg.screenshot(path=f'{shots}/{name}-huevos.png')
            pg.click('[data-act=keep]', force=True); pg.wait_for_timeout(300)
        pg.click('[data-act=open][data-i="0"]', force=True) if pg.is_visible('[data-act=open]') else None
        assert pg.evaluate("JSON.parse(localStorage.getItem('dinovalle-v1')).dn.length") == 3, 'no se guardaron los dinos'
        # Tocar el centro del valle varias veces
        box = pg.eval_on_selector('#cv', 'e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.width,b.height]}')
        for i in range(5):
            pg.mouse.click(box[0] + box[2] * (.3 + i * .1), box[1] + box[3] * .7); pg.wait_for_timeout(120)
        # Todas las pantallas
        for t in ['manada', 'dex', 'mejoras', 'rank', 'cuenta']:
            pg.click(f'[data-t={t}]'); pg.wait_for_timeout(400)
            if shots: pg.screenshot(path=f'{shots}/{name}-{t}.png')
            pg.click('[data-act=closeov]')
        if shots: pg.screenshot(path=f'{shots}/{name}-valle.png')
        pg.context.close()
    b.close()

if errors:
    print('ERRORES:'); [print(' -', e) for e in errors]; sys.exit(1)
print('OK: sin errores de JavaScript')
