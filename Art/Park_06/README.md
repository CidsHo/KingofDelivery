# P06 · A 座 12 层多租户走廊、1207 与茶水间

[进度](../Progress.md) · [分包复核与新任务](Next.md) · [门面 GLB](Parts/EastKit/README.md) · [剖切定位模型](Scenes/P06_Cutaway.blend) · [机位表](Cameras.csv)

本轮在 P05 的 12 层样段上保留 B 方案和东窗 1206，南廊两侧换成真正开洞的房间。沿用出梯面向南的走法，**送 036 先左转，送 037 先直走**。分叉到会议室的入口设在左侧，茶水间在右侧再向前一米。11 个机位均为 Blender Cycles 实际场景，视高 153 厘米，曝光固定。镜头和开灯时段用于场景评审。

![东廊，从 1208 望向 1206](Views/East_Day.jpg)

|位置|玩家视角|画面复查|
|---|---|---|
|候梯厅与东廊|[出梯分叉](Views/Turn_Day.jpg) · [白天](Views/East_Day.jpg) · [夜间](Views/East_Night.jpg) · [门面近看](Views/Tenants_Day.jpg)|1208 墨绿钢板、收件槽与磨旧的脚垫。1209 胡桃木竖肋和半透屏风。1210 浅石材、深色门套与样片。三间仍为闭门展示。|
|南廊|[白天](Views/South_Day.jpg) · [夜间](Views/South_Night.jpg) · [1207 门口](Views/Entry_Day.jpg) · [茶水间门口](Views/Break_Day.jpg)|用木色和青绿色区分两个入口。双语门牌旁单设机械状态条，状态仅为静态示意。公共照明独立。|
|1207 · 4 × 6 米|[进门](Views/Meeting_Day.jpg) · [会议桌](Views/Review_Day.jpg) · [回看入口](Views/Reverse_Day.jpg)|百叶后为室内绿植窗。1∶25 店铺模型、七色样卡、搭在椅背的衣服、便签和杯圈表现评审中途离席。靠门桌端保留空位。|
|共享茶水间 · 4 × 3 米|[全景](Views/Pantry_Day.jpg) · [咖啡机与水槽](Views/Coffee_Day.jpg)|收进吧台的高脚凳、备货纸杯、接水盘、撕开的茶袋与杯沿挂线。水迹留在接水盘与水槽周围。|

![1207](Views/Meeting_Day.jpg)
![共享茶水间](Views/Pantry_Day.jpg)

## 走带和门扇

以 [Routes.json](Routes.json) 中出梯点 (−1200,−2100,4680) 为原点计算沿线步行距离。数据表使用园区坐标与厘米。Blender 完整场景单位米。剖切模型从现场约 2,400 个物件中提取简化轮廓，XY 沿用园区米制，Z 减去 46.8 米，顶部压至 1.46 米。它只用于定位，不作碰撞或材质依据。

|去向|门心 XY，厘米|至门心|至本次检查终点|
|---|---|---:|---:|
|036 → 1206|(506,−2800)|26.06 m|26.46 m，踏入门内 40 cm|
|037 → 1207|(−1100,−3260)|12.60 m|14.67 m，桌前站位|
|共享茶水间|(−1300,−3360)|13.60 m|16.15 m，水槽站位|

- 以宽 60 厘米、离地 1.4～210 厘米的连续矩形走带，逐段筛查可见几何的三角面包围盒。[第一次检查](Checks/BeforeStool.csv)发现第二张高脚凳进入末段，收回 14 厘米并改站位后，[14 段复测](Checks/Routes.csv)均无候选重叠。走带按每条路线分别计数，包含共享段。
- [两扇门实测](Checks/Sweep.csv)采用门轴附近已求值的网格，间隔 2° 做三角面相交检查。1207 从 0° 到 96° 共 49 次，茶水间从 0° 到 164° 共 83 次，均未检出与所查周围表面相交。Candidates 为相交对数。Clear600 只测跨门心前后各 61 厘米、宽 60 厘米的短段，两扇在 82° 样本首次清空。茶水间[独立复查](Parts/PantrySwing.md)延伸至室内 115 厘米，86° 首次通过。闭门时门框与门扇沿进深仍差 12.5 毫米。
- [037 试放](Parts/Handoff.md)在加完陈设的独立会议室中分别验证原纸袋和双杯托。最近点距桌前沿 9.49 和 11.60 厘米。合层后换算底心 (−908.8,−3345,4755)，朝向 −X。样片留空，方便后续切单。
- 本轮检查覆盖静态样段。尚未验证连续开门、玩家持物、角色胶囊、UE 导航、真实曝光及帧时间。首层和 12F 分场景。P1 两组的简化门扇与本批完整房门分开记录。

## 替换与复拍

[东廊](Parts/East.md) · [评审会](Parts/Meeting.md) · [茶水间](Parts/Pantry.md)可按集合单独修改。门面轻量版共 9,028 三角面，使用内嵌色板，省去部分程序纹理。保留原墙、玻璃、门号和读卡器，先关原装饰，再装 GLB。新增[导视样稿](Strings.json)是可编辑文字层，沿用 B01 的原门牌仍由主表和图层维护。临时文案待校对，变更字符时检查字体子集覆盖。

[曲线](P06_CurveTable.csv)沿用 P05 时钟，增加 A12_1207 和 A12_Pantry。共 14 个分区。10:00、18:15、21:30 与白天分别关闭两个房间的[绑定记录](Checks/Lights.csv)均已检查。Blender 以帧号表示分钟，选择名为 CTRL 加分区名的控制对象，override 为 −1 跟随时间，0 关灯，1 全亮。21:30 关闭 1207、1208、1209，保留 1206、1210、茶水间与公共照明。楼层与城市共用试验曲线，营业规则待定。

**打开源包**　解压云端 KOD_P06_Sources.zip，直接打开 KingofDelivery/Park_06/Scenes/P06_A12.blend，选择 P06 开头的相机。离线评审页可独立打开。仓库保留精简定位模型、门面、照片、脚本和检查表。云端另附整层与三份重建输入。

在 Park_06 工作副本内执行。重建和复检会更新同名输出。Blender 4.3.2，复拍使用 Intel OIDN 2.3.3 的 oidnDenoise，在 PATH 或环境变量 OIDN_BIN 填入程序路径。独立评审页只需 Python 3，默认读取仓库 JPG 或云端 PNG。

~~~sh
python3 review.py P06_Review.html
python3 clock_profile.py --check
blender -b -t 4 ../Park_05/Scenes/P05_Floor.blend --python-exit-code 1 -P build.py -P check.py
blender -b -t 2 Scenes/P06_A12.blend --python-exit-code 1 -P inspect_floor.py
blender -b -t 4 Scenes/P06_A12.blend --python-exit-code 1 -P render.py -- East,Day,74,6 Meeting,Day,78,7 Pantry,Day,78,7 South,Day,68,5 Turn,Day,66,5 Review,Day,71,5 Coffee,Day,71,5 Tenants,Day,66,5 Entry,Day,69,7 Break,Day,64,5 Reverse,Day,64,5 East,Night,63,4 South,Night,63,4
~~~

[门厅几何](Scenes/OF_013_Geometry.blend)给 A 组在首层复拍使用，[检查表](Checks/Lobby.json)与[交接要求](Next.md)单列。该文件和 12F 场景没有相互引用。
