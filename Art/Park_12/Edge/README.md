# H01–H08 与 W01–W03 · 周边住宅和办公楼

[Edge.blend](Edge.blend) · [地块与入口](Entrances.csv) · [路线](Routes.json) · [验收](QA.csv) · [44 个机位](Cameras.csv)

|住宅|办公|
|---|---|
|[H01 代收门厅](Home.png)|[W01 接待门厅](Office.png)|
|[H03 日间阳台](Balcony.png)|[W02 夜间幕墙](OfficesNight.png)|

## 整合

以 [P04 地块](../../Park_04/Site/Lots.csv) 的米制世界坐标直接替换对应 H、W 代理，根为 **CTRL Edge**，预览太阳与机位可在总装时移除。各地块下有独立 Datum、外壳、入口陈设、文字、灯具和机位。小图隔离单栋，未带入外部道路或邻楼遮挡。

沿用旧雨棚方向，所有门均朝南，在南侧正中，+Y 进门。住宅 6 至 16 层，保留层高 3.1 米。办公楼 8 至 12 层，屋面参考高度按 3.9 米乘层数再加 0.8 米。檐口以上可见女儿墙、设备间、双侧送风箱和管道。两侧花池收在地块内。门外行道树和人行道由总装与地景组衔接。

- 住宅首层可见投信格、包裹柜、门禁、代收台、叠箱和两樘闭合层门。南侧阳台有栏杆、花盆或外机，其他开间按窗后空间布置浅柜和不同开合度的布帘。
- 办公一层有前台、来访座席、电脑、接线、台账与三樘闭合层门。上层按窗格交错下放卷帘，可见屏幕背面与储物柜。
- Night 默认 0。升至 1 后，预览天空和日照转暗，部分窗后亮起暖光或偏冷的灯光，保留其他未亮窗。Interior 和 Sign 默认 1，分别控制室内照明和门口。未加入任何自动时间轴。

## 复现

在本目录使用 Blender 4.3.2。重建会写入同名场景及登记表。小图另需 Intel Open Image Denoise 2.3.3，设置 OIDN_BIN 指向 oidnDenoise，或将可执行文件加入 PATH。

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --disable-autoexec Edge.blend --python-exit-code 1 -P verify.py
blender -b -t 1 --disable-autoexec Edge.blend --python-exit-code 1 -P preview.py
```

入口与台面各自拆出中文和英文对象，源文案在 [Strings.json](Strings.json)。改字后以 Python 3、fontTools、Noto Sans CJK Regular 简中字体执行 `python3 type.py` 生成 [Outlines.json](Outlines.json)，再重建。预览材料均为试用，需在 UE 中另行实现着色、文字键和开关。未制作楼上通行、角色交互或电梯动作。

## 静态复核

- [Routes.json](Routes.json) 的 pts 从门外一米至交接站位，drop 为垫面中心，单位米。住宅路线 5.671 米，办公 7.733 米。住宅门洞 2.236 × 2.55 米，办公门洞 2.982 × 3.245 米。
- [verify.py](verify.py) 使用地面以上 1.4 至 210 cm 的三角形包围盒与直角路线求保守净宽。11 条路径最小对称宽均为 92.8 cm。垫面标高 96.1 cm，中心与四角各测一条射线，保留 34 × 22 × 45 cm 净空。每楼对一樘层门作闭合射线复核。仅检查本地块资产，外部树木与行人需在合层另测。
- 共 3,054 个对象，展开网格 734,612 三角形，另计 44 件文字曲线。55 盏面光和 1 盏独立预览太阳。2,602 个上层浅窗景中，1,306 个随 Night 亮起。亮灯按窗格分布，不对应真实住户数量。未实测场景最终性能。

机位表对应场景内的相机原值。两张建筑外观复核图沿用 Facade 机位，在出图时将镜头改为 21.7 mm，以收进整个屋顶和入口。
