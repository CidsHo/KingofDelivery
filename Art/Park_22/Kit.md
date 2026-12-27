# P22 街区组件库

[打开陈列场景](Parts/Catalogue.blend)　·　[母件尺寸和引用表](Parts/Index.csv)　·　[中英文底稿](Data/Type.json)　·　[材质来源](Credits.md)

解压并保留 Parts 内两份文件的相对位置。用 Blender 4.3.2 打开 Catalogue.blend，可按集合选取 42 个物件。也可将 Parts 注册为资产库，筛选对象类型和 P22 标签。Streetlife.blend 保存被引用的原始网格，直接打开它会出现空场景提示。直接从 Catalogue.blend 追加 Object 或使用资产浏览器拖放即可。

|集合|内容|复用注意事项|
|---|---|---|
|01 Furniture|咖啡桌椅、花盆、花丛、座椅、路灯、地灯和排水口等|摆放植栽时改变朝向、高低与疏密，避免伸入通行带|
|02 Transit|三类门廊、车棚、公交站、围栏和货车外饰|Lorry trim 为原车附加件。与 P15 的 Open lorry 使用相同原点和旋转，单独放置不含车身|
|03 Street kiosks|七种经营用途的亭体与卸货门|窗内陈列已经区分业态。灯光、散摆、站表和店招由总图另行装配|
|04 Activities|球场、秋千和攀爬架|需预留周围空间。设施为静态状态|
|05 Frontages|六种楼体与两种厂房|仅作外观，可单独替换首层和窗带。未提供各层室内|

Index.csv 以米记录网格本地轴向包围尺寸，Instances 统计本期布置表引用数。陈列坐标与原始街区坐标分开，场景里的母件先由生成脚本在 Belt.blend 内创建，再导出 Streetlife.blend 供别处使用。修改分发库不会自动修改总图。完整场景里沿用的车辆、乔木、单车等仍通过 P15 链接。

替换招牌时修改 Data/Type.json 和 Data/Stops.json，然后用 Python、CairoSVG 和 Noto Sans CJK SC 运行 `python Source/typeset.py`。Graphics 下的透明或不透明图稿用于独立平面。更新整场时按完整包的 Build.md 重建街区层。
