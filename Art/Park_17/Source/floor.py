"""Install A12 after adjusting the floor plan. Invoke with the P15 A block open."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
root=b.data.collections['KOD A'];level=46.8
exec((R/'Source/plan.py').read_text())
s.name='P17 A12';s.frame_set(615)
load(C/'ShopKit.blend',['Fit_Bag','Fit_Walk',bag,'Planter','Cut_Gum','Cut_White','Cut_Dawn'])
load(R/'Parts/OfficeKit.blend',[r['id'] for r in csv.DictReader((R/'Parts/Registry.csv').open())])
zone='A12'
fit=group('P17 A Fit');fit.hide_render=True
walker(-4.388,-29.91,1.75,pi/2,True)
walker(-4.19,-28.707,1.62,-pi/2)
walker(-12.876,-31.382,1.75,0,True)
walker(-11.69,-31.76,1.87,pi)
walker(4.96,-26.81,1.73,pi)
walker(-9.82,-33.27,1.62,pi/2)
walker(-13.45,-21.56,1.81,pi)
col=group('P17 A | 01 • Jambs')
def slab(k,x,y,z,w,d,h,mat,rad=.002):
 v=[(a*w*.5,b*d*.5,c*h*.5) for c in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
 m=b.data.meshes.new(k);m.from_pydata(v,[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)])
 m.materials.append(b.data.materials['KM_'+mat]);o=b.data.objects.new(k,m);col.objects.link(o);o.location=(x,y,z+level)
 mod=o.modifiers.new('Arris','BEVEL');mod.width=rad;mod.segments=3;mod.harden_normals=True
 return o
for num,x,y,w,t,style,mat in [('1206',4.954,-28.05,1.328,.050,'Studio','Lacquer'),('1207',-10.95,-32.75,1.3,.05,'Review','Graphite')]:
 office=num=='1206';yaw=0 if office else -pi/2
 def member(k,u,v,z,b0,d,h,m,rad=.002):
  o=slab(num+' • '+k,x+u*cos(yaw)-v*sin(yaw),y+v*cos(yaw)+u*sin(yaw),z,b0,d,h,m,rad)
  o.rotation_euler.z=yaw
 for side in (-1,1):
  member('Jamb',side*(w-t)/2,0,1.075,t,.153,2.15,mat)
  member('Stop',side*((w-2*t)/2-.006),-.023,1.075,.012,.022,2.15,'Graphite')
  member('Inlay',side*(w-t)/2,-.077,1.075,.008,.002,2.147,'Satin',.0005)
  member('Shoe',side*(w-t)/2,0,.061,t+.004,.157,.122,'Satin')
 member('Head',0,0,2.176,w,.153,.052,mat)
 member('Threshold',0,0,.003,w-2*t,.15,.006,'Satin')
 hinge=(5.539,-27.943) if office else (-10.851,-32.165)
 o=place('Door_'+style,*hinge,.001,yaw)
 ctrl=empty('CTRL '+num,col);ctrl.location=(*hinge,level);ctrl['Open']=1.
 ctrl.id_properties_ui('Open').update(min=0,max=1)
 d=o.driver_add('rotation_euler',2).driver;v=d.variables.new();v.name='turn';v.targets[0].id=ctrl;v.targets[0].data_path='["Open"]'
 d.expression='3.14159265359-1.57079632679*turn' if office else f'{yaw}+1.57079632679*turn'
place('Visitor_Call',3.75,-28.118,1.174)
place('Visitor_Call',-11.018,-31.73,1.106,-pi/2)
holder=group('P17 A | 02 • DSG v02')
anchor=empty('1207 • status and sign',holder)
with b.data.libraries.load(str(A/'D_Signs/D_Signs_v02/Detail/DSG_Meeting_v02.blend'),link=False) as (src,dst):
 dst.collections=[k for k in src.collections if not k.startswith(('90','99'))]
for c in dst.collections:holder.children.link(c)
for o in holder.all_objects:
 if o!=anchor and not o.parent:o.parent=anchor
anchor.location=(-11.001,-31.73,level);anchor.rotation_euler.z=-pi/2
col=group('P17 A | 03 • Gallery')
def wash(x,y,z,tgt,power=26,size=.64):
 l=b.data.lights.new('Picture wash','AREA');l.energy=power;l.color=(1,.808,.583);l.shape='DISK';l.size=size
 o=b.data.objects.new(l.name,l);col.objects.link(o);o.location=(x,y,z+level)
 o.rotation_euler=(V(tgt)-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
def potted(x,y,z,h,a):
 place('Planter',x,y,z,a,h)
 place('Cut_Gum',x,y,z+.026*h,a-.73,h)
 place('Cut_Dawn',x+.019,y+.013,z+.06*h,a+.331,h*.92)
for idx,x in enumerate([-3.343,.47,4.05]):
 place('Relief_'+str(idx),x,-30.658,1.54,pi)
 wash(x,-29.852,2.765,(x,-30.66,1.54),24,.4)
for x in (-1.435,2.345):place('Screen_120',x,-30.655,.005,pi)
for i in range(10):place('Baffle_150',-9.405+i*1.516,-29.974,2.89)
for y in (-25.168,-23.963):place('Screen_120',-9.042,y,.005,-pi/2)
place('Bench_160',-9.357,-24.572,.004,-pi/2)
wash(-10.08,-24.74,2.825,(-9.06,-24.56,1.44),43,.7)
potted(-9.46,-23.332,.005,1.48,.731)
col=group('P17 A | 04 • Handoff')
zone='A1206'
place('Dispatch_Pad',3.594,-27.735,.871,pi)
place('SM_KOD_CDL_Bag_Hero_v03',3.594,-27.735,.9015,pi)
place('SM_KOD_CDL_Ticket_Hero_v03',3.5335,-27.654565,1.0245,pi)
potted(5.62,-24.65,.006,1.14,.02)
col=group('P17 A | 05 • Review')
zone='A1207';prefix='SM_KOD_B03_C01_'
place('Colour_Notebook',-5.272,-33.308,.701,-pi/2)
place(prefix+'ThrownVase',-5.222,-34.524,.701,.51)
place('Cut_Gum',-5.222,-34.524,.715,.95,.78)
place('Cut_White',-5.222,-34.524,.718,-.32,.69)
place('Fan_Deck',-5.175,-33.61,.701,-1.807)
place(prefix+'AmberCup',-5.284,-34.245,.701,.017)
place(prefix+'BlueBowl',-5.22,-32.936,.701,1.244)
place(prefix+'Tulip',-5.29,-32.714,.701,-.14)
place('Scroll_Rack',-5.253,-35.177,.006,.067)
place('SM_KOD_CDL_Cup_Hero_v03',-5.348,-34.049,.701,.662)
exec((R/'Source/arrival.py').read_text())
# Merge byte-identical packed textures only when the sampling colour space also matches.
import hashlib
images={}
for i in list(b.data.images):
 if i.library or not i.packed_file or i.source!='FILE':continue
 k=(i.colorspace_settings.name,i.alpha_mode,hashlib.sha256(i.packed_file.data).digest())
 if k in images:i.user_remap(images[k]);b.data.images.remove(i)
 else:images[k]=i
print('UNIQUE',len(images),flush=True)
s.view_settings.exposure=-.20
b.context.view_layer.update();b.data.orphans_purge(do_recursive=True)
exec((R/'Source/views.py').read_text())
save('A.blend','Work')
