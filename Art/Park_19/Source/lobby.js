init('Atrium',0,'day')
tile(-23.39,-5.09,-36,-21.8,1.65)
bank('G')
box('alloy',-12.6,-36.037,.001,4.26,.186,.012,.004)
// A continuous stone return at the rear. The gate line is recessed into the lift passage.
for(let [x,w] of [[-19.2,8.39],[-7.64,5.1]]){
 box('stone',x,-21.87,2.72,w,.17,5.44)
 box('bronze',x,-21.97,.083,w,.03,.166)
}
box('stone',-12.6,-21.879,4.528,4.81,.17,1.856)
box('bronze',-12.6,-22.035,3.592,5.08,.4,.14,.029)
box('lit',-12.6,-22.238,3.572,4.76,.021,.031)
for(let s of [-1,1])box('bronze',-12.6+s*2.397,-21.976,1.807,.079,.224,3.614)
for(let x of [-14.847,-13.488,-11.712,-10.353])use('LobbyLane',x,-22.54)
box('stone',-23.445,-28.9,2.71,.14,14.21,5.42)
box('stone',-5.036,-28.9,2.71,.14,14.21,5.42)
panel('Tower_A',-17.927,-21.962,2.624,2.24,2.24)
panel('Directory',-8.37,-21.964,1.673,1.28,1.28)
glazing(-19.22,-36,8.29,5.38,0,1.65,'bronze')
glazing(-7.61,-36,5.02,5.38,0,1.68,'bronze')
box('bronze',-12.6,-36,3.2,5.04,.427,.126)
panel('glass',-12.6,-36,4.3,4.99,2.14)
box('slate',-12.6,-34.523,.006,5.01,2.853,.012)
for(let i=0;i<69;i++)box('mesh',-12.6,-35.91+i*.041,.014,5,.01,.004)
for(let s of [-1,1]){
 panel('glass',-12.6+s*2.252,-36,1.575,.49,3.15)
 box('rim',-12.6+s*2.006,-36,1.575,.034,.122,3.15)
 for(let z of [.94,.99])box('nickel',-12.6+s*2.252,-36,z,.49,.015,.015)
}
// L2 vertical edge beams and guard exactly trace cut planes. No balcony over the lobby centre.
function rim19(x,y,w,a){
 function block(m,v,z,W,D,h){let p=rot([0,v,0],a);box(m,x+p[0],y+p[1],z,W,D,h,0,a)}
 block('bronze',0,5.69,w,.239,.617)
 block('lit',-.123,5.464,w,.012,.024)
 block('rim',0,6.073,w,.108,.151)
 panel('glass',x,y,6.651,w,1.121,a)
 block('bronze',0,7.186,w,.06,.042)
 let n=Math.ceil(w/1.41)
 for(let i=0;i<=n;i++){let p=rot([-w/2+i*w/n,0,0],a);box('alloy',x+p[0],y+p[1],6.635,.026,.037,1.093,0,a)}
}
rim19(-14.175,-22.54,17.25,0);rim19(-14.175,-35.6,17.25,PI)
rim19(-22.8,-29.07,13.06,H);rim19(-5.55,-29.07,13.06,-H)
for(let [x,y,w,d]of [[-14.24,-22.17,18.3,.74],[-14.24,-35.8,18.3,.4],[-23.095,-29.07,.59,13.06],[-5.32,-29.07,.46,13.06]]){
 box('gypsum',x,y,5.493,w,d,.19)
}
box('gypsum',-14.175,-29.07,10.53,17.25,13.06,.18)
for(let i=0;i<33;i++){
 let x=-22.51+i*.52
 box('rim',x,-29.07,10.418,.015,13.058,.035)
 if(i%4==0)box('lit',x+.135,-29.07,10.38,.113,12.61,.055)
}
for(let [x,w]of [[-22.43,.49],[-5.86,.49]]){
 box('bronze',x,-29.07,10.33,w,13.06,.152)
 box('lit',x,-29.07,10.241,.051,12.67,.027)
}
for(let x of [-21.32,-6.49])for(let y of [-33.34,-23.93]){
 cyl('stone',x,y,0,.409,10.43,48)
 for(let z of [.097,5.435,6.009,10.32])cyl('bronze',x,y,z,.414,.045,48)
}
box('basalt',-21.47,-28.42,.52,1.09,3.43,1.04,.036)
box('bronze',-21.47,-28.42,.141,1.103,3.443,.051,.024)
box('stone',-21.47,-28.42,1.078,1.167,3.506,.084,.018)
panel('Sign_visitor',-20.921,-28.42,.79,1.259,.237,H)
for(let y of [-29.08,-27.76]){
 use('WorkSeat',-22.52,y,0,-H+.16)
 box('dark',-21.65,y,1.342,.058,.506,.29,.017)
 box('rim',-21.66,y,1.174,.105,.198,.108)
}
for(let s of [-1,1]){
 box('brass',-12.6+2.495*s,-29.596,.002,.019,12.722,.003)
 for(let x of [-14.45,-10.75])box('bronze',x,-21.942,3.96,.02,.08,.35)
}
for(let [x,y]of [[-22.134,-23.23],[-21.44,-23.17],[-20.89,-23.4]])use('Plant',x,y,0,rnd()*T)
// Upper levels share the same core footprint, independent from the escalator on the east.
for(let j=0;j<4;j++){
 let z=6+4.8*j
 box('stone',-12.6,-17.58,z-.12,10.127,8.66,.24)
 for(let s of [-1,1]){
 box('basalt',-12.6+4.972*s,-17.58,z+2.282,.173,8.61,4.57)
 box('basalt',-12.6+3.704*s,-21.842,z+2.282,2.515,.145,4.57)
 }
 box('stone',-12.6,-13.34,z+2.282,10.1,.158,4.57)
 box('stone',-12.6,-21.78,z+4.01,4.91,.177,1.089)
 for(let i=0;i<3;i++)for(let side of [-1,1])use('BankClosed',-12.6+side*2.4,-20.4+i*2.8,z,side<0?0:PI)
 box('gypsum',-12.6,-17.6,z+3.48,4.77,8.46,.123)
 for(let side of [-1,1])box('lit',-12.6+side*1.86,-17.6,z+3.396,.076,8.2,.022)
}
finish()
