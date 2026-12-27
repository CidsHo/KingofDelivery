from mathutils import Vector as V
end={'036':(-8.453,-25.807,48.05),'037':(-.22,-37.4,47.6),'Tea':(-17.22,-34.7,47.82)}
old=json.loads((R/'Data/P17.json').read_text())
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
def camera(name,pos,aim,lens=22):
 d=b.data.cameras.new(name)
 d.lens=lens;d.clip_start=.027;d.clip_end=380
 o=b.data.objects.new(name,d);s.collection.objects.link(o)
 o.location=pos;o.rotation_euler=(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler()
 return o
def walk(name,track):
 p=track['path']
 key='Tea' if ('Tea' in name or 'Pantry' in name) else ('037' if '1207' in name or '037' in name else '036')
 i=next(i for i,v in enumerate(p) if v[2]>45);z=p[i-1][2]
 if z==0:
  seq=p[:next(i for i,v in enumerate(p) if v[2]==0 and v[0]==-12 and v[1]>=-40)]
  seq+=[[-12.6,-40,0],[-12.6,-36,0]]
 elif z<-9:seq=p[:i]
 elif 'EastPlatform' in name or 'Coffee' in name or 'Fire' in name:
  seq=p[:i-2]
  seq=[([x,-4.53,d] if y==-4.2 else [x,y,d])for x,y,d in seq]
  seq.append([-12.6,-23.97,z])
 else:
  seq=p[:i-3]+[[-18.72,-23.98,z],[-12.6,-23.98,z]]
 if z>=-6.12:seq+=[[-12.6,-20.4,z],[-16.27,-20.4,z]]
 seq+=[[-16.27,-20.4,46.8],[-12.6,-20.4,46.8],[-12.6,-23.796,46.8]]
 tail={'036':[[-7.57,-23.796],[-7.57,-25.783]],'037':[[-7.66,-23.796],[-7.66,-26.98],[-1.34,-26.98],[-1.34,-32.88],[1.78,-32.88],[1.78,-35.12]],'Tea':[[-12.6,-33.916],[-16.056,-33.916]]}
 seq.extend([x,y,46.8]for x,y in tail[key])
 seq=[a for i,a in enumerate(seq)if not i or a!=seq[i-1]]
 return seq,key
result={}
for name,track in old.items():
 seq,key=walk(name,track)
 o=s.objects.get(name) or camera(name,(0,0,0),(0,1,0))
 o.data.lens=21;o.data.sensor_width=36;o.data.shift_y=0
 v=fit(o,seq,key)
 result[name]={'path':seq,'metres':v,'target':end[key]}
(R/'Data/Walks.json').write_text(json.dumps(result,ensure_ascii=False))
shots=[
 ('Train',[-30.46,5.67,-10.71],[-27.74,2.91,-10.23],22),
 ('Stair',[-37.746,7.835,-10.71],[-28,7.835,-6.64],21),
 ('Exit',[-18.54,9.91,-4.59],[-18.58,1.28,-4.422],20),
 ('Mart',[-22.77,4.297,-4.59],[-25.92,-.23,-4.576],21),
 ('Cafe',[-14.959,4.382,-4.59],[-11.57,-.55,-4.44],20),
 ('Joint',[-18.76,2.14,-4.59],[-18.72,-7.05,-4.61],21),
 ('Spine',[-18.71,-5.36,-4.59],[-18.76,-16.67,-4.82],22),
 ('Bank',[-15.06,-24.55,-4.59],[-12.147,-18.97,-4.62],20),
 ('Lift',[-12.35,-21.564,-4.59],[-14.892,-17.27,-4.49],19),
 ('Ground',[-12.59,-35.35,1.53],[-13.55,-22.17,4.726],18),
 ('Gallery',[-19.22,-31.655,1.53],[-11.853,-24.62,3.382],19),
 ('Core',[-12.63,-23.197,1.53],[-12.638,-16.72,1.63],19),
 ('Void',[-16.13,-21.966,7.53],[-13.77,-32.6,3.82],21),
 ('Landing',[-13.745,-20.4,48.33],[-11.84,-23.58,48.2],21),
 ('Entry',[-10.316,-23.753,48.33],[-6.741,-24.34,48.047],21),
 ('Studio',[-7.712,-26.871,48.33],[.922,-24.124,48.071],22),
 ('Desk',[-5.136,-25.837,48.33],[-4.117,-24.154,47.769],28),
 ('Workshop',[-1.44,-19.922,48.33],[-5.895,-16.62,48.122],22),
 ('Order',[-7.335,-25.424,48.33],[-8.522,-25.799,48.035],26),
 ('Meeting',[2.58,-34.53,48.33],[-3.56,-37.56,48.28],20)]
for k,p,t,f in shots:camera('P19 '+k,p,t,f)
(R/'Data/Shots.json').write_text(json.dumps(shots))
s.camera=s.objects['P15 Walk Metro']
s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.engine='CYCLES';s.frame_set(615)
