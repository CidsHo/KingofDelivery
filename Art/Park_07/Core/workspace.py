# Re-link 1206 workstation parts in task-specific groups. Avoid duplicating the powered displays of another tenant.
def kit(station,category):
 key=(station,category,unit)
 if key in cache:return cache[key]
 c=b.data.collections.new('P07 Station '+unit+' '+category+str(station))
 px,py,t=[(1.77,2.82,0),(3.17,2.82,0),(1.77,3.56,pi),(3.17,3.56,pi)][station-1]
 origin=M.Rotation(-t,4,'Z')@M.Translation((-px,-py,0))
 for orig in b.data.collections[category+' %02d'%station].objects:
  if orig.hide_render:continue
  dup=orig.copy();dup.parent=None;dup.matrix_parent_inverse=M.Identity(4);dup.matrix_basis=origin@orig.matrix_basis
  c.objects.link(dup)
  for sl in dup.material_slots:
   m=sl.material
   if not m or not m.use_nodes:continue
   if m.name.startswith(('Monitor','Display','P05 LED','Frosted')):
    scene_key=('screen',m.name,unit)
    if scene_key not in cache:
     cp=m.copy();cp.name='P07 display '+unit;cp.node_tree.animation_data_clear()
     for nd in cp.node_tree.nodes:
      if nd.type=='BSDF_PRINCIPLED':bind(nd.inputs['Emission Strength'],'default_value',unit,.5,cp.name)
     cache[scene_key]=cp
    sl.link='OBJECT';sl.material=cache[scene_key]
 cache[key]=c
 return c
def stock(x,y,z,w=.3,depth=.22,k=None,ang=0):
 m=rng.choice(['moss','navy','sage','terra','paper','cream','honey','plum']) if not k else k
 box('Book',x,y,z+.018,w,depth,.036,m,.002,ang)
 box('Text block',x-.001,y-.004,z+.018,w+.001,depth-.004,.027,'paper',.001,ang)
def planter(x,y,h=1.4,z=.004,mat='enamel'):
 r=h*.14
 cyl('Pot',x,y,z+.14*h,r*.77,.28*h,mat,27,r,.003)
 cyl('Soil',x,y,z+.271*h,r*.925,.016*h,'coal')
 for i in range(19):
  a=rng.random()*pi*2;l=rng.uniform(.21,.83)*h;q=rng.uniform(.10,.26)*h
  v=[];f=[]
  for j in range(9):
   t=j/8;w=sin(t*pi)**.65*rng.uniform(.025,.043)*h
   for p in [-1,0,1]:
    u=q*(1-(1-t)**1.54);b1=w*p
    v.append((x+u*cos(a)-b1*sin(a),y+u*sin(a)+b1*cos(a),z+.271*h+l*(t*1.54-.65*t*t)+w*(.49 if p==0 else 0)))
   if j:
    for k in [0,1]:
     idx=(j-1)*3+k;f.append((idx,idx+3,idx+4,idx+1))
  geo('Foliage',v,f,rng.choice(['leaf','shoot','pine','jade']))
