"""Trim the assembly to a reusable 800 cm spine with its two hinged doors."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene
b.context.preferences.filepaths.save_version=0
S.camera=D.objects['A11 North']
for o in list(S.objects):
 c=o.users_collection[0].name;v=o.matrix_world.translation;x,y,z=v
 keep=False
 if c.startswith('A11 | 01'):keep=-13.11<x<-10.89 and -36.11<y<-28.01 and not ('Portal edge' in o.name or 'Portal180' in o.name)
 elif c.startswith('A11 | 02'):keep=bool((o.parent and o.parent.name in ('Pivot Pantry','Pivot Meeting')) or o.name in ('Pivot Pantry','Pivot Meeting','Flush Pantry','Flush Meeting') or o.get('fixed') in ('Pantry','Meeting'))
 elif c.startswith('A11 | 03'):keep=o.name=='B01 Meeting' or o.get('binding')=='Meeting'
 elif c.startswith('A11 | 04'):keep=True
 elif o.type=='CAMERA':keep=o.name in ['A11 North','A11 Door','A11 Approach','A11 Pantry']
 elif c.startswith('02 |') and -13.1<x<-10.9 and -36.11<y<-28.1 and z>49.60:keep=True
 elif o.name=='CTRL A12_Hall':keep=True
 if not keep:D.objects.remove(o,do_unlink=True)
for o in S.objects:
 if not o.parent and o.name!='CTRL A12_Hall':o.location+=V((13,36.1,-46.8))
for c in list(D.collections):
 if not c.objects and not c.children:D.collections.remove(c)
D.orphans_purge(do_recursive=True)
S.name='OF_011 | P1 • Local';S['Scope']='P0 spine, side doors and removable stop. World cm = local + (-1300,-3610,4680).'
b.ops.wm.save_as_mainfile(filepath=str(R/'A11_Corridor_v01.blend'),relative_remap=False)
