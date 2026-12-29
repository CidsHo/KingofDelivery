"""Metre primitives and circuit keys derived from the P23 component generator."""
def animate(a,k,day,night):
 for fr,f in [(0,1),(325,1),(460,0),(1000,0),(1160,1),(1440,1)]:
  setattr(a,k,night if f else day);a.keyframe_insert(data_path=k,frame=fr)
def getim(p):
 im=b.data.images.load(str(p),check_existing=True)
 if not im.packed_file:im.pack()
 return im
def new(name):
 m=b.data.materials.new("24 "+name);m.use_nodes=True
 t=m.node_tree;t.nodes.clear()
 return m,t.nodes.new,t.links.new,t.nodes.new('ShaderNodeOutputMaterial')
def col(h):
 if not isinstance(h,str):return h
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1.,)
def mat(name,h,r=.38,metal=0,glow=0,night=None,pat=None,scale=.8):
 m,N,L,O=new(name)
 p=N("ShaderNodeBsdfPrincipled");P=p.inputs
 P['Base Color'].default_value=col(h);m.diffuse_color=col(h);P['Roughness'].default_value=r;P['Metallic'].default_value=metal
 if glow or night:
  P['Emission Color'].default_value=col(h);animate(P['Emission Strength'],'default_value',glow,night if night is not None else glow)
 L(p.outputs[0],O.inputs[0])
 if pat:surface(m,pat,scale)
 return m
def surface(m,pat,scale,mix=.47):
 n=m.node_tree;N=n.nodes.new;L=n.links.new;p=next((v for v in n.nodes if v.type=='BSDF_PRINCIPLED'),None)
 if not p:return
 P=p.inputs;src=N("ShaderNodeTexCoord");uv=N('ShaderNodeVectorMath');uv.operation='SCALE';uv.inputs[3].default_value=1/scale;L(src.outputs['Object'],uv.inputs[0])
 for kind in ['Diffuse','Rough','nor_gl']:
  t=N('ShaderNodeTexImage');t.image=getim(D/'surfaces'/(pat+'_'+kind+'.jpg'));t.projection='BOX';t.projection_blend=.08
  L(uv.outputs[0],t.inputs[0])
  if kind=='Diffuse':
   v=N('ShaderNodeMixRGB');v.inputs[0].default_value=mix;v.inputs[1].default_value=P['Base Color'].default_value;L(t.outputs[0],v.inputs[2]);L(v.outputs[0],P['Base Color'])
  else:
   t.image.colorspace_settings.name='Non-Color'
   if kind=='Rough':
    v=N('ShaderNodeMath');v.operation='MULTIPLY_ADD';v.inputs[1].default_value=.44;v.inputs[2].default_value=.46*P['Roughness'].default_value;L(t.outputs[0],v.inputs[0]);L(v.outputs[0],P['Roughness'])
   else:
    v=N('ShaderNodeBump');v.inputs['Distance'].default_value=.0017;v.inputs['Strength'].default_value=.25;L(t.outputs[0],v.inputs['Height']);L(v.outputs[0],P['Normal'])
def glass(name,k=.086):
 m,N,L,O=new(name)
 a=N("ShaderNodeBsdfTransparent");a.inputs[0].default_value=(.957,.988,.997,1)
 g=N('ShaderNodeBsdfAnisotropic');g.inputs['Roughness'].default_value=.048
 v=N('ShaderNodeMixShader');v.inputs[0].default_value=k;L(a.outputs[0],v.inputs[1]);L(g.outputs[0],v.inputs[2]);L(v.outputs[0],O.inputs[0])
 return m
random.seed(2206);rnd=random.random;U=random.uniform;pick=random.choice
kit={};O=(0,0,0)
def obj(name,data,pos=O,a=0,sc=1,c=None):
 o=b.data.objects.new(name,data);(c or C).objects.link(o);o.location=pos;o.rotation_euler.z=a;o.scale=(sc,sc,sc) if type(sc) in (float,int)else sc;return o
