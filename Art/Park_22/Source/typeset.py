"""Independent art boards and header textures. Source of truth is Data/Type.json."""
from pathlib import Path
import json,cairosvg,html
R=Path(__file__).resolve().parents[1]
for k,(zh,en,code,color) in json.load(open(R/'Data/Type.json')).items():
 tall=k.startswith('Map')
 w,h=(768,1072) if tall else (1440,336)
 S=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="Noto Sans CJK SC, sans-serif"><rect width="100%" height="100%" fill="#{color}"/>']
 def rect(x,y,w,h,c):S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{c}"/>')
 def text(x,y,t,r,col='fff9e6',bold=500):S.append(f'<text x="{x}" y="{y}" font-size="{r}" font-weight="{bold}" fill="#{col}">{html.escape(t)}</text>')
 if tall:
  rect(0,238,768,834,'f2eadb');text(44,110,zh,74,bold=650);text(48,181,en,38)
  text(59,368,code,82,color,700)
  for j,(a,c) in enumerate(json.load(open(R/'Data/Stops.json'))):
   y=453+j*102
   if j<5:rect(91,y,9,102,color)
   S.append(f'<circle cx="95" cy="{y}" r="19" fill="#f5efdf" stroke="#{color}" stroke-width="8"/>')
   text(156,y+15,a,38,'243833',600);text(155,y+51,c,24,'555c55')
 else:
  rect(4,5,13,325,'ebc489');rect(344,67,3,202,'b9ac95')
  text(64,213,code,min(135,410//max(1,len(code))),'ffd398',650)
  text(411,171,zh,min(118,932//max(1,len(zh))),bold=600);text(417,263,en,min(52,1530//max(1,len(en))))
 cairosvg.svg2png(bytestring=(''.join(S)+'</svg>').encode(),write_to=str(R/'Graphics'/(k+'.png')))
