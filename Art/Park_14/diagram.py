"""Draw the three plan levels on the same grid. Shape and walking coordinates come from the production files."""
import csv,json,math
from pathlib import Path
from dimensions import flights,opening,L,P
R=Path(__file__).parent
routes=json.loads((R/'Walks.json').read_text())
beds=list(csv.DictReader((R/'Beds.csv').open()))
trees=list(csv.DictReader((R/'Canopy.csv').open()))
lots=list(csv.DictReader((R.parent/'Park_04/Site/Lots.csv').open(encoding='utf-8-sig')))
hue=['#066d5e','#176585','#995138','#af4d3a','#4b7233','#527639']
F=10
def X(x):return round((x+82)*F,2)
def Y(y):return round((-y)*F,2)
def station_map(layer,route=None):
 out=[]
 def add(v):out.append(v)
 def rect(x,y,u,v,color,border='none',r=0,other=''):
  add(f'<rect x="{X(x)}" y="{Y(v)}" width="{(u-x)*F:.2f}" height="{(v-y)*F:.2f}" rx="{r*F:.2f}" fill="{color}" stroke="{border}" {other}/>')
 def line(a,b,c,d,col,w=2,extras=''):
  add(f'<path d="M{X(a)} {Y(b)} L{X(c)} {Y(d)}" fill="none" stroke="{col}" stroke-width="{w}" {extras}/>')
 def dot(x,y,r,col,border='none',width=1):
  add(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{r*F:.3f}" fill="{col}" stroke="{border}" stroke-width="{width}"/>')
 def label(x,y,name,size=19,ink='#213a3c',anchor='middle',weight=600):
  add(f'<text x="{X(x)}" y="{Y(y)}" text-anchor="{anchor}" fill="{ink}" font-weight="{weight}" font-size="{size}">{name}</text>')
 def stairs(i):
  key,x,y,k,z=flights[i]
  a,u,d,v=opening(flights[i])
  rect(a,u,d,v,'#23665f' if i<3 else '#386a78','white',.35)
  for t in range(1,14):line(x+k*t,u+.12,x+k*t,v-.1,'#7dafaa',.7)
  line(x+k*1.7,y,x+k*11.6,y,'#fff',2.4)
  for j in [-1,1]:line(x+k*11.6,y,x+9.1*k,y+.98*j,'#fff',2.4)
  if i<3 and layer==0:
   dot(x-k*1.61,y,1.86,'#efb84c','#fff',2)
   label(x-k*1.61,y-.804,key,23)
 if layer==0:
  rect(-82,-58,66.5,49,'#efebe1')
  for lot in lots:
   x,y,u,v=[float(lot[k])/100 for k in ['Xmin_cm','Ymin_cm','Xmax_cm','Ymax_cm']]
   if x>=66 or u< -82 or y>48 or v< -57:continue
   key=lot['ID'];park=key in 'ABC'
   rect(x+.56,y-.62,u+.56,v-.62,'#d6d4c9','none',1.43)
   rect(x,y,u,v,'#c2d1d1' if park else '#dedad2','#838f8b',1.46)
   if park:rect(x+1.17,y+1.17,u-1.17,v-1.17,'none','#f5f5ed',1.17)
   label((x+u)/2,(y+v)/2-.6,key+' 座' if park else key,32 if park else 17,'#26464f' if park else '#837e73')
   if key=='A':label(-12,-31.2,'1–5F  商场',20,'#47646c')
  for x in [-61,-12,29]:line(x,-.35,x,14.72,'white',29)
  line(-76,7.526,51,7.526,'white',24.3)
  line(-34.101,16,-34.101,44.1,'#b58050',34)
  for j in range(12):line(-36.2,19+1.82*j,-32,19+1.82*j,'#eac8a0',4)
  for bed in beds:
   x,y,w,d,r=[float(bed[k]) for k in ['X','Y','Width','Depth','Radius']]
   rect(x-w/2,y-d/2,x+w/2,y+d/2,{'lawn':'#b0cf87','border':'#afc7a1','water':'#81b9bc'}[bed['Kind']],'#8fa584',r)
  for i in range(3):
   r=10.4+i*.916;p=' '.join(f'{X(-2.1+math.sin(j*.0472)*r)},{Y(26.28+math.cos(j*.0472)*r)}' for j in range(-16,17))
   add(f'<polyline points="{p}" stroke="#a68655" fill="none" stroke-width="6"/>')
  line(19.5,-40.219,36.6,-40.219,'#bf9164',22)
  for t in trees:
   x,y,r=[float(t[k]) for k in ['X','Y','Scale']]
   dot(x,y,r*1.533,'#549166','#468563',.8);dot(x-.23,y+.26,r*.983,'#78a765')
  for j in range(3):stairs(j)
  for x,y,t in [(-61,17,'南门'),(29,17,'南门'),(-12,-5.5,'商场北门'),(-2.1,27,'中央草坪'),(28,-53.2,'雨水花园')]:label(x,y,t,19)
  rect(-39.21,44.74,-28.79,47.32,'#f9f8ed','none',.52)
  label(-34,45.25,'林下长廊',18)
  label(-77,-55,'N ↑',22);line(-69,-54.5,-59,-54.5,'#3b5454',3);label(-57,-55.27,'10 m',17,anchor='start')
  label(-2.1,24.4,'491 m²',16)
  label(-12,-21,'办公塔楼',19,'#536e75')
 elif layer==1:
  rect(-58,-.3,27,15.15,'#e9dfcd','#ab9e88',.43)
  rect(-38.3,5.34,3.26,15.01,'#c7dddf','#759796')
  for j in range(5):stairs(j)
  for x,y in [(-39.8,7.93),(-39.8,12.74),(-26.5,12.75),(-9,12.75),(6.2,7.93),(6.2,12.75),(-27.39,4.98),(-11.4,4.98)]:dot(x,y,.43,'#697d78')
  for q in [-22.17,-21.04,-19.91,-19.38,-18.06,-16.96,-15.86,-14.77]:rect(q-.13,4.59,q+.13,6.09,'#23484e')
  for j in range(4):rect(-33.45+1.24*j,-.04,-32.36+1.24*j,.96,'#786f5c')
  for x in [-36.71,7.81]:rect(x-1.3,3.356,x+1.3,5.24,'#a18a6d')
  for x,t in [(-50,'C 口'),(-1.9,'A 口'),(18.9,'B 口')]:label(x,16.7,t,21)
  for x,t in [(-31.12,'售票'),(-18.48,'闸机'),(-5.81,'非付费区'),(8.3,'服务台')]:label(x,-3.16,t,18)
  label(-17.4,12.1,'付费区',18)
 if layer==2:
  rect(-77.96,2.73,45.96,12.28,'#d7e4e4','#628b8b')
  for q in [.99,14.01]:
   rect(-79,q-1.8,47,q+1.8,'#b8c4c5')
   for j in [-.72,.72]:line(-79,q+j,47,q+j,'#8d9fa5',2)
  for j in range(6):
   x=-66+20*j;rect(x-9.86,12.53,x+9.86,15.49,'#347976','white',.68)
   for d in [-7.5,-2.5,2.5,7.5]:line(x+d-.8,12.7,x+d+.8,12.7,'white',3)
  for n in [3,4]:stairs(n)
  for x in [-70,-62,-54,-46,-39,-18,4,12,20,28,36]:dot(x,7.46,.42,'#6e8582')
  for y in [2.864,12.136]:
   line(-77.95,y,45.95,y,'#224e5c',2)
   for j in range(24):line(-74.34+5*j,y,-72.66+5*j,y,'#f5b344',4)
  label(-66,17.05,'六节编组',18)
  label(-30.1,-3.16,'西梯',18);label(-6.4,-3.16,'东梯',18);label(30,6.78,'岛式站台',19)
 if route:
  pp=routes[route];color='#c84e2f'
  for c,width in [('white',8),(color,4)]:
   for i,(a,b) in enumerate(zip(pp,pp[1:])):
    j=min(2,int((-a[2]-b[2])/12.24+.5))
    if j==layer:line(*a[:2],*b[:2],c,width,'stroke-linecap="round"')
  for i,p in enumerate([pp[0],pp[-1]]):
   if abs(layer*L-p[2])<.02:dot(*p[:2],.69,color,'white',3)
 return ''.join(out)
def create():
 parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1900" width="1600" height="1900" font-family="Noto Sans CJK SC,Microsoft YaHei,sans-serif"><rect width="1600" height="1900" fill="#faf8f2"/>']
 def line(x,y,message,size,col='#203e3e',weight=600):
  parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{col}">{message}</text>')
 line(58,66,'KING OF DELIVERY     /     P14      /      01    —    SITE   &   TRANSIT',23,'#2e786b')
 line(56,141,'楼间花园与地铁站',56)
 line(1110,137,'A 座北门 → 站台   ·   红线',26,'#ae4628')
 for j,y,h,title,comment in [(0,198,1068,'地面    ±0.00 m','三座楼共用一条林荫步道'),(1,1330,226,'B1    −6.12 m','沿南侧穿行可绕开闸机'),(2,1623,226,'B2    −12.24 m','两组楼梯下到同一座岛式站台')]:
  line(57,y,title,26);line(426,y,comment,23,'#506969',400)
  parts.append(f'<g transform="translate(58 {y+(510 if j==0 else 202)})">'+station_map(j,'A')+'</g>')
 line(58,1890,'根据模型平面坐标绘制     /     仅示意部分地块、设备与绿化     /     门牌与线路名可替换',17,'#56706d',400)
 parts.append('</svg>')
 (R/'Plan.svg').write_text(''.join(parts)+'\n')
if __name__=='__main__':create()
