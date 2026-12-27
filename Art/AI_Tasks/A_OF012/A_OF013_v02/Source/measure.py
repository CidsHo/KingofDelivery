import bpy as b, math,csv,json
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'Checks';S=b.context.scene;O=b.data.objects
def write(n,head,rows):
 with open(D/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
assert not any(c.name.startswith('90') for c in b.data.collections)
assert not [i for i in b.data.images if i.filepath and not i.packed_file and not Path(b.path.abspath(i.filepath)).exists()]
assert tuple(S['Park_origin_cm'])==(-1900,-3600,0)
def update(q):
 for name in ['CTRL West','CTRL Centre','CTRL East','P13 lift Street']:
  o=O[name];o['Open']=q;o.update_tag()
 b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
def bounds(o,exact=False):
 e=o.evaluated_get(dg)
 if exact or e.type!='MESH':
  me=e.to_mesh();pts=[e.matrix_world@v.co for v in me.vertices];e.to_mesh_clear()
 else:pts=[e.matrix_world@Vector(v) for v in e.bound_box]
 if not pts:return
 return [round(f(c)*100,5) for f in [min,max] for c in zip(*pts)]
update(1)
stat=[];parts=[];gates=[];lift=[];cam=[]
for o in S.objects:
 if o.type=='CAMERA':
  t=o.matrix_world.to_quaternion()@Vector((0,0,-1))
  cam.append([o.name,*[round(x*100,3) for x in o.location],*[round(x,6) for x in t],o.data.lens,o.data.shift_y]);continue
 if o.type not in ('MESH','CURVE','FONT') or o.hide_render:continue
 if o.parent and o.parent.name.startswith('Hinge'):parts.append(o);continue
 if 'pair' in o:lift.append(o);continue
 co=bounds(o)
 if not co or co[2]>=220 or co[5]<=.8:continue
 if o.name.startswith('SM_KOD_A12_LiftFrame_v01') and not o.name.endswith('.001'):
  # The cut-through frame cannot be tested as a single solid.
  me=o.data
  for base in range(0,len(me.vertices),8):
   pts=[o.matrix_world@v.co for v in list(me.vertices)[base:base+8]]
   row=[round(f(c)*100,5) for f in [min,max] for c in zip(*pts)]
   if row[2]<220:stat.append([*row,'Jamb '+str(base)])
 else:stat.append([*co,o.name])
write('Cameras','Name Xcm Ycm Zcm DirX DirY DirZ Lens ShiftY',cam)
for ref in csv.DictReader(open(D/'Ref_Lobby.csv',encoding='utf-8-sig')):
 o=O[ref['Shot']];pos=Vector([float(ref[k+'_cm']) for k in 'XYZ']);tar=Vector([float(ref['Target'+k+'_cm']) for k in 'XYZ'])
 assert (pos-o.location*100).length<.002 and abs(o.data.lens-float(ref['Lens_mm']))<.001 and abs(o.data.shift_y-float(ref['ShiftY']))<.001
 assert ((tar-pos).normalized()-o.matrix_world.to_quaternion()@Vector((0,0,-1))).length<.002
def section(p,y,arr):
 a,l=max([(X,n) for x,u,z,X,v,Z,n in arr if u-.0001<=y<=v+.0001 and X<p]+[(-1000,'-')])
 d,r=min([(x,n) for x,u,z,X,v,Z,n in arr if u-.0001<=y<=v+.0001 and x>p]+[(2500,'-')])
 blocked=[n for x,u,z,X,v,Z,n in arr if u-.0001<=y<=v+.0001 and x<=p<=X]
 return [round(y,4),a,d,round(d-a,4) if not blocked else 0,round(min(p-a,d-p),4) if not blocked else 0,l,r,' '.join(blocked)]
def scan(p,y1,y2,arr,step):
 ys=sorted({v for q in arr for v in (q[1],q[4]) if y1<v<y2}|{y1,y2})
 return [section(p,t,arr) for t in sorted(set(ys+[(a+d)/2 for a,d in zip(ys,ys[1:])]+[y1+i*step for i in range(int((y2-y1)/step)+1)]))]
fixed=[row for row in stat if 700<row[1]<860 and row[0]>430 and row[3]<970]
rows=[];cards=[];doors=[]
for deg in range(91):
 update(deg/90)
 # Rigid local mesh bounds transformed via the evaluated hinge matrices.
 geom=[[*bounds(o),o.name] for o in parts]
 for label,axis in [('West',541.25),('Centre',700),('East',858.75)]:
  arms=[r for r in geom if label in r[6]]
  l=max((r[3],r[6]) for r in arms if r[6].endswith(' L'));r=min((r[0],r[6]) for r in arms if r[6].endswith(' R'))
  gap=round(r[0]-l[0],4);gate=min(scan(axis,708,863,arms+fixed,10),key=lambda a:a[3])
  rows.append([label,deg,*l,*r,gap,gate[3],gate[5],gate[6],gate[4]>=30])
  if deg in (0,45,90):cards.append([label,deg,[[o.name,bounds(o,True)] for o in parts if label in o.name]])
 if deg in (0,45,90):
  for track in range(2):
   pair=[o for o in lift if o['pair']==track];left=next(o for o in pair if o['side']==-1);right=next(o for o in pair if o['side']==1)
   a,d=bounds(left,True),bounds(right,True);g=round((d[0]-a[3])*10,2);lim=min(g,1377.)
   doors.append([deg/90,round((d[1]+d[4])/200-16,3),g,lim,lim>=600])
write('GateSweep','Lane Angle_deg Left_cm LeftPart Right_cm RightPart ArmGap_cm TotalGap_cm LimitL LimitR D60',rows)
write('Lift','Open Offset_m SlidingGap_mm WithJamb_mm D60',doors)
print('GATES',[r for r in rows if r[0]=='Centre' and r[1] in (0,45,90)],flush=True)
print('LIFT',doors,flush=True)
full=stat+[[*bounds(o),o.name] for o in parts+lift]
head='Y_cm Left_cm Right_cm Width_cm AxisRadius_cm L R Blocker'
main=scan(700,-15,1530,full,2.5);west=scan(554,1500,1738,full,1)
write('Axis',head,main);write('Board',head,west)
print('NARROW',min(main,key=lambda a:a[3]),min(west,key=lambda a:a[3]),flush=True)
detail=[]
for name,fn in [('Pivot','Swing pivot'),('Cabinet','Turnstile'),('Face','Face reader'),('Mask','Black mask'),('NFC','NFC inset'),('Pad','Reader'),('Visor','Visor'),('Glass','Glass Centre'),('Rim','Safety edge Centre'),('Clamp','Clamp Centre')]:
 a=[q for q in full if q[6].startswith(fn) and 560<q[0]<860 and 708<q[1]<861]
 l=max((q[3],q[6]) for q in a if q[3]<700);r=min((q[0],q[6]) for q in a if q[0]>700);detail.append([name,*l,*r,round(r[0]-l[0],4)])
write('Components','Group L_cm PartL R_cm PartR Gap_cm',detail)
for q in detail:print(q)
with open(D/'Footprints.json','w') as f:json.dump({'static':fixed,'arms':cards},f)
pub=O['CTRL Public'];out=[]
for night,power in ((0.,1.),(1.,1.),(1.,0.)):
 pub['Night']=night;pub['Power']=power;pub.update_tag();b.context.view_layer.update()
 for o in S.objects:
  if o.type=='LIGHT':out.append([night,power,o.name,o.users_collection[0].name,round(o.data.energy,5)])
write('Lights','Night Power Light Group Energy',out)
print('LIGHTS',len(out))
# Sweep the 60 cm upright footprint on the horizontal leg, including both turns.
cross=[]
for i in range(147):
 x=700-i
 dist,name=min((math.hypot(max(u-x,x-U,0),max(v-1500,1500-V,0)),n) for u,v,z,U,V,Z,n in full)
 cross.append([x,1500,round(dist,4),name,dist>30])
write('Link','X_cm Y_cm AxisRadius_cm Nearest D60',cross)
print('LINK',min(cross,key=lambda r:r[2]))
assert min(r[2] for r in cross)>30.5
