# 云庭园接续卡 · P24

## 快速辨认

仓库 `CidsHo/KingofDelivery` 的 `Art/Park_24` 是这次交接的起点。最新进度如有后续版本，核对对应机位后沿新总装继续。若只有轻量组件 ZIP，需要另取完整总装和依赖。

|定位|优先打开|
|---|---|
|看变化|Review.html，Hours.jpg，District.jpg，Views/ 下的 PNG|
|改组装|Scenes/Park.blend，Source/master.py，Source/block.py|
|地上 27 店|Data/Trading.csv，Source/schedule.py，Source/hours.py，Source/finish.py，Source/traces.py，Source/verge.py|
|非进入高层窗景|Parts/Interiors.blend，Graphics/Interiors.png，Parts/Glazing.blend，Source/windows.py|
|树木|Parts/Grove.blend 与 GroveMid.blend，Data/Trees.json，Views/Trees.png|
|新旧母件|Parts/Exchange.blend 与 Parts/Index.csv，P23 的图录和旧库存|
|数据交给 UE|Data/ShopEvents.csv 与 RoomLights.csv。以 Kit.md 为字段约定，尚未连接运行时。|
|回读与碰撞|Checks/Hours.json、Drivers.json、Sweep.json、Links.json、Components.json|

## 已知边界

- 20 个时间采样点覆盖 27 家店。7 处服务亭沿用原牌面。S01–S05 和 R01–R15 的时间按业态暂定。尚未定义节假日、跨午夜、节中停业、暂停接单或临时闭店。
- 帘片连续升降，外摆以两套陈设切换。酌情增加“先清桌、再合伞、后移车”的分阶段动作。不要把收摊切换写成人物表演已完成。公共照明与花店附近的共享伞座属于公共空间。
- 69 条路线覆盖营业时段的户外接近段。S05 与 R11 的门牌曾影响路线，现已上墙。最小剩余侧向余量在 R09，约 9 厘米。复核靠墙、斜角、关店叠椅以及骑手带包的宽度。勿把外部通行检测等同于全室内通关。
- 树冠近中距各 20 种，对应 549 处放置。中距库独立提供，尚未在 UE 内设置切换阈值。近景继续看枝条接触、树池衔接和逆光透叶。48 间窗景小样用于远窗，近距离侧看仍有平面感。
- 下一轮如没有明确选区，可以先解决 R09 余量，补闭店状态的公共通道扫掠，增加柜台分时库存和分步收摊。再把经确认的状态规则扩到地铁和 B1，分别核对付费区、非付费区、营业店铺与公共避难通道。时间表和入口规则未确认时标为暂定，别直接复用街边店的班次。

## 复拍建议

|机位|帧号|核对点|
|---|---|---|
|P24 Coffee|615、1220、1231、1290|回收车、最后接单、半帘、闭店|
|P24 Patio|615、1290|桌面物、收伞和叠椅|
|P24 West|615、1290|花架、花束、永久绿植是否有盆体支撑|
|P24 Parcel|1290|邻店关闭时仍可取件|
|P24 East、P24 Crowns|1290、615|夜间高层与白天树形|

保留前后对照的原始相机。报告变化时把逐分钟规则检查、实际场景时刻回读、渲染评审和 UE 运行时各自分开。
