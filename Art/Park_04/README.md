# P04　A 座立面和 B 方案多租户试拼

[南门街景](Site/Street.jpg) · [片区鸟瞰](Site/Concept.jpg) · [比例总图](Site/Plan.png) · [同尺度立面](Site/Elevation.png) · [12F 平面](Floor/FloorB.png) · [分工](../AI_Tasks/README.md) · [进度](../Progress.md)

**A 座外观方向已确认。** 以下近景是 A 座的主参考。保留通透的首层街铺、薄雨棚、圆角直立塔楼和细竖框。商业层与办公层沿同一道幕墙向上延伸。楼层高度和开间按下方控制尺寸复核。

**昼夜变化**　图中的暖光、投影和亮窗只代表一个时刻。沿用同一套建筑与室内资产，分别控制室外日照、店面、公共区与各租户灯光。首轮用南门和 1206 东窗对照白天、黄昏与夜间。现有模型尚未接入游戏时间。

![A 座外观基准](Site/Close.jpg)

## 从街上看 A 座

继承 [P03 街区](../Park_03/README.md) 的 34 处建筑轮廓，保留 S03 所在的短段旧街、两边的商业街、西北侧住宅院落和东侧办公街坊。A 座撤去连续退台。首层玻璃店面和南门雨棚提供近人尺度，二层起以细竖框连贯收顶。后排 B、C 两栋保留横向窗带，便于玩家在街口认楼。

近景、南门和鸟瞰均为写实概念，楼层数及首层出挑以 [Blender 体量](Site/Shaft.jpg)、[街区模型](Site/P04_District.blend) 和 [分层边界](Site/Envelope.csv) 为准。[全区模型图](Site/District.jpg) · [地块表](Site/Lots.csv)

|楼层|矩形外包|标高|当期范围|
|---|---|---|---|
|1F|48 × 50 m|0–6 m|保留四铺、内街和 16 × 8 m 前厅的接入位置。南面比塔楼向外多 10 m，北面多 4 m，东西各多 6 m|
|2–5F|36 × 36 m|6–25.2 m|每层高 4.8 m，只做外壳|
|6–18F|36 × 36 m|25.2–72 m|每层高 3.6 m。12F 标高 46.8 m，先试东廊|

五层商业外包合计为 48 × 50 + 4 × 36 × 36 = 7,584 m²。上版为 10,528 m²，减少 2,944 m²，约 28%。以上未扣圆角、交通核、后勤和公共面积，不能直接用于推算可出租面积。首层屋面落在沿街铺面上，结构、雨水和后勤另核。

## 12F 怎么分租

![12F B 方案](Floor/FloorB.png)

固定双梯、候梯区、支廊和门心。1206 维持 4 × 6 m 四人工位，改靠东面外窗。1208–1210 是三间进深 6 m 的试装租区，门牌和位置不随家具改变。内装以三个 Blender 集合实例组合，另换地材、门侧色板和玻璃遮挡。房号从数据独立生成。再次进入同一地址时保留选定组合。

|试装房号|开间|[默认组合](Floor/Modules_default.csv)|[换装组合](Floor/Modules_swap.csv)|
|---|---|---|---|
|1208|3.60 m|[四人工位](Floor/WorkInside.jpg)|[材料展示](Floor/ShowInside.jpg)|
|1209|3.60 m|[六人洽谈](Floor/MeetInside.jpg)|四人工位|
|1210|3.70 m|材料展示|六人洽谈|

[从门外看办公](Floor/Office.jpg) · [同机位换展示](Floor/Display.jpg) · [分租数据](Floor/Tenants.json) · [五个机位](Floor/Cameras.csv)

三间为模块试装，玻璃门暂时关闭。室内机位单独置入，只检查布局。1205、1207 仅标门位，西侧与北侧房间、卫生间、双楼梯及设备间属于平面预留，未核消防。当前只开放 12F 试验，尚未制作运行时换层逻辑。后续复用时，控制每层开放门和家具组合，复查椅后净距、走廊重复感、遮挡以及门牌可读性。

## 订单 036

[第一处左转](Floor/East.jpg) → [东端 1206 门口](Floor/Door.jpg) → [进入东窗工作室](Floor/Inside.jpg)

园区厘米坐标，北向为 +Y。出梯点 (−1200,−2100) 朝南，走 8 m 到 (−1200,−2900)，左转向东走 17.06 m 到 (506,−2900)，再左转向北走 1 m 到 (506,−2800)。门心距出梯点沿路 26.06 m。去 1207 在首处分叉直走。036、037 的绑定保持不变，新增房号仅作测试。

[默认检查](Floor/A12_Kit_Check.csv) · [换装检查](Floor/A12_Swap_Check.csv) · [B01 工作室检查](Floor/A12_Fit_Check.csv)

三版在门扇固定打开 90° 时，以 60 cm 宽、距地 1.4–210 cm 的通道扫查已求值的可见几何三角形包围盒，检查延伸至门内 40 cm。四段均未见遮挡。尚未测试动态开门、携物、寻路或 UE 角色碰撞。[P02 首层样段](../Park_02/README.md)保留原档，需把新楼层接回整条路线再测。

## 本地复核

- [街区体量](Site/P04_District.blend)与 [12F 轻量版](Floor/A12_Kit.blend)、[换装版](Floor/A12_Swap.blend) 可独立打开。两份轻量文件的 1206 只含开门和房间外壳。云端源包另含带原工作室的 `Floor/A12_Fit.blend` 及 `Bilingual_01/Scenes/Studio.blend`。源包中的概念图、模型渲染图和图纸均保存为 PNG。
- 从 P04 目录执行 `python3 verify.py` 检查轮廓、标高、门心、两组摆放表和三组检查记录。在 Blender 4.3.2 中切到帧 1、31、61、91、121 依次查看东廊、1206 门口、1208 门面、候梯区和工作室内。
- 下面命令在 Floor 目录的工作副本运行。重建会写入同名文件。第三条需解压云端源包。渲染脚本需另装 Open Image Denoise 2.3.3 并设置环境变量 `OIDN_BIN` 指向 `oidnDenoise`。

```sh
blender -b -t 2 --python-exit-code 1 -P build.py -P check.py
blender -b -t 2 --python-exit-code 1 -P build.py -P check.py -- --swap
blender -b -t 2 ../../Bilingual_01/Scenes/Studio.blend --python-exit-code 1 -P build.py -P check.py
blender -b -t 2 A12_Kit.blend --python-exit-code 1 -P tenant_views.py -P render.py -- 61,78,7,WorkInside 91,78,7,MeetInside
blender -b -t 2 A12_Swap.blend --python-exit-code 1 -P tenant_views.py -P render.py -- 61,78,7,ShowInside
```
