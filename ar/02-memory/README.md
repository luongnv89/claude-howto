<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# دليل الذاكرة (Memory Guide)

تمكّن الذاكرة Claude من الاحتفاظ بالسياق عبر الجلسات والمحادثات. وهي موجودة في شكلين: التوليف التلقائي في claude.ai، وملفات `CLAUDE.md` القائمة على نظام الملفات في Claude Code.

## نظرة عامة

توفر الذاكرة في Claude Code سياقاً دائماً يستمر عبر جلسات ومحادثات متعددة. على عكس نوافذ السياق المؤقتة، تتيح لك ملفات الذاكرة:

- مشاركة معايير المشروع عبر فريقك
- تخزين تفضيلات التطوير الشخصية
- الحفاظ على قواعد وتكوينات خاصة بكل مجلد
- استيراد التوثيق الخارجي
- التحكم في إصدارات الذاكرة كجزء من مشروعك

يعمل نظام الذاكرة على مستويات متعددة، بدءاً من التفضيلات الشخصية العامة وصولاً إلى المجلدات الفرعية المحددة، مما يتيح تحكماً دقيقاً فيما يتذكره Claude وكيفية تطبيقه لتلك المعرفة.

## مرجع أوامر الذاكرة السريع

| الأمر | الغرض | الاستخدام | متى يُستخدم |
|-------|-------|-----------|-------------|
| `/init` | تهيئة ذاكرة المشروع | `/init` | بدء مشروع جديد، إعداد `CLAUDE.md` لأول مرة |
| `/memory` | تعديل ملفات الذاكرة في المحرر | `/memory` | التحديثات الشاملة، إعادة التنظيم، مراجعة المحتوى |
| بادئة `#` | ~~إضافة سريعة لسطر ذاكرة واحد~~ **متوقفة** | — | استخدم `/memory` أو اطلب ذلك حوارياً بدلاً من ذلك |
| `@path/to/file` | استيراد محتوى خارجي | `@README.md` أو `@docs/api.md` | الإشارة إلى التوثيق الموجود داخل `CLAUDE.md` |

## البدء السريع: تهيئة الذاكرة

### الأمر `/init`

يعد الأمر `/init` أسرع طريقة لإعداد ذاكرة المشروع في Claude Code. فهو يهيئ ملف `CLAUDE.md` بتوثيق تأسيسي للمشروع.

**الاستخدام:**

```bash
/init
```

**ما يفعله:**

- ينشئ ملف `CLAUDE.md` جديداً في مشروعك (عادةً في `./CLAUDE.md` أو `./.claude/CLAUDE.md`)
- يرسي تقاليد وإرشادات المشروع
- يهيئ الأساس لاستمرار السياق عبر الجلسات
- يوفر بنية قالب لتوثيق معايير مشروعك

**الوضع التفاعلي المحسّن:** اضبط `CLAUDE_CODE_NEW_INIT=1` لتفعيل تدفق تفاعلي متعدد المراحل يرشدك خلال إعداد المشروع خطوة بخطوة:

```bash
CLAUDE_CODE_NEW_INIT=1 claude
/init
```

**متى تستخدم `/init`:**

- عند بدء مشروع جديد مع Claude Code
- عند وضع معايير وتقاليد البرمجة للفريق
- عند إنشاء توثيق حول بنية قاعدة الكود الخاصة بك
- عند إعداد التسلسل الهرمي للذاكرة للتطوير التعاوني

**مثال على سير العمل:**

```markdown
# In your project directory
/init

# Claude creates CLAUDE.md with structure like:
# Project Configuration
## Project Overview
- Name: Your Project
- Tech Stack: [Your technologies]
- Team Size: [Number of developers]

## Development Standards
- Code style preferences
- Testing requirements
- Git workflow conventions
```

### التحديثات السريعة للذاكرة

> **ملاحظة**: تم إيقاف اختصار `#` للذاكرة السريعة المضمنة. استخدم `/memory` لتعديل ملفات الذاكرة مباشرة، أو اطلب من Claude حوارياً أن يتذكر شيئاً (مثل: "تذكر أننا نستخدم دائماً TypeScript strict mode").

الطرق الموصى بها لإضافة معلومات إلى الذاكرة هي:

**الخيار 1: استخدام أمر `/memory`**

```bash
/memory
```

يفتح ملفات الذاكرة في محرر النظام الخاص بك للتعديل المباشر.

**الخيار 2: الطلب حوارياً**

```
Remember that we always use TypeScript strict mode in this project.
Please add to memory: prefer async/await over promise chains.
```

الطلب من Claude أن يتذكر شيئاً يحفظه في الذاكرة التلقائية (auto memory). لتغيير `CLAUDE.md` بدلاً من ذلك، قل "add this to CLAUDE.md"، أو عدّل الملف بنفسك عبر `/memory`.

**مرجع تاريخي** (لم يعد يعمل):

كانت بادئة الاختصار `#` تتيح سابقاً إضافة قواعد مباشرة:

```markdown
# Always use TypeScript strict mode in this project  ← لم يعد يعمل
```

إذا كنت تعتمد على هذا النمط، فانتقل إلى أمر `/memory` أو الطلبات الحوارية.

### الأمر `/memory`

يوفر أمر `/memory` وصولاً مباشراً لتعديل ملفات ذاكرة `CLAUDE.md` داخل جلسات Claude Code. يفتح ملفات الذاكرة في محرر النظام الخاص بك لإجراء تعديلات شاملة. عندما يُفتح الملف في محرر بواجهة رسومية (GUI)، لم تعد الجلسة تتوقف بينما يبقى الملف مفتوحاً، لذا يمكنك مواصلة العمل بالتوازي (v2.1.216)؛ أما محررات الطرفية مثل Vim فلا تزال تستحوذ على الطرفية حتى تخرج منها.

**الاستخدام:**

```bash
/memory
```

**ما يفعله:**

- يفتح ملفات الذاكرة في المحرر الافتراضي لنظامك
- يتيح لك إجراء إضافات وتعديلات وإعادة تنظيم شاملة
- يوفر وصولاً مباشراً إلى جميع ملفات الذاكرة في التسلسل الهرمي
- يمكّنك من إدارة السياق الدائم عبر الجلسات

**متى تستخدم `/memory`:**

- مراجعة محتوى الذاكرة الحالي
- إجراء تحديثات واسعة على معايير المشروع
- إعادة تنظيم بنية الذاكرة
- إضافة توثيق أو إرشادات مفصلة
- صيانة وتحديث الذاكرة مع تطور مشروعك

**مقارنة: `/memory` مقابل `/init`**

| الجانب | `/memory` | `/init` |
|--------|-----------|---------|
| **الغرض** | تعديل ملفات الذاكرة الموجودة | تهيئة ملف `CLAUDE.md` جديد |
| **متى يُستخدم** | تحديث/تعديل سياق المشروع | بدء مشاريع جديدة |
| **الإجراء** | يفتح المحرر للتغييرات | يولّد قالباً مبدئياً |
| **سير العمل** | صيانة مستمرة | إعداد لمرة واحدة |

**مثال على سير العمل:**

```markdown
# Open memory for editing
/memory

# Claude presents options:
# 1. Managed Policy Memory
# 2. Project Memory (./CLAUDE.md)
# 3. User Memory (~/.claude/CLAUDE.md)
# 4. Local Project Memory

# Choose option 2 (Project Memory)
# Your default editor opens with ./CLAUDE.md content

# Make changes, save, and close editor
# Claude automatically reloads the updated memory
```

**استخدام استيراد الذاكرة (Memory Imports):**

تدعم ملفات `CLAUDE.md` صيغة `@path/to/file` لتضمين محتوى خارجي:

```markdown
# Project Documentation
See @README.md for project overview
See @package.json for available npm commands
See @docs/architecture.md for system design

# Import from home directory using absolute path
@~/.claude/my-project-instructions.md
```

**ميزات الاستيراد:**

- يدعم المسارات النسبية والمطلقة على حد سواء (مثل `@docs/api.md` أو `@~/.claude/my-project-instructions.md`)
- يدعم الاستيراد المتداخل (recursive imports) بعمق أقصى يبلغ 4 قفزات (hops)
- الاستيراد لأول مرة من مواقع خارجية يطلق حوار موافقة لأغراض الأمان
- لا يتم تقييم توجيهات الاستيراد داخل مقاطع الكود المضمنة أو كتل الكود في Markdown (لذا فإن توثيقها في الأمثلة آمن)
- يساعد على تجنب التكرار عبر الإشارة إلى التوثيق الموجود
- يضمّن المحتوى المشار إليه تلقائياً في سياق Claude

