def samples():
 group('04 Material library')
 quartz=mat('Grey travertine','8c877d',.44,0,13,(1,1,4),.43)
 china=mat('Ceramic blue','49848a',.25,.08,48)
 stock=[oak,slat,sage,quartz,flax,china,clay,stone,jade,walnut,slate]
 glow=mat('Wall wash','ffdfa4',emit=(room,5.6))
 credenza(1.575,5.615,2.91,slate,oak)
 folios(.276,5.593,.807,9)
 folios(2.286,5.61,.807,8)
 for j in range(6):
  x=.38+j*.477
  box('Sample mounting track',x,5.868,1.774,.453,.063,1.618,coal,.004)
  box('Large format sample',x,5.82,1.772,.43,.039,1.565,stock[[1,3,6,8,0,4][j]],.006)
  box('Reference chip',x+.106,5.797,1.103,.136,.007,.062,pale)
  box('Edge mounting',x+.106,5.793,1.092,.096,.001,.006,slate)
 box('Cove',1.62,5.74,2.65,3.07,.27,.074,slate,.003)
 box('Cove LED',1.62,5.652,2.609,2.97,.032,.01,glow)
 area('Sample wash',1.62,5.62,2.586,2.92,.042,18,(1,.84,.61),(0,.26,-1))
 foliage(3.343,5.498,.005,.175,.99)
 for i in range(8):
  y=1.488+i*.508
  for j in range(3):
   v=.624+j*.659
   box('Swatch',.15,y,v,.074,.464,.611,stock[(i+j*3)%11],.006)
   box('Tension bolt',.19,y+.175,v+.231,.011,.036,.04,nickel)
 for j in range(4):box('Rail',.092,3.267,.295+j*.66,.052,4.114,.039,coal,.003)
 for j in range(5):box('Stile',.097,1.249+j*1.013,1.28,.052,.04,1.996,coal,.003)
 for i in range(4):
  y=1.437+i*.932
  box('Ladder',3.445,y,1.252,.322,.037,2.49,slate,.004)
  if i==3:break
  for j in range(5):
   z=.233+j*.443
   box('Shelf',3.439,y+.466,z,.33,.897,.025,oak,.003)
   for k in range(6):
    u=y+.167+.114*k
    h=rng.uniform(.228,.399);m=stock[(i+5*j+k//2)%11]
    box('Swatch album',3.438,u,z+.013+h/2,.269,.106,h,m,.003)
    box('Spine decal',3.3025,u,z+.16,.002,.071,.072,file)
    rod('Eyelet',(3.302,u,z+.068),(3.3,u,z+.068),.012,coal)
 group('05 Work island')
 box('Support',1.97,2.24,.464,1.483,.936,.775,pine,.006)
 box('Plinth',1.97,2.24,.047,1.399,.861,.084,coal,.003)
 for j in range(6):
  x=1.97+(j-2.5)*.245
  box('Drawer',x,1.76,.464,.238,.019,.743,slate,.005)
  box('Flush handle',x,1.743,.727,.137,.019,.033,coal,.002)
 box('Cutting bench',1.97,2.24,.871,1.58,1,.038,stone,.006)
 drawmat(2.347,2.374,.89)
 for i in range(6):
  box('Material offcuts',1.517,2.461,.899+i*.018,.4,.366,.018,stock[i],.002,.098*math.sin(i))
 for i in range(6):
  box('Finish chip',2.051+i*.091,1.942,.902,.079,.153,.024,stock[(i+7)%11],.003)
 coffee(1.924,2.567,.89,clay);marks(1.946,2.431,.89)
 for i in range(18):box('Knife marks',rng.uniform(1.762,2.021),rng.uniform(2.142,2.251),.89025,.001,.054,.00041,rub,0,rng.uniform(-.4,.54))
 for x in [1.322,2.62]:rod('Hanger',(x,2.4,2.27),(x,2.4,2.998),.003,coal)
 box('High CRI task light',1.97,2.4,2.284,1.61,.076,.065,coal,.004)
 box('Lens',1.97,2.4,2.249,1.595,.067,.006,glow)
 area('Task light',1.97,2.4,2.226,1.56,.061,18,(.99,.97,.9))
