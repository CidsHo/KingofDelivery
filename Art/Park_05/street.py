# South crossing at 153 cm. Use the P02 detailed foreground and replace all obsolete setbacks.
assert Path(b.data.filepath).stem=='ST_036_Compact'
for o in list(s.objects):
 if o.name.startswith(('ML 2F','A · 36','South marker','Retail frontage')) or (o.users_collection[0].name.startswith('04 · Tree') and o.location.z>7):
  b.data.objects.remove(o,do_unlink=True)
 elif o.type=='LIGHT' and o!=sun:
  lamp(o,'Mall_Entry',172)
for m in list(b.data.materials):
 if m.name in ('Backlit cream','Opaline ribbon','ST | lit'):
  emission(m,'Mall_Entry',{'Backlit cream':.63,'Opaline ribbon':4,'ST | lit':5}[m.name])
 elif m.name=='ST | cold':emission(m,'Road',13)
 elif m.name.startswith('ST | leaf'):m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=0
with b.data.libraries.load(str(R.parent/'Park_04/Site/P04_District.blend'),link=False) as (src,dst):
 dst.objects=[n for n in src.objects if n.startswith('A • ') and '01F' not in n]
assert len(dst.objects)==18,len(dst.objects)
for o in dst.objects:newgeo.objects.link(o)
alloy=mat('Aluminium',(.36,.345,.295),.24,.68)
iron=mat('Painted steel',(.026,.031,.028),.42,.18)
oak=mat('Oak',(.32,.158,.064),.48,.06)
pale=mat('Silk',(.77,.75,.66))
wall=mat('Warm limestone',(.42,.35,.27))
obsidian=mat('Backing',(.042,.059,.063))
glass=mat('Reflective glazing',(.062,.123,.16),.14,.47,alpha=.17)
strip=mat('Entry linear',(.68,.47,.27),ch='Mall_Entry',gain=6,lit=(1,.53,.22))
neon=mat('Retail fascia',(.78,.51,.28),ch='Mall_Sign',gain=4,lit=(1,.58,.26))
deli=mat('Pendant',(.65,.41,.20),ch='Mall_Shops',gain=6,lit=(1,.51,.18))
# Refine the south facade. Distant office slots are a shallow proxy, not additional interiors.
for name in ['glass','water','shadow','band','warm']:
 m=b.data.materials.get(name)
 if not m:continue
 sh=m.node_tree.nodes.get('Principled BSDF')
 if name in ('glass','water'):
  sh.inputs['Base Color'].default_value=(.048,.095,.125,1)
  sh.inputs['Metallic'].default_value=.69;sh.inputs['Roughness'].default_value=.24
 if name in ('band','warm'):
  sh.inputs['Metallic'].default_value=.68;sh.inputs['Roughness'].default_value=.28
# Window proxy has depth falloff and a distinct ceiling band, even with the lights off.
for m in windows:
 nt=m.node_tree;nd=nt.nodes.get('Principled BSDF')
 nd.inputs['Base Color'].default_value=(.047,.086,.12,1);nd.inputs['Metallic'].default_value=.63
 geo=nt.nodes.new('ShaderNodeTexCoord');geo.location=(-835,200)
 sep=nt.nodes.new('ShaderNodeSeparateXYZ');sep.location=(-657,200);nt.links.new(geo.outputs['Generated'],sep.inputs[0])
 r=nt.nodes.new('ShaderNodeValToRGB');r.location=(-490,155)
 color=nd.inputs['Emission Color'].default_value[:3]
 r.color_ramp.elements.remove(r.color_ramp.elements[1])
 for z,k in [(0,.065),(.51,.22),(.68,.46),(.77,.91),(.79,.32),(.95,.16)]:
  el=r.color_ramp.elements.new(z) if z else r.color_ramp.elements[0]
  el.color=(*(k*v for v in color),1)
 nt.links.new(sep.outputs['Z'],r.inputs[0]);nt.links.new(r.outputs[0],nd.inputs['Emission Color'])
for j in range(2,19):
 z=6+(j-2)*4.8 if j<6 else 25.2+(j-6)*3.6
 h=4.8 if j<6 else 3.6
 for u in range(15):
  x=-26+2*u
  if u%3==0:lightmat=pane()
  if j<6 and u in range(6,13):lightmat=[windows[1],windows[0],windows[1],windows[2]][j-2]
  if lightmat:
   box(x,-42.013,z+h*.47,1.87,.016,h-.82,lightmat)
   # Recessed silhouette from the street, mullion, transom, blinds and alternating dark screens.
   box(x,-42.038,z+.46,1.89,.02,.29,zinc)
   box(x,-42.041,z+h-.88,1.89,.024,.058,zinc)
   drop=rng.choice([.18,.18,.33,.74,1.03])
   box(x,-42.046,z+h-.57-drop*.5,1.86,.017,drop,alloy)
   if rng.random()>.57:
    box(x+.24,-42.062,z+.92,.62,.032,.47,iron)
    box(x+.24,-42.06,z+.69,.1,.035,.29,iron)
   box(x,-42.079,z+h*.45,1.92,.021,h-.69,glass)
  box(x,-42.044,z+1.02,1.88,.038,.036,zinc)
