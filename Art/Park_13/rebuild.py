"""Serial assembly driver. Run on the combined source and district packages.
The default just audits an installed master. --build works in a new or disposable copy.
"""
from pathlib import Path
import subprocess as sp,os,sys,json
R=Path(__file__).resolve().parent
os.chdir(R);os.environ['OPENBLAS_NUM_THREADS']='1'
def blender(blend,script,*args):
 start=[os.environ.get('BLENDER','blender'),'-b','-t',os.environ.get('KOD_THREADS','3'),'--disable-autoexec',blend or '--factory-startup','--python-exit-code','1','-P',script]
 if args:start+=['--',*args]
 sp.run(start,check=True)
def python(p,*a):sp.run([sys.executable,p,*a],check=True)
for name in ['Scenes','Blocks','Checks','Views']:(R/name).mkdir(exist_ok=True)
if '--build' in sys.argv:
 tags=json.loads((R/'Sources.json').read_text())
 for q in tags.values():assert (R.parent/q).is_file(),q
 assert (R.parent/'Bilingual_01/Scenes/Meeting.blend').is_file()
 for tag in tags:blender(None,'prepare.py',tag)
 blender('../Park_08/Scenes/P08_Street.blend','face.py')
 blender('Blocks/Street.blend','pickup.py')
 for tag in ('Street','A'):blender('Blocks/'+tag+'.blend','Lift/fit.py')
 blender('Blocks/Ground.blend','trees.py')
 blender('Blocks/Ground.blend','Urban/dress.py')
 blender('Blocks/Props.blend','Urban/sign.py')
 for args in [(),('--outside',)]:blender('../Park_05/Scenes/P05_Street.blend','master.py',*args)
 python('legs.py')
 python('journeys.py')
 blender('Scenes/District.blend','walk.py','--test-walk','--save-walk')
blender('Scenes/District.blend','audit.py')
python('paths.py')
if '--views' in sys.argv:blender('Scenes/Street.blend','render.py',*(R/'shots.txt').read_text().split())
if '--html' in sys.argv:python('review.py',str(R.parent/'KOD_District_Review.html'))
