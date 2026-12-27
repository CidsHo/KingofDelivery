"""Replant existing perimeter lawns, retaining their old planters and levels."""
zone('Borders')
for i,(x,y,u,v) in enumerate(json.loads((R/'Data/Base.json').read_text())['plots']):
 if i<5:continue
 # Exclude vehicle aprons, reading counter and the direct crossing to H06.
 if i==10:v=100.37
 if i==25:v=121.05
 for j in range(round(max(u-x,v-y)*.63)):
  xx=U(x+.53,u-.53);yy=U(y+.53,v-.53)
  if i==24 and -146.23<xx<-139.77:continue
  if xx<-112 and -54<yy<-48:continue
  plantScale=U(.58,1.21)
  patch(xx,yy,.039,plantScale)
  for k in range(1+(j%3==0)):
   slot('Agapanthus'+str((j+k)%3),xx+U(-.35,.35),yy+U(-.34,.34),.049,U(0,tau),U(.561,.943))
# Grouped irises and foliage soften the paving edges beside the east basin.
for y in [-14.18,-11.42,-6.57,-3.173,1.41]:
 for i in range(5):
  u=U(0,6.28)
  slot('Agapanthus'+str(i%3),117.295+1.27*sin(u),y+.621*cos(u),.345,U(0,tau),U(.56,.896))
# Add a strip of planting between the pool and the rear facade.
bed(112.452,-6.476,1.886,16.451,True)
for y in [-12.6,-7.418,-2.346]:
 slot('Rib seat',110.955,y,0,pi/2)
flush('Recovered lawns')
