"""Bundle the optional self-contained comparison page next to the version folder."""
from pathlib import Path
import base64,json
inputs=sorted(Path('Preview').glob('*.png'))+sorted(Path('Compare').glob('*.png'))
assert len(inputs)==18
inputs+=[Path(n) for n in ['S03_Catalog.csv','C01_Catalog.csv','RETURN.md','B_SH003_v04_Assets.csv']]
data={str(p):base64.b64encode(p.read_bytes()).decode('ascii') for p in inputs}
src=Path('Review.html').read_text()
bootstrap="""const packed=DATA,urls={};
function getURL(k){
 if(!urls[k]){
  const str=atob(packed[k]),bytes=new Uint8Array(str.length);
  for(let i=0;i<bytes.length;i++)bytes[i]=str.charCodeAt(i);
  urls[k]=URL.createObjectURL(new Blob([bytes],{type:k.endsWith('png')?'image/png':'application/octet-stream'}))
 }
 return urls[k]
}
for(const a of document.querySelectorAll('footer a')){
 const path=a.getAttribute('href');a.download=path;a.href=getURL(path);
}
"""
src=src.replace('<script>','<script>\n'+bootstrap.replace('DATA',json.dumps(data)))\
 .replace("file=k=>'Preview/B_SH003_v04_'+k+'.png'","file=k=>getURL('Preview/B_SH003_v04_'+k+'.png')")\
 .replace("src='Compare/B_SH003_v03_'+old+'.png'","src=getURL('Compare/B_SH003_v03_'+old+'.png')")\
 .replace('<a href="S03_Catalog.csv">','<a href="B_SH003_v04_Assets.csv">中文总表</a><a href="S03_Catalog.csv">')
Path('../B_SH003_v04_Review.html').write_text(src)
