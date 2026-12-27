// Offline orbit view. Decode only the simple asset layout produced by the P13 GLB exporter.
let orbit;
function openOrbit(){
 if(orbit){orbit();return}
 let canvas=$('#canvas'), gl=canvas.getContext('webgl',{antialias:true,alpha:false,preserveDrawingBuffer:true});
 if(!gl){canvas.hidden=true;$('#noGL').hidden=false;return}
 function shader(type,code){
  let s=gl.createShader(type);gl.shaderSource(s,code);gl.compileShader(s);
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s
 }
 let program=gl.createProgram();
 gl.attachShader(program,shader(gl.VERTEX_SHADER,`
 precision highp float;
 attribute vec3 pos,normal,color;
 attribute float type;
 uniform vec3 basisX,basisY,basisZ,focus;
 uniform float night,depth,ratio,shade,detail;
 varying vec3 tint;
 void main(){
  vec3 p=pos;
  if(shade>0.5){p.xy+=vec2(.84,.55)*p.z;p.z=.05;}
  vec3 rel=p-focus;
  float w=depth-dot(basisZ,rel);
  gl_Position=vec4(2.27*dot(basisX,rel)/ratio,2.27*dot(basisY,rel),w*1.001-1.,w);
  vec3 sun=normalize(vec3(-.84,-.55,1.));
  float nl=max(0.,dot(normal,sun));
  float sky=.64+.19*normal.z+.84*nl;
  vec3 warm=vec3(1.06,.99,.89);
  vec3 c=color*sky*mix(warm,vec3(.12,.18,.27),night);
  c*=mix(.75,1.,smoothstep(0.,6.,pos.z));
  if(type>.5) {
   float glass=pow(1.-abs(dot(normal,basisZ)),4.);
   c+=vec3(.11,.15,.18)*(.31+glass)*(1.-.89*night);
   if(type>1.5)c+=night*(type>2.5?vec3(.49,.68,.82):vec3(1.66,.83,.34));
  }
  vec3 base=mix(vec3(.119,.16,.144),vec3(.014,.024,.039),night);
  if(shade>.5)c=base*.49;
  c=mix(c,mix(vec3(.57,.71,.76),vec3(.038,.063,.101),night),smoothstep(340.,840.,w)*.28);
  tint=pow(clamp(c,0.,1.),vec3(.45455));
 }`));
 gl.attachShader(program,shader(gl.FRAGMENT_SHADER,'precision mediump float;varying vec3 tint;void main(){gl_FragColor=vec4(tint,1.);}'));
 gl.linkProgram(program);
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));gl.useProgram(program);
 let v=[],tiles=[],rad=.5,tilt=.58,dist=430,focus=[-6,0,14],key='',night=0;
 function square(x,y,u,h,z,c){
  for(let [i,j] of [[x,y],[u,y],[u,h],[x,y],[u,h],[x,h]])v.push(+i,+j,z,0,0,1,...c,-1)
 }
 square(-225,-175,225,175,-.055,[.098,.126,.128]);
 for(let [ty,x,y,u,h] of a.walk)square(x,y,u,h,ty==='Crossing'?.016:0,ty==='Crossing'?[.34,.39,.36]:[.26,.29,.256]);
 const first=v.length/10;
 let menu=$('#lot');
 menu.add(new Option('全区 / 34 栋',''));
 for(let [id,x,y,roof,tri,b64] of a.meshes){
  let bytes=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)),buf=bytes.buffer,dv=new DataView(buf),n=dv.getUint32(12,true),j=JSON.parse(new TextDecoder().decode(bytes.subarray(20,20+n)));
  function arr(i){let t=j.accessors[i],q=j.bufferViews[t.bufferView],T=({5126:Float32Array,5121:Uint8Array,5123:Uint16Array,5125:Uint32Array})[t.componentType];return new T(buf,n+28+(t.byteOffset||0)+(q.byteOffset||0),t.count*({SCALAR:1,VEC3:3,VEC4:4})[t.type])}
  const start=v.length/10;
  for(let m of j.meshes[0].primitives){
   let {POSITION,NORMAL,COLOR_0}=m.attributes,p=arr(POSITION),nn=arr(NORMAL),c=arr(COLOR_0);
   for(let i of arr(m.indices))v.push(p[i*3]+x,-p[i*3+2]+y,p[i*3+1],nn[i*3],-nn[i*3+2],nn[i*3+1],c[i*4]/255,c[i*4+1]/255,c[i*4+2]/255,m.material)
  }
  if((v.length/10-start)!==tri*3)throw Error(id);
  tiles.push({id,x,y,roof,tri,start});menu.add(new Option(id+'　/　'+roof+' m',id))
 }
 let end=v.length/10;
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);v=null;
 for(let [name,size,s] of [['pos',3,0],['normal',3,12],['color',3,24],['type',1,36]]){
  let u=gl.getAttribLocation(program,name);gl.enableVertexAttribArray(u);gl.vertexAttribPointer(u,size,gl.FLOAT,false,40,s)
 }
 gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);
 function set(name,x){let l=gl.getUniformLocation(program,name);if(typeof x==='number')gl.uniform1f(l,x);else gl.uniform3fv(l,x)}
 function paint(){
  if(mode!==3)return;
  let r=Math.min(2,window.devicePixelRatio||1);
  canvas.width=canvas.clientWidth*r;canvas.height=canvas.clientHeight*r;gl.viewport(0,0,canvas.width,canvas.height);
  let c=Math.cos(rad),s=Math.sin(rad),h=Math.cos(tilt),z=Math.sin(tilt);
  set('basisX',[c,s,0]);set('basisY',[-s*z,c*z,h]);set('basisZ',[s*h,-c*h,z]);set('depth',dist);set('ratio',canvas.width/canvas.height);set('focus',focus);set('night',night);
  gl.clearColor(.125-.06*night,.183-.08*night,.173-.053*night,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  let tile=tiles.find(t=>t.id===key);
  set('shade',0);
  if(!tile) gl.drawArrays(gl.TRIANGLES,0,first);
  for(let v of [1,0]){set('shade',v);gl.drawArrays(gl.TRIANGLES,tile?tile.start:first,tile?tile.tri*3:end-first)}
 }
 function center(){
  key=menu.value;let t=tiles.find(t=>t.id===key),lot=a.lots.find(q=>q[0]===key);
  rad=.5;tilt=t?.39:.64;
  focus=t?[t.x,t.y,t.roof*.44]:[-6,0,12];
  dist=t?Math.max(t.roof*1.78,(lot[4]-lot[2])*.022,(lot[5]-lot[3])*.022,20):Math.max(423,435*canvas.clientHeight/canvas.clientWidth);
  $('#faces').textContent=(t?t.tri:40512).toLocaleString('en-US');
  $('#which').textContent=t?key+'　/　'+lot[6]+' 层':'34 栋远景模型';paint()
 }
 let down;
 canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);down=[e.clientX,e.clientY,rad,tilt]};
 canvas.onpointermove=e=>{if(!down)return;rad=down[2]-(e.clientX-down[0])*.008;tilt=Math.min(1.55,Math.max(.04,down[3]+(e.clientY-down[1])*.009));paint()};
 canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=()=>down=null;
 function zoom(x){dist=Math.max(5,Math.min(880,dist*x));paint()}
 canvas.onwheel=e=>{e.preventDefault();zoom(e.deltaY>0?1.1:.91)};
 $('#minus').onclick=()=>zoom(1.18);$('#plus').onclick=()=>zoom(.85);$('#home').onclick=center;menu.onchange=center;
 $('#sun').oninput=e=>{night=+e.target.value/100;paint()};
 window.addEventListener('resize',paint);orbit=paint;center()
}
