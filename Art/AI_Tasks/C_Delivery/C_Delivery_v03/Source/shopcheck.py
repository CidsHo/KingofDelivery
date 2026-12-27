"""Use the P13 S03 geometry and control checks, with v02 image keys and separate report folders."""
import bpy as b
from pathlib import Path
root=Path(__file__).resolve().parents[1];A=root.parents[2];P=A/'Park_13/Orders';out=root/'Checks'/Path(b.data.filepath).stem;out.mkdir(exist_ok=True)
s=(P/'QA.py').read_text().replace('Bilingual_01/Copy','Bilingual').replace("with (R/(label","with (out/(label").replace("(R/'Pickup.json').write","(out/'Pickup.json').write")
s=s.replace("if i in (1,2):assert 'Ticket_'+codes[code]['layer'] in n.image.name","if i==1:assert n.image.name=='Ticket_Text.png'\n  if i==2:assert code+'_'+claim in n.image.name")
s=s.replace("['B01_Text','B01_Data','N01_Icon']","['B01_Text','B01_Data' if num==36 else '037_1207','N01_Icon']")
scope={'__file__':str(P/'QA.py'),'out':out};exec(s,scope)
ctrl=scope['ctrl'];old=scope['old']
with open(out/'Switch.csv','w') as f:
 print('Order,Floor,ActiveTexture,SameMesh',file=f)
 for order in [36,37]:
  for flag in [0,1]:
   ctrl['Floor09']=flag;v=scope["state"](order);b.context.scene.frame_set(600);o=v['Ticket' if order==36 else 'Receipt'];nodes=o.active_material.node_tree.nodes
   names=[n.name[:-5] for n in nodes if n.name.endswith('_Gate') and 'Text' not in n.name and n.inputs[1].default_value>.5]
   assert len(names)==1,names
   name=nodes[names[0]].image.name
   assert name==f'Ticket_{order:03}_{9 if flag else 12:02}0{order-30}_Data.png',name
   assert b.data.objects['P13 037 receipt'].data==o.data
   print(f'{order:03},{9 if flag else 12},{name},1',file=f)
