"""Assemble a standalone offline photo review and level scrubber using the camera and vehicle tables."""
from pathlib import Path
from PIL import Image
import json,csv,math,io,base64
from atlas import plan
from design import *
R=Path(__file__).resolve().parent
walks=json.loads((R/'Walks.json').read_text())
names={
 'Metro':('站台西梯 → B1 → 1206','经西梯出闸，沿主街直达 A 座办公梯，上 12 层进 1206。'),
 'EastPlatform':('站台东梯 → 东街 → 1206','走另一端楼梯，经过便利店一侧，转到 A 座。'),
 'Retail':('商场客梯 → 首层 → 1206','沿 B1 东街乘商场客梯到首层。通过地面内街，换 A 座办公梯。'),
 'ConcourseStair':('地铁 → 地面楼梯 → 1206','从地铁转到 B1 东北角的折返楼梯，在地面穿过内街。'),
 'Coffee':('穿过咖啡店 → 1206','用于检查店后通道。开门状态由关卡权限控制。'),
 'South':('南街 S03 → 1206','南街取餐，过园区南路，从正门经大堂上楼。'),
 'West':('西门 → 1206','从西侧穿越商业街，进入大堂。'),
 'East':('东门 → 1206','东侧到达，在首层内街拐入办公区。'),
 'North':('北门 → 1206','从地面广场进入，绕开 B1 楼梯井，向南抵达办公区。'),
 'Blue':('B2 车库 → 1206','沿蓝色车库的步行过街线进入 A 座候梯区。'),
 'Ochre':('B3 车库 → 1206','从赭色车库进入同一个井位的地下梯厅。'),
 'Fire':('B3 疏散梯 → B1 后勤 → 1206','从 B3 的梯厅反走楼梯，经 B2 到 B1 收货区，再从后勤门回到内街。'),
 'Loggia':('B2 → 6F 架空层','从车库乘 A 座梯上 6 层。阳台西进东出，绕核心筒一圈。'),
 'Roof':('南街 → 屋顶巡检','检修路线从机房南门出发，绕过设备后返回。权限与电梯停站逻辑留给引擎。'),
 'DriveIn':('车辆驶入 → B2 → B3','南路转入西侧坡道，折返回 B2。穿过主车道后进东侧内坡，下 B3。'),
 'DriveOut':('B3 → B2 → 驶出','沿另一条车道上坡，出库沿南路向西行驶。')}
floors={'T':'站台','M':'B1 商场','P':'B2 车库','Q':'B3 车库','G':'首层','O':'12F','D':'6F','H':'屋顶'}
dr=list(csv.DictReader((R/'Checks/Drive.csv').open()))
for way in ['In','Out']:
 r=[[float(l[c]) for c in ('X','Y','Z')] for l in dr if l['Way']==way]
 walks['Drive'+way]=r[::3]+([r[-1]] if (len(r)-1)%3 else [])
DATA={};pts=[];summary=[]
for k,path in walks.items():
 v=[];st=[];dist=0;horiz=0;lifts=0
 for i,p in enumerate(path):
  x,y,z=p
  if k.startswith('Drive'):tag='G' if z>-7.1 else 'P' if z>-11.52 else 'Q'
  elif z in [D,H,46.8]:tag={D:'D',H:'H',46.8:'O'}[z]
  elif y>0 and z<-9.18:tag='T'
  else:tag=min({0:'G',M:'M',P:'P',Q:'Q'}.items(),key=lambda t:abs(z-t[0]))[1]
  if v:
   q=path[i-1];jump=math.dist(p[:2],q[:2])<.001 and abs(z-q[2])>2
   dist+=.1 if jump else math.dist(p,q);lifts+=int(jump);horiz+=math.dist(p[:2],q[:2])
  v.append([x,y,z,round(dist,4),tag])
  if not st or tag!=st[-1][0]:st.append([tag,round(dist,4)])
  pts.append([k,i,tag,*[round(c*100,3) for c in p],round(dist*100,2)])
 DATA[k]=[*names[k],v,st]
 summary.append([k,round(horiz,3),round(dist,3),lifts])
