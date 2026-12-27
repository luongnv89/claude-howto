# كتالوج روائح الكود (Code Smells Catalog)

مرجع شامل لروائح الكود مستند إلى كتاب مارتن فاولر *Refactoring* (الطبعة الثانية). روائح الكود هي أعراض لمشكلات أعمق — إنها تشير إلى أن شيئاً ما قد يكون خاطئاً في تصميم كودك.

> "رائحة الكود هي مؤشر سطحي يقابل عادةً مشكلة أعمق في النظام." — مارتن فاولر

---

## المتضخمات (Bloaters)

روائح كود تمثل شيئاً نما ليصبح أكبر من أن يُدار بفعالية.

### الدالة الطويلة (Long Method)

**العلامات:**
- تتجاوز الدالة 30-50 سطراً
- الحاجة للتمرير لرؤية الدالة كاملة
- مستويات متعددة من التداخل
- تعليقات تشرح ما تفعله الأقسام

**لماذا هي سيئة:**
- صعبة الفهم
- صعبة الاختبار بمعزل عن غيرها
- التغييرات لها عواقب غير مقصودة
- يختبئ المنطق المكرر بداخلها

**إعادات الهيكلة:**
- Extract Method
- Replace Temp with Query
- Introduce Parameter Object
- Replace Method with Method Object
- Decompose Conditional

**مثال (قبل):**
```javascript
function processOrder(order) {
  // Validate order (20 lines)
  if (!order.items) throw new Error('No items');
  if (order.items.length === 0) throw new Error('Empty order');
  // ... more validation

  // Calculate totals (30 lines)
  let subtotal = 0;
  for (const item of order.items) {
    subtotal += item.price * item.quantity;
  }
  // ... tax, shipping, discounts

  // Send notifications (20 lines)
  // ... email logic
}
```

**مثال (بعد):**
```javascript
function processOrder(order) {
  validateOrder(order);
  const totals = calculateOrderTotals(order);
  sendOrderNotifications(order, totals);
  return { order, totals };
}
```

---

### الفئة الكبيرة (Large Class)

**العلامات:**
- تحتوي الفئة على متغيرات نسخة كثيرة (>7-10)
- تحتوي الفئة على دوال كثيرة (>15-20)
- اسم الفئة غامض (Manager، Handler، Processor)
- الدوال لا تستخدم جميع متغيرات النسخة

**لماذا هي سيئة:**
- تنتهك مبدأ المسؤولية الواحدة
- صعبة الاختبار
- التغييرات تمتد إلى ميزات غير ذات صلة
- صعوبة إعادة استخدام أجزاء منها

**إعادات الهيكلة:**
- Extract Class
- Extract Subclass
- Extract Interface

**الكشف:**
```
Lines of code > 300
Number of methods > 15
Number of fields > 10
```

---

### الهوس بالأنواع الأولية (Primitive Obsession)

**العلامات:**
- استخدام أنواع أولية لمفاهيم المجال (string للبريد الإلكتروني، int للمال)
- مصفوفات من الأنواع الأولية بدلاً من الكائنات
- ثوابت نصية لرموز الأنواع (type codes)
- أرقام/نصوص سحرية (Magic numbers/strings)

**لماذا هي سيئة:**
- لا يوجد تحقق من الصحة على مستوى النوع
- المنطق مبعثر عبر قاعدة الكود
- سهولة تمرير قيم خاطئة
- مفاهيم مجال مفقودة

**إعادات الهيكلة:**
- Replace Primitive with Object
- Replace Type Code with Class
- Replace Type Code with Subclasses
- Replace Type Code with State/Strategy

**مثال (قبل):**
```javascript
const user = {
  email: 'john@example.com',     // Just a string
  phone: '1234567890',           // Just a string
  status: 'active',              // Magic string
  balance: 10050                 // Cents as integer
};
```

**مثال (بعد):**
```javascript
const user = {
  email: new Email('john@example.com'),
  phone: new PhoneNumber('1234567890'),
  status: UserStatus.ACTIVE,
  balance: Money.cents(10050)
};
```

---

### قائمة المعاملات الطويلة (Long Parameter List)

**العلامات:**
- دوال تحتوي على 4+ معاملات
- معاملات تظهر معاً دائماً
- أعلام منطقية (Boolean flags) تغيّر سلوك الدالة
- تمرير null/undefined بشكل متكرر

**لماذا هي سيئة:**
- صعبة الاستدعاء بشكل صحيح
- الالتباس في ترتيب المعاملات
- تشير إلى أن الدالة تفعل أكثر من اللازم
- صعوبة إضافة معاملات جديدة

**إعادات الهيكلة:**
- Introduce Parameter Object
- Preserve Whole Object
- Replace Parameter with Method Call
- Remove Flag Argument

