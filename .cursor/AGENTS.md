# .cursor

在本目录新增或修改 Cursor 配置时，按下面的分发和更新规则写入。每个文件使用时放在哪、为什么、做什么，见 [Readme.md](Readme.md)，不在这里重复。

## 分发

一条需求只放一个地方。约束和步骤写在一起时拆开：短约束进规则，按步骤做完的做法进技能，并说明为什么拆开。

还没指定类型和路径时，先用下表选定，在回复里写出类型、路径和理由，再创建或修改文件。已经指定时按指定的写。只有明显放错才改放，并说明原因。

| 你要的效果 | 放哪里 | 怎么生效 |
| --- | --- | --- |
| 写代码时就要遵守的短约束 | `rules/<topic>.mdc` | 见下方「四种触发」 |
| 每次对话都要遵守 | 同上，`alwaysApply: true` | 自动带入 |
| 打开某类文件时才遵守 | 同上，`globs` + `alwaysApply: false` | 上下文里有匹配文件时带入 |
| 话题相关时由 Agent 自己决定读 | 同上，只写 `description` | Agent 根据描述拉取 |
| 只有你点名才用 | 同上，`alwaysApply: false`，不写 description 和 globs | 聊天里 `@` 该规则 |
| 一套可重复的多步做法、模板或脚本 | `skills/<name>/SKILL.md` | Agent 判断相关，或输入 `/name` |
| 只有你输入 `/name` 才执行，且内容较长 | 同上，加 `disable-model-invocation: true` | 仅手动 |
| 只有你输入 `/name` 才执行的短提示词 | `commands/<name>.md` | 输入 `/name` |
| 独立上下文、并行检查或只读复核 | `agents/<name>.md` | Agent 委派，或输入 `/name` |
| 在编辑、命令等事件上跑脚本 | `hooks.json` 与 `hooks/` | 对应生命周期事件触发 |
| 连接外部系统 | `mcp.json` | Agent 按需调用该服务的工具 |
| 某个目录的说明，不需要 frontmatter | 该目录的 `AGENTS.md` | 处理该目录及子路径时叠加上去，更近的优先 |
| 所有项目都要，且只属于用户本人 | `~/.cursor/` 下的同名路径 | 本机所有仓库 |

一步能说清的约束用规则。要按步骤做完一件事用技能。要单独开一轮上下文去查或验，用子代理。

### 四种触发

规则文件是 `rules/<topic>.mdc`。四种触发由 frontmatter 三个字段决定：

| `alwaysApply` | `description` | `globs` | 行为 |
| --- | --- | --- | --- |
| `true` | 可省略 | 忽略 | 每次对话都带入 |
| `false` | 可省略 | 有 | 上下文里出现匹配文件时带入 |
| `false` | 有 | 省略 | Agent 读描述后，觉得相关再带入 |
| `false` | 省略 | 省略 | 只在聊天里 `@` 该文件时带入 |

`globs` 用逗号分隔多个模式。`*` 匹配单层文件名，`**` 匹配任意层目录。例如 `apps/web/**/*.tsx, apps/web/**/*.ts`。

`alwaysApply: true` 时不要依赖 `globs`，它不会缩小范围。

每次都生效：

```markdown
---
description: 本仓库回答与改动的基本约定
alwaysApply: true
---

# 基本约定

- 先读相关源码再改，改动范围限在当前任务
- 不新增用户没要求的文档
```

按文件类型生效：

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

由 Agent 判断是否相关。`description` 要同时写清做什么、在什么话题下使用，用第三人称：

```markdown
---
description: 编写或修改数据库迁移时的步骤与约束。用户提到 migration、Alembic、改表时使用。
alwaysApply: false
---

# 迁移

- 每个迁移同时提供升级和回滚
- 改列类型时新建列、回填，再在后续迁移删除旧列
```

仅手动引用：

```markdown
---
alwaysApply: false
---

# 发布检查

聊天里 @ 本规则后再做发布检查。
```

## 更新

文件名用小写加连字符。不在 `.cursor/` 根下新建 Cursor 不读取的说明文档。文件里不写密钥、令牌和个人绝对路径。

`rules/` 可以再分子目录，例如 `rules/frontend/components.mdc`。`skills/` 按类别分子目录时，技能身份来自直接包含 `SKILL.md` 的那一层文件夹。

### 规则

一份文件只写一件事。常驻规则尽量控制在几十行，单文件不超过 500 行。正文写可执行的做法，并给一个具体例子。

必须每次都在上下文里的句子，直接写在规则正文。用 `@path/to/file` 指向仓库里的模板或示例，Agent 需要时自己去读。

在聊天输入 `/create-rule` 可按「四种触发」生成文件。

### 技能

`name` 只能用小写字母、数字、连字符，最多 64 个字符，并且必须和所在文件夹同名。`description` 必填，最多 1024 字符，用第三人称写清能力和触发词。

