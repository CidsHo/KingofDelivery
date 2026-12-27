---
name: kod-scene-production
description: Build or revise realistic, modular KingofDelivery environments in Blender for UE 5.9. Use for room, storefront, street, floor, service-space or prop-library assignments, with human scale, reusable linked assets, multilingual signage and evidence-based handoff.
---

# KingofDelivery 场景制作

按任务提供的场地和工种交付真正的 3D 资源。这里的尺寸与质量检查用作项目试验基准。正式角色、项目技术参数或发包边界另有约定时，以实际接口为准。

## 开始制作

1. 在仓库定位 Art，或定位包含 Park_16、Components 的解压根目录。读生产规范、当前任务卡、对应旧件和最近回执。核对坐标、可替换边界、营业状态、时间轴、交付路径及相邻作业。保留旧版。若现场只有本技能，先取得任务卡和基准库，缺资料时标记假设，禁止凭空报告已接入。
2. 按 [空间与实物检查表](references/review.md) 制作比例草图。在实际世界位置放置人形、携物和必要的家具占用体。先走正门、背街、补货、候梯、侧门或楼梯等相关路径，再摆货。核对目标空间的同类实景和尺寸依据，交接点使用当地坐标及世界坐标双记。
3. 先按 [公共库使用方法](references/catalog.md) 检索并验证旧件。资产用持久 ID、版本、源库和原点识别。链接已有 Mesh 或 Collection，实例只存变换与可变参数。跨店通用的新增件交给整合组审入公共库。临时同名副本、改个色再另存整套家具、整铺合成一个网格都会破坏复用。合批或 HLOD 只能作为可重建的派生输出。
4. 近景按真实装配拆件，处理厚度、倒角、接缝、支撑、背板、紧固、导线与材料方向。先做轮廓和结构，再做粗糙度、法线和使用痕迹。高低层次、材质变化和密度由功能决定。使用有种子的陈列规则和少量手工强调，保持重力、朝向和支点可解释。
5. 保留中英字表、空白底板及可切换文字，不用真实品牌或随机可读文本。公共灯、店内灯、招牌和自然光按项目时钟检查。不得把某一时段的照明烘进底色。
6. 进行原机位与近景复拍，重开场景后检查外链、材质、实例共享和尺寸。逐条列出碰撞、支撑、转弯和遮挡结果。报告母件数、实例数、单件/展开三角面、材质槽和纹理。不得把 Blender 共享网格折算成 UE 绘制次数。对照规范交回模型、摆放和真实证据。
7. 复制 [回执模板](assets/RETURN.md)，按 [交付约定](references/delivery.md) 保存清单。执行 `python3 <本技能目录>/scripts/verify.py <版本目录> --root <Art目录>`，逐条修复或注明失败。脚本只验文件及引用关系。要求实机结论时必须提供对应环境的实测。

## 换场景

新建工单时填写 [场地模板](assets/BRIEF.md)。复用本技能时只替换工单、交付 ID 和检查项，切勿照搬上一间店的尺寸、陈设或最低通行值。
