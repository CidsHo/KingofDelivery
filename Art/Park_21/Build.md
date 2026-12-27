# P21 总图制作和复验

### 打开与修改

解压后保留整个 Art 目录，用 Blender 4.3.2 打开 [Scenes/Park.blend](Scenes/Park.blend)。这份总装以相对路径引用 18 个文件。单拷 Park.blend 缺少依赖。重建脚本使用标准相机和属性驱动器，无外部插件。时间线帧号按当天分钟数计，615 和 1290 对应 10:15 与 21:30。商场檐口、室内展陈和塔楼外照明分别处理。

|文件|操作|
|---|---|
|[Scenes/Retail.blend](Scenes/Retail.blend)|编辑南门、货架、二层小铺、南梯及三层转角。Gate、Windows、Tenants、Stair 分组保存。局部文件只含新装配部分。|
|[Scenes/Street.blend](Scenes/Street.blend) 和 [Scenes/Mall.blend](Scenes/Mall.blend)|保留其余首层及商场内容。更新到总图时替换同名分块，避免与 P20 重叠。|
|[Parts/Fixtures.blend](Parts/Fixtures.blend)|商业货品、家具和吊灯组件的分发库。根据 [Stock.json](Data/Stock.json) 核查母件网格与使用量。库是导出副本，修订从源场景或脚本进入。|
|[Data/Type.json](Data/Type.json)|商铺、海报与楼层导视的独立中英文字表。图稿由 [制图脚本](Source/graphics.py) 绘制，修改后重新构建 Retail。S03 的实际袋面和 036 小票继承已有组件，分别见 Graphics 下的 S03 文件。|
|[Data/Walks.json](Data/Walks.json) 和 [Data/Risers.json](Data/Risers.json)|各段脚下点、累计长度及南梯逐级坐标。选中对应相机改自定义属性 Walk_m 可沿轨迹定位。视频使用同一路径，转头角度、起停节奏另存为 [Film.json](Data/Film.json)。|

### 恢复场景

从 Art/Park_21 执行。安装 Blender 4.3、Python 3、NumPy、CairoSVG 和 Noto Sans CJK SC。大地图的开销较高，可先独立打开 Retail。P20 的原分块、P08 两间商店和上游组件引用已随完整版打包。

```bash
export OPENBLAS_NUM_THREADS=1
python Source/graphics.py
for block in Street Mall
do
  blender -b "../Park_20/Scenes/$block.blend" --disable-autoexec --python-exit-code 1 -P Source/refit.py
done
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/build.py
blender -b ../Park_20/Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/master.py
blender -b Scenes/Street.blend --disable-autoexec --python-exit-code 1 -P Source/labels.py
python Source/plan.py
```

- 先切分门口、楼梯和设备房占用的原网格。三层 306 的局部切除使用面包店集合的局部坐标，保留完整地面。见 [首层记录](Checks/Street_cuts.json) 和 [商场记录](Checks/Mall_cuts.json)。
- C04 旋转整套集合。C03 从原后柜和展示窗选件。201 至 204 取用原商业楼层的运动、服饰、美发和维修家具。按原尺寸重排，筛选数量见 [Parts.json](Data/Parts.json)。49 个灯片共享一个网格，调整角度和尺度。场景层的共享网格与 UE 的实例化批次分别统计。
- A 座沿用 P20 造型与材料，替换十二层交付台上的旧包裹。挂接 [handoff.py](Source/handoff.py) 后，同一网格及材质可在 S03 与 1206 复查。两处可见状态在游戏内应交给任务逻辑管理。
- 曲檐、楼梯和墙体目前按场景分组交付，尚未拆成全部可拼装的 UE 构件。P20 沿用的 [素材授权](../Park_20/Credits.md) 包含 Marble 01 与 Oak Veneer 01。项目自有资产沿用仓库授权。

### 复验

```bash
export KOD_CACHE="$PWD/Cache/check"
mkdir -p "$KOD_CACHE"
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/verify.py
blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/trace.py
for profile in baseline people cart wide
do
  KOD_PROFILE="$profile" python Source/sweep.py
done
python Source/floor.py
```

[总图链接](Checks/Park.json) 和 [回读结果](Checks/Bindings.json) 用于检查库、实际网格引用、图稿、镜头和驱动。几何提取包含展开的集合实例，在路径周边限定范围读取网格三角面。检查范围不含其他方向的全部楼层、曲线物件、碰撞代理或动态开合过程。

|项目|读法|
|---|---|
|[地面](Checks/Floor.json)|沿线间隔不超过 1/6 m，下探 0.298 m、上探 0.226 m。命中说明附近有网格，台阶高差和可攀爬性仍需引擎检查。|
|[常规](Checks/Sweep.json) 与 [扩大](Checks/Tests-people.json)|逐段测试有坡度的矩形体积，加拐点站立盒。常规宽 0.68 m，检查距地 0.295 至 1.805 m。扩大宽 0.74 m，检查距地 0.262 至 1.95 m。两种都对 10 条路径做了 239 次测试，电梯垂直换层单独跳过。|
|[加宽探测](Checks/Tests-cart.json) 与 [替代停靠位](Checks/Wide.json)|宽 0.90 m、高度检查至 2.05 m 时，原 S03 的台沿、凳子及 203、204 深处柜架各影响一个停靠位置。将取餐点向西挪动，并让两间店的停步点后退 0.166 m 后，加宽复验无阻挡。该替代路线仅作几何试验，未改变影片路径。|

### 导出和校对

静帧用 Cycles、Open Image Denoise 命令行程序和同一相机。复查视频另需 ModernGL、EGL、Pillow、FFmpeg 和 FFprobe。评审页生成需 ImageMagick。页面回归脚本使用 Python Playwright 及 Chromium。

```bash
SPP=5 SCALE=100 blender -b Scenes/Park.blend --disable-autoexec --python-exit-code 1 -P Source/render.py -- Facade Facade_N Arch Arch_N Court Court_N Entry Steps Turn Shops Third Arcade Leather Isle Pickup Pickup_N Approach Approach_N Lobby Lobby_N Lift Handoff Handoff_N
SIZE=768 FPS=15 python Source/movie.py
python Source/media.py
python Source/review.py
python Source/check_review.py
python Source/package.py ../KOD_P21.zip
```

本批部分机位使用 88% 尺寸、3 个采样与降噪，其余为原尺寸、5 个采样。上面命令可统一提高至原尺寸。静帧出图按机位保留相应的可见场景分区。视频只保留沿途相关的三角面，使用日夜两套简化着色与距离裁剪。时间轴中的电梯参数占 0.10 m，实际平面步行约 144.95 m，层间高差 46.80 m。平面图按分区比例绘制，供游戏场景评审使用。

如需生成便于单独转发的自包含评审页，执行 `python Source/review.py ../KOD_P21_Review.html`。仓库版只引用同目录视频，减少重复存储。

### 移动端同步片

可执行 `python Source/compare.py ../KOD_P21_DayNight.mp4` 生成上下两轨的同步视频。章节字幕单独保存在 [Chapters.json](Data/Chapters.json)。独立评审页如需减小体积，可将两支视频用 x264 的 CRF 24、veryfast 预设重新压制，文件名和帧率保持一致，再把环境变量 KOD_REELS 指向压制后的目录。这只影响嵌入文件，完整视频仍留在包内。
