"""Roll up the new module catalog and check it against actual FBX, placements, and audits."""
from pathlib import Path
from collections import Counter
import json,csv,zipfile
CN = dict(i.split('=') for i in """
AmberCup=琥珀直壁杯 Back=封板与黄铜钉 BlueBowl=钴蓝釉碗 Bottle=软木塞玻璃瓶 BoxLow=横式礼盒 BoxTall=立式礼盒 BoxTea=方形茶礼盒 CardStand=可换货签 EndGrain=侧面收边 FloorRub=局部擦痕 FlutedPitcher=带把棱纹壶 Fold=条纹桌布 HandledCup=青釉把杯 Insert0=蓝灰背衬 Insert1=亚麻背衬 Insert2=深绿格栅背衬 Joinery=搁板五金 MoonBowl=白釉碗 OakTray=木质圆托 Olive=瓶插枝叶 Riser12=矮台 Riser22=中台 Riser32=高台 Shade=吊灯 Tambour=木格圆展桌 ThrownVase=拉坯花瓶 Tulip=烟灰高脚杯
Register=双语收银机 BarCloth=吧台擦巾 Boiler=热水机与滴水盘 Caddy=工具托盘 Cascade=垂枝 Citrus=果露压泵瓶 Cushion=绿靠垫 FruitJar=果干罐 Herb=盆栽枝叶 Honey=蜂蜜压泵瓶 HouseCup=店用杯 Inlay=柜边嵌条 Jasmine=茉莉茶罐 LinenPad=亚麻靠垫 Magazine=双列杯架 Oolong=乌龙茶罐 Panel=后架背板 Pot=陶盆 Pouch=牛皮纸补料袋 Press=卷膜封口机 Printer=票据打印机 Rail=茶架收边与灯带 Refill=浅色补料袋 Relief0=浅底植物浮雕 Relief1=深底植物浮雕 ServiceKit=检修盖与电源线 Stack15=高叠纸杯 Stack7=短叠纸杯 TeaJar=散茶罐 Tools=搅拌工具筒
""".split())
def read(p):
 with open(p,encoding='utf8') as f:return list(csv.DictReader(f))
def audit(p):return json.loads(Path('QA/'+p+'.json').read_text())
def write(p,h,a):
 with open(p+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h);w.writerows(a)
allrows=[];compare=[];members={};checks=[]
for k in ['S03','C01']:
 for v in ['v03','v04']:
  x=audit(k+'_'+v)
  for key,label in [('default','037' if k=='S03' else '玻璃与礼盒'),('ceramics','陶器架')]:
   if key in x:compare.append([k,v,label,*[x[key]['total'][q] for q in ['meshes','tris','material_slots']]])
 items=read(k+'_Catalog.csv')
 places=read(k+'_Layout.csv')
 fbxs=read('QA/'+k+'_FBX.csv')
 assert {a['mesh'] for a in items}=={a['mesh'] for a in fbxs}=={a['Mesh'] for a in places}
 for a in items:
  n=a['mesh'];label=CN[n.split('_')[-1]];p=[row for row in places if row['Mesh']==n];q=next(z for z in fbxs if z['mesh']==n)
  assert q['result']=='PASS' and a['tris']==q['triangles'] and int(a['instances'])==len(p)
  assert int(a['UV'])==int(q['UV']) and int(q['UV'])>=1
  members.setdefault(a['archive'],set()).add(a['file'])
  allrows.append([k,label,n,*[a[f] for f in ['Xcm','Ycm','Zcm','instances','tris','slots','UV','archive','file']],','.join(sorted(set(z['Controls'] or '固定' for z in p)))])
 checks.extend(fbxs)
 print(k,len(items),'meshes',len(places),'placements',max(float(z['max_error_cm']) for z in fbxs),'cm')
for arc,files in members.items():
 with zipfile.ZipFile(arc) as z:
  assert set(z.namelist())==files and z.testzip()==None
assert audit('C01_Check')['merchandise_contacts']==[] and audit('C01_Check')['missing']==[]
assert audit('S03_v04')['handoff_fixed']==[] and audit('Carry')['missing']==[]
assert all(row['Hits']=='0' for row in read('QA/Walk.csv'))
assert all(int(row['StaticHits'])==0 and int(row['FootVertices'])==int(row['Supported']) for row in read('QA/Handoff.csv'))
write('B_SH003_v04_Assets',['店铺','模块','网格','宽X cm','深Y cm','高Z cm','实例数','单件三角面','材质槽','UV套数','分件包','FBX','可见性'],allrows)
write('QA/Comparison',['店铺','版本','方案','显示网格数','三角面合计','材质槽合计'],compare)
print('PASS',len(checks),'FBX files')
