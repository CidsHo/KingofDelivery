"""Centimetre handoff. All axes remain in the positive east/north/up convention."""
from pathlib import Path
import csv,json,math
from dimensions import flights,L,opening,treads
from routes import runs
R=Path(__file__).resolve().parent
def write(name,cols,rows):
 with (R/'Exchange'/name).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
def cm(*p):return [round(a*100,3) for a in p]
slots=[];slopes=[]
for n,x,y,d,z in flights:
 slots.append([n,'Ground' if z==0 else 'B1',*cm(*opening((n,x,y,d,z)),z,z+L,y-.815,y+1.358),d])
 for index,(a,b,h1,h2) in enumerate([(0,3.6,0,2.04),(3.6,5.1,2.04,2.04),(5.1,8.7,2.04,4.08),(8.7,10.2,4.08,4.08),(10.2,13.8,4.08,6.12)]):
  slopes.append([n,index+1,*cm(x+a*d,y-.815,z-h1,x+b*d,y-.815,z-h2),round(math.degrees(math.atan2(h2-h1,b-a)),4),230])
write('Openings.csv','Link Top Xmin_cm Ymin_cm Xmax_cm Ymax_cm UpperZ_cm LowerZ_cm StepAxisY_cm EscalatorAxisY_cm DirectionX',slots)
write('Slopes.csv','Link Part X1_cm Y1_cm Z1_cm X2_cm Y2_cm Z2_cm Slope_deg SuggestedWidth_cm',slopes)
camera=[]
for k,points in runs.items():
 dist=0
 for index,p in enumerate(points):
  if index:dist+=math.dist(p,points[index-1])
  camera.append([k,index,*cm(*p,p[2]+1.53,dist)])
write('Paths.csv','Camera Node X_cm Y_cm SurfaceZ_cm EyeZ_cm Walk_cm',camera)
