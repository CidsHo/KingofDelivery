from pathlib import Path
import subprocess,json,csv
from PIL import Image
R=Path(__file__).resolve().parents[1]
with open(R/'Checks/TicketRect.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Variant Field Value X Y Width Height InkBounds'.split())
 for key,d in json.loads((R/'Bindings.json').read_text()).items():
  a=Image.open(R/'Layers'/d['data']).getchannel('A')
  assert a.size==(700,1100)
  for field,x,y,width,height,yl,yh in [('display',218,188,433,181,0,390),('room',398,411,244,158,390,1100)]:
   l,t,r,b=a.crop((0,yl,700,yh)).getbbox();t+=yl;b+=yl
   assert l>=x and r<=x+width and t>=y and b<=y+height,(key,l,t,r,b)
   w.writerow([key,field,d[field],x,y,width,height,f'{l} {t} {r} {b}'])
def page(title,items,h):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2160" height="{h}"><rect width="100%" height="100%" fill="#f6f2e9"/><g font-family="Noto Sans CJK SC" fill="#183e3c"><text x="48" y="78" font-size="45" font-weight="bold">半日茶间　/　{title}</text><text x="2110" y="75" text-anchor="end" font-size="30">KING OF DELIVERY　 /　 C　 02</text>'
 for x,y,width,height,cap,paths in items:
  s+=f'<path d="M{x} {y-55}h{width}" stroke="#cb6c46" stroke-width="3"/><text x="{x}" y="{y-14}" font-size="29">{cap}</text>'
  for p in paths:s+=f'<image x="{x}" y="{y}" width="{width}" height="{height}" xlink:href="../{p}.png"/>'
 src=R/'Source'/(title.split()[0]+'.svg');src.write_text(s+'</g></svg>')
 subprocess.run(['inkscape',str(src),'-o',str(R/'Preview'/('CDL_v02_'+src.stem+'.png'))],check=True)
p='Preview/CDL_v02_'
rows=[(48+1044*j,190,1020,646,cap,[p+k]) for j,(k,cap) in enumerate([('Blank','N01　/　无字底板'),('Hero','B01　/　双语包装')])]
for j,k in enumerate(['','036_1206','037_1207','036_0906','037_0907']):
 rows.append((48+j*417,940,396,622,k.replace('_','　→　') or 'N01　/　700 × 1100',['Layers/Ticket_N01']+(['Layers/Ticket_Text','Layers/Ticket_'+k+'_Data'] if k else [])))
page('Proof　双语包装与票签',rows,1610)
page('LOD　同机位距离对照',[(48+1044*j,190+730*i,1020,646,f'{k}　 /　 {d} m　 ·　50 mm',[p+k+str(d)+'m']) for j,k in enumerate(['Near','Lite']) for i,d in enumerate([1,3,6])],2340)
