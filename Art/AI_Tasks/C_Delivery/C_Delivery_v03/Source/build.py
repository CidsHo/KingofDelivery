from pathlib import Path
import bpy as b,sys,json,os,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
S=b.context.scene;D=b.data;S.unit_settings.system='METRIC'
def col(name):
    c=D.collections.new(name);S.collection.children.link(c);return c
lib=col('01 | Originals • bottom centre')
M={}
def surface(k,rough,color):
    mat=M[k]=D.materials.new('M_CDL_'+k+'_Hero_v03');mat.use_nodes=True
    mat.diffuse_color=(*color,1)
    nt=mat.node_tree;L=nt.links.new;N=nt.nodes
    p=N['Principled BSDF'];p.location=(800,200);N['Material Output'].location=(1110,200)
    p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough
    def node(kind,x,y,name):
        n=N.new('ShaderNode'+kind);n.location=(x,y);n.name=n.label=name;return n
    def put(q,val):
        if isinstance(val,b.types.NodeSocket):L(val,q)
        else:q.default_value=val
    def mix(x,y,a,c,f,kind='MIX',name='Mix'):
        n=node('MixRGB',x,y,name);n.blend_type=kind
        for ix,value in enumerate([f,a,c]):put(n.inputs[ix],value)
        return n.outputs[0]
    def tex(name,tag,x,y,data=False):
        im=D.images.get(name+'.png')
        if not im:
            im=D.images.load(str(R/'Layers'/(name+'.png')))
            if data:im.colorspace_settings.name='Non-Color'
            im.pack();im.filepath='//Layers/'+name+'.png'
            for f in im.packed_files:f.filepath=im.filepath
        n=node('TexImage',x,y,tag);n.image=im
        return n
    def calc(x,y,key,op,a,c):
        n=node('Math',x,y,key);n.operation=op;put(n.inputs[0],a);put(n.inputs[1],c);return n.outputs[0]
    def bump(h,d,strength):
        q=node('Bump',570,-270,'Surface relief');q.inputs['Strength'].default_value=strength;q.inputs['Distance'].default_value=d
        L(h,q.inputs['Height']);L(q.outputs[0],p.inputs['Normal'])
    base=(*color,1)
    if k in ('Bag','Tea','Film','Ticket'):
        base=tex(k+'_N01','N01_Icon',-2440,640).outputs[0]
    if k in ('Bag','Kraft','Cord','Ticket','Pulp','Film'):
        fiber=tex('Fiber_RGB','Milled paper',-1390,-800,True);fiber.projection='BOX';fiber.projection_blend=.23
        coord=node('TexCoord',-1830,-820,'Local metres');q=node('VectorMath',-1610,-830,'Repeats per metre')
        q.operation='SCALE';q.inputs['Scale'].default_value={'Pulp':6.3,'Cord':22,'Ticket':19}.get(k,10.3)
        L(coord.outputs['Object'],q.inputs[0]);L(q.outputs[0],fiber.inputs[0])
        sep=node('SeparateColor',-1060,-780,'Fibre / grain / pulp');L(fiber.outputs[0],sep.inputs[0])
        a,c,d=sep.outputs[:3]
        if k=='Pulp':tone=mix(-730,-720,(.15,.089,.043,1),(.47,.324,.173,1),d,name='Unbleached fibre')
        else:tone=mix(-730,-720,(.32,.266,.19,1),(1.46,1.48,1.49,1),mix(-916,-552,a,c,.39),name='Paper stock')
        if k=='Pulp':base=tone
        else:base=mix(-540,590,base,tone,{'Bag':.96,'Kraft':.98,'Cord':1,'Ticket':.35,'Film':.115}[k],'MULTIPLY','Pigment')
        bump(d if k=='Pulp' else a,{'Pulp':.00105,'Bag':.00021,'Kraft':.00022,'Film':.000021,'Ticket':.000055,'Cord':.00032}[k],.64)
        if k=='Cord':p.inputs['Sheen Weight'].default_value=.24
        if k=='Film':p.inputs['Coat Weight'].default_value=.46;p.inputs['Coat Roughness'].default_value=.21
    if k=='Tea':
        syrup=tex('Brew_RGB','Syrup / bubbles / tea',-2150,-326,True)
        sep=node('SeparateColor',-1840,-310,'Infusion');L(syrup.outputs[0],sep.inputs[0])
        a,c,d=sep.outputs[:3]
        o=node('ObjectInfo',-2170,-709,'Instance');ch=node('SeparateColor',-1830,-698,'Red controls brown sugar');L(o.outputs['Color'],ch.inputs[0])
        dye=mix(-1520,440,(.934,.712,.393,1),(.104,.019,.004,1),ch.outputs[0],name='Oolong to muscovado')
        base=mix(-1290,450,base,dye,a,'MULTIPLY','Pour')
        base=mix(-1040,450,base,(.64,.375,.161,1),d,'MULTIPLY','Tea')
        base=mix(-810,450,base,(.91,.682,.422,1),c,name='Foam')
        p.inputs['Coat Weight'].default_value=.92;p.inputs['Coat Roughness'].default_value=.087;p.inputs['IOR'].default_value=1.48
        # A uniform outer cup skin. Liquid streaks and foam are behind it.
    if k in ('Bag','Tea','Film','Ticket'):
        stacks=[(k+'_Text','B01_Text')]
        if k=='Ticket':
            for j,key in enumerate(json.loads((R/'Bindings.json').read_text())):
                stacks.append(('Ticket_'+key+'_Data','B01_Data' if j==0 else key))
        for j,(name,tag) in enumerate(stacks):
            x=-2310+418*j
            t=tex(name,tag,x,10)
            f=calc(x+34,215,tag+'_Gate','MULTIPLY',t.outputs['Alpha'],float(j<2))
            base=mix(x+172 if k=='Ticket' else -215,439,base,t.outputs[0],f,name='Over '+tag)
    if k=='Bag':
        g=node('NewGeometry',130,-108,'Inside')
        raw=mix(77,347,(.49,.25,.097,1),tone,1,'MULTIPLY','Interior stock')
        base=mix(425,319,base,raw,g.outputs['Backfacing'],name='Unprinted reverse')
    if k=='Dew':
        p.inputs['Transmission Weight'].default_value=.78;p.inputs['IOR'].default_value=1.334
        p.inputs['Coat Weight'].default_value=.27
    if k=='Edge':p.inputs['Coat Weight'].default_value=.63
    put(p.inputs[0],base)
