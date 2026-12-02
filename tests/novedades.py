"""Novedades mensuales: parque y pase de cada mes, adornos y especies de temporada."""
from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
MES={'navidad':'2026-12-15T12:00:00','aurora':'2027-01-15T12:00:00','amor':'2027-02-14T12:00:00','flor':'2027-03-15T12:00:00','pascua':'2027-04-15T12:00:00'}
DEC={'navidad':['arbol','muneco','trineo'],'aurora':['iglu','hielo','farolaurora'],'amor':['arcocor','bancoamor','fuentecor'],'flor':['tulipanes','colmena','cerezo'],'pascua':['cesta','zanahorias','huevogig']}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for k,dt in MES.items():
        pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)+str(e.stack)[:400]))
        st={'c':3e4,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':10,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'Alvaro','pipoG':1,'zn':[0,1],
            'deco':{'0':[{'id':i+1,'t':d,'x':.25+i*.22,'d':.55,'pr':0} for i,d in enumerate(DEC[k])]}}
        pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;window.NP_DATE="'+dt+'";if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1000)
        if errs:print(k,errs);break
        # dinos de temporada en el parque
        pg.evaluate(f"(()=>{{const N=window.__np,S=N.S;N.SP.forEach((q,i)=>{{if(q.ss==='{k}'){{S.dn.push({{id:S.id++,sp:i,v:0,g:1,x:.15+S.dn.length*.2,d:.75,pe:0,q:1}});S.dex[i+'-0']=1}}}});localStorage.setItem('dinovalle-v1',JSON.stringify(S))}})()");pg.reload();pg.wait_for_timeout(800)
        pg.wait_for_timeout(2500);print(k,'capitulo',pg.evaluate("document.querySelector('#chap').hidden?'':document.querySelector('#chap b').textContent"))
        pg.screenshot(path=f'/tmp/ft/nov_{k}_cap.png')
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('[data-act=chapok]').forEach(b=>b.click())");pg.wait_for_timeout(1500)
        pg.screenshot(path=f'/tmp/ft/nov_{k}_park.png')
        pg.click('.tr .lvb',force=True);pg.wait_for_timeout(200);pg.click('.stabs [data-t=mis]',force=True);pg.wait_for_timeout(300);pg.click('.stabs [data-t=pase]',force=True);pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#panel').scrollTop=400");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ft/nov_{k}_pase.png')
        print(k,'retos',pg.evaluate("[...document.querySelectorAll('.oc b')].map(e=>e.textContent)"),'errs',errs);pg.close()
    b.close()