**مثال (قبل):**
```javascript
function createUser(firstName, lastName, email, phone,
                    street, city, state, zip,
                    isAdmin, isActive, createdBy) {
  // ...
}
```

**مثال (بعد):**
```javascript
function createUser(personalInfo, address, options) {
  // personalInfo: { firstName, lastName, email, phone }
  // address: { street, city, state, zip }
  // options: { isAdmin, isActive, createdBy }
}
```

---

### تكتلات البيانات (Data Clumps)

**العلامات:**
- الحقول نفسها (3+) تظهر معاً بشكل متكرر
- معاملات تنتقل معاً دائماً
- فئات تحتوي على مجموعات فرعية من الحقول تنتمي معاً

**لماذا هي سيئة:**
- منطق معالجة مكرر
- تجريد مفقود
- أصعب في التوسيع
- تشير إلى فئة مخفية

**إعادات الهيكلة:**
- Extract Class
- Introduce Parameter Object
- Preserve Whole Object

**مثال:**
```javascript
// Data clump: (x, y, z) coordinates
function movePoint(x, y, z, dx, dy, dz) { }
function scalePoint(x, y, z, factor) { }
function distanceBetween(x1, y1, z1, x2, y2, z2) { }

// Extract Point3D class
class Point3D {
  constructor(x, y, z) { }
  move(delta) { }
  scale(factor) { }
  distanceTo(other) { }
}
```

---

## منتهكو التوجه الكائني (Object-Orientation Abusers)

روائح تشير إلى استخدام غير مكتمل أو غير صحيح لمبادئ البرمجة كائنية التوجه.

### عبارات Switch

**العلامات:**
- سلاسل طويلة من switch/case أو if/else
- عبارة switch نفسها في عدة أماكن
- التبديل بناءً على رموز الأنواع
- إضافة حالات جديدة تتطلب تغييرات في كل مكان

**لماذا هي سيئة:**
- تنتهك مبدأ الفتح/الإغلاق (Open/Closed Principle)
- التغييرات تمتد إلى جميع مواقع switch
- صعبة التوسيع
- غالباً ما تشير إلى تعدد أشكال مفقود

**إعادات الهيكلة:**
- Replace Conditional with Polymorphism
- Replace Type Code with Subclasses
- Replace Type Code with State/Strategy

**مثال (قبل):**
```javascript
function calculatePay(employee) {
  switch (employee.type) {
    case 'hourly':
      return employee.hours * employee.rate;
    case 'salaried':
      return employee.salary / 12;
    case 'commissioned':
      return employee.sales * employee.commission;
  }
}
```

**مثال (بعد):**
```javascript
class HourlyEmployee {
  calculatePay() {
    return this.hours * this.rate;
  }
}

class SalariedEmployee {
  calculatePay() {
    return this.salary / 12;
  }
}
```

---

### الحقل المؤقت (Temporary Field)

**العلامات:**
- متغيرات نسخة تُستخدم فقط في بعض الدوال
- حقول تُضبط بشكل شرطي
- تهيئة معقدة لحالات معينة

**لماذا هي سيئة:**
- مربكة — الحقل موجود لكنه قد يكون null
- صعوبة فهم حالة الكائن
- تشير إلى منطق شرطي مختبئ

**إعادات الهيكلة:**
- Extract Class
- Introduce Null Object
- Replace Temp Field with Local

---

### الإرث المرفوض (Refused Bequest)

**العلامات:**
- الفئة الفرعية لا تستخدم الدوال/البيانات الموروثة
- الفئة الفرعية تتجاوز الدوال لتفعل لا شيء
- الوراثة تُستخدم لإعادة استخدام الكود وليس لعلاقة IS-A

**لماذا هي سيئة:**
- تجريد خاطئ
- تنتهك مبدأ استبدال ليسكوف (Liskov Substitution Principle)
- تسلسل هرمي مضلل

**إعادات الهيكلة:**
- Push Down Method/Field
- Replace Subclass with Delegate
- Replace Inheritance with Delegation

---

### فئات بديلة بواجهات مختلفة (Alternative Classes with Different Interfaces)

**العلامات:**
- فئتان تقومان بأشياء متشابهة
- أسماء دوال مختلفة للمفهوم نفسه
- يمكن استخدامهما بالتبادل

**لماذا هي سيئة:**
- تطبيقات مكررة
- لا توجد واجهة مشتركة
- صعوبة التبديل بينهما

**إعادات الهيكلة:**
- Rename Method
- Move Method
- Extract Superclass
- Extract Interface

---

## معيقات التغيير (Change Preventers)

روائح تجعل التغييرات صعبة — فتغيير شيء واحد يتطلب تغيير أشياء أخرى كثيرة.

### التغيير المتباعد (Divergent Change)

