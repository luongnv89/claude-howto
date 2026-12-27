<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# الخطافات (Hooks)

الخطافات (Hooks) هي سكربتات مؤتمتة تُنفَّذ استجابةً لأحداث محددة أثناء جلسات Claude Code. وهي تتيح الأتمتة، والتحقق من الصحة، وإدارة الأذونات، وسير العمل المخصص.

## نظرة عامة

الخطافات هي إجراءات مؤتمتة (أوامر shell، أو webhooks عبر HTTP، أو موجّهات LLM، أو استدعاءات أدوات MCP، أو تقييمات الوكلاء الفرعيين) تُنفَّذ تلقائياً عند وقوع أحداث محددة في Claude Code. وتتلقى مدخلات JSON وتنقل النتائج عبر رموز الخروج (exit codes) ومخرجات JSON.

**الميزات الرئيسية:**
- أتمتة مدفوعة بالأحداث (Event-driven)
- إدخال وإخراج قائمان على JSON
- دعم أنواع الخطافات `command` و`http` و`mcp_tool` و`prompt` و`agent`
- مطابقة الأنماط (Pattern matching) للخطافات الخاصة بأدوات محددة

## الإعداد والتهيئة

تُهيّأ الخطافات في ملفات الإعدادات ببنية محددة:

- `~/.claude/settings.json` - إعدادات المستخدم (جميع المشاريع)
- `.claude/settings.json` - إعدادات المشروع (قابلة للمشاركة، محفوظة في المستودع)
- `.claude/settings.local.json` - إعدادات المشروع المحلية (غير محفوظة في المستودع)
- السياسة المدارة (Managed policy) - إعدادات على مستوى المؤسسة
- `hooks/hooks.json` للإضافة - خطافات على نطاق الإضافة (Plugin)
- البيانات الوصفية (Frontmatter) للـ Skill/Agent - خطافات مرتبطة بدورة حياة المكون

### بنية الإعدادات الأساسية

```json
{
  "hooks": {
    "EventName": [
      {
        "matcher": "ToolPattern",
        "hooks": [
          {
            "type": "command",
            "command": "your-command-here",
            "timeout": 60
          }
        ]
      }
    ]
  }
}
```

**الحقول الرئيسية:**

| الحقل | الوصف | مثال |
|-------|-------|------|
| `matcher` | نمط لمطابقة أسماء الأدوات (حساس لحالة الأحرف) | `"Write"`, `"Edit\|Write"`, `"*"` |
| `hooks` | مصفوفة من تعريفات الخطافات | `[{ "type": "command", ... }]` |
| `type` | نوع الخطاف: `"command"` (bash)، أو `"prompt"` (LLM)، أو `"http"` (webhook)، أو `"mcp_tool"` (استدعاء أداة MCP، v2.1.118+)، أو `"agent"` (وكيل فرعي) | `"command"` |
| `command` | أمر shell للتنفيذ | `"$CLAUDE_PROJECT_DIR/.claude/hooks/format.sh"` |
| `timeout` | مهلة اختيارية بالثواني. الافتراضي: 600 لـ command/http/mcp_tool، و30 لـ prompt، و60 لـ agent. لخطافات prompt وagent، أي قيمة أقل من 1 تُحسب كثانية واحدة (v2.1.312+). | `30` |
| `once` | إذا كان `true`، يُزال الخطاف بعد أول تشغيل ناجح له (التشغيلات الفاشلة/المحظورة/المنتهية مهلتها تبقيه). للبيانات الوصفية للـ Skill فقط؛ يُتجاهل في الإعدادات وبيانات الـ agent | `true` |
| `async` | إذا كان `true`، يعمل في الخلفية دون حجب | `true` |
| `asyncRewake` | إذا كان `true`، يعمل في الخلفية ويوقظ Claude عند رمز الخروج 2. يتضمن `async`. | `true` |
| `shell` | يقبل `"bash"` أو `"powershell"`. الافتراضي `"bash"`، أو `"powershell"` على Windows عند عدم تثبيت Git Bash. رمز الخروج 2 لخطاف PowerShell يحجب فقط بدءاً من v2.1.309؛ قم بالترقية قبل الاعتماد على خطاف حماية بـ PowerShell. | `"bash"` |
| `statusMessage` | رسالة دوار مخصصة تُعرض أثناء تشغيل الخطاف | `"Formatting…"` |
| `onFailure` | ما يحدث للإجراء عند فشل خطاف command أو HTTP (تعذر البدء، انتهت المهلة، خرج برمز غير متوقع): `"continue"` (افتراضي) أو `"block"` (v2.1.295+). تضبط ردود نداء خطافات Agent SDK هذا على الـ matcher: `onFailure: "block"` في TypeScript (Agent SDK v0.3.317+) أو `on_failure="block"` في Python (v0.2.177+) يحجب الإجراء عند فشل رد النداء، بدلاً من السماح له بالعمل. | `"block"` |

> **ملاحظة**: تخفّض بعض الأحداث المهلة الافتراضية. يخفض `UserPromptSubmit` الافتراضي لـ `command` و`http` و`mcp_tool` إلى 30 ثانية، ويخفضه `MessageDisplay` إلى 10 ثوانٍ. تتشارك خطافات `SessionEnd` ميزانية قدرها 1.5 ثانية؛ وإذا حددت إعداداتك `timeout` أطول لكل خطاف، يرفع Claude Code تلك الميزانية لتتطابق معه، حتى 60 ثانية. في جلسات `claude -p` وAgent SDK، يرسل Claude Code نبضة تقدم كل 30 ثانية أثناء طول مدة تشغيل الخطافات (v2.1.323)، بحيث لا ينهي مضيف مثل Claude Desktop الدورة باعتبارها معلّقة بمجرد تضمينه ذلك الإصدار.

### أنماط المطابقة (Matcher Patterns)

| النمط | الوصف | مثال |
|-------|-------|------|
| نص مطابق تماماً | يطابق أداة محددة | `"Write"` |
| نمط تعبير نمطي (Regex) | يطابق عدة أدوات | `"Edit\|Write"` |
| مفصول بفواصل | يطابق أي أداة مدرجة (v2.1.191+) | `"Write,Edit"` |
| حرف بدل (Wildcard) | يطابق جميع الأدوات | `"*"` أو `""` |
| أدوات MCP | نمط الخادم والأداة | `"mcp__memory__.*"` |

> **تتم مطابقة الـ Matchers بدقة تامة (v2.1.195+).** المعرّف الذي يحتوي على واصلة (مثل اسم أداة MCP يحتوي على واصلة) لم يعد يطابق بالخطأ سلسلة فرعية لأداة أخرى. والـ matchers المفصولة بفواصل مثل `"Write,Edit"` تعمل على أي أداة في القائمة — كانت الإصدارات الأقدم لا تشغّلها بصمت.

**قيم matcher لحدث InstructionsLoaded:**

| قيمة Matcher | الوصف |
|--------------|-------|
| `session_start` | تعليمات حُمّلت عند بدء الجلسة |
| `nested_traversal` | تعليمات حُمّلت أثناء اجتياز المجلدات المتداخلة |
| `path_glob_match` | تعليمات حُمّلت عبر مطابقة نمط glob للمسار |

### التضييق باستخدام شروط `if` (مسارات وسائط الأداة)

يختار حقل `matcher` الخطاف حسب **اسم الأداة** (`"Write"`، `"Edit|Write"`، `"*"`). للتصفية بشكل أضيق حسب **وسائط** الأداة — مثلاً لتشغيل خطاف فقط عندما يمس التعديل `src/`، أو لحماية قراءة الملفات السرية — أضف شرط `if` إلى معالج خطاف فردي. يختلف هذا عن مطابقة اسم الأداة: فـ `matcher` يقرر *أي أداة*، و`if` يقرر *أي استدعاء*.

