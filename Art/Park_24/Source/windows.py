"""Apply only to non-playable window surfaces. Retain frames, balconies, outer glazing and real open bays."""
with b.data.libraries.load(str(R/'Parts/Glazing.blend'),link=True,relative=False)as(src,load):
 load.materials=[n for n in src.materials if n.startswith('24 View ')]
glass_mats={q.name:q for q in load.materials};assert len(glass_mats)==24
def unit(home,n):return glass_mats['24 View '+('Home' if home else 'Office')+' '+str(n).zfill(2)]
rules={'Details':('20 Interlayer ','20 Window ','20 Low e ','20 Curtain '),'Edge':('Edge Occupied','Edge Shadowed glass'),'Row':('Row Occupied','Row Shadowed glass'),'Old':('Old Warm lit windows','Old Sky behind blinds'),'Belt':('22 Occupied','22 Vision '),'Ground':('P13 Evening windows',)}
match=rules.get(G,(G+' Night zone',G+' Closed blinds'))
touched={};tally=Counter();variants=Counter();wcount=0
for o in prev:
 if o.type!='MESH' or o.hide_render or o.library:continue
 m=o.data
 if G=='Belt' and not o.name.startswith('Neighbour '):continue
 if G=='Ground' and not o.name.startswith('P13 Outside'):continue
 if G=='Details' and not o.name.startswith(('A • Street curtain','A • Second floor side returns','Skyline')):continue
 if G=='Edge' and not m.name.startswith(('Edge Home ','Edge Balcony ','Edge Office ','Edge Service ')):continue
 if m.library:continue
 if m not in touched:
  existing={j for j,mm in enumerate(m.materials)if mm and mm.name.startswith(match)}
  if not existing:continue
  home=(G in ['Old','Row','Ground']or (G=='Edge' and 'Office'not in m.name)or(G=='Belt'and m.name[-1] not in ('3','4')))
  scopes={};n=0;rr=rand(m.name);floor={};tiles=set()
  candidates=[p.index for p in m.polygons if p.material_index in existing and p.area>.27 and abs(p.normal.z)<.2 and len(p.vertices)==4]
  if not candidates:continue
  uv=m.uv_layers.get('Rooms')or m.uv_layers.new(name='Rooms',do_init=False)
  for j in candidates:
   p=m.polygons[j]
   points=[m.vertices[idx].co for idx in p.vertices];z=[v.z for v in points]
   width_axis=V((-p.normal.y,p.normal.x,0)).normalized()
   xx=[pt.dot(width_axis) for pt in points]
   h=max(z)-min(z);w=max(xx)-min(xx)
   if w<.415 or h<.358 or w>11.8 or h>4.94:continue
   if G=='Belt' and p.center.z<4.055:continue
   center=p.center
   cluster=(round(min(z)*1.51),round(p.normal.x,1),round(p.normal.y,1),math.floor(center.dot(width_axis)/(5.4 if home else 8.95)))
   if cluster not in floor:floor[cluster]=rr.randrange(12)
   channel=floor[cluster] if not home or rr.random()<.62 else rr.randrange(12)
   if channel not in scopes:scopes[channel]=len(m.materials);m.materials.append(unit(home,channel))
   p=m.polygons[j];p.material_index=scopes[channel]
   cell=rr.randrange(24)+(0 if home else 24);tiles.add(cell)
   half=min(.458,.455*w/h/1.51)
   u=rr.uniform(.48,.52)if half<.45 else .5
   for ix,x,q in zip(p.loop_indices,xx,z):
    uv.data[ix].uv=((cell%8+u+((x-min(xx))/w-.5)*half*2)/8,(cell//8+.033+.934*(q-min(z))/h)/6)
   n+=1
  m.update()
  touched[m]=(home,n,scopes,len(tiles))
 home,n,scopes,cells=touched[m]
 # Edge instances represent individual rooms. Office circuits continue across adjacent bays.
 if n and G=='Edge':
  p=o.matrix_world.translation
  e=rand([o.name.split()[1],round(p.z,1),round(p.x/(3 if home else 10)),round(p.y/(3 if home else 10))])
  for ix in scopes.values():
   slot=o.material_slots[ix];slot.link='OBJECT';v=e.randrange(12);slot.material=unit(home,v)
   variants[slot.material.name]+=1
 if n and G in ['Ground','Belt','Details']:
  e=rand(o.name)
  shift=e.randrange(12)
  for k,ix in scopes.items():
   slot=o.material_slots[ix];slot.link='OBJECT';slot.material=unit(home,(k+shift)%12)
 if n:tally['home' if home else 'office']+=1;wcount+=n
audit.update(windowMeshes={m.name:[v[1],v[3]]for m,v in touched.items()if v[1]},windowFaces=wcount,windowObjects=tally,edgeCircuits=variants)
print('VIEWS',G,wcount,tally,flush=True)