**العلامات:**
- فئة واحدة تتغير لأسباب متعددة ومختلفة
- التغييرات في مجالات مختلفة تثير تعديلات في الفئة نفسها
- الفئة هي "فئة إلهية" (God class)

**لماذا هي سيئة:**
- تنتهك المسؤولية الواحدة
- وتيرة تغيير عالية
- تعارضات دمج (Merge conflicts)

**إعادات الهيكلة:**
- Extract Class
- Extract Superclass
- Extract Subclass

**مثال:**
تتغير فئة `User` من أجل:
- تغييرات المصادقة
- تغييرات الملف الشخصي
- تغييرات الفوترة
- تغييرات الإشعارات

→ استخرج: `AuthService`، `ProfileService`، `BillingService`، `NotificationService`

---

### جراحة الخرطوش (Shotgun Surgery)

**العلامات:**
- تغيير واحد يتطلب تعديلات في فئات كثيرة
- ميزة صغيرة تحتاج إلى لمس 10+ ملفات
- التغييرات مبعثرة ويصعب العثور عليها جميعاً

**لماذا هي سيئة:**
- من السهل تفويت موضع ما
- اقتران عالٍ (High coupling)
- التغييرات عرضة للأخطاء

**إعادات الهيكلة:**
- Move Method
- Move Field
- Inline Class

**الكشف:**
ابحث عن: إضافة حقل واحد تتطلب تغييرات في >5 ملفات.

---

### تسلسلات الوراثة المتوازية (Parallel Inheritance Hierarchies)

**العلامات:**
- إنشاء فئة فرعية في تسلسل هرمي يتطلب فئة فرعية في تسلسل آخر
- بادئات الفئات متطابقة (مثلاً `DatabaseOrder`، `DatabaseProduct`)

**لماذا هي سيئة:**
- مضاعفة الصيانة
- اقتران بين التسلسلات الهرمية
- من السهل نسيان أحد الجانبين

**إعادات الهيكلة:**
- Move Method
- Move Field
- إلغاء أحد التسلسلين الهرميين

---

## المستغنى عنها (Dispensables)

شيء غير ضروري ينبغي إزالته.

### التعليقات (المفرطة)

**العلامات:**
- تعليقات تشرح ما يفعله الكود
- كود معطّل بالتعليق (Commented-out code)
- TODO/FIXME تبقى إلى الأبد
- اعتذارات في التعليقات

**لماذا هي سيئة:**
- التعليقات تكذب (تخرج عن التزامن مع الكود)
- ينبغي أن يوثّق الكود نفسه بنفسه
- الكود الميت يسبب الارتباك

**إعادات الهيكلة:**
- Extract Method (الاسم يشرح ماذا يفعل)
- Rename (وضوح دون تعليقات)
- إزالة الكود المعلق
- Introduce Assertion

**التعليقات الجيدة مقابل السيئة:**
```javascript
// BAD: Explaining what
// Loop through users and check if active
for (const user of users) {
  if (user.status === 'active') { }
}

// GOOD: Explaining why
// Active users only - inactive are handled by cleanup job
const activeUsers = users.filter(u => u.isActive);
```

---

### الكود المكرر (Duplicate Code)

**العلامات:**
- الكود نفسه في عدة أماكن
- كود متشابه مع اختلافات طفيفة
- أنماط النسخ واللصق

**لماذا هي سيئة:**
- الحاجة لإصلاح الأخطاء في عدة أماكن
- خطر عدم الاتساق
- قاعدة كود متضخمة

**إعادات الهيكلة:**
- Extract Method
- Extract Class
- Pull Up Method (في التسلسلات الهرمية)
- Form Template Method

**قاعدة الكشف:**
أي كود مكرر 3+ مرات ينبغي استخراجه.

---

### الفئة الكسولة (Lazy Class)

**العلامات:**
- الفئة لا تفعل ما يكفي لتبرير وجودها
- غلاف (Wrapper) دون قيمة مضافة
- نتيجة الإفراط في الهندسة

**لماذا هي سيئة:**
- عبء صيانة
- غير مباشرة غير ضرورية (Unnecessary indirection)
- تعقيد بلا فائدة

**إعادات الهيكلة:**
- Inline Class
- Collapse Hierarchy

---

### الكود الميت (Dead Code)

**العلامات:**
- كود لا يمكن الوصول إليه
- متغيرات/دوال/فئات غير مستخدمة
- كود معطّل بالتعليق
- كود خلف شروط مستحيلة

**لماذا هي سيئة:**
- ارتباك
- عبء صيانة
- يبطئ الفهم

**إعادات الهيكلة:**
- Remove Dead Code
- Safe Delete

**الكشف:**
```bash
# Look for unused exports
# Look for unreferenced functions
# IDE "unused" warnings
```

---

