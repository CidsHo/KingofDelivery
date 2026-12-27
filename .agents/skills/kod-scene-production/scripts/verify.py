"""Check a KOD scene handoff. Does not execute any submitted scene or code."""
import argparse,csv,json,math,sys
from pathlib import Path
def require(value,msg):
 if not value:raise ValueError(msg)
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('delivery',type=Path)
 parser.add_argument('--root',type=Path,required=True)
 opt=parser.parse_args()
 root=opt.root.resolve();version=opt.delivery.resolve()
 def file(name):
  p=(root/name).resolve()
  require(root in p.parents and p.is_file() and p.stat().st_size>0,'Missing or out of tree: '+str(p))
  return p
 def rows(name,cols):
  with file(name).open(encoding='utf-8-sig',newline='') as f:r=list(csv.DictReader(f))
  require(r and all(all(str(t.get(c) or '').strip() for c in cols.split()) for t in r),'Invalid records: '+name)
  return r
 require(root in version.parents or root==version,'Delivery outside root')
 file(version/'RETURN.md')
 d=json.loads(file(version/'delivery.json').read_text(encoding='utf-8-sig'))
 require(d['task'] and d['registries'],'Missing task or registries')
 require(file(d['scene']).suffix.lower() in ['.blend','.usd','.usda','.usdc','.ma','.mb','.max','.uproject'],'Expected scene source')
 reg={};placed=set()
 for src in d['registries']:
  for t in rows(src,'id version library mesh'):
   key=(t['id'],t['version'])
   require(key not in reg,'Duplicate prototype '+str(key))
   reg[key]=file(t['library'])
 for t in rows(d['instances'],'instance id version x y z'):
  k=t['instance']
  require(k not in placed and (t['id'],t['version']) in reg,'Duplicate instance or unknown prototype '+k)
  require(all(math.isfinite(float(t[c])) for c in ['x','y','z']),'Invalid position '+k)
  for group in [['rx','ry','rz'],['sx','sy','sz']]:
   if any(c in t for c in group):
    require(all(c in t and math.isfinite(float(t[c])) and (c[0]!='s' or float(t[c])!=0) for c in group),'Invalid transform '+k)
  placed.add(k)
 require(len({file(n) for n in d['views']})>=2,'Expected distinct views')
 for name in d['views']:
  with file(name).open('rb') as f:hdr=f.read(8)
  require(hdr.startswith((b'\x89PNG\r\n\x1a\n',b'\xff\xd8\xff')),'Expected PNG or JPEG '+name)
 pending=[];failed=[]
 for t in rows(d['measurements'],'test result evidence'):
  file(t['evidence'])
  require(t['result'] in ['pass','pending','fail','partial'],'Invalid status')
  if t['result']=='fail':failed.append(t['test'])
  elif t['result']!='pass':pending.append(t['test'])
 print(d['task'],len(reg),'prototypes',len(placed),'instances',len(d['views']),'views. Deferred/partial:',pending)
 require(not failed,'Reported failures '+str(failed))
if __name__=='__main__':
 try:main()
 except (ValueError,KeyError,TypeError,OSError) as e:sys.exit(str(e))
