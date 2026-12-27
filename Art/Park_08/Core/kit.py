# Geometry grouped by subassembly. Units are metres relative to 12F.
Z=0
rng=random.Random(170072)
mats={};batches={};cache={};fixtures=[]
def coll(title,par=None):
 c=b.data.collections.new('P08 | '+title);(par or s.collection).children.link(c);return c
def obj(title,data=None,c=None):
 o=b.data.objects.new(title,data);(c or group).objects.link(o);return o
root=coll('Interior')
group=coll('00 Controls',root)
controls={}
for o in s.objects:
 if o.name.startswith('CTRL '):controls[o.name[5:]]=o
def bind(o,prop,k,gain,title):
 dr=o.driver_add(prop).driver
 for n,a in [('a','level'),('b','override')]:
  t=dr.variables.new();t.name=n;t.type='SINGLE_PROP';t.targets[0].id=controls[k];t.targets[0].data_path='["'+a+'"]'
 dr.expression=f'{gain:.6f}*(a if b<0 else b)'
 fixtures.append((k,title,gain))
def color(h):return tuple((j/255)**2.2 for j in bytes.fromhex(h))+(1,)
def material(tag,col,rough=.55,metal=0,scale=0,weight=.1,axis=(1,1,1)):
 ma=b.data.materials.new('P08 '+tag);ma.use_nodes=True
 ns=ma.node_tree.nodes;wire=ma.node_tree.links.new;p=ns.get('Principled BSDF')
 rgb=color(col);p.inputs['Base Color'].default_value=rgb;ma.diffuse_color=rgb
 p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if scale:
  t=ns.new('ShaderNodeTexCoord');f=ns.new('ShaderNodeVectorMath');f.operation='MULTIPLY';f.inputs[1].default_value=axis
  n=ns.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4.5;n.inputs['Roughness'].default_value=.62
  ramp=ns.new('ShaderNodeValToRGB');wire(t.outputs['Object'],f.inputs[0]);wire(f.outputs[0],n.inputs[0]);wire(n.outputs[0],ramp.inputs[0]);wire(ramp.outputs[0],p.inputs['Base Color'])
  for e,fac,pos in zip(ramp.color_ramp.elements,[1-weight,1+weight],[.28,.75]):
   e.position=pos;e.color=tuple(min(x*fac,1) for x in rgb[:3])+(1,)
  bump=ns.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0015;bump.inputs['Strength'].default_value=.23
  wire(n.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],p.inputs['Normal'])
 mats[tag]=ma;return ma
for k,h in dict(ink='252f34',charcoal='394246',cream='eeeae4',ash='b4b7b4',moss='325953',sage='889e8e',terra='b7613f',deep='183d43',paprika='ac4528',red='a52920',honey='dea85f',navy='354861',sea='1d6871',black='121616',powder='e6e8e1',dust='958d7d',stone='c1b097',paper='f3f1ea',blue='8aa3b1',sand='c2b69c',foam='e4ceb1',leaf='457749',shoot='7b9349',pine='294c39',jade='557871',linen='c3b293',plum='654244').items():
 material(k,h,.6 if k!='black' else .29,0,110 if k in ['paper','dust','sage','moss','cream','ink','stone'] else 0)
for k,h,a in [('oak','bb9062',(1.4,18,27)),('smoked','744631',(28,22,1)),('birch','d4ba8f',(1,18,26)),('bench','845c40',(16,1.2,17))]:
 material(k,h,.43,0,3.8,.39,a)
for k,h in [('fabric','52736e'),('wool','b45d37'),('latte','bca690'),('felt','384856'),('coal','33352f'),('floor','85867f'),('fog','777976')]:
 material(k,h,.88,0,140,.32,(1,4,2))
material('limestone','c9c4b6',.37,0,2,.16)
material('enamel','eae5db',.31,0,180,.035)
material('stucco','deddd5',.84,0,95,.055)
material('brass','ba9262',.32,.72,35,.16,(1,1,9))
material('steel','929b9d',.31,.69,16,.12,(1,1,13))
material('iron','283035',.39,.55,26,.09)
material('chrome','bcbfc2',.2,.91)
material('glass','aed6d0',.15,.16)
p=mats['glass'].node_tree.nodes['Principled BSDF']
p.inputs['Alpha'].default_value=.19
material('screen','171e25',.18,.26)
textDB=json.loads((R/'Strings.json').read_text())
font=b.data.fonts.load(str(R/'Type/Shop.otf'));font.pack()
def sect(label,zone):
 global group,unit
 group=coll(label,root);unit=zone