### التعميم التخميني (Speculative Generality)

**العلامات:**
- فئات مجردة (Abstract classes) بفئة فرعية واحدة
- معاملات غير مستخدمة "للاستخدام المستقبلي"
- دوال تفوّض فقط
- "إطار عمل" لحالة استخدام واحدة

**لماذا هي سيئة:**
- تعقيد بلا فائدة
- YAGNI (لن تحتاج إليها)
- أصعب في الفهم

**إعادات الهيكلة:**
- Collapse Hierarchy
- Inline Class
- Remove Parameter
- Rename Method

---

## المقترنات (Couplers)

روائح تمثل اقتراناً مفرطاً بين الفئات.

### حسد الميزات (Feature Envy)

**العلامات:**
- تستخدم الدالة بيانات من فئة أخرى أكثر من بيانات فئتها
- استدعاءات getter كثيرة لكائن آخر
- البيانات والسلوك منفصلان

**لماذا هي سيئة:**
- موقع خاطئ للسلوك
- تغليف ضعيف
- صعبة الصيانة

**إعادات الهيكلة:**
- Move Method
- Move Field
- Extract Method (ثم النقل)

**مثال (قبل):**
```javascript
class Order {
  getDiscountedPrice(customer) {
    // Uses customer data heavily
    if (customer.loyaltyYears > 5) {
      return this.price * customer.discountRate;
    }
    return this.price;
  }
}
```

**مثال (بعد):**
```javascript
class Customer {
  getDiscountedPriceFor(price) {
    if (this.loyaltyYears > 5) {
      return price * this.discountRate;
    }
    return price;
  }
}
```

---

### الألفة غير الملائمة (Inappropriate Intimacy)

**العلامات:**
- الفئات تصل إلى الأجزاء الخاصة ببعضها البعض
- مراجع ثنائية الاتجاه
- الفئات الفرعية تعرف أكثر مما ينبغي عن الآباء

**لماذا هي سيئة:**
- اقتران عالٍ
- التغييرات تتسلسل وتنتشر
- صعوبة تعديل إحداهما دون الأخرى

**إعادات الهيكلة:**
- Move Method
- Move Field
- Change Bidirectional to Unidirectional
- Extract Class
- Hide Delegate

---

### سلاسل الرسائل (Message Chains)

**العلامات:**
- سلاسل طويلة من استدعاءات الدوال: `a.getB().getC().getD().getValue()`
- العميل يعتمد على بنية التنقل
- كود "حطام القطار" (Train wreck)

**لماذا هي سيئة:**
- هش — أي تغيير يكسر السلسلة
- ينتهك قانون ديميتر (Law of Demeter)
- اقتران بالبنية

**إعادات الهيكلة:**
- Hide Delegate
- Extract Method
- Move Method

**مثال:**
```javascript
// Bad: Message chain
const managerName = employee.getDepartment().getManager().getName();

// Better: Hide delegation
const managerName = employee.getManagerName();
```

---

### الرجل الوسيط (Middle Man)

**العلامات:**
- فئة تفوّض فقط إلى فئة أخرى
- نصف الدوال مجرد تفويضات
- لا توجد قيمة مضافة

**لماذا هي سيئة:**
- غير مباشرة غير ضرورية
- عبء صيانة
- بنية معمارية مربكة

**إعادات الهيكلة:**
- Remove Middle Man
- Inline Method

---

## دليل خطورة الروائح

| الخطورة | الوصف | الإجراء |
|----------|-------------|--------|
| **حرج** | يعيق التطوير، يسبب أخطاء | أصلح فوراً |
| **عالٍ** | عبء صيانة كبير | أصلح في السبرنت الحالي |
| **متوسط** | ملحوظ لكنه قابل للإدارة | خطط للمستقبل القريب |
| **منخفض** | إزعاج طفيف | أصلح عند سنوح الفرصة |

---

## قائمة الكشف السريع

استخدم هذه القائمة عند فحص الكود:

- [ ] أي دالة > 30 سطراً؟
- [ ] أي فئة > 300 سطر؟
- [ ] أي دالة بـ > 4 معاملات؟
- [ ] أي كتل كود مكررة؟
- [ ] أي switch/case على رموز الأنواع؟
- [ ] أي كود غير مستخدم؟
- [ ] أي دوال تستخدم بيانات فئة أخرى بكثافة؟
- [ ] أي سلاسل طويلة من استدعاءات الدوال؟
- [ ] أي تعليقات تشرح "ماذا" وليس "لماذا"؟
- [ ] أي أنواع أولية ينبغي أن تكون كائنات؟

---

## قراءات إضافية

- Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.)
- Kerievsky, J. (2004). *Refactoring to Patterns*
- Feathers, M. (2004). *Working Effectively with Legacy Code*

---

**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/skills
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
