# P14 · 复建与校验

完整包可直接打开，重建只在需要换稿时进行。使用 Blender 4.3.2、Python 3、NumPy、SciPy、Pillow。所有路径从 Park_14 执行。保留 P13 原版，以下命令会覆盖 P14 的同名输出，个性化修改请先另存。

## 路面、分件和试走

完整包附有复建本次变化所需的 P13 地面、入口表、场景根、远景装配和 P04、08、12 的少量依赖。P13 的场景根是复建用输入文件。其余楼栋库随 P14 的 Blocks 交付，先将场景根复制到 P14 下再打开。复建更早的分区另见原 KOD_District.zip 和 KOD_Sources.zip。GitHub 版保留 Visit 及三份改动库，可重建轻量装配和分件。

```bash
python3 routes.py
python3 interfaces.py
blender -b --disable-autoexec ../Park_13/Blocks/Ground.blend --python-exit-code 1 -P cut.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P rail.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P garden.py
cp ../Park_13/Proxy/Proxy.blend Inspect/Visit.blend
blender -b --disable-autoexec Inspect/Visit.blend --python-exit-code 1 -P add.py
blender -b --disable-autoexec Inspect/Visit.blend --python-exit-code 1 -P inspect_check.py
cp ../Park_13/Scenes/Street.blend Scenes/Plaza.blend
cp ../Park_13/Scenes/Walk.blend Scenes/Park.blend
blender -b --disable-autoexec Scenes/Plaza.blend --python-exit-code 1 -P add.py
blender -b --disable-autoexec Scenes/Park.blend --python-exit-code 1 -P add.py
blender -b --disable-autoexec Scenes/Park.blend --python-exit-code 1 -P audit.py
python3 paths.py
```

修改 Type/Copy.csv 后，使用 FontTools 的 pyftsubset 与 Noto Sans CJK Bold SC 重建 Type/Transit.otf。示例 `python3 typeface.py`，系统字体路径见脚本。然后重建 rail.py 和 garden.py。保留原字库授权。世界坐标配置在 dimensions.py。Sources.json 记录各库上游出处，实际总装从同包的 Blocks 读取。

## 交换和图像

```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P exchange.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P return_test.py
python3 diagram.py
```

diagram.py 从地块、树木、花池和相机路线生成 Plan.svg。以 1600 × 1900 输出 SVG 即可更新 Plan.png。实际视图采用 Cycles CPU、Open Image Denoise 2.3.3。OIDN_BIN 指向本机 oidnDenoise 可执行文件，已加入 PATH 时可省略。渲染参数依次为机位、时段、相对 1440 × 864 的百分比、采样数。Terrace 保留 P13 相机与 954 分钟时刻。预览中的 Terrace_P13 从原有 P13 原图复制。

```bash
blender -b --disable-autoexec Scenes/Plaza.blend --python-exit-code 1 -P render.py -- Park,Day,54,4 Portal,Day,58,5 Grove,Late,55,4 Deck,Day,53,4 Rill,Late,63,6 Axis,Dusk,55,5 Portal,Night,55,5
blender -b --disable-autoexec Scenes/Plaza.blend --python-exit-code 1 -P render.py -- Plan,Late,60,4 Terrace,Day,58,4 Stairs,Day,55,4
blender -b --disable-autoexec Blocks/Rail.blend --python-exit-code 1 -P render.py -- Landing,Day,60,6 Concourse,Day,62,6 Transfer,Day,58,5 Passage,Day,55,5
python3 review.py KOD_P14_Review.html
```

离线页仅需文件自身，无外部地图、字体、服务端或网络请求。review.py 会读取本地 PNG 或仓库中的 JPG。采样以快速验看构图为目的，细枝、玻璃反射和远处文字会受降噪影响。精查可将输出比例提升为 100，增加采样后覆盖同一机位图片。
