C=collection('Studio')
# The east opening now reads from the real 12F slab. Do not block it with tinted tower cladding.
Z=46.8
for j in range(19):
 y=-41.+j*28/18
 box(dark,5.931,y,Z+1.66,.14,.061,3.32)
 box(al,5.845,y,Z+1.66,.038,.032,3.32)
 if j<18:plane(glass('Low iron east',.047) if not j else win,(5.949,y),(5.949,y+28/18),Z+.38,Z+3.33)
 if not j:win=b.data.materials['20 Low iron east']
box(dark,5.935,-27,Z+.17,.191,28,.421)
box(stone,5.772,-27,Z+.413,.528,28,.055)
box(al,5.88,-27,Z+1.076,.13,28,.062)
for i in range(5):
 box(dark,5.536,-27,Z+.423+i*.003,.025,28,.014)
done('1206 • Recessed vent and east mullions',.004)
for o in list(b.data.collections['P19 | A12'].objects):
 if ' | Plant_' in o.name:
  z=min((o.matrix_world@V(p)).z for p in o.bound_box)
  u,v,h=o.matrix_world.translation
  place(pick(['potted_plant_01','potted_plant_02']),(u,v,z),U(0,tau),U(1.02,1.42) if z<47.1 else .79)
  b.data.objects.remove(o,do_unlink=True)
 elif ' | Lamp_' in o.name:
  u,v,h=o.matrix_world.translation
  place('desk_lamp_arm_01',(u,v,h),o.rotation_euler.z+pi+U(-.6,.6),U(.54,.73))
  b.data.objects.remove(o,do_unlink=True)
for y in [-31.85,-22.12,-19.43,-16.46]:
 place(pick(['potted_plant_01','potted_plant_02']),(5.684,y,Z+.443),U(0,tau),U(.66,.91))
matte=mat('A3 cutting mat','2b4b45',.68)
sticky=mat('Oat paper','d8c4a7',.7)
cord=mat('Braid','28272a',.59);cork=mat('Cork','b8844c',.79)
idx=-1
for y in [-30.13,-23.92,-17.71]:
 for x in [-4.52,1.83]:
  if y>-19 and x<0:continue
  for j in [-1,0,1]:
   for sign in [-1,1]:
    idx+=1;u=x+j*1.59;z=Z+.751;ang=pi if sign==1 else 0
    def near(part,a,d,dh=.001,yaw=0,k=1):
     return place(part,(u+sign*a,y+sign*d,z+dh),ang+yaw,k)
    if idx%5==2:near('binder_notebook',-.502,.492,yaw=U(-.32,.22),k=.98)
    if idx%4==0:near('potted_plant_04',.568,.175,yaw=U(0,tau),k=U(.75,1.03))
    if idx%3==1 and idx%6!=1:near('Cup',.494,.427,yaw=U(0,tau))
    if idx%4==3:near('office_notepads_note_stack',.341,.662,yaw=U(-.38,.33))
    elif idx%5==1:near('office_notepads_sticky_sheet',-.245,.705,yaw=U(-.46,.52))
    if idx%4==0 or idx==2:near('office_notepads_sticky_stack',.208,.338,yaw=U(-.18,.17))
    if idx in (1,3,9,11,12,15,24):
     near('office_notepads_a4_c',-.481,.26,dh=.009,yaw=-.35,k=.77)
    if idx%7 and idx%3:
     a=(u+sign*.096,y+sign*.135,z+.137)
     for k in range(1,14):
      w=k/13
      p=(u+sign*(.096-.264*w+.129*sin(w*pi)),y+sign*(.135-.105*w+.089*sin(w*pi)),z+.003+.134*(1-w)**5)
      rod(cord,a,p,.0036,6);a=p
    if idx in (2,4,11,19,22,27):
     for k in range(3):
      X=u+.332+k*.047;Y=y+.352+U(-.07,.05)
      rod(pick([bronze,copper,dark]),(X,Y,z+.006),(X+U(-.036,.034),Y+.156,z+.006),.005,10)
    if idx%3==2:
     cyl(cork,u+sign*.61,y+sign*.69,z,.049,.002,32)
# A swatch strip with tried combinations and a half-packed sample portfolio.
for i in range(14):
 box(pick([copper,al,cork,gold,stone,wood,matte]),-5.992+i*.201,-17.111+U(-.036,.036),47.757,.175,.247,.019,U(-.087,.056))
for u,v,typ,a in [(-5.811,-17.741,'binder_notebook',.08),(-3.19,-17.669,'office_notepads_yellow_pad',.19),(-5.956,-17.448,'Cup',0),(-5.12,-17.634,'office_notepads_a4_stack',.46)]:
 place(typ,(u,v,47.753),a)
for n in range(4):place('binder_notebook_closed',(-4.1,-17.553,47.752+n*.025),U(-.23,.26))
for j in range(8):
 x=U(-5.38,-4.46);y=U(-17.93,-17.46)
 box([sticky,wood,al][j%3],x,y,47.779,.087,.051,.003,U(-.65,.65))
done('1206 • Survey cables and veneer samples',.001)
# Window-facing pin-up rail. Coloured day/night lighting is driven by the scene clock.
for y in [-29.17,-20.12]:
 box(dark,5.126,y,Z+1.63,.021,.61,.945)
 panel(matim('Print '+str(y),'Screen1.png',0),(5.111,y,Z+1.63),.583,.389,-pi/2)
