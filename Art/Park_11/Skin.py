"""P04 B/C tower footprints, facade aperture and upper backdrops. Local x around tower centre. Y is world north."""
group('01 Curtain wall')
proxy=[]
dim=mat('Spandrel','203746' if isB else '52666d',.243,.57)
blind=mat('Closed blinds','577781' if isB else '7b8e91',.35,.23)
for m in leaves:m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=rgb('496879' if isB else '627b83')
def contour(dw=0,r=2.55):
 w,d=16+dw,depth/2+dw
 return [(ix*(w-r)+r*cos(pi*(i+j/7)/2),cy+iy*(d-r)+r*sin(pi*(i+j/7)/2)) for i,(ix,iy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for j in range(8)]
def slab(batch,z,h,m,dw=0,r=2.55):
 pts=contour(dw,r)
 n=len(pts)
 batch.add([(x,y,v) for v in [z,z+h] for x,y in pts], [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def panel(batch,a,c,z,h,m):
 x,y=a;u,v=c
 batch.add([(x,y,z),(u,v,z),(u,v,z+h),(x,y,z+h)],[(0,1,2,3)],m)
def skin(batch,z,h,m,dw=0,r=2.55,door=0):
 arr=contour(dw,r)
 for a,c in zip(arr,arr[1:]+arr[:1]):
  if door and a[1]<15.5 and c[1]<15.5 and c[0]-a[0]>20:
   panel(batch,a,(-door,a[1]),z,h,m);panel(batch,(door,c[1]),c,z,h,m)
  else:panel(batch,a,c,z,h,m)
# Continuous narrow vertical mullions are recessed between the horizontal bands.
g=Batch()
for side in [-1,1]:
 for j in range(-13,14,2):
  lo=5.4 if side<0 and abs(j)<4.5 else 0
  g.cub(j,cy+side*(depth/2+.096),(lo+top)*.5,.117,.255,top-lo,frame)
 for j in range(-int(depth/2)+3,int(depth/2)-2,2):
  g.cub(16.094*side,cy+j,top/2,.25,.112,top,frame)
for i,(x,y) in enumerate(contour(.031)):
 if i%8 in [1,3,5,7]:g.cub(x,y,top/2,.093,.093,top,frame)
put('Structural grid',g.end('Structural grid'),0,0,0)
for k in range(1,floors+1):
 z=elev(k);h=5.4 if k==1 else 3.6
 g=Batch()
 # Outboard lips remain on site. They terminate just below each occupied level.
 slab(g,z+h-.42,.408,band,.435,2.9)
 skin(g,z+h-.69,.274,dim,.075,2.6)
 skin(g,z+h-.083,.05,nickel,.438,2.901)
 skin(g,z,h-.69,pane,door=4.21 if k==1 else 0)
 skin(g,z+.039,.105,frame,.019,2.554,door=4.21 if k==1 else 0)
 skin(g,z+h-.762,.065,frame,.014,2.562,door=4.21 if k==1 else 0)
 put('Band and glass '+str(k),g.end('Active aperture '+str(k)),0,0,0)
 if k==1:continue
 # Only the current layer drops this insert. The wall, corners and mullions stay.
 g=Batch()
 skin(g,.02,2.905,dim,-.211,2.339)
 for idx,(off,half_len,half_depth) in enumerate([(0,13,depth/2),(pi/2,depth//2-3,16),(pi,13,depth/2),(3*pi/2,depth//2-3,16)]):
  def vertex(t,inset):return (cos(off)*t+sin(off)*(half_depth-inset),cy+sin(off)*t-cos(off)*(half_depth-inset))
  for a in range(-int(half_len),int(half_len),2):
   seed=(k*211+idx*11+int((a+16)/4)*123)%29
   m=leaves[seed%4] if seed<11 else blind if seed<19 else dim
   panel(g,vertex(a+.051,.186),vertex(a+1.946,.186),.28,2.465,m)
   # The sub-panes model desks, partly lowered shades and open blinds in silhouette.
   high=U(.224,1.152) if seed%3 else .174
   panel(g,vertex(a+.043,.16),vertex(a+1.944,.16),2.745-high,high,blind if seed%4==0 else dim)
   if seed%3:
    panel(g,vertex(a+.114,.151),vertex(a+1.598,.151),.648,.072,shade)
    u=U(.228,.933)
    panel(g,vertex(a+u,.15),vertex(a+u+.579,.15),.749,.356,dim)
    panel(g,vertex(a+.074,.157),vertex(a+.411,.157),.281,.406,shade)
 fill=put('Backdrop '+str(k),g.end('Inactive level '+str(k)),0,0,z)
 proxy.append(visible(fill,k,False))
group('02 Roof')
g=Batch()
slab(g,top-.008,.615,band,.85,3.1)
slab(g,top+.607,.032,steel,.596,2.923)
for sign0 in [-1,1]:
 g.cub(0,cy+sign0*(depth/2+.445),top+.852,26.58,.156,.491,band)
 g.cub(sign0*16.448,cy,top+.852,.156,depth-5.66,.491,band)
for i in [-1,1]:
 for j in [-1,1]:
  x=4.126*i;y=cy+1+j*3.181
  g.cub(x,y,top+4.636,4.128,3.214,.336,steel)
  for p in range(11):g.cub(x+(p-5)*.359,y,top+4.835,.24,2.774,.117,frame)
for i in range(17):
 for j in [-1,1]:
  g.cub(0,cy+1+j*6.029,top+.811+i*.198,13.959,.115,.082,nickel)
  g.cub(7.025*j,cy+1,top+.811+i*.198,.103,11.971,.082,nickel)
g.cub(0,cy+1,top+2.4,14,12,3.6,dim)
g.cub(0,cy+1,top+4.34,14.35,12.35,.28,ecru)
for i in [-1,1]:
 for j in range(4):
  g.cub(i*(9+j*.593),cy,top+.696,.54,14,.112,stone)
put('Roof crown HVAC and louvers',g.end('Roof crown'),0,0,0)
for i in [-1,1]:
 for j in [-1,1]:
  x=4.126*i;y=cy+1+j*3.181
  tube('Exhaust cowling',x,y,top+4.958,1.287,.212,steel,1.296,.007,36)
  tube('Fan recess',x,y,top+5.067,1.241,.018,shade,k=36)
  tube('Rotor',x,y,top+5.112,.352,.127,nickel,k=24)
  for p in range(6):
   a=p*pi/3
   box('Fan blade',x+.704*cos(a),y+.704*sin(a),top+5.103,.883,.223,.034,steel,.005,a+.161)
for j in [-1,1]:
 rod('Riser',(j*9,cy+4.027,top+.774),(j*9,cy-4.377,top+.774),.112,nickel)
 rod('Riser bend',(j*9,cy-4.377,top+.774),(j*7,cy-4.377,top+.774),.112,nickel)
