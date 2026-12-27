"""Regenerate the redistribution subset after changing Strings.csv using fonttools."""
import csv,os,string
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
D=Path(__file__).resolve().parent
font=TTFont(os.environ.get('FOOD_SC_FONT','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),fontNumber=2)
text=string.ascii_letters+string.digits+' -.'
with (D/'Strings.csv').open(encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):text+=row['zh-CN']+row['en']
assert set(map(ord,text))<=font.getBestCmap().keys()
opts=subset.Options(); opts.name_IDs=[0,1,2,3,4,5,6,13,14]
cut=subset.Subsetter(options=opts);cut.populate(text=text);cut.subset(font)
for rec in font['name'].names:
    m={1:'KOD Food Proof',3:'KODFoodProof-Regular',4:'KOD Food Proof Regular',6:'KODFoodProof-Regular'}
    if rec.nameID in m:rec.string=m[rec.nameID].encode(rec.getEncoding())
if 'CFF ' in font:
    cc=font['CFF '].cff;cc.fontNames[0]='KODFoodProof-Regular';top=cc.topDictIndex[0]
    top.FamilyName='KOD Food Proof';top.FullName='KOD Food Proof Regular'
font.save(D/'Food.otf')
