# Shared service-shop components. Lights obey the two separate store circuits.
silver=mat('Satin alloy','bfc4c7',.25,.77,140,(1,1,.07))
light=mat('Porcelain','e4e1d9',.22)
black=mat('Screen glass','121d25',.149,.35)
leather=mat('Caramel hide','955237',.488,.07,137)
oled=mat('LCD status','6ed8ef',.33,.23,emit=.81)
wood=mat('Ash boards','af7951',.41,0,33,(.081,1,1),.412)
dark=mat('Vinyl','2b2a2d',.53)
group('04 Identity')
def sign_shape(x,y,z,g,ext):
 line=logo if ext else warm;inset=signal if ext else bronze
 if isTech:
  box('Chip',x,y,z,.412*g,.019,.412*g,line,.009)
  box('Die',x,y-.014,z,.337*g,.014,.337*g,pine,.007)
  for i in [-1,1]:
   for j in [-1,0,1]:
    box('Chip leg',x+i*.253*g,y,z+j*.119*g,.094*g,.017,.044*g,line,.003)
    box('Chip leg',x+j*.119*g,y,z+i*.253*g,.044*g,.017,.094*g,line,.003)
  for i in range(3):
   box('Logic path',x+(i-1)*.082*g,y-.025,z,.041*g,.007,(.195-i*.044)*g,inset)
 else:
  for i in [-1,1]:
   o=[(x+g*(.125*i+.092*cos(j*2*pi/20)),y,z+g*(-.143+.092*sin(j*2*pi/20))) for j in range(21)]
   arc('Handle loop',o,.021*g,line)
   rod('Blade',(x+i*.086*g,y,z-.072*g),(x-i*.212*g,y,z+.307*g),.021*g,line)
  rod('Pivot',(x,y-.036,z+.039*g),(x,y,z+.039*g),.036*g,inset,20)
sign_shape(3.067,.043,3.49,1.077,True)
box('Desk backing',4,7.593,1.781,3.328,.177,3.559,pine if isTech else stone,.007)
sign_shape(4,7.455,2.409,1.317,False)
group('05 Text')
copy=json.loads((R/'Copy.json').read_text())[sku]
font=db.fonts.load(str(R/'Service.otf'));font.pack()
def labels(side,x,y,z,sz):
 for j,body in enumerate(copy[side]):
  name=side+(' ZH' if j==0 else ' EN')
  text=db.curves.new(sku+' '+name,'FONT')
  text.font=font;text.body=body;text.size=sz*(1.0 if j==0 else .516)
  text.align_x='CENTER';text.align_y='CENTER';text.extrude=.0015;text.resolution_u=4
  text.materials.append(logo if side=='Front' else warm)
  ob=dot(name,text);ob.rotation_euler.x=pi/2;ob.location=(x,y,z+sz*(.214 if not j else -.36))
  ob['Key']=sku+'.'+side+('.zh' if j==0 else '.en')
labels('Front',4.508,.061,3.494,.532)
labels('Desk',4,7.482,1.754,.272)
group('06 Lighting')
for x in [1.359,4,6.641]:
 if isTech:
  for i in range(3):
   y=1.526+i*2.171
   box('Tray',x,y,3.611,.57,1.887,.103,silver,.011)
   box('Diffuser',x,y,3.554,.518,1.813,.016,bulb,.006)
 else:
  box('Track',x,4.15,3.619,.043,6.436,.099,stone)
  for i in range(5):
   y=1.37+1.377*i
   tube('Can',x,y,3.48,.094,.206,bronze,.074,.003)
   tube('Lens',x,y,3.377,.076,.017,bulb)
 area('Ambient',x,3.799,3.304,1.034,5.697,275 if isTech else 191)
area('Desk pool',4,5.728,2.851,2.45,.666,65)
area('Back wash',4,6.913,3.303,6.52,.46,139,(0,.32,-1))
for x in [1.319,6.681]:area('Window',x,.866,2.948,1.79,.477,67)
group('07 Counter')
# Identical counter placement makes ordering and repair pickup interchangeable.
box('Plinth',4,5.611,.072,2.524,.681,.144,char,.01)
box('Counter',4,5.599,.516,2.601,.694,.808,pine if isTech else veneer,.014)
box('Top',4,5.61,.939,2.748,.847,.082,light if isTech else ecru,.013)
box('Shadow line',4,5.222,.873,2.566,.058,.025,warm,.002)
if isTech:
 for j in range(5):
  x=4+(j-2)*.503
  box('Metal face',x,5.229,.49,.495,.04,.723,silver,.005)
  box('Trim',x,5.206,.274,.419,.008,.018,char)
else:
 for j in range(32):box('Reeded panel',4+.078*(j-15.5),5.234,.49,.042,.057,.721,wood,.003)
box('Display stand',4.749,5.621,1.009,.246,.176,.058,char,.007)
box('Display neck',4.749,5.62,1.11,.062,.037,.173,bronze,.006)
box('Terminal',4.749,5.561,1.299,.52,.057,.339,dark,.012)
box('Terminal inset',4.749,5.532,1.299,.241,.018,.087,char,.004)
box('Keyboard',4.749,5.884,.995,.418,.163,.03,char,.004)
for j in range(5):box('Key row',4.749,5.814+j*.033,1.017,.404,.029,.013,dark,.002)
box('Card reader',4.357,5.346,1.025,.143,.177,.09,char,.012)
box('Reader glass',4.357,5.346,1.074,.124,.143,.009,black,.003)
arc('DC cable',[(4.354,5.409,1.037),(4.372,5.472,.986),(4.574,5.532,.984),(4.704,5.595,.988)],.004,dark)
for i in range(4):box('Receipt',3.377,5.571,.9806+i*.001,.12,.162,.001,milk,0,U(-.44,.15))
rod('Pen',(3.408,5.395,.987),(3.53,5.329,.987),.005,bronze)
tube('Coffee',3.672,5.795,1.04,.038,.12,light,.048,.002)
tube('Foam',3.672,5.795,1.1,.042,.001,walnut)
arc('Coffee ring',[(3.662+.047*sin(.24*i),5.631+.047*cos(.24*i),.9807) for i in range(20)],.0007,rub)
indoor_tree(3.028,5.655,.98,.129,.441)
box('Back cabinet',4,7.226,.425,3.21,.507,.85,stone,.006)
box('Back ledge',4,7.226,.876,3.269,.55,.052,maple if not isTech else light,.003)
for j in range(6):
 box('Door',4+(j-2.5)*.528,6.959,.455,.521,.034,.756,plaster if isTech else maple,.002)
 box('Pull',4+(j-2.5)*.528,6.934,.673,.163,.024,.018,bronze,.003)
