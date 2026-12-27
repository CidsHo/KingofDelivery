"""Changes to existing fabric. Keep floor datum, leases, east curtain wall, shafts and fire stairs."""
old=list(s.objects)
O={o.name:o for o in old};groups={o.name:c.name for c in b.data.collections for o in c.objects}
matrices={o.name:o.matrix_world.copy() for o in old}
extents={o.name:bounds(o) for o in old if o.type in ('MESH','FONT','CURVE')}
def shift(o,x=0,y=0,z=0):
 if type(o)==str:o=O[o]
 o.matrix_world=Matrix.Translation((x,y,z))@matrices[o.name]
def remap(o,fun):
 if o.data.users>1:o.data=o.data.copy()
 m=matrices[o.name];inv=m.inverted()
 for p in o.data.vertices:p.co=inv@V(fun(*(m@p.co)))
 o.data.update()
def stretch(n,k,lo=None,hi=None):
 o=O[n];mn,mx=extents[n][k],extents[n][k+3]
 a=lo if lo!=None else mn;b0=hi if hi!=None else mx
 assert b0>a and mx-mn>.0001,n
 def f(*co):
  p=list(co);p[k]=a+(co[k]-mn)*(b0-a)/(mx-mn);return p
 remap(o,f)
discard=set()
# East passage. Recess glazing and the garden/service wall by 68 cm. Only the shallow planter changes depth.
de=.68;ds=.56
for n,o in O.items():
 if n not in extents:continue
 x,y,z,X,Y,Z=extents[n];c=groups.get(n,'');mx=(x+X)/2;my=(y+Y)/2
 if c.startswith('P06 10'):
  key=n.split('.')[0]
  if key in ['Return wall','Base east','Gallery mullion','Trim joint','Ceramic stripe','Bronze rail','Gallery bar']:shift(o,y=-de)
  elif key in ['Display plinth','Display lip','Display crown']:stretch(n,1,y-.49,Y-de)
  elif key in ['Display floor','Display ceiling','Gallery jamb','Meeting return']:stretch(n,1,None,Y-de)
  elif key=='Display diffuser':shift(o,y=-.273)
  elif key=='Planter soil':stretch(n,1,-31.292,-31.103)
  elif key=='Asplenium':
   remap(o,lambda a,t,h:(a,-31.303+(t+31.32)*.456,h))
  elif n=='Vinyl skirting.003':stretch(n,1,None,-30-de)
  elif key in ['Pantry obscure glazing','Pantry niche backing','Head sill','Side reveal','Reeded privacy screen','Tea north return','Tea south return'] or (x<-12.8 and y>-36.15 and key in ['Recessed threshold','Vinyl skirting','Door head','Reveal','Inlaid edge','Head trim','Under door head','Ceramic tile','Rub at cart height']):shift(o,x=-ds)
  elif key=='Reeded timber' and my>-33.515:discard.add(n)
  elif n in ['Door head','Head trim','Under door head','Recessed threshold']:stretch(n,1,y-.30,None)
  elif n in ['Reveal.112','Inlaid edge']:shift(o,y=-.30)
  elif n=='Vinyl skirting.002':stretch(n,1,None,-33.43)
 elif c=='02 | Fixed east passage':
  if n in ('stone.005','tile.002'):stretch(n,0,-13-ds,None)
  elif n in ('stone.006','tile.003'):stretch(n,1,-30-de,None)
  elif n.startswith('joint') and x<-12.98 and X<-10.97 and y<-28:stretch(n,0,-13-ds,None)
  elif n.startswith('joint') and y<-29.91 and X-x<.035 and Y>-28.01:stretch(n,1,-30-de,None)
  elif n.startswith('joint') and Y-y>1 and mx<-11 and y<-35:shift(o,x=-.265)
  elif n in ['glass.005','iron.095','iron.096','iron.097']:stretch(n,1,-30-de,None)
  elif n=='iron.094':shift(o,y=-de)
  elif n=='iron.076':shift(o,y=-de)
  elif x>=-5 and x<5 and Y<-29.7 and abs(Y+30)<.28 and Z<49.4:discard.add(n)
  elif X-x<2 and y<-28.7 and y>-29.24 and z>49.6 and mx>-11:shift(o,y=-.275)
 elif c=='01 | Fixed lift hall':
  if n=='plaster.002':stretch(n,0,None,-13-ds)
  elif n in ['green','plaster.004']:stretch(n,0,x-ds,None)
 elif c=='P06 | Arrival directory':
  if n=='Skirting.008':stretch(n,0,None,X-ds)
  elif n in ['Opening jamb','Corner strip'] or n.startswith('Abrasion') and -13.43<mx<-12.9:shift(o,x=-ds)
  elif -14.7<mx<-13.59:shift(o,x=-.23)
 elif c=='P06 13 | Separate lettering':
  if n.startswith(('Free','Knurl','Slider')):discard.add(n)
  elif 'pantry' in n or 'kitchen' in n:shift(o,x=-ds)
  elif y>-28:shift(o,x=-ds*.5)
 if n.startswith(('P07 Modular seats','P07 Table','P07 Base','P07 Cup','P07 Coffee')) and -18.1<x<-16.31 and -35.65<y<-33.6 and X<-16.3:shift(o,x=-.63)
