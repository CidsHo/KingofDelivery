"""Ground floor lobby, lift hall and roofed arrival. One open south-facing lift cab serves both route endpoints."""
def bank(ground):
 h=4.55 if ground else 2.84
 g=Batch()
 g.cub(0,30.672,h/2,9.438,3.343,h,stone)
 for x,w in [(-3.627,2.158),(1.954,5.529)]:
  g.cub(x,27.729,h/2,w,2.568,h,stone)
 g.cub(-1.679,27.729,2.427+(h-2.427)/2,1.768,2.568,h-2.427,stone)
 g.cub(-1.679,26.363,2.42,1.817,.187,.113,nickel)
 for q in [-1,1]:
  x=q*1.68
  for side in [-1,1]:
   g.cub(x+.831*side,26.366,1.201,.12,.176,2.402,nickel)
   g.cub(x+.916*side,26.382,1.202,.044,.137,2.405,frame)
  g.cub(x,26.378,2.422,1.901,.148,.099,nickel)
  g.cub(x,26.347,2.587,.817,.105,.22,shade)
  for j in range(4):
   g.cub(x+(j-1.5)*.078,26.292,2.588+.012*abs(j-1.5),.054,.011,.044,warm if j<2 else signal)
 for i in [-1,1]:
  g.cub(1.68+.381*i,26.384,1.169,.757,.118,2.338,nickel)
  g.cub(1.68+.381*i,26.32,.184,.747,.019,.257,steel)
  g.cub(-1.68+i*.836,27.688,1.217,.031,2.542,2.433,nickel)
  g.cub(-1.68+i*.792,27.76,1.064,.039,2.137,.049,bronze)
 g.cub(-1.68,28.964,1.206,1.693,.064,2.412,nickel)
 g.cub(-1.68,28.921,1.389,1.337,.027,1.509,steel)
 g.cub(-1.68,28.884,1.027,1.599,.062,.037,bronze)
 g.cub(-1.68,27.689,2.394,1.677,2.491,.046,cream)
 g.cub(-1.68,27.629,2.364,1.367,1.953,.023,bulb)
 g.cub(-.871,27.133,1.194,.055,.28,.601,frame)
 for i in range(5):
  for j in range(3):g.cub(-.836,27.063+.063*j,1.059+.081*i,.023,.035,.033,warm if i==1 else nickel)
 for x in [-4.509,4.509,-3.06,3.06]:
  g.cub(x,26.391,h/2,.097,.147,h,bronze)
  g.cub(x,26.301,h/2,.032,.037,h-.193,warm)
 g.cub(0,26.351,1.197,.167,.17,.416,steel)
 for i in [-1,1]:g.cub(0,26.26,1.197+i*.093,.061,.027,.062,logo)
 put('Elevator bank',g.end('Escutcheons and cabin'),0,0,0)
 sign('Bank',3.796,26.39,1.777,.291)
 box('Lift identification',-3.788,26.362,1.748,1.125,.119,.632,frame,.009)
 if ground:text('Floor 1','01',-3.788,26.294,1.748,.478)
 else:
  for k in range(2,floors+1):
   visible(text('Floor '+str(k),f'{k:02d}',-3.788,26.294,1.748,.478),k,True)
 area('Cabin',-1.68,27.659,2.293,1.11,1.71,33)
 area('Lift wash',0,25.252,2.68 if not ground else 3.693,6.892,.817,127 if not ground else 281,(0,.619,-1))
