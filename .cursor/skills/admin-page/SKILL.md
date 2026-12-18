---
name: admin-page
description: 后台管理列表的布局、交互和样式。编写或修改管理页、主数据、配置、业务台账的列表内容区（标题区、控制卡、内容卡、筛选、分页、冻结表、空数据、加载中、窄屏自适应）时，读取 references 中的对应约定。
paths: apps/web/src/views/**/*.tsx
---

# 管理型页面

编写管理列表时先读布局，再按本次改动补读交互。需要外观时再读样式。同一件事只在一篇里写完整。

- 布局：[references/layout.md](references/layout.md)
- 交互：[references/interaction.md](references/interaction.md)
- 样式：[references/style.md](references/style.md)

布局和交互按上面两篇执行。外观按 [ui-design](../ui-design/SKILL.md)。样式里的色值、阴影、圆角作参考，贴合项目已有页面；项目还没有自己的视觉时，按该技能先实现，数值可参考样式这篇里的样例。区域、间距和控件结构仍按样式这篇。

对照样例按呈现方式分文件，前缀用 `records`。样例里的按钮名、字段名、筛选项是填好的例子。表格页要有的能力见 Table Rules，名称不必照抄样例。

维护的属性较少，或记录数量不多时，建议用分栏。例如数据库连接、角色列表。列多，或需要分页、冻结、列显隐时，用表格。同一批记录要按卡片扫过时，用卡片。

- 表格：[examples/records_table.html](examples/records_table.html)
- 卡片：[examples/records_card.html](examples/records_card.html)
- 分栏：[examples/records_split.html](examples/records_split.html)

## Table Rules

表格页必须支持这些能力。名称用这次给出的名字。做法仍以布局、交互、样式为准，这里不另写一遍。卡片和分栏不因此加分页或列显隐。

- total items：条数。见交互的「条数与分页」
- pagination：分页。见布局的「控制卡」、交互的「条数与分页」
- search form：文本筛选。见布局的「控制卡」、交互的「筛选」
- filter columns：列显隐。见交互的「排序、列与分段」
- add/edit：新建、编辑。新建是标题区主操作，编辑打开对话框。见交互的「对话框」
- create/edit form：新建和编辑共用同一个独立表单组件。见交互的「对话框」
- delete：删除。确认浮层锚在触发按钮上，确认后才删除。见交互的「删除」
- empty：空态。见交互的「空数据与加载」、样式的「空态」
- loading：加载。见交互的「空数据与加载」、样式的「加载」
- responsive：窄屏。见布局的「窄屏」、样式的「自适应」

控件按区域和类别写。类别决定它的布局、交互和样式。名称用这次给出的名字。表格页按上面的清单补齐能力。其余没有给出的类别不要补，也不要为了凑齐样例再加一个控件。

列表还要覆盖这三种状态。时机写在交互里，外观和断点写在样式里，区域是否留在原位写在布局里。

- 没数据：交互的「空数据与加载」，样式的「空态」
- 加载中：交互的「空数据与加载」，样式的「加载」
- 不同分辨率：布局的「窄屏」，样式的「自适应」
