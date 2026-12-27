"""Measure encoded PNG relative brightness in fixed window regions; no image corrections."""
from pathlib import Path
import csv
from PIL import Image,ImageStat
R=Path(__file__).resolve().parent
im=[Image.open(R/'Views'/('Window_'+s+'.png')).convert('RGB') for s in ('Night','Off')]
w,h=im[0].size
assert im[1].size==(w,h)
with (R/'Checks'/'Window.csv').open('w',newline='') as f:
 out=csv.writer(f,lineterminator='\n')
 out.writerow(['Zone','X0','Y0','X1','Y1','Night_rgb_luma','Off_rgb_luma','Change_pct'])
 for label,x,y,u,v in [('Hall',.045,.315,.164,.589),('1206',.365,.392,.79,.578)]:
  region=(round(w*x),round(h*y),round(w*u),round(h*v))
  a,b=[sum(m*c for m,c in zip(ImageStat.Stat(pic.crop(region)).mean,[.2126,.7152,.0722])) for pic in im]
  diff=(b-a)/a*100
  row=[label,*region,round(a,2),round(b,2),round(diff,2)]
  print(row);out.writerow(row)
  if label=='1206': assert diff < -50
  else: assert abs(diff)<15
