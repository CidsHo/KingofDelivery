# P06 player cameras. 153 cm above 46.80 m. No timeline camera cuts.
G=coll('30 | Player cameras')
views=[
 ('Turn',(-12,-24.55),(-12,-30.26,1.64),22,.047),
 ('East',(-9.76,-29.73),(-5.38,-28.43,1.38),19,0),
 ('Tenants',(-2.27,-29.68),(-1.34,-27.58,1.4),18,.008),
 ('South',(-12.22,-29.46),(-11.84,-33.8,1.36),18,0),
 ('Entry',(-12.65,-32.1),(-10.6,-32.8,1.4),22,0),
 ('Meeting',(-10.68,-32.53),(-7.37,-33.58,1.24),18.8,0),
 ('Review',(-9.61,-33.69),(-8.36,-33.42,.83),32,0),
 ('Reverse',(-5.64,-34.91),(-9.76,-32.88,1.21),20,0),
 ('Break',(-11.57,-33.98),(-13.66,-33.52,1.34),22,0),
 ('Pantry',(-13.31,-33.26),(-15.43,-33.65,1.35),17.6,-.031),
 ('Coffee',(-14.43,-34.23),(-15.72,-33.29,1.14),31,0)]
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Shot X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm ShiftY'.split())
 for name,xy,tar,lens,shift in views:
  d=b.data.cameras.new(name);d.lens=lens;d.clip_end=500;d.clip_start=.025;d.shift_y=shift
  o=obj('P06 '+name,d);o.location=(*xy,Z+1.53);o.rotation_euler=(V((*tar[:2],Z+tar[2]))-o.location).to_track_quat('-Z','Y').to_euler()
  w.writerow([name]+[round(i*100) for i in (*xy,Z+1.53,*tar[:2],Z+tar[2])]+[lens,shift])
s.camera=s.objects['P06 South']
s.frame_set(600)
s['P06']='153 cm | 12F | use P06 cameras | 600 day, 1095 dusk, 1290 night'
s.render.filepath='//P06.png'
with (R/'Checks/Lights.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Minute','Override','Zone','Target','Level'])
 for t,off in [(600,None),(1095,None),(1290,None),(600,'A12_1207'),(600,'A12_Pantry')]:
  s.frame_set(t)
  for k in ['A12_1207','A12_Pantry']:
   ctrl[k]['override']=0. if k==off else -1.;ctrl[k].update_tag()
  b.context.view_layer.update()
  for owner,a,key,v,name in binds:
   val=getattr(owner,a)
   assert abs(val-(0 if key==off else ctrl[key]['level']*v))<.0004,(key,name,val,v)
   w.writerow([t,off or 'Auto',key,name,round(val,4)])
for k in ['A12_1207','A12_Pantry']:
 ctrl[k]['override']=-1.;ctrl[k].update_tag()
s.frame_set(600)
b.data.orphans_purge(do_recursive=True)
for lib in list(b.data.libraries):
 assert not lib.users_id
 b.data.libraries.remove(lib)
for im in b.data.images:
 if im.source=='FILE':assert im.packed_file,im.name
print('SAVED',len(s.objects),len(b.data.images),len(binds),flush=True)
dest=R/'Scenes'/('P06_Study.blend' if kit else 'P06_A12.blend')
b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
