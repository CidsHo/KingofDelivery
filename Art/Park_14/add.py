"""Install both additions in a fresh copy of the P13 Walk or Street assembly."""
from pathlib import Path
import bpy as b,sys,math,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from routes import runs
s=b.context.scene
assert Path(b.data.filepath).parent in (R/'Scenes',R/'Inspect')
if Path(b.data.filepath).name=='Visit.blend':
 assert len([x for x in s.objects if x.get('Lot')])==34
 s.name='P14 Inspect';s.frame_start=0;s.frame_end=1440
 ctrl=s.objects['CTRL Proxy']
 for t,u in [(0,1),(335,1),(435,0),(1005,0),(1107,1),(1440,1)]:
  ctrl['Night']=float(u);ctrl.keyframe_insert(data_path='["Night"]',frame=t)
 for fc in ctrl.animation_data.action.fcurves:
  for p in fc.keyframe_points:p.interpolation='LINEAR'
 s.cycles.samples=12;s.cycles.max_bounces=4
 c=b.data.collections.new('Level Ground');s.collection.children.link(c)
 with b.data.libraries.load(str(R/'Blocks/Ground.blend'),link=True,relative=True) as (a,d):d.collections=list(a.collections)
 sub={i for q in d.collections for i in q.children}
 for q in d.collections:
  if q not in sub:c.children.link(q)
 assert len(c.all_objects)>740

assert not s.objects.get('P14 Rail Switches')
for key in ['Rail','Gardens']:
 c=b.data.collections.new('Level '+key);s.collection.children.link(c)
 with b.data.libraries.load(str(R/'Blocks'/(key+'.blend')),link=True,relative=True) as (a,d):d.collections=['KOD '+key]
 c.children.link(d.collections[0])
c=b.data.collections.new('P14 Visit');s.collection.children.link(c)
def cam(key,at,aim,lens=20,shift=0.):
 d=b.data.cameras.new('P14 '+key);d.lens=lens;d.shift_y=shift;d.clip_start=.03;d.clip_end=1200
 o=b.data.objects.new(d.name,d);c.objects.link(o)
 o.location=at;o.rotation_euler=(V(aim)-V(at)).to_track_quat('-Z','Y').to_euler()
 return o
cam('Park',(56,6,60),(-10,8,0),28)
cam('Plan',(-12,5,163),(-12,7,0),34)
cam('Portal',(-14.372,6.845,1.53),(-9.1,3.665,1.79),19.8,.072)
cam('Gate',(-14.29,-.431,1.53),(-8.22,3.731,1.85),19.6,.069)
cam('Axis',(-13.42,7.526,1.53),(20,7.49,2.6),23.6,.11)
cam('Grove',(-34.101,14.5,1.53),(-34.101,25,1.736),21,.061)
cam('Deck',(-6.3,19.051,1.53),(-1.58,35,2.06),22,.11)
cam('Rill',(19.96,-50.64,1.53),(28.716,-40.333,.991),20,.025)
cam('River',(19.01,-40.219,1.53),(31.3,-40.219,1.37),19,.065)
cam('North',(30.47,7.61,1.53),(25.711,11.11,1.715),20,.11)
cam('West',(-62.87,6.92,1.53),(-56.706,3.891,1.8),21,.12)
def route(key,seq):
 o=cam('Walk '+key,seq[0],seq[-1])
 s0=[0.]
 for i,j in zip(seq,seq[1:]):s0.append(s0[-1]+math.dist(i,j))
 o['Walk_m']=0.;o.id_properties_ui('Walk_m').update(min=0.,max=s0[-1],precision=3,description='Distance in metres. The scene clock is independent.')
 def bind(path,j,pairs):
  f=o.driver_add(path,j)
  for m in list(f.modifiers):f.modifiers.remove(m)
  d=f.driver;d.type='AVERAGE';v=d.variables.new();v.name='m';v.type='SINGLE_PROP'
  v.targets[0].id=o;v.targets[0].data_path='["Walk_m"]'
  f.keyframe_points.add(len(pairs))
  for q,co in zip(f.keyframe_points,pairs):q.co=co;q.interpolation='LINEAR'
  f.extrapolation='CONSTANT';f.update()
 for j in range(3):bind('location',j,[(m,p[j]+1.53*(j==2)) for m,p in zip(s0,seq)])
 yaw=[];pitch=[]
 for n,(i,j) in enumerate(zip(seq,seq[1:])):
  a=math.atan2(i[0]-j[0],j[1]-i[1])
  if yaw:a=yaw[-1][1]+math.remainder(a-yaw[-1][1],2*math.pi)
  k,l=s0[n:n+2];e=min(.93,.39*(l-k))
  yaw.extend([(k+e,a),(l-e,a)])
 for n,m in enumerate(s0):
  i,j=seq[max(0,n-3)],seq[min(n+3,len(seq)-1)]
  pitch.append((m,1.49+.88*math.asin((j[2]-i[2])/max(.001,math.dist(i,j)))))
 bind('rotation_euler',0,pitch);bind('rotation_euler',2,yaw)
 return o,s0
cams={k:route(k,t) for k,t in runs.items()}
s.camera=s.objects['P14 Park'];s.render.resolution_x=1440;s.render.resolution_y=864
s.frame_set(615)
out=[]
for f in [0,.25,.5,.75,1.,0.]:
 for k,(o,zs) in cams.items():
  o['Walk_m']=zs[round((len(zs)-1)*f)];o.update_tag()
 b.context.view_layer.update()
 for k,(o,zs) in cams.items():
  v=V(runs[k][round((len(zs)-1)*f)]);v.z+=1.53;err=(o.matrix_world.translation-v).length
  assert err<.002,(o,k,f,err)
  out.append([k,round(o['Walk_m'],3),round(zs[-1],2),round(err*1000,4)])
with (R/'Checks'/('Cameras_'+Path(b.data.filepath).stem+'.csv')).open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['Route','Metres','Length','Error_mm']);w.writerows(out[:-len(cams)])
assert all(q.filepath.startswith('//') for q in b.data.libraries)
print('P14 Levels',len(b.data.libraries),'Objects',len(s.objects),flush=True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=Path(b.data.filepath).name=='Visit.blend')
