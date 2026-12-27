from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
q=json.loads((R/'Data/Surfaces.json').read_text())
x=['# 周边街区素材记录','', '本批新增 8 组 Poly Haven 材质，每组有 1K 颜色、粗糙度和 OpenGL 法线图。下表所列材质使用 [CC0](https://polyhaven.com/license)。项目自制模型、图形和场景沿用项目授权。','', '|材质|作者|使用位置|','|---|---|---|']
used=['草地','沿街砖墙','车行路面','清水混凝土','条形铺装','预制铺板','市集砖地','树池砾石']
tags=['grass_ground','brick_wall_005','asphalt_02','brushed_concrete','rectangular_paving','precast_stone_paving','brick_pavement_02','gravel_floor']
r={}
for k,mat in q.items():
 for name,source in mat['assets'].items():
  f=R/'Materials/surfaces'/name
  assert f.stat().st_size==source['size'] and hashlib.md5(f.read_bytes()).hexdigest()==source['md5']
  r[name]=hashlib.sha256(f.read_bytes()).hexdigest()
 x.append(f"|[{k}](https://polyhaven.com/a/{k})|{', '.join(mat['by'])}|{used[tags.index(k)]}|")
x+=['','下载地址、尺寸元数据和原始校验值见 [Surfaces.json](Data/Surfaces.json)。沿用的 Marble 01、Oak Veneer 01 和天光记录见 [P20 素材台账](../Park_20/Credits.md)。双语贴图用 Noto Sans CJK SC 生成，不分发字体文件。','']
(R/'Credits.md').write_text('\n'.join(x));(R/'Checks/Surfaces.json').write_text(json.dumps(r,indent=2))
print('Verified',len(r),'source files')
