"""Continuous mortar beds beneath modular tiles at the S03 threshold, portico and limestone vestibule."""
from pathlib import Path
import bpy as b
def finish(s):
 if s.name!='P15 Walk':return
 assert 'P15 Joint beds' not in b.data.collections
 c=b.data.collections.new('P15 Joint beds');s.collection.children.link(c)
 def mat(key,rgb,rough,metal=0):
  m=b.data.materials.new('P15 '+key)
  m.use_nodes=True;m.diffuse_color=(*rgb,1)
  p=m.node_tree.nodes.get('Principled BSDF')
  p.inputs['Base Color'].default_value=m.diffuse_color[:]
  p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
  return m
 fill=mat('Polymer grout',(.179,.158,.125),.786)
 sill=mat('Threshold anodised bronze',(.223,.155,.085),.34,.63)
 def slab(label,x,y,u,v,z,th,m):
  mesh=b.data.meshes.new('P15 '+label)
  mesh.from_pydata([(a,c0,h) for h in [z-th,z] for a,c0 in [(x,y),(u,y),(u,v),(x,v)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
  mesh.materials.append(m);mesh.update()
  c.objects.link(b.data.objects.new(mesh.name,mesh))
 slab('S03 sill bed',-25.49,-80.21,-16.51,-79.79,-.0045,.028,fill)
 slab('A south paving bed',-35.99,-59.991,11.99,-51.871,-.0045,.027,fill)
 slab('A limestone bed',-19.096,-36.169,-4.904,-19.944,-.0045,.035,fill)
 slab('A B1 transition',-21.021,-2.329,-16.418,-1.987,-6.117,.015,sill)
