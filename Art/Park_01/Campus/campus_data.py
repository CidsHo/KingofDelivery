"""P01 study. Inputs in metres, Z up. CSV interchange in centimetres."""
import math,csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
LEVEL={1:0,2:6,3:10.8,4:15.6,5:20.4,**{n:round(25.2+3.6*(n-6),3) for n in range(6,24)}}
TOWERS=[('A',-60,20,36,36,18),('B',0,32,36,32,22),('C',60,20,32,36,16)]
# Ground footprints (id, centre X/Y, width, depth, heading in degrees).
SHOPS=[('S%02d'%i,x,-80-d/2,w,d,180) for i,(x,w,d) in enumerate([(-72,12,10),(-46,14,10),(-20,4,6),(18,12,10),(44,14,10),(72,10,10)],1)]
SHOPS += [('E%02d'%i,128+w/2,y,w,d,90) for i,(y,w,d) in enumerate([(-45,10,10),(-27,10,12),(-9,12,12),(9,10,10),(27,10,14),(45,10,10)],1)]
ATRIUM=(-20,-8,20,12)
CORES=[(x-3,y+4,x+3,y+8) for k,x,y,w,d,n in TOWERS]
# Illustrative shop shells, left, front, right, back. All have actual gaps toward the aisle.
PODS=[('M1-07',18,-24,26,-16),('M1-08',30,-24,42,-16),('M1-09',46,-24,58,-16),('M1-10',64,-24,78,-16),
      ('M1-01',-86,-24,-68,-16),('M1-02',-52,-24,-38,-16),('M1-03',-34,-24,-22,-16),('M1-04',-18,-24,-10,-16)]
UP=LEVEL[12]
# Room placement determined by its real source doorway, not bounding box centre.
# Code, scene, source door X/Y, yaw, world door X/Y/Z, local W/D.
ROOMS=[('S03','SH_003',3,0,180,-21,-80,0,4,6),('South','ML_001',8,0,0,0,-52,0,16,18),
       ('A12','OF_012',3,-.1,0,-60,15.9,UP,6,8),('Link','OF_011',1,8,0,-60,15.9,UP,2,8),
       ('1205','OF_001',.88,0,90,-63.1,17,UP,3,4),('1206','OF_002',.94,6,90,-56.9,17,UP,4,6),
       ('1207','OF_006',1.15,0,-90,-58.9,11.4,UP,4,6),('Pantry','OF_009',2,0,90,-61.1,10.4,UP,4,3)]
ROUTES={'036': [[(-21,-80),(0,-80),(0,-52),(0,-34),(0,-28),(-60,-28),(-60,15.9),(-60,23)],
                 [(-60,23),(-60,17),(-57,17)]],
        '037': [[(22,-24),(22,-28),(0,-28),(-60,-28),(-60,15.9),(-60,23)],
                 [(-60,23),(-60,11.4),(-59,11.4)]]}
def length(p):
 return round(sum(math.dist(a,b) for a,b in zip(p,p[1:])),3)
def world(r,x,y):
 k,id,u,v,yaw,a,b,z,w,d=r
 co=round(math.cos(math.radians(yaw)));si=round(math.sin(math.radians(yaw)))
 return (round(a+(x-u)*co-(y-v)*si,3),round(b+(x-u)*si+(y-v)*co,3))
def bounds(r):
 a,b=world(r,0,0);c,d=world(r,*r[-2:])
 return min(a,c),min(b,d),max(a,c),max(b,d)
