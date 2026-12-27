sect('90 | 153 cm','Mall_Entry')
def view(name,p,t,f=20,shift=0):
 d=b.data.cameras.new(name);d.lens=f;d.clip_start=.025;d.clip_end=800;d.shift_y=shift
 o=obj('P08 '+name,d);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
 return o
shots=[
 ('Take',(-20.714,-81.607,1.53),(-20.231,-84.623,1.222),19,0),
 ('Arrive',(-.47,-60.486,1.53),(-.76,-49.676,1.731),19,.088),
 ('Arcade',(-2.47,-39.282,1.53),(-13.614,-40.542,1.67),20,.04),
 ('Gates',(-12.32,-34.8,1.53),(-11.023,-24.8,1.63),20,.054),
 ('Bank',(-11.926,-25.213,1.53),(-12,-20,1.625),20,.07),
 ('Books',(-14.404,-39.491,1.53),(-11.798,-44.262,1.73),20,.057),
 ('West',(-17.194,-39.097,1.53),(-23.351,-41.216,1.753),20,.057),
 ('East',(2.241,-39.392,1.53),(5.684,-33.224,1.709),20,.057),
 ('Court',(5.681,-27.246,1.53),(-.606,-20.686,1.93),19.5,.088),
 ('North',(-4.642,-8.378,1.53),(-14,-7.316,1.69),20,.065),
 ('Sort',(-23.879,-16.946,1.53),(-22.056,-20.662,1.425),19,.032),
 ('Receive',(-29.813,-27.533,1.53),(-29.336,-34.447,1.39),20,.039)]
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Name X Y Z AimX AimY AimZ Lens Shift'.split())
 for name,p,t,lens,shift in shots:
  view(name,p,t,lens,shift)
  w.writerow([name,*p,*t,lens,shift])
s.camera=s.objects['P08 Arcade']
s.name='ML01 complete | P08'