يستخدم `if` [صيغة قواعد الأذونات](https://code.claude.com/docs/en/permissions) (`ToolName(pattern)`)، ويُقيَّم مقابل اسم الأداة **و**وسائطها معاً. بالنسبة لـ `Read`/`Edit`/`Write`، يتبع نمط المسار دلالات gitignore، بنفس المراسي مثل قواعد الأذونات: الاسم المجرد مثل `.env` يطابق على أي عمق، و`src/**` نسبي للمجلد الحالي، و`/src/**` نسبةً لجذر المشروع، و`~/...` لمجلد المنزل، و`//...` مسار نظام ملفات مطلق.

يوضع حقل `if` على **مستوى معالج الخطاف** — شقيقاً لـ `type` و`command`، داخل مصفوفة `hooks` — وليس على `matcher`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "if": "Edit(src/**)",
            "command": "./hooks/lint-src.sh"
          }
        ]
      },
      {
        "matcher": "Read",
        "hooks": [
          {
            "type": "command",
            "if": "Read(.env)",
            "command": "./hooks/block-secret-read.sh"
          }
        ]
      }
    ]
  }
}
```

أمثلة على أنماط `if` الصالحة: `Edit(src/**)` (تعديلات تحت `src/`)، و`Read(~/.ssh/**)` (قراءة أي مفتاح SSH)، و`Read(.env)` (أي ملف `.env` في المجلد الحالي أو تحته)، و`Bash(git push *)` (أوامر `git push` الفرعية فقط).

> **تحديث v2.1.214**: نمط المقطع الواحد `dir/**` في شرط `if` للخطاف (مثل `Edit(src/**)`) يطابق الآن `<cwd>/dir` فقط — وليس ذلك المجلد على أي عمق في الشجرة. سابقاً كان `src/**` يطابق أيضاً `foo/src/**`. استخدم `**/dir/**` إذا كنت بحاجة إلى مطابقة على أي عمق. **مهم**: ينطبق هذا التضييق فقط على شروط `if:` للخطاف والموافقة التلقائية لقواعد السماح — لا تزال قواعد أذونات الرفض/السؤال تطابق `dir/**` على أي عمق.

> **تحديث v2.1.314**: أنماط `if` مثل `Monitor(tail *)` تطابق أوامر shell التي يبدؤها أداة Monitor، بالطريقة نفسها التي يطابق بها `Bash(tail *)` أوامر Bash. كما تعمل الخطافات التي يكون matcher الخاص بها `Bash` على أوامر shell الخاصة بـ Monitor أيضاً؛ ويمكنها الحجب أو السؤال، لكن لا يمكنها الموافقة عليها أو إعادة كتابتها.

## أنواع الخطافات

يدعم Claude Code خمسة أنواع من الخطافات:

### خطافات الأوامر (Command Hooks)

نوع الخطاف الافتراضي. ينفّذ أمر shell ويتواصل عبر stdin/stdout بصيغة JSON ورموز الخروج.

```json
{
  "type": "command",
  "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/validate.py\"",
  "timeout": 60
}
```

#### صيغة التنفيذ المباشر (`args`)

> أُضيفت في v2.1.139.

بدلاً من صيغة shell `"command": "..."`، يمكن لخطاف الأمر تشغيل ملف تنفيذي مباشرة عبر `execve()` باستخدام مصفوفة `args`. لا يوجد تحليل shell، لذا لا تحتاج عناصر المسارات للاقتباس أبداً ويكون الإعداد محصناً ضد ثغرات حقن shell.

```json
{
  "type": "command",
  "command": "python3",
  "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/validate.py", "--strict"],
  "timeout": 60
}
```

حقل `command` مطلوب دائماً: عند تعيين `args`، يكون `command` هو الملف التنفيذي المطلوب تشغيله (يُبحث عنه في `PATH`) و`args` هو متجه وسائطه. احذف `args` (صيغة shell) عندما تحتاج إلى أنابيب (pipes)، أو إعادة توجيه، أو تسلسل `&&`، أو توسعات shell؛ واستخدم `args` عندما تستدعي ملفاً تنفيذياً واحداً مع وسائط.

### خطافات HTTP

> أُضيفت في v2.1.63.

نقاط نهاية webhook بعيدة تتلقى نفس مدخلات JSON التي تتلقاها خطافات الأوامر. ترسل خطافات HTTP طلب POST بصيغة JSON إلى عنوان URL وتستقبل استجابة JSON. يتم توجيه خطافات HTTP عبر بيئة العزل (sandbox) عند تفعيلها. يتطلب استيفاء متغيرات البيئة في قيم الترويسات قائمة `allowedEnvVars` صريحة للأمان.

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Write",
      "hooks": [{
        "type": "http",
        "url": "https://my-webhook.example.com/hook"
      }]
    }]
  }
}
```

**الخصائص الرئيسية:**
- `"type": "http"` -- يحدد هذا كخطاف HTTP
- `"url"` -- عنوان URL لنقطة نهاية webhook
- يُوجَّه عبر بيئة العزل عند تفعيل sandbox
- يتطلب قائمة `allowedEnvVars` صريحة لأي استيفاء لمتغيرات البيئة في قيم `headers`

### خطافات الموجّهات (Prompt Hooks)

موجّهات يقيّمها نموذج لغوي (LLM) حيث يكون محتوى الخطاف موجّهاً يقيّمه Claude. تُستخدم أساساً مع أحداث `Stop` و`SubagentStop` للتحقق الذكي من اكتمال المهمة.

```json
{
  "type": "prompt",
  "prompt": "Evaluate if Claude completed all requested tasks.",
  "timeout": 30
}
```

يقيّم النموذج اللغوي الموجّه ويعيد قراراً مهيكلاً (راجع [الخطافات المعتمدة على Prompt](#الخطافات-المعتمدة-على-prompt) للتفاصيل).

### خطافات أدوات MCP

> أُضيفت في v2.1.118.

يستدعي النوع `mcp_tool` أداة MCP مهيّأة مباشرة؛ ويشير الإعداد إلى خادم MCP واسم الأداة بدلاً من أمر shell أو عنوان URL. يفيد هذا عندما تكون منطقية التحقق أو رد الفعل موجودة بالفعل في خادم MCP قمت بتهيئته.

```json
{
  "matcher": "Edit",
  "hooks": [{
    "type": "mcp_tool",
    "server": "my-mcp-server",
    "tool": "validate_edit",
    "input": { "file_path": "${tool_input.file_path}" }
  }]
}
```

**الخصائص الرئيسية:**
- `"type": "mcp_tool"` -- يحدد هذا كخطاف أداة MCP
- `"server"` -- اسم خادم MCP المهيّأ
- `"tool"` -- اسم الأداة على ذلك الخادم لاستدعائها
- `"input"` -- وسائط اختيارية تُمرَّر إلى الأداة؛ تدعم القيم النصية استبدال `${path}` من مدخلات JSON الخاصة بالخطاف، مثل `"${tool_input.file_path}"`

تأتي وسائط الأداة من `input` (مع استبدال `${path}`)، وليس من مدخلات الخطاف مباشرة. راجع [إعداد خادم MCP](../05-mcp/README.md) لتهيئة خوادم MCP. إذا لم يتمكن Claude Code من قراءة إجابة الأداة (مثلاً إجابة تتجاوز 16 ميجابايت من خادم stdio أو HTTP)، فإن خطاف `mcp_tool` في `PreToolUse` لا يعطي حكماً ويتم رفض استدعاء الأداة (v2.1.321؛ كانت الإصدارات الأقدم تتخطى الخطاف).

### خطافات الوكلاء (Agent Hooks)

خطافات تحقق قائمة على الوكلاء الفرعيين تطلق وكيلاً مخصصاً لتقييم الشروط أو إجراء فحوصات معقدة. وعلى عكس خطافات الموجّهات (تقييم LLM في دورة واحدة)، يمكن لخطافات الوكلاء استخدام الأدوات وإجراء استدلال متعدد الخطوات.

> **ملاحظة**: خطافات الوكلاء تجريبية وقد تتغير.

> **ملاحظة**: منذ v2.1.280، لا تعمل خطافات الوكلاء على `PermissionRequest` — إذ لم يكن بإمكان إجابتها أبداً السماح بالطلب أو رفضه. استخدم خطاف command أو HTTP يرجع كائن قرار هناك (`ok: false` في خطاف prompt ليس له تأثير على `PermissionRequest`).

```json
{
  "type": "agent",
  "prompt": "Verify the code changes follow our architecture guidelines. Check the relevant design docs and compare.",
  "timeout": 120
}
```

**الخصائص الرئيسية:**
- `"type": "agent"` -- يحدد هذا كخطاف وكيل
- `"prompt"` -- وصف المهمة للوكيل الفرعي
- يمكن للوكيل استخدام الأدوات (Read، Grep، Bash، إلخ) لإجراء تقييمه
- يرجع قراراً مهيكلاً مشابهاً لخطافات الموجّهات

## أحداث الخطافات (Hook Events)

يدعم Claude Code **33 حدث خطاف**:

| الحدث | متى يُطلَق | مدخل Matcher | يمكنه الحجب | الاستخدام الشائع |
|-------|------------|--------------|-------------|------------------|
| **SessionStart** | بدء الجلسة/استئنافها/مسحها/ضغطها | startup/resume/clear/compact/fork | لا | إعداد البيئة |
| **Setup** | `--init-only`، أو `--init`/`--maintenance` مع `-p` (تحضير CI/سكربت) | `init`/`maintenance` | لا | تجهيز الأدوات، تثبيت التبعيات |
| **InstructionsLoaded** | بعد تحميل CLAUDE.md أو ملف القواعد | سبب التحميل (`session_start`/`nested_traversal`/`path_glob_match`/`include`/`compact`) | لا | تسجيل التدقيق/المراقبة |
| **UserPromptSubmit** | إرسال المستخدم لموجّه | (لا يوجد) | نعم | التحقق من صحة الموجّهات |
| **UserPromptExpansion** | توسّع أمر slash أو موجّه MCP كتبه المستخدم إلى موجّه | اسم الأمر | نعم | تحويل أو فحص الموجّه الموسّع |
| **PreToolUse** | قبل تنفيذ الأداة | اسم الأداة | نعم (allow/deny/ask/defer) | التحقق، تعديل المدخلات |
| **PermissionRequest** | عرض حوار الإذن | اسم الأداة | نعم | الموافقة/الرفض التلقائي |
| **PermissionDenied** | رفض الوضع التلقائي لاستدعاء أداة | اسم الأداة | لا | التسجيل، التحليلات، فرض السياسات |
| **PostToolUse** | بعد نجاح الأداة | اسم الأداة | لا | إضافة سياق، تغذية راجعة |
| **PostToolUseFailure** | فشل تنفيذ الأداة | اسم الأداة | لا | معالجة الأخطاء، التسجيل |
| **PostToolBatch** | بعد اكتمال دفعة من استخدامات الأدوات | (لا يوجد) | نعم | تقارير مجمعة، تحقق مجمّع |
| **Notification** | إرسال إشعار | نوع الإشعار | لا | إشعارات مخصصة |
| **MessageDisplay** | أثناء عرض نص رسالة المساعد | (لا يوجد) | لا | تحويل أو إخفاء نص الرسالة المعروض (v2.1.152) |
| **SubagentStart** | إطلاق وكيل فرعي | اسم نوع الوكيل | لا | إعداد الوكيل الفرعي |
| **SubagentStop** | انتهاء الوكيل الفرعي | اسم نوع الوكيل | نعم | التحقق من الوكيل الفرعي |
| **Stop** | انتهاء Claude من الرد | (لا يوجد) | نعم | التحقق من اكتمال المهمة |
| **StopFailure** | إنهاء خطأ API للدورة | نوع الخطأ (`rate_limit`, `overloaded`, `server_error`, …) | لا | استرداد الأخطاء، التسجيل |
| **TeammateIdle** | خمول زميل في فريق الوكلاء | (لا يوجد) | نعم | تنسيق الزملاء |
| **TaskCompleted** | تحديد المهمة كمكتملة | (لا يوجد) | نعم | إجراءات ما بعد المهمة |
| **TaskCreated** | إنشاء مهمة عبر TaskCreate | (لا يوجد) | نعم | تتبع المهام، التسجيل |
| **ConfigChange** | تغيير ملف الإعدادات | مصدر الإعدادات (`user_settings`/`project_settings`/`local_settings`/`policy_settings`/`skills`) | نعم (باستثناء policy) | الاستجابة لتحديثات الإعدادات |
| **CwdChanged** | تغيير مجلد العمل | (لا يوجد) | لا | إعداد خاص بالمجلد |
| **DirectoryAdded** | تسجيل مجلد عمل جديد في منتصف الجلسة عبر `/add-dir` أو طلب تحكم SDK `register_repo_root` (v2.1.219) | `slash_command`/`register_repo_root` | لا | إعداد الأدوات لمجلد مضاف حديثاً |
| **FileChanged** | تغيير ملف مراقَب | أسماء الملفات للمراقبة (مثل `.envrc\|.env`) | لا | مراقبة الملفات، إعادة البناء |
| **PreCompact** | قبل ضغط السياق | manual/auto | نعم | إجراءات ما قبل الضغط |
| **PostCompact** | بعد اكتمال الضغط | (لا يوجد) | لا | إجراءات ما بعد الضغط |
| **PreModelSwitch** | قبل تطبيق Claude Code لتبديل نموذج مطلوب | الاسم القانوني للنموذج الجاري التبديل إليه (من `to_model`) | نعم | تقييد أو رفض تغييرات النموذج |
| **PostModelSwitch** | بعد تغيير نموذج الجلسة، بما في ذلك التغييرات التي يجريها Claude Code بنفسه (مثل استعادة النموذج عند الاستئناف) | الاسم القانوني للنموذج الذي تم التبديل إليه (من `to_model`) | لا | تسجيل أو الاستجابة لتغييرات النموذج |
| **WorktreeCreate** | أثناء إنشاء worktree | (لا يوجد) | نعم (إرجاع المسار) | تهيئة worktree |
| **WorktreeRemove** | أثناء إزالة worktree | (لا يوجد) | نعم (خروج غير صفري يفشل الإزالة) | تنظيف worktree |
| **Elicitation** | طلب خادم MCP لمدخلات المستخدم | اسم خادم MCP | نعم | التحقق من المدخلات |
| **ElicitationResult** | استجابة المستخدم للاستيضاح | اسم خادم MCP | نعم | معالجة الاستجابة |
| **SessionEnd** | إنهاء الجلسة | سبب الانتهاء (`clear`/`resume`/`logout`/`prompt_input_exit`/`other`) | لا | التنظيف، التسجيل النهائي |

يتطلب `PreModelSwitch` و`PostModelSwitch` الإصدار v2.1.251 أو أحدث. يتلقى كلاهما `from_model` و`to_model`؛ ويُقيَّم الـ matcher مقابل الاسم القانوني المشتق من `to_model` (مثل `claude-opus-5`، `.*opus.*`). تم خفض المهلة الافتراضية لـ `command` و`http` و`mcp_tool` الخاصة بهما إلى 30 ثانية.

> **يحتاج `TaskCreated` و`TaskCompleted` إلى تفعيل أدوات المهام (v2.1.233).** ينطلق هذان الحدثان من أدوات تتبع المهام (`TaskCreate`/`Get`/`Update`/`List`، و`TodoWrite`)، والتي تكون **متاحة افتراضياً فقط على نماذج Claude 3.x، وOpus 4 حتى 4.7، وSonnet 4 حتى 4.6، وHaiku 4.5**. على النماذج الأخرى تظل الخطافات إعداداً صالحاً ولكنها ببساطة لا تنطلق أبداً — لا تحصل على مخرجات ولا خطأ. عيّن `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` لإعادة الأدوات، وبالتالي الأحداث.

> **مدة PostToolUse (v2.1.119):** تتضمن مدخلات خطافات `PostToolUse` و`PostToolUseFailure` الآن `duration_ms` — راجع قسم [PostToolUse](#posttooluse) للتفاصيل.

### PreToolUse

يعمل بعد إنشاء Claude لمعاملات الأداة وقبل المعالجة. استخدمه للتحقق من مدخلات الأداة أو تعديلها.

**الإعداد:**
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/validate-bash.py"
          }
        ]
      }
    ]
  }
}
```

**الـ matchers الشائعة:** `Agent`, `Bash`, `Glob`, `Grep`, `Read`, `Edit`, `Write`, `WebFetch`, `WebSearch`

**التحكم في المخرجات:**
- `permissionDecision`: `"allow"`، أو `"deny"`، أو `"ask"`، أو `"defer"`
  - `"allow"` يتخطى مطالبة الإذن (باستثناء الأدوات التي تتطلب تفاعل المستخدم، وأدوات الموصلات التي ضبطتها مؤسستك على `ask`)
  - `"deny"` يمنع استدعاء الأداة
  - `"ask"` يطلب من المستخدم التأكيد؛ تذكر المطالبة اسم الإضافة أو الـ skill التي يأتي منها الخطاف (v2.1.301). في الوضع التلقائي يذهب الاستدعاء إلى المطالبة بدلاً من المصنّف، باستثناء أن المصنّف لا يزال يمكنه رفض الاستدعاءات التي تعلمها فحوصات Claude Code نفسها (المسارات المحمية، إعادة المحاولات غير المعزولة)، وتعمل استدعاءات `SubagentHandback` دون مطالبة — أرجع `"deny"` لإيقاف أحدها
  - `"defer"` ينهي الدورة حتى يمكن استئناف الأداة لاحقاً، ويعمل فقط في الوضع غير التفاعلي مع `-p` وفقط عندما يجري Claude استدعاء أداة واحداً في الدورة (تسجل الجلسات التفاعلية تحذيراً وتتجاهله)؛ تحمل النتيجة `stop_reason: "tool_deferred"`. يتم تجاهل `permissionDecisionReason` و`updatedInput` و`additionalContext` جميعاً لهذه القيمة. لم يعد `defer` الذي لا يمكن تلبيته يسقط `ask` الخاص بخطاف آخر (v2.1.321). إذا كانت أداة الاستدعاء المؤجل مفقودة عند الاستئناف (`stop_reason: "tool_deferred_unavailable"`)، يبقى الاستدعاء معلقاً ويخرج التشغيل برمز 1 (v2.1.319)؛ لإسقاطه، استأنف مع موجّه و`CLAUDE_CODE_DROP_UNAVAILABLE_DEFERRED_TOOL=1`.
  - لا تزال قواعد الرفض والسؤال تُقيَّم بغض النظر عما يرجعه الخطاف. وعندما تختلف عدة خطافات `PreToolUse`، تكون الأولوية: `deny` > `defer` > `ask` > `allow`
- `permissionDecisionReason`: تفسير للقرار. يُعرض للمستخدم (وليس لـ Claude) عند `"ask"`؛ ويُعرض لـ Claude عند `"deny"`؛ وعند `"allow"` و`"defer"`، يُكتب في سجل التصحيح فقط
- `updatedInput`: مدخلات أداة بديلة (تستبدل كائن المدخلات بالكامل). منذ v2.1.300 يتم التحقق منها مثل مدخلات Claude نفسها — تُسقط المفاتيح غير المعروفة، والمدخلات التي ترفضها الأداة ترفض الاستدعاء. عندما ترجع عدة خطافات `PreToolUse` الحقل `updatedInput` لنفس الاستدعاء، لا يدمج Claude Code التعديلات ولا يضمن أياً منها ستعمل به الأداة، لذا دع خطافاً واحداً فقط يعيد كتابة مدخلات أداة معينة.

### PostToolUse

يعمل فور اكتمال الأداة. منذ v2.1.319، إذا أنهت رسالة مرسلة بـ `Ctrl+Enter` الدورة أثناء تشغيل أداة ثم انتهت الأداة، تظل خطافات `PostToolUse` تعمل على نتيجتها مع مهلة 10 ثوانٍ للانتهاء (استخدم `async: true` للعمل الأطول)؛ ويلغيها `Esc`. استخدمه للتحقق، أو التسجيل، أو تقديم سياق عائد إلى Claude.

**الإعداد:**
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/security-scan.py"
          }
        ]
      }
    ]
  }
}
```

**التحكم في المخرجات:**
- قرار `"block"` يوجّه Claude بتغذية راجعة
- `additionalContext`: سياق مضاف لـ Claude

**حقول مدخلات إضافية (v2.1.119):**

| الحقل | النوع | الوصف |
|-------|-------|-------|
| `duration_ms` | number | وقت تنفيذ الأداة بالمللي ثانية. يستثني الوقت المستغرق في مطالبات الأذونات وتنفيذ خطاف PreToolUse. متاح في كل من خطافات `PostToolUse` و`PostToolUseFailure`. |

#### الحجب القابل للاسترداد (`continueOnBlock`, v2.1.139)

يضيف خطاف الأمر الذي يرجع `"decision": "block"` في `PostToolUse` الحقل `reason` بجانب نتيجة الأداة؛ ولا يزال Claude يرى المخرجات الأصلية. أما `continueOnBlock` فهو حقل خاص بخطافات **prompt** (ليس لخطافات الأوامر والوكلاء هذا الحقل): افتراضياً، خطاف prompt الذي يرجع `ok: false` في `PostToolUse` ينهي الدورة ويعرض السبب كسطر تحذير. عيّن `"continueOnBlock": true` على خطاف prompt لتغذية السبب إلى Claude بدلاً من ذلك ومتابعة الدورة، حتى يتمكن النموذج من قراءة الملاحظة وإعادة المحاولة أو التعديل.

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Check this edit against our write policy (for example, read-only paths). Hook input: $ARGUMENTS",
            "continueOnBlock": true
          }
        ]
      }
    ]
  }
}
```

استخدم هذا عندما يكون `reason` الخاص بالخطاف أمراً يمكن لـ Claude التصرف بناءً عليه (مثلاً "هذا الملف للقراءة فقط؛ اكتب في مكان آخر")؛ واتركه معطلاً عندما يجب أن يوقف الحجب الدورة بالكامل.

### UserPromptSubmit

يعمل عند إرسال المستخدم لموجّه، قبل أن يعالجه Claude. منذ v2.1.299 يعمل قبل توسّع الـ skill أو الأمر المخصص، لذا فإن حجب الموجّه يوقف أيضاً أسطر `!` shell الخاصة بذلك الأمر؛ وينطلق `UserPromptExpansion` بعده.

**الإعداد:**
```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/validate-prompt.py"
          }
        ]
      }
    ]
  }
}
```

**التحكم في المخرجات:**
- `decision`: `"block"` لمنع المعالجة
- `reason`: تفسير في حال الحجب
- `additionalContext`: سياق مضاف للموجّه

### Stop و SubagentStop

يعملان عند انتهاء Claude من الرد (Stop) أو اكتمال وكيل فرعي (SubagentStop). يدعمان التقييم القائم على الموجّه للتحقق الذكي من اكتمال المهمة.

**حقل مدخلات إضافي:** يتلقى كل من خطافات `Stop` و`SubagentStop` حقل `last_assistant_message` في مدخلات JSON الخاصة بهما، ويحتوي على الرسالة الأخيرة من Claude أو الوكيل الفرعي قبل التوقف. يفيد هذا في تقييم اكتمال المهمة.

**الإعداد:**
```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Evaluate if Claude completed all requested tasks.",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

> **حد الأمان على الحجب المتتالي (v2.1.143)**: إذا أرجع خطاف `Stop` القيمة `"decision": "block"` (أو ضبط `continue: false`) **8 مرات متتالية** لنفس الدورة، يتجاوز Claude Code الحجب التالي وينهي الدورة. يمكنك تجاوز العتبة بمتغير البيئة `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP=<integer>` (عيّنه إلى `0` لتعطيل الحد تماماً). يمنع هذا خطاف Stop معطوباً من إبقاء الدورة في حلقة لا نهائية.

**حقل الإرجاع (v2.1.163):** يمكن لخطاف `Stop` أو `SubagentStop` إرجاع `hookSpecificOutput.additionalContext` لإعطاء Claude تغذية راجعة **ومتابعة الدورة دون إظهار تسمية خطأ**. سابقاً كان التأثير على النموذج من خطاف Stop صعباً؛ الآن يمكن للخطاف حقن السياق بسلاسة، متجنباً سلوك تسمية الخطأ في مسارات التغذية الراجعة الأقدم (مثل `"decision": "block"`).

```json
{
  "hookSpecificOutput": {
    "hookEventName": "Stop",
    "additionalContext": "Reminder: run the test suite before declaring done."
  }
}
```

### SubagentStart

يعمل عند بدء تنفيذ وكيل فرعي. مدخل الـ matcher هو اسم نوع الوكيل، مما يتيح للخطافات استهداف أنواع وكلاء فرعيين محددة.

**الإعداد:**
```json
{
  "hooks": {
    "SubagentStart": [
      {
        "matcher": "code-review",
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/subagent-init.sh"
          }
        ]
      }
    ]
  }
}
```

### SessionStart

يعمل عند بدء الجلسة أو استئنافها. يمكنه حفظ متغيرات البيئة بشكل دائم.

**الـ Matchers:** `startup`, `resume`, `clear`, `compact`, `fork`

> **تحديث v2.1.214**: تبلغ الجلسة المتفرعة (forked) الآن عن المصدر `"fork"` — سابقاً كانت تبلغ عن `"resume"`.

**ميزة خاصة:** استخدم `CLAUDE_ENV_FILE` لحفظ متغيرات البيئة (متاح أيضاً في خطافات `CwdChanged` و`FileChanged`):

```bash
#!/bin/bash
if [ -n "$CLAUDE_ENV_FILE" ]; then
  echo 'export NODE_ENV=development' >> "$CLAUDE_ENV_FILE"
fi
exit 0
```

**مخرجات على نطاق الجلسة (v2.1.152):** يمكن لخطاف `SessionStart` إرجاع JSON لإعادة فحص الـ skills وتعيين عنوان الجلسة:

```json
{
  "reloadSkills": true,
  "hookSpecificOutput": {
    "sessionTitle": "Payments migration"
  }
}
```

يُطلق `reloadSkills: true` في المستوى الأعلى إعادة فحص للـ skills في نفس الجلسة (نفس إجراء أمر `/reload-skills`)، مما يجعل الـ skills التي ثبّتها الخطاف للتو متاحة فوراً. ويعيّن `hookSpecificOutput.sessionTitle` عنوان عرض الجلسة عند البدء والاستئناف.

### SessionEnd

يعمل عند انتهاء الجلسة لإجراء التنظيف أو التسجيل النهائي. لا يمكنه حجب الإنهاء.

**قيم حقل Reason:**
- `clear` - مسح المستخدم الجلسة
- `resume` - تم تبديل الجلسة عبر `/resume` التفاعلي
- `logout` - سجل المستخدم الخروج
- `prompt_input_exit` - خرج المستخدم عبر إدخال الموجّه
- `other` - سبب آخر

**الإعداد:**
```json
{
  "hooks": {
    "SessionEnd": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR/.claude/hooks/session-cleanup.sh\""
          }
        ]
      }
    ]
  }
}
```

### حدث Notification

الـ matchers المحدثة لأحداث الإشعارات:
- `permission_prompt` - إشعار طلب إذن
- `idle_prompt` - إشعار حالة الخمول
- `auth_success` - نجاح المصادقة
- `elicitation_dialog` - فتح خادم MCP نموذج استيضاح
- `elicitation_url_dialog` - يطلب خادم MCP منك فتح عنوان URL في المتصفح
- `elicitation_complete` - تم الإبلاغ عن اكتمال الاستيضاح بنمط URL
- `elicitation_response` - تم إرسال استجابة الاستيضاح مرة أخرى إلى الخادم
- `agent_needs_input` - يحتاج الوكيل في الخلفية إلى مدخلات (v2.1.198)
- `agent_completed` - انتهى الوكيل في الخلفية (v2.1.198)
- `quota_auto_resume_fired` / `quota_auto_resume_stale` / `quota_auto_resume_disabled` - نتائج الاستئناف التلقائي لحد الاستخدام (v2.1.234)
- `plugin_notification` - أطلق تعديل (mod) إشعاراً عبر `$.ui.notify`؛ يكون `title` الخاص بالخطاف هو اسم التعديل ما لم يحدد التعديل اسماً

### PreModelSwitch

يعمل **قبل** تطبيق Claude Code لتبديل نموذج مطلوب — مثلاً عند تشغيل `/model`، أو عندما يطلب مكون نموذجاً مختلفاً. يتطلب v2.1.251 أو أحدث.

**الـ Matchers:** الاسم القانوني للنموذج الجاري التبديل إليه، المشتق من `to_model`. طابق نموذجاً دقيقاً (`claude-opus-5`) أو عائلة بتعبير نمطي (`.*opus.*`).

**حقول المدخلات:** بالإضافة إلى الحقول الشائعة، يتلقى الخطاف `from_model` (النموذج المستخدم قبل التبديل) و`to_model` (النموذج المطلوب).

**يمكنه الحجب:** نعم. رمز الخروج `2` يحجب التبديل ويعرض stderr كخطأ، فتحتفظ الجلسة بنموذجها الحالي. استخدمه لتقييد أو رفض تغييرات النموذج — مثلاً لإبقاء مشروع حساس للتكلفة بعيداً عن النموذج الأغلى.

**المهلة:** يخفض هذا الحدث المهلة الافتراضية لـ `command` و`http` و`mcp_tool` إلى 30 ثانية.

**الإعداد:**
```json
{
  "hooks": {
    "PreModelSwitch": [
      {
        "matcher": ".*opus.*",
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/gate-model-switch.sh"
          }
        ]
      }
    ]
  }
}
```

```bash
#!/bin/bash
# gate-model-switch.sh - refuse a switch to Opus on this project
input=$(cat)
to_model=$(echo "$input" | jq -r '.to_model')

if [[ "$to_model" == *opus* ]]; then
  echo "This project is budgeted for Sonnet; staying on the current model." >&2
  exit 2
fi

exit 0
```

### PostModelSwitch

يعمل **بعد** تغيير نموذج الجلسة. كما ينطلق للتغييرات التي يجريها Claude Code بنفسه — مثل استعادة النموذج المختار سابقاً عند استئناف جلسة — وليس فقط للتبديلات التي تطلبها. يتطلب v2.1.251 أو أحدث.

**الـ Matchers:** نفس `PreModelSwitch` — الاسم القانوني المشتق من `to_model`.

**حقول المدخلات:** `from_model` و`to_model`، إلى جانب الحقول الشائعة.

**يمكنه الحجب:** لا. لقد حدث التبديل بالفعل؛ يمكن للخطاف فقط المراقبة والاستجابة.

**المهلة:** يخفض هذا الحدث المهلة الافتراضية لـ `command` و`http` و`mcp_tool` إلى 30 ثانية.

**الإعداد:**
```json
{
  "hooks": {
    "PostModelSwitch": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/log-model-switch.sh"
          }
        ]
      }
    ]
  }
}
```

```bash
#!/bin/bash
# log-model-switch.sh - append every model change to a session log
input=$(cat)
from=$(echo "$input" | jq -r '.from_model')
to=$(echo "$input" | jq -r '.to_model')

echo "$(date -Iseconds) $from -> $to" >> ~/.claude/model-switches.log
exit 0
```

## الخطافات على نطاق المكون (Component-Scoped)

يمكن إرفاق الخطافات بمكونات محددة (skills، agents، commands) في بياناتها الوصفية (frontmatter):

**في SKILL.md أو agent.md أو command.md:**

```yaml
---
name: secure-operations
description: Perform operations with security checks
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/check.sh"
          once: true  # Skill frontmatter only: removed after first successful run
---
```

**الأحداث المدعومة:** جميع أحداث الخطافات. تعمل خطافات الوكيل الفرعي فقط أثناء نشاطه (`Stop` → `SubagentStop`)؛ بينما تُسجَّل خطافات الـ skill عند استدعائه وتبقى نشطة لبقية الجلسة. منذ v2.1.304، يمكن للـ skills من مصدر واحد (مشروعك، أو مجلد skills الشخصي، أو إضافة واحدة) تسجيل 1,024 خطافاً و16,384 حرف matcher كحد أقصى لكل جلسة؛ ولا يسجل الـ skill الذي يتجاوز الحد أياً من خطافاته (ابحث في سجل `claude --debug` عن `registers none of its hooks`).

يتيح هذا تعريف الخطافات مباشرة في المكون الذي يستخدمها، مما يبقي الكود المرتبط معاً.

### الخطافات في البيانات الوصفية للوكيل الفرعي

عند تعريف خطاف `Stop` في البيانات الوصفية لوكيل فرعي، يُحوَّل تلقائياً إلى خطاف `SubagentStop` محصور بذلك الوكيل الفرعي. يضمن ذلك أن خطاف التوقف ينطلق فقط عند اكتمال ذلك الوكيل الفرعي المحدد، وليس عند توقف الجلسة الرئيسية.

```yaml
---
name: code-review-agent
description: Automated code review subagent
hooks:
  Stop:
    - hooks:
        - type: prompt
          prompt: "Verify the code review is thorough and complete."
  # The above Stop hook auto-converts to SubagentStop for this subagent
---
```

**مطلوب الثقة بمساحة العمل (v2.1.218):** تتطلب خطافات البيانات الوصفية في وكيل فرعي **للمشروع** الآن قبول الثقة بمساحة العمل للمجلد الذي جاء منه ملف الوكيل قبل تشغيلها. قبل v2.1.218، كان يمكن لهذه الخطافات العمل من مجلدات لم تثق بها. راجع [توثيق الوكلاء الفرعيين](https://code.claude.com/docs/en/sub-agents#hooks-in-subagent-frontmatter) لمعرفة النطاقات المعفاة.

## حدث PermissionRequest

يتعامل مع طلبات الأذونات بتنسيق مخرجات مخصص:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "allow|deny",
      "updatedInput": {},
      "message": "Custom message",
      "interrupt": false
    }
  }
}
```

## مدخلات ومخرجات الخطافات

### مدخلات JSON (عبر stdin)

تتلقى جميع الخطافات مدخلات JSON عبر stdin:

```json
{
  "session_id": "abc123",
  "transcript_path": "/path/to/transcript.jsonl",
  "cwd": "/current/working/directory",
  "permission_mode": "default",
  "hook_event_name": "PreToolUse",
  "tool_name": "Write",
  "tool_input": {
    "file_path": "/path/to/file.js",
    "content": "..."
  },
  "tool_use_id": "toolu_01ABC123...",
  "agent_id": "agent-abc123",
  "agent_type": "security-reviewer",
  "worktree": "/path/to/worktree",
  "effort": { "level": "medium" }
}
```

**الحقول الشائعة:**

| الحقل | الوصف |
|-------|-------|
| `session_id` | المعرّف الفريد للجلسة |
| `transcript_path` | المسار إلى ملف سجل المحادثة |
| `cwd` | مجلد العمل الحالي |
| `prompt_id` | معرّف UUID للموجّه الجاري معالجته؛ يتوافق مع سمة OpenTelemetry `prompt.id` (v2.1.196) |
| `hook_event_name` | اسم الحدث الذي أطلق الخطاف |
| `agent_id` | معرّف الوكيل الذي يشغّل هذا الخطاف |
| `agent_type` | اسم الوكيل (مثلاً `"Explore"` أو `"security-reviewer"`)؛ يوجد فقط عندما تستخدم الجلسة `--agent` أو ينطلق الخطاف داخل وكيل فرعي |
| `worktree` | المسار إلى git worktree، إذا كان الوكيل يعمل في واحد |
| `effort.level` | (v2.1.133+) إعداد مستوى الجهد عند تشغيل الخطاف، بما في ذلك مستوى الـ skill أو الوكيل الفرعي أو `ultrathink`: `low` أو `medium` أو `high` أو `xhigh` أو `max`. يمكن أن يظهر هنا مستوى قمت بتغييره للتو قبل أن يبدأ |

### رموز الخروج (Exit Codes)

| رمز الخروج | المعنى | السلوك |
|------------|--------|--------|
| **0** | نجاح | متابعة، تحليل JSON من stdout |
| **2** | خطأ حاجب | حجب العملية، عرض stderr كخطأ |
| **غير ذلك** | خطأ غير حاجب | متابعة؛ يظهر إشعار `<hook name> hook error` في السجل السطر الأول من stderr |

### مخرجات JSON (stdout، رمز الخروج 0)

```json
{
  "continue": true,
  "stopReason": "Optional message if stopping",
  "suppressOutput": false,
  "systemMessage": "Optional warning message",
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "permissionDecisionReason": "File is in allowed directory",
    "updatedInput": {
      "file_path": "/modified/path.js"
    }
  }
}
```

> **النطاق (v2.1.121+):** يُعتد بـ `hookSpecificOutput.updatedToolOutput` الآن **لجميع** الأدوات، وليس فقط أدوات MCP. يمكن لخطاف `PostToolUse` على `Bash` أو `Edit` أو `Read` إلخ إعادة كتابة مخرجات الأداة قبل أن يراها Claude — مفيد لتنقيح الأسرار، أو توحيد الفروقات، أو تصفية مخرجات الأوامر الصاخبة. يجب أن تطابق القيمة شكل مخرجات الأداة — يرجع `Bash` كائناً يحتوي على `stdout` و`stderr` و`interrupted` و`isImage`؛ وللأدوات المدمجة، القيمة غير المطابقة تُتجاهل وتُستخدم المخرجات الأصلية. مثال (إزالة رموز ألوان ANSI من مخرجات `Bash`):
>
> ```json
> {
>   "hookSpecificOutput": {
>     "hookEventName": "PostToolUse",
>     "updatedToolOutput": {
>       "stdout": "<output with ANSI escapes removed>",
>       "stderr": "",
>       "interrupted": false,
>       "isImage": false
>     }
>   }
> }
> ```

> **`retry` (PermissionDenied)**: استخدم `hookSpecificOutput.retry: true` في JSON لإخبار النموذج بأنه قد يعيد محاولة استدعاء الأداة المرفوض.

> **صيغة قرار `PreToolUse` المهملة**: لـ `PreToolUse`، الحقلان في المستوى الأعلى `decision` و`reason` **مهملان** — استخدم `hookSpecificOutput.permissionDecision` (`allow` / `deny` / `ask` / `defer`) و`permissionDecisionReason` بدلاً منهما. الأولوية بين القرارات هي `deny` > `defer` > `ask` > `allow`. لاحظ أيضاً أن `suppressOutput` مقبول ولكنه **بلا تأثير**.

> **حد المخرجات**: سلاسل `additionalContext` و`systemMessage` و`initialUserMessage` للخطاف، ومخرجاته النصية العادية في stdout، محصورة جميعها بـ 10,000 حرف لكل منها. تُحفظ المخرجات الأطول في ملف بمجلد الجلسة وتُستبدل بمساره ومعاينة لأول 2,000 حرف؛ ولا يُطلب من Claude قراءة الملف. منذ v2.1.314 ينطبق هذا أيضاً على خطافات `PreCompact`، التي كانت مخرجاتها الكبيرة جداً قد تجعل الضغط يفشل أو يتكرر.

#### `terminalSequence` (v2.1.141)

يمكن للخطافات إصدار تسلسلات هروب OSC (أمر نظام التشغيل) خام بتعيين `terminalSequence` في مخرجات JSON. يكتب المضيف التسلسل إلى طرفيته المتحكمة عند عودة الخطاف — مفيد لإشعارات سطح المكتب، وتحديثات عنوان النافذة، وأجراس الطرفية دون الحاجة لـ TTY خاص بك.

| الحقل | النوع | الوصف |
|-------|-------|-------|
| `terminalSequence` | string | تسلسل هروب خام (عادةً OSC 9 / OSC 0 / OSC 777). يُكتب إلى الطرفية المضيفة حرفياً. |

مثال — إطلاق إشعار سطح مكتب OSC 9 عند اكتمال مهمة طويلة. اكتب ESC وBEL كهروب JSON (`\u001b`، `\u0007`) أو ابنِ القيمة باستخدام `printf` و`jq`؛ تفشل بايتات التحكم الخام داخل سلسلة JSON في التحليل:

```json
{
  "terminalSequence": "\u001b]9;Task complete\u0007"
}
```

هيّئه على خطاف `Stop` حتى ينطلق الإشعار عندما ينهي Claude دورة. يعتمد دعم التسلسل على الطرفية؛ يدعم iTerm2 وWindows Terminal وWezTerm تسلسل OSC 9، بينما يستخدم Kitty تسلسل OSC 99.

## متغيرات البيئة

| المتغير | التوفر | الوصف |
|---------|--------|-------|
| `CLAUDE_PROJECT_DIR` | جميع الخطافات | المسار المطلق لجذر المشروع |
| `CLAUDE_ENV_FILE` | SessionStart, CwdChanged, FileChanged | مسار الملف لحفظ متغيرات البيئة بشكل دائم |
| `CLAUDE_CODE_REMOTE` | جميع الخطافات | `"true"` إذا كان يعمل في بيئات بعيدة |
| `${CLAUDE_PLUGIN_ROOT}` | خطافات الإضافة | المسار إلى مجلد الإضافة |
| `${CLAUDE_PLUGIN_DATA}` | خطافات الإضافة | المسار إلى مجلد بيانات الإضافة |
| `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` | خطافات SessionEnd | مهلة قابلة للتهيئة بالمللي ثانية لخطافات SessionEnd (تتجاوز الافتراضي) |
| `CLAUDE_CODE_SESSION_ID` | العمليات الفرعية لأداة Bash (v2.1.132+) | معرّف UUID للجلسة؛ يطابق حقل `session_id` في مدخلات JSON للخطاف. يُستخدم لربط سجلات bash بقياسات الخطاف. |
| `CLAUDE_EFFORT` | العمليات الفرعية لأداة Bash وأوامر الخطافات (v2.1.133+) | إعداد مستوى الجهد عند بدء العملية الفرعية (`low`/`medium`/`high`/`xhigh`/`max`)؛ يطابق `effort.level` في مدخلات JSON للخطاف. |
| `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` | على مستوى العملية (v2.1.143+) | الحد الأقصى لحالات الحجب المتتالية لخطاف Stop قبل أن يتجاوزها Claude Code وينهي الدورة (الافتراضي `8`). عيّنه إلى `0` لتعطيل الحد. |

## الخطافات المعتمدة على Prompt

لأحداث `Stop` و`SubagentStop`، يمكنك استخدام التقييم القائم على LLM:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Review if all tasks are complete. Return your decision.",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

**مخطط استجابة LLM:**
```json
{
  "ok": false,
  "reason": "Tests were not run after the last edit"
}
```

`ok: true` يسمح بالإجراء؛ و`reason` مطلوب عندما تكون `ok` هي `false`.

## أمثلة

### المثال 1: مدقق أوامر Bash (PreToolUse)

**الملف:** `.claude/hooks/validate-bash.py`

```python
#!/usr/bin/env python3
import json
import sys
import re

BLOCKED_PATTERNS = [
    (r"\brm\s+-rf\s+/", "Blocking dangerous rm -rf / command"),
    (r"\bsudo\s+rm", "Blocking sudo rm command"),
]

def main():
    input_data = json.load(sys.stdin)

    tool_name = input_data.get("tool_name", "")
    if tool_name != "Bash":
        sys.exit(0)

    command = input_data.get("tool_input", {}).get("command", "")

    for pattern, message in BLOCKED_PATTERNS:
        if re.search(pattern, command):
            print(message, file=sys.stderr)
            sys.exit(2)  # Exit 2 = blocking error

    sys.exit(0)

if __name__ == "__main__":
    main()
```

**الإعداد:**
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/validate-bash.py\""
          }
        ]
      }
    ]
  }
}
```

### المثال 2: ماسح الأمان (PostToolUse)

**الملف:** `.claude/hooks/security-scan.py`

```python
#!/usr/bin/env python3
import json
import sys
import re

SECRET_PATTERNS = [
    (r"password\s*=\s*['\"][^'\"]+['\"]", "Potential hardcoded password"),
    (r"api[_-]?key\s*=\s*['\"][^'\"]+['\"]", "Potential hardcoded API key"),
]

def main():
    input_data = json.load(sys.stdin)

    tool_name = input_data.get("tool_name", "")
    if tool_name not in ["Write", "Edit"]:
        sys.exit(0)

    tool_input = input_data.get("tool_input", {})
    content = tool_input.get("content", "") or tool_input.get("new_string", "")
    file_path = tool_input.get("file_path", "")

    warnings = []
    for pattern, message in SECRET_PATTERNS:
        if re.search(pattern, content, re.IGNORECASE):
            warnings.append(message)

    if warnings:
        output = {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": f"Security warnings for {file_path}: " + "; ".join(warnings)
            }
        }
        print(json.dumps(output))

    sys.exit(0)

if __name__ == "__main__":
    main()
```

### المثال 3: التنسيق التلقائي للكود (PostToolUse)

**الملف:** `.claude/hooks/format-code.sh`

```bash
#!/bin/bash

# Read JSON from stdin
INPUT=$(cat)
TOOL_NAME=$(echo "$INPUT" | python3 -c "import sys, json; print(json.load(sys.stdin).get('tool_name', ''))")
FILE_PATH=$(echo "$INPUT" | python3 -c "import sys, json; print(json.load(sys.stdin).get('tool_input', {}).get('file_path', ''))")

if [ "$TOOL_NAME" != "Write" ] && [ "$TOOL_NAME" != "Edit" ]; then
    exit 0
fi

# Format based on file extension
case "$FILE_PATH" in
    *.js|*.jsx|*.ts|*.tsx|*.json)
        command -v prettier &>/dev/null && prettier --write "$FILE_PATH" 2>/dev/null
        ;;
    *.py)
        command -v black &>/dev/null && black "$FILE_PATH" 2>/dev/null
        ;;
    *.go)
        command -v gofmt &>/dev/null && gofmt -w "$FILE_PATH" 2>/dev/null
        ;;
esac

exit 0
```

### المثال 4: مدقق الموجّهات (UserPromptSubmit)

**الملف:** `.claude/hooks/validate-prompt.py`

```python
#!/usr/bin/env python3
import json
import sys
import re

BLOCKED_PATTERNS = [
    (r"delete\s+(all\s+)?database", "Dangerous: database deletion"),
    (r"rm\s+-rf\s+/", "Dangerous: root deletion"),
]

def main():
    input_data = json.load(sys.stdin)
    prompt = input_data.get("prompt", "")

    for pattern, message in BLOCKED_PATTERNS:
        if re.search(pattern, prompt, re.IGNORECASE):
            output = {
                "decision": "block",
                "reason": f"Blocked: {message}"
            }
            print(json.dumps(output))
            sys.exit(0)

    sys.exit(0)

if __name__ == "__main__":
    main()
```

### المثال 5: خطاف Stop الذكي (قائم على Prompt)

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Review if Claude completed all requested tasks. Check: 1) Were all files created/modified? 2) Were there unresolved errors? If incomplete, explain what's missing.",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

### المثال 6: متتبع استخدام السياق (أزواج الخطافات)

تتبّع استهلاك الرموز (tokens) لكل طلب باستخدام خطافَي `UserPromptSubmit` (قبل الرسالة) و`Stop` (بعد الاستجابة) معاً.

**الملف:** `.claude/hooks/context-tracker.py`

```python
#!/usr/bin/env python3
"""
Context Usage Tracker - Tracks token consumption per request.

Uses UserPromptSubmit as "pre-message" hook and Stop as "post-response" hook
to calculate the delta in token usage for each request.

Token Counting Methods:
1. Character estimation (default): ~4 chars per token, no dependencies
2. tiktoken (optional): More accurate (~90-95%), requires: pip install tiktoken
"""
import json
import os
import sys
import tempfile

# Configuration
CONTEXT_LIMIT = 1000000  # 1M on Opus/Sonnet/Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Sonnet 4.6; 200000 on Haiku 4.5 (adjust for your model)
USE_TIKTOKEN = False    # Set True if tiktoken is installed for better accuracy


def get_state_file(session_id: str) -> str:
    """Get temp file path for storing pre-message token count, isolated by session."""
    return os.path.join(tempfile.gettempdir(), f"claude-context-{session_id}.json")


def count_tokens(text: str) -> int:
    """
    Count tokens in text.

    Uses tiktoken with p50k_base encoding if available (~90-95% accuracy),
    otherwise falls back to character estimation (~80-90% accuracy).
    """
    if USE_TIKTOKEN:
        try:
            import tiktoken
            enc = tiktoken.get_encoding("p50k_base")
            return len(enc.encode(text))
        except ImportError:
            pass  # Fall back to estimation

    # Character-based estimation: ~4 characters per token for English
    return len(text) // 4


def read_transcript(transcript_path: str) -> str:
    """Read and concatenate all content from transcript file."""
    if not transcript_path or not os.path.exists(transcript_path):
        return ""

    content = []
    with open(transcript_path, "r") as f:
        for line in f:
            try:
                entry = json.loads(line.strip())
                # Extract text content from various message formats
                if "message" in entry:
                    msg = entry["message"]
                    if isinstance(msg.get("content"), str):
                        content.append(msg["content"])
                    elif isinstance(msg.get("content"), list):
                        for block in msg["content"]:
                            if isinstance(block, dict) and block.get("type") == "text":
                                content.append(block.get("text", ""))
            except json.JSONDecodeError:
                continue

    return "\n".join(content)


def handle_user_prompt_submit(data: dict) -> None:
    """Pre-message hook: Save current token count before request."""
    session_id = data.get("session_id", "unknown")
    transcript_path = data.get("transcript_path", "")

    transcript_content = read_transcript(transcript_path)
    current_tokens = count_tokens(transcript_content)

    # Save to temp file for later comparison
    state_file = get_state_file(session_id)
    with open(state_file, "w") as f:
        json.dump({"pre_tokens": current_tokens}, f)


def handle_stop(data: dict) -> None:
    """Post-response hook: Calculate and report token delta."""
    session_id = data.get("session_id", "unknown")
    transcript_path = data.get("transcript_path", "")

    transcript_content = read_transcript(transcript_path)
    current_tokens = count_tokens(transcript_content)

    # Load pre-message count
    state_file = get_state_file(session_id)
    pre_tokens = 0
    if os.path.exists(state_file):
        try:
            with open(state_file, "r") as f:
                state = json.load(f)
                pre_tokens = state.get("pre_tokens", 0)
        except (json.JSONDecodeError, IOError):
            pass

    # Calculate delta
    delta_tokens = current_tokens - pre_tokens
    remaining = CONTEXT_LIMIT - current_tokens
    percentage = (current_tokens / CONTEXT_LIMIT) * 100

    # Report usage
    method = "tiktoken" if USE_TIKTOKEN else "estimated"
    print(f"Context ({method}): ~{current_tokens:,} tokens ({percentage:.1f}% used, ~{remaining:,} remaining)", file=sys.stderr)
    if delta_tokens > 0:
        print(f"This request: ~{delta_tokens:,} tokens", file=sys.stderr)


def main():
    data = json.load(sys.stdin)
    event = data.get("hook_event_name", "")

    if event == "UserPromptSubmit":
        handle_user_prompt_submit(data)
    elif event == "Stop":
        handle_stop(data)

    sys.exit(0)


if __name__ == "__main__":
    main()
```

**الإعداد:**
```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/context-tracker.py\""
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/context-tracker.py\""
          }
        ]
      }
    ]
  }
}
```

**كيف يعمل:**
1. ينطلق `UserPromptSubmit` قبل معالجة موجّهك - يحفظ عدد الرموز الحالي
2. ينطلق `Stop` بعد استجابة Claude - يحسب الفرق ويبلغ عن الاستخدام
3. تُعزل كل جلسة عبر `session_id` في اسم الملف المؤقت

**طرق عد الرموز:**

| الطريقة | الدقة | التبعيات | السرعة |
|---------|-------|----------|--------|
| تقدير الأحرف | ~80-90% | لا يوجد | <1ms |
| tiktoken (p50k_base) | ~90-95% | `pip install tiktoken` | <10ms |

> **ملاحظة:** لم تصدر Anthropic محلل رموز (tokenizer) رسمياً يعمل دون اتصال. كلتا الطريقتين تقريبيتان. يشمل السجل موجّهات المستخدم، وردود Claude، ومخرجات الأدوات؛ ومنذ v2.1.300 يسجل أيضاً موجّه النظام والأدوات والمعاملات لكل طلب API.

### المثال 7: تهيئة أذونات الوضع التلقائي (سكربت إعداد لمرة واحدة)

سكربت إعداد لمرة واحدة يملأ `~/.claude/settings.json` بقواعد أذونات آمنة تعادل خط الأساس للوضع التلقائي في Claude Code — 32 قاعدة افتراضياً، وتصل إلى 58 مع تفعيل كل راية فئة — دون أي خطاف، ودون تذكر خيارات مستقبلية. شغّله مرة واحدة؛ وهو آمن لإعادة التشغيل (يتخطى القواعد الموجودة بالفعل).

**الملف:** `09-advanced-features/setup-auto-mode-permissions.py`

```bash
# Preview what would be added
python3 09-advanced-features/setup-auto-mode-permissions.py --dry-run

# Apply
python3 09-advanced-features/setup-auto-mode-permissions.py
```

**ما الذي يُضاف:**

| الفئة | أمثلة |
|-------|-------|
| أدوات مدمجة | `Read(*)`, `Grep(*)`, `Agent(*)`, `WebSearch(*)` |
| تعديلات اختيارية (--include-edits) | `Edit(*)` |
| قراءة Git | `Bash(git status:*)`, `Bash(git log:*)`, `Bash(git diff:*)` |
| كتابة Git (محلية) | `Bash(git add:*)`, `Bash(git commit:*)`, `Bash(git checkout:*)` |
| مديرو الحزم | `Bash(npm ci:*)`, `Bash(npm install:*)`, `Bash(pip install:*)`, `Bash(pip3 install:*)` |
| البناء والاختبار | `Bash(make:*)`, `Bash(pytest:*)`, `Bash(go test:*)` |
| أوامر Shell الشائعة | `Bash(ls:*)`, `Bash(cat:*)`, `Bash(wc:*)` |
| GitHub CLI | `Bash(gh pr view:*)`, `Bash(gh pr create:*)`, `Bash(gh issue list:*)` |

**ما يُستبعد عمداً** (لا يضيفه هذا السكربت أبداً):
- `rm -rf`, `sudo`, force push, `git reset --hard`
- `DROP TABLE`, `kubectl delete`, `terraform destroy`
- `npm publish`, `curl | bash`, عمليات النشر الإنتاجية

### المثال 8: مسجل تقدم التعلم (SessionEnd)

سجّل الوحدات التي درستها في نهاية كل جلسة Claude Code. يُخزَّن التقدم في `~/.claude-howto-progress.json` — خارج المستودع، حتى ينجو من `git pull` دون أن يُكتب فوقه.

**لماذا `SessionEnd` وليس `Stop`؟**
ينطلق `Stop` بعد *كل* استجابة من Claude. أما `SessionEnd` فينطلق مرة واحدة عند انتهاء الجلسة — وهو بالضبط ما تريده لتدوين سجل نهاية الجلسة.

**لماذا لا توجد مطالبة تفاعلية؟**
تعمل الخطافات بدون طرفية متحكمة، لذا فإن `/dev/tty` غير متاح ولا يمكن للخطاف مطالبتك بالإدخال. مرّر الوحدات (والملاحظات الاختيارية) كمتغيرات بيئة عند تشغيل Claude Code، مثلاً `CLAUDE_HOWTO_MODULES=06,07 claude`.

**الملف:** `06-hooks/session-end.sh`

```bash
#!/usr/bin/env bash
# SessionEnd hook: records the modules worked on, then appends a session record
# to ~/.claude-howto-progress.json for persistent learning progress tracking.

PROGRESS_FILE="$HOME/.claude-howto-progress.json"

# Guard: only run inside this repo
if [[ "$CLAUDE_PROJECT_DIR" != *"claude-howto"* ]] && [[ "$PWD" != *"claude-howto"* ]]; then
  exit 0
fi

if [ ! -f "$PROGRESS_FILE" ]; then
  echo '{"sessions":[]}' > "$PROGRESS_FILE"
fi

DATE=$(date +"%Y-%m-%d")
TIME=$(date +"%H:%M")

# Modules worked on, e.g. launch with: CLAUDE_HOWTO_MODULES=06,07 claude
# 01=Slash  02=Memory  03=Skills  04=Subagents  05=MCP
# 06=Hooks  07=Plugins 08=Checkpoints 09=Advanced 10=CLI
INPUT="${CLAUDE_HOWTO_MODULES:-}"

if [ -z "$INPUT" ] || [ "$INPUT" = "skip" ]; then
  exit 0
fi

MODULES_JSON=$(echo "$INPUT" | tr ',' '\n' | tr -d ' ' | while read -r m; do
  case "$m" in
    01) echo '"01-slash-commands"' ;;
    02) echo '"02-memory"' ;;
    03) echo '"03-skills"' ;;
    04) echo '"04-subagents"' ;;
    05) echo '"05-mcp"' ;;
    06) echo '"06-hooks"' ;;
    07) echo '"07-plugins"' ;;
    08) echo '"08-checkpoints"' ;;
    09) echo '"09-advanced-features"' ;;
    10) echo '"10-cli"' ;;
    *)  echo "\"$m\"" ;;
  esac
done | paste -sd ',' -)

# Optional notes, e.g. CLAUDE_HOWTO_NOTES="tried the pre-commit example"
NOTES="${CLAUDE_HOWTO_NOTES:-}"

# Pass NOTES as a separate argument so Python handles JSON escaping —
# avoids broken JSON when notes contain quotes or backslashes.
python3 - "$PROGRESS_FILE" "$DATE" "$TIME" "$MODULES_JSON" "$NOTES" <<'PYEOF'
import sys, json

path, date, time_str, modules_raw, notes = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]

new_session = {
    "date": date,
    "time": time_str,
    "modules": json.loads(f"[{modules_raw}]") if modules_raw else [],
    "notes": notes,
}

with open(path, 'r') as f:
    data = json.load(f)

data.setdefault('sessions', []).append(new_session)

with open(path, 'w') as f:
    json.dump(data, f, indent=2)
PYEOF

echo " Saved to $PROGRESS_FILE"
```

**التثبيت** — انسخ السكربت إلى مجلد خطافات المشروع حتى يُحل المسار في `settings.json`:

```bash
mkdir -p .claude/hooks
cp 06-hooks/session-end.sh .claude/hooks/
chmod +x .claude/hooks/session-end.sh
```

**الإعداد** (في `.claude/settings.json`):

```json
{
  "hooks": {
    "SessionEnd": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR/.claude/hooks/session-end.sh\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

تمتلك خطافات SessionEnd ميزانية افتراضية قدرها 1.5 ثانية. يؤدي تعيين `"timeout"` لكل خطاف (بالثواني) إلى رفع الميزانية لتتطابق معه، حتى 60 ثانية؛ أما الخطاف الذي لا يملك `timeout` خاصاً به فيُُلغى بعد 1.5 ثانية.

**المخرجات — `~/.claude-howto-progress.json`:**

```json
{
  "sessions": [
    {
      "date": "2026-04-18",
      "time": "14:32",
      "modules": ["06-hooks", "07-plugins"],
      "notes": "Installed first hook, tried pre-commit example"
    }
  ]
}
```

**الأنماط الرئيسية الموضحة:**

| النمط | لماذا يهم |
|-------|-----------|
| حدث `SessionEnd` | ينطلق مرة واحدة عند الخروج — وليس بعد كل استجابة مثل `Stop` |
| `INPUT="${CLAUDE_HOWTO_MODULES:-}"` | لا تملك الخطافات طرفية (`/dev/tty` غير متاح)، لذا يأتي الإدخال من متغيرات البيئة |
| `"timeout": 10` | تُلغى خطافات SessionEnd بعد 1.5 ثانية ما لم تعيّن `timeout` خاصاً بها |
| `$CLAUDE_PROJECT_DIR` | مسار محمول — لا تكتب `/Users/yourname/...` بشكل ثابت أبداً |
| شرط حماية في الأعلى | يمنع تشغيل الخطاف في مشاريع غير ذات صلة إذا ثُبّت عالمياً |
| التخزين خارج المستودع | مسار `~/` ينجو من `git pull` دون الكتابة فوق بياناتك |

**المرافق: متتبع التقدم المرئي**

للحصول على واجهة مستخدم كاملة قائمة على مربعات الاختيار تغطي جميع الوحدات العشر، افتح المتتبع المضمّن في متصفحك:

```bash
open local-progress/index.html
```

يُخزَّن التقدم في `localStorage` الخاص بالمتصفح (لا يُكتب أبداً على القرص داخل المستودع).
استخدم زر **Export** لحفظ لقطة بصيغة JSON، و**Import** لاستعادتها.

## خطافات الإضافات (Plugin Hooks)

يمكن للإضافات تضمين خطافات في ملف `hooks/hooks.json` الخاص بها:

**الملف:** `plugins/hooks/hooks.json`

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}\"/scripts/validate.sh"
          }
        ]
      }
    ]
  }
}
```

**متغيرات البيئة في خطافات الإضافات:**
- `${CLAUDE_PLUGIN_ROOT}` - المسار إلى مجلد الإضافة
- `${CLAUDE_PLUGIN_DATA}` - المسار إلى مجلد بيانات الإضافة

يتيح هذا للإضافات تضمين خطافات تحقق وأتمتة مخصصة.

## خطافات أدوات MCP

تتبع أدوات MCP النمط `mcp__<server>__<tool>`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__memory__.*",
        "hooks": [
          {
            "type": "command",
            "command": "echo '{\"systemMessage\": \"Memory operation logged\"}'"
          }
        ]
      }
    ]
  }
}
```

## الاعتبارات الأمنية

### إخلاء مسؤولية

**استخدم على مسؤوليتك الخاصة**: تنفّذ الخطافات أوامر shell عشوائية. أنت وحدك المسؤول عن:
- الأوامر التي تهيئها
- أذونات الوصول إلى الملفات وتعديلها
- احتمال فقدان البيانات أو تلف النظام
- اختبار الخطافات في بيئات آمنة قبل الاستخدام الإنتاجي

### ملاحظات أمنية

- **مطلوب الثقة بمساحة العمل:** تتطلب أوامر مخرجات خطافات `statusLine` و`fileSuggestion` الآن قبول الثقة بمساحة العمل قبل أن تسري.
- **حجم الطرفية لسطر الحالة (v2.1.153):** تتلقى سكربتات أوامر سطر الحالة الآن متغيري البيئة `COLUMNS` و`LINES`، حتى يتمكن السكربت من تكييف مخرجاته مع عرض/ارتفاع الطرفية (مثلاً `[ "$COLUMNS" -lt 80 ] && short_output`).
- **خطافات HTTP ومتغيرات البيئة:** تتطلب خطافات HTTP قائمة `allowedEnvVars` صريحة لاستخدام استيفاء متغيرات البيئة في قيم الترويسات. يمنع هذا التسرب العرضي لمتغيرات البيئة الحساسة إلى نقاط نهاية بعيدة.
- **تسلسل الإعدادات المدارة:** يحترم إعداد `disableAllHooks` الآن تسلسل الإعدادات المدارة، مما يعني أن الإعدادات على مستوى المؤسسة يمكنها فرض تعطيل الخطافات بحيث لا يتمكن المستخدمون الأفراد من تجاوزه.
- **الموافقة التلقائية لـ PowerShell (v2.1.119):** يمكن الموافقة تلقائياً على أوامر أداة PowerShell في وضع الأذونات، مماثلاً لـ Bash. يحقق هذا تكافؤاً لمستخدمي Windows الذين يشغلون Claude Code بأدوات shell المدعومة بـ PowerShell.
- **إغلاق الموافقة التلقائية لمتغيرات البيئة المجردة في Bash (v2.1.145):** قبل v2.1.145، كان يمكن الموافقة تلقائياً على أمر Bash بصيغة `FOO=bar somecommand` (تعيين متغير مجرد مضمن مع أمر غير مدرج في قائمة السماح) عندما يكون `FOO=bar` وحده في قائمة السماح. يغلق v2.1.145 هذا — فتصل هذه الأوامر الآن إلى مطالبة الإذن. السكربتات التي تعتمد على السماح الضمني ستبدأ في المطالبة؛ أعد السماح لها صراحة عبر قاعدة إذن `Bash(...)` تغطي الأمر الكامل، وليس تعيين المتغير فقط.

### أفضل الممارسات

| افعل | لا تفعل |
|------|---------|
| تحقّق من جميع المدخلات وعقّمها | تثق ببيانات الإدخال بشكل أعمى |
| اقتبس متغيرات shell: `"$VAR"` | تستخدمها دون اقتباس: `$VAR` |
| احجب اجتياز المسار (`..`) | تسمح بمسارات عشوائية |
| استخدم مسارات مطلقة مع `$CLAUDE_PROJECT_DIR` | تكتب المسارات بشكل ثابت |
| تخطَّ الملفات الحساسة (`.env`، `.git/`، المفاتيح) | تعالج جميع الملفات |
| اختبر الخطافات بمعزل أولاً | تنشر خطافات غير مختبرة |
| استخدم `allowedEnvVars` صريحة لخطافات HTTP | تكشف جميع متغيرات البيئة للـ webhooks |

## التصحيح (Debugging)

### تفعيل وضع التصحيح

شغّل Claude مع راية التصحيح للحصول على سجلات مفصلة للخطافات:

```bash
claude --debug
```

### الوضع المطوّل (Verbose Mode)

استخدم `Ctrl+O` في Claude Code لتفعيل الوضع المطوّل ورؤية تقدم تنفيذ الخطافات.

### اختبار الخطافات بشكل مستقل

```bash
# Test with sample JSON input
echo '{"tool_name": "Bash", "tool_input": {"command": "ls -la"}}' | python3 .claude/hooks/validate-bash.py

# Check exit code
echo $?
```

## مثال إعداد كامل

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/validate-bash.py\"",
            "timeout": 10
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR/.claude/hooks/format-code.sh\"",
            "timeout": 30
          },
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/security-scan.py\"",
            "timeout": 10
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/validate-prompt.py\""
          }
        ]
      }
    ],
    "SessionStart": [
      {
        "matcher": "startup",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR/.claude/hooks/session-init.sh\""
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Verify all tasks are complete before stopping.",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

## تفاصيل تنفيذ الخطافات

| الجانب | السلوك |
|--------|--------|
| **المهلة** | 600 ثانية افتراضياً لـ command/http/mcp_tool (30 لـ prompt، 60 لـ agent)؛ قابلة للتهيئة لكل خطاف |
| **التوازي** | تعمل جميع الخطافات المطابقة بالتوازي؛ منذ v2.1.312، يعمل 24 خطاف prompt أو agent كحد أقصى في الوقت نفسه لكل جلسة (بما في ذلك الوكلاء الفرعيون)، بالإضافة إلى 12 كحد أقصى انتظرت أطول من مهلة حدثها، وينتظر الباقي دوره (v2.1.302–v2.1.311: 12 كحد أقصى لحدث واحد). |
| **إزالة التكرار** | تُزال أوامر الخطافات المتطابقة المكررة |
| **البيئة** | يعمل في المجلد الحالي ببيئة Claude Code |

## استكشاف الأخطاء وإصلاحها

### الخطاف لا ينفّذ
- تحقق من صحة صيغة إعداد JSON
- تحقق من أن نمط الـ matcher يطابق اسم الأداة
- تأكد من وجود السكربت وأنه قابل للتنفيذ: `chmod +x script.sh`
- شغّل `claude --debug` لرؤية سجلات تنفيذ الخطافات
- تحقق من أن الخطاف يقرأ JSON من stdin (وليس وسائط الأمر)

### الخطاف يحجب بشكل غير متوقع
- اختبر الخطاف بـ JSON تجريبي: `echo '{"tool_name": "Write", ...}' | ./hook.py`
- تحقق من رمز الخروج: يجب أن يكون 0 للسماح، و2 للحجب
- افحص مخرجات stderr (تُعرض عند رمز الخروج 2)

### أخطاء تحليل JSON
- اقرأ دائماً من stdin، وليس من وسائط الأمر
- استخدم تحليل JSON الصحيح (وليس معالجة النصوص)
- تعامل مع الحقول المفقودة بسلاسة

## التثبيت

### الخطوة 1: إنشاء مجلد الخطافات
```bash
mkdir -p ~/.claude/hooks
```

### الخطوة 2: نسخ خطافات الأمثلة
```bash
cp 06-hooks/*.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh
```

### الخطوة 3: التهيئة في الإعدادات
عدّل `~/.claude/settings.json` أو `.claude/settings.json` بإعداد الخطاف الموضح أعلاه.

## مفاهيم ذات صلة

- **[نقاط التحقق والتراجع](../08-checkpoints/)** - حفظ واستعادة حالة المحادثة
- **[أوامر Slash](../01-slash-commands/)** - إنشاء أوامر slash مخصصة
- **[المهارات (Skills)](../03-skills/)** - قدرات مستقلة قابلة لإعادة الاستخدام
- **[الوكلاء الفرعيون (Subagents)](../04-subagents/)** - تنفيذ المهام المفوّض
- **[الإضافات (Plugins)](../07-plugins/)** - حزم امتدادات مجمّعة
- **[الميزات المتقدمة](../09-advanced-features/)** - استكشاف قدرات Claude Code المتقدمة

## موارد إضافية

- **[التوثيق الرسمي للخطافات](https://code.claude.com/docs/en/hooks)** - المرجع الكامل للخطافات
- **[مرجع CLI](https://code.claude.com/docs/en/cli-reference)** - توثيق واجهة سطر الأوامر
- **[دليل الذاكرة](../02-memory/)** - تهيئة السياق الدائم

---

**آخر تحديث**: 13 نوفمبر 2026
**إصدار Claude Code**: 2.1.323
**المصادر**:
- https://code.claude.com/docs/en/hooks
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/plugins/manifest-reference#quoting-and-path-separators
- https://github.com/anthropics/claude-code/releases/tag/v2.1.295
- https://code.claude.com/docs/en/hooks#pretooluse
- https://code.claude.com/docs/en/hooks#pretooluse-decision-control
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/hooks#userpromptsubmit-input
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later
- https://code.claude.com/docs/en/hooks-guide#limitations
- https://code.claude.com/docs/en/hooks#notification
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/hooks#limits-on-skill-hooks
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/hooks#failed-hooks-on-windows-without-git-bash
- https://code.claude.com/docs/en/changelog#2-1-312
- https://code.claude.com/docs/en/changelog#2-1-314
- https://code.claude.com/docs/en/hooks#pretooluse-ask-decisions-in-auto-mode
- https://code.claude.com/docs/en/hooks#common-input-fields
- https://code.claude.com/docs/en/hooks#json-output
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/model-config#extended-context
- https://code.claude.com/docs/en/agent-sdk/hooks#block-the-action-when-a-callback-fails
- https://code.claude.com/docs/en/hooks#mcp-tool-hook-fields
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/hooks#posttooluse-after-an-interrupt
- https://code.claude.com/docs/en/changelog#2-1-323
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
