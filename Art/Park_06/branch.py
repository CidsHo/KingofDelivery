# Replace P04 placeholder doors and solid corridor partitions with common walls from the two interiors.
for o in list(s.objects):
 c=o.users_collection[0].name
 x,y,z=o.location
 if c=='01 | Fixed lift hall' and o.name.startswith('Data | <'):b.data.objects.remove(o,do_unlink=True);continue
 if c!='02 | Fixed east passage':continue
 remove=(abs(x+13.05)<.01 and abs(y+32.05)<.01) or (abs(x+10.95)<.01 and abs(y+33.05)<.01)
 remove|= (abs(x+13)<.13 and -33.63<y<-33.2 and 47<z<49.19) or (abs(x+11)<.12 and -32.64<y<-31.7 and 47<z<49.19)
 remove|=abs(x+2.5)<.01 and -30.09<y<-29.97
 remove|=-9.5<x<-7.55 and -29.99<y<-29.87 and z>47 and z<49
 if remove:b.data.objects.remove(o,do_unlink=True)
span('Tea north return',-13.05,-28,-31.5);span('Tea south return',-13.05,-35.7,-36.10)
span('1207 south return',-10.95,-35.55,-36.1);span('Meeting return',-10.95,-30,-31.35)
for x,y in [(-10.949,-32.6),(-13.051,-33.6)]:box('Recessed threshold',x,y,.0016,.102,.998,.0038,brass)
for x,lo,hi,exceptions in [(-12.99,-36.1,-28,(-34.13,-33.07)),(-11.01,-36.1,-30,(-33.13,-32.07))]:
 for a,d in [(lo,exceptions[0]),(exceptions[1],hi)]:
  box('Vinyl skirting',x,(a+d)/2,.057,.02,d-a,.108,iron)
# Green lightwell between the meeting room and east branch. Avoid atrium stage sky and blind reflections.
box('Return wall',.55,-30.052,1.5,10.9,.104,3,base)
box('Base east',.55,-29.991,.057,10.9,.017,.109,iron)
box('Display floor',-7.90,-30.684,.04,6,1.362,.08,stone)
box('Display ceiling',-7.90,-30.684,2.96,6,1.362,.08,stone)
box('Gallery jamb',-4.85,-30.71,1.5,.1,1.22,3,base)
box('Display plinth',-7.946,-30.342,.398,6.11,.67,.79,oak if 'oak' in globals() else wood)
box('Display lip',-7.946,-30.343,.798,6.13,.72,.048,stone,.008)
box('Display crown',-7.947,-30.327,2.787,6.105,.685,.427,base)
for i in range(6):
 x=-10.4+i
 box('Bronze rail',x,-30.061,1.686,.991,.022,1.707,clear)
 box('Inner window',x,-31.392,1.663,.98,.012,1.42,clear)
 box('Planter soil',x,-30.875,.49,.984,.712,.46,ink)
 for dx in [-.33,0,.33]:plant(x+dx,-30.804,.71,rng.uniform(.42,.71),10)
 for z in [.859,2.527]:box('Gallery bar',x,-30.059,z,1.003,.097,.058,iron)
 for z in [1.159,1.198]:box('Ceramic stripe',x,-30.037,z,.974,.006,.012,paper)
for i in range(7):
 x=-10.9+i
 box('Gallery mullion',x,-30.059,1.68,.042,.097,1.79,iron)
 box('Trim joint',x,-29.997,.404,.012,.016,.782,brass)
for i in range(3):
 x=-9.9+2*i
 box('Display diffuser',x,-30.78,2.896,1.86,.055,.03,led)
 area('Indoor garden',(x,-30.815,2.82),1.8,.85,76,(.97,1,.88))
# Pantry has a frosted internal light on the shared services side of the plate.
box('Pantry obscure glazing',-14.4,-35.71,1.64,2,.016,1.42,frost)
box('Pantry niche backing',-14.4,-36.42,1.58,2.65,.05,2.33,sage)
for x in (-15.6,-13.21):box('Side reveal',x,-36.06,1.65,.085,.68,1.72,sage)
for z in (.85,2.47):box('Head sill',-14.4,-36.06,z,2.47,.69,.11,stone)
for i in range(29):box('Reeded privacy screen',-15.41+.072*i,-36.34,1.65,.032,.074,1.59,ash)
# South corridor: framed fronts for client meeting and shared kitchen.
for x,y,sgn,top,tint in [(-11.031,-32.6,-1,2.405,wood),(-12.969,-33.6,1,2.405,sage)]:
 for u in [-.57,.57]:
  box('Reveal',x,y+u,1.175,.06,.116,2.35,tint,.003)
  box('Inlaid edge',x+sgn*.034,y+u*.932,1.15,.009,.014,2.297,brass,.002)
 box('Door head',x,y,2.289,.06,1.244,.191,tint,.004)
 box('Head trim',x+sgn*.031,y,2.365,.013,1.242,.013,brass)
 box('Under door head',x+sgn*.032,y,2.194,.023,1.124,.016,led)
 for j in range(12):
  y1=y+(.68+j*.072)*(-1 if sgn==-1 else 1)
  box('Reeded timber' if sgn==-1 else 'Ceramic tile',x-sgn*.011,y1,1.233,.048,.049 if sgn==-1 else .069,2.263,tint,.003)
# Warm seat-height timber panelling with rubbed corners.
box('Wayfinding end wall',-12,-36.087,1.497,1.995,.025,2.99,deep)
for i in range(20):box('Lower boards',-12.95+.10*i,-36.065,.422,.092,.039,.844,wood,.002)
box('End cap',-12,-36.041,.861,2,.124,.041,brass)
box('Wall wash trim',-12,-36.026,2.855,2,.117,.095,ink)
box('Wall wash',-12,-36.026,2.802,1.9,.082,.012,led)
area('End wash',(-12,-35.76,2.727),1.72,.17,32,(1,.72,.47),(0,-.45,-1))
box('Return bench',-12,-35.80,.426,1.75,.43,.064,ash,.018)
for x in [-12.72,-11.28]:box('Bench bracket',x,-35.84,.196,.055,.39,.392,ink)
for j in range(38):
 x=rng.choice([-12.95,-11.051])
 y=rng.choice([-31.22,-34.77,-35.08])+rng.uniform(-.18,.18)
 z=rng.choice([.16,.24,.69])+rng.uniform(-.038,.038)
 o=box('Rub at cart height',-12.999 if x<-12 else -11.001,y,z,.0013,rng.uniform(.016,.089),rng.uniform(.001,.004),scuff)
 o.rotation_euler.x=rng.uniform(-.19,.21)
run('signs.py')
