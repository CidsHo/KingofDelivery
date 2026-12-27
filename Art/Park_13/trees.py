"""Second tree distance, with real twig and leaf geometry. Apply to the Ground work copy."""
from pathlib import Path
from mathutils import Vector as V
from math import cos,sin,pi,sqrt
import bpy as b, random,csv
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath).stem=='Ground'
pool={};rng=random.Random(1313)
def plant(origin,num):
 me=b.data.meshes.new('High canopy '+str(num))
 faces=[];ids=[];points=[]
 for ma in origin.materials:me.materials.append(ma)
 print('palette',[(j,q.name) for j,q in enumerate(me.materials)],flush=True)
 wood=next(j for j,q in enumerate(me.materials) if 'Bark' in q.name)
 leaf=[j for j,q in enumerate(me.materials) if 'Foliage' in q.name]
 def span(p,q,r0,r1,n):
  p=V(p);q=V(q);v=(q-p).normalized();a=v.orthogonal().normalized();w=v.cross(a)
  idx=len(points)
  for pos,r in [(p,r0),(q,r1)]:
   for j in range(n):points.append(pos+(cos(2*pi*j/n)*a+sin(2*pi*j/n)*w)*r*rng.uniform(.934,1.043))
  for j in range(n):faces.append((idx+j,idx+(j+1)%n,idx+n+(j+1)%n,idx+n+j));ids.append(wood)
 def shoot(p,shaded,outward):
  for j in range(19):
   a=j*2.4+outward;d=rng.uniform(.066,.447)
   c=V((d*cos(a),d*sin(a),rng.uniform(-.163,.146)))
   u=p+c
   v=V((cos(a),sin(a),rng.uniform(-1.12,.75)))*rng.uniform(.091,.176)
   w=V((-sin(a),cos(a),rng.uniform(-.61,.66)))*rng.uniform(.032,.068)
   i=len(points)
   points.extend([u-v,u+.019*V((0,0,1))+w,u+v,u-w])
   faces.append((i,i+3,i+2,i+1))
   ids.append(rng.choice(leaf[::2] if shaded else leaf[1:]) if j%4 else rng.choice(leaf))
 base=V((0,0,-.006));point=V((.057,.008,1.565));top=V((-.049,.032,3.223))
 span(base,point,.182,.141,12);span(point,top,.143,.112,11)
 for j in range(7):
  a=j*2.39+num
  span(V((.317*cos(a),.316*sin(a),-.079)),V((.055*cos(a),.059*sin(a),.47)),.094,.084,6)
 for i in range(12):
  a=i*2.39+num;length=1.505-.051*i
  branch=top+V((cos(a)*length*.426,sin(a)*length*.426,.399+i*.136))
  end=top+V((cos(a)*length,sin(a)*length,.733+i*.204))
  span(top-V((0,0,.385)),branch,.069,.041,7);span(branch,end,.041,.024,5)
  for j in range(8):
   angle=a+j*2.4
   sprout=end+V((.695*cos(angle),.695*sin(angle),.542+.426*sin(j*1.74)))
   span(branch.lerp(end,(j+2)*.106),sprout,.022,.009,4)
   for t in range(3):
    u=t*2.08+angle
    other=sprout+V((.35*cos(u),.35*sin(u),rng.uniform(-.209,.496)))
    span(sprout,other,.008,.002,3)
    shoot(other,other.z<5.2,u)
 me.from_pydata(points,[],faces);me.polygons.foreach_set('material_index',ids)
 return me
n=0
for o in list(s.objects):
 if o.type!='MESH' or not (o.data.name.startswith('Deciduous') or 'Deciduous' in o.data.name):continue
 k=o.data.name
 if k not in pool:pool[k]=plant(o.data,len(pool))
 o.data=pool[k];n+=1
assert n>20,n
with (R/'Checks/Trees.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['source','before','after','instances'])
 for k,me in pool.items():w.writerow([k,len(b.data.meshes[k].loop_triangles),len(me.loop_triangles),me.users])
print('Updated trees',n,flush=True)
b.context.preferences.filepaths.save_version=0
b.data.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
