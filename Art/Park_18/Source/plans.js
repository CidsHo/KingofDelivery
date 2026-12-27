function plans(){
 const C={bg:'#f7f6f1',green:'#16665f',ink:'#1e3435',grey:'#dadbd3',wood:'#e2be8f',tint:'#c5e1df',copper:'#b95a33',chalk:'#fffefa'}
 let out={}
 function make(key,title,subtitle,ox,oy,xmax,ymax,scale,draw){
 let w=(xmax-ox)*scale,h=(ymax-oy)*scale,W=Math.max(940,w+170),H=h+270
 let b=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" style="font-family:Arial,system-ui,sans-serif"><rect width="100%" height="100%" fill="'+C.bg+'"/>']
 function label(x,y,t,size=17,c=C.ink,anchor='middle'){b.push('<text x="'+x+'" y="'+y+'" fill="'+c+'" text-anchor="'+anchor+'" font-size="'+size+'">'+t+'</text>')}
 label(48,44,'P18    /    '+key,16,C.green,'start');label(48,89,title,33,C.ink,'start');label(48,124,subtitle,16,C.ink,'start')
 let X=x=>W/2-w/2+(x-ox)*scale,Y=y=>170+(ymax-y)*scale
 function rect(x,y,w,h,fill,stroke='none',border=1,angle=0){b.push('<rect x="'+X(x-w/2)+'" y="'+Y(y+h/2)+'" width="'+w*scale+'" height="'+h*scale+'" stroke="'+stroke+'" fill="'+fill+'" stroke-width="'+border+'" transform="rotate('+(-angle*180/Math.PI)+' '+X(x)+' '+Y(y)+')"/>')}
 function txt(x,y,t,c=C.ink,size=16){label(X(x),Y(y)+5,t,size,c)}
 function line(pts,c,width=2){b.push('<polyline fill="none" stroke="'+c+'" stroke-width="'+width+'" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>')}
 function circle(x,y,r,col){b.push('<circle r="'+r*scale+'" fill="'+col+'" cx="'+X(x)+'" cy="'+Y(y)+'"/>')}
 for(let i=Math.ceil(ox);i<xmax;i++)line([[i,oy],[i,ymax]],'#e7e6de',.8)
 for(let i=Math.ceil(oy);i<ymax;i++)line([[ox,i],[xmax,i]],'#e7e6de',.8)
 const s=scenes[key]
 draw(rect,line,txt,circle)
 for(let [id,x,y,z,a,k]of s.nodes){
 if(k=='scale'||id.includes('_shell'))continue
 if(id=='WorkSeat'){rect(x,y,.51,.47,'#627878','none',1,a);let p=rot([0,.26,0],a);rect(x+p[0],y+p[1],.48,.083,C.ink,'none',1,a)}
 if(id.startsWith('Screen_'))rect(x,y,.59,.08,C.ink,'none',1,a)
 if(id.startsWith('Fare_')||id=='LobbyLane')rect(x,y,id=='LobbyLane'?.184:.287,id=='LobbyLane'?1.25:1.64,C.ink)
 if(id=='Plant')circle(x,y,.269,C.green)
 if(id=='StorageBay')rect(x,y,1.48,.42,C.wood)
 if(id.startsWith('Stock_'))rect(x,y,1.122,.46,C.wood,C.ink,1,a)
 if(id=='Bakery')rect(x,y,2.41,.78,C.wood,C.ink)
 }
 for(let [n,p,width]of s.routes){
 line(p,C.copper,3.2);for(let q of [p[0],p.at(-1)])circle(q[0],q[1],.088,C.copper)
 }
 label(W/2,155,(xmax-ox).toFixed(1)+' m',15,C.green)
 label(40,170+h/2,(ymax-oy).toFixed(1)+' m',15,C.green)
 for(let i=0;i<5;i++)rect(ox+.5+i,oy-29/scale,1,6/scale,i%2?C.grey:C.ink)
 label(X(ox+5)+9,Y(oy)+34,'5 m',14,C.ink,'start')
 label(W-44,Y(oy)+34,'橙线为测量中线　·　上北　·　尺寸按样段边界',15,C.copper,'end')
 label(45,Y(oy)+74,'KingofDelivery    /    空间试排    /    标注及家具符号仅供尺度复核',14,C.ink,'start')
 b.push('</svg>');out['Plans/'+key+'.svg']=b.join('\n')
 }
 make('A12','十二层东侧租区','6 组六人工位　/　会议室临窗　/　西梯出门后直达 1206',-15,-41,6,-13,35,(r,l,t,c)=>{
 r(-1.5,-27,15,28,'#efeee6',C.ink,2);r(-12,-30.5,6,21,C.chalk,C.ink,2)
 r(-2.78,-37.35,12.44,7.3,C.tint,C.green,2)
 r(1.78,-33.7,1.4,.14,C.chalk)
 r(-9,-23.795,.16,1.59,C.chalk)
 for(let x of [-13.46,-10.56]){r(x,-20.17,1.84,.33,C.ink);t(x,-19.32,x<-12?'西梯':'东梯')}
 t(-12,-30.5,'公共厅');t(-11.17,-23.19,'1206',C.green)
 for(let x of [-4.52,1.83])for(let y of [-30.13,-23.92,-17.71]){
 for(let i of [-1,0,1])for(let j of [-1,1])r(x+1.59*i,y+.405*j,1.58,.785,C.wood,C.chalk,1)
 }
 r(-2.32,-37.35,6.09,1.67,C.wood);t(-2.32,-37.35,'1207　12 席')
 t(-4.52,-20.86,'共享开放办公区');t(-4.52,-15.2,'低柜与绿植')
 for(let y of [-37.04,-29.19,-20.08,-13.62])r(5.475,y,.678,.678,C.ink)
 l([[-15,-41],[6,-41],[6,-13]],C.green,5)
 t(-11.79,-38.73,'延至其他租区',C.green,14)
 })
 make('A01','A 座首层门厅','净高 8.60 m　/　西侧登记　/　入口直视电梯',-23,-36,-1,-20,38,(r,l,t,c)=>{
 r(-12,-28,22,16,C.chalk,C.ink,2)
 for(let x of [-16.62,-13.46,-10.45,-7.38]){r(x,-20.13,1.84,.26,C.ink);t(x,-20.81,x==-13.46?'西梯':'客梯')}
 for(let x of [-20.4,-3.6])for(let y of [-33.89,-23.16])c(x,y,.51,C.grey)
 r(-20.18,-29.42,1.26,3.78,C.wood)
 t(-20.18,-31.95,'访客登记');t(-11.95,-23.05,'候梯区');t(-10.1,-30.21,'挑空区')
 for(let x of [-20.75,-3.25])r(x,-25.08,4.6,.22,C.ink)
 l([[-18.52,-25.12],[-16.6,-25.12]],C.green,3);l([[-8.2,-25.12],[-5.48,-25.12]],C.green,3)
 r(-12,-34.55,4.08,2.78,C.grey);t(-10.97,-34.55,'主入口')
 l([[-23,-36],[-13.47,-36]],C.green,5);l([[-10.53,-36],[-1,-36],[-1,-20]],C.green,5)
 })
 make('Concourse','站厅南侧与商业接口','南侧为商场通道　/　两侧店铺需调整 B1 租界　/　北侧站台楼梯未纳入',-30,-5,-8,11.1,39,(r,l,t,c)=>{
 r(-19,3.05,22,6.7,C.chalk,C.ink,1);r(-18,8.75,9,4.7,C.tint,C.ink)
 r(-18.72,-2.65,4.86,4.7,C.chalk,C.ink)
 for(let [x,w]of [[-25.784,6.932],[-11.598,7.192]]){
 r(x,-2.425,w,4.25,'#f2e6d2',C.ink)
 r(x,-.3,2.56,.17,C.chalk)
 }
 r(-24.167,-1.53,1.3,.754,C.wood);r(-13.078,-1.753,1.42,.74,C.wood);r(-11.598,-4.05,6.52,.71,C.wood)
 for(let x of [-26.18,-11.37])c(x,3.79,.438,C.ink)
 l([[-30,5.34],[-22.02,5.34]],C.green,3);l([[-15.19,5.34],[-8,5.34]],C.green,3)
 t(-16.4,8.57,'付费区');t(-23.45,3.36,'闸外');t(-25.784,-3.26,'便利店');t(-11.598,-3.01,'咖啡与烘焙');t(-17.49,-3.77,'至 B1')
 })
 return out
}