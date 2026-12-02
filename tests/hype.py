"""Barra del próximo huevo, primer huevo de cada tipo y huevos bloqueados con siluetas."""
from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
dn=[{'id':i+1,'sp':i,'v':0,'g':1,'x':.2+i*.15,'d':.6,'pe':0,'q':2} for i in range(4)]
st={'c':900,'dn':dn,'dex':{f'{i}-0':1 for i in range(6)},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':4,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'Alvaro','pipoG':1,'zn':[0],'fe':[0],'obj':list(range(40))}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vw,vh,tag in [(844,390,'h'),(390,844,'v')]:
        pg=b.new_page(viewport={'width':vw,'height':vh},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())");pg.wait_for_timeout(1200)
        print(tag,'hud',pg.inner_text('#objb'),pg.evaluate("document.querySelector('#objb').className+' '+document.querySelector('#objb').dataset.t"))
        pg.screenshot(path=f'/tmp/ft/hy_{tag}1.png')
        pg.click('#objb',force=True);pg.wait_for_timeout(500);pg.evaluate("document.querySelector('#panel').scrollTop=0");pg.wait_for_timeout(300);pg.screenshot(path=f"/tmp/ft/hy_{tag}2.png");pg.evaluate("(document.querySelector('.ec.lock')||document.body).scrollIntoView()");pg.wait_for_timeout(200);pg.screenshot(path=f"/tmp/ft/hy_{tag}4.png")
        print(tag,'bloqueados',pg.evaluate("[...document.querySelectorAll('.ec.lock')].map(e=>e.innerText.replace(/\\n/g,' '))"))
        pg.evaluate("window.__np.S.c=50000");pg.wait_for_timeout(1200)
        i=pg.evaluate("[...document.querySelectorAll('.ec [data-act=buy]')].map(b=>+b.dataset.i).filter(i=>i>0&&!window.__np.S.fe.includes(i))[0]")
        pg.evaluate(f"document.querySelector('[data-act=buy][data-i=\"{i}\"]').click()");pg.wait_for_timeout(1300);pg.screenshot(path=f'/tmp/ft/hy_{tag}3.png')
        S=pg.evaluate('window.__np.S');print(tag,'primer',i,'fe',S['fe'],'listos',sum(1 for e in S['inc'] if e['done']<=e['st']+5),'errs',errs);pg.close()
    b.close()
