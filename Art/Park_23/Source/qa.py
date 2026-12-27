"""Public walking paths based on the Blender street scan. Distances in metres."""
import json,os,sys,subprocess,math
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_cdt
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('KOD_CACHE',R/'Cache'))
base=json.loads((R/'Data/Base.json').read_text());elements=json.loads((R/'Data/Elements.json').read_text())
a=np.fromfile(D/'map.bin','u1').reshape(3500,4500)
floor=(a&3)==1
yy,xx=np.ogrid[174.95:-175:-.1,-224.95:225:.1]
def rect(x,y,u,v):return np.s_[round((175-v)*10):round((175-y)*10),round((225+x)*10):round((225+u)*10)]
def idx(x,y):return int((175-y)*10),int((x+225)*10)
def trace(d,x,y,u,v):
 n=math.ceil(math.hypot(x-u,y-v)/.04)+1
 return d[((175-np.linspace(y,v,n))*10).astype('i'),((225+np.linspace(x,u,n))*10).astype('i')]
def assess(d,walk):
 return min(int(trace(d,*s,*t).min()) for s,t in zip(walk,walk[1:]))
def m(w):return round(sum(math.dist(s,t)for s,t in zip(w,w[1:])),2)
def clearance(d,w):return round(max(0,assess(d,w)-1)*.1,2)
raw=distance_transform_cdt(floor,metric='chessboard')
south=[t[:2]for t in json.loads((R.parent/'Park_21/Data/Walks.json').read_text())['P15 Walk South']['path'][:10]]
original=clearance(raw,south)
south=[[-20.96,-83.087]]+south[2:]
handover=dict(path=south,buffer=clearance(raw,south),metres=m(south),oldBuffer=original)
# Avoid paths through existing roofs, vehicle ramp and public lawns. Preserve the diagonal office entrance.
ok=floor&(xx>-172.8)&(xx<164.8)&(yy>-124.8)&(yy<148.8)
for k,b in base['sites'].items():
 if k!='A':ok[rect(*b)]=False
 else:
  ok[rect(-36,-52,12,-2)] &= (xx[:,1890:2370]+yy[1770:2270,:] < -62.18)
ok[rect(-44.18,-59.87,-36.62,-31)]=False
for j,b in enumerate(base['plots']):
 x,y,u,v=b
 if j==24:
  ok[rect(x,y,-145.58,v)]=False;x=-140.42
 if j==10:v=100.37
 if j==25:v=121.05
 ok[rect(x,y,u,v)]=False
# Separate carriageway and pavement. Routes have to use striped crossings.
traffic=(abs(xx+92)<7)|(abs(xx-76)<7)|(abs(yy+67)<7)|(abs(yy-61)<7)
cross={}
for k,(x,y,vertical)in base['crossings'].items():
 u,v=(7.3,2.68) if vertical else (2.68,7.3)
 traffic[rect(x-u,y-v,x+u,y+v)]=False
 ts=[]
 for z in np.arange(-2,2.01,.15):
  p,q=([[x-7.51,y+z],[x+7.51,y+z]]if vertical else [[x+z,y-7.51],[x+z,y+7.51]])
  ts.append((clearance(raw,[p,q]),-abs(z),p,q))
 r,_,p,q=max(ts)
 cross[k]=dict(path=np.round([p,q],2).tolist(),buffer=r)
d=distance_transform_cdt(ok&~traffic,metric='chessboard')
# Prefer wider gaps first. A 0.4 m centre buffer is allowed at a tight gate.
step=d[::2,::2]
weight=np.where(step>=5,1.+np.maximum(0,8.-step.astype(float))**2*.55+2.7/(np.maximum(step,5)-2),0.).astype('f')
weight[(a[::2,::2]&4)>0]*=1.33
W=2250
def near(pos,valid):
 x,y=pos;r,c=idx(x,y);r//=2;c//=2
 i,j=np.where(valid[r-18:r+19,c-18:c+19]);i+=r-18;j+=c-18
 if len(i)==0:raise ValueError('Unreachable '+str(pos))
 dd=np.hypot((j*2+.5)*.1-225-x,175-(i*2+.5)*.1-y);k=dd.argmin()
 return int(i[k]*W+j[k]),round(float(dd[k]),3)
def coords(n):
 i,j=divmod(int(n),W)
 return [round((j*2+.5)*.1-225,2),round(175-(i*2+.5)*.1,2)]
