# P05　A 座的一天

[轻量 Blender 源件](Scenes/P05_Kit.blend) · [时段与开关](Profile.json) · [UE 曲线表](P05_CurveTable.csv) · [复核记录](Checks/Reload.csv) · [P04 外观基准](../Park_04/README.md) · [分工](../AI_Tasks/README.md)

![南门黄昏，玩家视高 153 厘米](Views/Gate_Dusk.jpg)

## 先看玩家经过的地方

南门沿用 P02 的街道、斑马线和入口，接入 P04 的直立塔楼。12 楼采用 B 方案，工作室靠东窗。从入口到东廊仍分场景试拍。首层店面与高层亮窗是简化布景，重点看识别入口、分辨租区和单独关灯的效果。每一行的相机、材质和曝光都保持一致。

|机位|10:00|18:15|21:30|21:30 单独关闭 1206|
|---|---|---|---|---|
|过街点|[日](Views/Gate_Day.jpg)|[暮](Views/Gate_Dusk.jpg)|[夜](Views/Gate_Night.jpg)|—|
|雨棚入口|[日](Views/Walk_Day.jpg)|[暮](Views/Walk_Dusk.jpg)|[夜](Views/Walk_Night.jpg)|—|
|东廊|[日](Views/East_Day.jpg)|[暮](Views/East_Dusk.jpg)|[夜](Views/East_Night.jpg)|—|
|1206 室内|[日](Views/Studio_Day.jpg)|[暮](Views/Studio_Dusk.jpg)|[夜](Views/Studio_Night.jpg)|[熄灯](Views/Studio_Off.jpg)|
|东窗外侧|[日](Views/Window_Day.jpg)|[暮](Views/Window_Dusk.jpg)|[夜](Views/Window_Night.jpg)|[熄灯](Views/Window_Off.jpg)|

前四个机位视高 1.53 m。最后一行悬在窗外，供检查立面。首层曝光 −0.49 EV，楼层 −0.56 EV。采用 AgX 和低采样降噪，细部有噪点。21:30 关灯后室内很暗，后续应在实际持物视角检查门把手、桌边和通路的辨识度。

### 1206 熄灯检查

|21:30 灯亮|同一时刻仅关闭 1206|
|---|---|
|![灯亮](Views/Window_Night.jpg)|![灯灭](Views/Window_Off.jpg)|

- 左侧窄窗对应东廊，右侧对应工作室。[楼层检查](Checks/Floor.csv)记录 49 项光源与发光材质。单独关闭 1206 后，13 项归零，其余 36 项保持原值。另有[街景记录](Checks/Street.csv)和[轻量场景记录](Checks/Kit.csv)。
- [两块取样区](Checks/Window.csv)取自云端东窗 PNG 原图。工作室平均画面亮度从 99.32 降至 4.52，公共区从 138.72 变为 138.65。数值为编码后 RGB 的加权均值，范围 0–255，仅用于同图对照，不能作为照度读数。
- [重开检查](Checks/Reload.csv)在禁用自动脚本后读取三个 Blender 文件，检查 9 个时刻的太阳、天空和控制器，在夜间依次强制开启、关闭带真实光源的分组。外部图像依赖为零。

## 试灯方法

离线评审页可用方向键换图、点图放大。另一个标签页“全天试灯”用相同曲线绘制示意图，支持拖动时钟、播放、覆盖 12 路灯光和恢复自动。预览播放速度为一天 72 秒。手动开关只改变示意图。测试时段与亮灯比例都可以调整，暂不推导营业时间、配送任务或楼层权限。

Blender 4.3.2 中，时间轴每帧对应预览时间一分钟。切至 600、1095、1290 帧，选择场景相机并使用 Cycles 渲染查看。脚本已把曲线和驱动写进源件。要手动试灯，在大纲中找到 `P05 | 00 Clock and switches`，选择 `CTRL A12_1206`，在物体自定义属性中把 `override` 设为 0。设为 1 全亮，设为 −1 恢复时间曲线。保持 `level` 原有关键帧。

