"""Supplemental line of sight to the two stools after relocating the bar seats. Use before render.py."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
camera('TeaInside',(-15.31,-32.49,48.33),(-14.91,-35.28,47.872),24,.015)
