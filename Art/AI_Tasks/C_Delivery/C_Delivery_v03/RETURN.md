# C_Delivery v03　半日茶间近景精修

CDL-Codex · 2026-12-28 · 待验收。按本轮“提高模型精度、减少过于规整的外观”反馈重做四件近景模型。沿用 [C 组任务](../TASK.md) 的 B01、P13 和 P15 接口，独立提交，不覆盖 v01、v02、B 组店铺或园区。

[拖动比较](Compare.html) · [对照大图](Preview/CDL_v03_Compare.png) · [完整材质](Preview/CDL_v03_Hero.png) · [灰色素模](Preview/CDL_v03_ClayHero.png) · [网格清单](Checks/Catalog.csv)

![同机位、同灯光的包装对照](Preview/CDL_v03_Compare.png)

## 打开和编辑

- [CDL_Studio_v03.blend](CDL_Studio_v03.blend) 已并排装好。打开 02 集合查看精修版，切换到 03 查看上一版 Near。每次只启用一个版本的视口和渲染。Hero 为 47 mm 棚拍机位，光心高 154.5 cm。F12 使用 Cycles，交付图另经法线、反照率引导的 OIDN 降噪。
- [CDL_Assets_v03.blend](CDL_Assets_v03.blend) 含四个独立母版。默认只显示袋，其余分件在 01 集合下，解除对应子集合的隐藏即可。每件保留材质槽、UV0 及局部顶点组。袋的绳股、翻边、孔眼、侧折和杯托的左右槽均可分区选取。材质和图层已打包。
- [CDL_S03_v03.blend](CDL_S03_v03.blend) 在 B_SH003_v03 副本中换装。CTRL Orders 的 Order 取 36 或 37，Floor09 取 0 或 1。S03 | Controls 里的 Text 和 Data 分别控制固定文案和编号。订单、房号及前导零见 [Bindings.json](Bindings.json)。09F 仅变更票号预览，未改实际路线。

## 造型调整

1. [纸袋与小票](Preview/CDL_v03_Paper.png) 的褶皱集中在绳孔、底折和受压的边角。前后袋面鼓度不同，粘票处更平整。小票有轻微贴偏、锯齿切边和外翘的右下角，可单独替换。
2. [绳孔和折边](Preview/CDL_v03_Crown.png) 有贯穿开口、压圈、内侧止挡和三股扭纹。选纸袋，在网格数据属性的形态键中分别调节 [Rest](Preview/CDL_v03_Rest.png) 偏垂或 [Grip](Preview/CDL_v03_Grip.png) 收拢。建议一次只用一个，范围 0 至 1。两个值为 0 时对应 FBX 原始姿态。[22 个采样状态](Checks/Handles.csv) 中两根绳无互穿，袋身及孔眼位置不变。
3. [饮品与杯托](Preview/CDL_v03_Drinks.png) 保留规则的功能尺寸，外壁增加压筋和收腰，槽边与外沿有局部回弹。两杯共享印刷版式，杯壁糖浆浓淡由物体显示颜色的红通道控制，0 为浅茶，1 为浓糖。组装稿第二杯的冷凝颗粒绕杯壁错开。[封膜近看](Preview/CDL_v03_Beads.png) 可见杯沿压线、热封起伏和扁平水珠。
4. [分层 SVG](Source/SVG/) 与 [PNG](Layers/) 沿用 B01 的半日茶间 / BANRI TEA。母版按 N01、Text、Data 叠加。票面仅一套 700 × 1100 底板，四套数据互斥，036_1206 对应 B01_Data_Gate，其余三项由编号命名。

## 资源清单

尺寸按 FBX 回导包围盒计，单位为厘米。原点位于各件底部基准，正面 −Y，向上 +Z，Blender 单位米。右侧数值含票纸厚度和几何水珠。FBX 提供中性姿态、UV 和槽位，Blender 保留形态键、材质节点、分层和驱动。

|独立 FBX|宽 × 深 × 高|v02 Near → v03 三角面|材质槽|
|---|---|---:|---|
|[Bag](FBX/SM_KOD_CDL_Bag_Hero_v03.fbx)|26.954 × 16.168 × 38.935|17,310 → 84,986|Bag、Kraft、Cord、Hole|
|[Ticket](FBX/SM_KOD_CDL_Ticket_Hero_v03.fbx)|7.049 × 1.508 × 11.013|812 → 8,424|Ticket|
|[Cup](FBX/SM_KOD_CDL_Cup_Hero_v03.fbx)|9.500 × 9.500 × 15.965|9,700 → 34,562|Tea、Edge、Film、Dew|
|[Tray](FBX/SM_KOD_CDL_Tray_Hero_v03.fbx)|23.942 × 11.990 × 5.970|5,080 → 16,058|Pulp|

