"""Regenerate display outlines from Strings.json. Python 3 and fontTools, outside Blender."""
from pathlib import Path
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
import json,os
path=Path(__file__).resolve().parent
font=TTFont(os.environ.get('CJK_FONT','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),fontNumber=2)
glyphs,cmap=font.getGlyphSet(),font.getBestCmap()
class Trace(BasePen):
    def __init__(self):
        super().__init__(glyphs)
        self.paths=[]
    def _moveTo(self,pt):self.paths.append([pt])
    def _lineTo(self,pt):self.paths[-1].append(pt)
    def _curveToOne(self,a,b,c):
        p=self.paths[-1][-1]
        for i in range(1,7):
            t=i/6
            self._lineTo(tuple(round((1-t)**3*x+3*t*(1-t)**2*y+3*t*t*(1-t)*z+t**3*w) for x,y,z,w in zip(p,a,b,c)))
    def _closePath(self):
        if self.paths[-1][0]==self.paths[-1][-1]:self.paths[-1].pop()
def line(text):
    out=[]
    left=0
    for char in text:
        glyph=glyphs[cmap[ord(char)]]
        p=Trace()
        glyph.draw(p)
        out.extend([[x+left,y] for x,y in path] for path in p.paths if len(path)>=3)
        left+=glyph.width+92
    return [text,out]
src=json.loads((path/'Strings.json').read_text())
(path/'Outlines.json').write_text(json.dumps({k:{t:{lang:line(txt) for lang,txt in words.items()} for t,words in v.items()} for k,v in src.items()},ensure_ascii=False,separators=(',',':')))
