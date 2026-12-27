from pathlib import Path
import json
R=Path(__file__).resolve().parent
original=json.loads((R.parent/'Park_06/Routes.json').read_text())
east=json.loads((R/'East/Delivery.json').read_text())
start=[[-1200,-2100]]
w=start+[[-2200,-2100]]
e=start+[[-200,-2100]]
n=w+[[-2200,-1500]]
south=start+[[-1200,-2900]]
paths=original['routes']
for k,v in east.items():paths[k]=start+v['route_cm']
paths.update({
'1201':n+[[-1900,-1500],[-1900,-1400],[-1900,-1156],[-1809,-1156]],
'1202':e+[[-200,-1500],[-500,-1500],[-500,-1400],[-500,-1156],[-590,-1156]],
'1203':w+[[-2200,-1780],[-2300,-1780],[-2662,-1780]],
'1204':e+[[-200,-1780],[-100,-1780],[21,-1780]],
'1205':start+[[-1200,-2700],[-1500,-2700],[-1647,-2700],[-1647,-2634]],
'1211':start+[[-2010,-2100],[-2010,-2200],[-2010,-2548]],
'1212':south+[[-1200,-3828],[-1100,-3828],[-883,-3828]],
'WestLink':south+[[-1200,-4102],[-1300,-4102],[-2000,-4102]],
'Reception':n+[[-200,-1500],[-200,-2100],[-1200,-2100]],
'Wash':e+[[-200,-1500],[-600,-1500],[-600,-1600],[-600,-1752],[-434,-1752]],
'Stair1':n+[[-1650,-1500],[-1650,-1600],[-1650,-1710]],
'Stair2':south+[[-1200,-3795],[-1300,-3795],[-1410,-3795]]
})
original['basis']='P07 first floor of office testing, 12F. Measurements in cm.'
original['rooms'].append(dict(id='1205',asset='OF_001',origin=[-1510,-2788],yaw=90,door=[-1500,-2700],size=[300,400],open=91,controller='A12_1205'))
(R/'Routes.json').write_text(json.dumps(original,indent=1)+'\n')
