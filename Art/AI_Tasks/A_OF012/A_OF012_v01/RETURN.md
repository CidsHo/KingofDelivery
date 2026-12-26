# KingofDelivery 交付回执　A_OF012 v01

**12 层候梯厅 · 第一轮 · 待验收**

仓库使用相对路径版源场景及独立贴图。云端 ZIP 另含单文件副本 Source/A_OF012_v01_Packed.blend。需要在仓库本地生成相同用途的副本时，运行 `blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_pack.py`。

打开 [可编辑场景](Source/A_OF012_v01.blend) 前请完整解压并保留目录结构。Blender 4.3.2，米制，Cycles。原始白盒副本、任务卡和白盒放置表在 [Reference](Reference/) 中。场景中同名白盒集合已关闭视口和渲染，原始 GUIDES 保持独立。本轮回传目录为 Art/AI_Tasks/A_OF012/A_OF012_v01。

## D 组首轮图案试贴 · 6044e267

[试贴场景](D_Fit/A_OF012_v01_D_Fit.blend) · [原出梯机位](D_Fit/A_OF012_v01_D_Eye2_Clean.png) · [原地转向门牌](D_Fit/A_OF012_v01_D_Eye4_Clean.png)

使用项目 D_Signs_v01 的 [目录](D_Fit/T_KOD_DSG_Floor_12F_v01.png) 与 [门牌](D_Fit/T_KOD_DSG_Door_1206_v01.png) 原图，sRGB 正面，无镜像，保留安装点和原板尺寸。原出梯视角能看到右侧西墙目录的 12F 和红色目标区，斜视下小字需走近阅读。正前方临时方向牌指向左前，转向后能读到东墙 1206，符合北向上地图。试贴版引用上一级 Textures，下载时保留整个版本目录。

**南墙开口用途待确认。** 白盒南墙中央有 180 × 220 cm 开口，几何上可离厅，门外仅设预览布景。主场景尚未核定开口连接位置，不能据此确认离厅路线。D 图上的出口标注仅供试贴，待整合者核准。

## 看图验收

|预览，1440 × 810|检查内容|
|---|---|
|[01　入口看双梯](Previews/A_OF012_v01_Eye1_Clean.png)|原 Eye 1，视高 153 cm。两套门面、中央呼梯盒、椅子和门槛。|
|[02　左梯出口](Previews/A_OF012_v01_Eye2_Clean.png)|原 Eye 2，保留原 yaw 和 21 mm 焦距。看过道上方的 1206 左前指引。|
|[03　按键](Previews/A_OF012_v01_Eye3_Clean.png)|镜头至面板中心约 59.7 cm。按键独立，向下灯环点亮，仅表示静态状态。|
|[04　同点转向 1206](Previews/A_OF012_v01_Eye4_Clean.png)|补图。原 Eye 2 偏向西墙，目标门洞中心在画幅左边界以外，故复制相机并原地转向东南。|
|[路线核对图](A_OF012_v01_Route.svg)|北向上，网格 100 cm，视觉化检查路径。此图不作为消防导向。|

## 模块与交接面

- 净空 600 × 800 × 300 cm。两侧 100 cm 门洞保持在 Y=50–150、650–750。1206 中心 (600,100,0)，门牌位于东墙 Y=158–191、Z=145–160，正面朝 −X。目录从 (5,238,92) 沿 +Y、+Z 展开，正面朝 +X。
- 两套门面原点 (64,796,0)、(356,796,0)。同一网格链接复用。门套 180 × 8 × 240，独立门片沿局部 X 滑动，现为闭合。明装指示器计入总厚，背面内收 0.31 cm。门槛为独立 9 条槽轨组件。呼梯盒 (292,797,103)，盒体含饰圈 15 × 4 × 38，独立按键另有凸出。
- 在资产浏览器的当前文件内可取用 Lift_A、Buttons、Entry_1206 三个集合资产，实例偏移已设为各自安装点。修改共享网格会同步到其他实例，做变体前先转为单用户。门牌、楼层号、方向牌和目录独立换图。门槛、侧门扇、把手、灯具也可分别取出。
- [放置表](A_OF012_v01_Layout.csv) 为 178 条生产实例，坐标是 Blender 房间局部厘米，绕 Z 逆时针为正。使用 UE 时先定轴映射，再转换位置与旋转。不要直接复制 Y 值。南侧开口外的 Backdrop 仅为预览采光布景，不导出。北侧整墙保留，不具备井道或开门通行条件。

