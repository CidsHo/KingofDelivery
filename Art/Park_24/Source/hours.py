"""Configure each tenant separately, preserving the original roller and glass-door rigs."""
run('schedule')
rows={r['id']:r for r in csv.DictReader((R/'Data/Trading.csv').open())}
storefront={};audit['shops']={}
if G=='Belt':
 for k,r in rows.items():
  if r['source']!='P23':continue
  ob=s.objects['Pavilion '+k];storefront[k]=(*ob.location[:2],ob.rotation_euler.z)
elif G=='Old':
 for k,x in zip(['S01','S02','S04','S05'],[-44,-35,-26,-13]):storefront[k]=(x,-80.,pi)
elif G=='Street':storefront['S03']=(-21.,-79.93,pi)
else:
 for r in csv.DictReader((R/'Data/Rows.csv').open()):
  storefront[r['store']]=(float(r['entry_x_m']),float(r['entry_y_m']),math.radians(float(r['yaw_deg'])))
def spot(k,u,v,h=0):return (*offset(*storefront[k],u,v),h)
def yaw(k):return storefront[k][-1]
def timed(o,k,track='Outside',rev=False):
 pairs=[(t,bool(v) if rev else not bool(v)) for t,v in timetable(rows[k])[track]]
 if not o.library:
  for prop in ['hide_render','hide_viewport']:keys(o,prop,pairs,'CONSTANT')
  audit['shops'][k]['visible'].append((o.name,track,rev))
 else:raise ValueError(o.name)
 return o
def curve(owner,prop,k,kind,dusk):
 day,night=dusk
 keys(owner,prop,lighting(rows[k],kind,day,night))
def change(o,pr,pairs,mode='LINEAR'):
 path='["'+pr+'"]'
 if o.animation_data:
  if any(d.data_path==path for d in o.animation_data.drivers):o.driver_remove(path)
  if o.animation_data.action:
   fc=o.animation_data.action.fcurves.find(path)
   if fc:o.animation_data.action.fcurves.remove(fc)
 keys(o,path,pairs,mode)
def ownerof(o):
 c=o.users_collection[0].name if o.users_collection else ''
 name=o.name
 if G=='Belt':
  if c.startswith('P23 | ') and c[6:] in storefront:return c[6:]
  if name.startswith('Pavilion '):return name[9:].split('.')[0]
  if name.startswith('P22 Wash'):
   for k,(x,y,a) in storefront.items():
    if math.hypot(x-o.location.x,y-o.location.y)<2.38:return k
 elif G=='Old':return name[:3] if name[:3] in storefront else c[:3]
 elif G=='Row':return c[6:9] if c.startswith('Row | ') else name[4:7]
def panelat(k,ident,u,v,h,w,d,twist=0):
 if ident not in panels:panels[ident]=matim('Transfer '+ident,ident+'.png',.036)
 o=panel(panels[ident],spot(k,u,v,h),w,d,yaw(k)+twist);o.name='P24 '+k+' '+ident;return o
panels={};paint={}
for k in storefront:
 C=collection('Shop '+k)
 r=rows[k];a=minute(r['open']);z=minute(r['close']);tt=timetable(r)
 ctl=obj('P24 Clock '+k,None,spot(k,0,0),yaw(k));ctl.empty_display_size=.14
 ctl['OpenMinute']=a;ctl['CloseMinute']=z;ctl['Store']=k
 for name,pairs in tt.items():change(ctl,name,pairs,'LINEAR' if name=='Shutter' else 'CONSTANT')
 row=audit['shops'][k]={'clock':ctl.name,'base':storefront[k],'lights':[],'visible':[],'materials':[],'feet':[]}
 if G in ['Row','Old']:
  change(s.objects['CTRL '+G],k+'Closed',tt['Shutter'])
  row['feet'].append(k+' Shutter foot' if G=='Old' else k+' shutter 00')
 elif G=='Street':
  hub=s.objects['S03 | Controls']
  for pr,kind,pw in [('Interior','Task',(.74,1.0)),('Sign','Sign',(.18,1.)),('PickupScreen','Sign',(.18,.94))]:
   change(hub,pr,lighting(r,kind,*pw))
  change(hub,'Open',[(0,0.),(a-2,0.),(a,1.),(z-.25,1.),(z,0.),(1440,0.)])
for o in prev:
 k=ownerof(o)
 if k not in storefront:continue
 row=audit['shops'][k]
 if o.type=='LIGHT' and o.data.type!='SUN':
  base=o.data.energy
  if o.data.users>1 or o.data.library:o.data=o.data.copy()
  o.data.animation_data_clear()
  kind='Sign' if re.search('valance|soffit|fascia',o.name,re.I) or (G=='Belt' and o.location.z<2.5) else 'Task'
  curve(o.data,'energy',k,kind,(base,base*(2.56 if G=='Belt' else 1.34)));row['lights'].append([o.name,kind])
 if o.type!='MESH':continue
 for sl in o.material_slots:
  m=sl.material
  if not m or not m.use_nodes:continue
  n=m.name
  if not re.search(r'^(Old (Alabaster pendant|Badge backlight|Valance)|Row (Fascia opal|Interior LED|Night valance)|22 (Cove|Linear)|23 Print |23 (Lamp|Opal|LED))',n):continue
  if (k,n) not in paint:
   dup=m.copy();dup.name='24 '+k+' '+n;paint[k,n]=dup
   nt=dup.node_tree;nt.animation_data_clear()
   kind='Sign' if re.search(r'Fascia|valance|Valance|Badge|Print (Header|Mark|Band|Poster)|Linear',n) else 'Task'
   for node in nt.nodes:
    if node.type=='TEX_IMAGE' and node.image and n.startswith(('23 Print Hours','23 Print Poster')):
     node.image=getim(R/'Graphics'/((k+'_Hours' if 'Hours' in n else 'Poster'+k)+'.png'))
    if node.type not in ('BSDF_PRINCIPLED','EMISSION'):continue
    input=node.inputs['Strength' if node.type=='EMISSION' else 'Emission Strength']
    power=input.default_value
    if power or n in ['Old Badge backlight','Old Valance','Row Night valance','22 Linear','22 Cove']:
     curve(input,'default_value',k,kind,(power,max(.85 if 'Print' not in n else .33,min(5.6,power*2.21))))
   row['materials'].append(dup.name)
  sl.link='OBJECT';sl.material=paint[k,n]
