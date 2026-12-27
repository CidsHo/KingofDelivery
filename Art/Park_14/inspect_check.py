"""Read back Visit.blend. Verify timing, fonts, labels, projection, gate geometry, and reused plant meshes."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
import math,sys,csv,json
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from dimensions import flights,L,P
from routes import runs
s=b.context.scene
assert len(b.data.libraries)==3 and all(q.filepath.startswith('//') and not q.is_missing for q in b.data.libraries)
assert not any(o.is_missing for o in s.objects)
assert all(v.packed_file for v in b.data.images if v.source=='FILE')
assert all(v.packed_file for v in b.data.fonts if not v.filepath.startswith('<') and v.filepath)
assert sum(o.type=='LIGHT' and o.data.type=='SUN' for o in s.objects)==1
assert len([o for o in s.objects if o.get('Lot')])==34
trees=[o for o in s.objects if o.name.startswith('P14 Gardens Canopy')]
assert len(trees)==75 and len({o.data for o in trees})==4
letters=[o for o in s.objects if o.name.startswith('P14 ') and o.type=='FONT']
assert len(letters)==420
lex={r['Key']:r for r in csv.DictReader((R/'Type/Copy.csv').open())}
assert all(o.data.body==lex[o['Key']][o['Lang']] for o in letters)
sun=next(o.data for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN')
ctr=[s.objects['P14 '+q+' Switches'] for q in ['Rail','Gardens']]
with (R/'Checks/Inspect.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Minute','Sun','RailNight','GardensNight','Service','Text','Visible','Trees','TreeMeshes'])
 for frame in [0,120,615,1086,1290,1440]:
  s.frame_set(frame)
  for v in [0.,1.]:
   for c in ctr:c['Text']=v;c.update_tag()
   b.context.view_layer.update()
   n=sum(not o.hide_render for o in letters)
   assert n==420*v,(n,v)
   w.writerow([frame,round(sun.energy,4),*[round(c['Night'],4) for c in ctr],round(ctr[0]['Service'],4),int(v),n,len(trees),len(set(o.data for o in trees))])
s.frame_set(615)
dg=b.context.evaluated_depsgraph_get()
# Check the view to each glazed entrance fascia from the three building thresholds, not through a wall.
with (R/'Checks/Visibility.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Gate','FromX','FromY','Eye','FaceX','FaceY','FaceZ','Sight_m','First_hit'])
 for (name,x,y,k,_),origin in zip(flights,[(-12,-1),(29,14),(-61,14)]):
  a=V((*origin,1.53));target=V((x-1.79*k,y,3.206));ray=target-a
  hit,p,nn,ix,o,m=s.ray_cast(dg,a,ray.normalized(),distance=ray.length+.1)
  print(name,hit,o.name if hit else '',round((p-a).length,3),flush=True)
  w.writerow([name,*origin,1.53,round(target.x,4),y,3.206,round((p-a).length,3),o.name if hit else ''])
  assert hit and o.name.startswith('P14 Rail'),(name,hit,o)
with (R/'Checks/Itineraries.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Key','Start','End','XY_m','Descent_m','Ascent_m','Camera_m','Max_err_mm'])
 for k,pp in runs.items():
  o=s.objects['P14 Walk '+k];lens=[];mx=0
  for i in range(len(pp)):
   if i:lens.append(math.dist(pp[i-1],pp[i]))
   o['Walk_m']=sum(lens);o.update_tag();b.context.view_layer.update()
   p=V(pp[i]);p.z+=1.53
   e=(p-o.matrix_world.translation).length;mx=max(mx,e)
  descent=sum(max(0,a[2]-c[2]) for a,c in zip(pp,pp[1:]))
  asc=sum(max(0,c[2]-a[2]) for a,c in zip(pp,pp[1:]))
  w.writerow([k,*[' / '.join(str(round(y,3)) for y in p) for p in [pp[0],pp[-1]]],round(sum(math.dist(a[:2],c[:2]) for a,c in zip(pp,pp[1:])),2),round(descent,3),round(asc,3),round(sum(lens),3),round(mx*1000,4)])
  assert mx<.001
print('REOPEN PASS',len(letters),len(trees),flush=True)
