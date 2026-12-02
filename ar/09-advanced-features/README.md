<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# الميزات المتقدمة (Advanced Features)

دليل شامل لقدرات Claude Code المتقدمة، بما في ذلك وضع التخطيط، والتفكير الموسّع، والوضع التلقائي، والمهام الخلفية، وأوضاع الأذونات، ووضع الطباعة (غير التفاعلي)، وإدارة الجلسات، والميزات التفاعلية، والقنوات، والإملاء الصوتي، والتحكم عن بُعد، وجلسات الويب، وتطبيق سطح المكتب، وقائمة المهام، واقتراحات المطالبات، وGit Worktrees، ووضع الحماية (Sandboxing)، والإعدادات المُدارة، والتكوين.

## جدول المحتويات

1. [نظرة عامة](#نظرة-عامة)
2. [وضع التخطيط](#وضع-التخطيط)
3. [التفكير الموسّع](#التفكير-الموسّع)
4. [الوضع التلقائي](#الوضع-التلقائي)
5. [المهام الخلفية](#المهام-الخلفية)
6. [أداة Monitor (التدفقات المعتمدة على الأحداث)](#أداة-monitor-التدفقات-المعتمدة-على-الأحداث)
7. [سير العمل الديناميكي](#سير-العمل-الديناميكي)
8. [المهام المجدولة](#المهام-المجدولة)
9. [أوضاع الأذونات](#أوضاع-الأذونات)
10. [الوضع غير التفاعلي (Headless Mode)](#الوضع-غير-التفاعلي-headless-mode)
11. [إدارة الجلسات](#إدارة-الجلسات)
12. [المراسلة عبر الجلسات](#المراسلة-عبر-الجلسات)
13. [الميزات التفاعلية](#الميزات-التفاعلية)
14. [أنماط المخرجات](#أنماط-المخرجات)
15. [شريط الحالة](#شريط-الحالة)
16. [وضع TUI (ملء الشاشة)](#وضع-tui-ملء-الشاشة)
17. [الإملاء الصوتي](#الإملاء-الصوتي)
18. [القنوات (Channels)](#القنوات-channels)
19. [التكامل مع Chrome](#التكامل-مع-chrome)
20. [التحكم عن بُعد (Remote Control)](#التحكم-عن-بُعد-remote-control)
21. [جلسات الويب](#جلسات-الويب)
22. [تطبيق سطح المكتب](#تطبيق-سطح-المكتب)
23. [قائمة المهام](#قائمة-المهام)
24. [اقتراحات المطالبات](#اقتراحات-المطالبات)
25. [أشجار عمل Git (Git Worktrees)](#أشجار-عمل-git-git-worktrees)
26. [وضع الحماية (Sandboxing)](#وضع-الحماية-sandboxing)
27. [الإعدادات المُدارة (للمؤسسات)](#الإعدادات-المُدارة-للمؤسسات)
28. [التكوين والإعدادات](#التكوين-والإعدادات)
29. [الثقة ونطاق الأذونات](#الثقة-ونطاق-الأذونات)
30. [فرق الوكلاء (Agent Teams)](#فرق-الوكلاء-agent-teams)
31. [أفضل الممارسات](#أفضل-الممارسات)
32. [موارد إضافية](#موارد-إضافية)

---

## نظرة عامة

توسّع الميزات المتقدمة في Claude Code القدرات الأساسية بآليات التخطيط والاستدلال والأتمتة والتحكم. تتيح هذه الميزات سير عمل متطوراً لمهام التطوير المعقدة، ومراجعة الكود، والأتمتة، وإدارة الجلسات المتعددة.

**تشمل الميزات المتقدمة الرئيسية:**
- **وضع التخطيط (Planning Mode)**: إنشاء خطط تنفيذ مفصلة قبل البدء بالبرمجة
- **التفكير الموسّع (Extended Thinking)**: استدلال عميق للمشكلات المعقدة
- **الوضع التلقائي (Auto Mode)**: مصنّف أمان يعمل في الخلفية ويراجع كل إجراء قبل تنفيذه
- **المهام الخلفية (Background Tasks)**: تشغيل العمليات الطويلة دون حجب المحادثة
- **أوضاع الأذونات (Permission Modes)**: التحكم فيما يمكن لـ Claude فعله (`manual` — كان يُعرف سابقاً بـ `default`، و`acceptEdits`، و`plan`، و`auto`، و`dontAsk`، و`bypassPermissions`)
- **وضع الطباعة (Print Mode)**: تشغيل Claude Code بشكل غير تفاعلي للأتمتة وCI/CD (`claude -p`)
- **إدارة الجلسات**: إدارة جلسات عمل متعددة
- **الميزات التفاعلية**: اختصارات لوحة المفاتيح، الإدخال متعدد الأسطر، وسجل الأوامر
- **الإملاء الصوتي**: إدخال صوتي بالضغط للتحدث مع دعم تحويل الكلام إلى نص لـ 20 لغة
- **القنوات (Channels)**: تدفع خوادم MCP رسائل إلى الجلسات الجارية (معاينة بحثية)
- **التحكم عن بُعد (Remote Control)**: التحكم في Claude Code من Claude.ai أو تطبيق Claude
- **جلسات الويب**: تشغيل Claude Code في المتصفح عبر claude.ai/code
- **تطبيق سطح المكتب**: تطبيق مستقل لمراجعة الفروقات مرئياً وإدارة جلسات متعددة
- **قائمة المهام**: تتبع دائم للمهام يستمر عبر عمليات ضغط السياق
- **اقتراحات المطالبات**: اقتراحات أوامر ذكية مبنية على السياق
- **Git Worktrees**: فروع أشجار عمل معزولة للعمل المتوازي
- **وضع الحماية (Sandboxing)**: عزل نظام الملفات والشبكة على مستوى نظام التشغيل
- **الإعدادات المُدارة**: نشر مؤسسي عبر plist أو Registry أو ملفات مُدارة
- **التكوين**: تخصيص السلوك باستخدام ملفات تكوين JSON

---

## وضع التخطيط

يتيح وضع التخطيط لـ Claude التفكير في المهام المعقدة قبل تنفيذها، مما ينتج خطة مفصلة يمكنك مراجعتها والموافقة عليها.

### ما هو وضع التخطيط؟

وضع التخطيط هو نهج من مرحلتين:
1. **مرحلة التخطيط**: يحلل Claude المهمة وينشئ خطة تنفيذ مفصلة
2. **مرحلة التنفيذ**: بعد الموافقة، ينفذ Claude الخطة

### متى تستخدم وضع التخطيط

✅ استخدم وضع التخطيط من أجل:
- إعادة الهيكلة المعقدة لملفات متعددة
- تنفيذ ميزات جديدة
- التغييرات المعمارية
- ترحيل قواعد البيانات
- إعادة تصميم واجهات برمجة التطبيقات (API) الكبرى

❌ لا تستخدم وضع التخطيط من أجل:
- إصلاح الأخطاء البسيطة
- تغييرات التنسيق
- تعديلات ملف واحد
- الاستفسارات السريعة

### تفعيل وضع التخطيط

**أمر Slash**:
```bash
/plan Implement user authentication system
```

**خيار CLI**:
```bash
claude --permission-mode plan
```

**التعيين كافتراضي**:
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

**اختصار لوحة المفاتيح**:
- `Shift + Tab` - التبديل بين أوضاع الأذونات (بما في ذلك plan)
- `Alt + M` - التبديل بين أوضاع الأذونات (Windows فقط، عندما لا يفعّل وقت التشغيل وضع إدخال VT)

### فوائد وضع التخطيط

- **نهج تنفيذ منظم**: تفصيل دقيق لخطوات التنفيذ
- **المراجعة والموافقة**: الموافقة على الخطة أو تعديلها قبل التنفيذ
- **تحديد المخاطر**: اكتشاف المشكلات المحتملة قبل التنفيذ
- **مراحل واضحة**: مراحل تنفيذ ومعالم منظمة

### مثال: تنفيذ ميزة

```
User: /plan Add a real-time notification system

Claude: I'll create a plan for implementing real-time notifications.

## Implementation Plan

### Phase 1: Infrastructure Setup
1. Install WebSocket libraries (socket.io)
2. Set up WebSocket server
3. Configure connection management

### Phase 2: Backend Implementation
4. Create notification service
5. Implement notification queue
6. Add database schema for notifications
7. Create API endpoints

### Phase 3: Frontend Integration
8. Set up WebSocket client
9. Create notification UI components
10. Implement notification state management
11. Add notification permissions

### Phase 4: Testing & Deployment
12. Write unit tests
13. Write integration tests
14. Update documentation
15. Deploy to staging

Estimated time: 3-4 hours
Files to modify: 12
New files to create: 8

Ready to proceed? (yes/no/modify plan)

User: yes

Claude: [Begins implementation following the plan]
```

### تعديلات الخطة

```
User: Modify the plan - skip the queue for now, we'll add it later

Claude: Updated plan:
[Shows modified plan with queue removed]

User: Looks good, proceed

Claude: [Implements modified plan]
```

### إعداد وضع التخطيط

يُفعّل وضع التخطيط عبر خيار CLI أو أمر slash:

```bash
# Activate plan mode via CLI
claude --permission-mode plan

# Or use the /plan slash command inside the REPL
/plan Implement user authentication system
```

**اسم النموذج المستعار للتخطيط**: استخدم `opusplan` كاسم مستعار للنموذج لاستخدام Opus للتخطيط وSonnet للتنفيذ:

```bash
claude --model opusplan "design and implement the new API"
```

**تعديل الخطة خارجياً**: اضغط `Ctrl+G` لفتح الخطة الحالية في محررك الخارجي لإجراء تعديلات مفصلة.

> **تحديث v2.1.111**: تُسمّى ملفات الخطط الآن باسم المطالبة التي أنتجتها، مثل `fix-auth-race-snug-otter.md`، بدلاً من كلمات عشوائية بحتة، مما يسهل تصفحها وإعادة استخدامها.

> **تحديث v2.1.136 — حظر الكتابة في وضع التخطيط غير مشروط**: يحظر وضع التخطيط الآن جميع عمليات كتابة الملفات، حتى عند وجود قاعدة `Edit(...)` مطابقة في `permissions.allow`. في السابق، كانت قاعدة `Edit(...)` متساهلة تسمح بمرور الكتابة في وضع التخطيط؛ وقد أُغلق هذا التجاوز. إذا كان سير عملك يعتمد على السلوك القديم، فاخرج من وضع التخطيط (`Shift+Tab`) قبل التعديل.

---

## التفكير الموسّع

يتيح التفكير الموسّع لـ Claude قضاء وقت أطول في الاستدلال حول المشكلات المعقدة قبل تقديم الحل.

### ما هو التفكير الموسّع؟

التفكير الموسّع هو عملية استدلال متأنية خطوة بخطوة حيث يقوم Claude بـ:
- تفكيك المشكلات المعقدة
- دراسة أساليب متعددة
- تقييم المفاضلات
- الاستدلال عبر الحالات الحدية (edge cases)

### تفعيل التفكير الموسّع

**اختصار لوحة المفاتيح**:
- `Option + T` (macOS) / `Alt + T` (Windows/Linux) - تبديل التفكير الموسّع. في Opus 5.5 (النموذج الافتراضي منذ v2.1.280) وSonnet 5.5 وHaiku 5.5 ونماذج Fable، لا يمكن إيقاف التفكير — لا يكون للتبديل أو `alwaysThinkingEnabled` أو `MAX_THINKING_TOKENS=0` أي تأثير هناك.

**التفعيل التلقائي**:
- مفعّل افتراضياً لجميع النماذج (Opus 5.5، Sonnet 5.5، Haiku 5.5، نماذج Fable، Opus 5، Sonnet 5، Opus 4.8، Opus 4.7، Sonnet 4.6، Haiku 4.5)
- Opus 5 / Opus 4.8: استدلال تكيّفي مع مستويات جهد: `low` (○)، `medium` (◐)، `high` (●)، `xhigh`، `max`. الافتراضي هو `medium` في Fable 5.2 وOpus 5.5 (النموذج الافتراضي منذ v2.1.280) وSonnet 5.5 وHaiku 5.5، و`high` في Fable 5.1 وFable 5 وOpus 5 (v2.1.219) وSonnet 5 وOpus 4.8 (v2.1.154) وOpus 4.6 وSonnet 4.6، و`xhigh` في Opus 4.7. يتوفر `xhigh` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7 (ويتراجع إلى `high` في Opus 4.6 / Sonnet 4.6). يعمل `max` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8/4.7/4.6 وSonnet 4.6 (للجلسة فقط). لا يحتوي Haiku 4.5 على مستويات جهد. يمتلك Opus 5 وOpus 4.8 وOpus 4.7 نافذة سياق أصلية بحجم 1M رمز (وصل إصلاح سياق 1M في v2.1.117 — قبل ذلك كان `/context` يحسب Opus 4.7 خطأً مقابل نافذة 200K ويطلق الضغط التلقائي مبكراً). منذ v2.1.129، يعرض `/context` تصوره المرئي داخل واجهة المستخدم فقط؛ لم يعد رسم ASCII يتسرب إلى سياق المحادثة (~1.6k رمز يتم توفيرها لكل استدعاء)، لذا يمكنك استدعاء `/context` بحرية.
- مشتركو Pro/Max على Opus 4.6 / Sonnet 4.6: رُفع الجهد الافتراضي من `medium` إلى `high` في v2.1.117.
- النماذج الأخرى: ميزانية ثابتة تصل إلى 31,999 رمزاً

**طرق الإعداد**:
- التبديل: `Alt+T` / `Option+T`، أو عبر `/config`
- عرض الاستدلال: `Ctrl+O` (الوضع التفصيلي verbose mode)
- تعيين الجهد: أمر `/effort` أو خيار `--effort`

**ميزانية مخصصة**:
```bash
export MAX_THINKING_TOKENS=1024
```

**مستوى الجهد** (مدعوم في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7 وOpus 4.6 وSonnet 4.6 — وليس Haiku 4.5):
```bash
export CLAUDE_CODE_EFFORT_LEVEL=high   # low (○), medium (◐), high (●), xhigh (Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is high on Opus 5 and Opus 4.8
```

**خيار CLI**:
```bash
claude --effort high "complex architectural review"
```

**أمر Slash**:
```
/effort high
```

> **ملاحظة:** الكلمة المفتاحية "ultrathink" في المطالبات تفعّل وضع الاستدلال العميق. منذ v2.1.311، عند كتابتها في الطرفية التفاعلية فإنها تشغّل تلك الدورة أيضاً بمستوى جهد `xhigh` على Opus 5.5 وSonnet 5.5 وHaiku 5.5 وFable 5.2 (v2.1.321+) وFable 5.1 عبر واجهة Anthropic API (تتحول الكلمة إلى ألوان قوس قزح عندما يكون ذلك ممكناً؛ وإذا كُتبت أثناء عمل Claude فإنها ترفع مستوى بقية تلك الدورة؛ وفي VS Code منذ v2.1.316). في Bedrock أو النماذج الأخرى، عيّن مستوى الجهد بدلاً من ذلك. يعطّل `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316) هذه الكلمة المفتاحية. مستويات الجهد `low` و`medium` و`high` و`max` مدعومة في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7 وOpus 4.6 وSonnet 4.6 (لا يدعمها Haiku 4.5). يتوفر `xhigh` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7. الجهد الافتراضي هو `medium` في Fable 5.2 وOpus 5.5 وSonnet 5.5 وHaiku 5.5، و`high` في Fable 5.1 وFable 5 وOpus 5 وSonnet 5 وOpus 4.8 (وOpus 4.6 / Sonnet 4.6) و`xhigh` في Opus 4.7. على عكس Opus 4.8 وOpus 4.7 اللذين يثبتان جهدهما الافتراضي عند التشغيل الأول، لا يفرض Opus 5 هذا التثبيت — فالمستوى الذي ضبطته سابقاً يستمر معك. يحتوي شريط تمرير `/effort` أيضاً على تبديل **Ultracode** (عبر Tab، أو `/effort ultracode [on|off]`)، وهو **ليس** مستوى جهد للنموذج — بل يجعل Claude ينسّق سير عمل ديناميكي بأي مستوى جهد تعمل به الجلسة. منذ v2.1.284 لم يعد يفرض `xhigh` ويبقى مفعّلاً عند تغيير المستوى؛ بينما لا يزال `--effort ultracode` و`effortLevel: "ultracode"` في Agent SDK يضبطان `xhigh`.

### التراجع التلقائي لمصنّف الأمان في Opus 5

بشكل منفصل عن [إعداد `fallbackModel`](#النماذج-الاحتياطية-fallbackmodel) (الذي يعالج الحمل الزائد وعدم التوفر)، يطبّق Claude Code **تراجعاً مبنياً على الفئة** عندما يعلّم مصنّف الأمان طلباً ما. يتطلب هذا Claude Code v2.1.219 أو أحدث.

- **Opus 5**: الطلبات المعلّمة بأمن سيبراني يُعاد تشغيلها على Opus 4.8. أما الطلبات المعلّمة بالبيولوجيا فتنتهي بالرفض بدلاً من ذلك، لأن Opus 5 يشغّل مصنّفات البيولوجيا الخاصة به دون نموذج بديل. تحصل على تلك الرفوضات منذ أول طلب معلّم.
- أعباء العمل في الأمن الهجومي أو البيولوجيا — مثل اختبار الاختراق، وتدريبات Capture the Flag (CTF)، وقواعد الكود القريبة من البيولوجيا — تثير التراجع التلقائي بشكل متكرر، وغالباً منذ الطلب الأول.

سبب أهمية ذلك هنا: إذا كنت تشغّل [وكلاء فرعيين لمراجعة الأمان](../04-subagents/README.md) أو أعمال CTF/اختبار الاختراق على Opus 5، فتوقع إعادة تشغيل صامتة على Opus 4.8 (بسقف جهد ونافذة سياق مختلفين) لمطالبات الأمن السيبراني، ورفضاً صريحاً للمطالبات القريبة من البيولوجيا. حدد نموذجاً مختلفاً صراحةً إذا أعاقك هذا السلوك.

**التحكم في التبديل** — يحدد إعداد `switchModelsOnFlag` (v2.1.170+، الافتراضي `true`) ما إذا كان التراجع يحدث بصمت. اضبطه على `false` وسيتوقف Claude Code مؤقتاً بدلاً من ذلك، ليتيح لك الاختيار بين تبديل النماذج وتعديل المطالبة. هذا التوقف المؤقت مخصص للمحادثة الرئيسية فقط: فالوكيل الفرعي لا يتوقف مؤقتاً أبداً، لذا مع **Ask each time** (`false`) يفشل طلب الوكيل الفرعي المعلّم بدلاً من تبديل النماذج (v2.1.318؛ الإصدارات الأقدم كانت تعيد تشغيله على النموذج البديل). يظهر في `/config` باسم **Switch models when a message is flagged**.

```json
{
  "switchModelsOnFlag": false
}
```

### فوائد التفكير الموسّع

- **استدلال عميق**: قضاء وقت أطول في التفكير في المشكلات المعقدة
- **قرارات معمارية أفضل**: اتخاذ خيارات مدروسة مع تقييم شامل
- **مراعاة الحالات الحدية**: التفكير في المشكلات والسيناريوهات المحتملة
- **تحليل متكامل**: نهج منظم لحل المشكلات المعقدة

### مثال: قرار معماري

```
User: ultrathink Should we use microservices or a monolith for our e-commerce platform?

Claude: Let me think through this architectural decision carefully...

<extended_thinking>
## Context Analysis
- Team size: 5 developers
- Expected traffic: 10k daily users initially
- Need to scale to 100k+ users
- Limited DevOps resources
- 6-month timeline to MVP

## Approach 1: Microservices
Pros:
+ Independent scaling
+ Technology flexibility
+ Team independence
+ Fault isolation

Cons:
- Operational complexity
- Network overhead
- Distributed tracing needed
- Requires DevOps expertise
- Slower initial development

## Approach 2: Monolith
Pros:
+ Simpler deployment
+ Faster initial development
+ Easier debugging
+ Lower operational overhead
+ Single codebase

Cons:
- Scaling challenges later
- All-or-nothing deployments
- Technology lock-in
- Potential for tight coupling

## Decision Factors
1. Team size (5 devs) → Favors monolith
2. DevOps resources (limited) → Favors monolith
3. Timeline (6 months) → Favors monolith
4. Future scale (100k users) → Achievable with monolith + caching
5. Complexity budget → Limited

## Recommendation
Start with a **modular monolith**:
- Single deployment unit
- Clear module boundaries
- Clean interfaces between modules
- Prepare for future extraction to microservices if needed

This gives you:
✓ Fast initial development
✓ Low operational complexity
✓ Option to extract services later
✓ Clear architecture

Migration path: When you reach 50k+ users or specific modules need independent scaling, extract those modules into microservices.
</extended_thinking>

**Recommendation**: Implement a modular monolith with clean module boundaries.

This approach balances your current constraints (team size, timeline, DevOps resources) with future scalability needs. You can migrate specific modules to microservices later when there's a clear business need.
```

### إعداد التفكير الموسّع

يُتحكم في التفكير الموسّع عبر متغيرات البيئة واختصارات لوحة المفاتيح وخيارات CLI:

```bash
# Set thinking token budget
export MAX_THINKING_TOKENS=16000

# Set effort level (Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6): low (○), medium (◐), high (●), xhigh (Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is high on Opus 5 and Opus 4.8
export CLAUDE_CODE_EFFORT_LEVEL=high
```

بدّل الحالة أثناء الجلسة باستخدام `Alt+T` / `Option+T`، أو اضبط الجهد باستخدام `/effort`، أو قم بالتكوين عبر `/config`.

> **موجه النظام المختصر (Lean system prompt - v2.1.154):** أصبح موجه النظام المختصر هو **الافتراضي** الآن لجميع النماذج باستثناء Haiku 4.5 وSonnet 5 وOpus 4.7 والنماذج الأقدم في تلك العائلات (يستخدمه Haiku 5.5 وSonnet 5.5 أيضاً)، مما يقلل الحمل الأساسي للرموز في Opus 5 وOpus 4.8.

---

## الوضع التلقائي

الوضع التلقائي (Auto Mode) هو وضع أذونات يستخدم مصنّف أمان في الخلفية لمراجعة كل إجراء قبل تنفيذه. يتيح لـ Claude العمل باستقلالية مع حظر العمليات الخطيرة. وهو متاح في جميع الخطط، ولكنه يتطلب نموذجاً مؤهلاً (Claude Opus 4.6 أو أحدث، أو Sonnet 4.6 أو أحدث، أو Haiku 5.5، أو نموذج Fable على Anthropic API وClaude Platform on AWS؛ وSonnet 5 أو أحدث، أو Opus 4.7 أو أحدث، أو Haiku 5.5، أو نموذج Fable على Bedrock وVertex وFoundry وجلسات بوابة تطبيقات Claude المسجلة الدخول). خلف بوابة على `ANTHROPIC_BASE_URL`، يرفض الوضع التلقائي أي نموذج يحتوي اسمه في البوابة على "haiku" باستثناء `claude-haiku-5-5`، كما يرفض Haiku 4.5 (v2.1.323). في خطط Team وEnterprise يكون مفعّلاً افتراضياً — ويمكن للمسؤولين إيقافه للمؤسسة في الإعدادات المُدارة.

### المتطلبات

يتوفر الوضع التلقائي فقط عندما يستوفي حسابك جميع هذه المتطلبات:

- **الخطة**: جميع الخطط.
- **المؤسسة**: في Team وEnterprise، يتوفر الوضع التلقائي افتراضياً. يمكن للمسؤولين إيقافه للمؤسسة بضبط `permissions.disableAutoMode` على `"disable"` في الإعدادات المُدارة.
- **النموذج**: على Anthropic API وClaude Platform on AWS — Claude Opus 4.6 أو أحدث، أو Sonnet 4.6 أو أحدث، أو Haiku 5.5، أو نموذج Fable. على Amazon Bedrock وGoogle Cloud's Agent Platform (Vertex AI) وMicrosoft Foundry وجلسات بوابة تطبيقات Claude المسجلة الدخول — فقط Claude Sonnet 5 أو أحدث، أو Opus 4.7 أو أحدث، أو Haiku 5.5 (v2.1.293+)، ونماذج Fable. النماذج الأقدم — Sonnet 4.5 وOpus 4.5 وHaiku 4.5 ونماذج claude-3 — غير مدعومة على أي مزود.
- **المزود**: متاح افتراضياً على Anthropic API وClaude Platform on AWS وAmazon Bedrock وGoogle Cloud's Agent Platform (Vertex AI) وMicrosoft Foundry وجلسات بوابة تطبيقات Claude المسجلة الدخول. في الإصدارات v2.1.158 حتى v2.1.206، كان الوضع التلقائي معطلاً على كل هذه المزودات باستثناء Anthropic API وClaude Platform on AWS ما لم تضبط `CLAUDE_CODE_ENABLE_AUTO_MODE=1`؛ وأزال v2.1.207 هذا الشرط. لا يزال المتغير مقبولاً للتوافق ولا تأثير له من v2.1.207 فصاعداً.
- **المصنّف**: يضيف تكلفة رموز إضافية، باستثناء خطط Enterprise وحسابات Claude API، حيث يشغّل v2.1.278+ الفحص من جانب الخادم دون رسوم

### تفعيل الوضع التلقائي

```bash
# Interactive sessions start in auto mode when no permission mode is configured (v2.1.284+)
# To pick it explicitly, for example when your settings default to another mode:
claude --permission-mode auto

# Or cycle to it with Shift+Tab in the REPL
```

> **تحديث v2.1.111**: لم يعد الوضع التلقائي يتطلب خيار `--enable-auto-mode`. يصل مشتركو Max إليه مباشرة على Opus 4.7.

> **تحديث v2.1.158**: أصبح الوضع التلقائي متاحاً على Bedrock وVertex وFoundry لـ Opus 4.7/4.8، مقيداً خلف `CLAUDE_CODE_ENABLE_AUTO_MODE=1`.
>
> **تحديث v2.1.207**: أُزيل شرط الاشتراك هذا. أصبح الوضع التلقائي متاحاً الآن افتراضياً على Bedrock وVertex AI وMicrosoft Foundry وجلسات بوابة تطبيقات Claude المسجلة الدخول لـ Claude Sonnet 5 وOpus 4.7 وOpus 4.8 وFable 5 (وOpus 5 من v2.1.219) — دون الحاجة إلى خيار أو متغير بيئة. يمكن للمسؤولين تعطيله عبر `disableAutoMode` في الإعدادات المُدارة. لا يزال `CLAUDE_CODE_ENABLE_AUTO_MODE` مقبولاً للتوافق ولكنه بلا تأثير من v2.1.207 فصاعداً.

أو اضبطه كوضع الأذونات الافتراضي:

```bash
claude --permission-mode auto
```

الضبط عبر التكوين:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### كيف يعمل المصنّف

يقيّم مصنّف الخلفية كل إجراء باستخدام ترتيب القرارات التالي:

1. **قواعد السماح/الرفض** -- يتم التحقق من قواعد الأذونات الصريحة أولاً
2. **الموافقة التلقائية على القراءة فقط/التعديلات** -- تمر قراءات الملفات وتعديلاتها تلقائياً
3. **المصنّف** -- يراجع مصنّف الخلفية الإجراء
4. **التراجع** -- يعود إلى سؤال المستخدم بعد 3 عمليات حظر متتالية أو 20 عملية حظر إجمالية

### الإجراءات المحظورة افتراضياً

يحظر الوضع التلقائي ما يلي افتراضياً:

| الإجراء المحظور | مثال |
|-----------------|------|
| التثبيت عبر التمرير إلى الصدفة (Pipe-to-shell) | `curl \| bash` |
| إرسال بيانات حساسة للخارج | مفاتيح API وبيانات اعتماد عبر الشبكة |
| عمليات النشر الإنتاجية | أوامر النشر التي تستهدف بيئة الإنتاج |
| الحذف الجماعي | `rm -rf` على مجلدات كبيرة |
| تغييرات IAM | تعديلات الأذونات والأدوار |
| الدفع القسري إلى main | `git push --force origin main` |

> **نقل مزيد من القرارات إلى المصنّف (v2.1.218)**: يقرر المصنّف أيضاً عمليات الإزالة التي تستهدف جذر نظام الملفات أو مجلد المنزل، مثل `rm -rf /` و`rm -rf ~`، بما في ذلك عندما تكون الإزالة داخل استبدال أمر أو عملية. قبل v2.1.218، كانت الصيغ البسيطة تطلب الموافقة بدلاً من ذلك، وطلبت صيغ الاستبدال الموافقة في v2.1.208 حتى v2.1.217. وبالمثل لم تعد فحوصات الخلفية `&` ومسارات Windows المشبوهة تفتح مربعات حوار الأذونات — بل يحكم عليها المصنّف. منذ v2.1.281، تطلب عمليات الإزالة المعترف بها للمسارات الحرجة مثل هذه الموافقة مجدداً في الوضع التلقائي، مع عد تنازلي لمدة دقيقتين في الطرفية ورفض فوري في أي مكان آخر؛ ويقرر المصنّف بشأنها فقط مع `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1`.

### الإجراءات المسموح بها افتراضياً

| الإجراء المسموح به | مثال |
|--------------------|------|
| عمليات الملفات المحلية | قراءة وكتابة وتعديل ملفات المشروع |
| تثبيت التبعيات المعلنة | `npm install`، `pip install` من ملف البيان (manifest) |
| طلبات HTTP للقراءة فقط | `curl` لجلب التوثيق |
| الدفع إلى الفرع الحالي | `git push origin feature-branch` |

### إعداد الوضع التلقائي

**طباعة القواعد الافتراضية بصيغة JSON**:
```bash
claude auto-mode defaults
```

**استعادة إعدادات الوضع التلقائي الافتراضية** (v2.1.212)، مع مطالبة تأكيد (`--yes` للتخطي):
```bash
claude auto-mode reset
claude auto-mode reset --yes
```

**تكوين البنية التحتية الموثوقة** عبر الإعداد المُدار `autoMode.environment` لعمليات النشر المؤسسية. يتيح ذلك للمسؤولين تحديد بيئات CI/CD الموثوقة وأهداف النشر وأنماط البنية التحتية.

**صياغة إدخالات البيئة باستخدام `/auto-mode-setup`**: يقرأ الأمر الموجه مشروعك وجلساتك الأخيرة ويقترح إدخالات `autoMode.environment` (وأحياناً قواعد)، ويكتبها في `~/.claude/settings.json` إذا وافقت. تحتاج خطط Pro وMax وUltra وTeam إلى v2.1.228+ (وv2.1.233+ على Windows الأصلي)؛ وتحتاج خطط Enterprise ومفاتيح Claude Console API إلى v2.1.283+. ومنذ v2.1.304 يعمل أيضاً على Bedrock وVertex وFoundry ومع إيقاف القياس عن بُعد (telemetry).

#### توسيع الافتراضيات باستخدام `"$defaults"` (v2.1.118)

منذ v2.1.118، يقبل كل من `autoMode.allow` و`autoMode.soft_deny` و`autoMode.environment` رمز `"$defaults"` الذي **يضيف** قواعدك إلى القائمة المدمجة بدلاً من استبدالها. قبل v2.1.118، كانت أي مصفوفة يحددها المستخدم تستبدل القواعد المدمجة بصمت. لا تزال المصفوفة التي تخلو من `"$defaults"` تستبدل القواعد المدمجة لذلك القسم، باستثناء أنه منذ v2.1.316 تحتفظ قائمة `allow` الخالية منه بالقاعدة المدمجة في مطالبات المهام المجدولة.

#### الحظر غير المشروط باستخدام `autoMode.hard_deny` (v2.1.136)

`autoMode.hard_deny` (v2.1.136+) هي مصفوفة من قواعد المصنّف التي تحظر فئة من الإجراءات **بغض النظر عن نية المستخدم المستنتجة**. استخدمها للإجراءات التي يجب ألا تُنفذ أبداً في الوضع التلقائي — مثل `rm -rf` على المسارات الجذرية أو `git push --force` على الفروع المحمية. على عكس `soft_deny`، لا تقبل قواعد الحظر الصارم التفاوض من قِبل المصنّف.

```json
{
  "autoMode": {
    "hard_deny": ["Bash(rm -rf /:*)", "Bash(git push --force*)"]
  }
}
```

**بدون `"$defaults"` (يستبدل القواعد المدمجة لذلك القسم — السلوك الوحيد قبل v2.1.118):**

```json
{
  "autoMode": {
    "allow": ["Bash(gh pr list:*)"]
  }
}
```

**بعد (يوسّع القواعد المدمجة — v2.1.118+):**

```json
{
  "autoMode": {
    "allow": ["$defaults", "Bash(gh pr list:*)"],
    "soft_deny": ["$defaults", "Bash(kubectl delete:*)"],
    "environment": ["$defaults", "trusted-ci.internal"]
  }
}
```

استخدم `"$defaults"` للاحتفاظ بالقواعد الأساسية المضمنة مع إضافة قواعد خاصة بالمؤسسة أو المشروع فوقها.

#### تصنيف كل أمر صدفة باستخدام `autoMode.classifyAllShell` (v2.1.193)

يوجه `autoMode.classifyAllShell` (قيمة منطقية، v2.1.193+) **جميع** أوامر Bash/PowerShell عبر مصنّف الوضع التلقائي. فعّله عندما تريد أن يفحص المصنّف كل أمر صدفة في الجلسة.

```json
{
  "autoMode": {
    "classifyAllShell": true
  }
}
```

يعرض الإصدار نفسه **سبب الرفض** عندما يحظر الوضع التلقائي إجراءً ما — ويظهر في نص الجلسة، وإشعار الرفض، وعلامة التبويب **Recently blocked** تحت `/permissions` (كان اسمها Recently denied قبل v2.1.314) (v2.1.193+).

#### الحماية المدمجة المعتمدة على النية (v2.1.183)

بشكل منفصل عن `hard_deny` الذي يضبطه المستخدم، يحظر الوضع التلقائي الأوامر التدميرية التالية افتراضياً ما لم تطلبها صراحةً في هذه الجلسة:

- `git reset --hard`، `git checkout -- .`، `git clean -fd`، `git stash drop`
- `git commit --amend` (عندما لم يكن الالتزام من إنشاء الوكيل في هذه الجلسة)
- `terraform destroy`، `pulumi destroy`، `cdk destroy` (ما لم تطلب المكدس المحدد)

هذه حماية افتراضية مدمجة تعتمد على النية المستنتجة — ولا تحتاج إلى إضافتها إلى `hard_deny` بنفسك.

### سلوك التراجع

عندما يكون المصنّف غير متأكد، يتراجع الوضع التلقائي إلى سؤال المستخدم:
- بعد **3 عمليات حظر متتالية** من المصنّف
- بعد **20 عملية حظر إجمالية** من المصنّف في جلسة واحدة

يضمن هذا احتفاظ المستخدم دائماً بالتحكم عندما يتعذر على المصنّف الموافقة بثقة على إجراء ما.

### تهيئة أذونات مكافئة للوضع التلقائي

إذا كنت تريد نهجاً أبسط بدون مصنّف الخلفية، يمكنك تهيئة `~/.claude/settings.json` بخط أساس محافظ من قواعد الأذونات الآمنة. يبدأ السكربت بقواعد القراءة فقط والفحص المحلي، ثم يتيح لك الاشتراك في التعديلات والاختبارات وعمليات كتابة git المحلية وتثبيت الحزم وإجراءات كتابة GitHub فقط عندما تريدها.

**الملف:** `09-advanced-features/setup-auto-mode-permissions.py`

```bash
# Preview what would be added (no changes written)
python3 09-advanced-features/setup-auto-mode-permissions.py --dry-run

# Apply the conservative baseline
python3 09-advanced-features/setup-auto-mode-permissions.py

# Add more capability only when you need it
python3 09-advanced-features/setup-auto-mode-permissions.py --include-edits --include-tests
python3 09-advanced-features/setup-auto-mode-permissions.py --include-git-write --include-packages
```

يضيف السكربت قواعد عبر هذه الفئات:

| الفئة | أمثلة |
|-------|-------|
| أدوات القراءة فقط الأساسية | `Read(*)`، `Grep(*)`، `Agent(*)`، `WebSearch(*)`، `WebFetch(*)` |
| الفحص المحلي | `Bash(git status:*)`، `Bash(git log:*)`، `Bash(git diff:*)`، `Bash(cat:*)` |
| التعديلات الاختيارية | `Edit(*)` |
| الاختبار/البناء الاختياري | `Bash(pytest:*)`، `Bash(python3 -m pytest:*)`، `Bash(cargo test:*)` |
| كتابات git الاختيارية | `Bash(git add:*)`، `Bash(git commit:*)`، `Bash(git checkout:*)`، `Bash(git switch:*)`، `Bash(git stash:*)`، `Bash(git tag:*)` |
| مديرو الحزم | `Bash(npm ci:*)`، `Bash(npm install:*)`، `Bash(pip install:*)`، `Bash(pip3 install:*)` |
| البناء والاختبار | `Bash(make:*)`، `Bash(pytest:*)`، `Bash(go test:*)` |
| أوامر الصدفة الشائعة | `Bash(ls:*)`، `Bash(cat:*)`، `Bash(wc:*)` |
| GitHub CLI | `Bash(gh pr view:*)`، `Bash(gh pr create:*)`، `Bash(gh issue list:*)` |

تُستبعد العمليات الخطيرة (`rm -rf`، `sudo`، force push، `DROP TABLE`، `terraform destroy`، إلخ) عمداً. السكربت متكرر التطبيق بأمان (idempotent) — تشغيله مرتين لن يكرر القواعد.

---

## المهام الخلفية

تتيح المهام الخلفية تنفيذ العمليات طويلة الأمد دون حجب محادثتك.

### ما هي المهام الخلفية؟

تعمل المهام الخلفية بشكل غير متزامن بينما تواصل العمل:
- مجموعات الاختبار الطويلة
- عمليات البناء
- ترحيل قواعد البيانات
- سكربتات النشر
- أدوات التحليل

**الاستخدام الأساسي:**
```bash
User: Run tests in background

Claude: Started task bg-1234

/tasks    # View and manage background work (shells and subagents); stop a task from here
Ctrl+B    # Move a running Bash command or agent to the background
```

### بدء المهام الخلفية

```
User: Run the full test suite in the background

Claude: Starting tests in background (task-id: bg-1234)
You can continue working while tests run.

[You can continue the conversation]

User: Meanwhile, let's refactor the auth module

Claude: [Works on auth module while tests run in background]

[Later, when tests complete]

Claude: 📢 Background task bg-1234 completed:
✅ 245 tests passed
❌ 3 tests failed
View results: /tasks
```

### إدارة المهام الخلفية

نفّذ `/tasks` (الاسم البديل `/bashes`) لعرض الصدفات والوكلاء الفرعيين قيد التشغيل، أو فتح أحدهم لرؤية مخرجاته، أو إيقافه. منذ v2.1.319، يعرض صف **Earlier in this session** الوكلاء الفرعيين المنتهين، والذين يمكنك إعادة فتحهم ومراسلتهم حتى بعد إعادة التشغيل. منذ v2.1.321، لأي أمر يتجاوز 1,000 حرف، تعرض إشعارات الأوامر الخلفية ونتائج `TaskStop` لـ Claude بداية الأمر ونهايته فقط، مما يوفر السياق. لا توجد أوامر فرعية لـ `/task`.

```text
User: /tasks

[Opens the background-work view: running shells and subagents,
 including subagents that have finished. Select one to see its
 output, or stop it from here.]
```

### مثال: التطوير المتوازي

```
User: Run the build in the background

Claude: Starting build... (task-id: bg-5001)

User: Also run the linter in background

Claude: Starting linter... (task-id: bg-5002)

User: While those run, let's implement the new API endpoint

Claude: [Implements API endpoint while build and linter run]

[10 minutes later]

Claude: 📢 Build completed successfully (bg-5001)
📢 Linter found 12 issues (bg-5002)

User: Show me the linter issues

Claude: [Shows linter output from bg-5002]
```

### الإعداد

لا يوجد قسم في `settings.json` للمهام الخلفية. يتم التحكم في الميزة بواسطة متغير بيئة:

```bash
# Turn off background Bash/subagent runs and Ctrl+B (MCP tasks and the Monitor tool still run in the background)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1
```

التزامن ليس إعداداً للمهام الخلفية أيضاً — فعدد الوكلاء الذين يعملون في وقت واحد يتحكم فيه `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (الافتراضي `20`).

تخضع أوامر Bash وPowerShell الخلفية لحد زمني فقط في الجلسات غير المراقبة (v2.1.288): في تشغيل `-p` أو جلسة Agent SDK أو CI أو جلسة سحابية، يتوقف الأمر الذي بدأ بـ `run_in_background` بعد مهلة `timeout` الخاصة به — 30 دقيقة افتراضياً (10 دقائق في تشغيل `-p` الذي تمرر مطالبته كنص بدلاً من `--input-format stream-json`)، وبحد أقصى ساعتان — ويتم إشعار Claude عند إيقافه. أما الأوامر الخلفية في الطرفية أو تطبيق سطح المكتب أو جلسة VS Code فليس لها حد زمني (في v2.1.285–v2.1.287 كان الحد يطبق على كل جلسة).

---

## أداة Monitor (التدفقات المعتمدة على الأحداث)

> **جديد في v2.1.98**: تتيح أداة Monitor لـ Claude مراقبة stdout لأمر خلفي والتفاعل في اللحظة التي يظهر فيها حدث مطابق — لتحل محل حلقات الاستطلاع (polling) و`sleep` لانتظار العمليات طويلة الأمد.

ترتبط Monitor بأي أمر صدفة يكتب إلى stdout. يصبح كل سطر stdout من الأمر إشعاراً يوقظ الجلسة. يحدد Claude الأمر؛ ويبث النظام المخرجات ويسلّم الأحداث فور انطلاقها. راجع قسم [المهام الخلفية](#المهام-الخلفية) ذي الصلة لإطلاق العمليات الأساسية.

يمكن لـ Monitor أيضاً فتح WebSocket ومعاملة كل رسالة واردة كحدث. منذ v2.1.319، ترفض قاعدة deny على كل أمر Bash (`Bash` أو `Bash(*)`) عمليات المراقبة هذه، وتحت قاعدة ask مماثلة تُسأل دائماً — ولا يمكن لقاعدة السماح لـ Monitor أو وضع `bypassPermissions` أو مصنّف الوضع التلقائي الموافقة عليها نيابة عنك. إذا فشلت مراقبة خلف وكيل (proxy) بالخطأ `could not resolve <host>`، فأعد التشغيل مع `CLAUDE_CODE_PROXY_RESOLVES_HOSTS=1`.

> **المهل النهائية (v2.1.271)**: تحمل كل مراقبة Monitor الآن مهلة نهائية — بحد أقصى 30 دقيقة، أو 10 دقائق في تشغيلات `-p` أحادية المطالبة. عند انقضاء المهلة، يُشعَر Claude ليتمكن من إعادة تفعيل المراقبة. لم تعد هناك طريقة لتفعيل مراقبة لا تنتهي مهلتها أبداً.

> **التوفر (v2.1.310)**: على Amazon Bedrock أو Claude Platform on AWS أو Google Cloud's Agent Platform أو Microsoft Foundry، أو مع تعيين `DISABLE_TELEMETRY` أو `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`، تحتاج Monitor إلى Claude Code v2.1.310 أو أحدث. وعلى Windows تحتاج إلى Git Bash.

> **الخطافات (v2.1.314)**: تعمل الخطافات (hooks) التي تطابق `Bash` الآن أيضاً على أوامر الصدفة التي تبدأها أداة Monitor — يمكنها الحظر أو السؤال، ولكن لا يمكنها الموافقة عليها أو إعادة كتابتها — وشرط `if` في الخطاف مثل `Monitor(tail *)` يطابق أوامر Monitor بالطريقة نفسها التي يطابق بها `Bash(tail *)` أوامر Bash.

### لماذا هي مهمة

الاستطلاع باستخدام `/loop` أو `sleep` يستهلك رحلة API كاملة في كل دورة، سواء تغير شيء أم لا. تبقى Monitor صامتة حتى ينطلق حدث، مستهلكةً **صفراً من الرموز** بينما الأمر هادئ. وعندما يقع حدث بالفعل، يتفاعل Claude فوراً — دون تأخير في الاكتشاف بانتظار دورة الاستطلاع التالية. لأي شيء يستمر لأكثر من بضع دقائق، يعد هذا أرخص وأسرع من حلقات الاستطلاع.

### نمطان شائعان

**مرشحات التدفق (Stream filters)** تراقب المخرجات المستمرة من مصدر طويل الأمد. يعمل الأمر إلى الأبد؛ وكل سطر مطابق يمثل حدثاً.

```bash
tail -f /var/log/app.log | grep --line-buffered "ERROR"
```

**مرشحات الاستطلاع والإصدار (Poll-and-emit filters)** تفحص مصدراً بشكل دوري ولا تصدر إشعاراً إلا عند تغير شيء ما. استخدم هذا لواجهات API أو قواعد البيانات أو أي شيء دون تدفق أصلي.

```bash
last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
while true; do
  gh api "repos/owner/repo/issues/123/comments?since=$last" || true
  last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  sleep 30
done
```

### مثال عملي

"Start my dev server and monitor it for errors." يطلق Claude الخادم كمهمة خلفية، ويرفق مرشح Monitor (`tail -F server.log | grep --line-buffered -E "ERROR|FATAL"`)، وتهدأ الجلسة. في اللحظة التي يظهر فيها سطر خطأ في السجل، يستيقظ Claude، ويقرأ الخطأ، ويمكنه التفاعل — إعادة تشغيل الخادم، أو إصلاح الخطأ، أو عرضه لك — دون أن تضطر للمتابعة بنفسك.

> **تحذير**: عند التمرير إلى `grep`، استخدم **دائماً** `grep --line-buffered`. بدونها، يخزن grep مخرجات stdout مؤقتاً في كتل بحجم 4KB، مما قد يؤخر الأحداث لدقائق في التدفقات منخفضة الحركة. هذا هو السبب الأول لتعطل Monitor عملياً — إذا بدا مرشحك صامتاً عندما لا ينبغي له ذلك، فتحقق من خيار `--line-buffered` أولاً.

---

## سير العمل الديناميكي

> **جديد في v2.1.154**

يتيح سير العمل الديناميكي لـ Claude تنسيق عشرات إلى مئات من [الوكلاء الفرعيين](../04-subagents/README.md) في الخلفية **بشكل حتمي** — توزيع المهام (fan-out)، وخطوط الأنابيب، والمراحل المتوازية المشفرة في سكربت بدلاً من تركها لارتجال النموذج. حيث يحمل الوكيل الواحد نافذة سياق واحدة، يفكك سير العمل المهمة عبر العديد من الوكلاء ويعيد تجميع نتائجهم.

اعتباراً من v2.1.219، يضبط سير العمل الديناميكي افتراضياً على **إرشاد الحجم المتوسط (استهدف أقل من 10 وكلاء)** — أو إلى **صغير** عندما تكون مسجلاً الدخول على خطة Pro، منذ v2.1.271. اختر حجماً آخر — أو غير مقيد — عبر **Dynamic workflow size** في `/config`، أو اضبط مفتاح `workflowSizeGuideline` في ملف الإعدادات. يعرض سطر حالة سير العمل الجاري الحجم النشط ويشير إلى `/config` لتغييره.

### متى تستخدمها

- **تغطية شاملة** — تدقيق أو مراجعة عبر العديد من الملفات/الأبعاد بالتوازي.
- **الثقة** — توليد وجهات نظر مستقلة، ثم التحقق من النتائج بشكل تنافسي قبل الالتزام.
- **التوسع لما بعد سياق واحد** — عمليات الترحيل الكبيرة، أو المسوحات الواسعة، أو البحث الذي لا يسعه سياق واحد.

بالنسبة لمهمة لمرة واحدة تفهمها بالفعل، لا يزال الوكيل الواحد (أو التعديل المباشر) هو الأداة المناسبة — يؤتي سير العمل ثماره عندما يتفرع العمل.

### الإطلاق والعرض

- **الإطلاق**: اطلب من Claude إنشاء سير عمل للمهمة (مثل "run a workflow to review every file in `src/`"). يؤلف Claude سكربت التنسيق ويشغله في الخلفية.
- **العرض**: يعرض الأمر `/workflows` عمليات سير العمل الجارية والمكتملة مع التقدم المباشر.
- **`ultracode`**: شغّله بتبديل Ultracode في شريط تمرير `/effort` (Tab) أو `/effort ultracode [on|off]` — ينسّق Claude حينها سير العمل الديناميكي افتراضياً، بأي مستوى جهد تعمل به الجلسة. منذ v2.1.284 يترك التبديل مستوى الجهد دون تغيير (كان يفرض `xhigh` سابقاً)؛ بينما لا يزال `--effort ultracode` و`effortLevel: "ultracode"` في Agent SDK يضبطان `xhigh`. يستمر `/effort ultracode` للجلسة؛ اضبط مفتاح `ultracode` في الإعدادات لبدء كل جلسة به (لا يقبل `effortLevel` و`CLAUDE_CODE_EFFORT_LEVEL` قيمة `ultracode`). (اعتباراً من v2.1.160 الكلمة المفتاحية المشغّلة هي `ultracode`؛ ولم تعد كلمة "workflow" المجردة تطلق التشغيل.)

يبني سير العمل على نموذج الوكلاء الفرعيين — راجع [الوكلاء الفرعيون](../04-subagents/README.md) لمعرفة كيفية تعريف كل وكيل وتحديد نطاقه.

---

## المهام المجدولة

تتيح لك المهام المجدولة تشغيل المطالبات تلقائياً وفق جدول متكرر أو كتذكيرات لمرة واحدة. المهام محصورة بنطاق الجلسة — فهي تنطلق فقط أثناء تشغيل Claude Code. عندما تستأنف باستخدام `--resume` أو `--continue`، يستعيد Claude Code المهام التي لم تنتهِ صلاحيتها، باستثناء المهام لمرة واحدة التي فات وقتها و`/loop` ذاتي التوقيت (نفّذ `/loop` مجدداً لإعادة تشغيله). متاح منذ v2.1.72+.

> **تغيّر اسم "Routines" إلى "cloud scheduled tasks" (أكتوبر 2026)**: أعادت وثائق Anthropic تسمية Routines — وهي المهام السحابية التي تنشئها عبر `/schedule` (الاسم البديل `/routines`؛ انظر أدناه) — إلى **cloud scheduled tasks (المعروفة سابقاً بـ routines)**، وتسمي مهام `/loop` وcron في هذه الصفحة **session-scoped scheduled tasks**. لا يزال الاسم القديم باقياً في عنوان `claude.ai/code/routines` وواجهة `/fire` API وتبديل المسؤول **Scheduled tasks (Was Routines)**.

### الأمر `/loop`

```bash
# Explicit interval
/loop 5m check if the deployment finished

# Natural language
/loop check build status every 30 minutes
```

تُدعم أيضاً تعبيرات cron القياسية ذات 5 حقول للجدولة الدقيقة.

### التذكيرات لمرة واحدة

اضبط تذكيرات تنطلق مرة واحدة في وقت محدد:

```
remind me at 3pm to push the release branch
in 45 minutes, run the integration tests
```

### إدارة المهام المجدولة

| الأداة | الوصف |
|--------|-------|
| `CronCreate` | إنشاء مهمة مجدولة جديدة |
| `CronList` | عرض جميع المهام المجدولة النشطة. منذ v2.1.136، تتضمن المخرجات أيضاً المحددات ونص المطالبة المجدول، لتتمكن من تدقيق ما سيشغله كل cron دون فتحه. |
| `CronDelete` | إزالة مهمة مجدولة |

**الحدود والسلوك**:
- ما يصل إلى **50 مهمة مجدولة** لكل جلسة
- محصورة بنطاق الجلسة — تُستعاد عند `--resume`/`--continue` ما لم تنتهِ صلاحيتها
- تنتهي صلاحية المهام المتكررة تلقائياً بعد **7 أيام** من إنشائها (تنطلق مرة أخيرة، ثم تحذف نفسها)
- تنطلق المهام فقط أثناء تشغيل Claude Code — لا يوجد تعويض للتشغيلات الفائتة

> **المهارات التي تعلن `allowed-tools` أو خطافات تسأل أولاً (v2.1.325)**: يضيف سجل التغييرات أن المهام المجدولة و`/loop` تسأل الآن قبل تشغيل مهارة تعلن `allowed-tools` أو خطافات؛ أضف `Skill(name)` إلى `permissions.allow` لتشغيلها دون مراقبة. يعرض خيار "Always allow" في Desktop وIDE ومضيفي SDK الآن قاعدة بمفردها فقط عندما يؤدي حفظها إلى السماح بذلك الأمر مجدداً، لذا قد تنتظرك الآن مهمة مجدولة كانت تعتمد على واحدة منها. لم تدرج وثائق المهام المجدولة أياً من التغييرين بعد.

### تفاصيل السلوك

| الجانب | التفصيل |
|--------|---------|
| **ارتعاش التكرار (Recurring jitter)** | تتأخر حتى نصف الفجوة إلى التشغيل التالي، وبحد أقصى 30 دقيقة؛ أما مهمة `*/5 * * * *` (ما ينشئه `/loop 5m`) فلا تتأخر وتبدأ قبل 15 ثانية |
| **ارتعاش المرة الواحدة (One-shot jitter)** | حتى 90 ثانية مبكراً عند جدولتها لـ `:00` أو `:30` |
| **التشغيلات الفائتة** | لا يوجد تعويض — يتم تخطيها إذا لم يكن Claude Code قيد التشغيل |
| **الاستمرارية** | تُستعاد عند `--resume`/`--continue`، باستثناء المهام منتهية الصلاحية، والمهام لمرة واحدة التي فات موعدها، و`/loop` ذاتي التوقيت؛ ولا يتم تعويض التشغيلات الفائتة |

### المهام المجدولة السحابية (Cloud Scheduled Tasks)

استخدم `/schedule` لإنشاء مهام مجدولة سحابية تعمل على بنية Anthropic التحتية:

```
/schedule daily at 9am run the test suite and report failures
```

تستمر المهام المجدولة السحابية عبر عمليات إعادة التشغيل ولا تتطلب تشغيل Claude Code محلياً. يبدأ كل تشغيل في الوضع التلقائي ما لم يكن غير متاح، بحيث يوافق المصنّف على الإجراءات أو يحظرها؛ ومع ذلك يتوقف التشغيل وينتظر في جلسته إجابةً عندما تطابق قاعدة ask أو تصل عمليات الحظر إلى عتبات الحظر المتكرر للوضع التلقائي. في خطط Enterprise التي تستخدم أدواراً مخصصة، تحتاج أيضاً إلى دور يملك إذن المهام المجدولة.

### تعطيل المهام المجدولة

```bash
export CLAUDE_CODE_DISABLE_CRON=1
```

> **تعطيل `/schedule` تلقائياً في فئات مفاتيح API (v2.1.139)**: يتعطل `/schedule` السحابي بصمت عندما يكون أي من `ANTHROPIC_API_KEY` أو `ANTHROPIC_AUTH_TOKEN` أو `apiKeyHelper` معيّناً — حتى لو كنت مسجلاً الدخول أيضاً بحساب claude.ai. ويعطّل الشرط نفسه [التحكم عن بُعد](#تعطيل-التحكم-عن-بُعد-disableremotecontrol-v21128) وموصلات claude.ai MCP وتفضيلات الإشعارات. ألغِ تعيين مفتاح API (أو شغّل على فئة OAuth لـ Pro/Max/Ultra) لاستخدام `/schedule`. لا يتأثر `CronCreate` المحلي.

### مثال: مراقبة عملية نشر

```
/loop 5m check the deployment status of the staging environment.
        If the deploy succeeded, notify me and stop looping.
        If it failed, show the error logs.
```

> **نصيحة**: المهام المجدولة محصورة بنطاق الجلسة. للأتمتة الدائمة التي تستمر بعد إعادة التشغيل، استخدم خطوط أنابيب CI/CD أو GitHub Actions أو المهام المجدولة في تطبيق سطح المكتب بدلاً من ذلك.

---

## أوضاع الأذونات

تتحكم أوضاع الأذونات في الإجراءات التي يمكن لـ Claude اتخاذها دون موافقة صريحة.

### أوضاع الأذونات المتاحة

| الوضع | السلوك |
|---|---|
| `manual` | قراءة الملفات فقط؛ يطلب الإذن لجميع الإجراءات الأخرى. أُعيدت تسميته من `default` في v2.1.200 — لا يزال `default` مقبولاً كاسم بديل |
| `acceptEdits` | قراءة وتعديل الملفات؛ يطلب الإذن للأوامر |
| `plan` | قراءة الملفات فقط (وضع البحث، دون تعديلات) |
| `auto` | جميع الإجراءات مع فحوصات مصنّف الأمان في الخلفية. يتطلب نموذجاً مؤهلاً (Sonnet 5 أو أحدث، أو Opus 4.7 أو أحدث، أو Haiku 5.5، أو نموذج Fable على كل مزود؛ كما يتأهل Opus 4.6 وSonnet 4.6 على Anthropic API وClaude Platform on AWS) ومزوداً مؤهلاً — متاح في جميع الخطط، راجع [الوضع التلقائي](#الوضع-التلقائي) |
| `bypassPermissions` | جميع الإجراءات دون مطالبات، باستثناء الإجراءات التي لا يوافق عليها أي وضع تلقائياً، مثل عمليات الإزالة `rm` للمسارات الحرجة (خطير) |
| `dontAsk` | تُنفذ الأدوات الموافق عليها مسبقاً فقط؛ وتُرفض جميع الأدوات الأخرى |

> **ملاحظة**: أُعيدت تسمية وضع الأذونات `default` إلى **Manual** في v2.1.200 (عبر CLI و`--help` وVS Code وJetBrains)، وتظهر شارة رمادية ⏸ في التذييل أثناء نشاطه (v2.1.203). يعمل كل من `--permission-mode manual` و`--permission-mode default`، وكذلك `"defaultMode": "manual"` و`"defaultMode": "default"` في الإعدادات. لاحظ أن مفتاح الإعدادات هو `permissions.defaultMode` — ولا يوجد مفتاح `permissions.mode`، لذا تستخدم الأمثلة أدناه التهجئة القياسية.

تنقّل بين الأوضاع باستخدام `Shift+Tab` في CLI. اضبط الوضع الافتراضي باستخدام خيار `--permission-mode` أو إعداد `permissions.defaultMode`. عند عدم تكوين أي وضع أذونات، تبدأ جلسات الطرفية التفاعلية وVS Code في الوضع التلقائي على كل خطة ومزود منذ v2.1.284 (فعل v2.1.283 ذلك فقط على المزودات الخارجية مثل Bedrock وGoogle Cloud's Agent Platform وFoundry، أو مع إيقاف القياس عن بُعد)؛ ولا يزال `permissions.defaultMode` يتجاوزه. عندما يحدد خيار `--permission-mode` أو ملف إعدادات أو هذا الافتراضي `auto` ولكن الوضع التلقائي غير متاح للجلسة، تبدأ الجلسة في وضع Manual، الذي يسأل أولاً؛ وأصلح v2.1.323 بدء `--permission-mode auto` وإعداد `defaultMode: auto` لمثل هذه الجلسة في وضع قد يسمح بالمزيد. منذ v2.1.302، يبدأ تشغيل `claude -p` أو Agent SDK دون تعيين وضع أذونات في وضع Manual (قيمة التكوين `default`) ويرفض استدعاءات الأدوات التي تحتاج إلى موافقة؛ مرر `--permission-mode` (مثل `auto` أو `acceptEdits`) أو `--allowedTools`.

> **وضع التخطيط يحيل أوامر الصدفة إلى المصنّف (v2.1.218)**: عندما يكون [الوضع التلقائي](#الوضع-التلقائي) متاحاً وإعداد `useAutoModeDuringPlan` مفعّلاً — وهو مفعّل افتراضياً — يراجع المصنّف أوامر الصدفة أثناء التخطيط بدلاً من سؤالك. تُنفذ الأوامر الموافق عليها، وتُحظر المرفوضة. ولا يزال وضع التخطيط يحظر كتابة الملفات بشكل غير مشروط.

اعتباراً من v2.1.160، يطلب حتى `acceptEdits` الإذن قبل كتابة ملفات بدء تشغيل الصدفة (`.zshenv`، `.zlogin`، `.bash_login`، `~/.config/git/`) وإعدادات البناء المنفذة للكود (`.npmrc`، `.yarnrc*`، `bunfig.toml`، `.bazelrc`، `.pre-commit-config.yaml`، `.devcontainer/`، …)، والتي قد تؤدي بخلاف ذلك إلى تنفيذ أوامر غير مقصودة.

> **توسيع تغطية المسارات لـ `--dangerously-skip-permissions` (v2.1.121، v2.1.126)**: يتجاوز خيار CLI `--dangerously-skip-permissions` (ووضع `bypassPermissions` المكافئ) الآن المطالبات للكتابة في قائمة سماح أوسع بكثير — `.claude/skills/`، `.claude/agents/`، `.claude/commands/`، `.claude/`، `.git/`، `.vscode/`، وملفات تكوين الصدفة. لا تزال أوامر الإزالة الكارثية (`rm -rf /`، إلخ) تطلب الإذن في هذا الوضع — منذ v2.1.281 تنتظر مطالبة الطرفية دقيقتين، ثم ترفض الأمر مع تلميح لإعادة الكتابة حتى تستمر الجلسات غير المراقبة، ومنذ v2.1.309 يرفضها تطبيق سطح المكتب وVS Code فوراً مع ذلك التلميح ما لم يسمح خطاف `PermissionRequest` بذلك (يعطّل `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1` مهلة الطرفية ويجعل لوحة VS Code تسأل بدلاً من ذلك). يتعامل الوضع التلقائي مع عمليات الإزالة الحرجة هذه بالطريقة نفسها — مطالبة لمدة دقيقتين في الطرفية، ورفض فوري في أي مكان آخر — ويرسلها إلى المصنّف فقط عند تعيين ذلك المتغير. وتحصل الأوامر المعلّمة بـ `Dangerous rm operation not ruled out` (قد تقرأها الصدفة بشكل مختلف عما تم تحليله) على المعاملة نفسها، ولا توافق عليها أي قاعدة سماح `Bash(*)` أو سماح تلقائي في وضع الحماية أو `"allow"` في `PreToolUse`. منذ v2.1.311، يتيح بدء Claude Code مع `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1` في بيئة الإطلاق (يُتجاهل في كتلة `env` بالإعدادات) تشغيل عمليات الإزالة هذه دون مطالبة في وضع `bypassPermissions` نفسه — وليس في وضع التخطيط أو لوحة VS Code أو Desktop، وليس أثناء سريان خطاف `PermissionRequest` أو قاعدة رفض أو سؤال على Bash أو Edit أو Read أو `--permission-prompt-tool`. منذ v2.1.304 تحصل عملية `rm` متكررة لمسار قرص محمّل مثل `/Volumes/USB` أو `/mnt/c/Users` في WSL على المعاملة نفسها حتى مع وجود قاعدة سماح لـ `rm`؛ ابدأ Claude Code مع `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1` لإيقاف تلك المطالبة (يُتجاهل في كتلة `env` بالإعدادات). تعامل مع الخيار كأداة أكثر حدة من ذي قبل؛ استخدمه فقط في بيئات الحماية المؤقتة.

> **اكتشاف الصدفة في Windows (v2.1.120، v2.1.126)**: لم يعد Git for Windows / Git Bash مطلوباً. عند غياب Git Bash، يستخدم Claude Code أداة PowerShell كأداة صدفة. ومن v2.1.126 أصبحت PowerShell هي الصدفة *الأساسية* عندما تكون أداة PowerShell مفعّلة، ويشمل الاكتشاف PowerShell 7 المثبت عبر Microsoft Store، أو MSI دون PATH، أو كـ `.NET global tool`.

> **تفعيل أداة PowerShell افتراضياً على Windows لـ Bedrock/Vertex/Foundry (v2.1.143)**: اعتباراً من v2.1.143، أصبحت أداة PowerShell **مفعّلة افتراضياً على Windows** لمستخدمي Bedrock وVertex وFoundry. يستدعي Claude Code برنامج PowerShell مع `-ExecutionPolicy Bypass` حتى تعمل السكربتات حتى لو كانت سياسة النظام `Restricted`. لجعل Claude Code يحترم سياسة التنفيذ للنظام، اضبط `CLAUDE_CODE_POWERSHELL_RESPECT_EXECUTION_POLICY=1`. ولتعطيل أداة PowerShell بالكامل، اضبط `CLAUDE_CODE_USE_POWERSHELL_TOOL=0`.

### طرق التفعيل

**اختصار لوحة المفاتيح**:
```bash
Shift + Tab  # Cycle default → acceptEdits → plan, then bypassPermissions/auto when available (dontAsk never appears in the cycle)
```

**أمر Slash**:
```bash
/plan                  # Enter plan mode
```

**خيار CLI**:
```bash
claude --permission-mode plan
claude --permission-mode auto
```

**الإعداد**:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### أمثلة أوضاع الأذونات

#### الوضع الافتراضي
يطلب Claude التأكيد على الإجراءات المهمة:

```
User: Fix the bug in auth.ts

Claude: I need to modify src/auth.ts to fix the bug.
The change will update the password validation logic.

Approve this change? (yes/no/show)
```

#### وضع التخطيط
مراجعة خطة التنفيذ قبل البدء:

```
User: /plan Implement user authentication system

Claude: I'll create a plan for implementing authentication.

## Implementation Plan
[Detailed plan with phases and steps]

Ready to proceed? (yes/no/modify)
```

#### وضع قبول التعديلات (Accept Edits)
الموافقة التلقائية على تعديلات الملفات:

```
User: acceptEdits
User: Fix the bug in auth.ts

Claude: [Makes changes without asking]
```

### حالات الاستخدام

**مراجعة الكود**:
```
User: claude --permission-mode plan
User: Review this PR and suggest improvements

Claude: [Reads code, provides feedback, but cannot modify]
```

**البرمجة الثنائية (Pair Programming)**:
```
User: claude --permission-mode default
User: Let's implement the feature together

Claude: [Asks for approval before each change]
```

**المهام المؤتمتة**:
```
User: claude --permission-mode acceptEdits
User: Fix all linting issues in the codebase

Claude: [Auto-accepts file edits without asking]
```

---

## الوضع غير التفاعلي (Headless Mode)

يتيح وضع الطباعة (`claude -p`) تشغيل Claude Code دون إدخال تفاعلي، وهو مثالي للأتمتة وCI/CD. هذا هو الوضع غير التفاعلي الذي يحل محل خيار `--headless` الأقدم.

### ما هو وضع الطباعة؟

يمكّن وضع الطباعة:
- تنفيذ السكربتات المؤتمتة
- التكامل مع CI/CD
- المعالجة الدفعية (Batch processing)
- المهام المجدولة

### التشغيل في وضع الطباعة (غير التفاعلي)

```bash
# Run specific task
claude -p "Run all tests" --permission-mode auto

# Process piped content
cat error.log | claude -p "Analyze these errors"

# CI/CD integration (GitHub Actions)
- name: AI Code Review
  run: claude -p "Review PR"
```

منذ v2.1.319، يخرج تشغيل `-p` في الوضع التلقائي الذي رُفضت إجراءاته لعدم توفر فحص أمان برمز خروج 1 (في المخرجات النصية وJSON) بدلاً من 0.

### أمثلة إضافية لاستخدام وضع الطباعة

```bash
# Run a specific task with output capture
claude -p "Run all tests and generate coverage report" --permission-mode auto

# With structured output
claude -p --output-format json "Analyze code quality"

# With input from stdin
echo "Analyze code quality" | claude -p "explain this"
```

### مثال: التكامل مع CI/CD

**GitHub Actions**:
```yaml
# .github/workflows/code-review.yml
name: AI Code Review

on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Install Claude Code
        run: npm install -g @anthropic-ai/claude-code

      - name: Run Claude Code Review
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          claude -p --output-format json \
            --max-turns 3 \
            "Review this PR for:
            - Code quality issues
            - Security vulnerabilities
            - Performance concerns
            - Test coverage
            Output results as JSON" > review.json

      - name: Post Review Comment
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const review = JSON.parse(fs.readFileSync('review.json', 'utf8'));
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: JSON.stringify(review, null, 2)
            });
```

### إعداد وضع الطباعة

يدعم وضع الطباعة (`claude -p`) عدة خيارات للأتمتة:

```bash
# Limit autonomous turns
claude -p --max-turns 5 "refactor this module"

# Structured JSON output
claude -p --output-format json "analyze this codebase"

# With schema validation
claude -p --json-schema '{"type":"object","properties":{"issues":{"type":"array"}}}' \
  "find bugs in this code"

# Disable session persistence
claude -p --no-session-persistence "one-off analysis"
```

### الوضع الآمن (Safe Mode - استكشاف الأخطاء)

يبدأ `--safe-mode` (ومتغير البيئة `CLAUDE_CODE_SAFE_MODE`، مثل `CLAUDE_CODE_SAFE_MODE=1`) تشغيل Claude Code مع **تعطيل جميع التخصيصات** — يتم إيقاف CLAUDE.md والإضافات والمهارات والخطافات وخوادم MCP جميعاً.

```bash
# Launch with every customization disabled
claude --safe-mode

# Equivalent via environment variable
CLAUDE_CODE_SAFE_MODE=1 claude
```

إنه أداة لاستكشاف الأخطاء وإصلاحها: عندما يسبب تكوين مخصص مشكلات، شغّل في الوضع الآمن لعزل ما إذا كانت المشكلة في إعدادك أم في Claude Code نفسه.

---

## إدارة الجلسات

أدر جلسات Claude Code المتعددة بفعالية.

### أوامر إدارة الجلسات

| الأمر | الوصف |
|-------|-------|
| `/resume` | استئناف محادثة بالمعرّف أو الاسم |
| `/rename` | تسمية الجلسة الحالية |
| `/fork [prompt]` | نسخ المحادثة إلى جلسة خلفية مستقلة جديدة ومواصلة العمل هنا (v2.1.212+) |
| `/subtask <task>` | إطلاق وكيل فرعي متفرع يرث المحادثة الكاملة ويعيد نتيجته إلى هنا (v2.1.212+) |
| `/branch [name]` | التبديل إلى نسخة من المحادثة عند هذه النقطة مع الحفاظ على الأصل |
| `claude -c` | متابعة أحدث محادثة |
| `claude -r "session"` | استئناف جلسة بالاسم أو المعرّف |

### استئناف الجلسات

**متابعة آخر محادثة**:
```bash
claude -c
```

**استئناف جلسة مسماة**:
```bash
claude -r "auth-refactor" "finish this PR"
```

**إعادة تسمية الجلسة الحالية** (داخل REPL):
```
/rename auth-refactor
```

> **تحديث v2.1.212**: كتابة `/resume` (دون وسائط) في عرض الوكلاء تفتح الآن منتقي الجلسات السابقة — بما في ذلك الجلسات المُزالة من القائمة المرئية — وتستأنف الجلسة المختارة كجلسة خلفية.

> **تحديث v2.1.304**: في خطط Pro وMax وUltra، يؤدي استئناف محادثة طويلة غير نشطة قد تستهلك حصة ملحوظة من حد الاستخدام لـ 5 ساعات إلى إظهار مربع حوار **Resume this conversation?**: استئناف على أي حال، أو بدء محادثة جديدة (لا يزال بإمكان Claude البحث عن السابقة إذا أشرت إليها).

### تفريع الجلسات (Forking and Branching)

تنشئ ثلاثة أوامر نسخاً من المحادثة، وتختلف في *مكان تشغيل النسخة*:

يطلق `/subtask <task>` وكيلاً فرعياً متفرعاً يرث المحادثة الكاملة ويعمل على المهمة بينما تواصل العمل — وله صفه الخاص في `claude agents`، مع إعادة النتيجة إلى محادثتك عند انتهائه:

```
/subtask Investigate why the auth tests are flaky
```

ينسخ `/fork [prompt]` المحادثة إلى **جلسة خلفية** جديدة بدلاً من ذلك. تبدأ النسخة بكل ما سبق حتى الآن وتعمل بشكل مستقل — ولا يعود شيء إلى هذه المحادثة:

```
/fork Try the OAuth approach end to end
```

وللتبديل إلى نسخة بنفسك بدلاً من التفويض إطلاقاً، استخدم `/branch [name]`، الذي يحافظ على الأصل ويتيح لك العودة إليه باستخدام `/resume`:

```
/branch try-oauth-instead
```

> **ملاحظة**: تبادل `/fork` و`/subtask` الأدوار في **v2.1.212**. قبل v2.1.161 كان `/fork` اسماً بديلاً لـ `/branch`؛ ومن v2.1.161 إلى v2.1.211 كان يطلق وكيلاً فرعياً متفرعاً — وهو السلوك الذي يحمله الآن `/subtask`. وعند إيقاف عرض الوكلاء، يصبح `/subtask` غير متاح ويحتفظ `/fork` بسلوك الوكيل الفرعي المتفرع.

أو فرّع من CLI:
```bash
claude --resume auth-refactor --fork-session "try OAuth instead"
```

### استمرارية الجلسات

تُحفظ الجلسات تلقائياً ويمكن استئنافها:

```bash
# Continue last conversation
claude -c

# Resume specific session by name or ID
claude -r "auth-refactor"

# Resume and fork for experimentation
claude --resume auth-refactor --fork-session "alternative approach"
```

### المتابعة التلقائية عند حد الاستخدام (v2.1.234)

اعتباراً من **v2.1.234**، تواصل الجلسة المتوقفة بسبب حد استخدام claude.ai تلقائياً بمجرد إعادة تعيين ذلك الحد — دون حاجة إلى إعادة مطالبة يدوية. بدّل هذا الإعداد من `/config` تحت "Continue automatically at usage limit."

### ملخص الجلسة عند العودة (Session Recap - v2.1.108)

عندما تعود إلى جلسة بعد غياب، يمكن لـ Claude عرض ملخص موجز لما تم إنجازه. هذا مفعّل افتراضياً لكل خطة ومزود؛ ويمكنك إيقافه من `/config` ← **Session recap**.

> **القياس عن بُعد OTEL — إعادة تفعيل استبيان الملاحظات (v2.1.136+)**: يمكن للمؤسسات التي تلتقط بيانات OpenTelemetry إعادة تفعيل استبيان جودة الجلسة من Anthropic بضبط `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL=1`. يكون الاستبيان معطلاً افتراضياً في عمليات نشر OTEL لأنه كان يُعاد توجيهه سابقاً بعيداً عن خطوط أنابيب القياس عن بُعد.

> **القياس عن بُعد OTEL — حدث سجل `assistant_response` (v2.1.193+)**: يصدر Claude Code حدث سجل OpenTelemetry باسم `claude_code.assistant_response` يحمل نص استجابة النموذج، مما يتيح لخطوط أنابيب OTEL التقاط ما قاله Claude جنباً إلى جنب مع قياس الأدوات/الأحداث الحالي.

> **القياس عن بُعد OTEL — سمات ذاكرة التخزين المؤقت وGenAI (v2.1.300)**: تضيف أحداث `api_request` قيمتي `cache_creation_5m_tokens`/`cache_creation_1h_tokens`، وتحمل النطاقات (spans) سمات الاصطلاح الدلالي لـ GenAI مثل `gen_ai.provider.name`.

> **القياس عن بُعد OTEL — سمات `tool_decision` (v2.1.301)**: تضيف أحداث `tool_decision` قيمتي `classifier_verdict` و`permission_mode`.

> **القياس عن بُعد OTEL — `safety_event` (v2.1.307؛ لم يعد يُرسل منذ v2.1.312)**: كان حدث السجل `claude_code.safety_event` ينطلق لكل استدعاء أداة ترفضه قاعدة أذونات أو الوضع التلقائي أو فحص أمان أو خطاف أو وضع الحماية أو تطلب له الإذن أو تعيده، مع سمات `category` و`decision` (`accept`/`reject`/`sent_back`) و`decision_source`. لا يحمل نص أوامر أو مسارات ملفات أو أسماء مضيفين. وفقاً لسجل تغييرات v2.1.312، لم يعد Claude Code يرسل هذا الحدث، رغم أن وثائق المراقبة لا تزال تدرجه.

> **القياس عن بُعد OTEL — سمات الربط (v2.1.310)**: تضيف أحداث `tool_decision` و`tool_result` معرّف `request_id` لربط الاستدعاء باستجابة API الخاصة به، وتحمل أحداث الوكلاء الفرعيين `parent_agent_id`.

> **القياس عن بُعد OTEL — سمات الخطة والمزود (v2.1.317)**: تحمل المقاييس والأحداث والنطاقات الآن `anthropic.plan` و`anthropic.seat_type` و`anthropic.provider` و`anthropic.custom_base_url`.

**التحكم في سلوك الملخص:**

```bash
/recap                                 # manually trigger a recap
/config                                # toggle auto-recap on/off
```

أو عبر متغير بيئة:
```bash
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=0 claude   # disable recap
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=1 claude   # force enable recap
```

---

## المراسلة عبر الجلسات

> **أُضيفت في v2.1.224**، ووُسعت حتى v2.1.239. متوفرة على **macOS وLinux و(منذ v2.1.239) Windows**.

كانت الجلسات في السابق جزراً معزولة. تتيح المراسلة عبر الجلسات لجلسة Claude Code التحدث إلى جلسة أخرى — بما في ذلك الجلسات على أجهزتك الأخرى وجلساتك السحابية — حتى تتمكن من تمرير سؤال إلى الجلسة التي لديها السياق الصحيح محملاً بالفعل بدلاً من إعادة شرحه.

### اكتشاف الجلسات

تسرد `ListAgents` كل ما يمكنك مخاطبته: الوكلاء الفرعيين الذين أطلقتهم، والجلسات المحلية الأخرى على هذا الجهاز، وجلساتك السحابية، و(عند اتصال Remote Control) الجلسات على أجهزتك الأخرى. يُوسم كل صف بنوعه، ومنذ v2.1.229 تحمل الصفوف أيضاً تسميتي `offline` و`cloud` لتتمكن من تمييز الجلسة القابلة للوصول عن الجلسة الخاملة.

**الاسم في كل صف هو العنوان** — وهو ما ترسل إليه.

### إرسال رسالة

تأخذ `SendMessage` الهدف والرسالة:

```text
SendMessage({ to: "<session name>", message: "What did you conclude about the retry logic?" })
```

منذ v2.1.232، يكفي الاسم المجرد — لم تعد بحاجة إلى إلحاق مرجع مميّز ما لم يتشارك صفان الاسم نفسه فعلياً.

### انتظار خمول الجلسة (`notify_when_idle`، v2.1.236)

عندما تكون الجلسة التي تراسلها في منتصف مهمة، فإنك تريد عادةً معرفة متى تنتهي بدلاً من استطلاعها. تأخذ `SendMessage` مدخل `notify_when_idle` لهذا الغرض تحديداً:

```text
SendMessage({
  to: "auth-refactor",
  message: "ping me when the migration finishes",
  notify_when_idle: true
})
```

إنه **اختياري ولمرة واحدة** — ترسل الجلسة المستهدفة إشعاراً واحداً في المرة التالية التي تصبح فيها خاملة، ثم ينتهي الاشتراك. لا توجد حلقة استطلاع ولا إشعار متكرر إذا أصبحت الجلسة مشغولة ثم خاملة مرة أخرى.

تغييران مرتبطان في v2.1.239: تبلغ `ListAgents` الآن أيضاً عن **اسم الجلسة نفسها** (حتى تتمكن الجلسة من إخبار الآخرين بكيفية مخاطبتها) إلى جانب زملائها النشطين، وأصبحت المراسلة عبر الجلسات متاحة على **Windows**.

### اختصار الإشارة بـ `@` (v2.1.232)

بدلاً من استدعاء الأداة صراحةً، يمكنك الإشارة إلى جلسة بـ `@` مباشرة في مطالبتك للوصول إليها:

```text
@auth-refactor did the migration tests pass?
```

### التحكم فيما يصل: `crossSessionInbound`

تخضع الرسائل الواردة لإعداد `crossSessionInbound` (v2.1.224+):

| القيمة | السلوك |
|---|---|
| `"accept"` | تُسلّم الرسائل الواردة إلى Claude في هذه الجلسة |
| `"hold"` | ترى إشعاراً بوصول رسالة؛ ولا يتم تسليمها |
| `"refuse"` | تُرفض الرسائل الواردة |

تشكل القيم سلّماً — `accept < hold < refuse` — و**لا تنطبق إعدادات المشروع والإعدادات المحلية إلا عندما تكون أكثر صرامة** من قيمة نطاق المستخدم. يمكن للمشروع تشديد التسليم الوارد، ولكن لا يمكنه تخفيفه أبداً. ومنذ v2.1.232 أصبح للإعداد أيضاً صف في `/config` باسم "Messages from your other sessions."

### النطاق والحدود

- الجلسات المحلية على الجهاز نفسه، بالإضافة إلى جلساتك السحابية.
- جلسات Remote Control على أجهزتك الأخرى، ويمكن مخاطبتها بالاسم (v2.1.225).
- **تستقبل** الجلسة السحابية رسالتك ولكن لا يمكنها مراسلة جلسة محلية بعد — اقرأ إجابتها في نص جلستها الخاص.
- macOS وLinux من v2.1.224؛ وWindows منذ v2.1.239.

---

## الميزات التفاعلية

### اختصارات لوحة المفاتيح

يدعم Claude Code اختصارات لوحة المفاتيح لرفع الكفاءة. إليك المرجع الكامل من الوثائق الرسمية:

| الاختصار | الوصف |
|----------|-------|
| `Ctrl+C` | إلغاء الإدخال/التوليد الحالي |
| `Ctrl+D` | الخروج من Claude Code |
| `Ctrl+G` | تعديل الخطة في محرر خارجي |
| `Ctrl+L` | إعادة رسم الشاشة (إعادة طلاء فقط — أُزيل اختصار الضغط المزدوج لـ `/clear` في v2.1.238) |
| `Ctrl+O` | تبديل المخرجات التفصيلية (عرض الاستدلال) |
| `Ctrl+R` | البحث العكسي في السجل. يُضبط افتراضياً على **جميع المطالبات عبر جميع المشاريع** (v2.1.129+)؛ اضغط `Ctrl+S` داخل المنتقي لتضييق البحث على المشروع الحالي. الإصدارات الأقدم كانت تقتصر على المشروع فقط. |
| `Ctrl+T` | تبديل عرض قائمة المهام |
| `Ctrl+B` | نقل المهام الجارية إلى الخلفية |
| `Esc+Esc` | ترجيع الكود/المحادثة |
| `Shift+Tab` / `Alt+M` | تبديل أوضاع الأذونات |
| `Option+P` / `Alt+P` | تبديل النموذج |
| `Option+T` / `Alt+T` | تبديل التفكير الموسّع |
| `Option+O` / `Alt+O` | تبديل الوضع السريع (`/fast`) |
| `Ctrl+X` `Ctrl+K` | إيقاف جميع الوكلاء الفرعيين في الخلفية |
| `Ctrl+Enter` (أو `Ctrl+X` `Ctrl+S`) | إرسال الآن — إرسال كل رسالة في قائمة الانتظار دفعة واحدة. منذ v2.1.281، تنتقل الأدوات والوكلاء الفرعيون قيد التشغيل إلى الخلفية بدلاً من إلغاء الدورة. تبقى الرسائل المرسلة وفي قائمة الانتظار رمادية حتى يستلمها النموذج (v2.1.275) |
| `Ctrl+S` | تخزين المطالبة الحالية مؤقتاً (stash)؛ اضغط مجدداً لاستعادتها |
| `Ctrl+_` | التراجع عن آخر تعديل في إدخال المطالبة |
| `:` | اكتب `:` في بداية كلمة لفتح إكمال الرموز التعبيرية، مثل `:heart:` (v2.1.217+) |

**تحرير السطر (اختصارات readline القياسية):**

| الاختصار | الإجراء |
|----------|---------|
| `Ctrl + A` | الانتقال إلى بداية السطر |
| `Ctrl + E` | الانتقال إلى نهاية السطر |
| `Ctrl + K` | القص حتى نهاية السطر |
| `Ctrl + U` | القص حتى بداية السطر |
| `Ctrl + W` | حذف كلمة للخلف |
| `Ctrl + Y` | اللصق (yank) |
| `Tab` | الإكمال التلقائي |
| `↑ / ↓` | سجل الأوامر |

### إمكانية الوصول (Accessibility)

يحوّل وضع قارئ الشاشة (v2.1.208+) واجهة CLI إلى وضع عرض نصي بسيط مصمم لقارئات الشاشة. فعّله باستخدام خيار CLI، أو متغير بيئة، أو مفتاح `axScreenReader` في إعدادات المستخدم (`~/.claude/settings.json`) أو الإعدادات المُدارة أو ملف يُمرر عبر `--settings` — منذ v2.1.305 يتجاهل Claude Code هذا المفتاح، ومتغيرات `CLAUDE_AX_*` في كتلة `env`، في إعدادات المشروع والإعدادات المحلية:

```bash
claude --ax-screen-reader
```

```bash
export CLAUDE_AX_SCREEN_READER=1
```

```json
{
  "axScreenReader": true
}
```

### تخصيص اختصارات لوحة المفاتيح

أنشئ اختصارات لوحة مفاتيح مخصصة بتشغيل `/keybindings`، الذي يفتح `~/.claude/keybindings.json` للتعديل (v2.1.18+).

**تنسيق الإعداد**:

```json
{
  "$schema": "https://www.schemastore.org/claude-code-keybindings.json",
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "ctrl+e": "chat:externalEditor",
        "ctrl+u": null,
        "ctrl+k ctrl+s": "chat:stash"
      }
    },
    {
      "context": "Confirmation",
      "bindings": {
        "ctrl+a": "confirmation:yes"
      }
    }
  ]
}
```

اضبط الاختصار على `null` لإلغاء ربط اختصار افتراضي.

### السياقات المتاحة

ترتبط اختصارات لوحة المفاتيح بسياقات واجهة مستخدم محددة:

| السياق | الإجراءات الرئيسية |
|--------|--------------------|
| **Chat** | `submit`, `cancel`, `cycleMode`, `modelPicker`, `thinkingToggle`, `undo`, `externalEditor`, `stash`, `imagePaste` |
| **Confirmation** | `yes`, `no`, `previous`, `next`, `nextField`, `cycleMode`, `toggleExplanation` |
| **Global** | `interrupt`, `exit`, `toggleTodos`, `toggleTranscript` |
| **Autocomplete** | `accept`, `dismiss`, `next`, `previous` |
| **HistorySearch** | `search`, `previous`, `next` |
| **Settings** | التنقل في الإعدادات الخاصة بالسياق |
| **Tabs** | تبديل وإدارة علامات التبويب |
| **Help** | التنقل في لوحة المساعدة |

يوجد 18 سياقاً إجمالاً تشمل `Transcript` و`Task` و`ThemePicker` و`Attachments` و`Footer` و`MessageSelector` و`DiffDialog` و`ModelPicker` و`Select`.

### دعم التسلسلات (Chord support)

تدعم اختصارات لوحة المفاتيح تسلسلات المفاتيح المتعددة (chord sequences):

```
"ctrl+k ctrl+s"   → Two-key sequence: press ctrl+k, then ctrl+s
"ctrl+shift+p"    → Simultaneous modifier keys
```

**صيغة ضغطات المفاتيح**:
- **مفاتيح التعديل**: `ctrl` (أو `control`)، `alt` (أو `opt`، `option`، `meta`)، `shift`، و`cmd` (أو `command`، `super`، `win`) — يعد `cmd` مفتاح تعديل منفصلاً وليس اسماً بديلاً لـ `meta`، ولا يُكتشف إلا في الطرفيات التي تبلغ عن مفتاح Super
- **الأحرف الكبيرة تعني Shift**: يكافئ `K` الصيغة `shift+k`
- **المفاتيح الخاصة**: `escape`، `enter`، `return`، `tab`، `space`، `backspace`، `delete`، ومفاتيح الأسهم

### المفاتيح المحجوزة والمتعارضة

| المفتاح | الحالة | ملاحظات |
|---------|--------|---------|
| `Ctrl+C` | محجوز | لا يمكن إعادة ربطه (مقاطعة) |
| `Ctrl+D` | محجوز | لا يمكن إعادة ربطه (خروج) |
| `Ctrl+B` | تعارض طرفية | مفتاح بادئة tmux |
| `Ctrl+A` | تعارض طرفية | مفتاح بادئة GNU Screen |
| `Ctrl+Z` | تعارض طرفية | تعليق العملية |

> **نصيحة**: إذا لم يعمل اختصار ما، فتحقق من وجود تعارضات مع محاكي الطرفية أو موزع الطرفيات (multiplexer).

### الإكمال التلقائي بـ Tab

يوفر Claude Code إكمالاً تلقائياً ذكياً بـ Tab:

```
User: /rew<TAB>
→ /rewind

User: /plu<TAB>
→ /plugin

User: /plugin <TAB>
→ /plugin install
→ /plugin enable
→ /plugin disable
```

### سجل الأوامر

الوصول إلى الأوامر السابقة:

```
User: <↑>  # Previous command
User: <↓>  # Next command
User: Ctrl+R  # Search history

(reverse-i-search)`test': run all tests
```

### الإدخال متعدد الأسطر

للاستفسارات المعقدة، ابدأ سطراً جديداً بـ `\` + Enter، أو Option+Enter (macOS)، أو Shift+Enter، أو Ctrl+J. لا يوجد منهي `\end` — اضغط Enter للإرسال:

```bash
User: Long complex prompt \
spanning multiple lines
```

**مثال:**

```
User: Implement a user authentication system \
with the following requirements: \
- JWT tokens \
- Email verification \
- Password reset \
- 2FA support

Claude: [Processes the multi-line request]
```

### التحرير المباشر في السطر

عدّل الأوامر قبل إرسالها:

```
User: Deploy to prodcution<Backspace><Backspace>uction

[Edit in-place before sending]
```

### وضع Vim

فعّل اختصارات Vi/Vim لتحرير النص:

**التفعيل**:
- فعّل عبر `/config` (تبديل "Editor / Vim mode") أو في `~/.claude/settings.json` تحت `editorMode: "vim"`. أُزيل أمر slash المستقل `/vim` (راجع [المشكلة #43370](https://github.com/anthropics/claude-code/issues/43370))؛ وأصبح وضع vim يعتمد على الإعداد الآن.
- التبديل بين الأوضاع باستخدام `Esc` لـ NORMAL، و`i/a/o` لـ INSERT، و`v` لـ VISUAL، و`V` لـ VISUAL-LINE (v2.1.118+)

**مفاتيح التنقل**:
- `h` / `l` - التحرك يساراً/يميناً
- `j` / `k` - التحرك لأسفل/لأعلى
- `w` / `b` / `e` - التحرك بالكلمة
- `0` / `$` - الانتقال إلى بداية/نهاية السطر
- `gg` / `G` - القفز إلى بداية/نهاية النص
- `%` - القفز إلى القوس المطابق؛ ودمجه مع `d` و`c` و`y` (v2.1.301)

**كائنات النص**:
- `iw` / `aw` - داخل/حول الكلمة
- `i"` / `a"` - داخل/حول نص مقتبس
- `i(` / `a(` - داخل/حول أقواس

**الأوضاع المرئية (v2.1.118+)**:

| المفتاح | الوضع | السلوك |
|---------|-------|--------|
| `v` | Visual | تحديد على مستوى الحرف مع تغذية راجعة مرئية؛ التمديد بمفاتيح الحركة |
| `V` | Visual-line | تحديد على مستوى السطر؛ يحدد دائماً أسطراً كاملة |
| `y` | Yank | نسخ التحديد المرئي الحالي |
| `d` / `x` | Delete | حذف التحديد المرئي الحالي |
| `c` | Change | حذف التحديد والدخول في وضع INSERT |
| `Esc` | Exit | العودة إلى وضع NORMAL |

تُبرز التحديدات المرئية في حقل الإدخال حتى ترى بالضبط ما سيتم نسخه أو حذفه أو تغييره قبل تنفيذ العملية.

### وضع Bash

نفّذ أوامر الصدفة مباشرة باستخدام البادئة `!`:

```bash
! npm test
! git status
! cat src/index.js
```

استخدم هذا لتنفيذ الأوامر السريع دون تبديل السياقات.

**منذ v2.1.193:** يتميز وضع bash (`!`) بإكمال تلقائي فوري لمسارات الملفات، بحيث تكتمل المسارات أثناء كتابة أمر الصدفة دون مغادرة المطالبة.

**منذ v2.1.186:** تُرسل مخرجات أمر `!` الآن تلقائياً إلى Claude، الذي يستجيب لها. وللحفاظ على السلوك السابق حيث تُضاف المخرجات إلى السياق فقط دون استجابة، اضبط `"respondToBashCommands": false` في `settings.json`.

---

## أنماط المخرجات

تغيّر أنماط المخرجات (Output styles) **كيف** يستجيب Claude، وليس ما يعرفه. فهي تعدّل موجه النظام لتعيين الدور والنبرة وتنسيق الاستجابة الافتراضي. استخدمها عندما تجد نفسك تعيد المطالبة بنفس الأسلوب في كل دورة، أو عندما تريد أن يتصرف Claude كشيء آخر غير مهندس برمجيات.

للتعليمات حول مشروعك أو قاعدة الكود الخاصة بك، استخدم [CLAUDE.md](../02-memory/) بدلاً من ذلك — فهذه آلية مختلفة بمفاضلات مختلفة.

### الأنماط المدمجة

| النمط | السلوك |
|-------|--------|
| **Default** | موجه النظام القياسي، المضبوط لإنجاز مهام هندسة البرمجيات بكفاءة |
| **Proactive** | ينفذ Claude فوراً ويتخذ افتراضات معقولة بدلاً من التوقف للقرارات الروتينية. توجيه أقوى للتنفيذ المستقل من الوضع التلقائي، ولكنه **لا** يغير وضع الأذونات الخاص بك — ستظل ترى مطالبات الأذونات |
| **Explanatory** | يضيف "رؤى" (Insights) تعليمية بين الخطوات، موضحاً خيارات التنفيذ وأنماط قاعدة الكود |
| **Learning** | تعلّم تعاوني بالممارسة. يشارك Claude الرؤى *ويترك* علامات `TODO(human)` لتنفذ أجزاءً صغيرة واستراتيجية بنفسك |
| **Concise** (v2.1.237) | يبدأ Claude بالنتيجة مباشرة ويتخطى المقدمات والسرد. تبقى الدقة كما هي — يُحذف فقط التأطير حول الإجابة. اختره من `/config` ← Output style، أو اضبط `"outputStyle": "Concise"` |

### اختيار نمط

نفّذ `/config` واختر **Output style**، أو نفّذ `/output-style <style>` للتبديل مباشرة — وعند تشغيله دون وسيط يسرد الأنماط المتاحة ويميّز النمط الحالي. في كلتا الحالتين يُحفظ الاختيار في `.claude/settings.local.json`. ولتعيينه دون القائمة، عدّل الإعداد مباشرة:

```json
{
  "outputStyle": "Explanatory"
}
```

> **ملاحظة**: تم إيقاف دعم الأمر المستقل `/output-style` في v2.1.73 وأُزيل في v2.1.91، ولكنه **عاد في v2.1.269** وهو متاح في v2.1.278. ويعمل في الجلسات غير التفاعلية وجلسات Remote Control. كما لا يزال `/config` وإعداد `outputStyle` يعملان أيضاً.

منذ v2.1.251، يسري تبديل الأنماط في منتصف الجلسة على رسالتك التالية؛ حيث يسلّم Claude Code تعليمات النمط الجديد كرسالة في المحادثة. كانت الإصدارات الأقدم تطبّق النمط الجديد فقط بعد `/clear` أو في جلسة جديدة. في الطرفية، تُقرأ ملفات الأنماط عند بدء التشغيل، لذا أعد تشغيل Claude Code بعد إنشاء أو تعديل أحدها.

### أنماط المخرجات المخصصة

النمط المخصص هو ملف Markdown مع بيانات وصفية (frontmatter)، يُحفظ في أحد ثلاثة مستويات:

- المستخدم: `~/.claude/output-styles/`
- المشروع: `.claude/output-styles/`
- السياسة المُدارة: `.claude/output-styles/` داخل مجلد الإعدادات المُدارة

تُحمّل أنماط المشروع من كل مجلد `.claude/output-styles/` بين مجلد العمل وجذر المستودع. واعتباراً من v2.1.178، عندما تعرّف مجلدات متداخلة اسم النمط نفسه، يفوز الأقرب إلى مجلد العمل.

```markdown
---
name: Diagrams first
description: Lead every explanation with a diagram
keep-coding-instructions: true
---

When explaining code, architecture, or data flow, start with a Mermaid diagram
showing the structure, then explain in prose.
```

| البيانات الوصفية | الغرض | الافتراضي |
|------------------|--------|-----------|
| `name` | اسم النمط، إذا لم يكن اسم الملف | يرث من اسم الملف |
| `description` | يظهر في منتقي `/config` | لا يوجد |
| `keep-coding-instructions` | الاحتفاظ بتعليمات هندسة البرمجيات المدمجة في Claude Code | `false` |
| `force-for-plugin` | لأنماط الإضافات فقط: التطبيق تلقائياً متى كانت الإضافة مفعّلة، متجاوزاً `outputStyle` الخاص بالمستخدم | `false` |

**اضبط `keep-coding-instructions: true`** عندما تغيّر طريقة تواصل Claude ولكنك لا تزال تريده أن يبرمج بالطريقة نفسها. اتركها عندما لا يقوم Claude بهندسة البرمجيات على الإطلاق — مثل مساعد كتابة أو محلل بيانات.

### النطاق والتكلفة

تنطبق أنماط المخرجات على **المحادثة الرئيسية فقط**. يدير الوكيل الفرعي موجه النظام الخاص به، لذا لا تغير الأنماط طريقة استجابة الوكلاء الفرعيين؛ والاستثناء هو التفرع (fork)، لأنه يرث موجه النظام الكامل للأب.

تزيد إضافة التعليمات من رموز الإدخال، رغم أن التخزين المؤقت للمطالبات يمتص معظم ذلك بعد الطلب الأول. ينتج Explanatory وLearning استجابات أطول بطبيعتهما، مما يزيد من رموز الإخراج.

### كيف يقارن مع غيره

| الميزة | كيف تعمل | متى تستخدمها |
|--------|----------|--------------|
| أنماط المخرجات | تعدّل موجه النظام | تريد دوراً أو نبرة أو تنسيقاً مختلفاً في كل دورة |
| [CLAUDE.md](../02-memory/) | يضيف رسالة مستخدم بعد موجه النظام | يجب أن يعرف Claude دائماً أعراف مشروعك |
| `--append-system-prompt` | يلحق بموجه النظام دون إزالة أي شيء | إضافة لمرة واحدة لاستدعاء واحد |
| [الوكلاء الفرعيون](../04-subagents/) | يعمل بموجه نظام ونموذج وأدوات خاصة به | تريد مساعداً بنطاق منفصل |
| [المهارات](../03-skills/) | تحمّل تعليمات خاصة بالمهمة عند استدعائها | لديك سير عمل قابل لإعادة الاستخدام |

---

## شريط الحالة

شريط الحالة (Status line) هو أمر مخصص تُعرض مخرجاته أسفل الجلسة. قم بتكوينه باستخدام `/statusline`، أو اضبطه مباشرة:

```json
{
  "statusLine": {
    "type": "command",
    "command": "~/.claude/statusline.sh",
    "padding": 0
  }
}
```

قيمة `padding` الافتراضية هي `0`. يمرر Claude Code كائن JSON إلى الأمر عبر stdin، لذا يقرر السكربت ما الذي سيعرضه.

### حقول الإدخال المتاحة

| المجموعة | الحقول |
|----------|--------|
| Session | `session_id`, `session_name`, `prompt_id`, `transcript_path`, `cwd`, `version` |
| Model | `model.id`, `output_style.name`, `effort.level`, `fast_mode`, `thinking.enabled` |
| Agent | `agent.name`, `vim.mode` |
| Cost | `cost.total_cost_usd`, `cost.total_duration_ms`, `cost.total_api_duration_ms`, `cost.total_lines_added` |
| Context | `context_window.context_window_size`, `.current_usage`, `.remaining_percentage`, `.total_input_tokens`, `.used_percentage` |
| Limits | `rate_limits.five_hour.used_percentage`, `.resets_at` |
| Repo | `pr.number`, `pr.review_state`, `workspace.project_dir`, `workspace.added_dirs`, `workspace.git_worktree`, `workspace.repo.host` |
| Worktree | `worktree.name`, `.branch`, `.path`, `.original_branch`, `.original_cwd` |

### مثال

```bash
#!/bin/bash
# ~/.claude/statusline.sh — model, context usage, and cost
input=$(cat)
model=$(echo "$input" | jq -r '.model.id')
used=$(echo "$input" | jq -r '.context_window.used_percentage')
cost=$(echo "$input" | jq -r '.cost.total_cost_usd')
printf '%s | ctx %.0f%% | $%.2f' "$model" "$used" "$cost"
```

> **ملاحظة**: يتطلب `statusLine` ثقة مساحة العمل. كما تتلقى سكربتات شريط الحالة `COLUMNS` و`LINES` في بيئتها (v2.1.153+) حتى تتمكن من ضبط حجم المخرجات للطرفية.

---

## وضع TUI (ملء الشاشة)

> **جديد في v2.1.110**

يعرض وضع TUI (واجهة المستخدم النصية) برنامج Claude Code في وضع ملء الشاشة بمخرجات خالية من الوميض — وهو مثالي لموزعات الطرفيات مثل tmux أو الأجزاء المقسمة في iTerm2.

### تفعيل وضع TUI

بدّل بين العارضين باستخدام أمر `/tui`، أو اضبط `CLAUDE_CODE_NO_FLICKER=1` قبل الإطلاق:

```bash
/tui fullscreen               # switch to fullscreen from within a session
/tui default                  # switch back to the classic renderer
CLAUDE_CODE_NO_FLICKER=1 claude  # start directly in fullscreen
```

### الإعداد

| الإعداد | الوصف | الافتراضي |
|---------|-------|-----------|
| `autoScrollEnabled` | التمرير التلقائي إلى أحدث رسالة | `true` |

عطّل التمرير التلقائي عبر `/config` أو `settings.json`:

```json
{
  "autoScrollEnabled": false
}
```

### عرض التركيز (Focus View)

يبدّل الأمر `/focus` عرض التركيز — وهو عرض خالٍ من المشتتات يظهر فقط المخرجات الأكثر صلة. يبدّل `Ctrl+O` الآن بين النص العادي والتفصيلي فقط (عرض التركيز هو `/focus`).

---

## الإملاء الصوتي

يوفر الإملاء الصوتي إدخالاً صوتياً بالضغط للتحدث في Claude Code، مما يتيح لك نطق مطالباتك بدلاً من كتابتها.

### تفعيل الإملاء الصوتي

```
/voice
```

### الميزات

| الميزة | الوصف |
|--------|-------|
| **الضغط للتحدث (Push-to-talk)** | اضغط مع الاستمرار على مفتاح للتسجيل، وحرره للإرسال |
| **20 لغة** | يدعم تحويل الكلام إلى نص 20 لغة |
| **اختصار مخصص** | خصّص مفتاح الضغط للتحدث عبر `/keybindings` |
| **متطلب الحساب** | يتطلب حساب Claude.ai لمعالجة تحويل الكلام إلى نص |

### الإعداد

خصّص اختصار الضغط للتحدث في ملف اختصارات لوحة المفاتيح (`/keybindings`). يستخدم الإملاء الصوتي حسابك على Claude.ai لمعالجة تحويل الكلام إلى نص.

---

## القنوات (Channels)

القنوات (Channels) هي ميزة في مرحلة المعاينة البحثية تدفع الأحداث من الخدمات الخارجية إلى جلسة Claude Code جارية عبر خوادم MCP. تشمل المصادر Telegram وDiscord وiMessage وwebhooks العشوائية، مما يتيح لـ Claude التفاعل مع الإشعارات الفورية دون استطلاع.

> **المصادقة (v2.1.128+)**: يعمل `--channels` الآن مع كلٍّ من OAuth لخطط Pro/Max/Ultra **ومصادقة** مفتاح API (وحدة التحكم). كانت الإصدارات السابقة تتطلب OAuth.

### الاشتراك في القنوات

```bash
# Subscribe to a channel plugin at startup
claude --channels plugin:telegram@claude-plugins-official

# Subscribe to multiple sources (space-separated)
claude --channels plugin:discord@claude-plugins-official plugin:telegram@claude-plugins-official
```

### التكاملات المدعومة

| التكامل | الوصف |
|---------|-------|
| **Discord** | استقبال رسائل Discord والرد عليها في جلستك |
| **Telegram** | استقبال رسائل Telegram والرد عليها في جلستك |
| **iMessage** | استقبال إشعارات iMessage في جلستك |
| **Webhooks** | استقبال أحداث من مصادر webhook عشوائية |

### الإعداد

اضبط القنوات باستخدام خيار `--channels` عند بدء التشغيل. ولعمليات النشر المؤسسية، استخدم الإعداد المُدار للتحكم في إضافات القنوات المسموح بها:

```json
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "discord" },
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

يتحكم الإعداد المُدار `allowedChannelPlugins` في إضافات القنوات المسموح بها عبر المؤسسة. وهو يحل محل قائمة السماح التي تديرها Anthropic ويتطلب `channelsEnabled: true`.

### كيف تعمل

1. تعمل خوادم MCP كإضافات قنوات تتصل بالخدمات الخارجية
2. تُدفع الرسائل والأحداث الواردة إلى جلسة Claude Code النشطة
3. يمكن لـ Claude قراءة الرسائل والرد عليها ضمن سياق الجلسة
4. يجب أن تكون إضافات القنوات في قائمة السماح التي تديرها Anthropic، أو في قائمة `allowedChannelPlugins` لمؤسستك عندما يضبطها المسؤول
5. لا حاجة للاستطلاع — تُدفع الأحداث في الوقت الفعلي

---

## التكامل مع Chrome

يربط التكامل مع Chrome برنامج Claude Code بمتصفح Chrome أو Microsoft Edge لأتمتة الويب وتصحيح الأخطاء مباشرة. هذه ميزة تجريبية متاحة منذ v2.0.73+ (تتطلب إضافة Claude in Chrome v1.0.36+).

### تفعيل التكامل مع Chrome

**عند بدء التشغيل**:

```bash
claude --chrome      # Enable Chrome connection
claude --no-chrome   # Disable Chrome connection
```

**داخل جلسة**:

```
/chrome
```

اختر "Enabled by default" لتفعيل التكامل مع Chrome لجميع الجلسات المستقبلية. يشارك Claude Code حالة تسجيل الدخول في متصفحك، حتى يتمكن من التفاعل مع تطبيقات الويب المصادق عليها.

> **ملاحظة**: منذ v2.1.290، لا يمكن لملفات إعدادات المشروع تشغيل التكامل مع Chrome — استخدم `--chrome` أو `/chrome` أو إعدادات المستخدم الخاصة بك.

### القدرات

| القدرة | الوصف |
|--------|-------|
| **تصحيح الأخطاء المباشر** | قراءة سجلات وحدة التحكم (console)، وفحص عناصر DOM، وتصحيح أخطاء JavaScript في الوقت الفعلي |
| **التحقق من التصميم** | مقارنة الصفحات المعروضة بنماذج التصميم الأولية |
| **التحقق من النماذج** | اختبار إرسال النماذج والتحقق من الإدخالات ومعالجة الأخطاء |
| **اختبار تطبيقات الويب** | التفاعل مع التطبيقات المصادق عليها (Gmail، Google Docs، Notion، إلخ) |
| **استخراج البيانات** | استخراج ومعالجة المحتوى من صفحات الويب |
| **تسجيل الجلسة** | تسجيل تفاعلات المتصفح كملفات GIF |

### أذونات على مستوى الموقع

تدير إضافة Chrome الوصول لكل موقع على حدة. امنح أو ألغِ الوصول لمواقع محددة في أي وقت من خلال نافذة الإضافة المنبثقة. لا يتفاعل Claude Code إلا مع المواقع التي سمحت بها صراحةً.

### كيف يعمل

يتحكم Claude Code في المتصفح في نافذة مرئية — يمكنك مشاهدة الإجراءات تحدث في الوقت الفعلي. وعندما يواجه المتصفح صفحة تسجيل دخول أو CAPTCHA، يتوقف Claude مؤقتاً وينتظر منك التعامل معها يدوياً قبل المتابعة.

### القيود المعروفة

- **دعم المتصفحات**: Chrome وEdge؛ كما يتصل Claude Code في متصفحات أخرى مبنية على Chromium مثل Brave وArc وVivaldi وOpera
- **WSL**: غير متاح في Windows Subsystem for Linux
- **المزودات الخارجية**: غير مدعوم مع مزودي API في Bedrock أو Vertex أو Foundry
- **خمول عامل الخدمة (Service worker)**: قد يدخل عامل الخدمة لإضافة Chrome في وضع الخمول أثناء الجلسات الممتدة

> **نصيحة**: التكامل مع Chrome ميزة تجريبية. قد يتوسع دعم المتصفحات في الإصدارات المستقبلية.

---

## التحكم عن بُعد (Remote Control)

يتيح لك التحكم عن بُعد متابعة جلسة Claude Code قيد التشغيل محلياً من هاتفك أو جهازك اللوحي أو أي متصفح. تظل جلستك المحلية تعمل على جهازك — ولا ينتقل شيء إلى السحابة. متاح في خطط Pro وMax وUltra وTeam وEnterprise (v2.1.51+). إذا كانت أدوار Enterprise المخصصة تحكم وصولك، فستحتاج إلى دور يملك كلاً من إذن الجلسات السحابية وإذن **Claude Code remote control**.

لم يعد التحكم عن بُعد **معاينة بحثية** — أُزيلت التسمية في الأسبوع 34 من عام 2026. يظهر أي جهاز يشغّل `claude remote-control` الآن كـ **بطاقة جهاز** في علامة تبويب Code بتطبيق Claude، بحيث يمكنك بدء جلسة على ذلك الجهاز مباشرة من هاتفك بدلاً من الاضطرار لبدء واحدة على الجهاز أولاً ثم الاتصال بها.

### بدء التحكم عن بُعد

**من CLI**:

```bash
# Start with default session name
claude remote-control

# Start with a custom name
claude remote-control --name "Auth Refactor"
```

**من داخل جلسة**:

```
/remote-control
/remote-control "Auth Refactor"
```

**الخيارات المتاحة**:

| الخيار | الوصف |
|--------|-------|
| `--name "title"` | عنوان جلسة مخصص لسهولة التعرف عليها |
| `--verbose` | عرض سجلات الاتصال التفصيلية |
| `--settings <file>` | تطبيق ملف إعدادات على كل جلسة يبدؤها الخادم (v2.1.321). إذا تغير الملف، لا تبدأ أي جلسة جديدة حتى تعيد تشغيل `claude remote-control`. ضعه بعد `remote-control`: وضع `--settings` قبل الفعل يجعل Remote Control يرفض البدء |

> **ملاحظة (v2.1.300)**: لم يعد `claude remote-control` يقبل `--sandbox` أو `--no-sandbox` (لم يكن لهما تأثير قط؛ وتمرير أي منهما يخرج الآن بخطأ). لوضع جلسات Remote Control في وضع الحماية، اضبط `sandbox.enabled` في ملف إعدادات.

> **حالة الخروج وروابط المشاركة (v2.1.325)**: يضيف سجل التغييرات أن `claude remote-control` يخرج الآن بالحالة 4 عندما يتوقف من تلقاء نفسه (لا تزال تشغيلات الجلسة الواحدة تخرج بـ 0) و69 عندما لا يتمكن من التسجيل، حتى يتمكن مدير الخدمات من إعادة تشغيله؛ ولا تدرج وثائق Remote Control هذه الرموز بعد. إذا كان للجلسة المتصلة رابط مشاركة، أو لم يتمكن Claude Code من التحقق منه، فإن `/resume` و`/teleport` يفصلان Remote Control عندما يفتح أي منهما محادثة أخرى، والتي قد يراها الأشخاص الذين يملكون الرابط بخلاف ذلك؛ نفّذ `/remote-control` لربط المحادثة الجديدة. تؤرخ وثائق Remote Control فحص رابط المشاركة في v2.1.324؛ بينما يدرجه سجل التغييرات في v2.1.325.

### الاتصال بجلسة

ثلاث طرق للاتصال من جهاز آخر:

1. **رابط الجلسة** — يُطبع في الطرفية عند بدء الجلسة؛ افتحه في أي متصفح
2. **رمز QR** — اضغط `spacebar` بعد البدء لعرض رمز QR قابل للمسح
3. **البحث بالاسم** — تصفح جلساتك على claude.ai/code أو في تطبيق Claude للهاتف (iOS/Android)

### الأمان

- **لا توجد منافذ واردة** مفتوحة على جهازك
- **HTTPS صادر فقط** عبر TLS
- **بيانات اعتماد محددة النطاق** — رموز متعددة قصيرة العمر ومحددة النطاق بدقة
- **عزل الجلسات** — كل جلسة عن بُعد مستقلة

### التحكم عن بُعد مقابل Claude Code على الويب

| الجانب | التحكم عن بُعد | Claude Code على الويب |
|--------|----------------|------------------------|
| **التنفيذ** | يعمل على جهازك | يعمل على سحابة Anthropic |
| **الأدوات المحلية** | وصول كامل إلى خوادم MCP المحلية والملفات وCLI | لا توجد تبعيات محلية |
| **حالة الاستخدام** | متابعة العمل المحلي من جهاز آخر | البدء من جديد من أي متصفح |

### القيود

- جلسة عن بُعد واحدة لكل عملية Claude Code تفاعلية — يخدم وضع الخادم (`claude remote-control`) عدة جلسات في وقت واحد (`--capacity`، الافتراضي 32)
- يجب أن تبقى الطرفية مفتوحة على الجهاز المضيف
- إذا تعذر الوصول إلى الشبكة، يخرج وضع الخادم بعد ~10 دقائق؛ بينما تستمر الجلسة التفاعلية في المحاولة وتعيد الاتصال عند عودة الشبكة
- تبقى الجلسة في المجلد الذي بدأت فيه؛ ولا يمكن لعميل متصل نقلها إلى مجلد آخر (v2.1.321)

### حالات الاستخدام

- التحكم في Claude Code من هاتف محمول أو جهاز لوحي أثناء ابتعادك عن مكتبك
- استخدام واجهة claude.ai الأكثر ثراءً مع الحفاظ على تنفيذ الأدوات محلياً
- مراجعات الكود السريعة أثناء التنقل مع بيئة التطوير المحلية الكاملة

### الإشعارات الفورية (Push Notifications - v2.1.110)

عندما يكون التحكم عن بُعد نشطاً وخيار "Push when Claude decides" مفعّلاً في `/config`، يمكن لـ Claude إرسال إشعارات فورية إلى هاتفك — على سبيل المثال، عند اكتمال مهمة طويلة أو عندما يحتاج إلى مدخلاتك.

للتفعيل:
1. فعّل التحكم عن بُعد: `/remote-control` أو `claude --rc`
2. افتح `/config` وفعّل **Push when Claude decides**

تتطلب الإشعارات الفورية اشتراك Claude وتطبيق Claude للهاتف.

### تعطيل التحكم عن بُعد (`disableRemoteControl`، v2.1.128+)

يمكن للمسؤولين في خطط Team أو Enterprise حظر التحكم عن بُعد بالكامل باستخدام إعداد `disableRemoteControl`. عندما تكون قيمته `true`، يرفض كل من `claude remote-control` و`/remote-control` البدء.

```json
{
  "disableRemoteControl": true
}
```

يُحترم الإعداد في النطاق **المُدار/السياسة** (مثل `/Library/Application Support/ClaudeCode/managed-settings.json` على macOS) بحيث لا يمكن للمستخدمين الأفراد تجاوزه. مفيد عندما يجب فرض التنفيذ المحلي فقط على مستوى المؤسسة.

> **متى يتعطل التحكم عن بُعد تلقائياً بسبب فئات مفاتيح API (v2.1.139)**: يتعطل التحكم عن بُعد **بصمت** متى كان أي من هذه معيّناً، حتى لو كنت مسجلاً الدخول في الوقت نفسه بحساب claude.ai:
>
> - `ANTHROPIC_API_KEY`
> - `ANTHROPIC_AUTH_TOKEN`
> - `apiKeyHelper` (في settings.json)
>
> يعطّل الشرط نفسه [`/schedule`](#المهام-المجدولة) وموصلات claude.ai MCP وتفضيلات الإشعارات — فجميع الواجهات الأربع المرتبطة بـ claude.ai مقيدة بكون تسجيل دخول OAuth هو بيانات الاعتماد النشطة. ألغِ تعيين مفتاح API (أو شغّل على فئة OAuth لـ Pro/Max/Ultra) لاستخدام هذه الميزات.

---

## جلسات الويب

تتيح لك جلسات الويب تشغيل Claude Code مباشرة في المتصفح عبر claude.ai/code، أو إنشاء جلسات ويب من CLI.

### إنشاء جلسة ويب

```bash
# Create a new web session from the CLI
claude --cloud "implement the new API endpoints"   # --remote is a deprecated alias
```

يبدأ هذا جلسة Claude Code على claude.ai يمكنك الوصول إليها من أي متصفح.

### استئناف جلسات الويب محلياً

إذا بدأت جلسة على الويب وأردت متابعتها محلياً:

```bash
# Resume a web session in the local terminal — opens a picker of your web sessions
claude --teleport
```

أو من داخل REPL تفاعلي:

```text
/teleport
```

`/tp` هو اسم بديل لـ `/teleport`. يتطلب كلاهما اشتراك claude.ai. تعرض الجلسات السحابية تلميح `/teleport` يوضح كيفية المتابعة محلياً (v2.1.223). إذا تم ضغط الجلسة السحابية، ينتقل الملخص فقط — ولا تُنسخ الرسائل السابقة التي لخّصها إلى طرفيتك (يحذر Claude Code من ذلك منذ v2.1.311).

> **مصدره سجل التغييرات**: يُظهر سجل تغييرات v2.1.223 صيغة وسيط،
> `claude --teleport <session id>`، تنتقل مباشرة إلى جلسة معروفة. يوثق مرجع CLI
> صيغة المنتقي المجردة فقط، لذا فضّل `claude --teleport` ما لم
> يكن لديك معرّف جلسة جاهز بالفعل.

### حالات الاستخدام

- بدء العمل على جهاز والمتابعة على جهاز آخر
- مشاركة رابط جلسة مع أعضاء الفريق
- استخدام واجهة الويب لمراجعة الفروقات مرئياً، ثم التحول إلى الطرفية للتنفيذ

---

## تطبيق سطح المكتب

يوفر تطبيق سطح المكتب لـ Claude Code تطبيقاً مستقلاً مع مراجعة مرئية للفروقات وجلسات متوازية وموصلات مدمجة. متاح لنظامي macOS وWindows (خطط Pro وMax وUltra وTeam وEnterprise).

### التثبيت

نزّله من [claude.ai](https://claude.ai) لمنصتك:
- **macOS**: نسخة شاملة (Apple Silicon وIntel)
- **Windows**: تتوفر برامج تثبيت x64 وARM64

راجع [دليل البدء السريع لتطبيق سطح المكتب](https://code.claude.com/docs/en/desktop-quickstart) لتعليمات الإعداد.

### التسليم من CLI

انقل جلسة CLI الحالية إلى تطبيق سطح المكتب:

```
/desktop
```

### الميزات الأساسية

| الميزة | الوصف |
|--------|-------|
| **عرض الفروقات (Diff view)** | مراجعة مرئية ملفاً بملف مع تعليقات مضمنة؛ يقرأ Claude التعليقات ويراجع الكود |
| **معاينة التطبيق** | تشغيل خوادم التطوير تلقائياً مع متصفح مدمج للتحقق المباشر |
| **مراقبة PR** | **Auto-fix** يجعل Claude يصلح فحوصات CI الفاشلة وتعليقات المراجعة؛ **Merge when ready** يفعّل الدمج التلقائي في GitHub (squash في الجلسات المحلية ما لم يستخدم الفرع الأساسي قائمة دمج). كلاهما في قائمة **⋮** لطلب السحب في بطاقة **Changes** بالجلسة |
| **جلسات متوازية** | جلسات متعددة في الشريط الجانبي؛ شغّل زر **Worktree** أسفل مربع المطالبة لمنح الجلسة شجرة عمل Git خاصة بها (معطّل افتراضياً) |
| **المهام المجدولة** | مهام متكررة (ساعية، يومية، أيام الأسبوع، أسبوعية) تعمل أثناء فتح التطبيق |
| **عرض غني** | عرض الكود وMarkdown والرسوم البيانية مع تلوين الصيغة؛ تُعرض مربعات اختيار قوائم المهام في GitHub-Flavored-Markdown (`- [ ]` / `- [x]`) كمربعات اختيار (v2.1.149+) |

### إعداد معاينة التطبيق

اضبط سلوك خادم التطوير في `.claude/launch.json`:

```json
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 3000
    }
  ]
}
```

### الموصلات (Connectors)

اربط الخدمات الخارجية للحصول على سياق أغنى:

| الموصل | القدرة |
|--------|--------|
| **GitHub** | مراقبة PR، تتبع المشكلات، مراجعة الكود |
| **Slack** | الإشعارات، سياق القنوات |
| **Linear** | تتبع المشكلات، إدارة السباقات (sprints) |
| **Notion** | التوثيق، الوصول إلى قاعدة المعرفة |
| **Asana** | إدارة المهام، تتبع المشاريع |
| **Calendar** | الوعي بالجدول، سياق الاجتماعات |

> **ملاحظة**: الموصلات غير متاحة للجلسات البعيدة (السحابية).

### الجلسات البعيدة وجلسات SSH

- **الجلسات البعيدة (Remote sessions)**: تعمل على بنية Anthropic السحابية؛ وتستمر حتى عند إغلاق التطبيق. يمكن الوصول إليها من claude.ai/code أو تطبيق Claude للهاتف
- **جلسات SSH**: الاتصال بأجهزة بعيدة عبر SSH مع وصول كامل إلى نظام الملفات والأدوات البعيدة. يجب أن يكون Claude Code مثبتاً على الجهاز البعيد

### أوضاع الأذونات في تطبيق سطح المكتب

يدعم تطبيق سطح المكتب أوضاع الأذونات نفسها الموجودة في CLI:

| الوضع | السلوك |
|-------|--------|
| **Manual** (افتراضي) | مراجعة كل تعديل وأمر والموافقة عليهما |
| **Accept edits** | الموافقة التلقائية على تعديلات الملفات؛ تتطلب الأوامر موافقة يدوية |
| **Plan** | مراجعة النهج قبل إجراء أي تغييرات |
| **Auto** | يعمل دون مطالبات روتينية؛ يفحص مصنّف في الخلفية الإجراءات أولاً |
| **Bypass permissions** | تنفيذ تلقائي (في وضع الحماية فقط، يتحكم به المسؤول) |

### ميزات المؤسسات

- **وحدة تحكم المسؤول**: التحكم في الوصول إلى علامة تبويب Code وإعدادات الأذونات للمؤسسة
- **نشر MDM**: النشر عبر MDM على macOS أو MSIX على Windows
- **تكامل SSO**: اشتراط تسجيل الدخول الموحد لأعضاء المؤسسة
- **الإعدادات المُدارة**: إدارة تكوين الفريق وتوفر النماذج مركزياً

---

## قائمة المهام

توفر ميزة قائمة المهام تتبعاً دائماً للمهام يصمد أمام عمليات ضغط السياق (عندما يُقلّص سجل المحادثة ليلائم نافذة السياق).

### تبديل عرض قائمة المهام

اضغط `Ctrl+T` لتبديل عرض قائمة المهام تشغيلاً أو إيقافاً أثناء الجلسة.

### المهام الدائمة

تستمر المهام عبر عمليات ضغط السياق، مما يضمن عدم فقدان عناصر العمل طويلة الأمد عند تقليص سياق المحادثة. وهذا مفيد بشكل خاص للتنفيذات المعقدة متعددة الخطوات.

### مجلدات المهام المسماة

استخدم متغير البيئة `CLAUDE_CODE_TASK_LIST_ID` لإنشاء مجلدات مهام مسماة مشتركة عبر الجلسات:

```bash
export CLAUDE_CODE_TASK_LIST_ID=my-project-sprint-3
```

يتيح ذلك لعدة جلسات مشاركة قائمة المهام نفسها، مما يجعله مفيداً لسير عمل الفرق أو المشاريع متعددة الجلسات.

---

## اقتراحات المطالبات

تعرض اقتراحات المطالبات أمثلة أوامر باللون الرمادي بناءً على سجل git وسياق المحادثة الحالي.

### كيف تعمل

- تظهر الاقتراحات كنص رمادي أسفل مطالبة الإدخال الخاصة بك
- اضغط `Tab` أو `السهم الأيمن` لوضع الاقتراح في إدخال المطالبة، ثم `Enter` للإرسال
- ابدأ الكتابة لتجاهله
- الاقتراحات واعية بالسياق، وتستمد من سجل git وحالة المحادثة
- **VS Code (v2.1.325)**: بعد رد Claude، يمكن للوحة الإضافة إظهار مطالبة تالية مقترحة كنص مائل رمادي في مربع المطالبة الفارغ. اضغط `Tab` لتحويلها إلى نص قابل للتعديل، ثم أرسلها؛ الضغط على `Enter` قبل قبولها لا يرسل الاقتراح. يستخدم كل اقتراح طلباً قصيراً في الخلفية يُحتسب ضمن حدود استخدام خطتك أو تكاليف API

### تعطيل اقتراحات المطالبات

```bash
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
```

أو اضبط `promptSuggestionEnabled` على `false` في ملف إعدادات، أو أوقف **Prompt suggestions** في `/config`. في VS Code، اضبطه في `~/.claude/settings.json`: تتوقف المحادثات الجديدة عن إظهار الاقتراحات، وتتوقف المفتوحة بعد تشغيل **Developer: Reload Window**. يتفوق `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` على الإعداد، لذا إذا ضبطته على `true` فغيّره إلى `false` حيث ضبطته.

---

## أشجار عمل Git (Git Worktrees)

تتيح لك Git Worktrees بدء Claude Code في شجرة عمل معزولة، مما يمكّن العمل المتوازي على فروع مختلفة دون تخزين مؤقت (stashing) أو تبديل.

### البدء في شجرة عمل

```bash
# Start Claude Code in an isolated worktree
claude --worktree
# or
claude -w
```

### موقع شجرة العمل

تُنشأ أشجار العمل في:
```
<repo>/.claude/worktrees/<name>
```

### السحب الجزئي للمستودعات الأحادية (Sparse Checkout)

استخدم إعداد `worktree.sparsePaths` لإجراء سحب جزئي (sparse-checkout) في المستودعات الأحادية (monorepos)، مما يقلل استخدام القرص ووقت الاستنساخ:

```json
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-package", "shared/"]
  }
}
```

ضمّن `.claude` حتى تحصل كل شجرة عمل أيضاً على `.claude/settings.json` و`.claude/rules/` الخاصين بالمستودع.

### مرجع الفرع الأساسي (`worktree.baseRef`)

**`worktree.baseRef`** (أُضيف في v2.1.133) — يتحكم فيما إذا كان `claude --worktree` يتفرع من `origin/<default>` أو من `HEAD` المحلي.

- `"fresh"` (الافتراضي) — التفرع من `origin/<default-branch>`، متجاهلاً الالتزامات المحلية غير المدفوعة. **يعيد هذا السلوك الذي قُدّم في v2.1.128**، لذا يجب على المستخدمين الذين اعتمدوا على التفرع من HEAD المحلي بعد v2.1.128 إعادة الاشتراك.
- `"head"` — التفرع من `HEAD` المحلي، مع الحفاظ على الالتزامات غير المدفوعة.

اضبطه في `~/.claude/settings.json`:

```json
{ "worktree": { "baseRef": "head" } }
```

### عزل الجلسات الخلفية (`worktree.bgIsolation`)

**`worktree.bgIsolation`** (أُضيف في v2.1.143) — يتحكم فيما إذا كانت الجلسات الخلفية (مثل تلك الناتجة عن `/bg` أو `claude --bg` أو عرض الوكلاء) تحصل على شجرة عمل خاصة بها أو تعدّل نسخة العمل الأمامية مباشرة.

- *(الافتراضي)* — تنشئ الجلسات الخلفية شجرة عمل معزولة تحت `<repo>/.claude/worktrees/`، بالطريقة نفسها التي يفعلها `--worktree`.
- `"none"` — تعدّل الجلسات الخلفية نسخة العمل الحالية مباشرة. استخدم هذا عندما تكون أشجار العمل غير عملية (مثل مخرجات البناء الأصلي الثقيلة) أو عندما يجب على وكيل خلفي تنسيق التعديلات مع الجلسة الأمامية.

```json
{ "worktree": { "bgIsolation": "none" } }
```

المفاضلة: يزيل `"none"` شبكة أمان عزل شجرة العمل — قد تنتج التعديلات المتزامنة من الجلسات الخلفية والأمامية تعارضات دمج في نسخة العمل الحية.

### أدوات وخطافات شجرة العمل

| العنصر | الوصف |
|--------|-------|
| `EnterWorktree` | أداة للدخول إلى شجرة عمل؛ اعتباراً من v2.1.157 يمكنها التبديل بين أشجار العمل التي يديرها Claude في منتصف الجلسة |
| `ExitWorktree` | أداة للخروج من شجرة العمل الحالية وتنظيفها |
| `WorktreeCreate` | حدث خطاف ينطلق عند إنشاء شجرة عمل. اجعل الخطاف يطبع المسار الحقيقي: يرفض Claude Code مساراً يمر عبر رابط رمزي أسفل جذر المستودع، ومنذ v2.1.325 يفعل `EnterWorktree` ذلك أيضاً |
| `WorktreeRemove` | حدث خطاف ينطلق عند إزالة شجرة عمل |

اعتباراً من v2.1.157، تُترك أشجار العمل التي يديرها Claude غير مقفلة عند انتهاء الوكيل، حتى يتمكن `git worktree remove`/`prune` من تنظيفها. وبالنسبة للتشغيلات غير التفاعلية مع `-p`، تقول [وثائق worktree](https://code.claude.com/docs/en/worktrees#clean-up-worktrees) إن Claude لا ينظف أشجار عملها، ويترك Claude Code القفل الذي أخذه على كل واحدة عند الإنشاء في مكانه حتى يحرره فحص الأقفال القديمة في جلسة لاحقة.

> **أشجار العمل المعزولة ترفض بعض أوامر git (v2.1.325)**: يضيف سجل التغييرات أن جلسة أو وكيل شجرة العمل المعزولة يرفض الآن `git bisect run` و`git maintenance register|start` وأوامر إعداد `scalar`، ويُخبر بما لا يزال يعمل. لا تدرج وثائق worktree هذا بعد.

### التنظيف التلقائي

عندما تخرج من جلسة شجرة عمل تفاعلية ولا تحتوي شجرة العمل على تغييرات، يزيلها Claude وفرعها تلقائياً (تسأل الجلسة المسماة أولاً). إذا كانت تحتوي على تغييرات أو التزامات جديدة، أو كان فرع آخر بالتزامات جديدة مسحوباً فيها (منذ v2.1.304)، يسأل Claude عما إذا كنت تريد الاحتفاظ بها أو إزالتها. تترك التشغيلات غير التفاعلية `-p` أشجار عملها في مكانها.

### حالات الاستخدام

- العمل على فرع ميزة مع إبقاء الفرع الرئيسي دون مساس
- تشغيل الاختبارات في عزلة دون التأثير على مجلد العمل
- تجربة تغييرات تجريبية في بيئة يمكن التخلص منها
- السحب الجزئي لحزم محددة في المستودعات الأحادية لبدء تشغيل أسرع

---

## وضع الحماية (Sandboxing)

يوفر وضع الحماية (Sandboxing) عزلاً لنظام الملفات والشبكة على مستوى نظام التشغيل لأوامر Bash التي ينفذها Claude Code. وهو مكمل لقواعد الأذونات ويوفر طبقة أمان إضافية.

### تفعيل وضع الحماية

**أمر Slash** (اختر auto-allow أو regular permissions في علامة تبويب **Mode**؛ يحفظ اختيارك في `.claude/settings.local.json` لهذا المشروع):
```text
/sandbox
```

**ملف الإعدادات** (جميع المشاريع): اضبط `"sandbox": { "enabled": true }` في `~/.claude/settings.json`.

**لكل جلسة**، دون كتابة ملف إعدادات:
```bash
claude --settings '{"sandbox": {"enabled": true}}'
```

> لا يوجد خيار `claude --sandbox` / `--no-sandbox`. منذ v2.1.300، يؤدي تمريرهما إلى `claude remote-control` إلى الخروج بخطأ.

> **تشغيل وضع الحماية لم يعد يتخطى المطالبات (منذ v2.1.324 وفقاً لمرجع الإعدادات؛ يدرجه سجل التغييرات في v2.1.325)**: يُضبط `sandbox.autoAllowBashIfSandboxed` الآن افتراضياً على `false`، لذا تمر أوامر Bash المحمية عبر تدفق الأذونات العادي، وتقرر قواعد السماح ووضع الأذونات لديك. تسمي علامة تبويب **Mode** في `/sandbox` هذا الوضع regular permissions mode؛ وتبدأ أمثلة ملف الإعدادات ولكل جلسة أعلاه فيه. لتشغيل الأوامر المحمية دون مطالبة إذن (وضع auto-allow)، اضبط أيضاً `"autoAllowBashIfSandboxed": true` في كتلة `sandbox`، مثل `claude --settings '{"sandbox": {"enabled": true, "autoAllowBashIfSandboxed": true}}'`. في الإعدادات المُدارة، أضفه إلى كتلة `sandbox` لأعلى مصدر مُدار تصنيفاً.
>
> لا يزال لوضع auto-allow حدود: الأوامر التي لا يمكنها العمل في وضع الحماية تمر عبر تدفق الأذونات العادي؛ وتظل قواعد `deny` وقواعد `ask` المقيدة بالمحتوى مثل `Bash(git push *)` سارية، رغم تخطي قاعدة `Bash` ask المجردة للأوامر المحمية، باستثناء وضع التخطيط؛ ويمر `rm` أو `rmdir` الموجه إلى مسار حرج عبر تدفق الأذونات العادي؛ ولا يُوافق على أوامر أداة Monitor تلقائياً؛ ويعطّل `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` السماح التلقائي. كما تمر بعض الأوامر المحمية، مثل `FOO=bar npm test` أو `make CC=clang` أو `eval "ls"`، عبر تدفق الأذونات العادي، حيث تقرر قواعد السماح ووضع الأذونات لديك. في وضع التخطيط، لا يوسع auto-allow الموافقات. يحتوي [وضع Auto-allow](https://code.claude.com/docs/en/sandboxing#auto-allow-mode) على القائمة الكاملة.

### إعدادات التكوين

| الإعداد | الوصف |
|---------|-------|
| `sandbox.enabled` | تفعيل وضع الحماية أو تعطيله |
| `sandbox.failIfUnavailable` | الفشل إذا تعذر تفعيل وضع الحماية. تبدأ جلسات Claude Code على الويب والمهام المجدولة السحابية وجلسات Cowork السحابية رغم ذلك (v2.1.325): الحاوية المستضافة لا تحتوي على وضع حماية للأوامر. يضيف سجل التغييرات هذا؛ ولا يدرجه مرجع الإعدادات بعد |
| `sandbox.autoAllowBashIfSandboxed` | تشغيل أوامر Bash المحمية دون مطالبة إذن (وضع auto-allow). الافتراضي `false` منذ v2.1.324 وفقاً لمرجع الإعدادات (يدرجه سجل التغييرات في v2.1.325)، لذا تمر الأوامر المحمية عبر قواعد السماح ووضع الأذونات؛ راجع الملاحظة أعلاه لمعرفة ما لا يزال يطلب الإذن مع `true` |
| `sandbox.filesystem.allowWrite` | المسارات المسموح فيها بالكتابة |
| `sandbox.filesystem.allowRead` | المسارات المسموح فيها بالقراءة |
| `sandbox.filesystem.denyRead` | المسارات الممنوعة من القراءة |
| `sandbox.network.allowedDomains` | النطاقات التي يُسمح للعمليات التي يطلقها Bash بالوصول إليها (يدعم البدل `*.`) |
| `sandbox.network.deniedDomains` | النطاقات المحظورة حتى عندما يسمح بها البدل `allowedDomains` (v2.1.113+) |
| `sandbox.network.strictAllowlist` | (v2.1.219) رفض المضيفين غير المدرجين في قائمة السماح للأوامر المحمية دون مطالبة |
| `sandbox.enableWeakerNetworkIsolation` | تفعيل عزل شبكة أضعف على macOS |
| `sandbox.bwrapPath` | (v2.1.133+، Linux/WSL) المسار إلى ثنائي `bubblewrap`. الافتراضي: البحث في `$PATH`. |
| `sandbox.socatPath` | (v2.1.133+، Linux/WSL) المسار إلى ثنائي `socat`. الافتراضي: البحث في `$PATH`. |
| `sandbox.credentials` | (v2.1.187+) منع الأوامر المحمية من قراءة ملفات بيانات الاعتماد ومتغيرات البيئة السرية. |
| `sandbox.allowAppleEvents` | (v2.1.181+، macOS) الاشتراك للسماح للأوامر المحمية بإرسال Apple Events. |
| `sandbox.filesystem.disabled` | (v2.1.216+) تخطي عزل نظام الملفات بالكامل مع إبقاء عزل الشبكة مفروضاً — مفيد عندما يكسر عزل الملفات الأدوات ولكن يجب أن يظل التحكم في خروج الشبكة نشطاً. يُحترم فقط من إعدادات المستخدم أو الإعدادات المُدارة أو `--settings`؛ ولا يمكن لإعدادات المشروع تعيينه. |
| `sandbox.excludedCommands` | أنماط أوامر بصيغة قواعد `Bash(...)`، مثل `"docker compose *"`، تعمل خارج وضع الحماية وتمر عبر تدفق الأذونات العادي — ولكن فقط عندما تغطي إدخالاتك كل أمر في استدعاء Bash (فإدخال `docker compose *` وحده يترك `npm ci && docker compose build` محمياً)، وتبقى بعض الأشكال، مثل `sudo` و`cd` وإعادة التوجيه وheredoc، محمية حتى حينها (صحح v2.1.314 وصف الإعداد). منذ v2.1.309، بينما يكون وضع الحماية مفعّلاً ولكنه لا يستطيع العمل، تسأل قبل الكتابة في مسارات قائمة الكتابة لوضع الحماية |
| `sandbox.allowNestedUserNamespaces` | (v2.1.305+، Linux/WSL2) السماح للأوامر المحمية بإنشاء مساحات أسماء مستخدمين (بيئات حماية Chromium/Electron، وbubblewrap المتداخل، و`unshare`). يعطّل هذا حدود أمان؛ يُحترم فقط من إعدادات المستخدم أو الإعدادات المُدارة أو `--settings`. لـ Podman بدون جذر، استخدم `excludedCommands` بدلاً من ذلك |

**مسارات الثنائيات في Linux/WSL** (v2.1.133+) — وجّه Claude Code إلى مواقع تثبيت غير قياسية:

```json
{
  "sandbox": {
    "bwrapPath": "/opt/bubblewrap/bin/bwrap",
    "socatPath": "/opt/socat/bin/socat"
  }
}
```

مثال على تجاوز `deniedDomains` لبدل واسع (v2.1.113+):

```json
{
  "sandbox": {
    "network": {
      "allowedDomains": ["*.example.com"],
      "deniedDomains": ["evil.example.com"]
    }
  }
}
```

يسمح البدل لكل شيء على `example.com` بالمرور، لكن `deniedDomains` لا يزال يحظر المضيف المسمى تحديداً.

> **ملاحظة** (v2.1.243): لم تعد مطالبة إذن أداة Bash المحمية **تسرد مضيفي الشبكة المسموح بهم**. يحاول Claude الطلب ببساطة، وتوافق على كل مضيف جديد عند ظهوره — لذا لا تتوقع أن تعرض لك المطالبة قائمة السماح مسبقاً. كما توقف الإصدار نفسه عن إسقاط تفاصيل انتهاك الشبكة عندما يخرج الأمر المحظور برمز `0`، لذا لا يزال النجاح الذي يبدو صامتاً يبلغ عما تم حظره.

### إخفاء بيانات الاعتماد (Credential Masking - v2.1.221، v2.1.224)

> **مصدره سجل التغييرات**: تأتي خيارات `sandbox.credentials` هذه من إدخالات سجل تغييرات v2.1.221 وv2.1.224؛ ولا يفصلها مرجع الإعدادات بعد.

قبل v2.1.221، كان بإمكان `sandbox.credentials` فقط رفض (`deny`) ملف بيانات اعتماد — فالأمر المحمي الذي يحتاج بيانات الاعتماد كان يفشل ببساطة. يحافظ `mode: "mask"` على عمل الأمر دون كشف السر: تقرأ العملية المحمية نسخة **حارسة (sentinel)** من الملف، ويستبدل وكيل وضع الحماية القيمة الحقيقية في طريقها للخروج إلى الشبكة.

```json
{
  "sandbox": {
    "network": { "tlsTerminate": true },
    "credentials": {
      "files": [
        { "path": "~/.aws/credentials", "mode": "mask" }
      ]
    }
  }
}
```

| القدرة | منذ | ماذا تفعل |
|---|---|---|
| `mode: "mask"` لـ **ملفات** بيانات الاعتماد | v2.1.221 | تقرأ الأوامر المحمية قيمة حارسة؛ ويبدّل الوكيل القيمة الحقيقية عند الخروج. **Linux وWSL فقط** — على macOS يتراجع إخفاء الملفات إلى `deny`. |
| `extract` / `onExtractNoMatch` | v2.1.224 | إخفاء حقل واحد داخل قيمة بيئة مهيكلة بدلاً من المتغير بأكمله، وتحديد ما يحدث عندما لا يتطابق النمط. |
| `decode: "jwt"` مع `maskClaims` | v2.1.224 | فك تشفير JWT وإخفاء المطالبات المسماة فقط، مع ترك الباقي قابلاً للقراءة. |
| `awsPairs` / `sigv4` | v2.1.224 | إعادة توقيع طلبات AWS SigV4 عند الوكيل بعد استبدال مفتاح الوصول الحقيقي. |

**قيدان يسهل إغفالهما:**

- يتطلب كل إخفاء `network.tlsTerminate` — يجب أن يرى الوكيل داخل الطلب لاستبدال القيمة.
- تُحترم هذه الخيارات **فقط** من إعدادات المستخدم أو الإعدادات المُدارة أو `--settings`. لا يمكن لإعدادات المشروع تشغيل الإخفاء أو تغيير ما يتم إخفاؤه.

### مثال على التكوين

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "filesystem": {
      "allowWrite": ["/Users/me/project"],
      "allowRead": ["/Users/me/project", "/usr/local/lib"],
      "denyRead": ["/Users/me/.ssh", "/Users/me/.aws"]
    }
  }
}
```

### كيف يعمل

- تعمل أوامر Bash في بيئة محمية مع وصول مقيد لنظام الملفات
- يمكن عزل الوصول إلى الشبكة لمنع الاتصالات الخارجية غير المقصودة
- يعمل جنباً إلى جنب مع قواعد الأذونات للدفاع المتعمق
- تُرفض الكتابات المحمية في إعدادات `.claude` والمهارات والوكلاء والأوامر والخطافات في المجلدات المضافة أيضاً، كما في مجلد الإطلاق (v2.1.325؛ يضيف سجل التغييرات هذا، ولا تسمي قائمة المسارات المحمية في وثائق وضع الحماية المجلدات المضافة بعد)
- على macOS، يحظر Seatbelt جميع اتصالات الشبكة باستثناء الاتصال بوكيل وضع الحماية؛ **يُضعف** `sandbox.enableWeakerNetworkIsolation` هذا العزل وهو مخصص فقط لأدوات مثل واجهات Go CLI خلف وكيل MITM `httpProxyPort`

### حالات الاستخدام

- تشغيل الكود غير الموثوق أو المولّد بأمان
- منع التعديلات العرضية للملفات خارج المشروع
- تقييد الوصول إلى الشبكة أثناء المهام المؤتمتة

---

## الإعدادات المُدارة (للمؤسسات)

تمكّن الإعدادات المُدارة مسؤولي المؤسسات من نشر تكوين Claude Code عبر المؤسسة باستخدام أدوات الإدارة الأصلية للمنصة.

### طرق النشر

| المنصة | الطريقة | منذ |
|--------|---------|-----|
| macOS | ملفات plist مُدارة (MDM) | v2.1.51+ |
| Windows | سجل Windows (Registry) | v2.1.51+ |
| متعدد المنصات | ملفات تكوين مُدارة | v2.1.51+ |
| متعدد المنصات | ملفات إدراج مُدارة (مجلد `managed-settings.d/`) | v2.1.83+ |

### ملفات الإدراج المُدارة (Managed Drop-ins)

منذ v2.1.83، يمكن للمسؤولين نشر ملفات إعدادات مُدارة متعددة في مجلد `managed-settings.d/`. تُدمج الملفات بالترتيب الأبجدي، مما يتيح تكويناً معيارياً عبر الفرق. يقع المجلد بجوار `managed-settings.json` في مجلد النظام (`/Library/Application Support/ClaudeCode/` على macOS، و`/etc/claude-code/` على Linux، و`C:\Program Files\ClaudeCode\` على Windows):

```
/etc/claude-code/managed-settings.d/
  00-org-defaults.json
  10-team-policies.json
  20-project-overrides.json
```

### الإعدادات المُدارة المتاحة

| الإعداد | الوصف |
|---------|-------|
| `permissions.disableBypassPermissionsMode` | اضبطه على `"disable"` لمنع المستخدمين من تفعيل تجاوز الأذونات |
| `availableModels` | تقييد النماذج التي يمكن للمستخدمين اختيارها |
| `enforceAvailableModels` | (v2.1.175) عندما يكون `true`، تقيد قائمة السماح `availableModels` *أيضاً* النموذج **الافتراضي** — إذا لم يكن الافتراضي المضبوط في القائمة، يتراجع Claude Code إلى أول نموذج مسموح به. لم يعد بإمكان إعدادات المستخدم والمشروع توسيع قائمة `availableModels` مُدارة. |
| `allowedChannelPlugins` | التحكم في إضافات القنوات المسموح بها |
| `autoMode.environment` | تكوين البنية التحتية الموثوقة للوضع التلقائي |
| `workflowSizeGuideline` | (v2.1.219) تعيين [إرشاد حجم سير العمل الديناميكي](#سير-العمل-الديناميكي) الاستشاري. قابل للقراءة من أي ملف إعدادات، وليس الإعدادات المُدارة فقط؛ وبينما يضبطه أحدها، يُخفى صف **Dynamic workflow size** من `/config` |
| `wslInheritsWindowsSettings` | Windows/WSL فقط (v2.1.118+): عندما يكون `true`، يرث Claude Code الذي يعمل داخل WSL الإعدادات المُدارة من مضيف Windows، بحيث تنطبق سياسات المؤسسة المنشورة عبر Registry/MDM بشكل موحد عبر صدفات Windows وWSL |
| `parentSettingsBehavior` | (v2.1.133+، فئة المسؤول) يتحكم في كيفية دمج `managedSettings` الخاص بـ SDK مع إعدادات العملية الأب. يحافظ `"first-wins"` على الأولوية الحالية (الإعداد الأسبق يفوز عند التعارض)؛ بينما يقوم `"merge"` بدمج القيم بعمق. |
| سياسات مخصصة | سياسات أذونات وأدوات خاصة بالمؤسسة |

### مثال: macOS Plist

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>permissions</key>
  <dict>
    <key>disableBypassPermissionsMode</key>
    <string>disable</string>
  </dict>
  <key>availableModels</key>
  <array>
    <string>claude-sonnet-4-6</string>
    <string>claude-haiku-4-5</string>
  </array>
</dict>
</plist>
```

---

## التكوين والإعدادات

### مواقع ملفات التكوين

1. **إعدادات المستخدم**: `~/.claude/settings.json`
2. **إعدادات المشروع**: `.claude/settings.json` (مُلتزم به في git)
3. **إعدادات المشروع المحلية**: `.claude/settings.local.json` (غير مُلتزم به في git)
4. **الإعدادات المُدارة**: `managed-settings.json` في مجلد النظام (راجع [الإعدادات المُدارة](#الإعدادات-المُدارة-للمؤسسات))

### مثال تكوين كامل

**تكوين الميزات المتقدمة الأساسية** (`.claude/settings.json`):

```json
{
  "permissions": {
    "defaultMode": "manual"
  },
  "hooks": {
    "PreToolUse": [
      { "matcher": "Edit", "hooks": [{ "type": "command", "command": "~/.claude/hooks/eslint-fix.sh" }] }
    ],
    "PostToolUse": [
      { "matcher": "Write", "hooks": [{ "type": "command", "command": "~/.claude/hooks/security-scan.sh" }] }
    ]
  }
}
```

تتلقى سكربتات الخطافات مدخلات الأداة بصيغة JSON عبر stdin (مثل `tool_input.file_path`)؛ ولا يوجد استبدال `${file_path}`. وخوادم MCP ليست مفتاح إعدادات — عرّفها في `.mcp.json` في جذر المشروع:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": { "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}" }
    }
  }
}
```

**مثال تكوين موسّع:**

```json
{
  "permissions": {
    "defaultMode": "manual",
    "allow": ["Bash(git log:*)", "Read"],
    "deny": ["Bash(rm -rf:*)"]
  },

  "hooks": {
    "PreToolUse": [{ "matcher": "Edit", "hooks": [{ "type": "command", "command": "~/.claude/hooks/eslint-fix.sh" }] }],
    "PostToolUse": [{ "matcher": "Write", "hooks": [{ "type": "command", "command": "~/.claude/hooks/security-scan.sh" }] }],
    "Stop": [{ "hooks": [{ "type": "command", "command": "~/.claude/hooks/notify.sh" }] }]
  }
}
```

يوضع خادم GitHub MCP لهذا الإعداد في `.mcp.json`، كما هو موضح أعلاه.

### إعدادات إضافية لكل مستخدم

توضع هذه المفاتيح في `~/.claude/settings.json` (أو `.claude/settings.json` للمشروع) وتتحكم في السلوك التفاعلي للمستخدم الفرد:

| الإعداد | الوصف |
|---------|-------|
| `askUserQuestionTimeout` | المتابعة التلقائية لمربع حوار `AskUserQuestion` لم يُجب عليه بعد فترة خمول. اعتباراً من **v2.1.200** لم تعد مربعات الحوار تتابع تلقائياً افتراضياً — اضبط هذا لإعادة الاشتراك في المتابعة التلقائية المؤقتة. |
| `enableArtifact` | تفعيل/تعطيل أداة Artifact لكل مستخدم (v2.1.196). |
| `crossSessionInbound` | (v2.1.224) كيفية التعامل مع [الرسائل الواردة عبر الجلسات](#المراسلة-عبر-الجلسات) — `"accept"` أو `"hold"` أو `"refuse"`. تنطبق قيم المشروع والقيم المحلية فقط عندما تكون *أكثر صرامة* على سلّم `accept < hold < refuse`. ظاهر في `/config` باسم "Messages from your other sessions" منذ v2.1.232. |
| `dialogExpiry` | (v2.1.224) مدة بقاء مربع الحوار غير المجاب عليه مفتوحاً. الافتراضي `"5m"`؛ يقبل `"60s"` أو `"5m"` أو `"10m"` أو `"never"`. يتجاوزه `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`. ظاهر في `/config` باسم "Dialog expiry" منذ v2.1.232. |
| `modelPicker` | (v2.1.243) اختيار النماذج التي يسردها منتقي `/model`، بترتيبك الخاص وبتسمياتك الخاصة. أحد الإعدادات القليلة التي **تستبدل بدلاً من أن تدمج** عبر طبقات الإعدادات — تفوز قيمة النطاق الأقرب بالكامل. |
| `promptCacheTtl` | (v2.1.243) اختيار عمر ذاكرة التخزين المؤقت للمطالبات للمحادثة الرئيسية. |
| `subagentPromptCacheTtl` | (v2.1.243) الاختيار نفسه للوكلاء الفرعيين والطلبات الأخرى خارج المحادثة الرئيسية. |
| `modelPricing` | (v2.1.243) **إعداد مُدار.** يزود بالأسعار المتعاقد عليها لمؤسستك بحيث يبلغ `/cost` وشريط الحالة والقياس عن بُعد عن تلك الأسعار بدلاً من السعر المعلن. |
| `keybindingFlavor` | **متوقف منذ v2.1.261 وليس له تأثير.** تتبع مفاتيح تحرير الكلمات في المطالبة دائماً أعراف readline، كما يفعل Bash: يحذف `Ctrl+W` للخلف حتى المسافة البيضاء، ويتوقف `Alt+F` و`Alt+D` عند نهاية الكلمة، وتفصل علامات الترقيم بين الكلمات. لا يزال Claude Code يقبل المفتاح، لذا يظل ملف الإعدادات الذي يضبطه صالحاً. (في v2.1.238–v2.1.260 كان يختار بين `"classic"` و`"readline"`.) |
| `spellcheck` | (v2.1.235) يضع خطاً تحت الكلمات التي بها أخطاء إملائية في إدخال المطالبة باستخدام أي من `aspell` أو `hunspell` أو `ispell` الموجود على `PATH`، وتُجرّب بهذا الترتيب. قيمته كائن — `{"enabled": true, "language": "en_GB"}` — ومعطل افتراضياً. **يُقرأ من إعدادات المستخدم وخيار `--settings` والإعدادات المُدارة فقط**: تُتجاهل كتلة `spellcheck` في `.claude/settings.json` أو `.claude/settings.local.json` للمشروع. |
| `bashOutputMaxChars` | (v2.1.261) عدد الأحرف من مخرجات أمر Bash أو PowerShell **الناجح** التي يتلقاها Claude مضمنةً، حتى 128K. بعد الحد يحفظ Claude Code المخرجات في ملف ويحصل Claude على معاينة قصيرة بالإضافة إلى المسار. ضبطه يجعل Claude Code يتجاهل `BASH_MAX_OUTPUT_LENGTH`. |
| `taskOutputMaxChars` | (v2.1.261) **استُبدل في v2.1.278 وليس له تأثير.** كان يحدد عدد الأحرف من مخرجات **المهمة الخلفية** التي يتلقاها Claude مضمنةً عند قراءتها بأداة `TaskOutput`. أزال v2.1.278 أداة `TaskOutput` — يقرأ Claude الآن ملف مخرجات المهمة الخلفية باستخدام `Read` — لذا فإن هذا المفتاح و`TASK_MAX_OUTPUT_LENGTH` كلاهما غير فعالين. لا يزال Claude Code يقبل المفتاح، لذا يظل ملف الإعدادات الذي يضبطه صالحاً. |
| `maxEffortLevel` | (v2.1.267) يحدد سقفاً لمستوى الجهد الذي يمكن لـ Claude Code استخدامه، على كل مزود بما في ذلك Bedrock وVertex وFoundry. اضبطه على المستوى الأعلى أو لكل نموذج تحت `modelSettings`. لا يزال بإمكان المستخدمين اختيار مستوى أقل. |
| `bashEditDiffEnabled` | (v2.1.269) تتضمن نتائج أداة Bash فرقاً (diff) للملفات التي غيرها الأمر. |
| `syncClaudeAiSkills` / `syncClaudeAiPlugins` | (v2.1.275) اضبط أياً منهما على `false` لإلغاء الاشتراك في مزامنة المهارات أو الإضافات التي فعّلتها على حسابك في claude.ai إلى جلسات الطرفية. |

### النماذج الاحتياطية (`fallbackModel`)

يتيح لك إعداد `fallbackModel` تكوين **ما يصل إلى ثلاثة** نماذج احتياطية، تُجرّب بالترتيب، عندما يكون النموذج الأساسي مثقلاً بالحمل أو غير متاح.

```json
{
  "fallbackModel": ["claude-opus-4-8", "claude-sonnet-4-6", "claude-haiku-4-5"]
}
```

اعتباراً من **v2.1.166** ينطبق خيار `--fallback-model` أيضاً على الجلسات التفاعلية (وليس غير التفاعلية فقط). عند التراجع، يعيد Claude Code محاولة خطأ غير متوقع غير قابل لإعادة المحاولة مرة واحدة؛ أما أخطاء المصادقة وحد المعدل وحجم الطلب والنقل فلا تزال تفشل فوراً.

### متغيرات البيئة

تجاوز التكوين باستخدام متغيرات البيئة:

```bash
# Model selection
export ANTHROPIC_MODEL=claude-opus-4-8
export ANTHROPIC_DEFAULT_MODEL=claude-opus-4-8   # (v2.1.236) Model new sessions start on. Unlike ANTHROPIC_MODEL, a /model pick still overrides it — and that pick persists across restarts
export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4-8
export ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-6
export ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-4-5

# API configuration
export ANTHROPIC_API_KEY=sk-ant-...

# Thinking configuration
export MAX_THINKING_TOKENS=16000
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is high on Opus 5 and Opus 4.8 (supported on Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6)

# Feature toggles
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1    # Disable auto memory (no auto memory files are created or loaded)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
export CLAUDE_CODE_DISABLE_CRON=1
export CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=true
export CLAUDE_CODE_DISABLE_TERMINAL_TITLE=true
export CLAUDE_CODE_DISABLE_1M_CONTEXT=true
export CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=true
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
export CLAUDE_CODE_ENABLE_TASKS=0          # Task tools are the default; 0 reverts to the legacy TodoWrite tool
export CLAUDE_CODE_SIMPLE=true              # Set by --bare flag

# MCP configuration
export MAX_MCP_OUTPUT_TOKENS=50000
export ENABLE_TOOL_SEARCH=true

# Prompt caching
export ENABLE_PROMPT_CACHING_1H=1      # Request 1-hour cache TTL for all requests (default: 1h for the main conversation on a subscription, 5 min on API key / cloud providers)

# Task management
export CLAUDE_CODE_TASK_LIST_ID=my-project-tasks

# Agent teams (experimental)
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1

# Subagent and plugin configuration
export CLAUDE_CODE_SUBAGENT_MODEL=sonnet
export CLAUDE_CODE_PLUGIN_SEED_DIR=./my-plugins
export CLAUDE_CODE_NEW_INIT=1

# Subprocess and streaming
export CLAUDE_CODE_SUBPROCESS_ENV_SCRUB="SECRET_KEY,DB_PASSWORD"
export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80
export CLAUDE_STREAM_IDLE_TIMEOUT_MS=30000
export ANTHROPIC_CUSTOM_MODEL_OPTION=my-custom-model
export SLASH_COMMAND_TOOL_CHAR_BUDGET=50000

# Output and package manager (v2.1.129+)
export CLAUDE_CODE_FORCE_SYNC_OUTPUT=1                      # Force synchronous output for terminals where auto-detect misses (Emacs eat, etc.)
export CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1            # Enable background upgrades for Homebrew/WinGet installs
export CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1         # Opt in to /v1/models gateway discovery when ANTHROPIC_BASE_URL is set

# Windows PowerShell tool (v2.1.143+) — default-on for Bedrock/Vertex/Foundry on Windows
export CLAUDE_CODE_USE_POWERSHELL_TOOL=0                    # Disable the PowerShell tool entirely
export CLAUDE_CODE_POWERSHELL_RESPECT_EXECUTION_POLICY=1    # Honor system ExecutionPolicy instead of `-ExecutionPolicy Bypass`

# Workload identity federation (v2.1.141+)
export ANTHROPIC_WORKSPACE_ID=ws_abc123                     # Scope the federated token to a specific workspace when the rule covers multiple

# Stop hook safety cap (v2.1.143+)
export CLAUDE_CODE_STOP_HOOK_BLOCK_CAP=8                    # Max consecutive Stop-hook blocks before the session ends with a warning. Set 0 to disable the cap.

# Session-wide spawn caps (v2.1.212)
export CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION=200         # Cap on WebSearch tool calls per session, to stop runaway search loops. Default 200.
export CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR=100       # (v2.1.290) Refill rate for that budget, in calls/hour. Default 100 interactive, 0 (no refill) with -p.

# Accessibility (v2.1.208)
export CLAUDE_AX_SCREEN_READER=1                            # Enable plain-text screen reader rendering mode. Same effect as --ax-screen-reader or "axScreenReader": true in user or managed settings (ignored in project/local settings since v2.1.305).

# Newer variables (v2.1.221–v2.1.234) — changelog-sourced; the CLI reference has no env-var section
export CLAUDE_CODE_ENABLE_TODO_TOOLS=1                      # (v2.1.233) Restore the todo/task-tracking tools (TaskCreate/Get/Update/List, TodoWrite), which are available by default only on Claude 3.x models, Opus 4 through 4.7, Sonnet 4 through 4.6, and Haiku 4.5 (v2.1.268)
export CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS=900000             # (v2.1.233) WebFetch URL cache TTL. Default 15 minutes.
export CLAUDE_CODE_TOOL_MEMORY_LIMIT=2G                     # (v2.1.233, Linux) Opt-in memory cgroup applied to Bash commands
export ANTHROPIC_BEDROCK_REGION_PREFIX=us                   # (v2.1.224) Prefer a specific Bedrock cross-region inference profile
export CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT=1  # (v2.1.223) Restore pre-v2.1.223 auto-compact behavior on unrecognized model IDs
export CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS=0             # (v2.1.229) Disable prefix staggering on dynamic-workflow fan-out
export CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS=300000            # (v2.1.224) Overrides the dialogExpiry setting
export CLAUDE_CODE_PROJECT_DIR_NAME=my-app                  # (v2.1.234) Short name for the per-project transcript directory, for hosts that give each session its own config directory
export CLAUDE_CODE_GOAL_CHECKIN_MINUTES=30                  # (v2.1.234) Minutes a background task may stall before Claude checks in while a /goal is active. Set 0 to disable check-ins.

# Newer variables (v2.1.268-v2.1.278) - changelog-sourced
export CLAUDE_CODE_MCP_STARTUP_WAIT_MS=5000                 # (v2.1.274) How long the first non-interactive turn waits for MCP servers that are still connecting. 0 = do not wait, except for servers named by --allowedTools or an mcp_tool hook (still up to 2s, v2.1.284+).
export CLAUDE_CODE_WEBFETCH_DEADLINE_MS=300000              # (v2.1.268) Overrides WebFetch's new 300-second deadline. 0 disables the deadline.
export CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS=32        # (v2.1.269) Raises the Workflow tool's per-run concurrent agent limit. Accepts 1-256.
export CLAUDE_CODE_AUTO_MODE_SERVER=0                       # (v2.1.278; direct Anthropic API since v2.1.281) Opt out of server-side auto-mode classifier review

# Newer variables (v2.1.299-v2.1.300)
export CLAUDE_CODE_DISABLE_FILE_MENTIONS=1                  # (v2.1.299) Don't expand @ file/directory mentions; Claude gets the paths and reads them with its file tools. Ignored in project/local settings.
export CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS=200000           # (v2.1.299, needs v2.1.290+) Context size at which idle compaction applies. Default 200000, minimum 100000. "idleCompaction": false turns it off.
export CLAUDE_CODE_GZIP_REQUEST_BODIES=0                    # (v2.1.300) Turn off gzip of large request bodies to api.anthropic.com (use if a TLS-inspecting proxy mishandles them).
export CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS=0                 # (v2.1.300) Edit artifact files with file tools, then publish as a separate step, instead of in-publish edits.

# Newer variables (v2.1.301-v2.1.302)
export CLAUDE_CODE_AUTO_MODE_MODEL=claude-sonnet-4-6  # client-side auto mode classifier model (v2.1.302); ignored for Opus 5, Sonnet 5.5, Opus 5.5 or a model your policy excludes; works in managed settings for Claude Desktop sessions on third-party providers since v2.1.323 (takes effect once Claude Desktop includes that version)
export CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS=3600000  # stop waiting on far-off usage-limit resets (v2.1.301)

# Newer variables (v2.1.304-v2.1.310) — set in the launching shell
export CLAUDE_CODE_AUTO_COMPACT_WINDOW=200k                 # (v2.1.304) Auto-compact window, 100000-1000000 tokens; k/M suffixes need v2.1.304+, a bare number is read as tokens
export CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1        # (v2.1.304) Turn off the recursive-rm prompt for mounted drives such as /Volumes/USB or /mnt/c; ignored in a settings env block
export CLAUDE_CODE_WARN_DISK_FREE_GIB=10                    # (v2.1.304) Warn Claude when free disk space on the working directory's filesystem drops below N GiB
export CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND=1            # (v2.1.304) Make Claude wait for an MCP task's result in an interactive session
export CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS=600000  # (v2.1.305) With CLAUDE_CODE_RETRY_WATCHDOG, re-check a usage limit this often (60000-10800000 ms) so a lifted limit resumes early
export CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1        # (v2.1.309) Let `claude ultrareview` run in an untrusted folder it can't ask about (CI); only where you trust the checkout
```

> **v2.1.223 — توسيع `CLAUDE_CODE_DISABLE_1M_CONTEXT`**: يضبط المتغير الآن **كل** نموذج Claude يمتلك نافذة أصلية بحجم 1M رمز نزولاً إلى 200K عبر الضغط التلقائي، بدلاً من قائمة ثابتة من معرّفات النماذج فقط.

> **v2.1.108**: `ENABLE_PROMPT_CACHING_1H=1` — طلب مدة بقاء (TTL) ساعة واحدة لذاكرة التخزين المؤقت للمطالبات للمحادثة الرئيسية والطلبات الأخرى. بدونها، تحصل المحادثة الرئيسية على ساعة واحدة في اشتراك Claude ضمن استخدام الخطة و5 دقائق على مفتاح API أو رصيد الاستخدام أو مزود سحابي؛ ويفرض `FORCE_PROMPT_CACHING_5M=1` مدة 5 دقائق. (يصلح v2.1.129 تراجعاً حيث كان يتم خفض TTL لمدة ساعة صامتاً إلى 5 دقائق.)

> **v2.1.129**: يفرض `CLAUDE_CODE_FORCE_SYNC_OUTPUT=1` الإخراج المتزامن للطرفيات التي يفشل فيها الاكتشاف التلقائي للقدرات (مثل Emacs `eat`). ويمكّن `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1` الترقيات الخلفية في تثبيتات Homebrew/WinGet، والتي لا تتحدث تلقائياً بخلاف ذلك.

### أوامر إدارة التكوين

```
User: /config
[Opens interactive configuration menu]
```

يوفر أمر `/config` قائمة تفاعلية لتبديل إعدادات مثل:
- تشغيل/إيقاف التفكير الموسّع
- المخرجات التفصيلية
- وضع الأذونات
- اختيار النموذج
- حجم سير العمل الديناميكي (v2.1.219) — مخفي عند تعيين `workflowSizeGuideline` في ملف إعدادات، راجع [سير العمل الديناميكي](#سير-العمل-الديناميكي)
- الضغط عند الخمول (Idle compaction - v2.1.302)

في القائمة التفاعلية، اضغط Enter أو Space لتغيير الإعداد المحدد، وEsc للحفظ والإغلاق (v2.1.183+).

يمكنك أيضاً ضبط إعداد مباشرة من المطالبة دون فتح القائمة:

```bash
/config thinking=false      # set a single setting inline (v2.1.181+)
/config --help              # list available shorthand keys (v2.1.183+)
```

تعمل صيغة الاختصار `key=value` في الجلسات التفاعلية، ومع `-p`، وفي التحكم عن بُعد.

### التكوين لكل مشروع

أنشئ `.claude/settings.json` في مشروعك:

```json
{
  "hooks": {
    "PreToolUse": [{ "matcher": "Bash", "hooks": [{ "type": "command", "command": "npm test && npm run lint" }] }]
  },
  "permissions": {
    "defaultMode": "manual"
  }
}
```

ضع خوادم MCP الخاصة بالمشروع في `.mcp.json` في جذر المشروع:

```json
{
  "mcpServers": {
    "project-db": {
      "command": "mcp-postgres",
      "env": {
        "DATABASE_URL": "${PROJECT_DB_URL}"
      }
    }
  }
}
```

استخدم مستخدم قاعدة بيانات للقراءة فقط لـ `PROJECT_DB_URL`؛ راجع إعداد القراءة فقط في [MCP ← مثال قاعدة البيانات](../05-mcp/README.md).

---

## الثقة ونطاق الأذونات

> **مصدره سجل التغييرات (v2.1.222، v2.1.232)**: تأتي هذه التشديدات من سجل التغييرات؛
> ولا يفصلها مرجع الإعدادات بعد.

موضوع متكرر في الإصدارات الأخيرة: لم يعد بإمكان مستودع استنسخته توسيع الإعدادات الحساسة أمنياً. ستة تغييرات يجب معرفتها.

**تحتاج المستودعات المتداخلة إلى تأكيد ثقة خاص بها (v2.1.232).** لم يعد مستودع git داخل مجلد أب موثوق يرث تلك الثقة. إذا وثقت في `~/work/monorepo` وكان يحتوي على وحدة فرعية (submodule)، فسيُطلب منك الوثوق في الوحدة الفرعية بشكل منفصل في المرة الأولى التي يعمل فيها Claude Code داخلها.

**`sandbox.ripgrep` لنطاق المستخدم فقط (v2.1.232).** الإعداد الذي يسمي ثنائي ripgrep الذي يستخدمه وضع الحماية يُحترم فقط من إعدادات المستخدم أو الإعدادات المُدارة أو `--settings`. لم يعد بإمكان إعدادات المشروع توجيه وضع الحماية إلى ثنائي مختلف.

**البدء التلقائي للتحكم عن بُعد لنطاق المستخدم فقط (v2.1.222).** لا يمكن للإعدادات المحلية للمستودع تفعيل البدء التلقائي للتحكم عن بُعد؛ ولا يمكن تشغيله إلا على نطاق المستخدم عبر `/config`.

**أسواق `--add-dir` تحتاج إلى ثقة ذلك المجلد (v2.1.319).** تسجل المجلدات المضافة باستخدام `--add-dir` أسواق الإضافات فقط بمجرد قبول مربع حوار الثقة الخاص بذلك المجلد.

**يبقى فحص الوضع التلقائي من جانب الخادم متوقفاً (v2.1.319).** لم يعد بإمكان ملفات إعدادات المشروع أو الإضافة إعادة تشغيل فحص الوضع التلقائي من جانب الخادم بمجرد إيقافه خارج المشروع.

**`CLAUDE_CODE_PROXY_RESOLVES_HOSTS` للبيئة فقط في الشبكات المُدارة (v2.1.319).** لم يعد بإمكان ملفات الإعدادات تعيين `CLAUDE_CODE_PROXY_RESOLVES_HOSTS` حيث يدير المضيف الشبكة — اضبطه في بيئة العملية.

النمط الذي يجب استيعابه: إذا كان الإعداد سيسمح لملف مُلتزم به في المستودع بتوسيع ما يُسمح لـ Claude Code بفعله على جهازك، فافترض أنه أصبح لنطاق المستخدم فقط الآن.

---

## فرق الوكلاء (Agent Teams)

فرق الوكلاء ميزة تجريبية تمكّن عدة نسخ من Claude Code من التعاون في مهمة واحدة. وهي معطلة افتراضياً.

### تفعيل فرق الوكلاء

فعّلها عبر متغير بيئة أو الإعدادات:

```bash
# Environment variable
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

أو أضفها إلى ملف إعدادات JSON:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### كيف تعمل فرق الوكلاء

- ينسّق **قائد الفريق (team lead)** المهمة الإجمالية ويفوض المهام الفرعية إلى الزملاء
- يعمل **الزملاء (teammates)** بشكل مستقل، ولكل منهم نافذة سياق خاصة به
- تمكّن **قائمة مهام مشتركة** التنسيق الذاتي بين أعضاء الفريق
- استخدم تعريفات الوكلاء الفرعيين (`.claude/agents/` أو خيار `--agents`) لتحديد أدوار الزملاء وتخصصاتهم

### أوضاع العرض

تدعم فرق الوكلاء وضعين للعرض، يُضبطان بخيار `--teammate-mode`:

| الوضع | الوصف |
|-------|-------|
| `in-process` (الافتراضي) | يعمل الزملاء داخل عملية الطرفية نفسها |
| `tmux` | يحصل كل زميل على جزء مقسم مخصص (يتطلب tmux أو iTerm2) |
| `auto` | يختار تلقائياً أفضل وضع عرض |

```bash
# Use tmux split panes for teammate display
claude --teammate-mode tmux

# Explicitly use in-process mode
claude --teammate-mode in-process
```

### حالات الاستخدام

- مهام إعادة الهيكلة الكبيرة حيث يتولى زملاء مختلفون وحدات مختلفة
- مراجعة الكود والتنفيذ المتوازيان
- التغييرات المنسقة متعددة الملفات عبر قاعدة كود

> **ملاحظة**: فرق الوكلاء ميزة تجريبية وقد تتغير في الإصدارات المستقبلية. راجع [code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams) للمرجع الكامل.

---

## أفضل الممارسات

### وضع التخطيط
- ✅ استخدمه للمهام المعقدة متعددة الخطوات
- ✅ راجع الخطط قبل الموافقة عليها
- ✅ عدّل الخطط عند الحاجة
- ❌ لا تستخدمه للمهام البسيطة

### التفكير الموسّع
- ✅ استخدمه للقرارات المعمارية
- ✅ استخدمه لحل المشكلات المعقدة
- ✅ راجع عملية التفكير
- ❌ لا تستخدمه للاستفسارات البسيطة

### المهام الخلفية
- ✅ استخدمها للعمليات طويلة الأمد
- ✅ راقب تقدم المهام
- ✅ تعامل مع إخفاقات المهام بلطف
- ❌ لا تبدأ عدداً كبيراً جداً من المهام المتزامنة

### الأذونات
- ✅ استخدم `plan` لمراجعة الكود (قراءة فقط)
- ✅ استخدم `default` للتطوير التفاعلي
- ✅ استخدم `acceptEdits` لسير عمل الأتمتة
- ✅ استخدم `auto` للعمل المستقل مع حواجز الأمان
- ❌ لا تستخدم `bypassPermissions` ما لم يكن ذلك ضرورياً للغاية

### الجلسات
- ✅ استخدم جلسات منفصلة للمهام المختلفة
- ✅ احفظ حالات الجلسات المهمة
- ✅ نظّف الجلسات القديمة
- ❌ لا تخلط أعمالاً غير مرتبطة في جلسة واحدة

---

## موارد إضافية

لمزيد من المعلومات حول Claude Code والميزات ذات الصلة:

- [التوثيق الرسمي للوضع التفاعلي](https://code.claude.com/docs/en/interactive-mode)
- [التوثيق الرسمي للوضع غير التفاعلي](https://code.claude.com/docs/en/headless)
- [مرجع CLI](https://code.claude.com/docs/en/cli-reference)
- [دليل نقاط الحفظ](../08-checkpoints/) - إدارة الجلسات والترجيع
- [أوامر Slash](../01-slash-commands/) - مرجع الأوامر
- [دليل الذاكرة](../02-memory/) - السياق الدائم
- [دليل المهارات](../03-skills/) - القدرات المستقلة
- [دليل الوكلاء الفرعيين](../04-subagents/) - تنفيذ المهام المفوضة
- [دليل MCP](../05-mcp/) - الوصول إلى البيانات الخارجية
- [دليل الخطافات](../06-hooks/) - الأتمتة المعتمدة على الأحداث
- [دليل الإضافات](../07-plugins/) - حزم التوسعات المجمعة
- [التوثيق الرسمي للمهام المجدولة](https://code.claude.com/docs/en/scheduled-tasks)
- [التوثيق الرسمي للتكامل مع Chrome](https://code.claude.com/docs/en/chrome)
- [التوثيق الرسمي للتحكم عن بُعد](https://code.claude.com/docs/en/remote-control)
- [التوثيق الرسمي لاختصارات لوحة المفاتيح](https://code.claude.com/docs/en/keybindings)
- [التوثيق الرسمي لتطبيق سطح المكتب](https://code.claude.com/docs/en/desktop)
- [التوثيق الرسمي لفرق الوكلاء](https://code.claude.com/docs/en/agent-teams)

---

**آخر تحديث**: 14 نوفمبر 2026
**إصدار Claude Code**: 2.1.325
**المصادر**:
- https://code.claude.com/docs/en/permission-modes#turn-off-the-critical-path-removal-prompt-in-bypasspermissions-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.314
- https://code.claude.com/docs/en/desktop#run-a-session-in-its-own-worktree
- https://code.claude.com/docs/en/settings-reference#worktree-sparsepaths
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-312
- https://code.claude.com/docs/en/auto-mode-config#override-the-block-and-allow-rules
- https://code.claude.com/docs/en/changelog#2-1-314
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/claude-code-on-the-web#continue-a-cloud-session-in-your-terminal
- https://code.claude.com/docs/en/output-styles
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/workflows#set-a-size-guideline
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/auto-mode-classifier-billing
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/sandboxing
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/cli-reference
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/permission-modes
- https://code.claude.com/docs/en/settings.md
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/whats-new/2026-w34
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/keybindings#modifiers
- https://code.claude.com/docs/en/model-config#extended-thinking
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/permission-modes#critical-paths
- https://code.claude.com/docs/en/settings-reference#ultracode
- https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in
- https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/tools-reference
- https://code.claude.com/docs/en/chrome
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.290
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/settings-reference#sandbox-enabled
- https://code.claude.com/docs/en/prompt-caching
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/monitoring-usage
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/managed-settings
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/fullscreen
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://code.claude.com/docs/en/permission-modes#which-mode-a-non-interactive-run-starts-in
- https://code.claude.com/docs/en/permission-modes#choose-the-classifier-model
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/permission-modes#critical-path-removals-in-each-permission-mode
- https://code.claude.com/docs/en/permission-modes#the-mounted-drive-prompt
- https://code.claude.com/docs/en/permission-modes#time-limits-and-denials-in-auto-and-bypasspermissions-modes
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/settings-reference#axscreenreader
- https://code.claude.com/docs/en/routines#where-the-name-routines-still-appears
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/desktop#monitor-pull-request-status
- https://code.claude.com/docs/en/changelog#2-1-281
- https://code.claude.com/docs/en/mcp#example-query-your-postgresql-database
- https://code.claude.com/docs/en/routines#permission-prompts-during-a-run
- https://code.claude.com/docs/en/changelog#2-1-310
- https://code.claude.com/docs/en/tools-reference#monitor-tool
- https://code.claude.com/docs/en/monitoring-usage#safety-event
- https://code.claude.com/docs/en/monitoring-usage#standard-attributes
- https://code.claude.com/docs/en/monitoring-usage#tool-decision-event
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/sessions#the-resume-this-conversation-dialog
- https://code.claude.com/docs/en/worktrees#clean-up-worktrees
- https://code.claude.com/docs/en/sandboxing#run-commands-outside-the-sandbox-with-excludedcommands
- https://code.claude.com/docs/en/settings-reference#sandbox-allownestedusernamespaces
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/model-config#values-and-warnings-for-claude_code_auto_compact_window
- https://code.claude.com/docs/en/auto-mode-config#generate-environment-entries-with-auto-mode-setup
- https://code.claude.com/docs/en/remote-control#requirements
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/scheduled-tasks#seven-day-expiry
- https://code.claude.com/docs/en/scheduled-tasks#jitter
- https://code.claude.com/docs/en/scheduled-tasks#limitations
- https://code.claude.com/docs/en/model-config#subagents-switch-or-fail-without-asking
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/tools-reference#time-limit-for-background-commands
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/errors#not-carried-over-to-the-sessions-remote-control-starts
- https://code.claude.com/docs/en/changelog#2-1-317
- https://code.claude.com/docs/en/permissions#what-runs-before-you-trust-a-folder
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/tools-reference#bash-rules-that-deny-or-prompt-for-websocket-watches
- https://code.claude.com/docs/en/tools-reference#addresses-and-hosts-denied-to-websocket-watches
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/settings-reference#sandbox-autoallowbashifsandboxed
- https://code.claude.com/docs/en/sandboxing#auto-allow-mode
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/interactive-mode#prompt-suggestions
- https://code.claude.com/docs/en/vs-code#use-or-turn-off-suggested-prompts
- https://code.claude.com/docs/en/settings-reference#promptsuggestionenabled
- https://code.claude.com/docs/en/remote-control#what-connected-devices-see
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
