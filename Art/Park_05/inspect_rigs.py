"""Open the saved scenes without automatic script execution. Check time, light switches, and camera continuity."""
from pathlib import Path
import bpy as b,csv,sys,math
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from clock_profile import sample,channels,profile
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
with (R/'Checks'/'Reload.csv').open('w',newline='') as out:
 w=csv.writer(out,lineterminator='\n')
 w.writerow(['Scene','Minute','SunPower','SkyPower','ZoneCount','LuminaireCount','OverrideTests','ExternalFiles'])
 for tag in argv or ['Kit','Floor','Street']:
  b.ops.wm.open_mainfile(filepath=str(R/'Scenes'/('P05_'+tag+'.blend')),load_ui=False,use_scripts=False)
  s=b.context.scene
  assert not b.data.libraries
  assert not any(x.source=='FILE' and not x.packed_file for x in b.data.images)
  assert s.frame_start==0 and s.frame_end==1440
  ctrl={k:s.objects['CTRL '+k] for k in channels}
  sun=next(o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN')
  sky=s.world.node_tree.nodes.get('Background').inputs[1]
  ls=[o for o in s.objects if o.type=='LIGHT' and 'P05' in o]
  assert len(ls)>0
  markers=[0,333,600,975,1095,1101,1290,1333,1440]
  for t in markers:
   s.frame_set(t);p=sample(t)
   assert abs(sun.data.energy-p['Sun'])<1e-4 and abs(sky.default_value-p['Sky'])<1e-4
   assert all(abs(obj['level']-p[k])<1e-4 for k,obj in ctrl.items())
   assert all(o['override']==-1 for o in ctrl.values())
   active=0
   if t==1290:
    for group in sorted(set(o['P05'] for o in ls)-{'EastFill'}):
     now={o.name:o.data.energy for o in ls}
     target=ctrl[group]
     for override in [1.,0.]:
      target['override']=override;target.update_tag();b.context.view_layer.update()
      for o in ls:
       if o['P05']==group:assert (o.data.energy>0)==bool(override),(tag,o.name,o.data.energy)
       else:assert abs(o.data.energy-now[o.name])<.0001
     target['override']=-1.;target.update_tag();b.context.view_layer.update()
     active+=1
   w.writerow([tag,t,round(sun.data.energy,5),round(sky.default_value,5),len(ctrl),len(ls),active,0])
  print('Verified saved',tag,len(ls),'lights',flush=True)
