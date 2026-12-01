import pathlib,sys,base64
from playwright.sync_api import sync_playwright
J=[('item_meat_raw',{'ob':0,'st':0}),('item_meat_cooked',{'ob':0,'st':1}),('item_meat_burnt',{'ob':0,'st':2}),('item_fern',{'ob':1}),('item_juice',{'ob':2}),
 ('item_egg_raw',{'ob':3,'st':0}),('item_egg_cooked',{'ob':3,'st':1}),('item_egg_burnt',{'ob':3,'st':2}),('item_egg_bin',{'ob':4}),('item_berry',{'ob':5}),('item_wrap',{'ob':6}),('item_skewer',{'ob':7})]
PL=[('piedra','#e9e4de','#b5aca3','#8a817c'),('madera','#e8c39e','#b07d4f','#8b5a2b'),('hoja','#a7e3c0','#52b788','#2d6a4f'),('concha','#ffe5ec','#ffb3c6','#fb6f92'),('hueso','#fffdf6','#ece1c9','#c9b79c'),('obsidiana','#6d6383','#2a2438','#a594f9'),('ambar','#ffd38a','#ff9505','#e2711d'),('oro','#fff6c7','#ffcf2e','#e09f00'),('neon','#ff9de2','#b5179e','#4cc9f0')]
for n,a,b,c in PL:J.append(('plate_'+n,{'ob':8,'c1':a,'c2':b,'c3':c}))
GR=[('#9aa5b4','#5c677d'),('#6c7380','#2b2f36'),('#eea877','#9c5a2e'),('#8a3324','#2b0b07'),('#ffe680','#c98a00')]
for i,(a,b) in enumerate(GR):J.append((f'grill_{i}',{'ob':9,'cam':1,'c1':a,'c2':b}))
J.append(('basket',{'ob':10,'cam':1,'c3':'#d9a066'}))
J+= [('chest_madera',{'ob':12,'cam':1,'c1':'#c98b52','c2':'#8b5a2b','c3':'#c0c0c0'}),('chest_madera_o',{'ob':12,'st':1,'cam':1,'c1':'#c98b52','c2':'#8b5a2b','c3':'#c0c0c0'}),('chest_plata',{'ob':12,'cam':1,'c1':'#c9d2dc','c2':'#7d8597','c3':'#4cc9f0'}),('chest_plata_o',{'ob':12,'st':1,'cam':1,'c1':'#c9d2dc','c2':'#7d8597','c3':'#4cc9f0'}),('chest_oro',{'ob':12,'cam':1,'c1':'#ffd23f','c2':'#d48c00','c3':'#ff4d6d'}),('chest_oro_o',{'ob':12,'st':1,'cam':1,'c1':'#ffd23f','c2':'#d48c00','c3':'#ff4d6d'}),('coin',{'ob':13,'cam':1})]
for i,c in enumerate(['#4a3020','#cd7f32','#d9dde3','#ffd23f']):J.append((f'juicer_{i}',{'ob':11,'cam':1,'c3':c}))
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
out=pathlib.Path('/home/claude/p3d/outp');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':320,'height':320});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('/home/claude/p3d/props.html').as_uri());pg.wait_for_timeout(500)
    if errs:print(errs);sys.exit(1)
    for n,o in J:
        if only and not any(n.startswith(x) for x in only):continue
        d=pg.evaluate("o=>renderOne(o)",o);(out/f'{n}.png').write_bytes(base64.b64decode(d.split(',')[1]))
    print('ok',errs);b.close()
