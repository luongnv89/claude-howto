# معايير وحدة API

يكمّل هذا الملف ملف `CLAUDE.md` الجذري لكل ما هو موجود في `/src/api/`. يتم دمج ملفات الذاكرة (concatenated) ولا يتم تجاوزها — لا يزال ملف `CLAUDE.md` الجذري سارياً، ويحمّل Claude Code هذا الملف عند الطلب عندما يقرأ أو يكتب أو يعدّل ملفات في هذا المسار الفرعي.

## المعايير الخاصة بـ API

### التحقق من الطلبات (Request Validation)
- استخدم Zod للتحقق من المخطط (schema validation)
- تحقق دائماً من المدخلات
- أعد رمز الحالة 400 مع أخطاء التحقق
- ضمّن تفاصيل الأخطاء على مستوى الحقل

### المصادقة (Authentication)
- تتطلب جميع نقاط النهاية رمز JWT
- يُمرر الرمز في ترويسة `Authorization`
- تنتهي صلاحية الرمز بعد 24 ساعة
- نفّذ آلية رمز التحديث (refresh token)

### تنسيق الاستجابة (Response Format)

يجب أن تتبع جميع الاستجابات هذه البنية:

```json
{
  "success": true,
  "data": { /* actual data */ },
  "timestamp": "2025-11-06T10:30:00Z",
  "version": "1.0"
}
```

استجابات الأخطاء:
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "User message",
    "details": { /* field errors */ }
  },
  "timestamp": "2025-11-06T10:30:00Z"
}
```

### ترقيم الصفحات (Pagination)
- استخدم ترقيم الصفحات المعتمد على المؤشر (cursor-based pagination) وليس الإزاحة (offset)
- ضمّن القيمة المنطقية `hasMore`
- حدد الحد الأقصى لحجم الصفحة بـ 100
- حجم الصفحة الافتراضي: 20

### تحديد المعدل (Rate Limiting)
- 1000 طلب في الساعة للمستخدمين المصادق عليهم
- 100 طلب في الساعة لنقاط النهاية العامة
- أعد رمز الحالة 429 عند تجاوز الحد
- ضمّن ترويسة `retry-after`

### التخزين المؤقت (Caching)
- استخدم Redis لتخزين الجلسات مؤقتاً
- مدة التخزين المؤقت: 5 دقائق افتراضياً
- أبطل التخزين المؤقت عند عمليات الكتابة
- وسّم مفاتيح التخزين المؤقت بنوع المورد

---
**آخر تحديث**: 10 أكتوبر 2026
**إصدار Claude Code**: 2.1.296
**المصادر**:
- https://code.claude.com/docs/en/memory
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
