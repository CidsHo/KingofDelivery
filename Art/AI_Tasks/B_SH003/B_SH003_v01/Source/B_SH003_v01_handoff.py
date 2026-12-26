import bpy as b,os,json
from mathutils import Vector
s=b.context.scene
v='B_SH003_v01'
materials={}
for m in b.data.materials:
 if not m.name.startswith('M_B03_'):continue
 n=m.node_tree.nodes;i=n.get('Principled BSDF').inputs
 materials[m.name]={'linearRGB':list(i['Base Color'].default_value)[:3],'metallic':i['Metallic'].default_value,'roughness':i['Roughness'].default_value,'emission_strength':i['Emission Strength'].default_value,'textures':{os.path.relpath(b.path.abspath(q.image.filepath)):q.image.colorspace_settings.name for q in n if q.type=='TEX_IMAGE'}}
json.dump(materials,open(v+'_Materials.json','w'),indent=2)
boxes={}
for o in s.objects:
 if o.type!='MESH' or o.hide_render:continue
 pts=[o.matrix_world@Vector(p) for p in o.bound_box]
 box=[(round(min(t)*100,4),round(max(t)*100,4)) for t in zip(*pts)]
 boxes[o.name]=box
 assert not all(t[1]>lo and t[0]<hi for t,lo,hi in zip(box,(220,379,98),(280,429,143))),o.name
print('ROOM',[(n,box) for n,box in boxes.items() if 'Wall' in n or 'Portal' in n or 'Ceiling' in n])
json.dump(boxes,open(v+'_Bounds_cm.json','w'),indent=1)
for o in b.data.collections['04 Replace graphics'].objects:o.hide_set(True);o.hide_render=True
b.ops.wm.save_as_mainfile(filepath=os.getcwd()+'/'+v+'_Blank.blend')
