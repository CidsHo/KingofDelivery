"""Open Image Denoise using the A12 display RGB workflow."""
import oidn as od,numpy as np,sys,time
from PIL import Image
from pathlib import Path
R=Path(__file__).resolve().parents[1]
src=Path(sys.argv[1]);dev=od.NewDevice();od.CommitDevice(dev)
for _ in range(300):
 for p in sorted(src.glob('A11_v01_*.png')):
  dest=R/'Preview'/p.name
  if dest.exists() and dest.stat().st_mtime>=p.stat().st_mtime:continue
  try:a=np.array(Image.open(p).convert('RGB'),dtype='float32')/255
  except OSError:continue
  h,w,c=a.shape;f=od.NewFilter(dev,'RT');out=np.empty_like(a)
  for k,t in [('color',a),('output',out)]:od.SetSharedFilterImage(f,k,t,od.FORMAT_FLOAT3,w,h)
  od.CommitFilter(f);od.ExecuteFilter(f);assert not od.GetDeviceError(dev)
  Image.fromarray(np.clip(out*255+.5,0,255).astype('uint8')).save(dest);od.ReleaseFilter(f)
 if len(list((R/'Preview').glob('A11_v01_*.png')))>=int(sys.argv[2]):break
 time.sleep(4)
od.ReleaseDevice(dev)
