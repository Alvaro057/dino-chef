from playwright.sync_api import sync_playwright
import json,datetime
d=datetime.date.today();t=d.isoformat()
st={'c':5e5,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':10,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'Alvaro','pipoG':1,'chs':['cn','c2','c3'],'ps':{'id':f'{d.year}-{d.month}','p':780,'got':[]},'up':[5,0,0,0,5]+[0]*13}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
    print('punto',pg.is_visible('#misd'))
    pg.click('.tr .lvb',force=True);pg.wait_for_timeout(200);pg.click('.stabs [data-t=mis]',force=True);pg.wait_for_timeout(300);pg.click('.stabs [data-t=pase]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/ps1.png')
    pg.click('[data-act=psall]',force=True);pg.wait_for_timeout(600);pg.screenshot(path='/tmp/ft/ps2.png')
    S=pg.evaluate('window.__np.S');print('got',S['ps']['got'],'deco',[o['t'] for o in S['deco']['0']],'inc',len(S['inc']),'gq',S.get('gq'),'adn',S.get('adn'))
    pg.click('[data-act=closeov]',force=True);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ft/ps3.png')
    print('errs',errs);b.close()
