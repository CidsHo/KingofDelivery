import bpy as b,os,sys,json,math
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=b.context.scene;full=Path(b.data.filepath).stem=='Park'
b.context.preferences.filepaths.save_version=0
def link(path,k):
 with b.data.libraries.load(str(path),link=True,relative=False)as(a,d):
  assert k in a.collections,(path,k);d.collections=[k]
 s.collection.children.link(d.collections[0])

assert s.name=='P20 Park'
link(R/'Scenes/Retail.blend','P21 Retail')
from mathutils import Vector as V
exec(compile((R/"Source/handoff.py").read_text(),"handoff.py","exec"))
end={'036':(-8.453,-25.807,48.05),'037':(-.22,-37.4,47.6),'Tea':(-17.22,-34.7,47.82)}
old=json.loads((R.parent/'Park_20/Data/Walks.json').read_text())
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


for name,track in old.items():
 p=track['path']
 if [5.5,-40,0] not in p:continue
 i=p.index([5.5,-40,0]);q=p[:i]+[[6.61,-31.21,0],[6.61,-42.803,0],[0,-42.803,0]]+p[i+2:]
 k='037' if name.endswith('037')else 'Tea' if name.endswith('Tea')else '036'
 track['metres']=fit(s.objects[name],q,k);track['path']=q
runs=json.loads((R/'Data/Risers.json').read_text())
paths={'P21 South Stair':[[0,-54.12,0],[0,-42.803,0],[6.61,-42.803,0],[6.61,-34.041,0],[4.485,-34.041,0]]+runs[0]+[[2.592,-34.459,6],[4.485,-34.459,6]]+runs[1]+[[1.204,-34.696,10.8],[1.204,-32.405,10.8],[-3.561,-32.405,10.8],[-3.561,-31.603,10.8],[-20.605,-31.603,10.8]],
'P21 L2 Walk':[[2.592,-34.459,6],[-3.533,-34.459,6],[-3.533,-37.216,6],[-14.633,-37.216,6]],
'P21 Retail Walk':[[0,-54.12,0],[0,-42.803,0],[6.61,-42.803,0],[6.61,-31.21,0],[5.5,-25.2,0],[2.036,-25.2,0],[2.036,-20.2,0]]}
for name,seq in paths.items():
 o=b.data.objects.new(name,b.data.cameras.new(name));s.collection.objects.link(o);o.data.lens=20.5
 end[name]=V(seq[-1])+V((-.9,-1.4,1.611))
 old[name]=dict(path=seq,metres=fit(o,seq,name),target=list(end[name]))
(R/'Data/Walks.json').write_text(json.dumps(old,ensure_ascii=False))
s.name='P21 Park';s.camera=s.objects['P21 Facade'];s.frame_set(615)
for lib in b.data.libraries:
 if lib.parent:continue
 path=Path(b.path.abspath(lib.filepath)).resolve()
 if path.name in ['Street.blend','Mall.blend','Retail.blend']:path=R/'Scenes'/path.name
 assert path.is_file(),path
 lib.filepath='//'+os.path.relpath(path,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Park.blend'),relative_remap=False,compress=True)
print('MASTER',s.name,len(s.objects),len(old),[(c.name,c.hide_render)for c in s.collection.children])
