# 首期商业区 · 区域交付索引

## P15 · 从站台到 1206

[场景与相机](../Park_15/README.md) · [B1](../Park_15/B1.svg) · [车位](../Park_15/Bays.csv) · [34 个交换件](../Park_15/Exchange/Map.csv) · [试走预览](../Park_15/Review.html)

本版整合直达办公梯、经商场回首层、四面地面入口、两层车库和后勤楼梯，另有 6F 阳台和屋顶检修路线。云端完整包 KOD_P15_Park.zip 使用 Scenes/Walk.blend，仓库精简版使用 Inspect/Junction.blend 和六个 Blocks。保持两版各自的相对路径。

[生产进度](../Progress.md) · [分工实录](Work.md) · [首期地块表](../Park_04/Site/Lots.csv) · [外形与标高](../Park_04/Site/Envelope.csv) · [制作规范](../ProductionStandards.md)

## P14 新版总装

[三层平面](../Park_14/Plan.png) · [试走相机与地下空间](../Park_14/README.md) · [景观表](../Park_14/Beds.csv) · [交换分件](../Park_14/Exchange/README.md)

从商场北门往 A 口，或从东、西两侧办公楼分别去 B、C 口。站厅南侧可以不经过闸机穿行。白天可走地面树荫道，中央草坪和东侧水庭留出停留空间。云端 KOD_P14_Park.zip 的 Scenes/Park.blend 含原来的室内，仓库 Park_14/Inspect/Visit.blend 只用远景替身表示周边建筑，需一起下载 Park_14/Blocks。

## P13 总装入口

[总装说明](../Park_13/README.md) · [逐地块清单](../Park_13/Coverage.csv) · [分区载入](../Park_13/Checks/Loaded.csv) · [门外路径](../Park_13/Checks/Outdoor.csv) · [订单行程](../Park_13/Checks/Journeys.csv) · [远景代理](../Park_13/Proxy/README.md)

|园区晨景|南门过街|商场二层|
|---|---|---|
|![A 座](../Park_13/Views/Vista_Day.jpg)|![过街](../Park_13/Views/Cross_Day.jpg)|![商场](../Park_09/Views/L2_Main_Day.jpg)|
|![取餐](../Park_13/Views/Store_Day.jpg)|![门厅](../Park_13/Views/Lift_Day.jpg)|![夜景](../Park_13/Views/Campus_Night.jpg)|

云端打开 KOD_District_Review.html，实景浏览下选择“送餐”，按方向键逐步经过柜台、路口、内街和电梯。楼层平面可切换 18 条室内路线。三维总览使用 34 个代理的真实网格，可选单栋和查看夜窗。KOD_District.zip 内的 Scenes/Walk.blend 提供七台可拖动的路线相机。大模型放在云端总装包和 KOD_Sources.zip 中。

## 从街铺到办公室

区内共 34 个地块。A、B、C 为园区塔楼。S01–05 保留一段低层旧街，R01–15 形成其余商业街面。H01–08 和 W01–03 构成住宅、外围办公和园区的过渡。A 座一层外扩，二至十八层上下一条幕墙线。商场占下面五层，办公室从第六层开始。

|交付区域|入口与复核|交互边界|
|---|---|---|
|[A 座标准层](../Park_07/README.md)|[俯视图](../Park_07/Floor.png) · [1208](../Park_07/Views/Print_Day.jpg) · [1209](../Park_07/Views/Consult_Day.jpg) · [1210](../Park_07/Views/Samples_Day.jpg)|电梯厅及四向走道、12 个房间或租区、茶水间、卫生间、楼梯和服务区。1206 收袋，1207 放双杯|
|[街边取餐与大堂](../Park_08/README.md)|[柜台](../Park_08/Views/Take_Day.jpg) · [内街](../Park_08/Views/Arcade_Day.jpg) · [扶梯和客梯](../Park_08/Views/Court_Day.jpg)|取件、过街、门厅、内街、闸机和候梯，四个可营业铺位，东侧商业交通、西侧后勤和寄存、北侧接待|
|[商场二至五层](../Park_09/README.md)|[楼层配置](../Park_09/Inventory.json) · [运营位置](../Park_09/Checks/Routes.csv)|四个楼层的公共区和组合陈列各有主题，客梯换层。24 个位置复用 6 类完整内装。各层各有一家初始停业|
|[S 与 R](../Park_10/README.md)|[旧街](../Park_10/Old/Routes.json) · [其他店铺](../Park_10/Row/Stores.csv)|20 个可进店面，其中 S03 由 P08 提供。街铺楼上用于窗景和轮廓|
|[B、C 两座](../Park_11/README.md)|[B 首层](../Park_11/B_Lobby.png) · [C 活动层](../Park_11/C_West.png)|两套办公大堂、两套可换层的双租户布局。保留不同标高、屋顶与分区夜窗|
|[住宅、外围办公和公共空间](../Park_12/README.md)|[住宅入口](../Park_12/Edge/Home.png) · [北园过街](../Park_12/Ground/Ground_Cross.png) · [装卸](../Park_12/Props/Unloading.png)|11 栋首层门厅与交接位置。其他住宅楼层、天空轮廓和设备间按可见外景处理。道路、过街、休憩、停车、取件和装卸独立装配|

楼层使用共享基础结构和有差异的陈设。平移一个楼层或更换色板不计作一套新房间。街区内可交接地点、可进入的首层与背景建筑上层在表中分别标明。当前验收范围为可重建的 Blender 美术源件、分区几何、灯光、变体与位置数据。UE 5.9 实机拾取、轮换逻辑、碰撞、导航、性能和资产导入需在项目工程中复核。
