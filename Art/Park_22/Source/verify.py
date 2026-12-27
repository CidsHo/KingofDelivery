"""Delegate motion to Blender, and compare every generated driver to measured positions."""
from pathlib import Path
import bpy as b,math,json,os
R=Path(__file__).resolve().parents[1];s=b.context.scene
assert s.name=='P22 Park'
tracks=json.loads((R/'Data/Tracks.json').read_text())
errors=[];invalid=[];misses=[]
for key,x in tracks.items():
 o=s.objects[key]
 if len(o.animation_data.drivers)!=5:invalid.append(key)
for idx,k in enumerate(['start','half','door','end']):
 for key,x in tracks.items():
  i={'start':0,'half':len(x['path'])//2,'door':len(x['path'])-9,'end':-1}[k]
  o=s.objects[key];o['Walk_m']=x['metres'][i];o.update_tag()
 s.frame_set((615,1290)[idx%2]);b.context.view_layer.update()
 for key,x in tracks.items():
  i={'start':0,'half':len(x['path'])//2,'door':len(x['path'])-9,'end':-1}[k]
  o=s.objects[key]
  if not all(f.driver.is_valid for f in o.animation_data.drivers):invalid.append(key)
  X,Y,Z=x['path'][i];delta=math.dist(o.matrix_world.translation,(X,Y,Z+1.53))
  if delta>.015:misses.append([key,k,delta])
  errors.append(delta)
libraries=[]
for l in b.data.libraries:
 path=Path(b.path.abspath(l.filepath,library=l.parent)).resolve()
 if not path.exists()or not l.filepath.startswith('//'):libraries.append(l.filepath)
missing=[o.name for o in b.data.objects if o.is_missing]
images={os.path.relpath(Path(b.path.abspath(im.filepath,library=im.library)).resolve(),R)for im in b.data.images if im.source=='FILE' and im.filepath and not im.packed_file}
report=dict(externalImages=sorted(images),cameraCount=len(tracks),checks=len(errors),invalid=invalid,misses=misses,largestError=max(errors),missingObjects=missing,wrongLinks=libraries,camera=s.camera.name,linkedLibraries=len(b.data.libraries))
(R/'Checks/Drivers.json').write_text(json.dumps(report,indent=1))
print('CAMERA_TEST',len(errors),len(invalid),max(errors),len(misses),len(libraries),len(missing),flush=True)
assert not invalid and not misses and not libraries and not missing
