import bpy as b
from mathutils import Vector as V
def camera(k,at,aim,lens,shift=0.):
 d=b.data.cameras.new('P16 '+k);d.lens=lens;d.shift_y=shift;d.clip_start=.02;d.clip_end=300
 o=b.data.objects.new(d.name,d);b.context.scene.collection.objects.link(o);o.location=at;o.rotation_euler=(V(aim)-V(at)).to_track_quat('-Z','Y').to_euler()
def local(k,bay,a,t,l,sy=0):
 def world(q):
  x,y,z=q
  return (-21.41-y,-17.53+x,z-6.12) if bay=='F' else (-16.04+y,-30.64-x,z-6.12)
 camera(k,world(a),world(t),l,sy)
local('Shelf','B',(.93,5.08,1.53),(2.72,8.06,1.297),32)
local('Binding','B',(2.01,6.68,1.46),(2.233,8.07,1.381),54)
local('Bouquet','F',(.101,.062,1.53),(2.19,1.295,1.191),36)
local('Flowerhall','F',(-.746,-3.83,1.53),(.06,1.467,1.255),23,.005)
local('Reader','B',(-1.267,-3.49,1.53),(.396,3.971,1.299),22,.015)
local('Bookroom','B',(-.683,.446,1.53),(.46,5.374,1.392),24,.052)
local('Fit','F',(-2.22,-4.45,1.53),(-.13,-.78,1.172),24,.041)
camera('Lane',(-19.174,-14.075,-4.59),(-18.316,-23.347,-4.708),22,.048)
local('FlowerFit','F',(-.746,-3.83,1.53),(.06,1.467,1.255),23,.005)
local('ReaderFit','B',(-1.267,-3.49,1.53),(.396,3.971,1.299),22,.015)
local('Petals','F',(.585,.811,1.476),(1.804,1.453,1.239),56)
local('Reverse','B',(-.522,9.395,1.53),(.713,3.983,1.318),24,.022)
