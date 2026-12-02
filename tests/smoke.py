"""Prueba automática de NekoPark: abre el juego en ordenador, móvil en horizontal y
móvil en vertical (girado), hace el tutorial, usa la incubadora, toca dinos, abre todas las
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
        state = lambda: pg.evaluate("JSON.parse(localStorage.getItem('dinovalle-v1'))")
        box = pg.eval_on_selector('#cv', 'e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.width,b.height]}')
        # Tutorial de Neko: tienda, huevo instantáneo, abrir, llevar al parque, acariciar
        assert pg.is_visible('#tut'), 'no aparece el tutorial'
        if shots: pg.screenshot(path=f'{shots}/{name}-tutorial.png')
        pg.fill('#pni', 'Alvaro', force=True); pg.click('#pnf button', force=True); pg.wait_for_timeout(200)
        assert state()['pn'] == 'Alvaro', 'no se guardó el nombre'
        pg.click('.dock [data-t=huevos]'); pg.wait_for_timeout(300)
        pg.click('[data-act=buy][data-i="0"]', force=True); pg.wait_for_timeout(400)
        if shots: pg.screenshot(path=f'{shots}/{name}-tutorial-inc.png')
        pg.click('#inc [data-act=eggall]', force=True); pg.wait_for_timeout(300)
        pg.click('[data-act=openall]', force=True); pg.wait_for_timeout(300)
        if shots: pg.screenshot(path=f'{shots}/{name}-huevos.png')
        pg.click('[data-act=keep]', force=True); pg.wait_for_timeout(400)
        assert len(state()['dn']) == 3, 'no se guardaron los dinos'
        dims = pg.evaluate("()=>{const c=document.getElementById('cv'),b=c.getBoundingClientRect();return [c.clientWidth,c.clientHeight,b.left,b.top,b.right,matchMedia('(orientation:portrait) and (pointer:coarse)').matches]}")
        Wc, Hc, L, Tp, Rt, rot = dims
        for d in state()['dn']:
            if state()['tut'] >= 6: break
            lx, ly = d['x'] * Wc, Hc * (.58 + .3 * d['d']) - 12
            sx, sy = (Rt - ly, Tp + lx) if rot else (L + lx, Tp + ly)
            pg.mouse.click(sx, sy); pg.wait_for_timeout(200)
        assert state()['tut'] == 6, f"el tutorial no avanzó: {state()['tut']}"
        if pg.is_visible('#mom'): pg.click('[data-act=closemom]')  # tarjeta de nacimiento especial (dorado)
        pg.click('[data-act=tutnext]'); pg.wait_for_timeout(1200)
        if pg.is_visible('#mom'): pg.click('[data-act=closemom]'); pg.wait_for_timeout(900)
        assert state()['tut'] == 99
        for _ in range(4):  # mensajes de Neko con las novedades desbloqueadas
            if pg.is_visible('[data-act=nekook]'): pg.click('[data-act=nekook]'); pg.wait_for_timeout(150)
        # Recompensa diaria (día 1): ahora se cobra sola, sin ventana
        pg.wait_for_timeout(600)
        assert not pg.is_visible('#dly [data-act=daily]'), 'la recompensa diaria no debería abrir ventana'
        assert state()['daily']['streak'] == 1, 'la recompensa diaria no se cobró'
        # Segunda compra: incubadora real, abrir ya pagando
        pg.evaluate("()=>{}")
        pg.wait_for_timeout(3000); pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())"); pg.wait_for_timeout(200); pg.evaluate("(document.querySelector('#ov').hidden||!document.querySelector('[data-act=buy]'))&&document.querySelector('.dock [data-t=huevos]').click()"); pg.wait_for_timeout(300)
        pg.click('[data-act=buy][data-i="0"]', force=True); pg.wait_for_timeout(300)
        assert len(state()['inc']) == 3, 'los huevos no fueron a la incubadora'
        if shots: pg.screenshot(path=f'{shots}/{name}-incubadora.png')
        pg.click('#inc [data-act=egg]', force=True); pg.wait_for_timeout(250)
        if shots: pg.screenshot(path=f'{shots}/{name}-abrirya.png')
        pg.click('[data-act=skip]', force=True); pg.wait_for_timeout(300)
        # Apertura épica: tocar el huevo hasta que se rompa
        for _ in range(6):
            if not pg.is_visible('[data-act=open]'): break
            pg.click('[data-act=open]', force=True); pg.wait_for_timeout(200)
        pg.wait_for_timeout(700)
        assert not pg.is_visible('[data-act=open]'), 'el huevo no se rompió a toques'
        if shots: pg.screenshot(path=f'{shots}/{name}-revelado.png')
        if pg.is_visible('[data-act=opnext]'): pg.click('[data-act=opnext]', force=True); pg.wait_for_timeout(300)
        pg.click('[data-act=keep]', force=True); pg.wait_for_timeout(300)
        assert len(state()['dn']) == 5 and len(state()['inc']) == 2, 'abrir ya no funcionó'
        # Tocar el parque varias veces
        for i in range(5):
            pg.mouse.click(box[0] + box[2] * (.3 + i * .1), box[1] + box[3] * .7); pg.wait_for_timeout(120)
        # Objetivos: abrir 3 huevos ya está cumplido; recogerlo
        pg.click('[data-t=obj]', force=True); pg.wait_for_timeout(300)
        # Árbol de mejoras: si hay puntos, el nivel abre el árbol; gastar uno
        if pg.is_visible('.tree2'):
            u0 = sum(state()['up']); pg.click('.tnd.can'); pg.wait_for_timeout(200); pg.click('.tdet [data-act=up]'); pg.wait_for_timeout(200)
            assert sum(state()['up']) == u0 + 1, 'no se pudo gastar el punto de mejora'
            pg.click('.stabs [data-t=obj]'); pg.wait_for_timeout(200)
        if not pg.is_visible('[data-act=obj][data-i="0"]') and pg.is_visible('.stabs [data-t=obj]'): pg.click('.stabs [data-t=obj]', force=True); pg.wait_for_timeout(300)
        c0 = state()['c']; pg.click('[data-act=obj][data-i="0"]'); pg.wait_for_timeout(200)
        assert 0 in state()['obj'] and state()['c'] > c0, 'no se pudo recoger el objetivo'
        pg.click('[data-act=closeov]')
        # Sonido: apagar y encender la música
        pg.click('[data-t=menu]'); pg.wait_for_timeout(200)
        pg.click('[data-act=snd][data-k=m]'); pg.wait_for_timeout(150)
        assert state()['snd']['m'] == 0, 'no se apagó la música'
        pg.click('[data-act=snd][data-k=m]'); pg.wait_for_timeout(150); pg.click('[data-act=closeov]')
        # Todas las pantallas
        for t in ['manada', 'dex', 'mapa', 'obj', 'rank', 'cuenta', 'deco', 'inst']:
            if t in ('rank', 'cuenta'):
                pg.click('[data-t=menu]'); pg.wait_for_timeout(200)
                if not pg.is_visible(f'.mbtn[data-t={t}]'): pg.click('[data-act=closeov]'); continue  # aún bloqueado por nivel
                pg.click(f'.mbtn[data-t={t}]')
            elif t in ('up', 'deco', 'inst'):
                pg.click('.dock [data-t=huevos]'); pg.wait_for_timeout(200)
                if not pg.is_visible(f'[data-act=shopt][data-s={t}]'): pg.click('[data-act=closeov]'); continue
                pg.click(f'[data-act=shopt][data-s={t}]')
            else:
                if not pg.is_visible(f'.hud [data-t={t}]'): continue
                pg.click(f'.hud [data-t={t}]')
            pg.wait_for_timeout(400)
            if shots: pg.screenshot(path=f'{shots}/{name}-{t}.png')
            pg.click('[data-act=closeov]')
        if shots: pg.screenshot(path=f'{shots}/{name}-valle.png')
        pg.context.close()
    b.close()

if errors:
    print('ERRORES:'); [print(' -', e) for e in errors]; sys.exit(1)
print('OK: sin errores de JavaScript')
