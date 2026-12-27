import bpy as b
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1];library=R/'Source/A_OF013_v02_Kit.blend'
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene
with b.data.libraries.load(str(R/'.Library.blend')) as (src,dst):
 dst.objects=[n for n in src.objects if n.startswith('SM_KOD_A13')]
parts=dst.objects
assert len(parts)==22
names={s.name.removeprefix('A13Slot_') for o in parts for s in o.data.materials}
with b.data.libraries.load(str(R/'Source/A_OF013_v02.blend')) as (src,dst):
 dst.materials=list(names)
for m in dst.materials:
 if m.node_tree:m.node_tree.animation_data_clear()
slots={'Cab':(-3,2.9,0),'Bridge':(-3,1.38,0),'LiftLeaf':(-1.2,2.35,1.115),'Return':(-.53,2.4,0),'Bench':(1,2.15,0),'BenchLong':(3.22,2.15,0),'Pedestal':(-3.9,-.36,0),'Reader':(-3.25,-.35,0),'NFCPad':(-2.7,-.35,0),'StandardPaddle_L':(-2.25,-.45,0),'StandardPaddle_R':(-.75,-.45,0),'WidePaddle_L':(.1,-.45,0),'WidePaddle_R':(1.88,-.45,0)}
slots.update({'Reader02':(-3.25,.02,0),'Reader03':(-3.25,.39,0),'Reader04':(-3.25,.76,0),'Print1':(2.4,-.5,0),'Print2':(2.84,-.5,0)})
for i in range(4):slots['Throw'+str(i+1)]=(.2+i*.66,.63,.3)
for o in parts:
 S.collection.objects.link(o)
 for i,m in enumerate(o.data.materials):
  o.data.materials[i]=b.data.materials[m.name.removeprefix('A13Slot_')]
 key=o.name[11:-4];o.location=slots[key];o.asset_data.description='OF_013 / '+key+' • local metres • rest pose'
for sc in b.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.shading.show_cavity=True
   v.region_3d.view_location=(0,1.2,.85);v.region_3d.view_distance=9.5;v.region_3d.view_rotation=Vector((.2,1,-.58)).to_track_quat('-Z','Y')
b.data.orphans_purge(do_recursive=True);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(library),compress=True)
b.ops.wm.open_mainfile(filepath=str(library))
print('Kit:',len(b.context.scene.objects),sum(o.asset_data is not None for o in b.context.scene.objects))

(R/'.Library.blend').unlink()
