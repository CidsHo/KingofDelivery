"""Static first-person inspection plate from direct player captures."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64
R=Path(__file__).resolve().parents[1]
def img(k):
 src=base64.b64encode((R/'Views'/(k+'.png')).read_bytes()).decode()
 return '<img src="data:image/png;base64,'+src+'">'
def pair(rows):
 return ''.join('<figure>'+img(n)+'<figcaption><time>'+t+'</time>'+v+'</figcaption></figure>'for n,t,v in rows)
def board(out,title,note,rows):
 html="""<!doctype html><meta charset=utf-8><style>
 *{box-sizing:border-box}body{background:#121b19;color:#f6f1e5;font:23px/1.55 'Noto Sans CJK SC',sans-serif;margin:0;padding:34px 40px}header,footer,figcaption{display:flex;align-items:center;justify-content:space-between}
 b,time{color:#e9bc82}header{font-size:21px;letter-spacing:.095em}h1{font:600 44px/1.4 'Noto Sans CJK SC',sans-serif;margin:12px 0 4px}p{margin:0 0 22px;color:#b2bdb5}article{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px}
 figure{margin:0}img{display:block;width:100%;aspect-ratio:5/3;object-fit:cover;border-radius:4px}figcaption{padding:10px 0 16px;justify-content:start;gap:20px;font-size:22px}time{font-family:monospace;font-size:24px;letter-spacing:.04em}footer{border-top:1px solid #45504c;font-size:19px;color:#a4afa9;padding-top:18px}</style>
 <header><b>KINGOFDELIVERY　 /　 P24</b><span>云庭园　·　玩家视角</span></header><h1>"""+title+'</h1><p>'+note+'</p><article>'+pair(rows)+'</article><footer><span>Blender Cycles　/　眼高 1.53 m</span><span>场景源文件　Scenes/Park.blend</span></footer>'
 with sync_playwright()as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
  page=b.new_page(viewport={'width':1656,'height':800},offline=True)
  page.set_content(html)
  page.evaluate('Promise.all([...document.images].map(img=>img.decode()))')
  page.screenshot(path=str(R/(out+'.jpg')),full_page=True,quality=96);b.close()
board('Hours','从营业到打烊，松间咖啡的同一扇门','门前外摆在 20:25 收起。20:30 停止接单，20:32 落帘，20:35 熄灭工作灯。',[
 ('Coffee_615','10:15','窗边放着回收车，店内营业'),
 ('Coffee_1220','20:20','最后接单，门头仍亮'),
 ('Coffee_1231','20:31','卷帘降至一半，店内工作灯仍亮'),
 ('Coffee_1290','21:30','门店关闭，门前保留照明'),
 ('Patio_615','10:15','外摆区开放'),
 ('Patio_1290','21:30','收伞、清桌、叠椅')])
board('District','沿街树冠与高层窗景','住宅、办公和店铺分别控制亮灯时段。花店在 20:00 打烊，驿站继续营业到 22:00。',[
 ('Grove_615','10:15','东侧步道，树冠之间保留天光'),
 ('East_1290','21:30','东侧水院，远楼分户亮灯'),
 ('West_615','10:15','花店开放，店外分层陈列'),
 ('West_1290','21:30','收起花束与花架，街道照常亮灯'),
 ('Windows_1220','20:20','抬头看各层加班区的亮窗'),
 ('Parcel_1290','21:30','邻里驿站仍可取件')])
