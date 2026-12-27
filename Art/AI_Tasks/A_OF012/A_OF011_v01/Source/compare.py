from pathlib import Path
from PIL import Image
import csv,numpy as np
R=Path(__file__).resolve().parents[1]
with open(R/'Checks/Night.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['ROI','Left','Top','Right','Bottom','Night','Off','Delta'])
 for n,rect in [('Threshold interior',(556,211,639,453)),('Public wall',(194,176,300,339)),('Room sign',(343,263,444,310)),('Turn',(827,123,909,153))]:
  x,y,u,v=rect
  a,b=[np.mean(np.asarray(Image.open(R/f'Previews/A_OF011_v01_{k}.jpg'))[y:v,x:u]@[.2126,.7152,.0722]) for k in ['Night','Off']]
  w.writerow([n,*rect,round(a,2),round(b,2),round(b-a,2)])
