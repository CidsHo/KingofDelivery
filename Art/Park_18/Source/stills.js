// Deterministic preview renderer for stills. Uses the very same primitives as the GLB.
function render(s,idx,width=864,scales=true){
 let [name,eye,target,focal]=s.cams[idx],F=unit(sub(target,eye)),R=unit(cross(F,[0,0,1])),U=cross(R,F),w=width,h=Math.round(w*9/16),f=w*focal/36
 let out=canvas(w,h,'e0ebec'),p=out.p,depth=new Float32Array(w*h).fill(1e4),nx=new Float32Array(w*h),ny=nx.slice(),nz=nx.slice(),direct=nx.slice()
 let hall=s.name=='A01',day=s.env=='day'
 let glass=[]
 function proj(q){
 let z=q[2],k=1/Math.max(.018,z)
 return [w*.5+f*q[0]*k,h*.5-f*q[1]*k,k,...q.slice(3).map(v=>v*k)]
 }
 function raster(a,b,c,M,base,im){
 let [ax,ay,az]=a,[bx,by,bz]=b,[cx,cy,cz]=c
 let x0=Math.max(0,Math.ceil(Math.min(ax,bx,cx))),x1=Math.min(w-1,Math.floor(Math.max(ax,bx,cx))),y0=Math.max(0,Math.ceil(Math.min(ay,by,cy))),y1=Math.min(h-1,Math.floor(Math.max(ay,by,cy)))
 if(x0>x1||y0>y1)return
 let D=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
 if(Math.abs(D)<1e-8)return
 let sgn=D>0?-1:1
 for(let y=y0;y<=y1;y++){
 let k=y*w+x0
 let da=(by-cy)/D,db=(cy-ay)/D,A=(x0-cx)*da+(cx-bx)*(y-cy)/D,B=(x0-cx)*db+(ax-cx)*(y-cy)/D
 for(let x=x0;x<=x1;x++,A+=da,B+=db,k++){
 let C=1-A-B;if(A<-.000001||B<-.000001||C<-.000001)continue
 let z=1/(A*az+B*bz+C*cz)
 if(z>=depth[k])continue
 let l=(a[3]*A+b[3]*B+c[3]*C)*sgn*z,m=(a[4]*A+b[4]*B+c[4]*C)*sgn*z,n=(a[5]*A+b[5]*B+c[5]*C)*sgn*z,L=1/(Math.hypot(l,m,n)||1)
 l*=L;m*=L;n*=L
 let u=(x-w*.5)/f,v=(h*.5-y)/f
 let vx=F[0]+R[0]*u+U[0]*v,vy=F[1]+R[1]*u+U[1]*v,vz=F[2]+R[2]*u+U[2]*v
 let X=eye[0]+vx*z,Y=eye[1]+vy*z,Z=eye[2]+vz*z
 let q=Math.max(0,-(l*vx+m*vy+n*vz)/Math.sqrt(1+u*u+v*v)),fres=(1-q)**4
 let light=.689+.241*n+.122*l-.089*m,shine=0
 if(day){
 let window=Math.min(1.3,Math.exp((X-(hall?-1:6))*.13)+Math.exp(((hall?-36:-41)-Y)*.151))
 light+=.202*window+.097*l-.077*m
 if(hall){
 let a=X+.62*Y-1.3*Z
 let sun=clamp((-27-Y+Z)*.39)*clamp((X+18)*.52)
 light+=sun*clamp(1.78-Math.abs(sin(a*1.44))*1.8)*Math.max(0,.25*l-.59*m+.66*n)*.46
 light+=.126*Math.exp(-.55*(Y+21.2)**2)
 }
 }else{
 light+=.064+.076*cos((Y-.26)*1.83)+.062*cos(X*1.07)
 if(Y<-.32&&X<-21.4||Y<-.32&&X>-16)light+=.123
 }
 if(M.m>.1){
 let rx=vx+2*q*l,ry=vy+2*q*m,rz=vz+2*q*n
 let band=sin(rx*9.1-ry*2+rz*5)
 light+=M.m*(.14*band+.23*rz-.064)
 shine+=M.m*(33+45*fres+61*Math.abs(band)**12+76*Math.max(0,rz)**8)
 }
 if(M.e)light=Math.max(light,.91+M.e*.49)
 let alpha=M.a;if(alpha<1){shine+=64*fres+14;light=.95;alpha=Math.min(.77,alpha+.2*fres)}
 let col=base,I=0
 if(im){
 let tx=(a[6]*A+b[6]*B+c[6]*C)*z,ty=(a[7]*A+b[7]*B+c[7]*C)*z
 I=(Math.floor((tx-Math.floor(tx))*im.w)+im.w*Math.floor((ty-Math.floor(ty))*im.h))*3;col=im.p
 }
 let i=k*3
 if(alpha==1){depth[k]=z;nx[k]=l*R[0]+m*R[1]+n*R[2];ny[k]=-(l*U[0]+m*U[1]+n*U[2]);nz[k]=l*F[0]+m*F[1]+n*F[2];direct[k]=M.e}
 let ambient=2.5+Math.min(12,z*.43),warm=day?.029:(Y<-.32?.06:-.008)
 for(let j=0;j<3;j++){
 let color=col[I+j]*light*(1+(1-j)*warm)+shine+ambient
 p[i+j]=clamp(color*alpha+(1-alpha)*p[i+j],0,255)
 }
 }
 }
 }
 function pass(id,x,y,z,a,key,pr){
 let M=mats[key],base=rgb(M.c),im=images[M.img],A=cos(a),B=sin(a),{v,f:ff}=pr
 let pos=[],P=[]
 for(let j=0;j<v.length;j+=8){
 let dx=v[j]*A-v[j+1]*B+x-eye[0],dy=v[j]*B+v[j+1]*A+y-eye[1],dz=v[j+2]+z-eye[2]
 let q=[R[0]*dx+R[1]*dy,U[0]*dx+U[1]*dy+U[2]*dz,F[0]*dx+F[1]*dy+F[2]*dz,v[j+3]*A-v[j+4]*B,v[j+3]*B+v[j+4]*A,v[j+5],v[j+6],v[j+7]]
 pos.push(q);P.push(q[2]>.04?proj(q):null)
 }
 for(let j=0;j<ff.length;j+=3){
 let a=ff[j],b=ff[j+1],c=ff[j+2]
 if(P[a]&&P[b]&&P[c]){raster(P[a],P[b],P[c],M,base,im);continue}
 if(!P[a]&&!P[b]&&!P[c])continue
 let list=[pos[a],pos[b],pos[c]],t=[],o=list[2]
 for(let q of list){
 if((q[2]>.04)!=(o[2]>.04))t.push(proj(add(o,mul(sub(q,o),(.04-o[2])/(q[2]-o[2])))))
 if(q[2]>.04)t.push(proj(q))
 o=q
 }
 for(let i=2;i<t.length;i++)raster(t[0],t[i-1],t[i],M,base,im)
 }
 }
 for(let [id,x,y,z,a,k]of s.nodes){
 if(!scales&&k=='scale')continue
 for(let [key,pr]of Object.entries(kit[id].pr)){
 if(mats[key].a<1)glass.push([id,x,y,z,a,key,pr])
 else pass(id,x,y,z,a,key,pr)
 }
 }
 // Neighbouring surface occlusion in camera coordinates.
 let taps=Array.from({length:32},(_,i)=>[cos(i*2.39996),sin(i*2.39996),.018+.52*((i+.5)/32)**2])
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
 let i=y*w+x,z=depth[i]
 if(z>55||direct[i]>.3)continue
 let occ=0,px=(x-w*.5)/f,py=(y-h*.5)/f
 for(let [a,b,r]of taps){
 let radius=Math.min(66,1.35+f*r/z),dx=Math.round(a*radius),dy=Math.round(b*radius)
 if(x+dx<0||x+dx>=w||y+dy<0||y+dy>=h)continue
 let z1=depth[i+dy*w+dx],dz=z1-z
 if(Math.abs(dz)>.95)continue
 let u=dx*z1/f+px*dz,v=dy*z1/f+py*dz,l=Math.sqrt(u*u+v*v+dz*dz)+.00001
 occ+=Math.max(0,(nx[i]*u+ny[i]*v+nz[i]*dz-.002)/l-.1)*Math.max(0,1-l/.95)
 }
 let ao=clamp(1-occ*.068,.46,1)
 for(let j=0;j<3;j++)p[i*3+j]*=ao
 }
 for(let args of glass)pass(...args)
 return out
}
function shot(s,i,width=864){
 let out=render(s,i,width*2),A=canvas(width,out.h/2,'000000')
 for(let y=0;y<A.h;y++)for(let x=0;x<A.w;x++)for(let j=0;j<3;j++){
 let t=(y*2*out.w+2*x)*3+j,l=t+out.w*3
 let c=(out.p[t]+out.p[t+3]+out.p[l]+out.p[l+3])*.25
 A.p[(y*A.w+x)*3+j]=clamp(128+(c-128)*1.056,0,255)
 }
 return png(A)
}