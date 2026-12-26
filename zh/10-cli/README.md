<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# CLI 参考

## 概览

Claude Code 的 CLI（命令行接口）是与 Claude Code 交互的主要方式。它提供了强大的参数和命令，用于执行查询、管理会话、配置模型，并把 Claude 集成进你的开发工作流。

## 架构

```mermaid
graph TD
    A["用户终端"] -->|"claude [options] [query]"| B["Claude Code CLI"]
    B -->|Interactive| C["REPL 模式"]
    B -->|"--print"| D["打印模式（SDK）"]
    B -->|"--resume"| E["恢复会话"]
    C -->|Conversation| F["Claude API"]
    D -->|Single Query| F
    E -->|Load Context| F
    F -->|Response| G["输出"]
    G -->|text/json/stream-json| H["终端 / 管道"]
```

## CLI 命令

| 命令 | 说明 | 示例 |
|---------|-------------|---------|
| `claude` | 启动交互式 REPL | `claude` |
| `claude "query"` | 带初始提示启动 REPL | `claude "解释这个项目"` |
| `claude -p "query"` | 打印模式，查询后退出 | `claude -p "解释这个函数"` |
| `cat file \| claude -p "query"` | 处理通过管道传入的内容 | `cat logs.txt \| claude -p "解释这些日志"` |
| `claude -c` | 继续最近一次会话 | `claude -c` |
| `claude -c -p "query"` | 在打印模式下继续会话 | `claude -c -p "检查类型错误"` |
| `claude -r "<session>" "query"` | 通过 ID 或名称恢复会话 | `claude -r "auth-refactor" "完成这个 PR"` |
| `claude update` | 更新到最新版本 | `claude update` |
| `claude mcp` | 配置 MCP servers | 见 [MCP 文档](../05-mcp/README.md) |
| `claude mcp serve` | 将 Claude Code 作为 MCP server 运行 | `claude mcp serve` |
| `claude agents` | 列出所有已配置的 subagents | `claude agents` |
| `claude auto-mode defaults` | 以 JSON 打印 auto mode 默认规则 | `claude auto-mode defaults` |
| `claude remote-control` | 启动 Remote Control 服务器（服务器模式，没有本地交互式会话；可服务多个会话，`--capacity` 默认 32） | `claude remote-control --name "My Project"` |
| `claude --remote-control [name]` | 启动启用了 Remote Control 的交互式会话（别名 `--rc`） | `claude --rc` |
| `claude plugin` | 管理插件（安装、启用、禁用） | `claude plugin install my-plugin` |
| `claude auth login` | 登录（支持 `--email`、`--sso`）。如果 Owner 已为在 Enterprise Admin Console 中管理的组织开启从 Claude Code 登录，运行此命令并在浏览器中选择该组织；随后 Claude Code 会应用该组织的设置并使用其云提供商或网关，终端会显示 `Signed in to the organization`（v2.1.330） | `claude auth login --email user@example.com` |
| `claude auth logout` | 注销当前账号 | `claude auth logout` |
| `claude auth status` | 检查登录状态（已登录返回 0，否则返回 1） | `claude auth status` |

