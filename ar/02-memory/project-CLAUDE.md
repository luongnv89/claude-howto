# إعدادات المشروع

## نظرة عامة على المشروع
- **الاسم**: منصة التجارة الإلكترونية (E-commerce Platform)
- **الحزمة التقنية**: Node.js, PostgreSQL, React 18, Docker
- **حجم الفريق**: 5 مطورين
- **الموعد النهائي**: الربع الرابع 2025

## المعمارية
@docs/architecture.md
@docs/api-standards.md
@docs/database-schema.md

## معايير التطوير

### نمط الكود
- استخدم Prettier للتنسيق
- استخدم ESLint مع إعدادات airbnb
- الحد الأقصى لطول السطر: 100 حرف
- استخدم مسافة بادئة بمقدار مسافتيْ فراغ (2-space)

### تقاليد التسمية
- **الملفات**: kebab-case (user-controller.js)
- **الفئات (Classes)**: PascalCase (UserService)
- **الدوال/المتغيرات**: camelCase (getUserById)
- **الثوابت**: UPPER_SNAKE_CASE (API_BASE_URL)
- **جداول قاعدة البيانات**: snake_case (user_accounts)

### سير عمل Git
- أسماء الفروع: `feature/description` أو `fix/description`
- رسائل الـ Commit: اتبع conventional commits
- مطلوب PR قبل الدمج
- يجب اجتياز جميع فحوصات CI/CD
- مطلوب موافقة واحدة على الأقل

### متطلبات الاختبار
- تغطية كود لا تقل عن 80%
- يجب أن تحتوي جميع المسارات الحرجة على اختبارات
- استخدم Jest لاختبارات الوحدة
- استخدم Cypress لاختبارات E2E
- أسماء ملفات الاختبار: `*.test.ts` أو `*.spec.ts`

### معايير API
- نقاط نهاية RESTful فقط
- طلب/استجابة بصيغة JSON
- استخدم رموز حالة HTTP بشكل صحيح
- إصدارات نقاط نهاية API: `/api/v1/`
- وثّق جميع نقاط النهاية بأمثلة

### قاعدة البيانات
- استخدم الترحيلات (migrations) لتغييرات المخطط
- لا تكتب بيانات الاعتماد بشكل صلب (hardcode) أبداً
- استخدم تجميع الاتصالات (connection pooling)
- فعّل تسجيل الاستعلامات في بيئة التطوير
- النسخ الاحتياطي المنتظم مطلوب

### النشر
- نشر قائم على Docker
- تنسيق عبر Kubernetes
- استراتيجية النشر الأزرق-الأخضر (Blue-green deployment)
- تراجع تلقائي عند الفشل
- تشغيل ترحيلات قاعدة البيانات قبل النشر

## الأوامر الشائعة

| الأمر | الغرض |
|-------|-------|
| `npm run dev` | تشغيل خادم التطوير |
| `npm test` | تشغيل مجموعة الاختبارات |
| `npm run lint` | فحص نمط الكود |
| `npm run build` | البناء للإنتاج |
| `npm run migrate` | تشغيل ترحيلات قاعدة البيانات |

## جهات اتصال الفريق
- القائد التقني: Sarah Chen (@sarah.chen)
- مدير المنتج: Mike Johnson (@mike.j)
- مسؤول DevOps: Alex Kim (@alex.k)

## المشاكل المعروفة والحلول البديلة
- تجميع اتصالات PostgreSQL محدود بـ 20 خلال ساعات الذروة
- الحل البديل: تطبيق طابور استعلامات (query queuing)
- مشاكل توافق Safari 14 مع المولدات غير المتزامنة (async generators)
- الحل البديل: استخدام محوّل Babel

## المشاريع ذات الصلة
- لوحة التحليلات: `/projects/analytics`
- تطبيق الجوال: `/projects/mobile`
- لوحة الإدارة: `/projects/admin`

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/memory
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