def light(p,power,sz,color=(1,.71,.43),target=None,nt=None,sun=False):
 l=b.data.lights.new('P24 circuit','SUN' if sun else 'AREA')
 if sun:l.angle=sz
 else:l.shape='DISK';l.size=sz
 l.specular_factor=.04;l.color=color;animate(l,'energy',power,nt if nt!=None else power)
 o=obj('P24 Sun' if sun else 'P24 Wash',l,p)
 o.visible_glossy=False
 if target:o.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
 return o
def mesh(name,vs,fs,ms,ids,edge=0,register=False):
 m=b.data.meshes.new('SM_P24_'+name);m.from_pydata(vs,[],fs)
 for matl in ms:m.materials.append(matl)
 m.polygons.foreach_set("material_index",ids);m.update()
 o=obj(name,m)
 if edge:
  v=o.modifiers.new("Eased edge",'BEVEL');v.width=edge;v.segments=3;v.limit_method='ANGLE'
 if register:kit[name]=m
 return o
class Batch:
 def __init__(self):self.v=[];self.f=[];self.i=[];self.m={}
 def face(self,m,p,f=None):
  j=len(self.v);self.v.extend(p)
  for a in f if f else [range(len(p))]:
   self.f.append(tuple(j+x for x in a));self.i.append(self.m.setdefault(m,len(self.m)))
 def finish(self,name,edge=0,register=False):
  o=mesh(name,self.v,self.f,list(self.m),self.i,edge,register);self.__init__();return o
B=Batch();F=B.face;done=B.finish
def box(m,x,y,z,w,d,h,a=0):
 u,v=w*.5*cos(a),w*.5*sin(a);r,t=-d*.5*sin(a),d*.5*cos(a)
 F(m,[(x+u*i+r*j,y+v*i+t*j,Z)for Z in [z-h/2,z+h/2]for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
def rod(m,a,q,r,n=12,end=None):
 a,q=V(a),V(q);v=(q-a).normalized();u=v.orthogonal().normalized();w=v.cross(u)
 F(m,[p+R*(u*cos(t*tau/n)+w*sin(t*tau/n)) for p,R in [(a,r),(q,r if end==None else end)] for t in range(n)],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i)for i in range(n)])
def cyl(m,x,y,z,r,h,n=32):rod(m,(x,y,z),(x,y,z+h),r,n)
def between(m,p,q,z,d,h):
 x,y=p;X,Y=q;box(m,(x+X)/2,(y+Y)/2,z,math.hypot(X-x,Y-y),d,h,math.atan2(Y-y,X-x))
def plane(m,p,q,z,Z):
 F(m,[(*p,z),(*q,z),(*q,Z),(*p,Z)])
def place(name,p,a=0,sc=1):return obj(name,kit[name],p,a,sc)
def matim(name,file,glow=.15):
 m=mat(name,'ffffff',.4,0,glow);t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=getim(R/'Graphics'/file);p=t.nodes.get('Principled BSDF')
 for k in ['Base Color','Emission Color']:t.links.new(n.outputs[0],p.inputs[k])
 return m
def panel(m,p,w,h,a=0):
 x,y,z=p
 o=mesh('Print',[(x+u*cos(a),y+u*sin(a),z+v) for u,v in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]],[(0,1,2,3)],[m],[0])
 uv=o.data.uv_layers.new()
 for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=q
 return o
def offset(x,y,a,u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
def rectangle(m,x,y,z,w,d,a=0):
 F(m,[(*offset(x,y,a,i*w*.5,j*d*.5),z)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
def outline(x,y,w,d,r,n=7):
 r=min(w*.499,d*.499,r)
 return [(x+i*(w*.5-r)+r*cos((k+t/n)*pi*.5),y+j*(d*.5-r)+r*sin((k+t/n)*pi*.5)) for k,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for t in range(n+1)]
def slab(m,x,y,z,w,d,h,r,n=7):
 p=outline(x,y,w,d,r,n)
 F(m,[(u,v,z+h) for u,v in p])
 F(m,[(u,v,z) for u,v in reversed(p)])
 for i,v in enumerate(p):plane(m,p[i-1],v,z,z+h)
def rim(m,x,y,z,w,d,r,t,n=7):
 p=outline(x,y,w,d,r,n);q=outline(x,y,w-2*t,d-2*t,r-t,n)
 for i,v in enumerate(p):F(m,[(*p[i-1],z),(*v,z),(*q[i],z),(*q[i-1],z)])
