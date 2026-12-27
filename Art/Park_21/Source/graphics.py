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
colors={'201':'75462f','202':'283e46','203':'935545','204':'234d52','C03':'563930','C04':'113d3a'}
def leaf(x,y,a,w,h,c):
 global out
 out+=f'<path transform="translate({x} {y}) rotate({a}) scale({w} {h})" d="M0 0 Q-1.03 -.65 0 -1 Q1.03 -.65 0 0" fill="#{c}"/>'
def seal(x,y,r,c):
 for i in range(6):leaf(x,y,i*60,.49*r,r,c)
 dot(x,y,r*.14,'d68c47')
for k,(a,e,*misc)in copy.items():
 if k in ['Scent','Journey']:
  green=k=='Scent';bg='f1ddaf' if green else 'e2aa77'
  start(600,1200,bg)
  if green:
   dot(351,589,264,'e9964a')
   for x,y,r in [(17,855,1),(505,938,-1),(356,1264,1),(571,474,-1),(190,1090,1)]:
    for j in range(6):leaf(x,y,(44-24*j)*r,77,random.randrange(189,370),['355e4b','184640','61916d'][j%3])
   for x,y,r in [(243,570,116),(407,397,87),(413,693,124),(134,907,84),(449,949,68)]:seal(x,y,r,'fff9e6')
  else:
   dot(356,584,200,'fcdfac')
   for j in range(6):
    color=['b9613b','953c2a','68332a','435849','284340','182e2c'][j]
    y=515+j*105
    out+=f'<path d="M0 {y} q160 {-275+40*j} 331 -44 T650 {y-25}V1200H0Z" fill="#{color}"/>'
   for x in [43,62,81]:rect(x,818,4,470,'d0a769')
  text(300,154,a,73,ink,'middle',600);text(300,235,e,31,ink,'middle');save(k)
 elif k=='Mall':
  start(2160,310,'123835');seal(202,154,115,'fff3d1');text(385,213,a,161,cream,'start',600);rect(1100,68,3,175,sand);text(1195,177,e,56,cream);save(k)
 elif k in colors:
  start(1100,200,colors[k]);text(61,132,a,86,cream,'start',600);text(1040,121,e,48,white,'end');save(k)
 elif misc:
  start(660,720,'105457');rect(28,27,607,5,sand);text(330,405,misc[0],325,cream,'middle',600);text(330,544,a,77,cream,'middle');text(330,627,e,40,white,'middle');save(k)
 else:
  start(1280,296,'214844' if k!='Bag' else 'a44026');rect(0,0,1280,7,sand);text(640,130,a,91,cream,'middle',600);text(640,236,e,56,white,'middle');save(k)
