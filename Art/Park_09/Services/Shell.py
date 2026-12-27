group('01 Envelope')
box('Floor bed',4,3.9,-.059,8,7.8,.092,char)
pavers=[mat('Honed tile '+str(i),h,.291,0,5.33,(1.,3.1,.77),.154) for i,h in enumerate((['a7b0b3','abb4b5','afbac0','a8b5ba','b7bfc1'] if isTech else ['bba895','c5b4a2','c5b29e','b4a692','c7b7a5']))]
for j in range(9):
 for i in range(10):
  box('Honed tile',.4+.8*i,(j+.5)*7.8/9,-.0065,.798,7.8/9-.002,.013,choice(pavers),.0005)
for i in [0,1]:
 x=.054+7.892*i
 box('Party wall',x,3.94,2.01,.108,7.72,4.02,plaster)
 box('Kick',x+.058*(1-2*i),3.917,.085,.025,7.56,.17,char)
box('Back wall',4,7.746,2.01,7.79,.108,4.02,plaster)
box('Soffit',4,3.935,3.727,7.79,7.73,.114,plaster)
# Individual scuffs at the entry and under the counter.
for i in range(56):
 x=U(3.02,4.86);y=U(.16,1.49) if i<25 else U(4.61,5.11)
 box('Paving wear',x,y,.00019,U(.0016,.0093),U(.027,.123),.00020,rub,0,U(-.72,.78))
group('02 Glazing and frame')
for j in [-1,1]:
 x=4+j*3.903
 box('Outer jamb',x,.148,2.01,.194,.296,4.02,ecru,.007)
 box('Outer plinth',x,.155,.134,.194,.31,.268,stone,.003)
 mid=4+j*2.558
 for z,h in [(.113,.226),(2.918,.084)]:
  box('Window sill',mid,.138,z,2.48,.136,h,stone,.003)
 for x in [4+j*1.338,mid,4+j*3.785]:
  box('Mullion',x,.131,1.48,.036,.123,2.96,bronze,.002)
  box('Glazing gasket',x,.067,1.483,.015,.006,2.872,char)
 box('Shop glass',mid,.138,1.552,2.441,.011,2.664,glass)
 for i in range(10):
  box('Safety frit',mid+(i-4.5)*.238,.131,1.073,.089,.0015,.015,milk)
 x=4+j*1.309
 box('Shutter guide',x,.346,1.48,.022,.067,2.96,char,.002)
 box('Bronze return',x,.275,1.48,.022,.055,2.96,bronze,.002)
 for y in [.207,.406]:
  box('Recessed guide',x,y,1.48,.031,.011,2.96,bronze)
 box('Track seal',x,.258,1.48,.015,.018,2.96,char)
box('Fascia',4,.181,3.49,7.611,.219,1.06,stone,.009)
box('Fascia trim',4,.071,2.981,7.609,.021,.031,bronze,.003)
box('Backlit edge',4,.179,2.963,7.39,.155,.006,logo)
box('Access hatch',4,.838,3.245,2.836,.026,.561,stone,.009)
for j in [-1,1]:
 box('Window lintel',4+j*2.65,.517,3.311,2.38,.519,.698,maple if not isTech else pine)
area('Sign light',4,.212,2.935,6.73,.122,15,dr='Sign')
group('03 Roller shutter')
# The top guide bends into a horizontal spool. Pitch 31.4 mm per turn.
# The clear winding cavity is hidden by the removable hood.
for i in range(54):
 # Nominal 55 mm leaf, 1 mm joint. Z at upper tangent 3.242.
 a=Batch();a.cub(0,.0,.0,2.591,.014,.050,stone)
 a.cub(0,.001,.0,2.589,.001,.054,char)
 a.cub(0,-.009,.008,2.587,.004,.015,pine)
 a.cub(0,-.01,-.016,2.581,.006,.004,bronze if i==0 else char)
 m=a.end('Slat') if i<2 else common
 if i==1:common=m
 o=put(f'Slat {i:02d}',m,4,.332,.0275+i*.055)
 t=f'({.0275+i*.055-3.242:.5f}+2.967*(1-f))'
 a=f'sqrt(.0529-.01*max(0,{t}))'
 theta=f'((.23-{a})*200)'
 bind(o,'location',f'.562-{a}*cos({theta})','Closed',1)
 bind(o,'location',f'3.242+min(0,{t})+{a}*sin({theta})','Closed',2)
 bind(o,'rotation_euler','-'+theta,'Closed',0)
# Lamellae remain in an open roller box, not inside a solid block.
box('Roll hood crown',4,.552,3.596,2.89,.568,.18,char,.008)
for j in [-1,1]:
 box('Hood side',4+1.375*j,.547,3.224,.1,.507,.484,char)