## 核心标志

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `-p, --print` | 不进入交互式模式，直接输出结果 | `claude -p "query"` |
| `-c, --continue` | 加载最近一次会话 | `claude --continue` |
| `-r, --resume` | 按 ID 或名称恢复指定会话 | `claude --resume auth-refactor` |
| `-v, --version` | 输出版本号 | `claude -v` |
| `-w, --worktree` | 在隔离的 git worktree 中启动 | `claude -w` |
| `-n, --name` | 设置会话显示名称 | `claude -n "auth-refactor"` |
| `--from-pr <number>` | 恢复与 GitHub PR 关联的会话 | `claude --from-pr 42` |
| `--cloud [description\|session_id\|url]` | 使用给定描述在 claude.ai 上创建云会话，或通过 session ID / claude.ai/code URL 接入已有会话 | `claude --cloud "implement API"` |
| `--remote "task"` | **`--cloud` 的已弃用别名**（包括接入已有会话的形式）。请改用 `--cloud` | `claude --remote "implement API"` |
| `--remote-control, --rc` | 使用 Remote Control 进入交互式会话 | `claude --rc` |
| `--teleport` | 将 web session 恢复到本地 | `claude --teleport` |
| `--teammate-mode` | agent team 显示模式 | `claude --teammate-mode tmux` |
| `--bare` | 极简模式，跳过 hooks、skills、plugins、MCP、自动记忆和 `CLAUDE.md` | `claude --bare` |
| `--permission-mode auto` | 以 auto permission mode 启动（取代自 v2.1.111 起已移除的 `--enable-auto-mode` 参数） | `claude --permission-mode auto` |
| `--channels` | 订阅 MCP channel 插件。每一项必须写成 `plugin:<name>@<marketplace>` 的带标签形式；仅写名称会被拒绝 | `claude --channels plugin:discord@my-marketplace` |
| `--chrome` / `--no-chrome` | 启用 / 禁用 Chrome 浏览器集成 | `claude --chrome` |
| `--effort` | 设置推理强度 | `claude --effort high` |
| `--init` / `--init-only` | `--init` 在会话开始前运行初始化（Setup）hooks，仅限打印模式；`--init-only` 运行 Setup 和 `SessionStart` hooks 后退出 | `claude -p --init "query"` |
| `--maintenance` | 在会话开始前运行维护（Setup）hooks（仅限打印模式） | `claude -p --maintenance "query"` |
| `--disable-slash-commands` | 禁用所有 skills 和 slash commands | `claude --disable-slash-commands` |
| `--no-session-persistence` | 禁用会话保存（打印模式） | `claude -p --no-session-persistence "query"` |

### 交互模式 vs 打印模式

```mermaid
graph LR
    A["claude"] -->|默认| B["交互式 REPL"]
    A -->|"-p 参数"| C["打印模式"]
    B -->|特性| D["多轮对话<br>Tab 补全<br>历史记录<br>Slash commands"]
    C -->|特性| E["单次查询<br>可脚本化<br>可管道化<br>JSON 输出"]
```

**交互模式**（默认）：
```bash
# 启动交互式会话
claude

# 带初始提示启动
claude "解释这个认证流程"
```

**打印模式**（非交互式）：
```bash
# 单次查询后退出
claude -p "这个函数做什么？"

# 处理文件内容
cat error.log | claude -p "解释这个错误"

# 与其他工具串联
claude -p "列出待办事项" | grep "URGENT"
```

## 模型与配置

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--model` | 设置模型（sonnet、opus、haiku，或完整模型名） | `claude --model opus` |
| `--fallback-model` | 当前模型负载过高时自动切换的后备模型 | `claude -p --fallback-model sonnet "query"` |
| `--agent` | 为当前会话指定 agent | `claude --agent my-custom-agent` |
| `--agents` | 通过 JSON 定义自定义 subagents | 见 [Agents Configuration](#subagents-配置) |
| `--effort` | 设置推理级别（low、medium、high、xhigh、max） | `claude --effort high` |

### 模型选择示例

```bash
# 复杂任务使用 Opus（自 v2.1.354 起，在大多数套餐和提供商上为 Opus 5.6）
claude --model opus "设计一个缓存策略"

# 快速任务使用 Haiku（自 v2.1.293 起在 Anthropic API 上为 Haiku 5.5；在 Bedrock、Vertex、Foundry、Claude Platform on AWS 和 Claude Models on Google Cloud 上为 Haiku 4.5）
claude --model haiku -p "格式化这个 JSON"

# 使用完整模型名
claude --model claude-sonnet-4-6 "审查这段代码"

# 带后备模型以提升稳定性
claude -p --model opus --fallback-model sonnet "分析架构"

