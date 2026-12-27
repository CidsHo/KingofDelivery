from pathlib import Path
R=Path(__file__).resolve().parent
exec(compile((R/'staging.py').read_text(),'staging.py','exec'))
from routes import runs
if s.name!='P15 Walk':runs={'Link':runs['Metro'][:runs['Metro'].index([-13.46,-18.62,-6.12])+1]}
def route(key,seq):
 o=cam('Walk '+key,seq[0],seq[-1])
 s0=[0.]
 for i,j in zip(seq,seq[1:]):s0.append(s0[-1]+(.1 if i[:2]==j[:2] and i[2]!=j[2] else math.dist(i,j)))
 o['Walk_m']=0.;o.id_properties_ui('Walk_m').update(min=0.,max=s0[-1],precision=3,description='Distance in metres. The scene clock is independent.')
 def bind(path,j,pairs):
  f=o.driver_add(path,j)
  for m in list(f.modifiers):f.modifiers.remove(m)
  d=f.driver;d.type='AVERAGE';v=d.variables.new();v.name='m';v.type='SINGLE_PROP'
  v.targets[0].id=o;v.targets[0].data_path='["Walk_m"]'
  f.keyframe_points.add(len(pairs))
  for q,co in zip(f.keyframe_points,pairs):q.co=co;q.interpolation='LINEAR'
  if path=='location':
   for t,(i,k) in enumerate(zip(seq,seq[1:])):
    if i[:2]==k[:2] and i[2]!=k[2]:f.keyframe_points[t].interpolation='CONSTANT'
  f.extrapolation='CONSTANT';f.update()
 for j in range(3):bind('location',j,[(m,p[j]+1.53*(j==2)) for m,p in zip(s0,seq)])
 yaw=[];pitch=[]
 for n,(i,j) in enumerate(zip(seq,seq[1:])):
  if i[:2]==j[:2]:continue
  a=math.atan2(i[0]-j[0],j[1]-i[1])
  if yaw:a=yaw[-1][1]+math.remainder(a-yaw[-1][1],2*math.pi)
  k,l=s0[n:n+2];e=min(.93,.39*(l-k))
  yaw.extend([(k+e,a),(l-e,a)])
 for n,m in enumerate(s0):
  i,j=seq[max(0,n-3)],seq[min(n+3,len(seq)-1)]
  if abs(i[2]-j[2])>2:i=j
  pitch.append((m,1.49+.8*math.asin((j[2]-i[2])/max(.001,math.dist(i,j)))))
 if seq[-1][2]==46.8:
  yaw[-1]=(s0[-1],yaw[-1][1]+math.remainder(2.626-yaw[-1][1],2*math.pi))
  pitch[-1]=(s0[-1],.923)
 bind('rotation_euler',0,pitch);bind('rotation_euler',2,yaw)
 return o,s0
cams={k:route(k,t) for k,t in runs.items()}
s.camera=s.objects['P15 Link'];s.render.resolution_x=1440;s.render.resolution_y=864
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
print('P15 Levels',len(b.data.libraries),'Objects',len(s.objects),flush=True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=Path(b.data.filepath).name=='Visit.blend')
