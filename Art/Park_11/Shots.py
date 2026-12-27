"""Cameras expressed in world centimetres. Interior elevations follow the occupied floor."""
group('99 Cameras')
sun=db.lights.new(sku+' Inspection sun','SUN');sun.angle=.17;sun.color=(1,.91,.811)
bind(sun,'energy','2.98*(1-f)','Night')
sun_ob=dot('Sun',sun);sun_ob.rotation_euler=V((.456,.521,-.96)).to_track_quat('-Z','Y').to_euler()
views=[]
for shot,p,q,lens,sy,mobile in [
 ('Front',(2.91,4.86,1.53),(0,14.97,1.53),22,.083,False),
 ('Lobby',(-.031,15.92,1.53),(0,25.528,1.712),17.584,.017,False),
 ('Gate',(.141,20.187,1.53),(-1.34,26.406,1.453),20,.012,False),
 ('Floor',(-1.678,26.142,1.53),(-6.731,23.906,1.318),17,.003,True),
 ('West',(-6.429,23.018,1.53),(-8.804,18.463,1.263),17.5,.002,True),
 ('East',(6.385,23.119,1.53),(8.046,18.237,1.268),17.5,.002,True),
 ('High',(52.31,-67.3,top*.832),(0,cy,top*.5),33,0.,False)]:
 key=sku+'_'+shot
 cam=db.cameras.new(key);cam.lens=lens;cam.shift_y=sy;cam.clip_start=.032;cam.clip_end=500
 o=dot(key,cam);o.name=key;o.location=(cx+p[0],p[1],p[2])
 if mobile:bind(o,'location','5.4+3.6*(f-2)+1.53','Floor',2)
 o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
 views.append([key,*[round(v*100,2) for t in [p,q] for v in (cx+t[0],t[1],t[2]+(elev(level) if mobile else 0))],lens,sy])
s.camera=s.objects[sku+'_Lobby']
with (R/(sku+'_Cameras.csv')).open('w',newline='') as out:
 w=csv.writer(out,lineterminator='\n');w.writerow('Shot X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm ShiftY'.split());w.writerows(views)
