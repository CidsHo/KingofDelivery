# P19 · 交接与复建

## 打开和编辑

- 在 Blender 4.3.2 打开 [Scenes/Park.blend](Scenes/Park.blend)。保留同级的 Scenes 目录及上级的 Park_15、Components。不要只复制一个总装文件。内存较小时可打开 [Inspect.blend](Scenes/Inspect.blend)，它只加载沿线街区和新增部分。
- 主相机名沿用 `P15 Walk Metro`。相机视图下在对象的自定义属性里拖动 `Walk_m`，范围 0 至 95.274 米。81.091 至 81.191 是轿厢切层保留段。使用时间轴调整天光，615 帧为日间，1290 帧为夜间对照。摄影机运动按照距离控制，时间轴不驱动步行。影片的转头、停留和电梯淡变另见 [Film.json](Data/Film.json)。
- 坐标用米，Z 轴向上。站台 −12.24，站厅与 B1 −6.12，首层 0，二层 +6.00，十二层 +46.80。GLB 导出按 glTF 的 Y 轴向上约定转换。楼层标高已写进位移。不要二次加高或缩放。
- 调整新增物件时编辑 [Details.blend](Scenes/Details.blend) 或生成脚本。A、Street、Rail、Mall、B1 是从历史区块裁切出来的副本，不要在 P17 源文件上作破坏性修改。二层挑空四个边缘、栏杆及上方灯槽在 Atrium 组，楼板切口在 Mall 区块。
- [Parts](Parts) 五个 GLB 仅含新增与替换部分。跨文件用 source 名关联母件，勿把相同货架、工位椅、梯门或包裹导成多个资产。[Parts.json](Data/Parts.json) 中的 positions 按母件、X、Y、Z、绕 Z 弧度、用途排列。外壳里仍有成组固装件。UE 导入前还要合并适合的材质槽、做碰撞与实例化验证。
- [Type.json](Data/Type.json) 保存主要站名、方向、店名和房号。改表后重建。位图字库只覆盖本轮用字。价签、楼层、商品数字、屏幕示意及部分箭头仍在绘制代码里。若直接修改 [Graphics](Graphics) 中的 PNG，请在材质中重新指定并重新打包。GLB 和 Blender 使用内嵌副本。

## 复建顺序

以下命令从 Park_19 运行，输出会覆盖本版对应派生文件。编辑前请留存自己的工作副本。预制包已经包含可直接使用的总装及依赖，不需从头运行。完全从头裁切还需要本轮以前的 Park_15/Blocks/Mall.blend、Rail.blend，Park_16/Scenes/B1.blend 及 Park_17/Scenes 的 A、Street、Park 和它们的源库。历史副本不全时跳过裁切和重建总装，保留已交付的区块与相机。

```sh
node Source/build.cjs
# 仅在需要从历史区块重新裁切时执行
sh Source/refit.sh
blender -b --factory-startup -t 3 --disable-autoexec --python-exit-code 1 -P Source/insert.py
# 仅在需要从历史基线生成新总装时执行以下两条
blender -b ../Park_17/Scenes/Park.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/master.py
blender -b --factory-startup -t 2 --disable-autoexec --python-exit-code 1 -P Source/master.py
```

使用 Node.js 20+，无 npm 依赖。若只更新新增件且母件名不变，可只执行 build.cjs 与 insert.py，再打开已有总装。重建后的回读脚本会写入四个近景机位，并将总装重存至输入文件路径。

```sh
export OPENBLAS_NUM_THREADS=1
export KOD_CACHE="$PWD/../../P19-cache"
KOD_CACHE="$KOD_CACHE/inspect" blender -b Scenes/Inspect.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/trace.py
blender -b Scenes/Park.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/trace.py
python Source/sweep.py
```

## 重拍

用 Python 3、NumPy、Pillow、ModernGL 5.13、EGL、FFmpeg / libx264。沿用上一步的 KOD_CACHE。临时三角形缓存保留在工作目录外；请为两份缓存预留约 1 GB。图像另需可执行的 Open Image Denoise 2.3.3 命令行程序。若它不在 PATH 中，通过 OIDN_DENOISE 指定绝对路径。

```sh
LP_NUM_THREADS=2 SIZE=960 python Source/walk.py
python -c "import os,json,shutil; [shutil.copy2(os.path.join(os.environ['KOD_CACHE'],q[0]+'.jpg'),'Views') for q in json.load(open('Data/Shots.json'))]"
LP_NUM_THREADS=2 SIZE=768 FPS=15 python Source/movie.py
LP_NUM_THREADS=2 SIZE=768 python Source/entrance.py
python Source/plan.py
KOD_SAMPLES=4 blender -b Scenes/Inspect.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/beauty.py -- Ground Core Studio Desk Proofing Exit Cafe Buns Cold
python Source/review.py
python Source/review.py --standalone ../../KOD_P19_Review.html
python Source/package.py ../../KOD_P19.zip
```

## 适用范围

[回读结果](Checks/Park.json) 来自路线附近渲染网格。步行段纵向采样间隔不超过 0.125 m，左右各查 0.34 m，检查高度 0.295、0.59、1.06、1.53、1.792 m。另从中线与左右偏移 0.298 m 处向上检查，根据脚下射线判断是否有地面。挑空用 0.46 m 间隔的竖向网格查二层残板，避开边柱。此项不验证结构承载或栏杆规范。

[体积复查](Checks/Sweep.json) 对每段走线用半宽 0.34 m 的直棱柱裁切三角面，路径端点补方形站位，垂直范围从脚下 +0.295 至 +1.805 m。楼梯棱柱随踏步路径抬升，轿厢跨层不检查。包含两店和西侧后通道的补充线位。前三十厘米脚部、动态行人、货车移动、门扇动画和 UE 控制器均未覆盖。
