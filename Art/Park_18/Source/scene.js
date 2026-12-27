// KingofDelivery · P18, metric Z up authoring, glTF Y up on export. No dependencies.
const PI=Math.PI,H=PI/2,T=2*PI,cos=Math.cos,sin=Math.sin,clamp=(v,l=0,h=1)=>Math.max(l,Math.min(h,v))
let seed=35271
function rnd(){seed=Math.imul(1664525,seed)+1013904223|0;return (seed>>>0)/4294967296}
const add=(p,q)=>p.map((v,i)=>v+q[i]),sub=(p,q)=>p.map((v,i)=>v-q[i]),mul=(a,v)=>a.map(x=>x*v),dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0),cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a],unit=p=>mul(p,1/(Math.hypot(...p)||1)),rot=([x,y,z],a)=>[x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z]
const rgb=c=>[0,2,4].map(i=>parseInt(c.slice(i,i+2),16)),linear=s=>rgb(s).map(v=>(v/255)**2.2)
function cat(...xs){let n=0,r=new Uint8Array(xs.reduce((a,b)=>a+b.length,0));for(let x of xs){r.set(x,n);n+=x.length}return r}
function utf(s){let p=[];for(let x of s){let a=x.codePointAt(0);if(a<128)p.push(a);else if(a<2048)p.push(192|a>>6,128|a&63);else if(a<65536)p.push(224|a>>12,128|a>>6&63,128|a&63);else p.push(240|a>>18,128|a>>12&63,128|a>>6&63,128|a&63)}return new Uint8Array(p)}
function b64(u){let d='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',z=[],s='';for(let i=0;i<u.length;i+=3){let x=(u[i]<<16)|(u[i+1]<<8)|(u[i+2]|0);s+=d[x>>18]+d[x>>12&63]+(i+1<u.length?d[x>>6&63]:'=')+(i+2<u.length?d[x&63]:'=');if(s.length>32768){z.push(s);s=''}}return z.join('')+s}
const crc=new Uint32Array(256);for(let i=0;i<256;i++){let v=i;for(let k=0;k<8;k++)v=v&1?(v>>>1)^0xedb88320:v>>>1;crc[i]=v}
function checksum(buf){let v=-1;for(let a of buf)v=crc[(v^a)&255]^(v>>>8);return (v^-1)>>>0}
function word(a){return new Uint8Array([a>>>24,a>>>16&255,a>>>8&255,a&255])}
function png({w,h,p}){
 function chunk(n,x){let u=cat(utf(n),x);return cat(word(x.length),u,word(checksum(u)))}
 let raw=new Uint8Array((w*3+1)*h)
 for(let i=0;i<h;i++)raw.set(p.subarray(i*w*3,(i+1)*w*3),i*(3*w+1)+1)
 let r=[new Uint8Array([120,1])],a=1,b=0
 for(let i=0;i<raw.length;i+=65535){let q=raw.subarray(i,i+65535),n=q.length;r.push(new Uint8Array([+(n+i===raw.length),n&255,n>>8,255-(n&255),255-(n>>8)]),q);for(let x of q){a=(a+x)%65521;b=(b+a)%65521}}
 return cat(new Uint8Array([137,80,78,71,13,10,26,10]),chunk('IHDR',cat(word(w),word(h),new Uint8Array([8,2,0,0,0]))),chunk('IDAT',cat(...r,word(b*65536+a))),chunk('IEND',new Uint8Array()))
}
let mats={},images={}
function mat(n,c,r=.51,m=0,e=0,a=1,img=null){mats[n]={c,r,m,e,a,img};return n}
let palette={chalk:'efefea',gypsum:'e1e1db',ceramic:'d4dbd7',putty:'b4afa4',stone:'cfcac0',fog:'a9b1b2',grout:'837d74',slate:'4e5a58',dark:'223338',rubber:'1d2225',black:'101a20',ink:'162c36',alloy:'a7adae',brass:'b29362',rim:'66625b',nickel:'c4c7c4',timber:'ac8156',ash:'c49e75',oak:'dab38b',bark:'704c36',teal:'12675e',emerald:'148275',azure:'296b91',clay:'b7684a',berry:'af4943',sand:'e5be7d',leaf:'4b7553',lime:'92a956',pine:'254d39',jade:'548279',mesh:'485054',mist:'d9e2e2',mail:'dfc4a2',cork:'b59267',book:'864935',paper:'fdf8ec',carpet:'818585',ochre:'c88737',grey:'777d81',petrol:'264956',water:'8cc3d4'}
for(let [k,c]of Object.entries(palette))mat(k,c)
for(let k of ['alloy','nickel','rim','brass'])mat(k,palette[k],k=='brass'?.31:.27,.77)
mat('glass','90bfc5',.13,.12,0,.155);mat('tint','3c7e87',.15,.06,0,.43);mat('lit','fff8e5',.32,0,2.9);mat('led','b7fff0',.22,0,1.3);mat('signal','34dda4',.3,0,.65);mat('stop','fc6655',.24,0,.65);mat('lcd','75b8cc',.4,0,.32);mat('sky','dce9ef',.72,0,.43)
let kit={},scenes={},scene,part
function begin(n){if(kit[n])throw Error('duplicate '+n);part=kit[n]={name:n,pr:{},lo:[1e4,1e4,1e4],hi:[-1e4,-1e4,-1e4]}}
function mesh(m){if(!mats[m])throw Error('material '+m);return part.pr[m]??={v:[],f:[]}}
function vertex(g,p,n,uv){for(let i=0;i<3;i++){part.lo[i]=Math.min(part.lo[i],p[i]);part.hi[i]=Math.max(part.hi[i],p[i])}let id=g.v.length/8;g.v.push(...p,...n,...uv);return id}
function grid(m,nu,nv,fn){
 let g=mesh(m),base=g.v.length/8
 for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){
  let [p,n,uv]=fn(i,j);vertex(g,p,n,uv||[i/nu,1-j/nv])
  if(i*j){let a=base+(j-1)*(nu+1)+i-1,b=a+1,c=b+nu+1,d=c-1;g.f.push(a,b,c,a,c,d)}
 }
}
function box(m,x,y,z,w,d,h,r=0,a=0){
 let size=[w/2,d/2,h/2],org=[x,y,z];r=Math.min(r,Math.min(...size)*.98)
 if(Math.min(...size)<=0)throw Error([m,w,d,h])
 for(let i=0;i<3;i++)for(let sign of [-1,1]){
  let j=(i+1)%3,k=(i+2)%3
  function stops(q){return r?[ -q,-q+r,q-r,q]:[-q,q]}
  let A=stops(size[j]),B=stops(size[k])
  grid(m,A.length-1,B.length-1,(u,v)=>{
   let p=[0,0,0],n=[0,0,0];p[i]=sign*size[i];p[j]=sign*A[u];p[k]=B[v];n[i]=sign
   if(r){let b=p.map((t,i)=>clamp(t,-size[i]+r,size[i]-r));n=unit(sub(p,b));p=add(b,mul(n,r))}
   let s=m=='stone'?1.4:m=='carpet'?1.2:m=='timber'?1.1:.8
   return [add(rot(p,a),org),rot(n,a),[(A[u]+x+y*.184)/s,(B[v]+z+y*.37)/s]]
  })
 }
}
function tube(m,p,q,r,N=16,r2=r){
 let u=unit(sub(q,p));if(!Math.hypot(...u))return
 let v=unit(cross(Math.abs(u[2])<.98?[0,0,1]:[0,1,0],u)),w=cross(u,v)
 function arc(i){return add(mul(v,cos(T*i/N)),mul(w,sin(T*i/N)))}
 grid(m,N,1,(i,j)=>{let dir=arc(i);return[add(j?q:p,mul(dir,j?r2:r)),unit(add(dir,mul(u,(r-r2)/Math.hypot(...sub(q,p)))))]})
 let g=mesh(m)
 for(let j of [0,1]){let c=j?q:p,n=mul(u,j?1:-1),id=vertex(g,c,n,[.5,.5])
  for(let i=0;i<=N;i++){let a=(j?1:-1)*i;vertex(g,add(c,mul(arc(a),j?r2:r)),n,[.5+.5*cos(T*a/N),.5+.5*sin(T*a/N)]);if(i)g.f.push(id,id+i,id+i+1)}
 }
}
function cyl(m,x,y,z,r,h,N=24,r2=r){tube(m,[x,y,z],[x,y,z+h],r,N,r2)}
function panel(m,x,y,z,w,h,angle=0,tilt=0){
 let u=[cos(angle),sin(angle),0],v=rot([0,sin(tilt),cos(tilt)],angle)
 grid(m,1,1,(a,b)=>[add([x,y,z],add(mul(u,(a-.5)*w),mul(v,(b-.5)*h))),cross(u,v),[a,1-b]])
}
function init(n,z,env){scene=scenes[n]={name:n,z,env,nodes:[],cams:[],routes:[]};begin(n+'_shell')}
function use(id,x=0,y=0,z=0,a=0,kind='solid'){if(!kit[id])throw Error(id);scene.nodes.push([id,x,y,z,a,kind])}
function finish(){use(scene.name+'_shell')}
function cam(n,x,y,tx,ty,tz,f=25,z=1.53){scene.cams.push([n,[x,y,z],[tx,ty,tz],f])}
function path(n,ps,width){scene.routes.push([n,ps,width])}
function modular(name,fn){let save=part;begin(name);fn();part=save}
function scatter(choices){return choices[Math.floor(rnd()*choices.length)]}

