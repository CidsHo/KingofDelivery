"""Build a standalone donor for each district stream. Preserves original sources."""
from pathlib import Path
import sys,json,csv,math,re
import bpy as b
from mathutils import Vector as V
R=Path(__file__).resolve().parent
cfg=json.loads((R/'Sources.json').read_text())
b.context.preferences.filepaths.save_version=0
def curves(ctrl,prop,frames):
 if prop not in ctrl:return
 for m,v in frames:
  ctrl[prop]=float(v);ctrl.keyframe_insert(data_path='["'+prop+'"]',frame=m)
 for fc in ctrl.animation_data.action.fcurves:
  for p in fc.keyframe_points:p.interpolation='LINEAR'
def prep(tag):
 path=R.parent/cfg[tag]
 b.ops.wm.open_mainfile(filepath=str(path.resolve()),use_scripts=False)
 s=b.context.scene
 print('BEGIN',tag,len(s.objects),flush=True)
 b.context.preferences.filepaths.save_version=0
 s.frame_start=0;s.frame_end=1440
 s.frame_set(660)
 if tag=='Street':
  p=R.parent/'Park_12/Ground/Trim.py'
  exec(compile(p.read_text(),str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
  for c in list(s.collection.children):
   if c.name.startswith(('P08 | Proxy | 12','P08 | Proxy | Retail')):s.collection.children.unlink(c)
  print('OFFICE',[o.name for o in s.objects if o.name.startswith('A • ')],flush=True)
 if tag=='A':
  for c in list(s.collection.children):
   print('FLOOR',c.name,len(c.all_objects),flush=True)
   if c.name.startswith('P07 | Outlook'):s.collection.children.unlink(c)
  # Remove east skyline test objects, camera-only scenery, never the room hardware.
  dead=[]
  for o in s.objects:
   if o.type not in ('MESH','CURVE','FONT','LIGHT'):continue
   if o.type=='LIGHT' and o.data.type=='SUN':continue
   centre=o.matrix_world.translation if o.type=='LIGHT' else o.matrix_world@(sum((V(x) for x in o.bound_box),V())/8)
   if centre.x< -30.88 or centre.x>6.89 or centre.y<-43.14 or centre.y>-5.26 or centre.z<46.31 or centre.z>51:
    dead.append(o)
  print('Dropping',len(dead),[(o.name,tuple(round(v,2) for v in o.location)) for o in dead[:12]],flush=True)
  b.data.batch_remove(dead)
  with (R/'Checks/A_Text.csv').open('w',newline='') as f:
   w=csv.writer(f,lineterminator='\n');w.writerow(['layer','text'])
   for o in s.objects:
    if o.type=='FONT':w.writerow([o.name,o.data.body.replace('\n',' ')])
 if tag not in ['Street','Mall','A']:
  ctrl=s.objects['CTRL '+tag]
  curves(ctrl,'Night',[(0,1),(332,1),(426,0),(1040,0),(1095,.71),(1140,1),(1440,1)])
  public=tag in ['B','C','Ground','Edge','Props']
  curves(ctrl,'Interior',[(0,.39 if public else .07),(372,.39 if public else .07),(474,.84),(1030,.84),(1090,1),(1310,1),(1380,.39 if public else .07),(1440,.39 if public else .07)])
  curves(ctrl,'Sign',[(0,.37 if public else .03),(355,.37 if public else .03),(420,.16),(1010,.16),(1085,1),(1332,1),(1387,.37 if public else .03),(1440,.37 if public else .03)])
 # One clock environment and one master sun. All perspective cameras are re-created as local review cameras.
 outside=[]
 for o in list(s.objects):
  if o.type=='CAMERA' or (o.type=='LIGHT' and o.data.type=='SUN'):
   outside.append(o)
 b.data.batch_remove(outside)
 s.camera=None
 container=b.data.collections.new('KOD '+tag)
 for c in list(s.collection.children):
  container.children.link(c);s.collection.children.unlink(c)
 for o in list(s.collection.objects):
  container.objects.link(o);s.collection.objects.unlink(o)
 s.collection.children.link(container)
 s.frame_set(660);b.context.view_layer.update()
 b.data.orphans_purge(do_recursive=True)
 bad=[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file]
 bad.extend(i.name for i in b.data.fonts if i.filepath and not i.filepath.startswith('<') and not i.packed_file)
 assert not bad,bad
 assert not any(x.users_id for x in b.data.libraries)
 assert all(o.type!='LIGHT' or o.data.type!='SUN' for o in s.objects)
 # Uncompressed work copies avoid random seeks on thousands of individually compressed meshes.
 b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks'/(tag+'.blend')),compress=False)
 print('WROTE',tag,len(container.all_objects),flush=True)
for tag in sys.argv[sys.argv.index('--')+1:]:prep(tag)
