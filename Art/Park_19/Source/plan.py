"""Same-scale route diagrams, using local XY coordinates, metres and instance origins."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
geom=json.loads((R/'Data/Parts.json').read_text())
track=json.loads((R/'Data/Walks.json').read_text())['P15 Walk Metro']['path']
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="922" viewBox="0 0 1560 922" font-family="Noto Sans CJK SC,Microsoft YaHei,PingFang SC,sans-serif">']
def rect(x,y,w,h,fill,line='none',r=0,extra=''):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{line}" {extra}/>')
def txt(x,y,label,size=17,color='#163b3c',align='start',bold=500):
 s.append(f'<text x="{x}" y="{y}" font-weight="{bold}" font-size="{size}" text-anchor="{align}" fill="{color}">{label}</text>')
def path(pts,c,w,d=''):
 a=' '.join(f'{x:.1f},{y:.1f}'for x,y in pts)
 s.append(f'<polyline points="{a}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{d or "none"}"/>')
def circle(x,y,r,c):s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
ink='#1c3537'; green='#047669';sec='#657775';edge='#9aaca8';floor='#fbfcf9';warm='#ecdfc7';fill='#d4dfdc';rust='#b85631'
rect(0,0,1560,922,'#f1f1ec')
txt(44,47,'云庭园    /    地下接驳与 A 座交付',29,ink,'start',700)
txt(1516,45,'KINGOFDELIVERY      •      P19',16,sec,'end',650)
path([(44,71),(1516,71)],edge,1)
M=15
for col,(code,title,sub,origin) in enumerate([
 ('B1','地铁站厅与商场','从西楼梯到达，穿过闸外两店之间的短廊。',(-19,10.25)),
 ('01','首层门厅与二层开洞','街道支线。电梯布置在通道内，两侧各三部。',(-14.25,-9.75)),
 ('12','开放办公与会议','进门交付，避开办公桌之间的工作通道。',(-6,-9.75))]):
 left=40+col*500;cx=left+240
 rect(left,90,480,706,'#fff','none',7)
 rect(left+20,110,55,34,ink,'none',3);txt(left+47,134,code,18,'#fff','middle',650)
 txt(left+89,135,title,22,ink,'start',650);txt(left+20,171,sub,15,sec)
 def p(x,y):return (cx+(x-origin[0])*M,200+(origin[1]-y)*M)
 def box(x,y,X,Y,f=fill,c=edge,r=0,extra=''):
  rect(*p(x,Y),(X-x)*M,(Y-y)*M,f,c,r,extra)
 def line(q,c=green,w=4,d=''):path([p(a[0],a[1])for a in q],c,w,d)
 def name(x,y,label,size=15,c=ink,align='middle'):
  u,v=p(x,y);txt(u,v+size*.35,label,size,c,align)
 def node(x,y,c=green):
  circle(*p(x,y),7,'white');circle(*p(x,y),5,c)
 def bank():
  box(-17.65,-21.8,-7.55,-13.4,floor)
  for id,x,y,z,*_ in geom['Atrium']['positions']:
   if id not in ('BankOpen','BankClosed') or z>.1:continue
   side=1 if x>-13 else -1
   a,b=sorted([x,x+side*2.45]);box(a,y-1.29,b,y+1.29,fill if id=='BankClosed' else '#b9ddce')
   line([(x,y-.68),(x,y+.68)],ink,2)
   if id=='BankClosed':
    line([(a+.29,y-.93),(b-.29,y+.93)],edge,1)
    line([(a+.29,y+.93),(b-.29,y-.93)],edge,1)
 if col==0:
  box(-31.7,-5.66,-6.3,8.86,floor)
  box(-24.25,6.78,-21.58,8.84,fill)
  for j in range(6):line([(-24+j*.36,6.82),(-24+j*.36,8.81)],edge,1)
  name(-24.88,7.77,'站台上行',14,sec,'end')
  for k,x,y,z,*_ in geom['Station']['positions']:
   if k.startswith('Fare_'):box(x-.146,y-.83,x+.146,y+.83,ink,ink,2)
  name(-12.17,5.3,'闸机',15)
  box(-29.25,-3.25,-22.32,1,warm);box(-15.19,-3.25,-8,1,warm)
  name(-25.785,-1.1,'便利店');name(-11.59,-1.1,'烘焙咖啡')
  for x in [-21.15,-16.29]:line([(x,1),(x,-3.28)],sec,2)
  for x in [-25.48,-16.29]:
   for a,b in [(-9.37,-5.67),(-13.23,-9.69)]:
    box(x,a,x+4.23,b,warm);name(x+2.12,(a+b)/2,'店铺',14)
  box(-25.48,-23.43,-21.16,-13.44,warm)
  name(-23.32,-18.44,'商铺',14)
  box(-21.16,-25.42,-16.29,-5.66,floor)
  box(-16.29,-25.42,-7.55,-21.8,floor)
  bank()
  line([[-18.72,-4.53],[-6.95,-4.53]],rust,3,'6 6')
  name(-7.1,-6.43,'东侧横廊',14,rust)
  q=[pt for pt in track if pt[2]==-6.12];line(q);node(*q[0][:2]);node(*q[-1][:2])
  name(-12.6,-15.14,'A 座',15);name(-12.6,-17.55,'梯厅',15)
  name(-18.3,-27,'B1 直达十二层',16,green)
 elif col==1:
  box(-23.39,-36,-5.09,-21.8,floor)
  bank();name(-12.6,-17.6,'4.8 m',15)
  for x in [-21.32,-6.49]:
   for y in [-33.34,-23.93]:circle(*p(x,y),6.15,sec)
  box(-22.8,-35.6,-5.55,-22.54,'none',rust,0,'stroke-width="2" stroke-dasharray="7 5"')
  box(-22.03,-30.125,-20.91,-26.745,ink)
  name(-19.31,-28.51,'登记',14)
  for k,x,y,z,*_ in geom['Atrium']['positions']:
   if k=='LobbyLane':box(x-.09,y-.608,x+.09,y+.608,ink,ink,1)
  line([[-12.6,-39.95],[-12.6,-20.4],[-16.27,-20.4]],green)
  node(-12.6,-39.95);node(-16.27,-20.4)
  name(-16.96,-30.39,'挑空',17);name(-16.96,-32.2,'10.44 m',16)
  name(-12.6,-41.65,'南侧街道入口',15)
  name(-14.18,-44.84,'二层开洞   17.25 × 13.06 m',16,rust)
 else:
  box(-18,-41.84,-9,-21.8,floor);box(-9,-41,6,-13,floor)
  bank();name(-12.6,-16.21,'12F',15)
  box(-17.97,-36.46,-15.1,-31.1,fill);name(-16.54,-33.71,'茶水',13)
  box(-9,-41,3.44,-33.7,'#f1eee3')
  box(-5.36,-38.19,.725,-36.51,warm)
  name(-2.8,-39.83,'1207 会议室',15)
  box(-6.26,-18.305,-2.8,-16.875,warm)
  name(-4.41,-15.38,'评图区',14)
  for key,x,y,z,*_ in geom['A12']['positions']:
   if key=='Bench_3x2':
    box(x-2.385,y-.79,x+2.385,y+.79,warm)
    line([(x-2.38,y),(x+2.38,y)],edge,1)
    for dx in (-1.59,0,1.59):
     for dy in (-1.27,1.27):circle(*p(x+dx,y+dy),4.2,sec)
  box(-8.88,-26.612,-8.17,-25.267,rust,rust)
  q=[pt for pt in track if pt[2]==46.8];line(q);node(*q[0][:2]);node(*q[-1][:2])
  name(-1.56,-26.93,'1206   交接台在门边',14,green)
  name(-1.45,-44.84,'5 组开放工位   /   共 30 席',16,sec)
path([(45,836),(103,836)],green,4);txt(117,842,'到梯厅与交付点的走线',16)
path([(391,836),(446,836)],rust,3,'6 5');txt(458,842,'二层洞口或横廊支线',16)
rect(746,826,28,20,warm);txt(791,842,'商业与办公家具',16)
path([(1290,840),(1440,840)],ink,3)
for j,n in enumerate(['0','5','10 m']):
 x=1290+75*j;path([(x,833),(x,845)],ink,2);txt(x,866,n,14,ink,'middle')
txt(45,890,'三图同尺度，北向上。依据走线和实例坐标绘制。相邻区块、商铺边界与家具作简化，未标出全部墙体和出入口。',15,sec)
s.append('</svg>')
(R/'Plan.svg').write_text(''.join(s))

