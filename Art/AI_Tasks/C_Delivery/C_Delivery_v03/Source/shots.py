import bpy as b,sys,os,json,csv,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[1];P=json.loads((R.parents[2]/'Park_05/Profile.json').read_text())
S=b.context.scene;D=b.data;shop=D.objects['S03 | Controls'];ctl=D.objects['CTRL Orders']
S.render.use_persistent_data=True;S.cycles.samples=int(os.getenv('SAMPLES',6));S.render.resolution_percentage=int(os.getenv('SIZE',90))
exec((R/"Source/passes.py").read_text());passes=prepare(S)
with open(R/'Checks'/os.getenv('LOG','Lighting.csv'),'w',encoding='utf-8-sig') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Shot Minute Camera Exposure Sun Interior Sign PickupScreen Public Floor Order'.split())
 for key in sys.argv[sys.argv.index('--')+1:]:
  t=P['samples']['Night' if key.endswith('Night') else 'Day']
  num=int(key[0:2]);cam='Pickup + display' if 'Shop' in key else 'Stance' if 'Eye' in key else '036 paper' if num==36 else '037 shoe'
  S.camera=D.objects['CDL | '+cam];S.frame_set(t)
  for k,chan in [('Interior','Mall_Shops'),('Sign','Mall_Sign'),('Public','Mall_Entry')]:
   d=np.array(P['channels'][chan]);shop[k]=float(np.interp(t,*d.T))
  shop['Sun']=float(t==600);shop['PickupScreen']=1.;shop['Text']=shop['Data']=float('Blank' not in key);shop.update_tag()
  ctl['Order']=num;ctl['Floor09']=int('Floor09' in key);ctl.update_tag();b.context.view_layer.update()
  w.writerow([key,t,cam,S.view_settings.exposure,*[shop[k] for k in ['Sun','Interior','Sign','PickupScreen','Public']],9 if ctl['Floor09'] else 12,f'{num:03}'])
  S.render.filepath=str(Path(os.environ['OUT'])/('CDL_v03_'+key+'.png'));clean(S,S.render.filepath,passes)
