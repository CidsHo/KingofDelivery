from pathlib import Path
from math import hypot,ceil
import csv
R=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader(open(R/'A_OF012_v01_Layout.csv',encoding='utf-8-sig')))
def get(name):return [(float(a['X_cm']),float(a['Y_cm'])) for a in rows if a['Asset']=='SM_KOD_A12_'+name+'_v01']
(x,y),(u,v)=get('Bench')
obstacles=[(x,y-160,x+58,y),(u-58,v,u,v+160)]
x,y=get('Bin')[0];obstacles.append((x,y,x+42,y+42))
route=[(154,740),(154,635),(305,438),(387,222),(486,100),(565,100)]
def dist(x,y):
 return min(hypot(max(a-x,0,x-c),max(b-y,0,y-d)) for a,b,c,d in obstacles)
clear=800
for (a,b),(c,d) in zip(route,route[1:]):
 n=ceil(hypot(c-a,d-b))
 for j in range(n+1):
  x=a+(c-a)*j/n;y=b+(d-b)*j/n;clear=min(clear,dist(x,y))
  assert dist(x,y)>30 and 30<=x<=570 and 30<=y<=770
print(clear)
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="1100" viewBox="0 0 980 1100">
<defs><pattern id="grid" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="#e1e3df" stroke-width="2"/></pattern></defs>
<rect width="980" height="1100" fill="#f6f6f2"/>
<g font-family="DejaVu Sans, sans-serif" fill="#203338">
<text x="54" y="58" font-size="16" letter-spacing="3">KING OF DELIVERY   /   OF_012     +     V01</text>
<text x="54" y="116" font-size="44" font-weight="bold">12F   /   LIFT A → 1206</text>
<text x="925" y="111" text-anchor="end" font-size="18">600 × 800 × 300 cm</text>
<g transform="translate(125,200)">
<rect width="600" height="800" fill="white"/><rect width="600" height="800" fill="url(#grid)"/>
<path d="M0 50V0H600V50M0 150V650M600 150V650M0 750V800H210M390 800H600V750" fill="none" stroke="#334349" stroke-width="10"/>
<path d="M0 50V150M600 50V150M0 650V750" stroke="#997353" stroke-width="5"/>
<path d="M600 650V750" stroke="#e48032" stroke-width="10"/>
<path d="M5 442V562" stroke="#227976" stroke-width="7"/>
<g font-size="17">
<text x="24" y="511">DIRECTORY</text><text x="300" y="832" text-anchor="middle">SOUTH PASSAGE</text>
<text x="650" y="40" font-size="26">↑ +Y</text>
<text x="635" y="699" font-size="32" font-weight="bold" fill="#b7581c">1206</text><text x="635" y="726">(600, 100)</text>
<text x="635" y="753">FACE −X</text>
<text x="-22" y="830" text-anchor="end">0, 0</text>''']
for j,(x,y) in enumerate(get('LiftFrame')):
 svg.append(f'<rect x="{x}" y="-4" width="180" height="12" fill="#859598"/><text x="{x+90}" y="-19" text-anchor="middle">LIFT {"AB"[j]}  /  180</text>')
for j,(a,b,c,d) in enumerate(obstacles):
 svg.append(f'<rect x="{a}" y="{800-d}" width="{c-a}" height="{d-b}" rx="4" fill="#83a5a4"/><text transform="translate({(a+c)/2} {800-(b+d)/2}) rotate(-90)" text-anchor="middle" dy="6">{"SEAT" if j<2 else "BIN"}</text>')
pts=' '.join(f'{x},{800-y}' for x,y in route)
for w,col in [(60,'#d9ede9'),(4,'#146762')]:svg.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
svg.append('''<path d="M553 690L567 700L553 710" stroke="#146762" stroke-width="4" fill="none"/>
<circle cx="154" cy="60" r="9" fill="#146762"/><text x="200" y="66">EYE 02</text>
<circle cx="300" cy="740" r="8" fill="#203338"/><text x="320" y="746">EYE 01</text>
<text x="634" y="380" font-size="15">ROUTE TEST</text><text x="634" y="405">Ø 60 cm</text>
</g></g><text x="54" y="1072" font-size="14">PLAN   /   100 cm GRID      •      CHECK PATH ONLY      •      BLENDER LOCAL XYZ</text></g></svg>''')
(R/'A_OF012_v01_Route.svg').write_text(''.join(svg))
