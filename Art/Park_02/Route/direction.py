"""Removable P02 directional test. Numbers, letters, pictogram and base stay separate."""
import bpy as b,math
def place(s):
 k=b.data.collections.new('06 • South left • provisional')
 s.collection.children.link(k)
 def mat(n,col,emit):
  m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*col,1)
  sh=m.node_tree.nodes.get('Principled BSDF');sh.inputs['Base Color'].default_value=(*col,1)
  sh.inputs['Emission Color'].default_value=(*col,1);sh.inputs['Emission Strength'].default_value=emit
  return m
 green=mat('South • teal',(.007,.042,.034),0);white=mat('South • legend',(.93,.94,.81),1.5);brass=mat('South • frame',(.25,.15,.08),0)
 def plate(n,x,z,w,h,m,y=-44.94,t=.01):
  me=b.data.meshes.new(n)
  me.from_pydata([(x+a*w/2,y+v*t/2,z+c*h/2) for v in (-1,1) for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
  ob=b.data.objects.new(n,me);k.objects.link(ob);me.materials.append(m)
  return ob
 for x in (-.87,.87):plate('Rod',x,4.53,.027,1.74,brass,-44.86,.027)
 plate('Trim',0,3.32,2.6,.72,brass,-44.86,.1)
 plate('Backdrop',0,3.32,2.56,.682,green,-44.914)
 f=b.data.curves.new('BuildingID','FONT');f.body='A';f.size=.65;f.align_x='CENTER';f.align_y='CENTER';f.materials.append(white)
 ob=b.data.objects.new('Data • BuildingID',f);ob.location=(.04,-44.94,3.32);ob.rotation_euler.x=math.pi/2;k.objects.link(ob)
 me=b.data.meshes.new('Turn')
 me.from_pydata([(-.68+x,-44.94,3.32+z) for x,z in [(-.35,0),(-.12,-.215),(-.06,-.154),(-.18,-.048),(.3,-.048),(.3,.048),(-.18,.048),(-.06,.154),(-.12,.215)]],[],[tuple(reversed(range(9)))])
 me.materials.append(white);k.objects.link(b.data.objects.new('Arrow • west',me))
 for x in (.53,.99):plate('Lift',x,3.30,.032,.41,white)
 for z in (3.10,3.50):plate('Lift',.76,z,.49,.032,white)
 for x in (.68,.84):
  plate('Person',x,3.246,.081,.182,white)
  plate('Head',x,3.397,.076,.076,white)
