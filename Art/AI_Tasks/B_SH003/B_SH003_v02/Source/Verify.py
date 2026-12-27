import bpy as b,csv,math,json,os
from mathutils import Vector
s=b.context.scene
c01='C01 | Controls' in b.data.objects
r=b.data.objects['C01 | Controls' if c01 else 'S03 | Controls']
v='C01' if c01 else 'S03'
def update():
 r.update_tag();b.context.view_layer.update()
def bounds(o):
 pts=[o.matrix_world@p*100 for p in (v.co for v in o.data.vertices)]
 return [(min(t),max(t)) for t in zip(*pts)]
def hit(bb,area):
 return all(u>lo+.001 and l<hi-.001 for (l,u),(lo,hi) in zip(bb,area))
def tri(o):
 p=[o.matrix_world@x.co*100 for x in o.data.vertices]
 for t in o.data.loop_triangles:yield [(min(a),max(a)) for a in zip(*(p[i] for i in t.vertices))]
obs=[o for o in s.objects if o.type=='MESH' and not o.hide_render]
routes=[((-130,-70),(-4000,-3150),(1.4,210))] if c01 else [((-2130,-2008),(-8327,-8267),(1.4,210)),((-2130,-2070),(-8297,-7915),(1.4,210)),((-2100,-1800),(-7945,-7885),(1.4,210))]
def check(box,skip='!'):
 return [o.name for o in obs if not o.name.startswith(skip) and hit(bounds(o),box) and any(hit(t,box) for t in tri(o))]
report={'route_cm':routes,'static_triangle_bbox_hits':[check(a) for a in routes],'cameras_cm':{o.name:list(o.matrix_world.translation*100) for o in s.objects if o.type=='CAMERA'},'missing':[i.name for i in b.data.images if i.users and i.source=='FILE' and not i.packed_file and not os.path.isfile(b.path.abspath(i.filepath))]}
if not c01:
 report['fixed_in_handoff']=check(((-2080,-2020),(-8429,-8379),(98,143)),'SM_KOD_CDL_')
 doors=sorted([o for o in obs if o.name.startswith('SM_KOD_B03_EntryLeaf')],key=lambda o:o.name)
 with open('QA/S03_Sweep.csv','w') as f:
  w=csv.writer(f);w.writerow(['deg','gap_cm','left_min_local_X','left_max_local_X','max_local_Y','gap_within_frame_Y'])
  for i in range(91):
   r['Open']=i/90;update()
   a,d=[bounds(o) for o in doors];gap=a[0][0]-d[0][1]
   p=[bb[0][0] for bb in tri(doors[0]) if bb[1][1]>=-8000]
   w.writerow([i,*[round(q,4) for q in (gap,-1800-a[0][1],-1800-a[0][0],-8000-a[1][0],2*(min(p)+2100) if p else 170)]])
 report['open_clear_cm']=round(gap,4)
 report['screen_check']={}
 for key in ['Interior','Sign','PickupScreen','Public','Sun']:
  r[key]=0.;update()
  report['screen_check'][key+' off cumulative']={k:b.data.materials['M_B03_'+k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value for k in ['LED','Cool','Header','Orders']}
  report['screen_check'][key+' off cumulative'].update({o.name:o.data.energy for o in s.objects if o.type=='LIGHT'})
else:
 r['Closed']=1.;update();report['closed_hits']=check(routes[0])
json.dump(report,open('QA/'+v+'_Test.json','w'),ensure_ascii=False,indent=2);print(str(report)[:580])
