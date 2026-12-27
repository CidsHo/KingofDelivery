// KingofDelivery · P19, metric Z up authoring, glTF Y up on export. No dependencies.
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
if(fs.existsSync('Data/Type.json'))Object.assign(copy,JSON.parse(fs.readFileSync('Data/Type.json','utf8')))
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
