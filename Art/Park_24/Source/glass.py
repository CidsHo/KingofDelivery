"""Shared light schedules and one packed atlas. Separate cells at facade and unit level."""
import bpy as b,json,math,random
from pathlib import Path
R=Path(__file__).resolve().parents[1];b.ops.wm.read_factory_settings(use_empty=True)
exec((R/'Source/geometry.py').read_text())
image=getim(R/'Graphics/Interiors.png')
mats=set();records={}
for use in ('Home','Office'):
 for i in range(12):
  home=use=='Home'
  c=(['f4d6ae','ffc593','ffbd81','d4dfea','fde4c8','ffdfba']if home else ['d6f5ff','e9f3ff','f8f4e3','b7d5ed','ffdebe','d2e2e9'])[i%6]
  # Two substations stay quiet, some tenants work late. The clock advances in minutes.
  if home:
   on=[1040,1092,1163,1101,1023,1135,1067,1183,1162,1077,1084,1035][i]
   off=[1270,1399,1409,1331,1306,1420,1371,1397,1265,1323,1366,1376][i]
   level=[1.17,2.91,1.584,1.42,3.56,.19,.72,1.53,2.24,.038,.025,.028][i]
   early=level*(.7 if i%3==1 else .014)
   track=[(0,.009),(326+i*4,.011),(348+i*4,early),(415+i*6,early),(496+i*6,.117),(on-7,.123),(on,level),(off-5,level),(off,.013),(1440,.009)]
  else:
   on=420+(i*23)%114;off=[1065,1160,1250,1311,1143,1197,1099,1202,1374,1148,1077,1158][i]
   level=[1.67,1.16,1.07,2.41,2.31,1.97,.92,1.6,1.38,1.03,.07,.041][i]
   idle=.016 if i!=5 else .38
   track=[(0,idle),(on-9,idle),(on,.16 if i<10 else .068),(946,.16 if i<10 else .068),(1024,level),(off-8,level),(off,idle),(1440,idle)]
  k='24 View '+use+' '+str(i).zfill(2)
  ma=b.data.materials.new(k);ma.use_nodes=True;t=ma.node_tree;N=t.nodes.new;L=t.links.new
  bs=t.nodes.get('Principled BSDF');p=bs.inputs
  uv=N('ShaderNodeUVMap');uv.uv_map='Rooms'
  n=N('ShaderNodeObjectInfo')
  def op(code,v,val):
   m=N('ShaderNodeMath');m.operation=code;L(v,m.inputs[0]);m.inputs[1].default_value=val
   return m.outputs[0]
  r=n.outputs['Random']
  vec=N('ShaderNodeCombineXYZ');L(op('MULTIPLY',op('FLOOR',op('MULTIPLY',r,8),0),.125),vec.inputs[0])
  a=N('ShaderNodeVectorMath');a.operation='ADD';L(uv.outputs['UV'],a.inputs[0]);L(vec.outputs[0],a.inputs[1])
  tex=N('ShaderNodeTexImage');tex.image=image;tex.extension='REPEAT';L(a.outputs[0],tex.inputs[0])
  def mul(v,color):
   f=N('ShaderNodeMixRGB');f.blend_type='MULTIPLY';f.inputs[0].default_value=1;L(v,f.inputs[1]);f.inputs[2].default_value=col(color)
   return f.outputs[0]
  L(mul(tex.outputs[0],['8794a3','81919c','607583','7d8c90'][i%4]),p['Base Color'])
  p['Roughness'].default_value=.159+.026*(i%5);p['Metallic'].default_value=.206 if home else .355
  L(mul(tex.outputs[0],c),p['Emission Color'])
  e=N('ShaderNodeValue');e.label='24 h vacancy'
  for fr,v in track:e.outputs[0].default_value=v;e.outputs[0].keyframe_insert(data_path='default_value',frame=fr)
  for curve in t.animation_data.action.fcurves:
   for pt in curve.keyframe_points:pt.interpolation='LINEAR'
  vary=op('ADD',op('MULTIPLY',r,.65),.691)
  q=N('ShaderNodeMath');q.operation='MULTIPLY';L(e.outputs[0],q.inputs[0]);L(vary,q.inputs[1]);L(q.outputs[0],p['Emission Strength'])
  ma.diffuse_color=col('536571');ma.asset_mark();mats.add(ma);records[k]=track
b.data.libraries.write(str(R/'Parts/Glazing.blend'),mats,compress=True)
(R/'Data/Occupancy.json').write_text(json.dumps(records,indent=1))
