from pathlib import Path
import subprocess
r=Path(__file__).resolve().parent/'Type'
subprocess.run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','--font-number=2','--text-file='+str(r/'Copy.csv'),'--output-file='+str(r/'Transit.otf'),'--notdef-glyph','--recommended-glyphs','--name-IDs=*'],check=True)
