"""Side route from the street threshold through the tall atrium to the west cab."""
from walk import *
from math import cos,sin,radians
keys=np.array([
 [0,-12.6,-35.49,95,9],[2.6,-12.6,-32.25,115,21],
 [4.7,-12.6,-29.57,110,7],[6.3,-12.6,-27.76,90,1],
 [9.7,-12.6,-23.63,90,-3],[11.7,-12.6,-21.17,88,-3],
 [12.6,-12.6,-20.4,102,-3],[13.9,-12.85,-20.4,173,-1],
 [16.1,-15.37,-20.4,180,0],[17.3,-16.27,-20.4,198,0]])
fps=15;out=R/'Entrance.mp4'
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-vf','vflip','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
for i in range(round(keys[-1,0]*fps)):
 t=i/fps;j=np.searchsorted(keys[:,0],t,side='right')
 a,b=keys[j-1:j+1];u=(t-a[0])/(b[0]-a[0]);_,x,y,_,_=a+u*(b-a)
 yaw,pitch=map(radians,(a+(u*u*(3-2*u))*(b-a))[3:])
 eye=np.array([x,y,1.53]);aim=eye+np.array([cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)])
 q.stdin.write(frame(eye,aim,20.25))
q.stdin.close()
assert not q.wait()
(R/'Data/Entrance.json').write_text(json.dumps({'keys_t_x_y_yaw_pitch':keys.tolist(),'eye':1.53,'fps':fps},indent=1))
