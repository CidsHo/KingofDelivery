"""Build a self-contained, offline contact sheet and route browser. Reads source PNGs or repository JPEGs."""
from pathlib import Path
from PIL import Image
import io,json,sys,base64,csv,math
R=Path(__file__).resolve().parent
def get(p):return json.loads((R/p).read_text(encoding='utf-8-sig'))
def rows(p):return list(csv.reader((R/p).open(encoding='utf-8-sig')))[1:]
def picture(path,hi=False):
 p=R/path
 if not p.exists():p=p.with_suffix('.jpg')
 if not p.exists():
  if '--draft' in sys.argv:return None
  raise FileNotFoundError(p)
 if hi:return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
 im=Image.open(p).convert('RGB');buf=io.BytesIO()
 im.thumbnail((1440,960),Image.Resampling.LANCZOS);im.save(buf,'JPEG',quality=92,optimize=True,subsampling=0)
 return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
gallery=[]
def add(zone,source,code,title,note,times='D'):
 part,file=source.split('/',1)
 frames={}
 for time in times:
  key={'D':'白天','N':'夜间','S':'黄昏','O':'熄灯','I':'单体'}[time]
  path='Views/'+file+'_'+{'D':'Day','N':'Night','S':'Dusk','O':'Off'}[time] if time!='I' else file
  img=picture(f'../Park_{int(part):02}/{path}.png')
  if img:frames[key]=img
 if frames:gallery.append(dict(zone=zone,phase='P%02d'%int(part),code=code,title=title,note=note,frames=frames))
z='街区'
add(z,'13/Terrace','01 / SOUTH','从取餐街看园区','A 座只有首层向外伸出。二层以上的零售和办公共用一条轮廓。')
add(z,'13/Vista','01 / EAST','晨光下的 A 座','从东南面观察垂直窗带与首层入口。')
add(z,'13/Campus','02 / DISTRICT','园区与周边街坊','三栋园区塔楼之间留出步行街，外围由住宅和中小办公楼收边。','DN')
add(z,'13/Corner','03 / JUNCTION','黄昏的街口','南立面的竖梃与雨棚是远处确认入口的参照。','S')
add(z,'13/Court','04 / NORTH','北广场','从商场北侧望向另一栋办公楼。')
add(z,'13/West','05 / WEST','西侧街坊','C 座及面向园区的铺面。')
add(z,'13/Residential','06 / HOMES','住宅街道','街道另一侧是住宅底层的门厅和上方阳台。')
add(z,'13/B','07 / B','B 座入口','在北侧转入蓝灰色办公大堂。')
z='送餐'
add(z,'13/Store','S03','找到取餐店','从旧街北侧看向四米面宽的店面。','DN')
add(z,'08/Take','S03','取件台','柜台样段。总装可切换 036 纸袋和 037 双杯托。')
add(z,'13/Tea036','S03 / 036','取走纸袋','确认屏幕订单号。小票随袋一起送到 1206。')
add(z,'13/Tea037','S03 / 037','取走双杯托','同一取件位置换为双杯，桌上的票座留在店内。')
add(z,'13/Cross','S03 → A','经斑马线过街','朝南门雨棚走，进入商场再左转。','DN')
add(z,'08/Arrive','A / SOUTH','抵达南门','沿南侧门厅进入商场。','N')
add(z,'08/Arcade','01F / 01','内街左转','沿吊牌指向走向 A 座办公大堂。','DN')
add(z,'08/Gates','01F / 02','办公大堂','圆形灯带下穿过开放闸机。')
add(z,'13/Lift','01F / 03','西侧客梯','两道对开门。门前的金属分缝标志着轿厢入口。')
add(z,'13/Cab','01F / 04','轿厢回看','从轿厢内看向候梯厅。楼层切换采用同址的两端布景。')
add(z,'06/Turn','12F / 01','出梯辨向','12 层公共区前版样段。两张订单从同一个电梯厅分流。')
add(z,'07/East','12F / 02','东廊与打样室','从玻璃门和孔雀绿的金属柜识别向东的通道。','DN')
add(z,'07/Order-36-00','036 / 1206','持袋进门','东窗设计工作室。用门牌和小票核对室号。')
add(z,'07/Order-36-80','036 / 1206','纸袋放上矮柜','在打印机和盆栽之间交付。')
add(z,'07/Order-137-00','037 / 1207','带着双杯走进会议室','第二条支线在南侧走廊提前转入，杯托前方留有开门空间。')
add(z,'07/Order-137-80','037 / 1207','双杯落桌','避开电脑、纸张与水杯，落点位于桌沿内侧。')
z='商场'
for key,code,title,note in [
 ('08/West','01F / C04','香氛店与卷帘','开门和打烊的铺面共用街面。'),
 ('08/C02/C02_Inside','01F / C02','书店','层架、翻页样张与打包台。'),
 ('08/C03/Entry','01F / C03','箱包店','单体开店预览。默认营业表中该铺位暂停营业。'),
 ('08/C04/Inside','01F / C04','香氛试用台','隔板、陶瓷面盆和成排小瓶。'),
 ('08/Sort','01F / WEST','寄存与分拣','面向西通道的自助柜。'),
 ('08/North','01F / NORTH','北侧服务台','北门与接待区之间的通廊。'),
 ('08/Court','01F / EAST','商业客梯与扶梯','上方楼层使用同位置的前室。首层单独检查图。'),
 ('09/L2_Main','02F','零售主通道','橙色环带和楼层数字将人流引向两翼。'),
 ('09/L2_Theme','02F / NORTH','陶塑与版画','北区的展台和艺术陈列。'),
 ('09/L3_West','03F / WEST','三层西侧','不同业态共用门头尺度和通行净宽。'),
 ('09/L3_Flight','03F / EAST','扶梯中庭','沿玻璃栏板观察楼层开口。'),
 ('09/L3_Theme','03F / NORTH','手作教室','工具板、卷材与切割垫。'),
 ('09/L4_Theme','04F / NORTH','家居展厅','织物、灯具和日床构成开放展陈。'),
 ('09/L5_Theme','05F / NORTH','共享餐区','饮料、托盘与回收架标出餐区两端。')]:
 add(z,key,code,title,note,'I' if key.count('/')>1 else 'DN' if key.endswith('Main') else 'D')
