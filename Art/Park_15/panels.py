from svgpng import picture
from pathlib import Path
from PIL import Image
import sys,base64
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from atlas import plan
def layout(index,name,sub,frames,chart=None):
 w,h=1820,1230
 out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">']
 def rect(x,y,a,c,col):out.append(f'<rect x="{x}" y="{y}" width="{a}" height="{c}" fill="{col}"/>')
 def t(x,y,a,sz=22,col='#1b3e3d',bold=400,anchor='start'):
  out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" font-weight="{bold}" font-size="{sz}">{a}</text>')
 rect(0,0,w,h,'#f7f6f0');rect(0,0,w,10,'#164e49')
 t(52,57,'KING OF DELIVERY     /     P15     •     '+index,20,'#43746b',600)
 t(49,130,name,53,'#163d39',700)
 t(w-48,60,'ENVIRONMENT ART     /     01  城市园区',19,'#43746b',500,'end')
 t(w-48,125,sub,24,'#244e48',500,'end')
 if chart:
  left=725
  path='<path d="M-18.72,-10 L-18.72,4.2 L-3.51,4.2 L-3.51,23.97 L2.036,23.97 L2.036,20.2" fill="none" stroke="#1b8180" stroke-width=".38" stroke-dasharray=".66 .36"/><path d="M-18.72,-10 L-18.72,22.13 L-13.46,22.13 L-13.46,18.62" fill="none" stroke="#d95528" stroke-width=".49"/>'
  for i,(x,y) in enumerate([(-18.72,1.01),(-18.72,-11.65),(-18.72,-22.13),(-13.46,-18.62)]):
   path+=f'<circle cx="{x}" cy="{-y}" r="1.09" fill="#ba481f" stroke="#fff" stroke-width=".13"/><text x="{x}" y="{-y+.43}" text-anchor="middle" fill="white" font-size="1.17" font-weight="700">{i+1}</text>'
  out.append(plan('M').replace('<svg ','<svg x="47" y="170" width="652" height="837" ').replace('<g id="travel"></g>',path))
  t(47,1050,'B1    /    站厅与商场同层    −6.12 m',26,'#1b3e3d',700)
  rect(47,1081,45,6,'#d95528');t(113,1091,'走办公梯直达 12F　约 106 m',22)
  rect(47,1124,45,6,'#1b8180');t(113,1134,'换商场客梯经首层　约 192 m',22)
 else:left=48
 cols=2 if chart else 3
 size=(w-48-left-21*(cols-1))/cols
 for i,(n,loc,cap,note) in enumerate(frames):
  p=R/'Views'/(n+'.png')
  if n.startswith('P14'):p=R.parent/'Park_14/Views'/(n[3:]+'.png')
  if not p.exists():raise FileNotFoundError(p)
  x=left+(i%cols)*(size+21);y=170+(i//cols)*495
  data=base64.b64encode(p.read_bytes()).decode()
  out.append(f'<image x="{x}" y="{y}" width="{size}" height="{size*.60}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{data}"/>')
  v=y+size*.60
  rect(x,v,size,4,'#28675f')
  t(x,v+44,loc,19,'#926445',600);t(x,v+88,cap,28,'#183632',700);t(x,v+128,note,20,'#50675e')
 rect(48,1167,1724,1,'#acc1b9')
 t(48,1202,'BLENDER  4.3.2      /      CYCLES      •      玩家视高  1.53 m',18,'#5a7469',500)
 t(1772,1202,'水平距离不计电梯升降　·　图上为可选路径' if chart else '玩家机位　 /　 分区和装配视图',18,'#5a7469',500,'end')
 out.append('</svg>')
 import tempfile
 temp=tempfile.TemporaryDirectory()
 preview=Path(temp.name)/(index+'.png')
 picture(''.join(out),w,h,preview)
 Image.open(preview).convert('RGB').save(R/('Board'+index+'.jpg'),quality=94,subsampling=0,optimize=True)
if __name__=='__main__':
 if '1' in sys.argv:layout('01','地铁站台到 A 座 1206','西梯出闸　/　B1 内街　/　办公梯　/　12F 交付',[
 ('Link_Day','B1    /    01','闸外连通口','4.86 米宽的洞口连到商场，内街与站厅同标高。'),
 ('Arcade_Day','B1    /    02','沿两侧店铺进入内街','街角双面侧招和入口照明供两侧来客辨认。'),
 ('Lift_Day','B1    /    03','商场客梯和办公梯分流','A 座井位在主街东侧，出电梯后接 12 楼走廊。'),
 ('Door_Day','12F    /    04','抵达 1206','从门内转向交付台，保留手持物的视线。')],True)
 if '2' in sys.argv:layout('02','沿街与后勤空间','看店铺进深、背街补货和楼梯的衔接',[
 ('Arcade_Day','B1    /    WEST','西侧主街','半透明门扇、拉手、收口和地面嵌条。'),
 ('Flowers_Day','B1    /    02','花店的包扎与修剪台','垂挂的藤蔓、纸卷和修剪下的花材。'),
 ('Back_Day','B1    /    EAST','沿副街回望','四间深铺保留后门，连接补货空间。'),
 ('Receiving_Day','B1    /    SERVICE','后勤通道与收货区','寄存柜、货架和周转车靠边布置。'),
 ('Fire_Day','B1    /    EXIT','疏散楼梯','经 B2 到 B3，避开取餐人流。'),
 ('Handoff_Day','12F    /    1206','办公室内的交付位置','调整靠门座椅和花盆，留出转身空间。')])
 if '3' in sys.argv:layout('03','南路入口与塔楼公共层','地下两层车库　/　6F 架空层　/　屋顶',[
 ('Gateway_Day','G    /    SOUTH','道路接入','人行横道、排水沟、门禁与限高杆。'),
 ('Turn_Day','RAMP    /    WEST','沿西侧坡道折返','低位反光片和灯带提示转弯方向。'),
 ('Motor_Day','B2    /    BLUE','蓝区梯厅','沿过街线转向办公梯。'),
 ('Lower_Day','B3    /    OCHRE','赭色车库','共用柱网，改变车位占用和楼层色。'),
 ('Loggia_Dusk','6F    /    NORTH','北侧架空阳台','座椅和花槽面对楼间空间，保留两道门。'),
 ('Roof_Late','RF    /    PLANT','屋面设备与检修环道','从南门出来，绕机房返回。')])
