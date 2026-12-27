"""Apply once on a disposable copy of P06_A12, then save from the caller. No external files or callbacks."""
import bpy as b, math, random
from mathutils import Matrix as M,Vector as V
s=b.context.scene
root=s.objects['P06 Parent Pantry']
A=b.data.collections['P06 Pantry | 04A | Door leaf open']
F=b.data.collections['P06 Pantry | 04 | Door frame']
H=next(o for o in A.objects if o.name.startswith('Hinge pivot'))
assert H.parent==root and 'open_deg' not in H and len(H.children)==14
assert (H.location-V((2.447,.057,0))).length<.00001
I=M.Identity(4)
T=M.Translation
def mm(*args):return V(args)*.001
def subgroup(n):
    c=b.data.collections.new('P07 Pantry | '+n)
    root.users_collection[0].children.link(c)
    return c
frame=subgroup('Fixed rebate and keeper')
moving=subgroup('Leaf hardware and wear')
# A local right hinge, clockwise from closed. Mount the existing leaf skin flush to the room side of the frame.
axis=mm(2448.25,33.5,0)
offset=mm(2447,.5,0)
inv=root.matrix_world.inverted()
prior={o:(M.Rotation(math.radians(164),4,'Z')@T(-H.location)@inv@o.matrix_world) for o in H.children}
H.location=axis
H['open_deg']=164.
H.id_properties_ui('open_deg').update(min=0,max=164,description='Swing inward, measured clockwise in degrees relative to closed.')
H['press']=0.
H.id_properties_ui('press').update(min=0,max=1,description='Press the lever while the leaf remains shut. Opening also releases the latch.')
H['P07_axis']='Local Z. Rotation = -open_deg. Closed 0, open 164.'
def drive(ob,attr,idx,formula):
    d=ob.driver_add(attr,idx).driver;d.type='SCRIPTED'
    for name,field in [('angle','open_deg'),('press','press')]:
        if name not in formula:continue
        v=d.variables.new();v.type='SINGLE_PROP';v.name=name;v.targets[0].id=H;v.targets[0].data_path='["'+field+'"]'
    d.expression=formula
drive(H,'rotation_euler',2,'-0.017453292519943295*max(0,min(164,angle))')
def empty(n,pos):
    o=b.data.objects.new('P07 Tea '+n,None);moving.objects.link(o)
    o.empty_display_size=.024;o.parent=H;o.location=pos-axis
    return o
handleaxis=mm(1644,.5,1017)
handle=empty('Lever spindle',handleaxis)
drive(handle,'rotation_euler',1,'0.325*max(press,min(1,angle*5,max(0,(12-angle)/8)))')
for o,xform in prior.items():
    o.matrix_parent_inverse=I
    if o.name.startswith('Hinge'):
        # Retain the original stainless hinge barrels as fixed pins.
        o.parent=root;o.matrix_basis=T(axis)@xform
    elif o.name.startswith('Lever'):
        o.parent=handle;o.matrix_basis=T(offset-handleaxis)@xform
    else:
        o.matrix_basis=T(offset-axis)@xform
def mat(n,h,rough,metal=0,grain=0):
    m=b.data.materials.new('P07 Tea '+n);m.use_nodes=True
    rgb=tuple((v/255)**2.2 for v in bytes.fromhex(h))+(1,)
    m.diffuse_color=rgb
    nt=m.node_tree;node=nt.nodes['Principled BSDF']
    node.inputs['Base Color'].default_value=rgb
    node.inputs['Roughness'].default_value=rough;node.inputs['Metallic'].default_value=metal
    if grain:
        tc=nt.nodes.new('ShaderNodeTexCoord');tc.location=(-975,80)
        scale=nt.nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value=(1,1,22);scale.location=(-790,80)
        noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=grain;noise.inputs['Detail'].default_value=2;noise.location=(-585,80)
        rng=nt.nodes.new('ShaderNodeMapRange');rng.inputs[3].default_value=rough-.12;rng.inputs[4].default_value=rough+.14;rng.location=(-332,100)
        nt.links.new(tc.outputs['Object'],scale.inputs[0]);nt.links.new(scale.outputs[0],noise.inputs[0]);nt.links.new(noise.outputs[0],rng.inputs[0]);nt.links.new(rng.outputs[0],node.inputs['Roughness'])
    return m
