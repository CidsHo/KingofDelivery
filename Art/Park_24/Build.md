# P24 · 装配与验收

解压完整包，保留 Art 下的相对层级，用 Blender 4.3.2 打开 [总装](Scenes/Park.blend)。项目采用米制。场景链接了多个分块，初次读取和渲染需留足内存。直接切换帧即可检查，不要求打开脚本自动运行。材质发光、玻璃和夜间效果在 Cycles 渲染视图下检查。

## 时刻与镜头

每帧代表当地一分钟。0 和 1440 均为午夜。总装使用原有天空时钟，店面工作灯、店招和远窗在同一时间轴上独立变化。0 至 1440 是一天的采样区间，正常播放速度不代表真实时间。

|帧|当地时间|观察位置|
|---|---|---|
|447|07:27|P24 Coffee，咖啡店升帘一半，尚未接单|
|615|10:15|P24 Coffee、P24 West、P24 Patio，全部门店可营业|
|1220|20:20|P24 Coffee，最后接单提示。P24 West 的花店已经关闭|
|1225|20:25|P24 Patio，清桌叠椅完成|
|1231|20:31|P24 Coffee，帘片下行，透过下半扇门还能看到工作灯|
|1232|20:32|P24 Coffee，卷帘落稳，出现打烊牌|
|1235|20:35|P24 Coffee，工作灯已熄，保留入口小灯|
|1290|21:30|P24 East、P24 Parcel，居民窗景与营业中的驿站|
|1416|23:36|27 家店全部结束营业，路灯仍由公共时钟控制|

既有 P22 Walk 系列相机保留 Walk_m 距离控制。路线相机仍可人工穿过关门区域做检查。Admit 信号留作引擎判定，未连接游戏订单、寻路和碰撞。

## 制作入口

- 从 [营业时间表](Data/Trading.csv) 修改班次。脚本校验每天一个开闭区间，开店前和收工后须在同一自然日内。以新表重建，避免手改某一个材质或牌面后与时钟脱节。数据字段见 [组件说明](Kit.md)。
- 在 Belt 分块的 P22 Neighbourhood、Old / Row / Street 分块的 KOD 同名根集合下寻找 P24 开头的店铺、门面和外摆。总装按根集合链接，单独挂在分块场景根下的新对象不会随子集合进入大地图。
- 每个 P24 Clock 对象是状态读数。灯、卷帘和外摆与读数从相同时间表生成关键帧。批量调整走源表。做局部造型时保留原点、动作和材质槽。
- [窗景图集](Graphics/Interiors.png) 对应 [房间小样](Parts/Interiors.blend)。窗格使用 Rooms UV 层。Glazing.blend 内嵌已渲染图集，修改样板后要重做图集和共享材质。
- [资产目录](Parts/Index.csv) 允许按名称查找。GroveMid 在独立库中，保留与近景相同的根点、朝向与树高。总装评审使用近景树，未切换成低成本替代物。

## 离线复建

运行环境为 Linux、Blender 4.3.2、Python 3、CairoSVG、Noto Sans CJK SC、g++ 17 模式、ImageMagick、Playwright 与 Chromium。若使用别的 Chromium 路径，调整 board.py 和 check_review.py 中的可执行文件路径。渲染脚本读取 Open Image Denoise 2.3 的命令行工具，可设置环境变量 OIDN_DENOISE。无需联网获取图面或材质。

以下命令在 Art/Park_24 运行。重建会覆盖本目录的生成结果，请先保存手动改动。

```bash
bash Source/build.sh check
bash Source/build.sh hours
bash Source/build.sh all
bash Source/build.sh views
bash Source/build.sh review
python Source/package.py ../../KOD_P24.zip
python Source/package.py ../../KOD_P24_Kit.zip --kit
```

check 只做验证。hours 与 all 选其一，前者仅重建店铺相关块，后者包括窗景、树木和完整装配。views 按 Plates.json 批量渲染，review 生成单文件图册与对照页。磁盘较紧时可将临时检查文件指向其他卷的 KOD_CACHE 目录。打包脚本会写 SHA256SUMS.txt 并读回压缩包内每个文件校验。

## 检查边界

1. 逐分钟检查接单、收摊、挂板和工作灯的状态关系，另在总装读取 20 个时刻的控制器、门槛位置、灯具功率和物件可见性。相同名称需结合链接库定位。
2. 沿既有步行路径在 10:15 提取可见网格，按半径 0.35 米、离地 0.205 至 1.85 米的柱体计算到入口前的连续水平余量。室内活动、门扇运动、动态避障与引擎侧碰撞须另验。
3. 玩家图使用相同眼高与固定机位的离线渲染。排除远处小物、次要室内分区及部分远灯，限制远窗直接光采样。西侧闭店图使用 KOD_WEST=1，仅保留主要可见区块，四次采样，曝光设为 1.12 EV，其他夜间图为 0.44 EV。与 P23 对照时看构图、陈设和窗格变化，不能据此比较引擎性能或绝对光照。