// Raster graphics. Edit the text table or replace the PNGs without changing any mesh.
const glyphs={
 A:'0e11111f111111',B:'1e11111e11111e',C:'0f10101010100f',D:'1e11111111111e',E:'1f10101e10101f',F:'1f10101e101010',G:'0f10101711110f',H:'1111111f111111',I:'0e04040404040e',J:'0702020212120c',K:'11121418141211',L:'1010101010101f',M:'111b1515111111',N:'11191513111111',O:'0e11111111110e',P:'1e11111e101010',Q:'0e11111115120d',R:'1e11111e141211',S:'0f10100e01011e',T:'1f040404040404',U:'1111111111110e',V:'11111111110a04',W:'1111111515150a',X:'11110a040a1111',Y:'11110a04040404',Z:'1f01020408101f',
 0:'0e11131519110e',1:'040c140404040e',2:'0e11010204081f',3:'1e01010e01011e',4:'02060a121f0202',5:'1f10101e01011e',6:'0e10101e11110e',7:'1f010204080808',8:'0e11110e11110e',9:'0e11110f01010e','-':'0000001f000000','/':'01010204081010','+':'0004041f040400','.':'00000000000c0c',':':'00040000000400',' ':'00000000000000'}
const han={'云':'22d2 07f7 775a2dcd a9ee','庭':'7082 22e2 222a1e 3454366659384d 367b9dee e494 b4bb 87e7 9bdb','园':'11e1ee 111e 1ded 44b4 37c7 67694b 979bcbca','站':'2143 0464 162b 56584b 0d6b 9097 94e4 87e7ee 878e 8ded','口':'22d2de 222e 2ddd','出':'222777 727e 7270 d2d777 191dde d9de','进':'0113 15353b1d 3b6efd 555f 717b5c a1ae 53e3 57f7','东':'13e3 6183 83299a 848e6d 4b1e bbee','桥':'0262 313f 352709 3568 74e2 95788469 a5fa 65f5 991d d8de','南':'7175 03f3 15d5debe 151e 4658 a688 49a9 4bab 797e','湾':'0123 0527 0e3a 8192 43e3 858647 a4a8 b5e7 59d9db5b4dfdce','岸':'107474 7170 d2d474 25e5 252a0e 58d8 4bfb 999e','水':'717e5e 0565340c 7488ee d492','台':'706327d6 b3e7 39c9ce 393e 3dcd','商':'7082 03f3 4566 b596 16d6debe 161e 6739 97ba 5a9a9c5c5a','场':'0535 212b 0c4a 52d267e7ddbe 977b4c c98e','层':'11e1e515 111a0f 47c7 39e9 89 694dcd acde','楼':'0363 313e 342806 3558 7384 a1a8 d1b4 65e5 958968 c5e8 79e9 99ab6cdd d9bb7d5e','门':'111e 3143 61d1deae'}
function canvas(w,h,bg){
 let p=new Uint8Array(w*h*3)
 function pix(x,y,c){x=Math.round(x);y=Math.round(y);if(x<0||x>=w||y<0||y>=h)return;let i=(y*w+x)*3;p[i]=c[0];p[i+1]=c[1];p[i+2]=c[2]}
 function rect(x,y,w,h,c){let q=typeof c==='string'?rgb(c):c;for(let j=0;j<h;j++)for(let i=0;i<w;i++)pix(x+i,y+j,q)}
 function circ(x,y,r,c){let q=rgb(c);for(let j=-Math.floor(r);j<=r;j++)for(let i=-Math.floor(r);i<=r;i++)if(i*i+j*j<=r*r)pix(x+i,y+j,q)}
 function line(x,y,u,v,t,c){let n=Math.ceil(Math.hypot(u-x,v-y));for(let i=0;i<=n;i++)circ(x+(u-x)*i/(n||1),y+(v-y)*i/(n||1),t/2,c)}
 function text(s,x,y,k,c,center=false){
  if(center)x-=s.length*k*3
  for(let ch of s){let f=glyphs[ch];if(!f)throw Error(ch);for(let j=0;j<7;j++){let r=parseInt(f.slice(2*j,2*j+2),16);for(let i=0;i<5;i++)if(r&(16>>i))rect(x+i*k,y+j*k,k,k,c)}x+=6*k}
 }
 function cn(s,x,y,k,c){
  for(let ch of s){for(let l of han[ch].split(' ')){let pts=[...l].map(v=>parseInt(v,16));for(let i=2;i<pts.length;i+=2)line(x+k*pts[i-2],y+k*pts[i-1],x+k*pts[i],y+k*pts[i+1],k*1.15,c)}x+=18*k}
 }
 rect(0,0,w,h,bg);return{p,w,h,pix,rect,circ,line,text,cn}
}
const white='fcfcf4',blue='073b46',mint='0f8374',gold='f4c249',red='cc4a37'
function art(n,w,h,bg,draw,e=.11){
 let v=canvas(w,h,bg);draw(v);images[n]=v;mat(n,'ffffff',.42,.03,e,1,n)
}
const typeRows=[
 ['route','云庭园','YUNTING PARK'],['east','东桥','EAST BRIDGE'],['terminal1','南湾','SOUTH BAY'],['terminal2','水岸','WATERFRONT'],['out','出口','WAY OUT'],['platform','站台','PLATFORM'],['mall','商场','MALL'],['station','云庭园站','YUNTING PARK STATION'],['visitor','','VISITORS'],['security','','ACCESS'],['conv','','DAY / 24'],['cafe','','BEAN + BUN'],['open','','1206'],['meet','','1207'],['tower','A 座','TOWER A'],['coffee','咖啡','COFFEE'],['tea','茶','TEA'],['bakery','烘焙','BAKERY'],['line','线路','LINE'],['confirm','通过','06 / OK']]
