# P13 · 首期商业区总装

[园区午后](Views/Terrace_Day.jpg)　[街口](Views/Cross_Day.jpg)　[取餐店](Views/Store_Day.jpg)　[电梯](Views/Lift_Day.jpg)　[夜景](Views/Campus_Night.jpg)　[地块清单](Coverage.csv)　[行程表](Checks/Journeys.csv)　[楼层表](Floors/Floors.csv)　[远景模型](Proxy/README.md)

![A 座与周边](Views/Terrace_Day.jpg)

## 打开和试走

解压 KOD_District.zip，使用 Blender 4.3.2，保留 `Park_13/Scenes` 与 `Park_13/Blocks` 的相对位置。首次读取全区需同时展开十个分区。查单件时可以只打开相应的 Blocks 文件。保存模型之前先制作工作副本。主楼地块与楼层使用米和完成面标高。原点附近向东为 +X，向北为 +Y，向上为 +Z。

|场景|使用方式|
|---|---|
|`Scenes/Walk.blend`|全区和七条玩家视角路线。选中 Routes from S03 下的相机，设为活动相机，在物体自定义属性中拖动 Walk_m。默认总览相机 P13 Vista|
|`Scenes/District.blend`|全区装配基准。十个库链接同一套世界坐标，一个太阳和一条日夜时间轴|
|`Scenes/Street.blend`|街面检查。以 Face 替换 A 座 12 楼和商场二至五层内装。不能与全区重复放置|
|`Proxy/Proxy.blend`|34 个建筑远景模型，随包附 glTF 和位置表。没有可进入的室内|

- 从 `Route S03-036` 开始。设好活动相机，切到相机视角，在 Walk_m 上拖动。取餐点从柜台起步，先向北退 33 厘米。过街、穿南门、内街左转、闸机进入大堂。出发点至厅前 95.92 米，再走 3.84 米至西侧电梯。楼上先从同一个位置出轿厢，经东廊进入 1206。另一条路线 `Route S03-037` 走南廊，在 1207 桌边停。茶水间为 `Route S03-Tea`。
- 另四台相机为 `Route ML2_North` 至 `Route ML5_North`，到各层公共主题区。商用梯与办公梯分开。镜头离完成面 1.53 米。Walk_m 属性用 0.1 米的额外参数区间硬切楼层，不计入路程。相机沿实测中心线移动，支持定点检查。转身、伸手和放下的近景使用 P07 独立场景的交付控制器，详见[持物样段](../Park_07/Delivery/README.md)。
- 选中 `P13 lift Street` 或 `P13 lift A`，Open 在 0 至 1 间调整双层门。全开门框限宽 1.377 米。办公轿厢表现上下两个停靠状态，其他梯位表现候梯与换层位置。美术预演不包含连通整栋的动态电梯系统或逐层开放的消防楼梯。
- 在工作副本的 Blocks/Street.blend 中改 `CTRL Orders` 的 Order。36 为 036 纸袋，37 为 037 双杯托。详见[包装、取件和小票](Orders/README.md)。分区以链接方式装入，直接改库数据的正式做法是在分区副本中修改并重载。机位和三维总览页仅供检查。全部开关不依赖自动执行脚本。

|起点 → 终点|入梯前|出梯后|水平长度|交接位置|
|---|---:|---:|---:|---|
|S03 → 1206|99.76 m|30.30 m|130.06 m|门内 0.4 m，后接矮柜交付动作|
|S03 → 1207|99.76 m|18.51 m|118.27 m|会议桌边|
|S03 → 茶水间|99.76 m|19.99 m|119.75 m|水槽前|

[54 条跨层行程](Journeys.json)以同一个平面坐标接合进出梯路线。计入进出轿厢，剔除楼层高差。办公以 12 层为基准。B 和 C 从各自正门开始。公共通道的其他段、铺内路线以及过街段另见[逐段测量](Checks/Routes.csv)。

## 分区边界

|库|装入内容|替换方式|
|---|---|---|
|Street|S03、过街、商场一层四铺与大堂、办公楼外墙及未开放层代理|更换室内前先取下目标楼层代理|
|Mall|商场 2–5 楼，六套原型轮换 24 个铺位|每层一个铺位初始打烊。加上一楼，28 个铺位中默认 23 个营业|
|A|多租户层、公共通道、服务区和轿厢|06–18 层共用一套楼板和交通核，见下文|
|B / C|两套门厅和双租户办公层|各自 CTRL B、CTRL C 的 Floor 控制当前层。共 35 个可选办公楼面|
|Old / Row|S03 以外的 4 家旧街店和 15 家商业街店|沿街首层可进，楼上用于窗景|
|Edge|8 栋住宅与 3 栋外围办公|首层门厅和交接位可达。保留窗、阳台、屋顶和夜间分组|
|Ground|铺地、车行、过街、路灯、庭院绿化、A 座屋顶装饰和边界外轮廓|[复装清单](Urban/README.md)。190 棵原行道树和园林树另加 49 棵花池树，四个树冠网格|
|Props|车辆、寄存与服务道具、S03 新增室外门头|独立图层和夜间亮度。柜台及其商品仍在 Street|

