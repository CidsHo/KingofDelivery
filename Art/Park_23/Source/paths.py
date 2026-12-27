"""In the local P23 master create metric camera drivers, leaving the 24-hour clock independent."""
import bpy as b,math,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];s=b.context.scene
assert s.name=='P23 Park'
b.context.preferences.filepaths.save_version=0
end={'036':(-8.453,-25.807,48.05)}

def fit(o,seq,key):
 if o.animation_data:o.animation_data_clear()
 o.rotation_euler.y=0.
 values=[0.]
 for a,q in zip(seq,seq[1:]):
  values.append(values[-1]+(.1 if abs(a[2]-q[2])>3 else math.dist(a,q)))
 o['Walk_m']=0.;o.id_properties_ui('Walk_m').update(min=0.,max=values[-1],precision=3,description='Metres along route • lift skips are 0.1 m')
 def bind(path,j,pairs):
  f=o.driver_add(path,j)
  for m in list(f.modifiers):f.modifiers.remove(m)
  d=f.driver;d.type='AVERAGE';v=d.variables.new();v.name='m';v.type='SINGLE_PROP'
  v.targets[0].id=o;v.targets[0].data_path='["Walk_m"]'
  f.keyframe_points.add(len(pairs))
  for q,co in zip(f.keyframe_points,pairs):q.co=co;q.interpolation='LINEAR'
  if path=='location':
   for t,(i,k) in enumerate(zip(seq,seq[1:])):
    if abs(i[2]-k[2])>3:f.keyframe_points[t].interpolation='CONSTANT'
  f.extrapolation='CONSTANT';f.update()
 for j in range(3):bind('location',j,[(m,p[j]+1.53*(j==2)) for m,p in zip(values,seq)])
 yaw=[];pitch=[]
 for n,(i,j) in enumerate(zip(seq,seq[1:])):
  if abs(i[2]-j[2])>3 or i[:2]==j[:2]:continue
  a=math.atan2(i[0]-j[0],j[1]-i[1])
  if yaw:a=yaw[-1][1]+math.remainder(a-yaw[-1][1],2*math.pi)
  k,l=values[n:n+2];e=min(.93,.39*(l-k))
  yaw.extend([(k+e,a),(l-e,a)])
 for n,m in enumerate(values):
  i,j=seq[max(0,n-3)],seq[min(n+3,len(seq)-1)]
  if abs(i[2]-j[2])>2:i=j
  pitch.append((m,1.49+.8*math.asin((j[2]-i[2])/max(.001,math.dist(i,j)))))
 e=end[key];x,y,z=seq[-1]
 a=math.atan2(x-e[0],e[1]-y)
 yaw=yaw[:-2];yaw.append((values[-1],yaw[-1][1]+math.remainder(a-yaw[-1][1],2*math.pi)))
 pitch[-1]=(values[-1],math.atan2(math.dist((x,y),e[:2]),1.53-e[2]))
 if key=="036":pitch[-2]=(values[-2],1.398)
 bind('rotation_euler',0,pitch);bind('rotation_euler',2,yaw)
 return values
# Drivers derived from the P21 camera rig. No Python expressions in the saved file.
group=b.data.collections.get('P22 | Approaches')
if not group:
 group=b.data.collections.new('P22 | Approaches');s.collection.children.link(group)
for o in list(group.objects):b.data.objects.remove(o,do_unlink=True)
walks=json.loads((R/'Data/Walks.json').read_text())
inside=json.loads((R.parent/'Park_21/Data/Walks.json').read_text())['P15 Walk South']['path'][9:]
tracks={}
for k,record in list(walks['routes'].items())+[('S03 counter',walks['prior'])]:
 p=record['path'] if k!='S03 counter' else record['path'][:-1]
 seq=[[x,y,0]for x,y in p]+inside
 name='P22 Walk '+k
 cam=b.data.cameras.new(name);cam.lens=20.6;cam.clip_start=.042;cam.clip_end=1700;cam.display_size=.153
 o=b.data.objects.new(name,cam);group.objects.link(o)
 values=fit(o,seq,'036')
 tracks[name]=dict(path=seq,metres=values,door=values[len(p)],total=values[-1])
 o['Office_door_m']=values[len(p)];o['Address']='A 1206';o['Eye_m']=1.53
# Keep inspection views aligned to their surveyed poses when route cameras are refreshed.
from mathutils import Vector
for key,(eye,target,lens,shift) in json.loads((R/'Data/Cameras.json').read_text()).items():
 o=s.objects['P23 '+key]
 o.data.lens=lens;o.data.shift_y=shift
 o.location=eye;o.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
s.frame_set(615);s.camera=s.objects['P23 West']
(R/'Data/Tracks.json').write_text(json.dumps(tracks,ensure_ascii=False))
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Park.blend'),compress=True,relative_remap=False)
print('P23_CAMERAS',len(tracks),flush=True)
