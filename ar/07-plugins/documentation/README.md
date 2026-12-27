<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../../resources/logos/claude-howto-logo.svg">
</picture>

# إضافة التوثيق (Documentation Plugin)

توليد وصيانة شاملة للتوثيق لمشروعك.

## الميزات

✅ توليد توثيق API
✅ إنشاء وتحديث ملفات README
✅ مزامنة التوثيق
✅ تحسين تعليقات الشيفرة البرمجية
✅ توليد الأمثلة

## التثبيت

```bash
claude --plugin-dir ./07-plugins/documentation
```

تحقق من الإضافة قبل تحميلها:

```bash
claude plugin validate ./07-plugins/documentation
```

## ما تتضمنه الإضافة

### أوامر السلاش

تُسبَق أوامر الإضافة بنطاق اسم الإضافة `name` من `plugin.json`:

- `/documentation:generate-api-docs` - توليد توثيق API
- `/documentation:generate-readme` - إنشاء أو تحديث README
- `/documentation:sync-docs` - مزامنة التوثيق مع تغييرات الشيفرة
- `/documentation:validate-docs` - التحقق من صحة التوثيق

### الوكلاء الفرعيون
- `api-documenter` - أخصائي توثيق API
- `code-commentator` - تحسين تعليقات الشيفرة
- `example-generator` - إنشاء أمثلة الشيفرة

### القوالب (Templates)
- `api-endpoint.md` - قالب توثيق نقاط نهاية API
- `function-docs.md` - قالب توثيق الدوال
- `adr-template.md` - قالب سجل القرارات المعمارية (ADR)

### خوادم MCP

يصرّح `.mcp.json` عن خادم واحد، `github`: خادم MCP الرسمي لـ GitHub (`ghcr.io/github/github-mcp-server`)، يعمل عبر Docker في وضع القراءة فقط. الصورة مثبتة على وسم [الإصدار v2.1.0](https://github.com/github/github-mcp-server/releases/tag/v2.1.0)؛ غيّر الوسم في `.mcp.json` للترقية. ويظهر باسم `plugin:documentation:github` في `/mcp`.

## الاستخدام

### توليد توثيق API
```text
/documentation:generate-api-docs
```

### إنشاء README
```text
/documentation:generate-readme
```

### مزامنة التوثيق
```text
/documentation:sync-docs
```

### التحقق من التوثيق
```text
/documentation:validate-docs
```

## المتطلبات

- Claude Code 2.1+
- Docker ورمز وصول شخصي لـ GitHub (اختياري، لخادم GitHub MCP)

## مثال على سير العمل

```text
User: /documentation:generate-api-docs

Claude:
1. Scans all API endpoints in /src/api/
2. Delegates to api-documenter subagent
3. Extracts function signatures and JSDoc
4. Organizes by module/endpoint
5. Uses api-endpoint.md template
6. Generates comprehensive markdown docs
7. Includes curl, JavaScript, and Python examples

Result:
✅ API documentation generated
📄 Files created:
   - docs/api/users.md
   - docs/api/auth.md
   - docs/api/products.md
📊 Coverage: 23/23 endpoints documented
```

## استخدام القوالب

### قالب نقطة نهاية API
يُستخدم لتوثيق نقاط نهاية REST API مع أمثلة كاملة.

### قالب توثيق الدوال
يُستخدم لتوثيق الدوال/الأساليب الفردية.

### قالب ADR
يُستخدم لتوثيق القرارات المعمارية.

## الإعداد

قم بإعداد رمز GitHub لمزامنة التوثيق:
```bash
export GITHUB_TOKEN="your_github_token"
```

يمرره `.mcp.json` إلى الخادم كـ `GITHUB_PERSONAL_ACCESS_TOKEN`، وهو المتغير الذي يقرأه الخادم. شغّل `/mcp` للتحقق من اتصال `plugin:documentation:github`. وبدون رمز، تظل الأوامر تعمل على الملفات المحلية.

## أفضل الممارسات

- أبقِ التوثيق قريباً من الشيفرة البرمجية
- حدّث التوثيق مع تغييرات الشيفرة
- ضمّن أمثلة عملية
- تحقّق من الصحة بانتظام
- استخدم القوالب لتحقيق الاتساق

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
