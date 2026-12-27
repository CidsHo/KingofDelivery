"""Top-down orientation layer using design metres and fitted waypoints. +Y north."""
from design import *
from pathlib import Path
import csv
R=Path(__file__).resolve().parent
def plan(floor):
 view={'G':(-56,-12,82,101),'M':(-33,-13,53,68),'T':(-45,-23,57,32),'O':(-34,2,44,45),'D':(-34,2,44,45),'H':(-34,2,44,45)}
 x,y,w,h=view.get(floor,(-50,-2,66,67))
 a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" font-family="system-ui,sans-serif" stroke-linejoin="round">']
 def rect(x,y,w,h,fill='#faf7ee',edge='#a6b1a9',th=.113):
  a.append(f'<rect x="{x}" y="{-y-h}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="{th}"/>')
 def text(x,y,t,c='#344545',size=1.33):
  a.append(f'<text x="{x}" y="{-y+size*.33}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{c}">{t}</text>')
 def ln(p,q,t=.18,c='#a2afa9'):
  a.append(f'<path d="M{p[0]},{-p[1]} {q[0]},{-q[1]}" stroke="{c}" stroke-width="{t}" fill="none"/>')
 def lift(x,y,t):
  rect(x-1.4,y,5.64,3.12,'#225956');ln((x+1.42,y),(x+1.42,y+3.1),.07,'#d7e7dc');text(x+1.42,y+1.5,t,'#fff',1.17)
 def step(x,y,w=4.73):
  rect(x,y,w,4.1,'#d7d7cb')
  for i in range(11):ln((x+i*w*.09,y),(x+i*w*.09,y+4.1),.065)
  ln((x,y+2.05),(x+w,y+2.05))
 def shell():
  rect(-30,-42,36,36)
 def border():a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e7ebe4"/>')
 border()
 if floor=='M':
  rect(-25.58,-51.87,37.29,49.86);rect(-33,.02,53,12.98,'#d6e6df')
  rect(-21.15,-2.32,4.86,2.76,'#faf7ee','none')
  for j in range(9):rect(-22.87+j*1.038,3.884,.31,1.91,'#7d9d98')
  text(-10.01,4.87,'闸机  /  06');text(-11.46,.924,'地下连通口',size=1.43)
  text(-24.021,8.049,'西梯');text(-11.14,8.049,'东梯')
  for i,((k,q,d,l,width,depth,color),t) in enumerate(zip(units,['烘焙','花房','维修','茶铺','巷口咖啡','纸间书屋','每日便利','街角面馆'])):
   u,v=sorted([q,q+d*depth]);rect(u,l-width/2,depth,width,'#d5e0d6' if i%2 else '#ebd8bf')
   for b in [q]+([q+d*depth] if depth>5 else []):ln((b,l-1),(b,l+1),.33,'#faf7ee')
   text((u+v)/2,l+1.972,t,size=1.19)
   rect(u+.26,l-width/2+.277,depth-.56,.591,'#aeb4a7')
  lift(-13.46,-20,'A');lift(2.036,-21.312,'M');step(0,-7.77,7.4)
  text(-11.98,-21.31,'办公梯',size=1.07);text(4.02,-22.56,'商场客梯',size=1.04);text(4,-3.12,'至首层',size=1.07)
  for r,l in [(-25.5,-11.95),(-9.846,.19),(2.617,11.6)]:ln((r,-42.06),(l,-42.06),.24,'#536963')
  step(-17.73,-46.92)
  for q in [-24,-21.5,4.29,6.6,8.91]:rect(q,-48.45,1.84,1.82,'#cec6b5')
  for q in [-22,-20,-18,-16,-14,-12,-10,-8,-6,-4]:rect(q,-51.65,1.87,.68,'#b9c7bb')
  text(-15.5,-48.45,'疏散梯');text(-4.52,-46.98,'收货及后勤');text(-21.3,-38.985,'取餐等候',size=1.11)
  for u,v in [(-6.512,-12.15),(-6.512,-19.718),(-6.512,-28.3),(-6.512,-36.167),(-15.75,-15.61),(-15.72,-38.42),(.6,-26.41),(.6,-36.93)]:rect(u-.4,v-.4,.8,.8,'#71807b')
 elif floor=='T':
  for r in [0,12.37]:rect(-45,r,57,2.63,'#8a9992')
  rect(-45,2.64,57,9.73);step(-36.31,6.956,13.81);step(-13.5,6.956,13.81)
  text(-17.856,18.67,'06  /  岛式站台',size=2.25)
  text(-17.856,-3.226,'两端均可上站厅',size=1.48)
 elif floor in ('P','Q'):
  rect(-44.4,-59.45,56.32,55.03,'#e2dfd4')
  for r in list(csv.DictReader((R/'Bays.csv').open())):
   if r['Floor']!=('b2' if floor=='P' else 'b3'):continue
   q,l=float(r['X']),float(r['Y']);rect(q-2.649,l-1.331,5.298,2.662,'#c7e0ce' if int(r['Charger']) else '#f9f6ee')
   if r['Vehicle']:rect(q-2.25,l-.967,4.5,1.934,'#9aaba4')
  lift(-13.46,-20,'A');step(-17.73,-46.92);text(-15.1,-48.76,'疏散梯')
  if floor=='P':rect(-32.94,-50.6,6.98,33,'#baccc6');text(-29.4,-29,'至地面')
  rect(4.13,-44.4,6.94,29.3,'#baccc6');text(7.6,-29,'层间坡道',size=1.24)
  for r in [-24.17,-41.05]:
   for k in range(27):rect(-17.68+.597*k,r-.87,.287,1.73,'white','none')
  text(-15.8,-10.17,'B2  蓝区' if floor=='P' else 'B3  赭区',size=2.47)
 elif floor=='G':
  rect(-36,-52,48,50);rect(-56,-74.6,82,14.6,'#b5bdb8');ln((-56,-67.3),(26,-67.3),.26,'white')
  rect(-43.85,-53.45,6.89,22.45,'#9eb3ad');rect(-44,-60,7.2,6.55,'#f8f6f1')
  for i in range(13):rect(-43.74+i*.53,-58.5,.26,2.5,'#fff','none')
  step(0,-7.77,7.4);lift(-13.46,-20,'A');lift(2.036,-21.312,'M')
  for u,v,ww,hh in [(-35,-34,16,22),(-7,-35,9,8),(-30,-51,26,7)]:rect(u,v,ww,hh,'#e8d9bc')
  rect(-25.5,-87,9,7,'#e8d9bc');text(-21,-85.8,'S03',size=1.64)
  text(-25.68,-22.7,'商铺',size=2.023);text(-12,-30.133,'');text(-18,-47.627,'A 座大堂',size=2.19);text(-17,-71.513,'园区南路',size=2.293)
  text(-16.42,4.47,'北');text(-6,-54.8,'南');text(-40,-10,'西');text(15.7,-10,'东')
  text(-40.4,-29.271,'至车库')
 elif floor=='D':
  shell();rect(-27.38,-12,30.75,6,'#c7dece');lift(-13.46,-20,'A')
  for u in [-24,-12,0]:rect(u-1.534,-8.1,3.07,1.12,'#6b9478')
  text(-12,-3.118,'北向架空阳台');text(-12,-24,'门厅');rect(-29,-41,34,15,'#dfe6e0')
 elif floor=='H':
  shell();rect(-19,-29,14,12,'#dcd5c6');lift(-13.46,-20,'A')
  for k in [-25.921,-22.773,-19.624,-16.475,-10.177,-7.028,-3.879,-.729,2.42]:rect(k-1.199,-38.24,2.398,3.66,'#74918b')
  for k in range(4):ln((-25.35+k*.4,-27.35),(-25.35+k*.4,-12.05),.227)
  text(-12,-11,'检修环道');text(-12,-39.88,'空调设备');text(-9.02,-24.03,'机房')
 else:
  shell();rect(-28,-17,32,10,'#dce3da');rect(-28,-40,26,9,'#dce3da')
  lift(-13.46,-20,'A');rect(-2.83,-28,8.7,10.1,'#ebd8bf')
  text(1.5,-21.87,'1206',size=1.924);text(-12,-11,'北侧租户');text(-15,-36,'南侧租户')
  rect(2.327,-27.975,1.124,.495,'#325d56');text(1.428,-25.026,'交付台',size=1.04)
 text(x+w-2.55,y*-1-2.215,'N ↑',size=1.44)
 a.append('<g id="travel"></g></svg>')
 return ''.join(a)
if __name__=='__main__':(R/'B1.svg').write_text(plan('M')+'\n')