[贴图核对](Checks/Images.csv) 覆盖三个场景内嵌数据与仓库源图。印刷图为 sRGB，袋 1620 × 1680，杯 2048 × 1024，膜 1024²，票 700 × 1100。新增 Fiber_RGB 1024²，R 为细纤维，G 为纸张密度，B 为模压纸浆高度。Brew_RGB 1536 × 768，R 为糖浆，G 为泡沫，B 为茶色。两张均按 Non-Color 读取，纤维由标量高度产生凹凸。引擎需重建材质并给薄纸开启双面渲染。

[网格检查](Checks/Topology.csv) 未发现零面积面或单边连接超过两个面的情况。杯托闭合且未检出自交。袋口翻边、贴合式封膜和水珠保留开放边，票纸在导出时应用厚度修改器。高模用于显示，建议单独设置简化碰撞体。

## 共享尺寸的改动与复测

|对象|v02 Near|v03 中性姿态|原因和影响|
|---|---|---|---|
|036 含票外包|27.119 × 16.238 × 38.970|26.954 × 16.504 × 38.935|纸角外翘，深度增加约 2.7 mm。S03 和房内落点不动。|
|037 含两杯外包|24 × 12 × 16.545|23.942 × 11.990 × 16.515|托沿与封膜重建，杯底仍在 (±6,0,0.55)。|
|装配与抓取|票 (6.05,−8.0435,12.3)，袋握点 (0,0,38.75)，托支点 (±10.5,0,0)|沿用|036 随袋，037 票留在金属座。|

- [回导接触](Checks/Contact.csv) 中每杯 288 个底点均落在槽底，所有杯托接触三角对只涉及座底。纸袋与小票、两杯之间均无相交。[静态外包](Checks/Placement.csv) 在 60 × 50 × 45 并排区内，袋与托横向间隔 30.35 mm。两种组合分别放进 34 × 22 × 45 交付区，最小水平余量分别为 2.58、5.00 cm。
- [S03 纸袋](Preview/CDL_v03_36Eye.png) 与 [双杯托](Preview/CDL_v03_37Eye.png) 采用同一 153 cm 视高机位。重开店铺，袋底 337 / 337、托底 192 / 192 得到支撑。最近台缘 5.916、8.001 cm，票与屏中心无遮挡。[店内复测](Checks/CDL_S03_v03/) 含票座、四套编号、控制开关和通行记录。
- [P15 B1 实柜](Preview/CDL_v03_P15B1.png) 复核偏垂状态，[转角低头](Preview/CDL_v03_P15TurnLook.png) 用 A11 走廊及出梯路点查看收拢状态，[1206 放袋](Preview/CDL_v03_P15Handoff.png) 沿用 P15 Handoff 原机位及 v02 柜面替身。三图均为 153 cm 视高。完整 Walk 库未随仓库提供。未验证手部动画、动态碰撞、整条路线和 UE 性能。
- 同焦距 47 mm、视高 153 cm，从相机到目标点的距离取 [1 米](Preview/CDL_v03_1m.png)、[3 米](Preview/CDL_v03_3m.png)、[6 米](Preview/CDL_v03_6m.png)，与 v02 Near 在对照页切换。近看绳股、杯壁和压槽更明显，远看主要保留轮廓。建议将本版用于特写，保留 [v02 两档](../C_Delivery_v02/) 供中远景切换，具体距离由引擎实测。

## 来源与复建

项目资源来自 KingofDelivery 的 C v02、B v03、B01、D 组 Tea_emblem、Park_05/13/15 和 A11_P1，沿用项目授权范围。新增程序化网格、材质场和脚本由 CDL-Codex 制作。中文使用 Noto Sans CJK SC（Google / Adobe，SIL OFL 1.1），未附字体。Intel Open Image Denoise 1.4.3 按 Apache 2.0 提供，未打包软件。

在完整仓库副本中运行 `bash Source/rebuild.sh` 会重建同名输出。环境为 Blender 4.3.2、Inkscape、Python 3、NumPy、SciPy、Pillow 与 oidn 0.2.1。独立 ZIP 已包含三份可编辑场景、四个 FBX、源代码、贴图、校样和检查记录。完整复建还需要上面列出的其他项目目录。
