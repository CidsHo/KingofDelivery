# B_SH003_v02 · 双语取餐店与进店动线

B 组 · 2026-12-27 · 待整合验收。依据 B01、P02、P05、生产规范 1.4.1 与 B 组 TASK.md 文件 3316c3a。首轮文件未覆盖。

## S03 半日茶间

[可编辑场景](B_SH003_v02.blend) 需与 Materials 文件夹一起下载。使用 Blender 4.3.2，Cycles。选中 S03 | Controls，在对象自定义属性中输入 0 或 1。默认白天营业、双门内开、中文主英文辅，保留第一轮两台 Eye 的局部位姿。场景单位米，交接表为厘米。将根对象复位到世界原点、绕 Z 角归零可回到原店局部坐标。

|153 cm 视高|默认双语|关闭 Text 与 Data|
|---|---|---|
|Eye 1 入口|[看向柜台](Preview/B_SH003_v02_Entry.png)|[图标与底板](Preview/B_SH003_v02_BlankEntry.png)|
|Eye 2 交接|[036 取餐](Preview/B_SH003_v02_Pickup.png)|[票底和屏幕](Preview/B_SH003_v02_BlankPickup.png)|
|Exit 回头|[门开](Preview/B_SH003_v02_Exit.png)|[同机位闭门，检查把手](Preview/B_SH003_v02_Closed.png)|

从入口可见台左的手托杯和中文主字，英文副行适合近读。桌牌、袋面小票及右侧屏幕互不遮挡。屏幕和票面同为 036，票面指向 Studio 1206。无字版关闭文字和编号，保留图案、设备指示图形与纸面结构。出门画面中的街道仅为方向参照，合模前移除 P02 | Preview only 集合及其临时过街线。

### 取餐与通行

- P02 根坐标 (−1800,−8000,0)，绕 +Z 旋转 180°。门心 (−2100,−8000,0)。局部交接中心 (250,404,98)，世界 (−2050,−8404,98)，60 × 50 × 45 内没有固定件。袋与杯托沿用 C 首轮 02 布局，外观换用 B01 图层。C 组后续轻量件未接入。
- Open 从 0 到 1 控制两扇同步内开 0–90°。框内 170 cm，门楣底 215 cm。90° 时两侧把手之间实测约 148.2 cm。轴心在局部 (215,−2.4,1)、(385,−2.4,1)，左扇闭合角 0°，右扇 180°，分别增加和减少 90°。两扇已独立导出，FBX 原点为调整后的轴心，勿叠加旧轴偏移。门扇上沿退 2 mm，铰接端突出点收回，未改变门洞。内开避免扫到门外 85 cm 转角，营业通行前要让开扇区。
- [逐度扫掠](QA/S03_Sweep.csv) 以 1° 采样，两扇最小横向余隙约 0.35 cm。开足后伸入店内约 82.3 cm。左侧等候凳外缘 X=201，门扇扫掠在其右侧。柜台起点 Y=370。走带在门关闭和运动中不保证畅通。
- [静态检查](QA/S03_Test.json) 对 P02 起步、穿门与外转三段作 60 cm 宽、离地 1.4–210 cm 的三角面包围盒检测，开门状态三段均无候选重叠。抽查采用源网格，未做 UE 胶囊体、动态碰撞或门控逻辑验收。

### P05 分灯试拍

Sun 仅控制环境和日光。Interior 控制店内照明、灯具发光及设备指示，Sign 控制店招发光和照明，PickupScreen 控制屏幕画面与发光，Public 控制入口公共灯。各自独立，未指定时间表或进入权限。夜景使用相同相机和曝光。

[营业](Preview/B_SH003_v02_Night.png) · [店内熄灯](Preview/B_SH003_v02_NightOff.png) · [再关店招](Preview/B_SH003_v02_NightScreen.png) · [再关屏幕](Preview/B_SH003_v02_NightPublic.png) · [出门仅留公共灯](Preview/B_SH003_v02_NightExit.png) · [公共灯关闭](Preview/B_SH003_v02_NightDark.png)

关店后仍能单独看见招牌和订单号。入口灯只覆盖门槛附近，远端街道未作公共照度验收。实测发光强度与灯光功率保存在静态检查表中。

### 资源与复现

