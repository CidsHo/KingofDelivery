group('01 Envelope')
box('Floor bed',4,3.9,-.059,8,7.8,.092,char)
pavers=[mat('Honed tile '+str(i),h,.291,0,5.33,(1.,3.1,.77),.154) for i,h in enumerate(['bba895','c5b4a2','c5b29e','b4a692','c7b7a5'])]
for j in range(9):
 for i in range(10):
  box('Honed tile',.4+.8*i,(j+.5)*7.8/9,-.0065,.798,7.8/9-.002,.013,choice(pavers),.0005)
for i in [0,1]:
 x=.054+7.892*i
 box('Party wall',x,3.94,2.351,.108,7.72,4.702,plaster)
 box('Kick',x+.058*(1-2*i),3.917,.085,.025,7.56,.17,char)
box('Back wall',4,7.746,2.35,7.79,.108,4.7,plaster)
box('Soffit',4,3.935,4.271,7.79,7.73,.142,char)
# Individual scuffs at the entry and under the counter.
for i in range(56):
 x=U(3.02,4.86);y=U(.16,1.49) if i<25 else U(4.61,5.11)
 box('Paving wear',x,y,.00019,U(.0016,.0093),U(.027,.123),.00020,rub,0,U(-.72,.78))
group('02 Glazing and frame')
for j in [-1,1]:
 x=4+j*3.903
 box('Outer jamb',x,.148,2.4,.194,.296,4.8,ecru,.007)
 box('Outer plinth',x,.155,.134,.194,.31,.268,stone,.003)
 mid=4+j*2.558
 for z,h in [(.113,.226),(3.458,.084)]:
  box('Window sill',mid,.138,z,2.48,.136,h,stone,.003)
 for x in [4+j*1.338,mid,4+j*3.785]:
  box('Mullion',x,.131,1.751,.036,.123,3.502,bronze,.002)
  box('Glazing gasket',x,.067,1.754,.015,.006,3.412,char)
 box('Shop glass',mid,.138,1.822,2.441,.011,3.204,glass)
 for i in range(10):
  box('Safety frit',mid+(i-4.5)*.238,.131,1.073,.089,.0015,.015,milk)
 x=4+j*1.309
 box('Shutter guide',x,.346,1.753,.022,.067,3.506,char,.002)
 box('Bronze return',x,.275,1.753,.022,.055,3.506,bronze,.002)
 for y in [.207,.406]:
  box('Recessed guide',x,y,1.753,.031,.011,3.506,bronze)
 box('Track seal',x,.258,1.75,.015,.018,3.5,char)
# Clear throat x=[2.7065,5.2935]. Curtain travels inside two overlapping guide lips.
box('Fascia bed',4,.186,4.15,7.623,.21,1.30,stone,.005)
for j in range(7):
 box('Serpentine panel',4+(j-3)*1.086,.0615,4.158,1.083,.039,1.256,stone,.002)
box('Sign lip',4,.045,3.526,7.591,.07,.031,bronze,.003)
box('Luminous soffit',4,.161,3.502,7.483,.122,.004,logo)
box('Hood access',4,.838,3.811,2.845,.026,.521,stone,.003)
for j in [-1,1]:
 box('Inner lintel',4+j*2.65,.509,3.876,2.38,.546,.741,walnut)
# Contrasting arches drawn as turning leaves around a copper sun.
def seal(x,y,z,scale,bright=True):
 m=logo if bright else bronze
 rod('Rising sun',(x,y,z+.172*scale),(x,y+.026,z+.172*scale),.127*scale,signal if bright else clay,40)
 for j in [-1,1]:
  for i in range(3):
   p=[(x+j*u*scale,y,z+v*scale) for u,v in [(.027,-.28+.089*i),(.206,-.182+.106*i),(.433,-.132+.11*i),(.635-.051*i,-.108+.11*i)]]
   arc('Turning leaf',p,.021*scale,m)
seal(4,.031,4.148,1.44)
area('Sign wash',4,.215,3.485,6.778,.132,19.5,dr='Sign')
group('03 Roller shutter')
# The top guide bends into a horizontal spool. Pitch 31.4 mm per turn.
# The clear winding cavity is hidden by the removable hood.
for i in range(64):
 # Nominal 55 mm leaf, 1 mm joint. Z at upper tangent 3.782.
 a=Batch();a.cub(0,.0,.0,2.591,.014,.050,stone)
 a.cub(0,.001,.0,2.589,.001,.054,char)
 a.cub(0,-.009,.008,2.587,.004,.015,pine)
 a.cub(0,-.01,-.016,2.581,.006,.004,bronze if i==0 else char)
 m=a.end('Slat') if i<2 else common
 if i==1:common=m
 o=put(f'Slat {i:02d}',m,4,.332,.0275+i*.055)
 t=f'({.0275+i*.055-3.782:.5f}+3.507*(1-f))'
 a=f'sqrt(.0529-.01*max(0,{t}))'
 theta=f'((.23-{a})*200)'
 bind(o,'location',f'.562-{a}*cos({theta})','Closed',1)
 bind(o,'location',f'3.782+min(0,{t})+{a}*sin({theta})','Closed',2)
 bind(o,'rotation_euler','-'+theta,'Closed',0)
# Lamellae remain in an open roller box, not inside a solid block.
box('Roll hood crown',4,.552,4.41,2.89,.568,.69,char,.008)
for j in [-1,1]:
 box('Hood side',4+1.375*j,.547,3.743,.1,.507,.484,char)
group('04 Ceiling')
for i in range(23):
 x=.301+i*.336
 box('Cross grain baffle',x,4.132,4.087,.084,6.776,.219,walnut,.003)
for x in [1.261,4,6.739]:
 box('Track',x,4.01,3.934,.043,6.316,.084,char,.002)
 for j in range(4):
  y=1.384+1.65*j
  tube('Lamp stem',x,y,3.825,.016,.158,bronze,k=10)
  tube('Snoot',x,y,3.754,.083,.187,char,.091,.003,24)
  tube('Lens',x,y,3.657,.069,.009,bulb,k=24)
for x in [1.355,6.645]:
 area('Shelf flood',x,4.152,3.627,.578,4.939,159,(-1 if x<4 else 1,0,-1.42))
 area('Stock fill',x,3.82,3.617,.851,4.469,157)
 area('Window wash',x,1.084,3.554,1.954,.636,113,(0,-.113,-1))
area('Aisle wash',4,2.628,3.613,1.599,2.957,182)
area('Back wash',4,6.449,3.61,5.854,.486,157,(0,.613,-1))
