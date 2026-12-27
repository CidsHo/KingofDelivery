"""World XY in metres, north +Y. Use the same build list for plan, spreadsheet and Blender."""
from pathlib import Path
import csv,itertools
root=Path(__file__).resolve().parent
lots=[]
def add(key,kind,cx,cy,width,depth,n):
    lots.append((key,kind,cx,cy,width,depth,n))
# P02 control footprints
add('A','park',-12,-27,48,50,18)
add('B','park',29,30,32,30,22)
add('C','park',-61,29,32,28,15)
# 5 retained low buildings. S03 is asymmetrical to its door (-21,-80).
for n,(x,w,d,f) in enumerate([(-44,8,14,3),(-35,10,15,2),(-26,8,10,2),(-20,4,6,1),(-13,10,10,3)],1):
    add(['S01','S02','S04','S03','S05'][n-1],'old',x,-80-d/2,w,d,f)
# Low infill facing the street. Leave clear connections at the crossing.
for n,(x,y,w,d,f) in enumerate([(-67,-87,26,14,3),(15,-87,22,14,2),(46,-88,30,16,3),(-65,-49,31,9,2),(-49,-30,8,22,2),(-64,-4,22,7,2),(51,-45,21,14,3),(36,-10,25,10,2),(57,-9,11,14,2),(57,22,10,16,2),(-21,31,8,22,2),(100,-9,22,15,3),(102,22,24,16,2),(-115,-48,20,13,2),(-115,40,21,13,2)],1):
    add('R%02d'%n,'shop',x,y,w,d,f)
# North and west districts. Balconies face south. No high wall behind A.
for n,(x,y,w,d,f) in enumerate([(-60,91,35,16,11),(-10,119,38,17,16),(41,90,34,16,14),(-142,-27,37,16,7),(-135,23,37,16,10),(-143,96,39,16,12),(-146,-98,40,15,6),(119,-105,38,16,7)],1):
    add('H%02d'%n,'housing',x,y,w,d,f)
for n,(x,y,w,d,f) in enumerate([(111,-41,39,24,8),(138,28,33,29,12),(114,93,43,22,9)],1):
    add('W%02d'%n,'office',x,y,w,d,f)
# Lawn pockets, forecourts and passages. Coordinates are extents, not buildings.
lawns=[(-79,-40,-55,-10),(-36,16,-27,42),(-13,21,4,43),(24,-47,36,-32),(41,-35,56,-27),(-79,106,-44,124),(-37,82,-16,105),(-1,79,17,102),(23,106,56,124),(-158,-13,-126,0),(-157,10,-155,20),(-120,-23,-107,0),(-156,36,-132,47),(126,-20,149,-6),(88,-28,98,-23),(-75,-114,-52,-102),(39,-114,57,-104),(-157,75,-116,82),(92,112,129,124),(138,-92,152,-78),(-161,-85,-128,-79)]
walks=[(-85,1,69,9),(-43,-60,-38,54),(14,-60,21,9),(21,-25,69,-19),(-6,-116,1,-74),(-85,-101,69,-97),(-8,68,-2,110.5),(-79,74,61,78),(-162,1,-99,9),(83,1,159,9),(114,-27,119,45)]
# Street trees are kept out of the delivery lane.
def trees():
 import random
 r=random.Random(302)
 for y in (-77,-56,50,72,-104):
  for x in range(-79,68,7):
   if any(abs(x-k)<4 for k in (-70,0,54)) or y in (-56,-77) and abs(x)<9 or y==-77 and abs(x+21)<4:continue
   yield x,y,r.uniform(1.8,2.45)
 for x in (-103,-81,-40,18,65,87):
  for y in range(-49,51,8):
   if x==18 and y>10:continue
   if min(abs(y-z) for z in (5,-44,41))<4:continue
   yield x,y,r.uniform(1.8,2.4)
 for x,y,u,v in lawns:
  for i in range(int((u-x)*(v-y)/88)+1):
   yield r.uniform(x+1,u-1),r.uniform(y+1,v-1),r.uniform(1.2,2.9)
def bb(row):
 k,t,x,y,w,d,n=row
 return (x-w/2,y-d/2,x+w/2,y+d/2)
def overlap(a,c):
 return min(a[2],c[2])>max(a[0],c[0])+1e-6 and min(a[3],c[3])>max(a[1],c[1])+1e-6
def verify():
 assert not any(overlap(a,c) for a in lawns for c in walks)
 assert len({a[0] for a in lots})==len(lots)
 for u,v in itertools.combinations(lots,2):
  assert not overlap(bb(u),bb(v)),(u[0],v[0])
 for u in lots:
  for v in walks+lawns:
   assert not overlap(bb(u),v),(u[0],v)
  for x,y,r in trees():
   x0,y0,x1,y1=bb(u)
   assert not (x0<x<x1 and y0<y<y1),(u[0],x,y)
 for rect in [(-21.3,-79.45,.3,-78.85),(-.3,-79.45,.3,-52)]:
  assert not any(overlap(bb(row),rect) for row in lots)
  assert not any(rect[0]-.1<x<rect[2]+.1 and rect[1]-.1<y<rect[3]+.1 for x,y,r in trees())
 assert bb(lots[0])==(-36,-52,12,-2)
 assert next(bb(row) for row in lots if row[0]=='S03')==(-22,-86,-18,-80)
if __name__=='__main__':
 verify()
 with (root/'Lots.csv').open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.writer(f,lineterminator='\n')
  wr.writerow('ID Use Xmin_cm Ymin_cm Xmax_cm Ymax_cm Floors'.split())
  for u in lots:wr.writerow([u[0],u[1]]+[int(x*100) for x in bb(u)]+[u[6]])
 print(len(lots),'non-overlapping footprints and S03 street leg checked')
