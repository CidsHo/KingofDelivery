from pathlib import Path
import bpy as b,json,sys
R=Path(__file__).resolve().parent
s=b.context.scene
assert len([o for o in s.objects if o.name.startswith('P09 | ') and 'Closed' in o])==24
for o in s.objects:
 if o.name.startswith('P09 | ') and 'Closed' in o:o['Closed']=0.;o.update_tag()
b.context.view_layer.update()
exec(compile((R/'sweep.py').read_text(),'sweep.py','exec'),globals())
