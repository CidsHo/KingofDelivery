# P09 · 上层餐饮店

|[Bake 烘焙坊](Bake.blend)|[Noodle 面馆](Noodle.blend)|
|---|---|
|[![烘焙坊](Bake.png)](Bake.png)|[![面馆](Noodle.png)](Noodle.png)|
|左侧自选架、托盘与面包夹，中央玻璃展柜，右手打包取餐。后墙为双列层炉，靠墙有两桌座位。托盘上的碎屑和空位表示取样留下的痕迹。|左窗点餐、右窗取餐。后厨有汤锅、滤篮、蒸笼、配料槽与排烟罩。两侧四桌布置不同，包含使用后的汤碗、杯印和酱汁。|
|[机位](BakeCameras.csv) · [走带](BakeQA.csv) · [逐段](BakeCentre.csv) · [卷帘](BakeShutter.csv) · [灯路](BakeCircuits.csv)|[机位](NoodleCameras.csv) · [走带](NoodleQA.csv) · [逐段](NoodleCentre.csv) · [卷帘](NoodleShutter.csv) · [灯路](NoodleCircuits.csv)|

## 装配和内容

- 每间店独立追加同名集合。变换唯一根物体 `CTRL Bake` 或 `CTRL Noodle`。局部范围 X 0 至 8 米，Y 0 至 7.8 米，入店为 +Y，中心入口 (4, 0, 0)。地面结构下至 −0.119 米，顶棚下表面 3.596 米，店招顶高 4.11 米。各店 90 Cameras 组可独立移除。
- 根属性 `Closed` 从全开 0 到关闭 1，`Interior` 控制店内与厨房灯，`Sign` 控制店招及门面。默认 0、1、1。各店 6 盏面光源，机位表以米为单位。将入口中心对准铺位后校核合层地面与层间板。
- [文字表](Strings.csv) 每行保留稳定键、中文、英文、使用位置和审核状态。各店 85 Text 集合可单独隐藏。所有可读字均为可改 FONT 对象，仍待校审。门楣的麦穗与面碗为独立图形，商品纸袋只有图标。材质使用程序节点。内嵌 [字体子集](Food.otf) 取自 Noto Sans CJK SC Regular，[字体许可](OFL.txt) 随附。
- 取餐站位建议分别为 (6.68, 4.56, 0) 和 (5.53, 4.56, 0)，向 +Y 对准柜台。只验证几何通行，未绑定订单、取物、客流或 UE 碰撞。

## 复现

使用 Blender 4.3.2，重建会覆盖同名交付。新增字符时先用带 fontTools 的 Python 运行 `python3 subset.py`，默认读取系统 Noto Sans CJK Regular 集合索引 2，可通过 `FOOD_SC_FONT` 指定 TTC 文件。预览需在 PATH 中提供 Intel Open Image Denoise 2.3.3 的 oidnDenoise，或设置 `OIDN_BIN` 为绝对路径。

```sh
for name in Bake Noodle
do
  blender -b -t 1 --factory-startup --python-exit-code 1 -P build.py -- "$name"
  blender -b -t 1 --disable-autoexec "$name.blend" --python-exit-code 1 -P verify.py
  FOOD_PERCENT=93 FOOD_SAMPLES=3 blender -b -t 1 --disable-autoexec "$name.blend" --python-exit-code 1 -P preview.py
done
```

## 静态检查

|检查范围|烘焙坊|面馆|
|---|---|---|
|门框开口与导轨之间宽度|2.64 米／2.60 米|2.64 米／2.60 米|
|全开净高|3 米|3 米|
|X4 米入内 4.5 米，90 段最窄对称净宽|2.29 米，试吃岛|2.60 米，卷帘导轨|
|室内 6 段棱柱检测|0 项接触|0 项接触|
|17 态卷帘、5 组灯路|通过|通过|
|对象数及网格三角面，不含动态文字三角化|87 件，85,240 面|87 件，75,037 面|

面馆取餐窗上沿饰条最低 2.1615 米。按 2.20 米净高检测，原定 Y4.64 米横向站位的检测盒碰到上沿。横向站位修订至 Y4.56 米，60 厘米宽检测带前沿为 Y4.86 米，与檐边仍有 26 毫米水平间隔。厨房内部两段检查高度 2 米。所有检测按可见实体网格的三角面包围盒进行，不包括排印、光源、顾客与员工。卷帘进入门楣后缩短帘片模拟收纳，未做电机和卷轴。