- [模块清单](S03_Catalog.csv) · [两扇回读](QA/S03_FBX.csv) · [图层绑定](Bindings.json) · [双语字段框](QA/dual.json) · [中文](QA/zh-CN.json) · [英文](QA/en.json) · [排版测试](QA/Proof.txt)。首轮通用网格和柜台继续使用 v01，导入时只替换左右门扇。角度为 Blender 右手制，UE 须按项目轴映射。
- Layers 收录本店 B01 无字底图和透明 PNG、可编辑文字 SVG。Header 180 × 42、Pickup 30 × 12、Orders 28 × 14 cm。字段 rows 顺序为键、语言、内容、左上像素 XY、最大宽高、实用字号、设计字号、颜色、字距。文字水平居中。中文和英文使用 Noto Sans CJK SC Regular / Bold（Google / Adobe，SIL OFL 1.1），未分发字体。底图与透明图用 sRGB，旧版高度和粗糙度为 Non-Color，未新增法线贴图。
- 主数据来自 Art/Bilingual 的 Strings.csv 和 Data.json。订单读取 orders.Shop.id，并经 room 查 rooms 对应 id。交换试单后排版输出为 037 / 1207，店名改动可同步横牌、袋、杯、封膜、小票。仅验证排版字段与布局，未联动楼层实景或游戏阅读面板。文案仍是 draft，无新增键。未在本目录另建主表。
- 复现请在副本中解压同仓库 Art/Bilingual/KOD_B01_kit.zip，用最新主表替换套件 Copy 内容，按套件说明运行 Source/typeset.py 生成 dual、zh-CN、en。套件 Source/assemble.py 在 B_SH003_v01_CD.blend 上以参数 -- Shop 运行，输出 Scenes/Shop.blend。然后在本交付目录执行下列命令。Blender 自带 NumPy，排版还需 Python、Pillow、Inkscape，降噪需 PATH 上的 Intel Open Image Denoise 2.3.3（Apache 2.0）。复拍时不要覆盖源件。

~~~bash
python Source/Proof.py /path/to/Bilingual_01
blender -b /path/to/Bilingual_01/Scenes/Shop.blend -P Source/S03.py
blender -b B_SH003_v02.blend -P Source/Verify.py
blender -b B_SH003_v02.blend -P Source/Export.py
blender -b B_SH003_v02.blend -P Source/Render.py -- 80 7 Entry Pickup Exit BlankPickup BlankEntry
blender -b B_SH003_v02.blend -P Source/Render.py -- 65 6 Night NightOff NightScreen NightPublic Closed
blender -b B_SH003_v02.blend -P Source/Render.py -- 60 5 NightExit NightDark
~~~

项目内来源为 B 组 v01 店内源件、C 组 v01 包装与纸浆贴图、D 组店徽及整合组 B01 套件。仅作本项目交接。UE 5.9 材质、碰撞、LOD、灯光曲线、纹理流送、交互、显存和帧率由整合组另验。

## C01 陶器店 · 单店试装

[源场景](B_SH003_v02_C01.blend) · [开店](Preview/B_SH003_v02_C01_Front.png) · [进店](Preview/B_SH003_v02_C01_Inside.png) · [落闸](Preview/B_SH003_v02_C01_Closed.png)

按 P02 横街 Plan.svg 与 Entrances.csv 定位，根对象 C01 | Controls 在 (−500,−3600,0)，局部 +Y 进入店铺。开间 800、进深 780 cm，居中门洞 264 cm。暂定顶面 345 cm，外轮廓待评审。沿用项目木色与陶土色，门头为原创陶罐浮雕图标，无新增店名字串。默认开放，选中根对象，Closed 设 1 落闸，设 0 收起。Interior、Sign、Public 分别控制店内、招牌和公共照明。卷帘和灯控相互独立，闭店图特意保留营业照明以核对遮挡。

- 导轨各占 2.9 cm，门口静态净宽 258.2 cm，灯条底高 269 cm。展示岛依控制图留出 264 cm。纵深 397 cm 处两圆台之间约 209 cm，按门心对称可用 208 cm。收银台在进店 564 cm 后，前方留有转身空间。
- [实际场景检测](QA/C01_Test.json) 覆盖 X=−100、Y=−4000 到 −3150 的 60 cm 宽走带，测试高度 1.4–210 cm。开店时中线入店 450 cm 无候选重叠，闭店时首先命中卷帘。门帘为 30 片 9 cm 高的联动件，收纳动作在罩内简化叠放，未做滚轴动力学或防夹测试。
- [20 种独立 FBX](C01_Catalog.csv) 包括 120 cm 货架、两侧橱窗、门楣、导轨、帘片、展示岛、三种台座、圆台、收银台、灯具与五款陶器。货架从左前底角定位，陶器从底心定位。模型均保留 UV0，材质参数和程序纹理在 Blender 节点中，移植 UE 需重建。14 组货架共用 Bay120，单独更换时先将实例网格转为单用户。
- [摆放表](C01_Layout.csv) 使用局部厘米坐标和绕 Z 角度，帘片记录闭合基准。PublicStudy 是前场地面试片，不导出。拼回 P02 时移除重复围护和试片，再与商场地坪、门楣及照明接口核对。开闭和布景测试限这一间，未制作 SH_001。
- [回读表](QA/C01_FBX.csv) 每件单独导入空场景，核验尺寸、原点、三角面、UV 通道和面法线长度；朝向仍需在引擎内复查。C01 模型为本轮原创，未引入第三方素材。

~~~bash
blender -b --python-exit-code 1 -P Source/C01.py
blender -b B_SH003_v02_C01.blend -P Source/Verify.py
blender -b B_SH003_v02_C01.blend -P Source/Export.py
blender -b B_SH003_v02_C01.blend -P Source/Render.py -- 70 7 C01_Front C01_Inside C01_Closed
~~~
