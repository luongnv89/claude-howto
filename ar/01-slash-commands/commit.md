---
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*), Bash(git diff:*)
argument-hint: [message]
description: إنشاء git commit مع السياق
---

## السياق

- حالة git الحالية: !`git status`
- الفروقات (diff) الحالية: !`git diff HEAD`
- الفرع الحالي: !`git branch --show-current`
- أحدث الـ commits: !`git log --oneline -10`

## مهمتك

بناءً على التغييرات أعلاه، أنشئ git commit واحداً.

إذا تم تمرير رسالة عبر المعاملات (arguments)، استخدمها: $ARGUMENTS

وإلا، حلّل التغييرات وأنشئ رسالة commit مناسبة تتبع تنسيق conventional commits:
- `feat:` للميزات الجديدة
- `fix:` لإصلاح الأخطاء
- `docs:` لتغييرات التوثيق
- `refactor:` لإعادة هيكلة الكود
- `test:` لإضافة الاختبارات
- `chore:` لمهام الصيانة

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/commands
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
