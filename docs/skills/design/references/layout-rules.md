# Layout Rules

间距类名按 UnoCSS 默认步长 `0.25rem` 换算。根字号基准为 16px（`rem.js` 的 `rootFontSize`）。根字号会随视口变化，下列 px 是基准值。

## 1. Page Container

- 页面内容区域宽度：主区域宽度的 100%。主区域为视口减去侧栏，没有单独的 `max-width`
- 页面左右边距：`mx-6`，基准 24px。导航、页签与页面内容使用同一左右边距
- 页面顶部间距：内容组件上外边距为 0（`m-0`）。固定顶栏时，内容区 `padding-top` 为顶栏加页签：有页签时 `calc(var(--tef-navbar-height) + var(--tef-tabs-height) + var(--tef-tabs-margin-bottom))`，无页签时为 `var(--tef-navbar-height)`
- 页面底部间距：`mb-6`，基准 24px
- 页面背景：主区域 `--el-bg-color-page`。内容卡片 `--el-bg-color`
- 顶栏高度：`--tef-navbar-height` 为 68px
- 页签高度：`--tef-tabs-height` 为 46px，下边距 `--tef-tabs-margin-bottom` 为 10px
- 内容间隔：`--tef-content-gap` 纵向为 0，横向与混合为 12px

侧栏占位：

| 布局 | 侧栏宽度 | 主区域 |
|---|---|---|
| `vertical`、`mix` 展开 | `16.5rem`（基准 264px） | `margin-left: 16.5rem`，顶栏宽度 `calc(100% - 16.5rem)` |
| 折叠 | `80px` | `margin-left: 80px`，顶栏宽度 `calc(100% - 80px)` |
| `horizontal` | `0` | 宽度 100% |
| 全屏 `main-hidden` | 不占位 | `margin-left: 0`，紧随顶栏的内容 `padding-top: 37px` |
| 窄屏侧栏收起 | 不占位 | 主区域 `margin-left: 0`。`isMobile` 为宽度小于 `sm`（856px） |

横向顶栏内边距 `0 24px`。左侧区域 `min-width: 200px`，右侧区域 `min-width: 340px`，中间菜单 `flex: 1`。

## 2. Grid System

筛选区使用 Element Plus 24 列栅格：`el-row` 的 `gutter` 为 `24`，列用 `el-col` 的 `span`。

- 栅格列数：24
- 列宽：`span / 24`。没有单独的固定列宽 px
- Gutter：24
- 左右边距：栅格本身无额外左右边距。页面左右边距见第 1 节
- 适用页面宽度：随主区域 100%，无单独适用宽度

`DiFilter` 的 `span` 取值为 `auto`、`default`、4、6、8、12、24。默认 `auto`。

`span="auto"` 使用下列断点，不另加断点：

| 条件 | 断点 | span | 占比 |
|---|---|---|---|
| `smaller('xs')` | xs = 575 | 24 | 24/24 |
| `between('xs', 'sm')` | sm = 856 | 12 | 12/24 |
| `between('sm', 'lg')` | lg = 1261 | 8 | 8/24 |
| `between('lg', 'xl')` | xl = 1600 | 6 | 6/24 |
| 其余 | ≥ xl | 4 | 4/24 |

`md = 991` 只用于区分 pad / desktop（`between('sm','md')`、`greater('md')`），不改变筛选列跨度。

### 栅格组合规则

| 列跨度 | 页面占比 | 常见布局 |
|---|---|---|
| 24 | 24/24 | 一行一列 |
| 12 | 12/24 | 一行两列 |
| 8 | 8/24 | 一行三列 |
| 6 | 6/24 | 一行四列 |
| 4 | 4/24 | 一行六列；`default` 模式下的操作列 |
| 5 | 5/24 | 仅 `span="default"` 的筛选项 |

`span="default"` 一行五格：前四格 span 5，第 5、10、15…格 span 4（`index % 5 === 4`），5+5+5+5+4 = 24。操作列 span 4。

