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
  res=page.evaluate("""async()=>{let missing=[],pairs=0,nights=0,off=0;
  for(let i=0;i<frames.length;i++){
    show(i);let f=frames[i];await $('before').decode();
    if(!$('before').naturalWidth||$('pick').value!==f.start)missing.push(i);
    if(f.prev){
     light(1);await $('before').decode();if($('before').src!==f.prev)missing.push('old'+i);
     light(2);await $('after').decode();if($('bar').hidden||$('after').src!==f.day||$('before').src!==f.prev)missing.push('split'+i);pairs++;
     $('wipe').value=39;$('wipe').oninput();if($('canvas').style.getPropertyValue('--cut')!='39%')missing.push('drag'+i);
    }
    if(f.night){light(3);await $('before').decode();if($('before').src!==f.night)missing.push('night'+i);nights++}
    light(0);if($('before').src!==f.day)missing.push('day'+i);
    if(document.documentElement.scrollWidth>innerWidth+1)off++;
  }
  for(let [k,v]of Object.entries(paths)){
   select(k);progress(.33);$('near').click();
   if(Math.abs(Number($('runner').getAttribute('cx'))-v.xy[0])>.03||Math.abs(Number($('runner').getAttribute('cy'))+v.xy[1])>.03)missing.push('near'+k);
   progress(1);
   if(Math.abs(total-v.d)>.02 || Math.abs(Number($('runner').getAttribute('cx'))+25)>.01 ||Math.abs(Number($('runner').getAttribute('cy'))-37)>.01)missing.push(k)
  }
  show(0);return {width:innerWidth,photos:frames.length,pairs,nights,routes:Object.keys(paths).length,missing,off}}""")
  page.locator('#zoom').click();page.keyboard.press('Escape')
  page.locator('[data-start=Garden]').click();page.locator('#go').click();page.wait_for_timeout(260)
  assert page.locator('#pick').input_value()=='Garden' and int(page.locator('#scrub').input_value())>0
  page.locator('#go').click()
  if os.getenv('CHECK_DIR') and w>1000:page.locator('#routes').screenshot(path=os.getenv('CHECK_DIR')+'/routing.png')
  page.locator('rect[data-key=H02]').dispatch_event('click')
  assert page.locator('#pick').input_value()=='H02'
  print(res,flush=True)
  assert not res['missing']and res['off']==0 and res['routes']==69
  if not demo:assert res['photos']>=12 and res['pairs']>=8 and res['nights']>=4
  tests.append(res);page.close()
 b.close()
assert not fail,fail
if not demo:(R/'Checks/Review.json').write_text(json.dumps(tests,indent=1))
