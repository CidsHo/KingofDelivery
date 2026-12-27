"""Extract original packed materials from the S03 kit for lightweight rendering."""
import bpy as b
from pathlib import Path
R=Path(__file__).resolve().parents[1]
for key in ('Bag','Ticket'):
 m=b.data.materials.get('M_CDL_'+key+'_v01')
 if not m:continue
 for n in m.node_tree.nodes:
  if n.type=='TEX_IMAGE' and n.image:
   print('PACKED',key,n.image.name,n.image.size[:],n.image.filepath,flush=True)
   p=R/'Graphics'/('S03_'+key+'.png')
   if n.image.packed_file:p.write_bytes(n.image.packed_file.data)
   else:n.image.save(filepath=str(p))
   break
