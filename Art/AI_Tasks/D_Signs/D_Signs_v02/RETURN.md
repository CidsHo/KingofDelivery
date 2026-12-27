# D_Signs v02 · B01 双语物料

[导向正面与灰度](Proof/Route.png) · [153 cm 同机位对照](Proof/Sight.png) · [图层资产](Assets.csv) · [字段与位置](Binding.csv) · [建议新增词条](Add.csv)

## 安装和方向

|图案|净面 cm|视线与转向|校样机位|
|---|---|---|---|
|West|256×68.2|朝北，在 (0,−4000) 左转向西|P02 Through the doors|
|North|256×68.2|朝西，在 (−1200,−4000) 右转向北，前行 400 cm 到大堂|P02 Turn west|
|Fork|200×34|朝南，(−1200,−2900) 左到设计工作室，直行至会议室|P06 Turn|
|End|144×32|朝东，(506,−2900) 左转至 (506,−2800)|P06 East|

West 沿用 P02 direction.py 净面，North 暂沿用同规格。Fork 和 End 为按参考图估算的试挂尺寸，未改共享底板。箭头均相对玩家。Sight 为 P02、P06 渲染参考上按画面配准的平面试挂，原图在左，新图在右。前三处能判断箭头，东廊远端只占 500 宽画面约 29 px，不宜依赖远端小字，需保留分叉预告并近看复验。未验证真实遮挡、反射、发光或 UE 交互。

## 使用方法

按 Assets.csv 的顺序原位叠放同尺寸 sRGB PNG。Base 无字，箭头和图标独立。关字时隐藏 Zh、En、Number 开头的图层。Proof 内合成图仅供审阅。SVG 分组可编辑，毫米坐标原点左上。Binding 的 X 为水平中心、Y 为文字基线，尺寸均为毫米。编号为字符串，从 Bilingual/Data.json 取值。文案由 Bilingual/Strings.csv 和增量 Add.csv 取值，A 座词条待整合。正式装配时绑定房间 ID，禁用旧方向牌。

使用 Inkscape 1.4、Python 3.12 和 Pillow 13。进入本目录运行 `python -B build.py`、`python sight.py` 重建，会覆盖对应导出与 SVG，请先保存手改版本。字体为 Adobe [Noto Sans CJK SC](https://github.com/notofonts/noto-cjk) Regular / Bold，SIL OFL 1.1，未打包字体文件。图标自绘，场景图引用本仓库原机位。源文件与回执以本目录为准。

## B01 装配表

[双语、关字与 100 px 对照](Proof/Kit.png) · [目录大图](Proof/Directory_Bilingual.png) · [自动复核](verify.py)

|资产|cm 与像素|安装与复用|
|---|---|---|
|DoorOffice / DoorStudio / DoorMeeting|33×15 · 1056×480|同一通用 Base，中心高 158 cm，Symbol 和 Number 独立|
|Office / Studio / Meeting / Pantry|33×8 · 1056×256|与房号左齐，中心高 145 cm，茶水间取 Park_06/Strings.json 的 dir.pantry|
|Free / Busy|22×6 · 880×240|居中高 134 cm，勾与横杠随状态替换，灰度可区分|
|Shop|180×42 · 2160×504|正面 −Y，复用首轮 Tea_emblem。B、C 可取 [透明图形](Layers/T_KOD_DSG_Shop_Emblem_v02.png) 或 SVG 内同名组|
|Pickup|30×12 · 1200×480|正面 −Y，[手托杯](Layers/T_KOD_DSG_Pickup_HandCup_v02.png) 单独开关|
|Directory|120×145 · 1440×1740|P04 北上示意，双梯、读图点、路径、箭头、目标分组。读图点暂按 P06 目录前约 65 cm。仅表示寻路，不作疏散依据|

门号与功能分两块按高度组合。店名使用 Adobe Noto Serif CJK SC Bold 2.003，SIL OFL 1.1，来源同上。店徽矢量读取 v01，未改首轮。16 份源稿、79 个输出图层、36 个文字及数据字段。运行 `python verify.py` 复核合成与关字逐像素一致、透明通道、文字宽度和越界。100 px 宽以四位号和形状为主，功能小字需近看。无三维尺寸改动。P06 场景目录净面仅 106.9×131.6 cm，安装 120×145 cm 母版前请整合组确认留边，勿直接拉伸。

## 近景精度与场景校对

[1207 高精度 Blender 母版](Detail/DSG_Meeting_v02.blend) · [安装与操作](Detail/README.md) · [153 cm 视高](Detail/Hero.png) · [状态滑块近景](Detail/Slider.png)

本次按近景评审需求新增独立试件，未替换 A 组底板。使用拉丝金属、内嵌压条、独立圆角、凹槽、十字紧固件和滑轨。开关行程 36 mm，Busy 驱动中英文及位置。高模仅供近景和后续烘焙，未做引擎端优化。图案仍保留平面无阴影版本。近景图在渲染后运行 `bash clean.sh Detail/Hero.png Detail/Slider.png` 降噪。

[场景复核记录](Review/README.md) · [地铁原样、调整及关字](Review/Rail.jpg) · [八个门牌机位](Review/DoorCameras.csv) · [文字绑定](Review/Placement.csv)

已完成 P13 房间与开放数据检查、P14 地铁四机位复拍、P15 两套词库逐对象匹配。尚需整合场景验证 P05 店灯与底板分别关闭、P13 八个门位实景遮挡、P15 商铺与限高牌视距。未更改项目主词表、业务数据或其他组的模型。