const copy=Object.fromEntries(typeRows.map(([k,z,e])=>[k,[z,e]]))
function bilingual(v,key,x,y,k,c){let [zh,en]=copy[key];v.cn(zh,x,y,k,c);v.text(en,x,y+19*k,Math.max(1,Math.round(k*.56)),c)}
for(let dir of [1,-1])art('Line06_'+(dir>0?'E':'W'),1152,192,'f6f6ef',v=>{
 v.rect(0,0,1152,7,mint);v.rect(0,7,112,185,blue);v.circ(56,77,37,mint);v.text('6',57,49,8,white,true);v.text(copy.line[1],57,137,3,white,true)
 let xs=[166,280,392,471,616,761,840,952,1064]
 v.rect(166,100,900,9,mint);v.rect(166,100,450,9,'a9b5b4')
 for(let i=0;i<9;i++){
  let x=xs[i],col=i===4?red:i<4?'84918f':mint
  v.circ(x,104,i==4?22:14,col);v.circ(x,104,i==4?11:7,white);v.text('0'+(dir>0?i+1:9-i),x+1,141,2,col,true)
 }
 let cn=copy.route[0];v.cn(cn,536,13,3,blue);v.text(copy.route[1],618,61,2,blue,true)
 bilingual(v,dir>0?'terminal1':'terminal2',131,28,2,blue)
 bilingual(v,dir>0?'terminal2':'terminal1',1003,28,2,blue)
 bilingual(v,'east',dir>0?712:354,24,2,blue)
 for(let xx of [879,897,915]){v.line(xx,96,xx+8,104,4,white);v.line(xx,112,xx+8,104,4,white)}
},.18)
art('Station',768,192,blue,v=>{v.rect(0,181,768,11,mint);v.circ(99,91,64,mint);v.text('6',105,43,14,white,true);bilingual(v,'station',218,22,6,white)})
for(let item of ['out','platform'])art('Guide_'+item,896,144,blue,v=>{
 v.rect(0,0,896,6,mint);v.line(66,107,66,37,11,white);v.line(33,70,66,37,11,white);v.line(99,70,66,37,11,white);bilingual(v,item,157,17,4,white)
 v.rect(372,22,2,100,'70908c')
 if(item=='out'){v.text('A B C',431,45,7,gold);v.rect(682,22,2,100,'70908c');bilingual(v,'mall',729,17,4,white)}
 else{v.circ(472,73,48,mint);v.text('6',479,38,10,white,true);bilingual(v,'terminal1',569,26,3,white);bilingual(v,'terminal2',744,26,3,white)}
},.37)
for(let i of [0,1,2])art('Screen'+i,192,120,'efede7',v=>{
 v.rect(0,0,192,10,blue);v.rect(0,10,33,110,i?'416575':'c0ceb9')
 for(let j=0;j<6;j++)v.rect(6,21+j*13,15+6*(j%2),3,white)
 if(!i){for(let j=0;j<12;j++)v.rect(43+35*(j%4),22+Math.floor(j/4)*28,29,22,scatter(['d49762','bab7a9','557679','a65f40','c29a75','9db3bd']))}
 else if(i==1){for(let j=0;j<31;j++)v.rect(41+j*4,80-20*sin(j*.52)-j,3,22+20*sin(j*.52)+j,mint)}
 else for(let j=0;j<12;j++)v.rect(45,19+8*j,35+rnd()*94,3,j%4?'94a7a7':'ad6948')
},.25)
art('Reader',96,144,'091d2b',v=>{v.rect(0,0,96,4,'03caa0');v.circ(48,51,27,'4bd9b0');v.circ(48,51,21,'123839');v.line(36,52,44,60,4,white);v.line(44,60,60,43,4,white);v.text(copy.confirm[1],50,93,2,white,true);v.rect(12,122,72,2,mint)},.32)
for(let [i,t]of [['conv',blue],['cafe','923f29'],['visitor',blue],['security',blue],['open',blue],['meet',blue]])art('Sign_'+i,512,96,t,v=>{v.rect(12,12,4,72,i=='cafe'?'edb973':'37b399');v.text(copy[i][1],268,20,8,white,true)},.24)
art('Arrow',96,96,'182c2a',v=>{v.line(48,77,48,20,10,'52f5af');v.line(24,43,48,20,10,'52f5af');v.line(72,43,48,20,10,'52f5af')},.56)
art('Cross',96,96,'291c21',v=>{v.line(24,24,72,72,11,'fa4c36');v.line(24,72,72,24,11,'fa4c36')},.6)
for(let k of ['stone','timber','carpet','alloy','gypsum']){
 let v=canvas(192,192,white),c=rgb(palette[k])
 for(let y=0;y<192;y++)for(let x=0;x<192;x++){
  let a=x*T/192,b=y*T/192,l=(rnd()-.5)*(k=='carpet'?34:9)
  if(k=='stone')l+=3*cos(b+sin(a))+Math.max(0,cos(3*a+2*b+sin(3*b)*.8+sin(8*a)*.1))**30*12+sin(a*11-b*6)*1.7
  if(k=='timber')l+=11*cos(a*24+sin(2*b+a*5))+7*sin(a*85+sin(b)*3)
  if(k=='carpet')l+=6*cos(x*PI)+5*cos(y*H)
  if(k=='alloy')l+=6*sin(b*61)+4*sin(b*23)
  v.pix(x,y,c.map(q=>clamp(q+l,0,255)))
 }
 images[k]=v;mats[k].img=k;mats[k].c='ffffff'
}

art('Tower_A',240,240,'4a4944',v=>{
 v.line(49,166,102,39,11,'edddc1');v.line(102,39,156,166,11,'edddc1')
 v.rect(68,121,70,9,'edddc1')
 v.text('01',172,141,4,'edddc1')
 v.text(copy.tower[1],120,193,3,'edddc1',true)
},.05)
art('Levels',240,240,'263941',v=>{
 v.text('12',87,24,11,white,true);v.rect(22,124,193,2,'608689')
 v.text('1206',26,144,4,white);v.text('1207',26,187,4,white)
 for(let y of [157,200]){v.line(165,y,215,y,4,white);v.line(198,y-12,215,y,4,white);v.line(198,y+12,215,y,4,white)}
})
art('Menu',384,192,'253839',v=>{
 for(let i=0;i<3;i++){
 let x=16+122*i
 v.text(copy[['coffee','tea','bakery'][i]][1],x,14,2,'eed1a6')
 for(let j=0;j<7;j++){v.rect(x,48+18*j,29+(i*34+j*61)%37,3,'e4ddd2');v.rect(x+81,48+18*j,17,4,'bba686')}
 }
},.32)

