"""Periodic material data, generated in linear space from analytical fields."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
out=Path(__file__).resolve().parents[1]/'Layers'
rng=np.random.default_rng(33036)
def save(name,a):
    Image.fromarray(np.uint8(255*np.clip(a,0,1)+.5)).save(out/(name+'.png'))
def noise(s):
    q=gaussian_filter(rng.standard_normal((h,w)),s,mode='wrap')
    return q/q.std()
def warp(a,x,y):
    return map_coordinates(a,[y,x],order=1,mode='grid-wrap')
h=w=1024
y,x=np.indices((h,w))
fib=np.zeros((h,w))
for amp,num,ln in [(.075,28000,7),(.145,5000,15),(.18,550,24)]:
    a,b=rng.uniform(0,w,(2,num))
    t=rng.uniform(0,np.pi,num);wave=rng.normal(0,1,num)
    val=rng.uniform(-amp,amp,num)
    for d in np.linspace(-1,1,ln*2):
        i=np.int32(np.rint(a+d*ln*.5*np.cos(t)+wave*d*d))
        j=np.int32(np.rint(b+d*ln*.5*np.sin(t)))
        np.add.at(fib,(j%h,i%w),val*(1-d*d))
fib=gaussian_filter(fib,.52,mode='wrap')
# Shared microheight and two different scales of aggregate density.
a=noise(.55)*.066+noise(1.25)*.032+fib*.88
b=noise(2.0)*.067+noise(6)*.056+noise(32)*.032
c=noise(.9)*.064+noise(4.0)*.057+noise(12)*.072+fib+noise(33)*.037
save('Fiber_RGB',np.stack([.5+a,.5+b,.5+c],axis=-1))
h,w=768,1536
y,x=np.indices((h,w));u=x/w;v=1-y/h
a=noise((65,16));b=noise((12,14));c=noise((38,48))
# Marbling follows gravity, winding around the wall rather than a uniform band.
sx=x+19*c+5*b+1.7*noise(3)
sy=y+48*noise((47,39))+17*noise(18)+4*noise(4)
flow=warp(a*.7+b*.14+c*.4,sx,sy)
thin=warp(noise((54,3)),sx,sy)
def curve(q):return .5+.5*np.tanh(q)
line=v+.073*c+.036*flow+.014*b+.004*thin
streak=curve((flow+.33*thin-.67-(v-.56)*2.8)*2)*curve((.90-v)*27)
cloud=curve((.55-line)*16)*.43+.18*curve(-3*flow)+.39*streak
syrup=np.clip(cloud+.22*streak+.14*curve((.51-line)*60),0,1)
froth=.9*curve((v-.942+.006*b+.002*noise(2))*180)
for i in range(3400):
    xx=rng.integers(w);yy=int(h*(.058+rng.normal(0,.006)))
    r=rng.uniform(.35,2.8)
    for j in range(-3,4):
        for k in range(-3,4):
            if j*j+k*k<=r*r:froth[yy+j,(xx+k)%w]=min(1,.3+abs(r*r-j*j-k*k)*.07)
# The clear print area preserves the B01 symbol and the separately bound text.
mask=1-.91*np.exp(-((u-.5)/.103)**2-((v-.57)/.306)**4)
save('Brew_RGB',np.stack([syrup*mask,froth,mask*(.36+.106*flow+.04*noise(1.5))],axis=-1))
