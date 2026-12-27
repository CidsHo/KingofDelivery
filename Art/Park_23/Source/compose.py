"""Patch the linked P22 block without flattening the rest of the city."""
import bpy as b,os,json,random,csv,bmesh,math
from pathlib import Path
from mathutils import Vector as V,Matrix
from math import cos,sin,pi,tau
from collections import Counter
R=Path(__file__).resolve().parents[1];D=Path(os.getenv('PH_ROOT',R/'Cache'))
s=b.context.scene;root=b.data.collections['P22 Neighbourhood'];b.context.preferences.filepaths.save_version=0
def run(k):
 f=R/'Source'/(k+'.py');exec(compile(f.read_text(),str(f),'exec'),globals())
def part(name):
 c=b.data.collections.new('P23 | '+name);root.children.link(c);return c
def source(n):return b.data.materials['22 '+n]
def read(n):return json.loads((R/'Data'/(n+'.json')).read_text())
run('geometry');run('skin')
random.seed(23073)
C=part('Production')
origin=(0,0,0);created=[];library={};collections={};prints={};draw=[];removed=[];labels=read('Copy')
info=read('Assets')
old=[o for o in s.objects if o.type=='MESH']
for group in ['Stock','Planting']:
 with b.data.libraries.load(str(R/'Parts'/(group+'.blend')),link=True,relative=False)as (src,dest):
  dest.meshes=[x for x in src.meshes if x.startswith('SM_P23_')]
 for me in dest.meshes:kit[me.name.removeprefix('SM_P23_')]=me
assert len(kit)==len(info)
def groupname(n):
 global C
 C=part(n)
def convert(x,y):return offset(*origin,x,y)
def use(key,x,y,z,rot=0,sc=1,tilt=(0,0),bev=0):
 o=place(key,(*convert(x,y),z),origin[2]+rot,sc);o.rotation_euler.x,o.rotation_euler.y=tilt
 if bev:
  g=o.modifiers.new('Edge polish','BEVEL');g.width=bev;g.segments=2;g.limit_method='ANGLE'
 created.append([key,C.name[6:],o.name,*map(lambda x:round(x,5),list(o.location)+list(o.rotation_euler)+list(o.scale))])
 return o
def emit(name,bev=0):
 if not B.f:return
 o=done('P23 '+name,bev);o.location=(*origin[:2],0);o.rotation_euler.z=origin[2]
 return o
def stock(n):
 o=done(n,register=True);m=o.data;m.asset_mark();library[n]=m
 b.data.objects.remove(o,do_unlink=True)
def sign(k,x,y,z,w,h,a=0,glow=.25):
 if k not in prints:prints[k]=matim('Print '+k,k+'.png',glow)
 o=panel(prints[k],(*convert(x,y),z),w,h,origin[2]+a)
 o.name='P23 graphic '+k;draw.append([k,*convert(x,y),z,w,h,origin[2]+a])
 return o
def wash(x,y,z,power,sz,focus,night=None,col=(1,.793,.583)):
 p=(*convert(x,y),z);t=(*convert(*focus[:2]),focus[2])
 return light(p,power,sz,col,t,nt=night if night else power*1.21)
def trim(o,pred):
 me=o.data;bm=bmesh.new();bm.from_mesh(me)
 faces=[f for f in bm.faces if pred(*f.calc_center_median(),me.materials[f.material_index].name)]
 bmesh.ops.delete(bm,geom=faces,context='FACES');bm.to_mesh(me);bm.free();me.update()
def toss(o):
 removed.append(o.name);b.data.objects.remove(o,do_unlink=True)
def circle(m,x,y,z,r,t,segments=46):
 for i in range(segments):
  a=tau*i/segments;v=tau*(i+1)/segments
  rod(m,(x+r*cos(a),y+r*sin(a),z),(x+r*cos(v),y+r*sin(v),z),t,6)
