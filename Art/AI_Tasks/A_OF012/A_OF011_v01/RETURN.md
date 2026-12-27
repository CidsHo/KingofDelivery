# A · OF_011 标准走廊与双语导视

**第二轮 P1 · 2026-12-27 · 待验收**　基准提交 b6792e1d，接收记录 f0e5decb。沿用 P0、B01、P04.B1 和 P05.1。首轮场景未改动。

[离线评审页](Review.html)（下载整个目录后打开）　·　[12F 可编辑试拼](Source/A_OF011_v01.blend)　·　[走廊独立源件](Source/A_OF011_v01_Spine.blend)　·　[首层复核样段](Source/A_OF011_v01_LobbyStudy.blend)

## 01　先看 1206 开门

|0°|45°|90°|
|---|---|---|
|![闭门](Previews/A_OF011_v01_FrontClosed.jpg)|![半开](Previews/A_OF011_v01_FrontHalf.jpg)|![全开](Previews/A_OF011_v01_Front.jpg)|
|[P04 Door 原视角](Previews/A_OF011_v01_Closed.jpg)|[P04 Door 原视角](Previews/A_OF011_v01_Half.jpg)|[P04 Door 原视角](Previews/A_OF011_v01_Open.jpg)|

![三门把手扫掠](Previews/A_OF011_v01_Sweep.svg)

**建议保留向室内开门，并在放行前检查实际张角。** 沿指定路径，闭门和 45° 均阻挡通行圆。90° 时三条路线均可深入门内 40 cm。最窄处扣除半径后剩约 10.05 cm。此结论只适用于当前模型、路线与直径 60 cm 的圆。

|门|门心 XY，cm|铰链 XY，cm|门扇最小间隙|把手最小间隙|
|---|---|---|---:|---:|
|1206|506, −2800|461.4, −2797|0.40 cm|5.21 cm|
|1207|−1100, −3260|−1093, −3215.4|0.28 cm|5.11 cm|
|茶水间|−1300, −3360|−1307, −3404.6|0.28 cm|5.11 cm|

打开 12F 试拼文件，选中 Pivot Studio、Pivot Meeting 或 Pivot Pantry，修改自定义属性 angle（0～90°）。门扇与走廊侧把手跟随同一轴，室内侧五金未建。1206 默认 90°，另两扇默认 0°。[逐度数据](Checks/Sweep.csv) 记录 273 组间距与把手中心。[分段结果](Checks/Routes.csv) 包含未通过的角度。

从已求值几何提取离地 1.4～210 cm 范围内各相连部件的世界包围盒，投影为固定障碍。门扇和把手分别取闭门包围矩形，绕铰链按 1° 采样。每条中心线用连续线段到障碍的最小距离减 30 cm。小间隙需复核碰撞简模和安装误差。未验证角度采样之间的连续碰撞、携物包络、NPC、UE 导航和性能。

## 02　路线和导视

[俯视图](Previews/A_OF011_v01_Plan.svg)　·　[出梯](Previews/A_OF011_v01_Exit.jpg)　·　[首轮 Eye 2 转到园区坐标](Previews/A_OF011_v01_Original.jpg)　·　[厅南口](Previews/A_OF011_v01_South.jpg)　·　[北向回望](Previews/A_OF011_v01_North.jpg)

![出梯方向](Previews/A_OF011_v01_Fork.jpg)

