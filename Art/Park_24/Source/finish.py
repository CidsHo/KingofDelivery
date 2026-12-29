"""Full-width rolled lath assemblies. Each unscaled lath feeds into the overhead cassette."""
dark=mat('EPDM','242629',.74);anod=mat('Guide','55595A',.33,.58)
edge=mat('Bright edge','B4B0A5',.31,.74);oil=mat('Threshold','756E63',.69,.21)
slates=[mat('Roll metal '+str(i),v,.38,.51) for i,v in enumerate(['726E65','728183','897966','68726F'])]
brass=mat('Bronze rail','9A744B',.31,.76)
amber=mat('Safety indicator','FFA459',.35,.0,1.8)
def roller(k,idx,u,v,w,h):
 a=minute(rows[k]['open']);z=minute(rows[k]['close']);ang=yaw(k)
 t=round(h/.084);pitch=h/t
 profile=slates[list(storefront).index(k)%4]
 name='Roll '+str(w)+' '+str(h)+' '+profile.name
 if name not in kit:
  # Cross section folded to form weather lips and two continuous ribs.
  outline2=[(.009,0),(-.006,0),(-.006,.07),(-.015,.115),(-.016,.24),(-.012,.28),(-.012,.32),(-.016,.37),(-.016,.82),(-.012,.91),(.009,.91)]
  for i,((y,x),(ny,nx)) in enumerate(zip(outline2,outline2[1:]+outline2[:1])):
   F(dark if i in [0,1,9] else edge if i in [4,8] else profile,[(-w/2,y,x*pitch),(w/2,y,x*pitch),(w/2,ny,nx*pitch),(-w/2,ny,nx*pitch)])
  box(dark,0,0,pitch*.958,w,.013,pitch*.087);prefab(name)
 for j in range(t):
  o=place(name,spot(k,u,v),ang);o.name=f'24 {k} track {idx} rib {j:02}'
  base=j*pitch
  keys(o,'location',[(0,base),(a-4,base),(a-2-2*j/t,h),(z+2*j/t,h),(z+2,base),(1440,base)],axis=2)
  if not j:audit['shops'][k]['feet'].append(o.name)
 box(anod,0,.001,.044,w,.054,.081);box(dark,0,0,.008,w,.065,.015)
 for x in [-.39*w,0,.39*w]:
  box(edge,x,-.029,.046,.085,.007,.051);rod(dark,(x,-.033,.045),(x,-.036,.045),.007)
 o=emit(k+' bottom seal',spot(k,u,v),ang,.002)
 keys(o,'location',[(0,0),(a-4,0),(a-2,h),(z,h),(z+2,0),(1440,0)],axis=2)
 for f in [-1,1]:
  x=f*w*.5;box(anod,x,0,h*.5,.061,.086,h);box(edge,x+f*.019,-.046,h*.5,.007,.006,h)
  for i in range(5):rod(dark,(x,-.04,.172+i*.501),(x,-.045,.172+i*.501),.004,8)
 box(anod,0,0,h+.058,w+.095,.159,.132);box(dark,0,-.077,h+.019,w+.085,.012,.026)
 box(edge,0,-.084,h+.117,w+.066,.013,.007)
 box(amber,-w*.49,-.047,1.1,.01,.006,.023)
 emit(k+' cassette',spot(k,u,v),ang,.002)
def badge(k,tip,track,u,v,h,w,rev=False):
 box(anod,0,0,0,w+.014,.021,w*.613+.012)
 o=emit(k+' backplate',spot(k,u,v,h),yaw(k),.004)
 timed(o,k,track,rev)
 timed(panelat(k,tip,u,v-.0114,h,w,w*.613),k,track,rev)
for k in storefront:
 C=collection('Portal '+k)
 if G=='Belt':
  for idx,(u,w) in enumerate([(0,2.374),(-2.232,1.904),(2.232,1.904)]):roller(k,idx,u,-2.349,w,2.517)
  v=-2.392;entr=-2.20;radius=1.164
 elif G=='Street':
  roller(k,0,0,-.127,1.951,2.8);v=-.17;entr=0;radius=.95
 elif G=='Old':v=.132;entr=0;radius=1.14
 else:v=.246;entr=0;radius=1.17
 badge(k,k+'_Closed','Plate',0,v,1.486,.624)
 u=-(radius+.367)
 if G!='Belt':
  box(anod,u,-.056,1.623,.443,.032,.289)
  emit(k+' trading plaque',spot(k,0,0),yaw(k),.008)
  panelat(k,k+'_Hours',u,-.073,1.623,.423,.273)
 # Last orders is a separate removable card hanging from the side rail.
 timed(panelat(k,'Label_last',radius+.214,(-2.413 if G=='Belt' else -.093),1.319,.372,.141),k,'Last')
 rnd=rand('entry'+k)
 box(anod,0,entr-.021,.013,radius*2,.135,.019)
 for j in range(5):box(edge,0,entr-.075+.024*j,.023,radius*2,.008,.003)
 for f in [-1,1]:
  for x in [radius-.065,radius-.152]:cyl(dark,x*f,entr-.015,.023,.006,.0018,12)
 for j in range(49):
  x=rnd.gauss(.21,.348)*(-1 if j%2 else 1);y=entr-.089+rnd.random()*.138
  box(rnd.choice([dark,oil,edge]),x,y,.025,rnd.uniform(.0008,.003),rnd.uniform(.019,.093),.0005,rnd.gauss(0,.22))
 emit(k+' worn sill',spot(k,0,0),yaw(k))
 # Modest independent refuge light remains under the lintel.
 if G=='Belt':
  o=light(spot(k,-.31,-2.613,2.478),0,.58,(1,.76,.49),spot(k,0,-2.306,1.31),3.4)
  o.name='24 '+k+' night access'
  box(anod,-.31,-2.59,2.556,.761,.19,.06);box(amber,-.31,-2.608,2.518,.69,.063,.014)
  emit(k+' security strip',spot(k,0,0),yaw(k),.004)
