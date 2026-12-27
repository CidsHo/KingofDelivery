paths={};inventory=[];cameras=[]
def raw(path):
 # Blender 4.3.2 does many random reads per datablock on compressed appends.
 import contextlib
 @contextlib.contextmanager
 def source():
  with tempfile.TemporaryDirectory(prefix='P09-') as d:
   p=Path(d)/path.name
   with path.open('rb') as f:magic=f.read(4)
   if shutil.which('zstd') and magic.hex()=='28b52ffd':
    with p.open('wb') as f:subprocess.run(['zstd','-dcq',str(path)],stdout=f,check=True)
    yield p
   else:yield path
 return source()
kinds=dict(Bake='Food',Noodle='Food',Tech='Services',Salon='Services',Fashion='Retail',Sport='Retail')
# Six source collections. Each is kept inside the file by its mounted instances.
def master(name):
 print('Stock',name,flush=True)
 with raw(R/kinds[name]/(name+'.blend')) as path:
  with b.data.libraries.load(str(path),link=False) as (src,dst):dst.scenes=[src.scenes[0]]
 sc=dst.scenes[0]
 lib=b.data.collections.new('P09 source '+name)
 for col in sc.collection.children:
  if not any(o.type in ['MESH','FONT','LIGHT','EMPTY','CURVE'] for o in col.all_objects):continue
  lib.children.link(col)
 for o in sc.collection.objects:
  if o.type!='CAMERA':lib.objects.link(o)
 for o in list(lib.all_objects):
  if o.type=='CAMERA' or (o.type=='LIGHT' and o.data.type=='SUN'):
   for c in list(o.users_collection):c.objects.unlink(o)
 ctrl=next(o for o in lib.all_objects if o.name=='CTRL '+name)
 assert all(p in ctrl for p in ('Closed','Interior','Sign'))
 for prop,key in [('Interior','Mall_Shops'),('Sign','Mall_Sign')]:bind(ctrl,'["'+prop+'"]',key,1,name+prop)
 b.data.scenes.remove(sc)
 return lib
stock={k:master(k) for k in kinds}
print('READY',flush=True)
def mount(label,kind,x,y,yaw,closed):
 a=rad(yaw)
 o=obj('P09 | '+label+' '+kind);o.instance_type='COLLECTION';o.instance_collection=stock[kind];o.location=x,y,Z;o.rotation_euler[2]=a;o.empty_display_size=.11
 def xy(i,j):return [round(x+i*cos(a)-j*sin(a),4),round(y+i*sin(a)+j*cos(a),4)]
 p,q=xy(4,0);inventory.append(dict(id=label,type=kind,x=x,y=y,z=round(Z,2),yaw=yaw,entry=[p,q],shut=closed))
 # Every spot has its own roller. The prototype door sits open behind the lintel.
 o['Closed']=float(closed);o.id_properties_ui('Closed').update(min=0.,max=1.)
 pivot=obj('P09 shutter '+label);pivot.location=p,q,Z+2.999;pivot.rotation_euler.z=a
 dr=pivot.driver_add('scale',2).driver
 t=dr.variables.new();t.name='a';t.type='SINGLE_PROP';t.targets[0].id=o;t.targets[0].data_path='["Closed"]';dr.expression='0.0001+0.9999*a'
 for j in range(50):box(label+' shutter',0,-.123,-.03-j*.05995,2.671,.028,.05986,'iron' if j%3 else 'steel',.0017,owner=pivot)
 box(label+' plate',0,-.123,-2.983,2.688,.058,.044,'black',.002,owner=pivot)
 box('Lintel',*xy(4,-.112),3.103,2.846,.149,.223,'iron',.013,a)
 for u in [2.629,5.371]:box('Track',*xy(u,-.11),1.51,.068,.092,3.021,'steel',.004,a)
 for u in [1.111,6.889]:
  box('Address plate',*xy(u,-.236),2.822,.581,.043,.266,'iron',.006,a)
  letters('Unit',label,*xy(u,-.26),2.822,.251,yaw,'cream','data')
 return [xy(4,-1.554),xy(4,4.5)]