|分组|用途|
|---|---|
|A12_1206、A12_1208、A12_1209、A12_1210|四间独立租区。默认在 21:30 保留工作室与展间，关闭小办公室和洽谈室|
|A12_Hall|候梯和公共走廊，独立于租户|
|Mall_Entry、Mall_Shops、Mall_Sign|南门及雨棚、临街商铺、招牌灯带|
|Road|路灯和树池照明|
|City_Early、City_Late、City_AllNight|远景早关、晚关和夜间保留三组窗格|

## UE 接入说明

[Profile.json](Profile.json) 保存美术试验值。由 [clock_profile.py](clock_profile.py) 生成 [P05_CurveTable.csv](P05_CurveTable.csv)。首行是分钟数，26 行曲线共用 60 个时间点。建议在工作副本中按 CurveTable 的线性简单曲线导入。尚无 UE 工程，表格导入、渲染和性能均待本地验证。

1. 从游戏时钟取当天分钟数，按 1440 循环。读取 ElevationDeg 与 BearingDeg。北向为场景 +Y，方位角自北顺时针计，太阳光线方向指向地面。午夜方位角 360° 与 0° 相接。引擎轴向转换后做一次朝向检查。
2. SunRatio、SkyRatio 乘以本地标定的强度上限。SunR/G/B、ZenithR/G/B、RimR/G/B 是线性颜色。EastFill 是 Blender 东窗辅助光系数，接入天空光与全局光照后先检查是否需要该项。
3. 对各分组读取 0–1 控制值，手动覆盖优先。对真实光源和发光面共用同一值，分别乘以各自强度上限。避免将 Blender 灯具功率直接当作 UE 的照度。近景租户与对应的远景代理需要同源状态，未制作室内的背景窗格才用三组远景样式。
4. 验证入楼曝光过渡、门牌可读性、远近景切换、玻璃反射及动态光源开销。当前远景窗格为简化代理，尚未实现 UE 流送切换或实际游戏时钟。

## 复现与文件

仓库提供轻量场景、JPG 预览、配置与重建脚本。云端源包另含带 B01 工位的 `Scenes/P05_Floor.blend`、`Scenes/P05_Street.blend`、PNG 原图与上游依赖。三份 P05 场景均可直接打开。轻量版只保留简化桌椅与壳体。下列命令在 Park_05 目录的工作副本运行，重建会覆盖对应输出。

```sh
python3 clock_profile.py --check
python3 clock_profile.py --time 21:30 --off A12_1206
python3 review.py
blender -b ../Park_04/Floor/A12_Kit.blend --python-exit-code 1 -P rig.py
blender -b --disable-autoexec --python-exit-code 1 -P inspect_rigs.py -- Kit
```

云端完整包还支持以下命令。渲染需将环境变量 `OIDN_BIN` 指向 Open Image Denoise 2.3.3 的 `oidnDenoise`，取样脚本用 Pillow。修改时段后先运行 `python3 clock_profile.py`，再重建各场景、渲染和评审页。

```sh
blender -b ../Park_04/Floor/A12_Fit.blend --python-exit-code 1 -P rig.py
blender -b ../Park_02/Compact/Street/ST_036_Compact.blend --python-exit-code 1 -P rig.py
blender -b --disable-autoexec --python-exit-code 1 -P inspect_rigs.py
blender -b Scenes/P05_Floor.blend --python-exit-code 1 -P render.py -- Studio,Day,72,6 Studio,Dusk,72,6 Studio,Night,72,6 Studio,Off,72,6 Window,Day,64,4 Window,Dusk,64,4 Window,Night,64,4 Window,Off,64,4 East,Day,64,4 East,Dusk,64,4 East,Night,64,4
blender -b Scenes/P05_Street.blend --python-exit-code 1 -P render.py -- Gate,Dusk,76,6 Gate,Day,76,6 Gate,Night,76,6 Walk,Night,61,4 Walk,Dusk,61,4 Walk,Day,61,4
python3 compare.py
```
