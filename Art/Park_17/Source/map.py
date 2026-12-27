"""Draw a scale plan from the projected triangles saved by walktest.py, never by tracing a render."""
from pathlib import Path
import csv,json,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
root=R/'Checks'
scale=55
width,height=1900,1350
paper='#f8f6ef';jade='#114639';copper='#bd571d';teal='#007565';ink='#173b36';mute='#607771';blue='#395b8d'
im=Image.new('RGB',(width,height),paper);d=ImageDraw.Draw(im)
def pos(x,y):return (round(49+(x+17.8)*scale),round(155+(-17.0-y)*scale))
def label(x,y,t,sz=24,colour=ink,anchor='lm',bold=False):
 font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if bold else 'Regular')+'.ttc',sz,index=2)
 d.text((x,y),t,font=font,fill=colour,anchor=anchor)
def rect(a,b,f):d.rectangle((pos(*a),pos(*b)),fill=f)
def marker(x,y,t,colour):
 X,Y=pos(x,y);w=14+sum(11.7 if ord(ch)<129 else 20 for ch in t)
 d.rounded_rectangle((X-w/2-2,Y-17,X+w/2+2,Y+17),radius=7,fill=colour,outline=paper,width=2)
 label(X,Y-2,t,19,'white','mm',True)
rect((-17.8,-17.0),(6.5,-36.6),'#edeae0')
for y in range(18,37):d.line((pos(-17.8,-y),pos(6.5,-y)),fill='#e6e3d7')
for x in range(-17,7):d.line((pos(x,-17.0),pos(x,-36.6)),fill='#e6e3d7')
for l,r,t,b in [(-13.46,-11.07,-27.91,-35.65),(-10.92,5.36,-28.22,-30.609),(-13.54,-11.01,-21.04,-28.05),(4.352,5.432,-26.66,-28.29),(-11.38,-9.73,-32.27,-33.338),(-14.31,-12.53,-33.166,-34.234),(3.12,5.06,-25.816,-27.477)]:rect((l,t),(r,b),'#b6dbcd')
# Obstructions including frames, mouldings, door hardware and movable items.
m=Image.new('L',im.size,0);p=ImageDraw.Draw(m)
with (root/'plan.tmp').open('rb') as f:arr=np.load(f)
arr[:,:,0]=49+(arr[:,:,0]+17.8)*scale
arr[:,:,1]=155+(-17.-arr[:,:,1])*scale
q=np.rint(arr).astype('i').reshape(-1,6)
for j in range(0,len(q),10000):
 for tri in q[j:j+10000].tolist():p.polygon(tri,fill=255)
for box in [(0,0,width,154),(0,0,48,height),(1386,0,width,height),(0,1234,width,height)]:p.rectangle(box,fill=0)
im.paste('#798b80',mask=m)
data=json.loads((R/'Data/Inspect.json').read_text())
for i,(key,c) in enumerate([('P15 Walk Metro',copper),('P17 Metro 1207',teal),('P17 Metro Pantry',blue)]):
 seq=[pos(x,y) for x,y,z in data[key]['path'] if z==46.8]
 if i==1:seq=[pos(-12.26,-29.34)]+seq[3:]
 if i==2:seq=[pos(-12.26,-32.787)]+seq[3:]
 d.line(seq,fill=c,width=6,joint='curve')
 for a,b in zip(seq,seq[1:]):
  if math.dist(a,b)<66:continue
  v=(np.array(b)-a)/math.dist(a,b);n=np.array([-v[1],v[0]]);mid=(np.array(a)+b)*.5
  d.polygon([tuple(mid+v*13),tuple(mid-v*6+n*9),tuple(mid-v*6-n*9)],fill=c)
 x,y=seq[-1];d.ellipse((x-11,y-11,x+11,y+11),fill=c,outline=paper,width=3)
for x,y,k in [(-4.388,-29.91,1),(-4.19,-28.707,-1),(-12.876,-31.382,1),(-11.69,-31.76,-1)]:
 a,b=pos(x,y);r=13
 d.ellipse((a-r,b-r,a+r,b+r),fill=jade,outline=paper,width=2)
 d.ellipse((a-5,b-5,a+5,b+5),fill='#b6dbcd')
 if k==1:
  u,v=(0,18) if x>-10 else (-18,0)
  d.rectangle((a+u-4,b+v-4,a+u+4,b+v+4),fill=copper)
for x,y,t,c in [(-13.46,-18.25,'西梯',jade),(-10.57,-24.53,'候梯区',jade),(3.37,-23.09,'1206  设计室',copper),(-7.676,-34.61,'1207  会议室',teal),(-15.18,-32.39,'茶水间',blue),(-6.91,-29.82,'2.39 m',jade),(-12.221,-34.98,'2.40 m',jade)]:marker(x,y,t,c)
d.rectangle((0,0,width,124),fill=jade)
label(51,62,'A 座十二层    /    从西梯到交付点',43,paper,'lm',True)
label(1843,63,'KING OF DELIVERY     +46.80 m     /     P17',24,'#f2c489','rm',True)
d.line((1421,156,1421,1230),fill='#cbd2c9',width=2)
def title(y,txt,c=ink):label(1464,y,txt,29,c,'lm',True)
def row(y,t,v,c=ink):
 label(1464,y,t,22,mute);label(1845,y,v,24,c,'rm',True)
title(190,'三条入户路线')
for j,(c,t) in enumerate([(copper,'1206  ·  柜上交付'),(teal,'1207  ·  桌边交付'),(blue,'茶水间  ·  南台面')]):
 y=254+54*j;d.line((1465,y,1516,y),fill=c,width=6);label(1537,y,t,23,c,'lm',True)
title(465,'连续净宽变化')
label(1844,515,'P15     →     P17      /      m',18,mute,'rm')
for i,(t,v) in enumerate([('电梯厅出口','1.98   →   2.54'),('东廊','1.66   →   2.39'),('南廊','1.84   →   2.40'),('1206 门口','0.82   →   1.08'),('柜前通道','0.74   →   1.66'),('1207 门口','0.88   →   1.07'),('茶水间门口','0.87   →   1.07')]):row(566+i*54,t,v)
title(993,'看图说明')
for i,t in enumerate(['灰绿为实体投影，浅绿为净空。','双人试摆保留肩宽和手提袋。','门扇在打开位置，未模拟人流。','图中仅展示 A 座局部平面。']):label(1464,1053+i*47,t,21,mute)
label(48,1281,'↑ 北       /       完成面上方 0.018–2.10 m 的网格投影',22)
for i in range(5):d.rectangle((1055+55*i,1273,1110+55*i,1286),fill=ink if i%2==0 else '#94aa9b')
label(1038,1280,'0',19,mute,'rm');label(1347,1280,'5 m',19,mute)
im.save(R/'Fit.png',optimize=True)
