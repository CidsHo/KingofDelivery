# P09 · 商场楼上服务铺

|电子维修服务|理发店|
|---|---|
|[![设备店](Tech_Inside.png)](Tech_Inside.png)|[![沙龙](Salon_Inside.png)](Salon_Inside.png)|
|[Tech.blend](Tech.blend) · [统计和交接](Tech_QA.json) · [走带](Tech_Route.csv) · [卷帘](Tech_Roller.csv) · [灯光](Tech_Lighting.csv) · [机位](Tech_Cameras.csv)|[Salon.blend](Salon.blend) · [统计和交接](Salon_QA.json) · [走带](Salon_Route.csv) · [卷帘](Salon_Roller.csv) · [灯光](Salon_Lighting.csv) · [机位](Salon_Cameras.csv)|

- 电子店用冷白灯、灰蓝金属和防静电操作台。两座试用岛摆放电脑、手机、显示器和防盗线。两侧为配件挂卡，后场设置两套检修台、工具墙、主板、检查灯和待取件。
- 理发店用木饰面、皮革、米色瓷盆和黄铜。四席镜台、两套后仰洗头椅、工具推车、等候位和产品橱窗分区布置，镜前留有碎发、梳剪、毛巾和吹风机。

## 安装

分别追加 `Tech Store` 或 `Salon Store` 集合。只变换各自的根对象 `CTRL Tech` 或 `CTRL Salon`。开间 8 米，进深 7.8 米，局部完成面 Z=0，门头 4.02 米，含地板下部总高 4.125 米。入口中心 (4,0,0)，朝 +Y 进店。各店均可独立使用。

两店的 `Closed` 默认为 0，调至 1 时落闸。54 片卷帘沿轨收入门楣。`Interior` 和 `Sign` 各自控制店内灯具与店外招牌，默认 1。每店 8 盏面积灯。四个中英文对象位于独立的 `05 Text` 分组，关掉此组仍能保留图标。替换 [Copy.json](Copy.json) 后重建。字库包含本次文案和常用拉丁字符。如有新汉字，用 Python 3、fontTools 与 Noto Sans CJK Regular TTC 的简中字体（索引 2）执行 `python3 subset.py`。随场景打包的 [Service.otf](Service.otf) 为减字并改名的派生字库，见 [授权](OFL.txt)。

## 复验

Blender 4.3.2 在本目录运行以下命令。最后一条的预览依赖 Intel Open Image Denoise 2.3.3，将 OIDN_BIN 设为 oidnDenoise 的程序路径或加入 PATH。

```sh
blender -b -t 1 --disable-autoexec --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --disable-autoexec Tech.blend --python-exit-code 1 -P verify.py
blender -b -t 1 --disable-autoexec Salon.blend --python-exit-code 1 -P verify.py -P preview.py
```

在重建命令后加 `-- Tech` 或 `-- Salon` 可单独更新。预览时将场景名换为对应店铺。机位和检查表以局部厘米计。

沿中线每 10 厘米检查至入店 4.82 米，检测高度 1 至 220 厘米。两店入口最窄净宽 258.7 厘米、净高 296 厘米。交接点设于收银台 (395,530,98) 厘米，留空 34 × 22 × 45 厘米。对卷帘从 0 到 1 每隔 0.05 检测一次帘片间和固定件间的几何交叉，并验证五组独立灯光组合。UE 碰撞、连续卷绕、引擎材质、营业时间和持物动画留待后续联调。
