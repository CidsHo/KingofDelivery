# 店铺公共组件库

[库文件](ShopKit.blend)　[母件登记](Registry.csv)　[已有 FBX 查找表](Existing.csv)　[两店摆放表](../Park_16/Data/Instances.csv)　[源件和展开计数](../Park_16/Checks/Usage.csv)

## 使用方法

先用名称查找库存，再按 `id + version` 选母件。可以直接把 ShopKit.blend 作为本地资产库的一部分，使用 Blender 的 Link，或用 [placement.py](Source/placement.py) 按项目根目录、对象名、ID 和世界坐标放置。摆放点通常位于底部。墙板与搁板以构件中心为基准，书以书尾中心为基准，书脊朝局部 −Y。查看具体网格原点后再对位。库场景里对象为方便挑选分行摆开，库场景的位置不参与店内装配。

```bash
cd Art
python3 Components/Source/index.py Carafe
python3 Components/Source/index.py Book
```

- Registry 是可直接链接的 60 个模型。Existing 是对 341 个既有 FBX 源文件的检索快照，按相对路径与校验值登记。含云端历次白盒、办公室、房间、园区与 GitHub 分包文件，历史记录不代表已升级或随每个小包分发。完整环境重扫可执行 `python3 Components/Source/index.py --scan 另一个Art目录`。
- 两店共同引用的是 Mesh 数据。一个服务台、一本书、一只桶、一束同批切枝是独立资产，不把一朵花的每片叶子变成独立场景对象。花桶、包装和切枝可以单独调换。门框、母线和施工收边按铺位做局部构造。店名保留在独立文字系统。Fit 为测量件，不进游戏。
- 母件文件中包含材质和打包纹理。组件中贴图的标尺使用米制平面投射，花材采用顶点色、透光和局部法线变化。还未统一制作 UV2、碰撞体和所有组件的 LOD。保留近景源件。书册中景重建见 [books_mid.py](../Park_16/books_mid.py)。
- 共享主件不直接覆盖。新分包按任务号另建库和补充表，模型不改变时只交布局、参数与实例变换。原版仍可复建。引擎组可按网格、材质和分区筛选 ISM，动态物件、可交互物件和文字单独处理。
- B 组 C01 的 RibbedCarafe、AmberPair、SeaBowl 保留源 FBX 的三角面与材质槽。C 组 Bag_Lite、Cup_Lite 从 v02 导入。导入时把原点对齐底面中心，保留公制尺寸。源路径和版本见登记表，未改原分包文件。
- 表面资料来自 Poly Haven 的 [White Oak Veneer](https://polyhaven.com/a/white_oak_veneer) 与 [White Plaster 02](https://polyhaven.com/a/white_plaster_02)，遵循 [CC0](https://polyhaven.com/license)。复用项目已有贴图，衍生为 1024 像素的底色、粗糙度与 OpenGL 法线。其余由本项目程序建模及分包提供。Blender 内植物用双面透光，转换后另行检查。

## 目录约定

源文件在 Source。按 [复建步骤](../Park_16/Build.md) 操作。交换文件仅作派生结果。表中 XYZ 是局部网格大小，三角面按面三角化计。单位与文件名分别记录，不能将 1,823 本书的摆放成本写成 16 本的渲染成本。

### FBX 交换

每个母件一份 [FBX](FBX)，[回读](FBX_Check.csv)逐件登记几何与属性数量。[材质槽表](Slots.csv)保留材质语义。运输件使用 −Y 向前、Z 向上与单位缩放。花材中的 Pigment 使用线性顶点色。UE 导入时应保留顶点颜色并检查双面和透光。FBX 并不完整保存 Cycles 节点，带程序纹理的材质应以库内源节点与贴图为准。单件导入后先确认书架宽度为 120 cm、提袋高度约 38.97 cm。测试人模前缀 Fit_ 只作标尺。
