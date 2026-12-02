---
name: setup-ci-cd
description: تطبيق خطافات pre-commit و GitHub Actions لضمان الجودة
---

# إعداد خط أنابيب CI/CD

نفّذ بوابات جودة DevOps شاملة تتناسب مع نوع المشروع:

1. **تحليل المشروع**: اكتشف اللغة (أو اللغات)، وإطار العمل، ونظام البناء، والأدوات الموجودة
2. **تهيئة خطافات pre-commit** بأدوات خاصة باللغة:
   - التنسيق (Formatting): Prettier/Black/gofmt/rustfmt/إلخ.
   - الفحص (Linting): ESLint/Ruff/golangci-lint/Clippy/إلخ.
   - الأمان: Bandit/gosec/cargo-audit/npm audit/إلخ.
   - فحص الأنواع (Type checking): TypeScript/mypy/flow (إن وجد)
   - الاختبارات: تشغيل مجموعات الاختبار ذات الصلة
3. **إنشاء سير عمل GitHub Actions** (`.github/workflows/`):
   - محاكاة فحوصات pre-commit عند الدفع/طلب السحب (push/PR)
   - مصفوفة متعددة الإصدارات/المنصات (إن وجدت)
   - التحقق من البناء والاختبار
   - خطوات النشر (إذا لزم الأمر)
4. **التحقق من خط الأنابيب**: اختبر محلياً، أنشئ PR تجريبياً، وتأكد من اجتياز جميع الفحوصات

استخدم أدوات مجانية/مفتوحة المصدر. احترم الإعدادات الموجودة. حافظ على سرعة التنفيذ.

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/commands
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
