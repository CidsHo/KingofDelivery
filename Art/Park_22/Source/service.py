"""Additive trim on the existing P15 lorry and P15/21 south loading walls."""
zone('Service')
# Details fit the existing cab. Separate mesh so traffic copies at distance stay cheap.
for side in [-1,1]:
 y=side*.664
 box(black,2.757,y,1.096,.049,.352,.357)
 box(metal,2.785,y,1.114,.014,.317,.256)
 for i in [-1,1]:
  rod(smoke,(2.789,y+i*.068,1.138),(2.807,y+i*.068,1.138),.066,20)
  rod(paint,(2.806,y+i*.068,1.138),(2.815,y+i*.068,1.138),.054,24)
 box(glaze,2.818,y,1.128,.008,.302,.159)
 box(yellow,2.79,y,.99,.03,.28,.052)
 box(smoke,2.799,y,.734,.05,.235,.091)
 box(al,2.83,y,.734,.018,.189,.054)
 for j in [-1,1]:rod(black,(2.582,side*.947,1.935+.253*j),(2.715,side*1.153,1.935+.192*j),.023)
 box(smoke,2.715,1.166*side,1.924,.109,.189,.387)
 box(metal,2.652,1.166*side,1.924,.015,.146,.324)
 rod(smoke,(2.746,side*.117,1.375),(2.76,side*.483,1.495),.011)
 rod(smoke,(2.741,side*.094,1.466),(2.73,side*.768,1.532),.018)
 box(metal,1.542,side*.979,1.386,.219,.058,.081)
 for x in [-2.381,-1.344,-.398,.676]:
  box(yellow,x,side*1.075,.963,.197,.05,.064)
 box(smoke,2.767,side*.819,1.823,.048,.041,.806)
for z in [1.276,1.324,2.241]:box(metal,2.777,0,z,.049,1.602,.027)
for i in range(4):box(metal,2.795,0,.99+.067*i,.034,.852,.018)
box(smoke,2.796,0,.455,.032,1.262,.089)
for i in range(8):box(al,2.813,(i-3.5)*.139,.453,.018,.016,.063)
for y in [-.705,0,.705]:box(yellow,2.704,y,2.357,.102,.134,.052)
asset('Lorry trim',.006)
slot('Lorry trim',-61.274,-98.267)
# Service facades. Louver blades, flashing, patched plinth, downpipes with brackets, wall packs.
for x,u,y in [(-80,-54,-94),(-48,-40,-94),(-40,-30,-95),(4,26,-94),(31,61,-96)]:
 for z,h in [(.252,.486),(3.97,.102)]:
  box(cast if h>.3 else metal,(x+u)/2,y-.054,z,u-x-.15,.096,h)
 for X in [x+.51,u-.41]:
  cyl(metal,X,y-.154,.12,.071,4.14,14)
  for z in [.41,1.62,3.37]:cyl(smoke,X,y-.154,z,.083,.057)
 for j in range(int((u-x)/5.2)):
  a=x+3.705+j*5.2
  box(smoke,a,y-.079,3.635,1.768,.124,.477)
  for k in range(7):box(al,a,y-.149,3.453+k*.06,1.648,.091,.016)
  if j%2==0:
   box(smoke,a-.964,y-.158,3.253,.333,.31,.156)
   box(dusk,a-.964,y-.221,3.171,.275,.173,.047)
 for j in range(4):
  Z=.837+j*.067
  rod(bronze,(x+.84,y-.107,Z),(x+1.64,y-.107,Z),.024,8)
 box(metal,x+1.661,y-.138,.994,.415,.23,.53)
 box(dark,x+1.651,y-.26,1.033,.304,.035,.178)
flush('Service walls')
