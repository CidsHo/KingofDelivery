# A 座首层 OF_013 · 近景细化版

A_OF012 第三轮主制补版　|　2026-12-28　|　A_OF013_v02　|　Blender 4.3.2

[整厅场景](Source/A_OF013_v02.blend)　·　[独立资产库](Source/A_OF013_v02_Kit.blend)　·　[同机位对照](Review.html)　·　[资源清单](Checks/Catalog.csv)　·　[放置表](Checks/Assembly.csv)

![读卡器近景](Previews/A_OF013_v02_Scan_Day.jpg)

沿用仓库 0fcd4e0e 的 [任务卡](../TASK.md)、P06、P13 与 P15 接口。基于 f65ddf86 的 [v01 主场景](../A_OF013_v01/Source/A_OF013_v01.blend) 继续细化。旧版和并行复核成果均保留。整厅请在两个版本中选一套装入，避免重叠。

### 先看这三处

- **识别与通行**　前后曲率不同的壳体、收腰立柱、分层镜片和红外窗取代原箱体。机号 01 至 04 随各自读头拆分。玻璃上有五条独立弧带与渐变点列，夹具和轴套随门转动。NFC 感应面独立。
- **等候区**　入口亚麻双座和候梯皮质三座分开建模。靠背压槽、边缘滚条和坐面低点由网格成形。抱枕有不同倾角、饱满度和褶皱，两本错位刊物单独拆件。四张长椅不再共用同一套陈设。
- **背景与轿厢**　树冠增加枝梢小叶。盆栽按不同张角、叶脉、卷边和下垂量生成，保留原摆位。前台加入釉面花器、果枝和访客托盘。西梯内有圆管转角、环形灯槽、拼接壁板与按钮组，原楼层显示和外呼按钮保留。

![三座软包](Previews/A_OF013_v02_Seat_Day.jpg)

### 同机位预览

下载整目录后打开 Review.html。左右拖动分界线，或单独查看一版。Before 内为 v01 原渲染。两版同机位、同视高 153 cm，渲染采样、图像尺寸和色调映射有差异。对比图同时反映形体与材质变化。

|机位|日间|夜间或其他状态|
|---|---|---|
|入口|[日景](Previews/A_OF013_v02_Entry_Day.jpg)|[夜景](Previews/A_OF013_v02_Entry_Night.jpg)|
|闸机|[全开](Previews/A_OF013_v02_Gates_Day.jpg)|[夜景](Previews/A_OF013_v02_Gates_Night.jpg) · [闭合](Previews/A_OF013_v02_Gates_Closed.jpg)|
|候梯|[双梯](Previews/A_OF013_v02_Lift_Day.jpg)|[夜景](Previews/A_OF013_v02_Lift_Night.jpg) · [反向出闸](Previews/A_OF013_v02_Exit_Day.jpg)|
|近景|[读卡器](Previews/A_OF013_v02_Scan_Day.jpg)|[座椅](Previews/A_OF013_v02_Seat_Day.jpg)|

### 装配与控制

场景以米为单位，+Y 指北，+Z 向上。转换到园区空间时整体加 (−19, −36, 0) m。入口、闸机和电梯均沿用既有轴位。插入真实内街时隐藏或移除 06 Street seam 接缝集合，避免重复照明。整合 P13 时仅保留一套轿厢和双层门，保留开口，勿补回背板。

|对象自定义属性|操作|
|---|---|
|CTRL West、CTRL Centre、CTRL East 的 Open|0 闭合，0.5 半开，1 全开。左右摆臂绕本地 Z 分别旋转 +90°、−90°。灯色在 0.78 切换，仅示意状态。|
|P13 lift Street 的 Open|0 至 1 同步厅门、轿门。东梯保持关闭。|
|CTRL Public 的 Night 和 Power|Night 为 0 日间、1 夜间。Power 控制公共照明供电。[灯表](Checks/Lights.csv)含三组功率记录，独立发光材质另计。|

### 尺寸与核验

[复核汇总](Checks/Audit.json)　·　[分件净距](Checks/Components.csv)　·　[三通道逐度测量](Checks/GateSweep.csv)　·　[双层门](Checks/Lift.csv)　·　[反向截面](Checks/Reverse.csv)

|对象|v01 基准|v02 实测|说明|
|---|---:|---:|---|
|中央通道全开|143.60 cm|143.60 cm|瓶颈为两侧原轴位，X 628.20、771.80 cm|
|夹具 / 遮檐|143.67 / 155.80 cm|143.67 / 155.80 cm|外缘不侵入轴位净宽|
|两侧通道全开|119.10 cm|119.10 cm|闭合约 2 cm，45° 约 33.66 cm|
|西梯双层门全开|1377 mm|1377 mm|门框限宽。闭合 2.4 mm，半开 691.4 mm|
|双梯园区 X|−1346 / −1054 cm|−1346 / −1054 cm|保留井位和候梯侧|
|短座 / 长座宽|163.5 / 201.3 cm|162.92 / 200.72 cm|分段留缝，安装原点保持，长宽均在原平面范围内|

