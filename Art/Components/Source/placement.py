"""Blender helper for a worker scene already saved under the same Art tree."""
from pathlib import Path
import bpy,csv
class Catalog:
 def __init__(self,art):
  self.root=Path(art).resolve()
  with (self.root/'Components/Registry.csv').open(encoding='utf-8-sig') as f:
   self.index={(r['id'],r['version']):r for r in csv.DictReader(f)}
  if not bpy.data.filepath:raise ValueError('Save the destination blend first')
 def mesh(self,key,version='v01'):
  row=self.index[(key,version)];src=(self.root/row['library']).resolve()
  def find():
   return next((m for m in bpy.data.meshes if m.library and m.name==row['mesh'] and Path(bpy.path.abspath(m.library.filepath)).resolve()==src),None)
  m=find()
  if not m:
   with bpy.data.libraries.load(str(src),link=True,relative=True) as (a,d):
    if row['mesh'] not in a.meshes:raise KeyError(key)
    d.meshes=[row['mesh']]
   m=d.meshes[0]
  if not m or m.get('version')!=version:raise ValueError((key,version))
  return m
 def place(self,collection,unique,key,xyz,rz=0,version='v01',scale=(1,1,1)):
  if unique in bpy.data.objects:raise ValueError('Instance name already used '+unique)
  obj=bpy.data.objects.new(unique,self.mesh(key,version))
  collection.objects.link(obj);obj.location=xyz;obj.rotation_euler.z=rz;obj.scale=scale
  obj['part']=key;obj['version']=version
  return obj
