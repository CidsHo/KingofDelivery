# P23　总装、复建与检查

## 打开

解压完整包并保留 Art 下的相对目录。用 Blender 4.3.2 打开 [Scenes/Park.blend](Scenes/Park.blend)。首次打开时需要加载多个分块。总装引用 21 个相对路径库，包括先前版本的地铁、停车场、商场、办公内景与城市环境。直接打开总装或组件库无需联网。组件压缩包单独含 [图录](Shelf.html)、近景与中距模型、平面图稿和索引。

|文件|用途|
|---|---|
|[Belt.blend](Scenes/Belt.blend)|上期街区的派生分块。展开 P22 Neighbourhood，查看 P23 开头的店铺、公共设施、景观和立面集合。局部电路独立设置昼夜关键帧|
|[Ground.blend](Scenes/Ground.blend)、[Row.blend](Scenes/Row.blend)、[Edge.blend](Scenes/Edge.blend)|铺地、路缘、街铺、办公和住区派生分块。已保留旧地图的路口与入口坐标|
|[材质清单](Data/Library.json) 和 [来源](Credits.md)|Poly Haven 的源文件清单。完整压缩包含复建缓存。仓库中保留已打包的 Blender 数据与下载校验脚本|
|[区域陈列](Data/Placed.csv)、[计数与图面](Data/Counts.json)、[后立面](Data/Rear.json)|3,445 处网格摆放、213 个图面使用记录和 15 处后勤界面。新增图面不计入网格复用次数|
|[地面路线](Data/Walks.json)、[相机轨迹](Data/Tracks.json)、[检查机位](Data/Cameras.json)|独立路线、接至 A 座 1206 的三维路径、视点和焦距。沿用旧相机名称以兼容已有脚本|

`P23 West` 为初始相机，`P23 Coffee`、`P23 Window`、`P23 Aisle`、`P23 Office` 可直接用于细查。时间轴一帧对应一天中的一分钟。第 615 帧为 10:15，第 1290 帧为 21:30。若要沿路线看，先选 `P22 Walk Cafe` 等路线相机，设为活动相机，调整自定义属性 `Walk_m`。起点和电梯出口沿用相机高度 1.53 米。电梯升降采用瞬间换层，刻度中只为换层保留 0.1 米。

## 复建

在完整包或完整仓库的 Art/Park_23 目录工作。下列步骤会覆盖本批生成品，手工改动请保留在工作副本。使用 Bash、Blender 4.3.2、Python 3、NumPy、SciPy、CairoSVG、Noto Sans CJK SC、Pillow、g++ 和 curl。浏览器检查与评审拼版使用 Playwright 和 Chromium。重绘照片还需 Intel Open Image Denoise 的 oidnDenoise 命令行工具。图录和评审成品都可直接打开。

```bash
set -e
export PH_ROOT="$PWD/Cache"
export KOD_CACHE="$PWD/Cache/check"
mkdir -p "$KOD_CACHE" Checks Views Parts Graphics Scenes
python Source/fetch.py
python Source/print.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/assets.py
for f in ../Park_22/Scenes/Ground.blend ../Park_15/Blocks/{Edge,Row}.blend
do
  blender -b "$f" --disable-autoexec --python-exit-code 1 -P Source/base.py
done
blender -b ../Park_22/Scenes/Belt.blend --disable-autoexec --python-exit-code 1 -P Source/compose.py
blender -b ../Park_22/Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/master.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/catalogue.py
blender -b Parts/Catalogue.blend --disable-autoexec --python-exit-code 1 -P Source/studio.py
blender -b Parts/Catalogue.blend --disable-autoexec --python-exit-code 1 -P Source/lod.py
blender -b Parts/Mid.blend --disable-autoexec --python-exit-code 1 -P Source/check_lod.py
blender -b Scenes/Belt.blend --disable-autoexec --python-exit-code 1 -P Source/budget.py
python Source/shelf.py
python Source/check_shelf.py
g++ -std=c++17 -O3 Source/scan.cpp -o "$KOD_CACHE/scan"
g++ -std=c++17 -O3 Source/route.cpp -o "$KOD_CACHE/route"
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/readback.py
"$KOD_CACHE/scan" "$KOD_CACHE/geo.bin" "$KOD_CACHE/map.bin"
python Source/qa.py "$KOD_CACHE/route"
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/paths.py
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/verify.py
g++ -std=c++17 -O3 Source/sweep.cpp -o "$KOD_CACHE/sweep"
python Source/sweep.py "$KOD_CACHE/sweep"
python Source/plan.py
```

