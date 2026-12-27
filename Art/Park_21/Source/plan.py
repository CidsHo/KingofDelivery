"""Schematic, dimensioned circulation overlay at 13 pixels per metre from the walk file."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
W=json.loads((R/'Data/Walks.json').read_text())
m=12.5
def point(x,y):return (str(round(78+(x+45)*m,2)),str(round(156+(-y-10)*m,2)))
def seq(p):return ' '.join(','.join(point(*q[:2]))for q in p)
def text(x,y,t,size=16,color='#283932',a='middle',w=500):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{a}" font-weight="{w}">{t}</text>'
def label(x,y,t,size=16,c='#283932'):
 return text(*point(x,y),t,size,c)
def path(p,stroke,width,fill='none',extra=''):
 return f'<polyline points="{seq(p)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" {extra}/>'
def rect(x,y,X,Y,c,b='none',w=1):
 return path([(x,y),(X,y),(X,Y),(x,Y),(x,y)],b,w,c)
def circle(x,y,r,c,s='none',sw=1):
 x,y=point(x,y);return f'<circle cx="{x}" cy="{y}" r="{r*m}" fill="{c}" stroke="{s}" stroke-width="{sw}"/>'
ink='#21342f';paper='#faf9f3';gold='#be581c';teal='#128682';gray='#677771'
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1580 1170" width="1580" height="1170" font-family="Noto Sans CJK SC,Microsoft Yahei,sans-serif">',f'<rect width="1580" height="1170" fill="{paper}"/>']
add=a.append
add(text(70,61,'云庭园    /    从街边到 1206',33,ink,'start',700))
add(text(73,101,'01   首层与街道      1F    +0.00 m        北 ↑',17,gray,'start'))
add(text(1500,57,'KING OF DELIVERY      /      21',18,ink,'end',600))
add(rect(-45,-55,12,-86,'#e9ede7'));add(rect(-45,-56,12,-75,'#d7dad6'))
for x in range(-44,12,5):
 for y in (-61,-69):add(path([(x,y),(x+2.3,y)],paper,2))
for i in range(18):add(rect(-2.4,-56.3-i*1.064,2.4,-56.76-i*1.064,paper))
for x in range(-35,11,8):
 if abs(x)<4:continue
 add(rect(x-1.32,-76,x+1.32,-77.38,'#b8ceac'))
 add(circle(x,-76.68,.84,'#98af8b'))
for x in [-44,-36,-28,-20,-12,-4,4]:
 add(rect(x,-80,x+7.88,-86,'#dce2d9','#bbccc0'))
add(rect(-24,-83.7,-17,-86,'#efd1aa',gold,2))
add(label(-20.5,-85.28,'S03',14))
add(label(-12,-84.96,'取餐台',17,gold))
add(label(-23,-65.7,'南   侧   街   道',20,gray))
add(label(5,-75.4,'过街',15))
add(rect(-45,-10,12,-60,'#ebece4'));add(rect(-45,-56,12,-60,'#d5d7d2'))
add(rect(-36,-10,12,-52,'#d7e1dc','#bac8c2'));add(rect(-36,-36,-16,-52,'#f1ebe0'));add(rect(-36,-25.25,-30,-36,'#f1ebe0'))
add(rect(-44.18,-31,-36.62,-59.92,'#cbcfc9','#b1b7b3'));add(label(-40.4,-41,'车库',17));add(label(-40.4,-43,'坡道',17));add(label(-40.4,-54,'↑',30))
add(rect(-16,-44,-8,-52,'#b8cfc4','#809f96'));add(label(-12,-48.3,'C02',16))

add(rect(-8,-44,-4,-52,'#d3b39a','#957b66'));add(label(-6,-48.42,'C03',15))
add(rect(4,-44,11.83,-52,'#a1c4b8','#719987'));add(label(7.9,-48.42,'C04',15))
add(rect(-5,-28,3,-36,'#c9dbcf','#9eb1a4'));add(label(-1,-32.27,'C01',16))
add(rect(-4,-44,4,-52,'#def0e9'))
add(path([(-15.85,-52.2),(-10,-53.1),(-5,-53.9),(0,-54),(5,-53.9),(11.75,-52.2)],teal,3))
add(rect(1.67,-36.,5.43,-41.52,'#94bfb3',ink))
for y in range(7):
 add(path([(1.75,-36.1-y*.539),(5.4,-36.1-y*.539)],paper,2))
add(label(-1.65,-40.2,'南梯 →',15,teal))
add(path(W['P21 Retail Walk']['path'],teal,3,extra='stroke-dasharray="8 4"'))
add(label(8.6,-55.5,'商场南门',17,teal));add(label(6.7,-26.87,'内街',16,teal))
outline=[(-30,-32),(-20,-42),(-16,-42),(-16,-36),(-5.05,-36),(-5.05,-21.81),(-30,-21.81),(-30,-32)]
add(path(outline,ink,4,'#f3e1c6'));add(path([(-30,-21.81),(-30,-32),(-20,-42),(-16,-42)],'#90b1b8',5))
add(path([(-30.66,-21.81),(-34.08,-46.07),(-16.01,-42.66)],'#ac6844',2,extra='stroke-dasharray="8 5"'))
add(rect(-17.6,-21.81,-7.6,-13.4,'#e9d6b8',ink,3))
add(rect(-15,-21.98,-10.2,-13.55,'#f3e1c6'))
for j in range(3):
 for x in [-17.5,-10.2]:
  y=-21.81+j*2.8;add(rect(x,y,x+2.45,y+2.79,'#d4c1a2',ink,1.4));add(label(x+1.22,y+1,'×'))
for x in [-14.85,-13.49,-11.71,-10.35]:add(rect(x-.095,-23.17,x+.095,-21.91,ink,ink))
add(label(-12.6,-12.1,'内廊式梯厅   3 + 3',17))
add(rect(-27.65,-29.83,-26.17,-24.01,ink));add(label(-23.5,-26.4,'接待',14))
add(label(-13.11,-31.76,'办公大堂',22,ink));add(label(-13.11,-33.89,'挑空至木格栅',15,gray))
add(label(-24.8,-50,'前庭',15));add(label(-20,-39.1,'A 座',16,gold))
for x,y in [(-33.06,-38.0),(-26.0,-45.06)]:add(circle(x,y,2.18,'#a8b585','#63764e',2));add(circle(x,y,.48,'#47593b'))
for x,y in [(-28.11,-32.25),(-20.25,-40.11),(-26.73,-27.21)]:add(circle(x,y,.466,paper,ink,1))
for sign in [1,-1]:
 def p(u,v):return (-25+.7071*(sign*u+v),-37+.7071*(v-sign*u))
 add(path([p(1.36,-1.92),p(3.81,-1.92),p(3.81,1.59),p(1.36,1.59)],ink,4))

walk=W['P15 Walk South']['path'];add(path(walk[:13],gold,4))
for x,y in [(-20.38,-83.3),(-16.27,-20.4),(-25,-37),(0,-54.12)]:add(circle(x,y,.45,gold,paper,1.6))
add(text(72,1140,'路径来自总图相机轨迹  ·  局部构件简化  ·  各层详图比例不同',15,gray,'start'))
for i,(c,t) in enumerate([(gold,'外送路径'),(teal,'商场通道')]):
 x=416+i*161
 add(f'<path d="M{x} 95h38" stroke="{c}" stroke-width="4"/>');add(text(x+51,101,t,16,c,'start'))
add('<path d="M815 100v1020" stroke="#acbcb5"/>')
def point(x,y):return (str(round(860+(x+16)*28,2)),str(round(183+(-y-33)*28,2)))
m=28
def cap(y,t,sub):
 add(text(860,y,t,22,ink,'start',700))
 add(text(860,y+34,sub,16,gray,'start'))
cap(120,'02    商场二层    +6.00 m','四间铺面沿横廊布置，北侧从南梯转入。办公大堂保持挑空。')
add(rect(-16,-33.7,5.6,-42,'#ebeee7',ink))
add(rect(-16,-33.7,-5.05,-36.1,'#f4e8d1'))
add(label(-10.4,-35.08,'办公挑空边界',17,'#915d30'))
for i,(x,X,n) in enumerate([(-16,-11.44,'201 服饰'),(-11.44,-7.04,'202 运动'),(-7.04,-2.65,'203 美发'),(-2.65,1.63,'204 维修')]):
 add(rect(x,-38.72,X,-41.93,['#e5c4a2','#bfd2d9','#ebc3ae','#bed9ce'][i],ink))
 add(label((x+X)/2,-40.46,n));add(path([((x+X)/2-.7,-38.72),((x+X)/2+.7,-38.72)],paper,5))
add(rect(1.66,-35.46,5.43,-41.45,'#a3c9c0',ink))
for i in range(13):add(path([(1.71,-35.7-i*.283),(5.38,-35.7-i*.283)],paper,2))
add(label(3.55,-40.6,'南梯',17))
add(path(W['P21 L2 Walk']['path'],teal,4))
add(label(-12,-38.12,'←',23,teal));add(label(.25,-37.69,'横廊',15,ink))
cap(488,'03    商场三层    +10.80 m','从平台沿面包店转角橱窗向西走。公共通道无需穿过营业区。')
def point(x,y):return str(round(865+(x+10)*39,2)),str(round(551+(-y-29)*29,2))
add(rect(-10,-29,5.8,-37.9,'#ebeee7',ink))
add(rect(-8,-33.89,0,-37.9,'#d7dbd3',ink));add(label(-4,-36.09,'303  运动',17))
add(path([(-2.02,-29),(5.77,-29),(5.77,-33.61),(2.56,-33.61),(2.56,-31.18),(-2.02,-31.18),(-2.02,-29)],ink,1,'#f5dbc0'))
add(label(1.62,-30.32,'306   面包店',16))
add(rect(1.66,-35.46,5.43,-37.9,'#a3c9c0',ink));add(label(3.58,-37.02,'南梯',16))
add(path([[2.592,-37.32]]+W['P21 South Stair']['path'][-6:-1]+[(-9.64,-31.603)],teal,4))
add(label(-8,-31.11,'← 商业内街',15,teal))
cap(841,'04    A 座十二层    +46.80 m','从电梯出来右转，沿开放办公区到 1206 交付台。')
def point(x,y):return str(round(870+(x+18)*45,2)),str(round(896+(-y-19)*24,2))
add(rect(-18,-19,-4.2,-27.5,'#edf0ea',ink))
for x in [-17.52,-10.2]:
 for j in range(2):add(rect(x,-19-j*1.43,x+2.45,-20.35-j*1.43,'#d4c1a2',ink))
add(rect(-11.8,-22.21,-4.2,-27.5,'#c5d9cd',ink))
add(label(-8.2,-23.29,'1206    开放办公',17))
add(rect(-9.45,-24.83,-8.17,-26.65,'#fff2df',ink))
add(path(walk[13:],gold,4))
add(label(-13.5,-26.1,'十二层公共走廊',16,gray))
add(label(-5.91,-26.16,'交付',16,gold))
add(text(860,1140,'S03    →    斑马线    →    西南前庭    →    A 座电梯    →    1206',17,ink,'start'))
add('</svg>')
(R/'Plan.svg').write_text(''.join(a))
