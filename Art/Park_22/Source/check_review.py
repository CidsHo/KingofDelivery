"""Offline regression for the saved single-file HTML. Use CHECK_DIR for development screen captures."""
import os,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
demo=len(sys.argv)>1
src=Path(sys.argv[1])if demo else R/'Review.html'
tests=[];fail=[]
with sync_playwright()as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
 for w,h in [(1366,870),(390,844)]:
  page=b.new_page(viewport=dict(width=w,height=h),offline=True)
  page.on('pageerror',lambda error:fail.append(str(error)))
  page.set_content(src.read_text(),wait_until='load',timeout=60000)
  page.wait_for_function("document.getElementById('before').naturalWidth>40")
  if os.getenv('CHECK_DIR'):page.screenshot(path=os.getenv('CHECK_DIR')+f'/view{w}.png')
  res=page.evaluate("""async()=>{let missing=[],pairs=0,off=0;
  for(let i=0;i<frames.length;i++){
    show(i);let f=frames[i];await $('before').decode();
    if(!$('before').naturalWidth||$('pick').value!==f.start)missing.push(i);
    if(f.night){await $('after').decode();light(1);if($('after').hidden)missing.push(i);
    light(2);if($('bar').hidden||$('after').naturalWidth!==$('before').naturalWidth||$('after').naturalHeight!==$('before').naturalHeight)missing.push('split'+i);pairs++;}
    if(document.documentElement.scrollWidth>innerWidth+1)off++;
  }
  for(let [k,v]of Object.entries(paths)){
   select(k);progress(.33);progress(1);
   if(Math.abs(total-v.d)>.02 || Math.abs(Number($('runner').getAttribute('cx'))+25)>.01 ||Math.abs(Number($('runner').getAttribute('cy'))-37)>.01)missing.push(k)
  }
  show(0);return {width:innerWidth,photos:frames.length,pairs,routes:Object.keys(paths).length,missing,off}}""")
  page.locator('#zoom').click();page.keyboard.press('Escape')
  page.locator('[data-start=Garden]').click();page.locator('#go').click();page.wait_for_timeout(260)
  assert page.locator('#pick').input_value()=='Garden' and int(page.locator('#scrub').input_value())>0
  page.locator('#go').click()
  if os.getenv('CHECK_DIR') and w>1000:page.locator('#routes').screenshot(path=os.getenv('CHECK_DIR')+'/routing.png')
  page.locator('rect[data-key=H02]').dispatch_event('click')
  assert page.locator('#pick').input_value()=='H02'
  print(res,flush=True)
  assert not res['missing']and res['off']==0 and res['routes']==69
  if not demo:assert res['photos']==19 and res['pairs']==11
  tests.append(res);page.close()
 b.close()
assert not fail,fail
if not demo:(R/'Checks/Review.json').write_text(json.dumps(tests,indent=1))
