"""Batch read-back. Run with --render-preview after -- for the two internal views."""
from pathlib import Path
import bpy as b,sys
base = Path(__file__).resolve().parent
for name in ('Fashion','Sport'):
    b.ops.wm.open_mainfile(filepath=str(base/(name+'.blend')))
    p=base/'verify.py'
    exec(compile(p.read_text(),str(p),'exec'),{'__file__':str(p)})
if '--render-preview' in sys.argv:
    for name in ('Fashion','Sport'):
        b.ops.wm.open_mainfile(filepath=str(base/(name+'.blend')))
        p=base/'preview.py'
        exec(compile(p.read_text(),str(p),'exec'),{'__file__':str(p)})
