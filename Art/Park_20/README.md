# 云庭园 P20　A 座西南街角

[昼夜对照](Review.html)　[玩家视角](Views)　[复建和验证](Build.md)　[首层平面与剖面](Plan.svg)　[园区总装](Scenes/Park.blend)　[组件库](Parts/Kit.blend)　[素材来源](Credits.md)

A 座从西南角面向前庭开门，商场保留正南入口。两个门槛位于同一标高，直线相距 29.15 m。前庭沿曲线石材嵌条接南侧人行道，西侧保留原车库坡道。地铁来向仍经商场 B1 进入办公梯厅。首层进入写字楼无需穿过零售动线。

![斜切街角](Views/Fold.png)

![办公正门](Views/Portal.png)

![空间剖面](Plan.svg)

## 从街角到电梯

用 Blender 4.3.2 打开 `Scenes/Park.blend`。保留 Art 下的 Park_15/Blocks、Park_19/Scenes、Components 相对目录。P19 原图保留以供比较。切换相机看 `P20 Fold`、`P20 Portal`、`P20 Lobby`。时间轴按一天 1440 分钟采样，帧 615 与 1290 对应 10:15 和 21:30。材质节点、区域灯和日光使用关键帧，外部天空在两组环境照明之间过渡。

|项目|模型尺寸和位置|
|---|---|
|办公入口|中心 (−25, −37, 0)，内向东北，45° 斜切玻璃面宽约 14.14 m|
|商场正门|中心 (0, −52, 0)，朝南|
|金属门斗|檐口宽 7.80 m，深 4.18 m，顶标高约 3.68 m。滑门以开启状态陈列|
|大堂|木格栅及灯槽下缘约 10.14 m。二层面标高 6.00 m，办公上空无零售回廊|
|悬挑|金属折面最高点 13.25 m，沿南、西两侧收向连续的层间带|
|办公管理|接待台靠西，闸机后是 4.80 m 宽的内廊，左右各三台电梯。首层西侧第一台开门|
|首层路线|选 `P15 Walk South`，调相机自定义属性 `Walk_m`。从街边取餐处走至 1206|
|地铁路线|选 `P15 Walk Metro`，调同名属性。从站台经闸外店铺、B1 进入 A 座，在 12F 西侧出梯|

## 改变的租赁边界

- 原来从商场内街看过去的玻璃门已封闭。西南角 C03、C04 的旧铺位在 P20 中腾作前庭，两家店仍可从旧版提取。C02 和南侧零售门户保留。
- 2F 清理与挑空冲突的 201、202、203、204 整店实例，保留其他楼层对母件的引用。旧西南梯段退出挑空，三层原下降口增设平层落地板，北梯保留。南侧楼梯改道和二层租位重排仍要专项复核。当前版本不代表所有商业楼层均可通行。
- 十二层清理旧 Lounge 工位等 47 个重叠引用。1206 继续使用开放桌组，中部留通道，带样本的工作台和台灯区使用不同桌面组合。东侧加入窗台、竖框和有真实进深的楼群。八种远景体块用于窗景，未做可进入内装。
- 站厅烘焙柜更新为四类陈列，补充双头咖啡机、叠杯、冷柜门与通风口。新文字来源见 [Type.json](Data/Type.json)，平面字样在贴图中，保留中英文校对入口。旧版沿用 [P19 字表](../Park_19/Data/Type.json)。

## 实景依据

|参考|提取的设计特征|
|---|---|
|[KPF · One Vanderbilt](https://www.kpf.com/project/one-vanderbilt)|按用户标出的街角与办公正门两张照片，提取向上展开的暖色底面、纤细玻璃竖框、暗色门斗、树与弧形花池。门头和塔身使用云庭园自己的设计|
|[KPF · 静安嘉里中心](https://www.kpf.com/project/jing-an-kerry-centre) · [IFC 办公](https://ifc.com.hk/en/office/) · [IFC 商场](https://ifc.com.hk/en/mall/)|沿公共界面组织独立办公和零售服务。入口朝向和距离按游戏地块设定|
|[Gensler · New York Studio](https://www.gensler.com/projects/gensler-new-york)|共同工作面、图纸、材料样本和工作状态的差异|
|[港铁车站商店](https://www.mtr.com.hk/en/customer/shops/shop_search.php) · [La Marzocco 双头机](https://lamarzoccousa.com/commercial-products/espresso-machines/linea-classic-s/) · [Hoshizaki 展示冷柜](https://www.hoshizakiamerica.com/product/rm-26-hc/)|站厅店种组合、咖啡机出液端、通风口和玻璃门。双头机参考约 0.71 × 0.58 × 0.52 m 的机身包络|

这是 Blender 美术样段，未进行 UE 5.9 导入、碰撞、性能和动态开门实测。相机从轿厢切层时以 0.1 m 参数跨越高度差，不模拟升降。材质、照度与悬挑均为游戏视觉设计，尺寸不作建筑结构或消防依据。