# 使用 opusplan（Opus 负责规划，Sonnet 负责执行）
claude --model opusplan "设计并实现缓存层"
```

## 系统提示词自定义

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--system-prompt` | 替换整段默认系统提示词 | `claude --system-prompt "You are a Python expert"` |
| `--system-prompt-file` | 从文件加载提示词，替换默认提示词 | `claude -p --system-prompt-file ./prompt.txt "query"` |
| `--append-system-prompt` | 在默认提示词后追加内容 | `claude --append-system-prompt "Always use TypeScript"` |

### 系统提示词示例

```bash
# 完整自定义人格
claude --system-prompt "你是一名资深安全工程师，重点关注漏洞。"

# 追加特定指令
claude --append-system-prompt "始终在代码示例中包含单元测试"

# 从文件加载复杂提示词
claude -p --system-prompt-file ./prompts/code-reviewer.txt "review main.py"
```

### 系统提示词参数对比

| 参数 | 行为 | 交互模式 | 打印模式 |
|------|----------|-------------|-------|
| `--system-prompt` | 替换整个默认系统提示词 | ✅ | ✅ |
| `--system-prompt-file` | 用文件中的提示词替换 | ✅ | ✅ |
| `--append-system-prompt` | 追加到默认系统提示词后 | ✅ | ✅ |

**所有系统提示词标志都可在交互模式和打印模式中使用（文件形式自 v2.1.69 起）。`--system-prompt` 和 `--system-prompt-file` 会替换默认提示词；append 类标志则在其基础上追加。**

## 工具与权限管理

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--tools` | 限制可用的内置工具 | `claude -p "query" --tools "Bash,Edit,Read"` |
| `--allowedTools` | 无需提示即可执行的工具 | `"Bash(git log:*)"` |
| `--disallowedTools` | 从上下文中移除的工具 | `"Bash(rm:*)" "Edit"` |
| `--dangerously-skip-permissions` | 跳过所有权限提示 | `claude --dangerously-skip-permissions` |
| `--permission-mode` | 以指定权限模式启动 | `claude --permission-mode auto` |
| `--permission-prompt-tool` | 用于权限处理的 MCP tool | `claude -p --mcp-config ./mcp.json --permission-prompt-tool mcp__permissions__approve "query"` |

> **一个值承载一个列表**：向 `--allowedTools` 或 `--tools` 传入多个工具名时，请把它们写成一个逗号分隔的值，正如 [headless 文档](https://code.claude.com/docs/en/headless#auto-approve-tools)中 `--allowedTools "Read,Edit,Bash"` 的示例（changelog 2.1.333：某些以多个值传入的列表会导致启动中止；请把列表放进一个值中。[CLI 参考](https://code.claude.com/docs/en/cli-reference#cli-flags)自己的 `--allowedTools` 示例仍然传入多个值。）请把提示词放在这些标志之前，与 headless 文档的做法一致；写在列表选项之后的提示词可能会被丢弃（已在 2.1.326 修复）。

### 权限示例

```bash
# 代码审查只读模式
claude --permission-mode plan "审查这个代码库"

# 只允许安全工具
claude -p "找出所有 TODO 注释" --tools "Read,Grep,Glob"

# 允许某个特定 git 命令无需提示（要允许多条限定范围的规则，请把它们列在设置的 permissions.allow 中）
claude --allowedTools "Bash(git log:*)"

# 阻止危险操作
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"
```

## 输出与格式

| 参数 | 说明 | 选项 | 示例 |
|------|-------------|---------|---------|
| `--output-format` | 指定输出格式（打印模式） | `text`、`json`、`stream-json` | `claude -p --output-format json "query"` |
| `--input-format` | 指定输入格式（打印模式） | `text`、`stream-json` | `claude -p --input-format stream-json` |
| `--verbose` | 启用详细日志 |  | `claude --verbose` |
| `--include-partial-messages` | 包含流式事件 | 需要 `stream-json` | `claude -p --output-format stream-json --include-partial-messages "query"` |
| `--json-schema` | 获取符合 schema 的 JSON 输出 |  | `claude -p --json-schema '{"type":"object"}' "query"` |
| `--max-budget-usd` | 打印模式最大花费。自 v2.1.217 起，达到上限后也会停止正在运行的后台子代理，并拒绝新的子代理生成请求（此前后台代理在超出上限后仍会继续运行） |  | `claude -p --max-budget-usd 5.00 "query"` |

### 输出格式示例

```bash
# 纯文本（默认）
claude -p "解释这段代码"

