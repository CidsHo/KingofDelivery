# KingofDelivery 交付回执　B_SH003_v01

沿街奶茶店，首轮待验收。依据 [main 任务卡副本](Source/TASK.md) 制作，文件 SHA 为 3a2e1a31b1dee83820590474b694772fe077e3d2。场景以工作日午间营业为背景。浅色石材留出交接面，深绿色桌牌配合右侧订单屏。收银与封口设备之间不设固定陈列。

## 交接复核 · main 6044e26

[联调场景](B_SH003_v01_CD.blend) 依赖同级 Textures 中的六张 T_CDL 贴图，来源为 C 组 CDL_v01_Assets.blend。取餐牌、袋面小票和双杯托相互无遮挡。收银屏为静态示例，未与 036 订单联动。

- D 组首轮图案已试贴。打开 [半日茶间场景](B_SH003_v01_D.blend)，两块贴面均按 sRGB 正面显示。[入口](Preview/B_SH003_v01_D_Entry.png) 可完整看到店名，吊灯位于横牌上方，桌牌主字可辨，英文小字宜近读。[取餐](Preview/B_SH003_v01_D_Pickup.png) 中桌牌与右侧订单屏无遮挡，横牌在视野上方。未移动原 Eye 或底板。
- 贴图来自仓库 Art/AI_Tasks/D_Signs/D_Signs_v01/Textures，保留 D 组文件名。横牌 T_KOD_DSG_Shop_Header_v01.png 为 2160 × 504，桌牌 T_KOD_DSG_Pickup_v01.png 为 1200 × 480。原 11 张贴图与两个基础场景仍可独立使用。试贴版仅替换两处图案。
- C 组首轮包装按 CDL_v01_layout.csv 并放，四个独立 FBX 共五个实例。袋底和托底均为 Z=98 cm，组合范围 X 222.941–277、Y 394–412.125、Z 98–136.970 cm，位于约定净空内。见 [逐件结果](B_SH003_v01_CheckC.csv)。此表为 FBX 几何和落台检查，未做物理测试。另按 45b1511 更新的任务卡从 C 组内嵌贴图资产库追加四件，保留 036／1206 原单，在独立场景复拍 [Eye 2 并放](Preview/B_SH003_v01_CD_Pickup.png)。原场景的交接区仍为空。
- 重建试贴版时在原版运行 blender -b B_SH003_v01.blend -P Source/B_SH003_v01_D.py，再对试贴版运行 finish 脚本并传入 -- 90 10 Entry Pickup。运行 Source/B_SH003_v01_CheckC.py 时以 -- 传入 C_Delivery_v01/FBX 目录。

在试贴版上运行 Source/B_SH003_v01_CD.py 并以 -- 传入仓库 Art/AI_Tasks/C_Delivery/C_Delivery_v01/CDL_v01_Assets.blend 路径，可生成 B_SH003_v01_CD.blend。使用 finish 脚本传入 -- 90 10 Pickup 复拍。

## 打开与审看

解压后保留目录结构，用 Blender 4.3.2 打开 [带临时图案的场景](B_SH003_v01.blend) 或 [素底场景](B_SH003_v01_Blank.blend)。渲染使用 Cycles。相机与灯光保存在场景内。图案层在 04 Replace graphics，素底版关闭了两个贴面对象的视口和渲染显示。两版均内嵌 11 张贴图，可单独打开。Textures 文件夹保留外部副本，外部修改后需先解包或重新指定图像。

|预览 PNG|机位与检查内容|
|---|---|
|[B_SH003_v01_Entry](Preview/B_SH003_v01_Entry.png)|Eye 1，(300,40,153)，21 mm，入口到取餐台|
|[B_SH003_v01_Pickup](Preview/B_SH003_v01_Pickup.png)|Eye 2，(238,297,153)，21 mm，取餐点水平距离约 108 cm|
|[B_SH003_v01_Joint](Preview/B_SH003_v01_Joint.png)|中右两段交界，台面拼缝、通长压条和饰面|
|[B_SH003_v01_Bare](Preview/B_SH003_v01_Bare.png)|Eye 2，隐藏台上设备、杯架、临时桌牌及水痕，供 C 对照|
|[B_SH003_v01_Door](Preview/B_SH003_v01_Door.png)|从室外检查玻璃门框和双扇把手，未搭建街景|

