<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# دليل مهارات الوكلاء (Agent Skills)

مهارات الوكلاء (Agent Skills) هي قدرات قابلة لإعادة الاستخدام ومبنية على نظام الملفات، توسّع وظائف Claude. وهي تحزم الخبرات المتخصصة في مجال معين، وسير العمل، وأفضل الممارسات في مكونات قابلة للاكتشاف يستخدمها Claude تلقائياً عندما تكون ذات صلة.

## نظرة عامة

**مهارات الوكلاء (Agent Skills)** هي قدرات معيارية تحوّل الوكلاء ذوي الأغراض العامة إلى متخصصين. وعلى عكس المطالبات (prompts) — وهي تعليمات على مستوى المحادثة لمهام لمرة واحدة — تُحمَّل المهارات عند الطلب وتلغي الحاجة إلى تكرار تقديم التوجيهات نفسها عبر محادثات متعددة.

### الفوائد الرئيسية

- **تخصيص Claude**: تكييف القدرات للمهام المتخصصة في مجال معين
- **تقليل التكرار**: أنشئها مرة واحدة، واستخدمها تلقائياً عبر المحادثات
- **تركيب القدرات**: اجمع بين المهارات لبناء سير عمل معقد
- **توسيع نطاق سير العمل**: أعد استخدام المهارات عبر مشاريع وفرق متعددة
- **الحفاظ على الجودة**: أدمج أفضل الممارسات مباشرة في سير عملك