start=near([-27.5,-39.5],weight>0)[0]
parents=np.frombuffer(subprocess.check_output([str(sys.argv[1]),str(start)],input=weight.tobytes()),'i')
reachable=(parents>=0).reshape(weight.shape)
def follow(pos):
 n,delta=near(pos,reachable);w=[coords(n)]
 while n!=start:
  n=parents[n];w.append(coords(n))
 # String pulling, then test every segment independently on the full resolution raster.
 out=[w[0]];i=0
 while i<len(w)-1:
  j=i+1
  for l in list(range(i+3,min(i+280,len(w)),4))+[min(len(w)-1,i+280)]:
   if trace(d,*w[i],*w[l]).min()>=7:j=l
   else:break
  out.append(w[j]);i=j
 return out,delta
routes={};stubs={}
def add(key,p,prefix=None):
 w,delta=follow(p)
 if prefix:
  w=[prefix]+w
  stubs[key]=clearance(raw,w[:2])
 routes[key]=dict(path=w,snap=delta,metres=m(w),buffer=clearance(raw,w))
for k,box in base['entrances'].items():
 x,y,u,v=box;add(k,[(x+u)*.5,(v+y)*.5])
for key,b in elements['poi'].items():add(key,b['p'],b.get('inside'))
for key,pos in {'Pool':[120.54,-8.22],'Dock':[-65.15,-96.51],'Terrace':[-16.419,-107.713],'West bend':[-171.09,51.839],'East bend':[161.13,-69-7],'South bend':[-79.24,-122.794],'North bend':[93.046,147.8]}.items():add(key,pos)
# Residential and office approaches lead through their assigned gateway.
for k in base['sites']:
 if k+' gate' in routes:
  b=routes[k];b['path']=[b['path'][0]]+routes[k+' gate']['path']
  b.update(metres=m(b['path']),buffer=clearance(raw,b['path']))
junctions=[]
for vert in [False,True]:
 for u in ([-176,168] if vert else [-128,152]):
  for c in ([61,-67] if vert else [-92,76]):
   walk=[[u,c-8.31],[u,c+8.31]] if vert else [[c-8.31,u],[c+8.31,u]]
   junctions.append(dict(path=walk,buffer=clearance(raw,walk)))
print('Junction buffers',[row['buffer']for row in junctions])
# Routes from all four neighbourhoods, plaza to office door, inherited shop handover.
door=[-25,-37];link=[coords(start),door]
walks=dict(anchor=coords(start),threshold=dict(path=link,buffer=clearance(raw,link)),routes=routes,crossings=cross,prior=handover,junctions=junctions)
print('PATHS',len(routes),'CROSSINGS',len(cross),'S03',handover['buffer'],'THRESHOLD',walks['threshold'])
for k,b in routes.items():
 if b['snap']>.32 or b['buffer']<.30:print('approach',k,b['snap'],b['buffer'],b['path'][:2])
for k,b in cross.items():
 if b['buffer']<.30:print('cross',k,b)
print('min',min(r['buffer']for r in routes.values()),min(c['buffer']for c in cross.values()))
(R/'Data/Walks.json').write_text(json.dumps(walks,ensure_ascii=False,indent=1))

cams=json.loads((R/'Data/Cameras.json').read_text())
sites={key:round((int(raw[idx(*p[:2])])-1)*.1,2) for key,(p,*_)in cams.items() if p[2]<2}
def samples(path):return sum(math.ceil(math.dist(q,e)/.04)+1 for q,e in zip(path,path[1:]))
totals=dict(stops=len(routes),addresses=len(base['sites']),buffers={k:b['buffer']for k,b in routes.items()},cameras=sites,scanZ=[.205,2.04],cell=.1,observationStep=.04,maxSnap=max(v['snap']for v in routes.values()),crossingMinimum=min(r['buffer'] for r in cross.values()),junctionMinimum=min(r['buffer'] for r in junctions),approachSamples=sum(samples(r['path'])for r in routes.values()),smallestBuffer=min(v['buffer']for v in routes.values()),trees=len(elements['trees']),s03=handover,mainThreshold=walks['threshold'])
(R/'Checks/Public.json').write_text(json.dumps(totals,indent=1))
bounds=json.loads((D/'objects.json').read_text())
draw=[(n,p[:2],q[:2]) for n,c,p,q in bounds if n.startswith(('Belt/Neighbour','Belt/Works','park/22 East','Belt/Bike port','Belt/Pavilion','Belt/Transit shelter','Belt/Office Gate','Belt/Garden Gate','Belt/Court Gate','Belt/Shutter','Ground/P12 Tree','Ground/P12 Grove','Ground/P13 Court tree','Belt/Play court'))]
(R/'Data/Bounds.json').write_text(json.dumps(draw,ensure_ascii=False))
assert min(sites.values())>=.4 and totals['smallestBuffer']>=.4 and totals['maxSnap']<=.4 and handover['buffer']>=.4 and totals['crossingMinimum']>=.4 and totals['junctionMinimum']>=1.1
