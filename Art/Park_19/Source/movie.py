"""Continuous distance-parametrized camera review. Each floor changes inside the same cab."""
from walk import *
from math import sin,cos,radians
P=json.loads((R/'Data/Walks.json').read_text())['P15 Walk Metro']
p=np.asarray(P['path']);d=np.asarray(P['metres'])
a,b=d[-7],d[-6]
# Read floor changes from the actual track even if a new approach is added.
idx=np.argmax(np.diff(p[:,2]));a,b=d[idx:idx+2]
heading=np.array([[0,-120,14],[1.6,-158,1],[5,-178,-4],[9.7,-185,-3],[11.8,-222,-4],[13.6,-275,-4],[15.3,-313,6],[16.83,-360,18],[26,-360,17],[30,-360,8],[32.35,-363,-4],[34,-370,-4],[35.9,-415,-4],[37.7,-450,-6],[39.35,-451,-14],[40.35,-477,-2],[41.524,-513,-1],[43.06,-452,-3],[47.86,-450,-3],[50.5,-433,-1],[53.1,-443,-4],[57,-475,-4],[60,-468,-4],[64.5,-447,-3],[67.72,-402,-3],[70,-360,-3],[71.7,-334,3],[73.85,-294,4],[75.44,-266,0],[77.45,-220,-4],[79.44,-182,-4],[a,-178,-2],[b,-360,-2],[83,-360,-2],[84.92,-400,-3],[86.26,-433,-4],[88.26,-400,-3],[89.9,-366,-4],[91.6,-357,-3],[93.29,-400,-5],[94.7,-493,-16],[d[-1],-538,-18]])
def pose(m):
 lift=m>a and m<b
 pos=np.array([np.interp(m,d,p[:,i]) for i in range(3)])
 if lift:pos=p[idx if m<(a+b)/2 else idx+1].copy()
 pos[2]+=1.53
 u=np.searchsorted(heading[:,0],m,side='right')
 u=max(1,min(len(heading)-1,u));left,right=heading[u-1:u+1]
 t=np.clip((m-left[0])/(right[0]-left[0]),0,1)
 _,yaw,pitch=left+(right-left)*(t*t*(3-2*t))
 yaw,pitch=radians(yaw),radians(pitch)
 aim=pos+[cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)]
 return pos,aim,20.25
timeline=np.array([[0,0],[1,0],[8.6,11.8],[11.25,15.3],[21.76,32.1],[26.7,39.55],[29.8,41.53],[32.2,45.1],[44.3,67.72],[48.1,73.8],[53.44,a],[54.95,b],[57.65,84.9],[60.11,88.29],[63.86,93.282],[66,95.27379],[67.56,95.27379]])
fps=int(os.getenv('FPS','16'));n=round(timeline[-1,0]*fps)
if 'proof' in sys.argv:
 for k in np.arange(0,67,2):
  save(D/('Step%02d.jpg'%k),*pose(np.interp(k,*timeline.T)))
 sys.exit(0)
out=R/'Walk.mp4'
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-vf','vflip','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
starttime=time.time()
for i in range(n):
 t=i/fps
 m=np.interp(t,*timeline.T)
 img=frame(*pose(m))
 if 53.44<t<54.95:img=(np.frombuffer(img,dtype='u1')*max(0,(abs(t-54.195)-.124)/.631)).astype('u1').tobytes()
 q.stdin.write(img)
 if i%60==0:print(i,n,round(t,1),round(m,2),round(time.time()-starttime,2),flush=True)
q.stdin.close()
assert not q.wait()
(R/'Data/Film.json').write_text(json.dumps(dict(fps=fps,duration=n/fps,metres=timeline.tolist(),angles=heading.tolist()),indent=1))

