from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    SP=pg.evaluate('window.__np.SP.map(q=>[q.n,q.a,q.ss||""])');pg.close()
    fl=[i for i,q in enumerate(SP) if q[1]=='flyer' and not q[2]][:2];sa=[i for i,q in enumerate(SP) if q[1]=='sauropod' and not q[2]][:1];an=[i for i,q in enumerate(SP) if q[1]=='ankylo' and not q[2]][:1]
    dn=[{'id':1,'sp':sa[0],'v':0,'g':1,'x':.3,'d':.5,'pe':2,'q':2},{'id':2,'sp':sa[0],'v':0,'g':.2,'x':.7,'d':.6,'pe':2,'q':1},{'id':3,'sp':fl[0],'v':0,'g':1,'x':.5,'d':.5,'pe':0,'q':1},{'id':4,'sp':fl[1],'v':0,'g':1,'x':.2,'d':.4,'pe':0,'q':1},{'id':5,'sp':an[0],'v':0,'g':1,'x':.8,'d':.3,'pe':0,'q':3}]
    deco=[{'id':2000,'t':'palmera','x':.25,'d':.3,'pr':1},{'id':2001,'t':'helecho','x':.45,'d':.2,'pr':1},{'id':2002,'t':'fuente','x':.7,'d':.6,'pr':1}]
    st={'c':5e5,'dn':dn,'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':15,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'adn':50,'deco':{'0':deco},'chs':['cn','c2','c3','c4']}
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;if(!sessionStorage.getItem("x")){sessionStorage.setItem("x",1);localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')}')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(20000);pg.screenshot(path='/tmp/ft/eco0.png');S0=pg.evaluate('window.__np.S');print('acciones',[(d['id'],d.get('st'),d.get('dk')) for d in S0['dn']]);pg.evaluate("(()=>{const S=window.__np.S;for(const d of S.dn.filter(d=>d.id===3||d.id===4)){d.pc=d.id===3?2000:2001;d.pk=0;d.pcT=30}})()");pg.wait_for_timeout(3000);pg.screenshot(path='/tmp/ft/eco1.png')
    S=pg.evaluate('window.__np.S');print('estados',[(d['id'],d.get('st'),d.get('pc',0)) for d in S['dn']]);print('misiones',S['dm'])
    pg.click('.tr .lvb',force=True);pg.wait_for_timeout(200);pg.click('.stabs [data-t=mis]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/eco2.png')
    pg.evaluate('window.__np.S.dm.m.forEach(m=>m.v=m.n)');pg.click('[data-act=closeov]',force=True);pg.click('.tr .lvb',force=True);pg.wait_for_timeout(200);pg.click('.stabs [data-t=mis]',force=True);pg.wait_for_timeout(200)
    for i in range(3):pg.click(f'[data-act=dmclaim][data-i="{i}"]',force=True);pg.wait_for_timeout(150)
    pg.click('[data-act=dmchest]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/eco3.png')
    S=pg.evaluate('window.__np.S');print('cofres',S.get('dmS'),'inc',len(S['inc']),'adn',S['adn'])
    pg.evaluate("document.querySelector('#toast').classList.remove('on')");pg.click('[data-act=closeov]',force=True);pg.wait_for_timeout(3000);pg.click('.dock [data-t=huevos]',force=True);pg.wait_for_timeout(200);pg.wait_for_timeout(300);pg.evaluate("document.querySelector('#panel').scrollTop=500");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/eco4.png')
    print('errs',errs);b.close()
