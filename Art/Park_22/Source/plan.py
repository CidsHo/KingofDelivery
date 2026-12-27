"""World-space plan. Shell footprints are derived from reopened object bounds."""
from pathlib import Path
import json,math,html
R=Path(__file__).resolve().parents[1]
def data(k):return json.loads((R/'Data'/(k+'.json')).read_text())
base=data('Base');life=data('Elements');walk=data('Walks');bounds=data('Bounds');types=data('Type')
ink='#17383c';orange='#b53d19';green='#2c6957';gray='#e9e7dd'
def tags():
 names={}
 for name in walk['routes']:
  if name in base['names']:t=types[name][0] if name[:1] in ['H','W']else base['names'][name];t=name+'  '+t
  elif name.startswith('A_'):t='商场'+{'N':'北侧','S':'南门','E':'东侧','W':'西侧'}[name[-1]]
  elif name.endswith(' gate'):t=name[:3]+'  门廊'
  elif name.endswith(' stop'):t=types['Map'+name.split()[0]][0]+'站'
  elif name in types:t=types[name][0]
  else:t=dict(zip(['Pool','Dock','Terrace','West bend','East bend','South bend','North bend'],['东庭水廊','卸货区','咖啡外摆区','西支路','东支路','南支路','北支路']))[name]
  names[name]=t
 names['S03 counter']='S03  取餐台'
 return names
def points(path):return ' '.join(f'{x:.2f},{-y:.2f}'for x,y in path)
def plan(interactive=False):
 shapes=[];add=shapes.append
 def box(x,y,w,h,c,r=0,attrs=''):
  add(f'<rect x="{x-w*.5:.2f}" y="{-y-h*.5:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r:.2f}" fill="{c}" {attrs}/>')
 def dot(x,y,r,c,attrs=''):add(f'<circle cx="{x:.2f}" cy="{-y:.2f}" r="{r:.2f}" fill="{c}" {attrs}/>')
 def label(x,y,t,sz=4,c=ink,w=640,align='middle'):
  add(f'<text x="{x:.2f}" y="{-y:.2f}" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{align}" dy=".35em">{html.escape(t)}</text>')
 add('<svg id="plan" xmlns="http://www.w3.org/2000/svg" viewBox="-225 -175 450 350" width="1800" height="1400" font-family="Inter, Arial, Noto Sans CJK SC, sans-serif" role="img" aria-label="云庭园地面总图，北向上">')
 box(0,0,450,350,gray)
 for x in [-176,168]:box(x,12,6.1,286,'#bbc1b9')
 for y in [-128,152]:box(-4,y,350,6.1,'#bbc1b9')
 for x in [-92,76]:box(x,0,14,350,'#95a6a4')
 for y in [-67,61]:box(0,y,450,14,'#95a6a4')
 for x in [-92,76]:add(f'<path stroke="#f1efdd" stroke-width=".48" stroke-dasharray="3 2.5" d="M{x} -175v350"/>')
 for y in [-67,61]:add(f'<path stroke="#f1efdd" stroke-width=".48" stroke-dasharray="3 2.5" d="M-225 {-y}h450"/>')
 for x,y,v in base['crossings'].values():
  for j in range(-6,7):box(x+j*v,y+j*(not v),.47 if v else 5,5 if v else .47,'#f9f7ec')
 for i,(x,y,u,v) in enumerate(base['plots']):
  if i==10:v=100.37
  if i==24:box((x-145.58)*.5,(y+v)*.5,-145.58-x,v-y,'#c9d6b3',1.3);x=-140.42
  if i==25:v=121.05
  box((x+u)/2,(y+v)/2,u-x,v-y,'#c9d6b3',1.3)
 for x,y,z,s in life['trees']:dot(x,y,2.4*s,'#afc29f');dot(x-.36,y+.3,1.76*s,'#95b096')
 for k,(x,y),(u,v) in bounds:
  mid=((x+u)/2,(y+v)/2);w=u-x;d=v-y
  if k.startswith('Ground/'):dot(*mid,min(3,w*.29),'#a9bd94')
  elif k.startswith(('Belt/Neighbour','Belt/Works','park/22')):
   box(mid[0]+1,mid[1]-.85,w,d,'#b2b9b2',1.1);box(*mid,w,d,'#d1d3cc',1.1,'stroke="#a3ada9" stroke-width=".37"')
   box(*mid,w*.41,d*.35,'#c0c6c1',.64)
  elif 'Gate' in k:box(*mid,w,d,'#347d70',.3)
  elif 'Play court' in k:
   box(*mid,w,d,'#689b95',.64);box(*mid,15,28,'none',0,'stroke="white" stroke-width=".3"');dot(*mid,2,'none','stroke="white" stroke-width=".3"')
   for s in [-1,1]:box(mid[0],mid[1]+s*11.1,4.8,5.8,'#ce8161')
  else:box(*mid,w,d,'#965f40' if 'Pavilion' in k else '#657b7b',.4)
 box(117.06,-6.33,4.8,21.9,'#4f9da8',1.92);box(123.46,-8,4.64,17.87,'#946c4c',.57)
 box(15.97,125.52,12.74,11.45,'#d69259',2.9);box(-8,-98.62,146,4.14,'#b3bbb6',.5)
 for x,y,w,h in [(-34.1,29.7,6,23),(-10,28,5,23),(21,-29,5,35),(30,-40,11,19),(-7,49,39,5),(49,4,19,4),(-53,7.45,54,3.72),(20,8.1,49,4.55)]:
  box(x,y,w,h,'#96b08c',min(w,h)*.42)
 for k,(x,y,u,v) in base['sites'].items():
  attr='data-key="'+('A_S'if k=='A'else k)+'"' if interactive else ''
  c={'R':'#c68c60','S':'#b77647','H':'#568475','W':'#506d85'}.get(k[0],ink)
  if k=='A':add(f'<path d="M-36 2H12V52H-18V42H-20L-30 32H-36Z" fill="{c}" {attr}/>')
  else:box((x+u)/2,(y+v)/2,u-x-.46,v-y-.46,c,.94,attr)
  if k[0] in 'ABC':label((x+u)/2,(y+v)/2,k,8.3,'white')
  elif k[0] in 'HW':label((x+u)/2,(y+v)/2,k,5.4,'white')
  elif k in ['S04','S03','S01']:label((x+u)/2,(y+v)/2,k[1:],2.9,'white')
  else:label((x+u)/2,(y+v)/2,k,min(3.73,(u-x)*.417),'white')
 for k,(x,y,u,v)in base['entrances'].items():dot((x+u)/2,(y+v)/2,1.25,'#fffaf0','stroke="#2c4144" stroke-width=".48"')
 for k,b in life['poi'].items():
  if b['type']=='gate':continue
  x,y=b['p'];x,y=b.get('inside',[x,y])
  if b['type']=='bus':dot(x,y,3.21,'#256184');label(x,y,'B',3.76,'white')
  elif k in types:dot(x,y,3.06,'#fff9ea','stroke="#a94c25" stroke-width=".56"');label(x,y,types[k][2],2.92,orange,760)
 if interactive:
  for tag,col,l in [('base','#fffdf4',3.02),('line',orange,1.72),('done','#206e5c',1.73)]:
   add(f'<polyline id="route{tag}" fill="none" stroke="{col}" stroke-width="{l}" stroke-linejoin="round" stroke-linecap="round"/>')
  dot(-25,-37,2.35,ink,'stroke="#fff" stroke-width=".64"')
  dot(0,0,2.95,orange,'id="runner" stroke="#fff" stroke-width=".88"')
  for k,b in walk['routes'].items():
   x,y=b['path'][0];dot(x,y,3.15,'transparent',f'data-key="{k}" class="target"')
 else:
  for k,col in [('H02','#246751'),('Cafe','#a33e21'),('Garden','#a03c66'),('Desk','#24539b')]:
   v=walk['routes'][k]['path']+[[-25,-37]]
   for l,c in [(2.4,'#fffdf5'),(1.28,col)]:add(f'<polyline fill="none" stroke="{c}" stroke-width="{l}" points="{points(v)}" stroke-linejoin="round"/>')
   dot(*v[0],2.22,col,'stroke="white" stroke-width=".56"')
  dot(-25,-37,2.41,'#102d33','stroke="white" stroke-width=".55"')
 box(-207,149,18,32,'#fffcf3',2.5);label(-207,158,'N',4.63)
 add('<path d="M-207 -153l-5 14 5 -3 5 3z" fill="#1a3942"/>')
 box(179,-163,75,12,'#fffcf3',2);box(172,-163,50,.98,ink);box(159.5,-163,24.6,.56,'white');label(206,-163,'50 m',3.96)
 add('</svg>')
 return ''.join(shapes)
