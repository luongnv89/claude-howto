<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Slash Commands 参考指南

## 概览

Slash command 是你在 Claude 的交互式会话中用来控制行为的快捷方式，主要分为几类：

- **内置命令**：Claude Code 自带，例如 `/help`、`/clear`、`/model`
- **Skills**：你自己定义的命令，基于 `SKILL.md` 文件，例如 `/optimize`、`/pr`
- **插件命令**：来自已安装插件的命令，例如 `/frontend-design:frontend-design`
- **MCP prompts**：来自 MCP server 的命令，例如 `/mcp__github__list_prs`

> **注意**：自定义 slash command 已经合并进 Skills。`.claude/commands/` 仍然可用，但现在更推荐使用 `.claude/skills/`。两者都会创建 `/command-name` 形式的快捷命令。完整参考请见 [Skills 指南](../03-skills/README.md)。

## 内置命令速查

Claude Code 目前提供 55+ 个内置命令和约 20 个内置 Skills。你可以在 Claude Code 中输入 `/` 查看全部，也可以输入 `/` 后继续键入字母进行筛选。

| 命令 | 作用 |
|---------|---------|
| `/access` | 打开一个只读列表，列出你的 claude.ai 账号所在的验证计划，例如 Cyber Verification Program。需要 Claude 订阅 |
| `/add-dir <path>` | 添加工作目录 |
| `/agents` | 已不再是可用命令：交互式向导已在 v2.1.198 中移除，且从 v2.1.281 起 `/agents` 不再出现在 `/` 菜单或 `/help` 中 — 输入它只会说明向导的去向。请让 Claude 创建或管理 subagent，或直接编辑 `.claude/agents/` 中的文件 |
| `/branch [name]` | 切换到当前对话的一个副本，原对话保持不变 |
| `/fork [prompt]` | 把当前对话复制到一个新的**后台会话**，你可以继续在这里工作；从这一刻起两者互相独立，副本会在 `claude agents` 里占一行（v2.1.212+） |
| `/subtask <task>` | 派生一个**forked subagent**，它继承完整对话并去执行该任务，你可以继续工作；任务完成后结果会返回到本对话（v2.1.212+） |
| `/btw <question>` | 额外问题，不写入历史 |
| `/chrome` | 配置 Chrome 浏览器集成 |
| `/clear` | 清空对话（别名：`/reset`、`/new`） |
| `/color [color\|default]` | 设置提示栏颜色 |
| `/compact [instructions]` | 压缩对话，可附带聚焦指令 |
| `/config` | 打开设置（别名：`/settings`） |
| `/context` | 用彩色网格可视化上下文占用 |
| `/copy [N]` | 将 assistant 回复复制到剪贴板；`w` 会写入文件 |
| `/cost` | 查看 token 使用统计 |
| `/desktop` | 继续在桌面应用中处理（别名：`/app`）。使用 Claude 订阅时，它会保存你的会话、在应用中打开它，然后退出。使用 Claude Console 账号或 API key 时，它会询问要在应用中打开什么，例如会话的副本或一个新会话；这需要 v2.1.347 或更高版本（已开启功能标志（feature flag）获取时，v2.1.339 或更高版本即可），并且不能通过 LLM 网关使用。在第三方提供商上或 Claude apps gateway 会话中不可用（[Desktop 文档](https://code.claude.com/docs/en/desktop#coming-from-the-cli)） |
| `/diff` | 查看未提交更改的交互式 diff |
| `/doctor` | 检查安装健康状态 |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | 用方向键在交互式滑块上设置推理强度（effort 级别）。级别依次为 `low` → `medium` → `high` → `xhigh`（v2.1.111 新增）→ `max`。默认级别：Opus 5.5 及更高版本（自 v2.1.354 起，Opus 5.6 在大多数套餐和提供商上是默认模型）、Sonnet 5.5 及更高版本、Haiku 5.5 和 Fable 5.2 为 `medium`；Fable 5.1、Fable 5、Opus 5、Sonnet 5 和 Opus 4.8 为 `high`；Opus 4.7 为 `xhigh`。`xhigh` 需要 Fable 5.2、Fable 5.1、Fable 5、Opus 5.5 及更高版本、Sonnet 5.5 及更高版本、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8 或 Opus 4.7；`max` 可用于 Fable 5.2、Fable 5.1、Fable 5、Opus 5.5 及更高版本、Sonnet 5.5 及更高版本、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6 和 Sonnet 4.6。在 `/effort` 改为按模型分别保存级别之前保存的级别，不适用于新发布的模型，例如 Opus 5.5（v2.1.280）；你为 Opus 5.5 或 Sonnet 5.5 保存的级别也不会沿用到 Opus 5.6 或 Sonnet 5.6（v2.1.354，来自 changelog）。若只想在当前会话中上调或下调一级，按 `Shift+Up` 或 `Shift+Down`，也可以先按 `Ctrl+X`，再按 `=` 或 `-`（[使用条件](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)）。滑块上还有一个 **Ultracode** 开关（按 Tab，或运行 `/effort ultracode [on\|off]`）。它不是模型的 effort 级别：开启后，Claude 会编排动态工作流（dynamic workflows），使用的就是会话当前的 effort 级别。自 v2.1.284 起，它不再强制使用 `xhigh`，更改级别后也会保持开启；`/effort ultracode` 只在当前会话内有效，`ultracode` 设置则会让它持续生效。如果在 Claude 工作时运行 `/effort`，新级别从你的下一条消息开始生效；要在当前回合内切换，请在 Claude 运行工具调用时排队发送一条消息（例如 `keep going`） |
| `/exit` | 退出 REPL（别名：`/quit`） |
| `/export [filename]` | 将当前对话导出为文件或剪贴板内容 |
| `/extra-usage` | 配置额外用量以应对速率限制 |
| `/fast [on\|off]` | 切换快速模式 |
| `/feedback` | 提交反馈 |
| `/help` | 显示帮助 |
| `/hooks` | 查看 hook 配置 |
| `/ide` | 管理 IDE 集成 |
| `/init` | 初始化 `CLAUDE.md`，可设置 `CLAUDE_CODE_NEW_INIT=1` 启用交互式流程 |
| `/insights` | 生成会话分析报告 |
| `/install-github-app` | 配置 GitHub Actions app |
| `/install-slack-app` | 安装 Slack app |
| `/keybindings` | 打开快捷键配置 |
| `/login` | 切换 Anthropic 账号 |
| `/logout` | 退出当前 Anthropic 账号 |
| `/mcp` | 管理 MCP servers 和 OAuth |
| `/memory` | 编辑 `CLAUDE.md`，切换自动记忆 |
| `/mobile` | 生成移动端扫码二维码（别名：`/ios`、`/android`） |
| `/model [model]` | 选择模型，并可用左右箭头调整 effort。自 v2.1.336 起，它不再列出已退役的模型（正在使用的那个除外）；自 v2.1.339 起，它在 Bedrock、Vertex 和 Foundry 上列出 Haiku 5.5（两者均来自 changelog；根据模型配置文档，在这些平台上 `haiku` 别名仍解析为 Haiku 4.5）。自 v2.1.345 起，在 Bedrock 和 Vertex 上，它还会列出比你用 `ANTHROPIC_DEFAULT_OPUS_MODEL` 等设置固定的版本更旧的版本（可用 `modelPicker` 设置你自己的列表）；在 Bedrock、Vertex 和 Foundry 上，它不再让你停留在你的账号无法使用的模型上，也不再隐藏你当前所用模型的其他版本（来自 changelog） |
| `/output-style [name]` | 列出并切换 output style（v2.1.91 移除后，于 v2.1.269 重新加回）。不带参数时列出所有 style 并标记当前使用的那个。在 headless 和 Remote Control 会话中均可使用；选择结果保存到 `.claude/settings.local.json` |
| `/passes` | 分享一周免费 Claude Code 使用权 |
| `/permissions` | 查看或更新权限（别名：`/allowed-tools`） |
| `/plan [description]` | 进入规划模式 |
| `/plugin` | 管理插件 |
| `/pr-comments [PR]` | 获取 GitHub PR 评论 |
| `/privacy-settings` | 隐私设置（仅 Pro/Max/Ultra） |
| `/changelog` | 浏览并搜索每个版本的更新说明（v2.1.345+）。别名：`/release-notes`，即该命令的旧名称 |
| `/reload-plugins` | 重新加载当前插件。自 v2.1.221 起，大多数安装会立即生效，只有当安装摘要提示 `Run /reload-plugins to activate.` 时才需要执行。对于从 shell 安装的插件，[插件安装文档](https://code.claude.com/docs/en/plugins/install#install-from-your-shell)建议启动新会话，或在已打开的会话中运行 `/reload-plugins`；changelog v2.1.339 则称已打开的会话现在会自行加载新安装的插件 |
| `/remote-control` | 从 claude.ai 进行远程控制（别名：`/rc`）。[Remote Control 文档](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session)说传入的名称（如 `/remote-control My Project`）会设为会话标题；changelog v2.1.347 说 `/remote-control <message>` 会开启 Remote Control 并把该消息发给 Claude，会话命名改用 `/rename`，`/remote-control off` 则关闭它 |
| `/remote-env` | 配置默认远程环境 |
| `/rename [name]` | 重命名会话 |
| `/resume [session]` | 恢复对话（别名：`/continue`） |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | `/code-review` 的别名（v2.1.223）：审查当前 diff，或你传入的 PR 编号、分支、路径 —— 例如 `/review 1234`。接受相同的 effort 级别和标志。未指定级别时，复用你上次输入的 `low`–`max` 级别 |
| `/rewind` | 回退对话和/或代码（别名：`/checkpoint`） |
| `/sandbox` | 切换沙盒模式 |
| `/schedule [description]` | 创建/管理定时任务 |
| `/security-review` | 分析分支中的安全漏洞 |
| `/skills` | 列出可用 Skills |
| `/stats` | 可视化每日使用量、会话和连续天数 |
| `/status` | 显示版本、模型、账号 |
| `/statusline` | 配置状态栏 |
| `/tasks` | 列出/管理后台任务。自 v2.1.329 起，它还会列出本会话的定时任务、`/loop` 唤醒、目标（goal）以及本对话的分叉（fork），按 `x` 会在确认后停止其中一项（来自 changelog；命令参考尚未列出这些） |
| `/terminal-setup` | 配置终端快捷键 |
| `/theme` | 更改颜色主题 |
| `/voice` | 切换按住说话语音输入 |

### 内置 Skills

以下 Skills 随 Claude Code 一起提供，调用方式和 slash command 一样：

| Skill | 作用 |
|-------|---------|
| `/batch <instruction>` | 使用 worktree 编排大规模并行修改 |
| `/claude-api` | 加载 Claude API 参考，便于为项目所用语言编写代码 |
| `/debug [description]` | 启用调试日志 |
| `/loop [interval] [prompt]` | 按固定间隔重复运行提示词 |
| `/eval-builder [question]` | 用你仓库过去的 bug 测试 `/code-review`，并根据结果调整 `REVIEW.md`；也可以测试 Claude Approvals 的自定义分类器。处于公开测试（public beta）阶段。按 [eval-builder 文档](https://code.claude.com/docs/en/eval-builder)，需要使用 Claude 订阅登录、Claude Code v2.1.346 或更高版本，并开启功能标志（feature flag）获取；changelog v2.1.347 把 `/eval-builder` 列为该版本新增（在付费 Claude 套餐中为 beta） |
| `/simplify [focus]` | 审查改动文件的代码质量 |

### 已弃用命令

| 命令 | 状态 |
|---------|--------|
| `/vim` | 自 v2.1.92 起移除；改用 `/config → Editor mode` |
| `/design consent`、`/design revoke`、`/design-login` | 自 v2.1.349 起移除；独立版 Claude Design 已关闭，`/design-sync` 也不再需要它们 |
| `/advisor` | 已弃用。对 Claude 订阅和 Console 账号，它将于 2027 年 1 月 5 日（UTC）关闭；对通过 AWS Marketplace 计费的 Enterprise 组织，以及 v2.1.353+ 上的 Claude Platform on AWS 和 Claude Models on Google Cloud（Anthropic managed），它将于 2027 年 1 月 20 日（UTC）关闭。[advisor 文档](https://code.claude.com/docs/en/advisor)建议改用 `/model` 选择一个强模型。若要在关闭后继续使用 advisor，设置 `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1`（v2.1.353+）并重启 Claude Code |

### 最近变化

- `/fork` 与 `/subtask` 在 **v2.1.212** 互换了角色。`/fork` 现在是把对话复制到一个独立的后台会话；原来的 forked subagent 行为转移到了新命令 `/subtask`。历史：v2.1.77–v2.1.161 期间 `/fork` 是 `/branch` 的别名；v2.1.161–v2.1.211 期间它启动 forked subagent（即现在 `/subtask` 的行为）。关闭 agent view 时 `/subtask` 不可用，`/fork` 仍保留 forked subagent 行为
- `/output-style` 曾被弃用（v2.1.73）并于 v2.1.91 移除，随后**在 v2.1.269 重新加回** — 在 v2.1.278 中它又是一个可用命令，并且在 headless 和 Remote Control 会话中都能工作。output styles 同样仍可通过 `/config` → Output style 或 `outputStyle` 设置使用
- `/review` 成为 `/code-review` 的完整别名 —— 目标、effort 级别和标志完全相同（v2.1.223）。历史：它在 v2.1.186 首次迁移到 `/code-review medium` 引擎，但当时仅支持 PR
- 新增 `/effort`，其中 `max` 级别最初仅限 Opus 4.6；现在支持 `max` 和 `xhigh` 的模型见上方命令表中的 `/effort` 行。Opus 5.5 及更高版本默认使用 `medium`
- 新增 `/voice`，用于按住说话语音输入
- 新增 `/schedule`，用于创建和管理定时任务
- 新增 `/color`，用于自定义提示栏颜色
- `/model` 选择器现在显示人类可读标签，例如 “Sonnet 4.6”
- `/resume` 支持 `/continue` 别名
- MCP prompts 可作为 `/mcp__<server>__<prompt>` 命令使用，见 [MCP Prompts as Commands](#mcp-prompts-作为命令)
- `/schedule`、权限提示和 `/loop` 的云端提议改用 “cloud scheduled task” 的说法，不再用 “routine” 或 “cloud schedule”；`/routines` 仍然可用（v2.1.332）
- 当列表中的模型超过 25 个时，`/model` 会提供搜索框，可按名称和模型 ID 匹配；按 ↓ 即可使用 `s` 和数字键（v2.1.334）
- `/desktop` 和 `claude --desktop` 可在 Windows Arm64 电脑（v2.1.334）和 Linux 桌面（v2.1.335）上使用
- Tab 可补全 `/model`、`/effort`、`/mcp`、`/advisor`、`/tui` 和 `/color` 的参数；在这些命令以及 `/plugin` 和 `/config` 菜单中，除非你用方向键移到某一行，否则按 Enter 会运行你输入的内容（v2.1.335）
- 不带 server 名称的 `/mcp enable` 和 `/mcp disable` 会在终端中打开 MCP 界面；输入 `all` 可更改所有 server（v2.1.335）
- 在终端会话中，`/plugin install` 可以接受 git 地址 —— GitHub 的 `owner/repo`、不含用户名的 `https://` 克隆 URL，或 `git@` 地址 —— 并且安装时没有确认步骤，因此请先阅读插件的源码（v2.1.337）；输入 `/plugin install <plugin>@<marketplace>`，或从该命令的建议列表中选择插件，会在用户范围（user scope）内安装，且没有确认步骤（v2.1.339）
- `/release-notes` 现已更名为 `/changelog`，它会显示自你上次更新以来的新内容，并且可以搜索；旧名称仍然可用（v2.1.345）

## 自定义命令（现已归入 Skills）

自定义 slash command 已经**合并到 Skills**。两种方式都可以通过 `/command-name` 调用：

| 方式 | 位置 | 状态 |
|----------|----------|--------|
| **Skills（推荐）** | `.claude/skills/<name>/SKILL.md` | 当前标准 |
| **旧式命令** | `.claude/commands/<name>.md` | 仍可使用 |

如果 skill 和 command 同名，**skill 优先**。例如同时存在 `.claude/commands/review.md` 和 `.claude/skills/review/SKILL.md` 时，会使用 skill 版本。

### 迁移路径

你现有的 `.claude/commands/` 文件可以继续直接使用。若要迁移到 Skills：

**迁移前（Command）：**
```text
.claude/commands/optimize.md
```

**迁移后（Skill）：**
```text
.claude/skills/optimize/SKILL.md
```

### 为什么用 Skills

- **目录结构**：可以把脚本、模板、参考文件打包在一起
- **自动触发**：相关场景下 Claude 可以自动调用
- **调用控制**：可以决定由用户、Claude 或两者共同调用
- **子 agent 执行**：可在隔离上下文中运行 skill
- **渐进披露**：只在需要时加载额外文件

### 把自定义命令做成 Skill

创建一个包含 `SKILL.md` 的目录：

```bash
mkdir -p .claude/skills/my-command
```

**文件：** `.claude/skills/my-command/SKILL.md`

```yaml
---
name: my-command
description: 这个命令的作用，以及何时使用它
---

# 我的命令

当该命令被触发时，Claude 需要遵循的说明。

1. 第一步
2. 第二步
3. 第三步
```

### Frontmatter 参考

| 字段 | 作用 | 默认值 |
|-------|---------|---------|
| `name` | 命令名（会变成 `/name`） | 目录名 |
| `description` | 简短说明，帮助 Claude 判断何时使用 | 第一个非空行 |
| `argument-hint` | 自动补全时显示的参数提示 | 无 |
| `allowed-tools` | 命令可无权限使用的工具 | 继承 |
| `model` | 指定要使用的模型 | 继承 |
| `disable-model-invocation` | 若为 `true`，只有用户能调用，Claude 不能自动调用 | `false` |
| `user-invocable` | 若为 `false`，不会出现在 `/` 菜单中 | `true` |
| `context` | 设为 `fork` 时，在隔离 subagent 中运行 | 无 |
| `agent` | `context: fork` 时使用的 agent 类型 | `general-purpose` |
| `hooks` | Skill 运行时注册的 hooks（支持任意 hook 事件；注册后在会话剩余时间内持续生效） | 无 |

### 参数

命令可以接收参数：

**使用 `$ARGUMENTS` 接收全部参数：**

```yaml
---
name: fix-issue
description: 根据编号修复 GitHub issue
---

按团队编码规范修复 #$ARGUMENTS
```

调用 `/fix-issue 123` 时，`$ARGUMENTS` 会变成 `123`。

**使用 `$0`、`$1` 等接收单个参数：**

```yaml
---
name: review-pr
description: 按优先级审查 PR
---

审查 #$0，优先级为 $1
```

调用 `/review-pr 456 high` 时，`$0="456"`，`$1="high"`。

自 v2.1.347 起，`$N` 只取一位数字，第十一个及之后的参数请用 `$ARGUMENTS[10]` 等。紧跟在一两个大写字母后的 `$N`（如 `ID$1`）会保持原样，这种情况请用 `$ARGUMENTS[1]`（changelog）。参见[字符串替换](../03-skills/README.md#字符串替换)。

### 用 Shell 命令注入动态上下文

在 prompt 发送前，可用 `` !`command` `` 先执行 shell 命令：

> **注意（v2.1.299）**：`UserPromptSubmit` hooks 会在命令展开之前运行，因此阻止该 prompt 的 hook 也会阻止这些 `!` 命令运行。

```yaml
---
name: commit
description: 使用上下文创建 git commit
allowed-tools: Bash(git *)
---

## 上下文

- 当前 git 状态：!`git status`
- 当前 diff：!`git diff HEAD`
- 当前分支：!`git branch --show-current`
- 最近提交：!`git log --oneline -5`

## 你的任务

根据以上变更，创建一个 git commit。
```

### 文件引用

使用 `@` 引用文件内容：

```markdown
审查 @src/utils/helpers.js 中的实现
比较 @src/old-version.js 和 @src/new-version.js
```

自 v2.1.354 起，`@` 会略过一些指向项目外部的符号链接（symlink）。要引用其中某个链接，请为它所指向的文件添加一条 `Read` 允许规则（来自 changelog）。

## 插件命令

插件可以提供自定义命令：

```text
/plugin-name:command-name
```

如果没有命名冲突，也可以直接使用 `/command-name`。

**示例：**
```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## MCP Prompts 作为命令

MCP servers 可以把 prompt 暴露成 slash command：

```text
/mcp__<server-name>__<prompt-name> [arguments]
```

**示例：**
```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### MCP 权限语法

在权限中控制 MCP server 访问：

- `mcp__github` - 访问整个 GitHub MCP server
- `mcp__github__*` - 通配符访问全部工具
- `mcp__github__get_issue` - 访问某个特定工具

> **v2.1.299+：** 规则只作用于它所指名的 server —— `mcp__github` 不再匹配名为 `github__x` 或 `github_` 的 server。对于规范化名称中包含 `__` 的 server，请写成 `mcp__<完整规范化名称>__*`（subagent 的 `tools:` 列表同样适用）。

## 命令架构

```mermaid
graph TD
    A["用户输入：/command-name"] --> B{"命令类型？"}
    B -->|内置| C["执行内置命令"]
    B -->|Skill| D["加载 SKILL.md"]
    B -->|插件| E["加载插件命令"]
    B -->|MCP| F["执行 MCP Prompt"]

    D --> G["解析 Frontmatter"]
    G --> H["替换变量"]
    H --> I["执行 Shell 命令"]
    I --> J["发送给 Claude"]
    J --> K["返回结果"]
```

## 命令生命周期

```mermaid
sequenceDiagram
    participant User
    participant Claude as Claude Code
    participant FS as File System
    participant CLI as Shell/Bash

    User->>Claude: 输入 /optimize
    Claude->>FS: 搜索 .claude/skills/ 和 .claude/commands/
    FS-->>Claude: 返回 optimize/SKILL.md
    Claude->>Claude: 解析 frontmatter
    Claude->>CLI: 执行 !`command` 替换
    CLI-->>Claude: 命令输出
    Claude->>Claude: 替换 $ARGUMENTS
    Claude->>User: 处理 prompt
    Claude->>User: 返回结果
```

## 本文件中的可用命令

这些示例命令可以作为 skill 或旧式命令安装。

### 1. `/optimize` - 代码优化

分析性能问题、内存泄漏和优化机会。

**用法：**
```text
/optimize
[粘贴你的代码]
```

**文件：** [optimize.md](optimize.md)

### 2. `/pr` - Pull Request 准备

引导你完成 PR 准备清单，包括 lint、测试和提交格式整理。

**用法：**
```text
/pr
```

**文件：** [pr.md](pr.md)

**截图：**
![/pr](../../01-slash-commands/pr-slash-command.png)

### 3. `/generate-api-docs` - API 文档生成器

从源码生成完整的 API 文档。

**用法：**
```text
/generate-api-docs
```

**文件：** [generate-api-docs.md](generate-api-docs.md)

### 4. `/commit` - 带上下文的 Git Commit

基于仓库中的动态上下文创建 git commit。

**用法：**
```text
/commit [可选说明]
```

**文件：** [commit.md](commit.md)

### 5. `/push-all` - 暂存、提交并推送

会先暂存所有改动，再提交，并带安全检查地推送到远端。

**用法：**
```text
/push-all
```

**文件：** [push-all.md](push-all.md)

**安全检查：**
- 密钥文件：`.env*`、`*.key`、`*.pem`、`credentials.json`
- API Keys：识别真实 key 与占位符
- 大文件：未使用 Git LFS 且大于 10MB
- 构建产物：`node_modules/`、`dist/`、`__pycache__/`

### 6. `/doc-refactor` - 文档重构

重组项目文档，让结构更清晰、可访问性更好。

**文件：** [doc-refactor.md](doc-refactor.md)

### 7. `/setup-ci-cd` - CI/CD 流水线配置

实现 pre-commit hooks 和 GitHub Actions 质量保障流程。

**文件：** [setup-ci-cd.md](setup-ci-cd.md)

### 8. `/unit-test-expand` - 测试覆盖率扩展

针对未测试分支和边界情况，提升测试覆盖率。

**文件：** [unit-test-expand.md](unit-test-expand.md)

## 安装

### 作为 Skills（推荐）

复制到你的 skills 目录：

```bash
# 创建 skills 目录
mkdir -p .claude/skills

# 对每个命令文件，创建一个 skill 目录
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### 作为旧式命令

复制到 commands 目录：

```bash
# 项目范围（团队）
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/

# 个人使用
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/
```

## 创建你自己的命令

### Skill 模板（推荐）

创建 `.claude/skills/my-command/SKILL.md`：

```yaml
---
name: my-command
description: 这个命令做什么。用于 [触发条件]。
argument-hint: [可选参数]
allowed-tools: Bash(npm *), Read, Grep
---

# Command Title

## 上下文

- 当前分支：!`git branch --show-current`
- 相关文件：@package.json

## 指令

1. 第一步
2. 第二步，参数：$ARGUMENTS
3. 第三步

## 输出格式

- 如何格式化回复
- 需要包含什么
```

### 仅用户可调用的命令（无自动触发）

对于带副作用、Claude 不应自动触发的命令：

```yaml
---
name: deploy
description: 部署到生产环境
disable-model-invocation: true
allowed-tools: Bash(npm *), Bash(git *)
---

将应用部署到生产环境：

1. 运行测试
2. 构建应用
3. 推送到部署目标
4. 验证部署
```

## 最佳实践

| 应该做 | 不要做 |
|------|---------|
| 使用清晰、以动作导向的命名 | 为一次性任务创建命令 |
| 在 `description` 中写清触发条件 | 在命令里写太复杂的逻辑 |
| 保持命令聚焦于单一任务 | 硬编码敏感信息 |
| 有副作用时使用 `disable-model-invocation` | 跳过 description 字段 |
| 用 `!` 前缀注入动态上下文 | 假设 Claude 知道当前状态 |
| 把相关文件组织进 skill 目录 | 所有内容都塞进一个文件 |

## 故障排查

### 找不到命令

**解决办法：**
- 检查文件是否位于 `.claude/skills/<name>/SKILL.md` 或 `.claude/commands/<name>.md`
- 确认 frontmatter 中的 `name` 与预期命令名一致
- 重启 Claude Code 会话
- 运行 `/help` 查看可用命令

### 命令没有按预期执行

**解决办法：**
- 补充更具体的指令
- 在 skill 文件中加入示例
- 如果使用 bash 命令，检查 `allowed-tools`
- 先用简单输入测试

### Skill 与 Command 冲突

如果同名同时存在，**skill 优先**。删除其中一个或重命名即可。

## 相关指南

- **[Skills](../03-skills/README.md)** - 完整的 Skills 参考
- **[Memory](../02-memory/README.md)** - 带 `CLAUDE.md` 的持久上下文
- **[Subagents](../04-subagents/README.md)** - 委派式 AI agents
- **[Plugins](../07-plugins/README.md)** - 打包好的命令集合
- **[Hooks](../06-hooks/README.md)** - 事件驱动自动化

## 其他资源

- [官方交互模式文档](https://code.claude.com/docs/en/interactive-mode) - 内置命令参考
- [官方 Skills 文档](https://code.claude.com/docs/en/skills) - 完整 Skills 参考
- [CLI Reference](https://code.claude.com/docs/en/cli-reference) - 命令行选项

---

**最后更新**: 2026 年 11 月 1 日
**Claude Code 版本**: 2.1.316
**来源**:
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/output-styles
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/permissions#mcp
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/eval-builder
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
**兼容模型**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

---

*Claude How To 指南系列的一部分*