闭合由玻璃、安全边及顶条阻挡。中央 45° 为 40.84 cm。以直径 60 cm 的轴向走带测试，中央 56°、侧道 61° 首次满足，实际建议全开且授权后再通行。按求值后包围盒在端点、中点和等距截面检查。静态障碍取离地 0.8 至 220 cm，门框按构件分段。主轴扣除 30 cm 半径后单边至少余 41.8 cm，登梯段至少余 38.85 cm。

[西梯反向路线](Checks/Arrival.csv)按 P15 的 B1 Metro、B2 Blue、B3 Ochre、首层 South 比对井位，轿厢园区 XY 为 (−1346, −1862) cm。反向从轿厢向南 238 cm，再向东 146 cm，随后向南出闸。首层有实物模型，地下与办公层仅作数据比对。未在游戏引擎验证导航、碰撞、升降、授权或双杯托。

### 资源清单

22 个资产、42 条闭合态装配记录。场景保留单件与材质节点，资产库提供可追加的合并网格，FBX 按各自安装原点导出。读头 01 文件名为 Reader，其他为 Reader02 至 Reader04。灯带槽接入后需按机位绑定信号。坐垫、靠枕、刊物用各自造型，靠枕姿态和刊物斜角已烘入网格。树木、花器、托盘以及固定装饰保留在场景中。

另已[逐顶点比对资产库和回导版](Checks/Normals.csv)，22 项均保留自定义法线。各文件均回导核对尺寸误差小于 0.002 cm、三角面数、材质槽数、原点和 UV0。使用投影 UV0、分离法线与 A13Slot_ 材质槽。完整材质和驱动以主场景为准。近景版的软包与轿厢面数增加明显，远景可继续使用 v01。尚无自动 LOD、第二套光照 UV、引擎专用碰撞或烘焙 PBR 贴图包。

|资产及相对路径|XYZ 外包 cm|旧版三角面|本版三角面|槽数|安装位置|
|---|---|---:|---:|---:|---|
|[SM_KOD_A13_Pedestal_v02](FBX/SM_KOD_A13_Pedestal_v02.fbx)|27.4 / 127.87 / 97.55|4332|12716|8|机身落地|
|[SM_KOD_A13_Reader_v02](FBX/SM_KOD_A13_Reader_v02.fbx)|15.2 / 12.55 / 53.03|1696|10224|9|支架脚|
|[SM_KOD_A13_NFCPad_v02](FBX/SM_KOD_A13_NFCPad_v02.fbx)|13.4 / 23.5 / 1.76|864|3040|6|感应面底座|
|[SM_KOD_A13_Reader02_v02](FBX/SM_KOD_A13_Reader02_v02.fbx)|15.2 / 12.55 / 53.03|—|10272|9|支架脚|
|[SM_KOD_A13_Reader03_v02](FBX/SM_KOD_A13_Reader03_v02.fbx)|15.2 / 12.55 / 53.03|—|10272|9|支架脚|
|[SM_KOD_A13_Reader04_v02](FBX/SM_KOD_A13_Reader04_v02.fbx)|15.2 / 12.55 / 53.03|—|10256|9|支架脚|
|[SM_KOD_A13_StandardPaddle_L_v02](FBX/SM_KOD_A13_StandardPaddle_L_v02.fbx)|60.35 / 1.4 / 71.3|2444|4020|7|侧道地面转轴|
|[SM_KOD_A13_StandardPaddle_R_v02](FBX/SM_KOD_A13_StandardPaddle_R_v02.fbx)|60.35 / 1.4 / 71.3|2444|4020|7|侧道地面转轴|
|[SM_KOD_A13_WidePaddle_L_v02](FBX/SM_KOD_A13_WidePaddle_L_v02.fbx)|72.6 / 1.4 / 71.3|2444|4020|7|中道地面转轴|
|[SM_KOD_A13_WidePaddle_R_v02](FBX/SM_KOD_A13_WidePaddle_R_v02.fbx)|72.6 / 1.4 / 71.3|2444|4020|7|中道地面转轴|
|[SM_KOD_A13_LiftLeaf_v02](FBX/SM_KOD_A13_LiftLeaf_v02.fbx)|69.0 / 3.8 / 221.8|188|588|1|门板中心|
|[SM_KOD_A13_Return_v02](FBX/SM_KOD_A13_Return_v02.fbx)|7.15 / 20.0 / 223.4|188|588|1|门侧落地|
|[SM_KOD_A13_Cab_v02](FBX/SM_KOD_A13_Cab_v02.fbx)|226.0 / 226.0 / 246.6|6204|21496|14|轿厢地心|
|[SM_KOD_A13_Bridge_v02](FBX/SM_KOD_A13_Bridge_v02.fbx)|143.0 / 27.0 / 5.05|564|564|2|门槛中线|
|[SM_KOD_A13_Bench_v02](FBX/SM_KOD_A13_Bench_v02.fbx)|162.92 / 87.34 / 89.03|1128|29388|5|椅座地心|
|[SM_KOD_A13_BenchLong_v02](FBX/SM_KOD_A13_BenchLong_v02.fbx)|200.72 / 86.54 / 89.04|1128|42884|7|椅座地心|
|[SM_KOD_A13_Throw1_v02](FBX/SM_KOD_A13_Throw1_v02.fbx)|49.91 / 31.12 / 45.07|—|3836|2|外包中心|
|[SM_KOD_A13_Throw2_v02](FBX/SM_KOD_A13_Throw2_v02.fbx)|49.91 / 30.77 / 44.92|—|3836|2|外包中心|
|[SM_KOD_A13_Throw3_v02](FBX/SM_KOD_A13_Throw3_v02.fbx)|49.74 / 30.89 / 44.55|—|3836|2|外包中心|
|[SM_KOD_A13_Throw4_v02](FBX/SM_KOD_A13_Throw4_v02.fbx)|40.71 / 24.05 / 26.44|—|3836|1|外包中心|
|[SM_KOD_A13_Print1_v02](FBX/SM_KOD_A13_Print1_v02.fbx)|31.16 / 34.59 / 2.68|—|2416|4|刊物中心|
|[SM_KOD_A13_Print2_v02](FBX/SM_KOD_A13_Print2_v02.fbx)|27.38 / 31.66 / 2.68|—|2416|4|刊物中心|

