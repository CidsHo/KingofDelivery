"""Blender 4.3.2. Run from factory startup. Optionally pass -- Fashion or -- Sport."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
jobs=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['Fashion','Sport']
for name in jobs:
    assert name in ('Fashion','Sport')
    env={'shop':name,'sport':name=='Sport','__name__':'__main__'}
    for script in ['library.py','products.py','interior.py']:
        src=here/script
        env['__file__']=str(src)
        exec(compile(src.read_text(),str(src),'exec'),env)
