import bpy as b,sys,math,csv,json,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene
b.context.preferences.filepaths.save_version=0
for c in S.collection.children:c.hide_viewport=c.hide_render=True
def col(n):
 c=D.collections.new(n);S.collection.children.link(c);return c
def obj(c,n,d,loc):
 o=D.objects.new(n,d);c.objects.link(o);o.location=loc;return o
def mat(n,co,r=.65):
 m=D.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs[0].default_value=(*co,1);p.inputs['Roughness'].default_value=r;return m
stone=mat('Limestone',(.46,.43,.36));veneer=mat('Birch',(.49,.282,.125));slate=mat('Reveal',(.08,.115,.104));white=mat('Ivory',(.72,.69,.61))
def box(c,n,pos,size,m,r=.001):
 me=D.meshes.new(n);me.from_pydata([(i*size[0]/2,j*size[1]/2,k*size[2]/2) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(m);o=obj(c,n,me,pos);a=o.modifiers.new('Soft edge','BEVEL');a.segments=3;a.width=r;return o
def light(c,pos,look,p,size,color):
 d=D.lights.new('Aperture','AREA');d.energy=p;d.size=size;d.color=color;o=obj(c,'Aperture',d,pos);o.rotation_euler=(V(look)-V(pos)).to_track_quat('-Z','Y').to_euler()
def cam(c,n,loc,target,lens):
 data=D.cameras.new(n);data.lens=lens;data.clip_start=.005;o=obj(c,n,data,loc);o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
exec((R/'Source/poses.py').read_text())
sets={}
for lod in ['Hero','Near']:
    c=sets[lod]=col('02 | v03 assembled' if lod=='Hero' else '03 | v02 control')
    if lod=='Near':
        with D.libraries.load(str(R.parent/'C_Delivery_v02/CDL_Assets_v02.blend')) as (src,dst):
            dst.objects=[n for n in src.objects if '_Near_' in n]
        originals={o.name.split('_')[3]:o for o in dst.objects}
    else:originals={o.name.split('_')[3]:o for o in D.objects if o.type=='MESH'}
    for kind in ['Bag','Tray']:
        root=obj(c,lod+' '+kind,None,(2.365,4.04,.98) if kind=='Bag' else (2.65,4,.98))
        root.empty_display_size=.015
        parts=[('Bag',0,0,0,0),('Ticket',.0605,-.080435,.123,0)] if kind=='Bag' else [('Tray',0,0,0,0),('Cup',-.06,0,.0055,-.12),('Cup',.06,0,.0055,.12)]
        for key,x,y,z,a in parts:
            o=originals[key].copy();o.asset_clear();c.objects.link(o);o.parent=root;o.location=x,y,z;o.rotation_euler.z=a
            if key=='Cup':o.color=(float(x>0),1,1,1)
            if key=='Cup' and x>0 and lod=='Hero':second_cup(o)
        for x in ([0] if kind=='Bag' else [-.105,.105]):
            o=obj(c,'Grip '+kind,None,(x,0,.3875 if kind=='Bag' else 0));o.parent=root;o.empty_display_size=.024;o.empty_display_type='ARROWS'
    if lod=='Near':
        for o in originals.values():D.objects.remove(o,do_unlink=True)
for im in D.images:
    if im.packed_file and '.png.' in im.name:
        name=im.name.split('.png')[0]+'.png'
        if D.images.get(name) and D.images[name].packed_file.data==im.packed_file.data:im.user_remap(D.images[name])
studio=col('04 | Counter • 60 × 50 cm')
def texture(m,base,scale,depth):
    nt=m.node_tree;n=nt.nodes;p=n['Principled BSDF'];link=nt.links.new
    q=n.new('ShaderNodeTexNoise');q.location=(-790,110);q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=6
    coord=n.new('ShaderNodeTexCoord');coord.location=(-1060,100);link(coord.outputs['Object'],q.inputs[0])
    mix=n.new('ShaderNodeMixRGB');mix.location=(-370,360);mix.inputs[1].default_value=(*[i*.67 for i in base],1);mix.inputs[2].default_value=(*[i*1.23 for i in base],1)
    link(q.outputs[0],mix.inputs[0]);link(mix.outputs[0],p.inputs[0])
    bump=n.new('ShaderNodeBump');bump.location=(-390,-160);bump.inputs['Distance'].default_value=depth;bump.inputs['Strength'].default_value=.45
    link(q.outputs[0],bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
texture(stone,(.51,.45,.354),230,.00027);texture(slate,(.022,.076,.071),4,.00055)
box(studio,'Limestone',(2.5,4.03,.957),(4,.82,.046),stone,.004)
box(studio,'Teal wall',(2.5,4.73,2.11),(14,.05,5),slate)
box(studio,'Fascia',(2.5,4.035,.47),(3.96,.74,.94),slate,.01)
box(studio,'Timber',(2.5,3.66,.825),(3.96,.018,.161),veneer,.005)
box(studio,'Floor',(2.5,4,0),(15,12,.012),stone,.002)
world=D.worlds.new('Studio');world.use_nodes=True;S.world=world
bg=world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.64,.78,1,1);bg.inputs[1].default_value=.12
target=(2.50,4.04,1.13)
light(studio,(1.37,3.73,1.817),target,57,.405,(1,.859,.677))
light(studio,(3.24,4.37,1.73),target,39,.46,(1,.88,.71))
light(studio,(3.1,3.09,1.6),target,6,.89,(.79,.91,1))
light(studio,(2.38,3.38,1.14),target,1.51,.27,(.89,.94,1))
# Stripbox for grazing reflections on the curved cups.
last=list(studio.objects)[-1];last.data.shape='RECTANGLE';last.data.size=.065;last.data.size_y=.52
light(studio,(1.99,4.50,1.68),(2.35,4.71,1.34),4,.23,(.69,.85,1))
light(studio,(2.8,3.46,1.17),target,.72,.23,(.77,.92,1))
strip=list(studio.objects)[-1];strip.data.shape='RECTANGLE';strip.data.size=.034;strip.data.size_y=.54
# Narrow reflected cards keep white film edges and the glossy cup wall legible.
card=mat('Studio white silk',(.87,.91,1))
sh=card.node_tree.nodes['Principled BSDF'];sh.inputs['Emission Color'].default_value=(.93,.965,1,1);sh.inputs['Emission Strength'].default_value=12
for x,y,width,yaw in [(2.40,3.77,.082,-.67),(2.49,3.738,.021,-.67),(2.96,3.928,.044,1.15)]:
    o=box(studio,'Reflection panel',(x,y,1.226),(width,.006,.9),card,.002)
    o.rotation_euler.z=yaw;o.visible_camera=o.visible_diffuse=o.visible_shadow=o.visible_transmission=False
card.cycles.emission_sampling='NONE'
cams={}
def shot(k,eye,aim,lens,ap=0):
    o=cams[k]=cam(studio,k,eye,aim,lens)
    if ap:
        d=o.data.dof;d.use_dof=True;d.focus_distance=(V(eye)-V(aim)).length;d.aperture_fstop=ap;d.aperture_blades=8
shot('Hero',(2.831,3.058,1.545),(2.49,4,1.158),47)
shot('Drinks',(2.788,3.538,1.277),(2.646,4,1.065),50,22)
shot('Crown',(2.46,3.56,1.459),(2.368,4.004,1.281),52,17)
shot('Paper',(2.613,3.56,1.247),(2.399,3.988,1.128),54,24)
shot('Rest',(2.60,3.36,1.489),(2.355,4.02,1.183),36)
shot('Grip',(2.60,3.36,1.489),(2.355,4.02,1.183),36)
shot('Fold',(2.047,3.862,1.166),(2.251,4.023,1.067),33,15)
shot('Beads',(2.836,3.695,1.264),(2.704,3.978,1.113),74,18)
shot('Eye',(2.5,3.33,1.53),(2.49,4.018,1.141),39)
for distance in (1,3,6):
    shot(str(distance)+'m',(2.5,4.04-math.sqrt(distance**2-.38**2),1.53),(2.5,4.04,1.15),47)
def setup(key):
    for tag,c in sets.items():c.hide_render=c.hide_viewport=(tag=='Near')!=key.startswith('Old')
    S.camera=cams[key.removeprefix('Old')]
    b.context.view_layer.update()
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.max_bounces=5;S.cycles.use_denoising=False;S.cycles.sample_clamp_indirect=4.0
S.render.resolution_x=1600;S.render.resolution_y=1024;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.88
S.render.filepath='//Preview/CDL_v03_Studio.png';setup('Hero')
for a in b.context.screen.areas:
    if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False
D.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'CDL_Studio_v03.blend'),relative_remap=False)
