# Import a distinct mesh for each SKU. Collapse components of a single plant in world metres.
def anchor(m):
 ls=[v.co for v in m.vertices];z=min(v.z for v in ls)
 if len(ls)>8000:
  bottom=[p for p in ls if p.z<z+.012]
  x,y=[(min(i)+max(i))/2 for i in zip(*bottom)][:2]
 else:x,y=[(min(i)+max(i))/2 for i in zip(*ls)][:2]
 if 'lamp' not in m.name:
  x,y=[(min(i)+max(i))/2 for i in zip(*ls)][:2]
 m.transform(Matrix.Translation((-x,-y,-z)))
for f in sorted((D/'models').glob('*/*.gltf')):
 if f.stem not in ('croissant','hamburger_buns','carrot_cake','strawberry_chocolate_cake','binder_notebook','desk_lamp_arm_01','office_notepads','potted_plant_01','potted_plant_02','potted_plant_04'):continue
 before=set(b.data.objects);b.ops.import_scene.gltf(filepath=str(f),import_pack_images=True)
 obs=sorted([o for o in set(b.data.objects)-before if o.type=='MESH'],key=lambda o:o.name)
 if f.stem.startswith('potted'):
  b.ops.object.select_all(action='DESELECT')
  for o in obs:o.select_set(True)
  b.context.view_layer.objects.active=obs[0];b.ops.object.join();obs=obs[:1];obs[0].name=f.stem
 for o in obs:
  n=o.name.split('.')[0];m=o.data;m.transform(o.matrix_world);m.name='SM_KOD_PH_'+n
  anchor(m);kit[n]=m
 for o in set(b.data.objects)-before:b.data.objects.remove(o,do_unlink=True)
with b.data.libraries.load(str(R.parent/'Components/ShopKit.blend'),link=False)as(c,g):
 g.meshes=[k for k in c.meshes if k.startswith('SM_KOD_CDL_') or 'Book0' in k]
for m in g.meshes:
 if not m:continue
 anchor(m);kit['Cup' if 'Cup' in m.name else 'Bag' if 'Bag' in m.name else m.name]=m
print('STOCK',list(kit),flush=True)
for m in list(b.data.materials):
 n=m.name.split('.')[0]
 if n in ('carpet','denim','oak','timber','ash','linen','ceramic','stone'):
  pat,sz,amp={'carpet':('dirty_carpet',2.9,.61),'denim':('denim_fabric_03',.54,.65),'linen':('denim_fabric_03',.81,.16),'stone':('marble_01',2.4,.33),'ceramic':('marble_01',.86,.22)}.get(n,('oak_veneer_01',1.45,.56))
  if m.use_nodes:surface(m,pat,sz,amp)
 if n=='glass' and '.002' in m.name:m.user_remap(glass('Counter optical',.047))
 p=R/'Graphics'/(n+'.png')
 if p.exists() and m.use_nodes:
  for node in m.node_tree.nodes:
   if node.type=='TEX_IMAGE':node.image=getim(p)

