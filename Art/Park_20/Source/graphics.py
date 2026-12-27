"""Paint new matter only from the paired copy table. Re-run this step before packing the assets."""
import json,math,random,cairosvg
from pathlib import Path
from html import escape
R=Path(__file__).resolve().parents[1]
copy=json.loads((R/'Data/Type.json').read_text())
random.seed(29)
cream='fff4db';sand='debe85';ink='182425';white='ffffff';dark='10171b';earth='bb532e'
def start(w,h,c):
 global out
 out=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="Noto Sans CJK SC">'
 rect(0,0,w,h,c)
def rect(x,y,w,h,c):
 global out
 out+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{c}"/>'
def dot(x,y,r,c):
 global out
 out+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{c}"/>'
def text(x,y,t,size,c=ink,align='start',weight=400):
 global out
 out+=f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{align}" fill="#{c}">{escape(t)}</text>'
def save(k):cairosvg.svg2png(bytestring=(out+'</svg>').encode(),write_to=str(R/'Graphics'/(k+'.png')))
start(1600,100,'161c21');text(800,72,copy['Portal'][1],62,cream,'middle',600);text(45,68,copy['Portal'][0],44,cream);save('Portal')
start(600,600,'564435')
for i,(z,y,h)in enumerate(zip(copy['Lifts'],[328,433,513],[343,52,43])):text(300,y,z,h,cream,'middle')
save('Lifts')
start(1600,800,ink)
for i,x in enumerate([68,820]):
 data=copy['Menu'];text(x,79,data[i],39,sand)
 rect(x,116,686,3,sand);text(x,221,data[i*2+2],61,cream);text(x+168,220,data[i*2+3],46,sand)
 for j,(a,e,price)in enumerate(copy[['Drinks','Baked'][i]]):
  y=320+j*94;rect(x,y+27,690,1,'577170');text(x,y,a,35,white);text(x+244,y,e,34,cream);text(x+678,y,price,38,sand,'end',700)
save('Menu')
for i,(a,e,b,f)in enumerate(copy['Labels']):
 bg,c,d=[('f1c7b3','b12f38','eb7157'),('d7ecc3','195953','5f9823'),('ede5c1','723820','a7642a'),('f6f2db','185091','6797bd'),('fcaa47','7f2429','e64422')][i]
 start(384,576,bg);rect(0,0,384,14,c);text(192,70,e,44,c,'middle',800);dot(192,271,154,d);dot(202,258,142,cream)
 for j in range(16):
  p=math.pi*j/8
  dot(200+114*math.sin(p),259+114*math.cos(p),8 if j%2 else 5,d)
 text(200,296,a,89,c,'middle',700);text(192,483,b,35,c,'middle');text(192,543,f,30,c,'middle',700);save('Pack' if i==4 else 'Label'+str(i))
for k in ['Baked','Prices']:
 start(1600,218,'c8b79a')
 for i,(a,e,price)in enumerate(copy[k]):
  x=i*400;rect(x+8,6,384,206,cream);rect(x+9,7,383,12,earth);text(x+32,87,a,46,ink);text(x+32,150,e,32,ink);text(x+368,153,price,82,earth,'end',600)
  for j in range(36):rect(x+34+5*j,173,random.choice([1,2,3]),20,dark)
 save(k)
for i in range(3):
 start(1100,680,['1c303a','f4f0e8','26323a'][i]);c=['ade0e4',ink,white][i];g=['6a989e','bcb8a7','6f8089'][i];a=['e89d5e','b25535','d8c786'][i]
 rect(0,0,1100,47,dark);rect(0,48,92,632,'394850');rect(917,48,183,632,'445057')
 for j in range(16):
  y=78+j*35;rect(23,y,16,16,g);rect(48,y,19,16,c);rect(943,y,97-(j%5)*11,6,cream);rect(943,y+14,random.randrange(32,129),4,g)
 t=copy['Screen'];text(30,33,t[6],23,white);text(151,33,t[7],19,white);text(980,33,t[9],19,white)
 text(131,116,t[i],37,c);text(470,116,t[i+3],27,c);text(125,643,t[8],24,c);text(722,643,t[10],25,a)
 for j in range(13):rect(142+60*j,152,1,414,g)
 for k in range(8):rect(142,152+k*59,719,1,g)
 if i==0:
  for j in range(14):
   rect(320,171+27*j,366,3,c);rect(311,175+27*j,384,2,g)
   for k in range(17):rect(324+k*21,173+j*27,1.7,26,c)
  rect(322,169,9,379,a);rect(334,376,352,20,a)
 elif i==1:
  for j in range(7):
   x=176+j*94
   for y in [184,456]:
    rect(x,y,90,82,'ded2bf');rect(x,y,4,81,ink);rect(x,y,86,4,ink);rect(x+18,y+14,36,27,g);rect(x+69,y+14,13,52,a)
  for j in range(2):
   x=327+184*j;rect(x,319,166,82,c);rect(x+7,325,152,69,'ece1c7')
   for k in range(4):rect(x+11+39*k,326,24,33,a)
 else:
  for j in range(48):
   x=random.randrange(160,798);y=random.randrange(159,518);rect(x,y,59,42,g);rect(x+6,y+6,42,28,c)
  for j in range(3):rect(382+84*j,283+j*45,74,119,a)
 save('Screen'+str(i))