if __name__=='__main__':
 inner=plan().replace('id="plan"','id="plan" x="16" y="34"').replace('width="1800" height="1400"','width="450" height="350"')
 out='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 482 430" width="1928" height="1720" font-family="Noto Sans CJK SC, sans-serif"><rect width="482" height="430" fill="#faf9f3"/><g fill="#17383c"><text x="16" y="22" font-size="10" font-weight="700">云庭园　周边街区</text><text x="466" y="21" text-anchor="end" font-size="5.5">P22　 /　 450 × 350 m　 /　 地面步行</text></g>'+inner
 for i,(c,t)in enumerate([(ink,'核心楼宇'),('#568475','住宅 H'),('#506d85','外围办公 W'),('#b77647','街铺 R / S'),('#95b096','绿地'),('#256184','公交 B')]):
  out+=f'<rect x="{17+i*76}" y="392" width="6" height="6" fill="{c}"/><text x="{26+i*76}" y="397" fill="{ink}" font-size="5.22">{t}</text>'
 out+='<text x="16" y="410" font-size="4.77" fill="#294d50">01 驿站　02 花木　03 果蔬　04 单车　05 书屋　06 商务　07 咖啡　08 球场　09 儿童活动区</text>'
 out+='<text x="16" y="421" font-size="4.44" fill="#517071">四条示例路线从 H02、花木集、商务服务和松间咖啡走向 A 座。浅灰楼体为外景。绿带作示意，实际净空以模型为准。</text></svg>'
 (R/'Plan.svg').write_text(out)
