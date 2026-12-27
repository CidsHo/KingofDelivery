# C_Delivery v02　半日茶间双语包装与取件

2026-12-28 · CDL-Codex · 待验收。依据 [TASK](../TASK.md) 与 B01、P04、P05、P06、P07、P13，起点 44c83cf。保留 [v01](../C_Delivery_v01/) 和主场景。另以 80b1427 的 B 组 v03 复测。

[无字与双语并排校样](Preview/CDL_v02_Proof.png) ｜ [距离对照](Preview/CDL_v02_LOD.png) ｜ [八件母版](CDL_Assets_v02.blend) ｜ [试放场景](CDL_Fit_v02.blend) ｜ [回导清单](Checks/Catalog.csv)

## 先看取件

打开 [近景店铺](CDL_S03_Near_v02.blend) 或 [轻量店铺](CDL_S03_Lite_v02.blend)，两者是 B v02 加 P13 的独立副本。选 CTRL Orders，将 Order 设为 36 或 37，Floor09 设为 0 或 1。默认 036、12F。S03 | Controls 的 Text、Data 分控双语和数字，两者归零显示无字版。编号按字符串显示。Floor09 仅切换票面，运行时目的地、路线和游戏订单仍需整合侧绑定。

|订单|屏与包装|站位|10:00|21:30|09F 票面|
|---|---|---|---|---|---|
|036 随袋票|[柜台](Preview/CDL_v02_36Shop.png)|[视高 153](Preview/CDL_v02_36Eye.png)|[1206](Preview/CDL_v02_36Day.png)|[1206](Preview/CDL_v02_36Night.png)|[0906](Preview/CDL_v02_36Floor09.png)|
|037 票留金属座|[柜台](Preview/CDL_v02_37Shop.png)|[视高 153](Preview/CDL_v02_37Eye.png)|[1207](Preview/CDL_v02_37Day.png)|[1207](Preview/CDL_v02_37Night.png)|[0907](Preview/CDL_v02_37Floor09.png)|

P05 [灯控实录](Checks/Lighting.csv) 使用同机位、固定曝光 −1.48，600 / 1290 分钟采样。两组近看前导零、订单和房号可辨，远处小字不作读数依据。Cycles 低采样降噪，纸袋细线可见摩尔纹。

## 资源清单

尺寸为厘米，源场景为米，所有分件底心原点、正面 −Y、上 +Z、UV0。下表链接为 FBX。Near 继承 v01 网格，按同名槽替换材质。回导表路径以 C_Delivery 为根。

|分件与尺寸|Near 三角面|Lite 三角面|减面|材质槽顺序|贴图尺寸 Near → Lite|
|---|---:|---:|---:|---|---|
|袋 27.119×16.197×38.970|[17310](FBX/SM_KOD_CDL_Bag_Near_v02.fbx)|[4158](FBX/SM_KOD_CDL_Bag_Lite_v02.fbx)|75.98%|Bag Kraft Cord Hole|袋 1620×1680 → 810×840，牛皮纸 1024² → 512²|
|杯 9.5×9.5×15.995|[9700](FBX/SM_KOD_CDL_Cup_Near_v02.fbx)|[1788](FBX/SM_KOD_CDL_Cup_Lite_v02.fbx)|81.57%|Tea Edge Film Dew|杯 2048×1024 → 1024×512，膜 1024² → 512²，轻量另加两张 1024×512|
|托 24×12×6|[5080](FBX/SM_KOD_CDL_Tray_Near_v02.fbx)|[1496](FBX/SM_KOD_CDL_Tray_Lite_v02.fbx)|70.55%|Pulp|1024² → 512²|
|票 7×0.976×11，含曲度|[812](FBX/SM_KOD_CDL_Ticket_Near_v02.fbx)|[136](FBX/SM_KOD_CDL_Ticket_Lite_v02.fbx)|83.25%|Ticket|共用 700×1100|

[逐槽贴图](Checks/Textures.csv) 已打包进 blend。FBX 传递网格与槽，分层节点和驱动需按 [Layers](Layers/) 重建。Kraft、Pulp 近景原图在 [首轮贴图](../C_Delivery_v01/Textures/)。Lite Dew 由水滴几何改为承载杯壁颜色和冷凝的外壁，Dew_GL_N 与 Dew_R 读作非颜色，DirectX 法线需反转绿通道。1 米可见托面纹理变淡、袋绳与杯缘分段，3 米图标与轮廓仍清楚，6 米以外形和色块为主。50 mm 相机至目标点实距，非 UE 切换阈值。

## 文案和数据

[可编辑 SVG](Source/SVG/) 采用 B01 套件，核对 D 首轮 Tea_emblem 路径和 Strings.csv。默认半日茶间 / BANRI TEA。按 UV0 依次叠 N01、透明 Text、透明 Data，底票仅图形和点阵。两单在每档共享票网格和票底。按 [绑定记录](Bindings.json) 取 orders 的 room 引用，09F 使用 P13 Floors 数据。订单矩形 (218,188,433,181)，送至矩形 (398,411,244,158)，左上原点，单位像素，顺序 x、y、宽、高。[排版表](Checks/Fields.csv) 与 [四套实际墨迹边界](Checks/TicketRect.csv) 均可复查。母版材质中 B01_Data_Gate 对应 036_1206，其余三项按编号命名，每次只开一个。

