import bpy as b,sys,csv,math,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene
shots={
 'FrontOff':('A11 Front',1290,45,0),
 'Front00':('A11 Front',600,0),'Front45':('A11 Front',600,45),'Front90':('A11 Front',600,90),'Tea':('A11 TeaFront',600,90,-1,0,90),'NightHandle':('A11 EyeDoor',1290,45,0),
 'Studio00':('Door',600,0),'Studio45':('Door',600,45),'Studio90':('Door',600,90),
 'DoorNight':('Door',1290,90),'DoorOff':('Door',1290,90,0),
 'NightEast':('P05 East',1290,90),'NightFork':('A11 South',1290,90),
 'Meeting':('A11 Door',600,90,-1,90),'Pantry':('A11 Pantry',600,90,-1,90,90),
 'South':('A11 South',600,90),'North':('A11 North',600,90),'LiftExit':('Eye | 2',600,90),'Turn':('Eye | 4',600,90),
 'End':('A11 End',600,90),'Directory':('A11 Map',600,90),'Approach':('A11 Approach',600,90),'Fork':('A11 Branch',600,90),
 'Lifts':('Eye | 1',600,90),'Gates':('A11 Entry',600,90),'Wait':('A11 Lift',600,90)}
def setup(n,t,v,override=-1,m=0,p=0):
 S.camera=D.objects[n];ctrl=D.objects['CTRL A12_1206'];ctrl['override']=float(override);ctrl.update_tag()
 for k,a in [('Studio',v),('Meeting',m),('Pantry',p)]:
  h=D.objects['Pivot '+k];h.rotation_euler.z=math.radians(h['rest']+a)
 S.frame_set(t);b.context.view_layer.update()
with open(R/'Cameras.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('View Camera Xcm Ycm Zcm DirX DirY DirZ Lens ShiftY Frame Studio Override Meeting Pantry'.split())
 for k,vals in shots.items():
  if vals[0] not in D.objects:continue
  o=D.objects[vals[0]];w.writerow([k,o.name,*[round(v*100,3) for v in o.location],*[round(v,6) for v in -o.matrix_world.col[2].xyz],o.data.lens,o.data.shift_y,*vals[1:],*[-1,0,0][len(vals)-3:]])
S.render.resolution_percentage=int(os.getenv('SIZE',100));S.cycles.samples=int(os.getenv('SAMPLES',6));S.render.use_persistent_data=True
keys=sys.argv[sys.argv.index('--')+1:]
for k in keys or shots:
 S.render.resolution_y=800 if k.startswith('Front') else 576
 setup(*shots[k]);S.render.filepath=str(Path(os.getenv('OUT',str(R/'Preview')))/('A11_v01_'+k+'.png'))
 print('VIEW',k,S.camera.name,D.objects['CTRL A12_Hall']['level'],flush=True)
 b.ops.render.render(write_still=True)
