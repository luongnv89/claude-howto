# كتالوج إعادة الهيكلة (Refactoring Catalog)

كتالوج منتقى لتقنيات إعادة الهيكلة من كتاب مارتن فاولر *Refactoring* (الطبعة الثانية). تتضمن كل تقنية الدافع، والآليات خطوة بخطوة، والأمثلة.

> "تُعرَّف إعادة الهيكلة بآلياتها — التسلسل الدقيق للخطوات التي تتبعها لتنفيذ التغيير." — مارتن فاولر

---

## كيفية استخدام هذا الكتالوج

1. **حدد الرائحة** باستخدام مرجع روائح الكود
2. **اعثر على إعادة الهيكلة المطابقة** في هذا الكتالوج
3. **اتبع الآليات** خطوة بخطوة
4. **اختبر بعد كل خطوة** لضمان الحفاظ على السلوك

**القاعدة الذهبية**: إذا استغرقت أي خطوة أكثر من 10 دقائق، قسّمها إلى خطوات أصغر.

---

## إعادات الهيكلة الأكثر شيوعاً

### استخراج دالة (Extract Method)

**متى تستخدم**: دالة طويلة، كود مكرر، الحاجة لتسمية مفهوم

**الدافع**: تحويل جزء من الكود إلى دالة يشرح اسمها الغرض منها.

**الآليات**:
1. أنشئ دالة جديدة مسماة بما تفعله (وليس كيف تفعله)
2. انسخ جزء الكود إلى الدالة الجديدة
3. افحص المتغيرات المحلية المستخدمة في الجزء
4. مرّر المتغيرات المحلية كمعاملات (أو صرّح عنها في الدالة)
5. عالج القيم المُرجعة بشكل مناسب
6. استبدل الجزء الأصلي باستدعاء للدالة الجديدة
7. اختبر

**قبل**:
```javascript
function printOwing(invoice) {
  let outstanding = 0;

  console.log("***********************");
  console.log("**** Customer Owes ****");
  console.log("***********************");

  // Calculate outstanding
  for (const order of invoice.orders) {
    outstanding += order.amount;
  }

  // Print details
  console.log(`name: ${invoice.customer}`);
  console.log(`amount: ${outstanding}`);
}
```

**بعد**:
```javascript
function printOwing(invoice) {
  printBanner();
  const outstanding = calculateOutstanding(invoice);
  printDetails(invoice, outstanding);
}

function printBanner() {
  console.log("***********************");
  console.log("**** Customer Owes ****");
  console.log("***********************");
}

function calculateOutstanding(invoice) {
  return invoice.orders.reduce((sum, order) => sum + order.amount, 0);
}

function printDetails(invoice, outstanding) {
  console.log(`name: ${invoice.customer}`);
  console.log(`amount: ${outstanding}`);
}
```

---

### تضمين دالة (Inline Method)

**متى تستخدم**: متن الدالة واضح بوضوح اسمها، تفويض مفرط

**الدافع**: إزالة غير المباشرة غير الضرورية عندما لا تضيف الدالة قيمة.

**الآليات**:
1. تحقق من أن الدالة ليست متعددة الأشكال (polymorphic)
2. ابحث عن جميع استدعاءات الدالة
3. استبدل كل استدعاء بمتن الدالة
4. اختبر بعد كل استبدال
5. أزل تعريف الدالة

**قبل**:
```javascript
function getRating(driver) {
  return moreThanFiveLateDeliveries(driver) ? 2 : 1;
}

function moreThanFiveLateDeliveries(driver) {
  return driver.numberOfLateDeliveries > 5;
}
```

**بعد**:
```javascript
function getRating(driver) {
  return driver.numberOfLateDeliveries > 5 ? 2 : 1;
}
```

---

### استخراج متغير (Extract Variable)

**متى تستخدم**: تعبير معقد يصعب فهمه

**الدافع**: إعطاء اسم لجزء من تعبير معقد.

**الآليات**:
1. تأكد من أن التعبير ليس له آثار جانبية
2. صرّح عن متغير غير قابل للتغيير (immutable)
3. اضبطه على نتيجة التعبير (أو جزء منه)
4. استبدل التعبير الأصلي بالمتغير
5. اختبر

**قبل**:
```javascript
return order.quantity * order.itemPrice -
  Math.max(0, order.quantity - 500) * order.itemPrice * 0.05 +
  Math.min(order.quantity * order.itemPrice * 0.1, 100);
```

