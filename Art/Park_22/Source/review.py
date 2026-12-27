from plan import *
from PIL import Image
from io import BytesIO
import sys,base64
# Machine-readable correspondence between every image, map anchor and Blender camera.
catalog=[
('East','东庭水廊','东侧水庭与办公前场','东侧','Pool','低水池把长廊和商店背墙分开。沿左侧树池走到尽头可以接上商店门前，向右穿过廊下则通往 W02。'),
('District','全区鸟瞰','主园区与四面街区','全区','S03 counter','商场南门和 A 座西南角沿用两套入口。主路外侧是商铺、住宅、办公楼和社区场地。近处低层屋顶下是南街的后勤区。'),
('Office','云科中心','云科中心 · W02','东侧','W02','从水庭侧边进入办公楼前场。门廊把访客入口和服务柜台分开，通往园区的路线沿西侧过街。'),
('Bench','临水长椅','格栅下的临水等候区','东侧','Pool','沿木格栅布置分段座椅。水边留一条连续步道，等候的人可以坐到人流外侧。'),
('Canopy','水庭侧面','从树池一侧回看长廊','东侧','Desk','从相反方向检查长廊、灯带和树池的遮挡。营业时可从水庭北端到商务服务亭。'),
('South','南里市集','南里市集 · 咖啡外摆','南侧','Terrace','外摆区面向市集内街，取餐客流可以从两侧进入。后方保留单车服务和停车区域。'),
('Coffee','松间咖啡','松间咖啡取餐口','南侧','Cafe','从遮阳桌椅旁靠近窗口。低柜放外带品，后柜用于备货，中央留出取餐位置。'),
('Market','果蔬铺','市集西段 · 果蔬铺','南侧','Fresh','沿着商店背街步道看果蔬档口。与咖啡、单车服务亭共用开间，替换配色、展示台和商品。'),
('Bikes','单车服务','骑行服务与陈列','南侧','Ride','展示车与骑手停车分开。服务亭朝向市集内街，带顶停车架设在外侧支路旁。'),
('Loading','商铺后勤','沿街店铺背面的卸货区','南侧','Dock','卷帘门、遮雨板和防撞柱标出卸货位置。手推车、不同码放高度的纸箱和临停货车留在服务巷一侧。'),
('Truck','货车近景','从服务巷回望卸货口','南侧','Dock','在原有货车上加装可拆式车灯、雨刷、后视镜和反光件。沿楼后可绕到市集或主路。'),
('Court','社区球场','住宅与支路之间的球场','西侧','Sport','球场两端设挡网，长边留出出入口。沿边线经过座椅即可绕回南庭公寓。'),
('West','花木集','文林里 · 花木集','西侧','Garden','住宅门前的花店将盆栽按高度和朝向错开，保留中央通道和一侧的遮阳伞。'),
('Row','文林里','文林里 · 住宅入口','西侧','H04','从街铺外侧转入住区。低围栏连接门廊和车棚，进门后再到单元入口。'),
('Lane','西侧支路','支路与主路交会处','西侧','West bend','环形支路把外围地块串在一起。转角切开原有路缘石，主路两侧保留过街标线。'),
('North','云庭花园','云庭花园 · H01','北侧','H01','住宅门廊后面是原楼门。长椅和树池避开中线，门口保留进出与等候空间。'),
('Parcel','邻里驿站','北园路 · 邻里驿站','北侧','Parcel','服务窗口旁设自取柜，骑手可以从道路一侧接近。居住区和主路之间留出候车和取件空间。'),
('Transit','北园路站','北园路公交站','北侧','North stop','从路边朝站台看，站表和站名使用独立图稿。四处站点均作为步行起点记录。'),
('Play','儿童活动区','住宅后院 · 儿童活动区','北侧','Play','儿童区布置秋千、攀爬架和长椅。活动面退出草坡，周边小路接到住宅和北环支路。')]
night={'District','North','South','East','West','Office','Coffee','Transit','Court','Loading','Lane'}
def encode(p):
 h=BytesIO()
 with Image.open(p)as im:im.convert('RGB').save(h,format='JPEG',quality=93,optimize=True,subsampling=0)
 return 'data:image/jpeg;base64,'+base64.b64encode(h.getvalue()).decode()
def build(dest,partial=False):
 cams=data('Cameras');tracks=data('Tracks');frames=[]
 for k,a,t,zone,start,desc in catalog:
  p=R/'Views'/(k+'.png');n=R/'Views'/(k+'_N.png')
  if partial and not p.exists():continue
  f=dict(key=k,short=a,title=t,sector=zone,start=start,desc=desc,lens=cams[k][2],day=encode(p))
  if k in night and (not partial or n.exists() and Image.open(n).size==Image.open(p).size):f['night']=encode(n)
  frames.append(f)
 paths={}
 labels=tags()
 for k,name in labels.items():
  tr=tracks['P22 Walk '+k];end=tr['metres'].index(tr['door'])
  paths[k]=dict(p=[p[:2]for p in tr['path'][:end+1]],d=tr['door'])
 assert len(paths)==69 and all(x['start']in labels for x in frames)
 template=(R/'Source/Review.html.in').read_text()
 for k,v in [('MAP',plan(True)),('ROUTES',paths),('NAMES',labels),('FRAMES',frames)]:
  template=template.replace('__'+k+'__',v if isinstance(v,str)else json.dumps(v,ensure_ascii=False,separators=(',',':')))
 dest.write_text(template)
 print('Review',dest,len(frames),'views,',sum('night'in f for f in frames),'pairs,',len(paths),'paths')
if __name__=='__main__':
 partial=len(sys.argv)>1
 build(Path(sys.argv[1]) if partial else R/'Review.html',partial)
