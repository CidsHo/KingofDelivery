import bpy as b,os,json,math
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
records=[]
for stem in ('A_OF011_v01','A_OF011_v01_Spine','A_OF011_v01_LobbyStudy'):
 b.ops.wm.open_mainfile(filepath=str(R/'Source'/(stem+'.blend')))
 O=b.data.objects;s=b.context.scene
 a={'scene':stem,'missing':[i.name for i in b.data.images if i.filepath and not i.packed_file and not os.path.isfile(b.path.abspath(i.filepath))],'count':len(s.objects)}
 assert not a['missing']
 if 'LobbyStudy' in stem:
  x=sorted(o.location.x*100 for o in s.objects if o.name.startswith('Gate rail'))
  a['gate_gap_cm']=round(x[2]-x[1]-20.4,3)
  assert abs(a['gate_gap_cm']-143.6)<.001
 else:
  c=O['B01 | Layer controls']
  for v in [0,1]:
   c['B01_Text']=c['B01_Data']=float(v);c.update_tag();s.frame_set(s.frame_current)
   nodes=[n for m in b.data.materials if m.name.startswith('A11 ') and m.use_nodes for n in m.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY']
   assert nodes and all(n.inputs[1].default_value==v for n in nodes)
   a['switches_verified']=len(nodes)
  for v in (0,45,90):
   for o in s.objects:
    if o.name.startswith('Pivot '):
     o['angle']=float(v);o.update_tag();b.context.view_layer.update()
     assert abs(math.degrees(o.rotation_euler.z)-v-{'Studio':0,'Pantry':90,'Meeting':-90}[o.name.split()[1]])<.01
  tiles=[o for o in s.objects if o.name.startswith(('SM_KOD_A12_Tile','SM_KOD_A12_Traffic'))]
  centers={(round((o.matrix_world@Vector((.5,.5,0))).x*100),round((o.matrix_world@Vector((.5,.5,0))).y*100)) for o in tiles}
  assert len(centers)==len(tiles)==16
  a['floor_tile_count']=len(tiles)
  sill=O['SM_KOD_A11_Sill180_v01'];xyz=[sill.matrix_world@Vector(v) for v in sill.bound_box]
  a['sill_min_max_cm']=[[round(fn(x)*100,4) for x in zip(*xyz)] for fn in (min,max)]
  a['top_delta_cm']=round(100*(max(x.z for x in xyz)-tiles[0].location.z),4)
  assert abs(a['top_delta_cm'])<.01
  if 'Spine' not in stem:
   a['meeting_sign_cm']=[round(x*100,3) for x in O['SM_KOD_A11_Base33_P1'].location]
   a['meeting_sign_cm']=[round(x*100,3) for x in O['SM_KOD_A11_Base33_P1.001'].matrix_world@Vector((.165,.01,.075))]
   assert a['meeting_sign_cm']==[-1100,-3191,4838]
 records.append(a)
(R/'Checks/Reload.json').write_text(json.dumps(records,indent=2))
print(records)