# Keep the lounge seat, floor finish and demising partitions clear of the relocated pantry.
# Widen the pantry towards the south jamb. The leaf moves in its own local axis.
tea=.20
for n,o in O.items():
 if n not in extents or o.type!='MESH':continue
 x,y,z,X,Y,Z=extents[n];c=groups.get(n,'')
 if n in ('Entry wall.002','Wall base.002'):stretch(n,1,None,Y-tea)
 if n=='Vinyl skirting':stretch(n,1,None,Y-tea)
 if n in ('Lintel.002','Cross rail.001','Recessed threshold.001','Door head.001','Head trim.001','Under door head.001') or n.startswith(('P07 Tea Head','P07 Tea Sill')):stretch(n,1,y-tea,None)
 if n in ['Reveal.114','Inlaid edge.002']:shift(o,x=-ds,y=-tea)
 if n=='Frame.011' or n.startswith(('P07 Tea Strike','P07 Tea Stop stile','P07 Tea Stile bulb')) and y<-33.83:
  remap(o,lambda a,t,h:(a,t-tea,h))
 if n=='Door leaf.001' or c.startswith('P07 Pantry | Leaf') or (c.startswith('P06 Pantry | 04') and n.startswith(('Lock.','Lever.'))):
  # The lever and latch retain their dimensions. Extend only the blank part of the panel.
  loc=matrices['Hinge pivot'];inv=loc.inverted()
  def move_tip(a,t,h):
   q=inv@V((a,t,h))
   for k in (0,1):
    if abs(q[k])>.45:q[k]+=math.copysign(tea,q[k])
   return loc@q
  remap(o,move_tip)
shift('P06 Parent Pantry',x=-ds)
def west(x,y,z):
 if -16.299<=x<=-16.12 and -36.2<y<-35.62:x-=ds
 if -13.22<x<-12.8 and -36.24<=y<=-27.81:x-=ds
 return x,y,z
for n in ['P07 Partition.006','P07 Skirting.006']:remap(O[n],west)
# Coworking floor plates use disconnected tiles. Trim only tiles cut by the recessed gallery wall.
def clip_plates(name,axis,bound,keep_high,axis2,a,b0):
 o=O[name];m=matrices[name];inv=m.inverted()
 if o.data.users>1:o.data=o.data.copy()
 import bmesh
 bm=bmesh.new();bm.from_mesh(o.data);bm.transform(m)
 bm.verts.ensure_lookup_table()
 trash=[]
 for v in list(bm.verts):
  q=v.co
  if not a<=q[axis2]<=b0:continue
  if (q[axis]-bound)*(1 if keep_high else -1)<-.0001:q[axis]=bound
 bmesh.ops.dissolve_degenerate(bm,dist=.000002,edges=list(bm.edges))
 bm.transform(inv);bm.to_mesh(o.data);bm.free();o.data.update()
