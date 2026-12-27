# A 座首层 · 闸机与候梯动线

A_OF012 第三轮主制 · A_OF013_v01 · 2026-12-28 · 基准 44c83cff · Blender 4.3.2

[完整场景](Source/A_OF013_v01.blend) · [可编辑分件库](Source/A_OF013_v01_Kit.blend) · [离线评审](Review.html) · [资产清单](Checks/Catalog.csv) · [复核摘要](Checks/Audit.json)

![入口日景](Previews/A_OF013_v01_Entry_Day.jpg)

下载整目录后双击 Review.html 切换画面或拖动角度。三条通道均可独立开启。中央通道全开保留 P06 原宽，闭合和 45° 时均阻挡直径 60 cm 的直行走带。西梯保留原层显、呼梯按钮与门框，门后已贯通。东梯维持关闭。

## 153 cm 视高

|位置|日间全开|夜间全开|其他状态|
|---|---|---|---|
|内街入口|[日](Previews/A_OF013_v01_Door_Day.jpg)|[夜](Previews/A_OF013_v01_Door_Night.jpg)|可拆内街接缝|
|入口望向大堂|[日](Previews/A_OF013_v01_Entry_Day.jpg)|[夜](Previews/A_OF013_v01_Entry_Night.jpg)|[P06 原件](Previews/A_OF013_v01_Entry_Ref.jpg)|
|闸机|[日](Previews/A_OF013_v01_Gates_Day.jpg)|[夜](Previews/A_OF013_v01_Gates_Night.jpg)|[关闭](Previews/A_OF013_v01_Gates_Closed.jpg) · [半开](Previews/A_OF013_v01_Gates_Half.jpg) · [读卡器](Previews/A_OF013_v01_Scan_Day.jpg)|
|候梯|[日](Previews/A_OF013_v01_Lift_Day.jpg)|[夜](Previews/A_OF013_v01_Lift_Night.jpg)|[P06 原件](Previews/A_OF013_v01_Lift_Ref.jpg) · [座椅](Previews/A_OF013_v01_Seat_Day.jpg)|
|西梯|[入轿厢](Previews/A_OF013_v01_West_Day.jpg)|—|[关门](Previews/A_OF013_v01_West_Closed.jpg)|

[相机](Checks/Cameras.csv)中的 Door、Entry、Lift 对齐 [P02](Checks/Ref_Lobby.csv)。座椅特写由 render.py 临时将 Seat.002 移至 (11.18, 9.23, 1.53) m，朝向 (12, 11.63, 0.60)，26 mm，避开隔墙。接入完整内街时移除 06 Street seam 集合并重新检查室外光，原 90 预览集合已移除。场景用米，+Y 向北、+Z 向上。转园区坐标加 (−19, −36, 0) m，仅加一次。

## 操作与验收

在对象自定义属性中设置 CTRL West、CTRL Centre、CTRL East 的 Open（0 闭合、0.5 半开、1 全开）。左臂绕本地 Z 正转、右臂反转，各 90°。读卡状态灯为演示，达到 78% 时切换。P13 lift Street 的 Open 单独驱动两层门。CTRL Public 的 Night 切换日夜，Power 控制供电。[照明表](Checks/Lights.csv)记录 27 盏灯的三组值，公共灯昼夜同功率。断电验证限灯对象，发光材质与环境光另计。

|[逐度检查](Checks/GateSweep.csv) · cm|0°|45°|90°|首次满足直径 60 cm|
|---|---:|---:|---:|---:|
|西、东|2.00|33.66|119.10|61°|
|中央|2.00|40.84|143.60|56°|

闭合由两侧玻璃摆臂、安全边及顶条阻断。初动时端角先接近，三道最小间隙分别为 1.83、1.86、1.83 cm。全开中央[左右限位](Checks/Components.csv)为 Swing pivot.003 与 .004，X 628.2 至 771.8 cm。夹具间 143.67、玻璃间 144.10、遮檐间 155.80、读卡面间 156.10、NFC 间 157.60 cm。建议游戏在全开且授权后放行。

