"""Check the local, network-independent review file on desktop and phone viewports."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
result=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 for w,h in [(1440,900),(393,830)]:
  page=browser.new_page(viewport={'width':w,'height':h})
  errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
  page.set_content((R/'Review.html').read_text())
  page.locator('#day').wait_for()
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
  assert not errors,errors
  result.append(dict(width=w,height=h,views=found,pairs=pairs,errors=errors));page.close()
 browser.close()
(R/'Checks/Review.json').write_text(json.dumps(result,indent=1));print(result)
