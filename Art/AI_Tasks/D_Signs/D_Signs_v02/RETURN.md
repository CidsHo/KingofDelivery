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