def foundation():
 group('10 Ground')
 g=Batch();slab(g,-.147,.146,ecru,.015,2.55)
 slab(g,4.536,.133,plaster,-.027,2.55)
 for j in range(12):
  g.cub((j-5.5)*2.35,24.189,.0003,.006,18.281,.00056,steel)
 for j in range(10):g.cub(0,15.217+j*1.844,.0003,25.9,.006,.00055,steel)
 for i in [-1,1]:
  g.cub(i*4.278,14.092,2.58,.502,2.683,5.16,bronze)
  g.cub(i*4.016,13.301,2.274,.043,.867,4.432,warm)
  # Fixed side panes, two leaves held open.
  g.cub(i*3.026,15,2.027,2.194,.053,4.054,pane)
  g.cub(i*1.928,14.976,2.021,.08,.126,4.042,nickel)
  g.cub(i*2.933,14.802,1.674,1.983,.044,3.348,glass)
  g.cub(i*1.963,14.81,1.674,.055,.092,3.348,nickel)
  g.cub(i*2.934,14.747,1.219,1.938,.013,.055,cream)
  g.cub(i*2.043,14.707,1.237,.047,.063,.608,bronze)
  g.cub(i*3.025,14.792,.136,2.119,.153,.272,nickel)
 g.cub(0,14.916,3.687,8.221,.27,.586,pane)
 g.cub(0,14.81,3.377,8.228,.252,.109,frame)
 g.cub(0,14.126,4.451,8.464,2.607,1.017,stone)
 g.cub(0,14,5.193,11,4.8,.33,band)
 g.cub(0,12.446,4.968,10.512,.168,.126,logo)
 for j in range(7):
  g.cub((j-3)*1.302,12.246,5.016,.669,.669,.039,bulb)
 g.cub(0,16.061,.004,3.873,1.635,.008,frame)
 for j in range(16):g.cub(0,15.306+.099*j,.009,3.812,.027,.0035,steel)
 put('Entrance glass canopy and paving',g.end('Entrance'),0,0,0)
 sign('Building',0,12.809,4.438,.759)
 area('Canopy',0,12.929,3.894,6.466,1.263,131,dr='Sign')
 group('11 Lobby')
 bank(True)
 # Public hall, north service suites behind secure doors.
 for side in [-1,1]:
  x=side*10.16
  box('Service wall',x,27.561,2.261,10.908,.177,4.522,plaster)
  box('Side return',side*15.473,35.766,2.261,.153,16.51,4.522,stone)
  for j in range(6):
   box('Wood reveal',x+side*(3.996-j*.112),27.433,2.239,.062,.103,4.371,veneer,.002)
  art(x,27.422,2.67,4.2,2.27)
  cabinet(x,27.119,4.311,7)
  box('Staff door',side*6.041,27.391,1.349,1.575,.18,2.698,stone)
  box('Staff panel',side*6.041,27.288,1.311,1.415,.054,2.609,veneer,.004)
  box('Handle',side*6.576,27.195,1.196,.046,.121,.697,bronze,.004)
  box('Private',side*6.041,27.24,1.773,.648,.041,.261,frame,.002)
  # Rows of translucent sidelights protect the rear staff zone from street views.
  box('Rear screen',side*7.125,14.299+depth,2.221,14.23,.138,4.442,dim)
  for y in [18.003,25.889]:
   box('Column',side*13.349,y,2.24,.746,.746,4.48,ecru,.017)
   box('Column foot',side*13.349,y,.155,.79,.799,.31,bronze,.004)
  for y in [19.614,24.614]:
   box('Ceiling reveal',x,y,4.419,8.27,.235,.194,shade)
   box('Diffuser',x,y,4.314,8.173,.114,.019,bulb)
  area('Lounge',x,21.411,4.261,5.959,7.396,608)
  indoor_tree(side*12.161,18.32,0,.433,2.332)
  indoor_tree(side*12.19,24.261,0,.352,1.893)
 for x in [-2.046,-.751,.751,2.046]:
  box('Turnstile',x,22.449,.498,.319,1.617,.996,steel,.067)
  box('Reader deck',x,22.449,1.001,.311,1.571,.038,shade,.009)
  box('Entry sensor',x,21.882,1.03,.182,.27,.036,blueprint,.008)
  box('Go',x,21.642,.826,.178,.027,.052,signal,.003)
  box('Wing open',x+.179*(1 if x<0 else -1),22.718,.531,.027,.586,.743,pane)
 for side in [-1,1]:
  box('Control rail',side*3.324,22.465,.547,2.137,.044,1.084,pane)
  for j in [-1,1]:box('Support',side*3.324+j*1.063,22.465,.592,.059,.097,1.184,nickel)
  box('Top rail',side*3.324,22.465,1.151,2.225,.105,.064,bronze)
 for j in range(6):
  box('Arrival light',0,16.504+1.525*j,4.512,6.273,.125,.048,bulb)
 area('Entry',0,19.279,4.249,6.074,6.219,513)
 rx=6.918 if isB else -6.918
 handoff(rx,21.363,4.017,1.007,False)
 sign('Lobby',rx,21.031,1.688,.318)
 box('Reception marker',rx,21.081,1.688,2.117,.078,.524,stone,.012)
 for j in [-1,1]:rod('Support cable',(rx+j*.919,21.08,1.94),(rx+j*.919,21.08,4.526),.008,nickel)
 chair(rx,22.173,pi)
 indoor_tree(rx+2.458,21.326,0,.298,1.771)
 for x,y in [(-rx,20.547),(-rx,24.348),(rx+(-2 if rx<0 else 2),24.476)]:
  bench(x,y+.868)
  tube('Side table',x,y,.218,.295,.436,stone,.25,.004)
  tube('Stone top',x,y,.45,.575,.038,ecru,k=28)
  paper(x-.091,y,.469);mug(x+.266,y-.093,.469)
 for x in [-8.319,8.319]:
  box('Soft rug',x,18.048,.003,5.58,2.71,.006,carpet,.005)
  bench(x,17.21,pi)
 if not isB:
  for i in range(4):
   y=16.746+i*1.233
   ring=tube('Suspended opal',0,y,3.918,.711,.132,warm,k=32)
   rod('Cable',(0,y,3.991),(0,y,4.549),.007,bronze)
 else:
  for j in range(5):
   box('Visitor locker',9.361+j*.495,20.222,1.087,.483,.442,2.174,frame,.012)
   for i in range(6):
    box('Locker panel',9.361+j*.495,19.989,.231+i*.338,.456,.026,.315,cream,.004)
    box('Release',9.446+j*.495,19.967,.231+i*.338,.07,.019,.048,blueprint,.002)
foundation()
