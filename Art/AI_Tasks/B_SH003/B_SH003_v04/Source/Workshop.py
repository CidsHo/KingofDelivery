import bpy as b, math, os,sys,random,csv,json
from math import sqrt,pi,sin,cos,radians
from mathutils import Vector as V
from pathlib import Path
s=b.context.scene
cer='C01 | Controls' in s.objects
shop='C01' if cer else 'S03'
root=s.objects[shop+' | Controls']
prefix='SM_KOD_B03_'+shop+'_'
random.seed(715)
rng=random.uniform
b.context.preferences.filepaths.save_version=0
M={};db={};cols={}
def col(k):
 if k not in cols:
  c=b.data.collections.new('04 | '+k);s.collection.children.link(c);cols[k]=c
 return cols[k]
def color(h):
 return tuple((a/255)**2.2 for a in bytes.fromhex(h))+(1,)
def mat(k,h,r=.46,metal=0,coat=0,glass=0,emit=0):
 m=b.data.materials.new('B04_'+k);m.use_nodes=True;M[k]=m
 m.diffuse_color=color(h);t=m.node_tree;bs=t.nodes['Principled BSDF'];i=bs.inputs
 for field,x in [('Base Color',color(h)),('Roughness',r),('Metallic',metal),('Coat Weight',coat),('Coat Roughness',r*.62),('Emission Color',color(h)),('Emission Strength',emit)]:i[field].default_value=x
 if glass:
  i['Transmission Weight'].default_value=.95;i['IOR'].default_value=1.48
  q=t.nodes.new('ShaderNodeBsdfTransparent');q.inputs[0].default_value=tuple(.55+.45*z for z in color(h));q.location=(50,-510)
  j=t.nodes.new('ShaderNodeMixShader');j.location=(320,80)
  j.inputs[0].default_value=glass;t.links.new(bs.outputs[0],j.inputs[1]);t.links.new(q.outputs[0],j.inputs[2]);t.links.new(j.outputs[0],t.nodes['Material Output'].inputs[0])
 return m
def surface(m,scale,strength,amount,distance=.0007,spots=False):
 t=m.node_tree;L=t.links.new;bs=t.nodes['Principled BSDF'];c=bs.inputs[0].default_value[:]
 def node(k,x,y):
  a=t.nodes.new(k);a.location=(x,y);return a
 co=node('ShaderNodeTexCoord',-1160,170);tex=node('ShaderNodeTexNoise',-930,180)
 L(co.outputs['Object'],tex.inputs[0]);tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=3
 ramp=node('ShaderNodeValToRGB',-645,180);L(tex.outputs[0],ramp.inputs[0])
 for elem,f in zip(ramp.color_ramp.elements,[1-amount,1+amount]):elem.color=[min(1,f*z) for z in c[:3]]+[1]
 out=ramp.outputs[0]
 if spots:
  v=node('ShaderNodeTexVoronoi',-910,-230);v.inputs['Scale'].default_value=195;L(co.outputs['Object'],v.inputs[0])
  a=node('ShaderNodeMath',-640,-130);a.operation='LESS_THAN';a.inputs[1].default_value=.096;L(v.outputs[0],a.inputs[0])
  x=node('ShaderNodeMixRGB',-310,150);L(a.outputs[0],x.inputs[0]);L(out,x.inputs[1]);x.inputs[2].default_value=color('684631');out=x.outputs[0]
 L(out,bs.inputs[0])
 bump=node('ShaderNodeBump',-320,-230);bump.inputs['Strength'].default_value=strength;bump.inputs['Distance'].default_value=distance;L(tex.outputs[0],bump.inputs['Height']);L(bump.outputs[0],bs.inputs['Normal'])
def oak(m,tint=1,vert=False):
 t=m.node_tree;L=t.links.new;bs=t.nodes['Principled BSDF']
 for l in list(bs.inputs[0].links):t.links.remove(l)
 def N(k,x,y):
  a=t.nodes.new(k);a.location=(x,y);return a
 tex=N('ShaderNodeTexImage',-620,560);tex.image=b.data.images.load(os.path.abspath('Materials/B04_Oak.jpg'),check_existing=True)
 tex.projection='BOX';tex.projection_blend=.12
 co=N('ShaderNodeTexCoord',-1450,720);mapper=N('ShaderNodeMapping',-940,620);L(co.outputs['Object'],mapper.inputs['Vector'])
 mapper.inputs['Scale'].default_value=(.65,1.24,1.24)
 if vert:mapper.inputs['Rotation'].default_value=(0,pi/2,0)
 info=N('ShaderNodeObjectInfo',-1370,330);L(info.outputs['Random'],mapper.inputs['Location']);L(mapper.outputs[0],tex.inputs[0])
 mix=N('ShaderNodeMixRGB',-310,610);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;mix.inputs[2].default_value=(tint,tint,tint,1);L(tex.outputs[0],mix.inputs[1]);L(mix.outputs[0],bs.inputs[0])
 bump=N('ShaderNodeBump',-310,340);bump.inputs['Strength'].default_value=.26;bump.inputs['Distance'].default_value=.00029;L(tex.outputs[0],bump.inputs['Height']);L(bump.outputs[0],bs.inputs['Normal'])
