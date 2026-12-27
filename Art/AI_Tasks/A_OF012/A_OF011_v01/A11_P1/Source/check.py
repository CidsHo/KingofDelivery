import bpy as b, math,csv,json
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene;G=b.context.evaluated_depsgraph_get()
def table(path,header,rows):
 with open(R/path,'w',encoding='utf-8-sig') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def geom(o):
 ob=o.evaluated_get(G);me=ob.data
 return [ob.matrix_world@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]
def limit(pts):
 return [round(fn(v[i] for v in pts)*100,4) for i in range(3) for fn in [min,max]]
def tree(P,F):return BVHTree.FromPolygons(P,F)
def near(o,x,y,r):
 if o.type!='MESH' or o.hide_render or o.users_collection[0].hide_render:return False
 v=o.matrix_world.translation
 return abs(v.x-x)<r+o.dimensions.length/2 and abs(v.y-y)<r+o.dimensions.length/2 and abs(v.z-47.9)<1.1+o.dimensions.length/2
sw=[];summary={};paths={}
for k in ['Studio','Meeting','Pantry']:
 h=D.objects['Pivot '+k];C=h.location.copy();a=h['rest'];children=list(h.children)
 obs=[]
 for o in S.objects:
  if o in children or not near(o,C.x,C.y,1.1):continue
  P,F=geom(o);lo=limit(P)
  if lo[4]>4895 or lo[5]<4680.8 or lo[1]<100*C.x-101 or lo[0]>100*C.x+101 or lo[3]<100*C.y-101 or lo[2]>100*C.y+101:continue
  obs.append((o.name,tree(P,F)))
 handles=[];collisions=set()
 for o in children:
  P,F=geom(o);P=[h.matrix_world.inverted()@p for p in P];typ='Lever' if 'Lever' in o.name else 'Leaf'
  for j in range(91):
   m=Matrix.Rotation(math.radians(a+j),3,'Z')
   xyz=[m@p+C for p in P];bv=tree(xyz,F)
   hits=[name for name,t in obs if bv.overlap(t)];collisions.update(hits)
   if typ=='Lever':
    handles.append(limit(xyz));q=max(P,key=lambda v:v.x*v.x+v.y*v.y);pt=m@q+C
    paths.setdefault(k,[]).append([round(pt.x*100,4),round(pt.y*100,4)])
   sw.append([k,typ,j,*limit(xyz),'|'.join(hits) or 'clear'])
 summary[k]=dict(pivot=[round(v*100,3) for v in C],rest=a,obstacles=len(obs),intersections=sorted(collisions),handle_bounds=[(max if i%2 else min)(row[i] for row in handles) for i in range(6)])
 h.rotation_euler.z=math.radians(a+90)
print('SWEEP',summary,flush=True)
table('Checks/Sweep.csv','Door Part Degrees minX maxX minY maxY minZ maxZ Hits',sw)
(R/'Checks/Sweep.json').write_text(json.dumps(dict(doors=summary,leverTip=paths),indent=1))
b.context.view_layer.update()
# Flatten all faces overlapping the test height to vertical fences for 2D disk distance.
pts=[];faces=[];names=[];allp=[];allf=[]
for o in S.objects:
 if not near(o,-5,-28,13):continue
 P,F=geom(o);n=len(allp);allp.extend(P);allf.extend([tuple(n+i for i in f) for f in F])
 for f in F:
  pp=[P[i] for i in f]
  if max(p.z for p in pp)<46.81 or min(p.z for p in pp)>48.70:continue
  for u,v in zip(pp,pp[1:]+pp[:1]):
   if (u.xy-v.xy).length<.00001:continue
   n=len(pts);pts.extend([(p.x,p.y,t) for p,t in [(u,-1),(v,-1),(v,1),(u,1)]])
   faces.append((n,n+1,n+2,n+3));names.append(o.name)
