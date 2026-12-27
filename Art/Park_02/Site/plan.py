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
start()
txt(48,46,'KING OF DELIVERY     /     园区  02      +      外轮廓试排',19,ocean,700)
txt(48,110,'五层商业收进 A 座，街巷穿过园区',43,ink,700)
txt(1667,104,'总图与南立面   ·   单位 m    /    01',21,ink,500,'end')
line([(48,140),(1670,140)],ink,2)
X=lambda x:579+5*x
Y=lambda y:528-5*y
def land(x,y,u,v,c,r=0,s=cream,sw=1):
 rect(X(x),Y(v),5*(u-x),5*(v-y),c,r,s,sw)
def label(x,y,t,size=20,c=ink,b=500):txt(X(x),Y(y)+size*.35,t,size,c,b,'middle')
def chain(points,c,w,d='none'):line([(X(x),Y(y)) for x,y in points],c,w,d)
land(-106,-98,90,70,road)
land(-85,-60,69,54,paper)
land(-85,-98,69,-74,paper)
for x in [-92,76]:chain([(x,-98),(x,69)],cream,1.7,'12 14')
for y in [-67,61]:chain([(-106,y),(90,y)],cream,1.7,'12 14')
for i in [-70,0,54]:
 for y in [-67,61]:
  for j in range(-6,7):land(i-3,y+j-.2,i+3,y+j+.2,cream,0,'none')
for x in [-92,76]:
 for y in [5,-44,41]:
  for j in range(-6,7):land(x+j-.2,y-2.5,x+j+.2,y+2.5,cream,0,'none')
for x,y,u,v in [(-85,1,69,9),(-43,-60,-38,54),(14,-60,21,54),(-14,9,-8,54),(21,-25,69,-19)]:land(x,y,u,v,pave,0,'none')
for x,y,u,v in [(-77,-40,-54,-9),(-35,14,-20,44),(-5,19,5,45),(24,-46,38,-29),(48,-12,61,-4)]:land(x,y,u,v,reed,4)
for x,y,w,d in [(-65,-49,31,9),(-49,-30,8,22),(-64,-4,22,7),(51,-45,21,14),(36,-10,25,10),(-20,32,7,21),(57,30,10,30)]:
 land(x-w/2,y-d/2,x+w/2,y+d/2,stone,2)
for i,(x,w,d) in enumerate([(-76,12,12),(-62,15,14),(-44,8,14),(-35,10,15),(-26,8,10),(-20,4,6),(-13,10,10),(-4,8,14),(13,16,13),(26,10,14),(43,14,16),(57,14,15)]):
 land(x-w/2,-80-d,x+w/2,-80,rust if i==5 else stone)
for x in range(-80,68,7):
 for y in [-56,-77,50]:
  if (abs(x)>7 and abs(x+21)>4) or y==50:dot(X(x),Y(y),6,'#8fb19a')
for x,y in [(18,-48),(-40,-48),(-40,-12),(18,-12)]:
 for i in range(4):dot(X(x),Y(y+i*6),6,'#8fb19a')
land(-77,15,-45,43,bay,14);land(13,15,45,45,bay,14)
for x,y,t,u in [(-61,29,'C   /   15F','32 × 28'),(29,30,'B   /   22F','32 × 30')]:
 label(x,y+3,t,25,cream,700);label(x,y-4,u,19,cream)
for x,y,u,v,c in [(-36,-52,12,-2,gold),(-34,-48,10,-2,'#e9c590'),(-32,-44,8,-2,'#f5deb6'),(-30,-42,6,-6,dark)]:land(x,y,u,v,c,14)
label(-12,-13,'A   /   18F',26,cream,700)
label(-22,-28,'36 m',17,cream)
label(-65,-25,'街角花园',20)
label(-65,-49,'沿街小店',19)
label(51,-45,'街铺',19)
label(-19,5,'←   东西步行街   →',20,ink,700)
label(-48,-67,'南街    /    14 m 车道',20)
label(38,-67,'斑马线',18)
label(-69,-87,'旧街',19)
label(41,-87,'社区商铺',19)
path=[(-21,-80),(-21,-79.15),(0,-79.15),(0,-40),(-12,-40),(-12,-21)]
chain(path,cream,10);chain(path,rust,5)
for x,y in [(-21,-80),(0,-52),(-12,-21)]:dot(X(x),Y(y),8,rust,cream,3)
for x,y,t in [(-18,-95,'S03 取餐'),(-7,-56,'南门'),(-3,-21,'电梯')]:
 if t=='电梯':label(x,y,t,19,cream,700)
 else:label(x,y,t,18,rust,700)
txt(78,232,'N',23,ink,700,'middle');line([(78,275),(78,242)],ink,3);line([(71,253),(78,242),(85,253)],ink,3)
lin=1057
line([(lin,178),(lin,1018)],'#b8c0b9',1.5)
txt(1090,216,'A 座  /  南立面控制线',28,ink,700)
txt(1090,255,'五层商业宽 48 → 44 → 40，办公宽 36。',21)
ground=724;scale=5.7;mid=1290
for j in range(18):
 z=[0,6,10.8,15.6,20.4][j] if j<5 else 25.2+3.6*(j-5)
 h=6 if j==0 else (4.8 if j<5 else 3.6)
 w=[48,48,44,44,40][j] if j<5 else 36
 x=mid-w/2*scale;y=ground-(z+h)*scale
 rect(x,y,w*scale,h*scale-1.6,(gold if j<5 else (ocean if j!=11 else ink)),2)
 for i in range(1,int(w/2)):line([(x+2*i*scale,y+1),(x+2*i*scale,y+h*scale-2)],cream,.5)
for z,title in [(72,'屋面   72.0'),(46.8,'12F   +46.8'),(25.2,'6F   +25.2'),(0,'1F   ±0.0')]:
 y=ground-z*scale
 line([(1430,y),(1480,y)],ink,1.3);txt(1495,y+7,title,21,ink,600)
line([(1105,ground),(1443,ground)],ink,2)
txt(1090,782,'10,528 m²',42,ink,700)
txt(1090,818,'五层矩形外包合计，较原案减少约 89%。',21)
txt(1090,854,'包含办公大堂、交通和后勤预留。',20)
txt(1090,889,'未扣圆角、中空及设备井，不能按可租面积计。',20)
line([(1090,918),(1667,918)],'#b8c0b9')
txt(1090,964,'首层只试做 4 间有进深的铺位',25,rust,700)
txt(1090,1003,'另外两栋独立落地，商业上层暂留外壳。',21)
txt(52,1057,'红线为首层步行路线     /     棕色为沿街小楼     /     绿色为绿地',18)
line([(849,1049),(949,1049)],ink,3)
for x in [849,899,949]:line([(x,1043),(x,1054)],ink,2)
txt(963,1057,'20 m',17)
end('Plan')