`fetch.py` 跳过大小与摘要均一致的文件。若需测试中距替换，在 `budget.py` 的 Blender 命令末尾加 `-- West` 等机位名，生成同目录的 Belt_West.blend 供单独比对。该文件仅适合固定机位检视，切勿直接作为全图通用层。未加参数时仅统计，保留原始文件。

### 输出评审

```bash
export OIDN_DENOISE="$(command -v oidnDenoise)"
SCALE=83 SPP=4 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- Coffee Market Fruit Espresso Aisle Parcel Bikes
SCALE=83 SPP=3 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- West North Transit Office East Loading Window Flowers West_N Coffee_N North_N East_N Desk
python Source/review.py
python Source/board.py
python Source/check_review.py
python -B Source/audit.py
python Source/package.py ../KOD_P23_Kit.zip --kit
python Source/package.py ../KOD_P23.zip --with-cache
```

前一组为店铺近景，在同批外围后立面与花店后架最后一次调整前取景。后组由最终总装渲染，含更正后的花店和橱窗。两批按机位组裁掉部分远处小物、室内和补光，保留主要建筑与街景。首次重绘可能因渲染版本、分区、采样和随机数顺序与评审图略有差别。压缩包包含 SHA256SUMS.txt，打包脚本会解压读取并逐项校验。

## 验证口径

- [场景依赖](Checks/Links.json) 与 [驱动检查](Checks/Drivers.json) 来自重新打开的文件。69 条轨迹从起点、路径点列中段、门口与交付位采样 276 次。检查五条驱动和位置，不用它证明所有转角的视野或交互逻辑。
- [地面检查](Checks/Public.json) 对 450 × 350 米范围读出可见网格与集合实例。按 10 厘米网格检查地面，0.205 至 2.04 米内视为身体阻挡。每段按不大于 4 厘米间距采样，覆盖 68 条接近线路的 240,719 个点，另测 S03 取餐接入、34 个过街点及 8 个外围路口。受住宅门廊定位影响，最远起点吸附约 37.3 厘米。
- 最低保守平面余量为 0.4 米，S03 取餐接入为 0.5 米，过街点最低为 1.2 米。余量指路径中心至障碍的网格估算，未扣除角色半径。仅做静态室外检查，未覆盖斜坡、动态车流、门扇开合、实际胶囊和室内全段碰撞。
- [按实际三角面检查](Checks/Sweep.json) 逐条处理通往西南门的 580 段去重线段。将地表上方 20.5 厘米至 1.85 米之间的可见网格三角面裁切、投影，求路线中心线段至投影多边形的连续最小距离，再扣除 35 厘米的假定身体半径。记录最近物件、发生位置、里程和余量。此步检查与上面的保守网格口径不同。采用平地近似，不含鞋底、肩挎包、角色摆动、动态物体、低于 20.5 厘米的障碍或游戏引擎碰撞体。
- [组件复核](Checks/Mid.json) 与 [估算明细](Checks/Budget.json) 记录中距候选和每个机位的用量，详见 [组件用法](Kit.md)。总装保持近景母件。UE 侧的 LOD、材质、实例分区、碰撞、导航和性能均待工程内验证。
- [对照页](Checks/Review.json) 与 [离线图录](Checks/Shelf.json) 分别在 1366 和 390 像素宽下测试。地图上的演示截至西南办公门，完整路径在 Blender 里操作。
