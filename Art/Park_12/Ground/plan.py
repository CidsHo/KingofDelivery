"""World metres, north +Y. Compile the compact P04 plan and P10 entry constraints."""
import csv,json,random,math
from pathlib import Path
R=Path(__file__).resolve().parent
P=R.parents[1]
def write(name,data):
 (R/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def table(name,header,rows):
 with (R/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def overlap(a,b,pad=0):
 return min(a[2],b[2])>max(a[0],b[0])-pad and min(a[3],b[3])>max(a[1],b[1])-pad
def rect(x,y,w,d):return (round(x-w/2,4),round(y-d/2,4),round(x+w/2,4),round(y+d/2,4))
def pathrect(p,q,margin=.49):
 return (min(p[0],q[0])-margin,min(p[1],q[1])-margin,max(p[0],q[0])+margin,max(p[1],q[1])+margin)
def minus(cells,cut):
 out=[];x,y,u,v=cut
 for a,b,c,d in cells:
  if not overlap((a,b,c,d),cut):out.append((a,b,c,d));continue
  for e,f,g,h in [(a,b,x,d),(u,b,c,d),(max(a,x),b,min(c,u),y),(max(a,x),v,min(c,u),d)]:
   if g>e+.0001 and h>f+.0001:out.append((e,f,g,h))
 return out
lots={}
for row in list(csv.reader((P/'Park_04/Site/Lots.csv').open(encoding='utf-8-sig')))[1:]:
 lots[row[0]]=tuple(float(v)/100 for v in row[2:6])
assert len(lots)==34
scope={}
# Read literal route and lawn data only, leaving all reference files untouched.
import ast
for expr in ast.parse((P/'Park_04/Site/blocks.py').read_text()).body:
 if isinstance(expr,ast.Assign) and getattr(expr.targets[0],'id','') in ['walks','lawns']:
  scope[expr.targets[0].id]=ast.literal_eval(expr.value)
doors={'A_N':(-12,-2,0,1),'A_E':(12,-10,1,0),'A_W':(-36,-10,-1,0),'A_S':(0,-52,0,-1),'B':(29,15,0,-1),'C':(-61,15,0,-1),'S03':(-21,-80,0,1)}
for f in ['Old','Row']:
 for key,m in read(P/('Park_10/'+f+'/Routes.json')).items():
  (a,b),(x,y)=m['pts'][:2];L=math.hypot(x-a,y-b)
  doors[key]=(x,y,(a-x)/L,(b-y)/L)
for key,(x,y,u,v) in lots.items():
 if key[0] in 'HW':doors[key]=((x+u)/2,y,0,-1)
approach={k:rect(x+2*dx,y+2*dy,4 if dx else 3.2,4 if dy else 3.2) for k,(x,y,dx,dy) in doors.items()}
table('Entrances','ID X Y OutX OutY Xmin Ymin Xmax Ymax',[[k,*p,*approach[k]] for k,p in doors.items()])
props=[rect(*p) for p in [(-55,11.8,5,2.5),(36,11.8,5,2.5),(-62,46.5,5,2),(31,47.3,4,3),(-4,-.35,4,2.4),(-45,-12.8,3,3),(24,-28.4,4,3),(49,37,4,4),(55,43,6,4),(65,-30,3,3),(101,49,5,2.5),(-112,-35,4,3),(-111,23,4,4),(16,72,4,2),(20,85,3,3)]]
hold=(-84,-80,68,-52)
hroads=[-67,61];vroads=[-92,76]
cross={}
for y in hroads:
 for x in [-140,-104,-80,-51,-12,21,64,88,117,149]:
  if y==-67 and -84<x<68:continue
  cross['H_'+str(x)+'_'+str(y)]=(x,y,False)
for x in vroads:
 for y in [-109,-79,-55,-27,5,39,49,73,105]:
  cross['V_'+str(x)+'_'+str(y)]=(x,y,True)
zones=[(x,y,u,v) for x,u in [(-225,-99),(-85,69),(83,225)] for y,v in [(-175,-74),(-60,54),(68,175)]]
ground=minus(zones,hold)
for q in lots.values():ground=minus(ground,q)
roadzones=[(x-7,-175,x+7,175) for x in vroads]+[(x,y-7,u,y+7) for x,u in [(-225,-99),(-85,69),(83,225)] for y in hroads]
roadbed=minus(roadzones,hold)
routes={}
def route(name,*pts):routes[name]=dict(z=0,pts=list(pts))
# Local links between the two pavement edges. Grade data exported separately.
for tag,(x,y,vertical) in cross.items():
 pts=[(x+d,y) if vertical else (x,y+d) for d in [-10,-7,7,10]]
 route(tag,*pts)
route('S03_cross',(-21,-79.15),(0,-79.15),(0,-52))
for i,(x,y,u,v) in enumerate(scope['walks']):
 pts=[(x,(y+v)/2),(u,(y+v)/2)] if u-x>v-y else [((x+u)/2,y),((x+u)/2,v)]
 if i==6:pts=[(-4.5,69.75),(-4.5,109.9)]
 if i==7:pts=[(-79,76),(61,76)]
 if i==1:pts=[(-40.5,-54),(-40.5,51)]
 if i==2:pts=[(17.5,-54),(17.5,9)]
 if i==4:pts=[(-2.5,-116),(-2.5,-77)]
 route('P04_'+str(i).zfill(2),*pts)
# Preserve principal sidewalk links. Avoid the retained crossing's bike racks and trees.
for y in [-77.84,-55.2,51,71]:
 for j,(x,u) in enumerate([(-171,-102),(-82,66),(86,169)]):
  if y==71 and j==1:route('Pavement_North',(-82,71),(11,71),(11,74.6),(20,74.6),(20,71),(66,71))
  else:route('Pavement_'+str(y)+'_'+str(j),(x,y),(u,y))
for x in [-102,-82,66,86]:
 for j,(y,v) in enumerate([(-125,-77),(-57,51),(71,121)]):
  if x==-82 and j==1:
   route('West_Grove',(-82,-57),(-82,-9),(-83.5,-9),(-83.5,51))
  else:route('Pavement_V'+str(x)+'_'+str(j),(x,y),(x,v))
for k,(x,y,a,b) in doors.items():route('Door_'+k,(x,y),(x+4*a,y+4*b))
paths=[pathrect(p,q,.705) for key,t in routes.items() for p,q in zip(t['pts'],t['pts'][1:])]
reserved=[*lots.values(),*approach.values(),*paths,*props,hold]
# Walkways and open-edge court within northern garden.
for x in [-61,43]:
 route('Garden_'+str(x),(x,109),(x,143))
 route('Court_'+str(x),(x-13,126),(x+13,126))
 route('Loop_'+str(x),(x-13,118),(x+13,118),(x+13,139),(x-13,139),(x-13,118))
paths=[pathrect(p,q,1.81 if key.startswith(('Garden','Court','Loop')) else .705) for key,t in routes.items() for p,q in zip(t['pts'],t['pts'][1:])]
# Street furniture protection uses actual half-width and a small construction tolerance.
fixtures=[]
def locate(kind,x,y,w,d,yaw=0,extra=.085):
 zone=rect(x,y,w,d)
 if any(overlap(zone,b,extra) for b in reserved):return False
 if any(overlap(zone,b[-1],.347) for b in fixtures):return False
 fixtures.append((kind,round(x,3),round(y,3),yaw,zone))
 return True
for tag,(x,y,vertical) in cross.items():
 for sign in [-1,1]:
  for margin in [3.63,4.08,4.53]:
   u,v=(x+sign*7.84,y+sign*margin) if vertical else (x+sign*margin,y+sign*7.84)
   if not any(u>a and u<c and v>b and v<d for a,b,c,d in ground):continue
   if locate('Signal',u,v,.53,.53,(90 if vertical else 0)+(180 if (sign<0)^vertical else 0)):break
for x in vroads:
 for y in hroads:
  for sx in [-1,1]:
   for sy in [-1,1]:
    for shift in [17.6,19.2,21.1,22.6]:
     if locate('RoadSign',x+sx*shift,y+sy*7.71,2.178,.45,180 if sy<0 else 0):break
for vertical in [True,False]:
 for edge in vroads if vertical else hroads:
  for side in [-1,1]:
   for seq,t in enumerate(range(-164 if vertical else -212,171 if vertical else 215,8)):
    u,v=(edge+side*8.225,t) if vertical else (t,edge+side*8.225)
    if any(abs(t-i)<10 for i in (hroads if vertical else vroads)):continue
    if not any(a<u<c and b<v<d for a,b,c,d in ground):continue
    yaw=(90 if vertical else 0)+(180 if (side<0)^vertical else 0)
    kind=['Lamp','Tree','Tree','Lamp','Tree','Power','Lamp','Tree','Hydrant'][seq%9]
    if kind=='Tree':locate(kind,u,v,1.549,1.549)
    elif kind=='Power':locate(kind,u,v,.69 if vertical else 1.271,1.271 if vertical else .69,yaw)
    else:locate(kind,u,v,.439,.439,yaw)
# P04 pocket lawns, and a northern court flanked by housing.
rng=random.Random(3202);plots=[]
for j,bb in enumerate(scope['lawns']+[(-84,113,-36,146),(24,108,67,144),(-32,132,17,149)]):
 cut=[bb]
 for bound in [*plots,*lots.values(),*props,*approach.values(),*paths,hold]:cut=minus(cut,bound)
 for x,y,u,v in cut:
  if min(u-x,v-y)<2.4:continue
  plots.append((x+.14,y+.14,u-.14,v-.14))
  for i in range(min(14,max(1,int((u-x)*(v-y)/92)))):
   for k in range(6):
    a=round(rng.uniform(x+1.12,u-1.12),2);b=round(rng.uniform(y+1.12,v-1.12),2)
    if any(abs(a-p)<3 and abs(b-q)<3 for n,p,q,t,g in fixtures if n in ['Grove','Tree']):continue
    if locate('Grove',a,b,1.234,1.234):break
# The drinking garden's gravel path is flush through the split in the north lawns.
for x in [-61,43]:
 for y in [114.5,129.5]:
  locate('Garden',x+2.83,y,1.98,.47)
table('Fixtures','Kind X Y Yaw Xmin Ymin Xmax Ymax',[[k,x,y,a,*q] for k,x,y,a,q in fixtures])
table('Crossings','Key X Y AcrossX Width',[[k,x,y,int(v),5.6] for k,(x,y,v) in cross.items()])
write('Routes',routes)
write('Plan',dict(ground=ground,roads=roadbed,plots=plots,entrances=approach,sites=lots,props=props,retained=hold,crossings=cross,fixtures=fixtures))
table('Walkable','Type Xmin Ymin Xmax Ymax Z',[[k,*q,z] for k,p,z in [('Pavement',ground,0),('P05',[(-84,-80,68,-74),(-84,-60,68,-52)],0),('Crossing',[rect(x,y,14 if v else 5.6,5.6 if v else 14) for x,y,v in cross.values()]+[(-3,-74,3,-60)],-.006)] for q in p])
if __name__=='__main__':
 import collections
 print('plan:',len(ground),len(plots),collections.Counter(i[0] for i in fixtures))
 for k,d in routes.items():
  if k.startswith('Door_') or k=='S03_cross':continue
  for p,q in zip(d['pts'],d['pts'][1:]):
   names=[n for n,u in lots.items() if overlap(u,pathrect(p,q,.31))]
   if names:print('EDGE',k,names)
