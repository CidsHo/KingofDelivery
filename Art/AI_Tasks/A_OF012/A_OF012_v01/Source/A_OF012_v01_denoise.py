import oidn as od,numpy as np,sys
from PIL import Image
dev=od.NewDevice();od.CommitDevice(dev)
for path in sys.argv[1:]:
 a=np.array(Image.open(path).convert('RGB'),dtype='float32')/255
 h,w,c=a.shape
 f=od.NewFilter(dev,'RT');out=np.empty_like(a)
 for k,t in [('color',a),('output',out)]:od.SetSharedFilterImage(f,k,t,od.FORMAT_FLOAT3,w,h)
 od.CommitFilter(f);od.ExecuteFilter(f);print(path,od.GetDeviceError(dev))
 Image.fromarray(np.clip(out*255+.5,0,255).astype('uint8')).save(path.replace('.png','_Clean.png'))
 od.ReleaseFilter(f)
od.ReleaseDevice(dev)
