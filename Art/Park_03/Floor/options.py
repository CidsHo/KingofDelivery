"""Two alternative fits on the same A envelope. XY measured east/south from the NW corner of the envelope. Output is world cm."""
import json,math
from pathlib import Path
D=Path(__file__).resolve().parent
base=json.loads((D/'Base.json').read_text())
x0,y0,x1,y1=base['envelope']
def world(p):return [x0+round(p[0]*100),y1-round(p[1]*100)]
def route_length(path):
 return sum(round(math.dist(a,c)) for a,c in zip(path,path[1:]))
def data():
 assert x1-x0==y1-y0==3600
 fixed=base['fixed']
 assert world((18,15))==fixed['arrival']
 assert [world(i) for i in [(16.54,14),(19.46,14)]]==fixed['liftDoors']
 assert world((15,22))==fixed['hallOrigin'] and world((15,21))==fixed['doors']['Office']
 assert world((19,26.6))==fixed['doors']['Meeting']
 assert world((21,21))==fixed['doors']['Studio']
 out=[]
 for k,path,room,turn,origin in [('A',[(18,15),(18,21),(21,21)],(21.1,17.94,27.1,21.94),90,(-290,-2794)),('B',[(18,15),(18,23),(35.06,23),(35.06,22)],(32,16,36,22),180,(600,-2200))]:
  rt=list(map(world,path));dist=route_length(rt)
  assert all((x[0]==y[0])!=(x[1]==y[1]) for x,y in zip(rt,rt[1:]))
  assert all(x0<x<x1 and y0<y<y1 for x,y in rt)
  assert dist=={'A':900,'B':2606}[k]
  def transform(x,y):
   return [origin[0]+(-y if turn==90 else -x),origin[1]+(x if turn==90 else -y)]
  assert math.dist(transform(94,600),rt[-1])<=10
  assert transform(0,300)[1]-y0==1406 if k=='A' else transform(0,300)[0]==x1
  SW=world((room[0],room[3]));NE=world((room[2],room[1]))
  assert (NE[0]-SW[0])*(NE[1]-SW[1])==240000
  assert {tuple(transform(x,y)) for x in [0,400] for y in [0,600]}=={(x,y) for x in (SW[0],NE[0]) for y in (SW[1],NE[1])}
  out.append(dict(id=k,door=rt[-1],path=rt,length=dist,rect=SW+NE,origin=origin,rotationZ=turn,window='interior-south' if k=='A' else 'facade-east'))
  print(k,'path cm',dist,rt,'room',SW+NE)
 return dict(unit='cm',worldXY='east,north',level='12F',finishedZ=4680,reference='P02 hall arrival to hall-side Studio door. Design centreline only. Neither scheme changes the current route file.',options=out)
if __name__=='__main__':
 (D/'Options.json').write_text(json.dumps(data(),indent=2,ensure_ascii=False)+'\n')
