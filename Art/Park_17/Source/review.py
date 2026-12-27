from pathlib import Path
import json,base64
from io import BytesIO
from PIL import Image
R=Path(__file__).resolve().parents[1]
spec=[]
def shot(nav,front,back,left,right,mm,title,copy,stats,note):
 a='1.53 m  /  '+str(mm)+' mm' if mm else ('实测投影　/　米制' if front=='Fit' else '沿用场景实拍　/　P'+front[:2])
 spec.append([nav,front,back,left,right,a,title,copy,stats.split('，'),note])
shot('闸机','GatesFit_Day','Gates_Day','净景','等身试摆',24,'提着餐袋过闸','中心通道留给持物者，两侧分别接待出入。入口木饰面、吊环灯与竖向金属收边延续到候梯一侧。','中道|1.436 m，西侧|1.167 m，东侧|1.191 m','人物只用于校核比例。带袋人模高 1.75 m，另两位高 1.62 m 和 1.87 m。')
shot('开合','Gates_Day','GatesClosed_Day','关闸','开闸',24,'检查通道开启前后','门翼、读卡器和防撞外壳分开。中轴对准西梯前的转向区。','首层完成面|±0.00 m，通道|3 道，控制值|Open 0–1','这是开闭端点对照，未做闸机动态夹碰试验。')
shot('读卡','GateReader_Day','','','',43,'停在读卡器旁','从持物位置看面板、刷卡点、金属边条和不同粗糙度的表面。','分包|A · OF_013 v02，位置|首层，视角|近看','保留可替换的标识。门禁权限与刷卡逻辑留给游戏侧。')
shot('接待','Reception_Day','','','',24,'从右侧回看接待台','柜角、绿植和等候位靠边布置，通道最窄位置由柜台侧边和闸机转轴共同决定。','视高|1.53 m，时间|10:15，场景|Lobby','这组视图来自首层独立场景，外部街景可在云端全景包查看。')
shot('夜间候梯','Bank_Night','','','',24,'夜晚的首层电梯厅','大堂有独立的夜间调光曲线，窗外日光减弱后，保留公共候梯和门洞照明。','帧|1290，时间|21:30，西梯开口|1.377 m','首层与十二层的门套、门宽和照明独立调整。')
shot('十二层','Lift_Day','Before_Lift_Day','原版','本版',23,'出轿厢后能看清等候区','用木饰面、香槟色门套、层号和线灯区分两台电梯。转角去 1206，直行到 1207 与茶水间。','楼层标高|+46.80 m，厅口原宽|1.975 m，调整后|2.535 m','同机位看层号屏和两侧墙面。近处坐席布置在侧墙，不占轿厢正前方。')
shot('等候位','Bench_Day','','','',30,'把等候留在通道侧面','软包长凳、竹木屏和切枝花器沿侧墙成组布置。座面与交通带之间留有起身空间。','座长|1.59 m，座高|0.47 m，构件|Bench_160','前厅与走廊共用屏风和灯槽母件。花材在店铺和办公室之间复用。')
shot('楼层平面','Fit','','','',0,'从同一部电梯去三个目的地','浅绿表示按实际网格投影计算的通行区。小圆点标记会车的两人，方块是手提袋。','持袋试排|0.95 m，两人试排|2.20 m，转弯试排|1.80 m','方向向上为北。橙色到 1206，绿色去会议室，蓝色去茶水间。')
shot('东廊','Gallery_Day','Before_Gallery_Day','原版','本版',26,'从浅景观带借出 68 厘米','保持外立面和电梯井，向南收进展示墙，保留玻璃花槽。木格栅、金属浮雕和灯带与左侧租户门头错开。','原连续净宽|1.657 m，新连续净宽|2.390 m，原地测量|16.27 m','宽度按整段最窄的可用区间计算，包含门牌与凸出的装饰边缘。')
shot('东廊会车','GalleryFit_Day','Gallery_Day','净景','等身试摆',26,'让出手提袋的宽度','在相同机位切换人模。右侧持物者朝 1206 行走，左侧行人迎面返回。','持物者|1.75 m，对向者|1.62 m，横向间隔|0.50 m','横向间隔取双方包围盒，包含提袋。当前只验证静态站位。')
shot('东廊昼夜','Gallery_Night','Gallery_Day','10:15','21:30',26,'晚间的走廊和租户','使用同一机位和曝光，查看端窗与室内灯光的变化。公共灯和租户灯分组。','白昼帧|615，夜间帧|1290，场景时钟|0–1440','检查端窗、金属反射和走廊指引。未校准 UE 中的自动曝光。')
shot('1206 门口','Studio_Day','StudioClosed_Day','关门','开门',25,'把门扇移到窗侧','入户右手侧是玻璃外墙，门扇向窗侧打开。左侧交付柜可直接靠近，手提袋不再从门扇末端绕过。','原门口|0.816 m，新门口|1.080 m，开合采样|31 个角度','每 3° 对场景网格查一次相交。房号、呼叫面板和门扇可分开更换。')
shot('1206 室内','Work_Day','Before_Work_Day','原版','本版',23,'为交付和转身腾出位置','保留四席设计工作室，工位岛、理线件、屏幕、布样和衣物一起北移。窗边保留归档箱。','工位移动|0.51 m，原柜前净宽|0.744 m，新柜前净宽|1.662 m','改动集中在入户和交付空间，办公椅和箱子仍需用正式角色做交互复核。')
shot('036 交付','Parcel_Day','','','',40,'从送餐员的位置看订单','包边托盘压住防滑软垫。纸袋褶皱、提绳、卷曲小票和墙面磨痕可近看。','使用订单|036，袋底标高|0.902 m，源件|C · v03','这是台面静置样例。人模手提状态使用轻量件，尚未绑定角色手骨。')
shot('南廊会车','BranchFit_Day','Branch_Day','净景','等身试摆',25,'会议室和茶水间面对面','茶水间整体西移。调整后保留两侧可读的门牌，并把之前限制净宽的踢脚线一同退后。','原连续净宽|1.838 m，新连续净宽|2.398 m，横向间隔|0.44 m','带袋者与 1.87 m 的来人错身，地面与井位不变。')
shot('1207 门口','Entry_Day','','','',22,'门把、读卡和状态牌各自独立','木门套区分会议室与对面茶水间。门旁留出呼叫面板和滑块操作位置。','原门口|0.875 m，新门口|1.066 m，开合采样|31 个角度','门窗和状态牌采用不同构件。沿墙观察门套收边与入口局部磨痕。')
shot('状态牌','PlaqueBusy_Day','Plaque_Day','空闲','使用中',50,'滑动切换会议状态','D 组提供分层文字、独立图标与滑块。空闲和使用中按同一控制值切换。','拨片行程|36 mm，编号中心|1.58 m，状态中心|1.34 m','字形和图标可分离。此状态只用于美术预演，未绑定游戏会议状态。')
shot('去字复核','Plaque_Day','PlaqueBlank_Day','无字','中英双语',50,'替换语言时保留底板','独立关闭房号、中文、英文和状态字。螺钉、层压边框、磨损及图标保持不动。','标牌版本|D · v02，英文|Meeting Room，中文|会议室','此处仅对会议室门牌做去字复核。票签和室内资料使用各自的来源文件。')
shot('1207 室内','Meeting_Day','Before_Meeting_Day','原版','本版',18.8,'会议桌前留出递送位置','座椅略收，保留搭在椅背的外套、桌上资料与杯子。新增样品放在屏幕下方的低柜，避免占用桌边。','桌面高度|0.75 m，桌前通道|1.154 m，目标订单|037','本轮保留原有桌椅。待游戏侧放置双杯订单，测试到达状态。')
shot('样品台','Detail_Day','','','',39,'看得见会议刚结束的痕迹','笔记本显示一组配色，色票展开在桌边，一杯外带饮品留在设备旁。陶器和切枝沿低柜分散放置。','陶器|B · C01 v04，外带杯|C · v03，基面|0.701 m','分包器皿和包装沿用原网格，色票和笔记本分别登记。')
shot('茶水间','Tea_Day','','','',22,'从会议室一侧看进茶水间','调整墙体、门框与止口，保留水槽、咖啡机和台面上使用过的杂物。','门口原宽|0.867 m，门口现宽|1.067 m，整间西移|0.56 m','门扇五金保留原尺寸。这里只测全开位置，茶水间开合过程另行复核。')
shot('吧台','TeaInside_Day','','','',24,'把西端留给交付','将两把高脚凳向窗口东侧收拢，保留西端的站立位置。落点朝向吧台，避免送餐员停在椅背后。','调整前末段|0.642 m，调整后末段|1.084 m，持袋试排|0.95 m','数值是沿末段中线计算的可容纳圆形包络直径，包括到达点。')
shot('带人候梯','LiftFit_Day','Lift_Day','净景','等身试摆',23,'在十二层的轿厢前等候','以 1.81 m 人模比较电梯门高、呼叫区及候梯距离。','位置|12F，西梯开口|1.362 m，站位|西梯外','本视角使用 A 座独立分块。')
shot('站台','14_Landing_Day','','','',0,'从岛式站台出发','06 号线站台两端均可上楼。沿楼梯前往付费区出口，进入商场接驳层。','来源|P14，站台标高|−12.24 m，目的地|A 座','沿用早期机位，以下地下区域按来源标注版本。')
shot('站厅','14_Concourse_Day','','','',0,'从闸机外接入商业区','站厅与商场之间没有地面绕行。站内闸机和大堂闸机是两套设施。','来源|P14，位置|公共站厅，标高|−6.12 m','使用站台楼梯与公共区域出口，实际刷卡权限待接入。')
shot('地道','15_Link_Day','','','',0,'从站厅进入商场','通过站厅南侧开口进入 B1。沿地砖和灯带往前，路径分散到内街和商场其他出口。','来源|P15，开口|4.86 m，标高|−6.12 m','接口保持原位，这里沿用 P15 的入口照片。')
shot('商场内街','16_Lane_Day','','','',22,'经过两侧的小店','从站厅穿过商场负一层。花店和书店的陈列退回铺内，中央留出行人与外送人员的交汇位置。','来源|P16，连续净宽|4.325 m，标高|−6.12 m','沿用 P16 的 B1 楼层和组件库。')
shot('地下候梯','15_Lift_Day','','','',0,'走到办公楼西梯','地下办公梯直达标准层。从这里上楼不经过首层闸机，首层路线可从上方切换。','来源|P15，起点|−6.12 m，终点|+46.80 m','相机在轿厢内切层，电梯运行尚未接入游戏。')
def inline(k):
 f=R/'Fit.png' if k=='Fit' else R/'Views'/(k+'.png')
 if k[:2].isdigit():
  f=R.parent/('Park_'+k[:2])/'Views'/(k[3:]+'.png')
  if not f.is_file():f=f.with_suffix('.jpg')
 if k=='Fit':return 'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode()
 data=BytesIO();Image.open(f).convert('RGB').save(data,'JPEG',quality=93,subsampling=0)
 return 'data:image/jpeg;base64,'+base64.b64encode(data.getvalue()).decode()
