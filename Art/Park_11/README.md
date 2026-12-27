# P11 · 园区 B 座和 C 座

|B 座闸机与候梯厅|C 座九楼西侧租户|
|---|---|
|[![B 座大堂](B_Lobby.png)](B_Lobby.png)|[![C 座接待](C_West.png)](C_West.png)|
|[B.blend](B.blend) · [机位](B_Cameras.csv) · [地址](B_Addresses.csv) · [层位检查](B_FloorCheck.csv) · [走带](B_Routes.csv) · [统计](B_QA.json)|[C.blend](C.blend) · [机位](C_Cameras.csv) · [地址](C_Addresses.csv) · [层位检查](C_FloorCheck.csv) · [走带](C_Routes.csv) · [统计](C_QA.json)|

两座继承 [P04 的地块](../Park_04/Site/blocks.py) 与[圆角横带](../Park_04/Site/district.py)。首层 5.4 米，以上层高 3.6 米。屋顶包含百叶机房、排风机与管道。窗带内侧以不同高度的帘片、显示器剪影和四档夜窗表达在用状态。两份文件均为米制世界坐标，首层地面 Z=0。独立检查图只显示本楼，窗外天空和照明由合层场景提供。

|项目|B|C|
|---|---|---|
|开间 × 进深|32 × 30 米|32 × 28 米|
|入口|29, 15|−61, 15|
|层数及屋面海拔|22 层，81 米|15 层，55.8 米|
|大堂|蓝灰金属、右侧访客台与寄存柜|浅石与暖木、左侧接待台与悬吊灯|
|西侧 01 / 东侧 02|数据咨询 / 建筑设计|人才服务 / 美术编辑|
|初始地址|B1201、B1202，41.4 米|C0901、C0902，30.6 米|
|默认展开状态|896 对象，132,640 三角面|816 对象，117,358 三角面|

## 接入与换层

删去两栋旧代理，原位追加 `P11 B Tower` 和 `P11 C Tower`，合模可移除各自的 SUN 和 CAMERA。每座只有一个空根 `CTRL B` 或 `CTRL C`。属性 `Night` 由 0 到 1 控制夜窗及单楼检查日光，`Interior` 与 `Sign` 分管室内灯和标识，默认均为 1。独立场景的天空背景恒定。中英文均保留在独立 Type 集合，文案见 [Copy.json](Copy.json)，数字门牌由层号和房号生成。[Towers.otf](Towers.otf) 为 Noto Sans CJK 简中子集，已改名并内嵌，见 [OFL](OFL.txt)。加入新字后可用 Python 3 和 fontTools 运行 [subset.py](subset.py)。

每栋同时加载首层和一套可换层的双租户内装。修改整数 `Floor` 后，楼板、家具、楼层相机和灯光一起移动至所选层，关闭该层的窗内代理，原层恢复为远景，两个房号和候梯厅数字同步切换。B 可选 2 至 22，C 可选 2 至 15。建议在电梯内切换。开放的轿厢、店门和闸机均为静态通行姿态。北侧后勤户及楼梯间只作围护。

```python
import bpy
ctrl = bpy.context.scene.objects['CTRL B']
ctrl['Floor'] = 8
ctrl.update_tag()
bpy.context.view_layer.update()
```

[Routes.json](Routes.json) 的 z 为地面海拔，pts 为平面坐标，单位米。B01、C01 从雨棚下通往敞开的左侧轿厢。切层后按地址从同位置出梯进门，至交接柜前。每层两户共 70 个可选地址。门心 Y=23.49，驻足 Y=21.236，交接 Y=20.691，柜台高 0.9 米，保留 34 × 22 × 45 厘米无障碍落件区。机位表是初始楼层下的世界厘米值。

## 校验边界

两场景均已重开复验。逐层切换共 35 次，确认楼板海拔、门牌数量及每层隐藏的代理唯一。首层实测，标准层用同一套家具的评估三角面复测走带，并逐层检查外立面不越入路线所在区域。共 72 条折线、218 段，宽 60 厘米、距地 1.2 至 220 厘米，未检出固定几何重叠。UE 载入、门禁联动、轿厢运行、消防疏散、持物动画和动态碰撞尚未验证。

在本目录使用 Blender 4.3.2 执行。重建可加 `-- B` 或 `-- C`。最后两条需要 Intel Open Image Denoise 2.3.3，可用 OIDN_BIN 指定 oidnDenoise。

```sh
blender -b -t 1 --disable-autoexec --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --disable-autoexec B.blend --python-exit-code 1 -P check.py -P preview.py -- B_Lobby
blender -b -t 1 --disable-autoexec C.blend --python-exit-code 1 -P check.py -P preview.py -- C_West
```
