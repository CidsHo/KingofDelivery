# 从 v03 重建 v04

使用 Blender 4.3.2。直接打开交付的 .blend 无需运行脚本。下列命令覆盖同名输出，复建请在工作副本内从 B_SH003_v04 目录运行。上一版放在同级 B_SH003_v03。保留 Materials、QA、FBX 和 Preview 目录。Layers 与 Compare 用于改图和对照，来源为 v03 的 Layers 和 Preview。

## 模型

共用的 Workshop.py 按厘米定义截面、局部网格、UV、材质和开关，写入场景时换成米。木纹已经生成。要重算木纹，使用带 NumPy、SciPy 和 Pillow 的 Python 运行 Grain.py。

~~~bash
python Source/Grain.py
blender -b ../B_SH003_v03/B_SH003_v03.blend --disable-autoexec --python-exit-code 1 -P Source/S03.py
blender -b ../B_SH003_v03/B_SH003_v03_C01.blend --disable-autoexec --python-exit-code 1 -P Source/C01.py
~~~

## 回读与清单

Export.py 导出本次 04 集合中的网格，独立导出后再逐个导入。S03 导出后运行一次 Pack.py，将电器和服务侧部件装入 Equipment 包，其余在 Modules 包中。Inventory.py 检查两个店铺的目录、FBX、实例、静态几何与交接检查，最后生成 B_SH003_v04_Assets.csv 和 QA/Comparison.csv。

~~~bash
blender -b B_SH003_v04_S03.blend --disable-autoexec --python-exit-code 1 -P Source/CheckOrders.py -- QA/Current.json QA/Routes.json
blender -b B_SH003_v04_S03.blend --disable-autoexec --python-exit-code 1 -P Source/Carry.py
blender -b B_SH003_v04_C01.blend --disable-autoexec --python-exit-code 1 -P Source/CheckC01.py
for scene in ../B_SH003_v03/B_SH003_v03.blend ../B_SH003_v03/B_SH003_v03_C01.blend B_SH003_v04_S03.blend B_SH003_v04_C01.blend
do
  blender -b "$scene" --disable-autoexec --python-exit-code 1 -P Source/Audit.py
done
for scene in B_SH003_v04_S03.blend B_SH003_v04_C01.blend
do
  blender -b "$scene" --disable-autoexec --python-exit-code 1 -P Source/Export.py
done
python Source/Pack.py
python Source/Inventory.py
~~~

## 渲染

Cycles，1600 × 900 基准，命令行前两项依次为分辨率百分比和采样数。离线降噪使用 Intel Open Image Denoise 2.3.3，Apache 2.0，要求 PATH 中有 oidnDenoise。Inspect.py 仅在本次进程中把一个完整边柜复制为正面和背面，不写回店铺。

~~~bash
blender -b B_SH003_v04_S03.blend --disable-autoexec --python-exit-code 1 -P Source/Render.py -- 90 9 S03_Pickup037 S03_Entry S03_Work
blender -b B_SH003_v04_S03.blend --disable-autoexec --python-exit-code 1 -P Source/Render.py -- 68 5 S03_BackDoor S03_Shelf S03_Pickup036 S03_Blank037 S03_Blank036
blender -b B_SH003_v04_C01.blend --disable-autoexec --python-exit-code 1 -P Source/Render.py -- 90 9 C01_Study C01_Inside C01_Bay C01_Ceramics
blender -b B_SH003_v04_C01.blend --disable-autoexec --python-exit-code 1 -P Source/Render.py -- 62 5 C01_Open C01_Closed
blender -b B_SH003_v04_C01.blend --disable-autoexec --python-exit-code 1 -P Source/Inspect.py -P Source/Render.py -- 72 6 C01_Reverse
~~~

预览使用低采样与离线降噪。玻璃边缘、细字和木纹在降噪后有轻微软化，检查刻度与近距离材质可提高采样数重渲。

全部预览和对比图放齐后，可运行 `python Source/Standalone.py`，在上级目录生成 B_SH003_v04_Review.html。单文件版嵌入 15 张渲染、3 张对照与可下载的清单和回执。仓库中直接使用 Review.html 及旁边的图片目录即可。

## P16 接口复查

在完整仓库内运行以下命令。输入采用 abdeeb8 版本 Art/Components/FBX/Bay120_v01.fbx、B v02 旧架 FBX、v03 源场景与库存以及本目录 v04。QA 下的 P16_Registry、P16_Usage、P16_Existing 分别摘录 Art/Components/Registry.csv、Art/Park_16/Checks/Usage.csv、Art/Components/Existing.csv 涉及本次接口的原行。脚本只在 QA 写出 P16_Bays、P16_Fit、P16_Inventory 三张表，不保存加载过的场景。

~~~bash
blender -b --factory-startup --python-exit-code 1 -P Source/P16Fit.py -- ../../../Components/FBX/Bay120_v01.fbx
~~~