**بعد**:
```javascript
const basePrice = order.quantity * order.itemPrice;
const quantityDiscount = Math.max(0, order.quantity - 500) * order.itemPrice * 0.05;
const shipping = Math.min(basePrice * 0.1, 100);
return basePrice - quantityDiscount + shipping;
```

---

### تضمين متغير (Inline Variable)

**متى تستخدم**: اسم المتغير لا يوضح أكثر من التعبير نفسه

**الدافع**: إزالة غير المباشرة غير الضرورية.

**الآليات**:
1. تحقق من أن الجانب الأيمن ليس له آثار جانبية
2. إذا لم يكن المتغير غير قابل للتغيير، اجعله كذلك واختبر
3. ابحث عن المرجع الأول واستبدله بالتعبير
4. اختبر
5. كرر لجميع المراجع
6. أزل التصريح والإسناد
7. اختبر

---

### إعادة تسمية متغير (Rename Variable)

**متى تستخدم**: الاسم لا يوضح الغرض بوضوح

**الدافع**: الأسماء الجيدة حاسمة لكود نظيف.

**الآليات**:
1. إذا كان المتغير مستخدماً على نطاق واسع، فكّر في تغليفه
2. ابحث عن جميع المراجع
3. غيّر كل مرجع
4. اختبر

**نصائح**:
- استخدم أسماءً تكشف النية
- تجنّب الاختصارات
- استخدم مصطلحات المجال

```javascript
// Bad
const d = 30;
const x = users.filter(u => u.a);

// Good
const daysSinceLastLogin = 30;
const activeUsers = users.filter(user => user.isActive);
```

---

### تغيير تصريح الدالة (Change Function Declaration)

**متى تستخدم**: اسم الدالة لا يشرح الغرض، أو المعاملات تحتاج إلى تغيير

**الدافع**: أسماء الدوال الجيدة تجعل الكود يوثّق نفسه بنفسه.

**الآليات (بسيطة)**:
1. أزل المعاملات غير المطلوبة
2. غيّر الاسم
3. أضف المعاملات المطلوبة
4. اختبر

**الآليات (الترحيل - للتغييرات المعقدة)**:
1. عند إزالة معامل، تأكد من أنه غير مستخدم
2. أنشئ دالة جديدة بالتصريح المرغوب
3. اجعل الدالة القديمة تستدعي الدالة الجديدة
4. اختبر
5. غيّر المستدعين لاستخدام الدالة الجديدة
6. اختبر بعد كل تغيير
7. أزل الدالة القديمة

**قبل**:
```javascript
function circum(radius) {
  return 2 * Math.PI * radius;
}
```

**بعد**:
```javascript
function circumference(radius) {
  return 2 * Math.PI * radius;
}
```

---

### تغليف متغير (Encapsulate Variable)

**متى تستخدم**: الوصول المباشر إلى البيانات من عدة أماكن

**الدافع**: توفير نقطة وصول واضحة لمعالجة البيانات.

**الآليات**:
1. أنشئ دوال getter وsetter
2. ابحث عن جميع المراجع
3. استبدل القراءات بـ getter
4. استبدل الكتابات بـ setter
5. اختبر بعد كل تغيير
6. قيّد رؤية المتغير

**قبل**:
```javascript
let defaultOwner = { firstName: "Martin", lastName: "Fowler" };

// Used in many places
spaceship.owner = defaultOwner;
```

**بعد**:
```javascript
let defaultOwnerData = { firstName: "Martin", lastName: "Fowler" };

function defaultOwner() { return defaultOwnerData; }
function setDefaultOwner(arg) { defaultOwnerData = arg; }

spaceship.owner = defaultOwner();
```

---

### تقديم كائن معاملات (Introduce Parameter Object)

**متى تستخدم**: عدة معاملات غالباً ما تأتي معاً

**الدافع**: تجميع البيانات التي تنتمي معاً بشكل طبيعي.

**الآليات**:
1. أنشئ فئة/بنية جديدة للمعاملات المجمّعة
2. اختبر
3. استخدم Change Function Declaration لإضافة الكائن الجديد
4. اختبر
5. لكل معامل في المجموعة، أزله من الدالة واستخدم الكائن الجديد
6. اختبر بعد كل خطوة

