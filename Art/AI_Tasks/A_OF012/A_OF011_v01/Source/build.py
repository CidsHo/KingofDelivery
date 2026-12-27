import bpy as b,sys,math,csv,json,os
from pathlib import Path
from mathutils import Vector,Matrix
R=Path(__file__).resolve().parents[1]
P=Path(sys.argv[-1]).resolve()
S=b.context.scene; O=b.data.objects;S.frame_set(600)
b.context.preferences.filepaths.save_version=0
for o in list(S.objects):
 if o.type=='FONT' and o.name.startswith('Data') and o.data.body not in ['1208','1209','1210'] or o.name in 'green Blank_05 Blank_06 Blank_07 plaster.004 plaster.005 plaster.006 plaster.007 iron.077 iron.078 oak steel.005 steel.006 walnut.002 walnut.012 steel.014 iron.155 sky stone.005 oak.007 oak.008'.replace('Blank_','Blank_').split() or o.name in ['Blank 05','Blank 06','Blank 07']:b.data.objects.remove(o,do_unlink=True)
def col(n):
 c=b.data.collections.new(n);S.collection.children.link(c);return c
C=col('P1 | Interchange');M={};A={};new={};logs=[];cams=[]
def mat(n,rgb,r=.5,metal=0):
 m=b.data.materials.new('A11 '+n);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs[0].default_value=(*rgb,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal;m.diffuse_color=(*rgb,1);M[n]=m;return m
for k,v in {'Plaster':(.65,.63,.59),'Grey':(.32,.33,.33),'White':(.8,.79,.75),'Black':(.014,.02,.024),'Trim':(.042,.061,.068),'Glass':(.035,.091,.098),'Joint':(.22,.21,.2),'Tile':(.39,.37,.34),'Wood':(.34,.18,.088),'Light':(.58,.65,.68),'Teal':(.016,.095,.098),'Wear':(.42,.38,.34)}.items():mat(k,v)
for k in ['Brush','Cross','Chrome','Key']:mat(k,(.47,.49,.51),.29,.87)
for k,scale,low,high in [('Wood',(34,4,2),(.18,.081,.03,1),(.55,.31,.15,1)),('Tile',(18,18,18),(.30,.29,.27,1),(.46,.44,.40,1))]:
 t=M[k].node_tree;n=t.nodes;v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=scale;v.location=(-800,200);c=n.new('ShaderNodeTexCoord');c.location=(-1020,200);f=n.new('ShaderNodeTexNoise');f.location=(-590,200);h=n.new('ShaderNodeValToRGB');h.location=(-300,250);h.color_ramp.elements[0].color=low;h.color_ramp.elements[1].color=high
 for a,d in [(c.outputs['Generated'],v.inputs[0]),(v.outputs[0],f.inputs[0]),(f.outputs[0],h.inputs[0]),(h.outputs[0],n['Principled BSDF'].inputs[0])]:t.links.new(a,d)
def vec(q):return Vector(q)*.01
def put(k,x,y,z=0,r=0,parent=None):
 o=b.data.objects.new(k,A[k]);C.objects.link(o);o.parent=parent;o.location=vec((x,y,z+(0 if parent else 4680)));o.rotation_euler.z=math.radians(r)
 if k in new:
  m=o.modifiers.new('Edge','BEVEL');m.width=min(.0016,min(new[k])*.001);m.segments=2
 logs.append([o.name,k,C.name,x,y,z,r,parent.name if parent else '']);return o
def cube(k,w,d,h,m):
 k='SM_KOD_A11_'+k+'_P1'
 if k not in A:
  me=b.data.meshes.new(k);A[k]=me;new[k]=(w,d,h)
  me.from_pydata([vec((x*w,y*d,z*h)) for z in (0,1) for x,y in [(0,0),(1,0),(1,1),(0,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.update();me.materials.append(M[m]);uv=me.uv_layers.new(name='UV0')
  for p in me.polygons:
   for i,t in zip(p.loop_indices,[(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=t
 return k
def block(n,x,y,z,w,d,h,m='Plaster',r=0):return put(cube(n,w,d,h,m),x,y,z,r)
def cam(n,x,y,z,a,u,v,l,frame=0):
 c=b.data.cameras.new(n);c.lens=l;c.clip_start=.015;o=b.data.objects.new(n,c);C.objects.link(o);o.location=vec((x,y,z+4680));o.rotation_euler=Vector((a-x,u-y,v-z)).to_track_quat('-Z','Y').to_euler();cams.append([n,frame,x,y,z+4680,a,u,v+4680,l]);return o
rows=list(csv.DictReader(open(P/'Corridor/Layout.csv',encoding='utf-8-sig')))
src=Path(os.environ.get('A12',R.parent/'A_OF012_v01/Source/A_OF012_v01.blend'))
with b.data.libraries.load(str(src)) as (a,d):d.meshes=[i for i in a.meshes if i.startswith('SM_KOD_A12_')]
for mesh in d.meshes:A[mesh.name]=mesh
for f in (P/'Corridor/FBX').glob('*.fbx'):
 b.ops.import_scene.fbx(filepath=str(f),use_anim=False)
 o=b.context.selected_objects[0];A[f.stem]=o.data;b.data.objects.remove(o,do_unlink=True)
for k,me in A.items():
 for i,m in enumerate(me.materials):
  key=m.name.split('_')[-1].split('.')[0];me.materials[i]=M.get(key,M['Grey'])
def a12(k):return 'SM_KOD_A12_'+k+'_v01'
def a11(k):return 'SM_KOD_A11_'+k+'_v01'
C=col('P1 | Spine 200 x 800')
for row in rows:
 k=row['Source'];x,y,z,r=[float(row[j]) for j in ('Local_X_cm','Local_Y_cm','Local_Z_cm','Yaw_deg')]
 if not any(n in k for n in ['Wall','Portal','Skirt','Tile','Sill180','Outlet','Reader','DoorFrame']):continue
 if row['Collection'].startswith('02') or x>=200 and y>=450 and ('Wall' in k or 'Skirt' in k):continue
 put(k,x-1300,y-3610,z,r)
block('Wall160',-1090,-3160,0,160,10,300,r=90)
put(a12('Skirt100'),-1100,-3208,0,90);put(a12('Skirt100'),-1100,-3108,0,90);block('Skirt8',-1100,-3008,0,8,2,10,'Cross',90)
for x in [-1310]:block('Wall10',x,-2810 if x==-1310 else -3010,0,10,10,300)
block('Header',-1300,-2800,220,200,10,80)
for x in [-1300,-1110]:block('Reveal',x,-2800,0,10,10,220)
for x in [-1300,-1102]:block('Skirt10',x,-2810,0,2,10,10,'Cross')
C=col('P1 | Detachable stop')
for row in rows:
 if row['Collection'].startswith('02'):
  x,y,z,r=[float(row[j]) for j in ('Local_X_cm','Local_Y_cm','Local_Z_cm','Yaw_deg')];put(row['Source'],x-1300,y-3610,z,r)
C=col('P1 | Receiver shells')
for x in [-1600,-1090]:
 block('BayFloor',x,-3540,-9,290,500,9,'Tile');block('BayCeiling',x,-3540,300,290,500,9)
 block('BayReturn',x if x==-1600 else x+280,-3540,0,10,500,300)
 for y in [-3540,-3050]:block('BayEnd',x,y,0,290,10,300)
for x in [456,551]:block('StudioJamb',x,-2810,0,5,9,217,'Trim')
block('StudioLintel',456,-2810,215,100,9,2,'Trim')
C=col('P1 | Hinges')
for n,x,y,r in [('Studio',461.4,-2797,0),('Meeting',-1093,-3215.4,-90),('Pantry',-1307,-3404.6,90)]:
 o=b.data.objects.new('Pivot '+n,None);C.objects.link(o);o.location=vec((x,y,4680));o.empty_display_size=.13;o['angle']=90.0 if n=='Studio' else 0.;o.id_properties_ui('angle').update(min=0,max=90)
 f=o.driver_add('rotation_euler',2).driver;v=f.variables.new();v.name='swing';v.type='SINGLE_PROP';v.targets[0].id=o;v.targets[0].data_path='["angle"]';f.expression=f'({r}+swing)*pi/180'
 put(a12('DoorLeaf'),0,-4,1,0,o).scale.x=89.2/90;put(a12('Lever'),80.6,-4,98,0,o)
C=col('P1 | B01 data')
bindings=json.loads((R/'Bindings.json').read_text())['layers']
def sign(k,x,y,z,w,h,r):
 m=mat(k,(.014,.077,.082),.43);tr=m.node_tree;ns=tr.nodes;p=ns['Principled BSDF'];link=tr.links.new;prev=None
 for i,t in enumerate(bindings[k]['layers']):
  a=ns.new('ShaderNodeTexImage');a.image=b.data.images.load(str(R/'Textures'/f'T_A11_{k}_{t}.png'));a.location=(-1120,420-i*335);a.label=t
  u=ns.new('ShaderNodeMixRGB');u.name='B01_'+t;u.location=(-760+i*235,350-i*215);u.inputs[1].default_value=(.014,.077,.082,1)
  if prev:link(prev,u.inputs[1])
  link(a.outputs[1],u.inputs[0]);link(a.outputs[0],u.inputs[2]);prev=u.outputs[0]
 link(prev,p.inputs[0])
 if k=='Level':link(prev,p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=2
 # Dedicated front plane on neutral plate
 rad=math.radians(r);xx=x-w/2*math.cos(rad);yy=y-w/2*math.sin(rad)
 board=block('Base'+str(w),xx,yy,z-h/2,w,1,h,'Teal',r)
 name='SM_KOD_A11_'+k+'_Face_P1';me=b.data.meshes.new(name);me.from_pydata([vec((a,-.04,bz)) for a,bz in [(0,0),(w,0),(w,h),(0,h)]],[],[(0,1,2,3)]);me.materials.append(m);uv=me.uv_layers.new(name='UV0')
 for j,pt in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[j].uv=pt
 A[name]=me;put(name,xx,yy,z-h/2,r)
for a in [('Studio',412,-2810.2,158,33,15,0),('Meeting',-1101,-3191,158,33,15,-90),('Office',-1499,-2612,158,33,15,90),('Map',-1498,-2502,164.5,120,145,90),('Fork',-1200,-2789,239,202,34,180),('Turn',586,-2900,232,100,26,-90)]:sign(*a)
for x in [-1346,-1054]:
 if 'A11 Level' not in b.data.materials:sign('Level',x,-2007,238,42,11,0)
 else:put('SM_KOD_A11_Level_Face_P1',x-21,-2007,232.5)
C=col('P1 | Shots')
for row in csv.reader(open(P/'Corridor/Cameras.csv',encoding='utf-8-sig')):
 if row[0]=='Frame':continue
 f,n,x,y,z,a,u,v,l=row;cam('P0 '+n,float(x)-1500,float(y)-2800,float(z),float(a)-1500,float(u)-2800,float(v),float(l),int(f))
cam('P1 Exit',-1200,-2100,153,-1200,-2900,158,22)
cam('P1 Original',-1346,-2060,153,-1346-100*math.sin(math.pi-2.911),-2060+100*math.cos(2.911),151,21)
cam('P1 Fork',-1200,-2510,153,-1150,-3010,187,20)
cam('P1 Pantry',-1125,-3250,153,-1300,-3360,133,24)
cam('P1 Turn',225,-2935,153,556,-2875,155,20)
cam('P1 Door',390,-2980,153,493,-2800,139,25)
# Geometry beyond the openings and marker fixings
C=col('P1 | Fixings')
block('WestInfill',-1510,-2790,0,10,50,300)
for y in [-2938,-2863]:block('Bracket',587,y,226,5,2,13,'Trim')
for x in [-1270,-1132]:block('Rod',x,-2792,254,2,3,25,'Cross')
for x,y in [(-1440,-3340),(-946,-3235)]:
 l=b.data.lights.new('Receiver fill','AREA');l.energy=24;l.shape='DISK';l.size=1.4;l.color=(1,.91,.76)
 o=b.data.objects.new('Study only | room bounce',l);C.objects.link(o);o.location=vec((x,y,4945))
for x,y,z,w,r in [(-1299.95,-3082,36,27,90),(-1100.05,-3120,70,14,-90),(-1299.96,-3460,42,11,90)]:
 block('Rub'+str(w),x,y,z,w,.03,.24,'Wear',r)
for r0 in [0,200,400,600]:put(a12('Slab'),-1300,-3610+r0,-10)
C=col('P1 | Shots')
cam('P1 Front',502,-2994,153,485,-2800,123,25)
cam('P1 Read',-1260,-3140,153,-1100,-3226,148,26)

def table(n,header,rows):
 with open(R/'Checks'/n,'w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(header.split());w.writerows(rows)
table('Layout.csv','Instance Asset Group X Y Z_relative Yaw Parent',logs)
table('Cameras.csv','Camera P0Frame X Y Z Tx Ty Tz Lens',cams+[[n,f,*[round(q*100,3) for q in O[n].location],'','','',O[n].data.lens] for n,f in [('Door',31),('East',1),('Lift',91),('P05 East',1290)]])
S.camera=O['Door'];S.render.resolution_x=1280;S.render.resolution_y=720;S.render.resolution_percentage=100;S.cycles.samples=8;S.cycles.use_denoising=False;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB';S.render.filepath='//../Previews/'
S.cycles.max_bounces=4;S.cycles.sample_clamp_indirect=3
for o in S.objects:
 if o.type=='CAMERA':o.data.clip_end=1000
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF011_v01.blend'))
for i in b.data.images:
 if i.filepath and 'T_A11_' in i.filepath:i.filepath='//../Textures/'+Path(i.filepath).name
S.render.filepath='//../Previews/'
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF011_v01.blend'))
