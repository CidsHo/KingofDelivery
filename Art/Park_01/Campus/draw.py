from campus_data import *
from html import escape
W,H=1680,1060
ink='#183638';faint='#567070';paper='#F8F7F2';amber='#C74718';jade='#007B71';both='#254565'
def start():
 global g
 g=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif">']
def rect(x,y,w,h,fill,stroke='none',sw=1,r=0):
 g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ln(points,col,th=2,dash='none'):
 g.append(f'<polyline fill="none" stroke="{col}" stroke-width="{th}" points="'+' '.join(f'{x},{y}' for x,y in points)+f'" stroke-dasharray="{dash}" stroke-linecap="round" stroke-linejoin="round"/>')
def tile(text,x,y,font=18,cl=ink,w=400,a='start'):
 g.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{font}" font-weight="{w}" fill="{cl}">{escape(text)}</text>')
def dot(x,y,r,col,st="none",sw=2):
 g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{st}" stroke-width="{sw}"/>')
def loc(x,y):return 619+3.72*x,535-3.72*y
def pt(x,y,w,d,c,s='none',sw=1):
 a,b=loc(x-w/2,y+d/2);rect(a,b,3.72*w,3.72*d,c,s,sw)
def tx(x,y,t,size=18,color=ink,bold=500):
 a,b=loc(x,y);tile(t,a,b+size*.35,size,color,bold,'middle')
def pin(x,y,n,c):
 u,v=loc(x,y);dot(u,v,10,c,'white',3)
def route(points,col):
 t=[loc(*q) for q in points];ln(t,paper,12);ln(t,col,7)
start();rect(0,0,W,H,paper)
tile('P01    /    01',50,61,24,jade,700);tile('产业园区    首层总图',225,64,32,ink,700)
tile('KING OF DELIVERY     /     DISTRICT STUDY',1618,60,18,faint,500,'end')
rect(33,101,1172,874,'#E7EBE1')
for x in (-113,113):
 pt(x,0,14,234,'#BEC9C6')
for y in (-67,67):
 pt(0,y,315,14,'#BEC9C6')
for side in [-1,1]:
 ln([loc(-157,67*side),loc(157,67*side)],paper,2,'12 12')
 ln([loc(113*side,-117),loc(113*side,117)],paper,2,'12 12')
 for j in range(-6,7,2):
  pt(0,side*67+j,8,.95,paper)
  pt(113*side+j,0,.95,8,paper)
 for x in (-86,-78,-70,-50,-42,-26,-18,18,26,42,50,70,78,86):
  dot(*loc(x,side*56),6.5,'#92A893')
 for y in (-42,-35,-25,-15,15,25,35,42):dot(*loc(side*100,y),7,'#92A893')
 for x in range(-98,99,9):dot(*loc(x,side*103),11,'#B3C2AA')
pt(0,0,192,104,'#FEFDFC',ink,3)
for id,x,y,w,d,n in TOWERS:
 X,Y=loc(x-w/2,y+d/2)
 rect(X,Y,3.72*w,3.72*d,'#DAE8E7','#8FAEAD',1.8)
 tx(x,y+12 if id=='A' else y-8,id+'  /  '+str(n)+'F',19,ink,700)
 pt(x,y+6,6,4,ink)
for k,x,y,w,d,a in SHOPS:
 pt(x,y,w,d,amber if k=='S03' else '#E1C4A2','#A16E43',1.4)
 if k.startswith('S'):tx(x,-96,k,16,amber if k=='S03' else ink,700)
 else:tx(147,y,k,16,ink,600)
for k,x,y,u,v in PODS:
 pt((x+u)/2,(y+v)/2,u-x,v-y,jade if k=='M1-07' else '#E2CFBB','#B29A81')
pt(0,2,40,20,'#DCE4D2','#799579',1.4)
tx(0,2,'中 庭',20,ink,600)
pt(0,-43,16,18,'#F3DFBC','#B68A54',1.2)
tx(46,-43,'购物中心   1–5F',23,ink,600)
tx(65,78,'北侧环路',16,faint)
tx(0,83,'产业园区   /   地块边界 320 × 240 m',21,faint)
tx(-136,-3,'西环路',17,faint)
tx(75,-66,'南侧过街',15,faint)
route(ROUTES['036'][0][:5],amber);route(ROUTES['037'][0][:3],jade);route(ROUTES['036'][0][4:],both)
for x,y,c in [(-21,-80,amber),(0,-52,amber),(22,-24,jade),(0,-28,both),(-60,-28,both),(-60,23,both)]:pin(x,y,'',c)
tx(-36,-36,'共用内街',17,both,700);tx(-86,23,'A 核',17,both,700)
tx(-21,-46,'南入口',19,amber,700);tx(28,-11,'M1-07',17,jade,700)
tx(-36,-77,'取餐 036',17,amber,700)
tx(48,-34,'取餐 037',17,jade,700)
tile('N',95,154,20,ink,700,'middle')
ln([(95,216),(95,169),(86,187),(95,169),(104,187)],ink,3)
for i in range(4):rect(62+i*37.2,935,37.2,8,ink if i%2==0 else paper,ink,1)
tile('0',61,927,15);tile('40 m',211,927,15,ink,500,'end')
tile('12F    /    A 座',1254,148,24,jade,700)
tile('办公层送达点',1254,200,34,ink,700)
def floorpos(x,y):return (1438+(x+60)*19.5,407-(y-16)*19.5)
for r in ROOMS[2:]:
 a,b,c,d=bounds(r);x,y=floorpos(a,d);w=(c-a)*19.5;h=(d-b)*19.5
 rect(x,y,w,h,'#ECD9C1' if r[0]=='1206' else '#CAE3DB' if r[0] in ('1207','Pantry') else '#DDE4E4',ink,1.8)
 if r[0] in ('A12','Link'):continue
 tile({'Pantry':'茶水间'}.get(r[0],r[0]),x+w/2,y+h*.5+5,16,ink,700,'middle')
for key,col in [('036',amber),('037',jade)]:
 path=[floorpos(*p) for p in ROUTES[key][1]]
 if key=='036':path[0]=(path[0][0]+4,path[0][1]);path[1]=(path[1][0]+4,path[1][1])
 else:path[0]=(path[0][0]-4,path[0][1]);path[1]=(path[1][0]-4,path[1][1])
 ln(path,col,4);dot(*path[-1],6,col,paper,2)
tile('候梯厅',1449,311,13,ink,600)
tile('电梯',1438,244,16,ink,600,'middle')
tile('西侧新开口    /    茶水间',1255,620,18,faint,500)
ln([(1253,647),(1633,647)],'#CAD4CE')
for y,c,title,dist,desc in [(699,amber,'036   街边取餐','193 m','S03    →    商场南入口    →    A 座 1206'),(806,jade,'037   商场取餐','149.6 m','M1-07    →    共用内街    →    A 座 1207')]:
 dot(1266,y-8,8,c);tile(title,1288,y,22,c,700);tile(dist,1624,y,23,ink,700,'end');tile(desc,1255,y+36,18,ink)
ln([(1255,889),(1280,889)],both,7);tile('首层共用通道    111 m',1294,896,19,both,700)
tile('电梯高差 46.8 m 另计',1255,948,19,faint)
tile('KOD     /     P01    •    试排方案    01',45,1024,17,faint,600)
tile('塔楼为上部投影。路线按铺口到门前的中心线估算，未计店内步行和候梯。',1622,1024,17,faint,400,'end')
(ROOT/'Plan.svg').write_text('\n'.join(g+['</g></svg>']),encoding='utf8')
