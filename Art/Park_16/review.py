from pathlib import Path
import json,base64
from io import BytesIO
from PIL import Image
R=Path(__file__).resolve().parent
spec='Bouquet_Day Old_Bouquet_Day Shelf_Day Old_Shelf_Day FlowerFit_Day Flowerhall_Day Fit ReaderFit_Day Bookroom_Day Lane_Day Old_Lane_Day Flowerhall_Night Binding_Day'.split()
def inline(k):
 image=R/'Fit.png' if k=='Fit' else R/'Views'/(k+'.png')
 if k=='Fit':return 'data:image/png;base64,'+base64.b64encode(image.read_bytes()).decode()
 img=Image.open(image).convert('RGB');tmp=BytesIO()
 img.save(tmp,'JPEG',quality=94,subsampling=0)
 return 'data:image/jpeg;base64,'+base64.b64encode(tmp.getvalue()).decode()
data={k:inline(k) for k in spec}
s=(R/'Review.template.html').read_text()
assert all(k in s for k in data)
(R/'Review.html').write_text(s.replace('__FRAMES__',json.dumps(data)))
print('Rendered',len(data),'unique views')
