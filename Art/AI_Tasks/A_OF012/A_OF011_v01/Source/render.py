import bpy as b,sys,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=b.context.scene;O=b.data.objects
S.render.resolution_percentage=int(os.getenv('SIZE',85));S.cycles.samples=int(os.getenv('SPP',6));S.cycles.use_denoising=False;S.render.use_persistent_data=True
shots={'Read':('P1 Read',90),'Front':('P1 Front',90),'FrontHalf':('P1 Front',45),'FrontClosed':('P1 Front',0),'Closed':('Door',0),'Half':('Door',45),'Open':('Door',90),'Night':('Door',90),'Off':('Door',90),'Corner':('P1 Turn',90),'East':('East',90),'Exit':('P1 Exit',90),'South':('P0 South',90),'North':('P0 North',90),'Fork':('P1 Fork',90),'Meeting':('P0 Door',90),'Pantry':('P1 Pantry',90),'Original':('P1 Original',90),'Approach':('P0 Approach',90),'NightEast':('P05 East',90),'Gate':('Gate',0),'Wait':('Wait',0),'Stop':('Stop',0)}
for n in sys.argv[sys.argv.index('--')+1:]:
 c,a=shots[n]
 if 'Pivot Studio' in O:
  for k in ('Studio','Meeting','Pantry'):
   o=O['Pivot '+k];o['angle']=a if k=='Studio' else (90 if k==n else 0);o.update_tag()
  ctrl=O['CTRL A12_1206'];ctrl['override']=0 if n=='Off' else -1;ctrl.update_tag()
  S.frame_set(1290 if n in ['Night','Off','NightEast'] else 600)
 b.context.view_layer.update();S.camera=O[c];S.render.filepath=os.getenv('OUT','/tmp/')+n+'.png'
 print('SHOT',n,[(k,round(O['Pivot '+k].rotation_euler.z,3)) for k in ['Studio','Meeting','Pantry'] if 'Pivot '+k in O],flush=True)
 b.ops.render.render(write_still=True)