**قبل**:
```javascript
function amountInvoiced(startDate, endDate) { ... }
function amountReceived(startDate, endDate) { ... }
function amountOverdue(startDate, endDate) { ... }
```

**بعد**:
```javascript
class DateRange {
  constructor(start, end) {
    this.start = start;
    this.end = end;
  }
}

function amountInvoiced(dateRange) { ... }
function amountReceived(dateRange) { ... }
function amountOverdue(dateRange) { ... }
```

---

### دمج الدوال في فئة (Combine Functions into Class)

**متى تستخدم**: عدة دوال تعمل على البيانات نفسها

**الدافع**: تجميع الدوال مع البيانات التي تعمل عليها.

**الآليات**:
1. طبّق Encapsulate Record على البيانات المشتركة
2. انقل كل دالة إلى الفئة
3. اختبر بعد كل نقل
4. استبدل وسائط البيانات باستخدام حقول الفئة

**قبل**:
```javascript
function base(reading) { ... }
function taxableCharge(reading) { ... }
function calculateBaseCharge(reading) { ... }
```

**بعد**:
```javascript
class Reading {
  constructor(data) { this._data = data; }

  get base() { ... }
  get taxableCharge() { ... }
  get calculateBaseCharge() { ... }
}
```

---

### تقسيم المرحلة (Split Phase)

**متى تستخدم**: الكود يتعامل مع شيئين مختلفين

**الدافع**: فصل الكود إلى مراحل متميزة بحدود واضحة.

**الآليات**:
1. أنشئ دالة ثانية للمرحلة الثانية
2. اختبر
3. قدّم بنية بيانات وسيطة بين المرحلتين
4. اختبر
5. استخرج المرحلة الأولى في دالتها الخاصة
6. اختبر

**قبل**:
```javascript
function priceOrder(product, quantity, shippingMethod) {
  const basePrice = product.basePrice * quantity;
  const discount = Math.max(quantity - product.discountThreshold, 0)
    * product.basePrice * product.discountRate;
  const shippingPerCase = (basePrice > shippingMethod.discountThreshold)
    ? shippingMethod.discountedFee : shippingMethod.feePerCase;
  const shippingCost = quantity * shippingPerCase;
  return basePrice - discount + shippingCost;
}
```

**بعد**:
```javascript
function priceOrder(product, quantity, shippingMethod) {
  const priceData = calculatePricingData(product, quantity);
  return applyShipping(priceData, shippingMethod);
}

function calculatePricingData(product, quantity) {
  const basePrice = product.basePrice * quantity;
  const discount = Math.max(quantity - product.discountThreshold, 0)
    * product.basePrice * product.discountRate;
  return { basePrice, quantity, discount };
}

function applyShipping(priceData, shippingMethod) {
  const shippingPerCase = (priceData.basePrice > shippingMethod.discountThreshold)
    ? shippingMethod.discountedFee : shippingMethod.feePerCase;
  const shippingCost = priceData.quantity * shippingPerCase;
  return priceData.basePrice - priceData.discount + shippingCost;
}
```

---

## نقل الميزات (Moving Features)

### نقل دالة (Move Method)

**متى تستخدم**: الدالة تستخدم ميزات فئة أخرى أكثر من فئتها

**الدافع**: وضع الدوال مع البيانات التي تستخدمها أكثر.

**الآليات**:
1. افحص جميع عناصر البرنامج التي تستخدمها الدالة في فئتها
2. تحقق مما إذا كانت الدالة متعددة الأشكال
3. انسخ الدالة إلى الفئة المستهدفة
4. عدّلها لتناسب السياق الجديد
5. اجعل الدالة الأصلية تفوّض إلى الهدف
6. اختبر
7. فكّر في إزالة الدالة الأصلية

---

### نقل حقل (Move Field)

**متى تستخدم**: الحقل يُستخدم أكثر من قبل فئة أخرى

**الدافع**: إبقاء البيانات مع الدوال التي تستخدمها.

**الآليات**:
1. غلّف الحقل إذا لم يكن مغلفاً بالفعل
2. اختبر
3. أنشئ الحقل في الفئة المستهدفة
4. حدّث المراجع لاستخدام الحقل المستهدف
5. اختبر
6. أزل الحقل الأصلي

---

### نقل العبارات إلى الدالة (Move Statements into Function)

**متى تستخدم**: الكود نفسه يظهر دائماً مع استدعاء دالة

