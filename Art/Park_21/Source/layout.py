from collections import Counter
from math import atan2
white=mat('Pearl enamel','e3dcca',.31,.23)
lime=mat('Warm limestone','ddcdb2',.41,.03,pat='marble_01',scale=3)
sea=mat('Deep glaze','153b3c',.257,.38)
teal=mat('Celadon','4c8581',.29,.4)
inox=mat('Stainless','a7a69f',.258,.74)
emerald=mat('Exit','86ffd9',.3,0,1.2,2.)
tread=mat('Ribbed nosing','353632',.7)
dimmed=mat('Amber vinyl','d88340',.45,.24)
signs={}
counts=Counter()
def sign(id,p,w,h,a=0,glow=.43):
 if id not in signs:signs[id]=matim(id,id+'.png',glow)
 o=panel(signs[id],p,w,h,a);o.name='P21 artwork '+id
def span(m,x,X,y,Y,z,h):box(m,(x+X)/2,(y+Y)/2,z,(X-x),(Y-y),h)
def deck(x,X,y,Y,z,matl=floor,top=True):
 span(matl,x,X,y,Y,z-.068,.136)
 if not top:return
 for j in range(1,round((X-x)/1.33)):box(bronze,x+(X-x)*j/round((X-x)/1.33),(y+Y)/2,z,.006,Y-y,.0018)
 for j in range(1,round((Y-y)/1.33)):box(bronze,(x+X)/2,y+(Y-y)*j/round((Y-y)/1.33),z,X-x,.006,.0018)
def sealwall(x,y,X,Y,z,h,m=stone,d=.12):
 between(m,(x,y),(X,Y),z+h/2,d,h)
 between(bronze,(x,y),(X,Y),z+.071,d+.026,.142)
def arc(m,x,y,z,r,a,A,th=.016,n=40):
 for i in range(n):
  t=a+(A-a)*i/n;u=a+(A-a)*(i+1)/n
  rod(m,(x+cos(t)*r,y+sin(t)*r,z),(x+cos(u)*r,y+sin(u)*r,z),th,8)
def stock(slot,rows,move,yaw=0):
 T=Matrix.Translation(move)@Matrix.Rotation(yaw,4,'Z')
 for src in rows:
  a=obj(slot+' • '+src.name,src.data);a.matrix_world=T@src.matrix_world;counts[slot]+=1
def centre(o):
 return o.matrix_world@((V(o.bound_box[0])+V(o.bound_box[6]))*.5)
def collect(path,groups):
 with b.data.libraries.load(str(path),link=False)as(lib,parts):
  parts.collections=[n for n in lib.collections if n in groups]
 for g in parts.collections:s.collection.children.link(g)
 b.context.view_layer.update()
 return {g.name:[o for o in g.all_objects if o.type=='MESH']for g in parts.collections}
def shell(x,X,y,Y,z,h):
 sealwall(x,y,X,y,z,h);sealwall(x,y,x,Y,z,h);sealwall(X,y,X,Y,z,h)
def path_light(p,r,watts,target=None,nt=1.,color=(1,.799,.586)):
 return light(p,watts,r,color,target,watts*nt)

