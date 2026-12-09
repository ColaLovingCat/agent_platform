# Components

## 组件使用原则

基础控件使用 Element Plus，按原组件名调用，不另做一套同名组件。

| 场景 | 调用 |
|---|---|
| 按钮 | `el-button` |
| 输入 | `el-input`、`el-input-number` |
| 选择 | `el-select`、`el-option` |
| 勾选 | `el-checkbox` |
| 单选 | `el-radio-group`、`el-radio-button` |
| 内容页签 | `el-tabs`、`el-tab-pane` |
| 页面页签 | 布局页签，高度 `--tef-tabs-height` |
| 弹窗 | `DiDialog`（内部为 `el-dialog.tef-dialog`） |
| 列表 | `DiFilter` + `DiTable`（内部为 `el-table`） |
| 权限页树表 | 页面内直接使用 `el-table` |

筛选、表格、弹窗优先用 `DiFilter`、`DiTable`、`DiDialog`。不修改组件库的尺寸档和状态色。

## Button

- 组件：`el-button`
- 类型：`type` 为 `primary`、`success`、`warning`、`danger`、`info`。不传 `type` 为默认按钮。变体属性：`plain`、`text`、`bg`、`link`、`round`、`circle`
- 尺寸：`size` 为 `large`、`default`、`small`
- 高度：`large` 40px（`--el-component-size-large`），`default` 32px（`--el-component-size`），`small` 24px（`--el-component-size-small`）。筛选折叠入口高度 32px
- 内边距：待确认
- 圆角：默认 `--el-border-radius-base`（4px）。`round` 为 `--el-border-radius-round`（20px）。`circle` 为 100%
- 状态：Default、Hover、Active、Disabled、Loading。`disabled`、`loading` 为组件属性。Hover、Active 的色值待确认
- 使用规则：
  - 主操作使用 `type="primary"`：新增、搜索、登录、保存、确定
  - 清空使用 `type="default"` 并带关闭图标。重置可不传 `type`
  - 弹窗取消为 `text` + `bg`。弹窗确定为 `type="primary"` + `bg`。确定可开 `sureBtnLoading`
  - 登录表单 `size="large"`。登录按钮 `size="large"`、`class="w-full"`，提交时 `loading`
  - 次要入口可使用 `plain`，如 SSO
  - 新增按钮使用 Plus 图标。搜索按钮使用 Search 图标，清空按钮使用 Close 图标
  - 列表里的编辑、删除用主色图标加 `el-tooltip`。删除再套 `el-popconfirm`，不使用 `type="danger"` 按钮

## Input

- 组件：`el-input`。数字用 `el-input-number`
- 类型：单行输入、`type="textarea"`、`show-password` 密码框。筛选里的输入即搜索条件，没有单独的搜索输入组件
- 高度：随所在 `el-form` 的 `size`。登录表单为 `large`（40px）。其余表单高度待确认
- 宽度：筛选控件 `w-full`。权限排序 `el-input-number` 为 `width: 100%`。登录输入随表单撑满
- 状态：Default、Disabled、可清空（`clearable`）。Focus、Error 的视觉待确认。校验走 `el-form` 的 `rules`
- 占位提示：`global.pleaseInput`。筛选按字段生成 “请输入 {字段}”。登录为账号、密码文案
- 使用规则：
  - 可清空的输入加 `clearable`。密码加 `show-password`
  - 编辑态不可改的字段设 `disabled`，如用户 NT 账号
  - 字数：角色名 `maxlength` 32；角色描述 `maxlength` 50 且 `type="textarea"`；权限名 `maxlength` 100 且 `show-word-limit`
  - 筛选标签在上方：`el-form` `label-position="top"`，表单项 `margin-bottom` 为 0
  - 标签字号 `--el-font-size-base`，字重 500，颜色 `--el-text-color-secondary`

## Select

- 组件：`el-select`、`el-option`。筛选类型名 `FilterType.Select`（`'select'`）
- 高度：待确认。筛选与输入同一行，折叠入口为 32px
- 宽度：筛选和设置项为 `w-full`
- 下拉样式：待确认
- 状态：Default。Focus、Disabled 的视觉待确认。筛选项 `clearable` 由字段的 `attr` 传入
- 使用规则：
  - 占位为 `global.pleaseSelect`，或按字段生成 “请选择 {字段}”
  - 多选使用 `multiple`。筛选多选 `maxCollapseTags` 为 1
  - 选项字段名用 `fieldNames.label`、`fieldNames.value` 映射
  - 与输入、日期、级联、树选择同属 `DiFilter`，栅格 `span` 为 `auto`、`default`、4、6、8、12、24

