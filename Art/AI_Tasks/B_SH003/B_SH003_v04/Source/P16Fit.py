"""Read-only FBX cross-check. Supply Art/Components/FBX/Bay120_v01.fbx after -- ."""
import bpy as b,csv,sys,hashlib,tempfile,zipfile
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
b.ops.wm.read_factory_settings(use_empty=True)
def table(path):
 with open(path,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def write(k,rows):
 with open('QA/P16_'+k+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerows(rows)
def import_fbx(path):
 b.ops.object.select_all(action='DESELECT')
 b.ops.import_scene.fbx(filepath=str(path.resolve()),use_image_search=False)
 o,=[ob for ob in b.context.selected_objects if ob.type=='MESH']
 v=[(o.matrix_world@p.co)*100 for p in o.data.vertices]
 return v,[tuple(t.vertices) for t in o.data.loop_triangles],len(o.data.materials)
def bounds(points):return [Vector(fn(q[i] for q in points) for i in range(3)) for fn in (min,max)]
def bv(v,f):return BVHTree.FromPolygons(v,f,all_triangles=True)
data={};reg={a['id']:a for a in table('QA/P16_Registry.csv')};use={a['id']:a for a in table('QA/P16_Usage.csv')}
for a in table('QA/P16_Existing.csv'):
 p=Path('..')/a['source'].split('B_SH003/',1)[1]
 assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],p
 data[a['name']]=import_fbx(p)
p=Path(sys.argv[-1])
buf=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()=='435b012f0f739a727f10ec6523bc81d638ed4b83'
data['Bay120']=import_fbx(p)
with tempfile.TemporaryDirectory() as d,zipfile.ZipFile('FBX/B_SH003_v04_C01_Modules.zip') as z:
 for key in ['AmberCup','BlueBowl','MoonBowl','FlutedPitcher']:
  file='SM_KOD_B03_C01_'+key+'_v04.fbx'
  data[Path(file).stem]=import_fbx(Path(z.extract(file,d)))
old='SM_KOD_B03_C01_Bay120_v02';kit='Bay120'
def src(k):return 'SM_KOD_B03_C01_'+k
for key,a in reg.items():
 v,f,m=data[key];l,h=bounds(v)
 assert max(abs(n-100*float(a[t])) for n,t in zip(h-l,['width_m','depth_m','height_m']))<.001
 assert len(f)==int(a['triangles'])==int(use[key]['source_triangles']) and m==int(a['slots'])==int(use[key]['slots'])
cost=[['asset','Xcm','Ycm','Zcm','triangles','slots','P16_florist','P16_bookshop','C01_v03','C01_v04']]
q=table('QA/C01_v04_Mesh.csv');u=table('../B_SH003_v03/C01_Catalog.csv')
for k,(v,f,m) in data.items():
 l,h=bounds(v);a=use.get(k,{});stem=k.rsplit('_v',1)[0]
 cost.append([k,*[round(t,4) for t in h-l],len(f),m,a.get('florist',0),a.get('bookshop',0),sum(int(x['instances']) for x in u if x['mesh']==stem),sum(o['Mesh']==stem for o in q)])
write('Inventory',cost)
layers=[['bay','plan','level','mesh','Xcm','Ycm','Zcm','support_points','supported','rack_triangle_contacts','other_stock_contacts','result']]
for k,xc,yc,zs in [(old,60,18,[50,93,136,179]),(kit,0,-.7,[14.2+39.3*i for i in range(5)])]:
 v,f,m=data[k];tree=bv(v,f)
 for ver,layout in [('v03',[('AmberPair',-35),('RibbedCarafe',0),('SeaBowl',35)]),('v04',[('AmberCup',-41),('AmberCup',-29),('FlutedPitcher',0),('BlueBowl',35)]),('v04_white',[('AmberCup',-41),('AmberCup',-29),('FlutedPitcher',0),('MoonBowl',35)])]:
  for j,z in enumerate(zs):
   placed=[]
   for name,dx in layout:
    mesh=src(name+'_'+ver[:3]);pts,faces,_=data[mesh];lo,hi=bounds(pts);c=(lo+hi)*.5
    shift=Vector((xc+dx-c.x,yc-c.y,z-lo.z))
    coords=[p+shift for p in pts]
    foot=[p for p in coords if p.z<z+.003]
    hits=0
    for p in foot:
     hit=tree.ray_cast(p+Vector((0,0,.12)),Vector((0,0,-1)),.24)[0]
     if hit is not None and abs(hit.z-z)<.01:hits+=1
    # 0.1 mm upward tolerance removes the intended support-plane contact only.
    sample=bv([p+Vector((0,0,.01)) for p in coords],faces)
    other=sum(len(a.overlap(sample)) for a in placed);placed.append(sample)
    contacts=len(tree.overlap(sample));ok=len(foot)>0 and hits==len(foot) and not contacts+other
    layers.append([k,ver,j+1,mesh,*[round(i,5) for i in shift],len(foot),hits,contacts,other,'PASS' if ok else 'CHECK'])
write('Fit',layers)
print('P16 TESTS',len(layers)-1,'CHECK',sum(r[-1]=='CHECK' for r in layers))
fixed=[['object','Xcm','Ycm','Zcm','yaw_deg','same_local_matrix','same_mesh_vertices_and_faces']]
import math
def capture(path):
 b.ops.wm.open_mainfile(filepath=str(Path(path).resolve()),load_ui=False,use_scripts=False)
 return {o.name:(o.matrix_local.copy(),[tuple(v.co) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]) for o in b.context.scene.objects if o.name.startswith('SM_KOD_B03_C01_Bay120')}
before=capture('../B_SH003_v03/B_SH003_v03_C01.blend')
after=capture('B_SH003_v04_C01.blend')
assert before.keys()==after.keys() and len(after)==14
for key,(matrix,verts,faces) in sorted(after.items()):
 orig,ov,of=before[key];assert matrix==orig and verts==ov and faces==of
 fixed.append([key,*[round(i*100,4) for i in matrix.translation],round(math.degrees(matrix.to_euler().z),4),1,1])
write('Bays',fixed)
assert all(row[-1]=='PASS' for row in layers[1:])
