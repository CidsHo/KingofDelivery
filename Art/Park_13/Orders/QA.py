"""Run on the S03-only scene after integration. Reports in metres and world coordinates."""
from pathlib import Path
import bpy as b,csv,json,math,numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parent
s=b.context.scene
if not s.objects.get('CTRL Orders'):
 for co in list(s.collection.children):
  if co.name.startswith(('P02','GUIDES')):s.collection.children.unlink(co)
 src=R/'orders.py';ctx={'__name__':'Orders','__file__':str(src)}
 exec(compile(src.read_text(),str(src),'exec'),ctx)
 ctx['apply']()
ctrl=s.objects['CTRL Orders'];old=s.objects['S03 | Controls']
reg=next(o for o in s.objects if o.parent==old and o.name.startswith('SM_KOD_B03_Register'))
mat=next(j.material for j in reg.material_slots if j.material.name.startswith('M_B03_Orders'))
N=mat.node_tree.nodes
base=next(q for q in s.objects if q.parent==old and q.name.startswith('SM_KOD_B03_Top100') and abs(q.matrix_world.translation.x+20)<.004)
def state(num):
 ctrl['Order']=int(num);ctrl.update_tag();b.context.view_layer.update()
 visible={o['P13_Role']:o for o in s.objects if 'P13_Order' in o and not o.hide_render}
 assert set(visible)==({'Bag','Ticket'} if num==36 else {'Tray','Cup','Cup2','Receipt','Holder'})
 assert all(o.hide_render==o.hide_viewport for o in s.objects if 'P13_Order' in o)
 return visible
def mesh(o,dg):
 t=o.evaluated_get(dg);m=t.to_mesh()
 try:
  p=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',p)
  v=p.reshape(-1,3)@np.asarray(t.matrix_world.to_3x3()).T+np.asarray(t.matrix_world.translation)
  idx=np.empty(len(m.loop_triangles)*3,dtype=np.int32);m.loop_triangles.foreach_get('vertices',idx)
  f=idx.reshape(-1,3)
  return v,v.min(0),v.max(0),BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True),v[f].min(1),v[f].max(1)
 finally:t.to_mesh_clear()
def near(a,c,u,v):return (a<v).all() and (c>u).all()
def geometry(dg):
 fixed={}
 for o in s.objects:
  if 'P13_Order' in o or o.hide_render or o.type not in ('FONT','MESH','CURVE'):continue
  p=np.asarray([o.matrix_world@V(u) for u in o.bound_box])
  if near(p.min(0),p.max(0),[-21.8,-84.5,.011],[-19.47,-79,2.201]):fixed[o.name]=mesh(o,dg)
 return fixed
def cast(v,tris,z):
 foot=v[v[:,2]<=v[:,2].min()+.00006]
 count=0
 for x,y,zz in foot:
  q=tris.ray_cast(V((x,y,z+.002)),V((0,0,-1)),.003)[0]
  if q and abs(q.z-zz)<.00012:count+=1
 return len(foot),count
def sightline(eye,dest,occluders,skip):
 d=V(dest)-V(eye)
 blocked=[]
 for name,(_,_,_,t,_,_) in occluders.items():
  if name in skip:continue
  if t.ray_cast(V(eye),d.normalized(),d.length-.002)[0] is not None:blocked.append(name)
 return blocked
