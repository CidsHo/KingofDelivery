from pathlib import Path
from PIL import Image
import csv
R=Path(__file__).resolve().parents[1]
def read(k):
 with open(R/('A_OF012_v01_'+k+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
assets=read('Catalog');maps=read('Materials')
with open(R/'A_OF012_v01_Textures.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['PNG','Width','Height','Space','Usage','Materials'])
 for p in sorted((R/'Textures').glob('*.png')):
  t=str(p.relative_to(R));m=[a for a in maps if a['Texture']==t]
  w.writerow([t,*Image.open(p).size,m[0]['Space'],m[0]['Usage'],' | '.join(a['Material'] for a in m)])
path=R/'RETURN.md'
header='|---|---|---|---|---|---|'
s=path.read_text().split(header)[0]+header+'\n'
for a in assets:
 k=a['Asset'].split('_')[3];d=' × '.join('%g'%float(a[x+'_cm']) for x in 'XYZ')
 p='左下 · +X 展开';v='材质'
 if k in ['LiftFrame','CallPanel','Level','Route'] or k.startswith('Room') or k=='Directory':p='安装点 · 正面 −Y';v='显示图' if k!='CallPanel' else '面板'
 if k in ['Up','Down','Lever']:p='按钮或转轴中心 · −Y';v='独立操作件'
 if k in ['Ceiling','CeilingLightBay','Vent','Luminaire']:p='下表面基准 · 朝 −Z';v='灯具或面层'
 if k=='DoorLeaf':p='铰链侧底边 · 绕 Z';v='木饰面'
 if k=='LiftLeaf':p='左下 · 沿 X';v='独立门片'
 if k in ('Tile','Traffic'):p='完成面角点 · 朝 +Z';v='粗糙度'
 if k=='Sill':p='前缘左下 · 朝 +Z';v='槽轨'
 if k=='Bench':p='底角 · 座面朝 −Y';v='织物'
 s+=f"|{a['Asset']}|[FBX]({a['Path']})|{d}|{p}|{a['Tris']} / {a['Slots']}|{v}|\n"
s+='''
## 共享尺寸的改动

|对象|基准值|本次值|原因|影响的任务|
|---|---|---|---|---|
|房间、梯面、呼梯盒、目录、门牌|任务卡规定值|不变|保留安装接口|A、D|
|侧门框|100 × 10 × 220|洞内框不变，含压边 104 × 11.3 × 222|盖住抹灰边缘，不缩洞|A 内部，沿墙每侧多占 2 cm|
|侧门扇|90 × 4 × 214|门芯不变，含视窗压条深 4.55|门扇外加五金|A 内部|
|地板与吊顶|200 × 200 模块|同一模数，面砖 100 × 100、顶板 50 × 50|单独替换饰面与灯位|A 内部|

## 重建与复核

以下命令从交付目录执行。重建会覆盖同名输出，建议先复制目录。通常直接打开 blend 即可。贴图生成使用 Python、NumPy、SciPy 和 Pillow。渲染由 Blender Cycles 完成，保留原始 PNG，评审图用 Intel Open Image Denoise（Python 包 oidn 0.2.1）降噪，后缀为 _Clean。正式渲染启动后将梯框与呼梯盒不可见背板内收，以精确符合目录厚度，外露表面和相机未变。

```bash
python Source/A_OF012_v01_maps.py
blender -b Reference/Reference.blend -P Source/A_OF012_v01_build.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_organize.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_export.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_verify.py
python Source/A_OF012_v01_route.py
python Source/A_OF012_v01_index.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_render.py -- 100 14 1 2 3 4
python Source/A_OF012_v01_denoise.py Previews/A_OF012_v01_Eye[1-4].png
```
'''
path.write_text(s)
