"""Lo de Chillquarium: brillantes, frenesí de comida, modo contemplar, nombre de recinto y resumen al volver."""
from playwright.sync_api import sync_playwright
import json,datetime,time
t=datetime.date.today().isoformat()
st={'c':5e5,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':int(time.time()*1000)-3*3600*1000,'id':9,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4','c5'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','stt':{'h':40},'pn':'Alvaro','pipoG':1,'zn':[0,1],'obj':list(range(40)),'own':['deco']}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    L0=pg.evaluate("window.__np.SP.map((q,i)=>i).filter(i=>window.__np.SP[i].zo===0&&!window.__np.SP[i].ss).slice(0,4)");L1=pg.evaluate("window.__np.SP.map((q,i)=>i).filter(i=>window.__np.SP[i].zo===1&&!window.__np.SP[i].ss).slice(0,3)");pg.close()
    st['dn']=[{'id':10+k,'sp':s,'v':0,'sh':1 if k==0 else 0,'g':.5 if k<2 else 1,'x':.2+k*.18,'d':.5,'pe':0,'q':2} for k,s in enumerate(L0)]+[{'id':30+k,'sp':s,'v':0,'g':1,'x':.3+k*.2,'d':.5,'pe':0,'q':2} for k,s in enumerate(L1)]
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ft/ch_vuelta.png')
    print('resumen',pg.evaluate("document.querySelector('#wb').hidden?'':document.querySelector('.wbb')?.innerText"))
    pg.evaluate("document.querySelectorAll('[data-act=wbclose],[data-act=nekook]').forEach(b=>b.click())");pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('#dly').hidden=true")
    g0=pg.evaluate("window.__np.S.dn[0].g");pg.click('#fzb',force=True);pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/ft/ch_frenesi.png')
    print('frenesi',pg.evaluate("[window.__np.S.fzEnd>Date.now(),window.__np.S.dn[0].g]"),'antes',g0)
    pg.click('[data-t=menu]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=zen]',force=True);pg.wait_for_timeout(900);pg.screenshot(path='/tmp/ft/ch_zen.png');print('zen',pg.evaluate("document.body.classList.contains('zen')"))
    pg.mouse.click(400,250);pg.wait_for_timeout(300);print('fuera zen',pg.evaluate("!document.body.classList.contains('zen')"))
    pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=shopt][data-s=bio]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=bren][data-z="0"]',force=True);pg.wait_for_timeout(200)
    pg.fill('#bni','Valle de Álvaro');pg.click('[data-act=brensave]',force=True);pg.wait_for_timeout(300);print('nombre',pg.inner_text('#cp'))
    pg.click('[data-act=closeov]',force=True);pg.click('.dock [data-t=manada]',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/ch_manada.png')
    print('errs',errs);b.close()
