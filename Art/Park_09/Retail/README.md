# 商场上层 · 成衣与户外装备

|可独立装配的店铺|店内视角|几何与灯控|货品表|相机|
|---|---|---|---|---|
|[Fashion.blend](Fashion.blend)|[成衣](Fashion.png)|[21 档](Fashion_QA.csv)|[陈列](Fashion_Goods.csv)|[4 个机位](Fashion_Cameras.csv)|
|[Sport.blend](Sport.blend)|[运动户外](Sport.png)|[21 档](Sport_QA.csv)|[陈列](Sport_Goods.csv)|[4 个机位](Sport_Cameras.csv)|

成衣店用玫瑰布帘、象牙色地板和悬环灯，样衣区保留空衣架和暂放在座凳上的衣服。户外用品店用深灰混凝土、荧光色收边与外露风管，试背区配置长镜、座凳、登山鞋和背包。两店各自保留原生衣物褶皱、袖口、鞋底、挂签和收银小物。陈列人台为无面部特征的展具。

整店仅变换 **CTRL Fashion** 或 **CTRL Sport**。局部地面 Z=0，宽 8 米，深 7.8 米，地板构造下探 8.55 cm，顶标高 4.084 米。入口 (4, 0)，朝 +Y 进店，卷帘在门楣内收起。Closed 默认 0 全开，1 为关闭，净高 3.06 × (1 − Closed) 米。Interior 控制九盏面光与内灯，Sign 控制店徽、店招文字及入口灯，默认均为 1。无自动时间轴。

两家全开均净宽 2.64 米，净高 3.06 米。检查 X=4、Y=0 至 4.5 米、Z=1.4 至 210 cm 的直行带，按场景三角形外接框计算，成衣店保守净宽 2.550 米，户外店 2.432 米。卷帘每 5% 回读一次，交错调光确认独立响应。成衣店 191 个对象、108,794 个展开网格三角形，户外店 171 个对象、96,430 个展开网格三角形，另有各 4 个文字曲线对象。货品表记录共用网格的可替换陈列，不含合并在柜体内的散件。未测单件衣料交叠、角色试穿、UE 碰撞或光照代价。

## 复现

在本目录使用 Blender 4.3.2。首条覆盖同名场景。第二条重开两份场景，检查后退出。附加 `-- --render-preview` 各出一张店内图，需设置 OIDN_BIN 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise 或将可执行文件加入 PATH。

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P build.py
blender -b -t 1 --factory-startup --disable-autoexec --python-exit-code 1 -P check.py
```

图形店徽与中英两层各自独立。仅改字时更新 [Strings.json](Strings.json)，用 Python 3、fontTools 和 Noto Sans CJK Regular 的简中字体执行 `python3 type.py` 生成 [Outlines.json](Outlines.json) 后重建。字体路径可由 CJK_FONT 指定。语言键保留在文字对象的 Key 属性。中英文都只列为试拍用字，字长变化需重看门头。