**الدافع**: إزالة التكرار بنقل الكود المتكرر إلى داخل الدالة.

**الآليات**:
1. استخرج الكود المتكرر إلى دالة إذا لم يكن كذلك بالفعل
2. انقل العبارات إلى تلك الدالة
3. اختبر
4. إذا لم يعد المستدعون بحاجة إلى العبارات المستقلة، أزلها

---

### نقل العبارات إلى المستدعين (Move Statements to Callers)

**متى تستخدم**: السلوك المشترك يختلف بين المستدعين

**الدافع**: عندما يحتاج السلوك إلى الاختلاف، انقله خارج الدالة.

**الآليات**:
1. استخدم Extract Method على الكود المراد نقله
2. استخدم Inline Method على الدالة الأصلية
3. أزل الاستدعاء المضمّن الآن
4. انقل الكود المستخرج إلى كل مستدعٍ
5. اختبر

---

## تنظيم البيانات (Organizing Data)

### استبدال النوع الأولي بكائن (Replace Primitive with Object)

**متى تستخدم**: عنصر البيانات يحتاج إلى سلوك أكثر من مجرد قيمة بسيطة

**الدافع**: تغليف البيانات مع سلوكها.

**الآليات**:
1. طبّق Encapsulate Variable
2. أنشئ فئة قيمة بسيطة
3. غيّر setter لإنشاء نسخة جديدة
4. غيّر getter لإرجاع القيمة
5. اختبر
6. أضف سلوكاً أغنى إلى الفئة الجديدة

**قبل**:
```javascript
class Order {
  constructor(data) {
    this.priority = data.priority; // string: "high", "rush", etc.
  }
}

// Usage
if (order.priority === "high" || order.priority === "rush") { ... }
```

**بعد**:
```javascript
class Priority {
  constructor(value) {
    if (!Priority.legalValues().includes(value))
      throw new Error(`Invalid priority: ${value}`);
    this._value = value;
  }

  static legalValues() { return ['low', 'normal', 'high', 'rush']; }
  get value() { return this._value; }

  higherThan(other) {
    return Priority.legalValues().indexOf(this._value) >
           Priority.legalValues().indexOf(other._value);
  }
}

// Usage
if (order.priority.higherThan(new Priority("normal"))) { ... }
```

---

### استبدال المتغير المؤقت باستعلام (Replace Temp with Query)

**متى تستخدم**: متغير مؤقت يحمل نتيجة تعبير

**الدافع**: جعل الكود أوضح باستخراج التعبير إلى دالة.

**الآليات**:
1. تحقق من أن المتغير يُسند مرة واحدة فقط
2. استخرج الجانب الأيمن للإسناد إلى دالة
3. استبدل مراجع المتغير المؤقت باستدعاء الدالة
4. اختبر
5. أزل تصريح المتغير المؤقت وإسناده

**قبل**:
```javascript
const basePrice = this._quantity * this._itemPrice;
if (basePrice > 1000) {
  return basePrice * 0.95;
} else {
  return basePrice * 0.98;
}
```

**بعد**:
```javascript
get basePrice() {
  return this._quantity * this._itemPrice;
}

// In the method
if (this.basePrice > 1000) {
  return this.basePrice * 0.95;
} else {
  return this.basePrice * 0.98;
}
```

---

## تبسيط المنطق الشرطي (Simplifying Conditional Logic)

### تفكيك الشرط (Decompose Conditional)

**متى تستخدم**: عبارة شرطية معقدة (if-then-else)

**الدافع**: توضيح النية باستخراج الشروط والإجراءات.

**الآليات**:
1. طبّق Extract Method على الشرط
2. طبّق Extract Method على فرع then
3. طبّق Extract Method على فرع else (إن وجد)

**قبل**:
```javascript
if (!aDate.isBefore(plan.summerStart) && !aDate.isAfter(plan.summerEnd)) {
  charge = quantity * plan.summerRate;
} else {
  charge = quantity * plan.regularRate + plan.regularServiceCharge;
}
```

**بعد**:
```javascript
if (isSummer(aDate, plan)) {
  charge = summerCharge(quantity, plan);
} else {
  charge = regularCharge(quantity, plan);
}

function isSummer(date, plan) {
  return !date.isBefore(plan.summerStart) && !date.isAfter(plan.summerEnd);
}

function summerCharge(quantity, plan) {
  return quantity * plan.summerRate;
}

function regularCharge(quantity, plan) {
  return quantity * plan.regularRate + plan.regularServiceCharge;
}
```

