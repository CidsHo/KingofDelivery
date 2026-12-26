from pathlib import Path
import os,subprocess,csv
from PIL import Image,ImageCms,ImageDraw,ImageFont
os.chdir(Path(__file__).parent)
ink='#163B40'; paper='#F7F6EF'; red='#AC4026'; mid='#456568'; tea='#174A3C'; cream='#FFF3D9'; sun='#EF995C'
a=[];t=[];assets=[]
def rect(x,y,w,h,c,r=0):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def path(d,c,w=0):
 style=f'fill="none" stroke="{c}" stroke-width="{w}"' if w else f'fill="{c}"'
 a.append(f'<path d="{d}" {style}/>')
def dot(x,y,r,c):a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def label(s,x,y,z,c=ink,b=700,anchor='middle',gap=0,f='Sans',id=''):
 key=f' id="{id}"' if id else ''
 t.append(f'<text{key} x="{x}" y="{y}" font-family="Noto {f} CJK SC" font-weight="{b}" font-size="{z}" letter-spacing="{gap}" text-anchor="{anchor}" fill="{c}">{s}</text>')
profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
def save(im,file):im.save(file,icc_profile=profile)
def emit(name,w,h,px,bg):
 stem='DSG_'+name+'_v01'
 src='Source/'+stem+'.svg'; out='Outline/'+stem+'_Outline.svg'; tex='Textures/T_KOD_'+stem+'.png'
 Path(src).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">\n<title>{stem}</title>\n<g id="Base"><rect width="{w}" height="{h}" fill="{bg}"/></g>\n<g id="Artwork">\n'+'\n'.join(a)+'</g>\n<g id="Editable_text">\n'+'\n'.join(t)+'</g>\n</svg>')
 subprocess.run(['inkscape',src,'-T','-l','-o',out],check=True)
 assert '<text' not in Path(out).read_text()
 subprocess.run(['inkscape',out,'-w',str(px),'-o',tex],check=True)
 im=Image.open(tex).convert('RGB');assert im.size==(px,round(h*px/w));save(im,tex)
 assets.append((name,src,out,tex,f'{w//10}×{h//10}',f'{px}×{im.height}'))
 a.clear();t.clear()
for num in ['1206','1205']:
 rect(0,0,10,150,'#7DB6AB')
 label(num,168,117,117,paper,700,'middle',1,id='Room_number')
 emit('Door_'+num,330,150,1056,ink)
rect(0,0,1200,292,ink)
label('12F', 60,222,200,paper,700,'start')
rect(500,78,3,151,'#81ADA6')
label('楼层导览',568,153,76,paper,700,'start',5)
label('FLOOR DIRECTORY',570,222,34,'#B3D7CE',400,'start',4)
# North is up. Map projection (300+X,1206-Y) in mm for inputs in cm.
rect(300,406,600,800,'#E1EBE7')
path('M300 456V406H900V456 M300 556V1056 M900 556V1056 M300 1156V1206H510 M690 1206H900V1156',ink,15)
for x in [300,900]:
 for y in [456,1056]:
  path(f'M{x} {y}h{(-24 if x==300 else 24)}v100H{x}',mid,5)
for x in [454,746]:
 rect(x-90,398,180,128,ink,4)
 path(f'M{x-26} 494v-66m-21 22l21-22 21 22 M{x+26} 428v66m-21-22 21 22 21-22',paper,8)
