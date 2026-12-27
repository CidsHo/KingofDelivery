from pathlib import Path
import json,csv,sys,xml.etree.ElementTree as ET
data=json.loads(Path(sys.argv[1]).read_text())
def fields(name):
 path=Path('Layers')/(name+'.svg')
 return {n.get('data-key'):n.text for n in ET.parse(path).iter() if n.get('data-key')}
with open('QA/Fields.csv','w') as out:
 w=csv.writer(out);w.writerow(['OrderKey','Screen','Ticket','DisplayedId','RoomKey','DisplayedRoom'])
 for key,item in data['orders'].items():
  screen='Orders_Data' if key=='Shop' else 'Orders_'+item['id']+'_Data';ticket='Ticket_'+key+'_Data'
  sf=fields(screen);tf=fields(ticket)
  dest=data['rooms'][item['room']]['id']
  assert sf['Order.DisplayId']==tf['Order.DisplayId']==item['id']
  assert tf['Order.DestinationRoomId']==dest
  w.writerow([key,screen,ticket,item['id'],item['room'],dest])