art('Directory',240,240,'263941',v=>{
 v.text('A',26,28,9,'eed1a6')
 for(let j=0;j<4;j++){
 v.rect(24,111+29*j,190,1,'50757b')
 v.text(['12','08','05','B1'][j],26,117+29*j,2,white)
 v.text(['1206  1207','08 / 16','A  B  C','06'][j],87,117+29*j,2,'a9c9c6')
 }
})
art('Caution',384,64,'193847',v=>{
 v.rect(0,0,384,5,gold)
 for(let i=0;i<5;i++){let x=i*74+23;v.line(x,23,x+12,35,5,gold);v.line(x,47,x+12,35,5,gold)}
})
art('Poster',224,320,'e6d8b3',v=>{
 v.circ(142,96,52,'cc6b4b')
 for(let i=0;i<7;i++)v.circ(16+i*43,252+61*sin(i+2),92,i%2?'628673':'719e92')
 for(let i=0;i<7;i++)v.circ(21+i*43,334+61*sin(i+4),91,i%2?'154950':'21565a')
 v.text('06',18,18,4,blue)
 v.text(copy.route[1],114,278,2,white,true)
})
art('CautionL',384,64,'193847',v=>{v.rect(0,0,384,5,gold);for(let i=0;i<5;i++){let x=360-i*74;v.line(x,23,x-12,35,5,gold);v.line(x,47,x-12,35,5,gold)}})
// Shared components. Each 'use' becomes a glTF node with a shared mesh index.
function row(x,y,z,a,fn){return (id,u=0,v=0,h=0,r=0,k)=>{let q=rot([u,v,h],a);use(id,x+q[0],y+q[1],z+h,r+a,k)}}
function tile(x1,x2,y1,y2,d,m='stone',z=0){
 box(m,(x1+x2)/2,(y1+y2)/2,z-.065,x2-x1,y2-y1,.13)
 for(let i=x1+d;i<x2-.01;i+=d)box(m=='carpet'?'grey':'grout',i,(y1+y2)/2,z+.0004,.003,y2-y1,.0008)
 for(let i=y1+d;i<y2-.01;i+=d)box(m=='carpet'?'grey':'grout',(x1+x2)/2,i,z+.0004,x2-x1,.003,.0008)
}
function wall(x,y,w,h,m='stone',a=0,s=1.25){
 let n=Math.ceil(w/s),nx=w/n,nz=Math.ceil(h/2.8)
 function b(mat,u,v,z,W,D,L){let p=rot([u,v,z],a);box(mat,x+p[0],y+p[1],z,W,D,L,0,a)}
 b('slate',0,.062,h/2,w,.123,h)
 for(let i=0;i<n;i++)for(let j=0;j<nz;j++)b(m,(i+.5)*nx-w/2,-.019,(j+.5)*h/nz,nx-.011,.04,h/nz-.012)
 b('rim',0,-.05,.057,w,.028,.114)
}
function glazing(x,y,w,h,a=0,s=1.6,m='dark',frames=true){
 let n=Math.ceil(w/s)
 function b(mat,u,v,z,W,D,L){let p=rot([u,v,z],a);box(mat,x+p[0],y+p[1],z,W,D,L,0,a)}
 panel('glass',x,y,h/2,w,h,a)
 for(let i=0;i<=n;i++)b(m,i*w/n-w/2,0,h/2,frames?.065:.016,frames?.146:.024,h)
 for(let z of [.045,h-.045])b(m,0,0,z,w,.112,.09)
 if(h>4)for(let z of [3.1,6.1])b(m,0,0,z,w,.12,.061)
 if(!frames)for(let z of [.94,1.02,1.09])b('mist',0,0,z,w,.008,.013)
}
function ell(m,x,y,z,w,d,h,n=16,a=0){
 grid(m,n,10,(i,j)=>{let p=[cos(T*i/n)*cos(PI*j/10-H),sin(T*i/n)*cos(PI*j/10-H),sin(PI*j/10-H)]
 return [add([x,y,z],rot([p[0]*w,p[1]*d,p[2]*h],a)),rot(unit([p[0]/w,p[1]/d,p[2]/h]),a)]})
}
begin('Scale_175')
for(let s of [-1,1]){
 let yy=s*.102
 ell('rubber',s*.101,yy+.04,.058,.06,.142,.057)
 tube('ink',[s*.101,yy,.071],[s*.094,yy*.55,.51],.069,16,.083)
 tube('ink',[s*.094,yy*.55,.51],[s*.084,0,.9],.084,16,.105)
 tube('petrol',[s*.186,0,1.397],[s*.239,-yy*.55,1.11],.072,16,.063)
 tube('petrol',[s*.239,-yy*.55,1.11],[s*.246,-yy,.886],.063,16,.05)
 ell('cork',s*.248,-yy,.839,.045,.046,.095)
}
cyl('petrol',0,0,.831,.192,.57,22,.212);ell('petrol',0,0,1.392,.223,.159,.106)
cyl('cork',0,0,1.46,.063,.12);ell('cork',0,0,1.61,.097,.108,.132);ell('dark',0,-.02,1.668,.105,.109,.082)
box('dark',0,-.22,1.215,.338,.138,.427,.064);box('slate',0,-.295,1.16,.295,.041,.211,.018)
for(let s of [-1,1])tube('dark',[s*.12,-.23,1.389],[s*.124,.08,1.469],.021)
begin('WorkSeat')
cyl('dark',0,0,.083,.036,.29);cyl('alloy',0,0,.291,.028,.14)
for(let i=0;i<5;i++){
 let a=T*i/5,p=[.278*cos(a),.278*sin(a),.079]
 tube('dark',[0,0,.154],p,.031,10,.019)
 tube('rubber',add(p,[-.022,0,-.041]),add(p,[.022,0,-.041]),.036)
}
box('rubber',0,0,.417,.47,.45,.051,.025)
box('mesh',0,0,.459,.502,.475,.078,.038)
for(let s of [-1,1]){
 tube('dark',[s*.175,.1,.397],[s*.247,.048,.66],.017)
 box('dark',s*.253,.019,.668,.058,.234,.035,.014)
 tube('dark',[s*.162,.173,.396],[s*.226,.249,.621],.018)
 tube('dark',[s*.226,.249,.621],[s*.205,.33,.982],.017)
}
grid('mesh',12,8,(i,j)=>{let a=(i-6)/6,b=j/8;return [[.22*a,.252+.078*b-.046*a*a-.018*sin(b*PI),.586+.39*b-.024*a*a],unit([-.38*a,-1,.194])]})
for(let j=0;j<10;j++)tube('dark',[-.21,.21+j*.009,.607+j*.036],[.21,.21+j*.009,.607+j*.036],.003,6)
for(let s of [-1,1])tube('dark',[0,.286,.573],[s*.211,.293,.963],.014)
begin('Plant')
cyl('putty',0,0,0,.171,.32,24,.206);cyl('bark',0,0,.321,.186,.006)
for(let i=0;i<25;i++){
 let a=2.399*i,r=.17+rnd()*.32,h=.25+rnd()*.65-.28*r,p=[cos(a)*r*.53,sin(a)*r*.53,.326+h]
 tube('pine',[.043*cos(a),.043*sin(a),.32],p,.005,6)
 grid(scatter(['leaf','pine','jade','leaf']),4,8,(u,j)=>{let b=j/8,c=(u-2)/2,w=(.035+r*.09)*sin(PI*b)
 return [add(p,rot([b*r*.74,w*c,.132*sin(PI*b)-.1*b+.034*c*c*sin(PI*b)],a)),rot(unit([.13-.42*cos(PI*b),-.41*c,1]),a)]})
}
function elevator(x,y,a=0){
 function b(m,u,v,z,w,d,h,r=0){let q=rot([u,v,z],a);box(m,x+q[0],y+q[1],z,w,d,h,r,a)}
 b('dark',0,-.05,1.33,1.842,.12,2.66)
 for(let j of [-1,1]){
  b('alloy',j*.345,-.131,1.2,.683,.049,2.39,.005)
  b('rim',j*.769,-.177,1.22,.158,.167,2.44,.01)
  b('brass',j*.85,-.263,1.22,.01,.01,2.44)
 }
 b('rim',0,-.177,2.464,1.854,.17,.128,.009);b('rubber',0,-.27,2.46,.35,.025,.086)
 for(let i of [-1,1])b('led',i*.032,-.292,2.46,.012,.01,.053)
 b('alloy',1.055,-.097,1.154,.153,.045,.392,.013)
 for(let j of [1.09,1.217]){b('rubber',1.055,-.124,j,.071,.012,.071,.006);b('led',1.055,-.132,j,.04,.005,.005)}
 b('alloy',0,-.188,.01,1.421,.212,.019)
}
function windows(x1,x2,y,n,h=16){
 for(let i=0;i<n;i++){
 let x=x1+(x2-x1)*(i+.5)/n,d=3+rnd()*2,w=(x2-x1)/n-.53,k=h*(.48+.6*rnd())
 box('fog',x,y,k/2-7,w,d,k+6)
 for(let z=-4;z<k-4;z+=2.8){
 box('mist',x,y,z,w+.18,d+.1,.12)
 for(let j=0;j<4;j++)box(scatter(['sky','putty','ceramic','fog']),x+(j-1.5)*w/4,y+(y<-27?1:-1)*(d/2+.023),z+1.2,w*.211,.091,1.97)
 }
 }
}

