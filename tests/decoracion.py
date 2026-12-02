from playwright.sync_api import sync_playwright
import json,datetime
t=datetime.date.today().isoformat()
ids=['piedras','tronco','girasoles','nenufares','heno','setas','pino','charca','mariposas','antorcha','cicas','hamaca','columpio','menhir','pozo','puente','tobogan','arbolgrande','globo','arcoroca','cristales','geiser','cueva','molino','casaarbol','estanque']
def save(sub):
    deco=[{'id':3000+i,'t':d,'x':.08+(i%5)*.21,'d':.05+(i//5)*.4,'pr':1} for i,d in enumerate(sub)]
    return {'c':5e6,'dn':[],'dex':{},'up':[0]*18,'tv':2,'t':0,'id':4000,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':9,'xp':0,'stt':{'h':40},'nov1':1,'nov2':1,'pn':'A','pipoG':1,'chs':['c2','c3'],'deco':{'0':deco}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for k,sub in enumerate([ids[:9],ids[9:18],ids[18:]]):
        pg=b.new_page(viewport={'width':1100,'height':520});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('window.NP_HOUR=12;localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(save(sub)))+')')
        pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click());document.querySelectorAll('.modal').forEach(m=>m.hidden=true)");pg.wait_for_timeout(1200)
        pg.screenshot(path=f'/tmp/ft/deco{k}.png');print(k,errs);pg.close()
    b.close()
