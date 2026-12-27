# P10 · 南侧旧街四户

[世界坐标模型](Old.blend) · [入口与交货点](Entrances.csv) · [玩家路径](Routes.json) · [机位](Cameras.csv) · [范围与净空](QA.csv) · [卷帘](Shutters.csv) · [昼夜](Lighting.csv)

|S01 与 S02 门面|S04 生鲜试走|
|---|---|
|[![西段](Westpair.png)](Westpair.png)|[![果蔬](S04Inside.png)](S04Inside.png)|

四个首层店铺各有独立卷帘、结算及交付台。二层以上采用窗格、晾晒栏、百叶、分体空调和雨迹表现住宅外观。屋面有水箱、管线和楼梯间。楼上、后场库房及屋顶仅供外观。S03、街道路面、绿植和行人由总装负责。

|铺位与入口 X 米|经营内容|楼层|场景线索|
|---|---|---|---|
|S01 −44|便利店|3|冷藏立柜、补货纸箱、饮料、日用品和留空货位|
|S02 −35|单车维修|2|独立单车、挂轮与扳手、空压机、油盘和维修工位|
|S04 −26|新鲜果蔬|2|四种果蔬、未满的货筐、散落菜叶、台秤与冷柜|
|S05 −13|小食堂|3|窗前蒸笼、排烟罩、备餐台、叠碗、残汤和杯印|

## 装配

- 在街区副本卸下这四栋旧代理，追加集合 `Old`。唯一总根 `CTRL Old` 保持世界原点。按 [地块表](Lots.csv) 与 [原街区](../../Park_04/Site/blocks.py) 放置，临街入口全部在 Y −80 米，向南进入。首层层高 4.2 米，上层 3.46 米。表格沿用原地块的厘米字段，其他坐标均以米计。
- 总装移除 `Old sun` 和 `Old 90 Cameras`。独立模型的 `Night` 从日间 0 到夜间 1，联动太阳、环境光和部分楼上窗光。合层只需保留窗光并接入园区昼夜。室内光和店招分别受 `Interior` 与 `Sign` 控制，默认都为 1。四个独立开关为 `S01Closed`、`S02Closed`、`S04Closed`、`S05Closed`，默认全开 0，关闭为 1。
- [双语文案](Strings.csv) 尚为校样。可关闭或编辑 `Old 85 Text` 中的 16 件 FONT 对象。内嵌 [字体子集](Old.otf) 来源于 Noto Sans CJK SC Regular，[许可](OFL.txt) 随附。若 CSV 增加新字符，先用 fontTools 运行 `python3 subset.py`，可由 `FOOD_SC_FONT` 指定 Noto Sans CJK Regular 集合路径。
- 342 个对象、76 个网格，实例合计 188,783 个三角面，不含动态排印。帘片共享网格，收起时用缩短和位移模拟隐藏于卷帘箱。独立场景含 24 盏面积光和一盏太阳光。代理碰撞、手部取放、UE 灯光和绘制预算尚待验证。

## 检查与复现

路径沿店面中心从 Y −79 米走到 −84.621 米，按宽 0.6 米、离地 0.01 至 2.2 米的连续直棱柱检查，末端再留 0.3 米。框口检查高度 2.8 米，倾斜雨棚的包围盒候选用实际三角面裁剪复核。外挑雨棚与招牌另测最低点。每户卷帘按 17 态检测。这里只测试本样板内的非文字实体网格，拼街后须复查地面和邻铺。

在 Blender 4.3.2 下于本目录运行。重建会覆盖同名输出。独立预览需要通过 PATH 或环境变量 `OIDN_BIN` 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise。

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P build.py
OLD_PERCENT=82 OLD_SAMPLES=3 blender -b -t 1 --disable-autoexec Old.blend --python-exit-code 1 -P verify.py -P preview.py
```