for k,h,r,m in [('brass','cf9855',.26,.87),('burnish','795435',.36,.78),('nickel','c9d0ce',.22,.92),('iron','363c3b',.34,.72),('enamel','f0e9db',.23,0),('rubber','181e20',.6,0),('dark','233334',.26,.3),('tea','20493f',.25,.22),('jade','4a8881',.28,0),('rust','ba5435',.37,0),('ink','132d32',.43,0)]:
 mat(k,h,r,m)
for k,h in dict(linen='e3d5b8',paper='f4ecd8',kraft='b98454',rope='b3a07b',pine='2d584f',earth='a95c39',leaf='668144',leaf2='385332',leaf3='99a356',clay='b78057',denim='39545a',stem='645033',yellow='e5af5a').items():
 surface(mat(k,h,.65),490,.31,.33,.00058)
for k,h in dict(glaze='eadfc9',celadon='62978b',cobalt='204966',oxide='a15437').items():
 surface(mat(k,h,.23,0,.44),44,.16,.64,.0011,True)
for k,h in dict(aqua='85c8c2',amber='f8bb6c',smoke='bfd6d8',pure='f1f6f5').items():mat(k,h,.074,0,.32,.49 if k!='pure' else .68)
for k,val in [('oak',.85),('edge',.49),('birch',1.5),('post',.73)]:oak(mat(k,'a3724c',.42),val,k=='post')
def reset():
 global points,faces,meta
 points=[];faces=[];meta=[]
reset()
def geom(v,f,k,sm=False):
 n=len(points);points.extend(v)
 for j,face in enumerate(f):
  faces.append(tuple(n+i for i in face));meta.append((k if isinstance(k,str) else k[j],sm if isinstance(sm,bool) else sm[j]))
def rings(rows,k,smooth=True,cap=True):
 n=len(rows[0]);l=len(rows);f=[];ms=[];sm=[]
 for j in range(l-1):
  for i in range(n):
   a=j*n+i;d=j*n+(i+1)%n;f.append((a,d,d+n,a+n));ms.append(k if isinstance(k,str) else k[j]);sm.append(smooth)
 if cap:
  f.extend([list(range(n-1,-1,-1)),list(range((l-1)*n,l*n))]);ms.extend([ms[0],ms[-1]]);sm.extend([False,False])
 geom([v for row in rows for v in row],f,ms,sm)
# rounded rectangle prism, XY cross section, or XZ face towards street
def box(k,x,y,z,w,d,h,r=0,front=False,n=5):
 a,b,c=(w,h,d) if front else (w,d,h);r=min(r,a*.499,b*.499)
 if r:
  path=[(X+r*cos(t),Y+r*sin(t)) for j,(X,Y) in enumerate([(a-r,b-r),(r,b-r),(r,r),(a-r,r)]) for t in [(j+q/n)*pi/2 for q in range(n+1)]]
 else:path=[(0,0),(a,0),(a,b),(0,b)]
 rings([[(x+i,y+c-t,z+j) if front else (x+i,y+j,z+t) for i,j in path] for t in [0,c]],k,bool(r))
def lat(k,x,y,z,profile,n=48,axis='z',flute=0,wave=0,phase=0,cap=True):
 rows=[]
 for j,(radius,height) in enumerate(profile):
  row=[]
  for a in range(n):
   t=a*2*pi/n;u=radius+flute*cos(16*t+phase*height)+wave*(.7*sin(3*t+height*.07)+.42*cos(5*t-.05*height))
   i=u*cos(t);l=u*sin(t);h=height+.55*wave*sin(t*3+.3) if height>.3 else height
   row.append((x+i,y+l,z+h) if axis=='z' else (x+l,y+h,z+i) if axis=='y' else (x+h,y+i,z+l))
  rows.append(row)
 rings(rows,k,True,cap)
def disc(k,x,y,z,r,h,axis='z',n=32):
 lat(k,x,y,z,[(r,0),(r,h)],n,axis)
