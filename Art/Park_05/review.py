"""Rebuild the offline lighting review. GitHub uses JPG previews, local pack contains the original PNGs."""
from pathlib import Path
from base64 import b64encode
import json, sys
root=Path(__file__).resolve().parent
def build(path,views):
    data={}
    for shot in ('Gate','Walk','East','Studio','Window'):
        for state in ['Day','Dusk','Night']+(['Off'] if shot in ('Studio','Window') else []):
            key=shot+'_'+state
            file=views/(key+'.jpg')
            if not file.exists():file=views/(key+'.png')
            fmt='jpeg' if file.suffix=='.jpg' else 'png'
            data[key]='data:image/'+fmt+';base64,'+b64encode(file.read_bytes()).decode()
    html=(root/'Review.template.html').read_text().replace('__IMAGE_DATA__',json.dumps(data)).replace('__SCENE_PROFILE__',(root/'Profile.json').read_text())
    path.write_text(html,encoding='utf8')
    print(path,len(data),path.stat().st_size)
if __name__=='__main__':
    build(Path(sys.argv[1]) if len(sys.argv)>1 else root/'KOD_P05_Review.html',Path(sys.argv[2]) if len(sys.argv)>2 else root/'Views')
