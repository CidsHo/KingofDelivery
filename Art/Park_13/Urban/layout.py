"""Fit street furniture after the initial assembled survey, keeping approach lanes open."""
from pathlib import Path
import numpy as np,math,json,csv
from scipy.ndimage import binary_erosion
R=Path(__file__).resolve().parents[1]
g=np.load(R/'Checks/Grid.npz')
X,Y,step=int(g['x']),int(g['y']),int(g['rate'])
mask=g['mask'];free=np.zeros_like(mask)
def rect(x,y,u,v,k=False):
 i,j=max(0,math.floor((y-Y)*step)),max(0,math.floor((x-X)*step))
 l,m=max(0,math.ceil((v-Y)*step)),max(0,math.ceil((u-X)*step))
 free[i:l+1,j:m+1]=k
for t,x,y,u,v,z in list(csv.reader((R.parent/'Park_12/Ground/Walkable.csv').open()))[1:]:
 if t!='Crossing':rect(float(x),float(y),float(u),float(v),True)
for lot,t,x,y,u,v,n in list(csv.reader((R.parent/'Park_04/Site/Lots.csv').open(encoding='utf-8-sig')))[1:]:
 rect(int(x)/100-1,int(y)/100-1,int(u)/100+1,int(v)/100+1)
free=binary_erosion(free,structure=np.ones((11,11),bool))&~mask
def lane(points):
 for a,c in zip(points,points[1:]):
  rect(min(a[0],c[0])-1,min(a[1],c[1])-1,max(a[0],c[0])+1,max(a[1],c[1])+1)
for q in json.loads((R/'Outdoor.json').read_text()).values():lane(q)
for q in json.loads((R/'Routes.json').read_text()).values():
 if q['z']==0:lane(q['pts'])
for n,x,y,z,*_ in list(csv.reader((R/'Cameras.csv').open()))[1:]:
 if float(z)<3:rect(float(x)-3,float(y)-3,float(x)+3,float(y)+3)
for x,y in ((-92,0),(76,0)):rect(x-11,-150,x+11,160)
for y in (-67,61):rect(-180,y-10,180,y+10)
for t,x,y,z,u,v,w,h in list(csv.reader((R.parent/'Park_12/Ground/Fixtures.csv').open()))[1:]:
 if t in ('Garden','Tree','Grove'):rect(float(u)-1,float(v)-1,float(w)+1,float(h)+1)
# Long self-contained planters with a slatted seat form small alignments on the diagonal from south to north.
points=[]
def site(x,y,vert,tree):
 w,d=(1.25,3.18) if vert else (3.18,1.25)
 if x-w<X or y-d<Y or x+w>158 or y+d>130:return False
 if not free[math.floor((y-d-Y)*step):math.ceil((y+d-Y)*step)+1,math.floor((x-w-X)*step):math.ceil((x+w-X)*step)+1].all():return False
 if any(math.hypot(a[0]-x,a[1]-y)<10.3 for a in points):return False
 points.append([x,y,int(vert),int(tree)])
 return True
for a,c in [(0,0),(1,2),(-1,-2),(2,0),(-2,0),(0,4)]:
 for x in [-157,-131,-112,-76,-58,-39,-23,-12,1,17,30,45,61,84,99,113,130,147]:
  for y in [-103,-84,-51,-37,-24,-6,6,22,37,48,74,91,108,119]:
   if len(points)>=108:break
   if (x+a)**2+(y+c)**2>110**2 and (x+y)%3:continue
   for vert in [abs(x)%2,1-abs(x)%2]:
    if site(x+a,y+c,vert,(x-y)%4!=0):break
print('beds',len(points),'trees',sum(q[-1] for q in points))
with (R/'Urban/Placement.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['X','Y','Rotate90','Canopy']);w.writerows(points)
