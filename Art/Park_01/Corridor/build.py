"""A / P0   Blender 4.3.2. Open the B01 Hall.blend and run this script on a copy."""
import bpy as b, sys, csv, json, math
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parent
src=Path(b.data.filepath)
assert src.stem=='Hall', 'Load Bilingual_01/Scenes/Hall.blend'
B=src.parents[1]
s=b.context.scene
s.render.resolution_percentage=100
s.render.resolution_x=1440;s.render.resolution_y=810
b.context.preferences.filepaths.save_version=0
s.render.threads_mode='FIXED';s.render.threads=2
O=b.data.objects; mats=b.data.materials
X0,Y0=200,-810
def csvfile(name,headers,rows):
 with (R/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(headers);w.writerows(rows)
def newcol(name,parent=None):
 c=b.data.collections.new(name)
 (parent or s.collection).children.link(c)
 return c
root=newcol('P01 | OF_011 | A v01')
shell=newcol('01 | Corridor modular shell',root)
cap=newcol('02 | Removable southern daylight stop',root)
east=newcol('03 | Meeting Room east • B01',root)
west=newcol('04 | OF_009 west • reserved',root)
trim=newcol('05 | Corridor fittings',root)
cams=newcol('06 | 153cm + lighting',root)
for n in ('SM_KOD_A12_Backdrop_v01','Bounce.006'):
 o=O[n];o.hide_render=True;o.hide_viewport=True
# Keep a reusable library of independent components, authored in centimetres.
variants={}; pieces=[]; origins={};faces=[];verts=[];ks=[]
def box(x,y,z,w,d,h,k):
 offset=len(verts)
 verts.extend([(.01*(x+i*w),.01*(y+j*d),.01*(z+l*h)) for l in range(2) for i,j in [(0,0),(1,0),(1,1),(0,1)]])
 for q in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
  faces.append([offset+i for i in q]);ks.append(k)
def kit(k,bevel=.06):
 name='SM_KOD_A11_'+k+'_v01'
 me=b.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 slots=list(dict.fromkeys(ks))
 for m in slots:me.materials.append(mats.get('M_A12_'+m) or mats['M_A11_'+m])
 uv=me.uv_layers.new(name='UV0')
 for p,slot in zip(me.polygons,ks):
  p.material_index=slots.index(slot)
  axis=max(range(3),key=lambda n:abs(p.normal[n]))
  size={'Plaster':1.10,'Wood':.9,'Cross':.5,'Brush':.5,'Ceil':.60}.get(slot,1.)
  for idx in p.loop_indices:
   v=me.vertices[me.loops[idx].vertex_index].co
   u=v[1 if axis==0 else 0];t=v[1 if axis==2 else 2]
   if slot=='Art':u,t=u/.63,t/.83
   uv.data[idx].uv=(u/size,t/size)
 variants[k]=(me,.01*bevel)
 verts.clear();faces.clear();ks.clear()
def put(k,x,y,z=0,a=0,c=shell):
 if k in variants:
  me,w=variants[k];o=O.new(me.name,me)
  if w:
   md=o.modifiers.new('Edge finish','BEVEL');md.width=w;md.segments=2;md.harden_normals=True
   o.modifiers.new('Normals','WEIGHTED_NORMAL')
  ref=me.name
 else:
  ref='SM_KOD_A12_'+k+'_v01';o=O[ref].copy();o.parent=None;o.animation_data_clear()
 c.objects.link(o);o.location=(x*.01,y*.01,z*.01);o.rotation_euler=(0,0,math.radians(a))
 pieces.append([o.name,ref,c.name,x-X0,y-Y0,z,a,x,y]);origins.setdefault(k,o)
 return o
def addlight(n,x,y,z,watts,color=(1,.97,.91),size=1.16,height=.32,rx=0):
 l=b.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=size;l.size_y=height;l.energy=watts;l.color=color
 o=O.new(n,l);cams.objects.link(o);o.location=(x*.01,y*.01,z*.01);o.rotation_euler[0]=rx
# 10 cm portal return under retained 180 cm opening. Entire top flush at Z0.
box(0,0,-10,180,10,9,'Joint');box(0,0,-1,180,10,1,'Brush');kit('Sill180',.04)
put('Sill180',210,-10)
for l in (50,150):
 box(0,0,0,l,10,300,'Plaster');kit('Wall'+str(l))
# Exactly one shared boundary, avoid duplicating the walls of the previous scene.
for x,run in [(200,[(0,150),(150,0),(350,200),(550,200),(750,50)]),(410,[(0,50),(50,200),(250,0),(450,200),(650,150)])]:
 for start,w in run:put({0:'Portal100',50:'Wall50',150:'Wall150',200:'Wall'}[w],x,Y0+start,0,90)
box(0,0,0,98,2,9.6,'Cross');box(0,.2,9.6,98,1.8,.4,'Trim');kit('Skirt98')
# Two distinct centres: east 1207, west unnumbered OF_009 test reserve.
for x,y,sg,c in [(200,-560,1,west),(400,-460,-1,east)]:
 put('DoorFrame',x,y-50*sg,0,90*sg,c)
 put('DoorLeaf',x-3*sg,y-45*sg,1,90*sg,c)
 put('Lever',x-3*sg,y+36*sg,98,90*sg,c)
 # 1.3 cm door casing projects only 2 cm past each side.
 for ya,yb in [(Y0,y-52),(y+52,-10)]:
  while yb-ya>99:
   put('Skirt100',202 if sg==1 else 400,ya,0,90);ya+=100
  if yb-ya>0:
   assert yb-ya==98
   put('Skirt98',202 if sg==1 else 400,ya,0,90)
def load(path,name):
 im=b.data.images.load(str(B/path));im.name=name;im.pack()
 return im
r=put('Room1206',400,-374.5,150.5,-90,east)
r.name='SM_KOD_A11_DoorSign_Meeting_v01';pieces[-1][0]=r.name
m=mats['M_A12_Room1206'].copy();m.name='M_A11_DoorMeeting'
for slot in r.material_slots:
 if slot.material.name=='M_A12_Room1206':
  slot.link='OBJECT';slot.material=m
for n,t in [('N01_Icon','Door_Meeting'),('B01_Text','Door_Meeting_Text'),('B01_Data','Door_Meeting_Data')]:
 node=m.node_tree.nodes[n];node.label=t
 p=('Textures/' if n.startswith('N01') else 'Layers/dual/')+t+'.png'
 node.image=load(p,n[:3]+'_'+t)
m['N01_icon']='Door_Meeting'
for k in list(m.keys()):
 if isinstance(m[k],str):m[k]=m[k].replace('Studio','Meeting')
# Floor, ceiling, fixtures. Same material grain and module scale as A12.
for j in range(4):
 y=Y0+200*j
 put('Slab',200,y,-10);put('Slab',200,y,300.9)
 put('CeilingLightBay' if j else 'Ceiling',200,y,300)
 if j:
  put('Luminaire',240,y+85,296)
  addlight('A11 panel',300,y+100,294.5,[0,26,29,22][j])
for j in range(8):
 for i in range(2):
  a=(i+j*3+i*j)%4
  put('Traffic' if (i,j) in [(0,2),(1,3),(0,6)] else 'Tile',200+100*(i+(a in (1,2))),Y0+100*(j+(a in (2,3))),0,90*a)
put('Vent',272,-699,299.5,0,trim)
# A removable daylight stop with recessed glazing and levelling blind.
box(0,0,0,200,10,80,'Plaster');box(0,0,267,200,10,33,'Plaster')
for x in [0,186]:box(x,0,80,14,10,187,'Plaster')
kit('CapWall')
put('CapWall',200,-820,c=cap)
for x in [200,300]:put('Skirt100',x,-810,c=cap)
box(0,0,0,172,1,187,'Light')
for x in (0,84,168):box(x,1,0,4,5,187,'Trim')
for z in (0,183):box(4,1,z,164,5,4,'Trim')
box(4,1,137,164,5,3,'Trim');kit('CapWindow')
put('CapWindow',214,-819,80,c=cap)
box(0,0,0,180,13,2.5,'Grey');kit('SillWindow')
put('SillWindow',210,-813,79.5,c=cap)
box(0,0,174,172,3,6,'White')
for i in range(31):box(0,0,21+5*i,172,3.3,.85,'Grey')
for x in (12,158):box(x,1.4,21,.45,.2,153,'Grey')
kit('CapBlind')
put('CapBlind',214,-813,84,c=cap)
addlight('A11 south bounce',300,-805,182,84,(.68,.84,1),1.45,1.6,math.pi/2)
# A framed, wordless original print shared with the studio. Preserve the base only.
m=mats.new('M_A11_Art');m.use_nodes=True;nt=m.node_tree
im=nt.nodes.new('ShaderNodeTexImage');im.image=load('Textures/River.png','N01_River')
nt.links.new(im.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
box(-4,-2.7,-4,71,2.7,91,'White')
for x in (-5,67):box(x,-3,-5,1,3,93,'Trim')
for z in (-5,87):box(-4,-3,z,71,3,1,'Trim')
box(0,-2.8,0,63,.1,83,'Art');kit('Print')
put('Print',200,-300,112,90,trim)
# Door access reader with independent locating plate & inset contact area.
box(0,-1,0,8.6,1,12.5,'Brush');box(.4,-2.1,.4,7.8,1.1,11.7,'Trim')
box(.9,-2.3,1.5,6.8,.2,7.3,'Glass');box(2.7,-2.3,10.2,3.2,.2,.35,'Amber')
kit('Reader',.1)
put('Reader',400,-522,104,-90,east)
# Local scuffs, sparse and irregular. All marks stay independent from the wall.
import random
rng=random.Random(2601)
for j in range(21):
 if rng.random()<.33:continue
 box(j*1.6,-.025,math.sin(j/3.5)*.31+rng.uniform(-.25,.24)-j*.028,rng.uniform(.5,2.1),.025,rng.uniform(.025,.14),'Grey')
kit('Scuff',0)
for x,y,z,a in [(200,-334,24,90),(400,-278,29,-90),(400,-598,62,-90),(200,-448,14,90)]:
 put('Scuff',x,y,z,a,trim)
# Low profile utility outlets next to the frames
box(0,-.85,0,8.6,.85,8.6,'White')
for x in (2.9,5.3):
 for z in (2.2,5.5):box(x,-.94,z,.35,.095,1.05,'Grey')
box(4.1,-.94,3.2,.35,.095,.95,'Grey')
kit('Outlet')
put('Outlet',400,-338,28,-90,trim)
put('Outlet',200,-641,28,90,trim)
# Preserve frame 1..91 and add shots after them.
shots=[]
for f,n,pos,tar,mm in [(101,'South',(324,293,153),(301,-403,148),21),(111,'North',(262,-626,153),(306,239,142),23),(121,'Door',(224,-375,153),(400,-440,136),29),(131,'Approach',(249,-87,153),(358,-510,132),23)]:
 cam=b.data.cameras.new(n);cam.lens=mm;cam.clip_start=.04;cam.clip_end=75
 o=O.new('Eye 153 | '+n,cam);cams.objects.link(o)
 o.location=Vector(pos)*.01;o.rotation_euler=(Vector(tar)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 marker=s.timeline_markers.new(n,frame=f);marker.camera=o
 shots.append([f,n,*pos,*tar,mm])
s.render.filepath='//View_';s.frame_end=131;s.frame_set(101)
csvfile('Cameras',['Frame','View','X_cm','Y_cm','Z_cm','Aim_X_cm','Aim_Y_cm','Aim_Z_cm','Lens_mm'],shots)
csvfile('Layout',['Instance','Source','Collection','Local_X_cm','Local_Y_cm','Local_Z_cm','Yaw_deg','Hall_X_cm','Hall_Y_cm'],pieces)
record=json.loads((B/'Scenes/Hall.json').read_text())
record.append(dict(object=r.name,material='M_A11_DoorMeeting',surface='Door',icon='Door_Meeting',layers=['Door_Meeting_Text','Door_Meeting_Data'],keys=['Room.DisplayId','Room.Meeting'],room='Meeting'))
(R/'Bindings.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
s['A11_origin_cm']='(200, -810, 0) in Hall'
s['A11_version']='A_OF011_v01 P0 + unnumbered west test door'
s['A11_preview']='101 South • 111 North • 121 Door • 131 Approach'
b.context.view_layer.update()
assert all(im.packed_file for im in b.data.images if im.type=='IMAGE' and im.source=='FILE')
b.ops.wm.save_as_mainfile(filepath=str(R/'A_OF011_v01.blend'),compress=True)
print('Saved',len(pieces),len(origins),len(variants),[i.name for i in r.data.materials],[i.material.name for i in r.material_slots])