def tor(k,x,y,z,r,t,axis='z',n=44,q=8):
 lat(k,x,y,z,[(r+t*cos(a*2*pi/q),t*sin(a*2*pi/q)) for a in range(q+1)],n,axis,cap=False)
def cat(pts,steps=5):
 p=[V(x) for x in pts];out=[];p=[p[0]]+p+[p[-1]]
 for a,x,y,d in zip(p,p[1:],p[2:],p[3:]):
  for j in range(steps):
   t=j/steps;out.append(x+.5*t*(y-a+t*(2*a-5*x+4*y-d+t*(3*(x-y)+d-a))))
 return out+[p[-1]]
def tube(k,pts,r,steps=5,n=10):
 p=cat(pts,steps);rows=[];u=None
 for i,o in enumerate(p):
  t=(p[min(len(p)-1,i+1)]-p[max(i-1,0)]).normalized()
  u=t.orthogonal().normalized() if u is None else (u-u.dot(t)*t).normalized();v=t.cross(u)
  w=r if type(r)!=tuple else r[0]+(r[1]-r[0])*i/(len(p)-1)
  rows.append([tuple(o+w*(u*cos(a*2*pi/n)+v*sin(a*2*pi/n))) for a in range(n)])
 rings(rows,k)
def leaf(k,src,tip,width,drop,angle):
 p=V(src);d=V(tip)-p;normal=V((cos(angle),sin(angle),.5));a=d.cross(normal).normalized()
 rows=[]
 for j in range(9):
  t=j/8;w=width*(sin(t*pi)**.83+.002)*(1.2-.4*t);ctr=p+t*d+V((0,0,drop*4*t*(1-t)))
  rows.extend([tuple(ctr+u*a*w-normal*w*abs(u)*.23) for u in [-1,-.45,0,.45,1]])
 geom(rows,[(i,i+1,i+6,i+5) for i in range(40) if i%5!=4],k,True)
def ctrl(o,key,expr,prop='hide_render',idx=-1):
 d=o.driver_add(prop,idx).driver;v=d.variables.new();v.name='v';v.type='SINGLE_PROP';v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]';d.expression=expr
def switch(o,key,inv=False):
 for p in ('hide_render','hide_viewport'):ctrl(o,key,'v>=0.5' if inv else 'v<0.5',p)
def prop(k):
 root[k]=1.;root.id_properties_ui(k).update(min=0,max=1)
def make(k,bevel=0):
 name=prefix+k;me=b.data.meshes.new(name);me.from_pydata([V(p)*.01 for p in points],[],faces);me.update()
 names=list(dict.fromkeys(x[0] for x in meta))
 for m in names:me.materials.append(M[m])
 uv=me.uv_layers.new(name='UV0')
 for p,(material,sm) in zip(me.polygons,meta):
  p.material_index=names.index(material);p.use_smooth=sm
  a=max(range(3),key=lambda i:abs(p.normal[i]));u,v=((1,2),(0,2),(0,1))[a]
  for j,i in enumerate(p.loop_indices):
   x=points[me.loops[i].vertex_index]
   uv.data[i].uv=[(0,0),(1,0),(1,1),(0,1)][j] if material.startswith('UI') else (x[u]/100,x[v]/100)
 db[k]=(me,bevel);reset()
def put(k,x,y,z,rot=0,group='Fittings',flag=None,scale=1):
 me,bevel=db[k];ob=b.data.objects.new(prefix+k,me);col(group).objects.link(ob);ob.parent=root;ob.location=V((x,y,z))*.01;ob.rotation_euler.z=radians(rot);ob.scale=(scale,)*3
 if bevel:
  m=ob.modifiers.new('Soft edges','BEVEL');m.width=.01*bevel;m.segments=3;m.angle_limit=.65;m.harden_normals=True
  m=ob.modifiers.new('Weighted normals','WEIGHTED_NORMAL');m.keep_sharp=True
 if flag:switch(ob,flag)
 return ob
def install(k,pos,bevel=.04,**kw):
 make(k,bevel);return put(k,*pos,**kw)
def camera(k,pos,target,lens):
 cam=b.data.cameras.new(k);cam.lens=lens;ob=b.data.objects.new(k,cam);col('Review').objects.link(ob);ob.parent=root;ob.location=V(pos)*.01;ob.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
def light(k,pos,target,w,h,power,c,flag='Interior'):
 d=b.data.lights.new(k,'AREA');d.energy=power;d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=c
 ob=b.data.objects.new(k,d);col('Review lights').objects.link(ob);ob.parent=root;ob.location=V(pos)*.01;ob.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
 if flag:
  ctrl(d,flag,str(power)+'*v','energy')
  if cer:
   dr=d.animation_data.drivers[0].driver;u=dr.variables.new();u.name='c';u.targets[0].id=root;u.targets[0].data_path='["Closed"]';dr.expression+='*(1-c)'