# South edge of the single-storey podium, aligned to P04.
box(-12,-49.3,5.75,48,5.4,.48,alloy,.055)
box(-12,-52.027,5.89,48.25,.16,.16,cream,.028)
box(-12,-52.042,5.57,48.15,.11,.042,strip)
box(0,-53.42,5.295,16.24,4.12,.31,gold,.04)
box(0,-53.46,5.4775,16.28,4.15,.055,alloy)
for side in (-1,1):
 box(side*7.82,-52.12,2.74,.36,.6,5.5,gold,.027)
 box(side*7.71,-52.46,2.67,.039,.037,5.12,strip)
for y in [-55.26,-54.30,-53.34]:
 box(0,y,5.127,15.98,.049,.034,strip)
for x in [-5.25,0,5.25]:
 area('Mall_Entry',(x,-54.39,5.076),138,4.76,(1,.66,.34),(0,-.2,-1),1.24)
# Inner street return. Keep the door centre and the turn at y=-40 clear.
box(0,-40,-.076,22,8,.152,wall)
box(0,-40,5.19,22,8,.20,zinc)
box(0,-35.88,2.62,22,.14,5.24,oak)
for x in range(-10,11):
 box(x,-36.04,2.43,.066,.19,4.86,gold)
 box(x,-36.17,3.31,.034,.038,3.34,strip)
box(0,-36.4,.49,11,.65,.98,iron)
box(0,-36.43,1.01,11,.65,.064,cream)
for x in (-6,0,6):area('Mall_Entry',(x,-37.7,4.98),204,4,(1,.66,.4),(0,.35,-1),1.27)
# Ground retail, visible shelving through tinted panels. Separate cabinet diffusion, sign and shop power.
for l,r in [(-36,-27),(-27,-19),(-19,-12),(-12,-8),(8,12)]:
 w=r-l;cx=l+w/2
 box(cx,-48.77,2.6,w,.1,5.2,wall)
 box(cx,-50.34,.05,w,3.3,.1,oak)
 box(cx,-50.34,4.48,w,3.3,.1,oak)
 box(cx,-51.98,4.91,w,.18,1.18,zinc)
 box(cx,-52.087,4.44,w-.32,.088,.053,neon)
 for x in (l+.1,r-.1):
  box(x,-50.39,2.7,.19,3.38,5.4,oak)
  box(x,-52.13,2.69,.145,.18,5.32,gold,.012)
 for j in range(w):
  x=l+j+.5
  box(x,-51.97,2.24,.96,.055,4.3,glass)
  box(x-.5,-52.012,2.24,.053,.102,4.36,iron)
  box(x,-49.1,1.55,.98,.59,3,oak)
  for level in range(5):
   y=-49.57;z=.5+level*.48
   box(x,y,z,.992,.42,.045,cream)
   box(x,y,z+.424,.87,.12,.038,deli)
   for u in (-.31,-.105,.105,.31):
    height=rng.uniform(.14,.355)
    box(x+u,y,z+.031+height/2,.164,.19,height,rng.choice([gold,pale,cream,iron,oak]))
  if j%2==0:
   box(x,-50.72,3.88,.019,.019,1.1,zinc)
   box(x,-50.72,3.27,.36,.36,.27,deli,.07)
 box(cx,-51.34,.6,w-.9,.72,1.18,oak)
 box(cx,-51.34,1.23,w-.81,.79,.057,cream)
 box(cx,-51.72,1.12,w-.99,.026,.046,deli)
 for z in [.08,3.54,4.33]:box(cx,-52.01,z,w,.098,.087,iron)
 area('Mall_Shops',(cx,-50.85,4.27),270*w/6,w*.91,(1,.57,.25),(0,.24,-1),1.47)
 area('Mall_Shops',(cx,-51.04,2.9),75*w/6,w*.84,(1,.61,.28),(0,-1,-.62),1.8)
for x in [-35,-16,8,32]:
 for y in [-73.04,-60.96]:area('Road',(x,y,6.99),520,1.42,(1,.84,.60))
for x in [-21,-14,-7,7]:
 area('Road',(x,-57.88,.63),52,.67,(1,.68,.36),(0,.11,1))
for x in [-26,-13,12,26]:
 area('Road',(x,-55.95,1),25,1,(1,.61,.28),(0,-.38,1))
shots={'Gate':camera('Gate',(0,-75.16,1.53),(-4.1,-52,1.53),20.5,.147),
       'Walk':camera('Walk',(1.5,-61.96,1.53),(-.9,-52,1.53),20.5,.119)}

# Night-time spill from the street and architectural grazing under the fins.
area('Road',(-5,-65,15),935,35,(.34,.59,1),(0,1,.14),18)
for x in [-27,-19,-11,-3,3]:
 area('Mall_Sign',(x,-43.45,6.11),86,1.2,(1,.64,.31),(0,.3,1))
for j in range(12):
 for i in range(8):
  if i%2==0:m=pane()
  if m:box(30.5+i*3,3.97,2+j*4,2.58,.032,3.22,m)
 for i in range(9):
  if i%2==0:m=pane()
  if m:box(28.97,5.5+i*3,2+j*4,.032,2.58,3.22,m)
assert not any(o.name.startswith(('ML 2F','A · 36','South marker')) or (o.users_collection[0].name.startswith('04 · Tree') and o.location.z>7) for o in s.objects)
