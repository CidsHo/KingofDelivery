"""Reconcile physical tests and build a scaled plan for review."""
from pathlib import Path
from math import cos,sin,pi
import csv,sys
R=Path(__file__).resolve().parent
def rows(path):return list(csv.DictReader((R/path).open()))
def write(path,header,data):
 with (R/path).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(data)
units={'F':(-21.41,-17.53,pi/2,7.74,3.91,73.,306.),'B':(-16.04,-30.64,-pi/2,10.62,8.49,738.,306.)}
before={r['zone']:r for r in rows('Checks/P15.csv')}
after={r['zone']:r for r in rows('Checks/P16.csv')}
vertical={r['zone']:r for r in rows('Checks/Vertical.csv')}
inst=rows('Data/Instances.csv')
reg={r['id']:r for r in rows('../Components/Registry.csv')}
usage=rows('Checks/Usage.csv')
assert len(set(r['instance'] for r in inst))==sum(int(r['count']) for r in usage)
assert all(int(r['count'])==sum(x['id']==r['id'] for x in inst) for r in usage)
assert all(float(r['centred_m'])>=float(r['target_m']) and float(vertical[k]['floor_high_m'])<.02 and float(vertical[k]['floor_low_m'])>-.02 and float(vertical[k]['overhead_m'])>=2.1 for k,r in after.items())
def check(k):
 v=after[k];old=before[k];a=vertical[k]
 return [k,old['clear_m'],v['clear_m'],v['centred_m'],v['target_m'],a['floor_points'],a['overhead_m']]
write('Checks/Compare.csv','zone before_m after_m centered_m target_m floor_samples headroom_m',[check(k) for k in after])
people=rows('Checks/Forms.csv')
cross=[]
for shop,k in [('F','Flowers_entry'),('B','Books_entry')]:
 p,q,luggage=[next(r for r in people if r['object'].startswith(shop+'_'+marker) and float(r['xmax'])>(-22 if shop=='F' else -16) and (float(r['xmin'])< -21 if shop=='F' else float(r['xmin'])< -15)) for marker in ('Fit_Bag','Fit_Walk','SM_KOD_CDL_Bag')]
 a=[min(float(x['ymin']) for x in [p,luggage]),max(float(x['ymax']) for x in [p,luggage])]
 b=[float(q['ymin']),float(q['ymax'])]
 L,H=sorted([a,b])
 gaps=[L[0]-float(after[k]['edge_L']),H[0]-L[1],float(after[k]['edge_R'])-H[1]]
 assert min(gaps)>.1 and (a[1]-a[0])<.95
 cross.append([k,p['span_Z'],q['span_Z'],round(a[1]-a[0],4),*[round(i,4) for i in gaps]])
write('Checks/Passing.csv','zone courier_m other_m occupied_with_bag_m left_gap_m middle_gap_m right_gap_m',cross)
print(cross)
meta=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1560 1010"><rect width="1560" height="1010" fill="#f5f3ea"/>']
def add(s):meta.append(s)
def box(x,y,w,h,fill,st='none',sw=1,r=0,ang=0):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{st}" stroke-width="{sw}" rx="{r}" transform="rotate({ang} {x+w/2} {y+h/2})"/>')
def label(x,y,t,size=19,fill='#17362f',wt=400,anchor='start'):
 add(f'<text x="{x}" y="{y}" fill="{fill}" font-family="Noto Sans CJK SC" font-size="{size}" font-weight="{wt}" text-anchor="{anchor}">{t}</text>')
def circle(x,y,r,fill,st='none',sw=1):
 add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>')
