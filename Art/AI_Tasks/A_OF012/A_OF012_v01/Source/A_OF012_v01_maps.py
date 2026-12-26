from PIL import Image,ImageDraw,ImageFont
import numpy as np, scipy.ndimage as nd
from pathlib import Path
import random
random.seed(12)
root=Path(__file__).resolve().parents[1]/'Textures'
def save(i,k):i.save(root/('T_KOD_A12_'+k+'_v01.png'))
rng=np.random.default_rng(1206)
n=1024
def noise(y,x=None):
 a=rng.normal(size=(n,n));a=nd.gaussian_filter(a,(y,x if x!=None else y),mode='wrap');return a/a.std()
g=noise(0);fine=noise(1);cloud=noise(24);grain=noise(48,.5);streak=noise(12,.25)
for name,c,a,r,h in [
 ('Steel',[162,166,170],grain*6+streak*5+cloud*1.6,104+grain*12+streak*9+cloud*4,streak*.023+grain*.02),
 ('Stone',[177,174,165],g*6+fine*3+cloud*3+noise(6)*3-(g<-2.3)*35,102+cloud*6+fine*4,g*.022),
 ('Paint',[219,217,208],g*3+cloud*2+fine*2,180+fine*6,g*.07),
 ('Oak',[164,128,95],grain*9+noise(70,6)*11+streak*4,122+grain*6,grain*.06),
 ('Weave',[88,109,110],g*9+np.indices((n,n)).sum(0)%2*16,204+g*6,g*.22),
 ('Acoustic',[213,212,202],fine*5-(fine<-2)*68,183+fine*5,fine*.12)]:
 for tag,b in [('BC',a[:,:,None]+c),('R',r),('N',np.stack([-np.gradient(h,axis=1)*127+128,np.gradient(h,axis=0)*127+128,np.full_like(h,255)],-1))]:
  save(Image.fromarray(np.clip(b,0,255).astype('uint8')),name+'_'+tag)
im=Image.new('L',(1024,1024));d=ImageDraw.Draw(im)
for x,y,t in [(280,420,15),(550,180,9),(685,860,-16),(410,640,-10)]:
 foot=Image.new('L',(180,400));f=ImageDraw.Draw(foot)
 for j in range(12,375,18):
  if 225<j<287:continue
  w=35+25*np.sin(j/94)
  f.line([(90-w,j),(90,j+10),(90+w,j)],random.randint(60,185),8)
 im.paste(foot.rotate(t),(x-90,y-200))
wear=nd.gaussian_filter(np.array(im).astype(float),3)*np.clip(.85+.34*noise(4),0,1.5)
save(Image.fromarray(np.clip(107+wear*.45+cloud*5,0,255).astype('uint8')),'Wear_R')
ink='#203338';paper='#f2f2ea';teal='#176c6c';amber='#ffb65a'
def board(k,w,h,bg,lines):
 i=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(i)
 for x,y,s,label,col in lines:
  d.text((x,y),label,fill=col,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s),anchor='mm')
 save(i,k)
for j in range(3,7):board('Room120'+str(j),1056,480,ink,[(528,220,353,'120'+str(j),paper)])
board('Level',600,700,teal,[(300,277,372,'12',paper),(300,558,80,'FLOOR',paper)])
board('Route',1620,288,teal,[(217,129,201,'↖',paper),(690,130,193,'1206',paper),(1290,137,92,'OFFICE',paper)])
board('LED',768,216,'#101518',[(203,96,136,'▲',amber),(470,95,176,'12',amber)])
board('Directory',1440,1740,paper,[(352,222,256,'12F',teal),(1034,244,78,'OFFICES',ink)]+[(720,520+233*j,102,t,teal if j==3 else ink) for j,t in enumerate(['1203         01','1204         02','1205         03','1206         04'])]+[(720,1550,60,'FLOOR   DIRECTORY',teal)])