## Checkbox / Radio

- 组件：`el-checkbox`。单选为 `el-radio-group` + `el-radio-button`
- 尺寸：待确认
- 选中状态：待确认
- 禁用状态：`el-radio-group` 在编辑权限时 `:disabled="isEdit"`。禁用色待确认
- 使用规则：
  - 记住登录状态使用 `el-checkbox`，文案为 `global.rememberMe`
  - 权限类型用按钮式单选，选项来自 `PermissionType`，编辑时整组禁用
  - 不另建勾选或单选组件

## Tabs

- 类型：内容页签 `el-tabs` / `el-tab-pane`。页面页签为布局页签
- 高度：页面页签 `--tef-tabs-height` 为 46px，下边距 `--tef-tabs-margin-bottom` 为 10px。`el-tabs` 高度待确认
- 激活样式：
  - `el-tabs` 激活项字重 700
  - 页面页签字号 16px，行高 46px。激活标题字重 700、颜色 `--el-color-primary`
  - 灵动模式底部指示条高 2px，颜色 `--el-color-primary`
  - 关闭图标 18px，圆角 4px。悬停文字 `--el-text-color-primary`，背景 `--el-fill-color-light`
- 使用规则：
  - 业务内容分区用 `el-tabs`，`v-model` 对应当前 `el-tab-pane` 的 `name`
  - 已打开页面用布局页签，不改用 `el-tabs` 重做
  - 页签左右切换按钮 40px × 34px

## Dialog

- 组件：`DiDialog`，类名 `tef-dialog`
- 尺寸：`width` 默认 `50%`。`top` 默认 `15vh`。全屏由 `fullscreen` 或 `fullscreenIcon` 控制，两者同时存在时只生效 `fullscreen`
- 标题区：内边距 `12px 20px`。标题字重 700，颜色 `--el-color-primary`。底边 `0 -1px 0 0 var(--el-border-color) inset`。关闭按钮 24px × 24px，位置上 14px、右 12px，圆角 4px
- 内容区：内边距 `20px`。表单项间距 `20px`。仅有表单时，最后一项 `margin-bottom` 为 0（类名 `onlyForm`）
- 操作区：内边距 `20px 0`，左右外边距 `20px`，顶部分割线 `1px solid var(--el-border-color)`。默认按钮为取消、确定。`hideFooter` 可隐藏。`footerButtons` 或 `footerRenderer` 可替换默认按钮
- 使用规则：
  - 业务弹窗走 `DiDialog`，不直接铺新的对话框样式
  - 关闭结果：`cancel` 取消，`sure` 确定，`close` 右上角、遮罩或 Esc
  - 遮罩默认开启。点击遮罩关闭、Esc 关闭的默认值均为开启
  - 嵌套弹窗设置 `appendToBody`
  - 确定前校验放在 `beforeSure`，取消前处理放在 `beforeCancel`
  - 组件库对话框内边距变量 `padding-primary` 为 0，间距以 `tef-dialog` 为准
  - Hover、Active 状态待确认

## Table

- 组件：列表用 `DiTable`。权限树表直接用 `el-table`
- 表头高度：48px
- 表头背景：`--table-header-bg-color`（主色 6% 混入 `#f8f9fa`）
- 表头文字：`var(--el-color-text-primary)`。该变量名未出现在颜色 Token 中，待确认
- 行高：48px。长文本列按最多 2 行
- 单元格间距：待确认
- 边框样式：`DiTable` 固定 `border`、`show-header`、`fit`。边框色 `--el-border-color`。正文色变量写为 `var(--el-color-text-primary)`，待确认
- 操作列规则：
  - 操作为主色图标，放在 `el-space` 中，外包 `el-tooltip`（`effect="dark"`，`placement="top"`）
  - 角色页图标 `size` 16
  - 删除使用 `el-popconfirm`，宽度 250，确定文案 `global.confirm`，取消文案 `global.cancel`
  - 权限页操作列 `fixed="right"`，`width` 150
- 空状态：文案「暂无数据」
- 使用规则：
  - 列表页结构为页头操作、`DiFilter`、`DiTable`
  - 默认最大高度 `calc(100vh - 20.625rem)`。字典、角色页使用 `calc(100vh - 18.875rem)`
  - 分页默认开启。`pageSize` 10，可选 10、20、50、100。布局 `total, sizes, prev, pager, next, jumper`，`mt-6` 且右对齐
  - 列用 `columns` 的 `label`、`prop`。自定义单元格用同名插槽。长文本可用 `el-text` `line-clamp` 2
  - 请求参数为 `current`、`size` 加筛选表单。返回使用 `total`、`rows`
