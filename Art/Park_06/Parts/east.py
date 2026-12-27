"""P06 East branch | overlay in metres. Run once after loading the default P05 floor or kit.
No external data, file I/O, changes to previous objects, materials, signs or light tracks.
"""
import bpy, math, random

def dress_east():
    db=bpy.data
    root=bpy.context.scene.collection
    if any(c.name.startswith("P06 | East |") for c in db.collections):
        raise RuntimeError("East overlay is already installed")
    rng=random.Random(12081210)
    meshes={}
    mats={}
    def col(name):
        collection=db.collections.new('P06 | East | '+name)
        root.children.link(collection)
        return collection
    def material(code,hexcolor,rough=.45,metal=.0,variation=None):
        m=db.materials.new('P06 East | '+code)
        m.use_nodes=True
        bs=m.node_tree.nodes.get('Principled BSDF')
        rgb=tuple((x/255)**2.2 for x in bytes.fromhex(hexcolor))
        bs.inputs['Base Color'].default_value=(*rgb,1)
        m.diffuse_color=(*rgb,1)
        bs.inputs['Roughness'].default_value=rough
        bs.inputs['Metallic'].default_value=metal
        if variation:
            # Object coordinates remain in metres; grain follows vertical fibres.
            f,ratio,lightdark=variation
            tree=m.node_tree
            xyz=tree.nodes.new('ShaderNodeTexCoord');xyz.location=(-980,190)
            scale=tree.nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY'
            scale.inputs[1].default_value=(f,f,f*ratio);scale.location=(-780,190)
            tex=tree.nodes.new('ShaderNodeTexNoise');tex.location=(-580,190)
            tex.inputs['Scale'].default_value=1
            tex.inputs['Detail'].default_value=2.8
            tex.inputs['Roughness'].default_value=.65
            ramp=tree.nodes.new('ShaderNodeValToRGB');ramp.location=(-330,190)
            for stop,pos,k in zip(ramp.color_ramp.elements,(.26,.72),(1-lightdark,1+lightdark)):
                stop.position=pos;stop.color=(*[v*k for v in rgb],1)
            for a,b in [(xyz.outputs['Object'],scale.inputs[0]),(scale.outputs[0],tex.inputs[0]),(tex.outputs[0],ramp.inputs[0]),(ramp.outputs[0],bs.inputs['Base Color'])]:
                tree.links.new(a,b)
        mats[code]=m
    material('Emerald','195556',.35,.24,(57,1,.14))
    material('Patina','396962',.51,.24)
    material('Paint rub','66877b',.59)
    material('Bare alloy','a2a69d',.43,.44)
    material('Recess','212c2d',.48,.31)
    material('Veneer','774730',.49,0,(58,.07,.45))
    material('Flute','a06945',.42,0,(89,.048,.4))
    material('Copper','c59158',.29,.62)
    material('Felt','ae6641',.71,0,(145,1,.22))
    material('Limestone','d4ccbb',.57,0,(18,.87,.26))
    material('Blue slate','354755',.61,.06,(29,.44,.28))
    material('Porcelain','e7eee5',.37)
    material('Maple','b78f6a',.55,0,(69,.08,.43))
    material('Mail','dbd5c1',.8)
    material('Kraft','b48a55',.85)
    material('Clip','854334',.34,.32)
    material('Paper edge','cfcfc7',.71)
    material('Deck','76695b',.56,.12)
    material('Ink wear','514d44',.67)
    material('Shoe wear','736b61',.65)
    material('Coir','494947',.81,0,(175,1,.29))
    material('Mist','bcd6d4',.55)
    material('Speckle','91867b',.66)
    def obj(name,points,faces,m,key,x,y,z,bevel):
        if key not in meshes:
            data=db.meshes.new('P06 East | '+name)
            data.from_pydata(points,[],faces)
            data.materials.append(mats[m])
            meshes[key]=data
        out=db.objects.new('E'+room+' | '+name,meshes[key])
        out.location=(start+x,-28+y,46.8+z)
        geo.objects.link(out)
        if bevel:
            mod=out.modifiers.new('Factory radius','BEVEL')
            mod.width=bevel;mod.segments=2
        return out
    def block(name,x,y,z,a,b,c,m,bevel=.0,tilt=.0):
        verts=[(i*a/2,j*b/2,k*c/2) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
        ob=obj(name,verts,faces,m,(a,b,c,m),x,y,z,bevel)
        if tilt:ob.rotation_euler.y=math.radians(tilt)
        return ob
    def rub(x,y,z,w,t,m):
        # Tapered, irregular rub on the lower panel at latch or boot height.
        vert=[(u*w,0,v*t) for u,v in [(-.50,.0),(-.25,-.49),(.2,-.27),(.50,-.18),(.3,.12),(-.17,.47)]]
        ob=obj('Scuff',vert,[tuple(range(6))],m,('wear',w,t,m),x,y,z,0)
        ob.rotation_euler.y=rng.uniform(-.21,.21)
    def file_stack(x,y,z,n):
        for k in range(n):
            h=.044+.009*(k%3)
            w=.276+(.032 if k%2 else .012)
            t=x+rng.uniform(-.018,.018);off=y+rng.uniform(-.014,.014)
            m=('Emerald','Clip','Blue slate','Kraft')[k%4]
            block('Spare samples',t,off,z+.5*h,w,.205,h,m,.002)
            block('Spare samples | pages',t,off-.1028,z+.5*h,w-.024,.001,h-.011,'Paper edge')
            z+=h
    for room,start,width,kit,paint,metal in [
        ('1208',-8.9,3.6,'print office','Emerald','Bare alloy'),
        ('1209',-5.3,3.6,'consultation','Veneer','Copper'),
        ('1210',-1.7,3.7,'materials','Limestone','Blue slate')]:
        geo=col(room+' | '+kit)
        geo['bay']=room;geo['overlay']='P06';geo['front_y_cm']=-2800
        # Header extrusion covers only the lintel above the independent LED strip.
        block('Lintel',width/2,-.130,2.716,width-.035,.075,.546,paint,.004)
        block('Crown reveal',width/2,-.169,2.961,width-.052,.009,.021,'Recess')
        block('Lintel trim',width/2,-.172,2.474,width-.043,.011,.018,metal,.002)
        block('Door closer',.697,-.113,2.334,.265,.049,.055,metal,.004)
        block('Door closer | rail',.84,-.145,2.353,.436,.016,.014,'Recess')
        block('Pull anchor',1.38,-.078,.877,.042,.051,.024,metal,.003)
        block('Pull anchor',1.38,-.078,1.289,.042,.051,.024,metal,.003)
        for i in (0,1):
            z=.29+i*1.65
            block('Pivot hinge',.546,-.082,z,.068,.055,.116,metal,.004)
        block('Kick plate',1,-.063,.116,.817,.018,.162,metal,.003)
        block('Bottom gasket',1,-.064,.024,.91,.023,.032,'Recess',.003)
        for j in range(2):
            block('Glazing safety band',.924,-.055,.957+.038*j,.728,.001,.014,'Mist')
        for x in [.525,1.475]:
            block('Door reveal',x+(-.057 if x<1 else .057),-.126,1.231,.048,.075,2.41,metal,.003)
        for x,w in [(.225,.427),(1.914,.704)]:
            block('Skirting',x,-.115,.078,w,.04,.14,'Recess',.002)
            block('Skirting cap',x,-.137,.15,w,.005,.008,metal)
        # Small double-sided blade above normal head clearance, fixed to each tenant jamb.
        block('Blade bracket',1.672,-.109,2.217,.087,.028,.185,metal,.005)
        block('Tenant blade',1.672,-.222,2.217,.034,.206,.177,paint,.007)
        for side in [-1,1]:
            x=1.672+side*.0185
            if room=='1208':
                for i in range(3):block('Blade | paper',x,-.22,2.249-.032*i,.003,.112-.023*i,.017,'Porcelain')
            elif room=='1209':
                for i in range(4):block('Blade | flutes',x,-.269+.03*i,2.217,.003,.015,.093,metal)
            else:
                for i,m in enumerate(('Emerald','Blue slate','Felt','Copper')):
                    block('Blade | sample',x,-.251+.056*(i%2),2.189+.056*(i//2),.003,.046,.046,m)
        # Repeated wear stays below sightlines and differs by use.
        for j in range(9 if room=='1208' else 4):
            rub(rng.uniform(.73,1.28),-.0724,rng.uniform(.059,.166),rng.uniform(.018,.083),rng.uniform(.002,.007),'Ink wear')
        if room=='1208':
            block('Pressed side panel',.223,-.123,1.29,.43,.056,2.25,paint,.004)
            for z in [.239,.299,.359,.419,.479,2.019,2.079,2.139,2.199,2.259]:
                block('Vent recess',.22,-.152,z,.255,.003,.018,'Recess',.003)
                block('Vent lip',.22,-.157,z+.008,.264,.012,.008,'Patina',.002)
            for x in [.09,1.73,3.48]:block('Panel join',x,-.168,2.71,.011,.005,.42,'Recess')
            for j in range(5):
                block('Brushed rail',.223,-.156,.74+.063*j,.31,.01,.016,'Patina',.003)
            # Door-side removable correspondence rack with staggered papers.
            block('Correspondence back',1.903,-.109,.787,.45,.028,.288,'Bare alloy',.006)
            block('Correspondence bottom',1.903,-.164,.649,.45,.09,.016,'Recess')
            for x in [1.683,2.123]:block('Correspondence end',x,-.16,.708,.012,.089,.121,'Bare alloy')
            for i in range(6):
                block('Return envelope',1.90+.041*math.sin(i*3.7),-.135-.011*i,.77,.302,.009,.228,['Kraft','Mail','Paper edge'][i%3],.002,(-1)**i*(3+i*.8))
            block('Rack front',1.903,-.208,.718,.451,.01,.153,'Bare alloy',.004)
            block('Rack channel',1.903,-.214,.718,.246,.006,.068,'Recess')
            block('Rack index',1.903,-.218,.718,.217,.003,.049,'Mail')
            block('Hold clip',1.878,-.206,.877,.042,.017,.048,'Clip',.002)
            for j in range(10):
                rub(rng.uniform(.118,.366),-.1516,rng.uniform(.555,.642),rng.uniform(.011,.078),rng.uniform(.001,.006),'Paint rub')
            for j in range(7):
                rub(rng.uniform(1.97,2.07),-.0956,rng.uniform(1.117,1.252),rng.uniform(.007,.029),rng.uniform(.001,.004),'Paint rub')
            # Low cabinet at the front right, in the window. Top carries mixed returns.
            block('Archive plinth',2.88,.559,.07005,1.086,.46,.1309,'Recess')
            block('Archive carcass',2.88,.559,.45175,1.095,.49,.6325,'Patina',.01)
            block('Archive top',2.88,.559,.785,1.133,.512,.034,'Maple',.004)
            for i in range(3):
                for j in range(2):
                    x=2.521+.359*i;z=.296+j*.312
                    block('Archive drawer',x,.304,z,.345,.022,.293,'Emerald',.004)
                    block('Drawer lip',x,.284,z+.071,.152,.021,.029,'Bare alloy',.002)
                    block('Label holder',x,.291,z,.117,.009,.052,'Recess')
                    block('Label card',x,.285,z,.10,.004,.04,'Mail')
            file_stack(2.591,.52,.802,5)
            for i in range(6):
                x=2.916+i*.072;h=.34+.017*(i%3)
                block('Folio',x,.543,.802+h*.5,.069,.236,h,['Blue slate','Kraft','Recess'][i%3],.004)
                block('Spine sticker',x,.423,1.02,.054,.005,.129,'Paper edge')
                block('Index stripe',x,.419,1.057,.054,.003,.024,'Clip' if i%3 else 'Emerald')
            for i in range(3):
                block('Used delivery mat seam',.99,.257+i*.087,.0096,.884,.012,.002,'Shoe wear')
            block('Used delivery mat',.99,.348,.0066,.942,.565,.004,'Coir',.002)
        elif room=='1209':
            # Warm wood fins with a finer ceiling reveal. Existing privacy slats remain.
            for j in range(8):
                x=.041+.053*j
                block('Fluted jamb',x,-.14,1.29,.033,.09,2.247,'Flute',.004)
            for j in range(35):
                x=.074+.1015*j
                block('Fluted fascia',x,-.19,2.718,.041,.045,.433,'Flute',.004)
            for x in (1.61,2.214,2.38,3.46):
                block('Brass batten',x,-.117,1.277,.024,.061,2.215,'Copper',.002)
            for j in range(7):
                block('Privacy bar',2.478+j*.136,-.089,1.23,.038,.061,2.297,'Veneer',.003)
            for z in [.44,1.742]:
                block('Screen brace',2.892,-.068,z,1.125,.022,.04,'Copper')
            for j in range(4):
                rub(1.722+j*.029,-.0956,.31+j*.019,.045,.004,'Ink wear')
            # Open, upholstered sample nook at cabinet end.
            for j in range(3):
                block('Swatch album',2.183,.98,.582+j*.044,.433,.275,.044,['Felt','Porcelain','Blue slate'][j],.004,0)
        else:
            block('Stone reveal',.226,-.136,1.289,.432,.082,2.255,paint,.004)
            for j in range(3):
                block('Expansion gap',.226,-.178,.516+j*.777,.431,.006,.008,metal)
            for j in range(6):
                block('Stone lintel joint',.312+.612*j,-.168,2.73,.009,.005,.424,'Speckle')
            for j in range(4):
                block('Panel profile',1.637+.18*j,-.103,.478,.143,.016,.576,['Blue slate','Veneer','Copper','Limestone'][j],.003)
            # Samples sit on the room side of glazing. No added light source.
            block('Display base',2.919,.219,.1508,1.19,.274,.2924,metal,.008)
            block('Floating rail',2.919,.218,.321,1.233,.288,.048,'Limestone',.006)
            for i,m in enumerate(['Felt','Maple','Limestone','Patina','Blue slate','Copper']):
                h=.638+.163*(i%3)
                block('Slab sample',2.463+.182*i,.234,.345+h/2,.155,.148,h,m,.004)
            for j in range(7):
                rub(.147+j*.019,-.1774,.294+.014*j,.033,.003,'Speckle')
    bpy.context.view_layer.update()

dress_east()