for n,head,data in [('Paths','Route Node Plan X_cm Y_cm Z_cm Travel_cm',pts),('Journeys','Route Horizontal_m Camera_m LiftCuts',summary)]:
 with (R/'Checks'/(n+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(head.split());w.writerows(data)
images={};shots=[]
def photo(t,key,f,title,notes,tag='15'):
 p=(R.parent/('Park_'+tag)/'Views'/(key+'.png'))
 if not p.exists():print('Pending',key);return
 im=Image.open(p).convert('RGB');im.thumbnail((1450,900))
 buffer=io.BytesIO();im.save(buffer,'JPEG',quality=92,optimize=True,subsampling=0)
 images[key]='data:image/jpeg;base64,'+base64.b64encode(buffer.getvalue()).decode()
 shots.append([t,key,f,title,notes,'P'+tag+'　Cycles'])
photo(0,'Landing_Day','站台','06 号线 · 岛式站台','可从站台两端上楼。左、右路线均接到同一个闸外区域。','14')
photo(0,'Concourse_Day','站厅','出闸后转向商场','沿用原站台和闸机。商场通道在付费区外，站厅两侧也能横穿。','14')
photo(0,'Link_Day','B1','闸外直通内街','南墙开口宽 4.86 米，站厅和内街完成面同高。沿下方地砖和顶灯进入商场。')
photo(0,'Arcade_Day','B1','烘焙与咖啡之间','抬头看横向的双面招牌，沿左侧找 A 座办公梯。向东也可以绕去商场客梯。')
photo(0,'Lift_Day','B1','办公梯入口','两套梯组分开。办公梯直达 A 座，商场客梯和地面楼梯通往首层商业空间。')
photo(0,'Arrival_Day','12F','出梯向南','从井位向南走到横廊，转向东侧。')
photo(0,'Door_Day','12F','1206 门口','门扇和墙体沿用现有模型，移动绿植和靠门的两把办公椅，让持物者能进到交付台前。')
photo(0,'Handoff_Day','12F','交付台','转身看向门内交付位置。这里只展示静态空间。')
photo(0,'Order-36-00_Day','12F','持袋构图对照','原 036 订单。用于核对持物时门牌和门洞的遮挡，家具移动前的画面。','07')
photo(1,'Flowers_Day','B1','花店与维修铺','玻璃折门后是花桶、挂盆、修剪台和包装纸卷。走廊一侧摆有周转箱。')
photo(1,'Back_Day','B1','沿背街回望','书店、咖啡、便利店和面馆都留有后门。后门供补货使用，开门时可穿行。')
photo(1,'Receiving_Day','B1','收货与暂存','穿过两处后勤门可见储物柜、小车、货架和给消防楼梯留出的通道。')
photo(1,'Arcade_Day','B1','正面与侧招','文字独立于实体结构，双向可读的侧招让反向来客也能辨认店面。')
photo(2,'Gateway_Day','地面','南路与沿街店铺','在实际街道和周边店铺中检查车库入口。南向使用两条车道，共用一处出入口。')
photo(2,'Entry_Day','地面','南路入口','轻量模型中周边是简化体量。坡道退入地块，先穿过人行带，再经过限高和出入口设备。')
photo(2,'Turn_Day','下行','西侧折返','两股车道沿弧形侧墙绕过北端，向南下至 B2。')
photo(2,'Motor_Day','B2','蓝区办公梯厅','蓝色柱带、楼层字与人行过街标线把步行者引向电梯。')
photo(2,'Lower_Day','B3','赭区车位','另一层采用赭色柱带和不同停车分布，保留共用的井位和楼梯。')
photo(2,'Fire_Day','B1','后勤侧的安全楼梯','向下连接两层车库，中间平台设管线与扶手。')
photo(3,'Loggia_Late','6F','北向架空阳台','从架空层向内挑空，坐凳、遮阳格栅和花槽沿边布置，两道门之间可通行。')
photo(3,'Loggia_Dusk','6F','黄昏 · 露台灯光','灯带和座椅下方的照明随天色变化。黄昏图采用轻量装配，邻楼只显示体量。')
photo(3,'Roof_Late','屋顶','机房外的检修道','双风机阵列间留出机房出口，检修线绕行至北侧，屋面边缘设护栏和警示灯。')
payload=dict(shots=shots,images=images,walks=DATA,maps={k:plan(k) for k in floors},floors=floors)
text=(R/'Review.template.html').read_text().replace('=DATASET;','='+json.dumps(payload,ensure_ascii=False,separators=(',',':'))+';')
(R/'Review.html').write_text(text);print('shots',len(shots),'walks',len(walks))
