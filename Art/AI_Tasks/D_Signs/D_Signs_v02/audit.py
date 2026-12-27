from pathlib import Path
import csv,math,collections
def load(path):return list(csv.DictReader(open(Path('../../..')/path,encoding='utf-8-sig')))
def write(name,head,rows):
 with open('Review/'+name+'.csv','w',encoding='utf-8-sig') as f:csv.writer(f,lineterminator='\n').writerows([head.split(',')]+rows)
rows=[];pairs=[]
for stage in ['Park_14','Park_15']:
 db={name:{r['Key']:r for r in load(stage+'/Type/'+name+'.csv')} for name in (['Copy','Rail'] if stage=='Park_15' else ['Copy'])}
 parts=load(stage+'/Exchange/Text.csv')
 for r in parts:
  name='Rail' if stage=='Park_15' and r['Object'].startswith('P14 Rail ') else 'Copy'
  key=r['Key'];lang=r['Language']
  v=db[name][key][lang];assert v.strip() and float(r['Size_cm'])>0
  other=db.get('Copy',{}).get(key,{})
  rows.append([stage,r['Object'],name,key,lang,v,r['X_cm'],r['Y_cm'],r['Z_cm'],r['RZ_rad'],r['Size_cm'],'按前缀消歧' if name=='Rail' and other and other[lang]!=v else ''])
 if stage=='Park_15':
  for key in ['bread','bloom','fix','tea','coffee','book','market','food']:
   zh=[r for r in parts if r['Key']==key and r['Language']=='zh']
   for i,r in enumerate(zh):
    for t in zh[i+1:]:
     dist=math.dist([float(r[a]) for a in ['X_cm','Y_cm','Z_cm']],[float(t[a]) for a in ['X_cm','Y_cm','Z_cm']])
     if dist<50 and math.cos(float(r['RZ_rad'])-float(t['RZ_rad']))<-.999:
      for o in [r,t]:
       assert any(e['Language']=='en' and all(e[k]==o[k] for k in ('Key','X_cm','Y_cm','RZ_rad')) for e in parts)
      pairs.append([key,r['Object'],t['Object'],round(dist,2)])
write('Placement','Stage,Object,Table,Key,Language,Sample,X_cm,Y_cm,Z_cm,RZ_rad,Size_cm,Note',rows)
write('ShopPairs','Key,SideA,SideB,Spacing_cm',pairs)
print(len(rows),len(pairs),collections.Counter(r[3] for r in rows if r[-1]))
fl='Park_13/Floors/'
rooms=load(fl+'Rooms.csv');floors={r['Floor']:r for r in load(fl+'Floors.csv')}
labels=load(fl+'Lettering.csv');tickets=load(fl+'Data.csv')
cams=[];checked=[]
for r in rooms:
 f=r['Floor'];n=r['Room'];op=r['Open']=='1'
 assert n.startswith(f) and len(n)==4 and n in floors[f]['Open' if op else 'Closed'].split()
 checked.append([n,r['TypeKey'],r['Open'],r['Tenant_zh-CN'],r['Tenant_en']])
 if n[-2:] not in ['06','07']:continue
 assert op
 key='studio' if n.endswith('06') else 'meeting'
 assert any(a['Floor']==f and a['OriginalNode']=='P06 label dir.'+key+' zh' and a['ActualText'].startswith(n) for a in labels)
 if f!='12':
  assert all(any(a['Address']==n and a['Surface'].startswith(s) and (Path('../../..')/fl/a['File']).exists() for a in tickets) for s in ('Door','Ticket'))
 if f in ('06','09','12','18'):
  camera=load('Park_04/Floor/Cameras.csv')[1] if key=='studio' else next(a for a in load('Park_06/Cameras.csv') if a['Shot']=='South')
  cams.append([n,'P04 Door' if key=='studio' else 'P06 South',camera['X_cm'],camera['Y_cm'],round(float(r['TargetZ_m'])*100+153),camera['TargetX_cm'],camera['TargetY_cm'],round(float(camera['TargetZ_cm'])+100*float(floors[f]['ZOffset_m'])),camera['Lens_mm'],r['Angle_deg'],'斜视门牌，核查门套' if key=='studio' else '左侧牌缩短，核查门扇遮挡'])
assert len(set(a[0] for a in checked))==156 and len(cams)==8
write('Rooms','Room,Type,Open,zh,en',checked)
write('DoorCameras','Room,Source,X_cm,Y_cm,Z_cm,AimX_cm,AimY_cm,AimZ_cm,Lens_mm,Door_deg,Recheck',cams)
print('closed',sum(r['Open']=='0' for r in rooms))
