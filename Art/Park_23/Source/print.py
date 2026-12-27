"""Locale-safe bilingual 2D print boards, ready for plane UVs. Requires CairoSVG."""
import json,cairosvg,math,html
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=json.loads((R/'Data/Copy.json').read_text())
base=json.loads((R/'Data/Type.json').read_text())
stops=json.loads((R/'Data/Stops.json').read_text())
paper='fff4d8';ink='162f2c';rust='9f3b22'
def begin(w,h,c):
 global buf
 buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="Noto Sans CJK SC, sans-serif"><rect width="{w}" height="{h}" fill="#{c}"/>']
def write(k):
 cairosvg.svg2png(bytestring=(''.join(buf)+'</svg>').encode(),write_to=str(R/'Graphics'/(k+'.png')))
def text(t,x,y,r,c=paper,w=600,a='start',track=0):
 buf.append(f'<text x="{x}" y="{y}" font-size="{r}" fill="#{c}" text-anchor="{a}" font-weight="{w}" letter-spacing="{track}">{html.escape(str(t))}</text>')
def rect(x,y,w,h,c,r=0):
 buf.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#{c}"/>')
def dot(x,y,r,c):buf.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{c}"/>')
def leaf(x,y,rx,ry,c,a):buf.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#{c}" transform="rotate({a} {x} {y})"/>')
def icon(k,x,y,S,m,q,r):
 buf.append(f'<g transform="translate({x} {y}) scale({S})">')
 if k in ('Garden','Trail'):
  for i in range(11):
   a=math.radians(i*360/11);leaf(110*math.cos(a),110*math.sin(a),97,39,m,math.degrees(a))
  dot(0,0,66,q);dot(0,0,44,r)
 elif k=='Cafe':
  dot(101,7,81,m);dot(104,7,53,q);dot(-17,0,162,m);dot(-17,0,138,q);dot(-17,0,121,r)
  for i in [-1,1]:leaf(-17+31*i,-34,24,46,m,i*39);leaf(-17+49*i,16,22,44,m,i*55)
  leaf(-17,52,10,49,m,0)
 elif k=='Fresh':
  dot(-26,22,154,m);leaf(48,-136,86,34,r,-21);leaf(-91,-152,49,26,r,43);leaf(-110,-24,19,46,q,29)
  for i in range(7):dot(21+(i%3)*22,43+27*(i//3),5,q)
 elif k in ('Ride','Sport'):
  dot(0,0,179,m);dot(0,0,150,q)
  for i in range(12):leaf(0,0,160,5,m,i*15)
  dot(0,0,47,r);dot(0,0,22,q)
 elif k in ('Read','Desk','Parcel'):
  for j in range(4):
   x=-168+j*82
   rect(x,-97-j*23,73,250+j*23,[r,m,m,r][j],8);rect(x+8,-67-j*23,57,21,q)
   rect(x+8,103,57,11,q)
 else:
  for j in range(7):
   x=-177+51*j;h=96+(j*137)%265
   rect(x,165-h,45,h,r if j%2 else m,3)
   for i in range((h-10)//30):rect(x+8,136-i*30,27,9,q)
 buf.append('</g>')
for k,vals in T.items():
 if len(vals)!=9:continue
 zh,en,a,c,t,l,d,f,hrs=vals
 begin(1920,320,d)
 icon(k,207,160,.53,paper,d,f)
 text(zh,383,173,132,paper,720,track=17);text(en,389,257,min(59,1020//len(en)),f,600,track=4)
 rect(1401,61,3,200,f);text(t,1585,141,51,paper,540,'middle');text(l,1585,205,min(28,422//len(l)),paper,520,'middle')
 for x in (17,1903):rect(x,6,4,308,f)
 write('Header'+k)
 begin(600,600,d);icon(k,300,287,1.36,paper,d,f);write('Mark'+k)
 begin(720,990,paper)
 rect(0,0,720,94,d);text(en,42,64,34,paper,650,track=1)
 text(a,36,222,96,d,800);text(c,42,291,min(54,968//len(c)),d,660,track=2)
 rect(0,332,720,523,d);dot(355,599,218,f);icon(k,354,603,1,paper,f,d)
 text(zh,38,938,42,d,600);text(hrs,673,937,32,d,600,'end');write('Poster'+k)
 begin(1160,208,d);text(t,53,139,84);text(l,1105,127,min(58,930//len(l)),f,600,'end');write('Band'+k)
 begin(640,384,paper);rect(17,17,606,350,d);text(zh,320,103,53,paper,610,'middle',4);text(en,320,165,32,f,620,'middle')
 rect(93,199,454,2,paper);text(hrs,320,308,61,paper,620,'middle');write('Hours'+k)
for k in ['Slip','Door','Dock','Direction']:
 for i in range(3):
  a,c=T[k][i*2:i*2+2];begin(766,282,ink if k!='Dock'else 'eeb746');fg=paper if k!='Dock'else ink
  text(a,383,139,94,fg,690,'middle',6);text(c,383,222,43,fg,540,'middle',3);write(k+str(i))
begin(1040,980,'142d28');text(T['Cafe'][0],61,118,74);text(T['Cafe'][1],980,119,41,'edc98f',520,'end')
for i,(a,c,n) in enumerate(T['Menus']):
 y=237+i*126;rect(63,y-71,916,2,'719186');text(a,65,y,53,paper,550);text(c,67,y+41,32,'d3c9b2',440);text(n,979,y+12,61,paper,660,'end')
write('Menu')
for k in ['North','West','South','East']:
 zh,en,num,d=base['Map'+k];begin(822,1148,'f3f0df')
 rect(0,0,822,234,d);text(zh,48,117,83);text(en,54,192,40,paper,550);rect(46,283,199,117,d,19);text(num,145,364,71,paper,780,'middle')
 text(T['Bus'][0],768,330,48,d,710,'end');text(T['Bus'][1],768,379,34,d,560,'end')
 a=stops[:]
 if k in ('East','North'):a=a[::-1]
 for i,(h,n)in enumerate(a):
  y=466+i*112
  if i<len(a)-1:rect(96,y,12,115,d)
  active=h==zh;dot(102,y,27 if active else 21,rust if active else d);dot(102,y,11,paper)
  text(h,171,y+5,45,rust if active else ink,700);text(n,172,y+46,27,d,500)
 write('Route'+k)
for k in [t for t in base if t[0]in ('H','W') and t[-1].isdigit()]:
 zh,en,ident,d=base[k];begin(1300,315,d)
 text(k,51,217,156,'fcd497',730);rect(446,57,4,201,'e7b778');text(zh,503,156,112);text(en,509,240,49,paper,570)
 write('Gate'+k)
