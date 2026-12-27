"""Linked street furniture, bilingual replaceable signs and switchable electronics."""
def standard():
 g=Batch()
 cyl(g,(0,0,0),(0,0,.183),.18,dark,.161)
 cyl(g,(0,0,.18),(0,0,.792),.117,steel,.103)
 cyl(g,(0,0,.783),(0,0,7.193),.104,dark,.061)
 for z in [.223,.867,6.81]:cyl(g,(0,0,z),(0,0,z+.037),.119,steel)
 cyl(g,(0,0,6.828),(0,-.881,7.248),.053,steel)
 cyl(g,(0,-.881,7.248),(0,-1.831,7.291),.052,dark)
 g.cub(0,-1.844,7.272,.465,1.056,.148,dark)
 g.cub(0,-1.921,7.184,.412,.801,.042,lamp)
 for y in range(5):g.cub(0,-1.59-.149*y,7.15,.413,.022,.045,steel)
 return g.end('Galvanized road lamp')
def signal_head():
 g=Batch()
 cyl(g,(0,0,.001),(0,0,.226),.159,dark)
 cyl(g,(0,0,.21),(0,0,4.976),.078,dark,.062,12)
 # Two-aspect pedestrian unit and three-aspect side-facing vehicle unit.
 g.cub(0,-.134,2.539,.376,.244,.815,dark)
 for i in range(2):
  z=2.367+i*.353
  cyl(g,(0,-.255,z),(0,-.299,z),.149,iron,k=20)
  g.cub(0,-.337,z+.151,.381,.227,.031,charcoal)
 # Pedestrian pictogram.
 for a,v in [((0,.054),(-.016,-.024)),((-.016,-.023),(.06,-.105)),((-.016,-.023),(-.081,-.08)),((0,.05),(.068,.003)),((0,.049),(-.059,-.012))]:
  cyl(g,(a[0],-.303,2.358+a[1]),(v[0],-.303,2.358+v[1]),.013,green,k=6)
 cyl(g,(.008,-.31,2.465),(.008,-.332,2.465),.036,green)
 # The light phase shows vehicles held while pedestrians walk.
 g.cub(.128,0,4.279,.237,.447,1.236,charcoal)
 for k in range(3):
  z=3.884+.391*k
  cyl(g,(.244,0,z),(.301,0,z),.183,iron,k=20)
  cyl(g,(.302,0,z),(.314,0,z),.153,[dark,amber,stop][k],k=20)
  g.cub(.389,0,z+.163,.292,.405,.023,dark)
 g.cub(0,-.073,1.072,.19,.167,.265,yellow)
 cyl(g,(0,-.153,1.061),(0,-.174,1.061),.052,steel)
 return g.end('Pedestrian signals')
def cabinet():
 g=Batch();g.cub(0,0,.107,1.256,.68,.214,granite)
 g.cub(0,0,.831,1.136,.539,1.295,dark)
 g.cub(0,0,1.5,1.185,.604,.063,steel)
 for i in [-1,1]:
  g.cub(.281*i,-.281,.847,.542,.037,1.218,navy)
  for j in range(7):g.cub(.281*i,-.313,.381+.047*j,.394,.05,.019,dark)
  g.cub(.073*i,-.314,.975,.023,.041,.125,steel)
 g.cub(.278,-.307,1.171,.202,.009,.174,yellow)
 g.flat(-.312,[(.248,1.171),(.31,1.231),(.283,1.18),(.313,1.18),(.242,1.109),(.266,1.171)],iron)
 return g.end('Utility cabinet')
def hydrant():
 g=Batch()
 cyl(g,(0,0,0),(0,0,.058),.162,iron,k=16)
 cyl(g,(0,0,.055),(0,0,.614),.106,red,k=16)
 cyl(g,(0,0,.614),(0,0,.742),.148,red,.091,16)
 cyl(g,(0,0,.742),(0,0,.793),.039,steel,k=6)
 for z in [.158,.212,.582]:cyl(g,(0,0,z),(0,0,z+.037),.12,white if z==.212 else red,k=16)
 for j in [-1,1]:
  cyl(g,(j*.078,0,.419),(j*.188,0,.419),.075,red,k=14)
  cyl(g,(j*.186,0,.419),(j*.208,0,.419),.086,steel,k=8)
 cyl(g,(0,-.08,.445),(0,-.183,.445),.104,red,k=16)
 cyl(g,(0,-.17,.445),(0,-.192,.445),.079,dark,k=8)
 return g.end('Fire hydrant')
def placard(garden):
 g=Batch()
 if garden:
  g.cub(0,0,.573,1.896,.32,1.146,granite)
  g.cub(0,-.168,.619,1.694,.032,.884,navy)
  g.cub(0,-.196,1.047,1.701,.037,.028,lamp)
 else:
  cyl(g,(0,0,0),(0,0,3.572),.063,steel)
  cyl(g,(0,0,0),(0,0,.199),.145,iron)
  g.cub(0,-.074,3.214,2.128,.085,.738,steel)
  g.cub(0,-.129,3.214,2.064,.026,.677,navy)
  g.cub(0,-.151,2.919,2.009,.023,.04,chalk)
 return g.end('Wayfinding')
charcoal=mat('Iron enamel','16282a',.379,.345)
models={'Lamp':standard(),'Power':cabinet(),'Hydrant':hydrant(),'Signal':signal_head(),'RoadSign':placard(False),'Garden':placard(True)}
labels=[]
for kind,data in models.items():
 group('10 '+kind)
 for n,(key,x,y,angle,foot) in enumerate(plan['fixtures']):
  if kind!=key:continue
  yaw=math.radians(angle)
  ob=put(kind,data,x,y,0,angle=yaw)
  if kind in ['RoadSign','Garden']:
   labels.append(('Garden' if key=='Garden' else ('North' if y>0 else 'South') if (x<-77 or x>73) else ('West' if x<0 else 'East'),x,y,yaw,kind=='Garden'))
  if kind=='Lamp' and (abs(x)<88 and 38<y<76 or -65<x<65 and -92<y<-34):
   area('Road fill',x+1.883*sin(yaw),y-1.883*cos(yaw),7.101,.436,.887,72,(0,0,-1),(1,.841,.614),dr='Night')
group('11 Bilingual type')
font=db.fonts.load(str(R/'Ground.otf'));font.pack()
for key,x,y,yaw,park in labels:
 for i,t in enumerate(copy[key]):
  cu=db.curves.new('Street plate','FONT');cu.font=font;cu.body=t
  cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.001;cu.resolution_u=3
  cu.size=[.339,.165][i];cu.materials.append(chalk)
  ob=dot(key+(' EN' if i else ' ZH'),cu)
  d=.187 if park else .146
  ob.location=(x+sin(yaw)*d,y-cos(yaw)*d,(.627 if park else 3.212)+(.104 if not i else -.129))
  ob.rotation_euler=(pi/2,0,yaw);ob['Key']=key+('.en' if i else '.zh')
