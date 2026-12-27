# Geometry grouped by subassembly. Units are metres relative to 12F.
Z=46.8
rng=random.Random(170072)
mats={};batches={};cache={};fixtures=[]
def coll(title,par=None):
 c=b.data.collections.new('P07 | '+title);(par or s.collection).children.link(c);return c
def obj(title,data=None,c=None):
 o=b.data.objects.new(title,data);(c or group).objects.link(o);return o
root=coll('North and south wings')
group=coll('00 Controls',root)
controls={}
profile=json.loads((R/'Profile.json').read_text())
for k,pairs in profile['channels'].items():
 o=s.objects.get('CTRL '+k)
 if o is None:
  o=obj('CTRL '+k);o.empty_display_size=.061;o['override']=-1.
  o.id_properties_ui('override').update(min=-1,max=1,description='−1 follows clock • 0 off • 1 on')
  for t,v in pairs:o['level']=float(v);o.keyframe_insert(data_path='["level"]',frame=t)
  for fc in o.animation_data.action.fcurves:
   for v in fc.keyframe_points:v.interpolation='LINEAR'
 controls[k]=o
def bind(o,prop,k,gain,title):
 dr=o.driver_add(prop).driver
 for n,a in [('a','level'),('b','override')]:
  t=dr.variables.new();t.name=n;t.type='SINGLE_PROP';t.targets[0].id=controls['A12_'+k];t.targets[0].data_path='["'+a+'"]'
 dr.expression=f'{gain:.6f}*(a if b<0 else b)'
 fixtures.append((k,title,gain))
def color(h):return tuple((j/255)**2.2 for j in bytes.fromhex(h))+(1,)
def material(tag,col,rough=.55,metal=0,scale=0,weight=.1,axis=(1,1,1)):
 ma=b.data.materials.new('P07 '+tag);ma.use_nodes=True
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
font=b.data.fonts.load(str(R/'Type/Office.otf'));font.pack()
def sect(label,zone):
 global group,unit
 group=coll(label,root);unit=zone
