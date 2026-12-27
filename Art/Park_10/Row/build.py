"""Assemble 15 open stores in P04 world coordinates. Blender 4.3.2."""
from pathlib import Path
base=Path(__file__).resolve().parent
for module in ('catalog.py','library.py','kit.py','row.py'):
    src=base/module
    exec(compile(src.read_text(),str(src),'exec'))
