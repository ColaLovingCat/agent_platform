# COS 布局与断点

## 结构

```text
body::before                    5px 品牌色带
header                          72px 全局品牌栏
main
  nav#menu                      全局导航或工作区导航，二者互斥
  article
    section#crumb               祖先路径，首页和搜索为空
    h1#titleText                当前页面标题
    div#grid[.single]           模块网格或单列
      aside[.work]              目录卡或工作卡
```

原生 HTML 保留上述语义结构。组件工程可用等价节点，确保外层布局、继承关系和可见效果一致。顶栏跨满视口；侧栏从顶栏下方开始。标题在卡片外，不把整页包成一张带工具栏的大卡片。

## 后台管理页布局

标题区、控制卡和内容卡见 [管理页布局](admin-layout.md)。按钮、分段、筛选等控件按页面需求出现，出现时的位置和样式也见该文。外壳断点仍按本节其余规则。

## 桌面基准

- `body` 外边距为 0。顶部色带是正常文档流中的块。`header` 高 `72px`，内边距 `14px 3%`，底边 `1px`，水平间距 `12px`。色带和顶栏随页面滚动。
- `main` 为 Grid，`grid-template-columns:246px 1fr`，`min-height:calc(100vh - 77px)`。`main > *` 和 `article` 设置 `min-width:0`。
- `nav` 内边距 `25px 13px`，`position:sticky; top:0; height:calc(100vh - 77px); overflow:auto`。长导航在自身内部滚动，切换任务时保留滚动位置并让当前子项可见。
- `article` 内边距 `30px 3.6%`。面包屑允许换行，间距 `12px`，下外边距 `20px`。`h1` 外边距 `0 0 23px`，每页一个。
- `#grid` 为 `repeat(3,minmax(0,1fr))`，间距 `18px`。首页按目录顺序从左到右排列，最后一行保留原列宽。
- `#grid.single` 始终为 `minmax(0,1fr)` 单列，沿内容区左侧排列。目录、搜索结果和导航预览的普通卡片 `max-width:820px`；`aside.work` 为 `max-width:none`，占满可用宽度。
- 普通 `aside` 内边距 `6px 16px 13px`，`aside.work` 为 `12px 24px 24px`。工作卡内 `section` 两端对齐、允许换行、外边距 `10px 0`。

## 响应式级联

按以下顺序叠加。单列与工作卡规则优先于首页列数规则。宽度为 CSS 视口宽度。

| 视口 | 主区域 | 首页 | 导航 |
| --- | --- | --- | --- |
| `>1150px` | `246px 1fr` | 3 列 | 吸顶、独立滚动 |
| `801–1150px` | `220px 1fr` | `repeat(2,1fr)` | 吸顶、独立滚动 |
| `601–800px` | `display:block` | 2 列 | 内容上方折叠 |
| `≤600px` | `display:block` | `1fr` | 内容上方折叠 |

宽度 `≤800px` 时：

1. 顶栏间距 `7px`；隐藏品牌全称和头像。保留品牌图标、缩写、搜索、语言按钮。搜索 `width:45vw; flex:1; min-width:0`。
2. 导航最终为 `display:block; position:static; height:auto; max-height:42vh; overflow:auto; padding:7px`。收起时只显示 `#toggle`；展开 `.show` 时按钮通栏，隐藏分隔线和尾部 `em`，分组标题外边距 `10px`，导航 `summary` 内边距 `6px 10px`。切换目标后重新收起。`≥801px` 隐藏 `#toggle`。
3. `article` 内边距 `20px 4%`，工作卡内边距 `10px`，局部页签间距 `4px`。标题、工具行和底部说明允许自然换行。

## 溢出与长内容

正文随文档纵向滚动。宽表放入 `.scroll`，局部页签放入 `.tabs`，两者 `overflow:auto`。保持列顺序及表格不换行，横向滚动只发生在局部。长任务名允许换行，图标保持原尺寸，尾箭头靠右。检查长英文、中文、空数据和超宽表格；禁止用全页 `overflow:hidden` 掩盖布局溢出。
