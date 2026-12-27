// Y relocation is shared by every fixture, bay, lintel, outlet and paper cup.
init('Shops',-6.12,'rail')
shopArt()
art('Prices',384,56,'e7dec4',v=>{
 for(let j=0;j<4;j++){v.rect(j*96+2,5,87,46,'fcf9e8');v.rect(j*96+7,9,63,4,'24464d');v.text(['6.5','12','8.0','4.5'][j],j*96+9,23,3,'a5492c')}
})
art('Pack',144,208,'e6b249',v=>{
 v.rect(10,8,124,6,white);v.circ(72,91,51,'b64939');v.circ(72,91,37,'f4d080')
 v.text('24',75,74,5,blue,true);v.rect(14,169,111,8,white);v.rect(14,183,81,6,white)
})
art('Coffee',256,384,'e3ad71',v=>{
 v.circ(125,159,93,'a74b30');v.circ(125,162,71,'f7e9d1');v.circ(125,162,57,'6e402d')
 for(let j=0;j<6;j++)v.circ(102+8*j,163-4*j,9,'dabb90')
 v.text(copy.cafe[1],130,289,3,'38291e',true);v.rect(19,340,218,4,'aa5238')
})

for(let j=0;j<3;j++)modular('Stock_'+j,()=>{
 box('dark',0,.196,1.019,1.12,.075,2.038)
 for(let k=0;k<5;k++){
 let z=.153+k*.371
 box('alloy',0,0,z,1.125,.42,.035);box('chalk',0,-.221,z,1.126,.019,.058)
 for(let l=0;l<4;l++)box('sand',-.411+l*.271,-.234,z,.089,.007,.037)
 panel('Prices',0,-.24,z,1.078,.052)
 for(let l=0;l<11;l++){
 if(rnd()<(.09+.19*(j==1&&k==2)))continue
 let x=l*.095-.474,y=-.101+rnd()*.066,m=['water','berry','jade','chalk','ochre','teal','sand','clay','mail'][(j+3*k+Math.floor(l/4))%9]
 if((j+k)%2){
 cyl('mist',x,y,z+.018,.039,.196,10);cyl(m,x,y,z+.041,.04,.129,10)
 grid('Label'+((j+Math.floor(l/4)+k)%4),12,1,(i,b)=>{
  let a=-PI*.94+i/12*PI*.88
  return [[x+.0404*cos(a),y+.0404*sin(a),z+.047+b*.117],[cos(a),sin(a),0],[i/12,1-b]]
 })
 cyl('mist',x,y,z+.214,.039,.04,10,.018);cyl('teal',x,y,z+.254,.019,.02,10)
 }else{
 let h=.152+rnd()*.127
 box(m,x,y,z+.018+h/2,.081,.132,h,.004)
 box('paper',x,y-.068,z+h*.68,.064,.005,.042)
 panel((l+j)%3?'Label'+((k+j+Math.floor(l/4))%4):'Pack',x,y-.073,z+.018+h*.5,.076,h*.92)
 }
 }
 }
 box('chalk',0,0,2.029,1.123,.435,.128);box('lit',0,-.223,2.024,1.09,.02,.087)
 for(let x of [-.551,.551])box('rim',x,0,1.025,.035,.479,2.05)
})
modular('Bakery',()=>{
 box('timber',0,0,.41,2.38,.763,.82,.025)
 box('stone',0,0,.847,2.421,.817,.055,.023)
 pastryCase()
 panel('glass',0,.36,1.173,2.36,.61,PI)
 box('rim',0,0,1.49,2.4,.755,.049,.011)
 box('lit',0,.307,1.46,2.34,.046,.012)
 for(let x of [-1.157,0,1.157])box('alloy',x,.35,1.176,.031,.033,.614)
})
for(let [x,w,key] of [[-25.784,6.932,'conv'],[-11.598,7.192,'cafe']]){
 tile(x-w/2,x+w/2,-4.55,-.3,.74,'putty')
 box('gypsum',x,-2.444,3.312,w,4.293,.224)
 wall(x,-4.55,w,3.34,key=='conv'?'ceramic':'timber',PI)
 for(let s of [-1,1]){
 wall(x+s*w/2,-2.42,4.26,3.31,key=='conv'?'chalk':'timber',-s*H)
 glazing(x+s*(w/4+.64),-.31,w/2-1.28,2.73,PI,1.345,'rim',false)
 }
 for(let y of [-1.1,-2.78,-3.74])box('lit',x,y,3.191,w-.19,.108,.018)
 box(key=='conv'?'teal':'bark',x,-.368,3.474,w,.31,1.455)
 panel('Sign_'+key,x,-.207,3.098,2.79,.523,PI)
 if(key=='conv')for(let i=-2;i<=2;i++)use('Stock_'+(i+3)%3,x+1.148*i,-4.184,0,PI)
 if(key=='cafe'){
 use('Bakery',x+.485,-1.76)
 box('ink',x,-4.395,2.182,2.74,.139,1.416,.018)
 panel('Menu',x,-4.316,2.182,2.66,1.33,PI)
 box('ash',x,-4.053,.51,6.52,.71,1.02,.027)
 box('rim',x,-4.053,1.042,6.58,.781,.063)
 for(let j=0;j<10;j++){
 cyl('rim',x-2.818+j*.159,-3.891,1.074,.069,.23)
 cyl('bark',x-2.818+j*.159,-3.891,1.308,.073,.024)
 }
 for(let j of [-2,-1,0,1,2]){
 cyl('rim',x+j*.926,-1.81,2.722,.008,.505)
 cyl('clay',x+j*.926,-1.81,2.514,.17,.209,28,.064)
 cyl('lit',x+j*.926,-1.81,2.503,.155,.012)
 }
 box('ash',x-1.48,-1.753,.501,1.419,.737,1.002,.024)
 box('alloy',x-1.415,-1.833,1.298,.749,.477,.534,.044)
 box('black',x-1.415,-1.581,1.34,.626,.038,.343,.017)
 for(let i=0;i<4;i++)use('Mug',x-1.676+i*.167,-1.8,1.566)
 }else{
 for(let i of [-1,1])use('Stock_'+(i+1),x+i*2.67,-2.226,0,-H*i)
 box('teal',x+1.617,-1.53,.482,1.23,.69,.964,.031)
 box('mist',x+1.617,-1.53,.998,1.3,.754,.079,.023)
 box('dark',x+1.766,-1.527,1.215,.402,.132,.347,.029)
 panel('Screen0',x+1.768,-1.456,1.223,.367,.23,PI)
 }
}
modular('CounterBin',()=>{
 box('ash',0,0,.453,1.072,.609,.895,.026)
 for(let k=0;k<5;k++)box('bark',0,.311,.115+k*.163,1.032,.008,.009)
 box('rim',0,0,.912,1.095,.634,.055,.01)
 for(let i=0;i<4;i++)for(let j=0;j<5;j++){
 if(rnd()>.85)continue
 let x=-.374+i*.247,y=.235-j*.111,h=.142+.045*rnd()
 box(scatter(['clay','mail','ink','pine']),x,y,.942+h/2,.199,.096,h,.011)
 if(j==0)panel('Pack',x,y+.049,.942+h/2,.128,h*.94,PI)
 }
 panel('Prices',0,.325,.845,1,.12,PI)
})
use('CounterBin',-27.599,-1.282)
for(let x of [-27.95,-26.8,-25.65,-24.5,-23.35]){
 panel('glass',x,-3.901,1.016,1.102,1.931,PI)
 box('nickel',x+.373,-3.877,1.018,.024,.059,.454,.011)
}
for(let i=0;i<8;i++){
 let x=-24.421+.131*(i%4),y=-1.337-.175*Math.floor(i/4)
 if(i<4)cyl('sand',x,y,1.042,.053,.147,18,.048)
}
for(let y of [-.99,-2.35])panel('Poster',-22.396,y,1.91,.64,.917,-H)
for(let i=0;i<3;i++){
 let x=-11.815+.194*i
 for(let j=0;j<8-i;j++)cyl('paper',x,-1.466,1.519+j*.017,.036,.109,16,.052)
 cyl('rim',x,-1.466,1.745-i*.017,.054,.01)
}
for(let x of [-14.063,-9.148]){
 box('dark',x,-4.479,2.274,1.098,.105,1.616)
 panel('Coffee',x,-4.421,2.274,1.014,1.526,PI)
}
for(let i=0;i<7;i++)use('Parcel',-10.797+i*.327,-3.91,1.074,PI+(rnd()-.5)*.29)
for(let s of [-1,1]){
 let x=-11.112+s*1.44
 box('rim',x,-1.657,1.196,.31,.526,.392,.016)
 cyl('dark',x,-1.672,1.396,.146,.085)
 cyl('alloy',x,-1.672,1.482,.117,.224,24,.152)
 cyl('rubber',x,-1.672,1.706,.155,.031)
}
for(let x of [-25.784,-11.598]){
 for(let i=-2;i<=2;i++)box('lit',x+i*.88,-.467,2.76,.719,.102,.032)
}
finish()
for(let n of scene.nodes)n[2]+=1.30
init('Station',-6.12,'rail')
bank('B1')
// B1 slab spans to the station throat. Keep the existing structural slab outside this strip.
box('slate',-18.72,-1.155,-.112,5.141,1.71,.213)
box('stone',-18.72,-1.152,.002,4.857,1.707,.007)
for(let x of [-21.15,-16.29]){
 wall(x,-1.058,4.33,3.64,'ceramic',x<-19?H:-H,1.07)
 box('rim',x,-1.11,.107,.183,4.414,.198)
 box('jade',x,-1.11,2.411,.171,4.414,.229)
 box('lit',x,-1.1,3.431,.21,4.394,.047)
}
for(let [x,w]of [[-21.736,1.164],[-15.739,1.102]]){
 wall(x,1.015,w,4.188,'teal',PI)
 box('alloy',x,.851,1.664,w,.099,3.333)
 wall(x,-3.25,w,3.66,'stone')
}
box('gypsum',-18.72,-1.06,3.665,4.88,4.35,.181)
for(let i=0;i<20;i++)box('timber',-21.013+i*.241,-1.07,3.505,.082,4.36,.127)
for(let y of [-2.83,-1.27,.44])box('lit',-18.72,y,3.416,4.68,.099,.027)
for(let [x,w]of [[-23.39,4.48],[-11.983,8.621]]){
 box('stone',x,-3.412,2.045,w,.087,4.09)
 box('rim',x,-3.475,.145,w,.091,.29)
 box('jade',x,-3.474,2.43,w,.08,.235)
 box('lit',x,-3.473,2.557,w,.083,.018)
}
box('stone',-25.638,-2.761,1.968,.15,1.405,3.947)
for(let x of [-23.855,-14.268,-10.31])panel('Poster',x,-3.525,1.475,1.065,1.522)
for(let i=0;i<38;i++)box('alloy',-29.11+i*.493,3.694,3.97,.061,5.42,.116)
for(let y of [1.331,3.815,6.021]){
 box('ink',-19.773,y,3.847,18.927,.386,.201)
 for(let k of [-1,1])box('lit',-19.773,y+.131*k,3.732,18.921,.068,.028)
}
for(let x of [-27.934,-12.646]){
 cyl('ceramic',x,3.817,0,.333,4.01,36)
 for(let z of [.11,.17,1.728,2.399,3.68])cyl('alloy',x,3.817,z,.344,.027,36)
 cyl('teal',x,3.817,1.763,.338,.634,36)
 panel('Station',x,3.464,2.058,.621,.155)
}
for(let [y,z]of [[5.22,3.027],[.904,2.859]]){
 box('ink',-18.72,y,z,4.773,.185,.801,.038)
 panel(y>3?'Guide_out':'MallWay',-18.72,y+.097,z,4.647,.747,PI)
 panel('Guide_platform',-18.72,y-.097,z,4.647,.747)
 for(let x of [-20.37,-17.07])cyl('rim',x,y,z+.39,.014,.554)
}
for(let i=0;i<4;i++)box('ochre',-18.842+i*.082,2.632,.011,.032,13.833,.01,.003)
for(let y of [2.14,4.14,6.58,-3.178])for(let j=0;j<8;j++)for(let l=0;l<6;l++)cyl('sand',-18.969+j*.071,y+.067*l,.012,.021,.01,8)
for(let j=0;j<3;j++)box('ochre',-22.244,2.248+j*.083,.014,6.754,.027,.014)
for(let i=0;i<3;i++){
 let x=-16.005+3.008*i
 box('bronze',x,-21.944,2.776,1.887,.117,.385)
}
panel('Sign_security',-16.03,-22.012,2.773,1.798,.339)
panel('Tower_A',-8.931,-21.894,1.692,1.462,1.462)
for(let x of [-14.94,-10.26])use('LobbyLane',x,-22.56)

