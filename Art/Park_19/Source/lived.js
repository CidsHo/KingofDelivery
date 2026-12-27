// Design studio. Pairs of desks carry a coherent task instead of random clutter.
mat('denim','344963',.92);mat('linen','948b75',.93);mat('mint','76a897');mat('indigo','46566f');mat('trace','524438',.93,0,0,.25)
art('Pinboard',512,256,'96795c',v=>{
 for(let j=0;j<13000;j++)v.pix(rnd()*512,rnd()*256,scatter([[131,103,81],[165,136,104]]))
 for(let i=0;i<8;i++)for(let j=0;j<3;j++){
 if(rnd()<.18)continue
 let x=9+i*62+rnd()*6,y=6+j*80+rnd()*7
 v.rect(x+2,y+3,53,69,'665043');v.rect(x,y,52,69,scatter(['faf7ee','dedacd','fbf4e1','d9dcdf']))
 let a=scatter(['627c77','936657','d69a55','485671','59918c'])
 v.rect(x+5,y+8,42,32,a)
 for(let k=0;k<5;k++)v.rect(x+6,y+45+4*k,10+rnd()*26,1,'7a7165')
 for(let k=0;k<4;k++)v.rect(x+10+k*7,y+19,4,16,scatter(['cbb7a5','9ebbc6','dfccaa']))
 v.circ(x+27,y+3,2,'a84635')
 if(i%3==0)v.rect(x+32,y+48,23,20,'efc869')
 }
})
art('Proof',256,192,'f9f2e6',v=>{
 for(let j=0;j<6;j++)for(let i=0;i<6;i++)v.rect(8+i*40,8+j*28,36,24,scatter(['386972','e2ba72','784e4a','ad674c','5c8677','282f40','a5bab7']))
})
function loop(m,p,w,d,a=0,r=.003){
 for(let i=0;i<26;i++){
 let q=j=>add(p,rot([w*cos(T*j/26),d*sin(T*j/26),0],a))
 tube(m,q(i),q(i+1),r,6)
 }
}
modular('CableBox',()=>{
 box('putty',0,0,.034,.31,.118,.068,.015)
 for(let k of [-1,0,1]){box('rubber',k*.091,0,.069,.072,.086,.006);box('dark',k*.091,0,.112,.053,.061,.075,.009)}
 for(let i=0;i<2;i++)loop('slate',[.163,.149,.013+i*.006],.122,.077,.39,.004)
 tube('rubber',[.084,0,.141],[.226,.086,.037],.005)
})
for(let c of ['denim','linen','clay'])modular('Seat_'+c,()=>{
 let proto=kit.WorkSeat
 part.pr=JSON.parse(JSON.stringify(proto.pr))
 part.lo=proto.lo.slice();part.hi=proto.hi.slice()
 grid(c,26,25,(i,j)=>{
 let x=i/26-.5,u=j/25,b=.26+.74*u
 let z=.988-(u<.22?.104-u*.49:(u-.22)*(.53+.047*cos(34*x)+.105*x))-.073*x*x
 let y=.349+(u<.22?-.093+.38*u:.011+.086*u)+b*.021*sin(x*45+1.7*u)
 return[[x*.484,y,z],unit([.59*cos(x*45+1.7*u),1,.18])]
 })
 for(let s of [-1,1])tube(c,[s*.186,.319,.92],[s*.275,.388,.556+.055*s],.068,14,.037)
})
modular('Laptop',()=>{
 box('alloy',0,0,.012,.329,.224,.021,.009)
 for(let i=0;i<11;i++)for(let j=0;j<4;j++)box('dark',-.141+.028*i,-.001+j*.023,.023,.024,.019,.004)
 box('fog',0,-.061,.024,.118,.062,.004)
 box('black',0,.105,.121,.33,.016,.215,.007)
 panel('Screen2',0,.096,.125,.311,.189)
})
modular('Lamp',()=>{
 cyl('ink',0,0,0,.073,.019)
 tube('slate',[0,0,.015],[-.08,.01,.322],.012)
 tube('rim',[-.08,.01,.322],[.115,.066,.484],.011)
 tube('dark',[.115,.066,.484],[.163,.092,.393],.033,24,.087)
 tube('lit',[.163,.092,.393],[.167,.094,.389],.075)
})
modular('Proofs',()=>{
 for(let i=0;i<7;i++)box(i==3?'jade':'paper',.008*rnd(),.019*rnd(),.002+i*.003,.297,.21,.003,0,.27*rnd()-.12)
 panel('Proof',0,0,.023,.274,.19,0,H)
 for(let i=0;i<3;i++)box(scatter(['clay','azure','slate']),.164+i*.023,.032,.006,.012,.133,.012,.005,.1)
})
modular('PenTin',()=>{
 cyl('dark',0,0,0,.044,.104)
 for(let i=0;i<7;i++){
 let x=.026*cos(i),y=.026*sin(i)
 tube(scatter(['paper','ochre','azure','teal','berry']),[x,y,.03],[x*1.9,y*1.9,.15+.061*rnd()],.005,8)
 }
})
modular('Parcel',()=>{
 box('mail',0,0,.171,.288,.193,.333,.012)
 box('cork',0,0,.327,.291,.195,.045,.006)
 for(let s of [-1,1]){
  let t=[0,s*.061,.348]
  for(let i=0;i<12;i++){let q=j=>add(t,[cos(PI*j/12)*.079,.011*sin(j*.3),sin(PI*j/12)*.125]);tube('bark',q(i),q(i+1),.005,8)}
 }
 box('paper',0,-.101,.229,.08,.163*.02,.171,0,.06)
 for(let i=0;i<11;i++)box('slate',0,-.103,.173+.011*i,.027+rnd()*.043,.001,.002)
})
modular('StudioRack',()=>{
 box('slate',0,0,.313,.517,.452,.59,.027)
 for(let j=0;j<3;j++){
 box('fog',0,-.229,.123+j*.19,.493,.043,.174,.009)
 box('dark',0,-.26,.162+j*.19,.168,.042,.027,.009)
 }
})
// Shared tea counter with adjustable shelves along the public branch.
box('timber',-17.463,-33.68,.46,.92,5.32,.917,.016)
box('stone',-17.463,-33.68,.946,1.01,5.38,.075,.021)
for(let k=0;k<7;k++)box('rim',-16.995,-36.21+.799*k,.436,.008,.012,.855)
for(let z of [1.54,1.954])box('ash',-17.698,-33.68,z,.454,5.197,.037)
for(let i=0;i<15;i++)use('Mug',-17.61,-35.61+i*.145,i%2?1.561:1.974,rnd()*T)
box('rim',-17.38,-34.65,1.229,.491,.703,.48,.045)
box('dark',-17.125,-34.65,1.237,.022,.553,.266,.01)
use('Mug',-17.11,-34.68,.988)
for(let y of [-31.4,-33.6,-35.87])pendant(-16.4,y,1.4,H)
// A shared production table, team pin-up and swatches replace one of the identical workstation islands.
box('timber',-4.53,-17.59,.914,3.46,1.43,.064,.021)
for(let x of [-5.95,-3.11])box('rim',x,-17.59,.449,.103,1.244,.898,.022)
for(let j=0;j<6;j++)use('Proofs',-5.82+j*.51,-17.49+rnd()*.36,.947,rnd()*.8)
for(let j=0;j<7;j++)tube(j%3?'mail':'paper',[-5.6,-18+.053*j,.986],[-4.86,-18+.053*j,.986],.026)
pendant(-4.53,-17.59,3.56)
box('dark',-7.485,-17.19,1.6,.132,3.63,1.873)
panel('Pinboard',-7.417,-17.19,1.6,3.57,1.8,H)
for(let x of [-6.15,-4.65,-3.15,-1.65,-.15,1.35,2.85])use('StorageBay',x,-13.43)
for(let i=0;i<3;i++)use('Plant',-6.3+i*2.43,-13.49,.909,rnd()*T)
for(let [x,y]of [[-6.94,-14.54],[4.92,-33.09],[4.627,-13.93],[-8.41,-30.33],[-8.238,-28.61],[-14.05,-39.08]])use('Plant',x,y,0,rnd()*T)
// Delivery ledge faces the aisle. Coffee rings, loose proofs, waiting order.
box('teal',-8.525,-25.94,.485,.624,1.29,.967,.029)
box('oak',-8.525,-25.94,1.0,.701,1.345,.071,.023)
use('Parcel',-8.455,-25.806,1.037,H+.09)
use('Proofs',-8.51,-26.332,1.037,.142)
use('Mug',-8.462,-25.482,1.037)
taskArt()
use('Headphones',-3.13,-17.926,.948,-.71)
use('Revision',-4.18,-17.944,.948,.13)
use('Revision',-4.482,-17.898,.956,-.23)
use('ReferenceRoll',-3.489,-17.975,.948,-.292)
use('Mug',-5.865,-18.1,.948)
let count19=0
for(let y of [-30.13,-23.92,-17.71])for(let x of [-4.52,1.83]){
 if(y==-17.71&&x<0)continue
 use('Bench_3x2',x,y);pendant(x,y,4.62)
 for(let u of [-1,1]){
 let a=x+u*2.205
 tube('slate',[a,y,.601],[a+.038,y-.084,.041],.028,12)
 box('rim',a,y-.057,.018,.209,.145,.036,.012)
 use('CableBox',a-u*.43,y,.006,rnd()*.26)
 }
 for(let j=-1;j<=1;j++)for(let s of [-1,1]){
 let n=count19++,W=x+j*1.59,put=row(W,y,0,s==1?0:PI),angle=rnd()*.61-.305
 let pulled=1.135+rnd()*.361
 put(n%4==1?'Seat_'+scatter(['linen','denim','clay']):'WorkSeat',rnd()*.206-.103,pulled,0,angle)
 if(n%7==0)put('Laptop',.02,.378,.75,PI+angle*.6)
 else put('Screen_'+(n%3),rnd()*.103-.051,.185,.75,PI+angle*.31)
 if(n%5!=2)put(['Revision','Proofs','FileTray','Headphones','Revision','Proofs','ReferenceRoll'][n%7],-.54,.467,.75,angle+(n%7==0?PI:0))
 if(n%3!=1)put('Mug',.497,.486,.75,rnd()*2.4)
 if(n%4==2)put('Lamp',-.621,.145,.75,.08)
 if(n%4!=0)put('PenTin',.596,.163,.75)
 if(n%3==1)put('StudioRack',.55,.37,0,PI)
 if(n%6==1)put('Parcel',.583,.568,.75,PI+.07)
 for(let i=0;i<4;i++)if(rnd()>.45){
 box(scatter(['sand','mint','mail','clay']),W+s*(-.575+i*.091),y+s*.019,.93+rnd()*.07,.074,.006,.075,0,.019)
 }
 if(n%3!=2)loop('trace',[W+s*.451,y+s*.512,.752],.044,.039,0,.002)
 if(n%4==1)for(let k=0;k<17;k++)box('trace',W-.71+rnd()*1.42,y+s*(.766+.022*rnd()),.751,.007+rnd()*.034,.004,.001)
 for(let k=0;k<5;k++)loop('trace',[W+.223*cos(k*1.256),y+s*pulled+.19*sin(k*1.256),.002],.061,.021,rnd()*T,.0016)
 }
}
for(let x of [-4.52,1.83])for(let k=0;k<10;k++){
 let u=x-2+k*.45
 box(k%3?'jade':'slate',u,-26.93,3.134,.046,1.226,.313,.015)
}
finish()
for(let j of [-1,1])box('alloy',-17.416,-32.33+j*.299,.996,.586,.022,.027)
box('alloy',-17.416,-32.33,.99,.561,.57,.017)
box('slate',-17.416,-32.33,1.001,.458,.497,.008)
cyl('nickel',-17.749,-32.33,.98,.022,.353)
tube('nickel',[-17.749,-32.33,1.322],[-17.523,-32.33,1.322],.021)
cyl('nickel',-17.523,-32.33,1.259,.022,.073)
for(let [xx,yy]of [[-6.44,-25.22],[-3.07,-28.81],[1.1,-19.13]]){
 box('denim',xx,yy,.233,.323,.217,.456,.077,.086)
 box('mesh',xx,yy-.102,.173,.29,.072,.211,.027,.086)
 loop('rubber',[xx,yy,.465],.068,.032,0,.009)
}
