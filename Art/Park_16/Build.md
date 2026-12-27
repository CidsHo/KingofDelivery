# P16 复建和验收

## 开始前

当前目录为 Art/Park_16，云端对应 KingofDelivery/Park_16。使用 Blender 4.3.2，默认启用 FBX 和 glTF 插件。普通 Python 步骤用 Python 3、Pillow、NumPy、librsvg、Cairo 和 Noto Sans CJK SC。场景单位米，X 东、Y 北、Z 上，实例 XYZ 为世界米，旋转 XYZ 为欧拉弧度，缩放无单位。未提供独立的 UE 性能采样。

直接看成品无需重建。所有复建都在复制出来的工作树运行，以免覆盖正式库。构建公共库需要 B_SH003_v03 及 C_Delivery_v02 在 AI_Tasks 原路径的源 FBX 与 Layers。P15 基底使用 kit.py、common.py、design.py、market.py、dressing.py、Type。P16 按原脚本中的铺位编号排除 02、06，再装入新引用。P15 源文件保持不变。新工单起步文件另排除 05。

```bash
mkdir -p Scenes Views Checks Data Delivery
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../Components/Source/build.py
blender -b --disable-autoexec ../Components/ShopKit.blend --python-exit-code 1 -P ../Components/Source/exchange.py
for name in assemble coffee
do
  blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$name.py"
done
for scene in ../Park_15/Blocks/Market.blend Scenes/B1.blend
do
  blender -b --disable-autoexec "$scene" --python-exit-code 1 -P survey.py
done
blender -b --disable-autoexec ../Components/ShopKit.blend --python-exit-code 1 -P books_mid.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P readback.py
python3 metrics.py
```

## 可选总装

```bash
for scene in ../Park_15/Inspect/Junction.blend Scenes/Junction16.blend
do
  blender -b --disable-autoexec "$scene" --python-exit-code 1 -P link.py
done
```

完整云端包另有 P15 的 Walk 及全部分区，把上面的两个路径依次改为 `../Park_15/Scenes/Walk.blend` 和 `Scenes/Route1206.blend`。整合脚本只重绑原 Market 集合，其余保留平行目录相对引用。加载完整版可能需要数分钟。原版路线与本次十段几何测试各自记账。

## 实拍

指定 OIDN_BIN 为 Open Image Denoise 2.3.3 的 oidnDenoise 可执行文件，或置于 PATH。Cycles 三次反弹，启用辅助法线和底色降噪。相机默认传感器宽 36 mm。参数依次为相机后缀、时段、分辨率百分比、采样。四舍五入的视高不等同于人物身高。花材与书架沿用原机位，细部另有 1.46 m 视高的近摄。

```bash
SHOT_PREFIX=Old_ blender -b --disable-autoexec ../Park_15/Blocks/Market.blend --python-exit-code 1 -P cameras.py -P render.py -- Shelf,Day,48,4 Bouquet,Day,48,4 Lane,Day,48,4
blender -b --disable-autoexec Scenes/B1.blend --python-exit-code 1 -P render.py -- Bouquet,Day,67,7 FlowerFit,Day,57,5 Shelf,Day,66,6 Flowerhall,Day,57,5 Bookroom,Day,56,5 ReaderFit,Day,53,5 Lane,Day,48,4 Flowerhall,Night,57,5 Binding,Day,56,6
python3 review.py
python3 ../../.agents/skills/kod-scene-production/scripts/verify.py . --root ..
```

## 数值的含义

1. 在重新打开的 B1 中，排除测试人模，按完成面上方 0.02–2.10 m 的网格三角面包围盒，求整段无障碍横向公共区间。该方法会保守收窄斜面边界，不按画面像素或穿过中心的一条线估宽。只处理网格，不把灯光、文字和镜头算作实体。
2. clear_m 是指定轴线所在的连续空带宽，centred_m 是相对该轴线可对称展开的宽。沿指定宽度的左、中、右三条线，每隔不超过 10 cm 向上、向下投射，记录脚下最高点和头顶最低点的差。两处转身通过 1.80 m 方形包住直径相同的圆进行保守检查。
3. 模型按 1.75 m 代理制作，按身高等比得到 1.62 和 1.87 m 比例参考。双人间隔用实际世界朝向的人与袋的包围盒计算，仅表示画面内指定站位。代理没有骨骼和动态动作。正式携物及 UE 碰撞需复测。
4. 尺寸取自现有租界、B/C 组 FBX 和设计样板。花桶上口约 30 cm，带框竖直高度约 32 cm，柜台完成面约 93 cm，书架名义宽 120 cm，层板间距 39.3 cm。开本、品种与操作姿态系按典型物件拟定的设计值，没有现场测绘或厂家背书。
5. FBX_Check 检查 60 个派生文件的尺寸、三角面数、槽数、UV 层数和顶点色层数，不推断材质在引擎的等效性。Exchange 通过 GLB 重导入对照 1,823 个摆放实例的位置和三轴变换。中景样件以视觉距离切换，无自动 LOD 绑定。