取求值后包围盒的世界投影，门框分段处理。静态障碍取高 0.8 至 220 cm，沿轴在边界、中点和等距截面复核。含[三姿态包围盒](Checks/Footprints.json)。全开时 [X 700 主轴](Checks/Axis.csv) 2460 截面，扣除半径 30 cm 后单侧至少余 41.8 cm。由 (700,1500) 向西 [146 cm](Checks/Link.csv)，每厘米取样，轴线最近障碍 90.8 cm。转北 [238 cm](Checks/Board.csv) 到轿厢，384 截面单侧余量至少 38.85 cm。合计 3.84 m。仅验证几何包络，未做引擎碰撞、动态挤压或双杯托测试。A11 独立复核目录保留。

### 共享尺寸与 P13

|对象|基准|本次|涉及接口|
|---|---|---|---|
|中央闸机|[P06](Checks/Ref_Lobby.json) 143.60 cm|全开 143.60 cm|原转轴不动|
|双梯中心|园区 X −1346、−1054 cm|本地 X 554、846 cm，Y 1600 cm|保留门位，西侧移除背板|
|西梯厅门、轿门|[P13](Checks/Ref_Lift.csv) 闭、半、开 2.4 / 691.4 / 1377 mm|[实测](Checks/Lift.csv)两层均一致|门平面北偏 158、223 mm，扇间全开 1380.4 mm，门框限宽|
|上行端点|[P13 行程](../../../Park_13/Checks/Journeys.csv) X −13.46、Y −18.62 m|首层 Z 0，办公层 Z 46.8 m 仅比表|两端共 12 项对照|

无共享尺寸变更。西梯为首层对接样件。整合时只保留一套门与轿厢，使用 P13 行程逻辑，勿叠入原背板。门槛与轿厢地面高约 4 mm，需在引擎复测跨缝。办公层、升降动画、权限与导航由整合侧接入。

## 资源清单

[34 个放置点](Checks/Assembly.csv)按闭合姿态列本地厘米坐标与 Z 轴角度。FBX 为独立静态件，UV0 投影贴图，A13Slot_ 材质槽按清单重接。完整节点与驱动以主场景为准。分件库供追加，勿整库叠放。逐件回导核对尺寸误差小于 0.002 cm、三角面、材质槽数、原点和 UV，13 件通过。

|资产与路径|XYZ cm|安装基准与替换范围|三角面 / 槽|
|---|---|---|---|
|[SM_KOD_A13_Pedestal_v01](FBX/SM_KOD_A13_Pedestal_v01.fbx)|27.4 × 127.8 × 97.55|机身落地|4332 / 6|
|[SM_KOD_A13_Reader_v01](FBX/SM_KOD_A13_Reader_v01.fbx)|15.2 × 13.3 × 53.45|立柱底|1696 / 5|
|[SM_KOD_A13_NFCPad_v01](FBX/SM_KOD_A13_NFCPad_v01.fbx)|13.4 × 23.5 × 1.7|上下行感应板，反向转 180°|864 / 3|
|[SM_KOD_A13_StandardPaddle_L_v01](FBX/SM_KOD_A13_StandardPaddle_L_v01.fbx)|60.35 × 1.43 × 71.3|侧道转轴，左右分件|2444 / 4|
|[SM_KOD_A13_StandardPaddle_R_v01](FBX/SM_KOD_A13_StandardPaddle_R_v01.fbx)|60.35 × 1.43 × 71.3|侧道转轴，左右分件|2444 / 4|
|[SM_KOD_A13_WidePaddle_L_v01](FBX/SM_KOD_A13_WidePaddle_L_v01.fbx)|72.6 × 1.43 × 71.3|中道转轴，左右分件|2444 / 4|
|[SM_KOD_A13_WidePaddle_R_v01](FBX/SM_KOD_A13_WidePaddle_R_v01.fbx)|72.6 × 1.43 × 71.3|中道转轴，左右分件|2444 / 4|
|[SM_KOD_A13_LiftLeaf_v01](FBX/SM_KOD_A13_LiftLeaf_v01.fbx)|69.0 × 3.8 × 221.8|门扇中心，沿 X 移动|188 / 1|
|[SM_KOD_A13_Return_v01](FBX/SM_KOD_A13_Return_v01.fbx)|7.15 × 20.0 × 223.4|门侧落地|188 / 1|
|[SM_KOD_A13_Cab_v01](FBX/SM_KOD_A13_Cab_v01.fbx)|226.0 × 226.0 × 246.6|轿厢地心|6204 / 7|
|[SM_KOD_A13_Bridge_v01](FBX/SM_KOD_A13_Bridge_v01.fbx)|143.0 × 27.0 × 5.05|门槛中线|564 / 2|
|[SM_KOD_A13_Bench_v01](FBX/SM_KOD_A13_Bench_v01.fbx)|163.5 × 87.8 × 88.4|入口座基|1128 / 3|
|[SM_KOD_A13_BenchLong_v01](FBX/SM_KOD_A13_BenchLong_v01.fbx)|201.3 × 87.0 × 88.4|候梯座基|1128 / 3|

