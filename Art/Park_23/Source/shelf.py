"""Build an offline, searchable contact sheet from the actual scene library and use counts."""
from pathlib import Path
import base64,csv,json,re
from collections import defaultdict,Counter
R=Path(__file__).resolve().parents[1]
def load(name):return json.loads((R/name).read_text())
def rows(file):return csv.DictReader((R/file).open(encoding='utf-8-sig'))
info=load('Data/Assets.json')
atlas={r['id']:r for r in load('Parts/Atlas.json')}
groups=defaultdict(Counter)
for row in rows('Data/Placed.csv'):groups[row['Mesh']][row['Group']]+=1
zh={'01 Street':'街道设施','02 Merchandise':'店内与花材','03 Equipment':'后勤用品','04 Produce':'果蔬与烘焙','05 Planting':'园艺与绿化'}
areas=dict(Parcel='邻里驿站',Read='街角书屋',Fresh='果蔬铺',Cafe='松间咖啡',Ride='单车服务',Garden='花木集',Desk='商务服务',Civic='公共设施',Softscape='景观与外摆',Facades='街铺与楼体')
names=dict(line.split('|')for line in """Air slot|进风百叶
Bottle|零售瓶
Condenser|空调外机
Cover|检修井盖
Dosing grinder|咖啡磨豆机
Gully|排水篦子
Intercom|门禁对讲机
Leaf|落叶
Lidded cup|外带杯
Pinch pouch|封口袋
Potting stand|分层花架
Ribbed pot|罗纹花盆
Rose|玫瑰花冠
Spine|书本
Supply louver|送风百叶
Tactile panel|盲道铺板
Takeout|取餐袋
Timber baffle|木格栅
Two tier case|双层糕点柜
bananas|香蕉
binder_notebook|活页本
cardboard_box_01|快递纸箱
carrot_cake|胡萝卜蛋糕
croissant|可颂
flower_heliophila|蓝花
flower_ursinia|菊科花丛
food_apple_01|苹果
grass_medium_01|草丛
hamburger_buns|圆面包
lemon|柠檬
metal_toolbox|金属工具箱
office_notepads|办公便签
periwinkle_plant|长春花
plastic_crate_01|小周转筐
plastic_crate_02|大周转筐
potted_plant_01|高盆绿植
potted_plant_02|阔叶盆栽
potted_plant_04|小盆栽
shrub_02|灌木
shrub_03|低矮灌木
spray_paint_bottles|喷罐
strawberry_chocolate_cake|草莓巧克力蛋糕
sweet_potato|红薯
trashbag|垃圾袋
utility_box_02|配电箱
watering_can_metal_01|金属洒水壶""".splitlines())
mid=load('Parts/Mid.json')
items=[]
for row in rows('Parts/Index.csv'):
 key=row['Name'];meta=atlas[key];n=key.removeprefix('SM_P23_')
 stem=info[n]['source'] if n in info else re.sub(r' [0-9]+$','',n)
 label=names[stem]+(' · '+n[len(stem)+1:] if stem!=n else '')
 if n=='office_notepads_4':label='平面便签'
 counts={areas[k]:v for k,v in groups[n].items()}
 refs=sum(counts.values());assert refs==int(row['Instances'])
 xyz=[round(float(row[k])*1000) for k in ['Width_m','Depth_m','Height_m']]
 items.append(dict(**meta,mid=mid.get(key,{}).get('lod1',0),title=label,category=zh[row['Category']],size=xyz,count=refs,parts=counts,src=row['Source'],file=info.get(n,{}).get('library','Fittings')+'.blend'))
assert len(items)==len(atlas)==len(groups)==87 and sum(i['count'] for i in items)==3445
sheet=(R/'Source/Shelf.html.in').read_text().replace('__ATLAS__',base64.b64encode((R/'Parts/Atlas.jpg').read_bytes()).decode()).replace('__ITEMS__',json.dumps(items,ensure_ascii=False))
(R/'Shelf.html').write_text(sheet)
print('Catalogue',len(items),'unique tris',sum(q['triangles']for q in items),'expanded tris',sum(q['triangles']*q['count']for q in items))
print('Largest expanded groups',sorted(((r['triangles']*r['count'],r['id'])for r in items),reverse=True)[:5])
