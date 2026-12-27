"""Generate one self-contained review file. The new view captures contain no external photographs."""
from pathlib import Path
import json,base64,subprocess,sys,os
R=Path(__file__).resolve().parents[1]
assets={};images=[]
def picture(key):
 if key in assets:return
 if key=='plan':raw=(R/'Plan.svg').read_bytes();kind='svg+xml'
 else:
  f=(R.parent/'Park_20' if key.startswith(('Studio','East')) else R)/'Views'/(key+'.png')
  kind='jpeg';raw=subprocess.check_output(['convert',str(f),'-strip','-sampling-factor','4:4:4','-quality','93','jpeg:-'])
 assets[key]='data:image/'+kind+';base64,'+base64.b64encode(raw).decode('ascii')
def add(zone,name,caption,key,pair=None):
 picture(key)
 if pair:picture(pair)
 images.append([zone,name,caption,key,pair])
add('南门','街道正面','横向曲檐覆盖两侧橱窗，商场标识朝向斑马线。街道另一侧的树冠和路牌保留原位。','Facade','Facade_N')
add('南门','步行至檐下','近看檐下的金属收口、木格栅和店铺图稿。玻璃门斗位于正中，两边橱窗只做展示。','Arch','Arch_N')
add('南门','站在门槛','从过街路线看向双层自动门和内街。送往 A 座时在这里向左沿街走。','Entry')
add('南门','内街门厅','玻璃门后是三圈吊灯。抬头能看到电梯导向，向右绕过香氛店可到南梯。','Court','Court_N')
add('南门','箱包店 C03','行囊改为窄面店，保留收银台与两侧行李箱陈列。入口转向门厅。','Leather')
add('南门','香氛店 C04','青屿整店转向内街，体验台和壁架保留原来的比例。','Isle')
add('南梯','首层起步','南梯从商场东南侧起步，先向南，再折返。右端是通往上层的回程梯段。','Steps')
add('南梯','半层回望','两跑共用中间平台，踏步加防滑条，木扶手连续沿坡线抬升。','Turn')
add('南梯','二层横廊','四间小铺在办公挑空范围外。靠近楼梯的是维修和美发，远端为运动和服饰。','Shops')
add('南梯','从西向东','从服饰店前沿横廊走，尽头左转回到二层南梯平台。','Arcade')
add('南梯','三层转角','306 的转角橱窗后退，平台从这里接入公共内街。','Third')
add('外送','S03 取餐','从临街窗口取 036 号单。影片从取餐台跟随同一条实景相机路径。','Pickup','Pickup_N')
add('外送','A 座前庭','在商场门外沿街向西，转入树池之间的斜向前庭。进入 A 座不借用零售门厅。','Approach','Approach_N')
add('外送','办公大堂','门斗后方是通高大厅，接待靠边，过闸后进入内廊。','Lobby','Lobby_N')
add('外送','办公电梯','六台电梯分布在内廊两边。影片在轿厢中换层。','Lift')
add('外送','1206 交付','同一份餐袋和小票复用到接待台。起点与终点是摆放示意，拾取交互留给引擎。','Handoff','Handoff_N')
add('沿用上版','1206 工区','沿用 P20 的办公工位和分区夜灯。这张对照沿用上版机位与图像。','Studio','Studio_N')
add('沿用上版','东侧窗景','沿用 P20 的窗外楼群与灯光。检查办公区与街道的环境色关系。','East','East_N')
add('平面','出入口及南梯','橙色为 S03 到 1206 的外送路径，绿色为商场通道。点击全屏查看二层铺位和三层转角。','plan')
template=(R/'Source/Review.html.in').read_text()
html=template.replace('__IMAGES__',json.dumps(images,ensure_ascii=False)).replace('__ASSETS__',json.dumps(assets))
html=html.replace('__PATH__',json.dumps(json.loads((R/'Data/Walks.json').read_text())['P15 Walk South'])).replace('__FILM__',(R/'Data/Film.json').read_text())
for mode in ('Day','Night'):
 filename=mode+'.mp4'
 link='data:video/mp4;base64,'+base64.b64encode((Path(os.getenv("KOD_REELS",R))/filename).read_bytes()).decode('ascii') if len(sys.argv)>1 else filename
 html=html.replace('__'+mode+'__',link)
out=Path(sys.argv[1]) if len(sys.argv)>1 else R/'Review.html'
out.write_text(html)
print(len(images),'views,',len(assets),'images,',out.stat().st_size)
