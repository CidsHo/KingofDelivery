from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
exec((R/'Source/views.py').read_text())
s.render.resolution_x=1440;s.render.resolution_y=864;s.render.image_settings.file_format='PNG'