折叠前展示数量：

| span | 超过该数量则折叠 | 折叠后展示 |
|---|---|---|
| `default` | 4 | 5 |
| 4 | 5 | 5 |
| 6 | 3 | 3 |
| 8 | 2 | 2 |
| 12、24 | 1 | 1 |

操作列用 `push` 推到当前行末尾。当前行已满时，操作列单独占下一行并靠右。

## 3. Spacing Rules

- 页面标题与内容区间距：标题在 `DiContent` 头部，`min-height` 32px，`line-height` 32px，字号 `--el-font-size-extra-large`（20px），字重 700，下内边距 `pb-3`（基准 12px），底边 `1px`。筛选相对标题为 `mt-5`（基准 20px）
- 模块之间间距：首页图标与标题 `mt-6`（基准 24px），标题与说明 `mt-2`（基准 8px）。列表里表格与筛选的统一间距待确认：角色页表格为 `mt-5`，字典页表格未写该间距
- 卡片内部 Padding：`DiContent` 左右 `px-5`（基准 20px），上 `pt-3`（基准 12px），下 `pb-5`（基准 20px）。圆角 `--el-border-radius-base`（4px）
- 表单项之间间距：筛选列 `mb-5`（基准 20px），表单项自身 `margin-bottom` 为 0，标签在上。对话框表单项 `margin-bottom` 20px；仅表单时最后一项为 0
- 表格与筛选区间距：待确认
- 筛选行 Gutter：24
- 页脚：下内边距 `pb-2`（基准 8px），水平内边距 0

## 4. Layout Patterns

- 单栏布局：业务页放在主区域内的一张 `DiContent` 中，结构为标题、筛选、表格。首页为单栏垂直居中，上下内边距 `py-20`（基准 80px）
- 左右分栏：壳层分栏，不是页面内再分栏。左为侧栏，右为主区域。纵向、混合布局使用该分栏；横向布局侧栏宽度为 0，菜单在顶栏
- 多栏卡片布局：页面内的多栏只用于筛选栅格，按第 2 节的 span。没有单独的多栏卡片页面宽度
- Flex / Grid 使用规则：壳层与标题行用 flex。筛选用 24 列 `el-row` / `el-col`。标题行两端对齐（`flex-between`）：标题在左，主按钮在右。筛选操作列右对齐

窄屏且纵向布局、侧栏打开时，主区域上盖一层遮罩：`bg-black`、`opacity-30`，点击关闭侧栏。除此之外不增加新的响应式布局。

## 5. Layout Constraints

生成页面时遵守：

- 页面放在现有壳层里，左右使用 `mx-6`，下边使用 `mb-6`，不另设页面最大宽度
- 业务内容放进 `DiContent`，沿用其内边距、标题行和底边，不新做页面容器
- 筛选使用 24 列栅格，`gutter` 为 24。列跨度只用 4、5、6、8、12、24，以及 `auto`、`default` 两种已有模式
- 不新增断点。`auto` 只按 xs 575、sm 856、lg 1261、xl 1600 切换 span
- 纵向与混合布局保留侧栏 `16.5rem` / 折叠 `80px`。横向布局不预留左侧占位
- 顶栏 68px、页签 46px 及其 10px 下边距计入内容区上内边距，不把内容画进顶栏
- 列表顺序为标题、筛选、表格、分页。分页沿用 `DiTable`：默认每页 10 条，可选 10、20、50、100，右对齐
- 页面内容超出容器时：固定顶栏的内容区为 `el-scrollbar`，`overflow-x: hidden`。更细的滚动规则待确认
- 模块宽度不足时：筛选项按 span 换行，操作列靠行尾。没有更细的压缩规则
- 不同屏幕宽度下的布局变化：只使用本节已写的侧栏收起和筛选 `auto` span。不推断其他响应式规则
