# B_SH003_v03 · 双订单取餐与可换陈列

B 组，2026-12-28，待验收。以 main 44c83cf、任务卡 e60abf6、P06 静态复核和 P13 的接口为基准。v02 源件继续保留。使用 Blender 4.3.2，单位米。当前验收范围为 B 组独立场景。

## S03 · 先验 037

[打开可编辑店铺](B_SH003_v03.blend)，下载时带上同级 Materials。选中 CTRL Orders，将自定义属性 Order 设为 37 或 36。默认显示 037。S03 | Controls 的 Text、Data 分别控制固定文案和编号，PickupScreen 控制屏幕，Open 控制双门。下列 Eye 2 与 Exit 均沿用 v02 视高 153 cm、原位姿及焦距。近看票面时用另设的 Ticket view。

|试单与去向|原机位取餐|屏幕与小票近看|Text、Data 同关|
|---|---|---|---|
|037 → 1207 会议室|[双杯托](Preview/B_SH003_v03_Pickup037.png)|[台上票座](Preview/B_SH003_v03_Detail037.png)|[无字](Preview/B_SH003_v03_Blank037.png)|
|036 → 1206 设计工作室|[纸袋](Preview/B_SH003_v03_Pickup036.png)|[随袋小票](Preview/B_SH003_v03_Detail036.png)|[无字](Preview/B_SH003_v03_Blank036.png)|

[原出门机位](Preview/B_SH003_v03_Exit.png) 已去掉临时街道、过街线、试景立面和校准集合，窗外留空。商品和票面互斥，订单不会同时占据取件位。037 只移动 P13 Pickup 037 下的托和两杯，金属票座与票留在店内。036 移动 P13 Pickup 036 下的袋和票。

### 拼装与复测

- 在 P13 的 Street 分区副本中替换原 S03 店内模块。先移除原店和原 CTRL Orders，避免重叠。保留 Props 分区的 S03 street fascia 和 S03 Fascia.Text，门头不随本店重复安装。依据[整合组门头记录](QA/Header_P13.csv)，遮檐最低 255.9 cm，高于 210 cm 测试上界。本轮未在全区库复测门头。合区时将试灯交给场景时钟，避免重复补光。
- 取件点采用 P13 新基准，世界坐标 (−20.365, −83.840, 0.980) m，局部坐标 (236.5,384,98) cm。替代 v02 并摆姿态，柜体和门心不动。玩家站位 (−20.38, −83.30)，手伸向 −Y，水平距离 54.02 cm。退 33 cm 接原路线。
- [台面与遮挡](QA/Handoff.csv) 中袋底 152/152、托底 167/167 个触底点得到支撑，最小柜沿余量 5.927、8 cm。[包装内部](QA/Internal.csv) 与柜面固定件未检出三角相交；票面和收银屏中心视线无遮挡。新票座尺寸 10 × 7.3 × 1.2 cm，底心轴，1 个金属槽，108 三角面，[FBX](FBX/SM_KOD_B03_VoucherShoe_v03.fbx) 和 [回读](QA/S03_FBX.csv)。
- [两单各四段走带](QA/Walk.csv) 宽 60 cm、离地 1.4–210 cm，开门时零候选重叠。把手间净宽 148.2 cm，门楣底 215 cm。[扫掠](QA/DoorSweep.csv) 每度采样，包装底心在世界 (−21, −81.25, 0.90) m 等门。袋及托外包盒距门扇外包盒最近分别为 52.58、55.19 cm。门开足后沿门心直线移动至 Y=−79.15 m，两者最小侧余量分别为 60.54、62.10 cm，平移扫过的包围盒未命中固定网格三角包围盒。高度、等候点为本次测试假设，不含手臂、转身与动态抓取。
- [携带与灯控](QA/Carry.json) 及 [8 组文字、数据与屏幕组合](QA/Controls.csv) 在重开场景检查。只确认店内驱动和静态几何，整街组装、UE 碰撞、流送、性能、运行时门控与文案定稿仍待整合。

### 字段、来源与复现

[字段映射](QA/Fields.csv) 和 [图层记录](QA/Images.csv) 对照 Art/Bilingual/Data.json 的 orders.Shop 与 orders.Alternate，由 room 引用 rooms，保留前导零。透明图与 SVG 见 Layers。屏幕层 960 × 480，票面层 700 × 1100，颜色 sRGB，透明度单独接入。文字与图案继承 B01，使用 Noto Sans CJK SC，SIL OFL 1.1，未附字体。C 组 v01 包装和 B 组 v02 店铺复用。S03.py 与 CheckOrders.py 基于项目 Park_13/Orders 的 orders.py、QA.py。本组从 B01 分层套件读取 037 票面与图标，屏号沿用 P13 输出，保留材质驱动。更新文案或换编号需先由主表重新生成图层。

