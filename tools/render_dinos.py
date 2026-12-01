import pathlib,sys,base64,json
from playwright.sync_api import sync_playwright
SPC={'rex':(0,'#ff7b7b','#d64545','#ffdcb0',0),'trici':(1,'#9bd645','#5a9216','#eef8cf',0),'bronti':(2,'#a99bff','#6f5fd6','#e8e1ff',0),'ptera':(3,'#ffb057','#e8590c','#ffe8cc',0),
 'raptor':(4,'#3dd6c8','#168a80','#d3f8f4',0),'estus':(5,'#5b9bf0','#2552a3','#c4e2ff',0),'vip':(6,'#ffe066','#e09f00','#fff6c7',0),
 'bossJ':(0,'#ff8a5b','#c0392b','#ffe0b2',0),'bossV':(0,'#ff5722','#5a1a12','#ffb347',1),'bossG':(0,'#bde0fe','#4a7fb5','#f0f8ff',2),'bossT':(6,'#ffe066','#c98a00','#fff6c7',0),
 'rayo':(4,'#c77dff','#7b2cbf','#f3e1ff',0,{'hat':1,'hc':'#ff4d6d'}),'chispas':(4,'#b5e48c','#52b788','#e9f5db',0,{'hat':2}),'tanque':(5,'#b08968','#7f5539','#ede0d4',0,{'apr':2}),'bruto':(4,'#6a994e','#386641','#dde5b6',0,{'hat':3,'apr':1,'scar':1})}
MO=['wait','happy','worry','angry']
only=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else list(SPC)
moods=sys.argv[2].split(',') if len(sys.argv)>2 else MO
out=pathlib.Path('/home/claude/p3d/out')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':512,'height':512});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('/home/claude/p3d/render.html').as_uri());pg.wait_for_timeout(500)
    if errs:print(errs);sys.exit(1)
    for k in only:
        v=SPC[k];sp,c,c2,bb,fx=v[:5];ex=v[5] if len(v)>5 else {}
        for m in moods:
            d=pg.evaluate("o=>renderOne(o)",{'sp':sp,'c':c,'c2':c2,'b':bb,'mo':MO.index(m),'fx':fx,**ex})
            (out/f'{k}_{m}.png').write_bytes(base64.b64decode(d.split(',')[1]))
        if k in ('rex','trici','bronti','ptera','raptor','estus','vip','tanque'):
            d=pg.evaluate("o=>renderOne(o)",{'sp':sp,'c':c,'c2':c2,'b':bb,'mo':0,'gl':1,**ex})
            (out/f'{k}_gl.png').write_bytes(base64.b64decode(d.split(',')[1]))
    print('ok',errs);b.close()
