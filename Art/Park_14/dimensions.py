# name, top X, centre Y, direction, top Z
L=-6.12
P=2*L
flights=[('A',-9.,3.9,1,0.),('B',25.8,11.1,-1,0.),('C',-56.8,3.9,1,0.),('West',-22.5,8.65,-1,L),('East',-13.5,8.65,1,L)]
def opening(rec):
 n,x,y,k,z=rec
 return min(x,x+13.8*k),y-2.2,max(x,x+13.8*k),y+2.2
def treads():
 d=0
 for i in range(36):
  w=.30+(1.50 if i in [11,23] else 0)
  yield d,d+w,(i+1)*.17
  d+=w
def clips(rects,holes):
 for x,y,u,v in holes:
  tmp=[]
  for a,c,d,e in rects:
   if d<=x or a>=u or e<=y or c>=v:tmp.append((a,c,d,e));continue
   tmp += [(a,c,x,e),(u,c,d,e),(max(x,a),c,min(u,d),y),(max(x,a),v,min(u,d),e)]
  rects=[i for i in tmp if i[2]-i[0]>.00001 and i[3]-i[1]>.00001]
 return rects
