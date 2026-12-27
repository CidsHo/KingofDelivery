"""Validate links, make a complete archive and an offline single-file comparison."""
from pathlib import Path
import base64,hashlib,json,re,sys,zipfile
from PIL import Image
R=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]).resolve()
out.mkdir(exist_ok=True,parents=True)
for link in re.findall(r'\]\((.*?)\)',(R/'RETURN.md').read_text()):assert (R/link).exists(),link
page=(R/'Compare.html').read_text()
db={}
for p in sorted((R/'Preview').glob('*.png')):
    key=p.stem.removeprefix('CDL_v03_')
    Image.open(p).verify()
    if key=='Compare':continue
    assert ("'"+key+"'") in page,key
    db[key]='data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
assert len(db)==21,len(db)
page=page.replace("pic=k=>'Preview/CDL_v03_'+k+'.png'","store="+json.dumps(db)+",pic=k=>store[k]")
page=page.replace('target="_blank"','download').replace("$('#current').alt=label","$('#original').download='CDL_v03_'+key+'.png';$('#current').alt=label").replace('查看原图 ↗','下载原图 ↓')
(out/'C_Delivery_v03_Compare.html').write_text(page)
files=sorted(f for f in R.rglob('*') if f.is_file() and f.name!='SHA256SUMS')
dig=R/'SHA256SUMS'
dig.write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(R))+'\n' for f in files))
archive=out/'C_Delivery_v03.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for f in files+[dig]:z.write(f,str(f.relative_to(R.parent)))
with zipfile.ZipFile(archive) as z:assert not z.testzip()
print(len(files)+1,'files',archive.stat().st_size,'bytes')