## 模块与交接

长度为厘米。场景以米建模，左前角为原点，+X 向右，+Y 朝后墙，+Z 向上。按 [摆放表](B_SH003_v01_Layout.csv) 安装 79 个实例，角度按 +Z 右手制。FBX 以局部原点导出。UE 需依项目坐标转换后再放置，先用 200 cm 地砖和双门铰链核对比例与旋向。

- 左端 Base100L 留出 1.5 cm，配 EndL 合为 100 cm。中、右各用 Base100，右侧靠墙。三段柜体根坐标依次为 (100,370,0)、(200,370,0)、(300,370,0)。Top100 分别在同一 XY 的 Z=94，厚 4，深 69。Kick300、Trim300 和左端板各装一次。修改排长时同步调整两根通长件。
- C 组按 (250,404,98) 放置。X 220–280、Y 379–429、Z 98–143 形成 60 × 50 × 45 的净空。仅允许台面接触底面。杯堆为备料陈设，未包含手提袋和杯托。
- D 组保留 HeaderBlank 和 PickupBlank。替换 HeaderTemp、PickupTemp 的 Base Color 即可，均为正面 −Y、整面 0–1 UV。横牌左下角 (210,595,235)，桌牌面中心 (195,376,104)。贴面各向前偏 0.04、0.03 cm 防闪烁。临时字样和订单号均为示意。
- 双门洞中心 (300,0,0)，门扇共用一个网格，铰链在 (215,−5,1) 与 (385,−5,1)，右扇转 180°。后门中心 (100,600,0)。门框、门扇单独拆装。玻璃接触痕迹集中于把手旁，操作区水痕可隐藏 Drips，台面边缘磨痕由 Edge_R 控制。
- 左热水机、封口机保留通风格栅和电源座，柜后 Power 为插座条。设备未布线，未制作机械动作。左侧等候座、桌凳均已替换为简化模型。保留项目原墙体、顶板、立柱、门洞、后门与五金共 19 个围护白盒件，换材质后继续使用，未重复导出。其他原白盒隐藏，原文件在 Source 中。

## 检查与限制

- [世界包围盒](B_SH003_v01_Bounds_cm.json) 为可见网格逐轴最小、最大值。核验墙面内界 X=0–400、Y=0–600，顶板底 Z=360。局部灯具、吊线及饰条另计。前后门与顶板保持显示。左侧柜台外缘至侧墙 100 cm，保留原等候座，靠近座椅处实际转身空间更小。
- 对全部 98 个可渲染网格用世界轴对齐包围盒测试，无物体侵入放置区内部。已检查 Eye 高度与三段台面位置。[FBX 回读表](B_SH003_v01_QA.csv) 逐件在空 Blender 场景导入，39/39 通过尺寸、UV0 存在性、原点和三角面检查，最大尺寸差小于 0.0001 cm。
- 尚未在 UE 5.9 内测试角色通路、门扇开合、碰撞、光照和贴图流送。需由整合组建立碰撞、LOD，按需要补光照 UV，复核玻璃透明度、发光和金属。背板砖及机器倒角以近景为先，批量使用前宜压减面数与材质槽。C、D 首轮联调范围见上方交接复核。

## 源文件与许可

