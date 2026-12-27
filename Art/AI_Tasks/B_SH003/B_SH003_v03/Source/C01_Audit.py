import bpy as b,csv
from collections import Counter
from math import degrees
seen=Counter()
for o in b.context.scene.objects:
 if o.type!='MESH':continue
 g=o.users_collection[0].name
 if 'Bay120' not in o.name and not g.startswith(('08 Original','09 Glass')):continue
 seen[(o.name.split('.')[0],*(round(v*100,3) for v in o.location),round(degrees(o.rotation_euler.z)))]+=1
want=Counter()
for row in list(csv.reader(open('C01_Swap.csv')))[1:]:
 want[(row[1],*(round(float(v),3) for v in row[2:5]),round(float(row[5])))]+=1
print(sum(seen.values()),sum(want.values()),len(seen-want),len(want-seen))
assert seen==want,(seen-want,want-seen)
