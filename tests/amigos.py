from playwright.sync_api import sync_playwright
import json,datetime,random
random.seed(5)
t=datetime.date.today().isoformat()
dn=[{'id':i+1,'sp':random.randrange(51),'v':0,'g':1,'mu':1,'x':random.random(),'d':random.random(),'pe':0,'nm':'','fav':0} for i in range(8)]
base={'c':5e4,'dn':dn,'dex':{f'{i}-0':1 for i in range(0,20)},'up':[2,2,2,1,1,0,0,0,0,0],'t':0,'id':999,'hatch':None,'inc':[],'tut':99,'bv':2,'daily':{'last':t,'streak':1},'pid':'3f2a1b4c-1111-4222-8333-444455556666','lv':5,'xp':0,'stt':{'h':40,'pet':4,'sold':3},'zn':[0],'obj':[0,1,2],'earn':1e5,'name':'Alvaro','chs':['cn','c2','c3']}
STUB='''window.__rpc=[];let claims=0;const snap={dn:[{id:1,sp:3,v:3,g:1,x:.3,d:.5},{id:2,sp:7,v:0,g:.4,x:.6,d:.2,nm:"Pepe"},{id:3,sp:999,v:0,g:1,x:.5,d:.5}],deco:{0:[{id:1,t:"palmera",x:.3,d:.4},{id:2,t:"nope",x:.1,d:.1}]},inst:{0:{}},z:1};
Object.defineProperty(window,"supabase",{value:{createClient:()=>({auth:{onAuthStateChange(){},getSession:async()=>({data:{session:null}})},from:()=>({select:()=>({}),upsert:async()=>({})}),
rpc:async(fn,a)=>{window.__rpc.push(fn);if(fn==="dv_publish_park")return{data:"abcdef0123",error:null};
if(fn==="dv_claim_gifts")return{data:claims++?[]:[{name:"Beto",code:"1234567890",kind:"visita"},{name:"Ana",code:"0987654321",kind:"invita"}],error:null};
if(fn==="dv_ref_done")return{data:true,error:null};if(fn==="dv_get_park")return{data:a.p_code==="aaaaaaaaaa"?{name:"Ana",lv:7,snap}:null,error:null};
if(fn==="dv_visit")return{data:true,error:null};return{data:null,error:null}}})},writable:false});'''
def mk(b,st=None,extra=''):
    pg=b.new_page(viewport={'width':844,'height':390},is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script(STUB+extra+('localStorage.setItem("dinovalle-v1",'+json.dumps(json.dumps(st))+');' if st else ''))
    return pg,errs
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # 1) parque propio: regalos, Tina, panel de amigos
    st=dict(base);st['ref']='aaaaaaaaaa';st['refn']='Ana'
    pg,errs=mk(b,st,'window.NP_SIM=1;')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(4500)
    S=pg.evaluate('window.__np.S');print('rpc',pg.evaluate('window.__rpc'));print('inc',len(S['inc']),'gq',S.get('gq'),'fv',S.get('fv'),'fi',S.get('fi'),'refd',S.get('refd'),'fr',S.get('fr'),'code',S.get('code'))
    pg.screenshot(path='/tmp/ft/1_valle.png')
    pg.evaluate("document.querySelector('[data-act=nekook]')&&document.querySelectorAll('[data-act=nekook]').forEach(b=>b.click())")
    for k in range(6):
        if pg.is_visible('[data-act=nekook]'): pg.click('[data-act=nekook]',force=True);pg.wait_for_timeout(150)
    pg.evaluate("document.querySelectorAll('[data-act=chapok]').forEach(b=>b.click())");pg.wait_for_timeout(300)
    pg.click('#exb',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/2_tina.png')
    pg.click('[data-act=exgo][data-i="1"]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/3_tina_fuera.png')
    pg.evaluate('window.__np.S.ex.go.done=Date.now()-1');pg.wait_for_timeout(600);pg.screenshot(path='/tmp/ft/4_tina_vuelta.png')
    pg.click('[data-act=exclaim]',force=True);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ft/5_botin.png')
    S=pg.evaluate('window.__np.S');print('ex',S['ex'],'inc',len(S['inc']),'gq',S.get('gq'))
    pg.click('[data-act=closeov]',force=True);pg.wait_for_timeout(200)
    pg.click('[data-t=menu]',force=True);pg.wait_for_timeout(200);pg.click('[data-act=tab][data-t=amigos]',force=True);pg.wait_for_timeout(300)
    pg.click('[data-act=copypark]',force=True);pg.wait_for_timeout(600);pg.screenshot(path='/tmp/ft/6_amigos.png')
    print('errs1',errs);pg.close()
    # 2) visita con partida propia
    pg,errs=mk(b,base)
    pg.goto('file:///home/claude/dino-chef/index.html?parque=aaaaaaaaaa');pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/ft/7_visita.png')
    pg.click('[data-act=vgift]',force=True);pg.wait_for_timeout(600);pg.screenshot(path='/tmp/ft/8_regalo.png')
    print('pend',pg.evaluate("localStorage.getItem('np-pend')"),'save intact',json.loads(pg.evaluate("localStorage.getItem('dinovalle-v1')"))['c'])
    pg.click('[data-act=vhome]',force=True);pg.wait_for_timeout(4500)
    print('after home pend',pg.evaluate("localStorage.getItem('np-pend')"))
    print('errs2',errs);pg.close()
    # 3) visita sin partida -> crear parque con invitación
    pg,errs=mk(b,None,'window.NP_SIM=1;')
    pg.goto('file:///home/claude/dino-chef/index.html?parque=aaaaaaaaaa');pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/ft/9_visita_nuevo.png')
    pg.click('[data-act=vstart]',force=True);pg.wait_for_timeout(2000)
    S=pg.evaluate('window.__np.S');print('nuevo ref',S.get('ref'),S.get('refn'),'tut',S.get('tut'))
    # 4) parque inexistente
    pg.goto('file:///home/claude/dino-chef/index.html?parque=bbbbbbbbbb');pg.wait_for_timeout(2000);pg.screenshot(path='/tmp/ft/10_none.png')
    print('errs3',errs);pg.close()
    b.close()