# Only move finish above the old boundary, avoiding new overlapping coplanar plates.
for n in ['P07 Flooring.006','P07 Ceiling.006','P07 Ceiling grid.006']:
 clip_plates(n,1,-30.702,False,0,-4.91,6.2)
for n in ['P07 Flooring.005','P07 Ceiling.005','P07 Ceiling grid.005']:
 clip_plates(n,0,-13.573,False,1,-35.96,-28.0)
# Move the whole desk island together. Keep monitor feeds, cups, wiring and the coat attached.
for n,o in O.items():
 if n not in extents:continue
 x,y,z,X,Y,Z=extents[n];c=groups.get(n,'')
 if c.startswith(('Desk 0','Electronics 0','Task chair 0','12 | Drawing station','13 | Lunch','14 | Checked')) or (c.startswith('07  Work') and y>-26.72 and x<5.31) or (c.startswith('11 | Site') and y>-26.5 and x>2.105) or (c.startswith('16 | Samples') and y<-24.25) or (c.startswith('15 | Dispatch') and 'Veneer scrape' in n):
  if not o.parent or o.parent.name=='1206 | B01 4 x 6 • East':shift(o,y=.51)
 if c.startswith('15 | Dispatch') and n.startswith(('Archive box','Tape closure','Tape return','Packing slip','Job sticker')):shift(o,x=2.866,y=.014)
 if c.startswith('07  Work') and x>5 and n.startswith(('Planter','Soil','Leaf')):discard.add(n)
 if c.startswith('06  Credenza') and x>3.16 and z>47.67 and Z<48.2:discard.add(n)
 if c.startswith('08  Parcels'):shift(o,x=.082,y=.089)
 if c=='05 | 1206 entry':
  if n in ['Data | 1206','Blank 06']:shift(o,x=-.376)
  elif n!='P07 | Swing 1206':discard.add(n)
 if c=='05  Door | 1000 opening':
  if n.startswith(('Switch','Rocker')):shift(o,x=-.325)
  else:discard.add(n)
 if c.startswith('P06 1207 | 04') and not n.startswith(('Rocker switch','Switch button','Room number.001','Sign plate.001')):
  discard.add(n)
 if c.startswith('P06 1207 | 04') and n.startswith(('Rocker switch','Switch button')):shift(o,y=-.259)
 if c.startswith('P06 1207 | 15') and n.startswith(('Linen cover','Paper block','Remote')):shift(o,y=.289)
 if c.startswith('P06 1207 | 15') and n.startswith(('Leaf.','Planter','Soil')):discard.add(n)
 if c.startswith('P06 1207 | 11'):
  # Move rear-row seats under the table. Front seat 1 retains the draped garment.
  if y<-34.01:shift(o,y=.162)
  elif '.1 | ' in c or '.2 | ' in c:shift(o,y=-.127)
 if c.startswith('P06 1207 | 22') and y<-34.01:shift(o,y=.162)
# Widen the rough openings, maintain the original joinery heights.
for name in ['Back wall.001','Skirting.001']:stretch(name,0,None,4.29)
for name in ['Back wall','Skirting']:stretch(name,0,5.618,None)
stretch('Header',0,4.29,5.618)
for name in ['Entry wall.001','Wall base.001']:stretch(name,1,None,-33.4)
stretch('Lintel.001',1,-33.4,None)
# Remove only the old physical leaves and markers. Their old controls are replaced below.
for name in ['P07 | Swing 1206','Hinge 1207 | open 96']:discard.add(name)
b.data.batch_remove(ids=[O[n] for n in discard if n in O])
b.context.view_layer.update()
print('REFIT',len(discard),flush=True)
