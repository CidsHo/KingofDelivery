"""Assemble a network-free location review with the actual renders, map and distance samples."""
import json,io,base64,sys,csv,math
from PIL import Image
from pathlib import Path
from diagram import station_map,routes,R
view=R/'Views'
cards=[]
def photo(id,group,title,caption,route,level,altitude='1.53 m'):
 frames={}
 for time,t in [('Day','10:15'),('Late','15:29'),('Dusk','18:06'),('Night','21:30'),('P13','原布局')]:
  name=view/(id+'_'+time)
  path=next((p for p in [name.with_suffix('.png'),name.with_suffix('.jpg')] if p.exists()),None)
  if not path:continue
  f=io.BytesIO()
  with Image.open(path) as im:im.convert('RGB').save(f,'JPEG',quality=93,optimize=True,subsampling=0)
  if id=='Terrace' and time=='Day':t='新布局'
  frames[t]='data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode('ascii')
 if frames:cards.append(dict(key=id,group=group,title=title,text=caption,route=route,floor=level,eye=altitude,frames=frames))
photo('Plan','地面','园区公共空间','主步道串起三座楼。北侧适合停留的草坪与廊架，和东侧沿街店铺前的两处浅水池，共用一套路面与边灯。','Lawn',0,'鸟瞰')
photo('Terrace','地面','街区前后对照','从取餐街上空看 A 座，保持同一机位与 15:54 的光照时刻。切换布局，对照左侧廊架和右侧水庭。','Grove',0,'鸟瞰')
photo('Park','地面','三座楼之间','从东端看主步道。A 口朝向商场北门，B 口与 C 口分别服务东、西两座塔楼。','A',0,'鸟瞰')
photo('Portal','地面','从商场到 A 口','从商场北门转向地铁，树池在转角退让。切换时间查看同一位置的入口灯带和导向字。','A',0)
photo('Axis','地面','下班时的主步道','入口之间保留连续的东西向步道。长椅面向步道，低灯沿花池边缘布置。','Grove',0)
photo('Grove','地面','西侧林下长廊','两列树冠形成第二层树荫。木格栅下的长椅靠边，保留向北的直行通道。','Grove',0)
photo('Deck','地面','中央草坪','朝阳面尽量留空，环形座席放在北缘。可以横穿草地，绕开林下的休息区。','Lawn',0)
photo('Rill','地面','东侧雨水花园','商场与临街店铺之间放了两处浅水池。沿岸留出石滩和开阔水面，中段设木桥。这张近景使用调整后的植丛。','B',0)
photo('Stairs','站内','C 口楼梯与扶梯','从站厅回望街面。步梯中途设两处休息平台，扶梯在旁边独立布置。','C',1)
photo('Passage','站内','闸机外的东西通道','从 C 口经过售票机和服务台，可直接去 A 口和 B 口。此处与付费区之间设玻璃护栏。','Bypass',1)
photo('Concourse','站内','付费区入口','进入中间的宽闸机，再向两侧转。两组下行楼梯共用一座岛式站台。','A',1)
photo('Transfer','站内','从站厅下到站台','两条楼梯背向布置。站厅和站台各自保留两侧的疏散空间。','A',1)
photo('Landing','站内','岛式站台','北侧停放六节车厢，车门与屏蔽门按同一间距排列。排队标线留出下客位置。','B',2)
cards.sort(key=lambda d:0 if d['key']=='Park' else 1)
if len(cards)==0:raise RuntimeError('Render at least one view.')
with (R/'Checks/Cameras_Visit.csv').open() as f:dist={r['Route']:r['Length'] for r in csv.DictReader(f)}
walk={key:dict(points=path,dist=dist[key],xy=round(sum(math.dist(a[:2],b[:2]) for a,b in zip(path,path[1:])),1)) for key,path in routes.items()}
data=dict(cards=cards,walk=walk,plans=[station_map(i) for i in range(3)])
target=Path(sys.argv[1]) if len(sys.argv)>1 else R/'Review.html'
target.write_text((R/'Review.template.html').read_text().replace('%%DATA%%',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
print('Review',len(cards),sum(len(c['frames']) for c in cards),target.stat().st_size)
