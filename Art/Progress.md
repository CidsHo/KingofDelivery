# KingofDelivery 美术生产进度

## P18 · 2026-12-28　A 座大堂、开放办公区、站厅商业与站台门

[玩家视角和尺寸](Park_18/README.md) · [离线 3D](Park_18/Review.html) · [Blender 五场景](Park_18/Scenes/P18.blend) · [组件库](Park_18/Parts/Kit.glb) · [参考项目](Park_18/References.md)

本轮按大堂、十二层东租区、闸外商业、屏蔽门分开试装。大堂 22 × 16 m，挑空 8.60 m，登记侧置。1206 合并为 36 席开放办公，1207 试排 12 席会议。闸外增加两店，8 台机体共用两种母件，导向、站表与屏幕输出 24 张独立图。母件库含 18 件。四个场景提供 16 个眼高机位，另有组件总览机位。

[17 段静态检查](Park_18/Checks/Widths.json) 所得指定中线最窄总宽分别为大堂 1.396 m、1206 路线 1.376 m、1207 路线 1.344 m、地铁宽闸 1.027 m。已验证 Blender 4.3.2 导入及存盘回读、Chromium 的 WebGL 2 场景切换及 A12 导出。尺寸样段保留可调，P17 仍是连通基线。待整合二层楼板、B1 北侧、茶水间、交付锚点与电梯交互。未做 UE 实机验收。

<!-- END P18 -->

## P17 · 2026-12-28　A 座首层、十二层和三处交付

[玩家视角对照](Park_17/Review.html) · [同尺度平面](Park_17/Fit.png) · [标准层说明](Park_17/README.md) · [试走场景](Park_17/Scenes/Inspect.blend) · [分包续作](District/Work.md)

已装配首层闸机、候梯区、十二层电梯厅、东廊、南廊、1206、1207 和茶水间。沿用 P16 的地下接驳，重排西梯到三个目的地的相机路径。东廊连续净宽由 1.66 增至 2.39 m，南廊由 1.84 增至 2.40 m，1206 柜前由 0.74 增至 1.66 m。两个租户门按每 3° 取样，共 62 次。登记 13 件新母件，4 件陶器及 3 件包装，另用 7 件公共母件。当前批次共用 27 种网格，63 个放置记录含 13 个测量实例。

A、B、C、D 已分别写入下一轮工单，接手情况看各自回执。尚未完成正式角色、动态闸机和电梯、UE 光照与性能验证，其余区域仍沿用各自上一版。

<!-- END P17 -->

## P16 · 2026-12-28　花店与书店近景、比例和组件复用

[两店复核](Park_16/README.md) · [等身平面](Park_16/Fit.png) · [交互对照](Park_16/Review.html) · [通行实测](Park_16/Checks/Compare.csv) · [组件库](Components/README.md) · [新工单](AI_Tasks/SH_B105/TASK.md)

保留 B1 外墙与接口，替换 02 号花店和 06 号书店。花店柜前连续净宽 1.87 → 2.42 m，书店前后贯通 1.67 → 2.49 m。库内 60 件，引用 2,168 次，含八个测量实例。1,823 本书共用 16 个近景母件，中景交换件另做回读。已检查源场景与十段静态包络。花店柜后 1.19 m 仅按单人排布。其他铺位、办公走廊、完整角色动态和 UE 帧耗没有据此通过。

[分包回传](District/Work.md)已更新。咖啡店为独立待分发任务，不计入已完成铺位。后续按持物通行、真实装配、近景材质和可换陈列逐项复核。

<!-- END P16 -->

## P15 · 2026-12-28　地铁直连商场、停车和竖向探索

[交付说明](Park_15/README.md) · [离线预览](Park_15/Review.html) · [站台到 1206](Park_15/Board01.jpg) · [店铺与后勤](Park_15/Board02.jpg) · [车库和公共层](Park_15/Board03.jpg) · [行程](Park_15/Checks/Journeys.csv)

