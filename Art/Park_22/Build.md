# P22 复建与验证

## 文件结构

总装位于 [Scenes/Park.blend](Scenes/Park.blend)，从 P21 复制后保留商场、写字楼、地铁、街铺和既有相机。总装引用 19 个相对路径库。完整包解压后请保留 Art 下各版本的相对位置。单独下载总装文件会丢失链接。

|入口|用途|
|---|---|
|[Scenes/Ground.blend](Scenes/Ground.blend)|原 P15 地面派生分块。切通主路接口，调整旧树、花台与过街设施。原始分块保留|
|[Scenes/Belt.blend](Scenes/Belt.blend)|街区和四个方向的设施。Outer 为外围实尺度外立面，Context 为远景。Service 为货车与商铺后勤附加件|
|[Parts/Catalogue.blend](Parts/Catalogue.blend)|引用同目录 Streetlife.blend。用 [Index.csv](Parts/Index.csv) 查尺寸与面数，详见 [组件说明](Kit.md)|
|[Data/Base.json](Data/Base.json)|原分区的 34 处用地、37 个门前区域、绿带和过街坐标。A 座西南办公门单独设定|
|[Data/Elements.json](Data/Elements.json)|服务点、门廊、树木、标识落位和引用数。位置以米计，朝向为弧度|
|[Data/Cameras.json](Data/Cameras.json)|渲染机位的视点、目标、焦距和垂直偏移。Plan 为备用正投影机位|
|[Data/Walks.json](Data/Walks.json)|每条室外路径到公共前庭的点列、起点吸附距离、保守净空和过街结果|
|[Data/Tracks.json](Data/Tracks.json)|带楼层高度的完整相机路径。door 为办公门口对应的 Walk_m，total 含电梯换层用的 0.1 米参数增量|
|[Checks/Links.json](Checks/Links.json)|读取总图时的库清单和漏项统计。triangles 仅计街面竖向区间内相交的三角形|
|[Checks/Drivers.json](Checks/Drivers.json)|69 台新增相机在起点、路径点列中段、门口及交付位重读的位置差|

## 从源文件生成

以下命令在 Art/Park_22 下执行。使用 Blender 4.3.2、Python 3、C++17、NumPy、SciPy、Pillow、CairoSVG 和 Noto Sans CJK SC。评审交互测试还使用 Playwright 和 Chromium。重建会替换 P22 生成文件，手工编辑前请保留工作副本。

```bash
set -e
export KOD_CACHE="$(mktemp -d)"
python Source/credits.py
python Source/typeset.py
blender -b ../Park_15/Blocks/Ground.blend --disable-autoexec --python-exit-code 1 -P Source/roads.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/build.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/catalogue.py
blender -b ../Park_21/Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/master.py
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/readback.py
g++ -std=c++17 -O3 Source/scan.cpp -o "$KOD_CACHE/scan"
g++ -std=c++17 -O3 Source/route.cpp -o "$KOD_CACHE/route"
"$KOD_CACHE/scan" "$KOD_CACHE/geo.bin" "$KOD_CACHE/map.bin"
python Source/qa.py "$KOD_CACHE/route"
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/paths.py
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/verify.py
python Source/plan.py
```

时间轴 0 至 1440 表示一天，灯光和窗光通过关键帧过渡。相机距离与时刻独立。路径使用 Blender 自带单属性驱动，无需自动执行脚本。相机仅作检查，未创建可操纵的角色。各处室内的验收以 P21 记录为准。

## 步行几何

1. 在 10:15 取总图可见网格与集合实例的世界坐标，截取地面附近三角形。检查使用原始网格，未展开所有渲染倒角和置换。
2. 在 0.10 米栅格上检测 −0.145 至 0.156 米之间的地面，以及 0.205 至 2.04 米竖向区间的阻挡。低矮缘石加通行成本，网格下方的隐蔽面可能影响地面判断。未检查坡度、踏步高度或门扇扫掠。
3. 排除原建筑占地、车库坡道、草地和四条主路上非斑马线区域。在 0.20 米网格求八方向路径，禁止从障碍物角上斜穿。住宅、外围办公路线指定经过对应门廊，服务亭的起点设在柜台前。道路和人行净空分开检查。
4. 沿简化后的每段中心线按不超过 0.04 米的间距复测。以相邻障碍栅格的棋盘距离减去一格，作为保守的水平留量。门前目标先吸附到可达地面，最大偏移约 0.37 米。68 条线止于 (−27.55, −39.45)，再共用一段到门口 (−25, −37)。S03 柜台专线直接到门口。检查车辆接口时只看直穿道路的静态余量。
5. 过街结果记录每处可用的一条直线。路径没有模拟车辆、停靠人群、动态门禁或运行电梯，也没有测试 UE 胶囊体、碰撞通道、转弯半径和导航烘焙。楼栋占地示意图与设备贴图均可单独更新。

## 出图与打包

评审页使用生成的图像文件，可直接离线打开。复拍需要 Cycles 与 Intel Open Image Denoise 2.3.3 的 oidnDenoise 程序。将其加入 PATH 或设置 OIDN_DENOISE。大图开启额外分块。近景按相机范围隐藏远处和室内细节以减少内存占用。部分远景反射与全量场景会有差异。相机为固定机位，没有用生成概念图替代模型。

```bash
WIDE=1 SCALE=94 SPP=3 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- District District_N
WIDE=1 SCALE=97 SPP=4 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- Lane Lane_N
SCALE=83 SPP=4 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- South West North East Coffee Court Parcel Office Transit Bench Market Play Bikes Row Canopy South_N West_N North_N East_N Coffee_N Transit_N Office_N Court_N
SCALE=90 SPP=4 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- Loading Truck Loading_N
python Source/board.py
python Source/review.py
python Source/check_review.py
python Source/package.py ../../KOD_P22.zip
python Source/package.py ../../KOD_P22_Kit.zip --kit
```

完整压缩包包含直接和间接依赖、上游复建入口、图稿、源文件、评审图和进度文档。组件包只含独立库、索引、标识图及必要说明。每包附 SHA256SUMS.txt。
