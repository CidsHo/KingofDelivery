"""Locale-safe bilingual 2D print boards, ready for plane UVs. Requires CairoSVG."""
import json,cairosvg,math,html
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=json.loads((R/'Data/Copy.json').read_text())
import csv
rows=list(csv.DictReader((R/'Data/Trading.csv').open()))
words=json.loads((R/'Data/Labels.json').read_text())
for row in rows:
 k=row['id']
 if k in T:T[k][8]=row['open']+' – '+row['close']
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

for r in rows:
 k=r['id'];en=r['en'];hours=r['open']+' – '+r['close']
 hue=T[k][6] if k in T else ink
 begin(768,466,'ede8d9');rect(11,11,746,444,hue,10);rect(21,21,726,424,'f6eedc',8)
 text(words['closed'][0],384,167,114,hue,820,'middle',13)
 text(words['closed'][1],384,240,55,hue,700,'middle',9)
 rect(64,283,640,3,hue)
 text(hours,384,390,72,hue,640,'middle')
 write(k+'_Closed')
 begin(692,444,hue);rect(12,12,668,420,'ebe4d7');rect(17,17,658,410,hue)
 text(r['zh'],346,122,71,paper,680,'middle',3);text(en.upper(),347,182,32,paper,540,'middle',3)
 rect(99,218,494,3,paper);text(words['hours'][1],346,287,27,paper,590,'middle',4);text(hours,346,386,70,paper,700,'middle')
 write(k+'_Hours')
for k,pair in words.items():
 z,e=pair;begin(680,258,paper);rect(0,0,22,258,rust)
 text(z,354,118,89,ink,660,'middle',6)
 text(e,354,199,min(44,732//len(e)),rust,660,'middle',4);write('Label_'+k)
for k,vals in T.items():
 if k not in {x['id']for x in rows}:continue
 zh,en,a,c,t,l,d,f,hrs=vals

 begin(720,990,paper)
 rect(0,0,720,94,d);text(en,42,64,34,paper,650,track=1)
 text(a,36,222,96,d,800);text(c,42,291,min(54,968//len(c)),d,660,track=2)
 rect(0,332,720,523,d);dot(355,599,218,f);icon(k,354,603,1,paper,f,d)
 text(zh,38,938,42,d,600);text(hrs,673,937,32,d,600,'end');write('Poster'+k)