dist=tree(pts,faces);solid=tree(allp,allf)
clear=[]
for name,start,end in [('Spine',(-1200,-2100),(-1200,-3500)),('East',(-1200,-2900),(506,-2900)),('Studio',(506,-2900),(506,-2710)),('Meeting',(-1200,-3260),(-1020,-3260)),('Pantry',(-1200,-3360),(-1410,-3360))]:
 a=V(start);d=V(end)-a;N=math.ceil(d.length/2);result=[]
 for i in range(N+1):
  x,y=a+d*(i/N);p,n,j,r=dist.find_nearest((x/100,y/100,0));margin=round(r*100-30,3)
  result.append([name,round(x,2),round(y,2),margin,names[j]])
 print(name,min(result,key=lambda x:x[3]),flush=True);clear+=result
table('Checks/Path.csv','Route X_cm Y_cm ExtraRadius_cm Nearest',clear)
sections=[]
for y in range(-3510,-2150):
 for z in (1,7,30,95,99,120,158,189):
  walls=[solid.ray_cast((-12,(y+.5)*.01,46.8+z*.01),(i,0,0),10)[3] for i in (-1,1)]
  if all(walls):sections.append([y+.5,z,*[round(i*100,2) for i in walls],round(sum(walls)*100,2)])
print('SECTION',min(sections,key=lambda r:r[-1]))
table('Checks/Sections.csv','Ycm Zcm West East Width', [min([i for i in sections if i[0]==y],key=lambda r:r[-1]) for y in sorted(set(r[0] for r in sections))])
seams=[]
for k,x,y,dx,dy in [('South',-1240,-2810,0,1),('Studio',506,-2810,0,1),('Meeting',-1100,-3260,1,0),('Pantry',-1300,-3360,-1,0)]:
 for u in [-.5,.5,5,9.5,10.5]:
  p=solid.ray_cast(((x+u*dx)/100,(y+u*dy)/100,47.1),(0,0,-1),1)[0]
  seams.append([k,u,round(p.z*100-4680,3) if p else 'none'])
print('SEAM',seams)
table('Checks/Seams.csv','Name Offset_cm Z_cm',seams)
# Verify controller isolation after file reload.
lights=[]
for t,v in [(600,-1),(1290,-1),(1290,0)]:
 c=D.objects['CTRL A12_1206'];c['override']=float(v);c.update_tag();S.frame_set(t);b.context.view_layer.update()
 for o in S.objects:
  if o.type=='LIGHT' and o.get('P05') in ['A12_Hall','A12_1206']:lights.append([t,v,o['P05'],o.name,round(o.data.energy,5)])
for zone in ['A12_Hall','A12_1206']:
 values=[[r[-1] for r in lights if r[:3]==[1290,v,zone]] for v in [-1,0]]
 print(zone,[sum(a) for a in values]);assert values[0]==values[1] if zone=='A12_Hall' else sum(values[0])>0 and not sum(values[1])
table('Checks/Lights.csv','Frame Override Zone Light Watts',lights)
table('Reuse.csv','Object Mesh Group X_cm Y_cm Z_cm Yaw_deg',[[o.name,o.data.name,o.users_collection[0].name,*[round(t*100,4) for t in o.matrix_world.translation],round(math.degrees(o.matrix_world.to_euler().z),3)] for o in S.objects if o.type=='MESH' and o.users_collection[0].name.startswith('A11') and not o.users_collection[0].hide_render])
print('UNPACKED',[i.name for i in D.images if i.source=='FILE' and not i.packed_file])
# Emissive surfaces are controlled independently of the rectangular lights.
emit=[]
for v in [-1,0]:
 ctrl=D.objects['CTRL A12_1206'];ctrl['override']=float(v);ctrl.update_tag();S.frame_set(1290);b.context.view_layer.update()
 for m in D.materials:
  if not m.use_nodes or ' A12_' not in m.name:continue
  shader=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if shader:emit.append([1290,v,m.name,round(shader.inputs['Emission Strength'].default_value,5)])
table('Checks/Emission.csv','Minute Override Material Strength',emit)
for minute,v,name,strength in emit:
 if v==0:
  if '1206' in name:assert strength==0
  else:assert [minute,-1,name,strength] in emit
# Confirm exact external print files equal their embedded copies after a standalone reload.
for p in (R/'Textures').glob('*.png'):
 im=D.images[p.name];assert im.packed_file and bytes(im.packed_file.data)==p.read_bytes(),p.name
print('Packed maps match all print sources')
