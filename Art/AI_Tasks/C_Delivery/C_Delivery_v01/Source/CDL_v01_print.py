from PIL import Image, ImageDraw,ImageFont
from pathlib import Path
import numpy as np,math,random
root=Path(__file__).resolve().parents[1]/'Textures'
random.seed(36)
rng=np.random.default_rng(36)
green='#164c43'; red='#bc502a'; black='#202521'; ivory='#fff9e9'
order='036'; room='1206'
def start(w,h,c):
 global im,d
 im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im)
def label(x,y,s,size,c=green,b=True):
 f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',size,index=2)
 d.text((x,y),s,font=f,fill=c,anchor='mm')
def save(name,grain=0):
 a=np.asarray(im).astype(float)
 if grain:
  w,h=im.size
  for k,p in [(1,1),(4,.5),(32,.45),(128,.35)]:
   a+=np.array(Image.fromarray(rng.normal(0,grain*p,(h//k,w//k)).astype('f')).resize((w,h)))[:,:,None]
 Image.fromarray(np.clip(a,0,255).astype('uint8')).save(root/('T_CDL_'+name+'_v01.png'))
def mark(x,y,r):
 d.pieslice((x-r,y-r,x+r,y+r),180,360,red)
 for i in range(4):
  w=r*(1-i*.17)
  d.line((x-w,y+r*(.12+i*.18),x+w,y+r*(.12+i*.18)),green,int(r*.09))
start(700,1100,'#fffef7')
label(350,62,'半 日 茶 间   /   外 送',44,black)
d.rectangle((30,119,670,124),black)
label(350,271,order,243,black)
d.rectangle((32,442,668,595),black)
label(145,508,'送 至',52,ivory)
label(453,502,room,128,ivory)
for i,s in enumerate(['01    桂花乌龙鲜奶茶      × 1','02    黑糖珍珠鲜奶         × 1','        少冰   /   三分糖']):
 label(350,656+63*i,s,38,black,False)
for x in range(32,665,21): d.line((x,845,x+10,845),black,3)
x=65
while x<628:
 w=random.choice([2,3,5,9]); d.rectangle((x,896,x+w,991),black);x+=w+random.choice([4,7])
label(350,1032,'B R    /    '+order+'    •    '+room,32,black)
save('Ticket',2)
kraft='#cc9763'
start(1024,1024,kraft);save('Kraft',10)
start(1024,1024,'#bda687');save('Pulp',17)
start(1620,1680,kraft)
mark(439,591,139)
label(439,812,'半 日 茶 间',96)
label(439,916,'H A L F D A Y    T E A',34)
label(439,1010,'一 盏 茶   ·   半 日 闲',33,green,False)
for j in range(3):
 for i in range(17):
  pts=[(x,1350+j*97+i*12+85*math.sin(.004*x+j*1.7)+25*math.sin(.009*x+j)) for x in range(0,1625,4)]
  d.line(pts,green,5)
save('Bag',8)
start(2048,1024,ivory)
for y in range(1024):
 p=(y/1024)**2
 d.line((0,y,2048,y),tuple(int(a+(b-a)*p) for a,b in zip((250,228,193),(181,105,48))))
for i in range(100):
 x=random.randrange(2048);y=random.randrange(877,1035);r=random.randint(18,30)
 d.ellipse((x-r,y-r,x+r,y+r),random.choice(['#583324','#6c3925','#885339','#482820']))
 d.arc((x-r+6,y-r+6,x+r-6,y+r-6),210,275,'#a46945',3)
mark(1024,370,103);label(1024,547,'半日茶间',86);label(1024,637,'HALFDAY   TEA',34)
for x in [160,1888]:label(x,520,'鲜制  /  500 mL',31)
save('Tea',3)
start(1024,1024,'#f8f1dc')
for r,w in [(460,6),(448,2),(385,3)]:d.ellipse((512-r,512-r,512+r,512+r),outline=green,width=w)
mark(512,405,132);label(512,601,'半 日 茶 间',80);label(512,705,'HALFDAY     /     TEA',32)
label(512,184,'现 制 鲜 茶',39);label(512,825,'请 尽 快 饮 用',35)
save('Film',2)