box(0,0,1560,163,'#183c35')
label(62,49,'KING OF DELIVERY     /     P16     +     B1                                             01     —     02',19,'#c9d9c2',600)
label(60,118,'铺位不扩建，两个人能不能错身？',43,'#faf8ed',700)
label(1492,59,'等身测量人模    1.62   /   1.75   /   1.87 m',21,'#f0dfbb',550,'end')
label(1492,116,'图中两店面向店内展开   ·   同比例   ·   粗线为墙体',18,'#ccdccd',400,'end')
s=69
for sh,(ox,oy,a,w,d,x0,y0) in units.items():
 X=x0+w/2*s;Y=y0+d*s
 def world(u,v):return X+u*s,Y-v*s
 def local(r):
  dx=float(r['x'])-ox;dy=float(r['y'])-oy
  return dx*cos(a)+dy*sin(a),-dx*sin(a)+dy*cos(a)
 def rect(u,v,width,depth,fill,st='none',sw=1,angle=0,r=0):
  x,y=world(u,v);box(x-width*s/2,y-depth*s/2,width*s,depth*s,fill,st,sw,r,-angle*180/pi)
 title='01   拾叶花房' if sh=='F' else '02   纸间书屋'
 label(x0,226,title,31,wt=700)
 label(x0+w*s,226,f'{w:.2f} × {d:.2f} m',22,wt=500,anchor='end')
 end=2.44 if sh=='F' else d;front=4.011 if sh=='F' else 3.861
 rect(0,d/2,w,d,'#fffef8','#163c35',5)
 rect(0,0,front,.14,'#fffef8')
 if sh=='B':
  rect(0,d,2.488,.15,'#fffef8')
  label(X,y0-18,'后门   2.49 m',18,wt=600,anchor='middle')
  rect(0,4.19,8.74,1.45,'#e6f1e7')
 if sh=='F':rect(-1.92,2.42,3.58,.95,'#e9e2d3')
 rect(0,end/2,2.2,end,'#cfe6da')
 for r in sorted(inst,key=lambda a:a['id'].startswith('Pail')):
  if r['store']!=sh or int(r['test_only']):continue
  k=r['id'];u,v=local(r)
  if k in ('Bay120','Desk172','Service_Enamel','Service_Wine') or k.startswith('Stand'):
   col='#ae7854' if k.startswith('Service') else '#bb996d' if k=='Desk172' else '#586f62' if k=='Bay120' else '#c4ae84'
   rect(u,v,float(reg[k]['width_m']),float(reg[k]['depth_m']),col,'#fffef8',1.3,float(r['rz'])-a,2)
  elif k.startswith('Pail'):circle(*world(u,v),11,'#2f7256')
 for n in (-1,1):
  rect(n*1.10,end/2,.012,end,'#30865b')
  rect(n*(w+front)/4,0,(w-front)/2,.081,'#274c41')
  rect(n*(front/2+.49),.124,1.015,.082,'#a68956')
 circle(*world(0,1.47 if sh=='F' else 4.1),.9*s,'none','#317d5b',1.9)
 label(*world(0,1.365 if sh=='F' else 4.),'Ø 1.80',17,'#215f46',600,'middle')
 for r in inst:
  if r['store']!=sh or not int(r['test_only']):continue
  u,v=local(r);ang=float(r['rz'])-a
  if r['id'].startswith('Fit'):
   rect(u,v,.535*float(r['sx']),.28,'#344456','#fffef8',1.3,ang,9)
   circle(*world(u,v),7.7,'#fffaf0','#344456',1.6)
   xx,yy=world(u+.3*sin(ang),v-.3*cos(ang))
   circle(xx,yy,3.2,'#344456')
  else:rect(u,v,.271,.162,'#ce632d','#a04a22',1,ang,2)
 label(X,Y+44,f'入口   {front:.2f} m',19,wt=600,anchor='middle')
 if sh=='F':
  label(x0,697,'同一段路径的连续净宽',23,wt=700)
  for j,(t,k) in enumerate([('公共内街','Concourse'),('花店柜前','Flowers_pass'),('书店贯通','Books_cross')]):
   py=746+j*55;label(x0,py,t,19)
   old=float(before[k]['clear_m']);new=float(after[k]['clear_m'])
   box(x0+116,py-17,old*61,6,'#c3ab8d');box(x0+116,py-6,new*61,7,'#32775c')
   label(x0+541,py,f'{old:.2f} → {new:.2f} m',18,wt=600,anchor='end')
  label(x0,930,'花店柜后 1.19 m   ·   单人操作',18,'#7a6045')
 else:
  label(*world(.02,6.74),'2.20 m',17,'#216749',600,'middle')
  label(*world(3.036,4.1),'横向 1.65 m',17,'#216749',600,'middle')
box(62,966,1436,1,'#ced2c3')
label(63,994,'浅绿为通行试摆带。旧值取自 P15，现值由 P16 完成面投影计算，保留两位小数。图示省略小件、灯具与门头。',16,'#58685e')
add('</svg>')
svg=''.join(meta)
(R/'Fit.svg').write_text(svg)
sys.path.insert(0,str(R.parent/'Park_15'))
from svgpng import picture
picture(svg,1560,1010,R/'Fit.png')