done('1206 • Print clips')
C=collection('City')
# Facade modules are instanced over three depth bands, with different slab heights and rooftop equipment.
cloud=mat('Distant concrete','94a0ac',.6,.05,.135,.008)
stucco=[mat('Concrete '+h,h,.63,.09,.77,.062) for h in ['aa9a88','a9aaaa','aba697','7c8181','8c8782']]
ice=[mat('Low e '+h,h,.26,.28,1.64,.016)for h in ('63798d','8899a8','8f9ca6','74869a','758799','8594a2')]
warm=[mat('Window '+h,h,.35,.19,.45,e*.53)for h,e in [('e5c293',1.75),('aac4cb',.9),('ffcf85',3.2),('8d9594',.36)]]
def district(idx,w,d,f,height):
 res=idx%2;cladding=pick(stucco);base=pick(ice)
 if idx>=5:cladding=cloud
 box(base,0,0,f*height*.5,d-.1,w-.1,height*f)
 for k in range(f):
  z=k*height
  box(cladding,0,0,z+.169,d+.25,w+.44,.335 if not res else .56)
  n=int(w/(3.32 if res else 2.61))
  for j in range(n):
   y=(j-(n-1)/2)*w/n
   if j%2==0:mt=base if rnd()<.84 else pick(warm)
   box(base,-d*.5-.065,y,z+height*.5,.201,.107,height-.19);box(mt,-d*.5,y,z+height*.52,.117,w/n-.069,height-.69)
   if res:
    box(cladding,-d*.5-.24,y-w/n*.47,z+height*.5,.669,.209,height)
    if j%3:
     box(cladding,-d*.5-.38,y,z+.075,.876,w/n,.147)
     box(base,-d*.5-.823,y,z+.62,.039,w/n,1.08)
     box(al,-d*.5-.83,y,z+1.16,.083,w/n,.074)
   elif k==0:box(al,-d*.5-.16,y-w/n*.48,height*f*.5,.256,.115,height*f)
  for j in range(int(d/3)):
   for side in [-1,1]:
    box(pick(ice) if rnd()<.8 else pick(warm),j*3-d*.5+1.5,side*w*.5,z+height*.52,2.794,.099,height-.67)
  if k%6==0 and not res:box(al,0,0,z+.308,d+.66,w+.68,.277)
 z=height*f
 box(cladding,0,0,z,d+.169,w+.169,.35);box(cladding,0,0,z+1.43,d*.45,w*.72,2.766)
 for j in range(6):
  box(base,-d*.225,0,z+1.5+j*.194,.11,w*.62,.135)
  box(al,-d*.341,-w*.295+j*w*.118,z+.67,d*.112,2.185,1.194)
 cyl(dark,0,0,z+2.79,.092,U(3.5,9),8)
 name='Skyline'+str(idx);model=done(name,register=True)
 b.data.objects.remove(model,do_unlink=True)
for j,dims in enumerate([(32,24,22,3.87),(36,21,26,3.08),(27,31,16,4.13),(43,22,17,3.23),(36,38,31,3.8),(35,19,21,3.18),(44,36,39,3.68),(36,22,14,3.44)]):district(j,*dims)
for x,ys in [(191,[-160,-103,-55,-3,63,119]),(327,[-234,-177,-121,-71,-13,43,107,159,218]),(463,range(-387,368,58)),(588,range(-398,419,59)),(755,range(-577,555,70))]:
 for j,y in enumerate(ys):
  i=([2,1,3,0,2,3][j] if x==191 else pick([0,1,4,2,5,6,7]))
  place('Skyline'+str(i),(x+U(-9,9),y,0),U(-.134,.148), (1,1,U(.79,1.28)))
box(stucco[3],521,0,-.56,724,1340,.58)
done('1206 • East datum')

# Reduce the unoccupied bays and switch off the extra daylight wash after closing.
for o in list(b.data.collections['P19 | A12'].objects):
 if o.type!='LIGHT':continue
 if o.name.startswith('East') or o.name in ['Ceiling.012','Ceiling.014','Ceiling.016','Ceiling.017']:
  o.data.animation_data_clear();v=o.data.energy;animate(o.data,'energy',v,v*(.013 if o.name=='East' else .12))
C=b.data.collections['P20 | Studio']
for o in list(C.objects):
 if o.name.startswith('desk_lamp_arm'):
  x,y,z=o.location
  cyl(dark,x,y,z,.082,.016,36);cyl(steel if 'steel' in globals() else al,x,y,z+.016,.023,.041,20)
for i in range(2):
 for v in range(3):
  X=-4.93+i*.68+U(-.07,.07);Y=-24.536+v*.012
  place('office_notepads_a4_'+('abc'[v]),(X,Y,47.552+v*.002),U(-.24,.32),.83)
place('binder_notebook_closed',(-5.62,-24.542,47.552),.24)
place('office_notepads_yellow_pad',(-6.673,-24.45,47.552),-.266,.92)
place('office_notepads_note_stack',(-5.741,-24.291,47.554),.23)
for i in range(7):
 x=-5.29+i*.014;y=-24.21+U(-.042,.036)
 box([matte,wood,bronze,sticky][i%4],x,y,47.554+i*.004,.132,.077,.003,-.34+.078*i)
done('1206 • Clamp bases and finish stack',.0015)
