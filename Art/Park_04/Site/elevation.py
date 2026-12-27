from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
ink='#173b3a';dark='#245652';ocean='#377673';bay='#5c8985';gold='#d9aa72';rust='#bd4d24';cream='#faf8f3';paper='#f0eee7';pave='#e8e5dc';reed='#b4cbae';stone='#cebcaa';road='#cbd2d1'
S=[]
def start(w=1720,h=1080):
 S.clear()
 S.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Noto Sans CJK SC,sans-serif"><rect width="100%" height="100%" fill="{cream}"/>')
def rect(x,y,w,h,c,r=0,s='none',sw=1):
 S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{s}" stroke-width="{sw}" rx="{r}"/>')
def line(points,c,w=1,dash='none'):
 S.append(f'<polyline points="{" ".join(str(x)+","+str(y) for x,y in points)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/>')
def dot(x,y,r,c,s='none',w=1):
 S.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{s}" stroke-width="{w}"/>')
def txt(x,y,t,size=22,c=ink,b=400,a='start'):
 S.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{escape(t)}</text>')
def end(n):
 (p/(n+'.svg')).write_text('\n'.join(S+['</svg>'])+'\n')
import csv
start(1730,1120)
txt(54,56,'KING OF DELIVERY      /      P04     +     A 座外立面',20,ink,700)
txt(54,123,'同一尺度看南立面',43,ink,700)
txt(1670,113,'不含屋顶设备与入口挑檐   /   单位 m',20,ink,500,'end')
line([(54,155),(1670,155)],ink,2)
ground=938;scale=8.13
for cx,isnew in [(300,False),(860,True)]:
 txt(cx,232,('P04    /    单层店面与直立塔楼' if isnew else 'P03    /    原连续退台'),25,ink,700,'middle')
 for j in range(18):
  h=6 if j==0 else 4.8 if j<5 else 3.6
  z=[0,6,10.8,15.6,20.4][j] if j<5 else 25.2+(j-5)*3.6
  w=(48 if j==0 else 36) if isnew else ([48,48,44,44,40][j] if j<5 else 36)
  x=cx-scale*w/2;y=ground-scale*(z+h)
  rect(x,y,w*scale,h*scale,'#47706e' if j>=5 else '#315456',1)
  if isnew:
   rect(x,y,w*scale,3,'#29444b')
   for i in range(1,w//2):
    thick=2.1 if i%2 else 1.
    line([(x+2*i*scale,y),(x+2*i*scale,y+scale*h)],'#edd4ad' if j<5 else '#b1c1bd',thick)
  else:
   for i in range(1,w//2):line([(x+2*i*scale,y),(x+2*i*scale,y+scale*h)],'#b6c9c3',1)
   rect(x-2,y,w*scale+4,5,'#cccbc0')
   if j in (1,3):
    for side in [-1,1]:dot(cx+side*scale*(w/2-1),y-5,6,'#719672')
  if j==0:
   rect(cx+4*scale,y+4,16*scale,scale*6-4,'#b3895f')
   rect(cx+4*scale+3,y+8,16*scale-6,scale*6-8,'#547b79')
 rect(cx-69,286,138,40,cream)
 txt(cx,313,'36 m',22,ink,600,'middle')
 for dx in [-18,18]:line([(cx+dx*scale,328),(cx+dx*scale,341)],ink,1.5)
 line([(cx-18*scale,334),(cx+18*scale,334)],ink,1.5)
 line([(cx-225,ground),(cx+225,ground)],ink,2)
 txt(cx,979,'首层 48 m   /   南门 16 m',20,ink,500,'middle')
 txt(cx,1054,('7,584 m²' if isnew else '10,528 m²'),32,ink,700,'middle')
for z,title in [(72,'屋面  72.0'),(46.8,'12F  46.8'),(25.2,'6F  25.2'),(6,'2F  6.0')]:
 y=ground-z*scale
 line([(1015,y),(1040,y)],ink);txt(1052,y+6,title,18)
line([(1202,196),(1202,1066)],'#b2c0ba')
txt(1245,253,'去掉两道退台',29,ink,700)
for j,(title,ln1,ln2) in enumerate([('首层  /  48 × 50','保留原店铺、前厅与过街点。','南门雨棚宽约 16 m，顶高 5.5 m。'),('2–5F  /  36 × 36','商业每层外包约 1,296 m²，','与上方办公层共用一条幕墙线。'),('6–18F  /  36 × 36','办公层高仍为 3.6 m。','A 座用细竖框，B、C 座保持横带。')]):
 y=344+j*165;txt(1245,y,title,23,ocean,700);txt(1245,y+45,ln1,21);txt(1245,y+81,ln2,21)
line([(1245,811),(1665,811)],ink)
txt(1245,881,'−2,944 m²',40,rust,700)
txt(1245,937,'五层商业矩形外包合计减少约 28%。',21)
txt(1245,980,'未扣除圆角、楼梯、井道和公区。',21)
txt(1245,1023,'下方数字均按矩形外包合计。',20)
end('Elevation')