# 供程序使用的 JSON
claude -p --output-format json "列出 main.py 中的所有函数"

# 用于实时处理的流式 JSON
claude -p --output-format stream-json "生成一份长报告"

# 使用 schema 验证的结构化输出
claude -p --json-schema '{"type":"object","properties":{"bugs":{"type":"array"}}}' \
  "找出这段代码中的 bug，并以 JSON 返回"
```

## 工作区与目录

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--add-dir` | 追加额外工作目录。自 v2.1.326 起，在本地终端会话中，它（以及 `/add-dir`）会为你尚未信任的文件夹显示信任提示，而 `claude --bg` 会拒绝这样的文件夹（来自 changelog） | `claude --add-dir /path/to/other/project` |

### 多目录示例

```bash
# 在多个项目目录中协作（先进入主项目目录，再启动 claude）
cd ~/projects/app
claude --add-dir ~/projects/shared

# 加载自定义设置
claude --settings '{"model":"opus","verbose":true}' "complex task"
```

## MCP 配置

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--mcp-config` | 从文件加载 MCP 配置 | `claude --mcp-config ./mcp.json` |
| `--strict-mcp-config` | 仅使用指定的 MCP 配置 | `claude --strict-mcp-config --mcp-config ./mcp.json` |

### MCP 示例

```bash
# 加载 GitHub MCP server
claude --mcp-config ./configs/github-mcp.json

# 严格模式，只允许指定的 server
claude --strict-mcp-config --mcp-config ./configs/strict-mcp.json
```

## 会话管理

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--session-id` | 使用指定的会话 ID（UUID） | `claude --session-id "550e8400-e29b-41d4-a716-446655440000"` |
| `--fork-session` | 恢复会话时创建新会话 | `claude --resume abc123 --fork-session` |
| `--allow-account-switch` | 如果带 `--resume` 或 `--continue` 的 `claude -p` 因 `This session was started with` 消息而停止，则以你当前的登录身份继续该会话（v2.1.341+）。这种针对其他账号或 API key 的会话的停止正在逐步推出；自 v2.1.348 起，在 Claude 套餐上开始的对话要改用 Console API key 继续之前，`claude -p` 也会停止，`--fork-session` 是另一种继续的方式；`CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` 同样能让运行继续，并且自 v2.1.339 起会关闭交互式的 "This session belongs to another account" 对话框（来自 changelog） | `claude -p --continue --allow-account-switch "query"` |

### 会话示例

```bash
# 继续上一次对话
claude --continue

# 恢复命名会话
claude --resume feature-auth

# 为实验分叉会话
claude --resume feature-auth --fork-session "尝试另一种方案"

# 指定会话 ID
claude --resume 123456789
```

### 会话分叉

```bash
# 分叉会话尝试不同方案
claude --resume abc123 --fork-session "尝试另一种实现"

# 带自定义消息分叉
claude -r "feature-auth" --fork-session "用不同的架构测试"
```

## 高级特性

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--ide` | 如果 IDE 可用，则自动连接 | `claude --ide` |
| `--max-turns` | 限制 agent 轮数（非交互模式） | `claude -p --max-turns 3 "query"` |
| `--debug` | 启用调试模式，可按类别过滤（过滤器仅在 `=` 形式下生效） | `claude --debug=api,mcp` |

### 高级示例

```bash
# 限制自主操作
claude --permission-mode plan --model opus "设计并实现认证系统"

# 调试 API 调用
claude --verbose -p "diagnose this issue"

