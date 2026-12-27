"""Install or refresh inspection cameras with an independent control, without disturbing the clock.
Load the main scene. Evaluate in Blender, or use the standalone CLI shown in README.
"""
import bpy as b,math,csv,sys,json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parent
s=b.context.scene
assert s.name=='KOD District'
s.frame_set(660)
assert not s.objects.get('Route S03-036'),'Use District.blend as the starting point'
ctl=b.data.collections.new('Routes from S03')
s.collection.children.link(ctl)
exec((R/'extra.py').read_text())
add(s,b.data.collections['Review'])
table=json.loads((R/'Journeys.json').read_text())
level=next((i for i in range(6,19) if s.objects.get('A %02dF'%i)),12)
def local(points):
 return [(x,y,z+1.53+((level-12)*3.6 if z==46.8 else 0)) for x,y,z in points]
def build(key):
 route=table[key]
 incoming,outgoing=local(route['from']),local(route['to'])
 pairs=[(0,incoming[0])]
 for i,leg in enumerate([incoming,outgoing]):
  if i:pairs.append((pairs[-1][0]+0.1,leg[0]))
  for a,c in zip(leg,leg[1:]):
   d=math.dist(a,c)
   if d>.0001:pairs.append((pairs[-1][0]+d,c))
 cam=b.data.cameras.new('Walk '+key);cam.lens=19.6;cam.clip_start=.035;cam.clip_end=1000
 o=b.data.objects.new('Route '+key,cam);ctl.objects.link(o)
 o['Walk_m']=0.;o.id_properties_ui('Walk_m').update(min=0.,max=pairs[-1][0],precision=3,description='Swipe from pickup through elevator cut to room')
 o['Lift_m']=round(sum(math.dist(a,c) for a,c in zip(incoming,incoming[1:])),3)
 o['To']=key.split('-')[-1] if key not in ('S03-036','S03-037') else '%02d0%d'%(level,6 if key.endswith('036') else 7)
 def bind(attr,j,points):
  fc=o.driver_add(attr,j)
  for m in list(fc.modifiers):fc.modifiers.remove(m)
  d=fc.driver;d.type='AVERAGE'
  v=d.variables.new();v.name='walk';v.type='SINGLE_PROP';v.targets[0].id=o;v.targets[0].data_path='["Walk_m"]'
  fc.keyframe_points.add(len(points))
  for p,(distance,value) in zip(fc.keyframe_points,points):
   p.co=(distance,value);p.interpolation='LINEAR' if abs(distance-o['Lift_m'])>.00025 else 'CONSTANT'
  fc.extrapolation='CONSTANT';fc.update()
 for j in range(3):bind('location',j,[(a,p[j]) for a,p in pairs])
 # Turn the gaze gradually on approach. The eye stays on the sampled clearance centreline.
 angles=[(0,math.pi)]
 for i,((m,a),(n,c)) in enumerate(zip(pairs,pairs[1:])):
  if abs(c[2]-a[2])>.01:continue
  yaw=math.atan2(a[0]-c[0],c[1]-a[1]);prev=angles[-1][1]
  while yaw-prev>math.pi:yaw-=2*math.pi
  while yaw-prev< -math.pi:yaw+=2*math.pi
  edge=min(.79,(n-m)*.34)
  if i and n-m>.003:angles.append((m+edge,yaw))
  angles.append((n-edge,yaw))
 angles.append((pairs[-1][0],angles[-1][1]))
 # Hold the current heading until the cut and face the exit on arrival.
 m=o['Lift_m']
 rev=next(v for t,v in angles if t>m)
 angles=sorted(angles+[(m,next(v for t,v in angles[::-1] if t<m)),(m+0.1,rev)])
 bind('rotation_euler',2,angles)
 bind('rotation_euler',0,[(0,1.05),(.42,1.21),(1.37,1.50),(pairs[-1][0]-.58,1.50),(pairs[-1][0],1.29)])
 return o,pairs
cams=[build(k) for k in ['S03-036','S03-037','S03-Tea','ML2_North','ML3_North','ML4_North','ML5_North']]
def check():
 logs=[]
 # Positions are checked on the evaluated transforms, including both sides of each vertical cut.
 for value in ['first','lift','upper','last','first']:
  checks=[]
  for o,pairs in cams:
   idx=next(i for i,(d,p) in enumerate(pairs) if abs(d-o['Lift_m'])<.0001)
   metres,loc=pairs[{'first':0,'lift':idx,'upper':idx+1,'last':-1}[value]]
   o['Walk_m']=metres;o.update_tag();checks.append((o,metres,loc))
  b.context.view_layer.update()
  for o,metres,loc in checks:
   error=(o.matrix_world.translation-V(loc)).length
   assert error<.003,(o.name,value,metres,loc,o.location[:],error)
   logs.append([o.name,value,round(metres,3),*[round(p,4) for p in o.matrix_world.translation],round(error*1000,4)])
 with (R/'Checks/CameraWalk.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['Camera','Stage','Metres','X','Y','Z','Error_mm']);w.writerows(logs[:-len(cams)])
 print('Route readback',len(cams),max(log[-1] for log in logs),flush=True)
if '--test-walk' in sys.argv:check()
s.camera=s.objects['P13 Vista']
if '--save-walk' in sys.argv:
 out=Path(b.data.filepath).parent/'Walk.blend'
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(out),relative_remap=True,compress=False)
