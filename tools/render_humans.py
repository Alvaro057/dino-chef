import pathlib,base64,sys
from playwright.sync_api import sync_playwright
J=[(f'neko_{n}',{'ch':0,'mo':i}) for i,n in enumerate(['idle','happy','shock','worry'])]+[(f'kenji_{n}',{'ch':1,'mo':i}) for i,n in enumerate(['idle','happy','shock'])]
out=pathlib.Path('/home/claude/p3d/outh');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('/home/claude/p3d/humans.html').as_uri());pg.wait_for_timeout(400)
    if errs:print(errs);sys.exit(1)
    for n,o in J:
        d=pg.evaluate("o=>renderH(o)",o);(out/f'{n}.png').write_bytes(base64.b64decode(d.split(',')[1]))
    print('ok',errs);b.close()