init('A01',0,'day')
tile(-23,-1,-36,-20,1.6)
box('gypsum',-12,-28,8.71,22,16,.22)
wall(-12,-20,22,8.6,'stone',0,1.55)
wall(-22.95,-28,16,8.6,'stone',H)
glazing(-1,-28,16,8.6,H,1.6)
for(let i=0;i<=12;i++){
 let x=-22.8+i*1.8
 box('grout',x,-28,8.589,.027,16,.025)
 if(i%2==1)for(let j=0;j<3;j++)box('lit',x,-34+j*5.56,8.57,.062,3.4,.028)
}
for(let y of [-35.6,-20.53]){box('dark',-12,y,8.551,22,.135,.092);box('lit',-12,y,8.497,21.8,.047,.019)}
for(let x of [-20.4,-3.6])for(let y of [-33.89,-23.16]){
 cyl('stone',x,y,0,.512,8.6,48);cyl('rim',x,y,0,.52,.146,48)
 for(let z of [.15,2.88,5.76,8.47])cyl('brass',x,y,z,.514,.016,48)
}
for(let x of [-18.5,-5.5])glazing(x,-36,9,8.6,0,1.5)
panel('glass',-12,-36,5.85,4,5.5)
box('rim',-12,-36,3.1,4.22,.42,.121)
box('rubber',-12,-34.51,.007,4.08,2.78,.013)
for(let i=0;i<68;i++)box('mesh',-12,-35.835+i*.039,.016,4.02,.009,.005)
for(let j of [-1,1]){box('rim',-12+j*1.96,-36,1.51,.087,.12,3.02);panel('glass',-12+j*1.713,-36,1.512,.492,3.02)}
box('slate',-12,-40,-.078,23,8,.15)
for(let k=0;k<5;k++)box('rim',-12,-39.47+k*.87,4.1,14,.051,.06)
windows(-39,16,-53,7,26)
for(let i=0;i<7;i++){let x=14+i*.7;box('mist',x,-48+6*i,2,6,5.72,12+i*1.7)}
// recessed central elevator wall, oak reveals and horizontal spandrel
wall(-12,-20.16,12.84,4.68,'rim')
for(let x of [-16.62,-13.46,-10.45,-7.38])elevator(x,-20.225)
box('rim',-12,-21.08,4.65,13.28,2.05,.23,.03)
box('lit',-12,-21.937,4.516,13.02,.061,.022)
for(let x of [-20.472,-3.52]){
 for(let i=-16;i<=16;i++)box('timber',x+i*.115,-20.154,4.285,.085,.179,8.57,.009)
 box('lit',x,-20.269,.092,3.8,.047,.029)
}
for(let x of [-18.52,-5.48])box('brass',x,-20.2,2.25,.074,.56,4.5)
modular('LobbyLane',()=>{
 box('rubber',0,0,.065,.183,1.22,.13,.03);box('rim',0,0,.524,.169,1.21,.907,.052)
 box('brass',0,0,.96,.184,1.254,.065,.031);box('black',0,0,.994,.159,1.18,.024,.011)
 panel('Reader',0,-.412,1.008,.112,.168,0,H);box('signal',0,-.624,.854,.114,.019,.019)
})
for(let x of [-16.57,-15.51,-14.25,-12.67,-11.41,-10.35,-9.29,-8.23])use('LobbyLane',x,-25.12)
for(let [x,w]of [[-17.53,1.72],[-6.8,2.66]]){panel('glass',x,-25.12,.57,w,1.14);box('brass',x,-25.12,1.14,w,.034,.034)}
for(let [x,w]of [[-20.75,4.6],[-3.25,4.6]]){wall(x,-25.08,w,3.41,'stone');box('brass',x,-25.165,3.409,w,.14,.047)}
// visitor check-in, to left of traffic
box('slate',-20.18,-29.42,.531,1.17,3.71,1.062,.036)
box('brass',-20.18,-29.42,.099,1.201,3.74,.067,.02)
box('stone',-20.18,-29.42,1.103,1.266,3.78,.102,.021)
panel('Sign_visitor',-19.583,-29.5,.756,1.23,.231,H)
for(let y of [-30.28,-28.43]){
 box('rubber',-20.4,y,1.309,.046,.48,.277,.015)
 box('rim',-20.38,y,1.177,.179,.257,.06,.01)
 use('WorkSeat',-21.468,y,0,-H+.082)
}
// Stone reveals, shallow coffer over the bank and visitor dashboard.
for(let x of [-18.44,-5.56]){
 box('rim',x,-21.197,2.215,.16,1.98,4.43,.011)
 box('lit',x,-22.198,2.224,.018,.01,4.204)
}
for(let i=0;i<85;i++)box('timber',-18.245+i*.149,-21.089,4.473,.071,1.65,.096)
for(let x of [-16.62,-13.46,-10.45,-7.38])box('lit',x,-21.332,4.402,.951,.06,.02)
box('rim',-12,-20.122,6.499,2.316,.123,2.316,.03)
panel('Tower_A',-12,-20.188,6.499,2.254,2.254)
for(let x of [-17.829,-6.171]){
 box('rim',x,-26.47,.552,.079,.079,1.104,.008)
 box('brass',x,-26.47,.027,.353,.311,.054,.014)
 box('rim',x,-26.47,1.174,.615,.071,.206,.011)
 panel('Sign_security',x,-26.508,1.174,.567,.106)
}
for(let x of [-19.82,-4.18]){
 box('rim',x,-25.177,1.754,1.343,.115,1.884,.018)
 panel('Directory',x,-25.24,1.938,1.284,1.284)
 panel('Sign_visitor',x,-25.24,1.101,1.272,.238)
}
for(let x of [-17.061,-6.823]){
 box('grout',x,-30.584,.002,.062,10.744,.003)
 box('brass',x+.053,-30.584,.002,.014,10.744,.003)
}
use('Scale_175',-15.13,-28.27,0,-.14,'scale')
use('Scale_175',-9.49,-22.62,0,PI,'scale')
cam('入口看梯厅',-12.36,-35.48,-12.7,-22,3.86,19)
cam('侧向看挑空',-3.2,-32.79,-16.7,-25.94,3.49,20)
cam('闸内回望',-13.46,-21.38,-10,-35,3.42,21)
path('入口至西梯',[[-12,-36],[-12,-31],[-13.46,-28],[-13.46,-21.47]],1.39)
finish()

