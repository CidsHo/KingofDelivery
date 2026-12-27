import bpy as b,os,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=Path(os.getenv('PH_ROOT',R/'Cache'))
b.context.preferences.filepaths.save_version=0
exec((R/'Source/skin.py').read_text())
group=Path(b.data.filepath).stem
sets={'Pedestrian slabs':('concrete_pavement_02',3.24,'aba49a',.78,.63),'Granite curb':('brushed_concrete_03',1.18,'969690',.81),'Park paths':('pavement_04',2.62,'998974',.86),'Aggregate asphalt':('worn_asphalt',3.02,'3b4142',.62,.68),'Bitumen seal':('flower_scattered_asphalt',2.6,'323434',.66,.64),'Edge courses':('brushed_concrete_03',1.87,'999592',.66),'Shell limestone':('concrete_panels',6.2,'d4cebd',.76,.58,True),'Limestone stucco':('plaster_grey_04',2.27,'c1b59d',.66,.63,True),'Grey fibre cement':('concrete_tile_facade',3.2,'827f76',.58,.53,True),'Light stone':('concrete_panels',4.95,'d8d0ba',.62,.59,True),'Old brick':('brick_wall_005',3.65,'9a6041',.68,.67,True),'Honed porcelain':('concrete_pavement_02',3.32,'b9b19d',.42,.3),'Paving':('concrete_pavement_02',2.99,'c2b9aa',.72,.64)}
applied=[]
for m in list(b.data.materials):
 k=m.name.removeprefix(group+' ')
 if k in sets and not m.library:photo(m,*sets[k]);applied.append(m.name)
 if k in ('Worn markings','Tactile','Galvanized steel','Bark','Anodised petrol','Anodised','Shadowed glass','Graphite','balcony panel','Pale oak','Smoked ash','Hydrant','Road yellow','Shutter bronze','Fascia opal'):
  patina(m,.33 if k=='Worn markings' else .21,12)
# Remove angular hedge stand-ins. Their real coordinates are consumed by the detail pass.
if group=='Edge':
 from mathutils import Vector
 points=[]
 for o in list(b.context.scene.objects):
  if o.type!='MESH' or ' Hedge 'not in o.name:continue
  pos=[o.matrix_world@Vector(p) for p in o.bound_box]
  points.append([o.name,*[round(float((min(axis)+max(axis))*.5),3) for axis in zip(*pos)],round(min(v.z for v in pos),3),round(o.dimensions.x,3)])
  b.data.objects.remove(o,do_unlink=True)
 (R/'Data/Hedges.json').write_text(json.dumps(points))
(R/'Checks'/(group+'Skin.json')).write_text(json.dumps(applied,indent=1))
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/(group+'.blend')),compress=True)
print('P23',group,applied)
