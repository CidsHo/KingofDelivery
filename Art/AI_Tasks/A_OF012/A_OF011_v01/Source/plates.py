from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv,json
R=Path(__file__).resolve().parents[1];copy=R/'Source/Copy'
data=json.loads((copy/'Data.json').read_text())
strings={a['Key']:a for a in csv.DictReader(open(copy/'Strings.csv'))}
rooms=data['rooms'];bind={}
def start(n,w,h):
 global name,layers
 name=n;layers={k:Image.new('RGBA',(w,h)) for k in ['Icon','Text','Data']};bind[n]={'pixels':[w,h],'fields':[]}
def put(key,x,y,size,maxw,lang='id'):
 t=data['floor'] if key=='floor' else rooms[key]['id'] if lang=='id' else strings[key][lang]
 layer='Data' if lang=='id' else 'Text'
 d=ImageDraw.Draw(layers[layer]);f='/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Regular' if lang=='en' else 'Bold')+'.ttc'
 while True:
  font=ImageFont.truetype(f,size,index=2)
  if d.textlength(t,font=font)<=maxw:break
  size-=1
 a,b,c,e=d.textbbox((0,0),t,font=font)
 assert x-(c-a)/2>=0 and x+(c-a)/2<=layers[layer].width and y-(e-b)/2>=0 and y+(e-b)/2<=layers[layer].height
 d.text((x-(a+c)/2,y-(b+e)/2),t,font=font,fill='#f9f6eb')
 bind[name]['fields'].append([key,lang,x,y,maxw,size,c-a,e-b,Path(f).name])
def kind(room,x,y,size,w):
 key=rooms[room]['kind'];put(key,x,y-size*.36,size,w,'zh-CN');put(key,x,y+size*.57,int(size*.56),w,'en')
def icon():return ImageDraw.Draw(layers['Icon'])
def arrow(x,y,up=False):
 pts=[(-76,0),(-5,-69),(-5,-24),(74,-24),(74,24),(-5,24),(-5,69)]
 icon().polygon([(x-v,y+u) if up else (x+u,y+v) for u,v in pts],'#f8c984')
def done():
 bind[name]['layers']=[]
 for k,i in layers.items():
  if i.getbbox():
   i.save(R/'Textures'/f'T_A11_{name}_{k}.png');bind[name]['layers'].append(k)
for key in ['Office','Studio','Meeting']:
 start(key,1056,480);put(key,528,151,311,890);kind(key,528,367,90,910);done()
start('Fork',2020,340)
for key,x in [('Studio',0),('Meeting',1010)]:
 arrow(x+127,170,bool(x));put(key,x+452,167,214,455);kind(key,x+822,167,72,324)
icon().line((1010,40,1010,300),'#7caaa5',4);done()
start('Turn',1000,260);arrow(125,130);put('Studio',445,130,190,434);kind('Studio',826,130,67,309);done()
start('Level',420,110);put('floor',210,55,114,320);done()
start('Map',1200,1450);put('floor',200,157,234,298)
put('Floor.Directory',755,114,110,684,'zh-CN');put('Floor.Directory',755,226,63,711,'en')
d=icon();d.line((60,310,1140,310),'#87b1ad',5)
d.rectangle((117,396,369,746),outline='white',width=8)
for x in (151,262):d.rectangle((x,398,x+74,432),fill='#96c2bd')
d.line([(242,687),(242,791),(1020,791),(1020,727)],'#f8c984',15);d.line((242,792,242,967),'white',11)
d.ellipse((90,595,144,649),fill='#ed8250')
for x,y in [(1020,720),(242,961),(122,702)]:d.ellipse((x-16,y-16,x+16,y+16),fill='#f8c984')
for k,x,y in [('Studio',975,611),('Meeting',384,962),('Office',584,683)]:put(k,x,y,84,207)
for i,k in enumerate(['Office','Studio','Meeting']):
 x=205+i*395;put(k,x,1132,114,335);kind(k,x,1296,61,337)
done()
(R/'Bindings.json').write_text(json.dumps({'fields':'source, language, center X/Y px, max width, em, ink width/height, font. id -> rooms[key].id except floor','layers':bind},ensure_ascii=False,indent=2))
