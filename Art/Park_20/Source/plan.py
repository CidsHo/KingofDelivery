"""Schematic, dimensioned circulation overlay at 13 pixels per metre from the walk file."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
W=json.loads((R/'Data/Walks.json').read_text())
m=13
def point(x,y):return (str(round(78+(x+45)*m,2)),str(round(158+(-y-10)*m,2)))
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
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 930" width="1440" height="930" font-family="Noto Sans CJK SC,Microsoft Yahei,sans-serif">',f'<rect width="1440" height="930" fill="{paper}"/>']
add=a.append
add(text(73,55,'云庭园    /    A 座西南角',33,ink,'start',700));add(text(75,91,'首层入口及挑空关系     ·     P20     /     单位 m',17,gray,'start'))
add(text(1362,56,'KING OF DELIVERY     /     20',18,ink,'end'))
add(rect(-45,-10,12,-60,'#ebece4'));add(rect(-45,-56,12,-60,'#d5d7d2'))
add(rect(-36,-10,12,-52,'#d7e1dc','#bac8c2'));add(rect(-36,-36,-16,-52,'#f1ebe0'));add(rect(-36,-25.25,-30,-36,'#f1ebe0'))
add(rect(-44.18,-31,-36.62,-59.92,'#cbcfc9','#b1b7b3'));add(label(-40.4,-41,'车库',17));add(label(-40.4,-43,'坡道',17));add(label(-40.4,-54,'↑',30))
add(rect(-16,-44,-8,-52,'#b8cfc4','#809f96'));add(label(-12,-48.3,'C02',16))
add(rect(-8,-44,8,-52,'#c0e1d9'));add(label(4,-46.5,'商场',18,teal))
add(path([(-8,-52),(8,-52)],teal,6));add(path([(0,-59.3),(0,-40.1),(5.5,-40.1),(5.5,-17)],teal,4,extra='stroke-dasharray="11 6"'));add(label(5.5,-16,'↑',25,teal))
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
add(label(-.51,-28.68,'商业',17,teal));add(label(-.51,-30.48,'内街',17,teal))
add(label(-24.8,-50,'前庭',15));add(label(-20,-39.1,'A 座',16,gold))
for x,y in [(-33.06,-38.0),(-26.0,-45.06)]:add(circle(x,y,2.18,'#a8b585','#63764e',2));add(circle(x,y,.48,'#47593b'))
for x,y in [(-28.11,-32.25),(-20.25,-40.11),(-26.73,-27.21)]:add(circle(x,y,.466,paper,ink,1))
for sign in [1,-1]:
 def p(u,v):return (-25+.7071*(sign*u+v),-37+.7071*(v-sign*u))
 add(path([p(1.36,-1.92),p(3.81,-1.92),p(3.81,1.59),p(1.36,1.59)],ink,4))
walk=W['P15 Walk South']['path'];i=next(i for i,p in enumerate(walk) if p[1]>-56)
add(path([[0,-58.5]]+walk[i:walk.index([-16.27,-20.4,0])+1],gold,4))
add(circle(-16.27,-20.4,.46,gold));add(circle(-25,-37,.47,gold))
add(label(-17,-58.45,'南 侧 街 道',18,gray))
add(text(865,152,'01   同层分治',24,ink,'start',700))
for i,(c,t) in enumerate([(gold,'办公  ·  南侧人行道 → 前庭 → 闸机 → 电梯'),(teal,'零售  ·  南侧正门 → 商场内街')]):
 add(f'<path d="M868 {198+i*37}h38" stroke="{c}" stroke-width="4"/>');add(text(926,204+i*37,t,18,c,'start'))
add(text(866,288,'两个门槛的直线距离约 29.2 m。',18,ink,'start'));add(text(866,320,'西侧保留停车坡道，取餐人员沿南侧转角进楼。',17,gray,'start'))
add(text(865,391,'02   穿过门斗的示意剖面',24,ink,'start',700))
# Lateral section graph with heights in metres.
for z,txt in [(0,'G  ±0.00'),(3.68,'+3.68'),(6,'2F  +6.00'),(10.14,'+10.14'),(13.25,'+13.25')]:
 y=715-19*z
 add(f'<path stroke="#c0c6c2" stroke-dasharray="3 3" d="M864 {y}H1360"/>');add(text(1363,y-6,txt,14,gray,'end'))
add('<path d="M875 715H1248V448H892V465L1000 522H1198V715" stroke="#21342f" fill="none" stroke-width="3"/>')
add('<path d="M892 465L1000 522H1197" fill="none" stroke="#b4663e" stroke-width="7"/><path d="M1000 526V715" stroke="#75a6af" stroke-width="5"/><path d="M951 715V645H1031V715" stroke="#21342f" stroke-width="6" fill="none"/><path d="M1199 601H1250" stroke="#21342f" stroke-width="10"/>')
add(text(1093,488,'铜色折面',16));add(text(1097,591,'通高门厅',18));add(text(992,691,'门斗',16));add(text(1222,579,'楼板',16))
add(text(865,786,'地铁方向继续从 B1 进入受控梯厅，首层不穿商场。',17,gray,'start'))
add(path([(-44,-63.6),(-34,-63.6)],ink,3));add(label(-39,-65.6,'10 m',14))
add(text(1365,887,'仅示路径与隔离边界，非施工图。楼上租铺及机电设施从略。',15,gray,'end'));add('</svg>')
(R/'Plan.svg').write_text(''.join(a))

