# Cursor 客户端配置手册

这个目录存放 **当前仓库** 的 Cursor 配置。Agent 聊天会按下面的固定路径读取规则、技能、子代理、钩子和 MCP。`Readme.md` 只给人看，不会进入对话上下文。

只在自己所有项目里生效的配置，放到用户目录 `~/.cursor/`，路径与本目录对应（例如 `~/.cursor/skills/<name>/SKILL.md`）。用户级偏好（语气、回复习惯）不落文件，写在客户端 **Customize → Rules**。

提交本目录后，打开这个仓库的人都会用到这些配置。密钥、令牌、个人绝对路径不要写进这里。

## 先选类型

| 你要的效果 | 放哪里 | 怎么生效 |
| --- | --- | --- |
| 每次对话都要遵守的短约束 | `rules/*.mdc`，`alwaysApply: true` | 自动带入 |
| 打开某类文件时才遵守 | `rules/*.mdc`，写 `globs` | 上下文里有匹配文件时自动带入 |
| 话题相关时由 Agent 自己决定读 | `rules/*.mdc`，只写 `description` | Agent 根据描述拉取 |
| 只有你点名才用 | `rules/*.mdc`，`alwaysApply: false` 且不写 description / globs | 聊天里 `@` 该规则 |
| 一套可重复的多步做法 | `skills/<name>/SKILL.md` | Agent 判断相关，或输入 `/name` |
| 只有你输入 `/name` 才执行，且有步骤、模板或脚本 | 同上，加 `disable-model-invocation: true` | 仅手动 |
| 只有你输入 `/name` 才执行的短提示词 | `commands/<name>.md` | 输入 `/name` |
| 长调研、并行检查、独立上下文 | `agents/<name>.md` | Agent 委派，或输入 `/name` |
| 编辑后格式化、拦截命令、审计 | `hooks.json` + `hooks/` | 对应生命周期事件触发 |
| 连接外部系统（Issue、浏览器、数据库） | `mcp.json` | Agent 按需调用该服务的工具 |

规则保持短。一步能说清的约束用规则；要按步骤做完一件事用技能；要单独开一轮上下文去查或验，用子代理。

冲突时的优先级：团队规则（Dashboard）→ 本仓库项目规则 → 用户规则。同名子代理以本仓库 `.cursor/agents/` 为准。

## 目录

新增文件时按这个树放，不要在 `.cursor/` 根下散落说明文档。Cursor 只认下列固定名字。

```text
.cursor/
├── Readme.md                 # 本手册。Cursor 不读取
├── rules/
│   └── <topic>.mdc           # 短约束。必须是 .mdc，纯 .md 在 Agents 窗口会被忽略
├── skills/
│   └── <skill-name>/         # 目录名 = frontmatter 的 name。子目录见下文「技能目录」
│       ├── SKILL.md          # 必需。入口：何时用、读哪一篇
│       ├── references/       # 判断依据
│       ├── templates/        # 待填充的骨架
│       ├── examples/         # 已填好的对照样例
│       ├── assets/           # 产物要引用的静态文件
│       └── scripts/          # 可执行脚本
├── commands/
│   └── <name>.md             # 手动斜杠命令。文件名即 /name
├── agents/
│   └── <name>.md             # 自定义子代理
├── hooks.json                # 钩子清单
├── hooks/
│   └── <event>.sh            # 钩子脚本，相对仓库根路径写进 hooks.json
└── mcp.json                  # 本仓库的 MCP 服务
```

相关、但不在本目录里的文件：

| 路径 | 作用 |
| --- | --- |
| 仓库根或子目录的 `AGENTS.md` | 纯 Markdown 说明。子目录文件在处理该目录及子路径时叠加上去，更近的优先 |
| 仓库根 `.cursorignore` | Agent 不能读的路径 |
| `~/.cursor/` 下的同名目录 | 本机所有项目 |

