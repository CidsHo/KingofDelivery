"""KingofDelivery / P11. Blender 4.3.2. Rebuild B and C or append -- B / -- C."""
from pathlib import Path
import sys
src=Path(__file__).resolve().parent/'Core.py'
for tower in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ('B','C'):
 assert tower in ('B','C')
 exec(compile(src.read_text(),str(src),'exec'),{'__name__':'__main__','__file__':str(src),'sku':tower})