def cm(*vals):return tuple(round(x*100) for x in vals)
def table(name,head,rows):
 with (ROOT/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  t=csv.writer(f,lineterminator='\n');t.writerow(head.split());t.writerows(rows)
def emit():
 table('Anchors','Location Room LocalDoorX_cm LocalDoorY_cm RotationZ_deg WorldDoorX_cm WorldDoorY_cm WorldDoorZ_cm WorldOriginX_cm WorldOriginY_cm WorldOriginZ_cm Width_cm Depth_cm',
       [(r[0],r[1],*cm(*r[2:4]),r[4],*cm(*r[5:8]),*cm(*world(r,0,0),*r[7:])) for r in ROOMS])
 table('Levels','Floor BaseZ_cm Rise_cm Zones',[(i,*cm(LEVEL[i],LEVEL[i+1]-LEVEL[i]),'Mall' if i<6 else '/'.join(t[0] for t in TOWERS if t[-1]>=i)) for i in range(1,max(t[-1] for t in TOWERS)+1)])
 table('Bays','Bay CentreX_cm CentreY_cm SizeX_cm SizeY_cm RotationZ_deg Type',[(k,*cm(x,y,w,d),n,('SH_003' if k=='S03' else 'Reserved')) for k,x,y,w,d,n in SHOPS]+[(k,*cm((x+u)/2,(y+v)/2,u-x,v-y),0,'Pilot' if k=='M1-07' else 'Reserved') for k,x,y,u,v in PODS])
 table('Routes','Trial Floor Point X_cm Y_cm Z_cm Segment_cm',[(key,n,i,*cm(x,y,LEVEL[n],math.dist(p[i-1],p[i]) if i else 0)) for key,parts in ROUTES.items() for n,p in zip([1,12],parts) for i,(x,y) in enumerate(p)])
 def overlap(a,b):
  return min(a[2],b[2])-max(a[0],b[0])>1e-6 and min(a[3],b[3])-max(a[1],b[1])>1e-6
 checks=[]
 def check(label,cond):
  if not cond: raise RuntimeError(label)
  checks.append('PASS  '+label)
 check('A 12F elevation 4680 cm',cm(UP)==(4680,))
 check('A lift landing vertically aligned',len(set([p[0][-1] for p in ROUTES.values()]+[p[1][0] for p in ROUTES.values()]))==1)
 check('No overlap between room clear interior rectangles on A 12F',not any(overlap(bounds(a),bounds(b)) for i,a in enumerate(ROOMS) for b in ROOMS[i+1:] if a[7]==b[7]==UP))
 check('Hall south outer edge equals corridor north anchor',world(ROOMS[2],3,-.1)==world(ROOMS[3],1,8))
 check('Room thresholds across 10 cm walls',all(math.isclose(math.dist(world(ROOMS[i],u,v),r[5:7]),.1) for r,(i,u,v) in zip(ROOMS[4:],[(2,0,1),(2,6,1),(3,2,3.5),(3,0,2.5)])))
 check('Entry and street tea shop fit reserved site',bounds(ROOMS[1])==(-8,-52,8,-34) and bounds(ROOMS[0])==(-22,-86,-18,-80))
 check('Tower footprints clear of atrium and each other',all(not overlap((x-w/2,y-d/2,x+w/2,y+d/2),ATRIUM) for k,x,y,w,d,n in TOWERS) and all(x+w/2<X-W/2 for (_,x,_,w,_,_),(_,X,_,W,_,_) in zip(TOWERS,TOWERS[1:])))
 for key,(p,q) in ROUTES.items():
  # 60 cm disk vs commercial-unit rectangles, excluding the source stall; no UE or physics assumptions.
  def pad(box):return (box[0]-.3,box[1]-.3,box[2]+.3,box[3]+.3)
  check(key+' 1F centreline outside other shop reservations (30 cm clearance)',not any(overlap(pad((min(a,x),min(b,y),max(a,x),max(b,y))),box) for (a,b),(x,y) in zip(p,p[1:]) for id,*box in PODS if not (key=='037' and id=='M1-07')))
  checks.append('%s: street + mall %.1f m, office %.1f m, vertical %.1f m (separate)'%(key,length(p),length(q),UP))
 (ROOT/'Checks.txt').write_text('\n'.join(checks)+'\n',encoding='utf8')
if __name__=='__main__':emit()
