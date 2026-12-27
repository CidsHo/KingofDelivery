"""Rebuild fifteen inspection tracks, add two metro destinations and relink the P16 master in a copy."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
review=Path(b.data.filepath).stem=='Junction16'
assert review or Path(b.data.filepath).stem=='Route1206'
if review:
 for filename,collection in [('A_review','KOD A'),('Lobby','P17 Lobby')]:
  with b.data.libraries.load(str(R/'Scenes'/f'{filename}.blend'),link=True) as (a,d):d.collections=[collection]
  s.collection.children.link(d.collections[0])
 b.context.view_layer.update()
old=json.loads((P/'Walks.json').read_text())
src=json.loads((R.parent/'Park_13/Journeys.json').read_text())
depart=[(-13.46,-18.62),(-13.46,-21.16),(-12.26,-21.16)]
suffix={
 '036':[( -12.26,-29.34),(4.92,-29.34),(4.92,-28.02),(4.92,-26.74),(3.594,-26.74),(3.594,-26.809)],
 '037':[(-12.26,-32.787),(-10.95,-32.787),(-9.897,-32.787),(-9.897,-33.45)],
 'Tea':[(-12.26,-33.70),(-13.65,-33.70),(-15.36,-33.70),(-15.36,-34.35)]}
end={'036':(3.594,-27.735,1.069),'037':(-9.082,-33.45,.831),'Tea':(-15.36,-35.30,1.036)}
def final(key):return [[x,y,46.8] for x,y in depart+suffix[key]]
tracks={('P15 Walk '+k):(pts[:-10]+final('036'),'036') for k,pts in old.items() if pts[-1][2]==46.8}
for k in suffix:
 name='S03-'+k
 tracks['Route '+name]=(src[name]['from']+final(k),k)
 if k!='036':
  n='P17 Metro '+('1207' if k=='037' else 'Pantry')
  o=camera(n[4:],(-26,4.33,-10.71),(-37.8,4.33,-10.71),20)
  tracks[n]=(old['Metro'][:-10]+final(k),k)
def fit(o,seq,key):
 if o.animation_data:o.animation_data_clear()
 o.rotation_euler.y=0.
 values=[0.]
 for a,q in zip(seq,seq[1:]):
  values.append(values[-1]+(.1 if a[:2]==q[:2] and a[2]!=q[2] else math.dist(a,q)))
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
    if i[:2]==k[:2] and i[2]!=k[2]:f.keyframe_points[t].interpolation='CONSTANT'
  f.extrapolation='CONSTANT';f.update()
 for j in range(3):bind('location',j,[(m,p[j]+1.53*(j==2)) for m,p in zip(values,seq)])
 yaw=[];pitch=[]
 for n,(i,j) in enumerate(zip(seq,seq[1:])):
  if i[:2]==j[:2]:continue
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
 if key=='036':pitch[-2]=(values[-2],1.14)
 bind('rotation_euler',0,pitch);bind('rotation_euler',2,yaw)
 return values
if review:
 tracks={k:p for k,p in tracks.items() if k.startswith('P17 Metro ') or k=='P15 Walk Metro'}
 camera('Walk from platform',(-26,4.33,-10.71),(-37.8,4.33,-10.71),20).name='P15 Walk Metro'
 t='P17 Gates to 1206'
 camera('Gates to 1206',(-12,-34,1.53),(-12,-22,1.53),21)
 tracks[t]=([[-12,-34,0],[-12,-21.17,0],[-13.46,-21.17,0],[-13.46,-18.62,0]]+final('036'),'036')
data={}
for name,(seq,key) in tracks.items():
 values=fit(s.objects[name],seq,key)
 data[name]={'metres':values,'path':seq,'target':end[key]}
(R/('Data/Inspect.json' if review else 'Data/Walks.json')).write_text(json.dumps(data,separators=(',',':')))
s.name='P17 Inspect' if review else 'P17 Park';s.frame_set(615);s.camera=s.objects['P15 Walk Metro']
for lib in b.data.libraries:
 if lib.parent:continue
 old=Path(b.path.abspath(lib.filepath)).resolve()
 dst=R/'Scenes'/old.name if not review and old.name in ('A.blend','Street.blend') else old
 assert dst.is_file()
 lib.filepath='//'+os.path.relpath(dst,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/('Scenes/Inspect.blend' if review else 'Scenes/Park.blend')),compress=True,relative_remap=False)
