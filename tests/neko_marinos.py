from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    mar=pg.evaluate("window.__np.SP.map((q,i)=>q.a==='marine'?i:-1).filter(i=>i>=0)");sau=pg.evaluate("window.__np.SP.findIndex(q=>q.a==='sauropod'&&!q.ss)");pg.close()
    dn=[{'id':10+k,'sp':s,'v':0,'g':1,'x':.65+k*.05,'d':.5,'pe':0,'q':2} for k,s in enumerate(mar)]+[{'id':40,'sp':sau,'v':0,'g':1,'x':.3,'d':.6,'pe':0,'q':2}]
    st={'c':5e5,'dn':dn,'dex':{f'{i}-0':1 for i in mar[:3]},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':8,'zn':[0,1,2,3,4,5],'z':5,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3','cn']}
    pg=b.new_page(viewport={'width':1100,'height':520});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)")
    pg.wait_for_timeout(22000);pg.screenshot(path='/tmp/ft/nm1.png')
    pg.click('.hud [data-t=dex]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=dexz][data-z="5"]',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/nm2.png')
    print('errs',errs);b.close()
