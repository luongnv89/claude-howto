---
description: تنظيف الكود، وتجهيز التغييرات (stage)، وإعداد طلب سحب (Pull Request)
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git diff:*), Bash(npm test:*), Bash(npm run lint:*)
---

# قائمة التحقق لإعداد طلب السحب (Pull Request)

قبل إنشاء PR، نفّذ هذه الخطوات:

1. تشغيل الفحص والتنسيق (linting): `prettier --write .`
2. تشغيل الاختبارات: `npm test`
3. مراجعة فروقات git: `git diff HEAD`
4. تجهيز التغييرات: `git add .`
5. إنشاء رسالة commit تتبع conventional commits:
   - `fix:` لإصلاح الأخطاء
   - `feat:` للميزات الجديدة
   - `docs:` للتوثيق
   - `refactor:` لإعادة هيكلة الكود
   - `test:` لإضافة الاختبارات
   - `chore:` للصيانة

6. توليد ملخص PR يتضمن:
   - ما الذي تغير
   - سبب التغيير
   - الاختبارات التي أُجريت
   - التأثيرات المحتملة

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/commands
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
