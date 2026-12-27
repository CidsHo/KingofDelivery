"""Curated walks in world metres. Vertical lift cuts are encoded by coincident XY, different Z."""
import json,math
from pathlib import Path
from design import *
R=Path(__file__).resolve().parent
def prev(p):return json.loads((R.parent/p).read_text())
walk=prev('Park_14/Walks.json')
cfg=prev('Park_14/Routes.json')
pickup=prev('Park_13/Journeys.json')['S03-036']
def line(z,*pts):return [[a,c,z] for a,c in pts]
def floor(z,*pts):return line(z,*pts,(-13.46,-18.62))
def station(k):
 p=walk[k][::-1]
 return p[:1+p.index([-18.72,2.35,M])]
def up(f):
 n,x,d,y,t,z,c,r,h,l=f
 a=[[round((u+v)/2,4),q,round(H,4)] for u,v,q,H in halfsteps(f)]
 a[c:c]=line(round(z-c*h,4),(x+d*(c*r+l*.5),y),(x+d*(c*r+l*.5),t))
 return a[::-1]
office=pickup['to']+line(46.8,(5.06,-26.74),(3.26,-26.74),(3.26,-27.04))
via=floor(M,(-18.72,-22.13),(-13.46,-22.13))
east=line(M,(-18.72,-4.2),(-3.51,-4.2))
tail=floor(M,(-3.51,-23.97),(-13.46,-23.97))
g=floor(0,(5.5,-40),(-12,-40),(-12,-21),(-13.46,-21))
across=line(0,(6.713,-24.5),(5.5,-24.5))+g
over=line(0,(-1.52,-4.65),(-1.52,-9.75),(6.713,-9.75))+across
rear=line(M,(-10.89,-43.8),(-10.89,-38.15),(-3.51,-38.15))+tail
b2=floor(P,(-4.72,-47.3),(-4.72,-24.17),(-13.46,-24.17))
b3=floor(Q,(-4.72,-47.3),(-4.72,-24.17),(-13.46,-24.17))
stairsup=line(Q,(-13.46,-18.62),(-13.46,-23.97),(-17.39,-23.97),(-17.39,-41.05),(-11.15,-41.05),(-11.15,-45.9))+up(stairs[2])+line(P,(-11.15,-43.8),(-11.15,-45.9))+up(stairs[1])
runs={
 'Metro':station('A')+via+office,
 'EastPlatform':station('B')+east+tail+office,
 'Retail':station('B')+east+line(M,(-3.51,-23.97),(2.036,-23.97),(2.036,-20.2))+line(0,(2.036,-20.2),(2.036,-25.2),(5.5,-25.2))+g+office,
 'ConcourseStair':station('A')+east+line(M,(-3.51,-6.75))+up(stairs[0])+over+office,
 'Coffee':station('A')+line(M,(-18.72,-9.54),(-3.51,-9.54))+tail+office,
 'South':pickup['from']+office,
 'North':line(0,(-12,-1),(-12,-3.5),(-8.1,-3.5),(-8.1,-9.75),(6.713,-9.75))+across+office,
 'East':line(0,(13,-10),(6.713,-10))+across+office,
 'West':line(0,(-37,-10),(6.713,-10))+across+office,
 'Blue':b2+office,'Ochre':b3+office,
 'Fire':stairsup+rear+office,
 'Loggia':b2+line(D,(-13.46,-18.62),(-13.46,-21.5),(-18.011,-21.5),(-18.011,-9.65),(-6.205,-9.65),(-6.205,-21.5),(-13.46,-21.5),(-13.46,-18.62)),
 'Roof':pickup['from']+line(H,(-13.46,-18.62),(-13.46,-31.76),(-22,-31.76),(-22,-14),(1.96,-14),(1.96,-31.76),(-13.46,-31.76),(-13.46,-18.62))}
# Check both doors for deep bays, including the back alley as a separate approach.
checks={'DropB3':line(Q,(-4.72,-50.795),(-4.72,-47.3)),'DropB2':line(P,(-3.339,-47.3),(-4.72,-47.3))}
for k,x,d,y,w,dep,_ in units:
 a=-18.72 if x<0 else -3.51
 checks[k]=line(M,(a,y),(x+d*2.05,y))
 if dep>5:checks[k]+=line(M,(-3.51 if x<0 else 10.737,y))
checks['Spur']=line(M,(10.737,-13.54),(10.737,-38.163),(-3.51,-38.163),(-3.51,-39.62),(-18.72,-39.62),(-18.72,-22.13))
checks['Stores']=line(M,(-10.89,-43.8),(1.39,-43.8),(1.39,-38.163))
# Guard the lip of each flight in the flat tests. Treads and intermediate landings have their own volume tests.
segments=set()
def record(k,seq):
 count=0
 for a,c in zip(seq,seq[1:]):
  if a[2]!=c[2]:continue
  if a==c:continue
  assert a[0]==c[0] or a[1]==c[1],(k,a,c)
  if a[2] in [-12.24] or a in station('A')[:-1]+station('B')[:-1]:continue
  if any(a[2]==round(f[5]-f[6]*f[8],4) for f in stairs):continue
  i,j=[p[:2] for p in (a,c)]
  for p in [i,j]:
   if p[0] in [.16,-13.155] and p[1] in [-4.65,-6.75,-43.8,-45.9]:
    p[0]=-.301 if p[0]>0 else -12.699
  key=(a[2],*sorted((tuple(i),tuple(j))))
  if key in segments:continue
  segments.add(key);count+=1
  cfg['15-'+k+'-'+str(count)]=dict(z=a[2],pts=[i,j])
for k,seq in {**runs,**checks}.items():record(k,seq)
if __name__=='__main__':
 src=prev('Park_14/Sources.json')
 for k in ['A','Ground','Street','Gardens','Rail','Market','Motor','Sky']:src[k]='Park_15/Blocks/'+k+'.blend'
 for key,u in [('Sources',src),('Walks',runs),('Routes',cfg)]:
  (R/(key+'.json')).write_text(json.dumps(u,separators=(',',':'))+'\n')
