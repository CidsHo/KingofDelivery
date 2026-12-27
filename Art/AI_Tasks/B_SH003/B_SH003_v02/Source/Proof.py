"""Pass an extracted B01 kit working copy with up-to-date Copy files."""
from pathlib import Path
import sys,json,csv,shutil,os,subprocess,tempfile
kit=Path(sys.argv[1]);out=Path('Layers');qa=Path('QA')
keys=['Header','Orders','Pickup','Bag','Tea','Film','Ticket']
base=keys+['Dial','Water','Ticket_Studio']
for k in base:shutil.copy(kit/'Textures'/(k+'.png'),out)
data=json.loads((kit/'Copy/Data.json').read_text())
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'kit';shutil.copytree(kit,p)
 def run(mode):
  subprocess.run([sys.executable,str(p/'Source/typeset.py'),mode],env=dict(os.environ,CHECK_ONLY='1'),check=True)
  a=p/'Layers'/mode
  return {k:v for k,v in json.loads((a/'Layout.json').read_text()).items() if v['base'] in keys and not k.startswith('Ticket_Alternate')}
 for m in ['zh-CN','en','dual']:
  a=run(m)
  json.dump(a,open(qa/(m+'.json'),'w'),ensure_ascii=False,indent=1)
  if m=='dual':
   for k in a:
    for ext in ['.png','.svg']:shutil.copy(p/'Layers'/m/(k+ext),out)
 orig=a
 data['orders']['Shop'],data['orders']['Alternate']=data['orders']['Alternate'],data['orders']['Shop']
 (p/'Copy/Data.json').write_text(json.dumps(data))
 alt=run('dual')
 for state,h in [('Shop',orig),('Alternate',alt)]:
  assert h['Orders_Data']['rows'][0][2]==h['Ticket_Shop_Data']['rows'][0][2]
  print(state,h['Orders_Data']['rows'][0][2],h['Ticket_Shop_Data']['rows'][1][2])
 f=p/'Copy/Strings.csv';lines=list(csv.reader(f.open(encoding='utf-8-sig')))
 for line in lines:
  if line[0]=='Store.DisplayName':line[1:3]=['校对','PROOF']
 with f.open('w') as w:csv.writer(w).writerows(lines)
 test=run('dual')
 assert all(test[k+'_Text']!=alt[k+'_Text'] for k in ['Header','Bag','Tea','Film','Ticket_Shop'])
 print('DisplayName propagated to all five placements')