- P04 取 +Y 为北，12F 地坪 Z=4680 cm。出梯 (−1200,−2100) 朝南 8 m，在 (−1200,−2900) 左转向东。再走 17.06 m，沿 [东廊](Previews/A_OF011_v01_East.jpg) 至 (506,−2900)，在 [东窗](Previews/A_OF011_v01_Corner.jpg) 左转 1 m 至工作室。合计 26.06 m。厅内旧 1206 门位已停用。南口是办公走廊接口，不标消防出口。
- 去 [1207](Previews/A_OF011_v01_Approach.jpg) 在第一处分叉直行。保留 [闭门](Previews/A_OF011_v01_Read.jpg)、[开门](Previews/A_OF011_v01_Meeting.jpg) 及 [茶水间](Previews/A_OF011_v01_Pantry.jpg) 视角。门牌中心在东墙门心以北 69 cm、离地 158 cm，朝 −X。西侧共墙只有一套墙、框、扇、把手。门后仅做接件净空，茶水间家具、会议室内装不随本轮交付。
- 朝南看左转去工作室，直行去会议室。面东看再左转进工作室。方向与 D 组任务卡核对，图形为 A 组临时试排，待 D 正式校样。远处优先看箭头和房号，中英小字需走近确认。
- [首层闸机](Previews/A_OF011_v01_Gate.jpg) · [候梯复拍](Previews/A_OF011_v01_Wait.jpg) · [候梯点](Previews/A_OF011_v01_Stop.jpg)。仓库 P02 说明完整 OF_013.blend 在另发源件包中。本次另建可编辑构图样段，沿用 P02 镜头、闸机中线和 143.6 cm 净宽。首层西南角 (−1900,−3600)，双梯轴 X=−1346、−1054，Y=−2000，候梯点 (−1200,−2100)。材质、灯具、闸机外形按项目参考试排，仍需在完整大堂复核。样段不作为新增正式模块导出。

## 03　21:30 试灯

|1206 亮灯|仅 1206 熄灯|
|---|---|
|![亮灯](Previews/A_OF011_v01_Night.jpg)|![熄灯](Previews/A_OF011_v01_Off.jpg)|

[公共东廊](Previews/A_OF011_v01_NightEast.jpg) · [开关读数](Checks/Light.csv) · [画面取样](Checks/Night.csv)

保持 AgX、−0.56 EV、Door 机位和门开 90°。帧 1290，CTRL A12_1206 的 override 从 −1 改为 0。轻量 Kit 中 1206 的 3 路归零，A12_Hall 的 18 路未变。两种状态共 42 项与 P05 Kit.csv 相符。门后取样均值从 48.90 降至 11.91，门牌从 69.84 到 69.57，公共墙面从 160.40 到 159.95。数值是降噪后 JPG 的 0～255 编码 RGB 加权均值，不是照度。门禁小灯跟随租户关闭，工作室内把手和桌边辨识度有限。建议整合时确认门禁是否应单独供电。时间值仅供预览。

## 04　可编辑资产与复用

|文件|用途|
|---|---|
|[新增件](Checks/Catalog.csv) · [FBX](FBX/)|30 个 SM_KOD_A11_ 分件，列出厘米包围盒、三角面、槽数、回导误差和结果。Blender 4.3.2 回导核对原点、尺寸、UV0、三角面和槽数，30 件通过。Face 为单面可换图平面，局部朝 −Y。|
|[复用表](Checks/Reuse.csv) · [装配表](Checks/Layout.csv)|P1 差异共 49 种、103 次放置，含 9 种 A12、10 种 A11 P0。未重复上传旧 FBX。Z 相对楼层，带 Parent 的记录为铰链局部坐标。|
|[楼层机位](Checks/Cameras.csv) · [首层机位](Checks/Ground.csv)|坐标单位 cm，镜头 mm，楼层表的目标点取视线前方 100 cm。P0 的 101、111、121、131 帧在独立走廊文件切换，合模时间轴留给 P05。|
|[绑定记录](Bindings.json) · [透明图层](Textures/)|7 套版面，16 张 sRGB PNG，Alpha 透明。编号、文案和图形按需分层。底板、房号和中英文字独立维护。|
|[重开检查](Checks/Reload.json) · [几何快照](Checks/Geometry.json)|三个文件重开无缺图，走廊平铺 16 格，控制器、铰链和门槛复核通过。|

