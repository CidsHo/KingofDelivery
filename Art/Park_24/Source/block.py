"""Patch reusable local blocks from the original project. Never save over upstream files."""
import bpy as b,math,random,csv,json,os,re,hashlib,sys
from mathutils import Vector as V,Matrix as M
from pathlib import Path
from math import pi,cos,sin,tau
from collections import Counter,defaultdict
R=Path(__file__).resolve().parents[1];s=b.context.scene;G=Path(b.data.filepath).stem
b.context.preferences.filepaths.save_version=0
def run(k):
 f=R/'Source'/(k+'.py');exec(compile(f.read_text(),str(f),'exec'),globals())
def data(k):return json.loads((R/'Data'/(k+'.json')).read_text())
def dump(k,d):(R/'Data'/(k+'.json')).write_text(json.dumps(d,ensure_ascii=False,indent=1))
def rand(k):return random.Random(int.from_bytes(hashlib.sha256(str(k).encode()).digest()[:6],'big'))
def collection(k):
 c=b.data.collections.new('P24 | '+k);root=b.data.collections.get('P22 Neighbourhood' if G=='Belt' else 'KOD '+G) or s.collection;root.children.link(c);return c
def keys(owner,prop,pairs,mode='LINEAR',axis=None):
 for t,val in sorted(dict(pairs).items()):
  if axis is not None:getattr(owner,prop)[axis]=val
  elif prop.startswith('["'):owner[prop[2:-2]]=val
  else:setattr(owner,prop,val)
  owner.keyframe_insert(data_path=prop,index=-1 if axis is None else axis,frame=t)
 root=owner.id_data
 path=owner.path_from_id(prop) if root!=owner else prop
 for curve in root.animation_data.action.fcurves:
  if curve.data_path==path and (axis==None or curve.array_index==axis):
   for p in curve.keyframe_points:p.interpolation=mode
def store(o,d,prop):
 for k,v in d.items():o[prop+k]=v
def bind(n):
 with b.data.libraries.load(str(R/'Parts'/(n+'.blend')),link=True,relative=False)as(src,d):
  d.meshes=[k for k in src.meshes if k.startswith('SM_P24_')]
 for m in d.meshes:kit[m.name]=m
def emit(name,p=(0,0,0),a=0,bev=0):
 if not B.f:return
 o=done('24 '+name,bev);o.location=p;o.rotation_euler.z=a
 return o
def prefab(key):
 o=done(key,register=True);m=o.data;m.asset_mark()
 b.data.objects.remove(o,do_unlink=True)
 return m
run('geometry')
prev=list(s.objects);C=collection(G)
s.frame_set(615)
random.seed(24116)
audit={'block':G}
if G in ['Belt','Ground','Street','Gardens']:
 bind('Grove');palette=data('Trees');audit['trees']=[]
 tree=[o for o in prev if o.type=='MESH' and o.data.name.startswith(('High canopy','Canopy · linked'))]
 order=sorted(tree,key=lambda o:(round(o.matrix_world.translation.y*.167),o.matrix_world.translation.x))
 history=[]
 for j,o in enumerate(order):
  rr=rand(G+o.name);p=o.matrix_world.translation
  h=o.dimensions.z
  # Different distributions at the avenue, the rain garden, the courtyard and the orchard.
  weights=[4,3,2,1,2] if G=='Ground' else [2,1,4,3,2] if G=='Gardens' else [4,2,3,1,3]
  family=rr.choices(range(5),weights)[0]
  if len(history)>1 and history[-1]//4==history[-2]//4==family:family=(family+2)%5
  idx=rr.choice([i for i in range(family*4,family*4+4) if i not in history[-3:]])
  history.append(idx);key=list(palette)[idx];o.data=kit[key]
  ht=max(6.28,h*rr.uniform(.917,1.139));sc=ht/palette[key]['top']
  wide=min(1.207,max(.883,h/8.441))*rr.uniform(.871,1.057)
  o.scale=(wide,wide*rr.uniform(.907,1.14),max(.926,sc));o.rotation_euler.z+=rr.uniform(-.87,.89)
  audit['trees'].append([o.name,key,round(p.x,2),round(p.y,2),round(o.scale.z*palette[key]['top'],3),round(o.rotation_euler.z,4)])
if G not in ['Gardens','Street']:run('windows')
if G in ['Old','Row','Street','Belt']:
 run('hours')
 if G=='Belt':run('traces')
 else:run('verge')
 run('finish')
s.frame_set(615)
for l in b.data.libraries:
 if l.parent:continue
 p=Path(b.path.abspath(l.filepath)).resolve()
 if p.name=='Gardens.blend':p=R/'Scenes/Gardens.blend'
 l.filepath='//'+os.path.relpath(p,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/(G+'.blend')),relative_remap=False,compress=True)
(R/'Checks'/(G+'.json')).write_text(json.dumps(audit,ensure_ascii=False,indent=1))
print('BLOCK',G,len(audit.get('trees',[])),audit.get('windowFaces'),len(audit.get('shops',{})),flush=True)
