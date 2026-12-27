"""Fit the upper landing. The two car faces retain their different opening widths."""
col=group('P17 A | 06 • Landing')
zone='A12'
for x,w in [(-14.666,.526),(-12,1.019),(-9.326,.518)]:
 place('Screen_120',x,-20.047,.005,0,(w/1.2,1,.849))
 slab('Hall • skirting',x,-20.096,.063,w,.01,.116,'Satin',.001)
for x in [-13.46,-10.54]:
 r=.705 if x<-12 else .627
 for k in [-1,1]:
  slab('Hall • portal',x+k*(r+.057),-20.155,1.133,.110,.045,2.258,'Satin',.005)
  slab('Hall • edge',x+k*(r+.144),-20.136,1.133,.047,.015,2.258,'Graphite')
  slab('Hall • toe guard',x+k*(r+.057),-20.179,.110,.109,.005,.21,'Graphite')
 slab('Hall • portal head',x,-20.155,2.297,2*r+.222,.045,.07,'Satin')
 slab('Hall • lintel LED',x,-20.182,2.287,2*r-.06,.012,.012,'NightGold')
 for k in [-1,1]:slab('Hall • indicator frame',x,-20.168,2.415+.065*k,.402,.021,.008,'Satin')
 slab('Hall • indicator',x,-20.157,2.415,.405,.03,.127,'Graphite')
 wash(x,-21.074,2.739,(x,-20.05,1.43),48,.73)
# The original display numbers are unlinked overlays. Preserve their text and material keys.
for n in ['Data | 12','Data | 12.001']:shift(n,y=-.101,z=.031)
place('Visitor_Call',-12,-20.135,1.165)
for j in range(4):
 place('Baffle_150',-14.25+j*1.5,-20.627,2.874)
for j in range(7):
 y=-20.8-j
 slab('Hall • expansion joint',-12,y,.0034,5.995,.003,.0004,'Reed',.0001)
for x in range(-14,-9):
 slab('Hall • floor joint',x,-24,.00362,.003,7.992,.0004,'Reed',.0001)
for x in [-14.748,-9.252]:
 slab('Hall • reveal',x,-23.97,.0039,.012,7.827,.0007,'Satin',.0001)
place('Relief_1',-14.963,-24.187,1.519,pi/2)
wash(-14.17,-24.187,2.712,(-14.948,-24.187,1.51),26)