`rules/` 可以再分子目录，例如 `rules/frontend/components.mdc`。`skills/` 也可以按类别分子目录，身份来自 **直接包含 `SKILL.md` 的那一层文件夹**，不来自外面的分类文件夹。

## 规则 `rules/*.mdc`

一份文件只写一件事。常驻规则尽量控制在几十行，单文件不超过 500 行。正文写可执行的做法，并给一个具体例子。文件名用小写加连字符。

四种触发由 frontmatter 三个字段决定：

| `alwaysApply` | `description` | `globs` | 行为 |
| --- | --- | --- | --- |
| `true` | 可省略 | 忽略 | 每次对话都带入 |
| `false` | 可省略 | 有 | 上下文里出现匹配文件时带入 |
| `false` | 有 | 省略 | Agent 读描述后，觉得相关再带入 |
| `false` | 省略 | 省略 | 只在聊天里 `@` 该文件时带入 |

`globs` 用逗号分隔多个模式。`*` 匹配单层文件名，`**` 匹配任意层目录。例如 `apps/web/**/*.tsx, apps/web/**/*.ts`。

`alwaysApply: true` 时不要依赖 `globs`，它不会缩小范围。

### 每次都生效

```markdown
---
description: 本仓库回答与改动的基本约定
alwaysApply: true
---

# 基本约定

- 先读相关源码再改，改动范围限在当前任务
- 不新增用户没要求的文档
```

### 按文件类型生效

```markdown
---
description: React 页面写法
globs: apps/web/**/*.tsx
alwaysApply: false
---

# React

- 使用函数组件和具名导出
- 样式与组件放在同一目录
```

### 由 Agent 判断是否相关

`description` 要同时写清做什么、在什么话题下使用，用第三人称。

```markdown
---
description: 编写或修改数据库迁移时的步骤与约束。用户提到 migration、Alembic、改表时使用。
alwaysApply: false
---

# 迁移

- 每个迁移同时提供升级和回滚
- 改列类型时新建列、回填，再在后续迁移删除旧列
```

### 仅手动引用

```markdown
---
alwaysApply: false
---

# 发布检查

聊天里 @ 本规则后再做发布检查。
```

规则正文里用 `@path/to/file` 指向仓库里的模板或示例。Agent 需要时自己去读，文件内容不会自动塞进提示词。必须每次都在上下文里的句子，直接写在规则正文。

在聊天输入 `/create-rule` 可由内置技能按上述格式生成文件。

## 技能 `skills/<name>/SKILL.md`

技能是一套做法：步骤、检查清单、脚本和模板。`name` 只能用小写字母、数字、连字符，最多 64 个字符，并且必须和所在文件夹同名。`description` 必填，最多 1024 字符，用第三人称写清能力和触发词。

默认情况下，Agent 会在描述匹配时自动读取技能。只想当成斜杠命令时，加上 `disable-model-invocation: true`。

```markdown
---
name: commit-message
description: 根据 git diff 起草提交说明。用户要求写 commit message、提交说明，或审查暂存改动时使用。
disable-model-invocation: true
---

# 提交说明

1. 查看 `git status`、`git diff`、近期 `git log` 的写法
2. 用一两句说明为什么改，而不是罗列改了哪些文件
3. 通过 HEREDOC 交给 `git commit -m`，不要改 git config

## 示例

输入：为登录接口补上超时

输出：

    fix(api): 为登录请求设置超时，避免挂起占用连接
```

### 技能目录

几段话能说清时，只建 `SKILL.md`。出现需要单独维护的文件时再加目录，不建空目录。

```text
<skill-name>/
├── SKILL.md                  # 必需。何时使用、先读哪一篇、完成标准
├── references/               # 判断依据。布局、交互、样式、字段口径
│   └── layout.md
├── templates/                # 套用。留有占位、复制后填充的骨架
│   └── page.tsx
├── examples/                 # 对照。已经填好的样例，用来核对位置和效果
│   └── admin.html
├── assets/                   # 引用。图标、图片等交付时仍要带上的静态文件
│   └── logo.svg
└── scripts/                  # 执行。校验或转换脚本
    └── validate.py
```

