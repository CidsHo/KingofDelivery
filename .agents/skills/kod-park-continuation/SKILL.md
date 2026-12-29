---
name: kod-park-continuation
description: Continue KingofDelivery 云庭园 district art from the latest verified Blender master in CidsHo/KingofDelivery. Use when a window takes over the park, street shops, canopy and window libraries, operating hours, player-view comparisons, route checks, or publication of the next art revision.
---

# KingofDelivery · 云庭园场景接续

这份技能用于换窗口接手实际场景。用户的最新要求决定制作内容。先找当前成果，接着改动、验证和交付。用中文沟通，交付能复查的模型、渲染和记录。

## 1　定位可用版本

- 仓库为 `CidsHo/KingofDelivery`，美术根目录为 `Art/`。已有工作区先看 `git status --short --branch`、当前提交和远端 main。检查本地未提交工作与其他分包的更新。用已有授权访问私有仓库，缺权限时明确说明需要仓库读取权限或完整资源包。不要要求用户粘贴令牌。
- 无检出目录时，可在空位置通过已认证的 Git 执行 `git clone --depth 1 https://github.com/CidsHo/KingofDelivery.git`。仓库较大时先稀疏检出 `Art/Progress.md`、最新版本和 `.agents/skills`，再按最新版的 Checks/Links.json 补齐所有依赖。云端完整包解压后也可直接使用。轻量组件包不含总装。
- 若有脚本，在仓库根目录执行 `python3 .agents/skills/kod-park-continuation/scripts/inspect.py --root .`。技能单独下载时改用解压后的脚本路径。能访问的目录也可能名为 KingofDelivery，其下直接包含 Progress.md 和各 Park 目录。
- 无脚本时手动读 `Art/Progress.md` 的最新条目、`Art/ProductionStandards.md`、`Art/District/Work.md` 和当前版本的 README.md、Build.md、Kit.md。看实际渲染和未完成项。核实 Scenes/Park.blend 与其全部相对外链都存在。不要按仓库首页旧图、文件夹编号或版本较老的独立分块推断现状。
- 制作本技能时的基线是 `Art/Park_24/Scenes/Park.blend`。后续优先使用进度中已合入、能重开的新版本。新分包和未验收波次不自动覆盖总装。若只收到这一份 SKILL.md，按本页路径也可以接手。

## 2　保持已确认的方向

- 面向 UE 5.9 的写实都市外送游戏。当前交付形态是 Blender 4.3.2 米制源场景。检查仓库有无可运行的 UE 工程。分清 Blender 验证、引擎实现和实际游戏测试。
- 园区由紧凑商业裙房、现代办公塔楼、住宅、商街与少量旧街构成。塔楼竖向连续，转角克制，避免层层退台。办公入口和商场入口独立管理。办公大堂挑空通透，电梯在内廊两侧。标准层保留多租户骨架，开放工区、会议室和茶水间各有差异。
- 路线考虑四向穿行、后街收货和地下到达。保留街边取餐、地铁站台经 B1 到 A 座 1206 的连接，检查停车、楼梯、阳台、楼顶、二层挑空和商场店面受影响的边界。不要把街面 27 店的营业配置直接套到室内商业或地铁。
- 先找可复用母件。P24 读 Parts/Index.csv，P23 读 Parts/Index.csv 和 Shelf.html，兼查 Art/Components。按实际装配、厚度、磨损、补货缺口和使用顺序制作。按根部、铰链或安装面设轴心，避免一店一份重复网格。中文和英文独立校验，价签、站表、门牌等平面信息放在可替换图层，避免把字塑成几何。

## 3　接着做

1. 从本轮需求选一组相关机位，在总装记录场景、时刻、目标点、焦距和玩家眼高。优先解决用户指明的问题。若只要求继续，先读未完成项，优先处理可验证的实际问题。基线候选记录在 [接手说明](references/resume.md)。
2. 在下一空闲版本或用户指定分支工作。保留既有验收版与并行修改。先检查目标块、共享库和控制器依赖，再生成新的可编辑装配。可以从原图层补丁或共享源脚本派生。检查脚本输入路径，避免拿 P23 的旧底稿直接重建掉 P24 的修改。
3. 场景只引用分块的指定根集合。店铺物件要挂在 Belt 的 P22 Neighbourhood 或 Old、Row、Street 的 KOD 同名根集合内。移动总装时重算所有相对外链，只给已改分块换路径。材质和动作按店铺隔离。用来源库与对象名联合查找同名道具。
4. 帧号为当天分钟。修改营业时间以 Data/Trading.csv 为入口，重建门牌、营业信号与关键帧。店铺工作灯、招牌灯、公共灯、卷帘、外摆及其附属物分别检查。晨间、营业、打烊过程、闭店后和午夜各验一次。保留可进入空间的真实几何，非进入高层窗景使用独立 Rooms UV。树冠复用近中距配对。
5. 用真人比例校验通道，眼高 1.53 米，静态扫掠半径 0.35 米。新门牌、餐车、花架、台阶或收摊物件使原路受阻时，优先修设施位置。保留原路线测试和最窄点数据。以同机位同时间对比前后，并从真实总装渲染日夜效果，明确是否是引擎实测。

## 4　验收与交接

- 在 P24 目录下 `bash Source/build.sh check` 可复核组件、营业状态、相机和静态路线。它会更新派生检查记录。仅查看交接状态先运行本技能的只读脚本。新版本验证脚本要与实际场景名、路径和版本一致。各阶段命令读当前 Build.md，重建前备份手动改动。
- 重新打开总装核对相对依赖、打包贴图、门高、工作灯、门牌、外摆、植被支撑、路口和性能预算。检查桌面与手机的离线预览。结果来自实际模型和日志。遇到设备或引擎限制时说明具体缺口。
- 同步 Progress.md、ProductionStandards.md、District/Work.md，并保留本轮变更、来源、检查结果和下一步。只有用户已授权时才推送。逐路径暂存，排除缓存和备份，检查 diff，验证远端提交与本地一致。回复给出玩家对照、可编辑项目、已核实的提交链接和剩余风险。
