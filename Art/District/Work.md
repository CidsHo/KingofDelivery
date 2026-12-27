# 首期园区 · 整合分工和交接

## P18 · 2026-12-28　新样段与既有分包的接口

[审查图与平面](../Park_18/README.md) · [源件库](../Park_18/Parts/Kit.glb) · [平面图形与站表](../Park_18/Graphics) · [复建及合装边界](../Park_18/Build.md)

P17 的四项续作仍按原工单记录。此处补充适配信息，原始回执不变。合装前保留旧总装。

|组别|下一次交接时一起检查|
|---|---|
|A|首层与十二层西梯中心 x = −13.46 m，保留核心筒内真实门套高度。核对上方挑空与梁板。|
|B|店面先用成列货架校核空间，再替换近景商品。保持退界、收银与补货路线。|
|C|1206 入口已改至开放租区。旧室内交付点需重定位，先按携袋角色复核。|
|D|1206、1207 门牌按可替换图层交付。站表遵循同一规则，提供双向贴图及文案表。|

<!-- END P18 -->

## P17 · 2026-12-28　合入内容与下轮任务

基于仓库 198fb46 及此前回执。以下按主场景实际采用范围记录。四个续作已写入各组 TASK.md，仍待接手。既有 STATUS.md 保留执行方原始回执。上游的导入报告、游戏性能和完整关卡验收分开记录。

|组别|本轮采用|后续任务|
|---|---|---|
|[A · OF_013 v02](../AI_Tasks/A_OF012/TASK.md)|大堂已装回 Street，十二层保留原轿厢。西梯前门框间距首层 1.377 m，十二层 1.362 m。|电梯厅的两档门套和按钮面板 · `A_OF014_v01`|
|[B · SH003 v04](../AI_Tasks/B_SH003/TASK.md)|本轮使用了 C01 的四件陶器，旧店整架继续保留。|C01 器皿与公共货架的替换试装 · `B_SH003_v05`|
|[C · Delivery v03](../AI_Tasks/C_Delivery/TASK.md)|已装 036 静置袋与小票，走廊使用 v02 Lite。1207 屏幕下放了一件 v03 外带杯。|036 持袋和 037 双杯的交付状态 · `C_Delivery_v04`|
|[D · Signs v02](../AI_Tasks/D_Signs/TASK.md)|1207 的分体牌和滑块已安装。源件在空闲、使用中与关字三种状态复查。|1206 配套标牌及 1207 中景件 · `D_Signs_v03`|

[全层试走](../Park_17/Scenes/Inspect.blend) · [公共库](../Components/README.md) · [新增母件](../Park_17/Parts/Registry.csv) · [交付规范](../ProductionStandards.md)

SH_B105 咖啡店依旧为单独场景。分包人员、执行时间和提交号待各组主动回填，无额外认领记录。

<!-- END P17 -->

## P16 · 2026-12-28　分包回传快照

按仓库 d80bebb 及此前的回执核对。各组源件以仓库版本为准，云端小包含当前场景依赖。合并范围与分包自身报告分开登记。

