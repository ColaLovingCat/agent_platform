# Cursor 客户端配置手册

这份手册说明本目录里每个文件放在哪里、为什么放在这里、使用时做什么。Cursor 不读取 `Readme.md`。

新增或修改这些文件时的分发和写法在同目录 `AGENTS.md`。Agent 处理 `.cursor/` 时会读那一份。

只在自己所有项目里生效的配置，放到用户目录 `~/.cursor/`，路径与本目录对应（例如 `~/.cursor/skills/<name>/SKILL.md`）。用户级偏好（语气、回复习惯）不落文件，写在客户端 **Customize → Rules**。

提交本目录后，打开这个仓库的人都会用到这些配置。密钥、令牌、个人绝对路径不要写进这里。

## 文件

| 文件 | 为什么在这里 | 使用时做什么 |
| --- | --- | --- |
| `Readme.md` | 给人看本目录，不参与对话 | 说明每个文件的位置、原因和作用 |
| `AGENTS.md` | 更新本目录配置时，Agent 需要分发和写法；普通业务对话不该带上它 | 处理 `.cursor/` 及其子路径时读入 |
| `rules/<topic>.mdc` | 一条写代码时就要遵守的短约束。必须是 `.mdc`，纯 `.md` 在 Agents 窗口会被忽略 | 按触发进入对话：每次都带入、打开匹配文件时带入、话题相关时由 Agent 拉取，或只有 `@` 才用 |
| `skills/<name>/SKILL.md` | 一套要按步骤做完的做法，可以带模板或脚本 | 描述匹配时 Agent 自动读取，或在聊天里输入 `/name` |
| `commands/<name>.md` | 几段话就能说完，而且每次都要你手动发起 | 输入 `/name` 才执行。文件名就是命令名 |
| `agents/<name>.md` | 任务要单独占一轮上下文，例如长搜索、并行检查、只读复核 | Agent 委派，或输入 `/name`。单步流程仍走技能 |
| `hooks.json` 与 `hooks/` | 格式化、拦截命令、审计发生在固定事件上，不是某一条对话约束 | 编辑、执行命令等生命周期事件触发。保存清单后客户端重新加载，是否挂上看 **Hooks** 输出 |
| `mcp.json` | 本仓库要接的外部系统，例如 Issue、浏览器、数据库 | Agent 按需调用该服务的工具。在 **Customize** 里开关。日志在 **MCP Logs** |
| 仓库根或子目录的 `AGENTS.md` | 一整块目录的说明，不需要 frontmatter | 处理该目录及子路径时叠加上去，更近的优先 |
| 仓库根 `.cursorignore` | 有些路径不该被 Agent 读到 | Agent 不能读列出的路径 |
| `~/.cursor/` 下的同名路径 | 所有项目都要，且只属于你本人 | 本机所有仓库都生效 |

多条规则同时适用时，优先级是：团队规则（Dashboard）→ 本仓库项目规则 → 用户规则。同名子代理以本仓库 `.cursor/agents/` 为准。

规则正文里的 `@path/to/file` 只是指向仓库里的模板或示例。Agent 需要时自己去读，文件内容不会自动塞进提示词。

```text
.cursor/
├── Readme.md                 # 本手册。Cursor 不读取
├── AGENTS.md                 # 处理本目录时读取。分发和更新规则
├── rules/
│   └── <topic>.mdc           # 短约束
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md          # 入口。Agent 先读这一篇
│       ├── references/       # 判断依据。实现或验收时按入口打开
│       ├── templates/        # 待填充的骨架。复制后替换占位
│       ├── examples/         # 已填好的对照。用来核对位置和效果
│       ├── assets/           # 交付时仍要带上的图标、图片
│       └── scripts/          # 按入口里的命令运行
├── commands/
│   └── <name>.md             # 手动斜杠命令
├── agents/
│   └── <name>.md             # 自定义子代理
├── hooks.json                # 钩子清单
├── hooks/
│   └── <event>.sh            # 钩子脚本
└── mcp.json                  # 本仓库的 MCP 服务
```

`rules/` 可以再分子目录，例如 `rules/frontend/components.mdc`。`skills/` 也可以按类别分子目录。一个技能的身份来自直接包含 `SKILL.md` 的那一层文件夹，不来自外面的分类文件夹。几段话能说清的技能，目录里只有 `SKILL.md`。

现成例子是 `.cursor/skills/admin-page/`：入口在 `SKILL.md`，`references/` 分布局、交互、样式。样例按呈现方式命名：`records_table.html`、`records_card.html`、`records_split.html`。

技能可以在聊天里输入 `/` 搜索。当前加载了哪些，看 **Customize → Skills**。每个项目都要的 MCP 服务写在 `~/.cursor/mcp.json`，密钥从环境变量读。

处理 `services/api/` 这类目录时，会同时带上仓库根的 `AGENTS.md` 和该目录自己的 `AGENTS.md`，更近的说明优先。本目录这份 `AGENTS.md` 只负责更新 `.cursor/` 里的配置。
