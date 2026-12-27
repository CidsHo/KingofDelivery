// Horizontal width of swept cylinder along each centre line, clipped to 0.045..1.80m.
function clearance(s){
 const segments=[]
 for(let [name,P,goal] of s.routes)for(let i=1;i<P.length;i++)segments.push({name,leg:i,a:P[i-1],b:P[i],goal,r:5})
 function d2(p,a,b){let x=b[0]-a[0],y=b[1]-a[1],u=p[0]-a[0],v=p[1]-a[1],t=clamp((u*x+v*y)/(x*x+y*y||1));return (u-t*x)**2+(v-t*y)**2}
 function side(a,b,c){return (a[0]-b[0])*(c[1]-b[1])-(c[0]-b[0])*(a[1]-b[1])}
 function clip(poly,z,d){
 let a=poly.at(-1),out=[]
 for(let b of poly){
 if(((b[2]-z)*d>=0)!=((a[2]-z)*d>=0))out.push(add(a,mul(sub(b,a),(z-a[2])/(b[2]-a[2]))))
 if((b[2]-z)*d>=0)out.push(b);a=b
 }
 return out
 }
 for(let [id,x,y,z,a,kind]of s.nodes){
 if(kind=='scale')continue
 for(let [mat,{v,f}]of Object.entries(kit[id].pr)){
 let ps=[]
 for(let i=0;i<v.length;i+=8)ps.push(add([x,y,z],rot(v.slice(i,i+3),a)))
 for(let i=0;i<f.length;i+=3){
 let p=[ps[f[i]],ps[f[i+1]],ps[f[i+2]]]
 if(p.every(v=>v[2]<.045)||p.every(v=>v[2]>1.8))continue
 if(p.some(v=>v[2]<.045))p=clip(p,.045,1)
 if(p.some(v=>v[2]>1.8))p=clip(p,1.8,-1)
 for(let seg of segments){
 let {a,b,r}=seg
 if(p.every(v=>v[0]<Math.min(a[0],b[0])-r)||p.every(v=>v[0]>Math.max(a[0],b[0])+r)||p.every(v=>v[1]<Math.min(a[1],b[1])-r)||p.every(v=>v[1]>Math.max(a[1],b[1])+r))continue
 let u=p.at(-1),min=1e9,max=-1e9,d=r*r
 for(let v of p){
 let k=side(u,v,a);min=Math.min(k,min);max=Math.max(k,max)
 if(k*side(u,v,b)<0&&side(a,b,u)*side(a,b,v)<0)d=0
 d=Math.min(d,d2(a,u,v),d2(b,u,v),d2(u,a,b),d2(v,a,b));u=v
 }
 if(min>0||max<0)d=0
 if(d<r*r-1e-9){seg.r=Math.sqrt(d);seg.obstacle=id+' / '+mat}
 }
 }
 }
 }
 return segments.map(({name,leg,a,b,goal,r,obstacle})=>({name,leg,a,b,goal,clearWidth:+(r*2).toFixed(4),obstacle}))
}
function library(){
 const names=Object.keys(kit).filter(k=>!k.endsWith('_shell'))
 const test={name:'Kit',z:0,env:'day',nodes:names.map((k,i)=>[k,i%4*7,Math.floor(i/4)*3,0,0,k.startsWith('Scale')?'scale':'solid']),cams:[['母件总览',[10.5,-14,14],[10.5,6,.4],27]],routes:[]}
 return test
}