### 制作与复现

项目自有 P06、P13、P15 素材及 v01 制作内容沿用原作者和项目许可。本轮新增模型、程序纹理与脚本由 A 组主制制作，未引入第三方美术、字体或外链贴图。主场景使用内嵌图像和节点。Blender、Python、NumPy、OIDN、Pillow 与 ImageMagick 仅为生产工具，不随包分发。

以下操作在交付目录副本执行，会重建同名文件。单独使用本版成品无需 v01，脚本重建需在同级保留 v01 整厅源文件。生成的 .Library.blend 为构建中间文件，资产库写入后由 kit.py 清理。尺寸变化详见 Catalog.csv。闸机底座含弧面前板总深 127.87 cm，较旧版增加 0.07 cm。夹具螺帽收在原轮廓内，摆臂最大厚度从 1.43 cm 减至 1.395 cm。轴位和通行侧限界不变。

```bash
set -e
scene=Source/A_OF013_v02.blend
blender -b ../A_OF013_v01/Source/A_OF013_v01.blend --python-exit-code 1 -P Source/refine.py
for s in measure export; do blender -b "$scene" --python-exit-code 1 -P Source/$s.py; done
blender -b --python-exit-code 1 -P Source/kit.py
python Source/audit.py
python Source/arrival.py
blender -b Source/A_OF013_v02_Kit.blend --python-exit-code 1 -P Source/verify.py
mkdir -p renders
OUT="$PWD/renders/" SIZE=95 SPP=10 blender -b "$scene" --python-exit-code 1 -P Source/render.py -- Scan_Day Seat_Day
OUT="$PWD/renders/" SIZE=88 SPP=7 blender -b "$scene" --python-exit-code 1 -P Source/render.py -- Entry_Day Lift_Day Gates_Day
OUT="$PWD/renders/" SIZE=96 SPP=9 blender -b "$scene" --python-exit-code 1 -P Source/render.py -- Gates_Closed
OUT="$PWD/renders/" SIZE=80 SPP=6 blender -b "$scene" --python-exit-code 1 -P Source/render.py -- Entry_Night Lift_Night Gates_Night Exit_Day
for shot in Scan_Day Seat_Day Entry_Day Lift_Day Gates_Day Gates_Closed Entry_Night Lift_Night Gates_Night Exit_Day; do
  python Source/denoise.py "renders/$shot.png"
  convert "renders/${shot}_Clean.png" -sampling-factor 4:4:4 -quality 97 "Previews/A_OF013_v02_$shot.jpg"
done
```

预览用于近景审美和同机位对照。最终玻璃丝印及夹具以闭闸图和源文件为准，其余全开图沿用同轮丝印调整前的渲染，玻璃折至机身侧面。
