# P13 · S03 柜台双订单

[安装](orders.py) · [订单](Orders.json) · [取餐位](Pickup.json) · [接触测量](Handoff.csv) · [部件关系](Internal.csv) · [出店走带](Walk.csv) · [控制回读](Controls.csv) · [图层回读](Images.csv)

在 S03 的工作副本完成装配后调用一次 `apply()`。它用父级及世界位置识别原纸袋、杯托、两杯、小票和收银机，复用原模型与杯距，包装移到同一取餐位。场景仍由既有时钟控制，脚本不保存、不设置帧或相机。

|CTRL Orders 的 Order 值|屏幕号码|交付对象|凭证|
|---|---|---|---|
|36，默认|036|1206 设计工作室|小票保留在原纸袋上，随袋携带|
|37|037|1207 会议室|双杯托，取餐小票放在柜台金属票座上，取走时留在店内|

```python
import bpy
from pathlib import Path
p = Path('/workspace/KingofDelivery/Park_13/Orders/orders.py')
scope = {'__name__':'Orders', '__file__':str(p)}
exec(compile(p.read_text(), str(p), 'exec'), scope)
ctrl = scope['apply']()
ctrl['Order'] = 37
ctrl.update_tag()
bpy.context.view_layer.update()
```

## 取货与朝向

单位米。两份商品分别挂在 `P13 Pickup 036` 和 `P13 Pickup 037`，底面中心位于 **(−20.365, −83.840, 0.980)**，本地 −Y 指向世界 +Y，票面朝客。玩家在 (−20.38, −83.30) 面向世界 −Y，眼高 1.53 米，水平伸手距离 54.02 厘米。取货后向北退 33 厘米接回 [P08 原出店路线](../../Park_08/Routes.json)。纸袋比原位向客侧移动 20 厘米。杯托从原位向东 28.5 厘米、向北 16 厘米，两种姿态互斥。对接 [P07](../../Park_07/Delivery/README.md) 时，纸袋用模式 36，双杯托用模式 137。

## 字段与复验

- 订单号与房间关系读取 [B01 数据](../../Bilingual/Data.json)。票面继承双语模板。037 仅从 Meeting.blend 追加票底图标、文字和数据三张贴图。屏幕沿用原图层，切换色值和透明通道后再经过原 `Data`、`Text` 与 `PickupScreen`。订正字词请更新 B01 源和对应的打包场景。新增的 037 屏号由 [layers.py](layers.py) 以原 036 SVG 为模板生成，单独保留 [SVG](Orders_037_Data.svg) 和 [透明 PNG](Orders_037_Data.png)。
- 单独使用 [B03 v02](../../AI_Tasks/B_SH003/B_SH003_v02/B_SH003_v02.blend) 的工作副本验证，移除 P02 和 GUIDES 临时分组。保存并重开后，纸袋 152 个触底点、杯托 167 个触底点均命中台面，离柜沿最小余量分别为 5.927 和 8 厘米。票座四角及票底 13 个点均有支撑。初次测试发现票面实体厚度造成微小穿插。已按评估网格将票抬高 0.035431 毫米，座顶余量约 0.00145 毫米。复测部件间及包装对周边固定件均无三角面相交。
- 两种状态从取餐位出门的四段 60 厘米走带均通过，检测高度 1.4 至 210 厘米。眼位到收银屏及凭证中心无遮挡，图层检查覆盖 8 种控件组合。未渲染或验证远距辨字、人物抓取、UE 碰撞与整区导航。

在本目录运行第二行可独立验证。若需更新屏号层，先安装 Inkscape 并执行首行。完整合层不执行 QA.py，检查仅用于未绑定全区灯光时钟的单店。

```sh
python3 layers.py
blender -b -t 1 --disable-autoexec ../../Park_08/Source/B_SH003_v02.blend --python-exit-code 1 -P QA.py
```
