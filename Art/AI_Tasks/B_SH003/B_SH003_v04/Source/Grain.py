"""Straight quarter-sawn oak with pores, rays, subtle arcs and knots. 1.6m by .8m."""
import numpy as np
from scipy.ndimage import zoom,map_coordinates,gaussian_filter
from PIL import Image
rng=np.random.default_rng(338)
w,h=2048,1024
x,y=np.meshgrid(np.arange(w)/w,np.arange(h)/h)
def field(a,b,order=3):
 return zoom(rng.normal(size=(b,a)),(h/b,w/a),order=order,mode='wrap')
s=y+.004*field(4,10)+.001*field(10,23)+.00028*field(42,108)
mask=0
for i,j,a,b in [(0.31,.36,.021,.016),(.72,.79,.038,.026),(.86,.19,.013,.013),(.08,.92,.01,.006),(.68,.22,.008,.012),(.51,.66,.013,.01)]:
 d=((x-i)/a)**2+((s-j)/b)**2
 s-=.53*(s-j)*np.exp(-d*.18)
 mask+=np.exp(-d*1.4)*(.63+.35*np.sin(d*6))
def streak(a,b):
 return map_coordinates(rng.normal(size=(b,a)),[s*b,x*a],mode='wrap')
g=(s+.004*streak(2,22))*91
v=streak(5,460)*5+streak(6,30)*7+streak(5,9)*5+streak(55,840)*5
pores=streak(280,1160)
v+=-10*(np.sin(6.283*g)+.52*np.cos(12.566*g)) -18*(np.cos(g*6.283+1)>.92)*(.4+.25*streak(9,280))
v+=-22*np.maximum(pores-1,0)+4*rng.normal(size=x.shape)-61*mask
a=np.clip(np.array([155,106,68])+v[:,:,None]*[1,.98,.81],0,255).astype('uint8')
Image.fromarray(a).save('Materials/B04_Oak.jpg',quality=93,subsampling=0)
