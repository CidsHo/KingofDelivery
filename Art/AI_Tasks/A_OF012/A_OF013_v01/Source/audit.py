from pathlib import Path
import json,csv,math
R=Path(__file__).resolve().parents[1];D=R/'Checks'
def data(n):
 with open(D/(n+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
g=data('GateSweep');lights=data('Lights');initial=json.load(open(D/'Ref_Lobby.json'))
out={'origin_cm':initial['origin_cm'],'static_P06_cm':initial['narrowest'][3],'gates':{}}
for lane in ['West','Centre','East']:
 rows=[r for r in g if r['Lane']==lane]
 assert len(rows)==91
 out['gates'][lane]={'min_cm':min(float(r['TotalGap_cm']) for r in rows),'closed_half_open_cm':[float(rows[i]['TotalGap_cm']) for i in (0,45,90)],'first_60_deg':min(int(r['Angle_deg']) for r in rows if r['D60']=='True')}
assert out['gates']['Centre']['closed_half_open_cm'][-1]==initial['narrowest'][3]
for n in ['Axis','Board']:
 rows=data(n);out[n]={'sections':len(rows),'width_cm':min(float(r['Width_cm']) for r in rows),'axis_reserve_after_r30_cm':round(min(float(r['AxisRadius_cm']) for r in rows)-30,4)}
 assert out[n]['axis_reserve_after_r30_cm']>0
for row in data('Lift'):
 ref=[a for a in data('Ref_Lift') if a['Open']==row['Open'] and a['LeafOffset_m']==row['Offset_m']]
 assert len(ref)==2 and all(float(r['Clear_mm'])==float(row['WithJamb_mm']) for r in ref)
out['P13_interface']={'west_lobby_m':[5.54,16,0],'east_lobby_m':[8.46,16,0],'west_site_m':[-13.46,-20,0],'east_site_m':[-10.54,-20,0],'car_local_m':[5.54,17.38,0],'Street_m':[-13.46,-18.62,0],'A_m':[-13.46,-18.62,46.8],'length_m':3.84,'scope':'Street built, A uses P13 reference clearance; no second floor mesh'}
out['P13_interface']['comparisons']=12
assert all(float(r['Energy'])==0 for r in lights if r['Power']=='0.0')
for r in lights:
 if 'Public lighting' in r['Group'] and r['Power']=='1.0':
  assert len({a['Energy'] for a in lights if a['Light']==r['Light'] and a['Power']=='1.0'})==1
out['light_rows']=len(lights)
assert all(r['Pass']=='True' for r in data('Catalog'))
out['fbx_pass']=len(data('Catalog'))
(D/'Audit.json').write_text(json.dumps(out,indent=2))
print(out)