在交付目录副本中运行下列命令，ART 指向项目 Art 目录。脚本会重写同名产物。预览使用 Cycles，降噪依赖 Intel Open Image Denoise 2.3.3，Apache 2.0，oidnDenoise 需在 PATH。场景本身可禁用自动执行脚本打开。

~~~bash
python Source/Fields.py "$ART/Bilingual/Data.json"
blender -b ../B_SH003_v02/B_SH003_v02.blend -P Source/S03.py -- "$ART/Bilingual/Data.json"
blender -b B_SH003_v03.blend -P Source/CheckOrders.py -- "$ART/Bilingual/Data.json" "$ART/Park_08/Routes.json"
blender -b B_SH003_v03.blend -P Source/Carry.py
blender -b B_SH003_v03.blend -P Source/Export.py
blender -b B_SH003_v03.blend -P Source/Render.py -- 80 6 Pickup037 Pickup036 Blank037 Blank036 Exit
blender -b B_SH003_v03.blend -P Source/Render.py -- 85 6 Detail037 Detail036
~~~

## C01 · 可换店陈列

[打开场景](B_SH003_v03_C01.blend) · [开店](Preview/B_SH003_v03_C01_Open.png) · [闭店](Preview/B_SH003_v03_C01_Closed.png) · [店内](Preview/B_SH003_v03_C01_Inside.png) · [原陈列](Preview/B_SH003_v03_C01_BayOriginal.png) · [同机位替换后](Preview/B_SH003_v03_C01_Bay.png)

在 Street 的一层 C01 使用，门心 (−100,−3600,0) cm，开间 800、进深 780 cm。保留 v02 门槛、卷帘、两侧橱窗与 14 组 Bay120，未修改 C02 至 C04。C01 | Controls 中的四项控制如下。

|控制|使用方法|
|---|---|
|GlassSet|1 显示新陈列，0 恢复陶器。背板、层垫和金属条共用 Bay120 的安装原点与旋转。商品以底心放置，层垫比原层板抬高 0.65 cm。|
|Closed|0 开门，1 落闸并联动关闭店内灯、层架灯和店招。开门后恢复各灯组独立输入。|
|Public|内街参考灯独立控制，默认开启。拼入已有照明时只保留一套公共灯。|
|Shell|1 用于独立审看，0 隐藏可选外壳及公共地面试片。拼入前检查现有墙、顶、地坪，按需要从 06 Optional shell 单独取回缺少的件，移除 07 Optional ground 试片。|

### 陈列与开销

玻璃器皿包括带塞竖棱水壶、琥珀色对杯、高脚对杯与浅碗，另有深浅两款无字礼盒。通透度和表面反射保存在 Blender 节点，FBX 保留 UV0 和材质槽，UE 需重建透明材质。围护拆成西墙、东墙、后墙、顶板和室内地面，沿用 C01 店铺局部原点。新增模型为本组原创。

[换装表](C01_Swap.csv) 以局部厘米和绕 Z 角度记录，共用架体记作 Both。按[场景回读](QA/C01_Audit.txt)核对 378 条放置记录，包括 14 个共同架体、164 件原陈列、14 组可拆内衬和 186 件新商品。建模模板原点未计入。详细数据见[分件参数](C01_Catalog.csv)、[成本表](C01_Cost.csv)和 [FBX 回读](QA/C01_FBX.csv)。

|陈列范围|独立网格|去重三角面|去重网格槽数之和|摆放三角面|摆放槽数之和|
|---|---:|---:|---:|---:|---:|
|原陶器与共同架体|6|11,960|17|394,008|511|
|新商品、内衬与共同架体|8|13,600|25|370,756|714|
|增减|+2|+1,640|+8|−23,252|+203|

统计不含固定店装、分离围护和预览地面。重复摆放按实例累计。材质槽数不能直接推算渲染调用次数。新方案三角面减少，透明材质和更多材质槽仍需在整合场景测性能。

### 通行与开闭

[走带与灯控](QA/C01_Route.csv) 测试世界 X=−100 cm，Y 从 −4000 到 −3150 cm，宽 60 cm、离地 1.4–210 cm。两套开店陈列均无三角面包围盒阻挡，进店深度 450 cm。闭店均命中 24 片卷帘，店内与店招光源合计从 790 W 降到 0 W，层架发光归零，公共光源保持 670 W。开闭图使用相同镜头与曝光。[几何记录](QA/C01_Check.json) 未发现新商品彼此三角面相交或丢图。未模拟卷帘防夹、玻璃物理、整街照明或运行时碰撞。

~~~bash
blender -b ../B_SH003_v02/B_SH003_v02_C01.blend -P Source/C01.py
blender -b B_SH003_v03_C01.blend -P Source/CheckC01.py
blender -b B_SH003_v03_C01.blend -P Source/C01_Audit.py
blender -b B_SH003_v03_C01.blend -P Source/Export.py
python Source/C01_Cost.py
blender -b B_SH003_v03_C01.blend -P Source/Render.py -- 73 7 C01_Bay C01_Open C01_Closed C01_Inside C01_BayOriginal
~~~
