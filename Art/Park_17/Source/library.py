"""Fabrication masters for A12. Geometry framework and material scales inherited from P16."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
common=R.parent/'Components/Source/build.py'
ns={'__file__':str(common.resolve())}
exec(compile(common.read_text().split('def vendor():')[0],str(common),'exec'),ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
K=R/'Parts'
paint('Reed','766452',.69,0,493)
paint('Jade','124c44',.28,.14,105)
paint('Lacquer','183431',.34,.24,157)
paint('Satin','a78862',.26,.9,165)
paint('Graphite','363837',.34,.71,186)
paint('Leather','974c31',.59,0,582)
paint('Cork','bc9d75',.72,0,242)
paint('Porcelain','e1dfd1',.28,0,95)
paint('Vellum','f6f3e7',.81,0,452)
paint('Indicator','8bffe4',glow=1.55)
paint('NightGold','ffd595',glow=3.2)
paint('Textile','918f81',.69,0,631)
paint('Frit','dee5db',.42,0,266)
m=paint('Vision','779792',.222,.11)
nt=m.node_tree
mix=nt.nodes.new('ShaderNodeMixShader');tr=nt.nodes.new('ShaderNodeBsdfTransparent')
nt.links.new(nt.nodes.get('Principled BSDF').outputs[0],mix.inputs[1]);nt.links.new(tr.outputs[0],mix.inputs[2])
mix.inputs[0].default_value=.86;nt.links.new(mix.outputs[0],nt.nodes.get('Material Output').inputs[0])
# A hinge datum below the leaf. The lock body and the cambered return grip travel with the stile.
for office in [True,False]:
 g=Geometry();base='Lacquer' if office else 'Oak'
 for x in [.066,1.115]:
  g.box(base,x,0,1.073,.126,.051,2.126)
 for z,h in [(.151,.282),(2.058,.156)]:g.box(base,.59,0,z,.926,.051,h)
 for x in [.137,1.044]:
  g.box('Graphite',x,0,1.137,.018,.039,1.702)
  for k in [-1,1]:g.box('Satin',x,k*.0205,1.137,.009,.005,1.704)
 for z in [.30,1.972]:g.box('Graphite',.59,0,z,.9,.036,.02)
 g.box('Vision',.59,0,1.137,.888,.01,1.66)
 if not office:
  for i in range(43):g.box('Frit',.162+.0204*i,.006,1.138,.014,.0027,1.649)
 for i in range(5):g.box('Frit',.59,-.0068,1.182+i*.012,.884,.002,.006)
 for k in [-1,1]:
  g.box('Graphite',.591,k*.027,.107,1.167,.004,.171)
  for x in [.046,.573,1.133]:
   for z in [.044,.17]:g.pipe('Nickel',[(x,.029*k,z),(x,.031*k,z)],.003,12)
  g.box('Satin',1.114,k*.028,1.034,.064,.009,.295)
  for z in [.957,1.083]:
   g.pipe('Graphite',[(1.114,k*.032,z),(1.114,k*.045,z)],.024,24)
  path=[(1.114,k*.036,1.083),(1.114,k*.072,1.083)]
  for a in np.linspace(.1,pi/2,9):path.append((1.091+.023*cos(a),k*(.072+.023*sin(a)),1.083))
  path.append((.986,k*.095,1.083))
  for a in np.linspace(.1,pi/2,9):path.append((.986-.021*sin(a),k*(.074+.021*cos(a)),1.083))
  g.pipe('Satin',path,.0119,14)
  g.pipe('Rubber',[(1.114,.045*k,.948),(1.114,.045*k,.964)],.004,10)
 for z in [.207,1.082,1.924]:
  for j in range(3):g.round('Satin',.001,.021,z,[(.009,j*.043),(.009,.041+j*.043)],16)
 g.save('Door_Studio' if office else 'Door_Review',.00064)
# Pass reader, brushed trim, IR, card outline, sprung call button, tool marks.
g=Geometry()
g.box('Graphite',0,.004,0,.129,.028,.224);g.box('Satin',0,-.011,0,.121,.006,.216)
g.box('Rubber',0,-.016,0,.114,.009,.206);g.box('Lacquer',0,-.023,.014,.11,.007,.172)
g.box('Indicator',0,-.028,.085,.076,.003,.004)
for x in [-.041,.041]:
 for z in [-.089,.091]:
  g.pipe('Nickel',[(x,-.026,z),(x,-.028,z)],.0028,12)
  g.box('Graphite',x,-.029,z,.004,.001,.00095)
for i in range(3):
 r=.013+.0063*i;g.pipe('Ash',[(r*cos(a),-.0278,.025+r*sin(a)) for a in np.linspace(.553,2.59,18)],.001,6)
g.pipe('Indicator',[(0,-.027,.023),(0,-.029,.023)],.003,16)
for j in range(2):g.box('Satin',0,-.028,-.039+j*.007,.064,.002,.001)
g.save('Visitor_Call',.00032)
# Worktop insert, grip pulls, rim built from bent angle sections
g=Geometry()
g.box('Oak',0,0,.012,.469,.374,.024);g.box('Lacquer',0,0,.026,.443,.348,.006)
for x in [-.228,.228]:g.box('Satin',x,0,.039,.007,.364,.037)
g.box('Satin',0,.181,.042,.454,.007,.042)
for j in range(11):g.box('Jade',0,-.11+j*.021,.0297,.419,.003,.0016)
for x in [-.169,.169]:g.box('Graphite',x,-.182,.024,.069,.018,.025)
g.save('Dispatch_Pad',.00071)
# 1.20 m decorative jamb panel, removable felt battens
g=Geometry();g.box('Graphite',0,0,1.363,1.199,.029,2.726)
for j in range(24):g.box('Oak' if j%7 else 'Reed',(j-11.5)*.05,-.024,1.402,.033,.024,2.596)
g.box('Satin',0,-.023,.102,1.2,.022,.016)
g.box('NightGold',0,-.023,2.704,1.2,.016,.009)
g.save('Screen_120',.00183)
g=Geometry();g.box('Graphite',0,0,.064,1.495,.377,.055)
for j in range(8):g.box('Reed',0,(j-3.5)*.0475,.022,1.493,.03,.044)
g.box('Milk',0,-.189,.014,1.467,.017,.026);g.box('Milk',0,.189,.014,1.467,.017,.026)
g.save('Baffle_150',.00162)
# Wall art, three layered landscape panels with individual relief sheets. Width 175.
for k in range(3):
 g=Geometry();g.box('Graphite',0,.0,.0,1.728,.038,.951)
 g.box('Ivory',0,-.022,0,1.696,.008,.917)
 for a in [-1,1]:
  g.box('Satin',a*.863,-.014,0,.014,.053,.962)
  g.box('Satin',0,-.014,a*.474,1.718,.053,.014)
 g.box('Tooth',0,-.026,0,1.556,.003,.789)
 g.pipe('Clay' if k!=1 else 'Brass',[(.35-.35*k,-.026,.162),(.35-.35*k,-.032,.162)],.145,68)
 for j,m in enumerate(['Cloth07','Cloth01','Cloth10','Enamel','Lacquer','Cloth00','Satin']):
  px=np.linspace(-.774,.774,95);phase=j*.87+k*3.1
  yy=-.034-j*.0022
  line=[(v,yy,.133-.072*j+.075*sin(v*4.5+phase)+.037*cos(v*9.3+phase)+.006*sin(v*51+phase)) for v in px]
  g.grid(m,[[(v,yy,-.387) for v in px],line]);g.pipe('Satin',line,.0016,5)
 g.save('Relief_%d'%k)
# Radiused modular bench and upholstery piping in the waiting hall.
g=Geometry()
for a in [-1,1]:
 x=a*.681
 g.box('Graphite',x,.0,.195,.032,.45,.372)
 g.box('Satin',x,.0,.095,.036,.454,.016)
g.box('Oak',0,0,.363,1.592,.477,.041)
for i in [-1,1]:
 x=.396*i
 def seam(t,z,dx,dy):return (x+dx*math.copysign(abs(cos(t))**.169,cos(t)),dy*math.copysign(abs(sin(t))**.177,sin(t)),z)
 g.grid('Leather',[[seam(t,z,rx,ry) for t in np.linspace(0,T,56,endpoint=False)] for z,rx,ry in [(.381,.354,.19),(.39,.377,.218),(.402,.386,.224),(.427,.393,.235),(.452,.39,.231),(.467,.382,.227),(.477,.371,.211),(.481,.302,.159),(.477,.106,.084)]],True,True)
 g.pipe('Reed',[seam(t,.454,.39,.232) for t in np.linspace(0,T,65)],.0025,8)
g.save('Bench_160')
# Compact review laptop, ports, low-travel keyboard and a layered display.
g=Geometry();g.box('Graphite',0,0,.006,.325,.224,.012)
g.box('Tin',0,0,.013,.323,.221,.004)
g.box('Slate',0,-.065,.015,.133,.078,.0024)
for y in range(6):
 for j in range(15):
  if y==0 and 4<=j<=10:continue
  g.box('Rubber',(j-7)*.019,-.011+y*.018,.017,.0167,.0154,.004)
g.box('Rubber',0,-.011,.017,.131,.0154,.004)
for a in [-1,1]:
 g.pipe('Soot',[(a*.088,.106,.017),(a*.149,.106,.017)],.008,14)
 for i in range(3):g.box('Soot',.163*a,.068-i*.032,.008,.002,.018,.005)
for p in [('Soot',0,.112,.115,.325,.008,.213),('Slate',0,.106,.117,.312,.004,.19),('Vellum',.012,.103,.123,.216,.003,.14)]:g.box(*p)
for i in range(5):
 for j in range(4):g.box('Cloth%02d'%((i*3+j)%16),-.071+i*.042,.101,.078+j*.031,.036,.002,.023)
g.box('Indicator',-.083,.10,.03,.093,.002,.002)
g.save('Colour_Notebook',.00076)
# Pinned swatches, wire coil, irregular tabs
g=Geometry()
for j in range(9):
 a=.113*(j-4);m='Cloth%02d'%[4,1,0,10,7,8,15,5,3][j]
 g.box('Vellum',.103*cos(a),.103*sin(a),.0015+j*.0024,.226,.058,.002,a)
 for i in range(4):
  u=.052+i*.042
  g.box(m if i!=0 else 'Cork',u*cos(a),u*sin(a),.0026+j*.0024,.036,.049,.00028,a)
g.round('Satin',0,0,0,[(.008,0),(.008,.023),(.011,.024),(.01,.027)],24)
g.save('Fan_Deck')
# Plan drawer tubes, closed and half-drawn on the rack
g=Geometry()
for y in [-.216,.216]:
 g.box('Graphite',0,y,.212,.347,.019,.422)
for h in [.017,.143,.264,.402]:g.box('Oak',0,0,h,.346,.427,.018)
for j in range(3):
 for k in range(3):
  y=(j-1)*.119;z=.078+k*.124;r=.039+U(-.004,.005);x=-.17-U(0,.046)
  g.pipe('Ivory' if k!=1 else 'Kraft',[(x,y,z),(.156,y,z)],r,28)
  for t in range(3):g.pipe('Kraft' if t%2==0 else 'Ash',[(x-.0006*(t+1),y,z),(x-.0006*t,y,z)],r-.003-.004*t,26)
  g.pipe('Soot',[(x-.0025,y,z),(x-.0018,y,z)],r-.018,28)
g.save('Scroll_Rack')
# Approved source variants, stored intact. Keep only the selected meshes from each vendor file.
for src,ids,v in [('B_SH003/B_SH003_v04/B_SH003_v04_C01.blend',['SM_KOD_B03_C01_'+v for v in ['ThrownVase','AmberCup','BlueBowl','Tulip']],'v04'),('C_Delivery/C_Delivery_v03/CDL_Assets_v03.blend',['SM_KOD_CDL_'+v+'_Hero_v03' for v in ['Bag','Cup','Ticket']],'v03')]:
 with b.data.libraries.load(str(R.parent/'AI_Tasks'/src),link=False) as (a,d):d.meshes=ids
 for m in d.meshes:
  o=b.data.objects.new(m.name,m);sc.collection.objects.link(o)
  if m.shape_keys:
   print('MORPH',m.name,[a.name for a in m.shape_keys.key_blocks])
   for key in m.shape_keys.key_blocks:key.value=1. if key.name.startswith('Rest') else 0.
  register(o,m.name,v,'AI_Tasks/'+src)
for i in b.data.images:
 if i.source=='FILE' and not i.packed_file:i.pack();i.filepath='//../../Components/Surfaces/'+Path(i.filepath).name
for row in record:row[2]='Park_17/Parts/OfficeKit.blend'
with (K/'Registry.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('id version library mesh source width_m depth_m height_m triangles slots'.split());w.writerows(record)
b.ops.wm.save_as_mainfile(filepath=str(K/'OfficeKit.blend'),compress=True,relative_remap=False)
