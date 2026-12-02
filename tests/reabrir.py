from playwright.sync_api import sync_playwright
import json,datetime,random
random.seed(2);t=datetime.date.today().isoformat()
dn=[{'id':i+1,'sp':random.randrange(60),'v':0,'g':1,'x':random.random(),'d':random.random(),'pe':0,'q':2,'fav':1 if i in (0,3) else 0,'nm':'Rexi' if i==0 else ''} for i in range(12)]
st={'c':9e6,'dn':dn,'dex':{f'{i}-0':1 for i in range(45)},'up':[5,4,2,3,3,2,3,2,1,1,0,0,0,0,0,0,0,0],'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':16,'xp':0,'stt':{'h':300},'nov1':1,'nov2':1,'adn':120,'zn':[0,1,2],'regc':[0]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());for(let k=0;k<3;k++)document.querySelectorAll('[data-act=chapok]').forEach(b=>b.click())")
    pg.click('.tr .lvb',force=True);pg.wait_for_timeout(300);pg.click('.stabs [data-t=reab]',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/re1.png')
    pg.click('[data-act=reabask]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/re2.png')
    pg.click('[data-act=reabgo]',force=True);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ft/re3.png')
    S=pg.evaluate('window.__np.S');print('lv',S['lv'],'rep',S.get('rep'),'reb',S.get('reb'),'c',S['c'],'dn',[(d['id'],d.get('nm')) for d in S['dn']],'up',sum(S['up']),'pts',pg.evaluate('window.__np.ptsFree()'),'dex',len(S['dex']),'adn',S.get('adn'))
    pg.evaluate("document.querySelector('#mom').hidden=true;window.__np.S.c=5e4");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());for(let k=0;k<3;k++)document.querySelectorAll('[data-act=chapok]').forEach(b=>b.click())")
    pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(400);pg.evaluate("document.querySelector('#panel').scrollTop=400");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/ft/re4.png')
    pg.click('.ec.anc [data-act=buy]',force=True);pg.wait_for_timeout(300);S=pg.evaluate('window.__np.S');print('huevos',[pg.evaluate(f'window.__np.SP[{e["sp"]}].n') for e in S['inc']])
    pg.reload();pg.wait_for_timeout(1000);S=pg.evaluate('window.__np.S');print('tras recargar lv',S['lv'],'rep',S.get('rep'))
    print('errs',errs);b.close()
