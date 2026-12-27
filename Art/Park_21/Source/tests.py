"""Paths in actual map coordinates. Preserve the full sidewalk instead of starting in the crosswalk."""
import json
from pathlib import Path
W=json.loads((Path(__file__).resolve().parents[1]/'Data/Walks.json').read_text())
routes={k:W[k]['path'] for k in ('P15 Walk South','P21 South Stair','P21 Retail Walk','P21 L2 Walk')}
for code,x in [('C03',-5.10),('C04',5.39)]:
 routes[code]=[[0,-48,0],[x,-48,0]]
for code,x in [('201',-13.68),('202',-9.24),('203',-4.8),('204',-.545)]:
 routes[code]=[[x,-37.216,6],[x,-39.258,6]]
