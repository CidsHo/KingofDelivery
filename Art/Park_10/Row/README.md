# R01–R15 · 商业街

[Row.blend](Row.blend) · [店铺、入口与交接坐标](Stores.csv) · [世界路线](Routes.json) · [几何与门控验收](QA.csv) · [45 个机位](Cameras.csv)

使用 P04 的米制世界坐标，+Y 北，Z=0 为地面。全部替换原 15 个 R 代理，合层时可移除 Sun 与相机。大楼和陈列各按 R 编号分组。主入口在相应边的正中，朝向为门外方向。每个业态各抽一间独立预览，室内与整合街景的环境光可能不同。

|业态与复核图|门号及朝向|陈列|
|---|---|---|
|[生鲜](market.png)|R01 北，R07 东|木箱、分色果蔬、叠篮|
|[烘焙](bake.png)|R02 北，R08 南，R15 东|玻璃陈列罩、面包、层架|
|[骑行](bike.png)|R03 北，R12 西|轮组、三角车架、展示台与配件盒|
|[图书纸品](books.png)|R04 南，R10 南|书脊、封面、成摞纸本|
|[咖啡](coffee.png)|R05 东，R11 东|双头咖啡机、磨豆机、座席和点心台|
|[花房](flora.png)|R06 北，R14 东|花盆、植株、高低层架和吊牌|
|[家居](home.png)|R09 北，R13 西|釉陶器皿、杯瓶和分组货架|

**CTRL Row** 的 Night 默认 0，调到 1 后天空与阳光转暗，部分楼上窗户和檐灯亮起。Interior 控制 60 盏店内面光及室内发光件，Sign 控制 15 盏入口面光与门楣，两者默认 1。R01Closed 至 R15Closed 默认 0，分别以 26 片帘片收放，1 关闭。收纳在门楣内做帘片堆叠，未做物理卷轴。楼上为可见外观，保留原楼层数与 4.5 + 3.65 × (层数 − 1) 米屋面基准。屋顶另有压顶、设备与送排风管。

每店保留收银区的票据、印刷品、饮料、货箱和交接垫。`pts` 从门外一米起，含门户、转折和末端站位。`drop` 为放置中心 XYZ，标高 0.944 米。逐店检查帘片的开、半、关状态及其他店的独立性，全开时固定门洞 2.42 × 3.12 米。验收脚本对地面以上 1.4 至 210 cm 的三角形包围盒求连续直角路径净宽，最窄对称带 1.024 米。仅在 3.092 米以上有外挑。逐店向交接垫中心和四角投射五条射线，保留 34 × 22 × 45 cm 放置空间。

独立场景共 1,210 对象，网格展开 873,680 三角形，另有中英文曲线 30 个和独立预览太阳光。未核验其他地块客流、UE 角色或性能。R12 朝西正对既有行道树 (87, −9)，树距门口 2 米，接近路线需绕树。交接仅测净空，未加入角色动作。部分陈列按同类复用，包装文字和最终导视仍需另行审核。

## 复现

从本目录使用 Blender 4.3.2，保留项目 [P04 地块](../../Park_04/Site/Lots.csv) 与 [坐标脚本](../../Park_04/Site/blocks.py)。重建覆盖模型和装配表。图像脚本另需 OIDN_BIN 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise，或将可执行文件加入 PATH。

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --disable-autoexec Row.blend --python-exit-code 1 -P verify.py
blender -b -t 1 --disable-autoexec Row.blend --python-exit-code 1 -P preview.py
```

店招只读 [Strings.json](Strings.json) 和 [Outlines.json](Outlines.json)。改字后以 Python 3、fontTools、Noto Sans CJK Regular 简中字体执行 `python3 type.py`，再重建。双语对象分别保留 Key 和 Display。独立小图仅渲染对应铺位集合。

机位表保存场景原相机。R05 和 R06 的铺位较浅，复核图在门内改向第一排陈列，门口局部原点下眼位 (−1.036, 0.803, 1.530)，朝向 (2.706, 5.173, 1.153)，只在出图时改动。