## 共享尺寸与交接

|对象|基准|本次|原因与影响|
|---|---|---|---|
|036 含票最大外包|v01 装配|27.119×16.238×38.971|保守上取整，袋底为轴，票偏移 (6.05,−8.0435,12.3)|
|037 双杯托最大外包|v01 装配|24×12×16.546|杯底 (±6,0,0.55)，Lite 杯高 15.981，杯缘采样差约 0.14 mm，不改座高|
|柜台并排样机|中心 (250,404,98)，60×50×45|保持|袋 (236.5,404,98)，托 (265,400,98)，仅供比尺寸|
|S03 实际取件|P13 世界 (−2036.5,−8384,98)|保持|朝 +Y，两单互斥，伸手水平距离 54.02|
|1207|局部 (200,181.2,75)，34×22×45|保持|124×285 台面中心 (200,306.1)，袋或托二选一|

移动 P13 Pickup 036 或 037。袋绳中点 Grip_CDL_036_1 (0,0,38.75)，托底两支点 (±10.5,0,0)，均为局部候选轴。037 票和金属座独立留店。替换台面建议沿用 34×22×45 平整净区，不放凸起物。

- [店内 Near](Checks/CDL_S03_Near_v02/) 与 [Lite](Checks/CDL_S03_Lite_v02/) 重开实测。另将两档换入 B v03 临时副本，保存重开后复测 [Near](Checks/B03_Near/) 和 [Lite](Checks/B03_Lite/)。袋、托最近台缘分别 5.927、8 cm。Near 底点 152、167，Lite 88、55，均全支撑。两单各四段通行无命中，屏和票中心无遮挡。B 源件未改。
- [试放记录](Checks/Placement.csv) 在 Fit 中关闭 03、04，启用 05 和一个 06 集合，用 1206 或 1207 相机查看。1206 东窗 [袋](Preview/CDL_v02_1206Bag.png) / [托](Preview/CDL_v02_1206Tray.png) 世界 (290.2,−2767,4767.1)，偏航 +90°。54×40 替代柜面按 P07 北沿复建，余量 5.24 / 6.80 cm。对照 A11 Studio 每度扫掠，静置包装与门扇范围横向间隔至少 163 cm，未占门心 (506,−2800,4680) 朝北 40 cm 通路。
- 1207 [袋](Preview/CDL_v02_1207Bag.png) / [托](Preview/CDL_v02_1207Tray.png) 世界 (−908.8,−3345,4755)，偏航 −90°，余量 9.49 / 11.60 cm。两房均为 P07 坐标的局部台面和支撑射线复测。交叉组合只用于尺寸验证。完整房间持物行走、动态抓握、UE 碰撞、性能和 LOD 切换留待整合验证。

## 源文件与复现

在完整仓库副本中运行 `bash Source/build.sh` 会重建同名产物。使用 Blender 4.3.2、Inkscape、Python 3、NumPy、Pillow、oidn 0.2.1。依赖项目 C v01、B v02/v03、D v01、A11_P1、Bilingual 与 Park_05/13。项目网格、店徽、文案与脚本沿用 KingofDelivery 仓库授权范围。轻量网格、冷凝及校样源件随包。字体 Noto Sans CJK SC（Google / Adobe，SIL OFL 1.1）需本地安装，仅修改矢量文字时使用。Intel Open Image Denoise（Apache 2.0）用于预览。未捆绑字体或软件。

## P15 增补 · 3f5f8dd

对照 [Board02](../../../Park_15/Board02.jpg)、Market、staging.py 和 South 路线，视高 1.53 m。仓库版 [P15 说明](../../../Park_15/README.md) 中 12F 为替身，未提供完整 Walk 库。以下区分实景和替代测试，未改交付台、门轴或园区文件。036 票保持独立网格。原图板未给取袋和转角特写，两处依据实际柜台与路线增设机位。

1. [B1 取袋](Preview/CDL_v02_P15B1.png) 用 P15 Market 的 Unit tea counter，在内存副本去掉原简袋，沿原前袋底心 (−22.900,−36.915,−5.039) m 放置，实台面 [152/152、88/88](Checks/P15_B1.csv) 点支撑。票与收银机分开可见。此处不替代 P13 南街 S03 取件点。
2. [乘梯后转角](Preview/CDL_v02_P15Turn.png) 用 A11_P1 走廊，取 12F 路点 (−12,−29)，由南转东，袋底高 90 cm，假设前伸 45、右偏 18 cm。向前看提绳位于右下方，票面出画，[低头看袋](Preview/CDL_v02_P15TurnLook.png) 复核同一持握位置。[转角包围盒](Checks/P15_Sweep.csv) 按手持偏距加袋票半对角线外扩 0.645 m，A11 静态网格包围盒无候选重叠。未含手臂和角色动画。
3. [1206 放袋](Preview/CDL_v02_P15Handoff.png) 复用 P15 Handoff 的 20 mm 镜头、位置和朝向，使用 Fit 柜面替身。[两档底点](Checks/P15_Handoff.csv) 全部支撑，袋与票均入画。未复测完整包中的打印机、文件夹和移动座椅。

复建增补图需同仓库 Park_15/Blocks/Market.blend 和 A11_P1/A_OF011_v01.blend，脚本见 [p15.py](Source/p15.py) 与 [sweep.py](Source/sweep.py)。
