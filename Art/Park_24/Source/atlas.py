"""Forty-eight modelled depth studies for secondary, non-enterable windows."""
import bpy as b, json,math,random
from mathutils import Vector as V
from math import sin,cos,pi,tau
from pathlib import Path
R=Path(__file__).resolve().parents[1];b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='P24 | Window studies';C=s.collection
exec((R/'Source/geometry.py').read_text())
random.seed(24121)
b.context.preferences.filepaths.save_version=0
def ink(n,h,g=.0):
 m=mat(n,h,.612,0,g)
 return m
wall=[ink('Finish '+str(i),h)for i,h in enumerate(['ecd8cd','d0ccbb','a4bbc1','a9a199','b09872','b4a491','d3cdc5'])]
dark=ink('Shadow','1b222a');wood=ink('Walnut','6e4836');metal=ink('Dark trim','3d4142');pale=ink('Pale oak','c09469')
desk=ink('Desk','837a6d');white=ink('Ivory','f1ead9');leaf=ink('Plant','283e30')
lit=ink('Desk lamp','fff3c8',3.43);screen=ink('LCD','c5ecff',1.139)
blind=ink('Weave','988675');sofas=[ink('Textile '+h,h)for h in ['684b39','25535e','854838','53656a','687066']]
for i in range(48):
 home=i<24
 r=U(.52,.95);finish=pick(wall)
 def rect(m,x,y,z,w,d,h,a=0):box(m,x,y,z,w,d,h,a)
 # Each model has a front plane at y=0. Depth is tapered below before packing.
 rect(finish,0,3.94,1.54,5.13,.13,3.21)
 for a in [-1,1]:rect(pick([finish,desk]),a*2.56,1.922,1.516,.108,4.18,3.23)
 rect(white,0,1.97,3.066,5.19,4.23,.128)
 rect(pick([wood,desk,metal]),0,1.97,-.061,5.19,4.16,.12)
 side=pick([-1,1])
 if home:
  if rnd()<.749:
   rect(wood,1.315*side,3.743,1.808,1.238,.094,.981)
   rect(pick(sofas),1.315*side,3.681,1.808,1.069,.038,.842)
  tall=U(1.61,2.625);x=-1.666*side
  rect(wood,x,3.441,tall*.5,1.127,.672,tall)
  for j in range(4):
   rect(metal,x,3.085,.258+j*.403,1.026,.041,.37)
   for u in range(7):
    h=U(.14,.343)
    if rnd()>.31:rect(pick(wall+sofas),x-.417+u*.118,3.022,.076+j*.403+h/2,.092,.135,h)
  if i%3:
   m=pick(sofas);x=.697*side
   rect(m,x,1.997,.337,2.625,.904,.632);rect(m,x,2.383,.727,2.652,.239,.649)
   for j in [-1,1]:
    rect(m,x+1.259*j,2,.49,.248,.932,.832)
    rect(pick(wall),x+.867*j,2.125,.841,.436,.239,.419,.1*j)
   rect(metal,x,1.055,.372,1.513,.651,.078)
  else:
   rect(pale,.411,1.545,.414,2.69,1.982,.721)
   rect(white,.411,1.545,.822,2.684,1.948,.218)
   rect(pick(sofas),-.348,1.551,.939,.792,1.96,.054)
  if rnd()<.873:
   u=1.914*side;t=U(1.12,1.913)
   cyl(metal,u,2.012,.005,.035,t)
   rod(lit,(u,2.012,t-.081),(u,2.012,t+.327),.301,16,.18)
  if rnd()<.72:
   x=U(-.92,.83)
   cyl(metal,x,1.854,2.213,.014,.8)
   rod(lit,(x,1.854,2.117),(x,1.854,2.432),.396,18,.077)
 else:
  # Meeting suites, fitted ceilings, roller blinds, different desk orientations.
  for j in range(3):
   y=.568+1.317*j
   rect(metal,0,y,3,5.101,.025,.02)
   for f in [-1,1]:
    if rnd()<.78:rect(lit,1.24*f,y,2.89,1.235,.313,.121)
  if i%4==0:
   rect(white,.261,3.807,1.672,3.48,.105,1.462)
   rect(dark,.161,3.708,1.657,1.98,.116,1.107)
  else:
   for j in range(6):
    rect(pick([metal,finish]),(j-2.5)*.797,3.483,.752,.78,.801,1.489)
    rect(wood,(j-2.5)*.797,3.065,1.247,.265,.036,.041)
   if i%2:rect(white,.338,3.737,2.145,2.632,.187,.979)
  for y in [2.361,1.027]:
   rect(pick([desk,wood,white]),0,y,.787,4.54,.736,.075)
   for j in range(3):
    x=(j-1)*1.493+U(-.217,.217)
    for a in [-1,1]:rect(metal,x+.651*a,y,.372,.054,.621,.756)
    if i%4 and rnd()<.87:
     rect(dark,x,y,.947,.07,.153,.301)
     rect(pick([screen,dark,dark,metal]),x,y,1.211,.794,.095,.476,U(-.35,.35))
    if rnd()<.844:rect(pick(sofas),x+U(-.21,.396),y-.492,.768,.495,.151,.827,U(-.56,.56))
 if rnd()<.824:
  x=pick([-1,1])*U(1.345,2.17)
  cyl(wood,x,.501,.005,.195,.51)
  for j in range(13):
   a=U(0,tau);h=U(.762,1.78);t=U(.193,.55)
   rod(leaf,(x,.5,.437),(x+t*cos(a),.52+t*sin(a),h),.069,5,.019)
 # Folded curtains / varied blind heights are part of the interior plane.
 for sign in [-1,1]:
  if home or rnd()<.21:
   mx=random.randint(2,10) if rnd()<.74 else 1
   for j in range(mx):rect(pick([metal,blind] if j%2 else [finish,desk]),sign*(2.49-.094*j),.141,1.52,.117,.09,3.04)
 if not home and rnd()<.61:
  cover=U(.27,2.04) if i%3 else .137
  rect(pick([blind,desk,white]),0,.136,3.012-cover/2,5.13,.06,cover)
  for j in range(int(cover/.088)):rect(metal,0,.091,3.01-j*.088,5.13,.01,.009)
  rect(dark,0,.105,3.011-cover,5.102,.083,.033)
 # Horizontal parallax is intentionally limited to the actual window reveal.
 for j,p in enumerate(B.v):
  x,y,z=p;f=1/(1+max(y,0)*.139)
  B.v[j]=(x*f,y,(z-1.54)*f)
 o=done('Suite '+str(i));o.location=((i%8-3.5)*5.12,0,(i//8-2.5)*3.072)
w=s.world=b.data.worlds.new('Overcast');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.61
for n,p,e in [('Warm wash',(3,-6,6),2.71),('Cool return',(-2,-4,1),1.23)]:
 l=b.data.lights.new(n,'SUN');l.energy=e;l.angle=.38
 t=obj(n,l);t.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
cam=b.data.cameras.new('Film');cam.type='ORTHO';cam.ortho_scale=40.96
s.camera=obj('Atlas',cam,(0,-21,0));s.camera.rotation_euler.x=pi/2
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.max_bounces=2;s.cycles.use_denoising=False
s.render.resolution_x=2560;s.render.resolution_y=1152;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.filepath='//../Graphics/Interiors.png'
b.ops.wm.save_as_mainfile(filepath=str(R/'Parts/Interiors.blend'),compress=True,relative_remap=False)
b.ops.render.render(write_still=True)
