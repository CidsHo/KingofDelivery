"""Prepare an empty working bay by omitting 05 in the build, never by stacking geometry."""
from pathlib import Path
path=Path(__file__).resolve().parent
code=(path/'assemble.py').read_text().replace('i not in (1,5)','i not in (1,4,5)').replace('if i in (1,5)','if i in (1,4,5)')
# The original perpendicular wayfinding blade stays on the common side. The customer fixtures disappear.
exec(compile(code.split('s.camera=b.data.objects')[0],'P16','exec'))
units16['K']=(-16.04,-9.54,-pi/2,7.66,8.49)
space('K')
section('05 / Handoff guides')
def marker(name,x,y,z,w,d,h):
 e=b.data.objects.new(name,None);e.empty_display_type='CUBE';e.empty_display_size=1
 e.scale=w/2,d/2,h/2;e.rotation_euler.z=theta;e.location=here(x,y,z);col.objects.link(e)
 return e
marker('Lease limits - 7.66 x 8.49',0,4.245,1.806,7.66,8.49,3.612)
for title,v in [('Front',0.),('Back',8.49)]:
 marker(title+' axis',0,v,1.274,2.2,.018,2.548)
marker('1.8 turn test',0,1.26,.04,1.8,1.8,.08)
section('05 / Standing references')
body(-.51,.851,1.75,0,True);body(.567,.881,1.87,pi);body(-2.22,4.186,1.62,.18)
col.hide_render=True
section('05 / Edit here')
camera('CoffeeIn',here(-.646,-3.768,1.53),here(.18,3.14,1.35),23)
camera('CoffeeBack',here(.439,10.409,1.53),here(.32,4.214,1.24),23)
s.camera=b.data.objects['P16 CoffeeIn'];s.name='SH_B105 start'
s.frame_set(615)
for lib in b.data.libraries:lib.filepath='//../../Components/ShopKit.blend'
for window in b.context.screen.areas:
 if window.type=='VIEW_3D':window.spaces.active.region_3d.view_perspective='CAMERA'
b.ops.wm.save_as_mainfile(filepath=str(HERE/'Scenes/SH_B105_Start.blend'),compress=True,relative_remap=False)
