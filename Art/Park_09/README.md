# P09 · 商场二至五层

[24 个安装位和开闭](Inventory.json) · [104 段走带](Checks/Routes.csv) · [模型统计](Checks/Metrics.json) · [机位表](Cameras.csv)

二层以上沿用 36 × 36 米圆角平面。首层挑檐仅出现一次。商场电梯前室保持在同一坐标。扶梯开口、双侧栏板、两组折返楼梯、洗手间和办公梯井的位置贯通上层。玩家出梯后先看到层色和大号楼层数字，向北可从公共陈设判断楼层。办公楼的电梯不在商业层开门。

|楼层|完成面|北侧空间与可辨识物|初始关闭|
|---|---:|---|---|
|02|6.0 米|陶塑、展台与版画，赭色柱环|203|
|03|10.8 米|手作教室、工具板、卷材和切割垫|306|
|04|15.6 米|家居展陈、灯具样架、织毯与日床|401|
|05|20.4 米|餐食共享区、饮料、托盘与回收架|504|

每层六个铺位。六套原型分别来自[零售](Retail/README.md)、[服务](Services/README.md)和[餐饮](Food/README.md)。服装、运动、维修、美发、烘焙与面馆可以换位。每层各有一套，不重复计作 24 种店。整层用集合实例复用商品和柜体，单个铺位的 Closed 属性控制入口附加卷帘。门前卷帘独立于店内主光。内装源件保留独立卷帘构造与检查表。同一原型内的灯具共享原型控制，如需单独装修可在源副本中更换集合。商场首层入口、电梯和扶梯见 P08。

```sh
blender -b -t 4 --disable-autoexec ../Park_05/Scenes/P05_Street.blend --python-exit-code 1 -P build.py
blender -b -t 2 --disable-autoexec Scenes/P09_Mall.blend --python-exit-code 1 -P check.py
blender -b -t 4 --disable-autoexec Scenes/P09_Mall.blend --python-exit-code 1 -P render.py -- $(cat shots.txt)
```

在完整源包内从本目录执行。复拍需 OIDN_BIN。检查时只在内存打开全部卷帘。每间店的进深走带延伸 4.5 米，公共走带包含电梯、北侧、卫生间、西侧及去各店的分支。楼梯和扶梯用来检查高差、视线和街景连续性，本轮未仿真载客、动态梳齿或应急疏散。可达试单通过电梯同址换层。
