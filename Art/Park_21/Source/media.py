"""Decode both reels start to finish and compare camera clocks and shutter points."""
import hashlib, subprocess as sub,json,math,os
from pathlib import Path
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('KOD_CACHE',R/'Cache/check'));D.mkdir(exist_ok=True,parents=True)
f=json.loads((R/'Data/Film.json').read_text())
report={};strips=[]
for name in ['Day','Night']:
 p=R/(name+'.mp4')
 info=json.loads(sub.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(p)]))['streams']
 assert len(info)==1
 meta=info[0];frames=int(meta['nb_frames']);fps=f['fps']
 assert meta['codec_type']=='video' and meta['r_frame_rate']==str(fps)+'/1' and frames==round(f['duration']*fps)
 raw=sub.check_output(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p),'-vf','scale=224:126','-threads','1','-pix_fmt','rgb24','-f','rawvideo','-'])
 pix=np.frombuffer(raw,np.uint8).reshape(-1,126,224,3)
 assert len(pix)==frames
 lumen=pix.mean((1,2,3))
 dark=np.where(lumen<4)[0]/fps
 assert len(dark) and min(dark)>83.63 and max(dark)<85.23
 report[name]=dict(size=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),width=meta['width'],height=meta['height'],codec=meta['codec_name'],fps=fps,seconds=float(meta['duration']),frames=frames,fadeRange=[min(dark),max(dark)],outsideMean=round(lumen[21*fps:31*fps].mean(),2))
 strips.append(pix[[round(t*fps) for t in [0,5,18,25,29,33,40,55,61,64,67,70,76,80,83,86,88,90,92,96]]].copy())
 assert not len([i for i in range(2,frames) if 5<i/fps<80 and np.abs(int(lumen[i])-int(lumen[i-1]))>160])
 del pix,raw
both=np.stack(strips).reshape(2,4,5,126,224,3).transpose(1,0,3,2,4,5).reshape(1008,1120,3)
Image.fromarray(both).save(D/'reels.jpg',quality=92)
assert report['Day']['outsideMean']>report['Night']['outsideMean']
(R/'Checks/Film.json').write_text(json.dumps(report,indent=1))
print('DECODED',report)
