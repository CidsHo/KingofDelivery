import bpy as b
from pathlib import Path
s=b.context.scene
ctrl=next(o for o in s.objects if o.name.startswith('SLIDE'))
assert all(o.data.font.packed_file for o in s.objects if o.type=='FONT')
for k,w,h,z in [('01',330,150,1580),('02',330,80,1450),('03',220,60,1340)]:
 c=next(c for c in b.data.collections if c.name.startswith(k))
 o=next(o for o in c.objects if o.name.startswith('Reveal'))
 assert max(abs(a*1000-t) for a,t in zip((o.dimensions.x,o.dimensions.z,o.location.z),(w,h,z)))<.02
lines=[]
for v in (0,1):
 ctrl['Busy']=v;ctrl.update_tag();s.frame_set(1+v)
 b.context.view_layer.update()
 assert abs(ctrl.location.x*1000-(-33-36*v))<.01
 shown=[o.data.body for o in s.objects if o.type=='FONT' and not o.hide_render]
 assert len(shown)==5 and ['空闲','使用中'][v] in shown
 dg=b.context.evaluated_depsgraph_get()
 total=0
 for o in s.objects:
  if o.type not in ['MESH','FONT'] or o.hide_render or o.users_collection[0].name[:2] in ('90','99'):continue
  ev=o.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles();total+=len(m.loop_triangles);ev.to_mesh_clear()
 lines.append(f'Busy={v}, X={ctrl.location.x*1000:.0f} mm, {total} triangles, '+', '.join(shown))
print(lines)
Path('Checks.txt').write_text('\n'.join(lines)+'\n')
