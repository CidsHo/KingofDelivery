"""Physical-scale exterior materials, shared by facade blocks and the detail library."""
def photo(m,k,width,colour,mix=.76,rough=.55,wall=False,bump=.48):
 m.use_nodes=True;t=m.node_tree
 t.nodes.clear();N=t.nodes.new;link=t.links.new
 bs=N('ShaderNodeBsdfPrincipled');o=N('ShaderNodeOutputMaterial');link(bs.outputs[0],o.inputs['Surface'])
 bs.inputs['Roughness'].default_value=rough
 P=N('ShaderNodeNewGeometry').outputs['Position']
 def calc(op,a,c):
  n=N('ShaderNodeMath');n.operation=op
  for j,x in enumerate([a,c]):
   if isinstance(x,(float,int)):n.inputs[j].default_value=x
   else:link(x,n.inputs[j])
  return n.outputs[0]
 def tex(noiseScale=1.):
  n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=noiseScale;n.inputs['Detail'].default_value=4.7;n.inputs['Roughness'].default_value=.64;link(P,n.inputs[0]);return n.outputs[0]
 def colorize(a,c,v,mode='MIX'):
  n=N('ShaderNodeMixRGB');n.blend_type=mode
  for j,x in enumerate((v,a,c)):
   if isinstance(x,tuple)or type(x)in (float,int):n.inputs[j].default_value=x
   else:link(x,n.inputs[j])
  return n.outputs[0]
 vec=N('ShaderNodeVectorMath');vec.operation='SCALE';link(P,vec.inputs[0]);vec.inputs['Scale'].default_value=1/width
 def use(suffix):
  file=D/'surfaces'/(k+'_'+suffix+'.jpg')
  if not file.exists():file=R.parent/'Park_22/Materials/surfaces'/file.name
  n=N('ShaderNodeTexImage');n.image=b.data.images.load(str(file),check_existing=True)
  if not n.image.packed_file:n.image.pack()
  if suffix!='Diffuse':n.image.colorspace_settings.name='Non-Color'
  n.projection='BOX';n.projection_blend=.081;link(vec.outputs[0],n.inputs['Vector'])
  return n.outputs[0]
 base=use('Diffuse');rgh=use('Rough');normal=use('nor_gl')
 tint=tuple((int(colour[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1.,)
 c=colorize(tint,base,mix)
 large=tex(.62)
 patina=calc('MULTIPLY',calc('SUBTRACT',large,.22),.89)
 if wall:
  split=N('ShaderNodeSeparateXYZ');link(P,split.inputs[0])
  decay=calc('MAXIMUM',0,calc('SUBTRACT',1,calc('MULTIPLY',split.outputs['Z'],1.94)))
  patina=calc('ADD',patina,calc('MULTIPLY',decay,calc('ADD',.26,tex(11.4))))
 c=colorize(c,(.21,.174,.128,1),calc('MINIMUM',.88,patina),'MULTIPLY')
 link(c,bs.inputs['Base Color'])
 link(calc('ADD',calc('MULTIPLY',rgh,.6),calc('MULTIPLY',rough,calc('ADD',.16,large))),bs.inputs['Roughness'])
 # Derivatives of the diffuse image set the broad relief. Box-projected normal perturbation is a preview approximation.
 n=N('ShaderNodeBump');n.inputs['Strength'].default_value=bump;n.inputs['Distance'].default_value=.012;link(base,n.inputs['Height'])
 a=N('ShaderNodeVectorMath');a.operation='SUBTRACT';a.inputs[1].default_value=(.5,.5,1);link(normal,a.inputs[0])
 v=N('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=.43;link(a.outputs[0],v.inputs[0])
 c=N('ShaderNodeVectorMath');c.operation='ADD';link(v.outputs[0],c.inputs[1]);link(n.outputs[0],c.inputs[0])
 norm=N('ShaderNodeVectorMath');norm.operation='NORMALIZE';link(c.outputs[0],norm.inputs[0]);link(norm.outputs[0],bs.inputs['Normal'])
 m.diffuse_color=tint
 return m
def patina(m,depth=.12,rate=9):
 if not m.use_nodes:return
 tree=m.node_tree;bs=next((x for x in tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
 if not bs:return
 N=tree.nodes.new;link=tree.links.new
 t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=rate;t.inputs['Detail'].default_value=4.5
 link(N('ShaderNodeNewGeometry').outputs['Position'],t.inputs['Vector'])
 c=N('ShaderNodeMixRGB');c.blend_type='MULTIPLY';c.inputs[0].default_value=depth
 pin=bs.inputs['Base Color']
 if pin.is_linked:link(pin.links[0].from_socket,c.inputs[1])
 else:c.inputs[1].default_value=pin.default_value
 link(t.outputs[0],c.inputs[2]);link(c.outputs[0],pin)
 v=N('ShaderNodeBump');v.inputs['Strength'].default_value=.25;v.inputs['Distance'].default_value=.0016;link(t.outputs[0],v.inputs['Height'])
 if bs.inputs['Normal'].is_linked:link(bs.inputs['Normal'].links[0].from_socket,v.inputs['Normal'])
 link(v.outputs[0],bs.inputs['Normal'])
