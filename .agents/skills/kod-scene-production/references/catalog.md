# 链接母件与换版

在 Art 下运行 `python3 Components/Source/index.py Cup`。先读 Components/Registry.csv 的主键和版本，再查 Existing.csv 的历史源件。历史 FBX 有些只在原云端交付包内。查不到源件时记录缺口。不要把临时替代品写成已经复用。引入新件时先查功能、尺寸、轴点、材质、开合和碰撞，适合调整的先做参数变化。

下面是 Blender 脚本示例，目标文件须先另存。把 art 换成实际根目录。传入对象世界位置以米为单位。若要成组调整货架或花束，另建布局层级，交接时同时输出最终世界矩阵。

```python
import sys, bpy
from pathlib import Path
art = next(p for p in Path(bpy.data.filepath).parents if (p/'Components/Registry.csv').is_file())
sys.path.insert(0, str(art/'Components/Source'))
from placement import Catalog
assets = Catalog(art)
work = bpy.data.collections['16 05 / Edit here']
cup = assets.place(work, 'K05_test_cup', 'SM_KOD_CDL_Cup_Lite_v02',
                   (-14.7, -7.5, -5.20), version='v02')
```

这个坐标只演示调用方式，正式摆放要贴到真实台面。引用同一 ID 的第二次调用只更换实例名和变换。不复制 Mesh。近景变化优先保留结构关系。大批量中景变体优先考虑共享材质和顶点色。远景按遮挡与卸载单元压缩，不让跨店合批阻止流送。UE 使用同一 Static Mesh 与材质时才具备实例化基础。门、抽屉、可拾取件、文字、灯和测试人模分开管理。

换代时保留旧版，新增版本号。对共用母件做一次隔离替换试验，核对既有店不会随新作业被覆盖。审批后才升公共库，重新生成受影响清单、近中景和定位证据。包内 Registry.csv 只收已落到公共库的版本。
