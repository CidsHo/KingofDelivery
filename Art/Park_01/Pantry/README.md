# OF_009 · 办公茶水间

园区 12 层的共享空间样板，净宽 4 米、进深 3 米、净高 3 米。入口至后墙留出操作通道，左侧窗边有两个座位。咖啡机下有一杯刚冲好的饮料，台边搭着毛巾，水槽边留有水滴，后退的高脚凳旁放着手机。门号和公告内容留给楼层安装时绑定，当前牌面未加入可读文案。

|入口 · 153 厘米视高|咖啡台 · 153 厘米视高|
|---|---|
|[![入口](Pantry.jpg)](Pantry.jpg)|[![咖啡台](Worktop.jpg)](Worktop.jpg)|

## 试拼

- 原点是室内左前角地面，+Y 朝后墙。南墙开口 100×220 厘米，中心 (200,0,0)。以 OF_011 走廊为基准，绕 +Z 转 90° 后平移 (−10,50,0) 厘米，走廊侧开口中心即 (0,250,0)。左侧窗朝南，需要预留外窗或采光井。此为独立场景，仍需在楼层合并后实测接缝。
- 若走廊已提供 10 厘米共墙，隐藏茶水间的 `01A | Shared south wall`。门框与门扇在 04、04A 组，保留一套。门扇向内开 164°，通过 `Hinge pivot` 控制。独立试拍的室外光源和背景楼在 05 组，装楼层时由场景照明和街景接管。
- 门框净宽 89.9 厘米、净高 215.8 厘米。已检查门口至台前和沿台面方向两段宽 60 厘米、高约 185 厘米的通行空间。使用静态打开状态与世界坐标包围盒，结果见 [Checks.json](Checks.json)。尚未测试动态开门、实际角色胶囊体、NPC、交互和 UE 导航。

## 模块与试验

[12 种分件](Catalog.csv) · [13 条摆放](Layout.csv) · [2 个机位](Cameras.csv) · [材质槽对照](Palette/Compare.csv)

|组别|内容|
|---|---|
|新建模块|地柜、石英石台板、水槽、龙头、吊柜、开架、咖啡机、电热壶、冰箱、窗边吧台、高脚凳、脚踏桶。高脚凳由同一导出件布置两次。|
|改造与复用|沿用 Rooms_02 的百叶、窗外参考、门框和天花格栅做法。门扇改为右铰链，整体缩短房间进深。复用陶杯、绿植、墙钟、磨损与织物遮罩。小件、灯光和建筑围护留在可编辑场景。|
|源件|云端 `KingofDelivery/Park_01/Pantry/` 下的 `OF_009.blend` 内嵌 10 张贴图，帧 1 和 31 为入口和操作位。`FBX/` 存分件，按摆放表的安装基准定位，含 UV0 和 Wear。未使用遮罩的分件第二通道沿用 UV0。|
|测试变体|`Palette/` 存相同几何的单槽版本。12 种分件各取一件合计 26,296 个三角面，材质槽合计从 49 个降至 12 个。基础版已在空场景回导核对尺寸、槽数、UV 层数和面数。单槽版另核对色板索引与对应面数。|

单槽版供中距离批量实例试验，会损失木纹、织物和磨痕细节。保留前两套 UV，使用 UV2 读取两张 256×8 色板。BaseColor 为 sRGB，RME 为线性数据，红、绿、蓝分别表示粗糙度、金属度、发光强度除以 8。色板按最近邻读取，关闭 Mip 链。光照 UV 另留通道。实际渲染提交次数、材质还原和帧时间需在 UE 5.9 以相同机位测量。

## 来源与重建

项目自制模型与程序化表面。木饰面来自 Jenelle van Heerden 的 [White Oak Veneer](https://polyhaven.com/a/white_oak_veneer)，抹灰来自 Rob Tuytel 的 [White Plaster 02](https://polyhaven.com/a/white_plaster_02)，均为 [CC0](https://polyhaven.com/license)。Diffuse 采用 sRGB，Rough 与 nor_gl 使用非颜色数据，导入 DirectX 法线流程时只翻转一次绿通道。其余四张遮罩沿用项目 OF_002_v02。完整材质节点保留在源场景内。

在完整云端目录副本内用 Blender 4.3.2 执行。重建会覆盖副本的同名输出。

```sh
blender -b -t 2 --python-exit-code 1 -P build.py
blender -b OF_009.blend -t 2 --python-exit-code 1 -P check.py
blender -b OF_009.blend -t 2 --python-exit-code 1 -P export.py
blender -b -t 2 --python-exit-code 1 -P verify.py
blender -b -t 2 --python-exit-code 1 -P palette.py
```

选用与评审图一致的外部降噪流程时，先将 Intel Open Image Denoise 2.3.3 的 `oidnDenoise` 加入 PATH，再执行 `blender -b OF_009.blend -t 2 --python-exit-code 1 -P review.py`。该脚本会覆盖两张样图。使用 Blender 自带渲染也能直接复拍两台相机。