def save():
 s.render.filepath='//Preview/';b.context.preferences.filepaths.save_version=0
 s.cycles.max_bounces=8;s.cycles.transparent_max_bounces=18;s.cycles.sample_clamp_indirect=4;s.cycles.use_denoising=False
 s.render.resolution_x=1600;s.render.resolution_y=900
 for a in b.context.screen.areas:
  if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL'
 b.context.view_layer.update()
 for im in b.data.images:
  if im.name.startswith('B04_'):im.filepath_raw='//Materials/'+im.name
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v04_'+shop+'.blend'),compress=True,relative_remap=False)
def botanical(name,count,length,spread,base=0,slim=1):
 for j in range(count):
  ang=j*2.4+1.3;d=V((cos(ang),sin(ang),0));v=V((-d.y,d.x,0));z=V((0,0,1))
  h=rng(.64,1.14)*length;w=spread*rng(.42,1.12);o=z*base
  pts=[o+d*.32,o+d*.88+z*(h*.18),o+d*(w*.43)+z*(h*.52)+v*3,o+d*(w*.68)+z*(h*.77),o+d*w+z*h]
  tube('stem',pts,(.28*slim,.075*slim),4,7)
  line=cat(pts,4)
  for q in range(6,16,2):
   a=line[q];u=d*rng(.35,.9)+v*rng(.45,1.1)*(1 if q%4 else -1)
   end=a+u*length*rng(.11,.29)+z*length*rng(.03,.16)
   tube('stem',[a,(a+end)*.5+z,end],(.11*slim,.038*slim),3,6)
   for i in range(4):
    src=a.lerp(end,.34+.22*i);tip=src+(u+v*(.62 if i%2 else -.6))*rng(3,7)*slim+z*rng(-1.8,5)*slim
    leaf(random.choice(['leaf','leaf','leaf2','leaf3']),src,tip,rng(.74,1.71)*slim,rng(.5,1.95),ang+rng(-.6,.6))
 make(name)
def cloth(name,w,d,over):
 # fabric folds over the shelf edge at local y=0
 path=[(d,.22),(d*.65,.27),(d*.25,.21),(1,.19),(.4,.10),(.02,-.16),(-.23,-.6),(-.30,-1.1),(-.48,-2.4),(-.68,-over*.4),(-.51,-over*.72),(-.75,-over)]
 verts=[];quads=[];n=36
 for j,(y,z) in enumerate(path):
  for i in range(n+1):
   t=i/n;wave=.36*sin(18*t)+.13*sin(30*t+1)+.2
   verts.append((w*t-w/2,y-min(1,max(0,-z/4))*wave,z+(.25*wave if j<4 else (.25*sin(7*t)+.95*t) if j==len(path)-1 else 0)))
   if j and i:
    a=j*(n+1)+i;quads.append((a-n-2,a-n-1,a,a-1))
 geom(verts,quads,['paper' if j%n in [2,4,30,31] else 'denim' for j in range(len(quads))],True)
 make(name)
def woodtag():
 box('burnish',-4.25,0,0,8.5,3,.35,.23)
 box('brass',-3.95,.88,.35,7.9,.38,.58,.06)
 box('linen',-3.86,1,.87,7.72,.08,3.58,.19,True,4)
 disc('pine',-2.39,.976,2.72,.85,.04,'y',24)
 for z,w in [(2.07,3),(2.50,4.05),(3.12,3.6)]:box('kraft',-.84,.97,z,w,.04,.072)
 make('CardStand',.03)
def screw(x,y,z,r=.32):
 disc('nickel',x,y-.12,z,r,.13,'y',16)
 box('dark',x-r*.68,y-.13,z-.044,1.36*r,.025,.088)
def scuffs(name):
 for j in range(25):
  x=rng(-17,15);y=rng(-15,15);w=rng(.8,7);t=rng(.025,.128)
  geom([(x,y,0),(x+w*.6,y+.07,t*.01),(x+w,y+.35,0),(x+w*.6,y+.07+t,t*.01)],[(0,1,2,3)],'scuff')
 make(name)
def trace_mat():
 m=mat('scuff','604d39',.35)
 t=m.node_tree;sm=t.nodes.new('ShaderNodeMixShader');sm.inputs[0].default_value=.82;t.links.new(t.nodes['Principled BSDF'].outputs[0],sm.inputs[1]);t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0],sm.inputs[2]);t.links.new(sm.outputs[0],t.nodes['Material Output'].inputs[0])
