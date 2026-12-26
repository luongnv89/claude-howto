<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../resources/logos/claude-howto-logo.svg">
</picture>

# Advanced Features

Comprehensive guide to Claude Code's advanced capabilities including planning mode, extended thinking, auto mode, background tasks, permission modes, print mode (non-interactive), session management, interactive features, channels, voice dictation, remote control, web sessions, desktop app, task list, prompt suggestions, git worktrees, sandboxing, managed settings, and configuration.

## Table of Contents

1. [Overview](#overview)
2. [Planning Mode](#planning-mode)
3. [Extended Thinking](#extended-thinking)
4. [Auto Mode](#auto-mode)
5. [Background Tasks](#background-tasks)
6. [Monitor Tool (Event-Driven Streams)](#monitor-tool-event-driven-streams)
7. [Dynamic Workflows](#dynamic-workflows)
8. [Scheduled Tasks](#scheduled-tasks)
9. [Permission Modes](#permission-modes)
10. [Headless Mode](#headless-mode)
11. [Session Management](#session-management)
12. [Cross-Session Messaging](#cross-session-messaging)
13. [Interactive Features](#interactive-features)
14. [Output Styles](#output-styles)
15. [Status Line](#status-line)
16. [TUI Mode (Fullscreen)](#tui-mode-fullscreen)
17. [Voice Dictation](#voice-dictation)
18. [Channels](#channels)
19. [Chrome Integration](#chrome-integration)
20. [Remote Control](#remote-control)
21. [Web Sessions](#web-sessions)
22. [Desktop App](#desktop-app)
23. [Task List](#task-list)
24. [Prompt Suggestions](#prompt-suggestions)
25. [Git Worktrees](#git-worktrees)
26. [Sandboxing](#sandboxing)
27. [Managed Settings (Enterprise)](#managed-settings-enterprise)
28. [Configuration and Settings](#configuration-and-settings)
29. [Trust and Permission Scoping](#trust-and-permission-scoping)
30. [Agent Teams](#agent-teams)
31. [Best Practices](#best-practices)
32. [Additional Resources](#additional-resources)

---

## Overview

Advanced features in Claude Code extend the core capabilities with planning, reasoning, automation, and control mechanisms. These features enable sophisticated workflows for complex development tasks, code review, automation, and multi-session management.

**Key advanced features include:**
- **Planning Mode**: Create detailed implementation plans before coding
- **Extended Thinking**: Deep reasoning for complex problems
- **Auto Mode**: Background safety classifier reviews each action before execution
- **Background Tasks**: Run long operations without blocking the conversation
- **Code Mode** (experimental, off by default): Claude writes JavaScript that makes several tool calls in one step. Turn it on with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` in your shell or user settings (project settings can't); it needs v2.1.323+, an interactive terminal session, a Claude subscription, a Console account or, from v2.1.331, a cloud provider such as Amazon Bedrock, Google Cloud's Agent Platform or Microsoft Foundry (not a gateway or Claude for Government), and Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 or a later model. With OpenTelemetry tracing on, it needs v2.1.333+, and some settings keep it from starting, such as an API key helper on a direct connection to Anthropic — see [Code Mode](https://code.claude.com/docs/en/code-mode). The [Code Mode docs](https://code.claude.com/docs/en/code-mode#code-mode-limitations) list Remote Control as unavailable and say you can't turn the session into a background session and `/fork` can't start a background copy; changelog v2.1.339 says it added Remote Control, `/background` and `/fork` to Code Mode
- **Permission Modes**: Control what Claude can do (`manual` — formerly `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`)
- **Print Mode**: Run Claude Code non-interactively for automation and CI/CD (`claude -p`)
- **Session Management**: Manage multiple work sessions
- **Interactive Features**: Keyboard shortcuts, multi-line input, and command history
- **Voice Dictation**: Push-to-talk voice input with 20-language STT support
- **Channels**: MCP servers push messages into running sessions (Research Preview)
- **Remote Control**: Control Claude Code from Claude.ai or the Claude app
- **Web Sessions**: Run Claude Code in the browser at claude.ai/code
- **Desktop App**: Standalone app for visual diff review and multiple sessions
- **Task List**: Persistent task tracking across context compactions
- **Prompt Suggestions**: Smart command suggestions based on context
- **Git Worktrees**: Isolated worktree branches for parallel work
- **Sandboxing**: OS-level filesystem and network isolation
- **Managed Settings**: Enterprise deployment via plist, Registry, or managed files
- **Configuration**: Customize behavior with JSON configuration files

---

## Planning Mode

Planning mode allows Claude to think through complex tasks before implementing them, creating a detailed plan that you can review and approve.

### What is Planning Mode?

Planning mode is a two-phase approach:
1. **Planning Phase**: Claude analyzes the task and creates a detailed implementation plan
2. **Implementation Phase**: After approval, Claude executes the plan

### When to Use Planning Mode

✅ Use planning mode for:
- Complex multi-file refactoring
- New feature implementations
- Architectural changes
- Database migrations
- Major API redesigns

❌ Don't use planning mode for:
- Simple bug fixes
- Formatting changes
- Single-file edits
- Quick queries

### Activating Planning Mode

**Slash command**:
```bash
/plan Implement user authentication system
```

**CLI flag**:
```bash
claude --permission-mode plan
```

**Set as default**:
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

**Keyboard shortcut**:
- `Shift + Tab` - Toggle permission modes (including plan)
- `Alt + M` - Toggle permission modes (Windows only, when the runtime doesn't enable VT input mode)

### Benefits of Planning Mode

- **Structured implementation approach**: Detailed breakdown of implementation steps
- **Review and approval**: Approve or adjust the plan before execution
- **Risk identification**: Identify potential issues before implementation
- **Clear phases**: Organized implementation phases and milestones

### Example: Feature Implementation

```
User: /plan Add a real-time notification system

Claude: I'll create a plan for implementing real-time notifications.

## Implementation Plan

### Phase 1: Infrastructure Setup
1. Install WebSocket libraries (socket.io)
2. Set up WebSocket server
3. Configure connection management

### Phase 2: Backend Implementation
4. Create notification service
5. Implement notification queue
6. Add database schema for notifications
7. Create API endpoints

### Phase 3: Frontend Integration
8. Set up WebSocket client
9. Create notification UI components
10. Implement notification state management
11. Add notification permissions

### Phase 4: Testing & Deployment
12. Write unit tests
13. Write integration tests
14. Update documentation
15. Deploy to staging

Estimated time: 3-4 hours
Files to modify: 12
New files to create: 8

Ready to proceed? (yes/no/modify plan)

User: yes

Claude: [Begins implementation following the plan]
```

### Plan Modifications

```
User: Modify the plan - skip the queue for now, we'll add it later

Claude: Updated plan:
[Shows modified plan with queue removed]

User: Looks good, proceed

Claude: [Implements modified plan]
```

### Planning Mode Configuration

Planning mode is activated via the CLI flag or slash command:

```bash
# Activate plan mode via CLI
claude --permission-mode plan

# Or use the /plan slash command inside the REPL
/plan Implement user authentication system
```

**Model alias for planning**: Use `opusplan` as a model alias to use Opus for planning and Sonnet for execution:

```bash
claude --model opusplan "design and implement the new API"
```

**Edit plan externally**: Press `Ctrl+G` to open the current plan in your external editor for detailed modifications.

> **v2.1.111 update**: Plan files are now named after the prompt that produced them, such as `fix-auth-race-snug-otter.md`, instead of purely random words, making them easier to browse and reuse.

> **v2.1.136 update — plan-mode write blocks are unconditional**: Plan mode now blocks all file writes, including when a matching `Edit(...)` rule exists in `permissions.allow`. Previously a permissive `Edit(...)` rule could let writes through in plan mode; that bypass is closed. If a workflow depended on the older behavior, exit plan mode (`Shift+Tab`) before editing.

---

## Extended Thinking

Extended thinking allows Claude to spend more time reasoning about complex problems before providing a solution.

### What is Extended Thinking?

Extended thinking is a deliberate, step-by-step reasoning process where Claude:
- Breaks down complex problems
- Considers multiple approaches
- Evaluates trade-offs
- Reasons through edge cases

### Activating Extended Thinking

**Keyboard shortcut**:
- `Option + T` (macOS) / `Alt + T` (Windows/Linux) - Toggle extended thinking. On Opus 5.5 and later (Opus 5.6 is the default model on most plans and providers since v2.1.354), Sonnet 5.5 and later, Haiku 5.5, and the Fable models, thinking can't be turned off — the toggle, `alwaysThinkingEnabled`, and `MAX_THINKING_TOKENS=0` have no effect there.

**Automatic activation**:
- Enabled by default for all models (Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, the Fable models, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Sonnet 4.6, Haiku 4.5)
- Opus 5 / Opus 4.8: Adaptive reasoning with effort levels: `low` (○), `medium` (◐), `high` (●), `xhigh`, `max`. The default is `medium` on Fable 5.2, Opus 5.5 and later (Opus 5.6 is the default model on most plans and providers since v2.1.354; Enterprise plans stay on Opus 5.5 for now), Sonnet 5.5 and later, and Haiku 5.5, `high` on Fable 5.1, Fable 5, Opus 5 (v2.1.219), Sonnet 5, Opus 4.8 (v2.1.154), Opus 4.6, and Sonnet 4.6, and `xhigh` on Opus 4.7. `xhigh` is available on Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, and Opus 4.7 (it falls back to `high` on Opus 4.6 / Sonnet 4.6). `max` works on Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, and Opus 4.8/4.7/4.6 and Sonnet 4.6 (session-only). Haiku 4.5 has no effort levels. Opus 5, Opus 4.8, and Opus 4.7 have a 1M-token native context window (1M context fix landed in v2.1.117 — before that, `/context` miscounted Opus 4.7 against a 200K window and triggered premature autocompact). Since v2.1.129, `/context` shows its visualization in-UI only; the ASCII viz no longer leaks into the conversation context (~1.6k tokens saved per call), so `/context` is safe to invoke freely.
- Pro/Max subscribers on Opus 4.6 / Sonnet 4.6: default effort was raised from `medium` to `high` in v2.1.117.
- Other models: Fixed budget up to 31,999 tokens

**Configuration methods**:
- Toggle: `Alt+T` / `Option+T`, or via `/config`
- View reasoning: `Ctrl+O` (verbose mode)
- Set effort: `/effort` command or `--effort` flag

**Custom budget**:
```bash
export MAX_THINKING_TOKENS=1024
```

**Effort level** (supported on the Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, and Sonnet 4.6 — not Haiku 4.5):
```bash
export CLAUDE_CODE_EFFORT_LEVEL=high   # low (○), medium (◐), high (●), xhigh (Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is medium on Opus 5.5 and later, high on Opus 5 and Opus 4.8
```

**CLI flag**:
```bash
claude --effort high "complex architectural review"
```

**Slash command**:
```
/effort high
```

> **Note:** The keyword "ultrathink" in prompts activates deep reasoning mode. Typed in the terminal (v2.1.311+), VS Code or a local session in the desktop app's Code tab (both v2.1.316+), it also runs that turn at `xhigh` effort on Opus 5.5 or later, Sonnet 5.5 or later, Haiku 5.5, and Fable 5.1 or later (the word turns rainbow when it can; typed while Claude works, it raises the rest of that turn). On Amazon Bedrock, Google Cloud's Agent Platform and a Claude apps gateway, raising the turn needs v2.1.347 or later; on other models, set the effort level instead ([model configuration docs](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)). `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316) turns the keyword off. Effort levels `low`, `medium`, `high`, and `max` are supported on the Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, and Sonnet 4.6 (Haiku 4.5 has none). `xhigh` is available on the Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, and Opus 4.7. The default effort is `medium` on Fable 5.2, Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5, `high` on Fable 5.1, Fable 5, Opus 5, Sonnet 5, Opus 4.8 (and Opus 4.6 / Sonnet 4.6) and `xhigh` on Opus 4.7. Claude Code saves the level you pick per model, so each model keeps its own; a level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over to Opus 5.6 or Sonnet 5.6 (v2.1.354, changelog). The `/effort` slider also has an **Ultracode** toggle (Tab, or `/effort ultracode [on|off]`), which is **not** a model effort level — it has Claude orchestrate dynamic workflows at whichever effort level the session runs at. Since v2.1.284 it no longer forces `xhigh` and stays on when you change the level; `--effort ultracode` and the Agent SDK's `effortLevel: "ultracode"` still set `xhigh`.

### Safety-Classifier Fallback on Opus 5

Separate from the [`fallbackModel` setting](#fallback-models-fallbackmodel) (which handles overload and unavailability), Claude Code applies a **category-based fallback** when a safety classifier flags a request. It requires Claude Code v2.1.219 or later.

- **Opus 5**: cybersecurity-flagged requests re-run on Opus 4.8. Biology-flagged requests end with a refusal instead, because Opus 5 runs its own biology classifiers with no fallback model. You get those refusals from the first flagged request.
- Workloads in offensive security or biology — penetration testing, Capture the Flag (CTF) exercises, and biology-adjacent codebases — trigger fallback frequently, often on the first request.

Why this matters here: if you run [security-review subagents](../04-subagents/README.md) or CTF/pentest work on Opus 5, expect silent re-runs on Opus 4.8 (different effort ceiling and context window) for cybersecurity prompts, and outright refusals for biology-adjacent ones. Pin a different model explicitly if that behavior gets in the way.

**Controlling the switch** — the `switchModelsOnFlag` setting (v2.1.170+, default `true`) decides whether the fallback happens silently. Set it to `false` and Claude Code pauses instead, letting you choose between switching models and editing the prompt. This pause is for the main conversation only: a subagent never pauses, so with **Ask each time** (`false`) a flagged subagent request fails instead of switching models (v2.1.318; earlier versions re-ran it on the fallback model). It appears in `/config` as **Switch models when a message is flagged**.

```json
{
  "switchModelsOnFlag": false
}
```

### Benefits of Extended Thinking

- **Deep reasoning**: Spend more time thinking about complex problems
- **Better architectural decisions**: Make informed choices with comprehensive evaluation
- **Consideration of edge cases**: Think through potential issues and scenarios
- **Thorough analysis**: Structured approach to complex problem-solving

### Example: Architectural Decision

```
User: ultrathink Should we use microservices or a monolith for our e-commerce platform?

Claude: Let me think through this architectural decision carefully...

<extended_thinking>
## Context Analysis
- Team size: 5 developers
- Expected traffic: 10k daily users initially
- Need to scale to 100k+ users
- Limited DevOps resources
- 6-month timeline to MVP

## Approach 1: Microservices
Pros:
+ Independent scaling
+ Technology flexibility
+ Team independence
+ Fault isolation

Cons:
- Operational complexity
- Network overhead
- Distributed tracing needed
- Requires DevOps expertise
- Slower initial development

## Approach 2: Monolith
Pros:
+ Simpler deployment
+ Faster initial development
+ Easier debugging
+ Lower operational overhead
+ Single codebase

Cons:
- Scaling challenges later
- All-or-nothing deployments
- Technology lock-in
- Potential for tight coupling

## Decision Factors
1. Team size (5 devs) → Favors monolith
2. DevOps resources (limited) → Favors monolith
3. Timeline (6 months) → Favors monolith
4. Future scale (100k users) → Achievable with monolith + caching
5. Complexity budget → Limited

## Recommendation
Start with a **modular monolith**:
- Single deployment unit
- Clear module boundaries
- Clean interfaces between modules
- Prepare for future extraction to microservices if needed

This gives you:
✓ Fast initial development
✓ Low operational complexity
✓ Option to extract services later
✓ Clear architecture

Migration path: When you reach 50k+ users or specific modules need independent scaling, extract those modules into microservices.
</extended_thinking>

**Recommendation**: Implement a modular monolith with clean module boundaries.

This approach balances your current constraints (team size, timeline, DevOps resources) with future scalability needs. You can migrate specific modules to microservices later when there's a clear business need.
```

### Extended Thinking Configuration

Extended thinking is controlled via environment variables, keyboard shortcuts, and CLI flags:

```bash
# Set thinking token budget
export MAX_THINKING_TOKENS=16000

# Set effort level (Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6): low (○), medium (◐), high (●), xhigh (Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is medium on Opus 5.5 and later, high on Opus 5 and Opus 4.8
export CLAUDE_CODE_EFFORT_LEVEL=high
```

Toggle during a session with `Alt+T` / `Option+T`, set effort with `/effort`, or configure via `/config`.

> **Lean system prompt (v2.1.154):** The lean system prompt is now the **default** for all models except Haiku 4.5, Sonnet 5, Opus 4.7, and earlier models in those families (Haiku 5.5, Sonnet 5.5 and later use it too), reducing baseline token overhead on Opus 5 and Opus 4.8.

---

## Auto Mode

Auto Mode is a permission mode that uses a background safety classifier to review each action before execution. It allows Claude to work autonomously while blocking dangerous operations. It's available on all plans, but requires an eligible model (Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model, on every provider; on Bedrock, Vertex, Foundry, and signed-in Claude apps gateway sessions, Opus 4.6 and Sonnet 4.6 need v2.1.328 or later and Haiku 5.5 needs v2.1.293 or later, see [Requirements](#requirements)). Behind a gateway at `ANTHROPIC_BASE_URL`, auto mode refuses a model whose gateway name contains "haiku", other than `claude-haiku-5-5`, as it refuses Haiku 4.5 (v2.1.323). On Team and Enterprise it is on by default — administrators can turn it off for the organization in managed settings.

### Requirements

Auto mode is available only when your account meets all of these requirements:

- **Plan**: all plans.
- **Organization**: on Team and Enterprise, auto mode is available by default. Administrators can turn it off for the organization by setting `permissions.disableAutoMode` to `"disable"` in managed settings.
- **Model**: Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model, on every provider. On Amazon Bedrock, Google Cloud's Agent Platform (Vertex AI), Microsoft Foundry, and signed-in Claude apps gateway sessions, Opus 4.6 and Sonnet 4.6 need v2.1.328 or later and Haiku 5.5 needs v2.1.293 or later ([permission modes docs](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)). Older models — Sonnet 4.5, Opus 4.5, Haiku 4.5, and claude-3 models — are not supported on any provider.
- **Provider**: available by default on the Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Amazon Bedrock, Google Cloud's Agent Platform (Vertex AI), Microsoft Foundry, and signed-in Claude apps gateway sessions. In v2.1.158 through v2.1.206, auto mode was off on all of these except the Anthropic API and Claude Platform on AWS until you set `CLAUDE_CODE_ENABLE_AUTO_MODE=1`; v2.1.207 removed the requirement. The variable is still accepted for compatibility and has no effect from v2.1.207 onward.
- **Classifier**: adds extra token cost, except on Enterprise plans and Claude API accounts, where v2.1.278+ runs the check server-side at no charge

> **Built-in check ending (v2.1.339, changelog)**: in sessions that connect to Anthropic directly or through a gateway and don't get the server-side check that replaces it, Claude Code now warns that auto mode's built-in safety check is ending; in sessions that connect to Anthropic directly or through a gateway, it also warns what will change for hooks that edit tool input once it ends. The docs now date the end of that fallback: from February 16, 2027, at 18:00 UTC, Claude Code no longer sends its own classifier requests, and auto mode needs [server-side classifier review](https://code.claude.com/docs/en/permission-modes#server-side-classifier-review) and Claude Code v2.1.345 or later. In sessions without the server's checks, such as a non-Claude model or a gateway that doesn't pass the checks through, you then approve the actions auto mode would check, or Claude Code denies them. To prepare, update to v2.1.345 or later and check that your sessions get the server's review ([When Claude Code's own classifier requests end](https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends)).

### Enabling Auto Mode

```bash
# Interactive sessions start in auto mode when no permission mode is configured (v2.1.284+)
# To pick it explicitly, for example when your settings default to another mode:
claude --permission-mode auto

# Or cycle to it with Shift+Tab in the REPL
```

> **v2.1.111 update**: Auto mode no longer requires the `--enable-auto-mode` flag. Max subscribers access it directly on Opus 4.7.

> **v2.1.158 update**: Auto mode became available on Bedrock, Vertex, and Foundry for Opus 4.7/4.8, gated behind `CLAUDE_CODE_ENABLE_AUTO_MODE=1`.
>
> **v2.1.207 update**: That opt-in requirement was removed. Auto mode is now available by default on Bedrock, Vertex AI, Microsoft Foundry, and signed-in Claude apps gateway sessions for Claude Sonnet 5, Opus 4.7, Opus 4.8, and Fable 5 (and Opus 5 from v2.1.219) — no flag or env var needed. Administrators can disable it with `disableAutoMode` in managed settings. `CLAUDE_CODE_ENABLE_AUTO_MODE` is still accepted for compatibility but has no effect from v2.1.207 onward.

Or set it as the default permission mode:

```bash
claude --permission-mode auto
```

Setting via config:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### How the Classifier Works

The background classifier evaluates each action using the following decision order:

1. **Allow/deny rules** -- Explicit permission rules are checked first
2. **Read-only/edits auto-approved** -- File reads and edits pass automatically
3. **Classifier** -- The background classifier reviews the action
4. **Fallback** -- Falls back to prompting after 3 consecutive or 20 total blocks

> **Broad allow rules are set aside in auto mode**: on entering auto mode, Claude Code drops allow rules that grant arbitrary code execution, such as blanket `Bash(*)`, wildcarded interpreters like `Bash(python*)`, shell rules that start with a wildcard, some wildcarded paths like `Bash($HOME/bin/*)`, package-manager run commands, and `Agent` and `Monitor` allow rules. Narrow rules like `Bash(npm test)` stay in effect, and the dropped rules come back when you leave auto mode. The changelog widens the list: v2.1.326 also ignores some wildcard shell rules, such as ones that name no program, and v2.1.327 rules that run any package, like `Bash(pnpm dlx *)`, plus path or version forms of rules it already ignored (`/usr/bin/npm run:*`). The safety check decides those commands instead.

> **Changes in v2.1.352 and v2.1.353 (changelog)**: auto mode now shows Claude the block rules from your settings (`permissions.deny`, `autoMode.soft_deny`, `autoMode.hard_deny`) on every provider, so Claude runs into them less often (v2.1.353). A recursive delete that the safety check flags is blocked even when an ask rule covers it; allow the retry from the block prompt, and the rule's own prompt then opens (v2.1.352).

### Default Blocked Actions

Auto mode blocks the following by default:

| Blocked Action | Example |
|----------------|---------|
| Pipe-to-shell installs | `curl \| bash` |
| Sending sensitive data externally | API keys, credentials over network |
| Production deploys | Deploy commands targeting production |
| Mass deletion | `rm -rf` on large directories |
| IAM changes | Permission and role modifications |
| Force push to main | `git push --force origin main` |

> **More decisions moved to the classifier (v2.1.218)**: The classifier also decides removals targeting the filesystem root or home directory, such as `rm -rf /` and `rm -rf ~`, including when the removal sits inside command or process substitution. Before v2.1.218, the plain forms prompted for approval instead, and the substitution forms prompted in v2.1.208 through v2.1.217. The background-`&` and suspicious-Windows-path checks likewise no longer open permission dialogs — the classifier judges them. Since v2.1.281, recognized critical-path removals such as these prompt again in auto mode, with a 2-minute countdown in the terminal and an immediate denial elsewhere; the classifier decides them only with `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1`.

### Default Allowed Actions

| Allowed Action | Example |
|----------------|---------|
| Local file operations | Read, write, edit project files |
| Declared dependency installs | `npm install`, `pip install` from manifest |
| Read-only HTTP | `curl` for fetching documentation |
| Pushing to current branch | `git push origin feature-branch` |

### Configuring Auto Mode

**Print default rules as JSON**:
```bash
claude auto-mode defaults
```

**Restore default auto-mode configuration** (v2.1.212), with a confirmation prompt (`--yes` to skip):
```bash
claude auto-mode reset
claude auto-mode reset --yes
```

**Configure trusted infrastructure** via the `autoMode.environment` managed setting for enterprise deployments. This allows administrators to define trusted CI/CD environments, deployment targets, and infrastructure patterns.

**Draft environment entries with `/auto-mode-setup`**: the guided command reads your project and recent sessions and proposes `autoMode.environment` (and sometimes rule) entries, which it writes to `~/.claude/settings.json` if you accept. Pro, Max, Ultra, and Team need v2.1.228+ (v2.1.233+ on native Windows); Enterprise and Claude Console API keys need v2.1.283+. Since v2.1.304 it also works on Bedrock, Vertex, Foundry, and with telemetry off.

#### Extending defaults with `"$defaults"` (v2.1.118)

Since v2.1.118, `autoMode.allow`, `autoMode.soft_deny`, and `autoMode.environment` accept a `"$defaults"` token that **appends** your rules to the built-in list instead of replacing it. Before v2.1.118, any user-defined array silently clobbered the built-ins. An array without `"$defaults"` still replaces that section's built-ins, except that since v2.1.316 an `allow` list without it keeps the built-in rule on scheduled-task prompts.

#### Unconditional blocks with `autoMode.hard_deny` (v2.1.136)

`autoMode.hard_deny` (v2.1.136+) is an array of classifier rules that block a class of actions **regardless of inferred user intent**. Use this for actions that must never run in auto mode — for example, `rm -rf` on root paths or `git push --force` on protected branches. Unlike `soft_deny`, hard-deny rules are not negotiable by the classifier.

```json
{
  "autoMode": {
    "hard_deny": ["Bash(rm -rf /:*)", "Bash(git push --force*)"]
  }
}
```

**Without `"$defaults"` (replaces that section's built-ins — the only behavior before v2.1.118):**

```json
{
  "autoMode": {
    "allow": ["Bash(gh pr list:*)"]
  }
}
```

**After (extends built-ins — v2.1.118+):**

```json
{
  "autoMode": {
    "allow": ["$defaults", "Bash(gh pr list:*)"],
    "soft_deny": ["$defaults", "Bash(kubectl delete:*)"],
    "environment": ["$defaults", "trusted-ci.internal"]
  }
}
```

Use `"$defaults"` to keep the shipped baseline rules while layering organization- or project-specific additions on top.

#### Classifying every shell command with `autoMode.classifyAllShell` (v2.1.193)

`autoMode.classifyAllShell` (boolean, v2.1.193+) routes **all** Bash/PowerShell commands through the auto-mode classifier. Enable it when you want the classifier to inspect every shell command in the session.

```json
{
  "autoMode": {
    "classifyAllShell": true
  }
}
```

The same release surfaces a **denial reason** when auto mode blocks an action — visible in the transcript, the denial toast, and the **Recently blocked** tab under `/permissions` (called Recently denied before v2.1.314) (v2.1.193+).

#### Built-in intent-based protection (v2.1.183)

Separate from user-configured `hard_deny`, auto mode blocks the following destructive commands by default unless you explicitly asked for them this session:

- `git reset --hard`, `git checkout -- .`, `git clean -fd`, `git stash drop`
- `git commit --amend` (when the commit wasn't made by the agent this session)
- `terraform destroy`, `pulumi destroy`, `cdk destroy` (unless you asked for the specific stack)

This is built-in default protection driven by inferred intent — you don't need to add these to `hard_deny` yourself.

### Fallback Behavior

When the classifier is uncertain, auto mode falls back to prompting the user:
- After **3 consecutive** classifier blocks
- After **20 total** classifier blocks in a session

This ensures the user always retains control when the classifier cannot confidently approve an action.

> **Allow a blocked action from its prompt (v2.1.347+)**: when Claude stops after auto mode blocks an action you meant, a `Blocked by auto mode` prompt lets you allow it so Claude retries. For a terminal command, press `Ctrl+X Y` to always allow it or `Ctrl+X O` to allow it once; since v2.1.348 commands with pipes or `&&` can be allowed for the session, and since v2.1.353 `Ctrl+X D` denies it and moves to the next prompt (changelog). The [keybindings docs](https://code.claude.com/docs/en/keybindings) list `Ctrl+X Y` and `Ctrl+X O` from v2.1.345. If you don't see the prompt, use the **Recently blocked** tab in `/permissions` ([Review denials](https://code.claude.com/docs/en/auto-mode-config#review-denials)).

### Seeding Auto-Mode-Equivalent Permissions

If you want a simpler approach without the background classifier, you can seed your `~/.claude/settings.json` with a conservative baseline of safe permission rules. The script starts with read-only and local-inspection rules, then lets you opt into edits, tests, local git writes, package installs, and GitHub write actions only when you want them.

**File:** `09-advanced-features/setup-auto-mode-permissions.py`

```bash
# Preview what would be added (no changes written)
python3 09-advanced-features/setup-auto-mode-permissions.py --dry-run

# Apply the conservative baseline
python3 09-advanced-features/setup-auto-mode-permissions.py

# Add more capability only when you need it
python3 09-advanced-features/setup-auto-mode-permissions.py --include-edits --include-tests
python3 09-advanced-features/setup-auto-mode-permissions.py --include-git-write --include-packages
```

The script adds rules across these categories:

| Category | Examples |
|----------|---------|
| Core read-only tools | `Read(*)`, `Grep(*)`, `Agent(*)`, `WebSearch(*)`, `WebFetch(*)` |
| Local inspection | `Bash(git status:*)`, `Bash(git log:*)`, `Bash(git diff:*)`, `Bash(cat:*)` |
| Optional edits | `Edit(*)` |
| Optional test/build | `Bash(pytest:*)`, `Bash(python3 -m pytest:*)`, `Bash(cargo test:*)` |
| Optional git writes | `Bash(git add:*)`, `Bash(git commit:*)`, `Bash(git checkout:*)`, `Bash(git switch:*)`, `Bash(git stash:*)`, `Bash(git tag:*)` |
| Package managers | `Bash(npm ci:*)`, `Bash(npm install:*)`, `Bash(pip install:*)`, `Bash(pip3 install:*)` |
| Build & test | `Bash(make:*)`, `Bash(pytest:*)`, `Bash(go test:*)` |
| Common shell | `Bash(ls:*)`, `Bash(cat:*)`, `Bash(wc:*)` |
| GitHub CLI | `Bash(gh pr view:*)`, `Bash(gh pr create:*)`, `Bash(gh issue list:*)` |

Dangerous operations (`rm -rf`, `sudo`, force push, `DROP TABLE`, `terraform destroy`, etc.) are intentionally excluded. The script is idempotent — running it twice won't duplicate rules.

---

## Background Tasks

Background tasks allow long-running operations to execute without blocking your conversation.

### What Are Background Tasks?

Background tasks run asynchronously while you continue working:
- Long test suites
- Build processes
- Database migrations
- Deployment scripts
- Analysis tools

**Basic Usage:**
```bash
User: Run tests in background

Claude: Started task bg-1234

/tasks    # View and manage background work (shells and subagents); stop a task from here
Ctrl+B    # Move a running Bash command or agent to the background
```

### Starting Background Tasks

```
User: Run the full test suite in the background

Claude: Starting tests in background (task-id: bg-1234)
You can continue working while tests run.

[You can continue the conversation]

User: Meanwhile, let's refactor the auth module

Claude: [Works on auth module while tests run in background]

[Later, when tests complete]

Claude: 📢 Background task bg-1234 completed:
✅ 245 tests passed
❌ 3 tests failed
View results: /tasks
```

### Managing Background Tasks

Run `/tasks` (alias `/bashes`) to list running shells and subagents, open one to see its output, or stop it. Since v2.1.319 an **Earlier in this session** row lists finished subagents, which you can reopen and message even after a restart. Since v2.1.321, for a command over 1,000 characters, background command notifications and `TaskStop` results show Claude only the start and end of the command, which saves context. There are no `/task` subcommands.

```text
User: /tasks

[Opens the background-work view: running shells and subagents,
 including subagents that have finished. Select one to see its
 output, or stop it from here.]
```

### Example: Parallel Development

```
User: Run the build in the background

Claude: Starting build... (task-id: bg-5001)

User: Also run the linter in background

Claude: Starting linter... (task-id: bg-5002)

User: While those run, let's implement the new API endpoint

Claude: [Implements API endpoint while build and linter run]

[10 minutes later]

Claude: 📢 Build completed successfully (bg-5001)
📢 Linter found 12 issues (bg-5002)

User: Show me the linter issues

Claude: [Shows linter output from bg-5002]
```

### Configuration

There is no `settings.json` block for background tasks. The feature is controlled by an environment variable:

```bash
# Turn off background Bash/subagent runs and Ctrl+B (MCP tasks and the Monitor tool still run in the background)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1
```

Concurrency is not a background-task setting either — how many agents run at once is governed by `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (default `64`, or `32` with 4 GB of memory or less, since v2.1.349; before that it could be as low as `20`).

Background Bash and PowerShell commands have a time limit only in unattended sessions (v2.1.288): in a `-p` run, an Agent SDK session, CI, or a cloud session, a command started with `run_in_background` stops after its `timeout` — 30 minutes by default (10 minutes in a `-p` run whose prompt you pass as text rather than with `--input-format stream-json`), at most 2 hours — and Claude is notified when one is stopped. Background commands in a terminal, desktop app, or VS Code session have no time limit (in v2.1.285–v2.1.287 the limit applied to every session). Since v2.1.349, on every provider, a command with a long `sleep` runs instead of being blocked and moves to the background at its timeout or when you send a message; when a background command hits the two-hour limit in a cloud, `-p` or Agent SDK session, or is stopped because memory runs low, Claude can restart it to keep waiting or resume the job (changelog).

---

## Monitor Tool (Event-Driven Streams)

> **New in v2.1.98**: The Monitor tool lets Claude watch a background command's stdout and react the moment a matching event appears — replacing polling loops and `sleep` for waiting on long-running processes.

Monitor attaches to any shell command that writes to stdout. Each stdout line from the command becomes a notification that wakes the session. Claude specifies the command; the harness streams output and delivers events as they fire. See the related [Background Tasks](#background-tasks) section for launching the underlying processes.

Monitor can also open a WebSocket and treat each incoming message as an event. Since v2.1.319 a deny rule on every Bash command (`Bash` or `Bash(*)`) refuses these watches, and under such an ask rule you're always asked — a Monitor allow rule, `bypassPermissions` mode or the auto mode classifier can't approve it for you. If a watch behind a proxy fails with `could not resolve <host>`, restart with `CLAUDE_CODE_PROXY_RESOLVES_HOSTS=1`.

> **Deadlines (v2.1.271)**: every Monitor watch now carries a deadline — at most 30 minutes, or 10 minutes in single-prompt `-p` runs. When the deadline passes, Claude is notified so it can re-arm the watch. There is no longer a way to arm a watch that never times out.

> **Availability (v2.1.310)**: on Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, or Microsoft Foundry, or with `DISABLE_TELEMETRY` or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` set, Monitor needs Claude Code v2.1.310 or later. On Windows it needs Git Bash.

> **Hooks (v2.1.314)**: hooks that match `Bash` now also run on the shell commands the Monitor tool starts — they can block or ask, but not approve or rewrite them — and a hook `if` condition such as `Monitor(tail *)` matches Monitor's commands the way `Bash(tail *)` matches Bash's.

### Why It Matters

Polling with `/loop` or `sleep` burns a full API round-trip every cycle, whether or not anything changed. Monitor stays silent until an event fires, consuming **zero tokens** while the command is quiet. When an event does occur, Claude reacts immediately — no delayed discovery waiting for the next poll tick. For anything that runs longer than a few minutes, this is both cheaper and faster than poll loops.

### Two Common Patterns

**Stream filters** watch continuous output from a long-running source. The command runs forever; every matching line is an event.

```bash
tail -f /var/log/app.log | grep --line-buffered "ERROR"
```

**Poll-and-emit filters** check a source periodically and only emit when something changes. Use this for APIs, databases, or anything without a native stream.

```bash
last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
while true; do
  gh api "repos/owner/repo/issues/123/comments?since=$last" || true
  last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  sleep 30
done
```

### Concrete Example

"Start my dev server and monitor it for errors." Claude launches the server as a background task, attaches a Monitor filter (`tail -F server.log | grep --line-buffered -E "ERROR|FATAL"`), and the session goes quiet. The moment an error line appears in the log, Claude wakes up, reads the error, and can react — restart the server, fix the bug, or surface it to you — without you having to check in.

> **Warning**: When piping into `grep`, **always** use `grep --line-buffered`. Without it, grep buffers stdout in 4KB chunks, which can delay events by minutes on low-traffic streams. This is the #1 way Monitor breaks in practice — if your filter seems silent when it shouldn't be, check for the `--line-buffered` flag first.

---

## Dynamic Workflows

> **New in v2.1.154**

Dynamic workflows let Claude orchestrate tens to hundreds of background [subagents](../04-subagents/README.md) **deterministically** — fan-out, pipelines, and parallel stages encoded in a script rather than left to the model's improvisation. Where a single agent holds one context window, a workflow decomposes a task across many agents and recombines their results.

As of v2.1.219, dynamic workflows default to a **medium size guideline (aim for fewer than 10 agents)** — or to **small** when you are signed in on a Pro plan, since v2.1.271. Pick another size — or unrestricted — via **Dynamic workflow size** in `/config`, or set the `workflowSizeGuideline` key in your settings file. The running-workflow status line shows the active size and points to `/config` for changing it.

### When to Use Them

- **Comprehensive coverage** — audit or review across many files/dimensions in parallel.
- **Confidence** — generate independent perspectives, then adversarially verify findings before committing.
- **Scale beyond one context** — large migrations, broad sweeps, or research that no single context can hold.

For a one-off task you already understand, a single agent (or a direct edit) is still the right tool — workflows pay off when the work fans out.

### Launching and Viewing

- **Launch**: ask Claude to create a workflow for the task (e.g. "run a workflow to review every file in `src/`"). Claude authors the orchestration script and runs it in the background.
- **View**: the `/workflows` command shows running and completed workflow runs with live progress. To resume a paused, stopped, or failed run, open it in `/workflows` and press `p`; agents that had finished don't run again. If the footer doesn't list `p`, ask Claude to relaunch the workflow with the same script. Claude Code refuses to resume a run until its agents have exited ([workflows docs](https://code.claude.com/docs/en/workflows#resume-after-a-pause)). Since v2.1.352, workflow agents continue from where they stopped after a usage-limit reset or when you resume, and since v2.1.353 workflows in cloud and Remote Control sessions continue by themselves after a restart (changelog).
- **`ultracode`**: turn it on with the Ultracode toggle in the `/effort` slider (Tab) or `/effort ultracode [on|off]` — Claude then orchestrates dynamic workflows by default, at whichever effort level the session runs at. Since v2.1.284 the toggle leaves the effort level unchanged (it used to force `xhigh`); `--effort ultracode` and the Agent SDK's `effortLevel: "ultracode"` still set `xhigh`. `/effort ultracode` lasts for the session; set the `ultracode` key in settings to start every session with it (`effortLevel` and `CLAUDE_CODE_EFFORT_LEVEL` don't accept `ultracode`). (As of v2.1.160 the trigger keyword is `ultracode`; the bare word "workflow" no longer triggers a run.)

Workflows build on the subagent model — see [Subagents](../04-subagents/README.md) for how individual agents are defined and scoped.

---

## Scheduled Tasks

Scheduled Tasks let you run prompts automatically on a recurring schedule or as one-time reminders. Tasks are session-scoped — they fire only while Claude Code is running. When you resume with `--resume` or `--continue`, Claude Code restores tasks that haven't expired, except one-shot tasks whose time has passed and a self-paced `/loop` (run `/loop` again to restart it). Available since v2.1.72+.

> **"Routines" are now "cloud scheduled tasks" (October 2026)**: Anthropic's docs renamed Routines, the cloud tasks you create with `/schedule` (alias `/routines`; see below), to **cloud scheduled tasks (formerly routines)**, and call the `/loop` and cron tasks on this page **session-scoped scheduled tasks**. The old name survives in the `claude.ai/code/routines` URL, the `/fire` API and the admin toggle **Scheduled tasks (Was Routines)**. Claude Code's own wording followed in v2.1.332 (changelog): `/schedule`, permission prompts and `/loop`'s cloud offer say "cloud scheduled task" instead of "routine" or "cloud schedule", and `/routines` still works.

### The `/loop` command

```bash
# Explicit interval
/loop 5m check if the deployment finished

# Natural language
/loop check build status every 30 minutes
```

Standard 5-field cron expressions are also supported for precise scheduling.

### One-time reminders

Set reminders that fire once at a specific time:

```
remind me at 3pm to push the release branch
in 45 minutes, run the integration tests
```

### Managing scheduled tasks

| Tool | Description |
|------|-------------|
| `CronCreate` | Create a new scheduled task |
| `CronList` | List all active scheduled tasks. Since v2.1.136, output also includes the qualifier(s) and the scheduled prompt body, so you can audit what each cron will run without opening it. |
| `CronDelete` | Remove a scheduled task |

**Limits and behavior**:
- Up to **50 scheduled tasks** per session
- Session-scoped — restored on `--resume`/`--continue` unless expired
- Recurring tasks auto-expire **30 days** after creation (7 days before v2.1.330; recurring tasks created with `CronCreate` on those versions keep that limit). They fire one final time, then delete themselves
- A self-paced `/loop` (no interval) can also stop when an iteration ends without Claude scheduling the next one; set `CLAUDE_CODE_LOOP_KEEPALIVE=1` to run one extra iteration, about 20 minutes later, when an interactive self-paced loop's second or later iteration ends with nothing scheduled
- Tasks only fire while Claude Code is running — no catch-up for missed fires

> **Skills that declare `allowed-tools` or hooks ask first (v2.1.325)**: the changelog adds that scheduled tasks and `/loop` now ask before running a skill that declares `allowed-tools` or hooks; add `Skill(name)` to `permissions.allow` to run it unattended. "Always allow" in Desktop, IDE and SDK hosts now offers a rule alone only when saving it would allow that command again, so a scheduled task that relied on one can now wait for you. The scheduled tasks docs don't list either change yet.

### Behavior details

| Aspect | Detail |
|--------|--------|
| **Recurring jitter** | Runs late by up to half the gap to the next run, at most 30 minutes; a `*/5 * * * *` task (what `/loop 5m` creates) isn't delayed and starts 15 seconds early |
| **One-shot jitter** | Up to 90 seconds early when scheduled for `:00` or `:30` |
| **Missed fires** | No catch-up — skipped if Claude Code was not running |
| **Persistence** | Restored on `--resume`/`--continue`, except expired tasks, past-due one-shot tasks, and a self-paced `/loop`; missed runs aren't caught up; choosing **Exit and stop tasks** when you exit between turns ends this session's tasks so they don't come back on resume (v2.1.329) |

### Cloud Scheduled Tasks

Use `/schedule` to create Cloud scheduled tasks that run on Anthropic infrastructure:

```
/schedule daily at 9am run the test suite and report failures
```

Cloud scheduled tasks persist across restarts and do not require Claude Code to be running locally. Each run starts in auto mode unless auto mode is unavailable, so a classifier approves or blocks actions; a run still stops and waits in its session for an answer when an ask rule matches or blocks reach auto mode's repeated-block thresholds. On Enterprise plans that use custom roles, you also need a role with the scheduled tasks permission.

### Disabling scheduled tasks

```bash
export CLAUDE_CODE_DISABLE_CRON=1
```

> **`/schedule` auto-disabled by API-key tiers (v2.1.139)**: Cloud `/schedule` is silently unavailable when any of `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper` is set — even if you are also logged in with claude.ai. The same condition disables [Remote Control](#disabling-remote-control-disableremotecontrol-v21128), claude.ai MCP connectors, and notification preferences. Unset the API key (or run on a Pro/Max/Ultra OAuth tier) to use `/schedule`. Local `CronCreate` is unaffected.

### Example: monitoring a deployment

```
/loop 5m check the deployment status of the staging environment.
        If the deploy succeeded, notify me and stop looping.
        If it failed, show the error logs.
```

> **Tip**: Scheduled tasks are session-scoped. For persistent automation that survives restarts, use CI/CD pipelines, GitHub Actions, or Desktop App scheduled tasks instead.

---

## Permission Modes

Permission modes control what actions Claude can take without explicit approval.

### Available Permission Modes

| Mode | Behavior |
|---|---|
| `manual` | Read files only; prompts for all other actions. Renamed from `default` in v2.1.200 — `default` is still accepted as an alias |
| `acceptEdits` | Read and edit files. The [permission modes docs](https://code.claude.com/docs/en/permission-modes#auto-approve-file-edits-with-acceptedits-mode) say it also auto-approves common filesystem commands (`mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, `sed`) and prompts for other commands; changelog v2.1.340 says it asks before every `mv`, and headless, background and scheduled runs in this mode need an allow rule such as `Bash(mv *)` |
| `plan` | Read files only (research mode, no edits) |
| `auto` | All actions with background safety classifier checks. Requires an eligible model (Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model, on every provider; on Bedrock, Agent Platform, Foundry and the Claude apps gateway, Opus 4.6 and Sonnet 4.6 need v2.1.328 or later) and provider — available on all plans, see [Auto Mode](#auto-mode) |
| `bypassPermissions` | All actions without prompts, except the actions no mode auto-approves, such as critical-path `rm` removals (dangerous) |
| `dontAsk` | Only pre-approved tools execute; all others denied |

> **Note**: The `default` permission mode was renamed to **Manual** in v2.1.200 (across the CLI, `--help`, VS Code, and JetBrains), and a grey ⏸ badge appears in the footer while it is active (v2.1.203). Both `--permission-mode manual` and `--permission-mode default` work, as do `"defaultMode": "manual"` and `"defaultMode": "default"` in settings. Note that the settings key is `permissions.defaultMode` — there is no `permissions.mode` key, so the examples below use the canonical spelling.

Cycle through modes with `Shift+Tab` in the CLI. Set a default with the `--permission-mode` flag or the `permissions.defaultMode` setting. When no permission mode is configured, interactive terminal and VS Code sessions start in auto mode on every plan and provider since v2.1.284 (v2.1.283 did this only on third-party providers such as Bedrock, Google Cloud's Agent Platform, and Foundry, or with telemetry off); `permissions.defaultMode` still overrides it. On Amazon Bedrock, that includes the terminal and VS Code sessions that v2.1.354 moved to Sonnet 5.6; to stop it, set `disableAutoMode` to `"disable"` (changelog). When the `--permission-mode` flag, a settings file, or this default selects `auto` but auto mode isn't available to the session, the session starts in Manual mode, which asks first; v2.1.323 fixed `--permission-mode auto` and a settings `defaultMode: auto` starting such a session in a mode that could allow more. Since v2.1.302, a `claude -p` or Agent SDK run with no permission mode set starts in Manual mode (config value `default`) and denies tool calls that need approval; pass `--permission-mode` (for example `auto` or `acceptEdits`) or `--allowedTools`.

> **Plan mode defers shell commands to the classifier (v2.1.218)**: When [auto mode](#auto-mode) is available and the `useAutoModeDuringPlan` setting is on — which it is by default — the classifier reviews shell commands during planning instead of prompting you. Approved commands run, and rejected ones are blocked. Plan mode still blocks file writes unconditionally. From February 16, 2027, in v2.1.348 or later, permission prompts can replace that review on cloud providers such as Bedrock, on a Claude apps gateway, when you turn off feature-flag fetching, and in VS Code with telemetry off; read-only commands and commands an allow rule approves still run without asking, and entering plan mode directly from auto mode isn't affected ([Permission prompts in plan mode](https://code.claude.com/docs/en/permission-modes#permission-prompts-in-plan-mode)). Since v2.1.347, plan mode also asks you more often before it plans when what you want is unclear (changelog).

As of v2.1.160, even `acceptEdits` prompts before writing shell-startup files (`.zshenv`, `.zlogin`, `.bash_login`, `~/.config/git/`) and code-executing build configs (`.npmrc`, `.yarnrc*`, `bunfig.toml`, `.bazelrc`, `.pre-commit-config.yaml`, `.devcontainer/`, …), which could otherwise lead to unintended command execution.

> **`--dangerously-skip-permissions` extended path coverage (v2.1.121, v2.1.126)**: The `--dangerously-skip-permissions` CLI flag (and equivalent `bypassPermissions` mode) now bypasses prompts for writes to a much broader allowlist — `.claude/skills/`, `.claude/agents/`, `.claude/commands/`, `.claude/`, `.git/`, `.vscode/`, and shell config files. Catastrophic removal commands (`rm -rf /`, etc.) still prompt in this mode — since v2.1.281 the terminal prompt waits 2 minutes, then denies the command with a rewrite hint so unattended sessions keep going, and since v2.1.309 the Desktop app and VS Code deny it at once with that hint unless a `PermissionRequest` hook allows it (`CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1` turns the terminal timeout off and makes the VS Code panel ask instead). Auto mode handles these critical-path removals the same way — a 2-minute prompt in the terminal, an immediate denial elsewhere — and sends them to the classifier only when that variable is set. Commands flagged `Dangerous rm operation not ruled out` (the shell may read them differently than they were parsed) get the same handling, and no `Bash(*)` allow rule, sandbox auto-allow, or `PreToolUse` `"allow"` approves them. Since v2.1.358, auto mode on Windows checks an `rm` in Git Bash whose target isn't written out, such as `cd out && rm -rf *`, instead of asking or refusing (changelog). Since v2.1.311, starting Claude Code with `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1` in the launch environment (ignored in a settings `env` block) lets these removals run with no prompt in `bypassPermissions` mode itself — not in plan mode, the VS Code panel, or Desktop, and not while a `PermissionRequest` hook, a deny or ask rule on Bash, Edit, or Read, or a `--permission-prompt-tool` applies. Since v2.1.304 a recursive `rm` of a mounted drive path such as `/Volumes/USB` or WSL's `/mnt/c/Users` gets the same treatment even with an `rm` allow rule; start Claude Code with `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1` to turn that prompt off (a settings `env` block is ignored). Treat the flag as a sharper tool than before; use it only in throwaway sandboxes.

> **Hard `rm` refusal (v2.1.347, changelog)**: on macOS, Linux and WSL, Claude Code now refuses to `rm` your home folder, the whole disk or a top-level system folder, even inside a script (not on self-hosted runners or with a temporary config folder). On Windows, since v2.1.348, it refuses an `rm` of your home folder typed directly in a Git Bash command. The check changes Claude's `PATH`: if Bazel 8 or earlier rebuilds as you and Claude take turns, set `--action_env=PATH=<your PATH>` and `--host_action_env=PATH=<your PATH>` in its config. The [critical paths docs](https://code.claude.com/docs/en/permission-modes#critical-paths) don't describe this refusal yet.

> **Windows shell detection (v2.1.120, v2.1.126)**: Git for Windows / Git Bash is no longer required. When Git Bash is absent, Claude Code uses PowerShell as the shell tool. From v2.1.126 PowerShell is the *primary* shell when the PowerShell tool is enabled, and detection covers PowerShell 7 installed via the Microsoft Store, MSI without PATH, or as a `.NET global tool`.

> **PowerShell tool enabled by default on Windows for Bedrock/Vertex/Foundry (v2.1.143)**: As of v2.1.143, the PowerShell tool is **enabled by default on Windows** for Bedrock, Vertex, and Foundry users. Claude Code invokes PowerShell with `-ExecutionPolicy Bypass` so scripts run even if the system policy is `Restricted`. To make Claude Code honor the system execution policy, set `CLAUDE_CODE_POWERSHELL_RESPECT_EXECUTION_POLICY=1`. To disable the PowerShell tool entirely, set `CLAUDE_CODE_USE_POWERSHELL_TOOL=0`.

### Activation Methods

**Keyboard shortcut**:
```bash
Shift + Tab  # Cycle default → acceptEdits → plan, then bypassPermissions/auto when available (dontAsk never appears in the cycle)
```

**Slash command**:
```bash
/plan                  # Enter plan mode
```

**CLI flag**:
```bash
claude --permission-mode plan
claude --permission-mode auto
```

**Setting**:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### Permission Mode Examples

#### Default Mode
Claude asks for confirmation on significant actions:

```
User: Fix the bug in auth.ts

Claude: I need to modify src/auth.ts to fix the bug.
The change will update the password validation logic.

Approve this change? (yes/no/show)
```

#### Plan Mode
Review implementation plan before execution:

```
User: /plan Implement user authentication system

Claude: I'll create a plan for implementing authentication.

## Implementation Plan
[Detailed plan with phases and steps]

Ready to proceed? (yes/no/modify)
```

#### Accept Edits Mode
Automatically accept file modifications:

```
User: acceptEdits
User: Fix the bug in auth.ts

Claude: [Makes changes without asking]
```

### Use Cases

**Code Review**:
```
User: claude --permission-mode plan
User: Review this PR and suggest improvements

Claude: [Reads code, provides feedback, but cannot modify]
```

**Pair Programming**:
```
User: claude --permission-mode default
User: Let's implement the feature together

Claude: [Asks for approval before each change]
```

**Automated Tasks**:
```
User: claude --permission-mode acceptEdits
User: Fix all linting issues in the codebase

Claude: [Auto-accepts file edits without asking]
```

---

## Headless Mode

Print mode (`claude -p`) allows Claude Code to run without interactive input, perfect for automation and CI/CD. This is the non-interactive mode, replacing the older `--headless` flag.

### What is Print Mode?

Print mode enables:
- Automated script execution
- CI/CD integration
- Batch processing
- Scheduled tasks

### Running in Print Mode (Non-Interactive)

```bash
# Run specific task
claude -p "Run all tests" --permission-mode auto

# Process piped content
cat error.log | claude -p "Analyze these errors"

# CI/CD integration (GitHub Actions)
- name: AI Code Review
  run: claude -p "Review PR"
```

Since v2.1.319, a `-p` run in auto mode whose actions were refused because no safety check was available exits with code 1 (text and JSON output) instead of 0.

### Additional Print Mode Usage Examples

```bash
# Run a specific task with output capture
claude -p "Run all tests and generate coverage report" --permission-mode auto

# With structured output
claude -p --output-format json "Analyze code quality"

# With input from stdin
echo "Analyze code quality" | claude -p "explain this"
```

### Example: CI/CD Integration

**GitHub Actions**:
```yaml
# .github/workflows/code-review.yml
name: AI Code Review

on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Install Claude Code
        run: npm install -g @anthropic-ai/claude-code

      - name: Run Claude Code Review
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          claude -p --output-format json \
            --max-turns 3 \
            "Review this PR for:
            - Code quality issues
            - Security vulnerabilities
            - Performance concerns
            - Test coverage
            Output results as JSON" > review.json

      - name: Post Review Comment
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const review = JSON.parse(fs.readFileSync('review.json', 'utf8'));
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: JSON.stringify(review, null, 2)
            });
```

### Print Mode Configuration

Print mode (`claude -p`) supports several flags for automation:

```bash
# Limit autonomous turns
claude -p --max-turns 5 "refactor this module"

# Structured JSON output
claude -p --output-format json "analyze this codebase"

# With schema validation
claude -p --json-schema '{"type":"object","properties":{"issues":{"type":"array"}}}' \
  "find bugs in this code"

# Disable session persistence
claude -p --no-session-persistence "one-off analysis"
```

### Safe Mode (troubleshooting)

`--safe-mode` (and the `CLAUDE_CODE_SAFE_MODE` environment variable, e.g. `CLAUDE_CODE_SAFE_MODE=1`) starts Claude Code with **all customizations disabled** — CLAUDE.md, plugins, skills, hooks, and MCP servers are all turned off.

```bash
# Launch with every customization disabled
claude --safe-mode

# Equivalent via environment variable
CLAUDE_CODE_SAFE_MODE=1 claude
```

It is a troubleshooting tool: when a custom config is causing problems, launch in safe mode to isolate whether the issue is in your setup or in Claude Code itself.

---

## Session Management

Manage multiple Claude Code sessions effectively.

### Session Management Commands

| Command | Description |
|---------|-------------|
| `/resume` | Resume a conversation by ID or name |
| `/rename` | Name the current session |
| `/fork [prompt]` | Copy the conversation into a new independent background session and keep working here (v2.1.212+) |
| `/subtask <task>` | Spawn a forked subagent that inherits the full conversation and reports its result back here (v2.1.212+) |
| `/branch [name]` | Switch into a copy of the conversation at this point, preserving the original |
| `claude -c` | Continue most recent conversation |
| `claude -r "session"` | Resume session by name or ID |

### Resuming Sessions

**Continue last conversation**:
```bash
claude -c
```

**Resume a named session**:
```bash
claude -r "auth-refactor" "finish this PR"
```

**Rename the current session** (inside the REPL):
```
/rename auth-refactor
```

> **v2.1.212 update**: Typing `/resume` (with no arguments) in the agent view now opens a picker of past sessions — including sessions removed from the visible list — and resumes the chosen one as a background session.

> **v2.1.304 update**: On Pro, Max, and Ultra plans, resuming a long inactive conversation that would use a noticeable share of your 5-hour usage limit shows a **Resume this conversation?** dialog: resume anyway, or start a new conversation (Claude can still look up the earlier one if you refer to it).

> **v2.1.354 update**: When you resume a conversation in a terminal while it's still open in the desktop app or another terminal, Claude Code shows a notice, because the two can't see each other's work (changelog).

### Forking and Branching Sessions

Three commands make copies of a conversation, and they differ in *where the copy runs*:

`/subtask <task>` spawns a forked subagent that inherits the full conversation and works on the task while you keep working — its own row in `claude agents`, with the result returned to your conversation when it finishes:

```
/subtask Investigate why the auth tests are flaky
```

`/fork [prompt]` copies the conversation into a new **background session** instead. The copy starts with everything up to now and runs independently — nothing comes back to this conversation:

```
/fork Try the OAuth approach end to end
```

To switch into a copy yourself rather than delegating at all, use `/branch [name]`, which preserves the original and lets you return to it with `/resume`:

```
/branch try-oauth-instead
```

> **Note**: `/fork` and `/subtask` swapped roles in **v2.1.212**. Just before that, `/fork` started a forked subagent — the behavior now carried by `/subtask`. When agent view is turned off, `/subtask` is unavailable and `/fork` retains the forked-subagent behavior.

Or fork from the CLI:
```bash
claude --resume auth-refactor --fork-session "try OAuth instead"
```

### Session Persistence

Sessions are automatically saved and can be resumed:

```bash
# Continue last conversation
claude -c

# Resume specific session by name or ID
claude -r "auth-refactor"

# Resume and fork for experimentation
claude --resume auth-refactor --fork-session "alternative approach"
```

### Usage-Limit Auto-Continue (v2.1.234)

As of **v2.1.234**, a session blocked on a claude.ai usage limit auto-continues once that limit resets — no manual re-prompt needed. Toggle this from `/config` under "Continue automatically at usage limit."

### Session Recap (v2.1.108)

When you return to a session after being away, Claude can show a brief recap of what was accomplished. This is on by default for every plan and provider; turn it off from `/config` → **Session recap**.

> **OTEL telemetry — re-enable feedback survey (v2.1.136+)**: Organizations capturing OpenTelemetry data can re-enable Anthropic's session-quality survey by setting `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL=1`. The survey is off by default in OTEL deployments because it was previously redirected away from telemetry pipelines.

> **OTEL telemetry — `assistant_response` log event (v2.1.193+)**: Claude Code emits a `claude_code.assistant_response` OpenTelemetry log event carrying the model's response text, letting OTEL pipelines capture what Claude said alongside the existing tool/event telemetry.

> **OTEL telemetry — cache and GenAI attributes (v2.1.300)**: `api_request` events add `cache_creation_5m_tokens`/`cache_creation_1h_tokens`, and spans carry GenAI semantic-convention attributes such as `gen_ai.provider.name`.

> **OTEL telemetry — `tool_decision` attributes (v2.1.301)**: `tool_decision` events add `classifier_verdict` and `permission_mode`.

> **OTEL telemetry — `safety_event` (v2.1.307; no longer sent since v2.1.312)**: a `claude_code.safety_event` log event fired for each tool call that a permission rule, auto mode, a safety check, a hook, or the sandbox refused, prompted for, or sent back, with `category`, `decision` (`accept`/`reject`/`sent_back`) and `decision_source` attributes. It carries no command text, file paths, or host names. Per the v2.1.312 changelog, Claude Code no longer sends this event, although the monitoring docs still list it.

> **OTEL telemetry — join attributes (v2.1.310)**: `tool_decision` and `tool_result` events add `request_id`, to join a call to its API response, and subagent events carry `parent_agent_id`.

> **OTEL telemetry — plan and provider attributes (v2.1.317)**: metrics, events and spans now carry `anthropic.plan`, `anthropic.seat_type`, `anthropic.provider` and `anthropic.custom_base_url`.

**Control recap behavior:**

```bash
/recap                                 # manually trigger a recap
/config                                # toggle auto-recap on/off
```

Or via environment variable:
```bash
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=0 claude   # disable recap
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=1 claude   # force enable recap
```

---

## Cross-Session Messaging

> **Added in v2.1.224**, extended through v2.1.239. Available on **macOS, Linux, and (since v2.1.239) Windows**.

Sessions used to be islands. Cross-session messaging lets one Claude Code session talk to
another — including sessions on your other machines and your cloud sessions — so you can
hand a question to the session that already has the right context loaded instead of
re-explaining it.

### Discovering Sessions

`ListAgents` lists everything you can address: subagents you spawned, other local sessions
on this machine, your cloud sessions, and (when Remote Control is connected) sessions on
your other machines. Each row is labeled by kind, and since v2.1.229 rows also carry
`offline` and `cloud` labels so you can tell a reachable session from a dormant one.

The **name in each row is the address** — that is what you send to.

### Sending a Message

`SendMessage` takes the target and the message:

```text
SendMessage({ to: "<session name>", message: "What did you conclude about the retry logic?" })
```

Since v2.1.232, a bare name is enough — you no longer need to append a disambiguating ref
unless two rows genuinely share the same name.

### Waiting for a Session to Go Idle (`notify_when_idle`, v2.1.236)

When the session you are messaging is mid-task, you usually want to know when it finishes
rather than poll it. `SendMessage` takes a `notify_when_idle` input for exactly that:

```text
SendMessage({
  to: "auth-refactor",
  message: "ping me when the migration finishes",
  notify_when_idle: true
})
```

It is **opt-in and one-shot** — the target session sends a single notice the next time it
goes idle, and then the subscription is done. There is no polling loop and no repeated
notification if the session goes busy and idle again.

Two related v2.1.239 changes: `ListAgents` now also reports **the session's own name** (so
a session can tell others how to address it) alongside its live teammates, and cross-session
messaging became available on **Windows**.

### `@`-Mention Shorthand (v2.1.232)

Instead of calling the tool explicitly, you can `@`-mention a session directly in your
prompt to reach it:

```text
@auth-refactor did the migration tests pass?
```

### Controlling What Arrives: `crossSessionInbound`

Inbound messages are governed by the `crossSessionInbound` setting (v2.1.224+):

| Value | Behavior |
|---|---|
| `"accept"` | Inbound messages are delivered to Claude in this session |
| `"hold"` | You see a notice that a message arrived; it is not delivered |
| `"refuse"` | Inbound messages are dropped |

The values form a ladder — `accept < hold < refuse` — and **project and local settings
apply only when they are stricter** than the user-scope value. A project can tighten
inbound delivery, never loosen it. Since v2.1.232 the setting also has a `/config` row,
"Messages from your other sessions."

### Reach and Limits

- Local sessions on the same machine, plus your cloud sessions.
- Remote Control sessions on your other machines, addressable by name (v2.1.225).
- A cloud session **receives** your message but cannot message a local session back yet —
  read its answer in its own transcript.
- macOS and Linux from v2.1.224; Windows since v2.1.239.

---

## Interactive Features

### Keyboard Shortcuts

Claude Code supports keyboard shortcuts for efficiency. Here's the complete reference from official docs:

| Shortcut | Description |
|----------|-------------|
| `Ctrl+C` | Cancel current input/generation |
| `Ctrl+D` | Exit Claude Code |
| `Ctrl+G` | Edit plan in external editor |
| `Ctrl+L` | Redraw the screen (repaint only — the double-press `/clear` shortcut was removed in v2.1.238) |
| `Ctrl+O` | Toggle verbose output (view reasoning) |
| `Ctrl+R` | Reverse search history. Defaults to **all prompts across all projects** (v2.1.129+); press `Ctrl+S` inside the picker to narrow to the current project. Earlier versions defaulted to project-only. |
| `Ctrl+T` | Toggle task list view |
| `Ctrl+B` | Background running tasks |
| `Esc+Esc` | Rewind code/conversation |
| `Shift+Tab` / `Alt+M` | Toggle permission modes |
| `Option+P` / `Alt+P` | Switch model |
| `Option+T` / `Alt+T` | Toggle extended thinking |
| `Option+O` / `Alt+O` | Toggle fast mode (`/fast`) |
| `Ctrl+X` `Ctrl+K` | Stop all background subagents |
| `Ctrl+Enter` (or `Ctrl+X` `Ctrl+S`) | Send now — send every queued message at once. Since v2.1.281, running tools and subagents move to the background instead of the turn being cancelled. Sent and queued messages stay gray until the model receives them (v2.1.275) |
| `Ctrl+S` | Stash the current prompt; press again to restore it |
| `Ctrl+_` | Undo the last edit to the prompt input |
| `:` | Type `:` at the start of a word to open emoji shortcode completion, e.g. `:heart:` (v2.1.217+) |

**Line Editing (standard readline shortcuts):**

| Shortcut | Action |
|----------|--------|
| `Ctrl + A` | Move to line start |
| `Ctrl + E` | Move to line end |
| `Ctrl + K` | Cut to end of line |
| `Ctrl + U` | Cut to start of line |
| `Ctrl + W` | Delete word backward |
| `Ctrl + Y` | Paste (yank) |
| `Tab` | Autocomplete |
| `↑ / ↓` | Command history |

### Accessibility

Screen reader mode (v2.1.208+) switches the CLI to a plain-text rendering mode designed for screen readers. Enable it with the CLI flag, an environment variable, or the `axScreenReader` key in your user settings (`~/.claude/settings.json`), managed settings, or a file passed with `--settings` — since v2.1.305 Claude Code ignores the key, and `CLAUDE_AX_*` variables in an `env` block, in project and local settings:

```bash
claude --ax-screen-reader
```

```bash
export CLAUDE_AX_SCREEN_READER=1
```

```json
{
  "axScreenReader": true
}
```

### Customizing keybindings

Create custom keyboard shortcuts by running `/keybindings`, which opens `~/.claude/keybindings.json` for editing (v2.1.18+).

**Configuration format**:

```json
{
  "$schema": "https://www.schemastore.org/claude-code-keybindings.json",
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "ctrl+e": "chat:externalEditor",
        "ctrl+u": null,
        "ctrl+k ctrl+s": "chat:stash"
      }
    },
    {
      "context": "Confirmation",
      "bindings": {
        "ctrl+a": "confirmation:yes"
      }
    }
  ]
}
```

Set a binding to `null` to unbind a default shortcut.

### Available contexts

Keybindings are scoped to specific UI contexts:

| Context | Key Actions |
|---------|-------------|
| **Chat** | `submit`, `cancel`, `cycleMode`, `modelPicker`, `thinkingToggle`, `undo`, `externalEditor`, `stash`, `imagePaste` |
| **Confirmation** | `yes`, `no`, `previous`, `next`, `nextField`, `cycleMode`, `toggleExplanation` |
| **Global** | `interrupt`, `exit`, `toggleTodos`, `toggleTranscript` |
| **Autocomplete** | `accept`, `dismiss`, `next`, `previous` |
| **HistorySearch** | `search`, `previous`, `next` |
| **Settings** | Context-specific settings navigation |
| **Tabs** | Tab switching and management |
| **Help** | Help panel navigation |

There are 18 contexts total including `Transcript`, `Task`, `ThemePicker`, `Attachments`, `Footer`, `MessageSelector`, `DiffDialog`, `ModelPicker`, and `Select`.

### Chord support

Keybindings support chord sequences (multi-key combinations):

```
"ctrl+k ctrl+s"   → Two-key sequence: press ctrl+k, then ctrl+s
"ctrl+shift+p"    → Simultaneous modifier keys
```

**Keystroke syntax**:
- **Modifiers**: `ctrl` (or `control`), `alt` (or `opt`, `option`, `meta`), `shift`, and `cmd` (or `command`, `super`, `win`) — `cmd` is a separate modifier, not an alias of `meta`, and is only detected in terminals that report the Super key
- **Uppercase implies Shift**: `K` is equivalent to `shift+k`
- **Special keys**: `escape`, `enter`, `return`, `tab`, `space`, `backspace`, `delete`, arrow keys

### Reserved and conflicting keys

| Key | Status | Notes |
|-----|--------|-------|
| `Ctrl+C` | Reserved | Cannot be rebound (interrupt) |
| `Ctrl+D` | Reserved | Cannot be rebound (exit) |
| `Ctrl+B` | Terminal conflict | tmux prefix key |
| `Ctrl+A` | Terminal conflict | GNU Screen prefix key |
| `Ctrl+Z` | Terminal conflict | Process suspend |

> **Tip**: If a shortcut does not work, check for conflicts with your terminal emulator or multiplexer.

### Tab Completion

Claude Code provides intelligent tab completion:

```
User: /rew<TAB>
→ /rewind

User: /plu<TAB>
→ /plugin

User: /plugin <TAB>
→ /plugin install
→ /plugin enable
→ /plugin disable
```

### Command History

Access previous commands:

```
User: <↑>  # Previous command
User: <↓>  # Next command
User: Ctrl+R  # Search history

(reverse-i-search)`test': run all tests
```

### Multi-line Input

For complex queries, start a new line with `\` + Enter, Option+Enter (macOS), Shift+Enter, or Ctrl+J. There is no `\end` terminator — press Enter to send:

```bash
User: Long complex prompt \
spanning multiple lines
```

**Example:**

```
User: Implement a user authentication system \
with the following requirements: \
- JWT tokens \
- Email verification \
- Password reset \
- 2FA support

Claude: [Processes the multi-line request]
```

### Inline Editing

Edit commands before sending:

```
User: Deploy to prodcution<Backspace><Backspace>uction

[Edit in-place before sending]
```

### Vim Mode

Enable Vi/Vim keybindings for text editing:

**Activation**:
- Enable via `/config` (toggle "Editor / Vim mode") or in `~/.claude/settings.json` under `editorMode: "vim"`. The standalone `/vim` slash command was removed (see [issue #43370](https://github.com/anthropics/claude-code/issues/43370)); vim mode is now configuration-driven.
- Mode switching with `Esc` for NORMAL, `i/a/o` for INSERT, `v` for VISUAL, `V` for VISUAL-LINE (v2.1.118+)

**Navigation keys**:
- `h` / `l` - Move left/right
- `j` / `k` - Move down/up
- `w` / `b` / `e` - Move by word
- `0` / `$` - Move to line start/end
- `gg` / `G` - Jump to start/end of text
- `%` - Jump to the matching bracket; combine with `d`, `c`, `y` (v2.1.301)

**Text objects**:
- `iw` / `aw` - Inner/around word
- `i"` / `a"` - Inner/around quoted string
- `i(` / `a(` - Inner/around parentheses

**Visual modes (v2.1.118+)**:

| Key | Mode | Behavior |
|-----|------|----------|
| `v` | Visual | Character-wise selection with visual feedback; extend with motion keys |
| `V` | Visual-line | Line-wise selection; always selects whole lines |
| `y` | Yank | Copy the current visual selection |
| `d` / `x` | Delete | Delete the current visual selection |
| `c` | Change | Delete selection and enter INSERT mode |
| `Esc` | Exit | Return to NORMAL mode |

Visual selections are highlighted in the input field so you can see exactly what will be yanked, deleted, or changed before you commit the operator.

### Bash Mode

Execute shell commands directly with `!` prefix:

```bash
! npm test
! git status
! cat src/index.js
```

Use this for quick command execution without switching contexts.

**Since v2.1.193:** bash mode (`!`) has live file-path autocomplete, so paths complete as you type your shell command without leaving the prompt.

**Since v2.1.186:** the output of a `!` command is now automatically sent to Claude, which responds to it. To keep the previous behavior where the output is only added to context without a response, set `"respondToBashCommands": false` in `settings.json`.

---

## Output Styles

Output styles change **how** Claude responds, not what it knows. They modify the system prompt to set role, tone, and default response format. Reach for one when you keep re-prompting for the same voice every turn, or when you want Claude acting as something other than a software engineer.

For instructions about your project or codebase, use [CLAUDE.md](../02-memory/) instead — that is a different mechanism with different tradeoffs.

### Built-in styles

| Style | Behavior |
|-------|----------|
| **Default** | The standard system prompt, tuned for completing software engineering tasks efficiently |
| **Proactive** | Claude executes immediately and makes reasonable assumptions instead of pausing for routine decisions. Stronger autonomous-execution guidance than auto mode, but it does **not** change your permission mode — you still see permission prompts |
| **Explanatory** | Adds educational "Insights" between steps, explaining implementation choices and codebase patterns |
| **Learning** | Collaborative learn-by-doing. Claude shares insights *and* leaves `TODO(human)` markers for you to implement small, strategic pieces yourself |
| **Concise** (v2.1.237) | Claude leads with the result and skips preamble and narration. Thoroughness is unchanged — only the framing around the answer is dropped. Select it in `/config` → Output style, or set `"outputStyle": "Concise"` |

### Selecting a style

Run `/config` and choose **Output style**, or run `/output-style <style>` to switch directly — with no argument it lists the available styles and marks the current one. Either way the selection is saved to `.claude/settings.local.json`. To set it without the menu, edit the setting directly:

```json
{
  "outputStyle": "Explanatory"
}
```

> **Note**: The standalone `/output-style` command was deprecated in v2.1.73 and removed in v2.1.91, but it **returned in v2.1.269** and is live in v2.1.278. It works in headless and Remote Control sessions. `/config` and the `outputStyle` setting still work too.

Since v2.1.251, switching styles mid-session takes effect on your next message; Claude Code delivers the new style's instructions as a message in the conversation. Earlier versions applied the new style only after `/clear` or in a new session. In the terminal, style files are read at startup, so restart Claude Code after creating or editing one.

### Custom output styles

A custom style is a Markdown file with frontmatter, saved at one of three levels:

- User: `~/.claude/output-styles/`
- Project: `.claude/output-styles/`
- Managed policy: `.claude/output-styles/` inside the managed settings directory

Project styles load from every `.claude/output-styles/` between the working directory and the repo root. As of v2.1.178, when nested directories define the same style name, the one closest to the working directory wins.

```markdown
---
name: Diagrams first
description: Lead every explanation with a diagram
keep-coding-instructions: true
---

When explaining code, architecture, or data flow, start with a Mermaid diagram
showing the structure, then explain in prose.
```

| Frontmatter | Purpose | Default |
|-------------|---------|---------|
| `name` | Style name, if not the file name | Inherits from file name |
| `description` | Shown in the `/config` picker | None |
| `keep-coding-instructions` | Keep Claude Code's built-in software engineering instructions | `false` |
| `force-for-plugin` | Plugin styles only: apply automatically whenever the plugin is enabled, overriding the user's `outputStyle` | `false` |

**Set `keep-coding-instructions: true`** when you are changing how Claude communicates but still want it coding the same way. Leave it out when Claude is not doing software engineering at all — a writing assistant or data analyst.

### Scope and cost

Output styles apply to the **main conversation only**. A subagent runs its own system prompt, so styles do not change how subagents respond; a fork is the exception, since it inherits the parent's full system prompt.

Adding instructions increases input tokens, though prompt caching absorbs most of that after the first request. Explanatory and Learning produce longer responses by design, which increases output tokens.

### How it compares

| Feature | How it works | Use it when |
|---------|--------------|-------------|
| Output styles | Modifies the system prompt | You want a different role, tone, or format every turn |
| [CLAUDE.md](../02-memory/) | Adds a user message after the system prompt | Claude should always know your project conventions |
| `--append-system-prompt` | Appends to the system prompt without removing anything | A one-off addition for a single invocation |
| [Subagents](../04-subagents/) | Runs with its own system prompt, model, and tools | You want a separately scoped helper |
| [Skills](../03-skills/) | Loads task-specific instructions when invoked | You have a reusable workflow |

---

## Status Line

The status line is a custom command whose output renders at the bottom of the session. Configure it with `/statusline`, or set it directly:

```json
{
  "statusLine": {
    "type": "command",
    "command": "~/.claude/statusline.sh",
    "padding": 0
  }
}
```

`padding` defaults to `0`. Claude Code pipes a JSON object to the command on stdin, so the script decides what to display.

### Available input fields

| Group | Fields |
|-------|--------|
| Session | `session_id`, `session_name`, `prompt_id`, `transcript_path`, `cwd`, `version` |
| Model | `model.id`, `output_style.name`, `effort.level`, `fast_mode`, `thinking.enabled` |
| Agent | `agent.name`, `vim.mode` |
| Cost | `cost.total_cost_usd`, `cost.total_duration_ms`, `cost.total_api_duration_ms`, `cost.total_lines_added` |
| Context | `context_window.context_window_size`, `.current_usage`, `.remaining_percentage`, `.total_input_tokens`, `.used_percentage` |
| Limits | `rate_limits.five_hour.used_percentage`, `.resets_at` |
| Repo | `pr.number`, `pr.review_state`, `workspace.project_dir`, `workspace.added_dirs`, `workspace.git_worktree`, `workspace.repo.host` |
| Worktree | `worktree.name`, `.branch`, `.path`, `.original_branch`, `.original_cwd` |

> **`used_percentage` counts against the auto-compact window (v2.1.336)**: in a local session, `context_window.used_percentage` is `total_input_tokens` as a percentage of your auto-compact window, or of `context_window_size` when auto-compact is off, and `remaining_percentage` is `100` minus it. The changelog adds that this matches `/context`. To track the model's full context window, compute `total_input_tokens * 100 / context_window_size`. Before v2.1.336, `used_percentage` was a percentage of `context_window_size`.

### Example

```bash
#!/bin/bash
# ~/.claude/statusline.sh — model, context usage, and cost
input=$(cat)
model=$(echo "$input" | jq -r '.model.id')
used=$(echo "$input" | jq -r '.context_window.used_percentage')
cost=$(echo "$input" | jq -r '.cost.total_cost_usd')
printf '%s | ctx %.0f%% | $%.2f' "$model" "$used" "$cost"
```

> **Note**: `statusLine` requires workspace trust. Status-line scripts also receive `COLUMNS` and `LINES` in their environment (v2.1.153+) so they can size output to the terminal.

---

## TUI Mode (Fullscreen)

> **New in v2.1.110**

TUI (Text User Interface) mode renders Claude Code in fullscreen with flicker-free output — ideal for terminal multiplexers like tmux or iTerm2 split panes.

### Enabling TUI Mode

Switch renderers with the `/tui` command, or set `CLAUDE_CODE_NO_FLICKER=1` before launching:

```bash
/tui fullscreen               # switch to fullscreen from within a session
/tui classic                  # switch back to the classic renderer (v2.1.327+; /tui default also works)
CLAUDE_CODE_NO_FLICKER=1 claude  # start directly in fullscreen
```

### Configuration

| Setting | Description | Default |
|---------|-------------|---------|
| `autoScrollEnabled` | Auto-scroll to latest message | `true` |
| `wheelScrollAccelerationEnabled` | Speed up mouse-wheel scrolling when you spin the wheel fast; `false` keeps a constant rate per notch (v2.1.174+). The [settings reference](https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled) gives the default as `true`; changelog v2.1.352 says acceleration is now off by default in Terminal.app, Ghostty and Rex, and `true` turns it back on | `true` (see note) |

Disable auto-scroll via `/config` or `settings.json`:

```json
{
  "autoScrollEnabled": false
}
```

In fullscreen, `Shift+Left` at an empty prompt shows a cursor in the conversation to select text from, and `Ctrl+]` opens the link under it (v2.1.348+, [keybindings](https://code.claude.com/docs/en/keybindings#scroll-actions)). Since v2.1.353, except on third-party providers, fullscreen also shows image thumbnails in Ghostty and kitty (`CLAUDE_CODE_IMAGE_THUMBNAILS=0` turns them off), dims the transcript behind dialogs such as `/model` (`CLAUDE_CODE_DIM_BEHIND_DIALOGS=0`), and shows invisible characters as `U+` codes, which copied text includes (`CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS=0`) (changelog). Since v2.1.354, also except on third-party providers, iTerm2 3.7.9 and later shows the thumbnails too, but not in tmux, and the mouse scrolls wide tables and code blocks sideways (`CLAUDE_CODE_HORIZONTAL_SCROLL=0` wraps them instead) (changelog).

### Focus View

The `/focus` command toggles focus view — a distraction-free display showing only the most relevant output. `Ctrl+O` now toggles between normal and verbose transcript only (focus view is `/focus`).

---

## Voice Dictation

Voice Dictation provides push-to-talk voice input for Claude Code, allowing you to speak your prompts instead of typing them.

### Activating Voice Dictation

```
/voice
```

### Features

| Feature | Description |
|---------|-------------|
| **Push-to-talk** | Hold a key to record, release to send |
| **20 languages** | Speech-to-text supports 20 languages |
| **Custom keybinding** | Configure the push-to-talk key via `/keybindings` |
| **Account requirement** | Requires a Claude.ai account for STT processing |

### Configuration

Customize the push-to-talk keybinding in your keybindings file (`/keybindings`). Voice dictation uses your Claude.ai account for speech-to-text processing.

---

## Channels

Channels is a Research Preview feature that pushes events from external services into a running Claude Code session via MCP servers. Sources include Telegram, Discord, iMessage, and arbitrary webhooks, allowing Claude to react to real-time notifications without polling.

> **Auth (v2.1.128+)**: `--channels` now works with both Pro/Max/Ultra OAuth **and** API-key (console) authentication. Earlier releases required OAuth.

### Subscribing to Channels

```bash
# Subscribe to a channel plugin at startup
claude --channels plugin:telegram@claude-plugins-official

# Subscribe to multiple sources (space-separated)
claude --channels plugin:discord@claude-plugins-official plugin:telegram@claude-plugins-official
```

### Supported Integrations

| Integration | Description |
|-------------|-------------|
| **Discord** | Receive and respond to Discord messages in your session |
| **Telegram** | Receive and respond to Telegram messages in your session |
| **iMessage** | Receive iMessage notifications in your session |
| **Webhooks** | Receive events from arbitrary webhook sources |

### Configuration

Configure channels with the `--channels` flag at startup. For enterprise deployments, use the managed setting to control which channel plugins are permitted:

```json
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "discord" },
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

The `allowedChannelPlugins` managed setting controls which channel plugins are permitted across the organization. It replaces the Anthropic-maintained allowlist and requires `channelsEnabled: true`.

### How It Works

1. MCP servers act as channel plugins that connect to external services
2. Incoming messages and events are pushed into the active Claude Code session
3. Claude can read and respond to messages within the session context
4. Channel plugins must be on the Anthropic-maintained allowlist, or on your organization's `allowedChannelPlugins` list when an admin sets one
5. No polling required — events are pushed in real time

---

## Chrome Integration

Chrome Integration connects Claude Code to your Chrome or Microsoft Edge browser for live web automation and debugging. This is a beta feature available since v2.0.73+ (requires Claude in Chrome extension v1.0.36+).

### Enabling Chrome Integration

**At startup**:

```bash
claude --chrome      # Enable Chrome connection
claude --no-chrome   # Disable Chrome connection
```

**Within a session**:

```
/chrome
```

Select "Enabled by default" to activate Chrome Integration for all future sessions. Claude Code shares your browser's login state, so it can interact with authenticated web apps.

> **Note**: Since v2.1.290, a project's settings files can't turn Chrome integration on — use `--chrome`, `/chrome`, or your user settings.

### Capabilities

| Capability | Description |
|------------|-------------|
| **Live debugging** | Read console logs, inspect DOM elements, debug JavaScript in real time |
| **Design verification** | Compare rendered pages against design mockups |
| **Form validation** | Test form submissions, input validation, and error handling |
| **Web app testing** | Interact with authenticated apps (Gmail, Google Docs, Notion, etc.) |
| **Data extraction** | Scrape and process content from web pages |
| **Session recording** | Record browser interactions as GIF files |

### Site-level permissions

The Chrome extension manages per-site access. Grant or revoke access for specific sites at any time through the extension popup. Claude Code only interacts with sites you have explicitly allowed.

### How it works

Claude Code controls the browser in a visible window — you can watch actions happen in real time. When the browser encounters a login page or CAPTCHA, Claude pauses and waits for you to handle it manually before continuing.

### Known limitations

- **Browser support**: Chrome and Edge; Claude Code also connects in other Chromium-based browsers such as Brave, Arc, Vivaldi, and Opera
- **WSL**: Not available in Windows Subsystem for Linux
- **Third-party providers**: Not supported with Bedrock, Vertex, or Foundry API providers
- **Service worker idle**: The Chrome extension service worker may go idle during extended sessions

> **Tip**: Chrome Integration is a beta feature. Browser support may expand in future releases.

---

## Remote Control

Remote Control lets you continue a locally running Claude Code session from your phone, tablet, or any browser. Your local session keeps running on your machine — nothing moves to the cloud. Available on Pro, Max, Ultra, Team, and Enterprise plans (v2.1.51+). If Enterprise custom roles govern your access, you need a role with both the cloud sessions permission and the **Claude Code remote control** permission.

Remote Control is **no longer a research preview** — the label was dropped in week 34 of 2026. Any machine running `claude remote-control` now shows up as a **device card** in the Code tab of the Claude app, so you can start a session on that machine straight from your phone rather than having to start one on the machine first and then connect to it.

### Starting Remote Control

**From the CLI**:

```bash
# Start with default session name
claude remote-control

# Start with a custom name
claude remote-control --name "Auth Refactor"
```

**From within a session**:

```
/remote-control
/rename Auth Refactor
```

> **Session name or first message?** The [Remote Control docs](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) say an argument to `/remote-control` sets the session title, as in `/remote-control My Project`, and that you run `/remote-control` again to disconnect; changelog v2.1.347 says `/remote-control <message>` turns Remote Control on and sends the message to Claude, that you name the session with `/rename`, and that `/remote-control off` turns Remote Control off.

**Available flags**:

| Flag | Description |
|------|-------------|
| `--name "title"` | Custom session title for easy identification |
| `--verbose` | Show detailed connection logs |
| `--settings <file>` | Apply a settings file to every session the server starts (v2.1.321). If the file changes, no new session starts until you restart `claude remote-control`. Put it after `remote-control`: a `--settings` placed before the verb makes Remote Control refuse to start |

> **Note (v2.1.300)**: `claude remote-control` no longer accepts `--sandbox` or `--no-sandbox` (they never had an effect; passing either now exits with an error). To sandbox Remote Control sessions, set `sandbox.enabled` in a settings file.

> **Exit status and share links (v2.1.325)**: the changelog adds that `claude remote-control` now exits with status 4 when it stops by itself (single-session runs still exit 0) and 69 when it can't register, so a service manager can start it again; the Remote Control docs don't list these codes yet. If the connected session has a share link, or Claude Code can't check for one, `/resume` and `/teleport` disconnect Remote Control when either opens another conversation, which people with the link would otherwise see; run `/remote-control` to connect the new conversation. The Remote Control docs date the share-link check to v2.1.324; the changelog lists it in v2.1.325.

### Connecting to a session

Three ways to connect from another device:

1. **Session URL** — Printed to the terminal when the session starts; open in any browser
2. **QR code** — Press `spacebar` after starting to display a scannable QR code
3. **Find by name** — Browse your sessions at claude.ai/code or in the Claude mobile app (iOS/Android)

At claude.ai/code (v2.1.345): in most new cloud and Remote Control sessions, a running subagent's panel has its own message box; Remote Control needs Claude Code v2.1.339 or later (changelog). In sessions where fast mode is available, the model menu has a **Fast mode** switch, which requires the session to run v2.1.340 or later. In server mode or the Desktop app, use that switch instead of `/fast on`, and check the cost first, since it applies right away ([Remote Control limitations](https://code.claude.com/docs/en/remote-control#limitations)).

### Security

- **No inbound ports** opened on your machine
- **Outbound HTTPS only** over TLS
- **Scoped credentials** — multiple short-lived, narrowly scoped tokens
- **Session isolation** — each remote session is independent

### Remote Control vs Claude Code on the web

| Aspect | Remote Control | Claude Code on Web |
|--------|---------------|-------------------|
| **Execution** | Runs on your machine | Runs on Anthropic cloud |
| **Local tools** | Full access to local MCP servers, files, and CLI | No local dependencies |
| **Use case** | Continue local work from another device | Start fresh from any browser |

### Limitations

- One remote session per interactive Claude Code process — server mode (`claude remote-control`) serves several at once (`--capacity`, default 32)
- Terminal must stay open on the host machine
- If the network is unreachable, server mode exits after ~10 minutes; an interactive session keeps retrying and reconnects when the network returns
- A session stays in the folder it was started in; a connected client can't move it to another folder (v2.1.321)

### Use cases

- Control Claude Code from a mobile device or tablet while away from your desk
- Use the richer claude.ai UI while maintaining local tool execution
- Quick code reviews on the go with your full local development environment

### Push Notifications (v2.1.110)

When Remote Control is active and "Push when Claude decides" is enabled in `/config`, Claude can send mobile push notifications to your phone — for example, when a long task completes or needs your input.

To enable:
1. Activate Remote Control: `/remote-control` or `claude --rc`
2. Open `/config` and enable **Push when Claude decides**

Push notifications require a Claude subscription and the Claude mobile app.

### Disabling Remote Control (`disableRemoteControl`, v2.1.128+)

Admins on Team or Enterprise plans can block Remote Control entirely with the `disableRemoteControl` setting. When `true`, both `claude remote-control` and `/remote-control` refuse to start.

```json
{
  "disableRemoteControl": true
}
```

Put it in **managed/policy** settings (e.g., `/Library/Application Support/ClaudeCode/managed-settings.json` on macOS) for per-device enforcement. Since v2.1.339, a `true` from any settings scope applies even when a higher scope sets `false`, so to get Remote Control back where it's now off, remove `disableRemoteControl: true` from your settings files (settings reference; changelog). Useful when local-only execution must be enforced organization-wide.

> **Auto-connect asks first (v2.1.339)**: when the auto-connect default that applies to you is on, Claude Code asks in a terminal session before it turns Remote Control on. An admin who sets `remoteControlAtStartup` to `true` in an MDM policy or a `managed-settings.json` file still turns it on, even for developers who chose off. Set only in server-managed settings, it leaves auto-connect off for developers who chose off and asks those who haven't chosen (Remote Control docs).

> **When Remote Control is auto-disabled by API-key tiers (v2.1.139)**: Remote Control is **silently disabled** whenever any of these are set, even if you are simultaneously logged in with claude.ai:
>
> - `ANTHROPIC_API_KEY`
> - `ANTHROPIC_AUTH_TOKEN`
> - `apiKeyHelper` (settings.json)
>
> The same condition disables [`/schedule`](#scheduled-tasks), claude.ai MCP connectors, and notification preferences — all four claude.ai-bridged surfaces are gated on the OAuth login being the active credential. Unset the API key (or run on a Pro/Max/Ultra OAuth tier) to use these features.

---

## Web Sessions

Web Sessions allow you to run Claude Code directly in the browser at claude.ai/code, or create web sessions from the CLI.

### Creating a Web Session

```bash
# Create a new web session from the CLI
claude --cloud "implement the new API endpoints"   # --remote is a deprecated alias
```

This starts a Claude Code session on claude.ai that you can access from any browser.

### Resuming Web Sessions Locally

If you started a session on the web and want to continue it locally:

```bash
# Resume a web session in the local terminal — opens a picker of your web sessions
claude --teleport
```

Or from within an interactive REPL:

```text
/teleport
```

`/tp` is an alias for `/teleport`. Both require a claude.ai subscription. Cloud sessions
show a `/teleport` hint explaining how to continue locally (v2.1.223). If the cloud session was compacted, only the summary comes over — the earlier messages it summarized aren't copied to your terminal (Claude Code warns about this since v2.1.311). If `claude --teleport` prints `was not checked out`, stop any commands Claude is still running in your checkout, then run the git commands it prints in your own terminal; since v2.1.330 it prints them instead of running them in some setups, and with `-p` it exits 1 until you switch (changelog).

> **Changelog-sourced**: the v2.1.223 changelog shows an argument form,
> `claude --teleport <session id>`, that jumps straight to a known session. The CLI
> reference documents only the bare picker form, so prefer `claude --teleport` unless
> you already have a session ID in hand.

### Use Cases

- Start work on one machine and continue on another
- Share a session URL with team members
- Use the web UI for visual diff review, then switch to terminal for execution

---

## Desktop App

The Claude Code Desktop App provides a standalone application with visual diff review, parallel sessions, and integrated connectors. Available for macOS and Windows, with a Linux beta (Pro, Max, Ultra, Team, and Enterprise plans).

### Installation

Download from [claude.ai](https://claude.ai) for your platform:
- **macOS**: Universal build (Apple Silicon and Intel)
- **Windows**: x64 and ARM64 installers available
- **Linux** (beta): install with apt; see [Claude Desktop on Linux](https://code.claude.com/docs/en/desktop-linux)

See the [Desktop Quickstart](https://code.claude.com/docs/en/desktop-quickstart) for setup instructions.

### Handing off from CLI

Transfer your current CLI session to the Desktop App:

```
/desktop
```

`/desktop`, and `claude --desktop` from your shell, work on macOS, Windows, and Linux outside WSL. With a Claude subscription, `/desktop` saves your session, opens it in the app, and exits. With a Claude Console account or an API key, it asks what to open in the app, such as a copy of your session or a new session; both commands then need v2.1.347 or later (or v2.1.339 or later with feature-flag fetching on) and aren't available through an LLM gateway. Windows on Arm64 needs v2.1.334+, and Linux needs v2.1.335+ and a graphical desktop; on Linux they aren't available in Docker, over SSH, or in a background session. Neither works on a third-party provider, such as Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry, or in a Claude apps gateway session ([desktop docs](https://code.claude.com/docs/en/desktop#coming-from-the-cli)).

### Core features

| Feature | Description |
|---------|-------------|
| **Diff view** | File-by-file visual review with inline comments; Claude reads comments and revises |
| **App preview** | Auto-starts dev servers with an embedded browser for live verification |
| **PR monitoring** | **Auto-fix** has Claude fix failing CI checks and review comments; **Merge when ready** turns on GitHub auto-merge (squash in local sessions unless the base branch uses a merge queue). Both are in the **⋮** menu of the pull request in the session's **Changes** card |
| **Parallel sessions** | Multiple sessions in the sidebar; turn on the **Worktree** button under the prompt box to give a session its own Git worktree (off by default) |
| **Scheduled tasks** | Recurring tasks (hourly, daily, weekdays, weekly) that run while the app is open |
| **Rich rendering** | Code, markdown, and diagram rendering with syntax highlighting; GitHub-Flavored-Markdown task-list checkboxes (`- [ ]` / `- [x]`) render as checkboxes (v2.1.149+) |

### App preview configuration

Configure dev server behavior in `.claude/launch.json`:

```json
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 3000
    }
  ]
}
```

### Connectors

Connect external services for richer context:

| Connector | Capability |
|-----------|------------|
| **GitHub** | PR monitoring, issue tracking, code review |
| **Slack** | Notifications, channel context |
| **Linear** | Issue tracking, sprint management |
| **Notion** | Documentation, knowledge base access |
| **Asana** | Task management, project tracking |
| **Calendar** | Schedule awareness, meeting context |

> **Note**: Connectors are not available for remote (cloud) sessions.

### Remote and SSH sessions

- **Remote sessions**: Run on Anthropic cloud infrastructure; continue even when the app is closed. Accessible from claude.ai/code or the Claude mobile app
- **SSH sessions**: Connect to remote machines over SSH with full access to the remote filesystem and tools. Claude Code must be installed on the remote machine

### Permission modes in Desktop

The Desktop App supports the same permission modes as the CLI:

| Mode | Behavior |
|------|----------|
| **Manual** (default) | Review and approve every edit and command |
| **Accept edits** | File edits auto-approved; commands require manual approval |
| **Plan** | Review approach before any changes are made |
| **Auto** | Runs without routine prompts; a background classifier checks actions first |
| **Bypass permissions** | Automatic execution (sandbox-only, admin-controlled) |

### Enterprise features

- **Admin console**: Control Code tab access and permission settings for the organization
- **MDM deployment**: Deploy via MDM on macOS or MSIX on Windows
- **SSO integration**: Require single sign-on for organization members
- **Managed settings**: Centrally manage team configuration and model availability

---

## Task List

The Task List feature provides persistent task tracking that survives context compactions (when the conversation history is trimmed to fit the context window).

### Toggling the Task List

Press `Ctrl+T` to toggle the task list view on or off during a session.

### Persistent Tasks

Tasks persist across context compactions, ensuring that long-running work items are not lost when the conversation context is trimmed. This is particularly useful for complex, multi-step implementations.

### Named Task Directories

Use the `CLAUDE_CODE_TASK_LIST_ID` environment variable to create named task directories shared across sessions:

```bash
export CLAUDE_CODE_TASK_LIST_ID=my-project-sprint-3
```

This allows multiple sessions to share the same task list, making it useful for team workflows or multi-session projects.

---

## Prompt Suggestions

Prompt Suggestions display grayed-out example commands based on your git history and current conversation context.

### How It Works

- Suggestions appear as grayed-out text below your input prompt
- Press `Tab` or `Right arrow` to place the suggestion in the prompt input, then `Enter` to submit
- Start typing to dismiss it
- Suggestions are context-aware, drawing from git history and conversation state
- **VS Code (v2.1.325)**: after Claude replies, the extension panel can show a suggested next prompt as gray italic text in the empty prompt box. Press `Tab` to turn it into editable text, then send it; pressing `Enter` before you accept it doesn't send the suggestion. Each suggestion uses a short background request that counts toward your plan's usage limits or API costs

### Disabling Prompt Suggestions

```bash
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
```

Or set `promptSuggestionEnabled` to `false` in a settings file, or turn off **Prompt suggestions** in `/config`. In VS Code, set it in `~/.claude/settings.json`: new conversations stop showing suggestions, and open ones do after you run **Developer: Reload Window**. `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` takes precedence over the setting, so if you set it to `true`, change it to `false` where you set it.

---

## Git Worktrees

Git Worktrees allow you to start Claude Code in an isolated worktree, enabling parallel work on different branches without stashing or switching.

### Starting in a Worktree

```bash
# Start Claude Code in an isolated worktree
claude --worktree
# or
claude -w
```

### Worktree Location

Worktrees are created at:
```
<repo>/.claude/worktrees/<name>
```

### Sparse Checkout for Monorepos

Use the `worktree.sparsePaths` setting to perform sparse-checkout in monorepos, reducing disk usage and clone time:

```json
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-package", "shared/"]
  }
}
```

Include `.claude` so each worktree also gets the repository's `.claude/settings.json` and `.claude/rules/`.

### Base Branch Reference (`worktree.baseRef`)

**`worktree.baseRef`** (added v2.1.133) — controls whether `claude --worktree` branches from `origin/<default>` or local `HEAD`.

- `"fresh"` (default) — branch from `origin/<default-branch>`, ignoring local unpushed commits. **This reverts the behavior introduced in v2.1.128**, so users who relied on local-HEAD branching after v2.1.128 must opt back in.
- `"head"` — branch from local `HEAD`, preserving unpushed commits.

Set in `~/.claude/settings.json`:

```json
{ "worktree": { "baseRef": "head" } }
```

### Background-Session Isolation (`worktree.bgIsolation`)

**`worktree.bgIsolation`** (added v2.1.143) — controls whether background sessions (e.g., from `/bg`, `claude --bg`, or the Agent View) get their own worktree or edit the foreground working copy directly.

- *(default)* — background sessions create an isolated worktree under `<repo>/.claude/worktrees/`, the same way `--worktree` does.
- `"none"` — background sessions edit the current working copy directly. Use this when worktrees are impractical (e.g., heavy native-build artifacts) or when a background agent must coordinate edits with the foreground session.

```json
{ "worktree": { "bgIsolation": "none" } }
```

Trade-off: `"none"` removes the safety net of worktree isolation — concurrent edits from background and foreground sessions can produce merge conflicts in the live working copy.

### Worktree Tools and Hooks

| Item | Description |
|------|-------------|
| `EnterWorktree` | Tool to enter a worktree; as of v2.1.157 it can switch between Claude-managed worktrees mid-session |
| `ExitWorktree` | Tool to exit and clean up the current worktree |
| `WorktreeCreate` | Hook event fired when a worktree is created. Have the hook print the real path: Claude Code refuses a path that passes through a symlink below the repository root, and since v2.1.325 `EnterWorktree` does too |
| `WorktreeRemove` | Hook event fired when a worktree is removed |

As of v2.1.157, worktrees managed by Claude are left unlocked when the agent finishes, so `git worktree remove`/`prune` can clean them up. For non-interactive runs with `-p`, the [worktree docs](https://code.claude.com/docs/en/worktrees#clean-up-worktrees) say Claude doesn't clean up their worktrees, and Claude Code leaves the lock it took on each one at creation in place until a later session's stale-lock sweep releases it.

> **Isolated worktrees refuse some git commands (v2.1.325)**: the changelog adds that an isolated worktree session or agent is now refused `git bisect run`, `git maintenance register|start` and `scalar`'s set-up commands, and is told what still works. The worktree docs don't list this yet.

### Auto-Cleanup

When you exit an interactive worktree session and the worktree has no changes, Claude removes it and its branch automatically (a named session asks first). If it has changes or new commits, or another branch with new commits is checked out in it (since v2.1.304), Claude asks whether to keep or remove it. Non-interactive `-p` runs leave their worktrees in place.

### Use Cases

- Work on a feature branch while keeping main branch untouched
- Run tests in isolation without affecting the working directory
- Try experimental changes in a disposable environment
- Sparse-checkout specific packages in monorepos for faster startup

---

## Sandboxing

Sandboxing provides OS-level filesystem and network isolation for Bash commands executed by Claude Code. This is complementary to permission rules and provides an additional security layer.

### Enabling Sandboxing

**Slash command** (pick auto-allow or regular permissions on its **Mode** tab; saves your choice to `.claude/settings.local.json` for this project):
```text
/sandbox
```

**Settings file** (all projects): set `"sandbox": { "enabled": true }` in `~/.claude/settings.json`.

**Per session**, without writing a settings file:
```bash
claude --settings '{"sandbox": {"enabled": true}}'
```

> There is no `claude --sandbox` / `--no-sandbox` flag. Since v2.1.300, passing them to `claude remote-control` exits with an error.

> **Turning the sandbox on no longer skips prompts (since v2.1.324 per the settings reference; the changelog lists it in v2.1.325)**: `sandbox.autoAllowBashIfSandboxed` now defaults to `false`, so sandboxed Bash commands go through the regular permission flow, and your allow rules and permission mode decide. The `/sandbox` **Mode** tab calls this regular permissions mode; the settings-file and per-session examples above start in it. To run sandboxed commands without a permission prompt (auto-allow mode), also set `"autoAllowBashIfSandboxed": true` in the `sandbox` block, for example `claude --settings '{"sandbox": {"enabled": true, "autoAllowBashIfSandboxed": true}}'`. In managed settings, add it to the `sandbox` block of your highest-ranked managed source.
>
> Auto-allow still has limits: commands that can't run in the sandbox go through the regular permission flow; `deny` rules and content-scoped `ask` rules such as `Bash(git push *)` still apply, though a bare `Bash` ask rule is skipped for sandboxed commands, except in plan mode and, since v2.1.345, auto mode; since v2.1.345, some commands that name a path under a `Read` or `Edit` deny rule can still ask or be blocked, even when the path is in the `allowRead` list; `rm` or `rmdir` aimed at a critical path goes through the regular permission flow; Monitor tool commands aren't approved automatically; and `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` turns auto-allow off. Some sandboxed commands, such as `FOO=bar npm test`, `make CC=clang` or `eval "ls"`, also go through the regular permission flow, where your allow rules and permission mode decide. In plan mode, auto-allow doesn't widen approvals. [Commands auto-allow can still ask about](https://code.claude.com/docs/en/sandbox-reference#commands-auto-allow-can-still-ask-about) has the full list.
>
> **Auto-allow and auto mode (v2.1.345)**: auto-allow is a sandbox mode, and auto mode is a permission mode. Since v2.1.345, auto-allow doesn't approve commands in auto mode: the classifier checks sandboxed Bash commands like any other, and a bare `Bash` ask rule applies to every Bash command. If every command prompts you in auto mode, remove that rule or narrow it to specific commands, such as `Bash(git push *)`. On earlier versions, commands that auto-allow approved could skip the classifier ([How permissions interact with sandboxing](https://code.claude.com/docs/en/permissions#how-permissions-interact-with-sandboxing)).

### Configuration Settings

| Setting | Description |
|---------|-------------|
| `sandbox.enabled` | Enable or disable sandboxing |
| `sandbox.failIfUnavailable` | Refuse to start when the sandbox can't, instead of running unsandboxed — except in an Anthropic-hosted environment, where the session can start anyway (settings reference). Claude Code on the web, cloud scheduled tasks and Cowork cloud sessions start despite it (v2.1.325): the hosted container has no command sandbox. Without this key, when the sandbox fails to start, Claude Code refuses the command Claude tried to run, turns sandboxing off with `Sandboxing is disabled for the rest of this session`, and runs Claude's later commands in that session unsandboxed ([sandbox troubleshooting](https://code.claude.com/docs/en/sandbox-troubleshooting#sandbox-is-enabled-but-failed-to-initialize)); restart Claude Code to retry the sandbox |
| `sandbox.autoAllowBashIfSandboxed` | Run sandboxed Bash commands without a permission prompt (auto-allow mode). Default `false` since v2.1.324 per the settings reference (the changelog lists it in v2.1.325), so sandboxed commands go through your allow rules and permission mode; see the note above for what still prompts with `true`. Since v2.1.345 it doesn't approve commands in auto mode. Since v2.1.353, Claude Code asks for your approval when a gateway's managed settings turn it on (changelog). |
| `sandbox.filesystem.allowWrite` | Paths allowed for write access |
| `sandbox.filesystem.allowRead` | Paths allowed for read access |
| `sandbox.filesystem.denyRead` | Paths denied for read access |
| `sandbox.filesystem.ask` | (v2.1.354) Paths you approve before sandboxed commands use them: when a blocked command's error names the path, you see a permission prompt after Claude finishes responding. An entry is a path, or an object with `path` and an optional `access: "write"` (blocks only writes), `reason` (text for the prompt), or `yesLasts: "session"` (removes the choice to save your approval for later sessions). `reason` is ignored in project and local settings, and `claude -p` blocks the path without a prompt ([settings reference](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)) |
| `sandbox.network.allowedDomains` | Domains Bash-launched processes are allowed to reach (supports `*.` wildcard) |
| `sandbox.network.deniedDomains` | Domains to block even when `allowedDomains` wildcard would otherwise permit them (v2.1.113+) |
| `sandbox.network.strictAllowlist` | (v2.1.219) Deny non-allowlisted hosts for sandboxed commands without prompting |
| `sandbox.network.allowLocalPorts` | (v2.1.352, macOS) Let sandboxed commands connect to specific localhost ports (changelog-sourced; the settings reference doesn't list it yet) |
| `sandbox.enableWeakerNetworkIsolation` | Enable weaker network isolation on macOS |
| `sandbox.bwrapPath` | (v2.1.133+, Linux/WSL) Path to the `bubblewrap` binary. Managed settings only; use an absolute path, since Claude Code drops a relative one. Default: unset, so Claude Code finds `bwrap` on `PATH` ([settings reference](https://code.claude.com/docs/en/settings-reference#sandbox-bwrappath)); changelog v2.1.346 says the sandbox on Linux now starts your system's `bwrap` even if others come first on `PATH`, and this managed setting picks another. |
| `sandbox.socatPath` | (v2.1.133+, Linux/WSL) Path to the `socat` binary. Managed settings only; use an absolute path, since Claude Code drops a relative one. Default: unset, so Claude Code finds `socat` on `PATH` ([settings reference](https://code.claude.com/docs/en/settings-reference#sandbox-socatpath)); changelog v2.1.346 says the sandbox on Linux now starts your system's `socat` even if others come first on `PATH`, and this managed setting picks another. |
| `sandbox.credentials` | (v2.1.187+) Block sandboxed commands from reading credential files and secret environment variables. Since v2.1.341, Claude Code also hides common credential locations by default; the `preset` key controls that list (see [Credentials Hidden by Default](#credentials-hidden-by-default-v21341)). |
| `sandbox.allowAppleEvents` | (v2.1.181+, macOS) Opt in to let sandboxed commands send Apple Events. |
| `sandbox.filesystem.disabled` | (v2.1.216+) Skip filesystem isolation entirely while keeping network isolation enforced — useful when file sandboxing breaks tooling but network egress control must stay active. Only honored from user settings, managed settings, or `--settings`; project settings can't set it. |
| `sandbox.excludedCommands` | Command patterns in `Bash(...)` rule syntax, such as `"docker compose *"`, that run outside the sandbox and go through the regular permission flow — but only when your entries cover every command in the Bash call (a `docker compose *` entry alone leaves `npm ci && docker compose build` sandboxed), and some shapes, such as `sudo`, `cd`, a redirection, or a heredoc, stay sandboxed even then (v2.1.314 corrected the setting's description). Since v2.1.309, while the sandbox is enabled but can't run, they ask before writing to the sandbox's write-list paths |
| `sandbox.allowNestedUserNamespaces` | (v2.1.305+, Linux/WSL2) Let sandboxed commands create user namespaces (Chromium/Electron sandboxes, nested bubblewrap, `unshare`). This turns off a security boundary; honored only from user or managed settings or `--settings`. For rootless Podman, use `excludedCommands` instead |
| `sandbox.allowManagedExcludedCommandsOnly` | (v2.1.345, managed settings) With it, only admins can exclude commands from the sandbox (changelog-sourced; the settings reference doesn't list it yet) |
| `sandbox.allowNewRepositories` | (v2.1.346+, macOS; user or managed settings) Let sandboxed commands clone or create a Git repository in a new folder up to two levels inside your working directory, such as `lib` or `vendor/lib`; a path that starts with a dot, such as `.build/lib`, stays blocked. Turning it on weakens the sandbox. Default `false`, where a sandboxed `git clone` into a new folder in your working directory can fail with `Operation not permitted` |

**Linux/WSL binary paths** (v2.1.133+) — in managed settings, point Claude Code at non-standard install locations:

```json
{
  "sandbox": {
    "bwrapPath": "/opt/bubblewrap/bin/bwrap",
    "socatPath": "/opt/socat/bin/socat"
  }
}
```

> **When the sandbox can't start (Linux and WSL, v2.1.341)**: Claude Code now says why (changelog). Type `/status` to see a **Sandbox not running** line with the reason (v2.1.327+). When a program the sandbox needs is missing, `/sandbox` shows only its **Dependencies** tab, which marks the missing programs and can also report Ubuntu's AppArmor restriction on bubblewrap; install them or fix the restriction, then restart Claude Code.

> **Sandbox changes in v2.1.345 and v2.1.346 (changelog)**: on macOS and Linux, the sandbox keeps Claude Code's own program read-only, so if your project installs Claude Code or the Agent SDK, run `npm ci` or update that package outside the sandbox (v2.1.346). The sandbox also looks for `@anthropic-ai/sandbox-runtime` on your `PATH`; if Java tools lose the network, reinstall it with `--prefix ~/.npm-global` (v2.1.345).

> **Sandbox changes in v2.1.349–v2.1.353 (changelog)**: on macOS and Linux, sandboxed sessions run your shell startup files in an empty folder, so project-only aliases and functions don't load (in Claude Desktop, set variables with `env` in settings), and `$PWD` in a double-quoted alias is that empty folder — use single quotes for the current folder (v2.1.349). If your shell reads a startup file such as `.zshenv` for every command, a Bash command that sets a variable asks before it runs outside the sandbox, or is refused in `claude -p` (v2.1.349). `allowRead` and `allowWrite` paths that end in a space now open only that exact name, so remove stray spaces (v2.1.349). `/background` asks first when a running sandboxed command would lose its network access (v2.1.353).

Example of `deniedDomains` overriding a broad wildcard (v2.1.113+):

```json
{
  "sandbox": {
    "network": {
      "allowedDomains": ["*.example.com"],
      "deniedDomains": ["evil.example.com"]
    }
  }
}
```

The wildcard lets everything on `example.com` through, but `deniedDomains` still blocks the specifically-named host.

> **Note** (v2.1.243): the sandboxed Bash tool's permission prompt **no longer lists the allowed network hosts**. Claude simply attempts the request, and you approve each new host as it comes up — so do not expect the prompt to show you the allowlist up front. The same release also stopped dropping network-violation details when the blocked command happens to exit `0`, so a silent-looking success now still reports what was blocked.

> **Approving a blocked site (v2.1.349–v2.1.354)**: the [sandbox docs](https://code.claude.com/docs/en/sandbox-reference#hosts-outside-your-allowed-domains) say that in Manual and `acceptEdits` modes you're asked about a host you haven't allowed, and the **Network request outside of sandbox** prompt's **Yes** allows it for the session; changelog v2.1.349 says a command to a site you haven't allowed now fails at once and a card asks after the turn: `Ctrl+X O` allows the site for this session, `Ctrl+X Y` always, and Claude retries. Changelog v2.1.353 shortens that card to two lines under the blocked call, adds `Ctrl+X D` to deny it and go on to the next prompt, and ends a site's "always allow" as soon as you delete its rule in `/permissions`. Changelog v2.1.354 lets you click a choice to answer a sandbox prompt in fullscreen, and removes the **Sandbox blocked** line above the input: blocked sites show under the command that was blocked, and the notice that a background command ended gives their number.

### Credentials Hidden by Default (v2.1.341)

On macOS, Linux, and WSL2, the sandbox now hides common credential locations from sandboxed commands by default: `~/.ssh` (except `known_hosts`, `allowed_signers`, and up to 100 `*.pub` files), `~/.aws`, `~/.config/gcloud`, `~/.azure`, `~/.okta`, `~/.vault-token`, Terraform's `~/.terraform.d/credentials.tfrc.json` and `~/.terraformrc`, `~/.gnupg`, and Claude Code's own sign-in token files. Credentials for npm, the GitHub CLI, Git over HTTPS, Docker, and Kubernetes stay readable, and environment variables aren't covered.

- The list applies only to sandboxed commands. Claude's Read tool and unsandboxed retries can still read these locations; to block the Read tool, add a deny rule such as `Read(~/.aws/**)`.
- The list doesn't apply if you disable filesystem isolation with `sandbox.filesystem.disabled`, or on Linux and WSL2 if you set `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`. A location is also readable if you start Claude Code inside it or grant write access to it, such as with `filesystem.allowWrite` or `--add-dir`. On Linux and WSL2, a command can read a location that's created or replaced after the command started.
- On Linux, since v2.1.346, most writes a sandboxed command makes to a hidden `~/.ssh`, `~/.aws` or `~/.okta` fail with an error; before, they were silently lost (changelog).
- To let sandboxed commands read one location again, add its exact path to `sandbox.filesystem.allowRead` in your user settings. To turn the whole list off, set `sandbox.credentials.preset` to `"none"` (the default is `"standard"`; user or managed settings only).
- Some sessions in Claude Desktop's **Code** tab leave these locations readable, even with `"standard"`. For example, since v2.1.345, when only Claude Desktop's `allowedWorkspaceFolders` turns the sandbox on, sandboxed commands there can read saved SSH and cloud logins again (changelog). Which Desktop sessions hide them can change, so in `~/.claude/settings.json` add a `deny` entry to `sandbox.credentials.files` for each location you need hidden, and add each one you need readable to `sandbox.filesystem.allowRead` ([Hidden credentials in Claude Desktop](https://code.claude.com/docs/en/sandbox-reference#hidden-credentials-in-claude-desktop)).

### Credential Masking (v2.1.221, v2.1.224)

> **Changelog-sourced**: these `sandbox.credentials` options come from the v2.1.221 and
> v2.1.224 changelog entries; the settings reference does not yet detail them.

Before v2.1.221, `sandbox.credentials` could only `deny` a credential file — a sandboxed
command that needed the credential simply failed. `mode: "mask"` keeps the command working
without exposing the secret: the sandboxed process reads a **sentinel** copy of the file,
and the sandbox proxy substitutes the real value on the way out to the network.

```json
{
  "sandbox": {
    "network": { "tlsTerminate": true },
    "credentials": {
      "files": [
        { "path": "~/.aws/credentials", "mode": "mask" }
      ]
    }
  }
}
```

| Capability | Since | What it does |
|---|---|---|
| `mode: "mask"` for credential **files** | v2.1.221 | Sandboxed commands read a sentinel; the proxy swaps in the real value on egress. **Linux and WSL only** — on macOS file masking falls back to `deny`. |
| `extract` / `onExtractNoMatch` | v2.1.224 | Mask one field inside a structured environment value instead of the whole variable, and decide what happens when the pattern doesn't match. |
| `decode: "jwt"` with `maskClaims` | v2.1.224 | Decode a JWT and mask only the named claims, leaving the rest readable. |
| `awsPairs` / `sigv4` | v2.1.224 | Re-sign AWS SigV4 requests at the proxy after substituting the real access key. |

**Two constraints that are easy to miss:**

- All masking requires `network.tlsTerminate` — the proxy has to see inside the request to
  substitute the value.
- These options are honored **only** from user settings, managed settings, or `--settings`.
  Project settings cannot turn masking on or change what gets masked.

### Example Configuration

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "filesystem": {
      "allowWrite": ["/Users/me/project"],
      "allowRead": ["/Users/me/project", "/usr/local/lib"],
      "denyRead": ["/Users/me/.ssh", "/Users/me/.aws"]
    }
  }
}
```

### How It Works

- Bash commands run in a sandboxed environment with restricted filesystem access
- Network access can be isolated to prevent unintended external connections
- Works alongside permission rules for defense in depth
- Sandboxed writes to `.claude` settings, skills, agents, commands and hooks are refused in added directories too, as in the launch folder (v2.1.325; the changelog adds this, and the sandboxing docs' protected-paths list doesn't name added directories yet)
- On macOS, Seatbelt blocks all network connections except the one to the sandbox proxy; `sandbox.enableWeakerNetworkIsolation` **weakens** that isolation and is only for tools such as Go CLIs behind a MITM `httpProxyPort` proxy

### Use Cases

- Running untrusted or generated code safely
- Preventing accidental modifications to files outside the project
- Restricting network access during automated tasks

---

## Managed Settings (Enterprise)

Managed Settings enable enterprise administrators to deploy Claude Code configuration across an organization using platform-native management tools.

### Deployment Methods

| Platform | Method | Since |
|----------|--------|-------|
| macOS | Managed plist files (MDM) | v2.1.51+ |
| Windows | Windows Registry | v2.1.51+ |
| Cross-platform | Managed configuration files | v2.1.51+ |
| Cross-platform | Managed drop-ins (`managed-settings.d/` directory) | v2.1.83+ |

### Managed Drop-ins

Since v2.1.83, administrators can deploy multiple managed settings files into a `managed-settings.d/` directory. Files are merged in alphabetical order, allowing modular configuration across teams. The directory sits next to `managed-settings.json` in the system directory (`/Library/Application Support/ClaudeCode/` on macOS, `/etc/claude-code/` on Linux, `C:\Program Files\ClaudeCode\` on Windows):

```
/etc/claude-code/managed-settings.d/
  00-org-defaults.json
  10-team-policies.json
  20-project-overrides.json
```

### Available Managed Settings

| Setting | Description |
|---------|-------------|
| `permissions.disableBypassPermissionsMode` | Set to `"disable"` to prevent users from enabling bypass permissions |
| `availableModels` | Restrict which models users can select |
| `enforceAvailableModels` | (v2.1.175) When `true`, the `availableModels` allowlist *also* constrains the **Default** model — if the configured default is not in the list, Claude Code falls back to the first listed model that the user can use. Since v2.1.354, an excluded Opus 5.6 or Sonnet 5.6 default switches to version 5.5 instead, if the list permits it ([docs](https://code.claude.com/docs/en/model-config#enforce-the-allowlist-for-the-default-model)). User and project settings can no longer widen a managed `availableModels` list. |
| `allowedChannelPlugins` | Control which channel plugins are permitted |
| `autoMode.environment` | Configure trusted infrastructure for auto mode |
| `workflowSizeGuideline` | (v2.1.219) Set the advisory [dynamic workflow size guideline](#dynamic-workflows). Readable from any settings file, not just managed settings; while one sets it, the **Dynamic workflow size** row is hidden from `/config` |
| `wslInheritsWindowsSettings` | Windows/WSL only (v2.1.118+): when `true`, Claude Code running inside WSL inherits managed settings from the Windows host, so enterprise policies deployed via Registry/MDM apply uniformly across the Windows and WSL shells |
| `parentSettingsBehavior` | (v2.1.133+, admin-tier) Controls how the SDK's `managedSettings` merges with parent-process settings. `"first-wins"` keeps existing precedence (earlier setting wins on conflict); `"merge"` deep-merges values. |
| `permissions.webFetchAllowRulesSkipAsk` | (v2.1.345) Claude fetches the sites you allow without asking, even if a rule makes it ask about all others (changelog-sourced; the settings reference doesn't list it yet) |
| `inferenceIdpOidc` | (v2.1.347) With `ANTHROPIC_BASE_URL`, lets developers sign in to your LLM gateway through your company identity provider, with no `apiKeyHelper` script ([settings reference](https://code.claude.com/docs/en/settings-reference#inferenceidpoidc)) |
| `disableDirectMcpSkills` | (v2.1.347) Set to `false` to turn on skills from MCP servers on Bedrock, Vertex, Foundry and other clouds, though not in `claude -p` ([settings reference](https://code.claude.com/docs/en/settings-reference#disabledirectmcpskills)) |
| `pluginRedirects` | (v2.1.352) Move users from a plugin to a vetted copy in a marketplace you manage, keeping its enabled state and non-secret options (changelog-sourced; the settings reference doesn't list it yet) |
| Custom policies | Organization-specific permission and tool policies |

> **Invalid values in a managed `sandbox` block (breaking since v2.1.283, announced in v2.1.345)**: Claude Code no longer ignores them, so they can restrict commands or stop startup; `claude doctor` lists most such values (changelog). It checks each field on its own: a quoted `"true"` or `"false"` counts as that Boolean, and `/status` asks you to remove the quotes; any other invalid Boolean that turns the sandbox or one of its restrictions on, such as `enabled`, counts as `true`, and one that loosens it, such as `allowUnsandboxedCommands`, counts as `false`; an invalid `failIfUnavailable` is dropped; in a list outside `credentials`, such as `excludedCommands`, an invalid entry is dropped and the rest of the list kept. While `network.deniedDomains` or any entry in it is invalid, the managed `network.allowedDomains` grants nothing, and while `filesystem.denyRead`, `filesystem.denyWrite`, or any entry in either is invalid, both `filesystem.allowRead` and `filesystem.allowWrite` are withheld until you fix the deny list ([Invalid values inside `sandbox`](https://code.claude.com/docs/en/managed-settings#invalid-values-inside-sandbox)).

### Example: macOS Plist

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>permissions</key>
  <dict>
    <key>disableBypassPermissionsMode</key>
    <string>disable</string>
  </dict>
  <key>availableModels</key>
  <array>
    <string>claude-sonnet-4-6</string>
    <string>claude-haiku-4-5</string>
  </array>
</dict>
</plist>
```

> **Where keys go in the profile**: use the same top-level keys as `managed-settings.json` in the `com.anthropic.claudecode` domain ([docs](https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy)). Since v2.1.341, Claude Code also reads settings nested under a `Settings` key, but since v2.1.345 it ignores `cleanupPeriodDays` and `desktopSessionCleanupPeriodDays` there again, as before v2.1.341; set those two outside `Settings` (changelog).

---

## Configuration and Settings

### Configuration File Locations

1. **User settings**: `~/.claude/settings.json`
2. **Project settings**: `.claude/settings.json` (checked in)
3. **Local project settings**: `.claude/settings.local.json` (not checked in)
4. **Managed settings**: `managed-settings.json` in the system directory (see [Managed Settings](#managed-settings-enterprise))

### Complete Configuration Example

**Core advanced features configuration** (`.claude/settings.json`):

```json
{
  "permissions": {
    "defaultMode": "manual"
  },
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit", "hooks": [{ "type": "command", "command": "~/.claude/hooks/eslint-fix.sh" }] }
    ],
    "PostToolUse": [
      { "matcher": "Write", "hooks": [{ "type": "command", "command": "~/.claude/hooks/security-scan.sh" }] }
    ]
  }
}
```

Hook scripts receive the tool input as JSON on stdin (for example `tool_input.file_path`); there is no `${file_path}` substitution. MCP servers are not a settings key — define them in `.mcp.json` at the project root:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": { "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}" }
    }
  }
}
```

**Extended configuration example:**

```json
{
  "permissions": {
    "defaultMode": "manual",
    "allow": ["Bash(git log:*)", "Read"],
    "deny": ["Bash(rm -rf:*)"]
  },

  "hooks": {
    "PreToolUse": [{ "matcher": "Edit", "hooks": [{ "type": "command", "command": "~/.claude/hooks/eslint-fix.sh" }] }],
    "PostToolUse": [{ "matcher": "Write", "hooks": [{ "type": "command", "command": "~/.claude/hooks/security-scan.sh" }] }],
    "Stop": [{ "hooks": [{ "type": "command", "command": "~/.claude/hooks/notify.sh" }] }]
  }
}
```

The GitHub MCP server for this setup goes in `.mcp.json`, as shown above.

### Additional Per-User Settings

These keys go in `~/.claude/settings.json` (or a project `.claude/settings.json`) and control interactive behavior for the individual user:

| Setting | Description |
|---------|-------------|
| `askUserQuestionTimeout` | Auto-continue an unanswered `AskUserQuestion` dialog after an idle interval. As of **v2.1.200** dialogs no longer auto-continue by default — set this to opt back into timed auto-continue. |
| `enableArtifact` | Per-user enable/disable of the Artifact tool (v2.1.196). |
| `crossSessionInbound` | (v2.1.224) How inbound [cross-session messages](#cross-session-messaging) are handled — `"accept"`, `"hold"`, or `"refuse"`. Project and local values apply only when *stricter* on the `accept < hold < refuse` ladder. Exposed in `/config` as "Messages from your other sessions" since v2.1.232. |
| `dialogExpiry` | (v2.1.224) How long an unanswered dialog stays open. Default `"5m"`; accepts `"60s"`, `"5m"`, `"10m"`, or `"never"`. Overridden by `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`. Exposed in `/config` as "Dialog expiry" since v2.1.232. |
| `modelPicker` | (v2.1.243) Choose which models the `/model` picker lists, in your own order and with your own labels. One of the few settings that **replaces rather than merges** across settings layers — the nearest-scope value wins outright. |
| `promptCacheTtl` | (v2.1.243) Choose the prompt cache lifetime for the main conversation. |
| `subagentPromptCacheTtl` | (v2.1.243) The same choice for subagents and other requests outside the main conversation. |
| `modelPricing` | (v2.1.243) **Managed setting.** Supplies your organization's contracted rates so `/cost`, the status line, and telemetry report those instead of list price. |
| `keybindingFlavor` | **Deprecated since v2.1.261 and has no effect.** The prompt's word-editing keys always follow readline conventions, as Bash does: `Ctrl+W` deletes back to whitespace, `Alt+F` and `Alt+D` stop at word end, and punctuation separates words. Claude Code still accepts the key, so a settings file that sets it stays valid. (In v2.1.238–v2.1.260 it chose between `"classic"` and `"readline"`.) |
| `spellcheck` | (v2.1.235) Underlines misspelled words in the prompt input using whichever of `aspell`, `hunspell`, or `ispell` is on your `PATH`, tried in that order. Object-valued — `{"enabled": true, "language": "en_GB"}` — and off by default. **Read from user settings, the `--settings` flag, and managed settings only**: a `spellcheck` block in a project `.claude/settings.json` or `.claude/settings.local.json` is ignored. |
| `bashOutputMaxChars` | (v2.1.261) How many characters of a **successful** Bash or PowerShell command's output Claude receives inline, up to 128K. Past the limit Claude Code saves the output to a file and Claude gets a short preview plus the path. Setting it makes Claude Code ignore `BASH_MAX_OUTPUT_LENGTH`. |
| `taskOutputMaxChars` | (v2.1.261) **Superseded in v2.1.278 and has no effect.** It used to cap how many characters of a **background task's** output Claude received inline when reading it with the `TaskOutput` tool. v2.1.278 removed the `TaskOutput` tool — Claude now reads a background task's output file with `Read` — so this key and `TASK_MAX_OUTPUT_LENGTH` are both inert. Claude Code still accepts the key, so a settings file that sets it stays valid. |
| `maxEffortLevel` | (v2.1.267) Caps the effort level Claude Code may use, on every provider including Bedrock, Vertex, and Foundry. Set it top-level or per-model under `modelSettings`. Users can still pick a lower level. |
| `bashEditDiffEnabled` | (v2.1.269) Bash tool results include a diff of the files the command changed. |
| `syncClaudeAiSkills` / `syncClaudeAiPlugins` | (v2.1.275) Set either to `false` to opt out of syncing the skills or plugins you have enabled on your claude.ai account into terminal sessions. |

### Fallback Models (`fallbackModel`)

The `fallbackModel` setting lets you configure **up to three** fallback models, tried in order, when the primary model is overloaded or unavailable.

```json
{
  "fallbackModel": ["claude-opus-4-8", "claude-sonnet-4-6", "claude-haiku-4-5"]
}
```

As of **v2.1.166** the `--fallback-model` flag also applies to interactive sessions (not just headless). On a fallback, Claude Code retries an unexpected non-retryable error once; auth, rate-limit, request-size, and transport errors still fail immediately.

### Environment Variables

Override config with environment variables:

```bash
# Model selection
export ANTHROPIC_MODEL=claude-opus-4-8
export ANTHROPIC_DEFAULT_MODEL=claude-opus-4-8   # (v2.1.236) Model new sessions start on. Unlike ANTHROPIC_MODEL, a /model pick still overrides it — and that pick persists across restarts
export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4-8
export ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-6
export ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-4-5

# API configuration
export ANTHROPIC_API_KEY=sk-ant-...

# Thinking configuration
export MAX_THINKING_TOKENS=16000
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is medium on Opus 5.5 and later, high on Opus 5 and Opus 4.8 (supported on Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6)

# Feature toggles
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1    # Disable auto memory (no auto memory files are created or loaded)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
export CLAUDE_CODE_DISABLE_CRON=1
export CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=true
export CLAUDE_CODE_DISABLE_TERMINAL_TITLE=true
export CLAUDE_CODE_DISABLE_1M_CONTEXT=true
export CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=true
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
export CLAUDE_CODE_ENABLE_TASKS=0          # Task tools are the default; 0 reverts to the legacy TodoWrite tool
export CLAUDE_CODE_SIMPLE=true              # Set by --bare flag

# MCP configuration
export MAX_MCP_OUTPUT_TOKENS=50000
export ENABLE_TOOL_SEARCH=true

# Prompt caching
export ENABLE_PROMPT_CACHING_1H=1      # Request 1-hour cache TTL for all requests (default: 1h for the main conversation on a subscription, 5 min on API key / cloud providers)

# Task management
export CLAUDE_CODE_TASK_LIST_ID=my-project-tasks

# Agent teams (experimental)
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1

# Subagent and plugin configuration
export CLAUDE_CODE_SUBAGENT_MODEL=sonnet
export CLAUDE_CODE_PLUGIN_SEED_DIR=./my-plugins
export CLAUDE_CODE_NEW_INIT=1

# Subprocess and streaming
# Strip credentials (matched by variable name or value) from the environments of the subprocesses
# Claude Code starts, such as Bash commands, hooks, and stdio MCP servers; GitHub tokens and proxy settings stay
export CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1
export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80
export CLAUDE_STREAM_IDLE_TIMEOUT_MS=600000                 # 10 minutes; values below 300000 are raised to 300000
export ANTHROPIC_CUSTOM_MODEL_OPTION=my-custom-model
export SLASH_COMMAND_TOOL_CHAR_BUDGET=50000

# Output and package manager (v2.1.129+)
export CLAUDE_CODE_FORCE_SYNC_OUTPUT=1                      # Force synchronous output for terminals where auto-detect misses (Emacs eat, etc.)
export CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1            # Enable background upgrades for Homebrew/WinGet installs
export CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1         # Opt in to /v1/models gateway discovery when ANTHROPIC_BASE_URL is set

# Windows PowerShell tool (v2.1.143+) — default-on for Bedrock/Vertex/Foundry on Windows
export CLAUDE_CODE_USE_POWERSHELL_TOOL=0                    # Disable the PowerShell tool entirely
export CLAUDE_CODE_POWERSHELL_RESPECT_EXECUTION_POLICY=1    # Honor system ExecutionPolicy instead of `-ExecutionPolicy Bypass`

# Workload identity federation (v2.1.141+)
export ANTHROPIC_WORKSPACE_ID=ws_abc123                     # Scope the federated token to a specific workspace when the rule covers multiple

# Stop hook safety cap (v2.1.143+)
export CLAUDE_CODE_STOP_HOOK_BLOCK_CAP=8                    # Max consecutive Stop-hook blocks before the session ends with a warning. Set 0 to disable the cap.

# Session-wide spawn caps (v2.1.212)
export CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION=200         # Cap on WebSearch tool calls per session, to stop runaway search loops. Default 200.
export CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR=100       # (v2.1.290) Refill rate for that budget, in calls/hour. Default 100 interactive, 0 (no refill) with -p.

# Accessibility (v2.1.208)
export CLAUDE_AX_SCREEN_READER=1                            # Enable plain-text screen reader rendering mode. Same effect as --ax-screen-reader or "axScreenReader": true in user or managed settings (ignored in project/local settings since v2.1.305).

# Newer variables (v2.1.221–v2.1.234) — changelog-sourced; the CLI reference has no env-var section
export CLAUDE_CODE_ENABLE_TODO_TOOLS=1                      # (v2.1.233) Restore the todo/task-tracking tools (TaskCreate/Get/Update/List, TodoWrite), which are available by default only on Claude 3.x models, Opus 4 through 4.7, Sonnet 4 through 4.6, and Haiku 4.5 (v2.1.268)
export CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS=900000             # (v2.1.233) WebFetch URL cache TTL. Default 15 minutes.
export CLAUDE_CODE_TOOL_MEMORY_LIMIT=2G                     # (v2.1.233, Linux) Opt-in memory cgroup applied to Bash commands
export ANTHROPIC_BEDROCK_REGION_PREFIX=us                   # (v2.1.224) Prefer a specific Bedrock cross-region inference profile
export CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT=1  # (v2.1.223) Restore pre-v2.1.223 auto-compact behavior on unrecognized model IDs
export CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS=0             # (v2.1.229) Disable prefix staggering on dynamic-workflow fan-out
export CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS=300000            # (v2.1.224) Overrides the dialogExpiry setting
export CLAUDE_CODE_PROJECT_DIR_NAME=my-app                  # (v2.1.234) Short name for the per-project transcript directory, for hosts that give each session its own config directory
export CLAUDE_CODE_GOAL_CHECKIN_MINUTES=30                  # (v2.1.234) Minutes a background task may stall before Claude checks in while a /goal is active. Set 0 to disable check-ins.

# Newer variables (v2.1.268-v2.1.278) - changelog-sourced
export CLAUDE_CODE_MCP_STARTUP_WAIT_MS=5000                 # (v2.1.274) How long the first non-interactive turn waits for MCP servers that are still connecting. 0 = do not wait, except for servers named by --allowedTools or an mcp_tool hook (still up to 2s, v2.1.284+).
export CLAUDE_CODE_WEBFETCH_DEADLINE_MS=300000              # (v2.1.268) Overrides WebFetch's new 300-second deadline. 0 disables the deadline.
export CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS=32        # (v2.1.269) Raises the Workflow tool's per-run concurrent agent limit. Accepts 1-256.
export CLAUDE_CODE_AUTO_MODE_SERVER=0                       # (v2.1.278; direct Anthropic API since v2.1.281) Opt out of server-side auto-mode classifier review; from Feb 16, 2027, v2.1.345+ ignores the 0 outside cloud sessions

# Newer variables (v2.1.299-v2.1.300)
export CLAUDE_CODE_DISABLE_FILE_MENTIONS=1                  # (v2.1.299) Don't expand @ file/directory mentions; Claude gets the paths and reads them with its file tools. Ignored in project/local settings.
export CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS=200000           # (v2.1.299, needs v2.1.290+) Context size at which idle compaction applies. Default 200000, minimum 100000. "idleCompaction": false turns it off.
export CLAUDE_CODE_GZIP_REQUEST_BODIES=0                    # (v2.1.300) Turn off gzip of large request bodies to api.anthropic.com (use if a TLS-inspecting proxy mishandles them).
export CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS=0                 # (v2.1.300) Edit artifact files with file tools, then publish as a separate step, instead of in-publish edits.

# Newer variables (v2.1.301-v2.1.302)
export CLAUDE_CODE_AUTO_MODE_MODEL=claude-sonnet-4-6  # client-side auto mode classifier model (v2.1.302); ignored for Opus 5 or later, Sonnet 5.5 or later, or a model your policy excludes; works in managed settings for Claude Desktop sessions on third-party providers since v2.1.323 (takes effect once Claude Desktop includes that version)
export CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS=3600000  # stop waiting on far-off usage-limit resets (v2.1.301)

# Newer variables (v2.1.304-v2.1.310) — set in the launching shell
export CLAUDE_CODE_AUTO_COMPACT_WINDOW=200k                 # (v2.1.304) Auto-compact window, 100000-1000000 tokens; k/M suffixes need v2.1.304+, a bare number is read as tokens
export CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1        # (v2.1.304) Turn off the recursive-rm prompt for mounted drives such as /Volumes/USB or /mnt/c; ignored in a settings env block
export CLAUDE_CODE_WARN_DISK_FREE_GIB=10                    # (v2.1.304) Warn Claude when free disk space on the working directory's filesystem drops below N GiB
export CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND=1            # (v2.1.304) Make Claude wait for an MCP task's result in an interactive session
export CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS=600000  # (v2.1.305) With CLAUDE_CODE_RETRY_WATCHDOG, re-check a usage limit this often (60000-10800000 ms) so a lifted limit resumes early
export CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1        # (v2.1.309) Let `claude ultrareview` run in an untrusted folder it can't ask about (CI); only where you trust the checkout

# Newer variables (v2.1.333+)
export CLAUDE_CODE_WEBFETCH_SILENCE_MS=30000                # (v2.1.333) Fail a WebFetch after this long with no data arriving; default 30000 since v2.1.336, 0 turns the limit off (with 0 or over 60000, a fetch can still time out after 60s with no data)
```

> **v2.1.223 — `CLAUDE_CODE_DISABLE_1M_CONTEXT` widened**: the variable now holds **every**
> Claude model with a native 1M-token window down to 200K via auto-compaction, rather than
> only a fixed list of model IDs.

> **v2.1.108**: `ENABLE_PROMPT_CACHING_1H=1` — request the 1-hour prompt cache TTL for the main conversation and other requests. Without it, the main conversation gets 1 hour on a Claude subscription within plan usage and 5 minutes on an API key, usage credits, or a cloud provider; `FORCE_PROMPT_CACHING_5M=1` forces 5 minutes. (v2.1.129 fixes a regression where the 1-hour TTL was silently downgraded to 5 minutes.)

> **v2.1.129**: `CLAUDE_CODE_FORCE_SYNC_OUTPUT=1` forces synchronous output for terminals whose capability auto-detection fails (e.g., Emacs `eat`). `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1` enables background upgrades on Homebrew/WinGet installs, which otherwise never auto-update.

### Configuration Management Commands

```
User: /config
[Opens interactive configuration menu]
```

The `/config` command provides an interactive menu to toggle settings such as:
- Extended thinking on/off
- Verbose output
- Permission mode
- Model selection
- Dynamic workflow size (v2.1.219) — hidden when `workflowSizeGuideline` is set in a settings file, see [Dynamic Workflows](#dynamic-workflows)
- Idle compaction (v2.1.302)

In the interactive menu, press Enter or Space to change the selected setting, and Esc to save and close (v2.1.183+).

You can also set a setting directly from the prompt without opening the menu:

```bash
/config thinking=false      # set a single setting inline (v2.1.181+)
/config --help              # list available shorthand keys (v2.1.183+)
```

The `key=value` shorthand works in interactive sessions, with `-p`, and in Remote Control.

### Per-Project Configuration

Create `.claude/settings.json` in your project:

```json
{
  "hooks": {
    "PreToolUse": [{ "matcher": "Bash", "hooks": [{ "type": "command", "command": "npm test && npm run lint" }] }]
  },
  "permissions": {
    "defaultMode": "manual"
  }
}
```

Put the project's MCP servers in `.mcp.json` at the project root:

```json
{
  "mcpServers": {
    "project-db": {
      "command": "mcp-postgres",
      "env": {
        "DATABASE_URL": "${PROJECT_DB_URL}"
      }
    }
  }
}
```

Use a read-only database user for `PROJECT_DB_URL`; see the read-only setup in [MCP → Database example](../05-mcp/README.md).

---

## Trust and Permission Scoping

> **Changelog-sourced (v2.1.222, v2.1.232)**: these tightenings come from the changelog;
> the settings reference does not yet spell them out.

A recurring theme in recent releases: security-relevant settings can no longer be widened
by a repository you cloned. Eight changes to know about.

**Nested repositories need their own trust confirmation (v2.1.232).** A git repository
inside a trusted parent directory no longer inherits that trust. If you trust
`~/work/monorepo` and it contains a vendored submodule, you will be asked to trust the
submodule separately the first time Claude Code works inside it.

**Git reads ask in a trusted subfolder (v2.1.349).** If you trusted only a folder inside
a repository, Claude's `git status`, `git diff` and `git log` now ask first, except in
auto mode. Trust the repository's top folder instead, or use `--add-dir ~` if the
repository is your home folder; since v2.1.352 the prompt names a command that trusts
the repository (changelog).

**`sandbox.ripgrep` is user-scope only (v2.1.232).** The setting that names the ripgrep
binary the sandbox uses is honored only from user settings, managed settings, or
`--settings`. Project settings can no longer point the sandbox at a different binary.

**Remote Control auto-start is user-scope only (v2.1.222).** Repo-local settings cannot
enable Remote Control auto-start; it can only be turned on at user scope via `/config`.

**`--add-dir` marketplaces need that directory's trust (v2.1.319).** Directories added
with `--add-dir` register plugin marketplaces only once that directory's own trust
dialog has been accepted.

**Auto mode's server-side check stays off (v2.1.319).** A project's settings files or a
plugin can no longer switch auto mode's server-side check back on once you have switched
it off outside the project.

**`CLAUDE_CODE_PROXY_RESOLVES_HOSTS` is environment-only on managed networks (v2.1.319).**
Settings files can no longer set `CLAUDE_CODE_PROXY_RESOLVES_HOSTS` where the host
manages the network — set it in the process environment.

**User settings win for three safety switches (v2.1.353).** The
[hooks docs](https://code.claude.com/docs/en/hooks#disable-or-remove-hooks) say a
`"disableAllHooks": false` in a project's `.claude/settings.json` overrides a `true` in
your user settings; changelog v2.1.353 says `disableAllHooks`,
`disableSkillShellExecution` and `"skipWebFetchPreflight": false` in user settings now
win over a project's `.claude/settings.json`, but not over `.claude/settings.local.json`.

The pattern to internalize: if a setting would let a checked-in file expand what Claude
Code is allowed to do on your machine, assume it is now user-scope only.

---

## Agent Teams

Agent Teams is an experimental feature that enables multiple Claude Code instances to collaborate on a task. It is disabled by default.

### Enabling Agent Teams

Enable via environment variable or settings:

```bash
# Environment variable
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

Or add to your settings JSON:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### How Agent Teams Work

- A **team lead** coordinates the overall task and delegates subtasks to teammates
- **Teammates** work independently, each with their own context window
- A **shared task list** enables self-coordination between team members
- Use subagent definitions (`.claude/agents/` or `--agents` flag) to define teammate roles and specializations

### Display Modes

Agent Teams support two display modes, configured with the `--teammate-mode` flag:

| Mode | Description |
|------|-------------|
| `in-process` (default) | Teammates run within the same terminal process |
| `tmux` | Each teammate gets a dedicated split pane (requires tmux or iTerm2) |
| `auto` | Automatically selects the best display mode |

```bash
# Use tmux split panes for teammate display
claude --teammate-mode tmux

# Explicitly use in-process mode
claude --teammate-mode in-process
```

### Use Cases

- Large refactoring tasks where different teammates handle different modules
- Parallel code review and implementation
- Coordinated multi-file changes across a codebase

> **Note**: Agent Teams is experimental and may change in future releases. See [code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams) for the full reference.

---

## Best Practices

### Planning Mode
- ✅ Use for complex multi-step tasks
- ✅ Review plans before approving
- ✅ Modify plans when needed
- ❌ Don't use for simple tasks

### Extended Thinking
- ✅ Use for architectural decisions
- ✅ Use for complex problem-solving
- ✅ Review the thinking process
- ❌ Don't use for simple queries

### Background Tasks
- ✅ Use for long-running operations
- ✅ Monitor task progress
- ✅ Handle task failures gracefully
- ❌ Don't start too many concurrent tasks

### Permissions
- ✅ Use `plan` for code review (read-only)
- ✅ Use `default` for interactive development
- ✅ Use `acceptEdits` for automation workflows
- ✅ Use `auto` for autonomous work with safety guardrails
- ❌ Don't use `bypassPermissions` unless absolutely necessary

### Sessions
- ✅ Use separate sessions for different tasks
- ✅ Save important session states
- ✅ Clean up old sessions
- ❌ Don't mix unrelated work in one session

---

## Additional Resources

For more information about Claude Code and related features:

- [Official Interactive Mode Documentation](https://code.claude.com/docs/en/interactive-mode)
- [Official Headless Mode Documentation](https://code.claude.com/docs/en/headless)
- [CLI Reference](https://code.claude.com/docs/en/cli-reference)
- [Checkpoints Guide](../08-checkpoints/) - Session management and rewinding
- [Slash Commands](../01-slash-commands/) - Command reference
- [Memory Guide](../02-memory/) - Persistent context
- [Skills Guide](../03-skills/) - Autonomous capabilities
- [Subagents Guide](../04-subagents/) - Delegated task execution
- [MCP Guide](../05-mcp/) - External data access
- [Hooks Guide](../06-hooks/) - Event-driven automation
- [Plugins Guide](../07-plugins/) - Bundled extensions
- [Official Scheduled Tasks Documentation](https://code.claude.com/docs/en/scheduled-tasks)
- [Official Chrome Integration Documentation](https://code.claude.com/docs/en/chrome)
- [Official Remote Control Documentation](https://code.claude.com/docs/en/remote-control)
- [Official Keybindings Documentation](https://code.claude.com/docs/en/keybindings)
- [Official Desktop App Documentation](https://code.claude.com/docs/en/desktop)
- [Official Agent Teams Documentation](https://code.claude.com/docs/en/agent-teams)

---

**Last Updated**: December 26, 2026
**Claude Code Version**: 2.1.358
**Sources**:
- https://code.claude.com/docs/en/permission-modes#turn-off-the-critical-path-removal-prompt-in-bypasspermissions-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.314
- https://code.claude.com/docs/en/desktop#run-a-session-in-its-own-worktree
- https://code.claude.com/docs/en/settings-reference#worktree-sparsepaths
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-312
- https://code.claude.com/docs/en/auto-mode-config#override-the-block-and-allow-rules
- https://code.claude.com/docs/en/changelog#2-1-314
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/claude-code-on-the-web#continue-a-cloud-session-in-your-terminal
- https://code.claude.com/docs/en/output-styles
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/workflows#set-a-size-guideline
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/auto-mode-classifier-billing
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/sandboxing
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/cli-reference
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/permission-modes
- https://code.claude.com/docs/en/settings.md
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/whats-new/2026-w34
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/keybindings#modifiers
- https://code.claude.com/docs/en/model-config#extended-thinking
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/permission-modes#critical-paths
- https://code.claude.com/docs/en/settings-reference#ultracode
- https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in
- https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/tools-reference
- https://code.claude.com/docs/en/chrome
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.290
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/settings-reference#sandbox-enabled
- https://code.claude.com/docs/en/prompt-caching
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/monitoring-usage
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/managed-settings
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/fullscreen
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://code.claude.com/docs/en/permission-modes#which-mode-a-non-interactive-run-starts-in
- https://code.claude.com/docs/en/permission-modes#choose-the-classifier-model
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode
- https://code.claude.com/docs/en/permission-modes#the-mounted-drive-prompt
- https://code.claude.com/docs/en/permission-modes#time-limits-and-denials-in-auto-and-bypasspermissions-modes
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/settings-reference#axscreenreader
- https://code.claude.com/docs/en/routines#where-the-name-routines-still-appears
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/desktop#monitor-pull-request-status
- https://code.claude.com/docs/en/changelog#2-1-281
- https://code.claude.com/docs/en/mcp#example-query-your-postgresql-database
- https://code.claude.com/docs/en/routines#permission-prompts-during-a-run
- https://code.claude.com/docs/en/changelog#2-1-310
- https://code.claude.com/docs/en/tools-reference#monitor-tool
- https://code.claude.com/docs/en/monitoring-usage#safety-event
- https://code.claude.com/docs/en/monitoring-usage#standard-attributes
- https://code.claude.com/docs/en/monitoring-usage#tool-decision-event
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/sessions#resume-usage-limit-dialog
- https://code.claude.com/docs/en/worktrees#clean-up-worktrees
- https://code.claude.com/docs/en/sandbox-setup#run-commands-outside-the-sandbox-with-excludedcommands
- https://code.claude.com/docs/en/settings-reference#sandbox-allownestedusernamespaces
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/model-config#claude_code_auto_compact_window-values
- https://code.claude.com/docs/en/auto-mode-config#generate-environment-entries
- https://code.claude.com/docs/en/remote-control#requirements
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/scheduled-tasks#recurring-task-expiry
- https://code.claude.com/docs/en/scheduled-tasks#jitter
- https://code.claude.com/docs/en/scheduled-tasks#limitations
- https://code.claude.com/docs/en/model-config#subagents-switch-or-fail-without-asking
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/tools-reference#time-limit-for-background-commands
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/errors#not-carried-over-to-the-sessions-remote-control-starts
- https://code.claude.com/docs/en/changelog#2-1-317
- https://code.claude.com/docs/en/permissions#what-runs-before-you-trust-a-folder
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/tools-reference#bash-rules-that-deny-or-prompt-for-websocket-watches
- https://code.claude.com/docs/en/tools-reference#addresses-and-hosts-denied-to-websocket-watches
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/settings-reference#sandbox-autoallowbashifsandboxed
- https://code.claude.com/docs/en/sandbox-setup#sandbox-modes
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/interactive-mode#prompt-suggestions
- https://code.claude.com/docs/en/vs-code-settings#use-or-turn-off-suggested-prompts
- https://code.claude.com/docs/en/settings-reference#promptsuggestionenabled
- https://code.claude.com/docs/en/remote-control#what-connected-devices-see
- https://code.claude.com/docs/en/settings-reference#sandbox-failifunavailable
- https://code.claude.com/docs/en/code-mode
- https://code.claude.com/docs/en/changelog#2-1-327
- https://code.claude.com/docs/en/scheduled-tasks#stop-a-loop
- https://code.claude.com/docs/en/changelog#2-1-329
- https://code.claude.com/docs/en/claude-code-on-the-web
- https://code.claude.com/docs/en/changelog#2-1-330
- https://code.claude.com/docs/en/code-mode#requirements
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/desktop-linux
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/permission-modes#server-side-classifier-review
- https://code.claude.com/docs/en/statusline#context-window-fields
- https://code.claude.com/docs/en/settings-reference#disableremotecontrol
- https://code.claude.com/docs/en/remote-control#enable-remote-control-for-all-sessions
- https://code.claude.com/docs/en/sandbox-reference#credentials-hidden-by-default
- https://code.claude.com/docs/en/settings-reference#sandbox-credentials-preset
- https://code.claude.com/docs/en/sandbox-setup
- https://code.claude.com/docs/en/sandbox-troubleshooting#commands-run-unsandboxed
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/sandbox-reference#hidden-credentials-in-claude-desktop
- https://code.claude.com/docs/en/sandbox-reference#commands-auto-allow-can-still-ask-about
- https://code.claude.com/docs/en/permissions#how-permissions-interact-with-sandboxing
- https://code.claude.com/docs/en/settings-reference#sandbox-allownewrepositories
- https://code.claude.com/docs/en/settings-reference#sandbox-bwrappath
- https://code.claude.com/docs/en/managed-settings#invalid-values-inside-sandbox
- https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy
- https://code.claude.com/docs/en/remote-control#limitations
- https://code.claude.com/docs/en/fast-mode#use-fast-mode-in-cloud-sessions
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry
- https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends
- https://claude.com/changelog/auto-mode-changes-february-16
- https://code.claude.com/docs/en/workflows#resume-after-a-pause
- https://code.claude.com/docs/en/sandbox-troubleshooting#sandbox-is-enabled-but-failed-to-initialize
- https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/sandbox-reference#hosts-outside-your-allowed-domains
- https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled
- https://code.claude.com/docs/en/hooks#disable-or-remove-hooks
- https://code.claude.com/docs/en/auto-mode-config#review-denials
- https://code.claude.com/docs/en/keybindings
- https://code.claude.com/docs/en/permission-modes#permission-prompts-in-plan-mode
- https://code.claude.com/docs/en/settings-reference#inferenceidpoidc
- https://code.claude.com/docs/en/settings-reference#disabledirectmcpskills
- https://code.claude.com/docs/en/keybindings#scroll-actions
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/changelog#2-1-352
- https://code.claude.com/docs/en/changelog#2-1-353
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/changelog#2-1-358
- https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask
- https://code.claude.com/docs/en/model-config#enforce-the-allowlist-for-the-default-model
**Compatible Models**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.6, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
