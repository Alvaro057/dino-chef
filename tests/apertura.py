from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    leg=pg.evaluate('window.__np.SP.findIndex(q=>q.r===4&&!q.ss)');com=pg.evaluate('window.__np.SP.findIndex(q=>q.r===0&&!q.ss)');pg.close()
    st={'c':5e4,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':9,'hatch':None,'inc':[{'id':1,'p':3,'sp':leg,'v':0,'q':4,'st':0,'done':1},{'id':2,'p':3,'sp':com,'v':1,'q':2,'st':0,'done':1}],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':9,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3']}
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('#inc [data-act=eggall]').click()");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/o1.png')
    for k in range(3):pg.click('[data-act=open]',force=True);pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/ft/o2.png')
    for k in range(2):pg.click('[data-act=open]',force=True);pg.wait_for_timeout(250)
    pg.wait_for_timeout(2200);pg.screenshot(path='/tmp/ft/o3.png')
    pg.click('[data-act=opnext]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=open]',force=True);pg.wait_for_timeout(2200);pg.screenshot(path='/tmp/ft/o4.png')
    pg.click('[data-act=opnext]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/o5.png')
    pg.click('[data-act=keep]',force=True);pg.wait_for_timeout(300);print('dinos',len(pg.evaluate('window.__np.S.dn')),'errs',errs);b.close()
