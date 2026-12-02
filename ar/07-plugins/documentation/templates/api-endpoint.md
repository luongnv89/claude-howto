# [METHOD] /api/v1/[endpoint]

## الوصف
شرح موجز لما تفعله نقطة النهاية هذه.

## المصادقة
طريقة المصادقة المطلوبة (مثل رمز Bearer).

## المعاملات (Parameters)

### معاملات المسار (Path Parameters)
| الاسم | النوع | مطلوب | الوصف |
|-------|-------|-------|-------|
| id | string | نعم | معرّف المورد |

### معاملات الاستعلام (Query Parameters)
| الاسم | النوع | مطلوب | الوصف |
|-------|-------|-------|-------|
| page | integer | لا | رقم الصفحة (الافتراضي: 1) |
| limit | integer | لا | عدد العناصر لكل صفحة (الافتراضي: 20) |

### جسم الطلب (Request Body)
```json
{
  "field": "value"
}
```

## الاستجابات

### 200 OK
```json
{
  "success": true,
  "data": {
    "id": "123",
    "name": "Example"
  }
}
```

### 400 Bad Request
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input"
  }
}
```

### 404 Not Found
```json
{
  "success": false,
  "error": {
    "code": "NOT_FOUND",
    "message": "Resource not found"
  }
}
```

## أمثلة

### cURL
```bash
curl -X GET "https://api.example.com/api/v1/endpoint" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json"
```

### JavaScript
```javascript
const response = await fetch('/api/v1/endpoint', {
  headers: {
    'Authorization': 'Bearer token',
    'Content-Type': 'application/json'
  }
});
const data = await response.json();
```

### Python
```python
import requests

response = requests.get(
    'https://api.example.com/api/v1/endpoint',
    headers={'Authorization': 'Bearer token'}
)
data = response.json()
```

## حدود المعدل (Rate Limits)
- 1000 طلب في الساعة للمستخدمين المصادق عليهم
- 100 طلب في الساعة لنقاط النهاية العامة

## نقاط النهاية ذات الصلة
- [GET /api/v1/related](#)
- [POST /api/v1/related](#)

---

**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/plugins
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