// AFC. Removable side plate, dual sensors, metal capping, hinge, reader, flow lights.
for(let d of [0,1])modular('Fare_'+(d?'Out':'In'),()=>{
 box('rubber',0,0,.064,.277,1.566,.128,.057)
 box('alloy',0,0,.533,.273,1.605,.867,.099)
 box('slate',0,0,.931,.282,1.627,.091,.044)
 box('nickel',0,0,.978,.287,1.639,.074,.036)
 box('black',0,0,1.015,.246,1.496,.037,.017)
 for(let s of [-1,1]){
 box('rim',s*.138,.02,.472,.009,1.16,.632,.003)
 box('alloy',s*.145,.02,.472,.008,1.14,.611,.003)
 box('black',s*.147,0,.748,.013,1.329,.116,.006)
 for(let j=-3;j<=3;j++){
 tube('rim',[s*.148,j*.189,.748],[s*.157,j*.189,.748],.026,14)
 tube('ink',[s*.157,j*.189,.748],[s*.159,j*.189,.748],.018,14)
 }
 for(let z of [.19,.684])for(let y of [-.523,.562])tube('rim',[s*.147,y,z],[s*.153,y,z],.009,10)
 for(let z of [.325,.352,.379,.406,.433,.46])box('rim',s*.15,.386,z,.006,.148,.008)
 cyl('rim',s*.154,.011,.246,.036,.518)
 for(let z of [.26,.613])cyl('nickel',s*.154,.011,z,.039,.095)
 box('dark',0,s*.802,.73,.195,.038,.278,.018)
 let enter=(s<0)!=!!d
 panel(enter?'Arrow':'Cross',0,s*.822,.746,.164,.164,s<0?0:PI)
 box(enter?'signal':'stop',0,s*.817,.929,.196,.02,.023,.009)
 box('black',0,s*.555,1.055,.209,.324,.057,.022)
 panel('Reader',0,s*.555,1.086,.182,.273,s<0?0:PI,H)
 for(let t of [-1,1])box(enter?'signal':'stop',t*.109,s*.542,1.04,.012,.314,.012,.005)
 }
 box('alloy',0,0,1.044,.222,.391,.029,.014)
 for(let j=-3;j<=3;j++)box('rim',j*.016,0,1.06,.004,.084,.002)
})
let xs=[-22.02,-21.16,-20.30,-19.43,-18.01,-17.07,-16.13,-15.19]
for(let i=0;i<xs.length;i++){
 let x=xs[i];use(i>=3?'Fare_Out':'Fare_In',x,5.34)
 if(i==xs.length-1)break
 let w=xs[i+1]-x-.334
 for(let s of [-1,1]){
 let isOpen=[1,3,5].includes(i),u=x+.167+(s>0?w:0)
 let t=isOpen?H:0,wx=w*.47
 panel('tint',u-s*(isOpen?.023:wx/2),5.35+(isOpen?wx/2:0),.532,wx,.557,t)
 box('nickel',u-s*(isOpen?.023:wx/2),5.35+(isOpen?wx/2:0),.815,wx,.013,.014,0,t)
 }
}
for(let [x,w] of [[-25.808,7.304],[-12.542,4.984]]){
 panel('glass',x,5.34,.6,w,1.19);box('alloy',x,5.34,1.2,w,.079,.059)
 for(let j=0;j<=5;j++)box('rim',x-w/2+w*j/5,5.34,.603,.071,.074,1.206)
}
finish()
init('Platform',-12.24,'rail')
// The built station uses 5 m door spacing. Preserve the original door frames, rails and consist.
for(let k of [-1,1])for(let j=0;j<24;j++){
 let x=-73.5+j*5,y=7.5+4.636*k,a=k<0?PI:0
 box('rim',x,y-k*.177,3.54,4.809,.079,1.324)
 box('paper',x,y-k*.223,3.54,4.724,.018,1.231)
 if(j%2)panel(k<0?'Line06_W':'Line06_E',x,y-k*.237,3.52,4.534,.756,a)
 else panel('Station',x,y-k*.238,3.54,4.3,1.075,a)
 box('lit',x,y-k*.237,4.173,4.674,.052,.037)
 for(let s of [-1,1]){
 panel(s*k>0?'Caution':'CautionL',x+s*.443,y-k*.081,1.544,.621,.104,a)
 box('alloy',x+s*1.082,y-k*.059,1.273,.034,.042,1.856)
 }
}
for(let i=0;i<15;i++){
 let x=-39+i*1.45
 box('rim',x,5.025,3.786,.025,2.786,.052)
}
for(let x of [-34.65,-28.1,-22.57]){
 box('ink',x,5.21,3.031,.174,2.613,.458,.025)
 panel('Guide_out',x+.089,5.21,3.031,2.55,.409,H)
 for(let d of [-1,1])cyl('rim',x,5.21+d*.933,3.26,.014,.984)
}
finish()
modular('StairRibbon',()=>{
 for(let [a,b,za,zb] of [[0,3.6,0,2.04],[3.6,5.1,2.04,2.04],[5.1,8.7,2.04,4.08],[8.7,10.2,4.08,4.08],[10.2,13.8,4.08,6.12]]){
  for(let [m,z,r]of [['teal',1.164,.067],['jade',1.295,.024],['rim',.928,.041],['lit',.844,.012]]){
   tube(m,[a,.081,z+za],[b,.081,z+zb],r,12)
  }
 }
 for(let i=0;i<15;i++){
  let x=.18+.857*i,z=Math.max(x*.44+.267,.28)
  if(z<5.81)box('fog',x,.062,(z+6.1)/2,.009,.01,6.11-z)
 }
 for(let [x,z]of [[1.8,3.15],[4.344,4.246],[6.43,5.083]]){
  box('bronze',x,.091,z,.953,.098,1.322,.034)
  panel(x<4?'Poster':'Coffee',x,.143,z,.891,1.27,PI)
 }
})
use('StairRibbon',-36.3,6.467,0)
use('StairRibbon',.3,10.834,0,PI)
for(let i=0;i<3;i++){
 let x=-33.96+i*4.433
 box('ink',x,6.369,1.985,2.73,.098,.772,.031)
 panel('Station',x,6.316,1.985,2.66,.665)
}
