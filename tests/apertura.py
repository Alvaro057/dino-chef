from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    leg=pg.evaluate('window.__np.SP.findIndex(q=>q.r===4&&!q.ss)');com=pg.evaluate('window.__np.SP.findIndex(q=>q.r===0&&!q.ss)');pg.close()
    st={'c':5e4,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':9,'hatch':None,'inc':[{'id':1,'p':3,'sp':leg,'v':0,'st':0,'done':1},{'id':2,'p':3,'sp':com,'v':1,'st':0,'done':1},{'id':3,'p':3,'sp':com,'v':0,'st':0,'done':1}],'tut':99,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':9,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1}
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('#inc [data-act=eggall],#inc [data-act=egg]').click()");pg.wait_for_timeout(600)
    for k in range(4):
        pg.click('[data-act=open][data-i="0"]',force=True);pg.wait_for_timeout(120)
    pg.screenshot(path='/tmp/ft/op1.png')
    pg.click('[data-act=open][data-i="0"]',force=True);pg.wait_for_timeout(450);pg.screenshot(path='/tmp/ft/op2.png')
    pg.wait_for_timeout(1700);pg.screenshot(path='/tmp/ft/op3.png')
    print('errs',errs);b.close()
