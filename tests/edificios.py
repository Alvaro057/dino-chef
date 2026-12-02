from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
def save(lv,up8,tl,reb,lab):
    up=[0]*18;up[8]=up8
    return {'c':5e4,'dn':[],'dex':{},'up':up,'tv':2,'t':0,'id':9,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':lv,'xp':0,'stt':{'h':40,'lab':lab},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['cn','c2','c3','c4','c5','c6'],'ex':{'lv':tl,'n':0,'go':None},'reb':reb}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for tag,st in [('a',save(3,0,1,0,0)),('b',save(8,0,4,0,2)),('c',save(14,3,7,0,12)),('d',save(22,5,10,2,30))]:
        pg=b.new_page(viewport={'width':844,'height':390});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)");pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/ft/bld_{tag}.png')
        if tag=='b':
            pg.mouse.click(844*.09,390*.47);pg.wait_for_timeout(300);print('lab abre',pg.inner_text('#pt') if pg.is_visible('#ov') else 'no')
        print(tag,errs);pg.close()
    b.close()