def lathe(m,x,y,levels,n=32):
 F(m,[(x+radius*cos(i*tau/n),y+radius*sin(i*tau/n),z) for z,radius in levels for i in range(n)],[(i+j*n,(i+1)%n+j*n,(i+1)%n+(j+1)*n,i+(j+1)*n)for j in range(len(levels)-1)for i in range(n)])
cream=source('Chalk enamel');al=source('Bright brushed');gold=source('Champagne');smoke=source('Black stainless');black=source('Joint');bronze=source('Anodized');wood=source('Fumed ash')
lit=source('Cove');led=source('Linear');rust=source('Vermilion');jade=source('Jade enamel');metal=source('Zinc');pot=source('Terra cotta');cast=source('brushed_concrete')
glaze=glass('Case glass',.045);canvas=mat('Linen ticking','eadbbc',.67);kraft=mat('Kraft wrap','aa7649',.76)
green=mat('Bottle green','245445',.261,.16);choc=mat('Coffee','39211a',.217);ceram=mat('Warm glaze','f2e4d3',.21)
rubber=mat('Rubber','2a2c29',.74);teal=mat('Petrol','183e43',.361,.12)
patina(canvas,.25,75);patina(kraft,.25,54)
for n in ['Anodized','Fumed ash','Cushion rubber','Acrylic clay','Vermilion','Jade enamel','Blue slate','Black stainless','Chalk enamel','Warm clay','Zinc','Graphite','Terra cotta','Brushed']:
 if b.data.materials.get('22 '+n):patina(source(n),.239,23)
photo(source('rectangular_paving'),'pavement_04',2.91,'a79983',.71,.62)
photo(source('precast_stone_paving'),'concrete_pavement_02',3.24,'a28974',.72,.47)
photo(source('asphalt_02'),'worn_asphalt',2.89,'414343',.72,.71)
photo(source('Cushion rubber'),'brushed_concrete_03',2.6,'428687',.165,.7,bump=.37)
photo(source('Acrylic clay'),'brushed_concrete_03',2.3,'ad5640',.156,.74)
photo(source('brushed_concrete'),'brushed_concrete_03',2.05,'b7b1a6',.82,.59,True)
photo(source('Ivory limestone'),'concrete_panels',4.78,'d8c8ab',.56,.54,True)
paving=mat('Lane','81756c');photo(paving,'flower_scattered_asphalt',2.26,'48494d',.52,.61)
wall=mat('Panels','937b64');photo(wall,'concrete_slab_wall_02',3.86,'dbd4c2',.71,.61,True)
tile=mat('Charcoal tiles','3a413b');photo(tile,'concrete_tile_facade',1.82,'655f55',.56,.42,True)
palette=[mat('Pigment '+str(j),h,.482)for j,h in enumerate(['a9492f','c37b38','234a4c','b5a588','373d46','7e3828','435b40','eadfba','a5876a','937461','6e825f','e6b148'])]
for script in ['goods','shops','public','land','facades']:
 if (R/'Source'/(script+'.py')).exists():run(script)
assert not B.f
for l in b.data.libraries:
 if l.parent:continue
 p=Path(b.path.abspath(l.filepath)).resolve();l.filepath='//'+os.path.relpath(p,R/'Scenes')
s.frame_set(615)
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Belt.blend'),relative_remap=False,compress=True)
if library:b.data.libraries.write(str(R/'Parts/Fittings.blend'),set(library.values()),compress=True)
with (R/'Data/Placed.csv').open('w')as fh:
 w=csv.writer(fh,lineterminator='\n');w.writerow('Mesh Group Object X Y Z RX RY RZ SX SY SZ'.split());w.writerows(created)
count=Counter(p[0] for p in created)
report=dict(built={k:[len(m.polygons),count[k]]for k,m in library.items()},references=count,graphicPlanes=draw,removed=removed,groups=Counter(p[1]for p in created))
(R/'Data/Counts.json').write_text(json.dumps(report,indent=1,ensure_ascii=False))
print('P23 BUILD',len(kit),len(library),len(created),len(draw),len(removed),flush=True)
