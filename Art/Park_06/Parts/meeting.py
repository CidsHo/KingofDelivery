"""P06 additive dressing for the B01 meeting room. All input coordinates in millimetres, Blender in m."""
import bpy as b
import math as m
from mathutils import Matrix,Vector

def review_sample():
    collection=b.data.collections.new('P06 | 1207 | Materials review')
    b.context.scene.collection.children.link(collection)
    def mat(tag,h,rough=.5,metal=0,alpha=1):
        ma=b.data.materials.new('P06 1207 '+tag)
        ma.use_nodes=True
        rgba=tuple((v/255)**2.2 for v in bytes.fromhex(h))+(1.,)
        ma.diffuse_color=rgba
        p=ma.node_tree.nodes.get('Principled BSDF')
        for k,v in [('Base Color',rgba),('Metallic',metal),('Roughness',rough),('Alpha',alpha)]:
            p.inputs[k].default_value=v
        return ma
    colors=[mat(tag,color) for tag,color in [
        ('foamcore','ebe0cc'),('kraft','b18757'),('blueblack','202f3a'),
        ('spruce','26645d'),('clay','c06a47'),('sage','98aca2'),('honey','d8a657'),
        ('sand','ceae8f'),('edge','63564f'),('linden','ddbf90')]]
    paper,kraft,ink,pine,clay,sage,honey,sand,edge,balsa=colors
    brass=mat('brass','c6a36a',.28,.79)
    acetate=mat('smoked acetate','468899',.13,.19,.25)
    tide=mat('dried tea','623b29',.4,0,.35)
    cloth=mat('felt base','434a49',.83)
    cache={}
    def part(name,x,y,z,dx,dy,dz,ma,bevel=.25,turn=0,facets=0):
        key=dx,dy,dz,ma,facets
        if key not in cache:
            ring=[(m.cos(i*2*m.pi/facets),m.sin(i*2*m.pi/facets)) for i in range(facets)] if facets else [(-1,-1),(1,-1),(1,1),(-1,1)]
            n=len(ring)
            me=b.data.meshes.new('P06 model '+name)
            faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
            me.from_pydata([(dx*a*.0005,dy*c*.0005,dz*d*.001) for d in [0,1] for a,c in ring],[],faces)
            me.materials.append(ma)
            if facets:
                for p in list(me.polygons)[2:]:p.use_smooth=True
            cache[key]=me
        o=b.data.objects.new('P06 1207 '+name,cache[key]);collection.objects.link(o)
        o.matrix_world=T@Matrix.Translation(Vector((x,y,z))*.001)@Matrix.Rotation(turn,4,'Z')
        if bevel:
            mod=o.modifiers.new('Cut edge','BEVEL')
            mod.width=min(bevel,min(dx,dy,dz)*.37)*.001;mod.segments=2
    # Removable cutaway storefront model. 1:25, ash battens and loose foam-core spacers.
    T=Matrix.Translation((1.995,2.81,.75))@Matrix.Rotation(-.045,4,'Z')
    part('Presentation case',0,0,0,432,234,10,cloth,1.8)
    part('Site edge',0,0,10,428,230,5,kraft,.6)
    part('Mount',0,0,15,425,227,2,paper)
    part('Floor',-6,10,17,370,164,3,balsa)
    for j in range(7):
        part('Board seam',-159+49*j,10,20,.6,163,.18,kraft,0)
    part('Back',-6,89,20,370,6,133,paper)
    part('Kitchen wing',-188,8,20,6,156,133,paper)
    part('Screen',-127,82,20,112,8,121,pine)
    for j in range(3):
        part('Service shelf',-127,68,66+j*24,105,20,3,balsa)
        for k in range(5):
            part('Tin',-168+k*12,65,69+j*24,8,8,11,[sand,clay,paper][(j+k)%3],.25,facets=10)
    part('Back bench',-127,61,20,112,30,42,edge)
    part('Retail island',-88,-9,20,134,31,38,pine,1.3)
    for j in range(17):
        part('Rib',-151+7.8*j,-25,20,4,1.5,37,balsa)
    part('Counter',-88,-9,58,138,37,4,paper,.5)
    part('Terminal',-50,-10,62,22,16,17,ink)
    part('Trim',24,83,20,181,5,82,sage)
    for j in range(10):
        part('Batten',-58+18*j,79,20,5,4,82,balsa)
    part('Bench seat',34,62,20,148,31,19,clay,.9)
    for x in (-3,65):
        for y,h,d,ma in [(25,28,37,paper),(-12,17,19,pine)]:
            part('Pedestal',x,y,20,5,5,h,ink,.3,facets=12)
            part('Top',x,y,20+h,d,d,3,ma,.4,facets=20)
    for x in (124,176):
        part('Pier',x,-68,20,5,5,111,pine)
    part('Glazing',150,-68,20,47,1,111,acetate)
    part('Return',176,10,20,5,150,111,acetate)
    part('Fascia',150,-68,131,59,7,14,pine)
    part('Awning',150,-79,124,62,25,3,clay)
    part('Scale plinth',-121,-92,17,119,19,1,ink)
    for i in range(6):
        part('Scale mark',-163+16*i,-92,18,8,5,.25,paper,0)
    # Brass-bound sample deck on the front left. Pivot and all card tips avoid the bottle and handoff.
    T=Matrix.Translation((1.481,1.740,.75))
    for i,col in enumerate((ink,pine,sage,balsa,honey,clay,edge)):
        th=-.335+i*.111
        for x,width,height,ma in ((65,162,1.18,paper),(83,121,.27,col)):
            part('Sample chip',x*m.cos(th),x*m.sin(th),1.45*i+(0 if ma==paper else 1.18),width,42,height,ma,.15,th)
    part('Binding',0,0,10.15,14,14,2.45,brass,.54,facets=24)
    part('Recess',0,0,12.6,6,6,.3,ink,.12,facets=20)
    # Broken ring left behind by the previous visitor's cup, inside the front lip.
    T=Matrix.Translation((2.492,1.817,.75))
    for i in range(66):
        if 10<=i<17 or 34<=i<42 or i in (5,6,25,54):continue
        a=i*2*m.pi/66
        r=36+.35*m.sin(6*a)
        part('Ring residue',r*m.cos(a),r*m.sin(a),.12,3.5,1.32+.59*m.sin(3*a),.14,tide,0,a+m.pi/2)
    for x,y,d in [(-34,-31,5),(-41,-29,2.6),(-46,-26,1.5)]:
        part('Tea fleck',x,y,.12,d,d*.81,.15,tide,0,facets=12)
    print('P06 meeting',len(collection.objects),'objects',len(cache),'unique meshes',flush=True)

review_sample()
