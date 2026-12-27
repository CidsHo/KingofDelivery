# P07 · A 座多租户标准层

[整层俯视](Floor.png) · [交接点与走带](Routes.json) · [84 段复核](Checks/Routes.csv) · [相机](Cameras.csv) · [门牌文案](Strings.json) · [灯光分组](Profile.json)

![12 层模型实测俯视](Floor.png)

北在上，左上角为 (−30, −6) 米，东南角为 (6, −42) 米，标高 +46.80 米。平面由模型面片投影生成，保留主要墙体、桌椅与门扇。顶部遮挡、曲面、柜内层板和低矮地面可能在投影中省略。请用模型和实际门洞表测量。

## 从电梯辨认方向

|区域|玩家线索|用途与交接|
|---|---|---|
|北面 01、02|左侧为模型与图档，右侧有档案柜，隔板、布艺和桌面状态不同|建筑设计、财务服务|
|西北 03、东北 04|书架和低沙发、折返白墙和摄影灯架|城市书房、产品摄影|
|南侧 05–07|单人办公室、东窗工作室、带陈设的会议桌|036 到 1206，037 到 1207。茶水间向西开门|
|东廊 08–10|孔雀绿打样、陶红软包、样板与切割台|[三间精装室内](East/README.md)，门扇开度可分别调整|
|大开间 11、12|临西窗的项目工位与南向联合办公休息区|多组工位共享网格。沙发和台面补充不同班次的使用状态|
|公共区|扶手、楼梯转角、卫生间、设备与门禁|两处楼梯只表现当前层段。保留员工通道和设备间的有限开放状态|

首层闸机后的候梯点为 (−12, −21) 米。12 层以同一平面坐标出梯。到 1206 门心 26.06 米，门内 40 厘米处累计 26.46 米。至 1207 桌边 14.67 米，至茶水间水槽前 16.15 米。完整走带覆盖 18 条路线。检查中发现南端回廊座椅压住了西侧转向，座椅和支架已一并移到北廊目录旁，重测 84 段均无候选相交。

- [交付预演](Delivery/README.md)中 036 与 037 分别测试纸袋和双杯托。玩家视高 153 厘米，动线只覆盖门口至放稳、后退一段。包装由独立的驱动器控制，未加入手臂。
- [茶水间五金](Pantry/README.md)补齐旧门背 12.5 毫米缝隙，重做止口、锁舌、防踢板和握把。保留已有用餐陈设、开度和门洞位置。
- 22 组可覆写的光照控制，含太阳与环境共 [36 条曲线](P07_CurveTable.csv)。时刻是样板测试值。白天 660，夜间 1290，时间轴为一天 1440 分钟。营业、灯光、语言和开门独立编辑。

## 重建与复查

完整源件目录的入口为 `Park_07/Scenes/P07_A12.blend`。在云端源包同级保留 P06 完整场景、P04 的 Site 场景和 Bilingual_01 的 Office、Props、Meeting 三份文件。Git 目录只保留脚本、分组回执、图和数据。使用 Blender 4.3.2，先在副本执行下列命令。图纸脚本使用 Pillow，复拍另需将 OIDN_BIN 指向 Intel Open Image Denoise 2.3.3 的 oidnDenoise。

```sh
python3 clock_profile.py --check
python3 routes.py
blender -b -t 4 --disable-autoexec ../Park_06/Scenes/P06_A12.blend --python-exit-code 1 -P build.py -- --final
blender -b -t 4 --disable-autoexec Scenes/P07_A12.blend --python-exit-code 1 -P finish.py -P check.py -P extract_plan.py
python3 plan.py
blender -b -t 2 --disable-autoexec Scenes/P07_A12.blend --python-exit-code 1 -P Delivery/check.py
blender -b -t 4 --disable-autoexec Scenes/P07_A12.blend --python-exit-code 1 -P render.py -- $(cat shots.txt)
```

`finish.py` 对刚建好的文件运行一次。成品复查直接从 `check.py` 开始。脚本中的地面和行程用米，Routes.json 使用厘米。测量为宽 60 厘米、地面以上 1.4 至 210 厘米的保守三角面包围盒检查。转身、道具和门扇各有自己的核查范围。角色胶囊、持物手势、接单逻辑和帧时间需在 UE 工程复核。