def save(label,header,rows):
 with (R/(label+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
codes=json.loads((R/'Orders.json').read_text())
source=json.loads((R.parents[1]/'Bilingual_01/Copy/Data.json').read_text())
walk=json.loads((R.parents[1]/'Park_08/Routes.json').read_text())['036']['pts'][:4]
stance=list(ctrl['Stance_world']);eye=[*stance[:2],1.53]
walk=[stance[:2],*walk]
light={k:old[k] for k in ['Interior','Sign','Public','PickupScreen','Open','Text','Data']}
summary=[];sweep=[];images=[];states=[];inter=[];orders={}
for num in [36,37]:
 active=state(num);dg=b.context.evaluated_depsgraph_get()
 code=f'{num:03}'
 name='Bag' if num==36 else 'Tray';voucher='Ticket' if num==36 else 'Receipt'
 payload=active[name];ticket=active[voucher]
 fixed=geometry(dg);pack={k:mesh(o,dg) for k,o in active.items()}
 _,l,h,support,_,_=fixed[base.name]
 nums=source['orders'][codes[code]['layer']]
 assert nums['id']==code and source['rooms'][nums['room']]['id']==codes[code]['destination']
 p=[round(v,5) for v in payload.matrix_world.translation]
 front=payload.matrix_world.to_3x3()@V((0,-1,0))
 assert front.y>.999 and abs(p[2]-h[2])<.0001
 result=cast(pack[name][0],support,p[2])
 if num==37:
  for part,backing in [('Holder',support),('Receipt',pack['Holder'][3])]:
   q=cast(pack[part][0],backing,pack[part][1][2]);print('voucher',part,q,flush=True)
   assert q[0]==q[1] and q[0]>0
 claim=source['rooms'][nums['room']]['id']
 raw=pack[name]
 gap=round(100*min(raw[1][0]-l[0],raw[1][1]-l[1],h[0]-raw[2][0],h[1]-raw[2][1]),3)
 overlaps=[]
 for kind,(v,a,c,t,_,_) in pack.items():
  for n,(_,u,w,f,_,_) in fixed.items():
   if n==base.name:continue
   if near(a,c,u,w) and t.overlap(f):overlaps.append(kind+' / '+n)
  for second,(_,u,w,f,_,_) in pack.items():
   if kind>=second:continue
   contacts=len(t.overlap(f)) if near(a,c,u,w) else 0
   vertical_gap=max(a[2],u[2])-min(c[2],w[2])
   supported_pair={kind,second}=={'Holder','Receipt'} and abs(vertical_gap)<.00001
   inter.append([code,kind,second,contacts,int(supported_pair),round(vertical_gap*1000,6) if {kind,second}=={'Holder','Receipt'} else ''])
 for j,(p1,p2) in enumerate(zip(walk,walk[1:])):
  a=np.array([*np.minimum(p1,p2)-.30,.014]);c=np.array([*np.maximum(p1,p2)+.30,2.10])
  obstruct=[n for n,(_,u,w,f,low,high) in {**pack,**fixed}.items() if near(a,c,u,w) and ((high>a).all(1)&(low<c).all(1)).any()]
  sweep.append([code,j+1,*[round(v,5) for v in (*p1,*p2)],len(obstruct),' | '.join(obstruct)])
 e=pack[voucher]
 ticketmid=(e[1]+e[2])/2
 selected=N['B01_Data' if num==36 else 'P13 Orders 037']
 for k in ['Color','Alpha']:
  node=N['P13 Select '+k]
  assert abs(node.inputs[0].default_value-(num-36))<.001
  assert node.inputs[1+num-36].links[0].from_node==selected
 for i,n in enumerate([selected,*[ticket.active_material.node_tree.nodes[k] for k in ['B01_Text','B01_Data','N01_Icon']]]):
  assert n.image.packed_file,n.image.name
  if i in (1,2):assert 'Ticket_'+codes[code]['layer'] in n.image.name
  images.append([code,['Display','TicketText','TicketData','Icon'][i],n.image.name,*list(n.image.size),len(n.image.packed_file.data)])
 blocked=sightline(eye,ticketmid,{**fixed,**pack},[voucher])
 screen=sightline(eye,(-21.35,-84.0598,1.17),{**fixed,**pack},[reg.name])
 summary.append([code,claim,*p,*[round(v,4) for v in stance[:2]],round(math.dist(stance[:2],p[:2]),4),gap,*result,len(overlaps),' | '.join(overlaps),' | '.join(blocked),' | '.join(screen)])
 orders[code]=dict(destination=claim,position_m=p,front_world=[0,1,0],player_world=[round(v,5) for v in stance],player_forward=[0,-1,0],eye_m=eye,ticket_center_m=[round(float(v),6) for v in ticketmid],position_object='P13 Pickup '+code,carry_kind=name,receipt_attached=num==36)
 print(code,summary[-1],flush=True)
for num in [37,36]:
 for txt,data,scr in [(1.,1.,1.),(0.,1.,.4),(1.,0.,1.),(0.,0.,0.)]:
  for k,val in [('Text',txt),('Data',data),('PickupScreen',scr)]:old[k]=val
  old.update_tag();active=state(num)
  ctl=N['B01_Controls'].node_tree.nodes
  states.append([f'{num:03}',txt,data,scr,round(ctl['B01_Text'].outputs[0].default_value,5),round(ctl['B01_Data'].outputs[0].default_value,5),round(N['Mix (Legacy)'].inputs[0].default_value,5),round(N['P13 Select Alpha'].inputs[0].default_value,5)])
for k,v in light.items():old[k]=v
old.update_tag();state(36)
save('Handoff','Order Room X Y Z PlayerX PlayerY Reach_m MinEdge_cm FootVertices Supported StaticHits Collision OccludesTicket OccludesRegister',summary)
save('Walk','Order Segment X0 Y0 X1 Y1 Hits Obstructors',sweep)
save('Images','Order Role Texture Width Height PackedBytes',images)
save('Controls','Order Text Data PickupScreen TextResult DataResult ScreenResult Select037',states)
save('Internal','Order PartA PartB TriangleContacts PlannedSupport VerticalGap_mm',inter)
(R/'Pickup.json').write_text(json.dumps(orders,indent=2)+'\n')
assert all(r[9]==r[10] and r[9]>0 and r[11]==0 and not r[13] and not r[14] for r in summary)
assert all(r[6]==0 for r in sweep)
assert all(not q[3] or q[4] for q in inter)
assert all(r[1:4]==r[4:7] for r in states)
print('PASS P13',flush=True)