for key,rough,colr in [('Bag',.67,(.52,.29,.13)),('Kraft',.76,(.53,.29,.124)),('Cord',.69,(.36,.174,.054)),('Hole',.9,(.046,.02,.008)),('Pulp',.86,(.32,.22,.12)),('Tea',.19,(.81,.5,.27)),('Edge',.206,(.72,.49,.265)),('Film',.29,(.92,.83,.7)),('Dew',.07,(.85,.7,.48)),('Ticket',.63,(.95,.93,.87))]:surface(key,rough,colr)
exec((R/'Source/mesh.py').read_text())
assets={'Bag':make_bag(),'Cup':make_cup(),'Tray':make_tray(),'Ticket':make_ticket()}
assets['Cup'].color=(.84,1,1,1)
for obj in assets.values():
    obj.select_set(True);b.context.view_layer.objects.active=obj
    b.ops.export_scene.fbx(filepath=str(R/'FBX'/(obj.name+'.fbx')),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_scale_options='FBX_SCALE_UNITS',use_triangles=True,bake_anim=False,path_mode='RELATIVE')
    obj.select_set(False)
    c=D.collections.new(obj.name);lib.children.link(c);lib.objects.unlink(obj);c.objects.link(obj)
    c.hide_viewport=c.hide_render='Bag' not in obj.name
exec((R/'Source/poses.py').read_text())
add_handles(assets['Bag'])
for a in b.context.screen.areas:
    if a.type=='VIEW_3D':
        r=a.spaces.active.region_3d;r.view_location=(0,0,.185);r.view_distance=.77;r.view_rotation=(.814,.535,.12,.193);a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(R/'CDL_Assets_v03.blend'),relative_remap=False)
