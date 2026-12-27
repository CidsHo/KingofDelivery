# P16 · 拾叶花房与纸间书屋

[离线对照](Review.html) · [等身平面](Fit.png) · [花材](Views/Bouquet_Day.png) · [装帧](Views/Shelf_Day.png) · [带人试摆](Views/FlowerFit_Day.png) · [库文件](../Components/ShopKit.blend) · [复建和测量](Build.md)

打开 [B1.blend](Scenes/B1.blend)，同时保留上两级的 Components 目录。两个店已装回在用的商场 B1，另外六家店仍用 P15 版本。重点改了西侧内街、02 花店和 06 书店。外墙、楼板、站厅和梯厅衔接不变。旧店仍可从 P15 单独打开。旧铺位不能和本版重叠加载。

![两店同尺度俯视图](Fit.png)

## 等身复核

门扇沿橱窗侧向收起，柜台、取物、包花与阅读在通道两侧。书店连通前后两条街。花店前深只有 3.91 m，包花台与后柜之间留单人作业位置。入口采用两位对向测量人模，员工或读者在店内驻留。机位在精装地面以上约 1.53 m。柜前、门口和全程净宽分别记录，不能用最宽的入口代替实际通行能力。

|连续通行段|P15|P16|说明|
|---|---:|---:|---|
|公共内街 Y −35 至 −6|3.547 m|4.325 m|保留消防设施，清出门前立牌与散箱占用。沿原中线对称展开为 3.695 m。|
|花店门口|2.116 m|4.011 m|门把手、收起的边框和轨道纳入计算。|
|花店入口至柜前|1.870 m|2.424 m|一侧受台柜限制，一侧受最外层切花限制。|
|书店门口|2.116 m|3.861 m|两侧台柜在内侧。|
|书店前后贯通|1.665 m|2.488 m|后门框限制整段净宽。|

花店柜后为 1.194 m，书店两排展桌间为 1.645 m。前者按单人操作，后者用作横向选书。原样板在这两条新轴线上有物件，因此旧值为零，只表示指定轴线受阻。所有数值为静态设计样本。没有以这些数据断言建筑合规、正式角色动态或引擎帧率通过。

[十段对照](Checks/Compare.csv) · [限制物](Checks/P16.csv) · [人模与袋](Checks/Forms.csv) · [对向余量](Checks/Passing.csv) · [净高与脚下](Checks/Vertical.csv)

## 现场查看

|文件或对象|用途|
|---|---|
|[Junction16.blend](Scenes/Junction16.blend)|轻量站区、内街和车库检查。需要 B1、组件库及 Park_15/Blocks 的 Gardens、Ground、Motor、Rail、Sky。|
|Scenes/Route1206.blend|云端完整包的重场景。沿用 P15 的站台至 1206 相机。选择 P15 Walk Metro，按 Ctrl 加数字键盘 0，再拖 Walk_m。需要完整 Park_15/Blocks。|
|[SH_B105_Start.blend](Scenes/SH_B105_Start.blend)|单独给新 Agent 的 05 咖啡店起步现场，已清掉旧咖啡店，未开始新店。打开后另存工作副本。|
|16 Fit|B1 中六个人形和两只手提袋，默认不进成片，渲染时可在 Outliner 切换集合相机图标。|
|P15 Market Switches|Text 关字，时间轴每帧一分钟。615 为 10 时 15 分，1290 为 21 时 30 分。地下营业期间变化集中在入口暖光。|

## 链接、陈列与交换

- 60 个母件有 2,168 次摆放，其中八个为测试实例。17 个母件被两家店共同调用，含测量人模。场地壳体、公共走道、灯光、文字与另外六店没有计入组件数。参见[实例变换](Data/Instances.csv)、[使用表](Checks/Usage.csv)和[主登记](../Components/Registry.csv)。
- 同批切枝可以换桶、换包装或按成熟度拼放。花瓣与叶片用曲面和顶点色，叶尖、细茎及包装的极近穿插仍需后续美术逐簇审看。14 组书架用 16 个装帧母件加平叠、留空、翻阅、靠放和器皿。两店都有收纳与使用痕迹。
- [中景单册库](Delivery/Bindings.glb)排开 16 种简化书本。[书店中景摆放](Delivery/Stock.glb)只含 1,823 本书，使用同一批变换。它取代近景书本，不能同时叠加。回读时仍为 16 个网格，共用一种顶点色材质。[清单](Checks/Mid.csv)与[回读](Checks/Exchange.csv)分别记录几何和变换。
- 新分包请从 [SH_B105](../AI_Tasks/SH_B105/TASK.md) 开始，使用仓库的 kod-scene-production 技能。当前可调取 [公共 FBX 检查表](../Components/FBX_Check.csv)。没有直接生成 .uasset。

## 机位

[原花店](Views/Old_Bouquet_Day.png) / [新花店](Views/Bouquet_Day.png)　[原书架](Views/Old_Shelf_Day.png) / [新书架](Views/Shelf_Day.png)　[原内街](Views/Old_Lane_Day.png) / [新内街](Views/Lane_Day.png)

[花店有人](Views/FlowerFit_Day.png) / [日间空场](Views/Flowerhall_Day.png) / [夜间空场](Views/Flowerhall_Night.png)　[书店有人](Views/ReaderFit_Day.png) / [内部](Views/Bookroom_Day.png) / [细部](Views/Binding_Day.png)
