"""Recintos por bioma: cada uno con su paisaje y solo sus dinos; tienda por recinto e inventario."""
from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
st={'c':5e6,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':9,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4','c5'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':30,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'Alvaro','pipoG':1,'zn':[0,1,2,3,4,5],'obj':list(range(40))}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vw,vh,tag in [(844,390,'h')]:
        pg=b.new_page(viewport={'width':vw,'height':vh},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(800)
        pg.evaluate("(()=>{const N=window.__np,S=N.S;for(let z=0;z<6;z++){const L=N.SP.map((q,i)=>i).filter(i=>N.SP[i].zo===z&&!N.SP[i].ss);for(let k=0;k<5;k++){const i=L[(k*7)%L.length];S.dn.push(N.prep({id:S.id++,sp:i,v:k===4?3:0,g:k<3?1:.4,x:.15+k*.17,d:Math.random(),pe:0}));S.dex[i+'-0']=1}}localStorage.setItem('dinovalle-v1',JSON.stringify(S))})()");pg.reload();pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
        for z in range(6):
            pg.click(f'#bios [data-z="{z}"]',force=True);pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ft/rc_{tag}{z}.png')
        print('nombre',pg.inner_text('#cp'))
        pg.click('.dock [data-t=manada]',force=True);pg.wait_for_timeout(400);print('repetidos',pg.inner_text('[data-act=selldup]'));pg.screenshot(path=f'/tmp/ft/rc_{tag}_manada.png')
        pg.click('[data-act=herdz][data-z="3"]',force=True);pg.wait_for_timeout(300);print('pantano fichas',pg.evaluate("document.querySelectorAll('.hc').length"))
        pg.click('[data-act=closeov]',force=True);pg.wait_for_timeout(300);pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(400);pg.click('[data-act=shopz][data-z="4"]',force=True);pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ft/rc_{tag}_tienda.png')
        print('huevos acantilado',pg.evaluate("[...document.querySelectorAll('.bchips+.bhead+.eggs .ec .nm')].map(e=>e.textContent)"))
        print(tag,'errs',errs);pg.close()
    # partida nueva sin recintos: compra del bosque
    pg=b.new_page(viewport={'width':844,'height':390});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    s2=dict(st);s2['zn']=[0];s2['lv']=4;s2['c']=5000
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(s2))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200);pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
    pg.screenshot(path='/tmp/ft/rc_nuevo1.png');pg.click('#bios [data-act=tab]',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/rc_nuevo2.png')
    pg.click('[data-act=unlock][data-z="1"]',force=True);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ft/rc_nuevo3.png')
    S=pg.evaluate('window.__np.S');print('zn',S['zn'],'z',S['z'],'c',S['c'],'errs',errs)
    b.close()
