from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
st={'c':5e4,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':9,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':4,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'Alvaro'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vw,vh,tag in [(844,390,'h'),(700,320,'s')]:
        pg=b.new_page(viewport={'width':vw,'height':vh},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
        print('pipo',pg.evaluate('window.__np.S.dn.map(d=>d.nm)'))
        pg.evaluate('window.__np.addXP(400)');pg.wait_for_timeout(4500);pg.screenshot(path=f'/tmp/ft/chap_{tag}.png')
        print(tag,'chq',pg.evaluate('window.__np.S.chq'),'errs',errs);pg.close()
    b.close()
