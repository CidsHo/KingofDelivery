import json,math,csv
from pathlib import Path
from shapely.geometry import box,MultiPoint,LineString,Point
from shapely.affinity import rotate
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];D=R/'Checks'
data,moving,pivots=json.loads((D/'Geometry.json').read_text())
fixed={k:box(a,b,d,e) for k,(a,b,c,d,e,f) in data.items() if d>a and e>b}
def write(n,cols,t):
 with (D/(n+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(cols.split());w.writerows(t)
def shape(room,part,a):return rotate(MultiPoint(moving[room][part]).convex_hull,a,origin=pivots[room][:2])
def nearest(poly,items):
 return min((round(poly.distance(v),4),k) for k,v in items.items())
doors={'Studio':(506,-2800,0),'Meeting':(-1100,-3260,-90),'Pantry':(-1300,-3360,90)}
sweep=[];routes=[];paths={'Studio':[(-1200,-2100),(-1200,-2900),(506,-2900),(506,-2760)],'Meeting':[(-1200,-2100),(-1200,-3260),(-1060,-3260)],'Pantry':[(-1200,-2100),(-1200,-3360),(-1340,-3360)]}
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 740" width="1440" height="740"><rect width="100%" height="100%" fill="#f6f5f0"/><g font-family="DejaVu Sans" fill="#173a41"><text x="44" y="55" font-size="27" font-weight="bold">A11    /    DOOR SWEEP     •     12F</text><text x="1390" y="54" font-size="18" text-anchor="end">P04-B    /    cm    /    +Y ↑</text>''']
for i,(room,(cx,cy,rot)) in enumerate(doors.items()):
 p=pivots[room][:2];near={k:o for k,o in fixed.items() if o.distance(Point(*p))<120}
 for a in range(91):
  leaf=shape(room,'Leaf',a);handle=shape(room,'Lever',a)
  sweep.append([room,a,*nearest(leaf,near),*nearest(handle,near),round(handle.centroid.x,3),round(handle.centroid.y,3)])
 for a in (0,45,90):
  objs=dict(fixed)
  for key in doors:
   for part in moving[key]:objs[key+part]=shape(key,part,a if key==room else 0)
  for j,(u,v) in enumerate(zip(paths[room],paths[room][1:])):
   dist,name=nearest(LineString([u,v]),objs)
   routes.append([room,a,j+1,*u,*v,dist,round(dist-30,3),name,'PASS' if dist>=30 else 'BLOCK'])
 ox=38+i*470;oy=144
 svg.append(f'<g transform="translate({ox},{oy})"><text y="-23" font-size="24" font-weight="bold">{room.upper()}</text><rect width="425" height="425" rx="6" fill="white"/>')
 region=box(cx-85,cy-85,cx+85,cy+85)
 if i==0:region=box(cx-85,cy-55,cx+85,cy+115)
 if i==1:region=box(cx-55,cy-85,cx+115,cy+85)
 if i==2:region=box(cx-115,cy-85,cx+55,cy+85)
 def xy(x,y):return ((x-region.bounds[0])*2.5,(region.bounds[3]-y)*2.5)
 def poly(o,col,alpha=1):
  g=o.intersection(region)
  if g.is_empty:return
  if g.geom_type=='MultiPolygon':
   for part in g.geoms:poly(part,col,alpha)
  if g.geom_type!='Polygon':return
  pts=' '.join('%.2f,%.2f'%xy(x,y) for x,y in g.exterior.coords)
  svg.append(f'<polygon points="{pts}" fill="{col}" opacity="{alpha}"/>')
 for g in near.values():poly(g,'#31454a')
 poly(LineString(paths[room][-2:]).buffer(30),'#cce9e4')
 poly(unary_union([shape(room,'Leaf',a) for a in range(91)]),'#307e86',.1)
 poly(unary_union([shape(room,'Lever',a) for a in range(91)]),'#ee924f',.7)
 for a in [0,45,90]:
  poly(shape(room,'Leaf',a),'#166c73');poly(shape(room,'Lever',a),'#c44d18')
 x,y=xy(*p)
 m=[r for r in sweep if r[0]==room]
 svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#e24121"/><text y="462" font-size="16">Pivot   {p[0]:.1f}, {p[1]:.1f}</text><text y="490" font-size="16">Min. gap    leaf {min(r[2] for r in m):.2f}    /    lever {min(r[4] for r in m):.2f}</text></g>')
svg.append('''<path stroke="#166c73" stroke-width="10" d="M40 691h46"/><text x="102" y="697" font-size="18">0°   45°   90°</text><path stroke="#ee924f" stroke-width="10" d="M306 691h46"/><text x="368" y="697" font-size="18">Lever sweep</text><path stroke="#b3ded8" stroke-width="10" d="M610 691h46"/><text x="670" y="697" font-size="18">Ø 60 path</text><text x="1390" y="697" font-size="16" text-anchor="end">1° samples   /   projected envelopes</text></g></svg>''')
(R/'Previews/A_OF011_v01_Sweep.svg').write_text(''.join(svg))
write('Sweep','Door Angle LeafGap LeafNearest LeverGap LeverNearest LeverX LeverY',sweep)
write('Routes','Door Angle Segment X1 Y1 X2 Y2 CenterDistance Surplus Nearest Result',routes)
for name in doors:
 print(name,min((r[2:6] for r in sweep if r[0]==name)),min((r[4:6] for r in sweep if r[0]==name)))
print([r for r in routes if r[1]==90])