默认会在描述匹配时自动读取。只想当成斜杠命令时，加上 `disable-model-invocation: true`。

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
```

几段话能说清时，只建 `SKILL.md`。出现需要单独维护的文件时再加目录，不建空目录。同一件事只在一处写完整。

| 目录 | 更新时怎么写 |
| --- | --- |
| `SKILL.md` | 入口。写明命中哪类任务时打开哪一个文件 |
| `references/` | 判断依据。不把业务样例数据写进这里 |
| `templates/` | 留有占位的骨架。入口列出可替换字段 |
| `examples/` | 已经填好的对照。不把样例里的业务字段当成需求 |
| `assets/` | 被模板或页面引用的图标、图片。路径相对技能目录 |
| `scripts/` | 入口写明运行命令、参数和成功时的输出，例如 `python scripts/validate.py` |

链接从 `SKILL.md` 所在目录出发，只用相对路径，只链一层。`references/` 指向 `examples/` 时写成 `../examples/records_table.html`。

```markdown
## 先读

- 布局见 [references/layout.md](references/layout.md)
- 对照样例见 [examples/records_table.html](examples/records_table.html)
```

用 `paths` 把技能限制在某类文件上。旧字段 `globs` 仍可用，新技能写 `paths`：

```markdown
---
name: react-page
description: 本仓库 React 页面的搭建步骤。编辑 tsx 页面时使用。
paths:
  - "apps/web/**/*.tsx"
---
```

`paths` 也可以写成一行：`paths: "apps/web/**/*.tsx, apps/web/**/*.ts"`。

`SKILL.md` 保持在 500 行以内。Agent 已经知道的通用知识不必复述。目录分法沿用 `.cursor/skills/admin-page/`。输入 `/create-skill` 可按此结构生成。

### 命令

适合每次手动输入 `/name`、几段话就能说完的提示词。一旦有步骤、模板或脚本，改放技能，并加上 `disable-model-invocation: true`。

```markdown
---
name: check-page
description: 按页面清单检查当前前端改动
---

# 检查页面

对照当前改动列出：路由、空状态、错误状态是否覆盖。
```

### 子代理

单步流程用技能。子代理单独占一轮上下文。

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

| 字段 | 必需 | 默认 | 写法 |
| --- | --- | --- | --- |
| `name` | 否 | 取文件名 | 小写加连字符 |
| `description` | 否 | 空 | 希望主动使用时，写上「主动使用」 |
| `model` | 否 | `inherit` | `inherit` 跟随父代理，或写具体模型 ID |
| `readonly` | 否 | `false` | `true` 时不能改文件，也不能跑有副作用的命令 |
| `is_background` | 否 | `false` | `true` 时后台运行，不堵住父代理 |

### 钩子

项目钩子的工作目录是仓库根，`command` 写成 `.cursor/hooks/...`。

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

| 字段 | 写法 |
| --- | --- |
| `command` | 脚本或命令。`type` 省略时就是 command |
| `type` | `command`（默认）或 `prompt` |
| `timeout` | 超时秒数 |
| `matcher` | JavaScript 正则，用来缩小触发范围 |
| `failClosed` | 脚本崩溃、超时或输出不是合法 JSON 时，拦截本次动作 |
| `loop_limit` | 主要用于 `stop`、`subagentStop` 的后续循环 |

常用事件：`sessionStart`、`beforeSubmitPrompt`、`beforeShellExecution`、`afterShellExecution`、`preToolUse`、`postToolUse`、`afterFileEdit`、`beforeReadFile`、`beforeMCPExecution`、`subagentStart`、`subagentStop`、`stop`。

命令钩子从 stdin 读 JSON，向 stdout 写 JSON。退出码 `0` 表示成功，`2` 表示拒绝，其他非 0 默认放行，除非 `failClosed: true`。脚本需要可执行权限。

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

`beforeShellExecution` 的返回字段是 `permission`（`allow` / `deny` / `ask`）、`user_message`、`agent_message`。`postToolUse` 用 `additional_context`。`preToolUse` 还可以返回 `updated_input`。

没出现在 **Hooks** 输出里时，先去掉 `matcher` 确认脚本本身能跑。输入 `/create-hook` 可生成。

### MCP

密钥用环境变量，不写死在文件里。每个项目都要的服务写到 `~/.cursor/mcp.json`，不要写进本仓库。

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

可用插值：`${env:NAME}`、`${userHome}`、`${workspaceFolder}`、`${workspaceFolderBasename}`。stdio 还可以用 `envFile` 指向环境文件。

### 其他目录的说明

仓库根或业务子目录的 `AGENTS.md` 是纯 Markdown，没有 `alwaysApply` 或 `globs`。这不是本文件。本文件只负责更新 `.cursor/` 配置。

```markdown
# 本目录

- 新接口放在 `routes/`，业务放在 `services/`
- 模块之间只通过公开入口调用
```

### 改完

1. 先写出类型、路径和理由，再创建或修改文件。已经指定类型和路径时按指定的写，只有明显放错才改放。
2. 规则补齐三个 frontmatter 字段里真正需要的那些。技能保证 `name` 与目录名一致，`description` 含触发词。
3. 在客户端 **Customize** 里确认它出现在 Rules 或 Skills 中。规则可 `@` 文件名试一次。技能输入 `/name` 试一次。
4. 确认文件里没有密钥和个人机器路径。