[白盒](Source/Reference.blend)、[原清单](Source/Catalog.csv)、[原布局](Source/Layout.csv)、[空白模板](Source/RETURN.md) 来自 CidsHo/KingofDelivery 的 Art/AI_Tasks/B_SH003，沿用项目授权。项目内的 OF_002_v02/Office.png 仅作参考。新增模型和程序纹理由本次制作生成。临时文字用 Google / Adobe 的 Noto Sans CJK SC Bold（SIL Open Font License 1.1，[来源与许可](https://github.com/notofonts/noto-cjk)），已光栅化，打开场景无需字体。未分发字体文件或外部模型。

所有路径相对于本目录。[材质表](B_SH003_v01_Materials.json) 提供线性底色、粗糙度、金属度、发光和对应贴图，贴图优先于常量。玻璃在源场景中混合 91% 透明着色。平铺表面使用 UV0，每米一周期，局部遮罩和设备屏幕按实体映射。颜色为 sRGB，粗糙度和高度为 Non-Color。高度经 Bump 计算，白色向外，无独立切线法线图。若烘焙 Blender +Y 法线供 UE DirectX −Y 使用，翻转绿通道一次。

### 重建方法

请在交付目录副本中运行，脚本会覆盖同名产物。编辑现有场景无需重建。贴图脚本使用 Python 3、NumPy、SciPy、Pillow 和系统 NotoSansCJK-Bold.ttc。带降噪预览使用 Intel Open Image Denoise 2.3.3 命令行工具 oidnDenoise（Apache 2.0，未随包分发），置于 PATH。无此工具可用 render.py 同参数输出未降噪版本。

```bash
python Source/B_SH003_v01_maps.py
blender -b Source/Reference.blend -P Source/B_SH003_v01_build.py
blender -b B_SH003_v01.blend -P Source/B_SH003_v01_handoff.py
blender -b B_SH003_v01.blend -P Source/B_SH003_v01_export.py
blender -b -P Source/B_SH003_v01_verify.py
blender -b B_SH003_v01.blend -P Source/B_SH003_v01_finish.py -- 90 10 Entry Pickup Joint Bare Door
blender -b B_SH003_v01.blend -P Source/B_SH003_v01_pack.py
blender -b B_SH003_v01_Blank.blend -P Source/B_SH003_v01_pack.py
```

## 共享尺寸的改动

|对象|基准值|本次值|原因|影响的任务|
|---|---|---|---|---|
|房间、入口、台面、净空、标识|任务卡|保持|沿用交接基准|C、D 无需改位|
|单扇玻璃门|85 × 4 × 214|84.75 × 16.6 × 214|闭合留缝，外包尺寸含双侧拉手，框厚仍为 4|主场景复核开门碰撞|
|热水机、后架|宽 35、深 40|宽 35.25、深 40.6|含侧接头和前拉手|不影响取餐面|

## 资源清单

下表列首件安装坐标，完整槽名、数量与各实例信息见 [Catalog](B_SH003_v01_Catalog.csv) 和 [Layout](B_SH003_v01_Layout.csv)。

|资产名|相对路径|实体厘米或像素|安装基准与方向|三角面和材质槽或图层|可替换项|
|---|---|---|---|---|---|
|SM_KOD_B03_Base100|[FBX/SM_KOD_B03_Base100_B_SH003_v01.fbx](FBX/SM_KOD_B03_Base100_B_SH003_v01.fbx)|100.0 × 67.0 × 84.0|200.0 / 370.0 / 0.0 · 0.0°|4700 / 4|独立件|
|SM_KOD_B03_Base100L|[FBX/SM_KOD_B03_Base100L_B_SH003_v01.fbx](FBX/SM_KOD_B03_Base100L_B_SH003_v01.fbx)|98.5 × 67.0 × 84.0|100.0 / 370.0 / 0.0 · 0.0°|4700 / 4|独立件|
|SM_KOD_B03_Bench|[FBX/SM_KOD_B03_Bench_B_SH003_v01.fbx](FBX/SM_KOD_B03_Bench_B_SH003_v01.fbx)|58.0 × 160.0 × 86.0|0.0 / 15.0 / 0.0 · 0.0°|2444 / 2|独立件|
|SM_KOD_B03_Boiler|[FBX/SM_KOD_B03_Boiler_B_SH003_v01.fbx](FBX/SM_KOD_B03_Boiler_B_SH003_v01.fbx)|35.25 × 35.0 × 59.0|124.0 / 384.0 / 98.0 · 0.0°|11098 / 6|独立件|
|SM_KOD_B03_Clock|[FBX/SM_KOD_B03_Clock_B_SH003_v01.fbx](FBX/SM_KOD_B03_Clock_B_SH003_v01.fbx)|34.0 × 5.0 × 34.0|101.0 / 600.0 / 252.0 · 0.0°|8636 / 4|独立件|
|SM_KOD_B03_CupRack|[FBX/SM_KOD_B03_CupRack_B_SH003_v01.fbx](FBX/SM_KOD_B03_CupRack_B_SH003_v01.fbx)|15.0 × 31.0 × 18.0|160.0 / 405.0 / 98.0 · 0.0°|3236 / 2|独立件|
|SM_KOD_B03_CupStack|[FBX/SM_KOD_B03_CupStack_B_SH003_v01.fbx](FBX/SM_KOD_B03_CupStack_B_SH003_v01.fbx)|9.7 × 9.7 × 20.42|167.5 / 413.0 / 102.0 · 0.0°|9652 / 3|独立件|
|SM_KOD_B03_Dado|[FBX/SM_KOD_B03_Dado_B_SH003_v01.fbx](FBX/SM_KOD_B03_Dado_B_SH003_v01.fbx)|1.6 × 360.0 × 98.6|399.0 / 0.0 / 0.0 · 0.0°|2632 / 3|独立件|
|SM_KOD_B03_Drips|[FBX/SM_KOD_B03_Drips_B_SH003_v01.fbx](FBX/SM_KOD_B03_Drips_B_SH003_v01.fbx)|24.8359 × 20.0093 × 0.025|151.0 / 379.0 / 98.008 · 0.0°|3384 / 1|独立件|
|SM_KOD_B03_EndL|[FBX/SM_KOD_B03_EndL_B_SH003_v01.fbx](FBX/SM_KOD_B03_EndL_B_SH003_v01.fbx)|1.5 × 67.5 × 84.0|100.0 / 370.0 / 0.0 · 0.0°|188 / 1|独立件|
|SM_KOD_B03_EntryFrame|[FBX/SM_KOD_B03_EntryFrame_B_SH003_v01.fbx](FBX/SM_KOD_B03_EntryFrame_B_SH003_v01.fbx)|180.0 × 10.0 × 220.0|210.0 / -10.0 / 0.0 · 0.0°|564 / 1|独立件|
|SM_KOD_B03_EntryLeaf|[FBX/SM_KOD_B03_EntryLeaf_B_SH003_v01.fbx](FBX/SM_KOD_B03_EntryLeaf_B_SH003_v01.fbx)|84.75 × 16.6 × 214.0|215.0 / -5.0 / 1.0 · 0.0°|7796 / 4|铰链|
|SM_KOD_B03_Floor200|[FBX/SM_KOD_B03_Floor200_B_SH003_v01.fbx](FBX/SM_KOD_B03_Floor200_B_SH003_v01.fbx)|200.0 × 200.0 × 10.0|0.0 / 0.0 / 0.0 · 0.0°|3196 / 2|独立件|
|SM_KOD_B03_Grid|[FBX/SM_KOD_B03_Grid_B_SH003_v01.fbx](FBX/SM_KOD_B03_Grid_B_SH003_v01.fbx)|400.0 × 600.0 × 1.0|0.0 / 0.0 / 359.0 · 0.0°|3760 / 1|独立件|
|SM_KOD_B03_HeaderBlank|[FBX/SM_KOD_B03_HeaderBlank_B_SH003_v01.fbx](FBX/SM_KOD_B03_HeaderBlank_B_SH003_v01.fbx)|180.0 × 7.0 × 42.0|210.0 / 595.0 / 235.0 · 0.0°|376 / 2|素底|
|SM_KOD_B03_HeaderTemp|[FBX/SM_KOD_B03_HeaderTemp_B_SH003_v01.fbx](FBX/SM_KOD_B03_HeaderTemp_B_SH003_v01.fbx)|180.0 × 0.0 × 42.0|210.0 / 594.96 / 235.0 · 0.0°|2 / 1|D 临时图案|
|SM_KOD_B03_Kick300|[FBX/SM_KOD_B03_Kick300_B_SH003_v01.fbx](FBX/SM_KOD_B03_Kick300_B_SH003_v01.fbx)|300.0 × 56.0 × 10.0|100.0 / 370.0 / 0.0 · 0.0°|188 / 1|独立件|
|SM_KOD_B03_Panel|[FBX/SM_KOD_B03_Panel_B_SH003_v01.fbx](FBX/SM_KOD_B03_Panel_B_SH003_v01.fbx)|120.0 × 30.0 × 4.15|40.0 / 85.0 / 356.0 · 0.0°|376 / 2|独立件|
|SM_KOD_B03_Pendant|[FBX/SM_KOD_B03_Pendant_B_SH003_v01.fbx](FBX/SM_KOD_B03_Pendant_B_SH003_v01.fbx)|238.0 × 6.0 × 114.3|127.0 / 371.0 / 245.0 · 0.0°|1392 / 3|独立件|
|SM_KOD_B03_PickupBlank|[FBX/SM_KOD_B03_PickupBlank_B_SH003_v01.fbx](FBX/SM_KOD_B03_PickupBlank_B_SH003_v01.fbx)|30.0 × 7.55 × 12.0|195.0 / 376.0 / 104.0 · 0.0°|564 / 3|素底|
|SM_KOD_B03_PickupTemp|[FBX/SM_KOD_B03_PickupTemp_B_SH003_v01.fbx](FBX/SM_KOD_B03_PickupTemp_B_SH003_v01.fbx)|30.0 × 0.0 × 12.0|195.0 / 375.97 / 104.0 · 0.0°|2 / 1|D 临时图案|
|SM_KOD_B03_Power|[FBX/SM_KOD_B03_Power_B_SH003_v01.fbx](FBX/SM_KOD_B03_Power_B_SH003_v01.fbx)|100.0 × 1.65 × 8.0|110.0 / 438.0 / 78.0 · 0.0°|1880 / 3|独立件|
|SM_KOD_B03_Printer|[FBX/SM_KOD_B03_Printer_B_SH003_v01.fbx](FBX/SM_KOD_B03_Printer_B_SH003_v01.fbx)|15.0 × 19.1 × 17.48|359.0 / 410.0 / 98.0 · 0.0°|3084 / 6|独立件|
|SM_KOD_B03_Register|[FBX/SM_KOD_B03_Register_B_SH003_v01.fbx](FBX/SM_KOD_B03_Register_B_SH003_v01.fbx)|30.0 × 20.0 × 27.0|320.0 / 400.0 / 98.0 · 0.0°|3198 / 4|独立件|
|SM_KOD_B03_Sealer|[FBX/SM_KOD_B03_Sealer_B_SH003_v01.fbx](FBX/SM_KOD_B03_Sealer_B_SH003_v01.fbx)|29.08 × 36.6 × 62.0|176.0 / 397.0 / 98.0 · 0.0°|13414 / 10|独立件|
|SM_KOD_B03_Shelf100|[FBX/SM_KOD_B03_Shelf100_B_SH003_v01.fbx](FBX/SM_KOD_B03_Shelf100_B_SH003_v01.fbx)|100.0 × 40.6 × 210.0|200.0 / 560.0 / 0.0 · 0.0°|4136 / 6|独立件|
|SM_KOD_B03_Skirt|[FBX/SM_KOD_B03_Skirt_B_SH003_v01.fbx](FBX/SM_KOD_B03_Skirt_B_SH003_v01.fbx)|1.0 × 600.0 × 10.0|399.0 / 0.0 / 0.0 · 0.0°|188 / 1|独立件|
|SM_KOD_B03_Splash|[FBX/SM_KOD_B03_Splash_B_SH003_v01.fbx](FBX/SM_KOD_B03_Splash_B_SH003_v01.fbx)|198.0 × 1.6 × 209.0|201.0 / 599.0 / 0.0 · 0.0°|39480 / 2|独立件|
|SM_KOD_B03_Staff|[FBX/SM_KOD_B03_Staff_B_SH003_v01.fbx](FBX/SM_KOD_B03_Staff_B_SH003_v01.fbx)|24.0 × 0.8 × 9.0|88.0 / 602.0 / 157.0 · 0.0°|752 / 2|独立件|
|SM_KOD_B03_Stool|[FBX/SM_KOD_B03_Stool_B_SH003_v01.fbx](FBX/SM_KOD_B03_Stool_B_SH003_v01.fbx)|38.0 × 38.0 × 47.0|163.0 / 75.0 / 0.0 · 0.0°|2916 / 2|独立件|
|SM_KOD_B03_Table|[FBX/SM_KOD_B03_Table_B_SH003_v01.fbx](FBX/SM_KOD_B03_Table_B_SH003_v01.fbx)|70.0 × 70.0 × 74.0|74.0 / 60.0 / 0.0 · 0.0°|1204 / 2|独立件|
|SM_KOD_B03_Tin0|[FBX/SM_KOD_B03_Tin0_B_SH003_v01.fbx](FBX/SM_KOD_B03_Tin0_B_SH003_v01.fbx)|14.26 × 14.26 × 22.0|213.0 / 574.0 / 59.0 · 0.0°|2972 / 5|独立件|
|SM_KOD_B03_Tin1|[FBX/SM_KOD_B03_Tin1_B_SH003_v01.fbx](FBX/SM_KOD_B03_Tin1_B_SH003_v01.fbx)|14.26 × 14.26 × 22.0|231.0 / 574.0 / 59.0 · 0.0°|2972 / 5|独立件|
|SM_KOD_B03_Tin2|[FBX/SM_KOD_B03_Tin2_B_SH003_v01.fbx](FBX/SM_KOD_B03_Tin2_B_SH003_v01.fbx)|14.26 × 14.26 × 22.0|249.0 / 574.0 / 59.0 · 0.0°|2972 / 5|独立件|
|SM_KOD_B03_Tin3|[FBX/SM_KOD_B03_Tin3_B_SH003_v01.fbx](FBX/SM_KOD_B03_Tin3_B_SH003_v01.fbx)|14.26 × 14.26 × 22.0|267.0 / 574.0 / 59.0 · 0.0°|2972 / 5|独立件|
|SM_KOD_B03_Tin4|[FBX/SM_KOD_B03_Tin4_B_SH003_v01.fbx](FBX/SM_KOD_B03_Tin4_B_SH003_v01.fbx)|14.26 × 14.26 × 22.0|285.0 / 574.0 / 59.0 · 0.0°|2972 / 5|独立件|
|SM_KOD_B03_Top100|[FBX/SM_KOD_B03_Top100_B_SH003_v01.fbx](FBX/SM_KOD_B03_Top100_B_SH003_v01.fbx)|100.0 × 69.0 × 4.0|100.0 / 370.0 / 94.0 · 0.0°|188 / 1|独立件|
|SM_KOD_B03_Trim300|[FBX/SM_KOD_B03_Trim300_B_SH003_v01.fbx](FBX/SM_KOD_B03_Trim300_B_SH003_v01.fbx)|300.0 × 2.3 × 2.2|100.0 / 370.0 / 0.0 · 0.0°|376 / 2|独立件|
|SM_KOD_B03_Window|[FBX/SM_KOD_B03_Window_B_SH003_v01.fbx](FBX/SM_KOD_B03_Window_B_SH003_v01.fbx)|200.0 × 15.0 × 360.0|0.0 / -10.0 / 0.0 · 0.0°|6392 / 4|独立件|
|Brush_R.png|[Textures/B_SH003_v01_Brush_R.png](Textures/B_SH003_v01_Brush_R.png)|1024 × 1024 px|UV0|Non-Color|PNG|
|Dial.png|[Textures/B_SH003_v01_Dial.png](Textures/B_SH003_v01_Dial.png)|460 × 180 px|UV0|sRGB|PNG|
|Edge_R.png|[Textures/B_SH003_v01_Edge_R.png](Textures/B_SH003_v01_Edge_R.png)|1024 × 1024 px|UV0|Non-Color|PNG|
|Header.png|[Textures/B_SH003_v01_Header.png](Textures/B_SH003_v01_Header.png)|2700 × 630 px|UV0|sRGB|PNG|
|Oak.png|[Textures/B_SH003_v01_Oak.png](Textures/B_SH003_v01_Oak.png)|1024 × 1024 px|UV0|sRGB|PNG|
|Orders.png|[Textures/B_SH003_v01_Orders.png](Textures/B_SH003_v01_Orders.png)|960 × 480 px|UV0|sRGB|PNG|
|Pickup.png|[Textures/B_SH003_v01_Pickup.png](Textures/B_SH003_v01_Pickup.png)|1500 × 600 px|UV0|sRGB|PNG|
|Plaster_H.png|[Textures/B_SH003_v01_Plaster_H.png](Textures/B_SH003_v01_Plaster_H.png)|1024 × 1024 px|UV0|Non-Color|PNG|
|Stone.png|[Textures/B_SH003_v01_Stone.png](Textures/B_SH003_v01_Stone.png)|1024 × 1024 px|UV0|sRGB|PNG|
|Tile.png|[Textures/B_SH003_v01_Tile.png](Textures/B_SH003_v01_Tile.png)|1024 × 1024 px|UV0|sRGB|PNG|
|Water.png|[Textures/B_SH003_v01_Water.png](Textures/B_SH003_v01_Water.png)|460 × 180 px|UV0|sRGB|PNG|
