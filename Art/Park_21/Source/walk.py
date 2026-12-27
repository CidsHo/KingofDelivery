"""Lightweight player-height proof from actual Blender loop triangles. moderngl/EGL or OpenGL."""
import os,math,sys,json,subprocess,time,shutil
from pathlib import Path
import numpy as np
import moderngl as gl
from PIL import Image
D=Path(os.environ.get('KOD_CACHE',str(Path(__file__).resolve().parents[1]/'Cache/check')))
R=Path(__file__).resolve().parents[1]
W=int(os.environ.get('SIZE','800'));H=W*9//16
c=gl.create_standalone_context(backend='egl')
mat=json.loads((D/'mats.json').read_text())
tri=np.memmap(D/'visual.f32',dtype='f',mode='r').reshape(-1,3,9)
m=np.zeros((2,len(mat),4),'f')
textures={};a=np.ones((8192,4096,3),'u1')*255
for i,name,col,al,metal,e,im in mat:
 if any(k in name.lower() for k in ['shopfront','laminated','vision glass']):al=.108;metal=.1
 if name in ("M_CDL_Bag_v01","M_CDL_Ticket_v01"):im="Graphics/S03_"+name.split("_")[2]+".png"
 p=R/im
 if im and p.is_file() and (im in textures or len(textures)<64):
  if im not in textures:
   x=len(textures)%4;y=len(textures)//4
   a[512*y:512*(y+1),1024*x:1024*(x+1)]=np.asarray(Image.open(p).convert('RGB').transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((1024,512)))
   textures[im]=len(textures)
  col=[1,1,1]
 if im in ('carpet','gypsum','alloy','timber','stone'):col={'carpet':[.22,.24,.245],'gypsum':[.739,.738,.72],'alloy':[.393,.42,.44],'timber':[.457,.251,.105],'stone':[.63,.587,.519]}[im]
 for word,code in [('oak',1),('timber',1),('limestone',2),('marble',2),('stone',2),('carpet',3),('alloy',4)]:
  if not im and word in name.lower():im=['','timber','stone','carpet','alloy'][code];break
 if al<.89:al=min(al,.165)
 m[0,i]=[*np.maximum(col,.002)**.4545,al]
 m[1,i]=[metal,min(e,4),textures.get(im,-1),{'timber':1,'stone':2,'carpet':3,'alloy':4}.get(im,0)]
