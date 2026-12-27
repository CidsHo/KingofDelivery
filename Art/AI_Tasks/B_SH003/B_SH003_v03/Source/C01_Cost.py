import csv
from collections import Counter
meshes={x['mesh']:x for x in csv.DictReader(open('C01_Catalog.csv'))}
layout=list(csv.DictReader(open('C01_Swap.csv')))
with open('C01_Cost.csv','w') as f:
 w=csv.writer(f);w.writerow(['set','objects','unique_meshes','triangles_unique','slots_unique_mesh_sum','triangles_placed','slots_placed','unique_materials'])
 for group in ['Original','Glass']:
  count=Counter(x['Part'] for x in layout if x['Set'] in ['Both',group])
  assert all(n==int(meshes[k]["instances"]) for k,n in count.items()),count
  def cost(attr,multi=1):return sum(int(meshes[m][attr])*(n if multi else 1) for m,n in count.items())
  w.writerow([group,sum(count.values()),len(count),cost('tris',0),cost('slots',0),cost('tris'),cost('slots'),len({k for m in count for k in meshes[m]['materials'].split('/')})])
