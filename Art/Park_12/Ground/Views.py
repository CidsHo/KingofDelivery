group('99 Cameras')
sky=s.world.node_tree.nodes.get('Background')
sky.inputs[0].default_value=(.71,.86,1.,1)
bind(sky.inputs[1],'default_value','.697*(1.-f)+.045','Night')
sun=db.lights.new('Road study','SUN');sun.color=(1,.856,.739);sun.angle=.13
bind(sun,'energy','3.05*(1.-f)','Night')
ob=dot('Sun',sun);ob.rotation_euler=V((.571,.641,-.924)).to_track_quat('-Z','Y').to_euler()
shots=[]
for tag,p,q,l,h in [('Cross',(-11.31,50.78,1.53),(-12,68.48,1.675),23,.013),('Garden',(-61.09,120.45,1.53),(-57.121,128.50,1.738),21,.016),('NorthEast',(66.43,55.179,1.53),(80.433,73.97,1.441),22,.012),('Roads',(114.794,-168.376,223.386),(-8.1,-3.387,0),20,0)]:
 name='Ground_'+tag
 cam=db.cameras.new(name);cam.lens=l;cam.clip_end=1000;cam.shift_y=h
 o=dot(name,cam);o.name=name;o.location=p;o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
 shots.append([name,*[round(i*100,2) for i in (*p,*q)],l,h])
s.camera=s.objects['Ground_Cross']
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Shot X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm ShiftY'.split());w.writerows(shots)
