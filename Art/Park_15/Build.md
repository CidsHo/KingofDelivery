# P15 复建及验收

直接试走请打开完整包的 `Scenes/Walk.blend`。快速看站体、地下空间和塔楼外壳请打开 `Inspect/Junction.blend`。两个文件都需要同目录树内的 Blocks，不要单独拷出。完整场景仅装入和准备依赖图就可能需要数分钟。复建工具会覆盖 P15 的输出，请另存工作文件。

## 坐标、版本和依赖

- Blender 4.3.2，米制，X 向东，Y 向北，Z 向上。材质与灯光以 Cycles 为准。时间轴 0–1440，按分钟取值，昼夜与相机行程分别控制。
- Python 3 及 NumPy、SciPy、Pillow。字体子集已随包附上。变更文案后先用 fonttools 和 Noto Sans CJK Bold 运行 `python3 typeface.py`，再重建对应层。授权见 [OFL](Type/OFL.txt)。
- 以 Park_15 为当前目录。完整包提供打开和验收需要的依赖。重新切割基底还需同级 Park_14 原件，尤其是 Street、A 两个原始库。新总装不依赖 P14 的绝对路径。轻量包和 GitHub 版带精简总装和六个分区，含办公室的完整总装在云端完整包。
- P15 使用原楼层几何和坐标。不能将 P14 的地板、站厅南墙和 P15 叠放。P15/Blocks 中的 Ground、Street、Rail、Gardens、A 是替换件。Face 是为精简参考而保留的外皮库，不与实体室内同时显示。

## 从 P14 基底复建

先有完整包中的未改动库，或把 Park_14/Blocks 中同名未改动库复制过来。复建指令在 Linux Bash 下执行。

```bash
mkdir -p Checks Blocks Inspect Scenes Views Exchange
python3 routes.py
for tag in Street Ground Rail Gardens
do
  blender -b --disable-autoexec "../Park_14/Blocks/$tag.blend" --python-exit-code 1 -P cuts.py
done
blender -b --disable-autoexec ../Park_14/Blocks/A.blend --python-exit-code 1 -P office.py
for tag in market motor sky
do
  blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$tag.py"
done
cp ../Park_14/Inspect/Visit.blend Inspect/Junction.blend
blender -b --disable-autoexec Inspect/Junction.blend --python-exit-code 1 -P junction.py -- --build
cp ../Park_14/Scenes/Park.blend Scenes/Walk.blend
blender -b --disable-autoexec Scenes/Walk.blend --python-exit-code 1 -P add.py
```

## 重新验收现有总装

```bash
export OPENBLAS_NUM_THREADS=1
blender -b --disable-autoexec Inspect/Junction.blend --python-exit-code 1 -P junction.py
blender -b --disable-autoexec Scenes/Walk.blend --python-exit-code 1 -P audit.py -P vehicle.py -P support.py
python3 paths.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P exchange.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P return_test.py
python3 atlas.py
python3 review.py
```

- `audit.py` 在日间对渲染可见几何进行保守的三角面包围盒扫查。地面带宽 60 cm，高度区间离地 1.4–210 cm，包含摆件和文字，细小草束作为装饰排除。通行条件采用当前摆放和开门姿态。台阶用 `treadcheck.py` 检查每个踏面的净空和三轨支撑，新增的折返平台每处取七个横向位置。
- `support.py` 对本轮新增平路用间隔不超过 20 cm 的三轨射线复核。起点为完成面上方 2 cm，向下 5.6 cm。A/B/C 原地铁入口及站台区以既有单项验收为准。地面路网依赖 P04 地块表、P12 可走区和新障碍栅格。
- `vehicle.py` 对两条车道按约 19.4 cm 纵向间隔检查横断面，1.90 m 宽取 11 轨，贴地避让区为 3.7 cm，净高要求为 2.20 m，报告最大记录 3 m。未包含车长、前后悬、轴距、转向极限、对向会车或物理悬挂。
- 检查报告保存在 Checks。复用开关测试不会保存到任何场景文件。使用 `--survey` 时仅输出疑点，不因碰撞提前停止。
- 路线平面采用实测门洞、楼梯、井位和主要地块的概括轮廓，仅用于定位。离线 HTML 内嵌全部画面。重生成需同级的 P07、P14 对照视图，模板和脚本见 Review.template.html 和 review.py。
- 用外部 Intel Open Image Denoise 2.3.3 渲染预览时，设置 OIDN_BIN 为 oidnDenoise 的绝对路径。示例命令为 `blender -b --disable-autoexec Blocks/Market.blend --python-exit-code 1 -P render.py -- Arcade,Day,69,6`。最后两项是分辨率百分比和采样数，正式评审可增大采样。

首层铺装下的结合层和 B1 金属压条由 joints.py 写入 Walk 的 P15 Joint beds 集合。三个室外/大堂垫层顶面低于完成面 4.5 mm，不遮挡石材。

重新生成三张评审板可执行 `python3 panels.py 1 2 3`。需要 Linux 下的 libcairo、librsvg 及 Noto Sans CJK SC 字体。

补充的南路街景使用 `blender -b --disable-autoexec Inspect/Junction.blend --python-exit-code 1 -P streetscape.py -P render.py -- Gateway,Day,63,5`。它在精简检查文件中临时把街道、沿街商铺和道具替换成源库，用于观察车库与周边建筑的比例，不覆盖精简总装。
