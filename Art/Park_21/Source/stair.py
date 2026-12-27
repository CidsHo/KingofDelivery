C=collection('Stair')
# L2 southern strip sits outside the office void. Keep the lower lobby and 206 demising wall.
for x,X,y,Y in [(-16.001,1.655,-41.975,-36.006),(-5.047,1.656,-36.006,-33.696),(1.656,5.748,-35.46,-33.699),(5.428,5.738,-41.975,-35.46),(1.656,5.428,-41.975,-41.501)]:
 deck(x,X,y,Y,6,lime)
 span(white,x,X,y,Y,10.222,.163)
for z in [6,10.8]:
 for y in [-34.14]:
  box(led,3.076,y,z+4.02,4.242,.045,.057)
  path_light((3.35,y,z+3.88),2.9,214,nt=.92,color=(1,.91,.792))
# Border along the double-height office: no doors or glazing through the boundary.
for i in range(11):
 x=-15.5+i*.995
 box(teal,x,-36.158,6.413,.953,.073,.662)
 box(gold,x,-36.184,6.783,.977,.034,.014)
for i in range(20):
 x=-15.697+i*.842
 box(bronze,x,-37.309,10.114,.029,2.307,.039)
 if i%2==0:cyl(led,x,-37.295,10.065,.102,.063)
for x in [-14.56,-9.51,-4.21,.447]:
 path_light((x,-37.24,9.979),2.72,184,color=(.914,.965,1))
# Original level-3 plant bay becomes a public approach to the upper mall street.
for z in [0,6,10.8]:
 back=-41.452;top=5.33 if z==0 else 4.14
 sealwall(1.657,back,5.424,back,z,top,teal)
 sealwall(1.657,back,1.657,-35.46 if z>0 else -36.082,z,top,stone)
 sealwall(5.424,back,5.424,-35.46,z,top,white)
 if z==0:
  # The return passes over the corner of C01 at the top of the ground flight.
  box(stone,3.169,-35.814,2.43,.137,1.197,4.86)
  box(stone,2.441,-36.129,2.408,1.446,.093,4.816)
 if z<10:
  box(sea,3.542,-35.516,z+3.196,3.915,.166,.663)
  sign('Up' if z==0 else 'Out',(4.29 if z==0 else 3.542,-35.427,z+3.196),1.881 if z==0 else 2.428,.454 if z==0 else .549,pi,.56)
 if z>10:
  sign('L3',(3.721,-41.368,12.81),1.36,1.504,pi)
  span(white,1.636,5.44,-35.465,-35.37,10.721,.158)
  path_light((3.446,-39.28,14.752),3.174,274)
# White mesh screen and green marker on the south face conceal the lower flight.
for i in range(25):box(bronze,1.802+i*.144,-41.55,2.707,.063,.087,5.34)
box(sea,3.545,-41.67,2.92,2.842,.1,.728)
sign('Up',(3.545,-41.723,2.92),2.766,.648,0,.79)
for i in range(14):
 x=-3.19+i*.33
 box(gold,x,-33.763,9.39,.046,.057,1.054)
# 2F T-junction has a clear west turn to all four bays
box(sea,-3.584,-35.639,9.079,2.636,.113,.705)
sign('Market',(-3.584,-35.572,9.079),2.595,.622,pi,.81)
for x in [-4.782,-2.388]:cyl(gold,x,-35.64,9.419,.012,.731)
# Finish the gap under 206 at the entrance to the arcade; floor tile continues all the way to the shop.
deck(-2.016,5.749,-33.708,-33.603,6,stone,False)
deck(1.656,5.43,-35.456,-35.394,6,stone,False)
# The gap between 3F shop 303 and the new stair gets an intact finish.
span(white,.133,5.692,-41.667,-33.702,15.022,.094)
# 306 reduced at the south end only. Return the shop window to the new public stair landing.
sealwall(2.56,-33.701,2.56,-31.167,10.8,4.135,wood)
for x0,x1 in [(-1.96,-.48),(-.48,1.009),(1.009,2.561)]:
 plane(pane,(x0,-31.182),(x1,-31.182),10.89,13.768)
 box(bronze,x0,-31.184,12.30,.046,.092,3.)
 box(wood,(x0+x1)*.5,-31.184,14.31,x1-x0,.151,1.09)
 box(led,(x0+x1)*.5,-31.258,13.789,x1-x0,.016,.023)
 box(bronze,(x0+x1)*.5,-31.184,10.867,x1-x0,.139,.134)
box(gold,-2.024,-31.181,12.836,.135,.162,4.067)
for x in [-1.535,.15,1.601]:
 box(white,x,-32.455,14.624,1.713,2.456,.096)
 box(led,x,-32.455,14.567,1.48,.05,.021)
 path_light((x,-32.463,14.47),1.41,154)
done('South • Full-height stair walls')
runs=[]
for num,(Z,height,n,d) in enumerate([(0,6.,17,.272),(6.,4.8,15,.284)]):
 h=height/(2*n);y0=-35.459;length=(n-1)*d;y1=y0-length;end=Z+height
 span(stone,1.706,5.368,-41.405,y1,Z+height/2-.118,.236)
 span(teal,1.71,5.356,-41.37,-41.04,Z+height/2-.17,.303)
 sign(('G','L2')[num],(3.538,-41.374,Z+height/2+1.472),1.252,1.39,pi,.58)
 path_light((3.541,-40.592,Z+height/2+2.429),1.651,139,nt=.86,color=(1.,.89,.722))
 box(led,3.53,-41.291,Z+height/2+2.414,3.329,.051,.078)
 run=[]
 for j,(x,sg) in enumerate([(4.485,-1),(2.592,1)]):
  w=1.72
  low=Z+j*height/2
  y=y0 if not j else y1
  if not j:run.append([x,y+.764,Z])
  else:run.extend([[4.485,y1-.771,low],[2.592,y1-.771,low]])
  for k in range(n):
   z=low+(k+1)*h;Y=y+sg*k*d
   run.append([x,Y+sg*.003,z])
   if k==n-1:continue
   box(lime,x,Y+sg*d*.5,z-h*.5-.065,w,d+.001,h+.13)
   box(tread,x,Y+sg*.04,z+.002,w-.026,.057,.004)
   for a in [-1,1]:
    if not k%3:
     cyl(bronze,x+a*.794,Y+sg*.087,z,.021,.915,16)
     if j==0 and a==1 or j==1 and a==-1:
      box(led,x+a*.849,Y+sg*.15,z+.236,.014,.12,.042)
  for a in [-1,1]:
   for zoff,r,m in [(.956,.033,wood),(.895,.017,bronze),(.508,.013,bronze)]:
    rod(m,(x+a*.794,y,low+h+zoff),(x+a*.794,y+sg*length,low+height*.5+zoff),r,18)
  path_light((x,(y0+y1)/2,low+height*.25+2.325),1.494,62,nt=.78,color=(1.,.921,.808))
 # The top landing is shared with the next west-turn landing.
 run.append([2.592,y0+.761,end])
 runs.append(run)
done('South • Terrazzo flights and nosing',.001)
(R/'Data/Risers.json').write_text(json.dumps(runs,indent=1))

