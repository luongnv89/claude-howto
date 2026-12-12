---
description: إنشاء توثيق شامل لواجهة برمجة التطبيقات (API) من الكود المصدري
---

# مولّد توثيق API

أنشئ توثيق API من خلال:

1. فحص جميع الملفات في `/src/api/`
2. استخراج تواقيع الدوال (function signatures) وتعليقات JSDoc
3. التنظيم حسب نقطة النهاية/الوحدة
4. إنشاء ملف markdown مع أمثلة
5. تضمين مخططات الطلب والاستجابة (request/response schemas)
6. إضافة توثيق الأخطاء

تنسيق المخرجات:
- ملف Markdown في `/docs/api.md`
- تضمين أمثلة `curl` لجميع نقاط النهاية
- إضافة أنواع TypeScript

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/commands
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