|组别和回执|已收到|本轮使用或下次复核|
|---|---|---|
|[A · OF_013 v02](https://github.com/CidsHo/KingofDelivery/blob/7282164/Art/AI_Tasks/A_OF012/A_OF013_v02/RETURN.md)|闸机、软包、轿厢、室内绿植|待比对办公大堂与 12F 候梯口。先用持袋人模检查对向会车及开门扫掠。|
|[B · SH003 v03](https://github.com/CidsHo/KingofDelivery/blob/7282164/Art/AI_Tasks/B_SH003/B_SH003_v03/RETURN.md)|S03 双订单、C01 可换陈列|本轮引入三款 C01 器皿。复查 120 模块接口与库存差异，保留旧架。|
|[C · Delivery v03](https://github.com/CidsHo/KingofDelivery/blob/d80bebb/Art/AI_Tasks/C_Delivery/C_Delivery_v03/RETURN.md)|新增四件近景模型和可调提绳|本轮仍引用 v02 Lite 杯袋。新近景件待复核。正式手骨挂点、抓取和手臂摆动待测。|
|[D · Signs v02](https://github.com/CidsHo/KingofDelivery/blob/7282164/Art/AI_Tasks/D_Signs/D_Signs_v02/RETURN.md)|1207 分体门牌、站口灯箱和双语复查|待装到原墙检查滑块、背面、夜间和关字。|
|[新工单 SH_B105](../AI_Tasks/SH_B105/TASK.md)|已准备提示词、技能和起步现场|由发包人分配。尚无领取人，不计完工。|

A 至 D 均有提交。此处不代填签收，不代表整组资产已装进总场。下一轮公共空间先排 12F 电梯至 1206/1207 转角，再排茶水间和办公工位。

<!-- END P16 -->

**P15 · 2026-12-28**　整合组交付[联通场景及分件](../Park_15/README.md)。[A](../AI_Tasks/A_OF012/STATUS.md) 已接 OF_013，[B](../AI_Tasks/B_SH003/STATUS.md) 已[首交 S03 双订单](https://github.com/CidsHo/KingofDelivery/blob/80b1427/Art/AI_Tasks/B_SH003/B_SH003_v03/RETURN.md)，与本期 South 路线起点相符，待单独装配复核，C01 仍在制作，[C](../AI_Tasks/C_Delivery/STATUS.md) 已接包装 v02。[D](../AI_Tasks/D_Signs/STATUS.md) 补齐首轮归档核验，第二轮仍待接收。沿用各组已读基准，增加 P15 候梯、背面、持物、转向和双语灯箱复核位置。

**P14 · 2026-12-28**　整合组在[原总装](../Park_13/README.md)基础上交付[站体与景观](../Park_14/README.md)、入库用静态分件、6 条相机路线和全区复查。地面、车站和绿地同步替换。A、B、C、D 各组未见新回执，沿用原任务编号。将新增站名、出口与关字样例补充到 D 组现有任务中。

**2026-12-28**　表内整合组交付均已验收。外部 A、B 维持第三轮待接收，C、D 维持第二轮待接收。本次已将新基准写入四组任务卡，不改动原回执或代填签收。外部分件后续可独立替换。

[总交付表](README.md) · [对外任务卡](../AI_Tasks/README.md) · [上轮三项续作](../Park_06/Next.md)

整合组按实际场景文件接收。仓库 A、B、C、D 的任务与本表分别记账。暂时未收到回传时，用已经交付的源件继续装配，保留原任务编号和复核入口。

|整合分组|上轮关闭项|接续工作与交付|
|---|---|---|
|东廊和服务|[1208–10 门轴、三套室内](../Park_07/East/README.md)|[C02 图书](../Park_08/C02/README.md) → [维修和美发](../Park_09/Services/README.md) → [B、C 楼](../Park_11/README.md) → [路面、市政和绿化](../Park_12/Ground/README.md) → [S03 试单切换](../Park_13/Orders/README.md)|
|会议与零售|[036 / 037 持物和落位](../Park_07/Delivery/README.md)|[C03 箱包](../Park_08/C03/README.md) → [服装和运动](../Park_09/Retail/README.md) → [R01–15](../Park_10/Row/README.md) → [H、W 过渡](../Park_12/Edge/README.md) → [全区远景文件](../Park_13/Proxy/README.md)|
|茶水间和餐饮|[止口遮光、压把、锁舌](../Park_07/Pantry/README.md)|[C04 香氛](../Park_08/C04/README.md) → [面馆和烘焙](../Park_09/Food/README.md) → [旧街四户](../Park_10/Old/README.md) → [停放和街角](../Park_12/Props/README.md) → [A 座层号、租户和装修组合](../Park_13/Floors/README.md)|
|主场景|[12 层整合](../Park_07/README.md)、采光、办公工位、服务空间和走带|[取餐门厅与首层商业](../Park_08/README.md) → [二至五层](../Park_09/README.md) → [分区装配、换层、连通性、昼夜、玩家视角与源包](../Park_13/README.md)|

每次合层前先读各自的 README、位置表及控制器名称，保留原始回传。交接记录含误差时保留单位，商务楼层使用完成面标高。调门和灯应在工作文件中进行，文件名固定，更新后重开总装。默认路线避开停业店，开店后再做补充走带检查。