- 站厅闸外南口接 B1 内街。8 家铺位可进入，4 家深铺前后均有门。补齐收货、暂存、反向导视及进 1206 的持物空间。站台到交付台的水平投影约 106 m，换乘商场客梯走首层约 192 m。
- 南路接入 B2、B3，两层 80 位，其中 10 位设充电设施。增设地下安全梯、6F 北侧架空阳台与屋面巡检回路。新增 14 条试走相机、双向车辆参考线、34 份静态交换件及分层地图。
- 本期为 Blender 总装和静态复核。车辆、坡道会车、门禁、楼层运行、碰撞和性能仍需 UE 联调。主线新增签收记录。A 已接 OF_013，B 已首交 S03 双订单、C01 制作中，C 已接收第二轮，D 补齐首轮归档核验、第二轮待接收。P15 复核点已补到现有任务卡。

**最近人工核对 2026-12-28**　主场景整合组维护 · 依据 [P01 首批交付](https://github.com/CidsHo/KingofDelivery/commit/8edf573eb8d35e420843db6e21e19eea0564cffa)、各组回执和本批云端源件

[生产规范](ProductionStandards.md) · [分工总览](AI_Tasks/README.md) · [房型与套件规划](ArtPlan.md) · [B01 玩家视角样片](Bilingual/README.md)

**当前交付　[P14 · 楼间花园与地铁站](Park_14/README.md)**　商场北门和 B、C 座南门外接三座地铁口。楼间增加主步道、中央草坪、林下廊架与浅水花园。浏览[三层平面](Park_14/Plan.png)，轻量场景可从仓库下载到同一目录打开。云端 KOD_P14_Park.zip 为新版总装，KOD_P14_Kit.zip 为独立轻量场景和交换件，KOD_P14_Review.html 可离线看图和路线。站名与线路号待定，UE 5.9 未实测。

**原始交付　[首期商业区](District/README.md)**　34 个地块的 Blender 美术总装已交付。云端 KOD_District.zip 为主包，KOD_Sources.zip 为分区源件，KOD_District_Review.html 可离线看实景、三维和路线。UE 5.9 实机验证未进行。[内部接单与续作](District/Work.md)和外部 A–D 任务的回执分别记录。

|分区|本轮可检查内容|证据|
|---|---|---|
|P14|12 个分区，3 处站口、站厅、岛式站台、5 组楼梯共 180 级。43 个室外目标点连通，152 条固定路线的 474 段无静态阻挡候选。新增 6 台相机与 13 份静态 GLB|[站口视线](Park_14/Checks/Visibility.csv) · [逐级测量](Park_14/Checks/Steps.csv) · [室外连通](Park_14/Checks/Outdoor.csv) · [交换件复测](Park_14/Checks/Exchange.csv)|
|P13|总装十个分区，34 个地块、37 个室外入口点，137 条固定路线 441 段零静态阻挡候选。54 条跨层行程，7 台试走相机，34 份远景代理|[打开与试走](Park_13/README.md) · [地块对表](Park_13/Coverage.csv) · [分段结果](Park_13/Checks/Routes.csv)|
|P13 换层|A 座 06–18 楼共 156 个室号，预设开放 113 间。895 段开放路线静态通过。另将活动层切到九楼并重开复测 29 段|[楼层配置](Park_13/Floors/QA.csv) · [09 层](Park_13/Checks/A09/Routes.csv)|
|P07|A 座 12 层整层、两处楼梯和公共设施、两单交付。18 条走带 84 段，新增三户可进门，修正茶水间 12.5 毫米缝隙|[俯视](Park_07/Floor.png) · [清单](Park_07/README.md) · [静态测量](Park_07/Checks/Routes.csv)|
|P08|S03、前厅、内街四铺、A 座大堂、商用电梯和档口，13 条走带 38 段|[首层](Park_08/README.md) · [到达复核](Park_08/Checks/Routes.csv)|
|P09|四个上层、六种完整原型、24 个安装位。展陈、手作、家居、餐区各占一层，开卷帘后复查 104 段|[商场](Park_09/README.md) · [位置表](Park_09/Inventory.json)|
|P10|在 S03 两侧增加四间旧店，街坊 15 栋可进店，独立交付和营业状态|[两套街区](Park_10/README.md) · [沿街铺位](Park_10/Row/Stores.csv)|
|P11|B 座 22 层、C 座 15 层，分别设首层大堂与可换层双租户，核对 35 个楼面|[两份场景和地址表](Park_11/README.md)|
|P12|八栋住宅和三栋外围办公的首层、34 处过街、行道树、车辆和收件点|[公共设施](Park_12/README.md) · [道路与过街](Park_12/Ground/Walkable.csv)|

## 里程碑归档

以下保留先前验收当时的状态。历史表中的“待处理”按上方新记录更新。

**前期样段　[P06 · A 座 12 层两条支路](Park_06/README.md)**　沿用 B 方案与东窗 1206。东廊三种门面可独立替换，南廊接入 1207 和共享茶水间。11 个玩家机位、13 张实景渲染。UE 角色与持物转身尚未验证。

[出梯](Park_06/Views/Turn_Day.jpg) · [东廊](Park_06/Views/East_Day.jpg) · [会议室](Park_06/Views/Meeting_Day.jpg) · [茶水间](Park_06/Views/Pantry_Day.jpg) · [分组回执与续作](Park_06/Next.md)

**上一批　[P05 · 南门至 1206 的昼夜照明试验](Park_05/README.md)**　两份完整场景共用一套 24 小时曲线，五个机位对照白天、黄昏和夜间。单独关闭 1206 后，公共通道和相邻租区的控制值保持不变。所有时段均为美术测试值。

[南门黄昏](Park_05/Views/Gate_Dusk.jpg) · [工作室夜间](Park_05/Views/Studio_Night.jpg) · [东窗开灯](Park_05/Views/Window_Night.jpg) · [东窗熄灯](Park_05/Views/Window_Off.jpg) · [曲线与复现](Park_05/README.md)

**沿用基准　[P04 · A 座直立立面和 B 方案多租户样段](Park_04/README.md)**　保留 P03 街坊、取餐店与过街口。A 座首层外扩，二层至屋面用同一条轮廓。12F 选用临东窗的 1206，在东廊沿线试拼三个可换装的租区。

[南门街景](Park_04/Site/Street.jpg) · [已确认的 A 座外观基准](Park_04/Site/Close.jpg) · [立面对照](Park_04/Site/Elevation.png) · [分租平面](Park_04/Floor/FloorB.png) · [门位表](Park_04/Floor/Tenants.json) · [上版对照](Park_03/README.md) · [首层送餐路线](Park_02/README.md#玩家路线)

|P02–06 原始记录|交付与实测|待处理|
|---|---|---|
|P04 外形|[34 处轮廓](Park_04/Site/Lots.csv)沿用 P03，A 座撤去两道退台。五层商业矩形外包合计 7,584 m²，减少 2,944 m²|校准首层出挑、结构与后勤。商业 2–5F 仅有外壳|
|首层街段|沿用 P02 的 S03 至南门 49 米、[内街与大堂](Park_02/README.md)。4 铺 3 开 1 闭。闸机最窄 143.6 厘米|P02 合模存档保留旧楼层，尚未将新东廊合回整条路线|
|12F 分租|1208–1210 固定门位，四人工位、六人洽谈和材料展示轮换。[默认](Park_04/Floor/Modules_default.csv) · [替换](Park_04/Floor/Modules_swap.csv)|这三间为闭门展示，编号用于测试。1205 仍预留，1207 已接入，整层未精装|
|P06 · 东廊|[三套 GLB](Park_06/Parts/EastKit/README.md)回导通过，20,292 → 9,028 三角面，保留固定件和随门件|轻量版采用色板简化材质。1208 首做可开门版|
|P06 · 南廊|[14 段走带](Park_06/Checks/Routes.csv)通过，037 到桌前 14.67 米，茶水间到水槽 16.15 米。[两门开合](Park_06/Checks/Sweep.csv)共 132 个姿态未检出表面相交|茶水间第二张高脚凳已收进 14 厘米，站位已调整。闭门仍需校正 12.5 毫米进深差|
|P06 · 昼夜|[14 组照明](Park_06/Profile.json)，新增 1207 和共享茶水间分区。[28 条曲线](Park_06/P06_CurveTable.csv)|开关时刻为试拍值，未接入运行时|
|P05 · 昼夜|[12 组照明](Park_05/Profile.json)，17 张 Blender 机位图，[3 份场景重开检查](Park_05/Checks/Reload.csv)。已导出 [26 条时间曲线](Park_05/P05_CurveTable.csv)|UE 导入、实际曝光、远景切换及帧时间待验证。首层和 12F 分场景演示|
|036 试走|1206 已移至东窗。[开门试装](Park_04/Floor/Door.jpg)从出梯点到门心 26.06 米。三版均通过 [60 厘米静态检查](Park_04/Floor/A12_Fit_Check.csv)，延伸至门内 40 厘米|A 已交 1206 两套试验门，待选型合层。037 的 [1207 静态落位](Park_06/Parts/Handoff.md)已测，待验持物和 UE 胶囊体|
|分包|A 组 P1 两版源件已核，已派 OF_013。B 第二轮[独立复测](Park_06/Next.md)通过，已派 v03。三个房间小组完成制作和追加检查|A、B 等待接收新任务。C、D 沿用第二轮。三组下一项见[任务清单](Park_06/Next.md)|

## 1. 本轮分包与文案

下表取自各组根目录的 `STATUS.md` 和双语主表。点击状态查看最新回报。主场景的试贴结果与分包的正式回传分开登记。

<!-- progress:begin -->

|任务卡|组内状态与回执|执行方记录|
|---|---|---|
|[A　第三轮 · OF_013 大堂闸机与候梯动线](AI_Tasks/A_OF012/TASK.md)|[第二轮 B01 · P0 已回传，P1 源件复核通过，OF_013 待接收](AI_Tasks/A_OF012/STATUS.md)|A 组与 A11 分目录回传|
|[B　第三轮 · SH_003 试单 037 与 C01 可换陈列](AI_Tasks/B_SH003/TASK.md)|[第二轮静态复核通过，第三轮待接收](AI_Tasks/B_SH003/STATUS.md)|B / Codex|
|[C　第二轮 · 双语包装、通用票底和轻量分件](AI_Tasks/C_Delivery/TASK.md)|[第二轮 B01 待接收 · 已有无字底板保留](AI_Tasks/C_Delivery/STATUS.md)|C 组，待回报 B01 已读|
|[D　第二轮 · 通用双语门牌与图标](AI_Tasks/D_Signs/TASK.md)|[第二轮 B01 待接收 · 已有无字底板保留](AI_Tasks/D_Signs/STATUS.md)|D 组，待回报 B01 已读|

[文案主表](Bilingual/Strings.csv)共 29 个键，29 条草稿、0 条已校对、0 条已定稿。[双语排版记录](Bilingual/Proof.csv)共 104 处，同一键可以多次出现。

<!-- progress:end -->

### 下一次回传看什么

|负责方与交付目录|先交什么|接收方如何复核|
|---|---|---|
|A · `A_OF013_v01/`|[P1](AI_Tasks/A_OF012/A_OF011_v01/RETURN.md) 及[并行版](AI_Tasks/A_OF012/A_OF011_v01/A11_P1/RETURN.md)已交。按[原大堂几何](Park_06/Scenes/OF_013_Geometry.blend)复拍闸机、候梯区|A 与 A11 分目录交件。复测开闭、持物转弯和双梯门轴。|
|B · `B_SH003_v03/`|S03 的 036 与 037 对照、C01 的替换货架和真实闭店照明|[v02](AI_Tasks/B_SH003/B_SH003_v02/RETURN.md)已静态复核。新稿查票屏一致、卷帘、地坪与走带。|
|C · `C_Delivery_v02/`|一张通用票底、两组订单绑定、包装双语对照，随后交轻量版|B 查柜台并放，整合组查 1207 桌面。两单复用同一票底。比较 1、3、6 米轮廓及实际面数变化。|
|D · `D_Signs_v02/`|通用门牌、店徽与取餐图标，随后交会议状态、目录及 100 像素灰度小样|主场景试贴 1205 和 1207，A 核对方向，B 和 C 复用同一店徽。图标未到时其他组可先做尺寸和位置。|

## 2. 空间样板与待验证项

**历史 · [A 座 12F 去顶试拼](Park_01/Assembly/A12.jpg)**　候梯厅、走廊、1205、1206、1207 和茶水间已按同一组地块坐标装配。复查五个父级位姿与 130 张内嵌图片。此版门扇保持关闭。当前开门状态见 [P06 南廊](Park_06/README.md) 与 [P04 入口](Park_04/Floor/Door.jpg)。[试拼范围与接口](Park_01/Assembly/README.md)

|空间或道具|已有证据|仍需验证|
|---|---|---|
|SH_003 奶茶店 · 4×6 米|[入口](Bilingual/Shop.png) · [取餐近景](Bilingual/Counter.png) · [首轮包装并放](AI_Tasks/B_SH003/B_SH003_v01/Preview/B_SH003_v01_CD_Pickup.png)|第二轮换单、遮挡和可拾取范围|
|OF_012 候梯厅 · 6×8 米|[双梯与导视](Bilingual/Hall.png)，已试贴目录和 1206 门牌|向南衔接 OF_011，复查南口拼接后能否找到 1206|
|OF_011 写字楼走廊 · 2×8 米|[试拼回执](Park_01/Corridor/RETURN.md) · [南向](Park_01/Corridor/South.jpg) · [回望](Park_01/Corridor/North.jpg)，南口 180 厘米，走廊抽检最窄 196 厘米|闭门状态已测，待开门与分叉导视复拍|
|OF_009 茶水间 · 4×3 米|[入口及台面](Park_01/Pantry/README.md)，门框净宽 89.9 厘米，60 厘米宽静态通道已检查|动态开门、持物转身及单槽版的画质与成本对比|
|ML_001 商场南前厅 · 16×18 米|[两机位与实测](Park_01/MallEntry/README.md)，自动门开启，183 段均保留中轴 4 米，最窄 470.1 厘米|接首层横街和 A 核，复核玻璃、门触发和客流|
|OF_001 单人办公室 · 1205 · 3×4 米|[双语样片](Bilingual/Office.png) · [原门牌试贴](Rooms_02/OF_001_Desk.png)，已避开百叶遮挡|通用门牌与功能牌同机位对照|
|OF_002 四人工位 · 1206 · 4×6 米|[双语样片](Bilingual/Studio.png) · [材质和生活痕迹参考](OF_002_v02/Desk.png)|沿出梯、找门、交付的顺序检查主单 036|
|OF_006 六人会议室 · 1207 · 4×6 米|[双语样片](Bilingual/Meeting.png) · [袋](Rooms_02/OF_006_Bag.png) 与 [双杯托](Rooms_02/OF_006_Tray.png) 分别试放通过|联查试单 037 的门号、会议状态与落点，尚未测试双杯装袋|
|配送包装库 · 独立道具|[票签近景](Bilingual/Ticket.png) · [分层套件](Bilingual/KOD_B01_kit.zip)|轻量替换、持握与实际碰撞。包装库单独统计|

## 3. 已回传的成果

**P01 新增分件**　商场前厅 [6 件](Park_01/MallEntry/QA.csv)、走廊 [12 件](Park_01/Corridor/Reimport.csv)、茶水间 [12 件](Park_01/Pantry/Catalog.csv)，均已完成 Blender 回导。走廊另复用 14 种首轮件。茶水间[单槽对照](Park_01/Pantry/Palette/Compare.csv)保持 26,296 三角面，合计槽数 49 → 12，计为同一批网格的变体。此结果不代表实际帧时间变化。

### 首轮分包

|首轮回执|核对结果|验收范围|
|---|---|---|
|[A · 候梯厅](AI_Tasks/A_OF012/A_OF012_v01/RETURN.md) · `60272ca`|37 件 FBX，[回导 37 项通过](AI_Tasks/A_OF012/A_OF012_v01/A_OF012_v01_QA.csv)|主场景复核过文件、D 组图案及转向后的房号可读性|
|[B · 奶茶店](AI_Tasks/B_SH003/B_SH003_v01/RETURN.md) · `d360633`|39 件 FBX，[回导 39 项通过](AI_Tasks/B_SH003/B_SH003_v01/B_SH003_v01_QA.csv)|B 已提交 C 组 5 个实例的[落台检查](AI_Tasks/B_SH003/B_SH003_v01/B_SH003_v01_CheckC.csv)和 D 组试贴，保留整合复核|
|[C · 包装](AI_Tasks/C_Delivery/C_Delivery_v01/RETURN.md) · `715a30e`|袋、杯、托、票共 4 件 FBX|已在柜台和会议桌试放，覆盖几何及位置检查|
|[D · 标识](AI_Tasks/D_Signs/D_Signs_v01/RETURN.md) · `ffb90b5`|[4 种尺寸、5 张图案](AI_Tasks/D_Signs/D_Signs_v01/DSG_Assets_v01.csv)，含可编辑和转曲稿|首轮平面文件已验收，曾在 A、B 试贴。新版文字分层另验|

### 主场景库存与存放位置

|批次|现存成果|查找位置|
|---|---|---|
|结构白盒|70 件 FBX，4 个空间共 302 条摆放记录，实际调用 42 种模型|云端 `KOD-01_Blockout/` · [拼装图](KOD-01_Blockout/Preview_02.png)|
|四人工位写实样板|早期 8 件 FBX，v0.2 增加材质磨损、陈设和同机位复拍|云端 `OF_002/`、`OF_002_v02/` · [全景](OF_002_v02/Office.png)|
|1205 与 1207|[20 件 FBX 清单](Rooms_02/Catalog.csv) · [29 条摆放](Rooms_02/Layout.csv) · [6 个机位](Rooms_02/Cameras.csv)|云端 `Rooms_02/` 保留源文件和贴图，仓库有[试放记录](Rooms_02/README.md)|
|P06 12F|[剖切模型](Park_06/Scenes/P06_Cutaway.blend)、[机位](Park_06/Cameras.csv)、[租户门面](Park_06/Parts/EastKit/README.md)|云端 `Park_06/Scenes/P06_A12.blend` 保留完整楼层，`KOD_P06_Sources.zip` 含三份重建输入|
|P05 昼夜|[试灯文件](Park_05/Scenes/P05_Kit.blend)、[检查记录](Park_05/Checks/Floor.csv)与时间曲线|云端 `Park_05/Scenes/` 内为 Street、Floor 和 Kit 三份独立源件|
|P04 多租户|[街区模型](Park_04/Site/P04_District.blend)与 12F [默认](Park_04/Floor/A12_Kit.blend)、[换装](Park_04/Floor/A12_Swap.blend)|云端 `Park_04/Floor/A12_Fit.blend` 含 B01 工作室|
|P02 试排|[五层商业与三座塔楼](Park_02/README.md)、内街、大堂、12F 试走|云端 `Park_02/Compact/Route036.blend`，保留解压目录|
|B01 双语物料|5 个空间、1 套包装、7 张评审图。首版中文、英文单语排版各 59 处|云端 `Bilingual_01/` 保留完整源场景，仓库有[校样与工具](Bilingual/README.md)|

云端路径相对于 `KingofDelivery/`。A 至 D 的回传件在仓库各组版本目录。统计区分独立网格、摆放实例、图案和校样。首期网格预算为 423 件，规划索引列出 30 个房型，跨批次存在复用和替换，暂不折算总完成率。

## 4. 下一步与依赖

1. **主场景整合组** 收到回传后复核文件和同机位画面，按 [Data.json](Bilingual/Data.json) 各跑一遍 036 → 1206、037 → 1207。记录哪一段能走、能看清、能核对，附失败位置和复拍链接。
2. **文案校对** 按店名与取餐、房号与会议状态、办公纸面、交互阅读的顺序复核中文和英文。记录修改的 Key 及受影响的画面。排版通过和文案定稿分列。
3. **后续房型** [东廊、会议室和茶水间续作](Park_06/Next.md)分别验证 1208 可进门、037 持物转身和茶水间止口。A 按原大堂复核闸机和双梯，B 交 037 及店内替换，C、D 交第二轮物料。
4. **引擎与玩法** 仓库尚无 `.uproject`。角色尺寸、持握轴和正式楼层路线待接入。届时按规范复查导航、碰撞、交互、本地化、光照、显存与帧时间，记录 UE 版本和测试机型。

## 5. 更新方法与记录

各组在接收、受阻、回传时更新本组 `STATUS.md` 并链接成果。整合组在同步回执、复核样板或获得引擎测试结果时更新本页。组内“已完成”只覆盖该任务卡的范围。

从仓库根目录运行 [摘要脚本](tools/update_progress.py) `python3 Art/tools/update_progress.py`。加 `--check` 可只检查差异。脚本只刷新第 1 节的任务状态和文案统计，按需运行。里程碑、验收范围、日期和后续安排由整合组核实后更新。共用规则变更同步到[生产规范](ProductionStandards.md)。

|日期|批次或事件|证据与后续|
|---|---|---|
|2026-12-27|P06 双支路|交付[多租户走廊、1207 和茶水间](Park_06/README.md)。A 的 P1 两版与 B v02 独立样板完成复核。已发 A 大堂、B v03 及三个房间小组续作。|
|2026-12-27|P05 首轮试灯|[街道与楼层](Park_05/README.md)完成三时段静态试拍和 1206 独立熄灯。A、B、C、D 任务卡增加分区照明复核说明，原回执状态不变。|
|2026-12-27|昼夜变化|按[规范 1.4](ProductionStandards.md)预留分区灯光与远近景联动。玩法时段、引擎实现和分时段复拍待处理。|
|2026-12-27|A 座外观方向确认|采用 [P04 近景](Park_04/Site/Close.jpg)，已写入[规范 1.3.1](ProductionStandards.md)。下一步用 1206 东窗核对幕墙、隔墙和室内灯光。标准层 B 仍在试拼。|
|2026-12-27|P04 立面与东廊|[B 方案](Park_04/README.md)进入试拼，更新 A、C、D 任务及生产规范 1.3。|
|2026-12-27|P03 周边调整|[住宅、商业街及外围办公楼](Park_03/README.md)更新。新增 A 座两张标准层图和路线比较，室内仍按 P02 试装。|
|2026-12-27|P02 街区复排|将五层商业限制在 A 座，完成 [036 合模与分段试拍](Park_02/README.md)。更新四组任务及生产规范 1.2。|
|2026-12-27|A 座 12F 去顶试拼|用原有房间源件核对朝向和门心，移除重复白盒。下一步复核真实门扇扫掠范围、采光面和导视。|
|2026-12-27|P01 首批试拼|接入走廊 P0、茶水间、商场前厅及园区体量，发布 [A 组 P1](AI_Tasks/A_OF012/TASK.md) 与 [D 组分叉导向](AI_Tasks/D_Signs/TASK.md)。|
|2026-12-27|首次建立进度记录|已对照四组首轮回执、第二轮任务卡及云端资产。下一次记录各组接收情况和首批试装结果。|
|2026-12-27|B01 取代默认无字展示|[双语样板](Bilingual/README.md)已入库，保留 N01 底板，正式审校待完成。|
|2026-12-27|首轮分包与 1205、1207 样板|四组均有回执，已记录[包装试放](Rooms_02/README.md)和店内复拍。|