def flush():
 for (g,label,bvl,owner),(vs,fs,mids,lookup) in list(batches.items()):
  if not vs:continue
  me=b.data.meshes.new('P08 '+label);me.from_pydata(vs,[],fs)
  for k in lookup:me.materials.append(mats[k])
  me.polygons.foreach_set('material_index',mids)
  o=obj('P08 '+label,me,g)
  if owner:o.parent=owner
  else:o.location.z=Z
  if bvl:
   mod=o.modifiers.new('Edge','BEVEL');mod.width=bvl;mod.segments=2;mod.harden_normals=True
 batches.clear()
def geo(label,v,f,k,r=0,owner=None):
 vs,fs,mids,lookup=batches.setdefault((group,label,r,owner),([],[],[],{}))
 off=len(vs);vs.extend(v);fs.extend([tuple(j+off for j in a) for a in f])
 mids.extend([lookup.setdefault(k,len(lookup))]*len(f))
def box(label,x,y,z,w,d,h,k,r=0,ang=0,owner=None):
 assert w>0 and d>0 and h>0,(label,w,d,h)
 ca,sa=cos(ang),sin(ang)
 geo(label,[(x+i*ca-j*sa,y+i*sa+j*ca,z+t) for t in (-h*.5,h*.5) for i,j in [(-w*.5,-d*.5),(w*.5,-d*.5),(w*.5,d*.5),(-w*.5,d*.5)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],k,r,owner)
def cyl(label,x,y,z,r,h,k,n=20,r2=None,bev=0):
 if r2==None:r2=r
 v=[(x+radius*cos(t*2*pi/n),y+radius*sin(t*2*pi/n),zz) for zz,radius in [(z-h*.5,r),(z+h*.5,r2)] for t in range(n)]
 geo(label,v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],k,bev)
def rod(label,start,end,r,k,n=10):
 p=V(start);q=V(end);d=(q-p).normalized();u=d.orthogonal().normalized()*r;w=d.cross(u)
 v=[a+cos(i*2*pi/n)*u+sin(i*2*pi/n)*w for a in [p,q] for i in range(n)]
 geo(label,v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],k)
def luminous(zone=None):
 zone=zone or unit;tag='lamp '+zone
 if tag not in mats:
  mat=material(tag,'f7f1d4');bs=mat.node_tree.nodes['Principled BSDF']
  bs.inputs['Emission Color'].default_value=(1,.88,.67,1)
  bind(bs.inputs['Emission Strength'],'default_value',zone,4.4,tag)
 return tag
def area(x,y,z,power,w,h,aim=(0,0,-1),tint=(1,.885,.732),zone=None):
 zone=zone or unit
 d=b.data.lights.new('P08 '+zone,'AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=tint;d.energy=power
 o=obj('P08 panel '+zone,d);o.location=(x,y,Z+z);o.rotation_euler=V(aim).to_track_quat('-Z','Y').to_euler()
 o['P05']=zone;bind(d,'energy',zone,power,o.name)
def panel(x,y,size=1.2,wide=.29,power=45,h=2.972):
 box('Lamp frame',x,y,h,size+.046,wide+.046,.043,'iron',.003)
 box('Lens',x,y,h-.021,size,wide,.013,luminous(),.003)
 if power:area(x,y,h-.047,power,max(size,.46),max(wide,.34))
def letters(label,content,x,y,z,size,deg,mat='cream',lang=''):
 d=b.data.curves.new('P08 '+label,'FONT');d.align_x='CENTER';d.align_y='CENTER';d.body=content;d.font=font;d.size=size;d.resolution_u=3;d.materials.append(mats[mat])
 o=obj('P08 | '+label+' '+lang,d);o.location=x,y,Z+z;o.rotation_euler=(pi/2,0,rad(deg));o['Key']=label;o['Lang']=lang
def plaque(key,x,y,z,deg,num='',base='ink',w=.52):
 a=rad(deg)
 def offset(u,v):return x+cos(a)*u+sin(a)*v,y+sin(a)*u-cos(a)*v
 box('Plate',*offset(0,.012),z,w,.024,.221,base,.006,a)
 box('Plate edge',*offset(-w/2+.025,.0245),z,.009,.002,.155,'brass',.0008,a)
 if num:letters('Room.DisplayId',num,*offset(-w*.211,.026),z,.157,deg)
 for j,t in enumerate(textDB[key]):letters(key,t,*offset(w*.205 if num else .008,.026),z+(.032 if j==0 else -.052),(.093 if j==0 else .066),deg,'cream' if j==0 else 'foam',['zh','en'][j])
