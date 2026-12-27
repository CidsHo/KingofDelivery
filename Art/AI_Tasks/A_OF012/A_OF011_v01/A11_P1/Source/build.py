import bpy as b,csv,sys,math,json,zipfile,tempfile
from mathutils import Vector as V,Matrix
from pathlib import Path
R=Path(__file__).resolve().parents[1];A=R.parents[3];p0=A/'Park_01';S=b.context.scene;D=b.data
assert Path(D.filepath).stem=='P05_Kit'
b.context.preferences.filepaths.save_version=0
S.render.use_compositing=False;S.cycles.use_denoising=False;S.render.engine='CYCLES';S.cycles.max_bounces=5
S.view_settings.exposure=-.56;S.render.resolution_x=1024;S.render.resolution_y=576;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.film_transparent=False
S.frame_set(600)
def coll(n):
 c=D.collections.new('A11 | '+n);S.collection.children.link(c);return c
shell=coll('01 P0 modules');doors=coll('02 Hinges');signs=coll('03 B01');cap=coll('04 Removable stop');room=coll('05 OF009');rig=coll('06 Shots');lobby=coll('07 OF013 study');assets=coll('08 FBX masters')
for o in list(S.objects):
 x,y,z=o.location;w,d,h=o.dimensions;n=o.users_collection[0].name[:2]
 if n not in ['00','01','02','05']:continue
 remove=False
 if n=='00' and 17<w<19 and h<.02:o.location.z-=.012
 if n=='01':
  remove=(o.type=='FONT' or o.name.startswith('Blank') or (y>-20.15 and w<5) or (y< -27.7 and z<49.7) or (abs(x+15.05)<.02 and h>2))
  if w>5 and h<.006 and z<47:o.location.z=46.7985
 if n=='02':
  remove=(o.type=='FONT' or o.name.startswith('Blank') or (x< -10.8 and z<49.68 and o.type=='MESH'))
  if x>-10.8 and w>16 and z<46.805:o.location.z-=.003
 if n=='05':
  remove=(o.type=='FONT' or o.name.startswith('Blank') or (y< -27.1 and y> -28.16 and x>4.45 and w<1.1 and z<49.6))
  if y< -28 and h>2.99:remove=True
 if remove:D.objects.remove(o,do_unlink=True)
def pos(x,y,z):return V((x*.01,y*.01,z*.01+46.8))
def rot(a):return Matrix.Rotation(math.radians(a),3,'Z')
def put(c,n,me,xyz,a=0):
 o=D.objects.new(n,me);c.objects.link(o);o.location=pos(*xyz);o.rotation_euler.z=math.radians(a);return o
