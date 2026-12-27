"""From the floor geometry extracted by Blender. 0,0 on image = (-30,-6) m."""
from pathlib import Path
import zlib,json
from PIL import Image,ImageDraw,ImageColor
R=Path(__file__).resolve().parent
N=3600
im=Image.new('RGB',(N,N),'#faf9f5');pen=ImageDraw.Draw(im)
for z,rgb,xy in sorted(json.loads(zlib.decompress((R/'Checks/Plan.zlib').read_bytes())),key=lambda x:x[0]):
 pts=[(round(x*N/36000),round(y*N/36000)) for x,y in xy]
 base=ImageColor.getrgb('#'+rgb)
 if z<=18:col=tuple(int(.44*v+.56*e) for v,e in zip(base,[236,233,222]));stroke='#cecfc8'
 else:
  col=tuple(int(.85*v+26) for v in base);stroke='#50615e' if z<2050 else '#263d39'
 pen.polygon(pts,fill=col,outline=stroke,width=1 if z<=1300 else 2)
im.resize((1800,1800),Image.Resampling.LANCZOS).save(R/'Floor.png',optimize=True)
