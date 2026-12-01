import pathlib,base64
from playwright.sync_api import sync_playwright
CN=[['#e0a46a','#b06d3a','#9c5b33','#6e3b1f'],['#c9ccd1','#8d939b','#7d838c','#555b63'],['#fbfaf7','#dcd7cf','#ece7df','#bdb6ab'],['#ffe680','#d9a400','#e0a800','#9c6f00']]
J=[('tex_wall',{'k':0,'w':132,'h':136}),('tex_floor',{'k':1,'w':280,'h':120})]+[(f'tex_counter_{i}',{'k':2,'w':224,'h':152,'c':c}) for i,c in enumerate(CN)]
out=pathlib.Path('/home/claude/p3d/outp')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('/home/claude/p3d/relief.html').as_uri());pg.wait_for_timeout(400)
    for n,o in J:
        d=pg.evaluate("o=>renderTex(o)",o);(out/f'{n}.png').write_bytes(base64.b64decode(d.split(',')[1]))
    print('ok',errs);b.close()
