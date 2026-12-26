# KingofDelivery 交付回执　D_Signs

**D_Signs v01 · 待验收**　依据 main 的 d10e22b。首轮交付 4 种底板的 5 张正面图案。共享尺寸全部沿用。

[正面联系表](Preview/DSG_Front_v01.png) · [灰度联系表](Preview/DSG_Gray_v01.png) · [100 px 对照](Preview/DSG_100px_v01.png) · [逐文件清单](DSG_Assets_v01.csv)

## 资源清单

坐标与实体尺寸单位为厘米。所有 SVG 以毫米为单位，正视、上边朝 +Z，正面 UV 不镜像。每张保留 Base 底色、Artwork 图形及 Editable_text 文字三组。纹理在 Textures/，转曲文件在 Outline/，逐项路径见清单。

|资产名|相对路径|实体厘米或像素|安装基准与方向|三角面和材质槽或图层|可替换项|
|---|---|---|---|---|---|
|12F 目录|[母版](Source/DSG_Floor_12F_v01.svg)|120×145 · 1440×1740|A 西墙 (5,238,92) 起，沿 +Y 展开，正面 +X|三组|Destination，改目标须同步路径与门位|
|1206|[母版](Source/DSG_Door_1206_v01.svg)|33×15 · 1056×480|A 东墙门洞中心 (600,100,0)，正面 −X，安装高度随底板|三组|Room_number|
|1205|[母版](Source/DSG_Door_1205_v01.svg)|33×15 · 1056×480|同板替换测试，未指定新门位|三组|Room_number|
|半日茶间|[母版](Source/DSG_Shop_Header_v01.svg)|180×42 · 2160×504|B 左下 (210,595,235)，正面 −Y|三组，Tea_emblem 固定|Shop_name、Shop_subtitle|
|取餐|[母版](Source/DSG_Pickup_v01.svg)|30×12 · 1200×480|B 中心建议 (195,376,104)，正面 −Y|三组，Tea_emblem 固定|Pickup、English，无订单号|

## 方向与整合

- 目录按 A 组 Layout.csv 投影，图上毫米坐标为 (300 + X, 1206 − Y)，X、Y 取场景厘米值。上北右东，两梯在北。西墙板中心 Y=298，圆点表示板前读者，三角朝西。虚线从读图点指向 1206。出梯面朝南时目标在左前方。
- 出口指向候梯厅南墙中央 180 厘米开口，仅表示离开本厅的方向。请 A 组结合相邻空间确认用途，图中未标消防路线。
- A、B 用 T_KOD_DSG_ 前缀的 PNG 按 sRGB 颜色贴图试贴。B 桌牌正面 X 范围 180～210，与交接区起点 220 留出 10 厘米。底座和安装由场景组处理。C 的订单小票独立。
- 平面稿无占位、磨损、阴影或三维底板。尚未在 A、B 实景或 UE 中检查视距、遮挡、照明及纹理过滤。请分别从出梯和店门 Eye 机位复核。

## 编辑、来源与许可

使用 Inkscape 1.4。直接编辑 Source/ 内的 SVG，保留毫米画板，另存文字转路径的纯 SVG，再按表中像素导出。轮廓和 PNG 均可脱离字体使用。原始模板保留在项目 D_Signs 目录。

- [Noto Sans CJK SC](https://github.com/notofonts/noto-cjk/tree/main/Sans) Regular、Bold，2.004，© 2014–2021 Adobe。用于导视、房号、取餐及英文。
- [Noto Serif CJK SC](https://github.com/notofonts/noto-cjk/tree/main/Serif) Bold，2.003，© 2017–2024 Adobe。用于店名。
- 两者均为 [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/)。编辑时安装对应字体，包内未分发字体软件。日出茶碗图形、导视符号和版式为本轮原创。
- [重建脚本](D_Signs_v01.py) 使用 Python 3.12.14、Pillow 13.0.0、Inkscape CLI 和 Debian fonts-noto-cjk。运行会覆盖同名源稿与输出，手改 SVG 后应另存或在副本中重建。

## 测试方法与结果

逐项检查 SVG 物理尺寸与 viewBox、PNG 分辨率及内嵌 sRGB ICC，5 项全部通过。轮廓文件均无 text 元素，源稿与轮廓均无外链及辅助线。以相同宽度栅格化两版，逐通道平均绝对差小于 0.001 灰阶级（满量程 255）。房号源稿替换编号后一致。按 Lanczos 缩至 100×45 px，原色与灰度下均能区分末位 6 和 5。请以 100% 查看小样。

## 共享尺寸的改动

|对象|基准值|本次值|原因|影响的任务|
|---|---|---|---|---|
|四种底板|见上表|全部一致|沿用模板|无|
