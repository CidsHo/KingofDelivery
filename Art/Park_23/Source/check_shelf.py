"""Check filters, mesh data, compact screens and preview decoding without a network."""
from pathlib import Path
import json,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
report=[];errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
 for width,height in [(1366,860),(390,844)]:
  p=b.new_page(viewport=dict(width=width,height=height),offline=True)
  p.set_default_timeout(60000)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((R/'Shelf.html').read_text())
  cards=p.locator('#list button')
  assert cards.count()==87
  data=p.evaluate("""async()=>{const atlas=new Image();atlas.src=getComputedStyle(document.querySelector('.preview')).backgroundImage.split('"')[1];await atlas.decode();
   return {width:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth+1,thumbWidth:atlas.naturalWidth,cards:assets.length,placements:assets.reduce((n,a)=>n+a.count,0),
    uniqueTris:assets.reduce((n,a)=>n+a.triangles,0),expandedTris:assets.reduce((n,a)=>n+a.triangles*a.count,0),groups:$('place').length-1,missing:assets.filter(a=>!a.triangles||!a.title||(!a.size.every(x=>x>0)&&!(a.id==='SM_P23_office_notepads_4'&&a.size[2]===0&&a.size[0]>0&&a.size[1]>0))).map(a=>a.id)}}""")
  assert not data['overflow']and not data['missing'] and data['thumbWidth']==1920 and data['placements']==3445
  if os.getenv('CHECK_DIR'):p.screenshot(path=os.getenv('CHECK_DIR')+f'/shelf{width}.png')
  p.locator('#q').fill('玫瑰');assert cards.count()==4
  cards.first.click();assert 'Rose 0'in p.locator('#name').inner_text()
  p.keyboard.press('Escape');p.locator('#clear').click()
  p.locator('#place').select_option(label='松间咖啡')
  assert '88 处'in p.locator('#n').inner_text()
  p.locator('#sort').select_option(value='cost');p.locator('#clear').click()
  assert cards.count()==87;report.append(data);print(data,flush=True);p.close()
 b.close()
assert not errors,errors
(R/'Checks/Shelf.json').write_text(json.dumps(report,indent=1))
