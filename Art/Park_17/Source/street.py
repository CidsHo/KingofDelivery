from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
root=b.data.collections['KOD Street']
for k in ['P08 | OF 013','P13 west lift Street']:
 c=b.data.collections[k];print('old',k,len(c.all_objects),flush=True)
 for holder in list(b.data.collections)+[s.collection]:
  if c.name in holder.children:holder.children.unlink(c)
b.data.orphans_purge(do_recursive=True)
assert not s.objects.get('P13 lift Street')
with b.data.libraries.load(str(R/'Scenes/Lobby.blend'),link=True) as (a,d):d.collections=['P17 Lobby']
root.children.link(d.collections[0])
b.context.view_layer.update()
assert s.objects.get('CTRL Centre') and s.objects.get('P13 lift Street')
s.name='P17 Street'
save('Street.blend')
