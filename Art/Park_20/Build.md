# P20 制作、重建和检查

### 交付物打开方式

解压后保留 Art 目录。打开 `Art/Park_20/Scenes/Park.blend` 看总图。不要在总图旁再叠加 P19 旧版。用 `Parts/Kit.blend` 查看 46 个已标记为资产的网格，含备选款。场景中有 34 种实际落位，191 处对象引用。见 [Data/Parts.json](Data/Parts.json)，三列依次为网格 ID、面数和本批使用次数。面数是源网格多边形统计，尚未按引擎三角形或实例批次计量。

`Scenes/Details.blend` 是本批模型在总装中的源库，含共用网格、材质、灯光和相机。Kit 是从同一批网格导出的分发副本，改 Kit 不会自动更新 Details。修改母件时先更新源库或生成脚本，再导出 Kit。Cup 和 Bag 延续 Components/ShopKit 中的已有规格。新配的 CC0 资产及环境贴图已打包，见 [Credits.md](Credits.md)。窗景是三维体块，天空使用两张纯天空环境图。请勿把场景中的项目参考照片直接烘进贴图。

### 从源代码再生成

以下命令在仓库的 Art/Park_20 下运行，使用 Blender 4.3.2、Python、NumPy、CairoSVG 和 Noto Sans CJK SC。离线包带齐查看、出图与沿线检测所需的链接库。完整重建所需的 P19 源块和字表也已随包保留，首次重建时需联网取得 CC0 缓存。重建会覆盖 P20 派生文件，建议在工作副本进行。只看结果可以直接打开离线评审页或总装。

```bash
export PH_ROOT="$PWD/Cache/ph"
export KOD_CACHE="$PWD/Cache/check"
mkdir -p "$PH_ROOT" "$KOD_CACHE"
python Source/fetch.py
python Source/graphics.py
for block in Street Mall A; do
  blender -b "../Park_19/Scenes/$block.blend" -t 4 --disable-autoexec --python-exit-code 1 -P Source/refit.py
done
blender -b ../Park_19/Scenes/Details.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/make.py
blender -b ../Park_19/Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/master.py
python Source/plan.py
```

- `Source/refit.py` 对原分块做世界坐标裁切。网格按面切分，灯、字体、曲线和整店实例另查。二层退出办公挑空的店铺仍保留在 P19。商场内部 A 座的旧指向牌已撤下。
- `arrival.py` 定义门槛局部坐标，横轴指向东南，内轴指向东北。 `garden.py` 定义树、花池、坡道侧净距。 `envelope.py` 生成塔楼层带和两翼底面。 `stock.py` 将同款物件归一至米制基点。 `studio.py` 和 `market.py` 负责摆放。字稿修改从 `Data/Type.json` 进入，重新执行制图和源库打包。
- `master.py` 沿用 17 条相机路径。地面路径改为从南侧步道进入西南角。旧的从商场穿门方案仅在 P19 可见。气氛验证使用关键帧，沿用时钟刻度，没有接入 UE 天气系统。

### 复查与出图

```bash
export OPENBLAS_NUM_THREADS=1
blender -b Scenes/Park.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/trace.py
python Source/sweep.py
python Source/floor.py
blender -b Scenes/Park.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/landing.py
# oidnDenoise 2.3.3 可在 PATH 上找到，或用 OIDN_DENOISE 指向可执行文件
blender -b Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/render.py -- Fold Portal Lobby Portal_N Fold_N Inside Street Both Bakery Bar Cold Store
blender -b Scenes/Park.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/render.py -- East Studio Desk East_N Studio_N Proof
python Source/review.py
python Source/check_review.py
python Source/package.py ../../KOD_P20.zip
```

[相机数据](Data/Cameras.json) 依次记录相机位置、目标、焦距、纵向移轴。Cycles 按区域关闭无关分块，使用低采样与 Open Image Denoise，细枝、文字边缘和反射可能发软。评审页用 ImageMagick 编码内嵌图片，用 Playwright 和 Chromium 检查页面。场景保留额外试机位，评审只刊登已检查的机位。

[总图回读](Checks/Park.json) 检查链接、场景对象、实例和主线相机站点。[连续体积检查](Checks/Sweep.json) 使用宽 0.68 m、距地 0.295–1.805 m 的直立截面和端部方盒。楼层切换跳过。楼梯按斜线近似。三角面以可见网格和集合实例的原始网格为准，不覆盖所有曲线边缘、修改器、门扇运动和人群。南侧从过街点 (0, −79.15) 起检查。[脚下及挑空检查](Checks/Floor.json) 沿路径约每 0.167 m 垂直投影，在挑空内部抽查 4.92–7.45 m 标高带，避开结构柱。它只用于静态几何排查。

完整引擎验收仍需单独验证，尤其是门前会车、车库出坡视距、楼梯改道、日夜曝光、透明材质层叠和远景 LOD。

[三层封口](Checks/Landing.json) 在原下降口上按 12 × 24 格点检查补板下表面。该改动处于 10.50 m 以上，位于已测步行净空和二层抽样带上方。封口只保留上行楼梯的落脚面，尚未补建向下疏散支路。

[补板后总装复读](Checks/LinkedLanding.json) 共 18,704 个场景对象，较先前通路测试多一块落地板，17 个相对链接库全部载入。
