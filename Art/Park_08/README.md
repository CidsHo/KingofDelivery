# P08 · 商场首层与 036 取件街

[通行记录](Checks/Routes.csv) · [分路调光实测](Checks/Channels.csv) · [机位](Cameras.csv) · [首层路线](Routes.json) · [招牌文案](Strings.json)

首层外包 48 × 50 米，完成面 0 米。保持街边取餐位置、南门 16 米门厅、内街与 A 座大堂坐标。拆掉原来挡在 C01 和商场东侧的样板墙，沿内街东口可向北抵达两部商场电梯和两道扶梯。向西可到寄存、分拣和家庭洗手间。北面的服务台把接待、商业交通和卸货方向分开，东侧保留简餐座位、咖啡台，非公众服务空间保留门禁。

|节点|实景功能|控制或交付|
|---|---|---|
|S03|柜台取件，店门与街道同标高|B 组 v02 为基底。控制器 S03 &#124; Controls|
|C01|陶瓷陈列与卷帘|B 组 v02，门心 (−1, −36) 米|
|[C02](C02/README.md)|书架、图册、翻页图形与打包台|(−12, −44) 米，向南进店|
|[C03](C03/README.md)|皮具、箱包、灯架与提货台|(−20, −44) 米，初始卷帘放下，可独立营业|
|[C04](C04/README.md)|香氛、洗手试用台和护理商品|(−24, −40) 米，向西进店|
|办公大堂|门厅、开放闸机、接待、等候区与两部客梯|平面使用 P02 的 OF_013，候梯点 (−12, −21) 米|
|商场换层|货梯独立，客梯从广场一侧到达|靠西轿厢位置 (2.036, −20.2) 米，1–5 层保持同址|

从 S03 柜台北侧的旧版取件站位到候梯点 95.59 米，包括店内、出门、沿街、过街、门厅、内街和大堂。店门到南门中心的街段为 49 米。036 至 1206 门内共 122.05 米，037 至 1207 桌边共 110.26 米。统计不含电梯垂直行程。咖啡路线向东绕过商场电梯和花盆，开放 C03 后对 13 条走带作 38 段全开检查，详见表中起终点。

## 源文件

完整场景为 `Scenes/P08_Street.blend`，店铺独立带灯光和开闭。C02 / CTRL C03 / C04 Root 的 Closed 为 0 时营业，1 时闭店。Interior 及 Sign 已挂到 P05 的店内和店招控制。默认开闭是陈列状态，独立于时钟。首层中的上部窗格是远观用外观替身。合层时按分区卸下二至五层及办公室活动层的替身。

源包提供 `Source` 下的 S03、C01、共用包装材质，P05 Street 及 P02 的 Arcade、Lobby 三份基底。Git 端 S03 与 C01 见 `Art/AI_Tasks/B_SH003/B_SH003_v02`。大场景从完整源包复现，保留相对路径，先在副本执行。

```sh
python3 routes.py
blender -b -t 4 --disable-autoexec ../Park_05/Scenes/P05_Street.blend --python-exit-code 1 -P build.py
blender -b -t 2 --disable-autoexec Scenes/P08_Street.blend --python-exit-code 1 -P audit.py
blender -b -t 4 --disable-autoexec Scenes/P08_Street.blend --python-exit-code 1 -P render.py -- $(cat shots.txt)
```

复拍依赖 OIDN_BIN 环境变量。仓库复测数值来自接入全区前已裁短过街边界的 Street 文件。保留全长街段重跑时模型统计会不同。门、台面及过街的静态测量不含交通模拟和 UE 运行时。
