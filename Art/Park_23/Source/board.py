"""Static contact sheet of actual, matched camera pairs alongside the self-contained viewer."""
from pathlib import Path
import base64
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
def photo(key,prior=False):
 r=Path(__file__).resolve().parents[1]
 if prior:r=r.parent/'Park_22'
 src=base64.b64encode((r/'Views'/(key+'.png')).read_bytes()).decode()
 return '<img src="data:image/png;base64,'+src+'">'
doc='''<!doctype html><html lang="zh"><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;width:1780px;color:#163935;background:#faf8ef;font:500 21px/1.5 "Noto Sans CJK SC",sans-serif;padding:36px 40px}
header,footer,.legend,h3{display:flex;justify-content:space-between;align-items:baseline}header{border-bottom:2px solid #a5aea4;padding-bottom:18px}
b,span{font:600 21px/1.2 monospace;letter-spacing:.05em;color:#a04423}
h1{font-size:48px;letter-spacing:.035em;margin:0}.legend{display:grid;grid-template-columns:1fr 1fr;margin-top:22px;gap:16px}
.legend div{padding:9px 20px;background:#dfe8d8}.legend div:last-child{background:#153633;color:white}
h3{font-size:26px;margin:20px 0 10px;letter-spacing:.04em}
figure{display:flex;gap:16px;margin:0}img{width:842px;height:505.2px;object-fit:cover}footer{font-size:20px;margin-top:30px;color:#566c60}
</style><header><h1>云庭园　沿街细节</h1><b>KINGOFDELIVERY　/　P23</b></header>
<div class="legend"><div>P22　原版</div><div>P23　细化</div></div>'''
for k,zh,en in [('Coffee','南侧　松间咖啡','SOUTH  /  PINE COFFEE'),('Office','东侧　云科中心','EAST  /  YUNKE CENTER'),('West','西侧　花木集','WEST  /  FLOWER MARKET'),('Transit','北侧　北园路站','NORTH  /  BUS STOP')]:
 doc+='<h3>'+zh+'<span>'+en+'</span></h3><figure>'+photo(k,True)+photo(k)+'</figure>'
doc+='<footer>玩家眼高 1.53 米　 ·　 Blender 原场景分区渲染　 ·　 同机位版本对照　10:15<span>01 — 04</span></footer></html>'
with sync_playwright() as t:
 b=t.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 pg=b.new_page(viewport={'width':1780,'height':1000},offline=True);pg.set_content(doc);pg.wait_for_function('Array.from(document.images).every(i=>i.naturalWidth>20)')
 pg.screenshot(path=str(r/'Street.jpg'),type='jpeg',quality=95,full_page=True);b.close()
