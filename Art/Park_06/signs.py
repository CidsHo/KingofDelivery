G=coll('13 | Separate lettering')
font=b.data.fonts.load(str(R/'Parts'/'Wayfinding.otf'));font.pack()
def lettering(key,lang,x,y,z,sz,ang,mat=paper):
 data=b.data.curves.new(key,'FONT');data.body=captions[key][lang];data.font=font;data.align_x='CENTER';data.align_y='CENTER';data.size=sz;data.resolution_u=5;data.materials.append(mat)
 o=obj('P06 label '+key+' '+('zh' if lang==0 else 'en'),data);o.location=(x,y,Z+z);o.rotation_euler=(math.pi/2,0,math.radians(ang));o['Key']=key
def arrow(x,y,z,sign):
 for u in [-1,1]:
  o=box('Chevron',x,y,z+u*.034,.101,.008,.023,brass)
  o.rotation_euler.y=sign*u*.76
# A player facing south sees +X on the left.
lettering('dir.studio',0,-11.508,-27.788,2.48,.132,180)
lettering('dir.studio',1,-11.508,-27.788,2.365,.093,180)
lettering('dir.meeting',0,-12.432,-27.788,2.48,.132,180)
lettering('dir.meeting',1,-12.432,-27.788,2.365,.093,180)
arrow(-11.138,-27.785,2.432,1)
for sign in (-1,1):
 o=box('Straight chevron',-12.047+sign*.032,-27.785,2.469,.097,.006,.019,brass);o.rotation_euler.y=sign*.74
box('Straight line',-12.047,-27.786,2.412,.019,.007,.161,brass)
for k,y,z in [('dir.meeting',-31.787,1.362),('dir.pantry',-32.63,1.557)]:
 x=-11.054 if k=='dir.meeting' else -12.91
 sign=-1 if x>-12 else 1
 angle=-90 if sign<0 else 90
 if sign<0:
  box('Meeting small backing',x,y,z,.038,.484,.149,ink,.005)
  lettering(k,1,x+sign*.021,y,z,.065,angle)
 else:
  box('Shared kitchen marker',x-.026,y,z,.057,.55,.258,deep,.009)
  lettering(k,0,x+.005,y,z+.046,.112,angle);lettering(k,1,x+.005,y,z-.060,.070,angle)
lettering('floor.number',0,-12,-36.065,1.888,.723,180)
lettering('floor.shared',0,-12,-36.061,1.463,.164,180)
lettering('floor.shared',1,-12,-36.062,1.299,.101,180)