atlas=c.texture((4096,8192),3,a.tobytes());atlas.build_mipmaps();atlas.use(1);del a
props=c.texture((len(mat),2),4,m.tobytes(),dtype='f4');props.use(0)
shader=c.program(vertex_shader="""#version 330
in vec3 p;in vec3 n;in vec2 uv;in float id;
uniform vec3 eye,F,R,U;uniform vec2 lens;
out vec3 w,N;out vec2 st;flat out int M;
void main(){
 vec3 d=p-eye;
 float f=dot(d,F);
 gl_Position=vec4(dot(d,R)*lens.x,dot(d,U)*lens.y,f*1.00055-.060017,f);
 N=n;w=p;st=uv;M=int(id);
}""",fragment_shader="""#version 330
uniform sampler2D mt,at;uniform vec3 eye;
in vec3 w,N;in vec2 st;flat in int M;layout(location=0)out vec4 color;layout(location=1)out vec4 night;
float noise(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){
 vec4 t=texelFetch(mt,ivec2(M,0),0),q=texelFetch(mt,ivec2(M,1),0);
 vec3 v=normalize(eye-w),n=normalize(N);vec3 fn=normalize(cross(dFdx(w),dFdy(w)));if(abs(dot(fn,n))<.935)n=fn;if(dot(v,n)<0.)n=-n;
 if(q.z>-.5){vec2 xy=vec2(mod(q.z,4.),floor(q.z/4.));t.rgb*=texture(at,(xy+clamp(st,.005,.995))/vec2(4.,16.)).rgb;}
 float X=w.x,Y=w.y,Z=w.z,high=step(38.,Z);
 float z=Z-(Z>38.?46.8:Z< -6.55?-12.24:Z<-1.2?-6.12:0.);
 float gr=noise(st*430.);
 if(q.w>.5)t.rgb*=.951+.097*gr;
 if(q.w==3.)t.rgb*=.91+.145*noise(w.xy*500.);
 if(q.w==1.)t.rgb*=1.+.057*sin(144.*st.x+sin(9.*st.y))+.024*sin(441.*st.x);
 if(q.w==4.)t.rgb*=1.+.03*sin(380.*st.y);
 vec3 tint=vec3(1.,.972,.932);
 float sun=.0,l=.719+.217*n.z+.055*n.x-.081*n.y;
 if(eye.z>30.){
  float win=exp(min(.0,(X-6.)*.144))+exp(min(0.,(-40.-Y)*.177));
  l+=.187*win+.127*n.x-.037*n.y+.051*cos((Y+23.92)*1.015);
  tint=mix(vec3(1.035,.976,.917),vec3(.913,.989,1.03),clamp(win*.794,0.,1.));
  sun=clamp((X+3.-Z+46.8)*.31,.0,1.)*smoothstep(.25,.54,abs(sin(2.13*(Y+.39*X-.24*z))))*.13;
 }else if(eye.z< -1.){
  tint=vec3(.958,.989,1.019);
  l+=.053*cos(1.428*Y)+.043*sin(X*.988);
  if((Y<1.2&&Y>-3.46&&X>-16.)||(Y< -4.8&&X> -25.4&&X< -7.5)){tint=vec3(1.05,.961,.846);l+=.098;}
 }else{
 l+=.108-.104*n.y;
 sun=clamp((-Y-24.)*.127,.0,1.)*smoothstep(.17,.41,abs(sin(1.96*X+Y)))*.24;
 }
 l+=sun*max(0.,.24*n.x-.63*n.y+.6*n.z)-.129*exp(-3.5*abs(z))*(1.-abs(n.z));
 vec3 r=reflect(-v,n);
 float band=sin(r.z*6.+r.x*4.+r.y*3.),rim=pow(1.-clamp(dot(n,v),0.,1.),4.);
 float spec=q.x*(.067+.126*rim+.128*pow(abs(band),14.)+.26*pow(max(r.z,0.),9.));
 l+=q.x*(band*.084+.182*r.z-.039);
 if(q.y>.0)l=max(l,.944+q.y*.408);
 vec3 col=t.rgb*l*tint+spec+.01;
 if(t.a<.95){col=t.rgb*.921+rim*.34+spec;t.a=min(.59,t.a+.157*rim);}
 float fog=smoothstep(17.,72.,distance(eye,w));
 float shop=smoothstep(-57.,-51.,Y)*smoothstep(-21.,-15.,X);
 float lobby=smoothstep(-70.,-59.,X+Y)*smoothstep(-36.,-30.,X)*smoothstep(-53.,-42.,Y);
 float front=smoothstep(77.,83.,-Y);
 float inside=max(front,max(shop,lobby))*(1.-smoothstep(7.,15.,Z));
 float office=smoothstep(43.,46.,Z)*(1.-smoothstep(50.,52.,Z))*smoothstep(-39.,-34.,Y)*smoothstep(-25.,-19.,X);
 float pools=exp(-.085*dot(vec2(mod(X+3.,12.)-6.,Y+55.),vec2(mod(X+3.,12.)-6.,Y+55.)))+.64*exp(-.12*dot(vec2(mod(X+2.,10.)-5.,Y+80.),vec2(mod(X+2.,10.)-5.,Y+80.)));
 float drive=.48+.42*max(0.,sin(.46*X+cos(Y*.29)));
 vec3 illum=vec3(.22,.287,.439)+vec3(.242,.157,.08)*pools;
 illum=mix(illum,vec3(.965,.776,.531),.84*inside);
 illum=mix(illum,vec3(.924,.874,.771),.91*office);
 float halo=exp(-.026*dot(vec2(X,Y+52.),vec2(X,Y+52.)))+exp(-.019*dot(vec2(X+25.,Y+37.),vec2(X+25.,Y+37.)));
 illum+=vec3(.29,.199,.102)*halo*(1.-inside)+vec3(.021,.046,.101)*drive;
 vec3 moon=(col+.009)*illum+spec*.136;
 if(q.y>.01)moon=mix(moon,t.rgb*vec3(1.26,1.099,.97)*(.954+.348*q.y)+spec,min(1.,.50+q.y));
 if(t.a<.95){moon=vec3(.086,.168,.281)+rim*.22+spec+inside*vec3(.32,.22,.125);
  if(Z>9.&&eye.z<10.){float lit=step(.71,noise(floor(vec2(X*.34+Y*.23,Z*.255))));moon+=lit*vec3(1.63,1.28,.89);}}
 night=vec4(mix(moon,vec3(.074,.106,.189),fog*.71),t.a);

 color=vec4(mix(col,vec3(.461,.534,.546),fog*.39),t.a);
}""")
shader['mt']=0;shader['at']=1
post=c.program(vertex_shader="""#version 330
out vec2 uv;
void main(){vec2 xy=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=xy;gl_Position=vec4(xy*2.-1.,0.,1.);}
""",fragment_shader="""#version 330
in vec2 uv;layout(location=0)out vec4 col;layout(location=1)out vec4 night;
uniform sampler2D C,Z,B;uniform vec2 pixel;
float dist(vec2 p){return .06003/(2.00055-2.*texture(Z,p).r);}
void main(){
 float d=dist(uv);vec3 v=texture(C,uv).rgb;
 float o=0.;
 for(int i=0;i<10;i++){
 float a=float(i)*2.39996;
 vec2 t=vec2(cos(a),sin(a))*pixel*clamp(1.7+float(i)*10./max(d,.11),1.,26.);
 float z=dist(uv+t),zz=dist(uv-t);
 float g=clamp((d-min(z,zz))*.94,.0,.5);
 o+=smoothstep(.012,.128,d-(z+zz)*.5)*exp(-g*4.);
 }
 v*=1.-clamp(o*.068,.0,.42);
 v=(v-.5)*1.057+.5;
 v*=1.-.156*dot(uv-.5,uv-.5);
 vec3 b=texture(B,uv).rgb;
 if(d>107.){b=mix(vec3(.114,.171,.27),vec3(.044,.077,.15),uv.y);v=mix(vec3(.927,.909,.852),vec3(.529,.724,.866),uv.y);}
 b*=1.-clamp(o*.058,.0,.33);
 b*=1.-.21*dot(uv-.5,uv-.5);
 night=vec4(b,1.);col=vec4(v,1.);
}""")
C=c.texture((W,H),4);Z=c.depth_texture((W,H));Z.compare_func='';Z.filter=(gl.NEAREST,gl.NEAREST)
B=c.texture((W,H),4)
fb=c.framebuffer([C,B],Z);final=c.framebuffer([c.texture((W,H),4),c.texture((W,H),4)])
post['B']=4;B.use(4)
post['C']=2;post['Z']=3;post['pixel']=(1./W,1./H);C.use(2);Z.use(3)
postvao=c.vertex_array(post,[])
# Bucket triangles by visibility cell, cache in one VBO and draw visible ranges only.
centre=tri[:,:,:3].mean(1)
cells=(centre/np.array([2.7,2.7,2.6])).astype('i')
keys=(cells[:,0]+70)*10000+(cells[:,1]+70)*100+cells[:,2]+40
large=np.max(np.ptp(tri[:,:,:3],axis=1),axis=1)>5
keys[large]=0
small=(np.max(np.ptp(tri[:,:,:3],axis=1),axis=1)<.13)
keys[small]+=2000000
keys+=(m[0,tri[:,0,8].astype('i'),3]<.95)*10000000
idx=keys.argsort()
uniq,start,count=np.unique(keys[idx],return_index=True,return_counts=True)
gpu=c.buffer(tri[idx].tobytes())
vao=c.vertex_array(shader,[(gpu,'3f 3f 2f 1f','p','n','uv','id')])
mn=np.minimum.reduceat(tri[:,:,:3].min(1)[idx],start,axis=0)
mx=np.maximum.reduceat(tri[:,:,:3].max(1)[idx],start,axis=0)
ctr=(mx+mn)*.5;rad=(mx-mn)*.5
glass=uniq>=10000000
smallrange=(uniq%10000000)>=2000000
print('GPU',len(tri),len(uniq),len(textures),gpu.size,flush=True)
def unit(x):return x/max(1.e-10,np.linalg.norm(x))
def frame(p,t,lens):
 F=unit(np.array(t)-p);X=unit(np.cross(F,[0,0,1]));Y=np.cross(X,F)
 h=lens/18.;v=h*W/H
 planes=np.array([F,F+X*h,F-X*h,F+Y*v,F-Y*v])
 vis=np.all((ctr-p)@planes.T+rad@abs(planes.T)>0,axis=1)&(np.linalg.norm(ctr-p,axis=1)<np.linalg.norm(rad,axis=1)+63)
 vis&=(~smallrange)|(np.linalg.norm(ctr-p,axis=1)<9.5)
 fb.use();fb.clear(*((.375,.438,.455,1) if p[2]<-1 else (.749,.842,.886,1)))
 c.enable_only(gl.DEPTH_TEST)
 for k,val in [('F',F),('R',X),('U',Y),('eye',p),('lens',(h,v))]:shader[k].value=tuple(val)
 for j in np.flatnonzero(vis&~glass):vao.render(first=int(start[j]*3),vertices=int(count[j]*3))
 c.enable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
 ids=np.flatnonzero(vis&glass)
 for j in ids[np.linalg.norm(ctr[ids]-p,axis=1).argsort()[::-1]]:vao.render(first=int(start[j]*3),vertices=int(count[j]*3))
 final.use();c.disable(gl.DEPTH_TEST|gl.BLEND);postvao.render(vertices=3)
 return [final.read(components=3,alignment=1,attachment=j) for j in (0,1)]
