import csv,math
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'Checks'
def read(n):return list(csv.DictReader(open(D/(n+'.csv'),encoding='utf-8-sig')))
rows=read('Ref_P15')
with open(D/'Arrival.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('Level Route Floor_cm WaitY_cm ShaftX_cm ShaftY_cm OfficeZ_cm DeltaXY_cm'.split())
 for level,name,z in [('B1','Metro',-612),('B2','Blue',-972),('B3','Ochre',-1332),('G','South',0)]:
  start,car,office,out=[r for r in rows if r['Route']==name]
  assert float(start['Z_cm'])==float(car['Z_cm'])==z and float(office['Z_cm'])==4680
  assert float(start['Y_cm'])<float(car['Y_cm']) and float(out['Y_cm'])==-2100
  err=max(math.hypot(float(r['X_cm'])+1346,float(r['Y_cm'])+1862) for r in [car,office])
  assert err==0
  w.writerow([level,name,z,start['Y_cm'],car['X_cm'],car['Y_cm'],office['Z_cm'],err])
points=[]
for tag in ['Board','Link','Axis']:
 for r in reversed(read(tag)):
  y=float(r['Y_cm'])
  if tag=='Axis' and y>1500:continue
  x=float(r.get('X_cm',554 if tag=='Board' else 700))
  points.append((tag,x-1900,round(y-3600,4),float(r['AxisRadius_cm'])-30))
assert all(r[-1]>0 for r in points)
with open(D/'Reverse.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Leg','SiteX_cm','SiteY_cm','Reserve_cm']);w.writerows(points)
print(len(points),min(r[-1] for r in points))
