import sys,json
from playwright.sync_api import sync_playwright
js=open('tests/sim/sim.js').read()
every=float(sys.argv[1]) if len(sys.argv)>1 else 5; days=float(sys.argv[2]) if len(sys.argv)>2 else 14
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page();pg.add_init_script('window.NP_SIM=1;localStorage.clear()')
    pg.goto('file:///home/claude/dino-chef/index.html');pg.wait_for_timeout(500)
    r=pg.evaluate(js,{'every':every,'days':days})
    print(json.dumps(r,indent=0)[:4000])
    b.close()
