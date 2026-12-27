# P17 复建与核对

## 直接打开

建议先解压后打开 `Art/Park_17/Scenes/Inspect.blend`。在仓库工作树中同样操作。不要将单个场景另存到不同层级，场景引用按相对路径解析。所有完整版视图用 Blender 4.3.2、Cycles CPU、外部 Open Image Denoise 2.3.3 渲染。单看图片无需安装这些程序。需要检查成套街面和未改楼栋时，用云端全景包内的 `Park.blend`。

|文件|用途|主要链接|
|---|---|---|
|Scenes/Inspect.blend|站台、B1、首层大堂与 A 座标准层的审查组合|[链接清单](Checks/Inspect_libs.csv)|
|Scenes/A_review.blend|可单独修改的标准层审查副本，大型本地 JPG 缩到 448 px 范围内|Parts/OfficeKit 与上两级 Components/ShopKit|
|Scenes/Lobby.blend|首层大堂与闸机，含双向门控和等身代理|Components/ShopKit|
|Scenes/A.blend|完整贴图的 A 座分块，仅云端全景包|同审查副本|
|Scenes/Street.blend|外部街道、门头及大堂连接，仅云端全景包|Scenes/Lobby|
|Scenes/Park.blend|保留其余商业区的总装，仅云端全景包|[总装清单](Checks/Libraries.csv)|

`Inspect` 沿用 P15 轻量街道外壳，适合复核站台、地下接驳和室内。完整街面及周边须以总装为准。两个组合均从西梯换层。打开总装的相机，自定义属性 `Walk_m` 从零滑到上限，按米推进。相同 XY 的竖向跳变预留 0.1 m 参数用于切换。时钟不跟随步行进度，615 和 1290 分别相当于 10:15 和 21:30。

## 可调参数

|所在文件|对象或集合|用法|
|---|---|---|
|Lobby|CTRL West、CTRL Centre、CTRL East|分别调节 Open 0–1。首层西梯控制为 P13 lift Street|
|Lobby|CTRL Public|Night 由时钟驱动。Power 是独立照明控制|
|A、A_review|CTRL 1206、CTRL 1207|Open 从 0 调到 1，分别绕窗侧和内侧转轴开启 90°|
|A、A_review|SLIDE  •  0 free   1 busy|Busy 0 表示空闲，1 表示使用中。原始控制和 36 mm 滑块来自 D 组|
|A、A_review|P17 A Fit|开启相机图标查看等身代理。Lobby 内为 P17 G Fit。发布游戏时排除这两个集合|
|A、A_review|05 DisplayId、06 zh-CN、07 en、09 Free / Busy|切换 1207 编号与语言。标牌挂载空对象为 1207 • status and sign|

链接进上层场景的对象在源分块中编辑。已保留 1206、1207 与茶水间的原有分区结构。A 分块采用实际标高 +46.80 m，首层和地下继续沿用 P15 世界基准。不要同时加载 A 与 A_review 或同时加载旧版街道和 Street。

## 从源文件复建

只在副本中执行，脚本会写入指定输出。下列命令相对 `Art/Park_17`。需要现有 P15 的 A、Street 原版分块，P16 的 Route1206、Junction16，P13/Journeys.json、P15/Walks.json，公共库和 A–D 分包原路径。仓库保留审查副本和配方。完整旧分块取自 P15、P16 历史云端包，P17 成品包直接包含修改后的分块。

```bash
mkdir -p Scenes Checks Parts Data Views
function kod_blender_step() {
  blender -b --disable-autoexec -t 4 "$1" --python-exit-code 1 -P "Source/$2.py"
}
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/library.py
kod_blender_step Parts/OfficeKit.blend exchange
kod_blender_step ../AI_Tasks/A_OF012/A_OF013_v02/Source/A_OF013_v02.blend lobby
kod_blender_step Scenes/Lobby.blend grout
kod_blender_step ../Park_15/Blocks/Street.blend street
kod_blender_step ../Park_15/Blocks/A.blend floor
kod_blender_step Scenes/A.blend finish
kod_blender_step Scenes/A.blend compact
kod_blender_step ../Park_16/Scenes/Junction16.blend connect
kod_blender_step ../Park_16/Scenes/Route1206.blend connect
kod_blender_step Scenes/Inspect.blend readback
kod_blender_step Scenes/Park.blend readback
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P Source/sight.py
kod_blender_step ../Park_15/Blocks/A.blend measure
kod_blender_step Scenes/A.blend measure
kod_blender_step Scenes/Lobby.blend measure
kod_blender_step Scenes/A.blend walktest
kod_blender_step Scenes/Lobby.blend walktest
python3 Source/map.py
python3 Source/report.py
python3 Source/review.py
```

`compact` 调用 ImageMagick 的 convert 生成缩小贴图。平面脚本使用 Python 3、Pillow、NumPy 和 Noto Sans CJK。临时三角投影 `Checks/plan.tmp` 由 walktest 生成，不随包发。对照页生成需要 P16 的 Review.template.html。渲染器从 PATH 或 OIDN_BIN 查找 oidnDenoise。相机、时段、分辨率百分数和采样数的示例如下。

```bash
blender -b --disable-autoexec Scenes/A.blend --python-exit-code 1 -P render.py -- Gallery,Day,50,5 GalleryFit,Day,51,5 Gallery,Night,49,6
blender -b --disable-autoexec Scenes/A.blend --python-exit-code 1 -P Source/stools.py -P render.py -- TeaInside,Day,53,6 Tea,Day,49,5
blender -b --disable-autoexec Scenes/Lobby.blend --python-exit-code 1 -P render.py -- GatesFit,Day,55,6 GatesClosed,Day,55,6
```

## 测量和交付边界

- 以米、Z 向上、欧拉 XYZ 弧度记录，实例表仅统计 P17 通过库放置的网格。房间自身的墙、门套和旧家具、A 组整体大堂和 D 组文字装配体不混入母件统计。
- 读取展开后的可见网格，按完成基准以上 0.018–2.10 m 截取三角面包围盒，整段投影到横向取共同通行范围。弧形和斜面采用保守外包。连续净宽与按指定中线对称展开的净宽都保留。Junction 原始行是交叉位置的投影探针，不作走廊宽度发布。
- 行走复查计算各轴向段到三角投影的最近距离，包括端点，以两倍距离记录可容纳的圆形包络直径。每隔不超过 10 cm 沿中线及左右 40.5 cm 抽查脚下和头顶。头顶以有命中的采样点取最低值，无命中的次数见 no_ceiling_hit。如整段射线无命中则按检查高度 3.60 m 截止，所列为下限。眼高相对模型设计基准为 1.53 m，饰面另有几毫米厚度。持袋 0.95 m 和双人 2.20 m 为本项目排布目标。
- 开门从 0° 到 90° 每 3° 取样。比较运动网格与邻域静态网格的三角面相交，排除测量人模。门轨、运动人群及两帧间运动未连续求解。
- FBX 按母件单个导出，用 Blender 空场回读比较尺寸、三角面、材质槽、UV 和颜色集。保留材质槽名及 [贴图表](Parts/Slots.csv)。程序化节点、文字和动画不会自动转译成 UE 主材质或游戏逻辑。B、C 既有 FBX 使用各组原版。D 组门牌细节件和 C 组 Hero 只适合近看，距离切换、碰撞、纹理预算、实例批次与帧耗均待引擎实测。
