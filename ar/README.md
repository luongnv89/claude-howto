<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../resources/logos/claude-howto-logo.svg">
</picture>

<p align="center">
  <a href="https://github.com/trending">
    <img src="https://img.shields.io/badge/GitHub-🔥%20%231%20Trending-purple?style=for-the-badge&logo=github"/>
  </a>
</p>

[![GitHub Stars](https://img.shields.io/github/stars/luongnv89/claude-howto?style=flat&color=gold)](https://github.com/luongnv89/claude-howto/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/luongnv89/claude-howto?style=flat)](https://github.com/luongnv89/claude-howto/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-2.1.325-brightgreen)](CHANGELOG.md)
[![Claude Code](https://img.shields.io/badge/Claude_Code-2.1+-purple)](https://code.claude.com)

🌐 **Language / اللغة / English / Tiếng Việt / 中文 / Українська / 日本語 / 한국어 / فارسی / العربية:** [English](README.md) | [Tiếng Việt](../vi/README.md) | [中文](../zh/README.md) | [Українська](../uk/README.md) | [日本語](../ja/README.md) | [한국어](../ko/README.md) | [فارسی](../fa/README.md) | [العربية](README.md)

# أتقن Claude Code خلال عطلة نهاية الأسبوع

ابدأ من كتابة أمر `claude` إلى تنسيق وكيلات متعددة ومهام وhooks وskills وخوادم MCP — مع دروس مصورة وقوالب لنسخ ولصق، ومسار تعلم موجه.

**[ابدأ في 15 دقيقة](#ابدأ-في-15-دقيقة)** | **[أين تبدأ](#لست-متأكداً-من-أين-تبدأ)** | **[تصفح كتاب الميزات](CATALOG.md)**

---

## جدول المحتوى

- [المشكلة](#المشكلة)
- [كيف يصلح هذا الدليل مشكلتك](#كيف-يصلح-هذا-الدليل-مشكلتك)
- [كيف يعمل هذا الدليل](#كيف-يعمل-هذا-الدليل)
- [لست متأكداً من أين تبدأ](#لست-متأكداً-من-أين-تبدأ)
- [ابدأ في 15 دقيقة](#ابدأ-في-15-دقيقة)
- [ماذا يمكنك بناءه بهذا](#ماذا-يمكنك-بناءه-بهذا)
- [الأسئلة الشائعة](#الأسئية-الشائعة)
- [ابدأ إتقان Claude Code اليوم](#ابدأ-إتقان-claude-code-اليوم)
- [المساهمات](#المساهمات)
- [الترخيص](#الترخيص)

---

## المشكلة

ثبّتت Claude Code. نفّذت بعض الأوامر. والآن ماذا؟

- **الوثائق الرسمية تصف الميزات — لكنها لا تُريك كيف تدمجها معاً.** تعرف أن أوامر slash موجودة، لكنك لا تعرف كيفية ربطها مع hooks وذاكرة ووكيلين في مسار عمل يوفّر ساعات حقيقية.
- **لا يوجد مسار تعلم واضح.** هل تتعلم MCP قبل hooks؟ وskills قبل subagents؟ تنتهي بتصفح كل شيء وتعلم لا شيء.
- **الأمثلة بسيطة جداً.** أمر slash بسيط بـ hello world لا يساعدك على بناء مسار مراجعة كود إنتاجي يستخدم الذاكرة ويعيّن وكلاء متخصصين ويشغّل فحوصات أمنية تلقائياً.

أنت تترك 90% من قوة Claude Code على الطاولة — ولا تعرف ما الذي لا تعرفه.

---

## كيف يصلح هذا الدليل مشكلتك

هذا ليس مرجعاً للميزات. إنه **دليل منظم، بصري، قائم على الأمثلة** يتعلمك استخدام كل ميزة في Claude Code بقوالب واقعية تستطيع النسخ واللصق في مشروعك اليوم.

| | الوثائق الرسمية | هذا الدليل |
|--|---------------|------------|
| **الشكل** | مرجعية وثائقية | دروس مرئية مع رسوم بيانية Mermaid |
| **العمق** | أوصاف الميزات | كيف يعمل من الداخل |
| **الأمثلة** | مقتطفات بسيطة | قوالب جاهزة للإنتاج تُستخدم فوراً |
| **البنية** | مرتبة حسب الميزة | مسار تعلم تقدمي (مبتدئ إلى متقدم) |
| **التوجيه** | ذاتي | خريطة موجهة مع تقديرات زمنية |
| **القياس** | بدون | اختبارات تفاعلية لتحديد الثغرات وبناء مسار مخصص |

### ما الذي ستحصل عليه:

- **10 وحدات دراسية** تغطي كل ميزة في Claude Code — من أوامر slash إلى فرق الوكلاء المتخصصة.
- **قوالب للنسخ واللصق** — أوامر slash وقوالب CLAUDE.md ومهام hooks وقوالب MCP وتعريفات subagents وملفات plugins كاملة.
- **رسوم بيانية Mermaid** تُظهر كيف يعمل كل نظام داخلياً، حتى تفهم *لماذا* وليس فقط *كيف*.
- **مسار تعلم موجه** يعودك من المبتدئ إلى المستخدم القوي خلال 11-13 ساعة.
- **قياس ذاتي مدمج** — شغّل `/self-assessment` أو `/lesson-quiz hooks` مباشرة في Claude Code لتحديد الثغرات.

**[ابدأ المسار التعلمي ->](LEARNING-ROADMAP.md)**

---

## كيف يعمل هذا الدليل

### 1. اعثر على مستواك

خذ [اختبار القياس الذاتي](LEARNING-ROADMAP.md#-اعثر-على-مستواك) أو شغّل `/self-assessment` في Claude Code. واحصل على خريطة شخصية بناءً على ما تعرفه.

### 2. اتبع المسار الموجه

عبر 10 وحدات بالترتيب — كل وحدة تبني على السابقة. انسخ القوالب مباشرة إلى مشروعك أثناء التعلم.

### 3. ادمج الميزات في مسارات عمل

قوة الحقيقية تكمن في دمج الميزات. تعلّم ربط أوامر slash + الذاكرة + الوكلاء + hooks في أنابيب عمل تُدير مراجعة الكود والنشر وتوليد التوثيق.

### 4. اختبر فهمك

شغّل `/lesson-quiz [الموضوع]` بعد كل وحدة. يقوّن الاختبار ما فاتك لتتمكن من سد الفجوات بسرعة.

**[ابدأ في 15 دقيقة](#ابدأ-في-15-دقيقة)**

---

## المطورون الذين يثقون به

- **نجوم GitHub** من مطورين يستخدمون Claude Code يومياً.
- **فروع** من فرق تكيّفت هذا الدليل لمسارات عملها الخاصة.
- **صيانة مستمرة** — متزامنة مع كل إصدار من Claude Code (الأحدث: v2.1.325، نوفمبر 2026).
- **قائم على المجتمع** — مساهمات من مطورين يشاركون إعداداتهم الواقعية.

[![Star History Chart](https://api.star-history.com/svg?repos=luongnv89/claude-howto&type=Date)](https://star-history.com/#luongnv89/claude-howto&Date)

---

## لست متأكداً من أين تبدأ؟

خذ اختبار القياس الذاتي أو اختر مستواك:

| المستوى | يمكنك... | ابدأ هنا | الوقت |
|-------|-----------|------------|------|
| **مبتدئ** | ابدأ بـ Claude Code وتحدث | [أوامر Slash](../01-slash-commands/) | ~2.5 ساعة |
| **متوسط** | استخدم CLAUDE.md وأوامر مخصصة | [Skills](../03-skills/) | ~3.5 ساعة |
| **متقدم** | اضبط خوادم MCP وhooks | [الميزات المتقدمة](../09-advanced-features/) | ~5 ساعات |

**مسار التعلم الكامل مع كل 10 وحدات:**

| الترتيب | الوحدة | المستوى | الوقت |
|-------|--------|-------|------|
| 1 | [Slash Commands](../01-slash-commands/) | مبتدئ | 30 دقيقة |
| 2 | [Memory](../02-memory/) | مبتدئ+ | 45 دقيقة |
| 3 | [Checkpoints](../08-checkpoints/) | متوسط | 45 دقيقة |
| 4 | [أساسيات CLI](../10-cli/) | مبتدئ+ | 30 دقيقة |
| 5 | [Skills](../03-skills/) | متوسط | ساعة |
| 6 | [Hooks](../06-hooks/) | متوسط | ساعة |
| 7 | [MCP](../05-mcp/) | متوسط+ | ساعة |
| 8 | [Subagents](../04-subagents/) | متوسط+ | 1.5 ساعة |
| 9 | [الميزات المتقدمة](../09-advanced-features/) | متقدم | 2-3 ساعات |
| 10 | [Plugins](../07-plugins/) | متقدم | ساعتان |

**[Complete Learning Roadmap ->](LEARNING-ROADMAP.md)**

---

## ابدأ في 15 دقيقة

> **ملاحظة التثبيت**: بدءاً من الإصدار v2.1.113، يأتي Claude Code كأداة منفصلة لكل منصة (macOS/Linux/Windows). يُوصى بتثبيت المثبت الأصلي (`curl -fsSL https://claude.ai/install.sh | bash`); تثبيت npm مهمل في الوثائق الرسمية؛ وافضل المثبت الأصلي، أو Homebrew (`brew install --cask claude-code`) أو WinGet (`winget install Anthropic.ClaudeCode`). وللإشارة، `npm install -g @anthropic-ai/claude-code` يستدعي نفس الأداة الأصلية المنفصلة عبر تبعية اختيارية لكل منصة وقت التثبيت. على npm 12، الذي يتخطى خطوة postinstall الخاصة بـ Claude Code افتراضياً، ينتهي هذا التثبيت بخطأ: `Error: claude native binary not installed.` — استخدم المثبت الأصلي أو تبع [إصلاح تثبيت npm 12](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install). اعتباراً من v2.1.116، تُحمّل التحميلات من `https://downloads.claude.ai/claude-code-releases` — يجب على proxies الشركات السماح بـ allowlist لهذا المضيف.

```bash
# 1. انسخ الدليل
git clone https://github.com/luongnv89/claude-howto.git
cd claude-howto

# 2. انسخ أول أمر slash الخاص بك
mkdir -p /path/to/your-project/.claude/commands
cp ../01-slash-commands/optimize.md /path/to/your-project/.claude/commands/

# 3. جرّبه — في Claude Code، اكتب:
# /optimize

# 4. جاهز لمزيد؟ اضبط ذاكرة المشروع:
cp ../02-memory/project-CLAUDE.md /path/to/your-project/CLAUDE.md

# 5. ثبّت skill:
cp -r ../03-skills/code-review-specialist ~/.claude/skills/
```

Want the full setup? Here is the **1-hour essential setup**:

```bash
# Slash commands (15 min)
cp ../01-slash-commands/*.md .claude/commands/

# Project memory (15 min)
cp ../02-memory/project-CLAUDE.md ./CLAUDE.md

# Install a skill (15 min)
cp -r ../03-skills/code-review-specialist ~/.claude/skills/

# Weekend goal: add hooks, subagents, MCP, and plugins
# Follow the learning path for guided setup
```

**[View the Full Installation Reference](#get-started-in-15-minutes)**

---

## What Can You Build With This?

| Use Case | Features You Will Combine |
|----------|------------------------|
| **Automated Code Review** | Slash Commands + Subagents + Memory + MCP |
| **Team Onboarding** | Memory + Slash Commands + Plugins |
| **CI/CD Automation** | CLI Reference + Hooks + Background Tasks |
| **Documentation Generation** | Skills + Subagents + Plugins |
| **Security Audits** | Subagents + Skills + Hooks (read-only mode) |
| **DevOps Pipelines** | Plugins + MCP + Hooks + Background Tasks |
| **Complex Refactoring** | Checkpoints + Planning Mode + Hooks |

---

## الأسئلة الشائعة

**هل هذا مجاناً؟**
نعم. مرخّص MIT، مجاني إلى الأبد. استخدمه في مشاريع شخصية أو في العمل أو في فريقك — لا توجد قيود تتجاوز تضمين إشارة الترخيص.

**هل هذا مطوّر باستمرار؟**
نعم. يتم مزامنة الدليل مع كل إصدار من Claude Code. الإصدار الحالي: v2.1.325 (نوفمبر 2026)، متوافق مع Claude Code 2.1+.

**ما الفرق بين هذا والوثائق الرسمية؟**
الوثائق الرسمية مرجعية للميزات. هذا الدليل درس مع رسوم بيانية وقوالب جاهزة ومسار تعلم تقدمي. ويشكّلان معاً بعضهما البعض — ابدأ هنا للتعلم، وارجع إلى الوثائق عند الحاجة إلى تفاصيل.

**كم يستغرق المرور على كل شيء؟**
11-13 ساعة للمسار الكامل. لكنك ستحصل على قيمة فورية خلال 15 دقيقة — فقط انسخ قالب أمر slash وجرّبه.

**هل يمكنني استخدامه مع Claude Sonnet / Haiku / Opus؟**
نعم. جميع القوالب تعمل مع Claude Fable 5.2 وClaude Fable 5.1 وClaude Fable 5 وClaude Opus 5.5 وClaude Opus 5 وClaude Sonnet 5.5 وClaude Sonnet 5 وClaude Sonnet 4.6 وClaude Opus 4.8 وClaude Haiku 5.5 وClaude Haiku 4.5.

**هل يمكنني المساهم؟**
بشكل كامل. انظر [Contributing Guide](https://github.com/luongnv89/claude-howto/blob/main/CONTRIBUTING.md) للإرشادات. نرحب بمساهمات جديدة وأمثلة وإصلاحات واقتضاءات توثيقية وقوالب مجتمعية.

**هل يمكنني قراءة هذا دون اتصال؟**
نعم. شغّل `uv run scripts/build_epub.py` لإنشاء كتاب EPUB يحتوي على كل المحتوى والرسوم البيانية.

---

## ابدأ إتقان Claude Code اليوم

أنت تملك Claude Code مثبّتاً بالفعل. الوحيد بينك وبين الإنتاجية 10x هو معرفة كيفية استخدامه. هذا الدليل يقدّم لك المسار المنظم، والتفسيرات البصرية، والقوالب للنسخ واللصق للوصول إلى هناك.

مرخّص MIT. مجاني إلى الأبد. انسخه، واشقِه، واجعله خاصاً بك.

**[Start the Learning Path ->](LEARNING-ROADMAP.md)** | **[Browse the Feature Catalog](CATALOG.md)** | **[Get Started in 15 Minutes](#get-started-in-15-minutes)**

---

<details>
<summary>Quick Navigation — All Features</summary>

| Feature | Description | Folder |
|---------|-------------|--------|
| **Feature Catalog** | Complete reference with installation commands | [CATALOG.md](CATALOG.md) |
| **Slash Commands** | User-invoked shortcuts | [../01-slash-commands/](../01-slash-commands/) |
| **Memory** | Persistent context | [../02-memory/](../02-memory/) |
| **Skills** | Reusable capabilities | [../03-skills/](../03-skills/) |
| **Subagents** | Specialized AI assistants | [../04-subagents/](../04-subagents/) |
| **MCP Protocol** | External tool access | [../05-mcp/](../05-mcp/) |
| **Hooks** | Event-driven automation | [../06-hooks/](../06-hooks/) |
| **Plugins** | Bundled features | [../07-plugins/](../07-plugins/) |
| **Checkpoints** | Session snapshots & rewind | [../08-checkpoints/](../08-checkpoints/) |
| **Advanced Features** | Planning, thinking, background tasks | [../09-advanced-features/](../09-advanced-features/) |
| **CLI Reference** | Commands, flags, and options | [../10-cli/](../10-cli/) |
| **Blog Posts** | Real-world usage examples | [Blog Posts](https://medium.com/@luongnv89) |

</details>

<details>
<summary>Feature Comparison</summary>

| Feature | Invocation | Persistence | Best For |
|---------|-----------|------------|----------|
| **Slash Commands** | Manual (`/cmd`) | Session only | Quick shortcuts |
| **Memory** | Auto-loaded | Cross-session | Long-term learning |
| **Skills** | Auto-invoked | Filesystem | Automated workflows |
| **Subagents** | Auto-delegated | Isolated context | Task distribution |
| **MCP Protocol** | Auto-queried | Real-time | Live data access |
| **Hooks** | Event-triggered | Configured | Automation & validation |
| **Plugins** | One command | All features | Complete solutions |
| **Checkpoints** | Manual/Auto | Session-based | Safe experimentation |
| **Planning Mode** | Manual/Auto | Plan phase | Complex implementations |
| **Background Tasks** | Manual | Task duration | Long-running operations |
| **CLI Reference** | Terminal commands | Session/Script | Automation & scripting |

</details>

<details>
<summary>Installation Quick Reference</summary>

```bash
# Slash Commands
cp ../01-slash-commands/*.md .claude/commands/

# Memory
cp ../02-memory/project-CLAUDE.md ./CLAUDE.md

# Skills
cp -r ../03-skills/code-review-specialist ~/.claude/skills/

# Subagents
cp ../04-subagents/*.md .claude/agents/

# MCP
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"

# Hooks
mkdir -p ~/.claude/hooks
cp ../06-hooks/*.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh

# Plugins (load a local plugin from the repo root)
claude --plugin-dir ./../07-plugins/pr-review

# Checkpoints (auto-enabled, configure in settings)
# See ../../08-checkpoints/README.md

# Advanced Features (configure in settings)
# See ../09-advanced-features/config-examples.json

# CLI Reference (no installation needed)
# See ../../10-cli/README.md for usage examples
```

</details>

<details>
<summary>01. Slash Commands</summary>

**Location**: [../01-slash-commands/](../01-slash-commands/)

**What**: User-invoked shortcuts stored as Markdown files

**Examples**:
- `optimize.md` - Code optimization analysis
- `pr.md` - Pull request preparation
- `generate-api-docs.md` - API documentation generator

**Installation**:
```bash
cp ../01-slash-commands/*.md /path/to/project/.claude/commands/
```

**Usage**:
```
/optimize
/pr
/generate-api-docs
```

**Learn More**: [Discovering Claude Code Slash Commands](https://medium.com/@luongnv89/discovering-claude-code-slash-commands-cdc17f0dfb29)

</details>

<details>
<summary>02. Memory</summary>

**Location**: [../02-memory/](../02-memory/)

**What**: Persistent context across sessions

**Examples**:
- `project-CLAUDE.md` - Team-wide project standards
- `directory-api-CLAUDE.md` - Directory-specific rules
- `personal-CLAUDE.md` - Personal preferences

**Installation**:
```bash
# Project memory
cp ../02-memory/project-CLAUDE.md /path/to/project/CLAUDE.md

# Directory memory
cp ../02-memory/directory-api-CLAUDE.md /path/to/project/src/api/CLAUDE.md

# Personal memory
cp ../02-memory/personal-CLAUDE.md ~/.claude/CLAUDE.md
```

**Usage**: Automatically loaded by Claude

</details>

<details>
<summary>03. Skills</summary>

**Location**: [../03-skills/](../03-skills/)

**What**: Reusable, auto-invoked capabilities with instructions and scripts

**Examples**:
- `code-review-specialist/` - Comprehensive code review with scripts
- `brand-voice/` - Brand voice consistency checker
- `doc-generator/` - API documentation generator

**Installation**:
```bash
# Personal skills
cp -r ../03-skills/code-review-specialist ~/.claude/skills/

# Project skills
cp -r ../03-skills/code-review-specialist /path/to/project/.claude/skills/
```

**Usage**: Automatically invoked when relevant

</details>

<details>
<summary>04. Subagents</summary>

**Location**: [../04-subagents/](../04-subagents/)

**What**: Specialized AI assistants with isolated contexts and custom prompts

**Examples**:
- `code-reviewer.md` - Comprehensive code quality analysis
- `test-engineer.md` - Test strategy and coverage
- `documentation-writer.md` - Technical documentation
- `secure-reviewer.md` - Security-focused review (read-only)
- `implementation-agent.md` - Full feature implementation

**Installation**:
```bash
cp ../04-subagents/*.md /path/to/project/.claude/agents/
```

**Usage**: Automatically delegated by main agent

</details>

<details>
<summary>05. MCP Protocol</summary>

**Location**: [../05-mcp/](../05-mcp/)

**What**: Model Context Protocol for accessing external tools and APIs

**Examples**:
- `github-mcp.json` - GitHub integration
- `database-mcp.json` - Database queries (point `DATABASE_URL` at a SELECT-only user; see [read-only setup](../../05-mcp/README.md#example-2-database-mcp-setup))
- `filesystem-mcp.json` - File operations
- `multi-mcp.json` - Multiple MCP servers

**Installation**:
```bash
# Set environment variables
export DATABASE_URL="postgresql://..."

# Add MCP server via CLI
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"

# Or add to project .mcp.json manually (see ../05-mcp/ for examples)
```

**Usage**: MCP tools are automatically available to Claude once configured

</details>

<details>
<summary>06. Hooks</summary>

**Location**: [../06-hooks/](../06-hooks/)

**What**: Event-driven shell commands that execute automatically in response to Claude Code events

**Examples**:
- `format-code.sh` - Auto-format code after writing
- `pre-commit.sh` - Run tests before commits
- `security-scan.sh` - Scan for security issues
- `log-bash.sh` - Log all bash commands
- `validate-prompt.sh` - Validate user prompts
- `notify-team.sh` - Send notifications on events

**Installation**:
```bash
mkdir -p ~/.claude/hooks
cp ../06-hooks/*.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh
```

Configure hooks in `~/.claude/settings.json`:
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          { "type": "command", "command": "~/.claude/hooks/format-code.sh" },
          { "type": "command", "command": "~/.claude/hooks/security-scan.sh" }
        ]
      }
    ]
  }
}
```

**Usage**: Hooks execute automatically on events

**Hook Types** (5): `command`, `http`, `prompt`, `mcp_tool`, `agent` — how a hook runs.

**Hook Events** (33, in 4 categories) — when it runs:
- **Tool Hooks**: `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `PermissionRequest`, `PermissionDenied`
- **Session Hooks**: `SessionStart`, `Setup`, `SessionEnd`, `Stop`, `StopFailure`, `SubagentStart`, `SubagentStop`
- **Task Hooks**: `UserPromptSubmit`, `UserPromptExpansion`, `MessageDisplay`, `TaskCompleted`, `TaskCreated`, `TeammateIdle` — `TaskCompleted` and `TaskCreated` only fire when the todo tools are enabled, which is available by default only on Claude 3.x models, Opus 4 through 4.7, Sonnet 4 through 4.6, and Haiku 4.5 (`CLAUDE_CODE_ENABLE_TODO_TOOLS=1` restores them)
- **Lifecycle Hooks**: `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `PreCompact`, `PostCompact`, `PreModelSwitch`, `PostModelSwitch`, `WorktreeCreate`, `WorktreeRemove`, `Notification`, `InstructionsLoaded`, `Elicitation`, `ElicitationResult`

</details>

<details>
<summary>07. Plugins</summary>

**Location**: [../07-plugins/](../07-plugins/)

**What**: Bundled collections of commands, agents, MCP, and hooks

**Examples**:
- `pr-review/` - Complete PR review workflow
- `devops-automation/` - Deployment and monitoring
- `documentation/` - Documentation generation

**Installation**:
```bash
# From the repo root (this repo ships no marketplace, so /plugin install does not apply)
claude --plugin-dir ./../07-plugins/pr-review
claude --plugin-dir ./../07-plugins/devops-automation
claude --plugin-dir ./../07-plugins/documentation
```

**Usage**: Use bundled slash commands and features

</details>

<details>
<summary>08. Checkpoints and Rewind</summary>

**Location**: [../08-checkpoints/](../08-checkpoints/)

**What**: Save conversation state and rewind to previous points to explore different approaches

**Key Concepts**:
- **Checkpoint**: Snapshot of conversation state
- **Rewind**: Return to previous checkpoint
- **Branch Point**: Explore multiple approaches from same checkpoint

**Usage**:
```
# Checkpoints are created automatically with every user prompt
# To rewind, press Esc twice or use:
/rewind

# Then choose from six options:
# 1. Restore code and conversation
# 2. Restore conversation
# 3. Restore code
# 4. Summarize from here
# 5. Summarize up to here
# 6. Never mind
```

**Use Cases**:
- Try different implementation approaches
- Recover from mistakes
- Safe experimentation
- Compare alternative solutions
- A/B testing different designs

</details>

<details>
<summary>09. Advanced Features</summary>

**Location**: [../09-advanced-features/](../09-advanced-features/)

**What**: Advanced capabilities for complex workflows and automation

**Includes**:
- **Planning Mode** — Create detailed implementation plans before coding
- **Extended Thinking** — Deep reasoning for complex problems (toggle with `Alt+T` / `Option+T`)
- **Background Tasks** — Run long operations without blocking
- **Permission Modes** — `manual` (config value `default`), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`
- **Headless Mode** — Run Claude Code in CI/CD: `claude -p "Run tests and generate report" --permission-mode auto`
- **Session Management** — `/resume`, `/rename`, `/fork`, `/branch`, `claude -c`, `claude -r`
- **Configuration** — Customize behavior in `~/.claude/settings.json`

See [config-examples.json](../09-advanced-features/config-examples.json) for complete configurations.

</details>

<details>
<summary>10. CLI Reference</summary>

**Location**: [../10-cli/](../10-cli/)

**What**: Complete command-line interface reference for Claude Code

**Quick Examples**:
```bash
# Interactive mode
claude "explain this project"

# Print mode (non-interactive)
claude -p "review this code"

# Process file content
cat error.log | claude -p "explain this error"

# JSON output for scripts
claude -p --output-format json "list functions"

# Resume session
claude -r "feature-auth" "continue implementation"
```

**Use Cases**: CI/CD pipeline integration, script automation, batch processing, multi-session workflows, custom agent configurations

</details>

<details>
<summary>Example Workflows</summary>

### Complete Code Review Workflow

```markdown
# Uses: Slash Commands + Subagents + Memory + MCP

User: /review-pr

Claude:
1. Loads project memory (coding standards)
2. Fetches PR via GitHub MCP
3. Delegates to code-reviewer subagent
4. Delegates to test-engineer subagent
5. Synthesizes findings
6. Provides comprehensive review
```

### Automated Documentation

```markdown
# Uses: Skills + Subagents + Memory

User: "Generate API documentation for the auth module"

Claude:
1. Loads project memory (doc standards)
2. Detects doc generation request
3. Auto-invokes doc-generator skill
4. Delegates to api-documenter subagent
5. Creates comprehensive docs with examples
```

### DevOps Deployment

```markdown
# Uses: Plugins + Subagents + Hooks

User: /devops-automation:deploy production

Claude:
1. Runs pre-deploy hook (validates environment)
2. Delegates to deployment-specialist subagent
3. Runs the deploy script (kubectl)
4. Monitors progress
5. Runs post-deploy hook (health checks)
6. Reports status
```

</details>

<details>
<summary>Directory Structure</summary>

```bash
├── ../01-slash-commands/
│   ├── optimize.md
│   ├── pr.md
│   ├── generate-api-docs.md
│   └── README.md
├── ../02-memory/
│   ├── project-CLAUDE.md
│   ├── directory-api-CLAUDE.md
│   ├── personal-CLAUDE.md
│   └── README.md
├── ../03-skills/
│   ├── code-review-specialist/
│   │   ├── SKILL.md
│   │   ├── scripts/
│   │   └── templates/
│   ├── brand-voice/
│   │   ├── SKILL.md
│   │   └── templates/
│   ├── doc-generator/
│   │   ├── SKILL.md
│   │   └── generate-docs.py
│   └── README.md
├── ../04-subagents/
│   ├── code-reviewer.md
│   ├── test-engineer.md
│   ├── documentation-writer.md
│   ├── secure-reviewer.md
│   ├── implementation-agent.md
│   └── README.md
├── ../05-mcp/
│   ├── github-mcp.json
│   ├── database-mcp.json
│   ├── filesystem-mcp.json
│   ├── multi-mcp.json
│   └── README.md
├── ../06-hooks/
│   ├── format-code.sh
│   ├── pre-commit.sh
│   ├── security-scan.sh
│   ├── log-bash.sh
│   ├── validate-prompt.sh
│   ├── notify-team.sh
│   └── README.md
├── ../07-plugins/
│   ├── pr-review/
│   ├── devops-automation/
│   ├── documentation/
│   └── README.md
├── ../08-checkpoints/
│   ├── checkpoint-examples.md
│   └── README.md
├── ../09-advanced-features/
│   ├── config-examples.json
│   ├── planning-mode-examples.md
│   └── README.md
├── ../10-cli/
│   └── README.md
└── README.md (this file)
```

</details>

<details>
<summary>Best Practices</summary>

### Do's
- Start simple with slash commands
- Add features incrementally
- Use memory for team standards
- Test configurations locally first
- Document custom implementations
- Version control project configurations
- Share plugins with team

### Don'ts
- Don't create redundant features
- Don't hardcode credentials
- Don't skip documentation
- Don't over-complicate simple tasks
- Don't ignore security best practices
- Don't commit sensitive data

</details>

<details>
<summary>Troubleshooting</summary>

### Feature Not Loading
1. Check file location and naming
2. Verify YAML frontmatter syntax
3. Check file permissions
4. Review Claude Code version compatibility

### MCP Connection Failed
1. Verify environment variables
2. Check MCP server installation
3. Test credentials
4. Review network connectivity

### Subagent Not Delegating
1. Check tool permissions
2. Verify agent description clarity
3. Review task complexity
4. Test agent independently

</details>

<details>
<summary>Testing</summary>

This project includes comprehensive automated testing:

- **Unit Tests**: Python tests using pytest (Python 3.10, 3.11, 3.12)
- **Code Quality**: Linting and formatting with Ruff
- **Security**: Vulnerability scanning with Bandit
- **Type Checking**: Static type analysis with mypy
- **Build Verification**: EPUB generation testing
- **Coverage Tracking**: Codecov integration

```bash
# Install development dependencies
uv pip install -r scripts/requirements-dev.txt

# Run all unit tests
pytest scripts/tests/ -v

# Run tests with coverage report
pytest scripts/tests/ -v --cov=scripts --cov-report=html

# Run code quality checks
ruff check scripts/
ruff format --check scripts/

# Run security scan
bandit -c scripts/pyproject.toml -r scripts/ --exclude scripts/tests/

# Run type checking
mypy scripts/ --ignore-missing-imports
```

Tests run automatically on every push to `main`/`develop` and every PR to `main`. See [TESTING.md](https://github.com/luongnv89/claude-howto/blob/main/.github/TESTING.md) for detailed information.

</details>

<details>
<summary>EPUB Generation</summary>

Want to read this guide offline? Generate an EPUB ebook:

```bash
uv run scripts/build_epub.py
```

This creates `claude-howto-guide.epub` with all content, including rendered Mermaid diagrams.

See [scripts/README.md](https://github.com/luongnv89/claude-howto/blob/main/scripts/README.md) for more options.

</details>

<details>
<summary>Contributing</summary>

Found an issue or want to contribute an example? We'd love your help!

**Please read [Contributing Guide](https://github.com/luongnv89/claude-howto/blob/main/CONTRIBUTING.md) for detailed guidelines on:**
- Types of contributions (examples, docs, features, bugs, feedback)
- How to set up your development environment
- Directory structure and how to add content
- Writing guidelines and best practices
- Commit and PR process

**Our Community Standards:**
- [CODE_OF_CONDUCT.md](https://github.com/luongnv89/claude-howto/blob/main/CODE_OF_CONDUCT.md) - How we treat each other
- [SECURITY.md](https://github.com/luongnv89/claude-howto/blob/main/SECURITY.md) - Security policy and vulnerability reporting

### Reporting Security Issues

If you discover a security vulnerability, please report it responsibly:

1. **Use GitHub Private Vulnerability Reporting**: https://github.com/luongnv89/claude-howto/security/advisories
2. **Or read** [.github/SECURITY_REPORTING.md](https://github.com/luongnv89/claude-howto/blob/main/.github/SECURITY_REPORTING.md) for detailed instructions
3. **Do NOT** open a public issue for security vulnerabilities

Quick start:
1. Fork and clone the repository
2. Create a descriptive branch (`add/feature-name`, `fix/bug`, `docs/improvement`)
3. Make your changes following the guidelines
4. Submit a pull request with a clear description

**Need help?** Open an issue or discussion, and we'll guide you through the process.

</details>

<details>
<summary>Additional Resources</summary>

- [Claude Code Documentation](https://code.claude.com/docs/en/overview)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
- [Skills Repository](https://github.com/luongnv89/skills) - Collection of ready-to-use skills
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)
- [Boris Cherny's Claude Code Workflow](https://x.com/bcherny/status/2007179832300581177) - The creator of Claude Code shares his systematized workflow: parallel agents, shared CLAUDE.md, Plan mode, slash commands, subagents, and verification hooks for autonomous long-running sessions.

</details>

---

## المساهمات

We welcome contributions! Please see our [Contributing Guide](https://github.com/luongnv89/claude-howto/blob/main/CONTRIBUTING.md) for details on how to get started.

---

## الترخيص

MIT License - see [LICENSE](LICENSE). Free to use, modify, and distribute. The only requirement is including the license notice.

---

**آخر تحديث**: November 14, 2026
**Claude Code Version**: 2.1.325
**المصادر**:
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/overview
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/permission-modes
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://github.com/anthropics/claude-code/releases
- https://github.com/anthropics/claude-code/releases/tag/v2.1.154
- https://code.claude.com/docs/en/model-config
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://github.com/anthropics/claude-code/releases/tag/v2.1.296
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/mcp
- https://code.claude.com/docs/en/plugins/install
- https://code.claude.com/docs/en/checkpointing
- https://github.com/anthropics/claude-code

**Compatible Models**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
