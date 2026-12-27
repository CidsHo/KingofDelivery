"""Recompose the independent order-number layer using the checked-in B01 type template."""
from pathlib import Path
import json,subprocess
R=Path(__file__).resolve().parent
B=R.parents[1]/'Bilingual_01'
source=json.loads((B/'Copy/Data.json').read_text())
orders={}
for alias in ('Shop','Alternate'):
 item=source['orders'][alias]
 code=item['id']
 orders[code]=dict(display=code,destination=source['rooms'][item['room']]['id'],layer=alias,mode='Bag' if alias=='Shop' else 'Tray')
(R/'Orders.json').write_text(json.dumps(orders,indent=2)+'\n')
template=(B/'Layers/dual/Orders_Data.svg').read_text()
assert template.count('>036<')==1
src=R/'Orders_037_Data.svg'
src.write_text(template.replace('>036<','>'+source['orders']['Alternate']['id']+'<'))
subprocess.run(['inkscape',str(src),'--export-filename='+str(src.with_suffix('.png')),'--export-overwrite','--export-background-opacity=0'],check=True)