for i,(key,title) in enumerate(zip(['Retail/Fashion','Retail/Sport','Services/Tech_Inside','Services/Salon_Inside','Food/Bake','Food/Noodle'],['服饰','运动装备','维修柜台','美发','烘焙','面馆'])):
 add(z,'09/'+key,'02—05F / 0'+str(i+1),title,'六套可换铺原型之一。独立检查图不含外部走廊。','I')
z='办公'
for key,code,title,note in [
 ('07/North','A / 12F','北侧公共走廊','沿目录和门牌辨认不同租区。'),
 ('07/Architect','1201','建筑设计','模型、图档与深色地毯。'),
 ('07/Finance','1202','财务服务','归档柜与工位隔板。'),
 ('07/Reading','1203','城市书房','低座椅与书架靠墙布置。'),
 ('07/Photo','1204','产品影棚','折返白墙和可移动灯架。'),
 ('07/Private','1205','独立办公室','单人办公与来访座席。'),
 ('05/Studio','1206','东窗工作室','早期照明样段，保留白天、黄昏、夜晚和单间熄灯对照。'),
 ('06/Meeting','1207','会议中场','保留上一场会议的纸张、笔和使用过的水杯。'),
 ('07/Print','1208','打样间','金属抽柜与纸品分区。'),
 ('07/Consult','1209','咨询室','陶红软包与访客座位。'),
 ('07/Samples','1210','材料室','挂样、不同颜色的样册和中央裁切台。'),
 ('07/West','1211','项目组工位','多组桌椅与半高隔断。'),
 ('07/Lounge','1212','联合办公休息区','窗边沙发和共享桌。'),
 ('06/Pantry','12F / TEA','茶水间','共用水槽与咖啡台。'),
 ('06/Coffee','12F / TEA','咖啡台近看','使用中的杯具与冲泡区。'),
 ('07/Wash','12F / CORE','盥洗区','位于服务核心筒旁。'),
 ('11/B_Lobby','B / 01F','B 座大堂','首层访客登记与寄存柜。'),
 ('11/C_West','C / 09F','C 座西侧','人才服务租户。另一侧为美术编辑。')]:
 add(z,key,code,title,note,'I' if key.startswith('11') else 'DSNO' if key=='05/Studio' else 'DN' if key in ['07/North','07/Samples'] else 'D')
z='沿街'
add(z,'13/Markets','R01 / S','沿街商业带','面向取餐街的一组小店。')
for key,code,title in [('10/Old/Westpair','S01–02','便利店和修车行'),('10/Old/S04Inside','S04','旧街生鲜店')]+[('10/Row/'+q[1],q[0],q[2]) for q in rows('../Park_10/Row/Stores.csv')[:6]+rows('../Park_10/Row/Stores.csv')[8:9]]:
 add(z,key,code,title,'街铺单体。首层可进，楼上保留窗景与屋顶。','I')
for key,code,title in [('Edge/Home','H','住宅门厅'),('Edge/Office','W','办公楼前台'),('Edge/OfficesNight','W','办公街夜景'),('Ground/Ground_Cross','N','北园过街'),('Ground/Ground_Garden','N','街角花园'),('Props/Waiting','S','等候点'),('Props/Unloading','W','装卸区')]:
 add(z,'12/'+key,code,title,'街区分件。道路、绿化和车辆分别装配。','I')
if '--draft' in sys.argv and not (R/'Outdoor.json').exists():out={k:[v,[0,-53]] for k,v in get('Gates.json').items()}
else:out=get('Outdoor.json')
data=dict(gallery=gallery,lots=rows('../Park_04/Site/Lots.csv'),walk=rows('../Park_12/Ground/Walkable.csv'),gates=out,inside=get('../Park_07/Routes.json')['routes'],floor=picture('../Park_07/Floor.png',True),stats=get('Checks/Metrics.json') if (R/'Checks/Metrics.json').exists() else {})
data['meshes']=[[q[0],float(q[4]),float(q[5]),float(q[13]),int(q[14]),base64.b64encode((R/'Proxy'/q[1]).read_bytes()).decode()] for q in rows('Proxy/Map.csv')]
dest=Path(sys.argv[1])
dest.write_text((R/'Review.template.html').read_text().replace('/*ORBIT*/',(R/'orbit.js').read_text()).replace('/*ART*/',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
print(len(gallery),sum(len(x['frames']) for x in gallery),dest.stat().st_size)