---

### توحيد التعبير الشرطي (Consolidate Conditional Expression)

**متى تستخدم**: شروط متعددة بالنتيجة نفسها

**الدافع**: توضيح أن الشروط تشكل فحصاً واحداً.

**الآليات**:
1. تحقق من عدم وجود آثار جانبية في الشروط
2. اجمع الشروط باستخدام `and` أو `or`
3. فكّر في تطبيق Extract Method على الشرط المجمّع

**قبل**:
```javascript
if (employee.seniority < 2) return 0;
if (employee.monthsDisabled > 12) return 0;
if (employee.isPartTime) return 0;
```

**بعد**:
```javascript
if (isNotEligibleForDisability(employee)) return 0;

function isNotEligibleForDisability(employee) {
  return employee.seniority < 2 ||
         employee.monthsDisabled > 12 ||
         employee.isPartTime;
}
```

---

### استبدال الشرط المتداخل بعبارات الحراسة (Replace Nested Conditional with Guard Clauses)

**متى تستخدم**: شروط متداخلة بعمق تجعل التدفق صعب التتبع

**الدافع**: استخدام عبارات الحراسة للحالات الخاصة، مع إبقاء التدفق الطبيعي واضحاً.

**الآليات**:
1. حدد شروط الحالات الخاصة
2. استبدلها بعبارات حراسة تُرجع مبكراً
3. اختبر بعد كل تغيير

**قبل**:
```javascript
function payAmount(employee) {
  let result;
  if (employee.isSeparated) {
    result = { amount: 0, reasonCode: "SEP" };
  } else {
    if (employee.isRetired) {
      result = { amount: 0, reasonCode: "RET" };
    } else {
      result = calculateNormalPay(employee);
    }
  }
  return result;
}
```

**بعد**:
```javascript
function payAmount(employee) {
  if (employee.isSeparated) return { amount: 0, reasonCode: "SEP" };
  if (employee.isRetired) return { amount: 0, reasonCode: "RET" };
  return calculateNormalPay(employee);
}
```

---

### استبدال الشرط بتعدد الأشكال (Replace Conditional with Polymorphism)

**متى تستخدم**: switch/case بناءً على النوع، منطق شرطي يختلف حسب النوع

**الدافع**: السماح للكائنات بمعالجة سلوكها بنفسها.

**الآليات**:
1. أنشئ تسلسلاً هرمياً للفئات (إذا لم يكن موجوداً)
2. استخدم Factory Function لإنشاء الكائنات
3. انقل المنطق الشرطي إلى دالة الفئة العليا
4. أنشئ دالة فئة فرعية لكل حالة
5. أزل الشرط الأصلي

**قبل**:
```javascript
function plumages(birds) {
  return birds.map(b => plumage(b));
}

function plumage(bird) {
  switch (bird.type) {
    case 'EuropeanSwallow':
      return "average";
    case 'AfricanSwallow':
      return (bird.numberOfCoconuts > 2) ? "tired" : "average";
    case 'NorwegianBlueParrot':
      return (bird.voltage > 100) ? "scorched" : "beautiful";
    default:
      return "unknown";
  }
}
```

**بعد**:
```javascript
class Bird {
  get plumage() { return "unknown"; }
}

class EuropeanSwallow extends Bird {
  get plumage() { return "average"; }
}

class AfricanSwallow extends Bird {
  get plumage() {
    return (this.numberOfCoconuts > 2) ? "tired" : "average";
  }
}

class NorwegianBlueParrot extends Bird {
  get plumage() {
    return (this.voltage > 100) ? "scorched" : "beautiful";
  }
}

function createBird(data) {
  switch (data.type) {
    case 'EuropeanSwallow': return new EuropeanSwallow(data);
    case 'AfricanSwallow': return new AfricanSwallow(data);
    case 'NorwegianBlueParrot': return new NorwegianBlueParrot(data);
    default: return new Bird(data);
  }
}
```

---

### تقديم حالة خاصة (كائن Null) (Introduce Special Case / Null Object)

**متى تستخدم**: فحوصات null متكررة لحالات خاصة

**الدافع**: إرجاع كائن خاص يتعامل مع الحالة الخاصة.

