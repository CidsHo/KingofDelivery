"""P12 residences and office edge. Blender 4.3.2 factory startup, metric world."""
from pathlib import Path
base=Path(__file__).resolve().parent
for f in ('library.py','facades.py','lobby.py'):
    p=base/f
    exec(compile(p.read_text(),str(p),'exec'))
site=base.parents[1]/'Park_04'/'Site'
registry=[];routes={};cameras=[]
def report(filename,labels,data):
    with (base/filename).open('w',encoding='utf8',newline='') as f:
        wri=csv.writer(f,lineterminator='\n')
        wri.writerow(labels.split());wri.writerows(data)
def camera(label,p,t,lens,shift=0):
    data=b.data.cameras.new('Edge '+key+' '+label)
    data.lens=lens;data.shift_y=shift;data.clip_end=480;data.clip_start=.035;data.display_size=.2
    a=obj(key+' '+label,data,p)
    a.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
    cameras.append((key,a.name,*turn(*p[:2]),p[2],*turn(*t[:2]),t[2],lens,shift))
    return a
for row in csv.DictReader((site/'Lots.csv').open(encoding='utf-8-sig')):
    key=row['ID']
    if key[0] not in 'HW' or row['Use'] not in ('housing','office'):continue
    x0,y0,x1,y1=[int(row[n])/100 for n in ('Xmin_cm','Ymin_cm','Xmax_cm','Ymax_cm')]
    index=int(key[1:])
    office=key.startswith('W')
    w,d=x1-x0,y1-y0
    doorx,doory=(x0+x1)*.5,y0
    pitch=3.9 if office else 3.1
    floors=int(row['Floors'])
    roof=round(floors*pitch+(.8 if office else 0),3)
    door=2.982 if office else 2.236
    lobby=13.786 if office else 8.444
    end=10.417 if office else 7.624
    skin=((stone,teal,cement) if office else (stone,lime,plaster,slate,cement,stone,terracotta,lime))[index-1]
    frame=((bronze,iron,teal) if office else (iron,teal,slate,bronze)[(index-1)%4])
    if isinstance(frame,tuple):frame=frame[index-1]
    mount=root
    section(key+' Envelope')
    mount=obj(key+' Datum',None,(doorx,doory,0))
    mount['Building']=key;mount.empty_display_size=.144
    shell()
    section(key+' Lobby')
    interior()
    section(key+' Lighting')
    tone=(1,.904,.799) if office else (1,.763,.541)
    for t in (-1,1):
        for q in (.264,.748):
            x=lobby*.226*t
            light(key+' Lobby',(x,end*q,pitch-.342),(x,end*q,.226),round(lobby*end*4.108),lobby*.342,tone,'Interior',end*.32)
    light(key+' Soffit',(0,-.737,3.294 if office else 2.601),(0,-.951,.196),72,3.116,(1,.836,.627),'Sign',.362)
    section(key+' Cameras')
    inside=camera('Inside',(-.187,.849,1.53),(-.394,5.89,1.407),18.6,.026)
    if key=='H01':s.camera=inside
    camera('Desk',(-.106,1.687,1.53),(-2.314,4.081 if not office else 5.416,1.167),24,.028)
    camera('Street',(2.032,-6.32,1.53),(0,.01,1.653),18.8,.104)
    camera('Facade',(-w*.591,-max(w,roof)*1.18,roof*.438),(0,0,roof*.456),28,.053)
    registry.append([key,row['Use'],'S',doorx,doory,door,3.245 if office else 2.55,w,d,roof,floors,*routes[key]['drop']])
    print('ASSEMBLED',key,'objects',len(s.objects),flush=True)
mount=root
assert len(routes)==11
report('Cameras.csv','id camera x_m y_m z_m aim_x_m aim_y_m aim_z_m lens_mm shift_y',cameras)
report('Entrances.csv','id use bearing x_m y_m door_w_m door_h_m width_m depth_m roof_m floors pad_x_m pad_y_m pad_z_m',registry)
(base/'Routes.json').write_text(json.dumps(routes,indent=1)+'\n')
b.context.view_layer.update()
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(base/'Edge.blend'),compress=True)
print('P12',len(s.objects),len(b.data.lights),sum(len(m.loop_triangles) for m in b.data.meshes if m.users),sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
