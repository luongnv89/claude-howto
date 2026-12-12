# بطاقة المرجع السريعة لميزات Claude Code

## أوامر التثبيت السريعة

### أوامر Slash

```bash
# تثبيت جميع الأوامر
cp ../01-slash-commands/*.md .claude/commands/

# تثبيت أمر محدد
cp ../01-slash-commands/optimize.md .claude/commands/
```

### الذاكرة

```bash
# ذاكرة مشروع
cp ../02-memory/project-CLAUDE.md ./CLAUDE.md

# ذاكرة شخصية
cp ../02-memory/personal-CLAUDE.md ~/.claude/CLAUDE.md
```

### Skills

```bash
# Skill شخصي
cp -r ../03-skills/code-review-specialist ~/.claude/skills/

# Skill مشروع
cp -r ../03-skills/code-review-specialist /path/to/project/.claude/skills/
```

### Subagents

```bash
# تثبيت جميع الوكلاء
cp ../04-subagents/*.md /path/to/project/.claude/agents/

# أو تثبيت وكيل محدد
cp ../04-subagents/code-reviewer.md /path/to/project/.claude/agents/
```

### MCP

```bash
# تعيين البيانات الرصيدية
export DATABASE_URL="postgresql://..."

# إضافة خادم MCP عبر CLI
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"

# أو إضافة يدوياً لمشروع .mcp.json
```

### Hooks

```bash
# تثبيت Hooks
mkdir -p ~/.claude/hooks
cp ../06-hooks/*.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh

# الإعداد في settings
# ~/.claude/settings.json
```

### Plugins

```bash
# تحميل plugin لجلسة واحدة
claude --plugin-dir ./../07-plugins/pr-review
```

### Checkpoints

```bash
# Checkpoints تُنشأ تلقائياً مع كل أمر مستخدم
# للعودة، اضغط Esc مرتين أو استخدم /rewind
# ثم اختر أحد الخيارات
```

### Advanced Features

```bash
# إعداد التخطيط
# Planning mode: إنشاء خطط تنفيذية قبل الكود

# أوضاع الأذونات
# manual         - اطلب الموافقة على كل إجراء (قيمة الإعداد "default")
# acceptEdits    - قبول تلقائي لتعديلات الملفات، واطلب بقية
# plan           - تحليل للقراءة فقط، بدون تعديلات
# auto           - جهاز فرعي يقرر الأذونات تلقائياً
# dontAsk        - تشغيل الأدوات المقررة مسبقاً فقط
# bypassPermissions - قبول جميع الإجراءات

# وضع CI/CD
claude -p "Run tests and generate report" --permission-mode auto
```

---

## دليل اختيار الميزة

| الميزة | الاستدعاء | الاستمرارية | الأفضل لـ |
|--------|-----------|------------|-----------|
| Slash Commands | يدوي (/cmd) | جلسة | اختصارات سريعة |
| Memory | تلقائي | عبر الجلسات | تعلم طويل المدى |
| Skills | تلقائي | نظام ملفات | سير عمل آلي |
| Subagents | توجيه تلقائي | سياق منفصل | توزيع المهام |
| MCP | استعلام تلقائي | فوري | بيانات حية |
| Hooks | مستند حدث | مهيّأ | أتمتة |
| Plugins | أمر واحد | كل الميزات | حلول متكاملة |

---

## التثبيت الكامل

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

# Plugins
claude --plugin-dir ./../07-plugins/pr-review

# Checkpoints
# تُنشأ تلقائياً؛ للعودة استخدم /rewind

# Advanced
# See ../09-advanced-features/config-examples.json
```

---

## موارد إضافية

- [Claude Code Documentation](https://code.claude.com/docs/en/overview)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
- [EPUB Generation](#التثبيت-الكامل) — توليد كتاب EPUB
