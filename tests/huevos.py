from playwright.sync_api import sync_playwright
import json,datetime
d=datetime.date.today();t=d.isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    SP=pg.evaluate('window.__np.SP.map(q=>[q.n,q.a,q.ss||"",q.zo])');pg.close()
    th=[i for i,q in enumerate(SP) if q[1]=='theropod' and not q[2] and q[3]<=1][:4]
    dex={f'{i}-0':1 for i in th+list(range(0,12))}
    st={'c':5e6,'dn':[],'dex':dex,'up':[0,0,0,0,5]+[0]*13,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':10,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3','cn'],'ps':{'id':f'{d.year}-{d.month}','p':900,'got':[]}}
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)")
    pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/eg1.png')
    pg.evaluate("document.querySelector('#panel').scrollTop=99999");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/eg2.png')
    N=pg.evaluate('window.__np');
    # explorador: especie nueva garantizada
    ei=pg.evaluate("window.__np.PACKS.findIndex(p=>p.exp)");print('btn',pg.evaluate(f"(()=>{{const b=document.querySelector('[data-act=buy][data-i=\"{ei}\"]');return b?[b.disabled,b.dataset.cost]:null}})()"),'c',pg.evaluate('window.__np.S.c'));pg.evaluate(f"document.querySelector('[data-act=buy][data-i=\"{ei}\"]').click()");pg.wait_for_timeout(300)
    S=pg.evaluate('window.__np.S');e=S['inc'][0];print('explorador 1º',SP[e['sp']][0],'nueva:',not any(k.startswith(f"{e['sp']}-") for k in dex))
    fi=pg.evaluate("window.__np.PACKS.findIndex(p=>p.fam==='theropod')");print('fam idx',fi)
    pg.wait_for_timeout(2500);pg.evaluate("window.__np.S.inc=[]");pg.evaluate("document.querySelector('.dock [data-t=huevos]').click()");pg.wait_for_timeout(300);pg.evaluate("document.querySelector('#panel').scrollTop=99999");pg.wait_for_timeout(200)
    pg.click(f'[data-act=buy][data-i="{fi}"]',force=True);pg.wait_for_timeout(300);S=pg.evaluate('window.__np.S');print('familia',[SP[e['sp']][1] for e in S['inc']])
    pg.wait_for_timeout(2500);pg.click('#ssb',force=True);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ft/eg3.png');pg.evaluate("document.querySelector('#panel').scrollTop=99999");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/eg4.png')
    print('errs',errs);b.close()
