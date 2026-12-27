<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../../resources/logos/claude-howto-logo.svg">
</picture>

# إضافة مراجعة طلبات السحب (PR Review Plugin)

سير عمل كامل لمراجعة طلبات السحب (PR) مع فحوصات الأمان والاختبارات والتوثيق.

## الميزات

✅ تحليل الأمان
✅ فحص تغطية الاختبارات
✅ التحقق من التوثيق
✅ تقييم جودة الشيفرة البرمجية
✅ تحليل تأثير الأداء

## التثبيت

```bash
claude --plugin-dir ./07-plugins/pr-review
```

تحقق من الإضافة قبل تحميلها:

```bash
claude plugin validate ./07-plugins/pr-review
```

## ما تتضمنه الإضافة

```text
pr-review/
├── .claude-plugin/
│   └── plugin.json      # "name": "pr-review" sets the command prefix
├── commands/            # each file becomes /pr-review:<file>
├── agents/
├── hooks/
│   ├── hooks.json       # registers pre-review.js
│   └── pre-review.js
└── .mcp.json            # GitHub MCP server
```

### أوامر السلاش

تُسبَق أوامر الإضافة بنطاق اسم الإضافة `name` من `plugin.json`:

- `/pr-review:review-pr` - مراجعة شاملة لطلب السحب
- `/pr-review:check-security` - مراجعة مركزة على الأمان
- `/pr-review:check-tests` - تحليل تغطية الاختبارات

### الوكلاء الفرعيون
- `security-reviewer` - اكتشاف الثغرات الأمنية
- `test-checker` - تحليل تغطية الاختبارات
- `performance-analyzer` - تقييم تأثير الأداء

### خوادم MCP

يصرّح `.mcp.json` عن خادم واحد، `github`: خادم MCP الرسمي لـ GitHub (`ghcr.io/github/github-mcp-server`)، يعمل عبر Docker في وضع القراءة فقط. الصورة مثبتة على وسم [الإصدار v2.1.0](https://github.com/github/github-mcp-server/releases/tag/v2.1.0)؛ غيّر الوسم في `.mcp.json` للترقية. ويظهر باسم `plugin:pr-review:github` في `/mcp`.

### الخطافات (Hooks)

يسجّل `hooks/hooks.json` ملف `pre-review.js` على حدث `UserPromptExpansion`، مع مطابق للأوامر الثلاثة أعلاه. يقبل المطابق كلاً من `pr-review:review-pr` (الـ `command_name` الذي يرسله Claude Code 2.1.322 لأمر إضافة) و`review-pr` المجرد. وعندما تكتب أياً منها، يقوم الخطاف بما يلي:

- يحظر الأمر (رمز الخروج 2) عندما لا يكون المجلد الحالي مستودع git
- بخلاف ذلك، يضيف الفرع الحالي (أو ملاحظة بأن HEAD منفصل، أو أن المستودع لا يحتوي على التزامات بعد)، وملاحظة حول التغييرات غير الملتزم بها، إلى سياق Claude
- في مستودع مجرد (bare repository) أو داخل `.git`، يضيف فقط ملاحظة بأنه لا توجد شجرة عمل لمراجعتها

## الاستخدام

### مراجعة PR الأساسية
```text
/pr-review:review-pr
```

### فحص الأمان فقط
```text
/pr-review:check-security
```

### فحص تغطية الاختبارات
```text
/pr-review:check-tests
```

## المتطلبات

- Claude Code 2.1+
- Node.js (لتشغيل النص البرمجي للخطاف)
- Docker (لتشغيل خادم GitHub MCP)
- رمز وصول شخصي لـ GitHub
- مستودع Git

## الإعداد

عيّن رمز GitHub الخاص بك قبل بدء Claude Code:
```bash
export GITHUB_TOKEN="your_github_token"
```

يمرره `.mcp.json` إلى الخادم كـ `GITHUB_PERSONAL_ACCESS_TOKEN`، وهو المتغير الذي يقرأه الخادم. شغّل `/mcp` للتحقق من اتصال `plugin:pr-review:github`.

## مثال على سير العمل

```text
User: /pr-review:review-pr

Claude:
1. pre-review hook checks the git repository and adds the branch to context
2. Fetches PR data via GitHub MCP
3. Delegates security review to security-reviewer subagent
4. Delegates testing to test-checker subagent
5. Delegates performance to performance-analyzer subagent
6. Synthesizes all findings
7. Provides comprehensive review report

Result:
✅ Security: No critical issues found
⚠️  Testing: Coverage is 65%, recommend 80%+
✅ Performance: No significant impact
📝 Recommendations: Add tests for edge cases
```

---

**آخر تحديث**: 18 أكتوبر 2026
**إصدار Claude Code**: 2.1.302
**المصادر**:
- https://code.claude.com/docs/en/plugins
- https://github.com/anthropics/claude-code/releases/tag/v2.1.131
- https://github.com/anthropics/claude-code/releases/tag/v2.1.138
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/plugins/cli-reference
- https://code.claude.com/docs/en/plugins/install
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
