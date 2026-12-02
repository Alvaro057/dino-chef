from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
st={'c':5e7,'dn':[],'dex':{},'up':[0,0,0,0,5]+[0]*13,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':15,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3','cn','c4'],'ex':{'lv':3,'n':6,'go':None}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for tag,init in [('dia','window.NP_HOUR=12;window.NP_RAIN=1;'),('noche','window.NP_HOUR=23;window.NP_RAIN=0;')]:
        pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_SIM=1;'+init+'localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)");pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/ft/cd_{tag}0.png')
        pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(400)
        pg.evaluate("(()=>{const e=[...document.querySelectorAll('.ec .nm')].find(n=>/Lunar|Tormenta/.test(n.textContent));e&&e.scrollIntoView()})()");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ft/cd_{tag}1.png')
        li=pg.evaluate("window.__np.PACKS.findIndex(p=>p.night)");print(tag,'lunar ok?',pg.evaluate(f"window.__np.S.inc.length"),end=' ')
        pg.evaluate("window.__np.S.inc=[]")
        if tag=='dia':
            pg.evaluate("document.querySelector('[data-act=closeov]').click()");pg.wait_for_timeout(200)
            pg.evaluate("window.__r=Math.random;Math.random=()=>0.01;window.__np.exSend(2);Math.random=window.__r;window.__np.S.ex.go.done=Date.now()-1")
            pg.click('#exb',force=True);pg.wait_for_timeout(400);pg.click('[data-act=exclaim]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/cd_tina.png')
            S=pg.evaluate('window.__np.S');print('incubadora',[pg.evaluate(f'window.__np.PACKS[{e["p"]}].n') for e in S['inc']],S.get('gq'))
        print(tag,'errs',errs);pg.close()
    b.close()
