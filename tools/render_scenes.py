import pathlib,base64,sys
from playwright.sync_api import sync_playwright
TH=[('jungla',0,'#74c69d','#40916c','#95d5b2',0),('playa',0,'#48cae4','#f6d186','#ffe8ad',0),('pantano',2,'#6b9080','#4f772d','#a3b18a',0),('volcan',1,'#c0504d','#7b2d26','#c9774a',0),('glaciar',4,'#cde9fb','#9fd3f2','#eaf6ff',0),('noche',0,'#2e3b6b','#1d2b53','#2d6a4f',1),('cristal',5,'#7b2cbf','#3c096c','#b07fe0',0),('neon',5,'#3c096c','#240046','#5a189a',1),('dorado',3,'#e8a33d','#a8711f','#f0cf7a',0)]
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
out=pathlib.Path('/home/claude/p3d/outs');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':1260,'height':420});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('/home/claude/p3d/scene.html').as_uri());pg.wait_for_timeout(400)
    if errs:print(errs);sys.exit(1)
    for n,de,far,mid,g,night in TH:
        if only and n not in only:continue
        d=pg.evaluate("o=>renderScene(o)",{'de':de,'far':far,'mid':mid,'ground':g,'night':night});(out/f'scene_{n}.png').write_bytes(base64.b64decode(d.split(',')[1]))
    print('ok',errs);b.close()
