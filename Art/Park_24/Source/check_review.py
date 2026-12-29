"""Smoke test the real offline sheet on desktop and phone, including time boundaries."""
from pathlib import Path
import json,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];results=[];errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 for w,h in [(1440,930),(390,844)]:
  p=b.new_page(viewport={'width':w,'height':h},offline=True)
  p.on('pageerror',lambda ex:errors.append(str(ex)))
  p.set_content((R/'Review.html').read_text())
  assert p.locator('#list button').count()==27
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  p.locator('#view').evaluate('e=>e.decode()')
  if os.getenv('CHECK_DIR'):p.screenshot(path=os.getenv('CHECK_DIR')+'/'+str(w)+'.png')
  for m,target,out,sign,task in [(615,'升起','摆出','亮灯','亮灯'),(1225,'升起','收起','亮灯','亮灯'),(1231,'遮挡 50%','收起','熄灯','亮灯'),(1232,'已落锁','收起','熄灯','亮灯'),(1235,'已落锁','收起','熄灯','熄灯'),(447,'遮挡 50%','收起','熄灯','亮灯')]:
   p.locator('#minute').fill(str(m))
   assert p.locator('#status strong').all_text_contents()==[target,out,sign,task]
  p.locator('summary').click()
  assert p.locator('#channels span').count()==24
  p.locator('#walktime').fill('377')
  assert p.locator('#time').inner_text()=='06:17'
  p.locator('#trees').click()
  assert p.locator('#big').evaluate('async e=>{await e.decode();return e.naturalWidth}')>=1800
  p.locator('#back').click()
  p.locator('summary').click()
  p.locator('#minute').fill('1290')
  assert '6 家' in p.locator('#count').inner_text()
  p.locator('#store').select_option('6')
  assert p.locator('#phase').inner_text()=='营业中'
  p.locator('#compare').click()
  p.locator('#mix').fill('27')
  assert p.locator('#divider').evaluate('e=>e.style.left')=='27%'
  p.locator('#compare').click()
  n=0
  for tab in p.locator('nav button').all():
   tab.click()
   for frame in p.locator('#frames button:not(#compare)').all():
    frame.click()
    size=p.locator('#view').evaluate('async e=>{await e.decode();return e.naturalWidth}')
    assert size>=650;n+=1
    assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  p.locator('#view').click();assert p.locator('dialog').is_visible()
  p.locator('#back').click()
  results.append(dict(width=w,height=h,shots=n,groups=p.locator('nav button').count(),scheduleChecks=8))
  p.close()
 b.close()
assert not errors,errors
(R/'Checks/Review.json').write_text(json.dumps(dict(tests=results,errors=errors),indent=1))
print(results)