## 材质与依赖

[贴图映射](A_OF012_v01_Materials.csv) 和 [材质数值](A_OF012_v01_Parameters.csv) 对应源场景。Textures 内 27 张 PNG，基础色与标牌用 sRGB，R 粗糙度及 N 切线空间法线用 Non-Color。法线为 OpenGL +Y，转 UE DirectX 约定时翻转绿色通道一次。钢材共用 50 cm 周期贴图，横梁通过旋转 UV0 横向拉丝。Traffic 仅以 Wear_R 改变 5 块地砖的粗糙度。地砖按 100 cm 模数铺装，接缝留在模块内。金属度为标量。FBX 导入后按映射重接材质，发光强度需结合项目曝光复核。

所有生产网格和表面贴图在本任务中生成。参考文件归项目方，来自 CidsHo/KingofDelivery 下 Art/AI_Tasks/A_OF012、Art/OF_002_v02、Art/AI_Tasks/README.md 和 Art/ArtPlan.md。占位字形使用 [DejaVu Sans Bold](https://dejavu-fonts.github.io/)，Bitstream Vera 许可及 DejaVu 公有领域修改见 [许可](Reference/DejaVu-LICENSE.txt)。未附字体二进制，打开场景不需要字体。重新生成标牌时需提供该字体。未使用第三方模型、照片纹理或字体以外的第三方美术资产。

## 测试与未完成项

- [FBX 回导记录](A_OF012_v01_QA.csv) 逐件核对局部包围盒、原点、UV0、三角面和材质槽。37 件通过。用同版本 Blender 核对参考 71 个网格、两台原相机的位置、旋转、镜头、传感器宽度及偏移，检查贴图相对路径。导出 FBX 使用米制场景与文件单位换算，按清单实测厘米。
- [平面检查脚本](Source/A_OF012_v01_route.py) 按不超过 1 cm 的间隔检查直径 60 cm 的圆，从 (154,740) 至 (565,100)。中心线到两椅和垃圾桶矩形占地的最小距离约 108.9 cm，终点离门洞平面 35 cm。
- 原版保留占位贴图，D_Fit 已替换 Directory（1440 × 1740）、Room1206（1056 × 480）。1203–1205、方向牌、楼层号与电梯显示为临时试样。按钮凸点只作外观示意，未作无障碍标准核验。井道、轿厢、调度、办公室内部与大堂未制作。
- 尚未在 UE 5.9 中测试碰撞、轴变换、烘焙 UV、LOD、照度及性能。当前 UV0 供材质平铺，可重叠。整合者如使用静态烘焙需另建光照 UV。建议先以门套 180 cm 和灯具 120 cm 作导入校尺，再按放置表试装，复核门口通行与金属反光。

## 资源清单

[网格清单 CSV](A_OF012_v01_Catalog.csv) 含各轴最小值、实例数及完整槽名。[贴图清单 CSV](A_OF012_v01_Textures.csv) 含像素尺寸和色彩空间。下表为局部 X × Y × Z，安装原点及转角见放置表。

|资产名|相对路径|实体厘米|安装基准与方向|三角面 / 材质槽|可替换项|
|---|---|---|---|---|---|
|SM_KOD_A12_Bench_v01|[FBX](FBX/SM_KOD_A12_Bench_v01.fbx)|160 × 58 × 86|底角 · 座面朝 −Y|5700 / 4|织物|
|SM_KOD_A12_Bin_v01|[FBX](FBX/SM_KOD_A12_Bin_v01.fbx)|42 × 42 × 79|左下 · +X 展开|864 / 4|材质|
|SM_KOD_A12_CallPanel_v01|[FBX](FBX/SM_KOD_A12_CallPanel_v01.fbx)|15 × 4 × 38|安装点 · 正面 −Y|11548 / 5|面板|
|SM_KOD_A12_CeilingLightBay_v01|[FBX](FBX/SM_KOD_A12_CeilingLightBay_v01.fbx)|200 × 200 × 0.9|下表面基准 · 朝 −Z|3024 / 2|灯具或面层|
|SM_KOD_A12_Ceiling_v01|[FBX](FBX/SM_KOD_A12_Ceiling_v01.fbx)|200 × 200 × 0.9|下表面基准 · 朝 −Z|2592 / 2|灯具或面层|
|SM_KOD_A12_Directory_v01|[FBX](FBX/SM_KOD_A12_Directory_v01.fbx)|120 × 6 × 145|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_DoorFrame_v01|[FBX](FBX/SM_KOD_A12_DoorFrame_v01.fbx)|104 × 11.3 × 222|左下 · +X 展开|648 / 1|材质|
|SM_KOD_A12_DoorLeaf_v01|[FBX](FBX/SM_KOD_A12_DoorLeaf_v01.fbx)|90 × 4.55 × 214|铰链侧底边 · 绕 Z|432 / 4|木饰面|
|SM_KOD_A12_Down_v01|[FBX](FBX/SM_KOD_A12_Down_v01.fbx)|5.4 × 0.573 × 7.985|按钮或转轴中心 · −Y|5744 / 4|独立操作件|
|SM_KOD_A12_Level_v01|[FBX](FBX/SM_KOD_A12_Level_v01.fbx)|43 × 1.2 × 50|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Lever_v01|[FBX](FBX/SM_KOD_A12_Lever_v01.fbx)|15.3 × 6 × 13.75|按钮或转轴中心 · −Y|4268 / 3|独立操作件|
|SM_KOD_A12_LiftFrame_v01|[FBX](FBX/SM_KOD_A12_LiftFrame_v01.fbx)|180 × 8 × 240|安装点 · 正面 −Y|1188 / 6|显示图|
|SM_KOD_A12_LiftLeaf_v01|[FBX](FBX/SM_KOD_A12_LiftLeaf_v01.fbx)|75.55 × 3.03 × 223.1|左下 · 沿 X|564 / 2|独立门片|
|SM_KOD_A12_Luminaire_v01|[FBX](FBX/SM_KOD_A12_Luminaire_v01.fbx)|120 × 30 × 4|下表面基准 · 朝 −Z|1944 / 3|灯具或面层|
|SM_KOD_A12_Panel100_60_v01|[FBX](FBX/SM_KOD_A12_Panel100_60_v01.fbx)|100 × 1.8 × 60|左下 · +X 展开|540 / 2|材质|
|SM_KOD_A12_Panel112_240_v01|[FBX](FBX/SM_KOD_A12_Panel112_240_v01.fbx)|112 × 1.8 × 240|左下 · +X 展开|540 / 2|材质|
|SM_KOD_A12_Panel64_240_v01|[FBX](FBX/SM_KOD_A12_Panel64_240_v01.fbx)|64 × 1.8 × 240|左下 · +X 展开|540 / 2|材质|
|SM_KOD_A12_Portal100_v01|[FBX](FBX/SM_KOD_A12_Portal100_v01.fbx)|200 × 10 × 300|左下 · +X 展开|324 / 1|材质|
|SM_KOD_A12_Portal180_v01|[FBX](FBX/SM_KOD_A12_Portal180_v01.fbx)|200 × 10 × 300|左下 · +X 展开|324 / 1|材质|
|SM_KOD_A12_Post_v01|[FBX](FBX/SM_KOD_A12_Post_v01.fbx)|10 × 10 × 300|左下 · +X 展开|108 / 1|材质|
|SM_KOD_A12_Room1203_v01|[FBX](FBX/SM_KOD_A12_Room1203_v01.fbx)|33 × 1 × 15|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Room1204_v01|[FBX](FBX/SM_KOD_A12_Room1204_v01.fbx)|33 × 1 × 15|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Room1205_v01|[FBX](FBX/SM_KOD_A12_Room1205_v01.fbx)|33 × 1 × 15|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Room1206_v01|[FBX](FBX/SM_KOD_A12_Room1206_v01.fbx)|33 × 1 × 15|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Route_v01|[FBX](FBX/SM_KOD_A12_Route_v01.fbx)|155 × 1.5 × 27.55|安装点 · 正面 −Y|216 / 2|显示图|
|SM_KOD_A12_Sill_v01|[FBX](FBX/SM_KOD_A12_Sill_v01.fbx)|152 × 12 × 0.4|前缘左下 · 朝 +Z|1080 / 2|槽轨|
|SM_KOD_A12_Skirt100_v01|[FBX](FBX/SM_KOD_A12_Skirt100_v01.fbx)|100 × 2 × 10|左下 · +X 展开|216 / 2|材质|
|SM_KOD_A12_Skirt10_v01|[FBX](FBX/SM_KOD_A12_Skirt10_v01.fbx)|10 × 2 × 10|左下 · +X 展开|108 / 1|材质|
|SM_KOD_A12_Skirt112_v01|[FBX](FBX/SM_KOD_A12_Skirt112_v01.fbx)|112 × 2 × 10|左下 · +X 展开|216 / 2|材质|
|SM_KOD_A12_Skirt48_v01|[FBX](FBX/SM_KOD_A12_Skirt48_v01.fbx)|48 × 2 × 10|左下 · +X 展开|216 / 2|材质|
|SM_KOD_A12_Skirt64_v01|[FBX](FBX/SM_KOD_A12_Skirt64_v01.fbx)|64 × 2 × 10|左下 · +X 展开|216 / 2|材质|
|SM_KOD_A12_Slab_v01|[FBX](FBX/SM_KOD_A12_Slab_v01.fbx)|200 × 200 × 9|左下 · +X 展开|12 / 1|材质|
|SM_KOD_A12_Tile_v01|[FBX](FBX/SM_KOD_A12_Tile_v01.fbx)|100 × 100 × 1|完成面角点 · 朝 +Z|216 / 2|粗糙度|
|SM_KOD_A12_Traffic_v01|[FBX](FBX/SM_KOD_A12_Traffic_v01.fbx)|100 × 100 × 1|完成面角点 · 朝 +Z|216 / 2|粗糙度|
|SM_KOD_A12_Up_v01|[FBX](FBX/SM_KOD_A12_Up_v01.fbx)|5.4 × 0.573 × 7.985|按钮或转轴中心 · −Y|5744 / 4|独立操作件|
|SM_KOD_A12_Vent_v01|[FBX](FBX/SM_KOD_A12_Vent_v01.fbx)|55 × 55 × 1|下表面基准 · 朝 −Z|2376 / 2|灯具或面层|
|SM_KOD_A12_Wall_v01|[FBX](FBX/SM_KOD_A12_Wall_v01.fbx)|200 × 10 × 300|左下 · +X 展开|108 / 1|材质|

## 共享尺寸的改动

|对象|基准值|本次值|原因|影响的任务|
|---|---|---|---|---|
|房间、梯面、呼梯盒、目录、门牌|任务卡规定值|不变|保留安装接口|A、D|
|侧门框|100 × 10 × 220|洞内框不变，含压边 104 × 11.3 × 222|盖住抹灰边缘，不缩洞|A 内部，沿墙每侧多占 2 cm|
|侧门扇|90 × 4 × 214|门芯不变，含视窗压条深 4.55|门扇外加五金|A 内部|
|地板与吊顶|200 × 200 模块|同一模数，面砖 100 × 100、顶板 50 × 50|单独替换饰面与灯位|A 内部|

## 重建与复核

以下命令从交付目录执行。重建会覆盖同名输出，建议先复制目录。通常直接打开 blend 即可。贴图生成使用 Python、NumPy、SciPy 和 Pillow。渲染由 Blender Cycles 完成，保留原始 PNG，评审图用 Intel Open Image Denoise（Python 包 oidn 0.2.1）降噪，后缀为 _Clean。正式渲染启动后将梯框与呼梯盒不可见背板内收，以精确符合目录厚度，外露表面和相机未变。

```bash
python Source/A_OF012_v01_maps.py
blender -b Reference/Reference.blend -P Source/A_OF012_v01_build.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_organize.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_export.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_verify.py
python Source/A_OF012_v01_route.py
python Source/A_OF012_v01_index.py
blender -b Source/A_OF012_v01.blend -P Source/A_OF012_v01_render.py -- 100 14 1 2 3 4
python Source/A_OF012_v01_denoise.py Previews/A_OF012_v01_Eye[1-4].png
```
