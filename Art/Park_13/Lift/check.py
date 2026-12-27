"""Measure the clear opening of both sets of sliding doors at three limits."""
def verify(s,R):
 import bpy as b,csv
 from mathutils import Vector as V
 lines=[]
 # Transient test on each linked ID, no library override or save.
 for tag in ['A','Street']:
  ctrl=s.objects['P13 lift '+tag]
  leaves=[o for o in ctrl.children if o.name.startswith('Car Sliding leaf')]
  assert len(leaves)==4
  base=ctrl['Open']
  for n in [0.,.5,1.]:
   ctrl['Open']=n;ctrl.update_tag()
   b.context.view_layer.update()
   for y in (.158,.223):
    doors=sorted([o for o in leaves if abs(o.location.y-y)<.002],key=lambda x:x.location.x)
    u,v=doors
    a=max((u.matrix_world@V(p)).x for p in u.bound_box)
    c=min((v.matrix_world@V(p)).x for p in v.bound_box)
    # Capped by stile at 1.377 m
    lines.append([tag,y,n,round(min(1.377,c-a)*1000,1)])
    assert abs(c-a-.0024-n*1.378)<.001,lines[-1]
  ctrl['Open']=base;ctrl.update_tag()
 b.context.view_layer.update()
 with (R/'Checks/Lift.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['Level','LeafOffset_m','Open','Clear_mm']);w.writerows(lines)
 print('LIFT',lines,flush=True)
