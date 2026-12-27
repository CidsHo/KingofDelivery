"""Optional preflight on a reduced scene."""
import sys,bpy as b,json
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from treadcheck import measure
measure()
src=R.parent/'Park_08/sweep.py'
env={'__file__':str(src)}
exec(src.read_text().split('if __name__==')[0],env)
run={k:v for k,v in json.loads((R/'Routes.json').read_text()).items() if k.startswith('15-') and v['z'] not in (0,46.8)}
(R/'Checks/Local').mkdir(exist_ok=True)
env['check'](run,R/'Checks/Local')