**B01 与 N01。** 在两份楼层文件中选择 B01 | Layer controls，B01_Text 控制中英文字，B01_Data 控制房号与层显。都设 0 可保留图形，隐藏对应 Face 可查看纯底板。中英名称与编号从 [Strings.csv](Source/Copy/Strings.csv)、[Data.json](Source/Copy/Data.json) 生成，尺寸及字体见绑定记录。独立 PNG 可替换。1208～1210 仍是 P04 的试装数据，未扩为本轮租户资产。基础材质为 Blender 节点，FBX 不保留完整节点和驱动，UE 需按绑定表复建。无新增法线贴图。

**接口变化。** 走廊局部原点折合园区 (−1300,−3610,4680)，无旋转。净宽 200、长 800、高 300。西侧由南至北 150、200 门洞、200、200、50。东侧 50、200、200 门洞、160，北侧余 190 接东廊，另计门槛深 10。北口净宽 180、高 220。门槛在局部 X=10～190、Y=800～810，厚 10，上表面与地砖齐平。南端封头可隐藏 P1 | Detachable stop。两侧踢脚和门框分离。P04 贴墙门替身已换成 P0 开洞，1206 的现有过梁下增设 2 cm 收口。三个门洞中心未动，A12 门扇原宽 90 以实例 X 比例缩至 89.2 cm，留两侧各 0.4 cm 安装余量。近门和转角少量擦痕、粗糙度分区用于尺度检查，尚未做最终材质精修。

## 05　来源和复建

项目源件来自 CidsHo/KingofDelivery 的 Art/Park_01/P01_Modules.zip、Park_02/Route、Park_04/Floor/A12_Kit.blend 与 Tenants.json、Park_05/Scenes/P05_Kit.blend、Park_05/Checks/Kit.csv、Bilingual 及本组 A_OF012_v01。以含 P04 楼层的 P05 Kit 为合模底本。新增几何和排版由本组制作。字形用 Noto Sans CJK SC，SIL Open Font License 1.1，未附字体二进制。首层字样为可编辑 Blender 内置字体。没有引入外部模型或外部照片材质。

常规审阅直接打开 blend 即可。重建请在副本执行，避免覆盖编辑成果。以下从本版本目录开始，假定仓库文件结构完整，另需 Pillow、NumPy、Shapely、Noto Sans CJK、oidn 0.2.1 和 ImageMagick。临时目录可替换。

```sh
mkdir -p /tmp/a11 /tmp/full
unzip -o ../../../Park_01/P01_Modules.zip -d /tmp/a11
python Source/plates.py
blender -b ../../../Park_05/Scenes/P05_Kit.blend --python-exit-code 1 -P Source/build.py -- /tmp/a11
blender -b Source/A_OF011_v01.blend --python-exit-code 1 -P Source/extract.py
blender -b --python-exit-code 1 -P Source/lobby.py
for f in Source/*.blend; do blender -b "$f" --python-exit-code 1 -P Source/finalize.py; done
for f in Source/A_OF011_v01{,_Spine}.blend; do blender -b "$f" --python-exit-code 1 -P Source/switches.py; done
blender -b --python-exit-code 1 -P Source/reload.py
python Source/check.py
python Source/report.py
OUT=/tmp/full/ SIZE=90 SPP=7 blender -b Source/A_OF011_v01.blend -P Source/render.py -- Closed Half Open Night Off
python Source/denoise.py /tmp/full/{Closed,Half,Open,Night,Off}.png
for n in Closed Half Open Night Off; do convert /tmp/full/${n}_Clean.png -sampling-factor 4:4:4 -quality 96 Previews/A_OF011_v01_$n.jpg; done
python Source/compare.py
```

其余镜头可按 render.py 的键替换。Gate、Wait、Stop 用首层文件。评审图为 Cycles 低采样降噪，远处中英文边缘有软化，文字细节以透明原图为准。场景复核期间补齐了三块 Traffic 面砖并增加 B01 开关，首批门口镜头沿用补砖前的渲染，主要出梯与分叉镜头已重拍。