### 换层

A 座 13 层共有 156 个房号，113 个配置为开门。12F 为基准，另设规划咨询、影像创作、研修服务三组装修。共用结构与家具，保留每层开放名单、门牌、材质、灯光、小票和模型变化。详见[租户与楼层方案](Floors/README.md)。室号连续四位，控制器的内部 ID 沿用原型键名。

在 Park_13 下执行。目标文件夹必须是新路径，防止覆盖原有文件。12 层直接打开 District。下例将九层代理撤下，补回十二层外观，把实装办公层从 46.8 米放到 36 米，同时更新两张小票和目的地。生成单独的总装，不向同一栋楼堆入 13 份精装层。

```sh
blender -b -t 2 --factory-startup --disable-autoexec --python-exit-code 1 -P level.py -- 09 ../A09
blender -b -t 2 --disable-autoexec ../A09/Scenes/District.blend --python-exit-code 1 -P checklevel.py
blender -b -t 2 --disable-autoexec ../A09/Scenes/District.blend --python-exit-code 1 -P walk.py -- --save-walk
```

第二条只用于九层校验。换成其他层时略过该条。以 09F 实际装配验证了 [0906、0907、茶水间及梯厅路线](Checks/A09/Routes.csv)。13 层配置另在原型完成面逐层复核，[895 段开放路线通过，197 段因关门单列](Floors/QA.csv)。当前装配和换层由离线脚本完成。

### 昼夜、文字和性能

时间轴 0–1440 对应本地预览分钟，取 504 看晨景，660 看日间，954 看午后，1095 看黄昏，1290 看夜晚。灯具、亮窗、招牌、公共空间按各自的时段变化。图形和字分开。门牌与小票还保留可替换的数字层。商户名与营业表都是样片配置，正式上线前需要文本审核。

- [载入统计](Checks/Loaded.csv)和[面数](Checks/Metrics.json)记录模型与实例展开结果，包含灯光和相机统计的列单独列出。全区高模用于拼接。远景 34 份 GLB 共 40,512 个三角面，首选按地块切换，近景只打开所需的营业面和活动楼面。
- [路网](Outdoor.json)在 20 厘米网格上经过人行范围、安全退距与三角面投影检查，37 个入口点含目标 A 南门。门外采样与精确门外点相差 0 至 10 厘米。路网长度按网格累计，与指定订单路径分开计算。额外查看[门外走带](Checks/Outdoor.csv)、[门扇读数](Checks/Lift.csv)、[分组时钟](Checks/Clock.csv)、[相机回读](Checks/CameraWalk.csv)和[存盘后 28 个机位读数](Checks/Reopened.csv)。
- [默认营业方案](Routes.json)的通道为 60 厘米宽的轴对齐走带，从完成面上方 1.4 厘米查至 210 厘米。以评估后网格的三角面包围盒保守判定。关门店铺另在 P08、P09 开帘检查。该检查不代表引擎中可通行，也未涵盖角色碰撞、动态导航、楼梯攀爬、自动切换、实时灯光或帧率。此处不包含 UE 工程或角色模型。

## 复现

KOD_District.zip 可独立打开、换层和做整区几何复查。重组分区或复现全部画册时，解压 KOD_Sources.zip 至相同父目录。GitHub 的 Art 目录包含代码、数据、轻模型和压缩预览。大文件取自云端压缩包。

```sh
python3 rebuild.py
python3 coverage.py
blender -b -t 2 --disable-autoexec Scenes/Walk.blend --python-exit-code 1 -P reopen.py
python3 review.py ../KOD_District_Review.html
```

第一条需要系统可调用 Blender 4.3.2、NumPy、SciPy。可以设置 BLENDER 为可执行文件完整路径。第二条按地块核对安装位与模型，第三条回读 Walk，最后一条需要 Pillow 和全套分区检查图。完全重建可在源包副本内运行 `python3 rebuild.py --build`，会改写该副本下的编译库、场景与检查表。追加 `--views` 使用 Cycles 重渲，OIDN_BIN 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise。按镜头与时段重建的预览可能出现细微采样差异。独立代理见 [Proxy 的重建方式](Proxy/README.md)。

P13 为总装与街面实景，P05–12 为各阶段的独立样段和分件。早期街面定位图保留在 Views。取餐门头、屋面和外围绿化以最新模型为准。
