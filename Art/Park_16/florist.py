space('F');shell(True)
section('F / tile and oak')
for j in range(6):
 x=(j-2.5)*1.2
 place('Lining_Lime',x,3.809,2.107)
 for z in (1.159,1.609,2.059):
  for k in (-1,1):place('Faience',x+k*.30,3.765,z)
 place('Service_Enamel',x,3.388,.006)
for j in range(3):
 x=-2.4+2.4*j
 block16(x,3.729,2.296,2.4,.051,.024,brass)
 for k in (-1,1):place('Wall120',x+k*.6,3.551,2.38)
for j in (-1,1):
 for k in range(3):place('Lining_Lime',j*3.781,.67+k*1.2,1.67,-j*pi/2)
for j in range(11):
 x=-3.14+.706*j
 if j<4 or j>=7:potted(x,3.527,2.4,J(-pi,pi),J(.67,1.09))
for x in [-.488,-.209,.24,.49]:place(fixture('RibbedCarafe'),x,3.516,2.4,J(-2,2))
for i in range(5):block16(0,3.693,2.541+i*.017,7.28,.072,.006,brass)
block16(0,3.688,2.511,7.336,.083,.023,glo)
flush('Florist valance',.002)
section('F / workroom')
for i in [-3.,-1.8]:place('Service_Enamel',i,1.468,.006)
for j in range(2):place('Rolls',-3.268+j*.439,3.479,.926,J(-.091,.04))
for j in range(3):place('Ribbon',-2.24+.145*j,3.239,.926)
place('Faucet',-.712,3.573,.926)
block16(-.708,3.343,.932,.643,.391,.013,zinc);block16(-.708,3.343,.941,.589,.346,.007,steel)
for i in range(13):block16(-.161+i*.028,3.341,.931,.014,.352,.009,zinc)
flush('Stainless drainboard',.002)
for j in range(5):
 x=.365+j*.294;place(fixture('RibbedCarafe') if j!=3 else fixture('AmberPair'),x,3.487,.926,J(-1,1))
for j in range(3):bunch(2.067+j*.537,3.473,.926,['Gum Garden','White','Dawn Cream'][j],'Tin',j!=0)
place(fixture('Cup_Lite'),-1.563,1.581,.926,.83);place('ReadingCopy',-2.154,1.438,.926,-.12)
place(fixture('SeaBowl'),-2.633,1.363,.926);place('Ribbon',-3.008,1.683,.926)
bunch(-3.357,1.51,.926,'Gum Cream','Ash',True,.84)
place(fixture('Bag_Lite'),-1.897,3.347,.926,-.075)
for j in range(11):place('Clipping',J(-1.89,-1.317),J(1.174,1.407),.926,J(-pi,pi),(1,1,.14))
section('F / stock')
# A progression from quick-grab posies through to tall loose stock.
for i,(x,y,h,t,m,w) in enumerate([
 (1.549,.911,42,'Damask Garden White','Enamel',False),(2.14,.889,68,'Garden Garden Cream','Tin',True),
 (2.724,.819,42,'Dawn White','Ash',False),(3.312,.86,68,'Sun Gum','Tin',False),
 (1.55,1.515,68,'Sun Cream Sun','Tin',False),(2.136,1.469,86,'Damask Damask White','Ash',False),
 (2.752,1.483,68,'Dawn Dawn Gum','Enamel',True),(3.368,1.521,42,'','Tin',False),
 (1.665,2.123,86,'Gum White Cream','Enamel',False),(2.277,2.184,68,'Gum','Tin',False),
 (2.891,2.143,86,'Sun Sun','Tin',True),(3.466,2.172,86,'Gum Garden','Tin',False)]):
 place('Stand'+str(h),x,y,.006)
 bunch(x+J(-.033,.033),y+J(-.036,.036),.006+h/100,t,m,w)
 if i in (1,3,5,6):
  for a in range(3):place('Clipping',x+J(-.172,.14),y-.201,.006+h/100,J(-.6,1.2),(1,1,.091))
for x in [-2.89,-1.795,1.73,2.84]:pendent(x,1.468)
spot(0,1.878,3.41,4.42,1.68,315,(.98,.949,.856))
spot(2.273,.345,3.174,2.18,.732,128,(1,.873,.711),(1.796,1.519,1.067))
spot(-2.214,2.066,3.324,2.15,.812,107)
spot(0,3.015,2.314,6.41,.199,49,(1,.846,.676),(0,3.695,1.42))
spot(1.383,-.416,2.747,1.74,.53,67,(1,.644,.34),(1.997,1.328,1.078),True)
section('F / florist tools')
place('Shears',-1.791,1.316,.926,-1.132);place('Twine',-3.031,1.297,.926,-.88)
place('Till',-2.755,1.622,.926,-.056)
place('Shears',-1.361,3.348,.926,.97);place('Twine',-1.692,3.273,.926,-.14)
for i in range(2):
 x=3.566;v=.887+1.222*i
 place('Wall120',x,v,1.926,-pi/2)
 for j in range(2):
  y=v+(j-.5)*.57
  if (i+j)%2:potted(x,y,1.9455,1.7*i+j,.77)
  else:
   place('Cartons',x,y,1.9455,-pi/2)
   place('Cartons',x,y,2.0995,-pi/2-.062)
# Pinned kraft packets and an offcut rail behind the workbench
bar((-3.41,3.649,1.843),(-.92,3.649,1.843),.018,brass)
for x in [-3.41,-.92]:bar((x,3.649,1.844),(x,3.764,1.844),.018,brass)
for i in range(6):
 x=-2.381+.259*i;h=.233+J(.01,.17)
 block16(x,3.646,1.809-h*.5,.178,.006,h,[ivory,tape,cream][i%3],J(-.31,.21))
 block16(x,3.635,1.819,.042,.021,.067,cham)
 block16(x+.013,3.611,1.744,.104,.003,.008,palette['pine'])
flush('Hanging offcuts',.002)
