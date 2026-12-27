"""Checks for a fresh start with no autoexecution."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
name=Path(b.data.filepath).stem
missing=[o.name for o in s.objects if o.is_missing or (o.data and o.data.is_missing)]
print('MISS',name,len(s.objects),len(missing),missing[:8],flush=True)
assert not missing
assert not any(lib.is_missing or not lib.filepath.startswith('//') for lib in b.data.libraries)
assert not any(i.source=='FILE' and not i.packed_file for i in b.data.images)
if name in ('Park','Inspect'):
 review=name=='Inspect'
 for k in ['CTRL Centre','P13 lift Street','P13 lift A','P15 Market Switches','CTRL 1206','CTRL 1207','SLIDE  •  0 free   1 busy']:
  assert sum(o.name==k for o in s.objects)==1,k
 assert sum(o.get('part')=='Bay120' for o in s.objects)==14
 assert sum(o.get('P17_ID')=='Door_Studio' for o in s.objects)==1
 table(R/('Checks/Inspect_libs.csv' if review else 'Checks/Libraries.csv'),'name path parent',[[i.name,i.filepath,i.parent.name if i.parent else '-'] for i in b.data.libraries])
 tr=json.loads((R/('Data/Inspect.json' if review else 'Data/Walks.json')).read_text())
 report=[]
 for n in [0,-10,-7,-3,-1]:
  for k,q in tr.items():
   o=s.objects[k];o['Walk_m']=q['metres'][n];o.update_tag()
  b.context.view_layer.update()
  for k,q in tr.items():
   o=s.objects[k];err=(V(q['path'][n])+V((0,0,1.53))-o.matrix_world.translation).length
   assert err<.002,(o.name,err)
   dot=''
   if n==-1:
    a=V(q['target']);a.z+=46.8
    dot=(o.matrix_world.to_quaternion()@V((0,0,-1))).dot((a-o.matrix_world.translation).normalized())
    assert dot>.999
   report.append([k,n,round(q['metres'][n],4),round(err*1000,5),dot])
 table(R/('Checks/Inspect_tracks.csv' if review else 'Checks/Tracks.csv'),'track index m error_mm aim_dot',report)
 print('TRACKS',len(report),len([o for o in s.objects if 'Walk_m' in o]),flush=True)
elif name=='A_review':
 assert sum(o.get('P17_ID')=='Door_Review' for o in s.objects)==1
 print('REVIEW',len(s.objects),[lib.filepath for lib in b.data.libraries],flush=True)