## معمارية الذاكرة

تتبع الذاكرة في Claude Code نظاماً هرمياً تخدم فيه النطاقات المختلفة أغراضاً مختلفة. على عكس دورة التوليف كل 24 ساعة في Claude Web/Desktop (راجع [الذاكرة في Claude Web وDesktop](#الذاكرة-في-claude-web-وdesktop) أدناه)، يمتلك Claude Code نظامي ذاكرة يُحمّل كلاهما في بداية كل جلسة ويتحدثان باستمرار، وليس على مؤقت زمني:

```mermaid
graph TB
    A["بداية الجلسة"]
    B["ملفات CLAUDE.md<br/>(تكتبها أنت)"]
    C["الذاكرة التلقائية<br/>(يكتبها Claude)"]
    D["جلسة Claude"]
    E["تصحيحك /<br/>تفضيلك"]

    B -->|تُحمّل بالكامل| A
    C -->|يُحمّل MEMORY.md| A
    A --> D
    D -->|"Remember that..."| E
    E -->|يكتب أثناء الجلسة| C
    D -->|"add this to CLAUDE.md"| B
```

## التسلسل الهرمي للذاكرة في Claude Code

يمتلك Claude Code نظامي ذاكرة متكاملين، يُحمّل كلاهما في بداية كل محادثة: **ملفات `CLAUDE.md`** (تعليمات تكتبها أنت) و**الذاكرة التلقائية** (ملاحظات يكتبها Claude بنفسه). يتم **دمج (concatenated) ملفات `CLAUDE.md` في السياق بدلاً من أن يتجاوز بعضها بعضاً** — فهذه ليست سلسلة أسبقية صارمة يحل فيها مستوى أعلى محل مستوى أدنى. وتعد ملفات `.claude/rules/*.md` آلية منفصلة وذات صلة للتعليمات المحددة بموضوع أو مسار.

**مواقع ملفات `CLAUDE.md`، بترتيب التحميل (من النطاق الأوسع إلى الأكثر تحديداً):**

| النطاق | الموقع | الغرض |
|--------|--------|-------|
| السياسة المدارة (Managed policy) | macOS: `/Library/Application Support/ClaudeCode/CLAUDE.md`<br>Linux/WSL: `/etc/claude-code/CLAUDE.md`<br>Windows: `C:\Program Files\ClaudeCode\CLAUDE.md` | تعليمات على مستوى المؤسسة يديرها فريق IT/DevOps. يُحمّل `CLAUDE.md` المدار أولاً ولا يمكن تخطيه باستخدام `claudeMdExcludes`، لكن الجلسة التي تبدأ مع إيقاف تحميل `CLAUDE.md` لا تحمّله أيضاً — افرض القواعد الصارمة باستخدام `permissions.deny` المدار. |
| تعليمات المستخدم | `~/.claude/CLAUDE.md` | التفضيلات الشخصية لجميع المشاريع |
| تعليمات المشروع | `./CLAUDE.md` أو `./.claude/CLAUDE.md` | تعليمات مشتركة للفريق، خاضعة للتحكم بالإصدارات. منذ v2.1.277، يُحمّل `./AGENTS.md` في هذا المستوى نفسه بدلاً منه، عندما لا يوجد `CLAUDE.md` أو `CLAUDE.local.md` في مجلد العمل أو فوقه — ويُتحكم فيه عبر **Project instructions** في `/config` |
| التعليمات المحلية | `./CLAUDE.local.md` | تفضيلات شخصية خاصة بالمشروع؛ أضفه إلى `.gitignore` |

ضمن شجرة المجلدات، يصعد Claude Code للأعلى من مجلد عملك: يُحمّل `foo/CLAUDE.md` قبل `foo/bar/CLAUDE.md` إذا بدأت التشغيل من `foo/bar/`، لذا فإن التعليمات الأقرب إلى مكان التشغيل تُقرأ *أخيراً* — ليس بمعنى "الأولوية القصوى" للتجاوز، بل الأحدث في السياق. وداخل كل مجلد، يُلحق `CLAUDE.local.md` بعد `CLAUDE.md`. تُحمّل ملفات `CLAUDE.md` و`CLAUDE.local.md` في المجلدات الفرعية *تحت* مجلد عملك عند الطلب، عندما يقرأ Claude ملفات في تلك المجلدات الفرعية، وليس عند التشغيل. منذ v2.1.309، الملف الذي يُحمّل عند الطلب ويتجاوز حد الحجم لكل ملف يحمّل بدايته فقط، وينتهي بملاحظة تخبر Claude بقراءة البقية. يشمل ذلك `CLAUDE.md`/`CLAUDE.local.md` في المجلدات الفرعية واستيراداتها بـ `@`، والقواعد في `.claude/rules/` لمجلد فرعي، والقواعد المحددة بمسار في `.claude/rules/` أو `~/.claude/rules/`. الحد هو 40,000 حرف مع نافذة سياق 200K. ومع نافذة 1M يكون 200,000 حرف على Opus 4.6 وSonnet 4.6، و150,000 على النماذج الأحدث. افحص ملفاً باستخدام `wc -m path/to/CLAUDE.md`.

يمكن للمؤسسات أيضاً وضع محتوى `CLAUDE.md` المدار مباشرة داخل `managed-settings.json` عبر مفتاح `claudeMd`، بدلاً من نشر ملف منفصل. يُحترم هذا فقط في الإعدادات المدارة/السياسات — ضبط `claudeMd` في إعدادات المستخدم أو المشروع ليس له أي تأثير.

**`.claude/rules/*.md`** — تعليمات معيارية خاصة بموضوع معين، يمكن تقييدها اختيارياً بمسارات ملفات عبر frontmatter `paths`. القواعد التي بدون حقل `paths` تُحمّل دون قيد وبنفس أولوية `.claude/CLAUDE.md`؛ أما القواعد المحددة بمسار فتُحمّل عند الطلب عندما يقرأ Claude أو يكتب أو يعدّل ملفاً مطابقاً — بما في ذلك عرضه بقراءة Bash لملف واحد مثل `cat` أو `head` أو `tail` أو `sed -n` أو `grep` (الكتابة/التعديل منذ v2.1.288، وقراءات Bash منذ v2.1.293). تُحمّل قواعد مستوى المستخدم (`~/.claude/rules/`) قبل قواعد المشروع. كل نمط `paths` يكون نسبياً إلى المجلد الأساسي للقاعدة: لقواعد المشروع، المجلد الذي يحتوي على مجلد `.claude` الخاص بالقاعدة؛ ولقواعد مستوى المستخدم، مجلد العمل الرئيسي للجلسة. لجعل القواعد المحددة بمسار تُحمّل لملفات في git worktree شقيق، ابدأ Claude Code في ذلك الـ worktree أو انقل الجلسة إلى هناك باستخدام `/cd`.

**الذاكرة التلقائية** (`~/.claude/projects/<project>/memory/`) هي نظام منفصل: ملاحظات Claude الخاصة، وليست محتوى `CLAUDE.md`، وليست جزءاً من ترتيب الدمج أعلاه. راجع [الذاكرة التلقائية](#الذاكرة-التلقائية) أدناه.

> **ملاحظة**: ملف `CLAUDE.local.md` مدعوم وموثق بالكامل في [التوثيق الرسمي](https://code.claude.com/docs/en/memory). وهو يوفر تفضيلات شخصية خاصة بالمشروع لا يتم إيداعها في نظام التحكم بالإصدارات. أضف `CLAUDE.local.md` إلى ملف `.gitignore` الخاص بك.

**سلوك اكتشاف الذاكرة:**

```mermaid
graph TD
    A["السياسة المدارة<br/>/Library/.../ClaudeCode/CLAUDE.md"] -->|يُحمّل أولاً| B["تعليمات المستخدم<br/>~/.claude/CLAUDE.md"]
    B --> C["تعليمات المشروع<br/>./CLAUDE.md or ./.claude/CLAUDE.md"]
    C --> D["التعليمات المحلية<br/>./CLAUDE.local.md"]

    C -->|يستورد| H["@docs/architecture.md"]
    H -->|يستورد| I["@docs/api-standards.md"]

    style A fill:#fce4ec,stroke:#333,color:#333
    style B fill:#f3e5f5,stroke:#333,color:#333
    style C fill:#e1f5fe,stroke:#333,color:#333
    style D fill:#e8f5e9,stroke:#333,color:#333
    style H fill:#e1f5fe,stroke:#333,color:#333
    style I fill:#e1f5fe,stroke:#333,color:#333
```

تُدمج جميع الملفات الموضحة في سياق واحد، ولا يتم اختيارها بالتجاوز — المربعات اللاحقة تظهر لاحقاً في السياق، وليس "بدلاً من" المربعات السابقة.

## AGENTS.md

`AGENTS.md` هو ملف سياق مشروع عابر للأدوات: نفس *فئة* المستندات مثل `CLAUDE.md`، كُتب بحيث تتمكن عدة وكلاء برمجة من مشاركة مجموعة واحدة من تقاليد المشروع. منذ **v2.1.277**، يقرؤه Claude Code مباشرة كتعليمات للمشروع بدلاً من اشتراط استيراده.

**السلوك الافتراضي** (`claude-md-or-agents-md`):

| ما يحتويه المشروع | ما يقرؤه Claude Code |
|-------------------|----------------------|
| `AGENTS.md`، ولا يوجد `CLAUDE.md` | `AGENTS.md` |
| كل من `AGENTS.md` و`CLAUDE.md` | `CLAUDE.md` فقط |
| ملف `CLAUDE.md` يستورد `AGENTS.md` بـ `@AGENTS.md` | `CLAUDE.md`، مع توسيع الاستيراد |

**الملفات التي تمنع قراءة AGENTS.md.** يفحص Claude Code مجلد العمل وكل مجلد فوقه بحثاً عن `CLAUDE.md` أو `.claude/CLAUDE.md` أو `CLAUDE.local.md`. إذا وجد أياً منها، فلن يُقرأ `AGENTS.md`. لا تُحتسب `~/.claude/CLAUDE.md` و`CLAUDE.md` المدار و`.claude/rules/` في هذا الفحص وتستمر في التحميل جنباً إلى جنب مع ملف المشروع الفائز.

> **تحذير**: إضافة ملف `CLAUDE.local.md` توقف قراءة `AGENTS.md` بصمت. إذا بدت تعليمات مشروعك وكأنها اختفت بعد إنشائك لتجاوز محلي، فهذا هو السبب عادةً.

**ما الذي يُقرأ.** كل ملف `AGENTS.md` و`.claude/AGENTS.md` في مجلد العمل وفوقه يُحمّل عند بدء الجلسة؛ وتُحمّل الملفات في المجلدات الفرعية عند الطلب، عندما يقرأ Claude ملفات هناك. تتوسع استيرادات `@path` بنفس الطريقة التي تتوسع بها في `CLAUDE.md`، وينطبق `claudeMdExcludes`.

**ما لا يُقرأ أبداً**: `AGENTS.local.md`، و`AGENTS.override.md`، وأي شيء تحت `.agents/`.

**اختيار السلوك.** يأخذ إعداد **Project instructions** أربع قيم:

| القيمة | التأثير |
|--------|---------|
| `claude-md-or-agents-md` | الافتراضي — `AGENTS.md` فقط عند عدم العثور على ملف `CLAUDE.md` |
| `claude-md-and-agents-md` | يُقرأ كلاهما عند وجود كليهما |
| `claude-md` | ملفات `CLAUDE.md` فقط؛ يتم تجاهل `AGENTS.md` |
| `managed-only` | تعليمات السياسة المدارة فقط |

اضبطه عبر `/config`، أو في الإعدادات:

```jsonc
{
  "pluginConfigs": {
    "agents-md@builtin": {
      "options": {
        "instructionFiles": "claude-md-and-agents-md"
      }
    }
  }
}
```

يُحترم هذا المفتاح في إعدادات المستخدم والإعدادات المدارة فقط — ضبطه في إعدادات المشروع أو الإعدادات المحلية ليس له أي تأثير.

**حيث لا تتوفر القراءة المباشرة.** في الإصدارات قبل v2.1.277 (أو قبل v2.1.281 على Bedrock/Vertex/Foundry، أو خلف بوابات LLM، أو مع تعطيل القياسات)، أو خلال الجلسة الأولى بعد الترقية، أو مع تعطيل إضافة `agents-md` المدمجة، لن يلتقط Claude Code ملف `AGENTS.md` من تلقاء نفسه. في تلك الحالات، استورده من `CLAUDE.md`:

```markdown
@AGENTS.md
```

## استبعاد ملفات CLAUDE.md باستخدام `claudeMdExcludes`

في المستودعات الأحادية الكبيرة (monorepos)، قد تكون بعض ملفات `CLAUDE.md` غير ذات صلة بعملك الحالي. يتيح لك إعداد `claudeMdExcludes` تخطي ملفات `CLAUDE.md` محددة حتى لا تُحمّل في السياق:

```jsonc
// In ~/.claude/settings.json or .claude/settings.json
{
  "claudeMdExcludes": [
    "**/packages/legacy-app/CLAUDE.md",
    "**/vendors/**/CLAUDE.md"
  ]
}
```

تُطابق الأنماط مع مسارات الملفات المطلقة باستخدام صيغة glob، لذا ابدأ الأنماط النسبية للمستودع بـ `**/`. وهذا مفيد بشكل خاص لـ:

- المستودعات الأحادية التي تضم العديد من المشاريع الفرعية، حيث يكون بعضها فقط ذا صلة
- المستودعات التي تحتوي على ملفات `CLAUDE.md` تابعة لطرف ثالث أو مجلبة (vendored)
- تقليل الضوضاء في نافذة سياق Claude عبر استبعاد التعليمات القديمة أو غير ذات الصلة

## التسلسل الهرمي لملفات الإعدادات

تُحل إعدادات Claude Code (بما في ذلك `autoMemoryDirectory` و`claudeMdExcludes` وغيرها من التكوينات) حسب الأسبقية — على عكس ملفات `CLAUDE.md` أعلاه، تتجاوز الإعدادات بعضها فعلياً بدلاً من الدمج. عندما يظهر نفس الإعداد في نطاقات متعددة، يفوز المستوى الأعلى:

| المستوى | الموقع | النطاق |
|---------|--------|--------|
| 1 (الأعلى) | المدار — `managed-settings.json`، أو plist/registry، أو المدار عبر الخادم | فرض على مستوى المؤسسة؛ لا يمكن تجاوزه |
| 2 | معاملات سطر الأوامر | تجاوزات مؤقتة للجلسة |
| 3 | `.claude/settings.local.json` | تجاوزات محلية (مستبعدة من git) |
| 4 | `.claude/settings.json` | على مستوى المشروع (مودعة في git) |
| 5 (الأدنى) | `~/.claude/settings.json` | تفضيلات المستخدم |

تدعم الإعدادات المدارة أيضاً مجلد إسقاط (drop-in directory)، `managed-settings.d/`، بجانب `managed-settings.json`: يُدمج الملف الأساسي أولاً، ثم تُدمج ملفات `*.json` في مجلد الإسقاط فوقه بالترتيب الأبجدي (القيم القياسية تتجاوز، المصفوفات تُدمج وتُزال منها التكرارات، الكائنات تُدمج بعمق). يتيح هذا للفرق المنفصلة نشر أجزاء سياسات مستقلة دون تعديل ملف مشترك. لاحظ أن هذه آلية لـ **`settings.json`**، وليست لـ `CLAUDE.md` — فهي لا تنطبق على مواقع ملفات `CLAUDE.md` الموصوفة أعلاه.

تتصرف قواعد الأذونات (`allow`/`ask`/`deny`) بشكل مختلف عن الإعدادات الأخرى: فهي تندمج عبر النطاقات بدلاً من أن يحل المستوى الأعلى محل الأدنى.

**الإعدادات الخاصة بالمنصة (v2.1.51+):**

يمكن أيضاً تهيئة الإعدادات عبر:
- **macOS**: ملفات Property list (plist)
- **Windows**: سجل Windows (Windows Registry)

تُقرأ هذه الآليات الأصلية للمنصة جنباً إلى جنب مع ملفات إعدادات JSON وتتبع نفس قواعد الأسبقية.

> **ملاحظة (v2.1.119)**: تحفظ تغييرات `/config` الآن في `~/.claude/settings.json`. وتشارك القيم المكتوبة عبر `/config` في سلسلة أسبقية السياسة/المحلي/المشروع العادية الموصوفة أعلاه — ولم تعد للجلسة فقط. استخدم `/config` للتعديلات التفاعلية وعدّل ملفات `settings.json` مباشرة للتكوين البرمجي أو المدار.

### إعدادات الاحتفاظ والتنظيف

| الإعداد | النوع | الافتراضي | الوصف |
|---------|-------|-----------|-------|
| `cleanupPeriodDays` | عدد صحيح (أيام) | 30 | نافذة الاحتفاظ بنصوص الجلسات وبيانات التطبيق الأخرى تحت `~/.claude/`، بما في ذلك `file-history/` (لقطات نقاط التحقق)، و`plans/`، و`debug/`، و`tasks/`، و`shell-snapshots/`، و`backups/`. لا يوجد مجلد `~/.claude/checkpoints/`. تُحذف الملفات الأقدم من النافذة عند بدء التشغيل. |

```jsonc
// ~/.claude/settings.json
{
  "cleanupPeriodDays": 14
}
```

### إعدادات الإسناد والصوت ورابط PR

| الإعداد | النوع | الوصف |
|---------|-------|-------|
| `attribution.commit` | نص (string) | النص الملحق بالـ commits التي ينشئها Claude (افتراضياً، تذييل `Co-Authored-By: Claude`)؛ `""` يخفيه. يحل محل راية `includeCoAuthoredBy` المهملة. |
| `attribution.pr` | نص (string) | النص الملحق بأوصاف طلبات السحب التي ينشئها Claude؛ `""` يخفيه. يحل محل راية `includeCoAuthoredBy` المهملة لـ PRs. |
| `attribution.sessionUrl` | منطقي (boolean) | إزالة رابط جلسة claude.ai من الـ commits وطلبات السحب المنشأة في جلسات الويب وRemote Control (v2.1.183+). |
| `voice.enabled` | منطقي (boolean) | يفعّل الإملاء الصوتي بالضغط للتحدث (`/voice`). يحل محل راية `voiceEnabled` المهملة. |
| `prUrlTemplate` | نص (string) | **جديد في v2.1.119.** قالب رابط مخصص لشارة PR في التذييل؛ مفيد لـ GitLab أو Bitbucket أو منصات مراجعة الكود الداخلية. يدعم العناصر النائبة `{host}` و`{owner}` و`{repo}` و`{number}` و`{url}`؛ تبقى روابط طلبات الدمج في GitLab دون تغيير. |

```jsonc
// ~/.claude/settings.json
{
  "attribution": {
    "commit": "",
    "pr": ""
  },
  "voice": {
    "enabled": true
  },
  "prUrlTemplate": "https://reviews.example.com/{owner}/{repo}/pull/{number}"
}
```

يخفي النص الفارغ (`""`) ذلك الإسناد؛ بينما يخفي `"attribution": false` كل الإسنادات (v2.1.281+).

#### أسماء الإعدادات المهملة

لا تزال مفاتيح الإعدادات التقليدية التالية تعمل ولكنها مهملة. فضّل البدائل أعلاه.

| المفتاح المهمل | البديل | ملاحظات |
|----------------|--------|---------|
| `includeCoAuthoredBy` | `attribution.commit` / `attribution.pr` | تم تقسيم الراية الواحدة القديمة إلى مفتاحين منفصلين للـ commit وPR. يمكن للمستخدمين على التثبيتات الأقدم الاحتفاظ بالمفتاح التقليدي؛ يجب على المشاريع الجديدة استخدام الصيغة المتداخلة. |
| `voiceEnabled` | `voice.enabled` | مُجمّع تحت مساحة اسم `voice` جنباً إلى جنب مع خيارات الصوت المستقبلية. |

## نظام القواعد المعياري (Modular Rules System)

أنشئ قواعد منظمة ومحددة بمسارات باستخدام بنية مجلد `.claude/rules/`. يمكن تعريف القواعد على مستوى المشروع ومستوى المستخدم:

```
your-project/
├── .claude/
│   ├── CLAUDE.md
│   └── rules/
│       ├── code-style.md
│       ├── testing.md
│       ├── security.md
│       └── api/                  # Subdirectories supported
│           ├── conventions.md
│           └── validation.md

~/.claude/
├── CLAUDE.md
└── rules/                        # User-level rules (all projects)
    ├── personal-style.md
    └── preferred-patterns.md
```

تُكتشف القواعد بشكل متكرر داخل مجلد `rules/`، بما في ذلك أي مجلدات فرعية. تُحمّل قواعد مستوى المستخدم في `~/.claude/rules/` قبل قواعد مستوى المشروع، مما يتيح افتراضيات شخصية يمكن للمشاريع تجاوزها.

### القواعد المحددة بمسار مع YAML Frontmatter

عرّف قواعد تنطبق فقط على مسارات ملفات محددة:

```markdown
---
paths: src/api/**/*.ts
---

# API Development Rules

- All API endpoints must include input validation
- Use Zod for schema validation
- Document all parameters and response types
- Include error handling for all operations
```

**أمثلة على أنماط Glob:**

- `**/*.ts` - جميع ملفات TypeScript
- `src/**/*` - جميع الملفات تحت `src/`
- `src/**/*.{ts,tsx}` - امتدادات متعددة
- `{src,lib}/**/*.ts, tests/**/*.test.ts` - أنماط متعددة

### المجلدات الفرعية والروابط الرمزية (Symlinks)

تدعم القواعد في `.claude/rules/` ميزتين تنظيميتين:

- **المجلدات الفرعية**: تُكتشف القواعد بشكل متكرر، لذا يمكنك تنظيمها في مجلدات قائمة على الموضوع (مثل `rules/api/`، و`rules/testing/`، و`rules/security/`)
- **الروابط الرمزية (Symlinks)**: الروابط الرمزية مدعومة لمشاركة القواعد عبر مشاريع متعددة. على سبيل المثال، يمكنك ربط ملف قاعدة مشترك رمزياً من موقع مركزي إلى مجلد `.claude/rules/` في كل مشروع. منذ v2.1.284، تعرض القاعدة المرتبطة رمزياً من خارج المشروع — أو مجلد `.claude` المرتبط رمزياً من الخارج — نفس موجه الموافقة على الاستيراد الخارجي مثل استيراد `@path`

## جدول مواقع الذاكرة

تُدمج ملفات `CLAUDE.md` والقواعد في السياق، ولا تُختار بالتجاوز الصارم — "ترتيب التحميل" أدناه يعني *أين يظهر في السياق*، وليس *أيهما يفوز*. الذاكرة التلقائية هي آلية منفصلة لها موقع تخزين خاص بها.

| الموقع | النوع | ترتيب التحميل | المشاركة | الوصول | الأنسب لـ |
|--------|-------|---------------|----------|--------|-----------|
| `/Library/Application Support/ClaudeCode/CLAUDE.md` (macOS) | سياسة مدارة | الأول (يُحمّل أولاً) | المؤسسة | النظام | سياسات على مستوى الشركة |
| `/etc/claude-code/CLAUDE.md` (Linux/WSL) | سياسة مدارة | الأول (يُحمّل أولاً) | المؤسسة | النظام | معايير المؤسسة |
| `C:\Program Files\ClaudeCode\CLAUDE.md` (Windows) | سياسة مدارة | الأول (يُحمّل أولاً) | المؤسسة | النظام | إرشادات الشركة |
| `~/.claude/rules/*.md` | قواعد المستخدم | الثاني | فردي | نظام الملفات | قواعد شخصية (جميع المشاريع) |
| `~/.claude/CLAUDE.md` | ذاكرة المستخدم | الثالث | فردي | نظام الملفات | تفضيلات شخصية (جميع المشاريع) |
| `./.claude/rules/*.md` | قواعد المشروع | الرابع | الفريق | Git | قواعد معيارية محددة بمسار |
| `./CLAUDE.md` أو `./.claude/CLAUDE.md` | ذاكرة المشروع | الخامس | الفريق | Git | معايير الفريق، المعمارية المشتركة |
| `./CLAUDE.local.md` | محلي للمشروع | السادس (يُحمّل أخيراً) | فردي | Git (متجاهل) | تفضيلات شخصية خاصة بالمشروع |
| `~/.claude/projects/<project>/memory/` | الذاكرة التلقائية | غير منطبق — آلية منفصلة | فردي | نظام الملفات | ملاحظات Claude التلقائية وتعلماته |

## دورة حياة تحديث الذاكرة

إليك كيفية تدفق تحديثات الذاكرة عبر جلسات Claude Code الخاصة بك:

```mermaid
sequenceDiagram
    participant User as المستخدم
    participant Claude as Claude Code
    participant Editor as نظام الملفات
    participant Memory as CLAUDE.md

    User->>Claude: "Add async/await rule to CLAUDE.md"
    Claude->>User: "Which memory file?"
    User->>Claude: "Project memory"
    Claude->>Editor: يفتح ./CLAUDE.md
    Claude->>Memory: يكتب في ./CLAUDE.md
    Memory-->>Claude: تم حفظ الملف
    Claude->>Claude: يحمّل الذاكرة المحدثة
    Claude-->>User: "Memory saved!"
```

## الذاكرة التلقائية

الذاكرة التلقائية (Auto memory) هي مجلد دائم يحفظ فيه Claude تلقائياً ملاحظات مصنفة (`user`, `feedback`, `project`, `reference`) أثناء عمله مع مشروعك. ويتخطى أي شيء يمكنه استنتاجه من قاعدة الكود، مثل المعمارية أو مسارات الملفات أو إصلاحات التصحيح. على عكس ملفات `CLAUDE.md` التي تكتبها وتصونها يدوياً، يكتب Claude الذاكرة التلقائية بنفسه أثناء الجلسات.

### كيف تعمل الذاكرة التلقائية

- **الموقع**: `~/.claude/projects/<project>/memory/`
- **نقطة الدخول**: يعمل `MEMORY.md` كملف رئيسي في مجلد الذاكرة التلقائية
- **ملفات المواضيع**: ملفات إضافية اختيارية، واحد لكل ذكرى (مثل `prefers-pnpm.md`، `release-checklist.md`)
- **سلوك التحميل**: تُحمّل أول 200 سطر من `MEMORY.md` (أو أول 25KB، أيهما يأتي أولاً) في السياق عند بدء الجلسة. تُحمّل ملفات المواضيع عند الطلب، وليس عند بدء التشغيل.
- **القراءة/الكتابة**: يقرأ Claude ويكتب ملفات الذاكرة أثناء الجلسات بينما يتعلم تفضيلاتك وملاحظاتك وسياق المشروع
- **Frontmatter**: الملفات التي تبدأ بـ YAML frontmatter تحصل على حقل `modified` — وهو طابع زمني بصيغة ISO 8601 يسجله Claude Code في كل مرة يكتب فيها الملف (v2.1.214)

### معمارية الذاكرة التلقائية

```mermaid
graph TD
    A["تبدأ جلسة Claude"] --> B["تحميل MEMORY.md<br/>(أول 200 سطر / 25KB)"]
    B --> C["الجلسة نشطة"]
    C --> D["يتعلم Claude<br/>التفضيلات والملاحظات"]
    D --> E{"الكتابة إلى<br/>الذاكرة التلقائية"}
    E -->|ملاحظات عامة| F["MEMORY.md"]
    E -->|خاصة بموضوع| G["prefers-pnpm.md"]
    E -->|خاصة بموضوع| H["release-checklist.md"]
    C --> I["تحميل عند الطلب<br/>لملفات المواضيع"]
    I --> C

    style A fill:#e1f5fe,stroke:#333,color:#333
    style B fill:#e1f5fe,stroke:#333,color:#333
    style C fill:#e8f5e9,stroke:#333,color:#333
    style D fill:#f3e5f5,stroke:#333,color:#333
    style E fill:#fff3e0,stroke:#333,color:#333
    style F fill:#fce4ec,stroke:#333,color:#333
    style G fill:#fce4ec,stroke:#333,color:#333
    style H fill:#fce4ec,stroke:#333,color:#333
    style I fill:#f3e5f5,stroke:#333,color:#333
```

### بنية مجلد الذاكرة التلقائية

```
~/.claude/projects/<project>/memory/
├── MEMORY.md              # Entrypoint (first 200 lines / 25KB loaded at startup)
├── prefers-pnpm.md        # Topic file (loaded on demand)
├── release-checklist.md   # Topic file (loaded on demand)
└── team-contacts.md       # Topic file (loaded on demand)
```

### متطلبات الإصدار

تتطلب الذاكرة التلقائية **Claude Code v2.1.59 أو أحدث**. إذا كنت على إصدار أقدم، فقم بالترقية أولاً:

```bash
npm install -g @anthropic-ai/claude-code@latest
```

> **ملاحظة**: على npm 12، الذي يتخطى خطوة postinstall لـ Claude Code افتراضياً، ينتهي هذا الأمر بـ `Error: claude native binary not installed.` انتقل إلى المثبت الأصلي أو اتبع [إصلاح تثبيت npm 12](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install).

### تشغيل الذاكرة التلقائية أو إيقافها

الذاكرة التلقائية **مفعّلة افتراضياً**. يتحكم فيها إعداد `autoMemoryEnabled` (الافتراضي `true`)؛ عندما يكون `false`، لا يقرأ Claude من مجلد الذاكرة التلقائية ولا يكتب إليه. يمكنك أيضاً تبديلها باستخدام `/memory` أثناء الجلسة.

```json
{
  "autoMemoryEnabled": false
}
```

لتعطيلها عبر البيئة بدلاً من ذلك، اضبط `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. ضبطه على `0` يفرض **تشغيل** الذاكرة التلقائية حتى عندما يعطلها وضع `--bare` أو `autoMemoryEnabled: false`.

### مجلد ذاكرة تلقائية مخصص

افتراضياً، تُخزن الذاكرة التلقائية في `~/.claude/projects/<project>/memory/`. يمكنك تغيير هذا الموقع باستخدام إعداد `autoMemoryDirectory` (متاح منذ **v2.1.74**):

```jsonc
// In any settings file: user, project, local, or managed policy
{
  "autoMemoryDirectory": "/path/to/custom/memory/directory"
}
```

> **ملاحظة**: يُقرأ `autoMemoryDirectory` من أي نطاق إعدادات: المستخدم، أو المشروع، أو المحلي، أو السياسة المدارة، أو `--settings`. يجب أن تكون القيمة مساراً مطلقاً أو تبدأ بـ `~/`.

وهذا مفيد عندما تريد:

- تخزين الذاكرة التلقائية في موقع مشترك أو متزامن
- فصل الذاكرة التلقائية عن مجلد إعدادات Claude الافتراضي
- استخدام مسار خاص بالمشروع خارج التسلسل الهرمي الافتراضي

### المشاركة بين Worktree والمستودع

تتشارك جميع الـ worktrees والمجلدات الفرعية داخل نفس مستودع git مجلد ذاكرة تلقائية واحداً. هذا يعني أن التبديل بين الـ worktrees أو العمل في مجلدات فرعية مختلفة من نفس المستودع سيقرأ ويكتب إلى نفس ملفات الذاكرة.

### ذاكرة الوكلاء الفرعيين (Subagent Memory)

يمكن للوكلاء الفرعيين (الذين يتم إطلاقهم عبر أداة Agent) الاحتفاظ بذاكرتهم الدائمة الخاصة. يحدد حقل `memory` في frontmatter بتعريف الوكيل الفرعي مكان وجود مجلد الذاكرة هذا:

```yaml
memory: user      # ~/.claude/agent-memory/<agent-name>/
memory: project   # .claude/agent-memory/<agent-name>/ (shareable via git)
memory: local     # .claude/agent-memory-local/<agent-name>/ (not checked in)
```

يقرأ الوكيل الفرعي أول 200 سطر / 25KB من ملف `MEMORY.md` الخاص بذلك المجلد عند بدء التشغيل ويحصل على أدوات Read/Write/Edit لصيانته. ولا يكون له أي تأثير عند تعطيل الذاكرة التلقائية.

> **ملاحظة**: يمكن للوكلاء الفرعيين أيضاً الاحتفاظ بذاكرتهم التلقائية الخاصة. راجع [التوثيق الرسمي لذاكرة الوكلاء الفرعيين](https://code.claude.com/docs/en/sub-agents#enable-persistent-memory) للتفاصيل.

### التحكم في الذاكرة التلقائية

يمكن التحكم في الذاكرة التلقائية عبر متغير البيئة `CLAUDE_CODE_DISABLE_AUTO_MEMORY`:

| القيمة | السلوك |
|--------|--------|
| `0` | فرض **تشغيل** الذاكرة التلقائية |
| `1` | فرض **إيقاف** الذاكرة التلقائية |
| *(غير مضبوط)* | السلوك الافتراضي (الذاكرة التلقائية مفعّلة) |

```bash
# تعطيل الذاكرة التلقائية لجلسة واحدة
CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude

# فرض تشغيل الذاكرة التلقائية صراحةً
CLAUDE_CODE_DISABLE_AUTO_MEMORY=0 claude
```

## المجلدات الإضافية باستخدام `--add-dir`

تتيح راية `--add-dir` لـ Claude Code تحميل ملفات `CLAUDE.md` من مجلدات إضافية تتجاوز مجلد العمل الحالي. هذا مفيد للمستودعات الأحادية أو إعدادات المشاريع المتعددة حيث يكون السياق من مجلدات أخرى ذا صلة.

لتفعيل هذه الميزة، اضبط متغير البيئة:

```bash
CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1
```

ثم أطلق Claude Code مع الراية:

```bash
claude --add-dir /path/to/other/project
```

سيحمّل Claude ملف `CLAUDE.md` من المجلد الإضافي المحدد جنباً إلى جنب مع ملفات الذاكرة من مجلد عملك الحالي.

## أمثلة عملية

### المثال 1: بنية ذاكرة المشروع

**الملف:** `./CLAUDE.md`

```markdown
# Project Configuration

## Project Overview
- **Name**: E-commerce Platform
- **Tech Stack**: Node.js, PostgreSQL, React 18, Docker
- **Team Size**: 5 developers
- **Deadline**: Q4 2025

## Architecture
@docs/architecture.md
@docs/api-standards.md
@docs/database-schema.md

## Development Standards

### Code Style
- Use Prettier for formatting
- Use ESLint with airbnb config
- Maximum line length: 100 characters
- Use 2-space indentation

### Naming Conventions
- **Files**: kebab-case (user-controller.js)
- **Classes**: PascalCase (UserService)
- **Functions/Variables**: camelCase (getUserById)
- **Constants**: UPPER_SNAKE_CASE (API_BASE_URL)
- **Database Tables**: snake_case (user_accounts)

### Git Workflow
- Branch names: `feature/description` or `fix/description`
- Commit messages: Follow conventional commits
- PR required before merge
- All CI/CD checks must pass
- Minimum 1 approval required

### Testing Requirements
- Minimum 80% code coverage
- All critical paths must have tests
- Use Jest for unit tests
- Use Cypress for E2E tests
- Test filenames: `*.test.ts` or `*.spec.ts`

### API Standards
- RESTful endpoints only
- JSON request/response
- Use HTTP status codes correctly
- Version API endpoints: `/api/v1/`
- Document all endpoints with examples

### Database
- Use migrations for schema changes
- Never hardcode credentials
- Use connection pooling
- Enable query logging in development
- Regular backups required

### Deployment
- Docker-based deployment
- Kubernetes orchestration
- Blue-green deployment strategy
- Automatic rollback on failure
- Database migrations run before deploy

## Common Commands

| Command | Purpose |
|---------|---------|
| `npm run dev` | Start development server |
| `npm test` | Run test suite |
| `npm run lint` | Check code style |
| `npm run build` | Build for production |
| `npm run migrate` | Run database migrations |

## Team Contacts
- Tech Lead: Sarah Chen (@sarah.chen)
- Product Manager: Mike Johnson (@mike.j)
- DevOps: Alex Kim (@alex.k)

## Known Issues & Workarounds
- PostgreSQL connection pooling limited to 20 during peak hours
- Workaround: Implement query queuing
- Safari 14 compatibility issues with async generators
- Workaround: Use Babel transpiler

## Related Projects
- Analytics Dashboard: `/projects/analytics`
- Mobile App: `/projects/mobile`
- Admin Panel: `/projects/admin`
```

### المثال 2: الذاكرة الخاصة بالمجلد

**الملف:** `./src/api/CLAUDE.md`

````markdown
# API Module Standards

This file supplements root CLAUDE.md for everything in /src/api/. Memory files are
concatenated, not overridden — the root CLAUDE.md still applies, and Claude Code
loads this file on demand when it reads, writes, or edits files in this subtree.

## API-Specific Standards

### Request Validation
- Use Zod for schema validation
- Always validate input
- Return 400 with validation errors
- Include field-level error details

### Authentication
- All endpoints require JWT token
- Token in Authorization header
- Token expires after 24 hours
- Implement refresh token mechanism

### Response Format

All responses must follow this structure:

```json
{
  "success": true,
  "data": { /* actual data */ },
  "timestamp": "2025-11-06T10:30:00Z",
  "version": "1.0"
}
```

Error responses:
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

### Pagination
- Use cursor-based pagination (not offset)
- Include `hasMore` boolean
- Limit max page size to 100
- Default page size: 20

### Rate Limiting
- 1000 requests per hour for authenticated users
- 100 requests per hour for public endpoints
- Return 429 when exceeded
- Include retry-after header

### Caching
- Use Redis for session caching
- Cache duration: 5 minutes default
- Invalidate on write operations
- Tag cache keys with resource type
````

### المثال 3: الذاكرة الشخصية

**الملف:** `~/.claude/CLAUDE.md`

```markdown
# My Development Preferences

## About Me
- **Experience Level**: 8 years full-stack development
- **Preferred Languages**: TypeScript, Python
- **Communication Style**: Direct, with examples
- **Learning Style**: Visual diagrams with code

## Code Preferences

### Error Handling
I prefer explicit error handling with try-catch blocks and meaningful error messages.
Avoid generic errors. Always log errors for debugging.

### Comments
Use comments for WHY, not WHAT. Code should be self-documenting.
Comments should explain business logic or non-obvious decisions.

### Testing
I prefer TDD (test-driven development).
Write tests first, then implementation.
Focus on behavior, not implementation details.

### Architecture
I prefer modular, loosely-coupled design.
Use dependency injection for testability.
Separate concerns (Controllers, Services, Repositories).

## Debugging Preferences
- Use console.log with prefix: `[DEBUG]`
- Include context: function name, relevant variables
- Use stack traces when available
- Always include timestamps in logs

## Communication
- Explain complex concepts with diagrams
- Show concrete examples before explaining theory
- Include before/after code snippets
- Summarize key points at the end

## Project Organization
I organize my projects as:

   project/
   ├── src/
   │   ├── api/
   │   ├── services/
   │   ├── models/
   │   └── utils/
   ├── tests/
   ├── docs/
   └── docker/

## Tooling
- **IDE**: VS Code with vim keybindings
- **Terminal**: Zsh with Oh-My-Zsh
- **Format**: Prettier (100 char line length)
- **Linter**: ESLint with airbnb config
- **Test Framework**: Jest with React Testing Library
```

_تجربتي_
اطلب من Claude حفظ قاعدة جديدة

![اطلب من Claude حفظ قاعدة جديدة](../../02-memory/memory-ask-claude.png)
لم يحفظ Claude القاعدة لأنه لم يكن لدي أي ملف `Claude.md` في أي مكان. ثم طلب Claude تأكيد الموقع.

![اطلب من Claude حفظ قاعدة جديدة](../../02-memory/memory-saved.png)

### المثال 4: تحديث الذاكرة أثناء الجلسة

يمكنك إضافة قواعد جديدة إلى `CLAUDE.md` أثناء جلسة Claude Code نشطة عن طريق الطلب من Claude مباشرة (الطلب منه أن *يتذكر* شيئاً يحفظه في الذاكرة التلقائية بدلاً من ذلك):

```markdown
User: Add this to CLAUDE.md: I prefer using React hooks instead of class components
     for all new components.

Claude: I'm adding that to your memory. Which memory file should this go in?
        1. Project memory (./CLAUDE.md)
        2. Personal memory (~/.claude/CLAUDE.md)

User: Project memory

Claude: ✅ Memory saved!

Added to ./CLAUDE.md:
---

### Component Development
- Use functional components with React Hooks
- Prefer hooks over class components
- Custom hooks for reusable logic
- Use useCallback for event handlers
- Use useMemo for expensive computations
```

أو استخدم `/memory` لتعديل ملفات الذاكرة مباشرة لإجراء تحديثات شاملة أو إعادة تنظيم.

#### نصائح لإضافة الذاكرة

- كن محدداً وقابلاً للتنفيذ في قواعدك
- جمّع القواعد ذات الصلة معاً تحت عنوان قسم
- حدّث الأقسام الموجودة بدلاً من تكرار المحتوى
- اختر نطاق الذاكرة المناسب (المشروع مقابل الشخصي)

## مقارنة ميزات الذاكرة

| الميزة | Claude Web/Desktop | Claude Code (CLAUDE.md) |
|--------|-------------------|-------------------------|
| التوليف التلقائي | ✅ كل 24 ساعة | ✅ الذاكرة التلقائية |
| عبر المشاريع | ✅ مشترك | ❌ خاص بالمشروع |
| وصول الفريق | ✅ مشاريع مشتركة | ✅ متتبع بـ Git |
| قابل للبحث | ✅ مدمج | ✅ عبر `/memory` |
| قابل للتعديل | ✅ داخل المحادثة | ✅ تعديل مباشر للملف |
| الاستيراد/التصدير | ✅ نعم | ✅ نسخ/لصق |
| الدوام | ✅ 24 ساعة+ | ✅ إلى أجل غير مسمى |

### الذاكرة في Claude Web وDesktop

#### الخط الزمني لتوليف الذاكرة

```mermaid
graph LR
    A["اليوم 1: محادثات<br/>المستخدم"] -->|24 ساعة| B["اليوم 2: توليف<br/>الذاكرة"]
    B -->|تلقائي| C["تحديث الذاكرة<br/>وتلخيصها"]
    C -->|تُحمّل في| D["اليوم 2-N:<br/>محادثات جديدة"]
    D -->|إضافة إلى| E["الذاكرة"]
    E -->|بعد 24 ساعة| F["تحديث الذاكرة"]
```

**مثال على ملخص الذاكرة:**

```markdown
## Claude's Memory of User

### Professional Background
- Senior full-stack developer with 8 years experience
- Focus on TypeScript/Node.js backends and React frontends
- Active open source contributor
- Interested in AI and machine learning

### Project Context
- Currently building e-commerce platform
- Tech stack: Node.js, PostgreSQL, React 18, Docker
- Working with team of 5 developers
- Using CI/CD and blue-green deployments

### Communication Preferences
- Prefers direct, concise explanations
- Likes visual diagrams and examples
- Appreciates code snippets
- Explains business logic in comments

### Current Goals
- Improve API performance
- Increase test coverage to 90%
- Implement caching strategy
- Document architecture
```

## أفضل الممارسات

### ما يجب فعله - ما ينبغي تضمينه

- **كن محدداً ومفصلاً**: استخدم تعليمات واضحة ومفصلة بدلاً من الإرشادات الغامضة
  - ✅ جيد: "Use 2-space indentation for all JavaScript files"
  - ❌ تجنب: "Follow best practices"

- **حافظ على التنظيم**: نظّم ملفات الذاكرة بأقسام وعناوين Markdown واضحة

- **استخدم مستويات التسلسل الهرمي المناسبة**:
  - **السياسة المدارة**: سياسات على مستوى الشركة، معايير الأمان، متطلبات الامتثال
  - **ذاكرة المشروع**: معايير الفريق، تقاليد البرمجة، والقرارات التي لا يستطيع Claude قراءتها من الكود (تُودع في git)
  - **ذاكرة المستخدم**: التفضيلات الشخصية، أسلوب التواصل، خيارات الأدوات
  - **ذاكرة المجلد**: القواعد والتجاوزات الخاصة بالوحدة

- **استفد من الاستيراد**: استخدم صيغة `@path/to/file` للإشارة إلى التوثيق الموجود
  - يدعم عمقاً أقصى يبلغ 4 قفزات للاستيراد المتداخل
  - يتجنب التكرار عبر ملفات الذاكرة
  - مثال: `See @README.md for project overview`

- **وثّق الأوامر المتكررة**: ضمّن الأوامر التي تستخدمها بشكل متكرر لتوفير الوقت

- **تحكم في إصدارات ذاكرة المشروع**: أودع ملفات `CLAUDE.md` على مستوى المشروع في git لفائدة الفريق

- **راجع دورياً**: حدّث الذاكرة بانتظام مع تطور المشاريع وتغير المتطلبات

- **قدّم أمثلة ملموسة**: ضمّن مقاطع كود وسيناريوهات محددة

### ما يجب تجنبه - المحظورات

- **لا تخزّن الأسرار**: لا تضمّن أبداً مفاتيح API أو كلمات المرور أو الرموز أو بيانات الاعتماد

- **لا تضمّن بيانات حساسة**: لا معلومات تعريف شخصية (PII) أو معلومات خاصة أو أسرار ملكية

- **لا تكرر المحتوى**: استخدم الاستيراد (`@path`) للإشارة إلى التوثيق الموجود بدلاً من ذلك

- **لا تصف ما يستطيع Claude قراءته بنفسه**: تخطَّ النظرات العامة على المعمارية وتخطيطات الملفات، لأن Claude يقرأ المستودع. ولا تضف `IMPORTANT` أو أحرفاً كبيرة (`ALL CAPS`) إلى سطر يغفله Claude باستمرار: قصّر الملف، أو حوّل القاعدة التي لا تقبل التهاون إلى خطاف (hook) أو قاعدة رفض (deny rule)

- **لا تكن غامضاً**: تجنب العبارات العامة مثل "follow best practices" أو "write good code"

- **لا تجعله طويلاً جداً**: استهدف **أقل من 200 سطر** لكل ملف `CLAUDE.md`. الملفات الأطول عند التشغيل لا تزال تُحمّل بالكامل، لكن الالتزام بالتعليمات ينخفض — راجع [إبقاء ملف CLAUDE.md صغير الحجم](#إبقاء-ملف-claudemd-صغير-الحجم) أدناه

- **لا تفرط في التنظيم**: استخدم التسلسل الهرمي بشكل استراتيجي؛ لا تنشئ تجاوزات مفرطة للمجلدات الفرعية

- **لا تنسَ التحديث**: الذاكرة القديمة قد تسبب ارتباكاً وممارسات متقادمة

- **لا تتجاوز حدود التداخل**: يدعم استيراد الذاكرة عمقاً أقصى يبلغ 4 قفزات

### إبقاء ملف CLAUDE.md صغير الحجم

توجيهات Anthropic الحالية هي عكس "ضع كل شيء في `CLAUDE.md`". يُحمّل الملف في **كل** جلسة، لذا فإن كل سطر تضيفه هو سطر ينافس على الانتباه في مهام لا علاقة له بها.

**قاعدة عامة: أبقِ ملف `CLAUDE.md` أقل من 200 سطر.** ملف `CLAUDE.md` الذي يُحمّل عند التشغيل لا يزال يُحمّل بالكامل (حتى 4 MiB؛ يتخطى Claude Code الملف الأكبر)، لكن الالتزام بالتعليمات يتدهور كلما نما الملف. أما ملفات `CLAUDE.md` للمجلدات الفرعية والقواعد المحددة بمسار، التي تُحمّل عند الطلب، فتُقتطع عند حد لكل ملف (v2.1.309): راجع [التسلسل الهرمي للذاكرة في Claude Code](#التسلسل-الهرمي-للذاكرة-في-claude-code).

عندما يبدأ في النمو، انقل المحتوى للخارج بدلاً من تقليم النصوص:

| المحتوى | أين ينتمي | لماذا |
|---------|-----------|-------|
| إجراءات متعددة الخطوات | [مهارة](../03-skills/) | تُحمّل عند الطلب، فقط عندما تكون ذات صلة |
| قواعد خاصة بمجلد أو نوع ملف | `.claude/rules/*.md` مع frontmatter `paths:` | مقيدة بـ glob؛ تُحمّل فقط عند لمس الملفات المطابقة |
| المواد المرجعية والأمثلة الطويلة | مجلد `references/` للمهارة | تُقرأ فقط عندما تحتاجها المهارة |
| أشياء يجب أن يتذكرها Claude *عنك* | الذاكرة التلقائية (مفعّلة افتراضياً) | تُكتب وتُحمّل تلقائياً |

> **ملاحظة**: تنظم استيرادات `@path` ملف `CLAUDE.md` الكبير ولكنها **لا** توفر السياق — فالملفات المستوردة تُسحب في وقت التحميل بنفس الطريقة تماماً. التقسيم إلى قواعد محددة بمسار هو ما يقلل فعلياً مما يُحمّل.

يفحص `/doctor` (v2.1.206+) تكوينك ويقترح تقليصات عندما ينمو `CLAUDE.md` إلى ما بعد حد الفائدة.

### لا تكتب تذكيرات التحقق

شجعت الإرشادات القديمة على أسطر مثل "always run the tests before saying you're done" أو "double-check your work". في **Claude Opus 5 وFable 5 تسبب هذه الآن تحققاً مفرطاً (over-verification)** — حيث يعيد Claude فحص عمل كان صحيحاً بالفعل، مما يستهلك الأدوار والرموز.

أزالت Anthropic أكثر من 80% من موجه النظام الخاص بـ Claude Code لجيل Claude 5 دون أي تراجع مقاس. وينطبق المبدأ نفسه على ملف `CLAUDE.md` الخاص بك: فضّل ذكر الهدف وترك Claude يمارس حكمه على تعداد الفحوصات التي يجب أن يجريها.

احذف تذكيرات التحقق من ملفات `CLAUDE.md` الموجودة التي تستهدف Opus 5 أو Fable 5. احتفظ بمتطلبات المشروع غير البديهية حقاً — فـ "integration tests need Docker running" هي معلومة، وليست تذكيراً.

### نصائح إدارة الذاكرة

**اختر مستوى الذاكرة المناسب:**

| حالة الاستخدام | مستوى الذاكرة | المبرر |
|----------------|---------------|--------|
| سياسة الأمان للشركة | السياسة المدارة | تنطبق على جميع المشاريع على مستوى المؤسسة |
| دليل نمط الكود للفريق | المشروع | مشتركة مع الفريق عبر git |
| اختصارات المحرر المفضلة لديك | المستخدم | تفضيل شخصي، غير مشترك |
| معايير وحدة API | المجلد | خاصة بتلك الوحدة فقط |

**سير عمل التحديث السريع:**

1. للقواعد الفردية: استخدم `/memory` لفتح المحرر، أو اطلب حوارياً
2. للتغييرات المتعددة: استخدم `/memory` لفتح المحرر
3. للإعداد الأولي: استخدم `/init` لإنشاء القالب

**أفضل ممارسات الاستيراد:**

```markdown
# Good: Reference existing docs
@README.md
@docs/architecture.md
@package.json

# Avoid: Copying content that exists elsewhere
# Instead of copying README content into CLAUDE.md, just import it
```

## تعليمات التثبيت

### إعداد ذاكرة المشروع

#### الطريقة 1: استخدام أمر `/init` (موصى به)

أسرع طريقة لإعداد ذاكرة المشروع:

1. **انتقل إلى مجلد مشروعك:**
   ```bash
   cd /path/to/your/project
   ```

2. **شغّل أمر init في Claude Code:**
   ```bash
   /init
   ```

3. **سينشئ Claude ملف `CLAUDE.md` ويملؤه** ببنية قالب

4. **خصّص الملف المولّد** ليتناسب مع احتياجات مشروعك

5. **أودع في git:**
   ```bash
   git add CLAUDE.md
   git commit -m "Initialize project memory with /init"
   ```

#### الطريقة 2: الإنشاء اليدوي

إذا كنت تفضل الإعداد اليدوي:

1. **أنشئ ملف `CLAUDE.md` في جذر مشروعك:**
   ```bash
   cd /path/to/your/project
   touch CLAUDE.md
   ```

2. **أضف معايير المشروع:**
   ```bash
   cat > CLAUDE.md << 'EOF'
   # Project Configuration

   ## Project Overview
   - **Name**: Your Project Name
   - **Tech Stack**: List your technologies
   - **Team Size**: Number of developers

   ## Development Standards
   - Your coding standards
   - Naming conventions
   - Testing requirements
   EOF
   ```

3. **أودع في git:**
   ```bash
   git add CLAUDE.md
   git commit -m "Add project memory configuration"
   ```

### إعداد الذاكرة الشخصية

1. **أنشئ مجلد `~/.claude`:**
   ```bash
   mkdir -p ~/.claude
   ```

2. **أنشئ ملف `CLAUDE.md` الشخصي:**
   ```bash
   touch ~/.claude/CLAUDE.md
   ```

3. **أضف تفضيلاتك:**
   ```bash
   cat > ~/.claude/CLAUDE.md << 'EOF'
   # My Development Preferences

   ## About Me
   - Experience Level: [Your level]
   - Preferred Languages: [Your languages]
   - Communication Style: [Your style]

   ## Code Preferences
   - [Your preferences]
   EOF
   ```

### إعداد الذاكرة الخاصة بالمجلد

1. **أنشئ ذاكرة لمجلدات محددة:**
   ```bash
   mkdir -p /path/to/directory/.claude
   touch /path/to/directory/CLAUDE.md
   ```

2. **أضف القواعد الخاصة بالمجلد:**
   ```bash
   cat > /path/to/directory/CLAUDE.md << 'EOF'
   # [Directory Name] Standards

   This file supplements root CLAUDE.md for this directory. Memory files are
   concatenated, not overridden — Claude Code loads this file on demand when it
   reads, writes, or edits files in this directory.

   ## [Specific Standards]
   EOF
   ```

3. **أودع في نظام التحكم بالإصدارات:**
   ```bash
   git add /path/to/directory/CLAUDE.md
   git commit -m "Add [directory] memory configuration"
   ```

### التحقق من الإعداد

1. **تحقق من مواقع الذاكرة:**
   ```bash
   # ذاكرة جذر المشروع
   ls -la ./CLAUDE.md

   # الذاكرة الشخصية
   ls -la ~/.claude/CLAUDE.md
   ```

2. **سيحمّل Claude Code هذه الملفات تلقائياً** عند بدء جلسة

3. **اختبر مع Claude Code** ببدء جلسة جديدة في مشروعك

## التوثيق الرسمي

للحصول على أحدث المعلومات، راجع توثيق Claude Code الرسمي:

- **[توثيق الذاكرة](https://code.claude.com/docs/en/memory)** - مرجع نظام الذاكرة الكامل
- **[مرجع أوامر الشرطة المائلة](https://code.claude.com/docs/en/interactive-mode)** - جميع الأوامر المدمجة بما في ذلك `/init` و`/memory`
- **[مرجع واجهة سطر الأوامر (CLI)](https://code.claude.com/docs/en/cli-reference)** - توثيق واجهة سطر الأوامر

### التفاصيل التقنية الرئيسية من التوثيق الرسمي

**تحميل الذاكرة:**

- تُحمّل ملفات `CLAUDE.md` في مجلد العمل وفوقه، والقواعد غير المقيدة، وبداية `MEMORY.md` تلقائياً عند تشغيل Claude Code
- يتنقل Claude صعوداً من مجلد العمل الحالي لاكتشاف ملفات `CLAUDE.md`
- تُكتشف ملفات الشجرة الفرعية وتُحمّل سياقياً عند الوصول إلى تلك المجلدات

**صيغة الاستيراد:**

- استخدم `@path/to/file` لتضمين محتوى خارجي (مثل `@~/.claude/my-project-instructions.md`)
- يدعم المسارات النسبية والمطلقة (تُحل المسارات النسبية نسبةً إلى الملف الذي يحتوي على الاستيراد، وليس مجلد العمل)
- الاستيراد المتداخل مدعوم بعمق أقصى يبلغ 4 قفزات
- الاستيرادات الخارجية لأول مرة تطلق حوار موافقة
- لا يتم تقييمها داخل مقاطع الكود المضمنة أو كتل الكود في Markdown
- تضمّن المحتوى المشار إليه تلقائياً في سياق Claude

**ترتيب تحميل `CLAUDE.md`** (مدمجة في السياق، وليست تجاوزاً صارماً — راجع [التسلسل الهرمي للذاكرة في Claude Code](#التسلسل-الهرمي-للذاكرة-في-claude-code) أعلاه):

1. السياسة المدارة (تُحمّل أولاً)
2. قواعد مستوى المستخدم (`~/.claude/rules/`)
3. ذاكرة المستخدم
4. قواعد المشروع (`.claude/rules/`)
5. ذاكرة المشروع
6. الذاكرة المحلية للمشروع (تُحمّل أخيراً)

الذاكرة التلقائية هي آلية منفصلة (`~/.claude/projects/<project>/memory/`)، وليست جزءاً من ترتيب الدمج هذا.

## روابط المفاهيم ذات الصلة

### نقاط التكامل
- [بروتوكول MCP](../05-mcp/) - الوصول إلى البيانات الحية جنباً إلى جنب مع الذاكرة
- [أوامر الشرطة المائلة](../01-slash-commands/) - اختصارات خاصة بالجلسة
- [المهارات](../03-skills/) - سير عمل مؤتمت مع سياق الذاكرة

### ميزات Claude ذات الصلة
- [ذاكرة Claude Web](https://claude.ai) - التوليف التلقائي
- [توثيق الذاكرة الرسمي](https://code.claude.com/docs/en/memory) - توثيق Anthropic

---

**آخر تحديث**: 1 نوفمبر 2026
**إصدار Claude Code**: 2.1.316
**المصادر**:
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/memory#agents-md
- https://code.claude.com/docs/en/memory#when-agents-md-support-is-unavailable
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
- https://code.claude.com/docs/en/sub-agents#enable-persistent-memory
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/claude-directory
- https://code.claude.com/docs/en/memory#deploy-organization-wide-claude-md
- https://code.claude.com/docs/en/memory#exclude-specific-claude-md-files
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/memory#claude-ignores-the-end-of-my-subdirectory-claude-md
- https://code.claude.com/docs/en/memory#how-it-works
- https://code.claude.com/docs/en/memory#path-specific-rules
- https://code.claude.com/docs/en/memory#how-claude-md-files-load
- https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install
- https://code.claude.com/docs/en/best-practices
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