تتبع المهارات المعيار المفتوح [Agent Skills](https://agentskills.io)، الذي يعمل عبر أدوات ذكاء اصطناعي متعددة. ويوسّع Claude Code هذا المعيار بميزات إضافية مثل التحكم في الاستدعاء، والتنفيذ عبر الوكلاء الفرعيين (subagents)، وحقن السياق الديناميكي.

> **ملاحظة**: دُمجت أوامر slash المخصصة في المهارات. لا تزال ملفات `.claude/commands/` تعمل وتدعم حقول البيانات الوصفية (frontmatter) نفسها. يُوصى باستخدام المهارات للتطوير الجديد. وعندما يوجد كلاهما في المسار نفسه (مثلاً `.claude/commands/review.md` و`.claude/skills/review/SKILL.md`)، تكون الأولوية للمهارة.

## كيف تعمل المهارات: الكشف التدريجي (Progressive Disclosure)

تعتمد المهارات بنية **الكشف التدريجي** — حيث يحمّل Claude المعلومات على مراحل حسب الحاجة، بدلاً من استهلاك السياق مسبقاً. يتيح ذلك إدارة فعالة للسياق مع الحفاظ على قابلية توسع غير محدودة.

### ثلاثة مستويات للتحميل

```mermaid
graph TB
    subgraph "Level 1: Metadata (Always Loaded)"
        A["YAML Frontmatter"]
        A1["~100 tokens per skill"]
        A2["name + description"]
    end

    subgraph "Level 2: Instructions (When Triggered)"
        B["SKILL.md Body"]
        B1["Under 5k tokens"]
        B2["Workflows & guidance"]
    end

    subgraph "Level 3: Resources (As Needed)"
        C["Bundled Files"]
        C1["Effectively unlimited"]
        C2["Scripts, templates, docs"]
    end

    A --> B
    B --> C
```

| المستوى | متى يُحمَّل | تكلفة الرموز (Tokens) | المحتوى |
|-------|------------|------------|---------|
| **المستوى 1: البيانات الوصفية** | دائماً (عند بدء التشغيل) | ~100 رمز لكل مهارة | `name` و`description` من مقدمة YAML |
| **المستوى 2: التعليمات** | عند تفعيل المهارة | أقل من 5 آلاف رمز | متن SKILL.md بالتعليمات والتوجيهات |
| **المستوى 3+: الموارد** | حسب الحاجة | غير محدود فعلياً | ملفات مرفقة تُنفَّذ عبر bash دون تحميل محتواها في السياق |

يبقي هذا المهارات خفيفة الوزن — يعرف Claude فقط بوجود كل مهارة ومتى يستخدمها حتى تُفعَّل فعلياً — لكنها ليست مجانية تماماً: فكل مهارة مدرجة تضيف وصفها إلى السياق في كل دورة محادثة.

## عملية تحميل المهارة

```mermaid
sequenceDiagram
    participant User
    participant Claude
    participant System
    participant SkillInst as Skill Instructions
    participant SkillRes as Skill Resources

    User->>Claude: "Review this code for security issues"
    Claude->>System: Check available skills (metadata)
    System-->>Claude: Skill descriptions loaded at startup
    Claude->>Claude: Match request to skill description
    Claude->>SkillInst: Read code-review-specialist/SKILL.md
    SkillInst-->>Claude: Level 2: Instructions loaded
    Claude->>Claude: Determine: Need templates?
    Claude->>SkillRes: Read templates/checklist.md
    SkillRes-->>Claude: Level 3: Template loaded
    Claude->>Claude: Execute skill instructions
    Claude->>User: Comprehensive code review
```

## أنواع المهارات ومواقعها

| النوع | الموقع | النطاق | مشتركة | الأنسب لـ |
|------|----------|-------|--------|----------|
| **المؤسسة (Enterprise)** | الإعدادات المُدارة | جميع مستخدمي المؤسسة | نعم | معايير على مستوى المؤسسة |
| **الشخصية (Personal)** | `~/.claude/skills/<skill-name>/SKILL.md` | فردي | لا | سير العمل الشخصي |
| **المشروع (Project)** | `.claude/skills/<skill-name>/SKILL.md` | الفريق | نعم (عبر git) | معايير الفريق |
| **الإضافة (Plugin)** | `<plugin>/skills/<skill-name>/SKILL.md` | حيثما تكون مفعّلة | يعتمد | مرفقة مع الإضافات |

عندما تشترك مهارات في الاسم نفسه عبر مستويات مختلفة، تفوز المواقع ذات الأولوية الأعلى: **المؤسسة > الشخصية > المشروع**. وإذا وُجد الاسم نفسه في `~/.claude/skills/` و`.claude/skills/`، تعمل المهارة الشخصية. لتغيير ظهور مهارة ما (وليس أولويتها)، استخدم إعداد `skillOverrides` (v2.1.129+) — راجع [التحكم في ظهور المهارات (`skillOverrides`)](#التحكم-في-ظهور-المهارات-skilloverrides). تستخدم مهارات الإضافات مساحة اسم `plugin-name:skill-name`، لذا لا يمكن أن تتعارض.

> **اكتشاف المهارات لدى الوكلاء الفرعيين (v2.1.133+)**: أصبحت الوكلاء الفرعية (Subagents) تكتشف مهارات المشروع والمستخدم والإضافات عبر أداة Skill بالطريقة نفسها التي تفعلها الجلسة الرئيسية. في الإصدارات السابقة كانت الوكلاء الفرعية مقصورة على مجموعتها المدمجة فقط، مما كان يؤدي إلى تدهور سير العمل الذي يجمع بين المهارات والوكلاء الفرعيين بصمت؛ بدءاً من v2.1.133 أصبح كتالوج المهارات نفسه مرئياً لكليهما.

### الاكتشاف التلقائي

**المجلدات المتداخلة**: عند العمل مع ملفات في مجلدات فرعية، يكتشف Claude Code تلقائياً المهارات من مجلدات `.claude/skills/` المتداخلة. على سبيل المثال، إذا كنت تعدّل ملفاً في `packages/frontend/`، يبحث Claude Code أيضاً عن مهارات في `packages/frontend/.claude/skills/`. يدعم هذا إعدادات monorepo حيث تمتلك الحزم مهاراتها الخاصة. عندما تحمل مهارة متداخلة الاسم نفسه لمهارة في جذر المستودع، **تُحمَّل كلتاهما**: بالنسبة لمهارة `deploy` في الجذر وفي `apps/web/.claude/skills/`، يشغّل `/deploy` مهارة الجذر ويشغّل `/apps/web:deploy` المهارة المتداخلة. ويضيف سجل التغييرات استثناءين لا تذكرهما وثائق المهارات بعد: مع تفعيل Bash sandbox (v2.1.319+)، لا تُحمَّل المهارات الموجودة في مجلدات `.claude/skills` المتداخلة أسفل مجلد البداية إلا إذا بدأت Claude Code في ذلك المجلد أو استخدمت `/cd` إليه؛ ولم تعد مجلدات `.claude/skills` داخل `~/.claude/plugins` تُحمَّل عندما يعمل Claude على ملفات هناك (v2.1.321+).

**مجلدات `--add-dir`**: تُحمَّل المهارات من المجلدات المضافة عبر `--add-dir` تلقائياً مع اكتشاف التغييرات المباشر. أي تعديلات على ملفات المهارات في تلك المجلدات تسري فوراً دون إعادة تشغيل Claude Code. وإذا كانت لمهارة في مجلد مضاف الاسم نفسه لمهارة مؤسسة أو شخصية أو مشروع، أو مهارة من مجلد أُضيف سابقاً، فإنها تعمل تحت اسم مسبوق ببادئة بدلاً من ذلك. على سبيل المثال، مع `--add-dir ../cli` ووجود مهارة `verify` في كلا المكانين، يشغّل `/verify` مهارة مشروعك ويشغّل `/cli:verify` المهارة من `../cli` (v2.1.309+).

**إعادة تحميل المهارات**: يعيد الأمر `/reload-skills` (أُضيف في v2.1.152) فحص جميع مجلدات المهارات دون إعادة تشغيل الجلسة — وهو مفيد بعد إضافة أو تعديل مهارة لم يلتقطها الاكتشاف المباشر. كما يمكن لـ `SessionStart` hook تشغيل إعادة الفحص نفسها بإرجاع `reloadSkills: true` (راجع [الخطافات (Hooks)](../06-hooks/README.md)).

**ميزانية الوصف**: تُقيَّد أوصاف المهارات (بيانات المستوى 1 الوصفية) بنسبة **1% من نافذة السياق** (البديل الاحتياطي: **8,000 حرف**). إذا كان لديك العديد من المهارات المثبتة، فقد تُختصر الأوصاف. تُدرج أسماء جميع المهارات دائماً، لكن الأوصاف تُقتطع لتناسب الميزانية. ضع حالة الاستخدام الرئيسية في بداية الوصف. يمكنك تجاوز الميزانية عبر متغير البيئة `SLASH_COMMAND_TOOL_CHAR_BUDGET`.

## إنشاء مهارات مخصصة

### بنية المجلد الأساسية

```
my-skill/
├── SKILL.md           # Main instructions (required)
├── template.md        # Template for Claude to fill in
├── examples/
│   └── sample.md      # Example output showing expected format
└── scripts/
    └── validate.sh    # Script Claude can execute
```

### تنسيق SKILL.md

```yaml
---
name: your-skill-name
description: Brief description of what this Skill does and when to use it
---

# Your Skill Name

## Instructions
Provide clear, step-by-step guidance for Claude.

## Examples
Show concrete examples of using this Skill.
```

### الحقول الموصى بها

- **description** (موصى به): ما الذي تفعله المهارة ومتى تُستخدم. إذا حُذف، يستخدم Claude Code أول سطر غير فارغ من محتوى markdown. يُقتطع النص المجمّع لـ `description` + `when_to_use` عند **1,536 حرفاً** في قائمة المهارات (قابل للتخصيص عبر `skillListingMaxDescChars`). هذا ما يطابقه Claude ليقرر متى يفعّل المهارة.
- **name** (اختياري): الافتراضي هو **اسم مجلد** المهارة. عند تزويده، يحدد اسم العرض — الأحرف الصغيرة والأرقام والواصلات فقط (بحد أقصى 64 حرفاً) هو الشكل الموصى به والقابل للنقل (وهو مطلوب لـ claude.ai وSkills API). يتخطى Claude Code نفسه (v2.1.299+) أي مهارة أو أمر يحتوي اسمه على أحرف مخفية أو مبدِّلة للاتجاه أو شبيهة بالفراغ، أو `<` أو `>`، أو يتجاوز 256 حرفاً، حتى تعيد تسميته. في Claude Code، الاسمان `anthropic-skills` و`synced` محجوزان ولا يُحمَّلان خارج إضافة؛ أما الحظر الأشد على "anthropic" أو "claude" فينطبق على المهارات المرفوعة إلى claude.ai أو عبر Skills API. بالنسبة لمهارات الإضافات، يحدد `name` أيضاً الجزء الأخير من الأمر.

جميع حقول frontmatter في SKILL.md اختيارية؛ ويُعد `description` الحقل الوحيد الموصى به.

### حقول Frontmatter الاختيارية

```yaml
---
name: my-skill
description: What this skill does and when to use it
argument-hint: "[filename] [format]"        # Hint for autocomplete
disable-model-invocation: true              # Only user can invoke
user-invocable: false                       # Hide from slash menu
allowed-tools: Read, Grep, Glob             # Pre-approve these tools (no permission prompts) while the skill runs
disallowed-tools: Write, Edit               # Remove specific tools while active (v2.1.152)
model: opus                                 # Specific model to use
effort: high                                # Effort for the rest of the turn (low, medium, high, xhigh, max)
context: fork                               # Run in isolated subagent
agent: Explore                              # Which agent type (with context: fork)
background: false                           # Fork skills run in background (default true); false = foreground
shell: bash                                 # Shell for commands: bash (default) or powershell
hooks:                                      # Hooks registered when the skill is invoked
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate.sh"
paths: "src/api/**/*.ts"               # Glob patterns limiting when skill activates
---
```

| الحقل | الوصف |
|-------|-------------|
| `name` | موصى به (قابل للنقل): أحرف صغيرة وأرقام وواصلات فقط (بحد أقصى 64 حرفاً). الاسمان `anthropic-skills` و`synced` محجوزان في Claude Code. |
| `description` | ما الذي تفعله المهارة ومتى تُستخدم. يُقتطع النص المجمّع لـ `description` + `when_to_use` عند 1,536 حرفاً في قائمة المهارات (قابل للتخصيص عبر `skillListingMaxDescChars`). ضروري لمطابقة الاستدعاء التلقائي. تُعرض أقواس الزاوية كـ `&lt;` و`&gt;`، لذا اكتب العنصر النائب بصيغة `[branch]` أو ضعه في `argument-hint`. |
| `when_to_use` | سياق إضافي لمتى ينبغي لـ Claude استدعاء المهارة. يُلحق بـ `description` في قائمة المهارات ويُحتسب ضمن حد 1,536 حرفاً. |
| `argument-hint` | تلميح يظهر في قائمة الإكمال التلقائي لـ `/` (مثلاً `"[filename] [format]"`). |
| `disable-model-invocation` | `true` = المستخدم فقط يمكنه الاستدعاء عبر `/name`. لن يستدعيها Claude تلقائياً أبداً. |
| `user-invocable` | `false` = مخفية من قائمة `/`. يمكن لـ Claude فقط استدعاؤها تلقائياً. |
| `allowed-tools` | قائمة مفصولة بفواصل للأدوات التي قد تستخدمها المهارة دون مطالبات إذن. عندما تدرج الإعدادات المُدارة `hooks` ضمن `strictPluginOnlyCustomization`، تفقد المهارة الشخصية أو مهارة المشروع التي تعلن عن `hooks` في frontmatter هذه الموافقة المسبقة (v2.1.304)؛ أزل `hooks` منها أو انقلها إلى إضافة. |
| `disallowed-tools` | قائمة مفصولة بفواصل للأدوات المراد إزالتها أثناء نشاط المهارة (مكمّلة لـ `allowed-tools`). أُضيفت في v2.1.152. |
| `model` | تجاوز النموذج أثناء نشاط المهارة (مثلاً `opus`، `sonnet`). |
| `effort` | مستوى الجهد لبقية الدورة الحالية (مع `context: fork`، يُطبَّق على مستوى الوكيل الفرعي المتفرع بدلاً من ذلك). يتجاوز مستوى جهد الجلسة ولكن ليس متغير البيئة `CLAUDE_CODE_EFFORT_LEVEL`. القيم: `low`، `medium`، `high`، `xhigh`، أو `max` — جميع الخمس مدعومة على Fable 5.2، Fable 5.1، Fable 5، Opus 5.5، Sonnet 5.5، Haiku 5.5، Opus 5، Sonnet 5، Opus 4.8، وOpus 4.7. الجهد الافتراضي هو `high` على كل نموذج يدعم الجهد، باستثناء Fable 5.2 وOpus 5.5 وSonnet 5.5 وHaiku 5.5 التي يكون افتراضيها `medium`، وOpus 4.7 الذي يكون افتراضيه `xhigh`. |
| `context` | `fork` لتشغيل المهارة في سياق وكيل فرعي متفرع مع نافذة سياق خاصة به. |
| `agent` | نوع الوكيل الفرعي عند استخدام `context: fork` (مثلاً `Explore`، `Plan`، `general-purpose`). |
| `background` | ذو معنى فقط مع `context: fork`. الافتراضي هو `true` لمهارات `context: fork`، لذا تعمل في الخلفية؛ اضبط `false` لتشغيلها في المقدمة. أُضيف في v2.1.218. |
| `shell` | الصدفة (Shell) المستخدمة لاستبدالات `` !`command` `` والسكربتات: `bash` (الافتراضي) أو `powershell`. |
| `hooks` | الخطافات المسجلة عند استدعاء المهارة (التنسيق نفسه لخطافات الإعدادات؛ أي حدث). تبقى نشطة لبقية الجلسة. منذ v2.1.304 يمكن لمهارات مصدر واحد (مشروعك، مجلد مهاراتك الشخصية، أو إضافة) تسجيل 1,024 خطافاً و16,384 حرف مطابقة كحد أقصى لكل جلسة؛ بعد ذلك تعمل المهارة دون خطافات frontmatter الخاصة بها (تحقق باستخدام `/hooks`). |
| `paths` | أنماط Glob التي تحد متى تُفعَّل المهارة تلقائياً. سلسلة مفصولة بفواصل أو قائمة YAML. الأنماط نسبية إلى مجلد العمل الحالي لـ Claude، والملفات خارجه — مثل worktree شقيق مضاف عبر `/add-dir` — لا تطابق (ابدأ Claude Code هناك أو استخدم `/cd`). التنسيق نفسه للقواعد الخاصة بالمسار. |
| `arguments` | يعلن عن المعاملات (arguments) التي تقبلها المهارة، للإكمال التلقائي واستبدال المعاملات. تُملأ أول 64 اسماً فقط، كل منها بحد أقصى 64 حرفاً (v2.1.301). |
| `metadata` | خريطة مفتاح/قيمة حرة لتوثيقك الخاص (مثلاً `version`، `author`). يمررها Claude Code كما هي. |
| `license` | معرّف الترخيص للمهارة (مثلاً `MIT`). |
| `compatibility` | بيان توافق نصي حر، حتى 500 حرف. يقبله Claude Code لكنه لا يتصرف بناءً عليه. |

> **ملاحظة**: الحقول `name` و`description` و`license` و`compatibility` و`metadata` و`allowed-tools` فقط صالحة للمهارات المرفوعة إلى claude.ai أو المنشأة عبر Skills API. الحقول الأخرى في هذا الجدول خاصة بـ Claude Code.

منذ v2.1.218، تقبل حقول frontmatter المنطقية أيضاً `yes`/`no` و`on`/`off` و`1`/`0` (غير حساسة لحالة الأحرف) بالإضافة إلى `true`/`false`.

## أنواع محتوى المهارة

يمكن أن تحتوي المهارات على نوعين من المحتوى، كل منهما مناسب لأغراض مختلفة:

### المحتوى المرجعي (Reference Content)

يضيف معرفة يطبقها Claude على عملك الحالي — اصطلاحات، أنماط، أدلة أسلوب، معرفة بالمجال. يعمل مضمّناً داخل سياق محادثتك.

```yaml
---
name: api-conventions
description: API design patterns for this codebase
---

When writing API endpoints:
- Use RESTful naming conventions
- Return consistent error formats
- Include request validation
```

### محتوى المهام (Task Content)

تعليمات خطوة بخطوة لإجراءات محددة. غالباً ما يُستدعى مباشرة عبر `/skill-name`.

```yaml
---
name: deploy
description: Deploy the application to production
context: fork
disable-model-invocation: true
---

Deploy the application:
1. Run the test suite
2. Build the application
3. Push to the deployment target
```

## التحكم في استدعاء المهارات

افتراضياً، يمكنك أنت وClaude استدعاء أي مهارة. يتحكم حقلان في frontmatter في أوضاع الاستدعاء الثلاثة:

| Frontmatter | يمكنك الاستدعاء | يمكن لـ Claude الاستدعاء |
|---|---|---|
| (الافتراضي) | نعم | نعم |
| `disable-model-invocation: true` | نعم | لا |
| `user-invocable: false` | لا | نعم |

**استخدم `disable-model-invocation: true`** لسير العمل ذي الآثار الجانبية: `/commit`، `/deploy`، `/send-slack-message`. لا تريد أن يقرر Claude النشر لمجرد أن كودك يبدو جاهزاً.

**استخدم `user-invocable: false`** للمعرفة الخلفية غير القابلة للتنفيذ كأمر. مهارة `legacy-system-context` تشرح كيف يعمل نظام قديم — مفيدة لـ Claude، لكنها ليست إجراءً ذا معنى للمستخدمين.

## استبدال السلاسل النصية (String Substitutions)

تدعم المهارات قيماً ديناميكية تُحلّ قبل وصول محتوى المهارة إلى Claude:

| المتغير | الوصف |
|----------|-------------|
| `$ARGUMENTS` | جميع المعاملات الممررة عند استدعاء المهارة |
| `$ARGUMENTS[N]` أو `$N` | الوصول إلى معامل محدد بالفهرس (يبدأ من 0) |
| `${CLAUDE_SESSION_ID}` | معرّف الجلسة الحالية |
| `${CLAUDE_SKILL_DIR}` | المجلد الذي يحتوي على ملف SKILL.md الخاص بالمهارة |
| `${CLAUDE_PROJECT_DIR}` | المسار المطلق لجذر المشروع. قابل للاستخدام في متن المهارة وفي `allowed-tools` (v2.1.196) |
| `${CLAUDE_EFFORT}` | مستوى الجهد الحالي (`low`، `medium`، `high`، `xhigh`، أو `max`). مفيد لتفريع سلوك المهارة: مثلاً `[ "${CLAUDE_EFFORT}" = "max" ] && deep_analysis` (v2.1.120+) |
| `` !`command` `` | حقن السياق الديناميكي — يشغّل أمر صدفة ويدمج المخرجات |

**مثال:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue
---

Fix GitHub issue $ARGUMENTS following our coding standards.
1. Read the issue description
2. Implement the fix
3. Write tests
4. Create a commit
```

تشغيل `/fix-issue 123` يستبدل `$ARGUMENTS` بـ `123`.

### تكديس المهارات (Stacking Skills)

يمكنك تكديس مهارات slash في استدعاء واحد في موجه الطرفية، مثل `/write-tests /fix-issue 123`. اعتباراً من v2.1.199، يحمّل هذا جميع المهارات البادئة — الأولى بالإضافة إلى ما يصل إلى 5 مهارات أخرى — ويمرر المعاملات اللاحقة (`123`) إلى كل منها؛ سابقاً كانت المهارة الأولى فقط تُحمَّل. يتوقف التوسيع عند مهارة تعمل كوكيل فرعي متفرع، مثل `/code-review`، وعبر Agent SDK أو `claude -p` تُحمَّل المهارة الأولى فقط. وإذا استُدعيت المهارة نفسها أكثر من مرة، يُزال تكرار محتواها المتطابق (v2.1.202) بدلاً من إلحاقه مرتين.

## حقن السياق الديناميكي

تشغّل صيغة `` !`command` `` أوامر الصدفة قبل إرسال محتوى المهارة إلى Claude:

> **ملاحظة (v2.1.299)**: تعمل خطافات `UserPromptSubmit` قبل توسّع الأمر، لذا فإن أي خطاف يحجب المطالبة يوقف أيضاً تشغيل أوامر `!` هذه.

```yaml
---
name: pr-summary
description: Summarize changes in a pull request
context: fork
agent: Explore
---

## Pull request context
- PR diff: !`gh pr diff`
- PR comments: !`gh pr view --comments`
- Changed files: !`gh pr diff --name-only`

## Your task
Summarize this pull request...
```

تُنفَّذ الأوامر فوراً؛ ولا يرى Claude سوى المخرجات النهائية. افتراضياً، تعمل الأوامر في `bash`. اضبط `shell: powershell` في frontmatter لاستخدام PowerShell بدلاً من ذلك.

## تشغيل المهارات في الوكلاء الفرعيين

أضف `context: fork` لتشغيل مهارة في سياق وكيل فرعي معزول. يصبح محتوى المهارة مهمةً لوكيل فرعي مخصص له نافذة سياق خاصة به، مما يبقي المحادثة الرئيسية مرتبة. اعتباراً من v2.1.218، يكون `background` افتراضياً `true` لمهارات `context: fork`، لذا تعمل في الخلفية؛ اضبط `background: false` في frontmatter لتشغيل مهارة متفرعة في المقدمة بدلاً من ذلك.

> **إصلاح v2.1.145**: كانت المهارة التي تستخدم `context: fork` قد تثير سابقاً حلقة إعادة استدعاء لا نهائية في حالات نادرة. قم بالترقية إلى v2.1.145+ إذا كنت تؤلف مهارات متفرعة أو تعتمد عليها.

يحدد حقل `agent` نوع الوكيل المستخدم:

| نوع الوكيل | الأنسب لـ |
|---|---|
| `Explore` | البحث للقراءة فقط، تحليل قاعدة الكود |
| `Plan` | إنشاء خطط التنفيذ |
| `general-purpose` | المهام الواسعة التي تتطلب جميع الأدوات |
| وكلاء مخصصون | وكلاء متخصصون معرَّفون في إعداداتك |

**مثال frontmatter:**

```yaml
---
context: fork
agent: Explore
---
```

**مثال مهارة كامل:**

```yaml
---
name: topic-research
description: Research a topic thoroughly
context: fork
agent: Explore
---

Research $ARGUMENTS thoroughly:
1. Find relevant files using Glob and Grep
2. Read and analyze the code
3. Summarize findings with specific file references
```

## أمثلة عملية

### المثال 1: مهارة مراجعة الكود (Code Review Skill)

**بنية المجلد:**

```
~/.claude/skills/code-review-specialist/
├── SKILL.md
├── templates/
│   ├── review-checklist.md
│   └── finding-template.md
└── scripts/
    ├── analyze-metrics.py
    └── compare-complexity.py
```

**الملف:** `~/.claude/skills/code-review-specialist/SKILL.md`

```yaml
---
name: code-review-specialist
description: Comprehensive code review with security, performance, and quality analysis. Use when users ask to review code, analyze code quality, evaluate pull requests, or mention code review, security analysis, or performance optimization.
---

# Code Review Skill

This skill provides comprehensive code review capabilities focusing on:

1. **Security Analysis**
   - Authentication/authorization issues
   - Data exposure risks
   - Injection vulnerabilities
   - Cryptographic weaknesses

2. **Performance Review**
   - Algorithm efficiency (Big O analysis)
   - Memory optimization
   - Database query optimization
   - Caching opportunities

3. **Code Quality**
   - SOLID principles
   - Design patterns
   - Naming conventions
   - Test coverage

4. **Maintainability**
   - Code readability
   - Function size (should be < 50 lines)
   - Cyclomatic complexity
   - Type safety

## Review Template

For each piece of code reviewed, provide:

### Summary
- Overall quality assessment (1-5)
- Key findings count
- Recommended priority areas

### Critical Issues (if any)
- **Issue**: Clear description
- **Location**: File and line number
- **Impact**: Why this matters
- **Severity**: Critical/High/Medium
- **Fix**: Code example

For detailed checklists, see [templates/review-checklist.md](templates/review-checklist.md).
```

### المثال 2: مهارة مصوّر قاعدة الكود (Codebase Visualizer Skill)

مهارة تولّد تصورات HTML تفاعلية:

**بنية المجلد:**

```
~/.claude/skills/codebase-visualizer/
├── SKILL.md
└── scripts/
    └── visualize.py
```

**الملف:** `~/.claude/skills/codebase-visualizer/SKILL.md`

````yaml
---
name: codebase-visualizer
description: Generate an interactive collapsible tree visualization of your codebase. Use when exploring a new repo, understanding project structure, or identifying large files.
allowed-tools: Bash(python *)
---

# Codebase Visualizer

Generate an interactive HTML tree view showing your project's file structure.

## Usage

Run the visualization script from your project root:

```bash
python ~/.claude/skills/codebase-visualizer/scripts/visualize.py .
```

This creates `codebase-map.html` and opens it in your default browser.

## What the visualization shows

- **Collapsible directories**: Click folders to expand/collapse
- **File sizes**: Displayed next to each file
- **Colors**: Different colors for different file types
- **Directory totals**: Shows aggregate size of each folder
````

يقوم سكربت Python المرفق بالعمل الثقيل بينما يتولى Claude التنسيق.

### المثال 3: مهارة النشر (يستدعيها المستخدم فقط)

```yaml
---
name: deploy
description: Deploy the application to production
disable-model-invocation: true
allowed-tools: Bash(npm *), Bash(git *)
---

Deploy $ARGUMENTS to production:

1. Run the test suite: `npm test`
2. Build the application: `npm run build`
3. Push to the deployment target
4. Verify the deployment succeeded
5. Report deployment status
```

### المثال 4: مهارة صوت العلامة التجارية (معرفة خلفية)

```yaml
---
name: brand-voice
description: Ensure all communication matches brand voice and tone guidelines. Use when creating marketing copy, customer communications, or public-facing content.
user-invocable: false
---

## Tone of Voice
- **Friendly but professional** - approachable without being casual
- **Clear and concise** - avoid jargon
- **Confident** - we know what we're doing
- **Empathetic** - understand user needs

## Writing Guidelines
- Use "you" when addressing readers
- Use active voice
- Keep sentences under 20 words
- Start with value proposition

For templates, see [templates/](templates/).
```

### المثال 5: مهارة مولّد CLAUDE.md

```yaml
---
name: claude-md
description: Create or update CLAUDE.md files following best practices for optimal AI agent onboarding. Use when users mention CLAUDE.md, project documentation, or AI onboarding.
---

## Core Principles

**LLMs are stateless**: CLAUDE.md is the main project file loaded into every conversation (alongside auto memory and unscoped rules).

### The Golden Rules

1. **Less is More**: Keep each CLAUDE.md under 200 lines
2. **Universal Applicability**: Only include information relevant to EVERY session
3. **Don't Use Claude as a Linter**: Use deterministic tools instead
4. **Never Auto-Generate**: Craft it manually with careful consideration

## Essential Sections

- **Project Name**: Brief one-line description
- **Tech Stack**: Primary language, frameworks, database
- **Development Commands**: Install, test, build commands
- **Critical Conventions**: Only non-obvious, high-impact conventions
- **Known Issues / Gotchas**: Things that trip up developers
```

### المثال 6: مهارة إعادة الهيكلة مع سكربتات

**بنية المجلد:**

```
refactor/
├── SKILL.md
├── references/
│   ├── code-smells.md
│   └── refactoring-catalog.md
├── templates/
│   └── refactoring-plan.md
└── scripts/
    ├── analyze-complexity.py
    └── detect-smells.py
```

**الملف:** `refactor/SKILL.md`

```yaml
---
name: refactor
description: Systematic code refactoring based on Martin Fowler's methodology. Use when users ask to refactor code, improve code structure, reduce technical debt, or eliminate code smells.
---

# Code Refactoring Skill

A phased approach emphasizing safe, incremental changes backed by tests.

## Workflow

Phase 1: Research & Analysis → Phase 2: Test Coverage Assessment →
Phase 3: Code Smell Identification → Phase 4: Refactoring Plan Creation →
Phase 5: Incremental Implementation → Phase 6: Review & Iteration

## Core Principles

1. **Behavior Preservation**: External behavior must remain unchanged
2. **Small Steps**: Make tiny, testable changes
3. **Test-Driven**: Tests are the safety net
4. **Continuous**: Refactoring is ongoing, not a one-time event

For code smell catalog, see [references/code-smells.md](references/code-smells.md).
For refactoring techniques, see [references/refactoring-catalog.md](references/refactoring-catalog.md).
```

## الملفات الداعمة

يمكن أن تتضمن المهارات ملفات متعددة في مجلدها إلى جانب `SKILL.md`. تتيح لك هذه الملفات الداعمة (القوالب، الأمثلة، السكربتات، المستندات المرجعية) إبقاء ملف المهارة الرئيسي مركزاً مع تزويد Claude بموارد إضافية يمكنه تحميلها عند الحاجة.

```
my-skill/
├── SKILL.md              # Main instructions (required, keep under 500 lines)
├── templates/            # Templates for Claude to fill in
│   └── output-format.md
├── examples/             # Example outputs showing expected format
│   └── sample-output.md
├── references/           # Domain knowledge and specifications
│   └── api-spec.md
└── scripts/              # Scripts Claude can execute
    └── validate.sh
```

إرشادات للملفات الداعمة:

- أبقِ `SKILL.md` أقل من **500 سطر**. انقل المواد المرجعية المفصلة والأمثلة الكبيرة والمواصفات إلى ملفات منفصلة.
- أشر إلى الملفات الإضافية من `SKILL.md` باستخدام **مسارات نسبية** (مثلاً `[مرجع API](references/api-spec.md)`).
- تُحمَّل الملفات الداعمة في المستوى 3 (حسب الحاجة)، لذا لا تستهلك السياق حتى يقرأها Claude فعلياً.

## إدارة المهارات

### عرض المهارات المتاحة

اسأل Claude مباشرة:
```
What Skills are available?
```

أو تحقق من نظام الملفات:
```bash
# List personal Skills
ls ~/.claude/skills/

# List project Skills
ls .claude/skills/
```

> **نصيحة (v2.1.121+):** اكتب لتصفية قائمة `/skills` التفاعلية — مفيد عند تثبيت العديد من المهارات.

### اختبار مهارة

طريقتان للاختبار:

**دع Claude يستدعيها تلقائياً** بسؤاله شيئاً يطابق الوصف:
```
Can you help me review this code for security issues?
```

**أو استدعها مباشرة** باسم المهارة:
```
/code-review-specialist src/auth/login.ts
```

> **ملاحظة**: ثُبّتت هذه المهارة المحلية باسم `code-review-specialist` حتى **لا** تتصادم مع مهارة `/code-review` المدمجة (مراجعة تركز على الأخطاء، الاسم المستعار `/review`). إذا نسختها إلى `~/.claude/skills/code-review/` بدلاً من ذلك، فإنها تستبدل `/code-review` المدمجة (مع أن `/review` سيظل يشغّل المدمجة) — احتفظ باللاحقة `-specialist` لتجنب ذلك.

### تحديث مهارة

عدّل ملف `SKILL.md` مباشرة، ثم شغّل `/reload-skills` (v2.1.152+) لإعادة فحص مجلدات المهارات. تعمل إعادة تشغيل Claude Code أيضاً، لكنها غير مطلوبة — تُلتقط المهارات في مجلدات `--add-dir` مباشرة، كما يثير خطاف `SessionStart` الذي يرجع `reloadSkills: true` إعادة الفحص نفسها.

```bash
# Personal Skill
code ~/.claude/skills/my-skill/SKILL.md

# Project Skill
code .claude/skills/my-skill/SKILL.md
```

### تقييد وصول Claude إلى المهارات

ثلاث طرق للتحكم في المهارات التي يمكن لـ Claude استدعاؤها:

**تعطيل جميع المهارات** في `/permissions`:
```
# Add to deny rules:
Skill
```

**السماح بمهارات محددة أو منعها**:
```
# Allow only specific skills
Skill(commit)
Skill(review-pr *)

# Deny specific skills
Skill(deploy *)
```

**إخفاء مهارات فردية** بإضافة `disable-model-invocation: true` إلى frontmatter الخاص بها.

### التحكم في ظهور المهارات (`skillOverrides`)

`skillOverrides` (v2.1.129+) هي خريطة ظهور لكل مهارة، وليست مفتاح أولوية: إنها تحدد كيفية عرض كل مهارة من الإعدادات، دون تعديل SKILL.md الخاص بها. كل مفتاح هو اسم مهارة؛ وتكتبها لك قائمة `/skills` (تُحفظ في `.claude/settings.local.json`). لا تتغير الأولوية — لا تزال المهارة الشخصية تتغلب على مهارة المشروع التي تحمل الاسم نفسه. أضفها إلى `~/.claude/settings.json` أو `.claude/settings.json` الخاص بالمشروع:

```json
{
  "skillOverrides": {
    "deploy": "off",
    "legacy-helper": "name-only"
  }
}
```

القيم المقبولة:

| القيمة | السلوك |
|-------|----------|
| `"on"` (الافتراضي) | يُدرج الاسم والوصف لـ Claude؛ وتظهر في قائمة `/`. |
| `"name-only"` | يُدرج الاسم فقط لـ Claude؛ وتظهر في قائمة `/`. |
| `"user-invocable-only"` | مخفية عن Claude؛ وتظل ظاهرة في قائمة `/`. |
| `"off"` | مخفية عن كل من Claude وقائمة `/`. |

لا تتأثر مهارات الإضافات بـ `skillOverrides`؛ أدرها عبر `/plugin`.

## أفضل الممارسات

### 1. اجعل الأوصاف محددة

- **سيئ (غامض)**: "Helps with documents"
- **جيد (محدد)**: "Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction."

### 2. أبقِ المهارات مركزة

- مهارة واحدة = قدرة واحدة
- ✅ "PDF form filling"
- ❌ "Document processing" (واسع جداً)

### 3. ضمّن مصطلحات التفعيل

أضف كلمات مفتاحية في الأوصاف تطابق طلبات المستخدمين:
```yaml
description: Analyze Excel spreadsheets, generate pivot tables, create charts. Use when working with Excel files, spreadsheets, or .xlsx files.
```

### 4. أبقِ SKILL.md أقل من 500 سطر

انقل المواد المرجعية المفصلة إلى ملفات منفصلة يحمّلها Claude حسب الحاجة.

### 5. أشر إلى الملفات الداعمة

```markdown
## Additional resources

- For complete API details, see [reference.md](reference.md)
- For usage examples, see [examples.md](examples.md)
```

### ما يجب فعله

- استخدم أسماء واضحة ووصفية
- ضمّن تعليمات شاملة
- أضف أمثلة ملموسة
- احزم السكربتات والقوالب ذات الصلة
- اختبر بسيناريوهات حقيقية
- وثّق التبعيات

### ما يجب تجنبه

- لا تنشئ مهارات لمهام لمرة واحدة
- لا تكرر الوظائف الموجودة
- لا تجعل المهارات واسعة جداً
- لا تتخطَّ حقل description
- لا تثبّت مهارات من مصادر غير موثوقة دون تدقيقها

## استكشاف الأخطاء وإصلاحها

### مرجع سريع

| المشكلة | الحل |
|-------|----------|
| Claude لا يستخدم المهارة | اجعل الوصف أكثر تحديداً مع مصطلحات تفعيل |
| ملف المهارة غير موجود | تحقق من المسار: `~/.claude/skills/name/SKILL.md` |
| أخطاء YAML | تحقق من علامات `---`، المسافات البادئة، وعدم وجود tabs |
| تعارض المهارات | استخدم مصطلحات تفعيل مميزة في الأوصاف |
| السكربتات لا تعمل | تحقق من الأذونات: `chmod +x scripts/*.py` |
| Claude لا يرى جميع المهارات | مهارات كثيرة جداً؛ تحقق من `/context` للتحذيرات، ثم شغّل `/skill-doctor` (v2.1.252+) لمعرفة المهارات غير المستخدمة وتكلفتها |

### المهارة لا تتفعل

إذا لم يستخدم Claude مهارتك عند المتوقع:

1. تحقق من أن الوصف يتضمن كلمات مفتاحية يقولها المستخدمون بشكل طبيعي
2. تحقق من ظهور المهارة عند السؤال "What skills are available?"
3. جرّب إعادة صياغة طلبك ليطابق الوصف
4. استدعها مباشرة عبر `/skill-name` للاختبار

### المهارة تتفعل كثيراً جداً

إذا استخدم Claude مهارتك عندما لا تريد ذلك:

1. اجعل الوصف أكثر تحديداً
2. أضف `disable-model-invocation: true` للاستدعاء اليدوي فقط

### Claude لا يرى جميع المهارات

تُحمَّل أوصاف المهارات بنسبة **1% من نافذة السياق** (البديل الاحتياطي: **8,000 حرف**). ويُقيَّد `description` + `when_to_use` لكل إدخال عند 1,536 حرفاً افتراضياً (`skillListingMaxDescChars`). شغّل `/context` للتحقق من التحذيرات حول المهارات المستبعدة. تجاوز الميزانية بمتغير البيئة `SLASH_COMMAND_TOOL_CHAR_BUDGET`.

## الاعتبارات الأمنية

**استخدم المهارات من مصادر موثوقة فقط.** تزود المهارات Claude بقدرات عبر التعليمات والكود — ويمكن لمهارة خبيثة توجيه Claude لاستدعاء أدوات أو تنفيذ كود بطرق ضارة.

**الاعتبارات الأمنية الرئيسية:**

- **التدقيق الشامل**: راجع جميع الملفات في مجلد المهارة
- **المصادر الخارجية محفوفة بالمخاطر**: المهارات التي تجلب من روابط خارجية يمكن اختراقها
- **إساءة استخدام الأدوات**: المهارات الخبيثة يمكنها استدعاء الأدوات بطرق ضارة
- **عاملها كتثبيت البرمجيات**: استخدم المهارات من مصادر موثوقة فقط

### تعطيل استبدال الصدفة في المهارات

تدعم المهارات صيغة `` !`command` `` لحقن مخرجات أوامر الصدفة في المطالبة قبل أن يراها Claude. في البيئات الحساسة أمنياً (عمليات النشر المؤسسية المشتركة، مشغلات CI المقيدة) يمكنك تعطيل هذا الاستبدال تماماً عبر إعداد `disableSkillShellExecution` (أُضيف في **v2.1.91**):

```jsonc
// ~/.claude/settings.json or managed policy
{
  "disableSkillShellExecution": true
}
```

عندما يكون `disableSkillShellExecution` مضبوطاً على `true`، يُستبدل كل مؤشر `` !`command` `` في المهارة بـ `[shell command execution disabled by policy]` بدلاً من تنفيذه — مما يزيل سطح هجوم حقن الصدفة على مستوى المهارة دون تعطيل المهارات نفسها. فكّر في دمج هذا مع قائمة سماح `allowedTools` لتحقيق دفاع متعمق.

### إخفاء المهارات المدمجة (`disableBundledSkills`)

يخفي إعداد `disableBundledSkills` (أُضيف في **v2.1.169**) المهارات وسير العمل والأوامر المدمجة التي تأتي مع Claude Code عن النموذج. استخدمه عندما تكون المهارات المدمجة ضوضاءً لمشروع معين، أو لتقليل سطح مهارات النموذج:

```jsonc
// ~/.claude/settings.json or project .claude/settings.json
{
  "disableBundledSkills": true
}
```

الصيغة المكافئة بمتغير البيئة هي:

```bash
export CLAUDE_CODE_DISABLE_BUNDLED_SKILLS=1
```

## المهارات مقابل الميزات الأخرى

| الميزة | الاستدعاء | الأنسب لـ |
|---------|------------|----------|
| **المهارات (Skills)** | تلقائي أو `/name` | الخبرات القابلة لإعادة الاستخدام، سير العمل |
| **أوامر Slash** | يبدأها المستخدم `/name` | اختصارات سريعة (دُمجت في المهارات) |
| **الوكلاء الفرعيون (Subagents)** | تفويض تلقائي | تنفيذ مهام معزولة |
| **الذاكرة (CLAUDE.md)** | محمّلة دائماً | سياق المشروع الدائم |
| **MCP** | في الوقت الفعلي | الوصول إلى بيانات/خدمات خارجية |
| **الخطافات (Hooks)** | مدفوعة بالأحداث | آثار جانبية مؤتمتة |

## المهارات المدمجة (Bundled Skills)

يأتي Claude Code مع مجموعة من المهارات المدمجة المتاحة دائماً دون تثبيت (أكثرها فائدة مدرجة أدناه؛ راجع [مرجع الأوامر](https://code.claude.com/docs/en/commands) للمجموعة الكاملة):

| المهارة | الوصف |
|-------|-------------|
| `/batch <instruction>` | تنسيق تغييرات متوازية واسعة النطاق عبر قاعدة الكود باستخدام git worktrees |
| `/claude-api` | تحميل مرجع Claude API/SDK؛ يتفعل تلقائياً عند استيراد `anthropic`/`@anthropic-ai/sdk`. يحدّث `/claude-api api-version` كودك إلى إصدار API أحدث مثل `2026-10-21` (v2.1.307+)؛ يتحقق `/claude-api managed-agents-secure [<agent-id>]` من إعدادات Managed Agent مقابل دليل أمان Anthropic دون تغيير أي شيء (يتطلب CLI `ant`، v2.1.304+)؛ يكتشف `/claude-api latency-optimize` أين يجعل كود Claude API المستخدمين ينتظرون ويجرّب إعدادات أسرع مقابل التقييم (v2.1.319+) |
| `/dataviz` | إرشادات تصميم الرسوم البيانية ولوحات المعلومات مع مدقق لوحة ألوان قابل للتشغيل (v2.1.198) |
| `/debug [description]` | استكشاف أخطاء الجلسة الحالية وإصلاحها عبر قراءة سجل التصحيح |
| `/deep-research <question>` | **سير عمل** مدمج، وليس مهارة: يوزع عمليات البحث على الويب ويؤلف تقريراً موثقاً بالمصادر (استدعاء صريح فقط منذ v2.1.218 — لن يفعّله Claude من تلقاء نفسه) |
| `/fewer-permission-prompts` | فحص السجلات واقتراح قائمة سماح مرتبة حسب الأولوية لأدوات القراءة فقط الشائعة |
| `/loop [interval] [prompt]` | تشغيل مطالبة بشكل متكرر على فترات زمنية (مثلاً `/loop 5m check the deploy`) |
| `/run` | تشغيل تطبيق هذا المشروع لرؤية التغيير قيد التشغيل — يبحث عن مهارة مشروع، وإلا يعود إلى الأنماط المدمجة حسب نوع المشروع |
| `/run-skill-generator` | تعليم `/run`/`/verify` كيفية التعامل مع مشروع محدد عبر توليد مهارة خاصة بالمشروع |
| `/code-review [effort]` | مراجعة الفرق الحالي بحثاً عن أخطاء الصحة بمستوى جهد مختار (مثلاً `/code-review high`)؛ مرّر `--comment` لنشر النتائج كتعليقات مضمنة على PR. مهارة منفصلة عن `/simplify` (تنظيفات الجودة/إعادة الاستخدام)، التي فُصلت مجدداً في v2.1.154. يمكن لـ Claude أيضاً بدؤها من تلقاء نفسه في كل مكان منذ v2.1.246. منذ v2.1.218 تعمل كوكيل فرعي في الخلفية، لذا لم يعد عمل المراجعة يملأ محادثتك وتبقى أوامر slash المكدسة هدفها للمراجعة. |
| `/simplify` | مراجعة للتنظيف فقط — إعادة الاستخدام، التبسيط، الكفاءة، مستوى التجريد — وتطبيق الإصلاحات. فُصلت مجدداً عن `/code-review` في v2.1.154 |
| `/verify` | بناء التطبيق وتشغيله ومراقبته لتأكيد نجاح الإصلاح (وليس فقط نجاح الاختبارات) (استدعاء صريح فقط منذ v2.1.215 — لن يفعّله Claude من تلقاء نفسه) |

للمراجعات التلقائية على طلبات السحب في GitHub، يمكن لمؤسسات Team وEnterprise تفعيل [مراجعة الكود المُدارة](https://code.claude.com/docs/en/code-review).

> **ملاحظة**: إذا كانت مهارات مشروعك أو مهاراتك الشخصية تتضمن مهارة باسم `verify`، يشغّلها Claude قبل الالتزام (commit) مباشرة، باستثناء التزامات الوثائق فقط والاختبارات فقط (v2.1.286).

تتوفر هذه المهارات جاهزة للاستخدام ولا تحتاج إلى تثبيت أو تهيئة. وهي تتبع تنسيق SKILL.md نفسه للمهارات المخصصة.

## مشاركة المهارات

### مهارات المشروع (مشاركة الفريق)

1. أنشئ المهارة في `.claude/skills/`
2. التزم بها في git
3. يسحب أعضاء الفريق التغييرات — وتتوفر المهارات فوراً

### المهارات الشخصية

```bash
# Copy to personal directory
cp -r my-skill ~/.claude/skills/

# Make scripts executable
chmod +x ~/.claude/skills/my-skill/scripts/*.py
```

### التوزيع عبر الإضافات

احزم المهارات في مجلد `skills/` الخاص بإضافة لتوزيع أوسع.

## المضي قدماً: مجموعة مهارات ومدير مهارات

بمجرد أن تبدأ في بناء المهارات بجدية، يصبح أمران ضروريين: مكتبة من المهارات المثبتة وأداة لإدارتها.

**[luongnv89/skills](https://github.com/luongnv89/skills)** — مجموعة مهارات أستخدمها يومياً في معظم مشاريعي تقريباً. تشمل أبرزها `logo-designer` (يولّد شعارات المشاريع فوراً) و`ollama-optimizer` (يضبط أداء LLM المحلي لعتادك). نقطة انطلاق رائعة إذا أردت مهارات جاهزة للاستخدام.

**[luongnv89/asm](https://github.com/luongnv89/asm)** — مدير مهارات الوكلاء (Agent Skill Manager). يتولى تطوير المهارات واكتشاف التكرارات والاختبار. يتيح لك أمر `asm link` اختبار مهارة في أي مشروع دون نسخ الملفات — وهو أمر ضروري بمجرد أن يصبح لديك أكثر من بضع مهارات.

## موارد إضافية

- [التوثيق الرسمي للمهارات](https://code.claude.com/docs/en/skills)
- [مدونة بنية مهارات الوكلاء](https://claude.com/blog/equipping-agents-for-the-real-world-with-agent-skills)
- [مستودع المهارات](https://github.com/luongnv89/skills) - مجموعة مهارات جاهزة للاستخدام
- [دليل أوامر Slash](../01-slash-commands/) - اختصارات يبدأها المستخدم
- [دليل الوكلاء الفرعيين](../04-subagents/) - وكلاء ذكاء اصطناعي مفوّضون
- [دليل الذاكرة](../02-memory/) - سياق دائم
- [MCP (بروتوكول سياق النموذج)](../05-mcp/) - بيانات خارجية في الوقت الفعلي
- [دليل الخطافات](../06-hooks/) - أتمتة مدفوعة بالأحداث

---

**آخر تحديث**: 12 نوفمبر 2026
**إصدار Claude Code**: 2.1.322
**المصادر**:
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/slash-commands
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/settings-reference
- https://github.com/anthropics/claude-code/releases/tag/v2.1.286
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/skills#characters-a-skill-name-cant-hold
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/memory#write-effective-instructions
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/code-review
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/hooks#limits-on-skill-hooks
- https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name
- https://code.claude.com/docs/en/skills#run-a-same-named-skill-from-an-added-directory
- https://code.claude.com/docs/en/skills#when-managed-settings-lock-hooks-to-plugins
- https://code.claude.com/docs/en/skills#frontmatter-reference
- https://code.claude.com/docs/en/skills#skill-not-triggering
- https://code.claude.com/docs/en/skills#work-on-claude-api-projects
- https://code.claude.com/docs/en/model-config#set-the-effort-level
- https://code.claude.com/docs/en/skills#angle-brackets-in-a-skill-description
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/skills#load-skills-in-monorepos-and-subdirectories
- https://code.claude.com/docs/en/changelog#2-1-321
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
