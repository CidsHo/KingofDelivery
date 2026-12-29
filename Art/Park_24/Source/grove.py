"""Connected scaffold branches, tapered forks and separate foliage for 20 reusable tree forms."""
import bpy as b,math,json,random
from mathutils import Vector as V
from math import sin,cos,pi,tau
from pathlib import Path
R=Path(__file__).resolve().parents[1];b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='P24 | Nursery';C=s.collection
exec((R/'Source/geometry.py').read_text())
b.context.preferences.filepaths.save_version=0
import sys
mid='--mid' in sys.argv
random.seed(240227)
def shade(m,base,tint,rate):
 t=m.node_tree;N=t.nodes.new;L=t.links.new
 bs=t.nodes.get('Principled BSDF') or next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
 mix=N('ShaderNodeMixRGB');mix.inputs[1].default_value=col(base);mix.inputs[2].default_value=col(tint)
 L(N('ShaderNodeObjectInfo').outputs['Random'],mix.inputs[0]);L(mix.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Specular IOR Level'].default_value=.23
 return bs
wood=mat('Fissured bark','594537',.79)
p=shade(wood,'695747','403932',.74)
t=wood.node_tree;N=t.nodes.new;L=t.links.new;v=N('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(11,11,1.193)
L(N('ShaderNodeTexCoord').outputs['Object'],v.inputs[0])
noise=N('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=3.74;noise.inputs['Detail'].default_value=5.7;L(v.outputs[0],noise.inputs[0])
bump=N('ShaderNodeBump');bump.inputs['Distance'].default_value=.082;bump.inputs['Strength'].default_value=.536
L(noise.outputs[0],bump.inputs['Height']);L(bump.outputs[0],p.inputs['Normal'])
mix=N('ShaderNodeMixRGB');mix.inputs[1].default_value=col('332d24');mix.inputs[2].default_value=col('94826e');L(noise.outputs[0],mix.inputs[0]);L(mix.outputs[0],p.inputs[0])
leaf=[]
for i,(a,c)in enumerate([('273f26','414926'),('365326','5d6127'),('537127','7e8429'),('69873a','9b9736'),('87a04b','b0ae58'),('425c2a','686a2a'),('415c38','43653b'),('a7ae5b','bb984a')]):
 m=mat('Leaf '+str(i),a,.52);p=shade(m,a,c,.3)
 p.inputs['Emission Color'].default_value=col(a);p.inputs['Emission Strength'].default_value=.014
 leaf.append(m)
def u(a,n=1,h=0):return V((cos(a)*n,sin(a)*n,h))
def limb(a,q,w,d,seg=6):
 a=V(a);q=V(q);axis=(q-a).normalized();v=axis.orthogonal().normalized();w2=axis.cross(v)
 if mid:
  # Consume the same draws as the near tree. Only side count and leaf thinning change.
  jitter=[U(.967,1.035) for i in range(2*seg)]
  if seg==4:return
  seg=max(3,round(seg*.63))
  randomoffset=iter(jitter)
 F(wood,[p+(cos(tau*i/seg)*v+sin(tau*i/seg)*w2)*r*(next(randomoffset)if mid else U(.967,1.035))for p,r in [(a,w),(q,d)] for i in range(seg)],[(i,(i+1)%seg,seg+(i+1)%seg,i+seg)for i in range(seg)])
def shoot(tip,a,fall,shape,band,N):
 for n in range(N):
  ang=a+n*2.399+U(-.228,.386);k=U(.11,.529);z=U(-.171,.248)-fall*max(0,k-.13)
  center=tip+u(ang,k,z)
  angle=ang+U(-.64,.64)
  vec=u(angle,1,U(-.52,.66)-fall*.63).normalized()
  wide=vec.cross(V((.35*cos(ang),.35*sin(ang),1))).normalized()
  span=U(.089,.189)*shape
  d=wide*span*U(.257,.598);v=vec*span
  j=max(0,min(7,band+pick([-2,-1,0,0,1,1,2])))
  if rnd()<.19:j=pick([5,6])
  simple=rnd()<.79
  if mid:
   if n%3:continue
   v*=1.53;d*=1.64;simple=True
  if simple:
   F(leaf[j],[center-v,center-d,center+v+V((0,0,-.047)),center+d])
  else:
   F(leaf[j],[center-v,center-d,center+v,center+d,center+V((0,0,.022))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
profiles=[('Vase',2.42,1.88,.83,.15,1.07),('Pillar',1.44,3.02,1.17,.16,.884),('Broad',2.72,1.32,.486,.334,1.13),('Cascade',1.997,2.14,.917,1.035,.861),('Wind',2.173,1.986,.753,.085,1.042)]
manifest={}
for idx in range(20):
 typ=idx//4;name,width,height,rise,fall,size=profiles[typ]
 angle=U(0,tau);bias=u(angle,U(.17,.347)if typ!=4 else U(.632,1.116))
 stem=[V((0,0,-.012)),u(angle,.032,.646),u(angle+.463,.056,1.637),u(angle,.121,U(2.71,3.356))]
 for j in range(8):
  a=j*.785+idx;limb(u(a,U(.214,.316),-.059),stem[1]*U(.48,.87),.078,.051)
 for j in range(3):limb(stem[j],stem[j+1],[.186,.15,.124][j],[.156,.127,.11][j],13)
 for j in range(4):
  a=j*1.618+angle;limb(u(a,.119,.927),u(a,.181,1.014),.045,.019,6)
 primary=[stem[-1]]
 for j in range(3):
  t=primary[-1]+u(angle+j*1.872,.233,.871)+bias*.256
  limb(primary[-1],t,.111-.025*j,.086-.025*j,8);primary.append(t)
 count=random.randint(11,15)
 for j in range(count):
  v=j/(count-1);a=j*2.399+angle+U(-.298,.298)
  depth=width*U(.797,1.134)*(1-v**(1.54 if typ!=1 else 3.25)*.709)
  if typ==4:depth*=.83+.229*cos(a-angle)
  a0=primary[min(2,int(v*2.8))]
  tip=stem[-1]+u(a,depth,.947+height*v+U(-.327,.287))+bias*(.36+v)
  q=a0.lerp(tip,.427)+u(a+U(-1.31,1.31),.23,.163*rise)
  limb(a0,q,.085-.031*v,.049,7);limb(q,tip,.053,.022,6)
  for t in range(6):
   angle2=a+2.399*t+U(-.529,.453);root=q.lerp(tip,(t+1)/6)
   twig=root+u(angle2,U(.373,.823),U(.24,.967)*rise)+bias*.181
   limb(root,twig,U(.016,.032),.0086,5)
   for h in range(3):
    a2=angle2+h*2.091+U(-.517,.517)
    top=twig+u(a2,U(.232,.562),U(-.112,.483)-fall*.215)
    limb(twig,top,.011,.002,4)
    shoot(top,a2,fall,size,1+int(v*3) if h!=1 else 2+int(v*2),random.randint(15,24))
 # Normalize upper-crown height while preserving the collar and player clearance.
 high=max(v[2]for v in B.v);goal=[7.5,8.42,7.22,7.67,7.94][typ]+U(-.21,.25)
 for i,pnt in enumerate(B.v):
  if pnt[2]>2.64:B.v[i]=(*pnt[:2],2.64+(pnt[2]-2.64)*(goal-2.64)/(high-2.64))
 key=name+' '+str(idx%4);o=done('Tree '+key+('_LOD1' if mid else ''));o.location=((idx%4)*10,typ*9,0);m=o.data
 o.asset_mark();m.asset_mark()
 for j in m.polygons:
  if m.materials[j.material_index]==wood:j.use_smooth=True
 manifest[m.name]=dict(profile=name,top=round(goal,4),triangles=len(m.loop_triangles),limbs=count)
(R/('Data/TreesMid.json' if mid else 'Data/Trees.json')).write_text(json.dumps(manifest,indent=1))
b.ops.wm.save_as_mainfile(filepath=str(R/('Parts/GroveMid.blend' if mid else 'Parts/Grove.blend')),compress=True)
print('TREES',len(manifest),flush=True)