# 启用 IDE 集成
claude --ide "review this diff"
```

<a id="agents-configuration"></a>
## Subagents 配置

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--agents` | 通过 JSON 定义自定义 subagents | `claude --agents '{"reviewer":{"description":"Reviews code","prompt":"You are a code reviewer"}}'` |
| `--agent` | 指定当前会话使用的 agent | `claude --agent reviewer` |

### Subagents JSON 格式

```json
{
  "agent-name": {
    "description": "Required: when to invoke this agent",
    "prompt": "Required: system prompt for the agent",
    "tools": ["Optional", "array", "of", "tools"],
    "model": "optional: sonnet|opus|haiku"
  }
}
```

**必填字段：**
- `description` - 何时使用这个 agent 的自然语言说明
- `prompt` - 定义 agent 角色和行为的系统提示词

**可选字段：**
- `tools` - 可用工具数组（如果省略则继承全部工具）
  - 格式：`["Read", "Grep", "Glob", "Bash"]`
- `model` - 使用的模型：`sonnet`、`opus` 或 `haiku`

### 完整 Agents 示例

```json
{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  },
  "debugger": {
    "description": "Debugging specialist for errors and test failures.",
    "prompt": "You are an expert debugger. Analyze errors, identify root causes, and provide fixes.",
    "tools": ["Read", "Edit", "Bash", "Grep"],
    "model": "opus"
  },
  "documenter": {
    "description": "Documentation specialist for generating guides.",
    "prompt": "You are a technical writer. Create clear, comprehensive documentation.",
    "tools": ["Read", "Write"],
    "model": "haiku"
  }
}
```

### Agents 命令示例

```bash
# 直接定义自定义 agent
claude --agents '{
  "security-auditor": {
    "description": "Security specialist for vulnerability analysis",
    "prompt": "You are a security expert. Find vulnerabilities and suggest fixes.",
    "tools": ["Read", "Grep", "Glob"],
    "model": "opus"
  }
}' "audit this codebase for security issues"

# 从文件加载 agents（交互式会话只接受内联 JSON）
claude --agents "$(cat ./configs/agents.json)" "review the auth module"

# 与其他参数组合（文件路径只能与 -p 一起使用，需要 v2.1.281+）
claude -p "analyze performance" --agents ./configs/agents.json --model opus
```

### Subagent 优先级

当同时存在多种 agent 定义时，加载优先级如下：
1. **CLI 定义**（`--agents` 参数）- 当前会话专用
2. **项目级**（`.claude/agents/`）- 当前项目可用
3. **用户级**（`~/.claude/agents/`）- 所有项目可用

