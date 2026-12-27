"""Run on a Blender factory-startup process. Rebuild both stores, or pass -- Tech or -- Salon."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent/'Core.py'
for sku in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['Tech','Salon']:
 assert sku in ['Tech','Salon']
 exec(compile(p.read_text(),str(p),'exec'),{'__name__':'__main__','__file__':str(p),'sku':sku})
