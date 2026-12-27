"""Append two independently reviewable deliveries to an open P06 A12 scene. Never save here."""
from pathlib import Path
from math import radians
import bpy as b

ROOT = Path(__file__).resolve().parents[2]
s = b.context.scene
assert 'CTRL P07 Delivery' not in s.objects, 'Delivery preview already present'
assert all(n in s.objects for n in ('Credenza top','Boardroom table','CTRL A12_1207'))
folder = b.data.collections.new('P07 | Deliveries 036 + 037')
s.collection.children.link(folder)

def add(name, data=None):
    obj = b.data.objects.new(name,data)
    folder.objects.link(obj)
    if data is None:
        obj.empty_display_size = .045
    obj.hide_select = data is not None
    return obj

floor = 46.8
ctrl = add('CTRL P07 Delivery')
ctrl.location = (0,-32,floor+1.6)
ctrl['mode'] = 0
ctrl['progress'] = 0.
ctrl.id_properties_ui('mode').update(min=0,max=137,description='0 Off | 36/37 paper bag | 136/137 two cups')
ctrl.id_properties_ui('progress').update(min=0.,max=1.,precision=3,description='0 sign  |  0.52 turn  |  0.80 set down  |  1.00 step back')

# All motion is keyed on the controller value, never on a time or a scene frame.
def driver(obj,channel,index,key,expr=None):
    fc = obj.driver_add(channel,index)
    for m in list(fc.modifiers):
        fc.modifiers.remove(m)
    d = fc.driver
    d.type = 'SCRIPTED' if expr else 'AVERAGE'
    v = d.variables.new()
    v.type = 'SINGLE_PROP'
    v.name = 'val'
    v.targets[0].id = ctrl
    v.targets[0].data_path = '["'+key+'"]'
    if expr:
        d.expression = expr
    return fc

def curve(obj,attr,index,points):
    fc = driver(obj,attr,index,'progress')
    for x,y in points:
        fc.keyframe_points.insert(x,y).interpolation = 'LINEAR'
    fc.extrapolation = 'CONSTANT'
    fc.update()

# progress, eye X/Y, heading (+Y = 0), depression, pack X/Y, Z above floor, heading.
paths = {
 36: [
 (0,  4.68,-29.76, -4,16,   4.805,-29.18,.89,  -4),
 (.20,5.05,-28.30,  0,19,   5.095,-27.74,.91,   0),
 (.32,5.04,-27.52,  6,21,   5.01, -26.99,.93,   6),
 (.40,5.01,-26.98, 37,25,   4.71, -26.68,.98,  38),
 (.46,4.82,-26.82, 82,26,   4.31, -26.77,1.01, 82),
 (.52,4.35,-26.81, 96,25,   3.82, -26.83,.98,  90),
 (.61,3.70,-26.91,121,27,   3.22, -27.17,.99,  90),
 (.68,3.32,-27.01,147,31,   2.902,-27.39,1.02, 90),
 (.73,3.26,-27.04,150,33,   2.902,-27.67,1.02, 90),
 (.80,3.26,-27.04,150,34,   2.902,-27.67,.871, 90),
 (1,  3.85,-26.91,129,24,   2.902,-27.67,.871, 90)],
 37: [
 (0,  -12.64,-32.32, -88,16,  -12.07,-32.39,.89,-88),
 (.20,-11.47,-32.59, -90,19,  -10.91,-32.66,.90,-90),
 (.34,-10.66,-32.61, -90,21,  -10.10,-32.68,.91,-90),
 (.43,-10.12,-32.63,-105,23,  -9.602,-32.82,.92,-105),
 (.52,-9.865,-32.81,-138,26,  -9.536,-33.24,.94,-138),
 (.62,-9.810,-33.31,-107,28,  -9.300,-33.47,.95,-107),
 (.69,-9.78,-33.45,  -90,30,  -9.203,-33.45,.94,-90),
 (.73,-9.78,-33.45,  -90,34,  -9.088,-33.45,.92,-90),
 (.80,-9.78,-33.45,  -90,39,  -9.088,-33.45,.75,-90),
 (1,  -10.38,-33.36, -94,24,  -9.088,-33.45,.75,-90)]
}
parts = {'Bag':(0,0,0,0),'Ticket':(.0605,-.080435,.123,0),
         'Tray':(0,0,0,0),'Cup':(-.06,0,.0055,-.12),'Cup2':(.06,0,.0055,.12)}
for order, route in paths.items():
    code = f'{order:03}'
    camera = add('P07 Carry '+code,b.data.cameras.new('P07 Carry lens '+code))
    camera.data.lens = 18
    camera.data.clip_start = .025
    camera.data.clip_end = 250
    camera.data.display_size = .09
    camera.location.z = floor+1.53
    payload = add('P07 Payload '+code)
    for obj,attr,i,k,func in (
       (camera,'location',0,1,float),(camera,'location',1,2,float),
       (camera,'rotation_euler',2,3,radians),(camera,'rotation_euler',0,4,lambda x:radians(90-x)),
       (payload,'location',0,5,float),(payload,'location',1,6,float),
       (payload,'location',2,7,lambda x:floor+x),(payload,'rotation_euler',2,8,radians)):
        curve(obj,attr,i,[(row[0],func(row[k])) for row in route])
    srcpath = ROOT/'Bilingual_01'/'Scenes'/('Props.blend' if order==36 else 'Meeting.blend')
    kinds = ('Bag','Ticket','Tray','Cup')
    with b.data.libraries.load(str(srcpath),link=False) as (src,dst):
        dst.objects = ['SM_KOD_CDL_'+k+'_v01' for k in kinds]
        assert set(dst.objects) <= set(src.objects)
    imported = dict(zip(kinds,dst.objects))
    imported['Cup2'] = imported['Cup'].copy()
    for kind,obj in imported.items():
        obj.animation_data_clear()
        obj.parent = payload
        obj.matrix_parent_inverse.identity()
        obj.name = 'P07 '+code+' '+kind
        obj.hide_select = True
        folder.objects.link(obj)
        x,y,z,angle = parts[kind]
        obj.location = (x,y,z)
        obj.rotation_euler = (0,0,angle)
        tray = kind not in ('Bag','Ticket')
        if tray:
            # Tray grip is higher than the hanging paper bag. Set it down flush.
            curve(obj,'location',2,[(0,z+.127),(.58,z+.127),(.73,z+.03),(.80,z),(1,z)])
        for prop in ('hide_render','hide_viewport'):
            driver(obj,prop,-1,'mode','val != '+str(order+100*tray))
ctrl.update_tag()
b.context.view_layer.update()
print('P07 Delivery added, mode=0',flush=True)