命令行定义的 agents 会覆盖本次会话里的项目级和用户级 agents。名称冲突时，项目级 agents 会覆盖用户级 agents。包含插件级 agents 的完整优先级表见[第 04 课 — Subagents](../04-subagents/README.md#文件位置)。

## 高价值使用场景

### 1. CI/CD 集成

```bash
claude -p --output-format json "run tests and summarize failures"
```

### 2. 管道式脚本处理

```bash
# 分析错误日志
cat error.log | claude -p "解释这些错误并给出修复建议"

# 查找访问日志中的模式
cat access.log | claude -p "找出异常流量"

# 分析 git 历史
git log --oneline -20 | claude -p "总结最近的开发方向"

# 审查某个文件
claude -p "review src/app.ts and suggest improvements"

# 生成文档
claude -p "根据 README 生成 API 文档"

# 查找 TODO 并排优先级
rg -n "TODO|FIXME" . | claude -p "按优先级分类这些待办"
```

### 3. 多会话工作流

```bash
# 启动特性分支会话，并为其命名
claude -n feature-auth

# 之后继续该会话
claude --resume feature-auth

# 分叉尝试另一种方案
claude --resume feature-auth --fork-session "try OAuth instead"

# 在不同特性会话之间切换
claude --resume feature-auth
claude --resume feature-payment
```

### 4. 自定义 agent 配置

```bash
# 将 agents 配置保存到文件
cat > agents.json <<'JSON'
{
  "reviewer": {"description": "review code", "prompt": "You are a code reviewer"},
  "tester": {"description": "write tests", "prompt": "You write tests"}
}
JSON

# 在会话中使用这些 agent（交互式会话只接受内联 JSON）
claude --agents "$(cat agents.json)" --agent reviewer
```

### 5. 批处理

```bash
# 处理多个文件
find src -name "*.ts" | xargs -I{} claude -p "review {}"

# 批量代码审查
claude -p "review all changes in this branch"

# 为所有模块生成测试
claude -p "generate tests for the modified modules"
```

### 6. 安全敏感开发

```bash
# 只读安全审计
claude --permission-mode plan -p "audit this repository"

# 阻止危险命令
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"

# 限制自动化
claude -p "inspect the codebase" --tools "Read,Grep,Glob"
```

### 7. JSON API 集成

```bash
# 获取结构化分析结果
claude -p --output-format json "analyze this code and return findings"

# 配合 jq 处理（schema 输出位于 .structured_output）
claude -p --output-format json --json-schema "$SCHEMA" "list functions" | jq '.structured_output.functions[]'

# 在脚本中使用
result=$(claude -p --output-format json "summarize changes")
```

### jq 解析示例

响应文本位于 `.result`；配合 `--json-schema` 时，校验后的对象位于 `.structured_output`（下文的 `$SCHEMA` 表示定义了各过滤器所读字段的 schema）：

```bash
# 提取响应文本
claude -p --output-format json "analyze repo" | jq -r '.result'

# 过滤数组元素
claude -p --output-format json --json-schema "$SCHEMA" "find bugs" | jq '.structured_output.bugs[] | select(.severity=="high")'

# 提取多个字段
claude -p --output-format json --json-schema "$SCHEMA" "analyze" | jq '.structured_output | {summary, risk, recommendations}'

# 转成 CSV
claude -p --output-format json --json-schema "$SCHEMA" "list files" | jq -r '.structured_output.files[] | [.name, .size] | @csv'

# 条件处理
claude -p --output-format json --json-schema "$SCHEMA" "check status" | jq 'if .structured_output.ok then "pass" else "fail" end'

# 提取嵌套值
claude -p --output-format json --json-schema "$SCHEMA" "inspect" | jq '.structured_output.details.metrics.coverage'

# 处理整个数组
claude -p --output-format json --json-schema "$SCHEMA" "find todos" | jq '.structured_output.todos | length'

# 转换输出
claude -p --output-format json --json-schema "$SCHEMA" "review" | jq '.structured_output | {issues: [.issues[] | {file, line, message}]}'
```

## 模型

### 模型选择

```bash
# 使用短名称
claude --model sonnet
claude --model opus
claude --model haiku

# 使用 opusplan 别名（Opus 负责规划，Sonnet 负责执行）
claude --model opusplan "design and implement the caching layer"

# 会话中切换快速模式
/fast
```

> **Opus 5.6 和 Sonnet 5.6（v2.1.354）**：自 v2.1.354 起，在大多数套餐和提供商上，`opus` 指 Opus 5.6（`claude-opus-5-6`），`sonnet` 指 Sonnet 5.6（`claude-sonnet-5-6`）；两者都有 1M 上下文窗口，默认 effort 为 `medium`（[模型配置文档](https://code.claude.com/docs/en/model-config#model-aliases)）。请使用 v2.1.354 或更高版本。Enterprise 套餐暂时仍使用 Opus 5.5。要换回 Opus 5.5，运行 `/model claude-opus-5-5`。你为 Opus 5.5 或 Sonnet 5.5 保存的 effort 级别或自动压缩（auto-compact）窗口不会沿用过来（来自 changelog）。如果 `CLAUDE_CODE_EXTRA_BODY` 把 thinking 设为 `disabled` 或 `between_tools`，Sonnet 5.6 会报错；请去掉该设置，或固定使用接受 `between_tools` 的 Sonnet 5.5（来自 changelog）。

### Effort 级别（Opus 5 / Sonnet 5 / Opus 4.8 / Opus 4.7）

级别从低到高依次为 `low`、`medium`、`high`、`xhigh` 和 `max`。`xhigh` 可用于 Fable 系列模型、Opus 5.5 及更高版本、Sonnet 5.5 及更高版本、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8 和 Opus 4.7；除这些模型外，`max`（仅对当前会话生效）还可用于 Opus 4.6 和 Sonnet 4.6；Haiku 4.5 没有 effort 级别。默认级别在 Fable 5.2、Opus 5.5 及更高版本、Sonnet 5.5 及更高版本和 Haiku 5.5 上为 `medium`，在 Fable 5.1、Fable 5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.6 和 Sonnet 4.6 上为 `high`，在 Opus 4.7 上为 `xhigh`。

```bash
# 通过 CLI 参数设置 effort
claude --model opus --effort high "design the architecture"

# 通过 slash command 设置 effort
/effort max

# 通过环境变量设置 effort
CLAUDE_CODE_EFFORT_LEVEL=medium claude --model opus
```

要在提示输入框中上调或下调一级，按 `Shift+Up` 或 `Shift+Down`，也可以先按 `Ctrl+X`，再按 `=` 或 `-`（按第二个键之前先松开 Ctrl；在 Apple Terminal 中请使用这组按键）。更改只对当前会话生效。使用 Claude 订阅或 API key 时，会话需要开启[功能标志（feature flag）获取](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching)。在云提供商上，这些快捷键需要 v2.1.354 或更高版本，并且模型为 Fable 5.1 或更高版本，或者 5.5 或更高版本的 Opus、Sonnet 或 Haiku。Claude apps gateway 会话没有这些快捷键（[effort 快捷键](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)）。

## 常用环境变量

| 环境变量 | 说明 |
|----------|------|
| `ANTHROPIC_API_KEY` | API key |
| `ANTHROPIC_MODEL` | 覆盖默认模型 |
| `CLAUDE_CODE_EFFORT_LEVEL` | 设置推理强度（`low`、`medium`、`high`、`xhigh` 或 `max`），优先于 `--effort` 和 `/effort`；各模型支持的级别和默认级别见上文 |

## 快速参考

### 最常用命令

```bash
# 交互式会话
claude

# 快速提问
claude -p "explain this repo"

# 继续上次对话
claude -c

# 处理某个文件
claude -p "review README.md"

# 为脚本输出 JSON
claude -p --output-format json "list all classes"
```

### 参数组合

```bash
# 只读审查
claude --permission-mode plan -p "review this codebase"

# 高级模型 + JSON 输出
claude --model opus -p --output-format json "analyze architecture"

# 自定义工作目录 + MCP
cd ./backend
claude --mcp-config ./mcp.json
```

## 故障排查

### 找不到命令

- 确认 `claude` 已安装并在 `PATH` 中
- 重新打开终端
- 检查是否需要重新登录或更新版本

### API Key 问题

- 检查 `ANTHROPIC_API_KEY`
- 确认 key 未过期
- 检查网络是否可访问 API

### 找不到会话

- 确认会话名称或 ID 正确
- 运行不带参数的 `claude --resume`（或在会话中使用 `/resume`），从选择器中查找可用会话
- 检查当前账号是否一致

### 输出格式问题

- 使用 `--output-format json` 时确保输出可被解析
- 如果是流式输出，加入 `--include-partial-messages`

### 权限被拒绝

- 检查 `--permission-mode`
- 检查 `--allowedTools` 和 `--disallowedTools`
- 如有必要，明确允许所需工具

## 更多资源

- [根目录中文指南](../README.md)
- [Slash Commands 中文参考](../01-slash-commands/README.md)
- [MCP 文档](../05-mcp/README.md)
- [Claude Code 官方 CLI 文档](https://code.claude.com/docs/en/cli-reference)

---

**最后更新**: 2026 年 10 月 26 日
**Claude Code 版本**: 2.1.310
**来源**:
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/headless
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
- https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
