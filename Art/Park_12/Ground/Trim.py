"""Execute on the P05/P08 working copy in world metres. Do not save the source.
Clip the east/west overrun, let the R04 tile floor through, and adjust two parking rows.
"""
import bpy as b,bmesh
from mathutils import Vector as V
def retain_crossing():
 s=b.context.scene;done=[];shift=[]
 b.context.view_layer.update()
 for o in list(s.objects):
  if o.type!='MESH':continue
  is_paving=o.name.startswith('02B · Granite slabs')
  if o.get('P12_Trim') and (not is_paving or o.get('P12_R04')):continue
  if o.name.startswith(('02A · Asphalt and markings','02B · Granite slabs','03 · Signals, bollards')):
   w=o.matrix_world.copy();inv=w.inverted()
   m=bmesh.new()
   def cut(point,normal,remove=False):
    bmesh.ops.bisect_plane(m,geom=list(m.verts)+list(m.edges)+list(m.faces),
     plane_co=inv@V(point),plane_no=(w.to_3x3().transposed()@V(normal)).normalized(),
     clear_outer=remove,clear_inner=False,dist=.000001)
   try:
    m.from_mesh(o.data)
    if not o.get('P12_Trim'):
     for x,dx in [(-84.,-1.),(68.,1.)]:cut((x,0,0),(dx,0,0),True)
    if is_paving:
     # P10 Row/row.py floor has .009 m jamb and .0075 m threshold offsets.
     west,east,south=-80.491,-49.509,-53.4925
     for edge in (west,east):cut((edge,0,0),(1,0,0))
     cut((0,south,0),(0,1,0))
     def inside(p):return west+.00001<p.x<east-.00001 and p.y>south+.00001
     discard=[f for f in m.faces if inside(w@f.calc_center_median())]
     bmesh.ops.delete(m,geom=discard,context='FACES')
     # A bevel seam can leave a detached edge or a sub-millimetre sliver.
     remain=[v for v in m.verts if inside(w@v.co)]
     if remain:bmesh.ops.delete(m,geom=remain,context='VERTS')
     assert not any(inside(w@v.co) for v in m.verts),'R04 cutoff left an interior vertex'
     print('P12 R04 seam',len(remain),'vertices',flush=True)
     print('P12 R04 floor cut',len(discard),'faces',flush=True)
    assert all(-84.0001<=(w@v.co).x<=68.0001 for v in m.verts)
    if o.data.users>1 or o.data.library:o.data=o.data.copy()
    m.to_mesh(o.data);o.data.update()
   finally:m.free()
   o['P12_Trim']=1
   if is_paving:o['P12_R04']=1
   done.append(o.name)
  elif o.name.startswith('E-bike ') and -76.1<o.matrix_world.translation.y<-75.15 and any(abs(o.matrix_world.translation.x-x)<2.28 for x in (13.45,45.45)):
   # Original parked rows extend to Y -76.4342, inside R02/R03 approaches.
   mt=o.matrix_world.copy();mt.translation.y+=.49;o.matrix_world=mt
   o['P12_Trim']=1;shift.append(o.name)
 b.context.view_layer.update()
 print('P12 TRIM',done,'bikes moved',len(shift),flush=True)
 if done:s['P12_Trim']='x -84..68; y -80..-52; R04 floor cut'
 return done,shift
if __name__=='__main__':retain_crossing()
