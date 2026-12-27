"""Continuous 60 cm clearance is covered by overlapping boxes, sampled every 20 cm on a 4-neighbour grid. Run after audit.py."""
from pathlib import Path
import numpy as np,math,json,csv
from scipy.ndimage import binary_erosion, distance_transform_cdt
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
R=Path(__file__).resolve().parent
g=np.load(R/'Checks/Grid.npz')
X,Y,step=int(g['x']),int(g['y']),int(g['rate'])
mask=g['mask']
H,W=mask.shape
def point(p):return (int(round((p[1]-Y)*step)),int(round((p[0]-X)*step)))
def meter(p):return [round(p[1]/step+X,2),round(p[0]/step+Y,2)]
walk=np.zeros_like(mask)
for typ,x,y,u,v,z in list(csv.reader((R.parent/'Park_12/Ground/Walkable.csv').open(encoding='utf-8-sig')))[1:]:
 i,j=point([float(x),float(y)]);k,l=point([float(u),float(v)])
 walk[max(i,0):max(k+1,0),max(j,0):max(l+1,0)]=True
# Keep the grid away from occupied yards, closed building lots and the P05/R04 seam.
for key,typ,x,y,u,v,n in list(csv.reader((R.parent/'Park_04/Site/Lots.csv').open(encoding='utf-8-sig')))[1:]:
 i,j=point([int(x)/100,int(y)/100]);k,l=point([int(u)/100,int(v)/100])
 walk[i:k+1,j:l+1]=False
free=binary_erosion(walk,structure=np.ones((5,5),bool))&~mask
target=json.loads((R/'Gates.json').read_text())
anchors={k:point(v) for k,v in target.items()}
def access(t):
 a=point(t)
 for d in range(4):
  for i in range(-d,d+1):
   for j in range(-d,d+1):
    if (not i or not j) and free[a[0]+i,a[1]+j]:return (a[0]+i,a[1]+j)
 raise ValueError((t,'blocked',mask[a],walk[a]))
for k,p in target.items():
 if not free[anchors[k]]:
  print('Snap',k,p,mask[anchors[k]],flush=True)
  anchors[k]=access(p)
def assemble():
 ids=np.full((H,W),-1,dtype='i')
 ids[free]=np.arange(free.sum(),dtype='i')
 # Prefer a little lateral breathing room and stay on the straight side of obstacles.
 margin=distance_transform_cdt(free,metric='chessboard')
 h=free[:-1,:]&free[1:,:];v=free[:,:-1]&free[:,1:]
 a=np.concatenate((ids[:-1,:][h],ids[:,:-1][v]));z=np.concatenate((ids[1:,:][h],ids[:,1:][v]))
 w=np.concatenate((margin[:-1,:][h],margin[:,:-1][v]))
 weight=(10+np.maximum(0,6-w)*2).astype('f')
 n=int(free.sum())
 graph=csr_matrix((weight,(a,z)),shape=(n,n),dtype='f')
 dist,prev=dijkstra(graph,directed=False,indices=ids[anchors['A-S']],return_predecessors=True)
 back=np.argwhere(free)
 runs={}
 for k,pt in anchors.items():
  pos=ids[pt];path=[]
  if not np.isfinite(dist[pos]):
   print('Disconnected',k,pt)
   continue
  while pos>=0:
   p=meter(back[pos])
   if len(path)>1 and (p[0]==path[-1][0]==path[-2][0] or p[1]==path[-1][1]==path[-2][1]):path.pop()
   path.append(p);pos=prev[pos]
  runs[k]=path
 return runs
runs=assemble()
with (R/'Checks/Outdoor.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['From','GateX','GateY','To','Length_m','Parts','Band_cm','Snap_cm','Checked'])
 for key,p in runs.items():
  length=sum(math.dist(q,r) for q,r in zip(p,p[1:]))
  snap=round(math.dist(p[0],target[key])*100,1)
  w.writerow([key,*p[0],'A-S',round(length,2),max(0,len(p)-1),60,snap,'clear'])
  for a,c in zip(p,p[1:]):
   i,j=point(a);k,l=point(c)
   assert (i==k or j==l) and free[min(i,k):max(i,k)+1,min(j,l):max(j,l)+1].all()
(R/'Outdoor.json').write_text(json.dumps(runs,separators=(',',':'))+'\n')
print('Outdoor',len(runs),'gates on',int(free.sum()),'free samples. Summary ends at the exterior of each building.')
assert len(runs)==len(anchors)==43
