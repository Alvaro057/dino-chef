from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
# índices: buscar un terópodo y un ceratópsido comunes/raros desde la página
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(400)
    SP=pg.evaluate('window.__np.SP.map(q=>[q.n,q.r,q.a,q.ss||""])')
    th=[i for i,q in enumerate(SP) if q[2]=='theropod' and q[1]>=2 and not q[3]][:2]
    ce=[i for i,q in enumerate(SP) if q[2]=='ceratops' and q[1]>=2 and not q[3]][:2]
    dn=[{'id':i+1,'sp':s,'v':0,'g':1,'x':.2+.15*i,'d':.5,'pe':0,'q':1+i%3} for i,s in enumerate(th+ce)]
    st={'c':5e5,'dn':dn,'dex':{f'{i}-0':1 for i in th+ce},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'chs':['cn','c2','c3','c4'],'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':8,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'adn':500,'own':['lab'],'zn':[0,1,2,3]}
    pg.close();pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200)
    pg.click('#labb',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/lab1.png')
    pg.click('[data-act=labslot][data-s=a]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/lab2.png')
    pg.click(f'[data-act=labpick][data-id="1"]',force=True);pg.wait_for_timeout(200)
    pg.click('[data-act=labslot][data-s=b]',force=True);pg.wait_for_timeout(200)
    pg.click(f'[data-act=labpick][data-id="3"]',force=True);pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ft/lab3.png')
    pg.evaluate('window.__r=Math.random;Math.random=()=>0.01');pg.click('[data-act=labgo]',force=True);pg.evaluate('Math.random=window.__r');pg.wait_for_timeout(300)
    S=pg.evaluate('window.__np.S');e=S['inc'][-1];print('huevo',SP[e['sp']],'q',e['q'],'adn',S['adn'],'lc',[d.get('lc',0)>0 for d in S['dn']])
    pg.evaluate('window.__np.S.inc.forEach(e=>e.done=1)');pg.wait_for_timeout(600)
    pg.click('[data-act=closeov]',force=True);pg.wait_for_timeout(200)
    pg.wait_for_timeout(800);pg.evaluate("document.querySelector('#inc [data-act=egg]').click()");pg.wait_for_timeout(800);print('hatch',pg.evaluate('!!window.__np.S.hatch'))
    for k in range(80):
        if pg.is_visible('[data-act=keep]'):pg.click('[data-act=keep]',force=True);pg.wait_for_timeout(500);break
        for sel in ['[data-act=opnext]','[data-act=open]']:
            if pg.is_visible(sel):pg.evaluate(f"document.querySelector('{sel}')?.click()");pg.wait_for_timeout(150);break
        else: pg.wait_for_timeout(200)
    pg.wait_for_timeout(2600);pg.screenshot(path='/tmp/ft/lab4.png')
    S=pg.evaluate('window.__np.S');print('dinos',[(SP[d['sp']][0],d.get('q')) for d in S['dn']])
    # todos los híbridos descubiertos para ver los dibujos
    pg.evaluate("(()=>{const S=window.__np.S;window.__np.SP.forEach((q,i)=>{if(q.ss==='hib')S.dex[i+'-0']=1});document.querySelector('#mom').hidden=true})()")
    pg.click('.hud [data-t=dex]',force=True);pg.wait_for_timeout(300);pg.click('[data-act=dexz][data-z="10"]',force=True);pg.wait_for_timeout(500)
    pg.evaluate("document.querySelector('#panel').scrollTop=120");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/ft/lab5.png')
    pg.evaluate("document.querySelector('#panel').scrollTop=420");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/ft/lab6.png')
    print('errs',errs);b.close()
