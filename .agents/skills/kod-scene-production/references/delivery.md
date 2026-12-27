# 回传格式

在版本目录保存 RETURN.md、delivery.json、实例表、实测记录、编辑场景及实景图。可用 `assets/delivery.json` 起步。清单中路径均从 Art 根目录出发，场景文件保留 Blender 相对外链。共享资产在根目录下的 Components。新增资产可登记在版本目录自己的补充表中，待合并后由整合组统一入库。

- registries 是一个或多个 CSV，每项至少有 id、version、library、mesh。相同 id 与 version 只允许一个来源，library 指向实际的文件，mesh 是库内可寻址的名称。
- instances 指向 CSV，至少有 instance、id、version、x、y、z。位置为世界米制。旋转、比例、父级或世界矩阵一并提供以便还原。ID 不包含临时 Blender 后缀。
- measurements 指向 CSV，至少有 test、result、evidence。result 为 pass、fail、pending 或 partial。evidence 是实际证据文件路径。检查必须有针对人物、实体空间、材质与依赖的具体记录，不能用待测或空白图代替。
- scene 指向编辑源件，views 列出实际图片。附带外链与引用，确保复建后仍能找到。若使用其他软件，按任务要求另附可打开的交换件。
- verify.py 会拒绝缺失或越界的文件、无效数字、未注册引用、重复 ID、空表与无证据的通过项。检测到 fail 时返回非零。不能据此推断角色通行、画面质量或 UE 性能通过。
