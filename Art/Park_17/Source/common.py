"""Shared readers and placement. Work in metres, Z up. The caller supplies R."""
import bpy as b, math, sys, csv, os,json,random
from math import sin,cos,pi
from mathutils import Matrix,Vector as V
s=b.context.scene
b.context.preferences.filepaths.save_version=0
C=R.parent/'Components'
P=R.parent/'Park_15'
A=R.parent/'AI_Tasks'
def group(k,parent=None):
 c=b.data.collections.new(k);(parent or root).children.link(c);return c
def empty(k,c):
 o=b.data.objects.new(k,None);c.objects.link(o);o.empty_display_size=.04;return o
def bins(obs):
 lo=[min(p[i] for p in obs) for i in range(3)];hi=[max(p[i] for p in obs) for i in range(3)]
 return lo+hi
def bounds(o):
 return bins([o.matrix_world@V(p) for p in o.bound_box])
def center(o):
 return o.matrix_world@(sum([V(q) for q in o.bound_box],V())*.125)
def camera(k,xyz,aim,f,sy=0):
 d=b.data.cameras.new('P17 '+k);d.lens=f;d.clip_start=.018;d.clip_end=420;d.shift_y=sy
 o=b.data.objects.new(d.name,d);s.collection.objects.link(o);o.location=xyz;o.rotation_euler=(V(aim)-V(xyz)).to_track_quat('-Z','Y').to_euler();return o
def table(path,cols,rows):
 with path.open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
def load(lib,keys):
 with b.data.libraries.load(str(lib),relative=False,link=True) as (avail,d):
  assert set(keys)<=set(avail.meshes),set(keys)-set(avail.meshes);d.meshes=keys
 for m in d.meshes:parts[m.name]=m
parts={};counts={}
def place(n,x,y,z,ang=0,scale=1,coll=None,tilt=0):
 m=parts[n];counts[n]=counts.get(n,0)+1
 o=b.data.objects.new(zone+'_'+n+'_%03d'%counts[n],m);(coll or col).objects.link(o)
 o.location=(x,y,level+z);o.rotation_euler=(0,tilt,ang);o.scale=scale if type(scale)==tuple else (scale,)*3
 o['P17_ID']=n;o['Use']=zone
 return o
bag='SM_KOD_CDL_Bag_Lite_v02'
def walker(x,y,h,a,carrying=False,z=.004):
 scale=h/1.75
 place('Fit_Bag' if carrying else 'Fit_Walk',x,y,z,a,scale,fit)
 if carrying:place(bag,x+(.314*cos(a)+.096*sin(a))*scale,y+(.314*sin(a)-.096*cos(a))*scale,z+.774*scale-.3897,a+pi/2,1,fit)
def save(filename,cam=None):
 if cam:
  s.camera=b.data.objects['P17 '+cam];s.render.resolution_x=1440;s.render.resolution_y=864;s.render.resolution_percentage=65
  s.render.image_settings.file_format='PNG';s.render.engine='CYCLES'
  for area in b.context.screen.areas:
   if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA'
 for lib in b.data.libraries:
  if lib.parent:continue
  old=Path(b.path.abspath(lib.filepath)).resolve()
  assert old.exists(),old
  lib.filepath='//'+os.path.relpath(old,R/'Scenes')
 b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/filename),compress=True,relative_remap=False)
