from pathlib import Path
import csv,json,os,re,subprocess,html
from PIL import Image,ImageCms,ImageDraw,ImageFont
os.chdir(Path(__file__).parent)
art=Path('../../..')
def rows(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
copy={r['Key']:(r['zh-CN'],r['en']) for r in rows(art/'Bilingual/Strings.csv')+rows('Add.csv')}
copy['dir.pantry']=json.loads((art/'Park_06/Strings.json').read_text())['dir.pantry']
data=json.loads((art/'Bilingual/Data.json').read_text())
rooms=data['rooms']
ink='#123D39'; ivory='#FFF9E6'; gold='#F6C572'; mint='#8FCDBA'
profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
def save(im,p):im.save(p,icc_profile=profile)
for d in ('SVG','Layers','Proof'):Path(d).mkdir(exist_ok=True)
index=[];bound=[];proof={}
def rect(x,y,w,h,c,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>'
def line(d,w=12,c=ivory):return f'<path d="{d}" stroke="{c}" fill="none" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def dot(x,y,r,c=ivory):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def group(content,x,y,k=1,rot=0):return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">{content}</g>'
def arrow(x,y,k,angle):return group(line('M80 0H-80M-15 -65L-80 0L-15 65',26,gold),x,y,k,angle)
def begin(n,w,h,px,c=ink):
 global name,W,H,P,L
 name=n;W=w;H=h;P=px;L={'Base':rect(0,0,w,h,c)}
def text(layer,key,s,x,y,z,width,color=ivory,face='Sans',weight=700):
 assert s
 L[layer]=f'<text x="{x}" y="{y}" font-size="{z}" font-family="Noto {face} CJK SC" font-weight="{weight}" fill="{color}" text-anchor="middle">{html.escape(s)}</text>'
 bound.append([name,layer,key,s,x,y,width,z,face,weight])
def pair(key,x,y,z,ey,ez,w,color=ivory,suffix='',face='Sans'):
 zh,en=copy[key]
 text('Zh'+suffix,key,zh,x,y,z,w,color,face)
 text('En'+suffix,key,en,x,ey,ez,w,color,'Sans',400)
def number(kind,x,y,z,w):
 text('Number'+kind,'Room.DisplayId / rooms.'+kind+'.id',rooms[kind]['id'],x,y,z,w)
def emit():
 src=f'SVG/DSG_{name}_v02.svg'
 Path(src).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'+''.join(f'<g id="{k}" inkscape:groupmode="layer" inkscape:label="{k}">{v}</g>\n' for k,v in L.items())+'</svg>')
 paths={k:f'Layers/T_KOD_DSG_{name}_{k}_v02.png' for k in L}
 actions='export-area-page;export-id-only;export-width:'+str(P)+';'+''.join(f'export-id:{k};export-filename:{p};export-do;' for k,p in paths.items())
 if os.environ.get('ONLY',name)==name or not all(Path(p).exists() for p in paths.values()):subprocess.run(['inkscape',src,'--actions='+actions],check=True,stderr=subprocess.DEVNULL)
 im=Image.new('RGBA',(P,round(P*H/W)))
 for k,p in paths.items():
  layer=Image.open(p).convert('RGBA')
  assert layer.size==im.size and layer.getbbox(),(p,layer.size)
  if k!='Base':assert layer.getextrema()[3][0]==0
  save(layer,p);index.append([name,W,H,P,im.height,k,src,p])
 for mode in ['Blank','Bilingual']:
  for k,p in paths.items():
   if ('<text ' in L[k])==(mode=='Bilingual'):im.alpha_composite(Image.open(p))
  result=im.convert('RGB')
  save(result,f'Proof/{name}_{mode}.png');proof[name,mode]=result
lift=line('M-121 -125H121V125H-121Z',17)+''.join(dot(x,-48,23)+rect(x-22,-10,44,90,ivory,8) for x in [-46,46])
for n,angle in [('West',0),('North',180)]:
 begin(n,2560,682,2560)
 L['Lift']=group(lift,2090 if not angle else 470,341,1.43)
 L['Arrow']=arrow(460 if not angle else 2100,341,2.65,angle)
 pair('Route.TowerA',1280,352,340,567,178,920)
 emit()
begin('Fork',2000,340,3000)
L['Base']+=rect(45,168,1910,4,'#59827A')
for i,kind in enumerate(['Studio','Meeting']):
 offset=i*170
 L['Arrow'+kind]=arrow(148,85+offset,.68,90*i)
 number(kind,522,137+offset,146,510)
 pair(rooms[kind]['kind'],1360,80+offset,78,143+offset,53,1040,suffix=kind)
emit()
begin('End',1440,320,2160)
L['Arrow']=arrow(164,160,1.18,0)
number('Studio',601,245,229,600)
pair('Room.Studio',1150,150,90,241,66,532)
emit()
desk=line('M-60 6H60M-50 10V52M50 10V52M0 3V-12M-38 -57H38V-15H-38Z',10)
table=rect(-50,-22,100,44,ivory,19)+''.join(dot(x,y,11) for x,y in [(0,-45),(0,45),(-37,45),(-37,-45),(37,-45),(37,45)])
cup=line('M-46 -38H25V-7Q25 41 -10 41Q-46 41 -46 -7ZM26 -30H43Q70 -3 24 7M-52 55H42',10)
for kind,icon in [('Office',desk),('Studio',desk+line('M-23 -29L-5 -45',6)),('Meeting',table)]:
 begin('Door'+kind,330,150,1056)
 L['Base']+=rect(0,0,7,150,mint)
 L['Symbol']=group(icon,52,75,.53)
 number(kind,204,109,93,232)
 emit()
for kind,icon in [('Office',desk),('Studio',desk+line('M-23 -29L-5 -45',6)),('Meeting',table),('Pantry',cup)]:
 begin(kind,330,80,1056)
 L['Symbol']=group(icon,47,40,.40)
 pair(rooms[kind]['kind'] if kind!='Pantry' else 'dir.pantry',197,38,34,66,23,243)
 emit()
for state in ['Free','Busy']:
 begin(state,220,60,880)
 L['State']=group((line('M-30 2L-8 25L34 -24',15,mint) if state=='Free' else dot(0,0,44,gold)+rect(-28,-7,56,14,ink,3)),35,30,.44)
 pair('Meeting.'+state,135,29,26,50,18,146)
 emit()
logo=re.search(r'<g id="Tea_emblem".*?</g>',Path('../D_Signs_v01/Source/DSG_Shop_Header_v01.svg').read_text(),re.S)[0]
begin('Shop',1800,420,2160,'#174A3C')
L['Base']+=rect(464,78,3,264,'#90AB92')
L['Emblem']=logo
pair('Store.DisplayName',1130,226,191,341,80,1120,'#FFF3D9',face='Serif')
emit()
begin('Pickup',300,120,1200,'#FFF3D9')
L['Base']+=rect(109,20,1,80,'#91A293')
L['HandCup']=line('M39 30H78L74 62H43ZM36 29H81M59 28L65 15H76',4,ink)+rect(46,41,25,15,'#BD522F',3)+line('M17 76H32L48 70H64Q74 71 68 79L51 82M68 79L91 68Q101 67 97 76L68 96H17',4,ink)
pair('Action.Pickup',202,67,58,99,20,177,ink)
emit()
# P04 plan. 0.5 mm per scene cm, world north at top.
begin('Directory',1200,1450,1440,'#F5F2E7')
L['Base']+=rect(0,0,1200,240,ink)+rect(60,290,1080,1090,'#DCE6DF')
# X = 820 + .5 * Xworld, Y = -575 - .5 * Yworld
L['Plan']=line('M70 425H370V825H1120V925H270V1225H170V925H70V425',16,ink)+line('M370 825V525H1120V825M555 525V825M735 525V825M920 525V825M270 970H488V1225H270',6,'#87A69D')
L['Lift']=''.join(rect(x-45,416,90,84,ink,4)+group(line('M-17 21V-20M-31 -5L-17 -20L-3 -5M17 -21V20M3 5L17 20L31 5',6),x,458) for x in [147,293])
L['Here']=dot(320,782,31,ivory)+dot(320,782,21,'#AC4026')
L['Route']=line('M320 824V875H1040',11,'#AC4026')
L['Arrow']=group(arrow(0,0,.25,90).replace(gold,'#AC4026'),1073,862)
L['Destination']=rect(1048,811,50,23,'#AC4026')
L['North']=line('M1040 463V350M1007 395L1040 350L1073 395',12,ink)
L['OfficeDoor']=rect(61,750,18,50,mint)
L['MeetingDoor']=rect(261,1030,18,50,mint)
text('NumberFloor','floor',data['floor'],182,180,160,310)
pair('Floor.Directory',740,119,84,196,52,680)
L['Base']+=rect(925,530,190,284,'#F2CEAA')
text('NumberStudio','Room.DisplayId / rooms.Studio.id',rooms['Studio']['id'],1020,705,64,172,ink)
emit()
from report import report
report(index,bound,proof,save)
