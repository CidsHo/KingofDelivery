from pathlib import Path
from collections import Counter
import csv,json
R=Path(__file__).resolve().parents[1];D=R/'Checks'
rows=list(csv.DictReader(open(D/'Layout.csv',encoding='utf-8-sig')))
counts=Counter(a['Asset'] for a in rows)
with open(D/'Reuse.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Mesh','Instances','Source','Note'])
 for n,c in sorted(counts.items()):
  src='A_OF012_v01/FBX' if 'A12_' in n else ('Park_01/P01_Modules.zip#Corridor/FBX' if n.endswith('v01') else 'A_OF011_v01/FBX')
  w.writerow([n,c,src,'X = 89.2 / 90' if 'DoorLeaf' in n else 'P1 roughness variant' if 'Traffic' in n else ''])
print(len(counts),sum(counts.values()))
tenants=json.load(open(R/'Source/Copy/Tenants.json'));route=tenants['route036']
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1340" height="1030" viewBox="0 0 1340 1030">
<rect width="100%" height="100%" fill="#f5f4ee"/><g font-family="DejaVu Sans" fill="#153d41">
<text x="55" y="64" font-weight="bold" font-size="34">A   /   12F     •     EAST PASSAGE</text>
<text x="1280" y="60" text-anchor="end" font-size="20">P04   /   B1     +     P05   /   21:30</text>
<path d="M55 94H1280" stroke="#99aea9"/>
<g transform="translate(0,-850) scale(.5,-.5) translate(1790,0)" stroke-width="9" stroke="#254b4b" fill="white">
<path d="M-1500 -2000H-900V-2800H600V-3000H-1100V-3210H-1100V-3310H-1100V-3610H-1300V-2800H-1500Z"/>
<path d="M-1500 -2800H-1290 M-1110 -2800H-900"/>
<path d="M200 -2800V-2200H600V-2800Z" fill="#f4e4d1"/>
<path d="M-1300 -3500H-1590V-3100H-1300Z M-1100 -3100H-810V-3500H-1100Z" fill="#e4eeeb"/>
<path d="M-1436 -2000h180 M-1144 -2000h180" stroke="#607c7e" stroke-width="32"/>
<path d="M-1300 -3310v-100 M-1100 -3210v-100 M456 -2800h100" stroke="#eff3ee" stroke-width="16"/>
<path d="M-1200 -2900V-3260H-1060 M-1200 -3260V-3360H-1340" stroke="#17766c" stroke-dasharray="18 9" stroke-width="10" fill="none"/>''']
p=' '.join(str(x)+','+str(y) for x,y in route)
svg.append(f'<polyline points="{p}" stroke="#dc602b" stroke-width="14" fill="none"/>')
for x,y in route:svg.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#dc602b" stroke="none"/>')
svg.append('''</g><g text-anchor="middle" font-weight="bold" font-size="22">
<text x="216" y="260">LIFTS</text><text x="1095" y="373">1206</text>
<text x="166" y="796">PANTRY</text><text x="425" y="832">1207</text>
<text x="724" y="584">17.06 m</text></g>
<g font-size="18"><text x="107" y="501" text-anchor="end">1205</text><text x="331" y="436">8 m</text>
<text x="485" y="212">01     EXIT SOUTH     (−1200, −2100)</text>
<text x="485" y="256">02     TURN LEFT       (−1200, −2900)</text>
<text x="485" y="300">03     TURN LEFT       (506, −2900)</text>
<text x="485" y="344">04     STUDIO            (506, −2800)</text>
<text x="1095" y="407" text-anchor="middle">4 × 6 m</text>
<text x="1265" y="169" font-size="26">↑ N</text>
<text x="625" y="738">DOOR CENTRES    /    cm</text>
<text x="625" y="790">1207      (−1100, −3260)      ·      PANTRY     (−1300, −3360)</text>
<text x="625" y="848">FINISHED FLOOR    +46.80 m</text>
<path d="M625 886h250" stroke="#153d41" stroke-width="6"/><text x="895" y="892">5 m</text>
<text x="55" y="986">A_OF011_v01     /     ROUTE 036    26.06 m      •      RECEIVER ROOMS SCHEMATIC      •      NOT AN EGRESS PLAN</text>
</g></g></svg>''')
(R/'Previews/A_OF011_v01_Plan.svg').write_text(''.join(svg))
