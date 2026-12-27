def shift(o,c):
 for oc in list(o.users_collection):oc.objects.unlink(o)
 c.objects.link(o)
for col in list(s.collection.children):
 if col.name.startswith(('05 ·','07 ·','01D ·')):s.collection.children.unlink(col)
# Separate the detailed extrusion from the low-cost substitutes for streaming.
upper=coll('Proxy | Office')
malls=coll('Proxy | Retail')
bank12=coll('Proxy | 12')
dead=[]
for o in list(b.data.collections['P05 | 01 Lighting details'].objects):
 x,y,z=o.location
 if o.name.startswith('A • '):
  dest=malls if any(i in o.name for i in ('02F','03F','04F','05F')) else bank12 if '12F' in o.name else upper
  shift(o,dest)
 elif (-44<=y<=-35 and -12<=x<=12 and z<5.4) or (-52.4<y<-48.32 and abs(x)>8 and z<=5.4) or (y>0 and x>25):dead.append(o)
 elif -42.1<y<-41.99 and z>=6:shift(o,malls if z<25.2 else bank12 if 46.8<=z<50.4 else upper)
b.data.batch_remove(dead)
def mount(file,name,skip=(),origin=None,ctl=None,yaw=0):
 print('Mount',name,flush=True)
 with b.data.libraries.load(str(R/file),link=False) as (src,dst):dst.scenes=[src.scenes[0]]
 sc=dst.scenes[0];col=coll(name)
 for child in sc.collection.children:
  if child.name.startswith(skip):continue
  col.children.link(child)
 for o in sc.collection.objects:
  if o.type not in ('CAMERA','LIGHT'):col.objects.link(o)
 if ctl:
  o=next(obj for obj in col.all_objects if obj.name==ctl)
  if origin:
   o.location=origin;o.rotation_euler[2]=rad(yaw)
  for prop,key in [('Interior','Mall_Shops'),('Public','Mall_Entry'),('Sign','Mall_Sign'),('PickupScreen','Mall_Sign')]:
   if prop in o:
    if o.animation_data:o.driver_remove('["'+prop+'"]')
    bind(o,'["'+prop+'"]',key,1,ctl+prop)
  print('ROOT',o.name,tuple(o.location),list(o.keys()),flush=True)
 elif origin:
  par=obj('Loc '+name,None,col);par.location=origin
  for o in list(col.all_objects):
   if o!=par and not o.parent:o.parent=par
 for o in list(col.all_objects):
  if o.type=='LIGHT' and o.data.type=='SUN':
   for c in list(o.users_collection):c.objects.unlink(o)
  if not ctl and o.type=='LIGHT' and o.data.type!='SUN' and not o.data.animation_data:
   bind(o.data,'energy','Mall_Entry',o.data.energy,o.name)
 b.data.scenes.remove(sc)
 return col
mount('Source/B_SH003_v02.blend','S03',('P02','GUIDES'),ctl='S03 | Controls')
mount('../Park_02/Compact/Arcade/ML_002_C.blend','ML 002',('97','98','90','30 C','24 Shop return.001'))
mount('../Park_02/Lobby/OF_013.blend','OF 013',('90',),(-19,-36,0))
mount('Source/B_SH003_v02_C01.blend','C01',('06 Preview',),ctl='C01 | Controls')
for name,x,deg,ctrl in [('C02',-8,180,'C02'),('C03',-16,180,'CTRL C03'),('C04',-24,90,'C04 Root')]:
 mount(f'{name}/{name}.blend',name,(),(x,-44,0),ctrl,deg)
