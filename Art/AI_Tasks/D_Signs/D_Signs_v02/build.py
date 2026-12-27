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
 subprocess.run(['inkscape',src,'--actions='+actions],check=True,stderr=subprocess.DEVNULL)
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
from report import report
report(index,bound,proof,save)
