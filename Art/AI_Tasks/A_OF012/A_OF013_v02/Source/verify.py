"""Read the saved kit and inspect shading, triangle counts and position correspondence on FBX reimport."""
from pathlib import Path
import bpy,csv,numpy as np
R=Path(__file__).resolve().parents[1]
def array(items,prop='vector',k=3):
 v=np.empty(len(items)*k,dtype=np.float32)
 items.foreach_get(prop,v)
 assert np.isfinite(v).all()
 return v.reshape(-1,k)
def meshdata(ob):
 m=ob.data;m.calc_loop_triangles()
 pos=array(m.vertices,'co')
 n=array(m.corner_normals);assert len(n)>0
 uv=array(m.uv_layers.active.data,'uv',2)
 assert len(uv)==len(n) and len(m.polygons)
 return pos,len(m.loop_triangles),len(m.materials),float(np.linalg.norm(n,axis=1).min()),m.has_custom_normals
kit={o.name:meshdata(o) for o in bpy.context.scene.objects if o.asset_data}
assert len(kit)==22
bpy.ops.wm.read_factory_settings(use_empty=True)
rows=[]
for k,(a,t,s,unit,custom) in sorted(kit.items()):
 bpy.ops.import_scene.fbx(filepath=str(R/'FBX'/(k+'.fbx')),use_anim=False)
 ob,=bpy.context.selected_objects
 pos,tt,ss,unit2,custom2=meshdata(ob)
 # FBX import can distribute axis conversion or unit scale between mesh and object.
 world=pos@np.array(ob.matrix_world.to_3x3()).T+np.array(ob.matrix_world.translation)
 error=float(np.linalg.norm(a-world,axis=1).max()*100)
 result=(tt==t and s==ss and custom and custom2 and error<.002 and min(unit,unit2)>.995)
 rows.append([k,len(a),tt,ss,round(error,7),round(unit,6),round(unit2,6),custom,custom2,result])
 bpy.data.objects.remove(ob,do_unlink=True)
with (R/'Checks/Normals.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerow('Name Vertices Triangles Slots MaxXYZError_cm KitMinNormal FBXMinNormal KitCustom FBXCustom Pass'.split());writer.writerows(rows)
print('KIT CHECK',sum(r[-1] for r in rows),'of',len(rows))
assert all(r[-1] for r in rows)
