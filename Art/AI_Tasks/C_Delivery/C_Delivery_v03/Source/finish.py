"""OIDN 1.4 HDR with Cycles feature passes, outside Blender's TBB runtime."""
import oidn as od,numpy as np,sys,ctypes as ct
from pathlib import Path
root=Path(sys.argv[1])
data={k:np.load(root/(k+'.npy')) for k in ('color','albedo','normal')}
out=data['output']=np.empty_like(data['color'])
h,w,c=out.shape
device=od.NewDevice();od.CommitDevice(device)
f=od.NewFilter(device,'RT')
for k,a in data.items():od.SetSharedFilterImage(f,k,a,od.FORMAT_FLOAT3,w,h)
flag=od.__lib_oidn.oidnSetFilter1b
flag.argtypes=[ct.c_void_p,ct.c_char_p,ct.c_bool];flag.restype=None
flag(f,b'hdr',True)
od.CommitFilter(f);od.ExecuteFilter(f);assert not od.GetDeviceError(device)
np.save(root/'result.npy',out)
od.ReleaseFilter(f);od.ReleaseDevice(device)
