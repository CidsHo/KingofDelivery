"""Rebuild cache for the CC0 assets only. No network required to open the packaged .blend files."""
from pathlib import Path
import os,concurrent.futures,json,hashlib,subprocess
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('PH_ROOT',R/'Cache'))
def fetch(item):
 name,obj=item;dest=D/name
 def good():return dest.is_file() and dest.stat().st_size==obj['size'] and hashlib.md5(dest.read_bytes()).hexdigest()==obj['md5']
 assert obj['url'].startswith("https://dl.polyhaven.org/") and D.resolve() in dest.resolve().parents
 if not good():
  dest.parent.mkdir(exist_ok=True,parents=True)
  subprocess.run(['curl','--fail','--location','--silent','--show-error','--retry','3',obj['url'],'-o',str(dest)],check=True)
 if not good():raise ValueError(name)
 print(name)
with concurrent.futures.ThreadPoolExecutor(4)as pool:list(pool.map(fetch,((p,f) for r in json.loads((R/'Data/Library.json').read_text()).values() for p,f in r['files'].items())))
