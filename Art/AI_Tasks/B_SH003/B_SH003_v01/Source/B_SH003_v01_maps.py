import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw,ImageFont
np.random.seed(33)
p='Textures/B_SH003_v01_'
n=1024
def noise(a,b=None):
 v=gaussian_filter(np.random.randn(n,n),(a,b or a),mode='wrap')
 return v/v.std()
def save(name,a):
 Image.fromarray(np.clip(a,0,255).astype('uint8')).save(p+name+'.png')
def rgb(name,c,v):save(name,np.array(c)+v[:,:,None])
rgb('Oak',[178,133,91],noise(18,1)*6+noise(65,8)*9+noise(3,.3)*4+noise(.1)*3)
rgb('Stone',[222,216,201],noise(6)*2+noise(.3)*4-42*(noise(1.6)>2.2)-21*(noise(.5)>1.7)+20*(noise(2)>1.85))
rgb('Tile',[169,165,155],noise(38)*4+noise(4)*3+noise(.5)*5)
save('Brush_R',83+noise(.3,18)*11+noise(.5)*5+noise(28)*4)
save('Plaster_H',128+noise(2)*20+noise(.3)*24)
r=Image.new('L',(1024,1024),104);d=ImageDraw.Draw(r)
for i in range(75):
 x=np.random.randint(10,970);y=np.random.randint(5,62);d.line((x,y,x+np.random.randint(3,52),y+np.random.randint(-4,5)),fill=np.random.randint(135,200))
r.save(p+'Edge_R.png')
for name,wh,bg,lines in [
 ('Pickup',(1500,600),'#114239',[('取 餐 处',208,200,'#fff2d4'),('P I C K   U P     →',464,86,'#fff2d4')]),
 ('Header',(2700,630),'#dedfd8',[('茶  饮  制  作  区',240,236,'#28524c'),('T E A     B A R      /      0 3',496,78,'#28524c')]),
 ('Orders',(960,480),'#142522',[('待取餐     READY',85,65,'#cfdad5'),('031   035',269,158,'#f4d49e'),('制作中    036   037',412,43,'#97c9be')]),
 ('Dial',(460,180),'#182325',[('  165 °C   ',83,85,'#ffac69')]),
 ('Water',(460,180),'#182325',[('  92 °C   ',83,85,'#97dfd2')])]:
 im=Image.new('RGB',wh,bg);d=ImageDraw.Draw(im)
 for line,y,s,c in lines:d.text((wh[0]/2,y),line,fill=c,anchor='mm',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s,index=2))
 im.save(p+name+'.png')
