"""Generate one self-contained review file. The new view captures contain no external photographs."""
from pathlib import Path
import json,base64,subprocess,sys
R=Path(__file__).resolve().parents[1]
assets={};images=[]
def picture(key):
 if key in assets:return
 if key=='plan':raw=(R/'Plan.svg').read_bytes();kind='svg+xml'
 else:
  f=R/'Views'/(key+'.png')
  kind='jpeg';raw=subprocess.check_output(['convert',str(f),'-strip','-sampling-factor','4:4:4','-quality','93','jpeg:-'])
 assets[key]='data:image/'+kind+';base64,'+base64.b64encode(raw).decode('ascii')
def add(zone,name,caption,key,pair=None):
 picture(key)
 if pair:picture(pair)
 images.append([zone,name,caption,key,pair])
add('街角','斜切悬挑','从南侧人行道看向西南角。斜面收进一段连续的暖色底面，塔身保持直立。','Fold','Fold_N')
add('街角','办公正门','双树之间的铺地曲线收向黑色门斗。透过通高玻璃可以看到办公闸机和内廊入口。','Portal','Portal_N')
add('街角','过街远望','从对街检查西侧停车坡道、树冠和塔楼底部的轮廓。','Street')
add('街角','两处街门','办公前庭在西南侧，商场正门朝南。保留街道上的真实遮挡。','Both')
add('大堂','进门视线','西侧留接待台，中央留出过闸空间。门后是两侧开门的电梯内廊。','Lobby')
add('大堂','向外回看','从闸前回看门斗，检查通高玻璃与街角灯光的关系。','Inside')
add('大堂','首层与剖面','橙线进入办公前庭，青线通向零售内街。平面按同一比例绘制，剖面展示标高。','plan')
add('1206','开放工区','隔屏、图样和台灯随工位变化。夜间分区压低顶灯照度。','Studio','Studio_N')
add('1206','东窗城市','楼群使用八个三维母件。比较同一机位的白天窗景和夜间亮窗。','East','East_N')
add('1206','设计工位','屏幕对应园区平面与立面，桌上留有纸张、样本、便签和取走杯子后的痕迹。','Desk')
add('1206','打样台','不同厚度的材料、样张与记事本共用一处评图台。','Proof')
add('站厅','烘焙门店','从站厅看向敞开的售卖口，后侧留出店员工作区。','Store')
add('站厅','展示柜','每盘独立定价。两排陈列有不同的余量、朝向和取货间隙。','Bakery')
add('站厅','咖啡机','双头机的出液口、压力按钮、蒸汽管和杯架按真实设备比例组织。','Bar')
add('站厅','冷柜','门把、风口和货架分开。包装与价格沿用独立的中英文图稿。','Cold')
template=(R/'Source/Review.html.in').read_text()
html=template.replace('__IMAGES__',json.dumps(images,ensure_ascii=False)).replace('__ASSETS__',json.dumps(assets))
(R/'Review.html').write_text(html)
print(len(images),'shots,',len(assets),'images')