**الآليات**:
1. أنشئ فئة حالة خاصة بالواجهة المتوقعة
2. أضف فحص isSpecialCase
3. قدّم دالة مصنع (factory method)
4. استبدل فحوصات null باستخدام كائن الحالة الخاصة
5. اختبر

**قبل**:
```javascript
const customer = site.customer;
// ... many places checking
if (customer === "unknown") {
  customerName = "occupant";
} else {
  customerName = customer.name;
}
```

**بعد**:
```javascript
class UnknownCustomer {
  get name() { return "occupant"; }
  get billingPlan() { return registry.defaultPlan; }
}

// Factory method
function customer(site) {
  return site.customer === "unknown"
    ? new UnknownCustomer()
    : site.customer;
}

// Usage - no null checks needed
const customerName = customer.name;
```

---

## إعادة هيكلة واجهات برمجة التطبيقات (Refactoring APIs)

### فصل الاستعلام عن المعدِّل (Separate Query from Modifier)

**متى تستخدم**: دالة تُرجع قيمة ولها آثار جانبية معاً

**الدافع**: توضيح العمليات التي لها آثار جانبية.

**الآليات**:
1. أنشئ دالة استعلام جديدة
2. انسخ منطق الإرجاع من الدالة الأصلية
3. عدّل الأصلية لتُرجع void
4. استبدل الاستدعاءات التي تستخدم القيمة المُرجعة
5. اختبر

**قبل**:
```javascript
function alertForMiscreant(people) {
  for (const p of people) {
    if (p === "Don") {
      setOffAlarms();
      return "Don";
    }
    if (p === "John") {
      setOffAlarms();
      return "John";
    }
  }
  return "";
}
```

**بعد**:
```javascript
function findMiscreant(people) {
  for (const p of people) {
    if (p === "Don") return "Don";
    if (p === "John") return "John";
  }
  return "";
}

function alertForMiscreant(people) {
  if (findMiscreant(people) !== "") setOffAlarms();
}
```

---

### إضافة معامل للدالة (Parameterize Function)

**متى تستخدم**: عدة دوال تفعل أشياءً متشابهة بقيم مختلفة

**الدافع**: إزالة التكرار بإضافة معامل.

**الآليات**:
1. اختر دالة واحدة
2. أضف معاملاً للقيمة الثابتة المتغيرة
3. غيّر المتن لاستخدام المعامل
4. اختبر
5. غيّر المستدعين لاستخدام النسخة ذات المعامل
6. أزل الدوال غير المستخدمة الآن

**قبل**:
```javascript
function tenPercentRaise(person) {
  person.salary = person.salary * 1.10;
}

function fivePercentRaise(person) {
  person.salary = person.salary * 1.05;
}
```

**بعد**:
```javascript
function raise(person, factor) {
  person.salary = person.salary * (1 + factor);
}

// Usage
raise(person, 0.10);
raise(person, 0.05);
```

---

### إزالة وسيط العلم (Remove Flag Argument)

**متى تستخدم**: معامل منطقي يغيّر سلوك الدالة

**الدافع**: جعل السلوك صريحاً عبر دوال منفصلة.

**الآليات**:
1. أنشئ دالة صريحة لكل قيمة من قيم العلم
2. استبدل كل استدعاء بالدالة الجديدة المناسبة
3. اختبر بعد كل تغيير
4. أزل الدالة الأصلية

**قبل**:
```javascript
function bookConcert(customer, isPremium) {
  if (isPremium) {
    // premium booking logic
  } else {
    // regular booking logic
  }
}

bookConcert(customer, true);
bookConcert(customer, false);
```

**بعد**:
```javascript
function bookPremiumConcert(customer) {
  // premium booking logic
}

function bookRegularConcert(customer) {
  // regular booking logic
}

bookPremiumConcert(customer);
bookRegularConcert(customer);
```

---

## التعامل مع الوراثة (Dealing with Inheritance)

### سحب الدالة للأعلى (Pull Up Method)

**متى تستخدم**: الدالة نفسها في فئات فرعية متعددة

**الدافع**: إزالة التكرار في التسلسل الهرمي للفئات.

**الآليات**:
1. افحص الدوال للتأكد من تطابقها
2. تحقق من تطابق التوقيعات (signatures)
3. أنشئ دالة جديدة في الفئة العليا
4. انسخ المتن من إحدى الفئات الفرعية
5. احذف دالة إحدى الفئات الفرعية، واختبر
6. احذف دوال الفئات الفرعية الأخرى، واختبر كل واحدة

