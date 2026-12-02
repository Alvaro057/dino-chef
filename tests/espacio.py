"""Recinto lleno al abrir huevos: guardar en la incubadora y salir; vender para comprar con confirmación; avisos en Tareas."""
from playwright.sync_api import sync_playwright
import json,datetime,time
t=datetime.date.today().isoformat()
st={'c':100,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4','c5'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','stt':{'h':40},'pn':'Alvaro','pipoG':1,'zn':[0],'obj':[]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    L=pg.evaluate("window.__np.SP.map((q,i)=>i).filter(i=>window.__np.SP[i].zo===0&&!window.__np.SP[i].ss)");pg.close()
    now=int(time.time()*1000)
    st['dn']=[{'id':k+1,'sp':L[k%len(L)],'v':0,'g':1,'x':(.1+k*.13)%1,'d':.5,'pe':0,'q':1} for k in range(20)]
    st['inc']=[{'id':50+k,'p':0,'sp':L[10+k],'v':0,'st':now-1000,'done':now-500} for k in range(2)]
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200);pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
    pg.evaluate("document.querySelector('#inc .all,[data-act=openall],#inc [data-act=open]')?.click()");pg.wait_for_timeout(500)
    for k in range(60):
        if pg.is_visible('[data-act=keep]'):break
        for sel in ['[data-act=opnext]','[data-act=open]']:
            if pg.is_visible(sel):pg.evaluate(f"document.querySelector('{sel}')?.click()");pg.wait_for_timeout(150);break
        else: pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/ft/es_lleno.png');print('aviso',pg.inner_text('.hatch .warn') if pg.is_visible('.hatch .warn') else '')
    pg.click('[data-act=hleave]',force=True);pg.wait_for_timeout(400);S=pg.evaluate('window.__np.S');print('incubadora',len(S['inc']),'dinos',len(S['dn']),'hatch',S['hatch'])
    pg.evaluate("window.__np.S.c=11500");pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('.ec [data-act=sbask]')?.click()");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/es_vender.png');print('confirm',pg.is_visible('.sbl'))
    pg.evaluate("document.querySelector('[data-act=brenx]').click()");pg.evaluate("document.querySelector('[data-act=closeov]').click()");pg.wait_for_timeout(200)
    pg.click('.tr .lvb',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/es_tareas.png');print('tab',pg.evaluate("document.querySelector('.stabs .g')?.textContent"))
    print('errs',errs);b.close()
