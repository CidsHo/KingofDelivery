"""Distance along the real pickup to delivery camera rail. Two outputs use a single visibility pass."""
from walk import *
from math import sin,cos,radians
P=json.loads((R/'Data/Walks.json').read_text())['P15 Walk South']
p=np.asarray(P['path']);d=np.asarray(P['metres'])
idx=np.argmax(np.diff(p[:,2]));a,b=d[idx:idx+2]
heading=np.array([[0,-88,-34],[.51,-99,-18],[1.96,-214,0],[3.23,-271,-5],[4.72,-323,-1],[6.74,-359,0],[11,-354,1],[18,-336,5],[22.81,-357,-2],[25.94,-296,0],[27.46,-270,2],[32,-255,9],[38,-262,9],[42,-271,6],[46,-268,8],[49.15,-270,11],[50.8,-268,11],[52.7,-231,7],[54.83,-188,-1],[58,-180,-3],[65,-172,1],[70,-181,4],[76,-199,8],[81,-198,1],[85.37,-251,0],[87.81,-270,5],[92.94,-310,9],[96.86,-313,11],[99.44,-306,19],[104.49,-316,4],[108,-317,3],[115,-300,6],[118,-319,-1],[122.42,-299,1],[124.39,-272,0],[125.9,-264,0],[127.9,-192,-2],[129.14,-180,-4],[a,-180,-2],[b,-360,-2],[133.23,-360,1],[135.05,-429,-3],[136.6,-446,-2],[138.15,-386,0],[139.79,-360,1],[141.93,-368,-3],[143.33,-455,-7],[144.45,-523,-19],[d[-1],-538,-17]])
def pose(m):
 pos=np.array([np.interp(m,d,p[:,i]) for i in range(3)])
 if a<m<b:pos=p[idx if m<(a+b)/2 else idx+1].copy()
 pos[2]+=1.53
 u=max(1,min(len(heading)-1,np.searchsorted(heading[:,0],m,side='right')))
 left,right=heading[u-1:u+1];t=np.clip((m-left[0])/(right[0]-left[0]),0,1)
 _,yaw,pitch=left+(right-left)*(t*t*(3-2*t))
 yaw,pitch=radians(yaw),radians(pitch)
 return pos,pos+[cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)],19.8
timeline=np.array([[0,0],[1.28,0],[4.56,3.92],[5.37,4.77],[17.55,25.77],[29.89,46.75],[32.7,50.8],[33.61,50.8],[53.56,84.67],[59.1,92.92],[66.92,105.46],[78.03,123.0],[81,127.2],[83.63,a],[85.23,b],[88,134.64],[90.24,138.03],[93.85,143.06],[96.09,d[-1]],[98.16,d[-1]]])
fps=int(os.getenv('FPS','15'));n=round(timeline[-1,0]*fps)
if 'proof' in sys.argv:
 for k in [0,2,4,6,10,15,18,22,26,30,33,36,39,45,51,54,57,61,64,67,70,74,78,81,83,86,88,90,92,94,96]:
  for tag,img in zip(['D','N'],frame(*pose(np.interp(k,*timeline.T)))):
   Image.frombytes('RGB',(W,H),img).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(D/(tag+'%02d.jpg'%k),quality=93)
 sys.exit(0)
procs=[]
for tag in ('Day','Night'):
 out=R/(tag+'.mp4')
 procs.append(subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-vf','vflip','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-movflags','+faststart',str(out)],stdin=subprocess.PIPE))
starttime=time.time()
for i in range(n):
 t=i/fps;m=np.interp(t,*timeline.T)
 for q,img in zip(procs,frame(*pose(m))):
  if 83.63<t<85.23:img=(np.frombuffer(img,dtype='u1')*max(0,(abs(t-84.43)-.136)/.664)).astype('u1').tobytes()
  q.stdin.write(img)
 if i%60==0:print(i,n,round(t,1),round(m,2),round(time.time()-starttime,2),flush=True)
for q in procs:
 q.stdin.close()
 assert not q.wait()
(R/'Data/Film.json').write_text(json.dumps(dict(fps=fps,duration=n/fps,metres=timeline.tolist(),angles=heading.tolist()),indent=1))
