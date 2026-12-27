from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
ink='#173b3a';dark='#245652';ocean='#377673';bay='#5c8985';gold='#d9aa72';rust='#bd4d24';cream='#faf8f3';paper='#f0eee7';pave='#e8e5dc';reed='#b4cbae';stone='#cebcaa';road='#cbd2d1'
S=[]
def start(w=1720,h=1080):
 S.clear()
 S.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Noto Sans CJK SC,sans-serif"><rect width="100%" height="100%" fill="{cream}"/>')
def rect(x,y,w,h,c,r=0,s='none',sw=1):
 S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{s}" stroke-width="{sw}" rx="{r}"/>')
def line(points,c,w=1,dash='none'):
 S.append(f'<polyline points="{" ".join(str(x)+","+str(y) for x,y in points)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/>')
def dot(x,y,r,c,s='none',w=1):
 S.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{s}" stroke-width="{w}"/>')
def txt(x,y,t,size=22,c=ink,b=400,a='start'):
 S.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{escape(t)}</text>')
def end(n):
 (p/(n+'.svg')).write_text('\n'.join(S+['</svg>'])+'\n')
import json
cfg=json.loads((p/'Tenants.json').read_text())
def plan(opt):
 code=opt['id']
 a=code=='A'
 z=26;X=lambda x:100+x*z;Y=lambda y:202+y*z
 brand='#215d58';ink='#193b3c';edge='#60817b';service='#c4d0cd';unit='#e0ede0';alt='#d8e4d8';front='#f5c99e';glaze='#25839a';tr='#bb411d';path='#fffcf3'
 start(1680,1240)
 txt(60,55,'KING OF DELIVERY      /      P04      +      A 座标准层   /   B 方案',19,brand,700)
 txt(60,119,'方案 '+code+'　'+('保留原门位' if a else '多租户东廊与临窗工作室'),43,ink,700)
 txt(1620,114,'12F    /    +46.80 m      •      北向上',21,ink,500,'end')
 line([(60,147),(1620,147)],ink,2)
 def bl(x,y,w,d,fill,sw=2.2,c=edge):
  rect(X(x),Y(y),w*z,d*z,fill,0,c,sw)
 def ln(arr,c=ink,w=2,d='none'):line([(X(x),Y(y)) for x,y in arr],c,w,d)
 def t(x,y,n,size=20,c=ink,b=500):txt(X(x),Y(y)+.35*size,n,size,c,b,'middle')
 def panel(x,y,w,d,label,sub=None):
  bl(x,y,w,d,service)
  t(x+w*.5,y+d*.5-(.35 if sub else 0),label,18)
  if sub:t(x+w*.5,y+d*.5+.55,sub,15)
 def gap(x,y,rot=0,w=1):
  dx,dy=(0,w/2) if rot else (w/2,0)
  ln([(x-dx,y-dy),(x+dx,y+dy)],path,5)
 def door(x,y,way=0):
  gap(x,y,int(way in (1,3)))
  # 0 opens north, 1 east, 2 south, 3 west
  p,q=[((-.5,0),(0,-1)),((0,-.5),(1,0)),((.5,0),(0,1)),((0,.5),(-1,0))][way]
  u,v=x+p[0],y+p[1];ln([(u,v),(u+q[0],v+q[1])],ink,2.3)
  import math
  ln([(u+q[0]*math.cos(j*.15708)-2*p[0]*math.sin(j*.15708),v+q[1]*math.cos(j*.15708)-2*p[1]*math.sin(j*.15708)) for j in range(11)],edge,1)
 def desk(x,y):
  bl(x,y,3,1.4,'#f8faf4',1,'#88a199')
  ln([(x+1.5,y),(x+1.5,y+1.4)],'#88a199',.9)
  ln([(x,y+.7),(x+3,y+.7)],'#88a199',.9)
  for xx in [x+.75,x+2.25]:
   for yy in [y-.26,y+1.66]:dot(X(xx),Y(yy),5,'#8ca79b')
 def stair(x,y,name):
  bl(x,y,6,4,service)
  for j in range(14):ln([(x+.5+.20*j,y+.55),(x+.5+.20*j,y+3.45)],'#66837d',1.1)
  ln([(x+.43,y+2),(x+3.2,y+2)],ink,2.2)
  t(x+4.64,y+1.55,name,17);t(x+4.64,y+2.6,'预留',15)
 S.append('<defs><clipPath id="edge"><rect x="100" y="202" width="936" height="936" rx="66.3"/></clipPath></defs><g clip-path="url(#edge)">')
 bl(0,0,36,36,unit)
 # North offices, two independent demises, and lateral suites.
 bl(0,0,18,8,alt);bl(18,0,18,8,unit)
 for i,x in enumerate([0,18]):
  for u in [2.3,6.1,9.9,13.7]:desk(x+u,1.55)
  t(x+9,5.3,'可分租办公区    '+str(i+1).zfill(2),23)
 bl(0,8,7,8,unit);bl(29,8,7,8,alt)
 t(3.5,11,'租区 03');t(32.5,11,'租区 04')
 for u in [1.85,31]:desk(u,13)
 bl(7,8,22,8,path)
 stair(9,10,'楼梯 1')
 panel(21,10,6,4,'卫生间','管井预留')
 bl(15,10,6,4,service)
 for cx in [16.54,19.46]:
  bl(cx-1.24,10.65,2.48,3.35,'#91aba6',2,ink)
  ln([(cx-1.24,10.65),(cx+1.24,14)],edge,1.3)
  ln([(cx+1.24,10.65),(cx-1.24,14)],edge,1.3)
  ln([(cx-.62,14),(cx+.62,14)],path,5)
 t(18,9.1,'北走廊  2 m',17)
 for x in [11,25]:door(x,8,0)
 door(7,11.8,3);door(29,11.8,1);door(13.5,10,2);door(24,10,2)
 bl(0,16,15,9.4,unit)
 t(5.2,20.45,'西侧工区',22)
 for x in [1.8,6.1]:
  desk(x,17.7);desk(x,22.55)
 bl(21,16,15,9.45,alt)
 # Hall open north to cross passage. Lower fixtures respect the P02 portals.
 bl(15,16,6,6,path)
 gap(18,16,0,5.9)
 bl(17,22,2,8.1,path)
 gap(18,22,0,1.8)
 t(19.48,17.8,'候梯厅',17)
 t(19.48,18.65,'6 × 8',15)
 t(18,12.29,'双梯',17,ink,700)
 bl(10.9,18.88,4,3,alt);t(12.9,20.3,'1205',19)
 gap(14.9,21,1);door(15,21,3)
 door(9.9,16,2)
 bl(0,25.4,17,10.6,alt)
 t(5.8,28.1,'西南工区',22)
 for y in [30.3,33.5]:
  for x in [1.8,6]:desk(x,y)
 bl(13.9,25.6,3,4,service)
 t(15.38,26.55,'茶水',16)
 bl(19.1,25.45,6,4,unit)
 t(22.36,27,'1207',21);t(22.36,28.13,'会议室',17)
 gap(16.9,27.6,1);gap(19.1,26.6,1);door(17,27.6,3);door(19,26.6,1)
 bl(19,29.45,17,6.55,unit)
 t(27.3,33.3,'南侧共享工区',20)
 stair(11,30.1,'楼梯 2')
 bl(17,30.1,2,5.9,path);gap(18,30.1,0,1.96)
 door(17,31.95,3);door(19,32.28,1);door(17,35.12,3)
 gap(12,25.4,0,1.4)
 for x in [20.5,31.4]:desk(x,32.5)
 bl(25.1,25.45,10.9,4,alt)
 gap(30.5,29.45,0,7);gap(30.5,25.45,0,7)
 if a:
  bl(21.1,17.94,6,4,front,3,tr);t(24.1,19.51,'1206',23,tr,700);t(24.1,20.65,'设计工作室',18)
  gap(21.1,21,1);door(21,21,1)
  ln([(21.9,21.94),(26.5,21.94)],glaze,6)
  ln([(21.9,21.94),(26.5,21.94)],cream,1.4)
  t(24.1,23.2,'室内玻璃',16,glaze,700)
  t(31.4,21.4,'东侧开放工区',20)
  desk(30,17.9);desk(30,23.05)
  # Independent access from the cross lobby to the workplace outside the studio.
  gap(21,17,1,1.5)
  door(27.1,19.47,1)
 else:
  bl(19,22,17,2,path);gap(19,23,1,1.85)
  bl(32,16,4,6,front,3,tr)
  t(34,18.45,'1206',21,tr,700);t(34,19.5,'工作室',16)
  ln([(35.87,16.5),(35.87,21.65)],glaze,8)
  ln([(35.87,16.5),(35.87,21.65)],cream,1.4)
  door(35.06,22,0)
  edges=[30+i/100 for i in cfg['bayEdges']]
  for i,(u,v,kind) in enumerate(zip(edges,edges[1:],cfg['layouts']['default'])):
   mid=(u+v)/2
   bl(u,16,v-u,6,['#cde3dc','#ebd5bb','#c7dae3'][i],2)
   t(mid,18.21,'12'+cfg['ids'][i],19,ink,700)
   t(mid,19.35,['办公','洽谈','展示'][i],16)
   if i==0:
    for n in (.65,1.2):ln([(u+.51,16+n),(v-.54,16+n)],edge,3)
   if i==1:bl(mid-.91,16.38,1.82,.71,cream,1.6)
   if i==2:
    for n in range(4):bl(u+.55+n*.7,16.39,.59,.79,cream,1.2)
   gap(u+1,22,0,.94)
   ln([(u+.56,22),(u+1.44,22)],glaze,2)
   ln([(u+2.3,21.96),(v-.13,21.96)],glaze,2)

  t(26,24.79,'东向支廊   2 m',16,ink)

 for i in range(3,34,2):
  for v in [0,36]:
   ln([(i,v),(i,v+(.27 if v==0 else -.27))],edge,1.6)
   ln([(v,i),(v+(.27 if v==0 else -.27),i)],edge,1.6)
 S.append('</g>')
 rect(X(0),Y(0),36*z,36*z,'none',2.55*z,ink,4)
 for x in [0,36]:ln([(x,-1.28),(x,-.46)],ink,1.6)
 ln([(0,-.89),(36,-.89)],edge,1.3)
 rect(X(18)-63,Y(-.89)-13,126,24,cream)
 t(18,-.9,'36.00 m',18,ink,600)
 for y in [0,36]:ln([(-1.6,y),(-.8,y)],ink,1.6)
 ln([(-1.2,0),(-1.2,36)],edge,1.3)
 S.append('<g transform="translate(69,670) rotate(-90)"><rect x="-52" y="-14" width="104" height="28" fill="'+cream+'"/><text font-size="18" text-anchor="middle" fill="'+ink+'" y="6">36.00 m</text></g>')
 rt=[((x+3000)/100,(-600-y)/100) for x,y in opt['path']]
 ln(rt,cream,10);ln(rt,tr,5)
 for x,y in rt[1:-1]:dot(X(x),Y(y),5,tr)
 for x,y in (rt[0],rt[-1]):dot(X(x),Y(y),8,tr,cream,2.4)
 txt(1100,231,'出梯到 1206 门口',24,brand,700)
 txt(1099,310,'9.00 m' if a else '26.06 m',64,tr,700)
 txt(1101,361,'向南 6 m，再向东 3 m' if a else '向南 8 m，向东 17.06 m，向北 1 m',23)
 line([(1100,407),(1616,407)],'#acbbb6')
 headings=[('1208、1209、1210','沿廊依次为办公、洽谈和材料展示。','三间进深均为 6 m，房号与门位固定。'),('同一套门位，两种组合','调换家具、材质与玻璃遮挡后，','重复检查走带和房间辨识度。'),('1206 设计工作室','4 × 6 m，东向外窗。','出梯向南 8 m 后左转，1207 仍直行。')]
 for i,(title,l1,l2) in enumerate(headings):
  y=470+i*145
  txt(1100,y,title,24,ink,700);txt(1100,y+43,l1,21);txt(1100,y+80,l2,21)
 line([(1100,890),(1616,890)],'#acbbb6')
 for i,(co,n) in enumerate([(unit,'可换租区'),(service,'设备与交通预留'),(front,'目标工作室'),(path,'公共通道')]):
  x=1100+(i%2)*240;y=944+int(i/2)*56;rect(x,y-19,27,23,co,4,edge);txt(x+39,y,n,20)
 txt(1100,1076,'红线表示配送路线，蓝线表示玻璃。',20)
 txt(1100,1119,'示意图仅比较布局，未做施工及消防校核。',20)
 txt(100,1196,'当前模型验证候梯厅、东廊与 1206、1208–1210   /   其余区域为规划预留',18)
 line([(1380,1189),(1588,1189)],ink,3)
 for k in range(3):line([(1380+k*104,1183),(1380+k*104,1195)],ink,2)
 txt(1600,1196,'8 m',16)
 end('FloorB')
plan({'id':'B','path':cfg['route036']})