---

### دفع الدالة للأسفل (Push Down Method)

**متى تستخدم**: سلوك ذو صلة بمجموعة فرعية فقط من الفئات الفرعية

**الدافع**: وضع الدالة حيث تُستخدم.

**الآليات**:
1. انسخ الدالة إلى كل فئة فرعية تحتاجها
2. أزل الدالة من الفئة العليا
3. اختبر
4. أزلها من الفئات الفرعية التي لا تحتاجها
5. اختبر

---

### استبدال الفئة الفرعية بمفوَّض (Replace Subclass with Delegate)

**متى تستخدم**: تُستخدم الوراثة بشكل غير صحيح، والحاجة إلى مرونة أكبر

**الدافع**: تفضيل التركيب (composition) على الوراثة عند الاقتضاء.

**الآليات**:
1. أنشئ فئة فارغة للمفوَّض
2. أضف حقلاً إلى الفئة المضيفة يحمل المفوَّض
3. أنشئ بانياً للمفوَّض، يُستدعى من المضيفة
4. انقل الميزات إلى المفوَّض
5. اختبر بعد كل نقل
6. استبدل الوراثة بالتفويض

---

## استخراج فئة (Extract Class)

**متى تستخدم**: فئة كبيرة بمسؤوليات متعددة

**الدافع**: تقسيم الفئة للحفاظ على المسؤولية الواحدة.

**الآليات**:
1. قرر كيفية تقسيم المسؤوليات
2. أنشئ فئة جديدة
3. انقل الحقل من الفئة الأصلية إلى الفئة الجديدة
4. اختبر
5. انقل الدوال من الفئة الأصلية إلى الفئة الجديدة
6. اختبر بعد كل نقل
7. راجع وأعد تسمية كلتا الفئتين
8. قرر كيفية إظهار الفئة الجديدة

**قبل**:
```javascript
class Person {
  get name() { return this._name; }
  set name(arg) { this._name = arg; }
  get officeAreaCode() { return this._officeAreaCode; }
  set officeAreaCode(arg) { this._officeAreaCode = arg; }
  get officeNumber() { return this._officeNumber; }
  set officeNumber(arg) { this._officeNumber = arg; }

  get telephoneNumber() {
    return `(${this._officeAreaCode}) ${this._officeNumber}`;
  }
}
```

**بعد**:
```javascript
class Person {
  constructor() {
    this._telephoneNumber = new TelephoneNumber();
  }
  get name() { return this._name; }
  set name(arg) { this._name = arg; }
  get telephoneNumber() { return this._telephoneNumber.toString(); }
  get officeAreaCode() { return this._telephoneNumber.areaCode; }
  set officeAreaCode(arg) { this._telephoneNumber.areaCode = arg; }
}

class TelephoneNumber {
  get areaCode() { return this._areaCode; }
  set areaCode(arg) { this._areaCode = arg; }
  get number() { return this._number; }
  set number(arg) { this._number = arg; }
  toString() { return `(${this._areaCode}) ${this._number}`; }
}
```

---

## مرجع سريع: من الرائحة إلى إعادة الهيكلة

| رائحة الكود | إعادة الهيكلة الأساسية | البديل |
|------------|-------------------|-------------|
| Long Method | Extract Method | Replace Temp with Query |
| Duplicate Code | Extract Method | Pull Up Method |
| Large Class | Extract Class | Extract Subclass |
| Long Parameter List | Introduce Parameter Object | Preserve Whole Object |
| Feature Envy | Move Method | Extract Method + Move |
| Data Clumps | Extract Class | Introduce Parameter Object |
| Primitive Obsession | Replace Primitive with Object | Replace Type Code |
| Switch Statements | Replace Conditional with Polymorphism | Replace Type Code |
| Temporary Field | Extract Class | Introduce Null Object |
| Message Chains | Hide Delegate | Extract Method |
| Middle Man | Remove Middle Man | Inline Method |
| Divergent Change | Extract Class | Split Phase |
| Shotgun Surgery | Move Method | Inline Class |
| Dead Code | Remove Dead Code | - |
| Speculative Generality | Collapse Hierarchy | Inline Class |

---

## قراءات إضافية

- Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.)
- الكتالوج عبر الإنترنت: https://refactoring.com/catalog/

---

**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/skills
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
