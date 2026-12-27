# P12 · 地面、过街与市政设施

|北园路过街|北园步道|
|---|---|
|[![过街](Ground_Cross.png)](Ground_Cross.png)|[![步道](Ground_Garden.png)](Ground_Garden.png)|

[Ground.blend](Ground.blend) · [平面](Plan.json) · [楼门](Entrances.csv) · [路径](Routes.json) · [步行区域](Walkable.csv) · [设施](Fixtures.csv) · [过街](Crossings.csv) · [机位](Cameras.csv)

## 分区与安装

地面范围 X −225 至 225、Y −175 至 175 米。按 [P04 地块表](../../Park_04/Site/Lots.csv) 留出建筑基底，用 [P10 商店](../../Park_10/Row/Routes.json) 和 [老街](../../Park_10/Old/Routes.json) 校正门心与朝向。车道宽 14 米，东西向中心线 Y=−67、61，南北向中心线 X=−92、76。车行面 Z=−0.006，与 P05 沥青接平。人行完成面 Z=0。步道与车道之间设缘石、开口坡面和黄色触感带。北侧两处小园有环道、横向步道与大树。

1. 移除 P04 原规划铺地、道路、树木及相同占地代理。保留 P05 或 P08 的 02、03、04、06、06B 组。原始范围见 [OriginalBounds.json](OriginalBounds.json)。
2. 在含旧街道的工作副本运行 [Trim.py](Trim.py)。脚本不保存，负责裁切 02A、02B 和 03 至 X=−84…68，处理 R04 与旧人行道交叠，并将 R02 和 R03 的两排共 8 辆电动车沿 +Y 挪 49 厘米。重复调用会跳过已处理对象。R04 采用实际地坪控制线 X=−80.491…−49.509、Y≥−53.4925，保留门槛和侧墙余量。
3. 原位追加集合 `P12 Ground`。X=−84…68、Y=−80…−52 为老街接口。原 P05 的西端地砖只铺到 X=−83，新地面在该边补两条 1 米宽收边。若单独查看本文件，地块和过街接口处为预留孔。车辆、休息设施和街角陈设见 [Props](../Props/)。
4. `CTRL Ground` 是唯一空根。`Night` 从 0 到 1 驱动灯罩、重点区 11 盏补光、检查日光和临时天空。`Sign` 驱动路牌及信号显示。`Interior` 为合层预留，默认 1。合层时可删除自带 SUN 和 CAMERA，使用统一日照和天空。

## 复核与限制

- [QA](QA.json) 和 [检测明细](Clearance.csv) 覆盖 37 处楼门前 4 米 × 3.2 米、112 条候选折线路径、15 块街具预留区、33 个新过街面。按本文件评估三角面包围盒检测离地 5.2 至 220 厘米，折线带宽 60 厘米，276 项均未检出重叠。P05 既有过街另计。
- [Walkable.csv](Walkable.csv) 给出铺地与过街基本矩形。使用时叠加设施、已保留的旧街道和建筑占用。折线按基准海拔 0 米登记。车道路面、坡道和触感砖标高以实际模型为准。现有表格供路径衔接预检，UE 导航和角色碰撞待验。
- 场景包含 721 个对象。按网格去重共 96,292 个三角面，展开 488,784 个。101 株行道树与 89 株园林树共享 4 种树冠。树冠是总装用的低面数版本，近景轮廓仍可见折面。56 座组合信号灯设为行人通行、车辆等待的展示相位，未接交通模拟。
- 两张独立检查图不带周边建筑。机位表用世界厘米，其余坐标表用世界米。路牌文字独立在 11 Bilingual type，替换 [Copy.json](Copy.json) 后重建。新增汉字通过 [subset.py](subset.py) 生成 [Ground.otf](Ground.otf) 并打包。字体源为 Noto Sans CJK 简体中文，见 [授权](OFL.txt)。

## 复现

在本目录运行。首行仅在更新地块、入口或路网时执行，依赖 P04、P10 的基础表与脚本。预览需设置 OIDN_BIN 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise 或将其加入 PATH。

```sh
python3 plan.py
blender -b -t 1 --disable-autoexec --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --disable-autoexec Ground.blend --python-exit-code 1 -P check.py -P preview.py -- Ground_Cross Ground_Garden
```

在合层脚本中指定工作副本与本目录后，可单独执行以下调用。

```python
p = ground_dir / 'Trim.py'
exec(compile(p.read_text(), str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
```
