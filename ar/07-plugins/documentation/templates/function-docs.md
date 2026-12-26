# الدالة: `functionName`

## الوصف
وصف موجز لما تفعله الدالة.

## التوقيع (Signature)
```typescript
function functionName(param1: Type1, param2: Type2): ReturnType
```

## المعاملات (Parameters)

| المعامل | النوع | مطلوب | الوصف |
|---------|-------|-------|-------|
| param1 | Type1 | نعم | وصف param1 |
| param2 | Type2 | لا | وصف param2 |

## القيمة المرجعة (Returns)
**النوع**: `ReturnType`

وصف ما يتم إرجاعه.

## الاستثناءات (Throws)
- `Error`: عند تقديم مدخلات غير صالحة
- `TypeError`: عند تمرير نوع خاطئ

## أمثلة

### الاستخدام الأساسي
```typescript
const result = functionName('value1', 'value2');
console.log(result);
```

### الاستخدام المتقدم
```typescript
const result = functionName(
  complexParam1,
  { option: true }
);
```

## ملاحظات
- ملاحظات أو تحذيرات إضافية
- اعتبارات الأداء
- أفضل الممارسات

## انظر أيضاً
- [دالة ذات صلة](#)
- [توثيق API](#)

---

**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/plugins
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