def desk(x,y,a=0,i=1,mode=0):
 for category,station in [('Desk',i),('Task chair',rng.choice([1,3,4])),('Electronics',i)]:
  if mode==2 and category=='Electronics':continue
  o=obj('P07 '+category+' '+unit)
  o.instance_type='COLLECTION';o.instance_collection=kit(station,category)
  o.location=(x,y,Z+.005);o.rotation_euler.z=a
 def xy(u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
 if mode==1:
  for j in range(rng.randrange(2,5)):stock(*xy(.505,-.025),.755+j*.036,.253,.195,None,a+rng.uniform(-.14,.14))
 elif mode==2:
  box('Archive',x,y,.881,.503,.428,.252,'stone',.003,a)
  box('Archive lid',x,y,1.018,.517,.442,.033,'sand',.003,a)
  box('Tape',x,y,1.036,.052,.441,.001,'honey',0,a)
  for j in range(3):stock(*xy(-.44,.018),.755+j*.036,.229,.292,None,a+.076*j)
 elif mode==3:planter(*xy(.501,.201),.355,.755,'terra')
 else:
  cx,cy=xy(.516,-.193)
  cyl('Travel mug',cx,cy,.848,.039,.186,rng.choice(['sage','cream','ink','blue']),24,.042,.003)
  cyl('Lid',cx,cy,.95,.042,.02,'iron',24,None,.003)
  cyl('Grip',cx,cy,.855,.04,.061,'stone',24,.041)
def island(x,y,count=2):
 for d in range(count):
  xx=x+(d-(count-1)/2)*1.442
  desk(xx,y-.375,0,1+d%2,rng.choice([0,3,1]))
  desk(xx,y+.375,pi,3+d%2,rng.choice([0,1,2,3]))
  box('Desk divider',xx,y,.931,1.38,.041,.361,'fabric' if unit!='1202' else 'latte',.006)
  for i in range(rng.randrange(1,4)):
   box('Post it',xx+rng.uniform(-.55,.57),y-.0214,1+.02*i,.069,.001,.068,rng.choice(['honey','paper','foam']))
def shelf(x,y,n=4,kind='books',turn=0,h=2.12):
 a=rad(turn);tag='Cabinet '+kind
 def p(u,v,z,w,d,t,col,edge=.001):
  box(tag,x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z,w,d,t,col,edge,a)
 p(0,.169,h/2,n,.038,h,'smoked')
 for i in range(n+1):p(i-n/2,0,h/2,.035,.378,h,'oak',.003)
 for j in range(6):
  z=.102+j*(h-.13)/5
  p(0,0,z,n,.38,.029,'birch')
  if j==5:break
  for l in range(n):
   offset=l-n/2+.03
   if kind=='boxes' or (kind!='books' and j<2):
    for u in [.23,.696]:
     p(offset+u,-.018,z+.17,.429,.332,.301,rng.choice(['sand','stone','ash','navy']))
     p(offset+u,-.19,z+.17,.108,.014,.048,'paper')
     p(offset+u,-.2,z+.185,.075,.01,.009,'iron')
    continue
   for t in range(rng.randrange(8,14)):
    w=.067 if kind!='books' else rng.uniform(.022,.071)
    hh=rng.uniform(.261,.329) if kind=='books' else .323
    m=rng.choice(['ink','sage','paper','sea','navy','smoked','foam','plum','terra','cream'] if kind=='books' else ['sage','ink','navy','cream'])
    p(offset+w/2,.006,z+.016+hh/2,w-.002,.29,hh,m)
    p(offset+w/2,-.14,z+hh*.66,w*.78,.004,.082 if kind!='books' else .036,'paper')
    if t%3==0:p(offset+w/2,-.14,z+hh*.164,w*.95,.005,.009,'brass')
    offset+=w
def couch(x,y,n=2,turn=0,mat='fabric'):
 a=rad(turn)
 def p(u,v,z,w,d,h,k,bev):
  box('Modular seats',x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z,w,d,h,k,bev,a)
 p(0,0,.146,.714*n+.145,.713,.207,'smoked',.022)
 p(0,.361,.51,.714*n+.201,.197,.708,mat,.05)
 for i in [-1,1]:p(i*(.357*n+.055),-.05,.409,.118,.805,.441,mat,.026)
 for i in range(n):
  u=(i-(n-1)*.5)*.714
  p(u,-.082,.338,.702,.713,.198,mat,.056)
  p(u,.229,.66,.699,.19,.479,mat,.06)
  p(u,-.408,.373,.604,.067,.012,mat,.004)
def coffee(x,y):
 cyl('Table',x,y,.445,.463,.048,'birch',48,None,.007)
 cyl('Base',x,y,.218,.117,.407,'iron')
 cyl('Base',x,y,.022,.267,.039,'iron',28,None,.004)
 stock(x,y,.469,.216,.292,'deep',.282)
 cyl('Cup',x-.21,y+.096,.532,.041,.126,'enamel',24,.052,.003)
 cyl('Coffee',x-.21,y+.096,.595,.046,.002,'smoked')
def pattern(x,y,w,h,z,turn,palette):
 a=rad(turn)
 def p(xx,yy,zz,ww,dd,hh,col):
  box('Diptych',x+xx*cos(a)-yy*sin(a),y+xx*sin(a)+yy*cos(a),z+zz,ww,dd,hh,col,.001,a)
 p(0,0,0,w,.035,h,'smoked')
 p(0,-.02,0,w-.034,.009,h-.034,'paper')
 for col in range(10):
  t=rng.uniform(.31,.76)
  p((col-4.5)*w*.084,-.028,(t/2-.382)*h,w*.077,.012,h*t,rng.choice(palette))
def blind(y,x,dx,dy,count=9):
 for i in range(count):
  xx=x+dx*i;yy=y+dy*i
  hh=rng.uniform(.17,.94)
  box('Roller fabric',xx,yy,2.769-hh/2,1.79 if dx else .024,.024 if dx else 1.79,hh,'linen')
  box('Weight rail',xx,yy,2.76-hh,1.79 if dx else .035,.035 if dx else 1.79,.033,'steel')
def ceilingBank(points,ys,kind=0):
 for x in points:
  for y in ys:
   if kind:
    for dx in [-.66,.66]:rod('Drop cable',(x+dx,y,2.999),(x+dx,y,2.557),.006,'iron')
   panel(x,y,1.568,.151,56,2.552 if kind else 2.966)
for roomid,x,key in [('1201',-21,'Design floor'),('1202',-3,'Accounts')]:
 sect(key,roomid)
 m=roomid=='1201'
 blind(-6.242,x-7.2,1.8,0,9)
 for xx in [x-5.83,x-.68,x+5.62]:
  area(xx,-6.53,1.96,106,4.17,1.4,(0,-1,-.5),(.805,.884,1),zone='Core')
 ceilingBank([x-6.78,x-3.43,x,x+3.43,x+6.78],[-7.45,-10.252,-12.775],int(m))
 for off in [-5.811,-1.3,5.827]:
  island(x+off,-9.523,2)
 # door -> clear strip -> concierge table/reception
 cx=x+(2.915 if m else -2.9)
 box('Counter shadow',cx,-10.775,.104,2.359,.608,.192,'iron',.021)
 box('Reception',cx,-10.775,.481,2.437,.691,.812,'birch' if m else 'navy',.033)
 for j in range(34):
  box('Rib',cx-1.14+j*.069,-11.128,.523,.034,.035,.712,'bench' if m else 'blue',.004)
 box('Honed counter',cx,-10.775,.921,2.499,.741,.075,'limestone',.017)
 planter(cx+.898,-10.68,.546,.959,'terra')
 stock(cx-.841,-10.77,.959,.309,.235,'ink',-.03)
 for zz in [0,1,2]:box('Trays',cx-.833,-10.73,1.009+.027*zz,.312,.224,.026,'paper',.002)
 shelf(x-5.75,-13.687,4,'archive' if m else 'boxes',180)
 shelf(x+.151,-13.687,3,'archive',180)
 for xx in [x-7.931,x+7.846]:planter(xx,-12.793,1.524,.004,'stone')
 if m:
  # Handmade massing model and half-open plan tube.
  box('Plot base',x+2.01,-8.016,.376,1.93,.981,.749,'smoked',.007)
  box('Massing deck',x+2.01,-8.016,.785,2.036,1.033,.071,'birch',.004)
  for j in range(16):
   h=rng.uniform(.122,.341)
   box('Concept tower',x+1.22+(j%8)*.217,-8.221+(j//8)*.438,.824+h/2,.171,.281,h,'paper',.002)
  for j in range(6):
   cyl('Kraft tube',x-3.01+(j%3)*.102,-12.908+(j//3)*.118,.503,.048,.992,'sand')
 else:
  couch(x+5.801,-13.207,3,180,'latte');coffee(x+5.801,-12.197)
  pattern(x+5.8,-13.914,2.705,1.072,1.794,180,['navy','moss','ink','stone'])
sect('13 | Reading room','1203')
ceilingBank([-28.465,-26.479,-24.382],[-15.98,-19.86],1)
shelf(-26.388,-14.308,5)
shelf(-26.42,-21.748,5,'books',180)
couch(-29.115,-17.952,3,90,'wool')
couch(-26.813,-20.639,2,180,'fabric')
coffee(-28.053,-17.936);coffee(-26.791,-19.652)
planter(-29.019,-15.227,1.216);planter(-24.231,-20.838,1.643)
blind(-21.026,-29.708,0,1.83,4)
sect('14 | Photo studio','1204')
ceilingBank([.545,2.84,4.925],[-15.27,-20.893])
box('Paper backdrop',3.364,-14.237,1.377,3.758,.042,2.742,'paper')
rod('Roll',(1.485,-14.235,2.754),(5.24,-14.235,2.754),.093,'paper',28)
box('Sweep floor',3.36,-15.532,.013,3.77,2.637,.018,'paper')
for x,y,r,h in [(2.67,-15.53,.424,.548),(3.512,-15.929,.34,.848),(4.246,-15.766,.247,.644)]:
 cyl('Plinth',x,y,h/2+.022,r,h,'sand',48,None,.005)
 cyl('Vessel',x,y,h+.214,.159,.383,'sea' if h<.7 else 'terra',32,.098,.004)
 cyl('Vessel neck',x,y,h+.45,.054,.112,'enamel',28)
for x,y,z,angle in [(1.066,-16.217,1.822,-.72),(5.021,-17.351,1.778,.68),(3.17,-18.373,1.318,0)]:
 for j in range(3):
  a=pi*2*j/3;rod('Tripod',(x+.47*cos(a),y+.47*sin(a),.009),(x,y,.681),.016,'iron')
 rod('Pole',(x,y,.543),(x,y,z),.019,'iron')
 if angle:
  box('Softbox',x,y,z,.826,.25,1.03,'ink',.042,angle)
  box('Diffuser',x+sin(angle)*.133,y-cos(angle)*.133,z,.786,.027,.978,'enamel',.014,angle)
 else:
  box('Product camera',x,y,z,.153,.077,.122,'iron',.01)
  rod('Lens',(x,y,z),(x,y+.131,z),.044,'black',24)
  box('EVF',x,y-.039,z,.086,.014,.064,'screen',.003)
desk(.36,-20.286,pi,3,1)
shelf(3.735,-21.706,3,'boxes',180)
blind(-21.021,5.71,0,1.83,4)
sect('15 | West studio','West')
ceilingBank([-28.216,-24.498,-21.31],[-23.84,-27.37,-30.175,-33.829,-37.36,-40.27])
ceilingBank([-17.745,-15.129],[-30.139])
for y in [-24.324,-28.768,-33.562,-37.961]:
 for x in [-27.321,-22.764]:island(x,y)
shelf(-17.187,-24.466,3,'boxes',180)
for x in [-16.198,-18.05]:planter(x,-28.515,1.053,.926)
for y in [-23.927,-30.348,-38.671]:planter(-29.276,y,1.49)
shelf(-25.321,-41.485,5,'archive',180)
couch(-17.21,-35.227,2,180,'latte');coffee(-17.35,-34.163)
blind(-38.672,-29.693,0,1.858,9)
sect('16 | Coworking','Lounge')
ceilingBank([-9.228,-6.134,-2.831,.684,4.691],[-37.453,-40.736],1)
ceilingBank([-3.284,.216,4.274],[-31.373,-34.737])
for x in [-2.507,2.743]:
 island(x,-33.011);island(x,-39.395)
couch(-7.536,-36.233,3,0,'fabric');couch(-7.574,-40.641,3,180,'latte')
coffee(-7.499,-37.384);coffee(-7.516,-39.471)
for x,y in [(-9.66,-36.45),(-9.517,-40.803),(-5.085,-36.312),(4.916,-37.514)]:planter(x,y,1.34)
pattern(-7.741,-35.604,2.16,.983,1.721,0,['moss','sand','honey','terra'])
blind(-41.75,-9.421,1.834,0,7)
# Main entrance of the projects team left clear, auxiliary worktop on the far wall
sect('15 | Handoffs','West')
box('Mail bench',-20.291,-26.243,.432,1.353,.631,.858,'smoked',.012)
box('Mail bench',-20.291,-26.243,.889,1.418,.707,.063,'limestone',.006)
planter(-20.813,-26.206,.454,.921)
