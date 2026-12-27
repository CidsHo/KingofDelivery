s.camera=next(iter(shots.values()))
s.frame_set(1290)
b.context.view_layer.update()
def test(t,off=False):
 s.frame_set(t)
 if off:
  ctrl['A12_1206']['override']=0.0
  ctrl['A12_1206'].update_tag()
  b.context.view_layer.update()
 values={}
 for k,label,own,att,gain in bindings:
  level=ctrl[k]['level'] if ctrl[k]['override']<0 else ctrl[k]['override']
  actual=getattr(own,att)
  assert abs(actual-gain*level)<.0003,(k,label,actual,gain*level)
  values[k,label]=round(actual,6)
 if off:
  ctrl['A12_1206']['override']=-1.0;ctrl['A12_1206'].update_tag();b.context.view_layer.update()
 return values
with (R/'Checks'/(tag+'.csv')).open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['State','Minute','Zone','Object','Intensity'])
 for state,t in list(cfg['samples'].items())+([('Off',1290)] if floor else []):
  values=test(t,state=='Off')
  if state=='Night':orig=values
  if state=='Off':
   assert any(k=='A12_1206' and v>0 for (k,l),v in orig.items())
   assert all(v==(0 if k=='A12_1206' else orig[k,l]) for (k,l),v in values.items())
  for (k,l),v in values.items():w.writerow([state,t,k,l,v])
print('PASS',tag,len(bindings),flush=True)
s.frame_set(1095)
b.data.orphans_purge(do_recursive=True)
for lib in list(b.data.libraries):
 print("Import",lib.name,lib.users,len(lib.users_id))
 assert not lib.users_id
 b.data.libraries.remove(lib)
assert not b.data.libraries
assert not any(x.source=='FILE' and not x.packed_file for x in b.data.images)
for screen in b.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/('P05_'+tag+'.blend')),compress=True)
