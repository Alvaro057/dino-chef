from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    dn=[{'id':i+1,'sp':[2,5,8,3,1][i],'v':0,'g':1,'x':.2+.15*i,'d':.5,'pe':0,'q':2} for i in range(5)]
    st={'c':600,'dn':dn,'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':3,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3','cn']}
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)")
    pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/sb1.png')
    b0=pg.evaluate("document.querySelectorAll('[data-act=sellbuy]').length");print('botones vender y comprar',b0)
    pg.click('.goal [data-act=sellbuy]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/sb2.png')
    S=pg.evaluate('window.__np.S');print('dinos',len(S['dn']),'c',S['c'],'inc',len(S['inc']),'errs',errs);b.close()
