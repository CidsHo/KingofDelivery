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
from blocks import *
start(1860,1260)
ink='#173d3e';blue='#5e7d9b';silver='#b0b5b3';grass='#cfddc1';brand='#1b5654';ochre='#dfaf72';clay='#ad5a42';lilac='#8898ae'
txt(48,53,'KING OF DELIVERY     /     P03      +      城市环境',20,brand,700)
txt(48,115,'从社区店铺到办公园区',46,ink,700)
txt(1810,111,'01   /   街区与公共通路      •      北向上',22,ink,500,'end')
line([(48,144),(1810,144)],ink,2)
z=3.88
X=lambda x:715+z*x
Y=lambda y:704-z*y
def block(t,c,r=0,stroke='none',sw=1,delta=0):
 x,y,u,v=t;rect(X(x)+delta,Y(v)+delta,(u-x)*z,(v-y)*z,c,r,stroke,sw)
def l(points,c,w=2,d='none'):line([(X(x),Y(y)) for x,y in points],c,w,d)
def note(x,y,t,c=ink,size=19,b=500):txt(X(x),Y(y)+.34*size,t,size,c,b,'middle')
def tag(x,y,t,w,fg=ink,bg=cream,size=18):
 rect(X(x)-w/2,Y(y)-16,w,32,bg,6);note(x,y,t,fg,size,600)
block((-172,-122,166,136),'#c2cdcd')
for x,u in [(-172,-99),(-85,69),(83,166)]:
 for y,v in [(-122,-74),(-60,54),(68,136)]:block((x,y,u,v),'#eae8dc',10)
for x in [-92,76]:
 l([(x,-122),(x,136)],cream,1.4,'14 12')
 for y in [-44,5,41]:
  for i in range(-6,7):l([(x+i,y-2.6),(x+i,y+2.6)],cream,1.8)
for y in [-67,61]:
 l([(-172,y),(166,y)],cream,1.4,'14 12')
 for x in [-70,0,54]:
  for i in range(-6,7):l([(x-3,y+i),(x+3,y+i)],cream,1.8)
for r in walks:block(r,'#fffdf3')
for r in lawns:block(r,grass,7)
for x,y,r in trees():dot(X(x),Y(y),z*r*.82,'#94b497','#e4ead9',1)
for row in lots:
 key,t,x,y,w,d,n=row
 co={'old':clay,'park':brand,'shop':ochre,'housing':'#7aa099','office':blue}[t]
 if key=='A':co=ochre
 r=bb(row);rad=11 if t=='park' else 3
 block(r,'#d2cec1',rad,delta=3)
 block(r,co,rad,cream,1.6)
 if t=='housing':
  for i in range(1,6):
   u=x-w/2+i*w/6
   l([(u-2,y-d/2),(u+2,y-d/2)],brand,4)
 if t=='shop':
  for i in range(1,max(1,int(w/5))):
   u=x-w/2+i*5
   l([(u,y-d/2),(u,y-d/2+2)],cream,1.4)
 if key=='A':
  for r,c in [((-34,-48,10,-2),'#efc894'),((-32,-44,8,-2),'#f5d7a1'),((-30,-42,6,-6),ink)]:block(r,c,10,cream,1.4)
  note(-12,-18,'A  /  18F',cream,23,700)
  note(-12,-28,'1–5F 商业',cream,18)
 elif t=='park':note(x,y,key+'  /  '+str(n)+'F',cream,23,700)
 elif t in ('office','housing'):note(x,y,key+'   '+str(n)+'F',cream,18,700)
 elif t=='shop' and w>=20:note(x,y,str(n)+'F',ink,16)
# P02 retained mission route. Only show the on-street movement.
l([(-21,-80),(-21,-79.15),(0,-79.15),(0,-52)],cream,10)
l([(-21,-80),(-21,-79.15),(0,-79.15),(0,-52)],'#ba3d24',5)
for x,y in [(-21,-80),(0,-52)]:dot(X(x),Y(y),7,'#b23924',cream,2)
l([(-140,5),(145,5)],'#36766b',3,'8 7')
for x in [-99,-85,69,83]:dot(X(x),Y(5),4.3,'#36766b')
tag(-2,5,'东西步行街',120)
tag(127,5,'商业街',88)
tag(-27,-107,'S03 取餐  ·  老街 40 m',219,cream,clay)
l([(-21,-102),(-21,-87)],clay,2)
tag(-59,-67,'南街',60,ink,'#c2cdcd',17)
tag(-65,-26,'街角花园',88)
tag(21,114,'住宅内院',100)
tag(-137,-6,'社区花园',99)
tag(120,61,'北侧道路',110,ink,'#c2cdcd',17)
tag(14,-57,'南门',62)
tag(127,-68,'沿街办公',103,ink,'#c2cdcd',17)
tag(38,-109,'社区支路',105)
txt(87,229,'N',21,ink,700,'middle')
line([(87,278),(87,239)],ink,3);line([(79,251),(87,239),(95,251)],ink,3)
line([(1390,180),(1390,1177)],'#b9bcb7')
txt(1424,221,'沿途看见的变化',28,ink,700)
for i,(co,title,t1,t2) in enumerate([(clay,'南侧  /  旧街保留段','S03 保留在原位，与相邻的','四栋旧铺一起接入新街。'),(ochre,'东西向  /  商业街','低层店铺沿通路分段布置，','经过路口可到外侧办公区。'),('#7aa099','北侧与西侧  /  住宅','住宅错开，空地留给院落。','西侧较低，北侧最高 16 层。'),(blue,'东侧  /  办公街坊','8、9、12 层的方形办公楼，','用竖向窗格区别园区三塔。'),(brand,'园区  /  保留 P02','三座塔楼不移位。五层商业','仍由 48 × 50 m 收至 40 × 42 m。')]):
 y=296+i*158
 rect(1424,y-20,21,21,co,4)
 txt(1459,y,title,22,ink,700)
 txt(1424,y+42,t1,20);txt(1424,y+74,t2,20)
line([(1424,1055),(1810,1055)],'#b9bcb7')
line([(1428,1104),(1496,1104)],'#b23924',5);txt(1517,1111,'036 过街路线',20)
line([(1428,1153),(1496,1153)],'#36766b',3,'8 7');txt(1517,1160,'穿行路线  ·  过街处设斑马线',18)
txt(48,1226,'H  住宅楼      W  外围办公楼      F  楼层数        /        图示为建筑控制线和公共空间，铺位划分待定。',19)
line([(1106,1220),(1106+50*z,1220)],ink,3)
for i in [0,25,50]:line([(1106+i*z,1213),(1106+i*z,1226)],ink,2)
txt(1314,1226,'50 m',18)
end('Plan')