init('A12',46.8,'day')
// East lease plus lift landing. Other leases are intentionally not drawn.
tile(-9,6,-41,-13,1.2,'carpet')
tile(-15,-9,-41,-20,1.2)
wall(-15,-30.5,21,3.36,'gypsum',H)
wall(-12,-20,6,3.36,'timber')
elevator(-13.46,-20);elevator(-10.56,-20)
wall(-1.5,-13,15,3.36,'gypsum')
glazing(6,-27,28,3.36,H,1.55,'rim')
glazing(-4.5,-41,21,3.36,0,1.55,'rim')
windows(-32,29,-62,9,38)
for(let i=0;i<7;i++){
 let x=19+rnd()*12,y=-51+i*7,k=rnd()*19
 box('ceramic',x,y,k/2-12,5,6.5,k+24)
 for(let j=-5;j<k;j+=3.45){box('fog',x-2.5,y,j, .17,6.41,2.81);for(let l=-2;l<3;l++)box('mist',x-2.6,y+l*1.28,j,.09,.075,2.81)}
}
box('gypsum',-1.5,-27,3.43,15,28,.14)
box('gypsum',-12,-30.5,3.43,6,21,.14)
for(let x=-14;x<=5;x+=1.2)box('putty',x,x<-9?-30.5:-27,3.354,.011,x<-9?21:28,.012)
for(let y=-40;y<=-13;y+=1.2)box('putty',y<-20?-4.5:-1.5,y,3.352,y<-20?21:15,.011,.015)
for(let y=-39.5;y<-13;y+=1.55){
 let stop=.12+.6*rnd()
 box('rim',5.8,y,3.24,.158,1.51,.136,.016)
 box('paper',5.8,y,3.23-stop/2,.016,1.49,stop)
 box('fog',5.8,y,3.23-stop,.037,1.5,.022)
}
for(let y of [-37.04,-29.19,-20.08,-13.62])box('stone',5.475,y,1.68,.678,.678,3.36,.042)
for(let y of [-38,-34,-30,-26,-22])box('lit',-12,y,3.338,.117,2.46,.024)
function pendant(x,y,w,a=0){
 box('rim',x,y,2.772,w,.104,.077,.012,a)
 box('lit',x,y,2.73,w-.042,.085,.01,0,a)
 for(let s of [-1,1])cyl('rubber',x+s*(w/2-.31)*cos(a),y+s*(w/2-.31)*sin(a),2.81,.005,.55,8)
}
glazing(-9,-33.15,15.7,3.36,H,1.34,'rim',false)
glazing(-9,-21.55,3.1,3.36,H,1.56,'rim',false)
wall(-9,-16.5,7,3.36,'timber',H)
wall(-9,-24.94,.7,3.36,'timber',-H)
panel('Sign_open',-9.057,-24.94,1.592,.63,.118,-H)
glazing(-3.96,-33.7,10.08,3.36,0,1.26,'rim',false)
glazing(2.96,-33.7,.96,3.36,0,1.32,'rim',false)
glazing(3.44,-37.35,7.3,3.36,H,1.23,'rim',false)
panel('Sign_meet',.42,-33.675,1.52,.86,.162,PI)
modular('Bench_3x2',()=>{
 for(let i=-1;i<=1;i++)for(let s of [-1,1]){
  box('oak',1.59*i,s*.405,.726,1.581,.785,.047,.008)
  box('putty',1.59*i,s*.18,.668,1.549,.047,.075)
  cyl('slate',1.59*i+.55,s*.164,.7495,.034,.003)
 }
 for(let j of [-2.25,-.793,.793,2.25]){
  box('chalk',j,0,.693,.065,1.525,.051)
  for(let s of [-1,1]){
   box('chalk',j,s*.704,.347,.061,.063,.686,.009)
   cyl('rubber',j,s*.704,0,.036,.024)
  }
 }
 box('rim',0,0,.591,4.59,.27,.105,.017)
 for(let x of [-1.59,0,1.59])box('jade',x,0,.878,1.564,.029,.365,.014)
})
for(let i=0;i<3;i++)modular('Screen_'+i,()=>{
 box('slate',0,-.024,.022,.24,.17,.017,.008);box('rim',0,.026,.193,.044,.035,.337,.011)
 box('dark',0,0,.325,.592,.047,.378,.012)
 panel('Screen'+i,0,-.024,.33,.563,.352)
 box('signal',.266,-.024,.148,.005,.001,.002)
 box('slate',-.003,-.348,.016,.386,.138,.023,.009)
 for(let j=0;j<5;j++)for(let k=-8;k<=8;k++)box('mesh',k*.022,-.396+j*.024,.031,.019,.02,.007)
 ell('rubber',.304,-.334,.026,.036,.059,.025)
 tube('rubber',[0,.04,.237],[.074,.094,.013],.004,6)
})
modular('Mug',()=>{
 cyl('ceramic',0,0,0,.038,.102,24,.043);cyl('bark',0,0,.102,.036,.001)
 for(let i=0;i<8;i++)tube('ceramic',[.04+.029*sin(PI*i/8),0,.054+.031*cos(PI*i/8)],[.04+.029*sin(PI*(i+1)/8),0,.054+.031*cos(PI*(i+1)/8)],.0055,8)
})
modular('FileTray',()=>{
 box('slate',0,0,.019,.236,.326,.038,.009)
 for(let i=0;i<6;i++)box(i==5?'mail':'paper',(rnd()-.5)*.018,(rnd()-.5)*.018,.042+i*.005,.21,.297,.005,0,(rnd()-.5)*.11)
 tube('azure',[-.085,-.095,.077],[.021,-.041,.077],.005)
})
for(let y of [-30.13,-23.92,-17.71])for(let x of [-4.52,1.83]){
 use('Bench_3x2',x,y);pendant(x,y,4.62)
 for(let j=-1;j<=1;j++)for(let s of [-1,1]){
 let put=row(x+j*1.59,y,0,s==1?0:PI)
 put('WorkSeat',rnd()*.24-.12,1.18+rnd()*.29,0,(rnd()-.5)*.79)
 if(rnd()>.08)put('Screen_'+Math.floor(rnd()*3),rnd()*.21-.1,.192,.75,PI+(rnd()-.5)*.09)
 if(rnd()>.45)put('FileTray',-.546,.464,.75,rnd()*.42-.18)
 if(rnd()>.51)put('Mug',.472,.389,.75,rnd()*3)
 if(rnd()>.51)box(scatter(['teal','slate','clay','azure']),x+j*1.59+s*.583,y+s*.3,.287,.367,.48,.563,.018)
 }
}
modular('StorageBay',()=>{
 box('timber',0,0,.467,1.489,.42,.874,.01)
 for(let j=0;j<3;j++){box('ash',-.49+j*.49,-.216,.267,.48,.025,.394,.007);box('rim',-.49+j*.49,-.236,.369,.163,.019,.015)}
 box('bark',0,-.203,.678,1.428,.021,.377)
 let x=-.67
 for(let i=0;i<19;i++){
 let w=.018+.064*rnd(),h=.172+.159*rnd()
 box(scatter(['paper','jade','mail','berry','slate','mist','clay']),x+w/2,-.287+rnd()*.03,.49+h/2,w,.175,h,.004)
 x+=w+.005;if(i==8)x+=.19
 }
})
for(let x of [-7.65,-6.15,-4.65,-3.15,-1.65,-.15,1.35,2.85])use('StorageBay',x,-13.43)
for(let [x,y]of [[-8.31,-22],[-8.4,-30.17],[4.99,-32.91],[4.7,-13.78],[-7.92,-14.53]])use('Plant',x,y,0,rnd()*T)
for(let y of [-36.42,-38.27])pendant(-2.32,y,5.5)
box('timber',-2.32,-37.35,.725,6.09,1.67,.063,.028)
for(let x of [-4.36,-.28]){
 box('rim',x,-37.35,.36,.194,1.14,.72,.046)
 box('dark',x,-37.35,.759,.385,.151,.012,.005)
}
for(let j=-2;j<=2;j++)for(let s of [-1,1]){
 use('WorkSeat',-2.32+j*1.18,-37.35+1.33*s,0,(s>0?0:PI)+rnd()*.23-.11)
 if(rnd()>.65)use('Mug',-2.32+j*1.18,-37.35+.58*s,.757,rnd()*T)
}
for(let s of [-1,1])use('WorkSeat',-2.32+s*3.56,-37.35,0,-s*H)
for(let j=0;j<45;j++)box('timber',-8.86,-40.55+j*.144,1.68,.116,.114,3.36,.011)
box('black',-8.751,-37.35,1.579,.12,3.218,1.891,.04)
panel('Screen1',-8.686,-37.35,1.579,3.094,1.779,H)
panel('Levels',-14.932,-24.52,1.58,1.043,1.043,H)
for(let x of [-6.55,1.25])for(let j=0;j<15;j++)box('slate',x,-26.85+j*.025,3.338,2.51,.014,.017)
for(let j=0;j<4;j++)use('Plant',-7.82+3.06*j,-13.48,.909,rnd()*T)
for(let x of [-4.52,1.83])for(let y of [-30.13,-23.92,-17.71]){
 for(let u of [-1,1]){
 let i=x+u*2.259
 tube('slate',[i,y,.601],[i+.038,y-.084,.041],.028,12)
 box('rim',i,y-.057,.018,.209,.145,.036,.012)
 }
}
use('Scale_175',-2.5,-27.37,0,.24,'scale')
use('Scale_175',4.584,-19.44,0,PI,'scale')
cam('1206 从门口看',-8.15,-24.45,1.16,-20.51,1.414,21)
cam('开放办公长向',-.94,-32.985,-1.11,-17.88,1.32,23)
cam('靠窗看会议室',4.51,-26.21,-1.77,-33.85,1.4,23)
cam('1207 十二人会议',2.76,-34.421,-3.55,-37.56,1.414,20)
cam('从西梯到门牌',-13.23,-20.94,-9,-24.27,1.45,24)
path('西梯至1206',[[-13.46,-21.17],[-13.46,-23.796],[-7.95,-23.796]],1.36)
path('开放区至1207',[[-7.95,-23.796],[-7.95,-26.91],[-1.35,-26.91],[-1.35,-32.91],[1.8,-32.91],[1.8,-35.22]],1.33)
finish()
init('Concourse',-6.12,'rail')
tile(-30,-8,-.3,6.4,1.1)
tile(-22.5,-13.5,6.4,11.1,1.1)
tile(-21.15,-16.29,-5,-.3,1.1)
box('gypsum',-19,3.07,4.27,22,6.74,.14)
box('gypsum',-19,8.74,4.27,22,4.74,.14)
box('gypsum',-18.72,-2.64,4.27,4.86,4.75,.14)
for(let x of [-21.15,-16.29])wall(x,-2.67,4.72,4.2,'ceramic',x<-19?H:-H)
for(let x of [-30,-8])wall(x,3.05,6.72,4.2,'ceramic',x<-19?H:-H)
for(let y of [.26,3.86,6.31,9.51]){
 let w=22,x=-19
 box('slate',x,y,4.086,w,.461,.228)
 for(let s of [-1,1])box('lit',x,y+.167*s,3.96,w,.078,.026)
 for(let j=-2;j<=2;j++)box('rubber',x,y+.043*j,3.958,w,.015,.021)
}
for(let x=-29.85;x<-8;x+=.292){
 box('alloy',x,3.052,4.131,.083,6.673,.138)
 box('alloy',x,8.76,4.13,.083,4.683,.14)
}
for(let x of [-26.18,-11.37]){
 cyl('ceramic',x,3.79,0,.438,4.2,40)
 for(let z of [.13,1.7,2.33,3.88])cyl('alloy',x,3.79,z,.443,.028,40)
 cyl('teal',x,3.79,1.734,.444,.582,40)
 cyl('rim',x,3.79,0,.449,.133,40)
 panel('Station',x,3.327,2.02,.725,.182)
}
wall(-19,11.1,22,4.2,'ceramic')
for(let [x,w]of [[-26.25,7.5],[-10.75,5.5]]){
 box('jade',x,11.017,.699,w,.077,1.398)
 box('teal',x,11.017,2.47,w,.074,.982)
 box('rim',x,10.954,1.426,w,.11,.051)
 for(let j of [-1,1]){
 let u=x+j*w*.216
 box('alloy',u,10.89,1.91,1.753,.127,2.39,.037)
 panel('Poster',u,10.821,1.91,1.582,2.26)
 }
 for(let k=0;k<2;k++){
 let y=6.78+3.708*k
 tube('alloy',[x-w/2,y,1.066],[x+w/2,y,1.066],.049)
 panel('tint',x,y,.527,w,1.044)
 }
}
box('teal',-18,11.038,2.46,9,.053,.992)
panel('Station',-18,11.002,2.48,3.06,.765)
for(let [x,w] of [[-26.25,7.5],[-11.5,5]]){
 box('rim',x,6.362,.1,w,.15,.2);panel('glass',x,6.362,.694,w,1.023)
 tube('alloy',[x-w/2,6.362,1.21],[x+w/2,6.362,1.21],.041)
 for(let j=0;j<=5;j++)box('alloy',x-w/2+w*j/5,6.362,.611,.052,.097,1.222)
}
for(let [x,w] of [[-26.2,7.6],[-11.67,7.34],[-15.76,1.07],[-21.725,1.15]]){if(w<2)wall(x,-.3,w,4.2,'ceramic',PI)}
// Shop kits. Recesses are a proposed lease change at the B1 interface.
for(let j=0;j<3;j++)modular('Stock_'+j,()=>{
 box('dark',0,.196,1.019,1.12,.075,2.038)
 for(let k=0;k<5;k++){
 let z=.153+k*.371
 box('alloy',0,0,z,1.125,.42,.035);box('chalk',0,-.221,z,1.126,.019,.058)
 for(let l=0;l<4;l++)box('sand',-.411+l*.271,-.234,z,.089,.007,.037)
 for(let l=0;l<11;l++){
 if(rnd()<.106)continue
 let x=l*.095-.474,y=-.101+rnd()*.066,m=['water','berry','jade','chalk','ochre','teal','sand','clay','mail'][(j+3*k+Math.floor(l/4))%9]
 if((j+k)%2){
 cyl('mist',x,y,z+.018,.039,.196,10);cyl(m,x,y,z+.041,.04,.129,10)
 cyl('mist',x,y,z+.214,.039,.04,10,.018);cyl('teal',x,y,z+.254,.019,.02,10)
 }else{
 let h=.152+rnd()*.127
 box(m,x,y,z+.018+h/2,.081,.132,h)
 box('paper',x,y-.068,z+h*.68,.064,.005,.042)
 }
 }
 }
 box('chalk',0,0,2.029,1.123,.435,.128);box('lit',0,-.223,2.024,1.09,.02,.087)
 for(let x of [-.551,.551])box('rim',x,0,1.025,.035,.479,2.05)
})
modular('Bakery',()=>{
 box('timber',0,0,.41,2.38,.763,.82,.025)
 box('stone',0,0,.847,2.421,.817,.055,.023)
 for(let z of [.887,1.17]){
 box('slate',0,0,z,2.36,.703,.033)
 for(let j=0;j<14;j++)for(let k=0;k<2;k++)if(rnd()>.14)ell(scatter(['sand','cork','ochre','mail']),j*.165-1.071,.15-.3*k,z+.074,.073,.113,.059,10,rnd()-.5)
 }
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
 glazing(x+s*(w/4+.64),-.31,w/2-1.28,2.73,PI,1.345,'rim')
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
wall(-29.631,-.3,.749,4.2,'ceramic',PI)
for(let [x,m]of [[-29.944,'Line06_E'],[-8.06,'Line06_W']]){
 let a=x<-19?H:-H
 box('rim',x,2.61,1.607,.094,3.76,.708,.024)
 panel(m,x+.049*(a==H?1:-1),2.61,1.607,3.65,.608,a)
}
for(let [x,y]of [[-18.72,4.912],[-18.72,-.012]]){
 for(let s of [-1,1])cyl('rim',x+s*1.74,y,3.366,.021,.817)
 box('ink',x,y,3.019,4.64,.172,.786,.033)
 panel('Guide_platform',x,y-.088,3.02,4.526,.727)
 panel('Guide_out',x,y+.088,3.02,4.526,.727,PI)
}
for(let i=0;i<4;i++)box('ochre',-18.842+i*.082,2.806,.006,.035,15.61,.012,.005)
for(let y of [2.15,4.14,6.58])for(let j=0;j<8;j++)for(let l=0;l<6;l++)cyl('sand',-18.969+j*.071,y+.067*l,.008,.021,.009,8)
for(let i=0;i<4;i++)box('ochre',-22.347,2.182+i*.074,.006, .029+6.93,.036,.012,.005)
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
 let x=xs[i];use(i>=5?'Fare_Out':'Fare_In',x,5.34)
 if(i==xs.length-1)break
 let w=xs[i+1]-x-.334
 for(let s of [-1,1]){
 let isOpen=[1,3,5].includes(i),u=x+.167+(s>0?w:0)
 let t=isOpen?H:0,wx=w*.47
 panel('tint',u-s*(isOpen?.023:wx/2),5.35+(isOpen?wx/2:0),.532,wx,.557,t)
 box('nickel',u-s*(isOpen?.023:wx/2),5.35+(isOpen?wx/2:0),.815,wx,.013,.014,0,t)
 }
}
for(let [x,w] of [[-26.08,7.84],[-11.525,7.05]]){
 panel('glass',x,5.34,.6,w,1.19);box('alloy',x,5.34,1.2,w,.079,.059)
 for(let j=0;j<=5;j++)box('rim',x-w/2+w*j/5,5.34,.603,.071,.074,1.206)
}
use('Scale_175',-21.272,3.75,0,.78,'scale')
use('Scale_175',-10.97,2.63,0,2.46,'scale')
cam('商场通道看闸线',-18.72,-2.37,-18.72,5.3,1.597,23)
cam('出闸看便利店',-23.034,3.131,-25.864,-1.227,1.632,21)
cam('面包咖啡档',-13.79,3.224,-11.78,-.9,1.614,21)
cam('宽闸机读卡区',-18.627,3.691,-19.176,4.942,.863,26)
cam('墙面线路贴图',-26.91,2.23,-30,2.61,1.65,27)
path('闸外通道',[[-18.72,-4.9],[-18.72,5.34],[-18.72,9.5]],1.02)
path('便利店',[[-18.72,1.75],[-25.78,1.75],[-25.78,-2.43]],1.46)
path('烘焙档',[[-18.72,1.75],[-11.6,1.75],[-11.6,-.8]],.96)
finish()
// Independent 3-bay platform edge study. Install on either side with the matching direction.
init('Platform',-12.24,'rail')
tile(-27,-9,8,14.3,.9)
box('gypsum',-18,11.2,3.868,18,6.4,.136)
box('ink',-18,15.9,1.72,18,.09,3.45)
for(let i=0;i<6;i++)box('alloy',-18,15.81,.261+i*.524,18,.076,.104)
for(let i=0;i<34;i++)box('rim',-18,8.1+.183*i,3.713,18,.073,.132)
for(let y of [8.31,11.4,13.37]){box('slate',-18,y,3.64,18,.26,.125);box('lit',-18,y,3.566,18,.156,.024)}
for(let y of [12.427,12.536,12.645,12.754])box('ochre',-18,y,.009,18,.031,.016)
modular('PSD_Bay',()=>{
 box('ink',0,0,1.516,5.998,.176,3.032)
 for(let s of [-1,1])for(let j of [0,1]){
 let x=s*(j?2.025:.525),w=j?1.948:1.021
 box('alloy',x,-.119,1.14,w,.102,2.28,.012)
 box('rubber',x,-.173,1.3,w-.091,.033,1.798,.016)
 box('petrol',x,-.195,1.3,w-.134,.014,1.734)
 panel('glass',x,-.206,1.3,w-.134,1.734)
 box('slate',x,-.178,.24,w-.086,.029,.212,.014)
 box('teal',x,-.214,1.072,w-.028,.016,.087)
 box('ceramic',x,-.217,1.14,w-.028,.016,.018)
 if(!j){panel(s>0?'Caution':'CautionL',x,-.231,1.5,.764,.128);box('ochre',s*.037,-.232,1.132,.036,.032,2.232)}
 else for(let z of [.636,.726,1.921,2.011])box('slate',x,-.204,z,w-.16,.009,.04)
 }
 box('rim',0,-.05,2.72,6,.32,.844)
 box('black',0,-.217,2.732,4.224,.064,.731,.02)
 box('teal',0,-.22,3.167,5.995,.061,.092)
 box('alloy',0,0,3.514,6,.232,.57)
 box('lit',0,-.157,3.235,5.87,.067,.042)
 box('signal',0,-.221,2.313,.392,.035,.027)
 for(let i of [-1,1]){
 box('alloy',i*2.579,-.234,2.731,.757,.086,.682,.012)
 for(let j=0;j<13;j++)box('rim',i*2.579,-.279,2.508+j*.035,.652,.008,.009)
 }
 box('alloy',0,-.151,.018,2.08,.388,.036)
 for(let j=0;j<5;j++)box('rim',0,-.253+j*.039,.039,2.08,.012,.008)
})
for(let i of [-1,0,1]){
 let x=-18+6*i
 use('PSD_Bay',x,14)
 panel('Line06_E',x,13.748,2.738,4.065,.677)
 panel('Caution',x,13.156,.004,1.728,.288,0,H)
 for(let s of [-1,1])for(let j=0;j<12;j++)for(let k=0;k<4;k++)cyl('sand',x+s*(.17+j*.081),12.451+.1*k,.012,.022,.01,8)
}
for(let x of [-25.5,-19.5,-13.5]){
 box('ceramic',x,8.686,1.886,.982,.911,3.772,.087)
 box('teal',x,8.686,2.125,1.003,.931,.625,.073)
 panel('Station',x,9.16,2.125,.926,.232,PI)
 box('rim',x,8.686,.09,1,.93,.18,.055)
 panel('Poster',x+.501,8.686,1.168,.682,.974,H)
}
cam('站台屏蔽门',-21.22,10.49,-16.28,13.76,1.79,23)
cam('站表贴图',-18,10.241,-18,13.74,2.321,28)
cam('反看站台',-11.18,11.071,-24.8,11.632,1.57,24)
path('沿站台走',[[-26.42,11.04],[-9.55,11.04]],2.4)
finish()

function exportGLB(s){
 const g={asset:{version:'2.0',generator:'KOD Park 18'},scene:0,scenes:[{name:s.name,nodes:[]}],nodes:[],meshes:[],materials:[],images:[],textures:[],samplers:[{magFilter:9729,minFilter:9987,wrapS:10497,wrapT:10497}],cameras:[],accessors:[],bufferViews:[],buffers:[]}
 let bytes=0,chunks=[],mi={},mt={},textures={}
 function push(b){chunks.push(b);bytes+=b.length;if(bytes%4)push(new Uint8Array(4-bytes%4))}
 function view(b,a={}){let i=g.bufferViews.length;g.bufferViews.push({buffer:0,byteOffset:bytes,byteLength:b.length,...a});push(b);return i}
 function material(k){
 if(mt[k]!=null)return mt[k]
 let {c,r,m,e,a,img}=mats[k],f=linear(c),p={baseColorFactor:[...f,a],metallicFactor:m,roughnessFactor:r}
 let t={name:k,pbrMetallicRoughness:p,doubleSided:true}
 if(a<1)t.alphaMode='BLEND'
 if(img){
 if(textures[img]==null){let idx=g.images.length;g.images.push({name:img,mimeType:'image/png',bufferView:view(png(images[img]))});textures[img]=g.textures.push({source:idx,sampler:0})-1}
 p.baseColorTexture={index:textures[img]};if(e)t.emissiveTexture=p.baseColorTexture
 }
 if(e)t.emissiveFactor=f.map(v=>clamp(v*e))
 return mt[k]=g.materials.push(t)-1
 }
 function meshIndex(id){
 if(mi[id]!=null)return mi[id]
 let m={name:id,primitives:[]}
 for(let [key,{v,f}]of Object.entries(kit[id].pr)){
 let va=new Float32Array(v.length),min=[1e6,1e6,1e6],max=min.map(x=>-x)
 for(let i=0;i<v.length;i+=8){
 va.set([v[i],v[i+2],-v[i+1],v[i+3],v[i+5],-v[i+4],v[i+6],v[i+7]],i)
 for(let k=0;k<3;k++){min[k]=Math.min(min[k],va[i+k]);max[k]=Math.max(max[k],va[i+k])}
 }
 let iv=view(new Uint8Array(va.buffer),{target:34962,byteStride:32}),N=va.length/8,big=N>65535,fx=big?new Uint32Array(f):new Uint16Array(f)
 function acc(offset,type='VEC3',more={}){return g.accessors.push({bufferView:iv,byteOffset:offset,componentType:5126,count:N,type,...more})-1}
 let attributes={POSITION:acc(0,'VEC3',{min,max}),NORMAL:acc(12),TEXCOORD_0:acc(24,'VEC2')}
 let indices=g.accessors.push({bufferView:view(new Uint8Array(fx.buffer),{target:34963}),componentType:big?5125:5123,count:f.length,type:'SCALAR'})-1
 m.primitives.push({attributes,indices,material:material(key)})
 }
 return mi[id]=g.meshes.push(m)-1
 }
 function node(n){g.scenes[0].nodes.push(g.nodes.push(n)-1)}
 for(let [id,x,y,z,a,kind]of s.nodes)node({name:id+'_'+g.nodes.length,translation:[x,z+s.z,-y],rotation:[0,sin(a/2),0,cos(a/2)],mesh:meshIndex(id),extras:{kind,source:id}})
 for(let [name,p,t,f]of s.cams){
 let [x,y,z]=sub(t,p),b=.5*Math.atan2(-x,y),a=.5*Math.atan2(z,Math.hypot(x,y))
 node({name,camera:g.cameras.length,translation:[p[0],p[2]+s.z,-p[1]],rotation:[cos(b)*sin(a),sin(b)*cos(a),-sin(a)*sin(b),cos(b)*cos(a)]})
 g.cameras.push({name,type:'perspective',perspective:{aspectRatio:16/9,yfov:2*Math.atan(10.125/f),znear:.04,zfar:240}})
 }
 g.buffers.push({byteLength:bytes})
 const le=x=>word(x).reverse(),js=utf(JSON.stringify(g)),j=cat(js,new Uint8Array((4-js.length%4)%4).fill(32))
 return cat(le(0x46546c67),le(2),le(28+j.length+bytes),le(j.length),le(0x4e4f534a),j,le(bytes),le(0x004e4942),...chunks)
}
function check(s,glb){
 function assert(a,b){if(!a)throw Error('Invalid '+b)}
 let d=new DataView(glb.buffer),u=i=>d.getUint32(i,true),n=u(12)
 let js='';for(let a of glb.subarray(20,20+n))js+=a<128?String.fromCharCode(a):'_'
 let g=JSON.parse(js),sz=g.buffers[0].byteLength
 assert(u(0)==0x46546c67&&u(4)==2&&u(8)==glb.length&&u(16)==0x4e4f534a&&u(20+n)==sz&&u(24+n)==0x004e4942&&28+n+sz==glb.length,'header')
 for(let v of g.bufferViews)assert(v.byteOffset%4==0&&v.byteOffset+v.byteLength<=sz,'view')
 for(let a of g.accessors){let v=g.bufferViews[a.bufferView],el={SCALAR:1,VEC2:2,VEC3:3}[a.type]*(a.componentType==5123?2:4);assert((a.byteOffset||0)+(a.count-1)*(v.byteStride||el)+el<=v.byteLength,'accessor')}
 let tr=0,baked=0
 for(let m of g.meshes){
 for(let [k,p] of Object.entries(kit[m.name].pr)){
 assert(p.v.length%8===0&&p.f.length%3===0&&p.f.every(i=>i>=0&&i<p.v.length/8)&&p.v.every(Number.isFinite),'primitive '+k)
 for(let j=0;j<p.v.length;j+=8)assert(Math.abs(Math.hypot(...p.v.slice(j+3,j+6))-1)<.0001,'normal '+k)
 if(k.startsWith('Line06_'))assert(p.f.length==6*(m.name=='Platform_shell'?3:1),'route graphic')
 tr+=p.f.length/3;baked+=p.f.length/3*s.nodes.filter(v=>v[0]==m.name).length
 }
 }
 return {name:s.name,bytes:glb.length,meshes:g.meshes.length,meshNodes:s.nodes.length,textureCount:g.images.length,uniqueTriangles:tr,sceneTriangles:baked,cameras:s.cams.length}
}