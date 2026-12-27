"""Check the local, network-independent review file on desktop and phone viewports."""
from pathlib import Path
import json,sys,base64
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
result=[]
file=Path(sys.argv[1]) if len(sys.argv)>1 else R/'Review.html'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
 import threading
 class Handler(SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
  def do_GET(self):
   if self.path in ('/Day.mp4','/Night.mp4'):
    src=R/self.path[1:];size=src.stat().st_size;rg=self.headers.get('Range')
    a,b=(rg[6:].split('-') if rg else ('0',''));a=int(a or 0);b=int(b or size-1)
    self.send_response(206 if rg else 200)
    self.send_header('Content-Type','video/mp4')
    self.send_header('Accept-Ranges','bytes')
    self.send_header('Content-Length',str(b-a+1))
    if rg:self.send_header('Content-Range',f'bytes {a}-{b}/{size}')
    self.end_headers()
    with src.open('rb') as f:
     f.seek(a)
     try:self.wfile.write(f.read(b-a+1))
     except ConnectionError:pass
   else:super().do_GET()
  def translate_path(self,path):
   if path=='/':return str(file)
   if path in ('/Day.mp4','/Night.mp4'):return str(R/path[1:])
   return str(R/'nonexistent')
 server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 for w,h in [(1440,900),(393,830)]:
  page=browser.new_page(viewport={'width':w,'height':h})
  errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
  page.set_default_timeout(75000)
  page.goto('http://127.0.0.1:'+str(server.server_port)+'/',wait_until='domcontentloaded',timeout=120000)
  page.locator('#day').wait_for()
  page.wait_for_function('document.querySelectorAll("aside button").length>0')
  print('loaded',w,page.title(),flush=True)
  page.wait_for_function('Array.from(document.querySelectorAll("aside img")).every(im=>im.naturalWidth>0)')
  assert page.evaluate('document.body.scrollWidth')<=w
  found=page.locator('aside button').count()
  pairs=0
  for i in range(found):
   page.locator('aside button').nth(i).evaluate('(b)=>b.click()')
   page.locator('#day').evaluate('i=>i.decode()')
   assert page.locator('#day').bounding_box()['width']>130
   if page.locator('#toggles').is_visible():
    pairs+=1
    page.locator('#toggles button').nth(1).click()
    page.locator('#after').evaluate('i=>i.decode()')
    page.locator('#slide').evaluate("s=>{s.value=63;s.dispatchEvent(new Event('input'))}")
    assert '63%' in page.locator('#after').evaluate('i=>i.style.clipPath')
    page.locator('#toggles button').nth(2).click();page.locator('#day').evaluate('i=>i.decode()')
    page.locator('#toggles button').first.click()
  page.locator('#walkTab').click()
  page.wait_for_function('document.querySelector("#dayRoll").readyState>=1&&document.querySelector("#nightRoll").readyState>=1')
  assert page.evaluate('document.body.scrollWidth')<=w
  assert page.locator('.jump button').count()==11
  assert page.locator('#map').bounding_box()['width']>=200
  page.locator('.jump button').nth(3).click()
  page.wait_for_function('!document.getElementById("dayRoll").seeking')
  page.locator('#moon').click()
  page.wait_for_function('Math.abs(document.getElementById("nightRoll").currentTime-28.5)<.05')
  page.wait_for_function('document.getElementById("nightRoll").readyState>=2 && !document.getElementById("nightRoll").seeking')
  assert page.locator('#nightRoll').evaluate("""v=>{let c=document.createElement('canvas');c.width=16;c.height=9;let a=c.getContext('2d');a.drawImage(v,0,0,16,9);return a.getImageData(0,0,16,9).data.filter((_,i)=>i%4!==3).some(x=>x>95)}""")
  page.locator('#speed button').last.click()
  page.locator('.jump button').nth(10).click()
  page.wait_for_function('document.getElementById("fl").textContent==="12F"')
  assert page.locator('#nightRoll').evaluate('v=>v.playbackRate')==2
  page.locator('#sun').click()
  page.wait_for_function('Math.abs(document.getElementById("dayRoll").currentTime-95.7)<.05')
  page.locator('#dayRoll').evaluate('v=>v.play()')
  page.wait_for_function('document.getElementById("dayRoll").currentTime>=96')
  page.locator('#stillTab').click()
  assert page.locator('#dayRoll').evaluate('v=>v.paused')
  assert not errors,errors
  result.append(dict(width=w,height=h,views=found,pairs=pairs,chapterMarks=11,switchInSync=True,errors=errors));page.close()
 server.shutdown();browser.close()
(R/'Checks/Review.json').write_text(json.dumps(result,indent=1));print(result)
