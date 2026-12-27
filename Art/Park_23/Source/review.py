from plan import *
from PIL import Image
from io import BytesIO
import sys,base64
# Machine-readable correspondence between every image, map anchor and Blender camera.
catalog=[
('Coffee','松间咖啡','南街的咖啡取餐口','南侧','Cafe','从桌椅旁靠近窗口，先看到挑篷和双面招牌，再看见糕点柜、价目表和取餐台。包装袋的提手与折边保留轮廓，菜单独立换图。'),
('Window','糕点柜','橱窗里的烘焙陈列','南侧','Cafe','前排放面包，上层是不同口味的蛋糕。靠玻璃的一侧只保留扁平价签，避免把每行小字拆成几何体。'),
('Espresso','工作台','取餐台一侧的设备','南侧','Cafe','从顾客一侧看咖啡机、磨豆机和待交付的杯袋。机器与取餐物件共用柜台高度。'),
('Market','果蔬铺','南里市集的果蔬摊','南侧','Fresh','帆布篷下的两侧陈列台改用周转筐，入口中间留给取货的人。后柜用瓶装货品补齐。'),
('Fruit','鲜果近景','贴近果蔬铺橱窗','南侧','Fresh','按大小分筐，调整朝向、数量和堆叠。周转筐也用于后巷和花店备货。'),
('Bikes','单车服务','骑行服务亭','南侧','Ride','外面的展示车提示用途。室内补挂胎、工具箱、不同朝向的养护用品和登记本，骑手临停依旧布置在支路。'),
('Loading','商铺后巷','南街的收货与维护面','南侧','Dock','从服务巷靠近卸货口，检查卷门、冷凝机、后勤标识与地面排水的位置。货车与临时堆放区沿用原来的卸货尺度。'),
('West','花木集','文林里的花店','西侧','Garden','店外分出地面花桶、窄花架与橱窗三层。花冠朝向和花茎倾角单独变化，后架留几个卖空的位置。'),
('Flowers','花架近景','花束与育苗架','西侧','Garden','看玻璃外的花桶、架上不同高度的盆栽和后柜的库存。花朵复用同一组花冠，枝叶和盛器分开摆放。'),
('North','云庭花园','云庭花园入口 · H01','北侧','H01','在住宅门廊两侧补门禁、排水和照明。绿植沿旧花池散植，入口中线保持畅通。'),
('Transit','公交站','北园路公交站','北侧','North stop','四个站点分别使用当地站名与线路图。站表、广告、站名各占一张图面，触感铺装和雨棚收口保留立体轮廓。'),
('Parcel','邻里驿站','北园路的取件窗口','北侧','Parcel','纸箱按不同高度和朝向码放，袋装件靠近取件口。窗口外仍能绕到自取柜和公交站。'),
('Aisle','街角书屋','书屋橱窗与柜台','北侧','Read','用不同厚度、书高和色组排列书脊，穿插平放的书和散放的记事本。书架配方也用于东侧商务服务点。'),
('Office','云科中心','办公前场 · W02','东侧','W02','从水庭转到办公楼前场，门廊内补入识别面板与灯具，地面改用按米铺设的石材。对照北侧住宅入口看两处尺度。'),
('East','东庭水廊','水庭与步行廊','东侧','Pool','靠近水面的位置增加细波纹和散落的叶片。长廊、座椅和步道仍保留原来的关系。'),
('Desk','商务服务','东庭的商务服务点','东侧','Desk','从步道转向服务亭。书架、纸品和文具沿用书屋的组件，后柜换成文件与包装混排。')]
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
  prior=R.parent/'Park_22/Views'/p.name
  if prior.exists():
   old=json.loads((R.parent/'Park_22/Data/Cameras.json').read_text())
   assert cams[k]==old[k],k
   f['prev']=encode(prior)
  if n.exists():f['night']=encode(n)
  frames.append(f)
 paths={}
 labels=tags();sweep=json.loads((R/'Checks/Sweep.json').read_text())['routes']
 for k,name in labels.items():
  tr=tracks['P22 Walk '+k];end=tr['metres'].index(tr['door'])
  paths[k]=dict(p=[p[:2]for p in tr['path'][:end+1]],d=tr['door'],clear=sweep[k]['margin_m'],near=sweep[k]['at_m'],xy=sweep[k]['xy'])
 assert len(paths)==69 and all(x['start']in labels for x in frames)
 template=(R/'Source/Review.html.in').read_text()
 for k,v in [('MAP',plan(True)),('ROUTES',paths),('NAMES',labels),('FRAMES',frames)]:
  template=template.replace('__'+k+'__',v if isinstance(v,str)else json.dumps(v,ensure_ascii=False,separators=(',',':')))
 dest.write_text(template)
 print('Review',dest,len(frames),'views,',sum('prev'in f for f in frames),'pairs,',sum('night'in f for f in frames),'nights,',len(paths),'paths')
if __name__=='__main__':
 partial=len(sys.argv)>1
 build(Path(sys.argv[1]) if partial else R/'Review.html',partial)