def flush():
 for (g,label,bvl,owner),(vs,fs,mids,lookup) in list(batches.items()):
  if not vs:continue
  me=b.data.meshes.new('P07 '+label);me.from_pydata(vs,[],fs)
  for k in lookup:me.materials.append(mats[k])
  me.polygons.foreach_set('material_index',mids)
  o=obj('P07 '+label,me,g)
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
 d=b.data.lights.new('P07 '+zone,'AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=tint;d.energy=power
 o=obj('P07 panel '+zone,d);o.location=(x,y,Z+z);o.rotation_euler=V(aim).to_track_quat('-Z','Y').to_euler()
 o['P05']='A12_'+zone;bind(d,'energy',zone,power,o.name)
def panel(x,y,size=1.2,wide=.29,power=45,h=2.972):
 box('Lamp frame',x,y,h,size+.046,wide+.046,.043,'iron',.003)
 box('Lens',x,y,h-.021,size,wide,.013,luminous(),.003)
 if power:area(x,y,h-.047,power,max(size,.46),max(wide,.34))
def letters(label,content,x,y,z,size,deg,mat='cream',lang=''):
 d=b.data.curves.new('P07 '+label,'FONT');d.align_x='CENTER';d.align_y='CENTER';d.body=content;d.font=font;d.size=size;d.resolution_u=3;d.materials.append(mats[mat])
 o=obj('P07 | '+label+' '+lang,d);o.location=x,y,Z+z;o.rotation_euler=(pi/2,0,rad(deg));o['Key']=label;o['Lang']=lang
def plaque(key,x,y,z,deg,num='',base='ink',w=.52):
 a=rad(deg)
 def offset(u,v):return x+cos(a)*u+sin(a)*v,y+sin(a)*u-cos(a)*v
 box('Plate',*offset(0,.012),z,w,.024,.221,base,.006,a)
 box('Plate edge',*offset(-w/2+.025,.0245),z,.009,.002,.155,'brass',.0008,a)
 if num:letters('Room.DisplayId',num,*offset(-w*.211,.026),z,.157,deg)
 for j,t in enumerate(textDB[key]):letters(key,t,*offset(w*.205 if num else .008,.026),z+(.032 if j==0 else -.052),(.093 if j==0 else .066),deg,'cream' if j==0 else 'foam',['zh','en'][j])
def room(x1,y1,x2,y2,mat='floor',tile=.75):
 # Local slabs rest on the finished structural datum.
 w=x2-x1;d=y2-y1
 nx=math.ceil(w/tile);ny=math.ceil(d/tile)
 for i in range(nx):
  for j in range(ny):
   x=x1+(i+.5)*w/nx;y=y1+(j+.5)*d/ny
   k='fog' if mat=='floor' and (i+j)%2 else mat
   box('Flooring',x,y,.002,w/nx-.001,d/ny-.001,.004,k,.00035)
 box('Ceiling',x1+w/2,y1+d/2,3.04,w,d,.08,'stucco')
 for i in range(1,math.ceil(w/.6)):box('Ceiling grid',x1+i*.6,y1+d/2,2.997,.009,d,.006,'ash')
 for j in range(1,math.ceil(d/.6)):box('Ceiling grid',x1+w/2,y1+j*.6,2.998,w,.009,.004,'ash')
def wall(x1,y1,x2,y2,mat='stucco',width=.1):
 d=math.hypot(x2-x1,y2-y1);a=math.atan2(y2-y1,x2-x1)
 for z,h,k,w in [(1.501,3.002,mat,width),(.053,.097,'iron',width+.021),(.112,.008,'steel',width+.012)]:
  box('Partition' if h>2 else 'Skirting',(x1+x2)/2,(y1+y2)/2,z,d,w,h,k,.0012,a)
# Door normals face visitor along local -Y. Installation centre is the middle of the opening.
def door(key,x,y,deg,number='',col='moss',closed=False,glazed=False):
 a=rad(deg)
 def xy(u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
 def bit(tag,u,v,z,w,d,h,c,be=.002):box(tag,*xy(u,v),z,w,d,h,c,be,a)
 for u in [-.557,.557]:
  bit('Jamb',u,0,1.151,.082,.162,2.302,'iron');bit('Jamb',u,-.083,1.15,.039,.009,2.3,'brass')
 bit('Jamb',0,0,2.271,1.06,.167,.062,'iron')
 bit('Lintel',0,0,2.65,1.2,.10,.7,'stucco')
 bit('Threshold',0,0,.005,1.036,.176,.007,'steel')
 name=number or key
 pivot=obj('P07 | Swing '+name);pivot.location=(*xy(-.504,.052),Z)
 pivot['degree']=0.0 if closed else 94.;pivot.id_properties_ui('degree').update(min=0,max=94)
 d=pivot.driver_add('rotation_euler',2).driver;t=d.variables.new();t.name='u';t.type='SINGLE_PROP';t.targets[0].id=pivot;t.targets[0].data_path='["degree"]';d.expression=f'{a:.7f}+u*0.01745329251994'
 def leaf(u,v,z,w,d,h,c,r=.002):box('Leaf '+name,u,v,z,w,d,h,c,r,owner=pivot)
 for u in [.04,.966]:leaf(u,-.029,1.119,.080,.051,2.206,col)
 for z,h in [(.128,.224),(2.156,.132)]:leaf(.503,-.029,z,.852,.051,h,col)
 leaf(.503,-.029,1.165,.849,.018,1.85,'glass' if glazed else col)
 for sy in [-1,1]:
  leaf(.503,-.029+sy*.026,.088,.959,.005,.101,'steel')
  if glazed:
   for z in [1.218,1.248]:leaf(.503,-.029+sy*.010,z,.841,.002,.014,'sage')
  else:
   leaf(.229,-.029+sy*.015,1.469,.165,.014,.737,'iron')
   leaf(.229,-.029+sy*.023,1.469,.136,.003,.702,'ash')
  for z in [.895,1.274]:leaf(.916,-.029+sy*.058,z,.03,.074,.026,'steel')
  leaf(.916,-.029+sy*.103,1.084,.03,.036,.447,'brass',.009)
 if key:
  plaque(key,*xy(1.02,-.052),1.555,deg,number,base='deep' if col!='navy' else 'navy',w=.694 if number else .518)
  bit('Reader',.784,-.071,1.082,.096,.043,.165,'black',.009)
  bit('Ready',.784,-.094,1.129,.046,.005,.009,'sage')
def portal(x,y,deg,left,right,key,num='',color='moss',paint='stucco',closed=False,glazed=False):
 a=rad(deg)
 def f(u):return x+u*cos(a),y+u*sin(a)
 if left>.6:wall(*f(-left),*f(-.6),paint)
 if right>.6:wall(*f(.6),*f(right),paint)
 door(key,x,y,deg,num,color,closed,glazed)
