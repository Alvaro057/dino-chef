from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1');pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(300)
    rap=pg.evaluate("window.__np.SP.findIndex(q=>q.a==='raptor'&&q.r>=1&&!q.ss)");pg.close()
    st={'c':5e5,'dn':[{'id':5,'sp':rap,'v':3,'g':1,'x':.4,'d':.5,'pe':0,'q':4,'nm':'Rayo'}],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':99,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':8,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3','cn']}
    for vw,vh,tag in [(844,390,'h'),(390,844,'v')]:
        pg=b.new_page(viewport={'width':vw,'height':vh},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_SIM=1;window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)")
        pg.evaluate("window.__np.runOpen(5)");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ft/run_{tag}0.png')
        # bot: salta cuando hay obstáculo cerca
        pg.evaluate("""setInterval(()=>{const R=window.__np.RUN;if(!R||R.over)return;if(!R.on){window.__np.runJump(true);setTimeout(()=>window.__np.runJump(false),50);return}const dx=R.lw*.2;if(R.obs.some(o=>o.x>dx&&o.x-dx<34)&&R.y>=0){window.__np.runJump(true);setTimeout(()=>window.__np.runJump(false),320)}},30)""")
        pg.wait_for_timeout(15000);pg.screenshot(path=f'/tmp/ft/run_{tag}1.png')
        R=pg.evaluate("({d:Math.floor(window.__np.RUN.dist),c:window.__np.RUN.coins,l:window.__np.RUN.lives,over:window.__np.RUN.over})");print(tag,R)
        pg.evaluate("window.__np.RUN.lives=1;window.__np.RUN.inv=0;window.__np.RUN.obs.push({x:window.__np.RUN.lw*.2,tp:'big',w:13,h:19})");pg.wait_for_timeout(800);pg.screenshot(path=f'/tmp/ft/run_{tag}2.png')
        print(tag,'mg',pg.evaluate('window.__np.S.mg'),'record',pg.evaluate('window.__np.S.mgb'),'errs',errs);pg.close()
    b.close()
