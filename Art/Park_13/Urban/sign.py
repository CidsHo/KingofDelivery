"""Retail sign added above a previously unmarked S03 doorway. Kept in the Props stream."""
from pathlib import Path
import bpy as b,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parent
assert 'KOD Props' in b.data.collections and not b.data.collections.get('S03 street fascia')
c=b.data.collections.new('S03 street fascia');b.data.collections['KOD Props'].children.link(c)
s=b.context.scene
def obj(name,data):
 o=b.data.objects.new('S03 '+name,data);c.objects.link(o);return o
ctrl=obj('Fascia',None);ctrl.empty_display_size=.062;ctrl['Text']=1.;ctrl['Key']='Store.DisplayName';ctrl.id_properties_ui('Text').update(min=0,max=1)
def driver(sock,prop,owner,expr):
 d=sock.driver_add('default_value').driver
 v=d.variables.new();v.name='u';v.type='SINGLE_PROP';v.targets[0].id=owner;v.targets[0].data_path='["'+prop+'"]'
 d.expression=expr
def mat(name,rgb,m=.1):
 a=b.data.materials.new('Fascia '+name);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=rgb+(1,);a.diffuse_color=rgb+(1,);p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=.39
 return a
tint=mat('Tea',(.012,.068,.046));trim=mat('Anodised brass',(.381,.244,.092),.68)
ink=mat('Recess',(.009,.012,.011),.3)
lamp=mat('Backlit',(.713,.627,.477));p=lamp.node_tree.nodes.get('Principled BSDF');p.inputs['Emission Color'].default_value=(1,.803,.562,1)
driver(p.inputs['Emission Strength'],'Night',s.objects['CTRL Props'],'1.1+2.7*u')
panel=mat('Header',(.016,.068,.052))
n=panel.node_tree.nodes;link=panel.node_tree.links.new;p=n.get('Principled BSDF')
def layer(name,x,y):
 tex=n.new('ShaderNodeTexImage');tex.image=b.data.images.load(str(R/(name+'.png')),check_existing=False)
 tex.image.pack();tex.image.filepath_raw='//'+name+'.png';tex.name=name;tex.location=(x,y);return tex
bg=layer('Header',-1010,220);txt=layer('Header_Text',-1010,-75)
alpha=n.new('ShaderNodeMath');alpha.operation='MULTIPLY';alpha.location=(-616,-271);link(txt.outputs[1],alpha.inputs[0]);driver(alpha.inputs[1],'Text',ctrl,'u')
mix=n.new('ShaderNodeMixRGB');mix.location=(-338,112)
link(alpha.outputs[0],mix.inputs[0]);link(bg.outputs[0],mix.inputs[1]);link(txt.outputs[0],mix.inputs[2]);link(mix.outputs[0],p.inputs['Base Color']);link(mix.outputs[0],p.inputs['Emission Color'])
driver(p.inputs['Emission Strength'],'Night',s.objects['CTRL Props'],'.12+1.14*u')
def face(name,v,f,m):
 me=b.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(m);return obj(name,me)
def box(x,y,z,w,d,h,m,be=.003):
 o=face('Channel',[(i*w/2,j*d/2,t*h/2) for t in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 o.location=x,y,z
 if be:
  mod=o.modifiers.new('Edge','BEVEL');mod.width=be;mod.segments=2
box(-20,-79.825,3.154,3.977,.146,1.006,ink)
box(-20,-79.742,3.154,3.924,.092,.963,trim)
box(-20,-79.682,3.154,3.88,.041,.918,tint)
o=face('Store.DisplayName',[(-18.11,-79.66,2.713),(-21.89,-79.66,2.713),(-21.89,-79.66,3.595),(-18.11,-79.66,3.595)],[(0,1,2,3)],panel)
u=o.data.uv_layers.new(name='Print')
for lp,uv in zip(u.data,[(0,0),(1,0),(1,1),(0,1)]):lp.uv=uv
box(-20,-79.552,3.702,3.975,.722,.089,tint)
for x in [-21.72,-20.01,-18.28]:
 box(x,-79.507,3.645,.583,.071,.015,lamp)
box(-20,-79.185,3.686,3.978,.018,.038,trim)
for i in range(28):
 box(-21.902+i*.141,-79.782,2.617,.088,.179,.074,tint)
box(-20,-79.811,2.569,3.914,.058,.02,lamp)
s.frame_set(660);b.context.view_layer.update()
minimum=min((o.matrix_world@V(x)).z for o in c.objects if o.type=='MESH' for x in o.bound_box)
assert minimum>2.5
with (R.parent/'Checks/Header.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Minute','Text','Opacity','Emission','Zmin_m'])
 for t in [660,1290]:
  s.frame_set(t)
  for text in [0.,1.]:
   ctrl['Text']=text;ctrl.update_tag();b.context.view_layer.update();val=alpha.inputs[1].default_value
   assert val==text;w.writerow([t,int(text),val,round(p.inputs['Emission Strength'].default_value,3),round(minimum,3)])
s.frame_set(660);b.context.preferences.filepaths.save_version=0
assert all(im.packed_file for im in b.data.images if im.source=='FILE')
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