| 目录 | 放什么 | 怎么用 |
| --- | --- | --- |
| `SKILL.md` | 入口 | Agent 先读这一篇。写明命中哪类任务时打开哪一个文件。同一件事只在一处写完整 |
| `references/` | 规则 | 实现或验收时按入口链接阅读。不把业务样例数据写进这里 |
| `templates/` | 骨架 | 复制后替换占位。入口列出可替换字段 |
| `examples/` | 填好的样例 | 核对布局、交互和样式。不把样例里的业务字段当成需求 |
| `assets/` | 静态文件 | 被模板或页面引用的图标、图片。路径相对技能目录 |
| `scripts/` | 脚本 | 入口写明运行命令、参数和成功时的输出，例如 `python scripts/validate.py` |

链接从 `SKILL.md` 所在目录出发，只用相对路径，只链一层。`references/` 里的文件要指向 `examples/` 时，写成 `../examples/admin.html`。

```markdown
## 先读

- 布局见 [references/layout.md](references/layout.md)
- 对照样例见 [examples/admin.html](examples/admin.html)
```

现成例子是 `.cursor/skills/admin-page/`：`SKILL.md` 是入口，`references/` 分布局、交互、样式，`examples/admin.html` 是填好的管理列表。

用 `paths` 把技能限制在某类文件上（旧字段 `globs` 仍可用，新技能写 `paths`）：

```markdown
---
name: react-page
description: 本仓库 React 页面的搭建步骤。编辑 tsx 页面时使用。
paths:
  - "apps/web/**/*.tsx"
---
```

`paths` 也可以写成一行：`paths: "apps/web/**/*.tsx, apps/web/**/*.ts"`。

聊天里输入 `/commit-message` 手动执行。输入 `/` 可搜索已发现的技能。在 **Customize → Skills** 能看到当前加载了哪些。输入 `/create-skill` 可按此结构生成。

`SKILL.md` 保持在 500 行以内。Agent 已经知道的通用知识不必复述。

## 命令 `commands/<name>.md`

适合每次由你输入 `/name` 才执行、几段话就能说完的提示词。一旦有步骤、模板或脚本，改放技能，并加上 `disable-model-invocation: true`。文件名就是命令名。

```markdown
---
name: check-page
description: 按页面清单检查当前前端改动
---

# 检查页面

对照当前改动列出：路由、空状态、错误状态是否覆盖。
```

聊天里输入 `/check-page` 执行。

## 子代理 `agents/<name>.md`

子代理单独占一轮上下文，适合长搜索、并行检查、只读复核。单步流程用技能。

```markdown
---
name: verifier
description: 改动完成后的只读复核。实现声称完成后主动使用，核对行为、测试和未完成项。
model: inherit
readonly: true
---

收到任务后：

1. 对照要求列出已完成和未完成项
2. 运行与改动对应的测试或检查
3. 按严重程度报告问题，并给出复现方式
```

| 字段 | 必需 | 默认 | 含义 |
| --- | --- | --- | --- |
| `name` | 否 | 取文件名 | 小写加连字符。聊天里用 `/name` 点名 |
| `description` | 否 | 空 | Agent 据此决定是否委派。希望主动使用时，写上「主动使用」 |
| `model` | 否 | `inherit` | `inherit` 跟随父代理，或写具体模型 ID |
| `readonly` | 否 | `false` | `true` 时不能改文件，也不能跑有副作用的命令 |
| `is_background` | 否 | `false` | `true` 时后台运行，不堵住父代理 |

## 钩子 `hooks.json` 与 `hooks/`

钩子在 Agent 生命周期的固定事件上跑脚本或一段提示词。项目钩子的工作目录是仓库根，`command` 写成 `.cursor/hooks/...`。

