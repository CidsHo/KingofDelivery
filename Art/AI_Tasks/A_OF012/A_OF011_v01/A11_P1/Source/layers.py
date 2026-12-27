from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import csv,json
R=Path(__file__).resolve().parents[1];A=R.parents[3];B=A/'Bilingual'
data=json.loads((B/'Data.json').read_text());cfg=json.loads((A/'Park_04/Floor/Tenants.json').read_text())
st={r['Key']:[r['zh-CN'],r['en']] for r in csv.DictReader(open(B/'Strings.csv',encoding='utf-8-sig'))}
proof=[]
white='#fff9e7';gold='#f1bd68';mint='#83b7aa';dark='#153f40';bindings={}
def start(k,w,h,keys):
 global im,key
 key=k;im={l:Image.new('RGBA',(w,h),dark if l=='N01' else (0,0,0,0)) for l in ('N01','Text','Data')}
 bindings[k]=dict(keys=keys,size=[w,h],layers=[])
def save():
 for l,I in im.items():
  if not I.getbbox():continue
  fn=f'T_A11_{key}_{l}_v01.png';I.save(R/'Textures'/fn);bindings[key]['layers'].append(fn)
def draw(l='N01'):return ImageDraw.Draw(im[l])
def txt(l,x,y,t,n,c=white,anchor='mm',bold=True):
 f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if bold else 'Regular')+'.ttc',n,index=2)
 rect=draw(l).textbbox((x,y),t,font=f,anchor=anchor)
 ok=rect[0]>=0 and rect[1]>=0 and rect[2]<=im[l].width and rect[3]<=im[l].height
 lang='data' if l=='Data' else ('en' if t.isascii() else 'zh-CN')
 proof.append([key,l,t,lang,n,anchor,*rect,'OK' if ok else 'CHECK'])
 draw(l).text((x,y),t,font=f,anchor=anchor,fill=c)
def kind(x,y,k,n):
 txt('Text',x,y,st[k][0],n,white,'lm');txt('Text',x,y+n,st[k][1],int(n*.64),mint,'lm',False)
def arrow(x,y,up=False):
 p=[(-65,0),(-5,-61),(13,-43),(-17,-13),(66,-13),(66,13),(-17,13),(13,43),(-5,61)]
 if 'Arrow' not in im:im['Arrow']=Image.new('RGBA',im['N01'].size)
 draw('Arrow').polygon([(x-y1,y+x1) if up else (x+x1,y+y1) for x1,y1 in p],gold)
rooms=data['rooms']
def num(k):return rooms[k]['id']
for k in ['Office','Studio','Meeting']:
 start(k,1056,480,['rooms.'+k+'.id',rooms[k]['kind']])
 draw().rectangle((0,0,24,480),gold);draw().line((63,305,995,305),mint,4)
 txt('Data',527,148,num(k),306)
 txt('Text',66,382,st[rooms[k]['kind']][0],78,white,'lm')
 txt('Text',982,384,st[rooms[k]['kind']][1],59,mint,'rm',False);save()
start('Fork',1600,640,['rooms.Studio.id','Room.Studio','rooms.Meeting.id','Room.Meeting','P04 left / straight'])
for j,k in enumerate(['Studio','Meeting']):
 y=160+j*320;arrow(145,y,j);txt('Data',562,y-14,num(k),219);kind(940,y-50,rooms[k]['kind'],95)
draw().line((74,320,1526,320),mint,4);save()
start('Turn',1000,340,['rooms.Studio.id','Room.Studio']);arrow(110,170);txt('Data',409,165,num('Studio'),173);kind(647,120,'Room.Studio',62);save()
start('Level',480,160,['floor']);txt('Data',240,73,data['floor']+'F',146,gold);save()
start('Directory',1200,1450,['floor','Floor.Directory']+['rooms.'+k+'.id' for k in ('Office','Studio','Meeting')]+['Room.Office','Room.Studio','Room.Meeting','Tenants.route036'])
txt('Data',214,130,data['floor']+'F',180,gold);kind(500,90,'Floor.Directory',79)
draw().line((66,269,1134,269),mint,3)
# P04 north up, 0.49 px/cm
def xy(x,y):return (225+(x+1200)*.49,393+(-2100-y)*.49)
def line(points,w,c):draw().line([xy(*p) for p in points],c,w,joint='curve')
draw().rectangle((*xy(-1500,-2000),*xy(-900,-2800)),'#306262')
line([(-1200,-2800),(-1200,-3580)],80,'#306262');line([(-1200,-2900),(575,-2900)],80,'#306262')
line(cfg['route036'],12,gold);line([(-1200,-2900),(-1200,-3260),(-1100,-3260)],9,mint)
for x,y in cfg['lifts']:
 a,b=xy(x,y);draw().rectangle((a-42,b-16,a+42,b+9),white)
for i,(k,coord) in enumerate(zip(['Office','Studio','Meeting'],['05','06','07'])):
 a,b=xy(*cfg['fixedRooms'][coord]);draw().ellipse((a-14,b-14,a+14,b+14),gold)
 txt('Data',a+[119,-76,101][i],b-52,num(k),57)
 x=70+i*380;txt('Data',x,1180,num(k),82,gold,'lm');kind(x,1300,rooms[k]['kind'],53)
draw().line((66,1110,1134,1110),mint,3);save()
(R/'Bindings.json').write_text(json.dumps(bindings,ensure_ascii=False,indent=2))
for code in cfg['ids']:
 start('Bay'+code,948,464,['Tenants.level','Tenants.ids.'+code]);txt('Data',474,207,str(cfg['level'])+code,296);save()
(R/'Bindings.json').write_text(json.dumps(bindings,ensure_ascii=False,indent=2))

with open(R/'Checks/Proof.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,lineterminator='\n');w.writerow('Panel Layer String Language Size Anchor Left Top Right Bottom Bounds'.split());w.writerows(proof)
