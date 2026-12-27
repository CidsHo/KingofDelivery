// One retained lift opening per level. The other five doors are shut.
mat('bronze','79634c',.28,.61)
mat('travertine','d1c5ae',.55)
mat('basalt','3c4648',.34)
for(let [n,h]of [['B1','B1'],['G','01'],['L12','12']])art('Floor'+n,240,240,'1f353b',v=>{
 v.text(h,128,47,18,white,true);v.rect(26,193,188,4,'c5a269')
})
art('LiftPanel',144,456,'132933',v=>{
 v.text('A',76,19,8,white,true)
 for(let i=0;i<5;i++)for(let j=0;j<3;j++){
 let x=24+47*j,y=118+i*70,k=15-i*3-j
 v.circ(x,y,20,k==12?'1a9d7f':'84918d')
 v.circ(x,y,17,k==12?'1a9d7f':'212d32')
 v.text(String(k),x+1,y-6,2,white,true)
 }
})
begin('BankClosed')
box('basalt',0,0,1.75,.21,2.795,3.48,.009)
elevator(.113,0,H)
begin('BankOpen')
for(let s of [-1,1]){
 box('basalt',0,s*1.07,1.75,.21,.69,3.5)
 box('bronze',.068,s*.79,1.26,.28,.149,2.52,.008)
 box('alloy',-.17,s*.728,1.23,.44,.035,2.46,.007)
 box('rim',.117,s*1.05,1.21,.036,.15,.5,.009)
 for(let z of [1.12,1.29])tube('lit',[.137,s*1.05,z],[.156,s*1.05,z],.035)
 box('alloy',-1.32,s*1.11,1.254,2.36,.077,2.508)
 box('rim',-1.32,s*1.064,1.9,2.34,.014,.019)
 tube('brass',[-2.24,s*.99,.925],[-.464,s*.99,.925],.021)
 for(let x of [-2.14,-.553])tube('rim',[x,s*.99,.925],[x,s*1.092,.925],.018)
}
box('basalt',0,0,2.98,.21,1.45,1.04)
box('bronze',.068,0,2.49,.28,1.7,.116)
box('rubber',.224,0,2.505,.02,.337,.092)
box('signal',.24,0,2.505,.016,.178,.025)
box('stone',-1.303,0,-.039,2.44,2.22,.078)
box('alloy',-.03,0,.001,.515,1.467,.018)
for(let i=-3;i<=3;i++)box('rim',i*.061,0,.011,.014,1.433,.004)
box('rim',-2.48,0,1.24,.11,2.24,2.48)
box('timber',-2.409,0,1.3,.048,1.87,2.3,.01)
tube('alloy',[-2.329,-.942,.925],[-2.329,.942,.925],.024)
box('grey',-1.28,0,2.54,2.477,2.234,.101)
for(let s of [-1,1])box('lit',-1.29,s*.71,2.47,2,.193,.024)
panel('LiftPanel',-.57,-1.059,1.35,.24,.76,PI)
function bank(level){
 // x -12.6, clear width 4.80, length 8.40. South entrance.
 let x=-12.6
 for(let side of [-1,1])for(let i=0;i<3;i++){
 let X=x+side*2.4,Y=-20.4+i*2.8
 use(side==-1&&!i?'BankOpen':'BankClosed',X,Y,0,side<0?0:PI)
 if(i!==0||side===1)box('ink',X+side*1.27,Y,1.74,2.41,2.794,3.48)
 }
 for(let side of [-1,1]){
 let X=x+side*4.968
 box('stone',X,-17.6,1.75,.126,8.4,3.5)
 box('stone',x+side*3.695,-21.793,1.75,2.65,.144,3.5)
 for(let i=0;i<3;i++)box('lit',x+side*1.91,-20.394+i*2.8,3.227,.068,2.65,.022)
 }
 box('gypsum',x,-17.598,3.317,4.762,8.42,.146)
 box('timber',x,-13.405,1.75,10.039,.161,3.5)
 panel('Floor'+level,x,-13.492,1.654,1.16,1.16)
 for(let i=-5;i<=5;i++)box('rim',x+i*.416,-17.608,3.236,.019,8.364,.017)
 for(let i of [-1,1])box('bronze',x+i*2.012,-17.607,.004,.026,8.38,.009)
 for(let i=0;i<3;i++)for(let j=0;j<5;j++)box('grout',x+(i-1)*1.58,-21.72+j*1.65,.004,1.57,.003,.008)
 if(level!='B1')tile(-15,-10.2,-21.81,-13.41,1.6)
}

modular('LobbyLane',()=>{
 box('rubber',0,0,.065,.183,1.22,.13,.03);box('rim',0,0,.524,.169,1.21,.907,.052)
 box('brass',0,0,.96,.184,1.254,.065,.031);box('black',0,0,.994,.159,1.18,.024,.011)
 panel('Reader',0,-.412,1.008,.112,.168,0,H);box('signal',0,-.624,.854,.114,.019,.019)
})
art('MallWay',896,144,blue,v=>{
 v.rect(0,0,896,5,gold)
 v.line(62,114,62,36,9,white);v.line(34,64,62,36,9,white);v.line(90,64,62,36,9,white)
 bilingual(v,'mall',142,19,4,white)
 v.rect(329,18,2,108,'789c98')
 v.text('B1',399,41,9,gold)
 v.rect(563,18,2,108,'789c98')
 v.text(copy.tower[1],612,49,6,white)
},.32)