## 来源与复现

原件来自项目 [P06 大堂](../../../Park_06/Scenes/OF_013_Geometry.blend)，保留项目原作者与许可范围。本轮新增几何、脚本与程序材质由 A 组主制制作。沿用原包内嵌资源，未新增第三方美术、外部贴图或字体。P06 精简的高分辨率饰面未恢复。木饰面等以程序纹理补足，最终贴图由整合版统一。Blender、OIDN、NumPy、Pillow 和 ImageMagick 仅用于生产，未随包分发。

以下命令在本目录的副本中执行，会重建同名文件。离线使用成品无需运行。重建需另取上述 P06 原件。两张 Ref 由 before.py 从原件同机位渲染。其他图名按预览文件去掉前缀和后缀传给 render.py，后四张 Gates_Night、Gates_Half、West_Closed、Seat_Day 用 SIZE=80 SPP=6。

```bash
mkdir -p /tmp/a13/full
base=../../../Park_06/Scenes/OF_013_Geometry.blend
blender -b "$base" --python-exit-code 1 -P Source/create.py
for s in measure export; do blender -b Source/A_OF013_v01.blend --python-exit-code 1 -P Source/$s.py; done
blender -b --python-exit-code 1 -P Source/kit.py
python Source/audit.py
blender -b "$base" --python-exit-code 1 -P Source/before.py
OUT=/tmp/a13/full/ SIZE=95 SPP=9 blender -b Source/A_OF013_v01.blend --python-exit-code 1 -P Source/render.py -- Entry_Day
python Source/denoise.py /tmp/a13/full/Entry_Day.png
convert /tmp/a13/full/Entry_Day_Clean.png -sampling-factor 4:4:4 -quality 96 Previews/A_OF013_v01_Entry_Day.jpg
```

## P15 到达复核 · 507d73fe

[轿厢向外](Previews/A_OF013_v01_Arrive_Day.jpg) · [反向出闸](Previews/A_OF013_v01_Exit_Day.jpg) · [井位检查](Checks/Arrival.csv) · [反向截面](Checks/Reverse.csv)

[Paths.csv](../../../Park_15/Checks/Paths.csv) 的 [16 个节点](Checks/Ref_P15.csv)覆盖 B1 Metro、B2 Blue、B3 Ochre 与首层 South。地下停层分别为 −612、−972、−1332 cm。各层从南侧进梯，开放轿厢与办公层井位同为园区 (−1346,−1862) cm，平面偏差为零。原三条地下路线直达办公层，保留其目的地。首层停靠另按逆向核查，向南 238 cm、向东 146 cm，再沿 X −1200 cm 南行出闸。三段全开均可容纳直径 60 cm 走带，闭合时须先授权开闸。整合侧需接入出向触发，不可只监听入口。地下层与办公层仅核对表内接口，未在大堂重建。

运行 python Source/arrival.py 复查。补拍时在 render.py 前加入 -P Source/reverse.py，镜头参数用 -- Arrive_Day Exit_Day。两机位视高均为 153 cm。
