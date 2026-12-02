from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
st={'c':5e7,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':9,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':9,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'zn':[0,1,2],'chs':['cn','c2','c3','c4']}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vw,vh,tag in [(844,390,'h'),(390,844,'v')]:
        pg=b.new_page(viewport={'width':vw,'height':vh},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
        pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(400)
        i=pg.evaluate("[...document.querySelectorAll('.ec.gold [data-act=buy]')].map(b=>b.dataset.i)[0]")
        pg.click(f'[data-act=buy][data-i="{i}"]',force=True)
        for ms,n in [(250,1),(700,2),(1100,3),(1500,4),(2000,5)]:
            pg.wait_for_timeout(ms if n==1 else ms-[0,250,700,1100,1500][n-1]);pg.screenshot(path=f'/tmp/ft/bfx_{tag}{n}.png')
        pg.wait_for_timeout(1200);print(tag,'oculto',pg.evaluate("document.querySelector('#bfx').hidden"),'errs',errs);pg.close()
    b.close()
