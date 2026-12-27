"""Optional in-place art direction controls. Geometry is in metres."""
from math import sin,cos
def add_handles(bag):
    groups={g.index:g.name for g in bag.vertex_groups}
    bag.shape_key_add(name='Basis')
    key=bag.shape_key_add(name='Grip • gather loops')
    key.slider_min=-1;key.slider_max=1
    # Positive gathers the two ropes at the grip, negative lets them relax.
    for v,q in zip(bag.data.vertices,key.data):
        x,y,z=v.co
        if not any(groups[g.group].endswith('paper twist') for g in v.groups):continue
        w=min(1,max(0,(z-.277)/.099));w=w*w*(3-2*w)
        if y<0:
            q.co.y+=.0263*w;q.co.x-=.0025*w
        else:
            q.co.y-=.0203*w;q.co.z+=.0047*w;q.co.x-=.0041*w
    rest=bag.shape_key_add(name='Rest • lean to left')
    for v,q in zip(bag.data.vertices,rest.data):
        if not any(groups[g.group].endswith('paper twist') for g in v.groups):continue
        x,y,z=v.co
        w=min(1,max(0,(z-.268)/.12))
        q.co.x-=(.036 if y<0 else .048)*w*w
        q.co.y+=(.027 if y<0 else .018)*w*w
        q.co.z-=(.017 if y<0 else .026)*w*w+.096*x*w
    bag['Grip guidance']='Grip +1 for carrying OR Rest +1 for a relaxed counter pose. Neutral FBX uses both at 0.'
def second_cup(o):
    # Each vertical band of condensate follows the same circular wall.
    # Preserve the printed UVs, base, lid registration and material slots.
    o.data=o.data.copy()
    idx=next(g.index for g in o.vertex_groups if g.name=='Beads')
    for v in o.data.vertices:
        if not any(g.group==idx for g in v.groups):continue
        x,y,z=v.co
        t=.63+.24*sin(57*z)
        v.co.x=cos(t)*x-sin(t)*y
        v.co.y=sin(t)*x+cos(t)*y
    o.data.update()
