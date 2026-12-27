sect('90 | Walkthrough','Core')
shots=[
 ('LiftWest',(-11.58,-22.067,1.53),(-15.49,-25.608,1.37),20),
 ('Private',(-15.247,-26.958,1.53),(-17.621,-26.196,1.276),21),
 ('Link',(-19.152,-21.141,1.53),(-22.103,-20.348,1.518),18),
 ('North',(-21.812,-14.629,1.53),(-16.83,-15.416,1.541),21),
 ('Architect',(-19.254,-13.415,1.53),(-22.527,-9.061,1.242),20),
 ('Finance',(-5.232,-13.593,1.53),(-1.711,-9.19,1.383),20),
 ('Reading',(-23.463,-17.807,1.53),(-26.895,-18.135,1.232),20),
 ('Photo',(-.593,-17.731,1.53),(3.395,-16.166,1.202),21),
 ('West',(-19.927,-22.765,1.53),(-23.973,-26.375,1.251),20),
 ('South',(-12.143,-31.024,1.53),(-12.026,-36.963,1.523),20),
 ('Lounge',(-10.644,-38.202,1.53),(-6.206,-37.646,1.23),20),
 ('Wash',(-5.929,-16.578,1.53),(-4.504,-18.702,1.409),19),
 ('Stair',(-16.391,-16.512,1.53),(-18.747,-17.413,1.45),20)]
if '--final' in sys.argv:
 path=R/'East/Cameras.csv'
 if path.is_file():
  for r in list(csv.reader(path.open(encoding='utf-8-sig')))[1:]:
   shots.append((r[0],(float(r[1])*.01,float(r[2])*.01,1.53),(float(r[4])*.01,float(r[5])*.01,float(r[6])*.01-Z),float(r[7])))
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Shot X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm'.split())
 for name,p,t,lens in shots:
  d=b.data.cameras.new(name);d.lens=lens;d.clip_start=.025;d.clip_end=710
  o=obj('P07 '+name,d);o.location=(*p[:2],Z+p[2]);o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
  w.writerow([name,round(p[0]*100),round(p[1]*100),round((Z+p[2])*100),round(t[0]*100),round(t[1]*100),round((Z+t[2])*100),lens])
s.camera=s.objects['P07 Architect']
with (R/'Checks/Lighting.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Zone Name Nominal'.split());w.writerows(fixtures)
