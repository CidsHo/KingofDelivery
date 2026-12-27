from pathlib import Path
import bpy as b,csv
from mathutils import Vector
R=Path(__file__).resolve().parents[1];D=b.data
def report(n,h):
 f=open(R/'Checks'/(n+'.csv'),'w',encoding='utf-8-sig');files.append(f);w=csv.writer(f,lineterminator='\n');w.writerow(h.split());return w.writerow
files=[]
write=report('Placement','Station LOD Load Center_cm Width Depth Height Supported BottomGap_cm RimMin_cm ZoneMinXY_cm DoorSweepXGap_cm')
sweep=list(csv.DictReader(open(R.parents[1]/'A_OF012/A_OF011_v01/A11_P1/Checks/Sweep.csv',encoding='utf-8-sig')))
door=min(float(d['minX']) for d in sweep if d['Door']=='Studio')
for c in D.collections:c.hide_viewport=False
b.context.view_layer.update()
for c in D.collections:
 if not c.name.startswith(('04 |','06 |')):continue
 for root in c.objects:
  if 'Load' not in root:continue
  x,y,z=root.location;office=c.name.startswith('06')
  station='1206' if office and x>0 else '1207' if office else 'B'
  top=D.objects[{'B':'Stone top','1206':'Credenza top','1207':'Boardroom table'}[station]]
  pts=[o.matrix_world@v.co for o in root.children if o.type=='MESH' for v in o.data.vertices]
  local=[root.matrix_world.inverted()@v for v in pts]
  dims=[(max(v[i] for v in local)-min(v[i] for v in local))*100 for i in range(3)]
  dz=min(v.z for v in pts)-top.location.z-top.dimensions.z/2
  rim=min(top.dimensions[i]/2-abs(v[i]-top.location[i]) for v in pts for i in range(2))
  zone=min((.30,.25)[i]-abs(v[i]-(2.5,4.04)[i]) for v in pts for i in range(2)) if not office else min((.17,.11)[i]-abs(v[i]) for v in local for i in range(2))
  feet=[v for v in pts if v.z-z<.00001]
  assert feet and abs(dz)<.00001 and rim>0 and zone>0 and dims[2]<45
  for v in feet:
   assert top.ray_cast(v-top.location+Vector((0,0,.001)),(0,0,-1),distance=.00102)[0]
  gap=door-100*max(v.x for v in pts) if station=='1206' else None
  assert gap is None or gap>40
  write([station,'Near' if 'Near' in c.name else 'Lite',root['Load'],' '.join(str(round(t*100,2)) for t in root.location),*[round(t,4) for t in dims],len(feet),round(dz*100,5),round(rim*100,4),round(zone*100,4),round(gap,3) if gap else ''])
tex=report('Textures','Blend Material Image Width Height ColorSpace Packed Path')
for p in sorted(R.glob('*.blend')):
 b.ops.wm.open_mainfile(filepath=str(p))
 for m in D.materials:
  if not m.use_nodes:continue
  for n in m.node_tree.nodes:
   if n.type!='TEX_IMAGE' or not n.image:continue
   i=n.image;f=Path(b.path.abspath(i.filepath))
   if not f.exists() or not i.packed_file or f.read_bytes()!=i.packed_file.data:print('CHECK',p.name,i.name,i.filepath,bool(i.packed_file))
   if m.name.startswith('M_CDL_'):tex([p.name,m.name,i.name,*i.size,i.colorspace_settings.name,bool(i.packed_file),i.filepath])
write=report('Catalog','FBX Width_cm Depth_cm Height_cm Origin_cm Triangles Saved_pct UV Slots Materials BottomVertices')
base={}
for p in sorted((R.parent/'C_Delivery_v01/FBX').glob('*.fbx'))+sorted((R/'FBX').glob('*.fbx')):
 b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.fbx(filepath=str(p),use_image_search=False)
 o,=b.context.selected_objects;me=o.data;pts=[o.matrix_world@v.co for v in me.vertices]
 dims=[(max(v[i] for v in pts)-min(v[i] for v in pts))*100 for i in range(3)]
 k=p.name.split('_')[3];nt=sum(len(q.vertices)-2 for q in me.polygons);slots=[m.name.split('_')[2] for m in me.materials]
 if k not in base:base[k]=dims,nt,slots
 write([str(p.relative_to(R.parent)),*[round(v,4) for v in dims],' '.join(str(round(v*100,4)) for v in o.location),nt,round(100-100*nt/base[k][1],2),me.uv_layers[0].name,len(slots),' '.join(slots),sum(abs(v.z)<.00001 for v in pts)])
 files[-1].flush()
 assert o.location.length<.00001 and abs(min(v.z for v in pts))<.00001 and max(abs(a-h) for a,h in zip(dims,base[k][0]))<.02 and slots==base[k][2] and len(me.uv_layers[0].data)==len(me.loops),p
for f in files:f.close()