alloy=mat('Hairline stainless','a9aca7',.38,.82,31)
antique=mat('Satin bronze','a98457',.32,.73,29)
edge=mat('Edge polish','dbd4c8',.22,.78)
epdm=mat('EPDM seal','202623',.82)
dark=mat('Socket interior','333835',.57,.25)
mark=mat('Trolley scuff','5c5e58',.69,.18)
trim=next(o.active_material for o in F.objects if o.name.startswith('Frame'))
def add(n,pts,faces,m,pos,onleaf=False,bevel=0):
    me=b.data.meshes.new('P07 Tea '+n)
    me.from_pydata(pts,[],faces);me.materials.append(m);me.update()
    o=b.data.objects.new('P07 Tea '+n,me)
    (moving if onleaf else frame).objects.link(o)
    o.parent=H if onleaf else root
    o.location=pos-axis if onleaf else pos
    if bevel:
        mod=o.modifiers.new('P07 eased edge','BEVEL');mod.width=bevel*.001;mod.segments=2;mod.harden_normals=True
    return o
def q(n,x0,x1,y0,y1,z0,z1,m,on=False,bev=0):
    assert x1>x0 and y1>y0 and z1>z0,n
    c=mm((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)
    pts=[mm(x,y,z)-c for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    return add(n,pts,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,c,on,bev)
def disk(n,x,y,z,r,lenmm,m,on=True,axisdim=1):
    count=16
    v=[]
    for h in [-.5,.5]:
        for j in range(count):
            a=2*math.pi*j/count;u=r*math.cos(a);v1=r*math.sin(a)
            v.append(mm(h*lenmm,u,v1) if axisdim==0 else mm(v1,h*lenmm,u))
    f=[tuple(reversed(range(count))),tuple(range(count,2*count))]+[(i,(i+1)%count,(i+1)%count+count,i+count) for i in range(count)]
    return add(n,v,f,m,mm(x,y,z),on,.22)
# Local rebate at the existing aperture. 0.1 mm nominal relief between seal and closed skin.
for l,r in [(1550.5,1566.5),(2433.5,2449.5)]:
    q('Stop stile',l,r,-45,-24,3.5,2158,trim,False,.55)
    q('Stile bulb',l,r,-24,-21.6,3.5,2158,epdm,False,.27)
for z0,z1,n in [(2140,2158,'Head'),(3.5,13.5,'Sill')]:
    q(n+' stop',1566.5,2433.5,-45,-24,z0,z1,trim if n=='Head' else alloy,False,.45)
    q(n+' bulb',1566.5,2433.5,-24,-21.6,z0,z1,epdm,False,.28)
# Rebuild the strike-side jamb surface with a blind recess. Keep the original object, dimensions and shader.
jamb=min((o for o in F.objects if o.name.startswith('Frame')),key=lambda o:o.location.x)
assert (jamb.location-mm(1523,-50,1079)).length<.00002
verts=[];faces=[]
def loop(x,y0,y1,z0,z1):
    verts.extend([mm(x,y,z)-jamb.location for y,z in [(y0,z0),(y1,z0),(y1,z1),(y0,z1)]])
loop(1495.5,-122.5,22.5,0,2158);loop(1550.5,-122.5,22.5,0,2158)
loop(1550.5,-8.5,9.5,1005,1029);loop(1537,-8.5,9.5,1005,1029)
faces.append((3,2,1,0))
for i in range(3):
    for j in range(4):
        a=i*4+j;c=i*4+(j+1)%4
        faces.append((a,c,c+4,a+4))
faces.append((12,13,14,15))
me=b.data.meshes.new('P07 Tea blind keeper recess');me.from_pydata(verts,[],faces);me.materials.append(trim);me.materials.append(dark)
for p in list(me.polygons)[9:]:p.material_index=1
me.update();jamb.data=me
for mod in jamb.modifiers:
    if mod.type=='BEVEL':mod.width=.00048
# Steel keeper and faceplate, moving tongue projects 12 mm beyond the leaf while latched.
for zz in [(957,1005),(1029,1077)]:q('Strike plate',1550.5,1551.25,-14.5,18.5,*zz,alloy,False,.21)
for yy in [(-14.5,-8.5),(9.5,18.5)]:q('Strike side',1550.5,1551.25,*yy,1005,1029,alloy,False,.13)
for zz in [(959,1008),(1026,1075)]:q('Latch rail',1552.36,1553,-12.5,13.5,*zz,alloy,True,.18)
for yy in [(-12.5,-5.5),(6.5,13.5)]:q('Latch side',1552.36,1553,*yy,1008,1026,alloy,True,.1)
for zz in [972,1062]:
    disk('Strike screw',1551.405,.5,zz,2.7,.31,edge,False,0)
    disk('Latch screw',1552.26,.5,zz,2.6,.20,dark,True,0)
# Surface projection only, from flush to fully engaged. The spring body inside the solid door is not modelled.
tongue=add('Latch nose',[mm(x,y,z) for z in [-8.2,8.2] for x,y in [(-6,-5),(0,-5),(0,5),(-12,5),(-12,1)]],
    [(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)],edge,mm(1553,.5,1017),True,.20)
drive(tongue,'scale',0,'max(0.001,1-max(press,min(1,angle*5)))')
# Split hinge cheeks joined to a common stationary spindle.
for hub in [241,1117,1965]:
    q('Jamb leaf',2456.25,2483,22.5,25,hub-40,hub+40,alloy,False,.35)
    q('Door leaf plate',2413,2440.25,22.5,25,hub-40,hub+40,alloy,True,.35)
    for lower,upper,side in [(-42,-16,True),(-14,14,False),(16,42,True)]:
        # Metal straps end outside the 8 mm pin radius.
        x0,x1=(2438.8,2440.25) if side else (2456.25,2457.7)
        q('Hinge strap',x0,x1,24,33.5,hub+lower,hub+upper,alloy,side,.32)
    for sx,swing in [(2422,True),(2474,False)]:
        for z in [hub-27,hub+27]:
            disk('Countersunk',sx,25.2,z,2.9,.4,edge,swing)
            q('Recess',sx-1.8,sx+1.8,25.4,25.62,z-.31,z+.31,dark,swing,.06)
# Frequent contact details, both faces. Kick guards clear the stop and preserve the original oak and vision panel.
rng=random.Random(1227)
for sign in [-1,1]:
    y=.5+sign*22
    q('Brushed kick plate',1573,2427,*sorted((y,y+sign*1.2)),39,194,alloy,True,.46)
    for x in [1586,2000,2414]:
        for z in [51,182]:disk('Kick plate fastener',x,y+sign*1.41,z,2.3,.42,dark,True)
    for j in range(19):
        x=rng.uniform(1695,2270);w=rng.uniform(8,61);z=rng.uniform(71,139)
        o=q('Shoe scrape',x,x+w,*sorted((y+sign*1.21,y+sign*1.34)),z,z+rng.uniform(.36,1.16),edge if j%4 else mark,True)
        o.rotation_euler.y=rng.uniform(-.095,.095)
    disk('Thumb escutcheon',1644,.5+sign*35,926,15,2,antique)
    q('Thumb slot',1642,1646,*sorted((.5+sign*36,.5+sign*36.5)),919,935,dark,True,.2)
    for x in [1624,1664]:disk('Spindle rim screw',x,.5+sign*34.3,1017,2.1,.6,dark)
    # Soft polish on the grip follows the moving lever.
    o=q('Worn contact',1709,1751,*sorted((.5+sign*91.7,.5+sign*92.05)),1015.9,1018.1,edge,True,.13)
    o.parent=handle;o.location+=axis-handleaxis
    for z in (1000,1926):
        for x in (2170,2314):disk('Vision fixing',x,.5+sign*29.68,z,2,.36,edge)
# Driver state is independent of time, and has no Python callbacks.
b.context.view_layer.update()
assert abs(H.rotation_euler.z+math.radians(164))<.0001
print('P07 Pantry armature ready',H.name, len(frame.objects),len(moving.objects),flush=True)