label('电梯',600,594,43)
label('LIFTS',600,636,28,mid,400,'middle',3)
path('M1050 413L1017 512L1050 491L1083 512Z',ink)
label('北 N',1050,388,36)
label('候梯厅',600,770,52,mid,400,'middle',6)
label('LIFT LOBBY',600,820,26,mid,400,'middle',3)
rect(290,848,20,120,red)
dot(365,908,34,paper);dot(365,908,24,red)
path('M330 894L310 908L330 922Z',red)
label('您在此处',158,899,43,red)
label('YOU ARE HERE',158,945,24,ink,400)
a.append(f'<path d="M411 908H600V1106H808" fill="none" stroke="{red}" stroke-width="14" stroke-dasharray="24 15"/>')
path('M810 1078L858 1106L810 1134Z',red)
rect(888,1056,38,100,red)
rect(946,1045,194,122,red,5)
label('1206',1043,1132,72,paper,id='Destination')
path('M600 1172v93m-34-34 34 34 34-34',ink,12)
label('出口',600,1340,50)
label('EXIT',600,1382,29,mid,700,'middle',4)
emit('Floor_12F',1200,1450,1440,paper)
# Custom tea emblem
def emblem(x,y,k,bg,fg,accent):
 a.append(f'<g id="Tea_emblem" transform="translate({x} {y}) scale({k})">')
 path('M-90 -9 A90 90 0 0 1 90 -9Z',accent)
 path('M-62 -9 Q-41 -44 -5 -9 M-20 -9 Q15 -74 66 -9',bg)
 path('M-108 4H108Q99 71 32 83H-32Q-99 71 -108 4M-43 94H43V107H-43Z',fg)
 path('M-79 25 Q-46 48 0 26 T79 25',bg,9)
 a.append('</g>')
emblem(252,207,1.36,tea,cream,sun)
rect(464,78,3,264,'#90AB92')
label('半日茶间',1160,235,180,cream,700,'middle',55,'Serif','Shop_name')
label('BANRI TEA',1140,337,48,cream,400,'middle',15,id='Shop_subtitle')
emit('Shop_Header',1800,420,2160,tea)
emblem(59,59,.34,cream,tea,'#CA5726')
rect(109,21,1,78,'#91A293')
label('取餐',204,69,59,tea,700,'middle',6,id='Pickup')
label('Order Pickup',201,100,20,tea,700,id='English')
emit('Pickup',300,120,1200,cream)
with open('DSG_Assets_v01.csv','w',encoding='utf-8-sig') as file:
 writer=csv.writer(file);writer.writerow(['资产','可编辑','轮廓','sRGB PNG','厘米','像素','朝向','替换项'])
 for row,face,item in zip(assets,['−X','−X','+X','−Y','−Y'],['Room_number','Room_number','Destination 与路径联动','Shop_name / Shop_subtitle','Pickup / English']):writer.writerow((*row,face,item))
imgs=[Image.open(i[3]).convert('RGB') for i in assets]
def typeface(z,b=True):
 return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',z,index=2)
def txt(x,y,s,z,b=True,c=ink):
 ImageDraw.Draw(board).text((x,y),s,font=typeface(z,b),fill=c,anchor='ls')
def paste(i,x,y,w,gray=False):
 im=imgs[i];im=im.resize((w,round(w*im.height/im.width)),Image.Resampling.LANCZOS)
 if gray:im=im.convert('L').convert('RGB')
 board.paste(im,(x,y))
for gray in [False,True]:
 board=Image.new('RGB',(1920,1360),'#DFE4E3')
 txt(80,75,'KING OF DELIVERY    /    D   SIGNS                                     OF_012    +    SH_003',23,True,mid)
 txt(80,157,'楼层导视与取餐标识',56)
 txt(1470,151,('灰度对照' if gray else '正面原色')+'    /    V01',34)
 ImageDraw.Draw(board).line((80,194,1840,194),fill=mid,width=2)
 for i,x,y,w,s in [(2,80,275,816,'01   楼层目录     /     120 × 145 cm'),(0,972,275,416,'02   房号     /     33 × 15 cm'),(1,1424,275,416,'03   编号变体     /     33 × 15 cm'),(3,972,557,868,'04   店内横牌     /     180 × 42 cm'),(4,972,852,868,'05   取餐桌牌     /     30 × 12 cm')]:
  txt(x,y-22,s,25);paste(i,x,y,w)
 txt(972,1255,'各图按版面缩放，标注为实际底板尺寸。',23,False,mid)
 if gray:board=board.convert('L').convert('RGB')
 save(board,'Preview/DSG_'+('Gray' if gray else 'Front')+'_v01.png')
board=Image.new('RGB',(460,238),'#DFE4E3')
txt(25,39,'房号缩样   /   100 × 45 px',21)
txt(145,80,'原色',16);txt(300,80,'灰度',16)
for i,y in enumerate([95,160]):
 txt(25,y+30,['1206','1205'][i],17)
 paste(i,113,y,100);paste(i,265,y,100,True)
save(board,'Preview/DSG_100px_v01.png')
