---
name: admin-page
description: 后台管理列表的布局、交互和样式。编写或修改管理页、主数据、配置、业务台账的列表内容区（标题区、控制卡、内容卡、筛选、分页、冻结表）时，读取 references 中的对应约定。
paths: <frontend>/src/views/**/*.tsx
---

# 管理型页面

编写管理列表时先读布局，再按本次改动补读交互或样式。三篇一起构成同一套约定，同一件事只在一篇里写完整。

- 布局：[references/layout.md](references/layout.md)
- 交互：[references/interaction.md](references/interaction.md)
- 样式：[references/style.md](references/style.md)

对照样例：[examples/admin.html](examples/admin.html)。用它核对位置和样式，不把其中的物料字段当成业务要求。用到哪一项就实现哪一项，不生成没有对应功能的占位。
