# Shared open-design fittings; the six curved seat components are instances of a verified P06 chair.
def guest(x,y,angle,m):
 master=next(c for c in db.collections if c.name.startswith('P06 1207 | 11 | Single guest chair'))
 transform=M.Translation((A+x,-28+y,Z+.0048))@M.Rotation(angle+math.pi/2+.218,4,'Z')@M.Translation((-.998,-2.043,0))
 for prev in master.objects:
  target=transform@prev.matrix_basis
  o=prev.copy();o.parent=None;o.matrix_parent_inverse=M.Identity(4);o.matrix_basis=target
  o.name='E7 '+room+' | '+prev.name;G.objects.link(o)
  if prev.name.startswith(('Upholstered','Curved back','Top welt')):
   o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
def marks(x,y,z,r=.042):
 for j in [0,1]:
  radius=r+j*.0025
  wire('Tea residue',[(x+radius*math.cos(t*.254),y+radius*math.sin(t*.254),z+.00065) for t in range(0 if j==0 else 12,22)],.00055,pepper)
def coffee(x,y,z,glaze=porcelain):
 tube('Espresso',x,y,z+.048,.036,.094,glaze,.046,.002,36)
 tube('Glaze rim',x,y,z+.095,.045,.002,glaze,count=36)
 tube('Crema',x,y,z+.0965,.041,.0014,walnut,count=36)
 wire('Handle',[(x+.041,y,z+.078),(x+.071,y,z+.079),(x+.072,y,z+.032),(x+.038,y,z+.023)],.0054,glaze)
def foliage(x,y,z,r=.135,height=.4):
 tube('Terrazzo pot',x,y,z+.847*r,.71*r,1.694*r,stone,r,.001,28)
 tube('Compost',x,y,z+1.7*r,.934*r,.012,tan,count=28)
 for i in range(15):
  a=2.399*i
  t=rng.uniform(.45,1.02)*height;w=t*.135;d=rng.uniform(.5,1.8)*r
  points=[];faces=[]
  for j in range(8):
   f=j/7;wid=math.sin(math.pi*f)**.87*w
   for g in [-1,0,1]:
    u=d*(.18+f**2);v=wid*g
    points.append((u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a),t*(1.62*f-.78*f*f)+.19*wid*(1-abs(g))))
   if j:
    for h in [0,1]:
     k=(j-1)*3+h;faces.append((k,k+1,k+4,k+3))
  mesh('Leaf',x,y,z+1.69*r,[bottle,sage,jade][i%3],('leaf',t),points,faces)
def papers(x,y,z,n=4):
 for j in range(n):
  box('Uncollated proofs',x,y,z+.0008+.002*j,.242,.307,.0016,[light,file,flax,file][j%4],0,rng.uniform(-.099,.126))
 top=z+.002*n
 for j in range(4):box('Colour reference',x+.047*(j-1.5),y+.077,top,.039,.076,.0006,colors[j])
 for j in range(3):box('Strip',x-.031,y+.016-.012*j,top,.119-.012*j,.003,.0007,nickel)
 rod('Pencil',(x-.116,y-.117,top+.005),(x+.031,y-.068,top+.005),.0045,gold)
def credenza(x,y,w,m,top,ht=.807):
 box('Recessed kick',x,y,.071,w-.134,.379,.132,coal,.006)
 box('Low cupboard',x,y,(ht+.137-.034)*.5,w,.48,ht-.137-.034,m,.008)
 for i in range(5):
  xx=x+w*(i-2)/5
  box('Veneer drawer',xx,y-.249,(ht+.137-.034)*.5,w/5-.008,.02,ht-.179,m,.003)
  box('Handle',xx,y-.272,ht-.16,.122,.024,.016,metal,.002)
 box('Scratch guard',x,y,ht-.016,w+.026,.536,.032,top,.004)
def folios(x,y,z,n):
 for j in range(n):
  h=rng.uniform(.25,.369);u=x+j*.066
  box('Binder',u,y,z+h/2,.063,.263,h,colors[j%7],.002)
  box('Label',u,y-.133,z+.159,.041,.002,.096,file)
  rod('Thumb hole',(u,y-.128,z+.058),(u,y-.137,z+.058),.01,coal)
def print_wall(x,y,z,w,h,m):
 box('Poster frame',x,y,z,w,.036,h,coal,.006)
 box('Mount board',x,y-.022,z,w-.038,.011,h-.038,file)
 for j,scale in enumerate([.85,.965,.59,.44,.68]):
  box('Printed colour study',x+w*(j-2)*.15,y-.028,z+h*(.29-.29*scale),w*.14,.001,h*.58*scale,m[j])
 for j in range(3):box('Print edge',x-w*.207,y-.028,z-h*.331-j*.017,w*.33-j*.022,.001,.005,coal)
def drawmat(x,y,z):
 box('Self healing mat',x,y,z+.002,.572,.387,.004,jade,.003)
 for j in range(17):box('Ruled grid',x,y+(j-8)*.022,z+.0043,.53,.0008,.0005,sage)
 for j in range(25):box('Ruled grid',x+(j-12)*.022,y,z+.0044,.0008,.35,.0005,sage)
 box('Straight edge',x+.112,y+.113,z+.0055,.31,.022,.002,nickel,0,.14)
 box('Sliding cutter',x-.126,y-.032,z+.011,.147,.023,.014,gold,.005,.71)
 box('Blade',x-.063,y+.023,z+.011,.032,.013,.002,nickel,.0004,.71)
