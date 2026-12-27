from pathlib import Path
import zipfile,csv,json,re,subprocess,shutil,math,random,numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[1];A=R.parents[2];L=R/'Layers';V=R/'Source'/'SVG';V.mkdir(exist_ok=True)
Z=zipfile.ZipFile(A/'Bilingual/KOD_B01_kit.zip')
def read(k):return Z.read('Bilingual_01/'+k)
db=json.loads((A/'Bilingual/Data.json').read_text())
words={r['Key']:r for r in csv.DictReader(open(A/'Bilingual/Strings.csv',encoding='utf-8-sig'))}
logo=(A/'AI_Tasks/D_Signs/D_Signs_v01/Source/DSG_Shop_Header_v01.svg').read_text()
group=re.search(r'<g id="Tea_emblem".*?</g>',logo,re.S)[0]
(V/'Tea_emblem.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="88 52 328 328">'+group+'</svg>')
for k in ['Bag','Film','Tea','Ticket']:
 svg=read('Source/SVG/'+k+'.svg').decode()
 for path in re.findall(' d="([^"]+)"',group):assert path in svg
 assert '<text' not in svg
 (V/(k+'_N01.svg')).write_text(svg)
 (L/(k+'_N01.png')).write_bytes(read('Textures/'+k+'.png'))
 src=k if k!='Ticket' else 'Ticket_Shop'
 for ext in ['svg','png']:
  blob=read('Layers/dual/'+src+'_Text.'+ext)
  if k=='Ticket':assert blob==read('Layers/dual/Ticket_Alternate_Text.'+ext)
  if ext=='svg':
   for item,lang,t in re.findall('<text data-key="(.*?)" data-lang="(.*?)" [^>]+>([^<]+)',blob.decode()):assert words[item][lang]==t,(item,t)
  ((V if ext=='svg' else L)/(k+'_Text.'+ext)).write_bytes(blob)
 if k!='Ticket':
  for layer in ['Text','N01']:
   name=k+'_'+layer
   subprocess.run(['inkscape',str(V/(name+'.svg')),'-w',str(Image.open(L/(name+'.png')).width//2),'-o',str(L/(name+'_Lite.png'))],check=True)
links={}
for code,rec in db['orders'].items():
 n=rec['id'];room=db['rooms'][rec['room']]['id']
 for dest in [room,'09'+room[2:]]:
  base='Ticket_'+code;tag='Ticket_'+n+'_'+dest+'_Data'
  blob=read('Layers/dual/'+base+'_Data.svg').decode().replace('>'+room+'<','>'+dest+'<')
  assert '>'+n+'<' in blob and '>'+dest+'<' in blob
  (V/(tag+'.svg')).write_text(blob)
  (L/(tag+'.png')).write_bytes(read('Layers/dual/'+base+'_Data.png') if dest==room else (A/'Park_13/Floors/Data'/(base+'_'+dest+'.png')).read_bytes())
  links[n+'_'+dest]=dict(display=n,room=dest,roomKey=rec['room'],text='Ticket_Text.png',data=tag+'.png',base='Ticket_N01.png',orderKey=code,items=rec['items'],note=rec['note'],mode='Bag' if n=='036' else 'Tray',receipt='attached' if n=='036' else 'counter')
(R/'Bindings.json').write_text(json.dumps(links,indent=2,ensure_ascii=False))
with open(R/'Checks/Fields.csv','w',encoding='utf-8-sig') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow('Surface Variant Layer Key Language Value X Y Width Height Font_px'.split())
 for row in csv.reader(open(A/'Bilingual/Proof.csv',encoding='utf-8-sig')):
  if row[0] in ['Ticket','Bag','Film','Tea']:w.writerow(row)
# Procedural grain, normal and roughness maps in linear space.
rng=np.random.default_rng(36)
for k,c in [('Kraft',[204,151,99]),('Pulp',[189,166,135])]:
 a=rng.normal(0,10 if k=='Kraft' else 17,(512,512,1))
 Image.fromarray(np.clip(a+c,0,255).astype('uint8')).save(L/(k+'_Lite.png'))
H,W=512,1024;y,x=np.mgrid[:H,:W];h=np.zeros_like(x,dtype=float);random.seed(36)
for i in range(98):
 u=random.randrange(260,765);v=random.randrange(32,242)
 if 425<u<600 and v>115:continue
 a=random.uniform(1,3);q=np.maximum(0,1-((x-u)/a)**2-((y-v)/(1.3*a))**2);h+=a*.5*np.sqrt(q)
dy,dx=np.gradient(h);p=np.stack([-dx,dy,np.ones_like(dx)],2);p/=np.linalg.norm(p,axis=2)[:,:,None]
Image.fromarray((127.5+127.5*p).round().astype('uint8')).save(L/'Dew_GL_N.png')
Image.fromarray(np.where(h>0,28,66).astype('uint8')).save(L/'Dew_R.png')