frames={k:inline(k) for v in spec for k in v[1:3] if k}
s=(R.parent/'Park_16/Review.template.html').read_text().replace('B1 两店复核','A 座玩家视角').replace('P16　•　B1','P17　•　A / 12F').replace('从内街走进花店与书店','从大堂到十二层的三个交付点').replace('set(behind&&i!==2?30:0)','set(behind&&left==="原版"?28:0)')
s=s[:s.index('const entries=')]+'const entries='+json.dumps(spec,ensure_ascii=False,indent=1)+';\n'+s[s.index('const el='):]
s=s.replace('<nav aria-label="复核位置"',"""<div class="row" style="padding-top:12px"><nav id="routebar" aria-label="选择路线" style="padding:0;max-width:100%"></nav><div class="control"><button id="prev">← 上一处</button><span id="step"></span><button id="next">下一处 →</button></div></div><nav aria-label="复核位置" """).replace('const entries=', 'const entries=')
s=s.replace('t===i)))','series[t]===i)))\n updateStep()')
s=s[:s.index('entries.forEach(')]+s[s.index("el('left').onclick"):]
s=s.replace('select(0)\n</script>',(R/'Source/paths.js').read_text()+'\n</script>').replace('</style>',"""#routebar button{font-weight:600}#tabs{gap:4px;padding:12px 0 15px}#tabs button{padding:4px 8px;border-color:transparent}#tabs button[aria-pressed=true]{background:#996237}#step{font:14px ui-monospace,monospace}button:disabled{opacity:.42;cursor:default}#stage img[hidden]{display:none}</style>""")
(R/'Review.template.html').write_text(s)
(R/'Review.html').write_text(s.replace('__FRAMES__',json.dumps(frames)))
print(len(spec),len(frames))
