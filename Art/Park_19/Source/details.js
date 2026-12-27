// Close-range layers. Local random streams preserve the original room placement.
function localArt(n,fn){let back=seed;seed=n;fn();seed=back}
function shopArt(){
for(let [i,c,b]of [[0,'174441','e8c687'],[1,'bd583c','f8e6b6'],[2,'243d58','d4d8ca'],[3,'fbf0d3','344735']]){
 art('Label'+i,192,256,c,v=>{
  for(let k=0;k<10;k++)v.line(0,137+k*15,192,73+k*15,3,b)
  v.circ(96,110,65,c);v.circ(96,108,54,b);v.circ(96,108,49,c)
  v.text(['06','24','A','12'][i],99,87,6,b,true)
  v.rect(14,15,108,7,b);v.rect(14,26,85,3,b)
  v.rect(12,201,168,44,c)
  for(let k=0;k<4;k++)v.rect(16,209+7*k,82+8*(k%3),3,b)
  for(let k=0;k<16;k++)v.rect(121+3*k,208,1+(k*k%2),26,b)
 },.012)
}
mat('butter','da924c',.64);mat('toast','a55724',.54);mat('crust','c36b2b',.49)
mat('cocoa','552c1d',.24);mat('glaze','f1bb71',.46)
}
function pastryCase(){
 localArt(619,()=>{
 for(let [ri,z] of [[0,.887],[1,1.17]]){
 box('slate',0,0,z,2.36,.703,.033)
 for(let j=0;j<4;j++){
 let dx=(j-1.5)*.56
 box('rim',dx,0,z+.021,.548,.614,.016,.005)
 box('mail',dx,0,z+.031,.532,.594,.004)
 for(let side of [-1,1])box('nickel',dx+side*.269,0,z+.038,.009,.606,.025,.003)
 panel('Prices',dx,.318,z+.046,.423,.037,PI)
 for(let k=0;k<3;k++)for(let t=-1;t<=1;t++){
 if(rnd()<(j==1&&ri?.56:.18))continue
 let x=dx+t*.171+.021*(rnd()-.5),y=(k-1)*.191+.025*(rnd()-.5),h=z+.034,a=(rnd()-.5)*.68
 if((j+ri)%3==0){
 // laminated pastry with tapered body and curved horns
 for(let i=-4;i<=4;i++){
 let f=i/4,r=.041-.024*f*f
 let p=rot([f*.061,f*f*.045-.019,0],a)
 ell(i%3?'crust':'butter',x+p[0],y+p[1],h+r*.73,.019-.009*f*f,r*1.13,r*.84,14,a+f*.81)
 }
 }else if((j+ri)%3==1){
 cyl('bark',x,y,h,.039,.047,16,.049)
 ell('cocoa',x,y,h+.046,.053,.051,.029)
 for(let i=0;i<6;i++)ell(i%2?'glaze':'toast',x+.028*cos(i+a),y+.028*sin(i+a),h+.071,.008,.005,.005,8,a+i)
 }else{
 ell('butter',x,y,h+.024,.062,.071,.037,20,a)
 ell('crust',x,y,h+.043,.054,.06,.023,20,a)
 for(let i=0;i<9;i++){
 let u=.034*cos(i*2.18)*rnd(),v=.04*sin(i*2.18)*rnd()
 ell('sand',x+u,y+v,h+.066-4*(u*u+v*v),.002,.004,.001,8,i)
 }
 }
 }
 }
 }
 })
}
function taskArt(){
 art('Drawing',512,336,'edeae1',v=>{
 for(let i=0;i<16;i++)v.rect(20+i*30,14,1,302,'ddd9d0')
 for(let j=0;j<10;j++)v.rect(17,17+30*j,469,1,'ddd9d0')
 for(let j=0;j<3;j++)for(let i=0;i<3;i++){
 let x=23+i*123,y=24+j*91
 v.rect(x,y,104,73,'495457');v.rect(x+3,y+3,98,67,'edeae1')
 for(let k=0;k<=i+1;k++)v.rect(x+14+18*k,y+19,13,38,['be9c72','687f80','cc7453'][j])
 v.rect(x+42,y+67,22,8,'edeae1')
 }
 v.rect(402,20,79,13,'374748')
 for(let j=0;j<17;j++)v.rect(403,46+j*9,59+(j%4)*5,3,'847f76')
 for(let j=0;j<4;j++)v.rect(400,212+j*22,83,19,['607d7e','c58667','d9bc8b','44535a'][j])
 for(let i=0;i<40;i++){let q=j=>[195+64*cos(j*.16),150+45*sin(j*.16)];v.line(...q(i),...q(i+1),2,'b64027')}
 v.line(224,108,267,74,3,'b64027');v.line(266,74,343,75,2,'b64027')
 },.004)
 modular('Revision',()=>{
  for(let i=0;i<4;i++)box(i?'paper':'indigo',0,0,.002+i*.0014,.31,.223,.002,0,.08-.02*i)
  panel('Drawing',0,0,.008,.302,.208,.021,H)
  tube('berry',[-.136,-.086,.013],[-.031,.006,.013],.0048,12)
  tube('nickel',[-.031,.006,.013],[-.019,.016,.013],.0048,12,.001)
  box('sand',.125,.079,.011,.069,.061,.005,0,-.12)
  box('black',-.158,.007,.015,.013,.033,.022,.004)
 })
 modular('Headphones',()=>{
  for(let i=0;i<28;i++){
   let p=i=>[.091*cos(i*.149-.52),.103*sin(i*.149-.52),.021]
   tube('ink',p(i),p(i+1),.009,10)
  }
  for(let s of [-1,1]){
   cyl('rubber',s*.066,-.068,.001,.042,.037,22)
   cyl('slate',s*.066,-.068,.038,.038,.013,22,.031)
   cyl('black',s*.066,-.068,.051,.027,.004,22)
  }
 })
 modular('ReferenceRoll',()=>{
  for(let i=0;i<3;i++){
   let x=-.12+.03*i,z=i==1?.079:.032,y=i*.036
   tube('paper',[x,y-.173,z],[x,y+.197,z],.031,24)
   tube('bark',[x,y+.197,z],[x,y+.198,z],.021,24)
   tube('clay',[x,y-.013,z],[x,y+.002,z],.0318,24)
  }
 })
}