def material(m):return D.materials.get(m) or D.materials['P04 '+m]
def cube(name,w,d,h,m):
 me=D.meshes.new(name)
 me.from_pydata([(i*w*.005,j*d*.005,k*h*.005) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(material(m));u=me.uv_layers.new(name='UV0')
 for p in me.polygons:
  for i,uv in zip(p.loop_indices,[(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=uv
 return me
def box(c,n,x,y,z,w,d,h,m,bev=.08,a=0):
 o=put(c,n,cube(n,w,d,h,m),(x,y,z+h/2),a)
 if bev:mod=o.modifiers.new('Edge','BEVEL');mod.width=.01*bev;mod.segments=2
 return o
def area(c,xyz,p,size=1.3):
 data=D.lights.new('Practical','AREA');o=put(c,'Infill',data,xyz);data.energy=p;data.color=(1,.91,.79);data.size=size
 if c!=lobby:
  dr=data.driver_add('energy').driver
  for var,key in [('v','level'),('m','override')]:
   t=dr.variables.new();t.name=var;t.type='SINGLE_PROP';t.targets[0].id=D.objects['CTRL A12_Hall'];t.targets[0].data_path='["'+key+'"]'
  dr.expression=str(p)+'*(v if m<0 else m)';o['P05']='A12_Hall'
 return o
with D.libraries.load(str(R.parents[1]/'A_OF012_v01/Source/A_OF012_v01.blend')) as (src,dst):
 dst.meshes=[n for n in src.meshes if n.startswith('SM_KOD_A12_') and not any(k in n for k in ('Room','Route','Directory','Level'))]
 dst.objects=['Eye | 2','Eye | 4']
for o in dst.objects:
 rig.objects.link(o);o.location+=V((-15,-28,46.8));o.hide_render=False;o.hide_viewport=False
lib={m.name:m for m in dst.meshes}
for m in lib.values():
 for i,ma in enumerate(m.materials):
  if ma.name=='M_A12_LED':m.materials[i]=material('black')
def rows(path):return list(csv.DictReader(open(path,encoding='utf-8-sig')))
with tempfile.TemporaryDirectory(dir=R) as folder:
 z=zipfile.ZipFile(p0/'P01_Modules.zip')
 for fn in z.namelist():
  if fn.endswith('.png') and 'Pantry/' in fn:z.extract(fn,folder)
 for fn in z.namelist():
  if not fn.endswith('.fbx') or ('Corridor/' not in fn and 'Pantry/' not in fn):continue
  b.ops.import_scene.fbx(filepath=z.extract(fn,folder))
  ob=b.context.selected_objects[0];me=ob.data;name=Path(fn).stem.replace('_PAL','');lib[name]=me;me.name=name
  if 'Corridor/' in fn:
   for i,m in enumerate(me.materials):me.materials[i]=D.materials.get(m.name.split('.')[0]) or m
  else:
   ma=D.materials.get('OF009 palette')
   if not ma:
    ma=D.materials.new('OF009 palette');ma.use_nodes=True;node=ma.node_tree.nodes.new('ShaderNodeTexImage');node.image=D.images.load(str(Path(folder)/'Pantry/Palette/T_Pantry_BaseColor.png'));node.image.pack();node.image.filepath='//Textures/T_Pantry_BaseColor.png';node.interpolation='Closest';ma.node_tree.links.new(node.outputs[0],ma.node_tree.nodes['Principled BSDF'].inputs[0])
   me.materials.clear();me.materials.append(ma)
  D.objects.remove(ob,do_unlink=True)
def reuse(k,x,y,z,a=0,c=shell):
 name=k if k.startswith('SM_') else 'SM_KOD_A12_'+k+'_v01'
 return put(c,name,lib[name],(x,y,z),a)
for r in rows(p0/'Corridor/Layout.csv'):
 k=r['Source'];x,y,z,a=[float(r[t]) for t in ['Local_X_cm','Local_Y_cm','Local_Z_cm','Yaw_deg']]
 if any(t in k for t in ['Door','Lever','Room','Slab','Ceiling','Vent','Print']):continue
 if x>=199 and y>=450 and any(t in k for t in ['Wall','Skirt','Scuff','Outlet']):continue
 reuse(k,x-1300,y-3610,z,a,cap if r['Collection'].startswith('02') else shell)
# Offset from the P0 spine leaves 160 cm to the new east junction.
masters={}
def master(key,w,d,h,m,bev=.08):
 n='SM_KOD_A11_'+key+'_v01';o=box(assets,n,0,0,-h/2,w,d,h,m,bev);o.location=(0,0,0);masters[key]=o;return o
def inst(key,c,x,y,z,a=0):
 o=masters[key].copy();c.objects.link(o);o.location=pos(x,y,z);o.rotation_euler.z=math.radians(a);return o
master('Wall160',160,10,300,'M_A12_Plaster');inst('Wall160',shell,-1095,-3080,150,90)
master('Skirt158',158,2,10,'M_A12_Cross');inst('Skirt158',shell,-1101,-3079,5,90)
for x in (-1500,-1100):reuse('Wall',x,-2810,0)
reuse('Portal180',-1300,-2810,0)
for y in (-2800,-2600,-2400,-2200):reuse('Portal100' if y==-2800 else 'Wall',-1500,y,0,90)
for x in (-1346,-1054):
 reuse('LiftFrame',x-90,-2004,0)
 for i in [-75.75,.2]:reuse('LiftLeaf',x+i,-2004,.54)
reuse('CallPanel',-1208,-2003,103)
# Keep a single shared pantry wall. Return walls start beyond its outer face.
for x,y,w,d in [(-1615,-3360,10,400),(-1460,-3565,300,10),(-1460,-3155,300,10),(-895,-3260,10,400),(-995,-3460,190,10),(-995,-3060,190,10)]:
 box(room,'Return',x,y,0,w,d,300,'plaster')
for x,y,w in [(-1460,-3360,300),(-995,-3260,190)]:
 box(room,'Ceiling',x,y,300,w,400,6,'tile');box(room,'Finish',x,y,-1,w,400,1,'stone');area(room,(x,y,286),56)
for r in rows(p0/'Pantry/Layout.csv'):
 reuse(r['模型'],-1310-float(r['Y厘米']),-3560+float(r['X厘米']),float(r['Z厘米']),90+float(r['绕Z角度']),room)
for i in range(3):
 box(shell,'Studio front',*[ (328,-2805,0,256,10,300),(578,-2805,0,44,10,300),(506,-2805,220,100,10,80)][i],'plaster')
for i in range(8):reuse('Skirt100',-900,-2800+100*i,0,90)
for x in [-1200,490]:area(shell,(x,-2900,282),34)
box(shell,'East return',-1000,-2805,0,200,10,300,'plaster')
# Hinge at inner arris, 4 mm latch and hinge reveals, 6 mm top.
hinges={}
for key,x,y,a in [('Studio',506,-2810,0),('Meeting',-1100,-3260,-90),('Pantry',-1300,-3360,90),('Office',-1500,-2700,90)]:
 def point(u,v,z):return tuple(V((x,y,z))+rot(a)@V((u,v,0)))
 frame=reuse('DoorFrame',*point(-50,0,0),a,doors);frame['fixed']=key
 h=put(doors,'Pivot '+key,None,point(-44.6,9.8,0),a);h.empty_display_size=.08;h['rest']=a;hinges[key]=h
 for k,u,v,z in [('DoorLeaf',0,-4,.9),('Lever',80.5,-4,97.9)]:
  o=reuse(k,0,0,0,0,doors);o.parent=h;o.location=V((u,v,z))*.01
  if k=='DoorLeaf':o.scale=(89.2/90,1,213.5/214)
 if key!='Office':box(doors,'Flush '+key,*point(0,5,-.6),90,10,.6,'steel',.04,a)
# Sign layers are composited in the material. Each switch can be muted independently.
bindings=json.loads((R/'Bindings.json').read_text())
def plate(k,x,y,z,w,h,a,c=signs):
 tag='Panel'+str(w).replace('.','p')
 if tag not in masters:master(tag,w,1,h,'iron',.14)
 o=inst(tag,c,x,y,z,a);o['binding']=k
 ma=D.materials.get('B01 '+k)
 if not ma:
  ma=D.materials.new('B01 '+k);ma.use_nodes=True;n=ma.node_tree.nodes;link=ma.node_tree.links.new;bs=n['Principled BSDF'];bs.inputs['Roughness'].default_value=.48
  for j,fn in enumerate(bindings[k]['layers']):
   t=n.new('ShaderNodeTexImage');t.image=D.images.load(str(R/'Textures'/fn));t.location=(-1050,340-j*350)
   if not j:out=t.outputs[0];continue
   a1=n.new('ShaderNodeMath');a1.operation='MULTIPLY';a1.inputs[1].default_value=1;a1.name=a1.label='B01_'+fn.split('_')[-2];a1.location=(-710,260-j*340);link(t.outputs[1],a1.inputs[0])
   mix=n.new('ShaderNodeMixRGB');mix.location=(-680+j*230,320-j*215);link(a1.outputs[0],mix.inputs[0]);link(out,mix.inputs[1]);link(t.outputs[0],mix.inputs[2]);out=mix.outputs[0]
  link(out,bs.inputs[0]);link(out,bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.78 if k=='Level' else 0
 me=D.meshes.new(k+' print');me.from_pydata([(-w*.00498,-.0051,-h*.00495),(w*.00498,-.0051,-h*.00495),(w*.00498,-.0051,h*.00495),(-w*.00498,-.0051,h*.00495)],[],[(0,1,2,3)])
 u=me.uv_layers.new(name='UV0')
 for i,t in enumerate([(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=t
 me.materials.append(ma);f=put(c,'B01 '+k,me,(x,y,z),a);f.parent=o;f.location=(0,0,0);f.rotation_euler.z=0
plate('Studio',437,-2810.65,158,33,15,0);plate('Meeting',-1100.65,-3191,158,33,15,-90)
plate('Office',-1499.35,-2631,158,33,15,90);plate('Directory',-1499.3,-2500,164.5,120,145,90)
plate('Fork',-1200,-2799.3,255,160,64,180);plate('Turn',589,-2900,158,100,34,-90)
for x in [-1346,-1054]:plate('Level',x,-2008.95,232,30,10,0)
for y in [-2940,-2860]:box(signs,'Mullion',591,y,0,3,2,300,'iron')
def cam(n,xyz,target,lens,shift=0):
 d=D.cameras.new(n);d.lens=lens;d.shift_y=shift;d.clip_start=.025;d.clip_end=500
 o=put(rig,'A11 '+n,d,xyz);o.rotation_euler=(pos(*target)-o.location).to_track_quat('-Z','Y').to_euler();return o
for r in rows(p0/'Corridor/Cameras.csv'):
 def coords(pre):return [float(r[pre+i+'_cm'])+offset for i,offset in zip('XYZ',[-1500,-2800,0])]
 cam(r['View'],coords(''),coords('Aim_'),float(r['Lens_mm']))
cam('Pantry',(-1133,-3233,153),(-1345,-3360,135),24)
cam('End',(287,-2937,153),(560,-2842,153),21)
cam('Meeting',(-1274,-3102,153),(-1090,-3229,142),24)
cam('Map',(-1305,-2523,153),(-1500,-2500,160),25)
cam('Branch',(-1220,-2660,153),(-1130,-3020,144),20)
def angle(key,v):h=hinges[key];h.rotation_euler.z=math.radians(h['rest']+v)
angle('Studio',45)
for m in list(S.timeline_markers):S.timeline_markers.remove(m)
S.camera=D.objects['Door']
assets.hide_render=True;assets.hide_viewport=True
def save():
 for ar in b.context.screen.areas:
  if ar.type=='VIEW_3D':
   ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False
 D.orphans_purge(do_recursive=True)
 for im in D.images:
  if im.source=='FILE' and not im.packed_file:
   if not Path(b.path.abspath(im.filepath)).exists():print('MISSING',im.filepath)
   else:im.pack()
 b.ops.wm.save_as_mainfile(filepath=str(R/'A_OF011_v01.blend'),relative_remap=True)
exec((R/'Source/extras.py').read_text())
save()
