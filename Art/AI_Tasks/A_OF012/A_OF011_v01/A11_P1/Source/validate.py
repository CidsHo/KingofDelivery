import bpy as b
from pathlib import Path
import csv
D=b.data;S=b.context.scene;R=Path(__file__).resolve().parents[1];tag=Path(D.filepath).stem
if tag=='A12_Kit':
 o=D.objects['Door'];assert (o.location.x-3.32)**2+(o.location.y+29.61)**2<1e-8
 print('P04 camera',o.location[:],o.data.lens)
else:
 im=[i for i in D.images if i.source=='FILE']
 for i in im:
  path=Path(b.path.abspath(i.filepath))
  assert i.filepath.startswith('//') and i.packed_file and bytes(i.packed_file.data)==path.read_bytes(),i.name
 with open(R/'Checks'/(tag+'_Maps.csv'),'w',encoding='utf-8-sig') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['Image','ColorSpace','RelativePath','EmbeddedBytesMatch'])
  for i in im:w.writerow([i.name,i.colorspace_settings.name,i.filepath,'PASS'])
 print(tag,len(im),'images match')
