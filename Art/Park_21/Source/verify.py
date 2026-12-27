"""Validate the delivered assembly after separately saving the source blocks. No path repair."""
import bpy as b, json,os,math,hashlib
from pathlib import Path
from mathutils import Vector as V
r=Path(__file__).resolve().parents[1];s=b.context.scene;check={}
assert s.name=='P21 Park'
assert not [o for o in b.data.objects if o.is_missing]
check['libraryCount']=len(b.data.libraries)
assert all(Path(b.path.abspath(l.filepath,library=l.parent)).is_file() for l in b.data.libraries)
check['unpackedMissing']=[]
for i in b.data.images:
 if i.source!='FILE' or i.packed_file or not i.filepath:continue
 if not Path(b.path.abspath(i.filepath,library=i.library)).is_file():check['unpackedMissing'].append(i.name)
check['deliveryProps']={}
for k in ('Ticket','Bag'):
 a=s.objects['SM_KOD_CDL_'+k+'_v01'];z=s.objects['P21 | 036 '+k]
 check['deliveryProps'][k]=dict(sharedMesh=(a.data==z.data),start=list(a.matrix_world.translation),end=list(z.matrix_world.translation))
 assert a.data==z.data
assert not any('Parcel_57' in o.name for o in s.objects)
check['cameras']={}
for name,(p,t,f,h) in json.loads((r/'Data/Cameras.json').read_text()).items():
 o=s.objects['P21 '+name];obj=o.data
 check['cameras'][name]=dict(error=(o.matrix_world.translation-V(p)).length,lens=obj.lens,shift=obj.shift_y)
 assert abs(obj.lens-f)<1e-4 and abs(obj.shift_y-h)<1e-5 and check['cameras'][name]['error']<1e-4
check['cameraRails']={}
for name,record in json.loads((r/'Data/Walks.json').read_text()).items():
 if not (name.startswith('P21')or name=='P15 Walk South'):continue
 o=s.objects[name];path=record['path'];m=record['metres']
 error=[]
 for i in range(len(m)):
  o['Walk_m']=m[i];o.update_tag();b.context.view_layer.update()
  error.append((o.matrix_world.translation-V(path[i])-V((0,0,1.53))).length)
 o['Walk_m']=0;o.update_tag()
 check['cameraRails'][name]=dict(samples=len(m),maxError=max(error))
 assert max(error)<.0001
art={};fixtures={}
for o in b.data.collections['P21 Retail'].all_objects:
 if o.name.startswith('P21 artwork'):
  k=o.name.split(' ')[-1].split('.')[0]
  n=next(n for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE')
  raw=bytes(n.image.packed_file.data);assert raw==(r/'Graphics'/(k+'.png')).read_bytes(),o.name
  art[k]=art.get(k,0)+1
 if o.type=='MESH' and o.data.asset_data:
  rec=fixtures.setdefault(o.data.name,dict(uses=0,polygons=len(o.data.polygons)));rec['uses']+=1
check['artworkUses']=art
check['meshAssetsInRetail']=len(fixtures);check['assetUses']=sum(f['uses'] for f in fixtures.values())
(r/'Data/Stock.json').write_text(json.dumps(fixtures,ensure_ascii=False,indent=1))
check['gateLights']={}
for f in (615,1290):
 s.frame_set(f)
 check['gateLights'][f]=[len([o for o in b.data.collections['P21 | Gate'].objects if o.type=='LIGHT']),round(sum(o.data.energy for o in b.data.collections['P21 | Gate'].objects if o.type=='LIGHT'),4)]
(r/'Checks/Bindings.json').write_text(json.dumps(check,ensure_ascii=False,indent=1))
print('VERIFIED',s.name,check['meshAssetsInRetail'],check['assetUses'],check['cameraRails'],check['unpackedMissing'],flush=True)