```json
{
  "version": 1,
  "hooks": {
    "afterFileEdit": [
      { "command": ".cursor/hooks/format.sh" }
    ],
    "beforeShellExecution": [
      {
        "command": ".cursor/hooks/approve-network.sh",
        "matcher": "curl|wget|nc ",
        "failClosed": true
      }
    ]
  }
}
```

| 字段 | 含义 |
| --- | --- |
| `command` | 脚本或命令。`type` 省略时就是 command |
| `type` | `command`（默认）或 `prompt` |
| `timeout` | 超时秒数 |
| `matcher` | JavaScript 正则，用来缩小触发范围 |
| `failClosed` | 脚本崩溃、超时或输出不是合法 JSON 时，拦截本次动作 |
| `loop_limit` | 主要用于 `stop`、`subagentStop` 的后续循环 |

常用事件：`sessionStart`、`beforeSubmitPrompt`、`beforeShellExecution`、`afterShellExecution`、`preToolUse`、`postToolUse`、`afterFileEdit`、`beforeReadFile`、`beforeMCPExecution`、`subagentStart`、`subagentStop`、`stop`。

命令钩子从 stdin 读 JSON，向 stdout 写 JSON。退出码 `0` 表示成功，`2` 表示拒绝，其他非 0 默认放行，除非 `failClosed: true`。

```bash
#!/bin/bash
input=$(cat)
command=$(echo "$input" | jq -r '.command // empty')

if [[ "$command" =~ curl|wget|nc ]]; then
  echo '{
    "permission": "ask",
    "user_message": "这条命令会访问网络，请先确认。",
    "agent_message": "Hook flagged a possible network call."
  }'
  exit 0
fi

echo '{ "permission": "allow" }'
exit 0
```

脚本需要可执行权限。保存 `hooks.json` 后客户端会重新加载；没出现在 **Hooks** 输出里时，先去掉 `matcher` 确认脚本本身能跑。输入 `/create-hook` 可生成。

`beforeShellExecution` 的返回字段是 `permission`（`allow` / `deny` / `ask`）、`user_message`、`agent_message`。`postToolUse` 用 `additional_context`。`preToolUse` 还可以返回 `updated_input`。

## MCP `mcp.json`

本仓库要接的外部工具写在这里。全局、每个项目都要的服务写在 `~/.cursor/mcp.json`。密钥用环境变量，不写死在文件里。

本地进程：

```json
{
  "mcpServers": {
    "server-name": {
      "command": "npx",
      "args": ["-y", "mcp-server"],
      "env": {
        "API_KEY": "${env:API_KEY}"
      }
    }
  }
}
```

远程 HTTP：

```json
{
  "mcpServers": {
    "server-name": {
      "url": "https://example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:MY_SERVICE_TOKEN}"
      }
    }
  }
}
```

可用插值：`${env:NAME}`、`${userHome}`、`${workspaceFolder}`、`${workspaceFolderBasename}`。stdio 还可以用 `envFile` 指向环境文件。在 **Customize** 里开关某个服务。日志在输出面板的 **MCP Logs**。

## 仓库说明 `AGENTS.md`

适合一整块目录都适用、又不需要 frontmatter 的说明。放在仓库根或子目录，纯 Markdown，没有 `alwaysApply` 或 `globs`。

```markdown
# 本目录

- 新接口放在 `routes/`，业务放在 `services/`
- 模块之间只通过公开入口调用
```

处理 `services/api/` 下的文件时，会同时带上根上的 `AGENTS.md` 和 `services/api/AGENTS.md`，更近的说明优先。

## 新增一条时

1. 用上面的表决定是规则、技能、命令、子代理、钩子还是 MCP。
2. 按对应示例建文件，文件名用小写加连字符。
3. 规则补齐三个 frontmatter 字段里真正需要的那些；技能保证 `name` 与目录名一致，`description` 含触发词。
4. 在客户端 **Customize** 里确认它出现在 Rules 或 Skills 中。规则可 `@` 文件名试一次；技能输入 `/name` 试一次。
5. 确认文件里没有密钥和个人机器路径，再提交。
