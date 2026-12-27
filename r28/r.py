import json,os
from playwright.sync_api import sync_playwright
N=json.load(open("names.json")); os.makedirs("o",exist_ok=True)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={"width":1080,"height":1440}); g.goto("file://"+os.path.abspath("ig.html")); g.evaluate("document.fonts.ready"); g.wait_for_timeout(1500)
    print(g.evaluate("""()=>[...document.querySelectorAll('.r,.w')].map(x=>{const w=x.matches('.w'),b=x.querySelector(w?'.in':'.b'),q=x.querySelector(w?'.q':'.g');let z=w?39:29;q.style.fontSize=z+'px';while(b.scrollHeight>b.clientHeight&&z>21){z-=.5;q.style.fontSize=z+'px'}return x.querySelector('h2').textContent.slice(0,18)+' '+z+' '+(b.scrollHeight-b.clientHeight)})"""))
    print(g.evaluate("""()=>[...document.querySelectorAll('.hk h1,.hk p,.v b,.v i,.tg2')].filter(x=>{const r=x.getBoundingClientRect();return r.left<12||r.right>1068||x.scrollWidth>x.clientWidth+2||(x.matches('.bt b,.bt i,.st b,.hk h1')&&r.height>100)}).map(x=>x.textContent)"""))
    for n,el in zip(N,g.query_selector_all(".s")): el.screenshot(path=f"o/{n}.jpg",type="jpeg",quality=93)
