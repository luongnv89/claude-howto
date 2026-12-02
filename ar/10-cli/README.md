<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# مرجع سطر الأوامر (CLI Reference)

## نظرة عامة

واجهة سطر الأوامر Claude Code CLI هي الطريقة الأساسية للتفاعل مع Claude Code. وهي توفر خيارات قوية لتشغيل الاستعلامات، وإدارة الجلسات، وتكوين النماذج، ودمج Claude في سير عمل التطوير الخاص بك.

## البنية المعمارية

```mermaid
graph TD
    A["User Terminal"] -->|"claude [options] [query]"| B["Claude Code CLI"]
    B -->|Interactive| C["REPL Mode"]
    B -->|"--print"| D["Print Mode (SDK)"]
    B -->|"--resume"| E["Session Resume"]
    C -->|Conversation| F["Claude API"]
    D -->|Single Query| F
    E -->|Load Context| F
    F -->|Response| G["Output"]
    G -->|text/json/stream-json| H["Terminal/Pipe"]
```

## وقت التشغيل والتغليف

منذ **v2.1.113**، يطلق Claude Code CLI **ملفاً ثنائياً أصلياً لكل منصة** (macOS، Linux، Windows) عبر تبعيات npm اختيارية. يُطابق الثنائي مع نظام التشغيل والمعمارية لديك وقت التثبيت — ولم يعد وقت تشغيل JavaScript المجمّع الأقدم هو الافتراضي على macOS أو Linux.

**التثبيت الموصى به** هو المثبت الأصلي (`curl -fsSL https://claude.ai/install.sh | bash`؛ وعلى Windows `irm https://claude.ai/install.ps1 | iex`). التثبيت عبر npm متوقف في ملف README الرسمي؛ فضّل المثبت الأصلي، أو Homebrew (`brew install --cask claude-code`)، أو WinGet (`winget install Anthropic.ClaudeCode`). وللمرجعية، يثبت `npm install -g @anthropic-ai/claude-code` (Node.js 22+) الثنائي الأصلي نفسه عبر تبعية اختيارية لكل منصة. في npm 12، الذي يتخطى خطوة postinstall لـ Claude Code افتراضياً، ينتهي ذلك التثبيت بالخطأ `Error: claude native binary not installed.` — انتقل إلى المثبت الأصلي أو اتبع [إصلاح تثبيت npm 12](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install).

**مضيف التنزيل** (v2.1.116+): تُقدّم حزم الثنائيات الأصلية من `https://downloads.claude.ai/claude-code-releases`.

> **مستخدمو الشركات / الوكيل (Proxy)**: إذا كانت شبكتك تتطلب قائمة سماح صريحة، فأضف `downloads.claude.ai` (و`https://downloads.claude.ai/claude-code-releases`) إلى قواعد خروج الوكيل. ستحتاج البيئات التي كانت تسمح سابقاً بـ `storage.googleapis.com` أو سجل npm فقط إلى التحديث وإلا سيفشل `claude update` والتثبيت الأولي. على Bedrock وMantle وVertex وFoundry، يحمّل Claude Code أيضاً إعدادات النماذج من ملف موقّع على `downloads.claude.ai` (v2.1.311)؛ اضبط `CLAUDE_CODE_MODEL_CATALOG=off` لإيقاف ذلك.

لا تزال حزمة JavaScript الأقدم تُنتج لنظام Windows وللبيئات التي تثبتها؛ وتستمر تلك التثبيتات في تضمين Glob وGrep كأداتين من الدرجة الأولى (راجع حاشية Glob/Grep تحت [الأدوات](#إدارة-الأدوات-والأذونات)).

## أوامر CLI

| الأمر | الوصف | مثال |
|-------|-------|------|
| `claude` | بدء REPL تفاعلي | `claude` |
| `claude "query"` | بدء REPL بمطالبة أولية | `claude "explain this project"` |
| `claude -p "query"` | وضع الطباعة - استعلام ثم خروج | `claude -p "explain this function"` |
| `cat file \| claude -p "query"` | معالجة المحتوى الممرر عبر الأنبوب | `cat logs.txt \| claude -p "explain"` |
| `claude -c` | متابعة أحدث محادثة | `claude -c` |
| `claude -c -p "query"` | المتابعة في وضع الطباعة | `claude -c -p "check for type errors"` |
| `claude -r "<session>" "query"` | استئناف جلسة بالمعرّف أو الاسم | `claude -r "auth-refactor" "finish this PR"` |
| `claude update` | التحديث إلى أحدث إصدار | `claude update` |
| `/restart` (أمر slash، الاسم البديل `/update`) | إعادة تشغيل Claude Code واستئناف هذه الجلسة لتطبيق تحديث مثبت. خطط Pro وMax وUltra؛ التثبيت الأصلي على macOS أو Linux، وليس WSL (v2.1.288+) | `/restart` |
| `/doctor` (أمر slash) | تشخيص التثبيت والتكوين وصحة الإضافات. منذ v2.1.116 يمكن فتحه **أثناء استجابة Claude**، ويعرض أيقونات الحالة مضمنةً، ويقبل ضغطة `f` لإصلاح المشكلات المكتشفة تلقائياً. وحدّث v2.1.178 التخطيط إلى شجرة مسطحة بأيقونات حالة أوضح وأوامر مميزة | نفّذ `/doctor` داخل REPL |
| `claude mcp` | تكوين خوادم MCP (بما في ذلك `login`/`logout` للمصادقة، v2.1.186+) | راجع [توثيق MCP](../05-mcp/) |
| `claude mcp serve` | تشغيل Claude Code كخادم MCP | `claude mcp serve` |
| `claude agents` | فتح **عرض الوكيل (Agent View)** (معاينة بحثية، v2.1.139+) — مدير جلسات متعدد يسرد كل جلسة Claude Code مع حالتها. راجع [عرض الوكيل](#عرض-الوكيل-claude-agents-v21139) أدناه. | `claude agents` |
| `claude auto-mode defaults` | طباعة القواعد الافتراضية للوضع التلقائي بصيغة JSON | `claude auto-mode defaults` |
| `claude auto-mode reset` | استعادة إعدادات الوضع التلقائي الافتراضية، مع مطالبة تأكيد (`--yes` للتخطي) (v2.1.212) | `claude auto-mode reset --yes` |
| `claude remote-control` | بدء خادم Remote Control (وضع الخادم، دون جلسة تفاعلية محلية؛ يخدم عدة جلسات، `--capacity` الافتراضي 32) | `claude remote-control --name "My Project"` |
| `claude --remote-control [name]` | بدء جلسة تفاعلية مع تفعيل Remote Control (الاسم البديل `--rc`) | `claude --rc` |
| `claude plugin` | إدارة الإضافات (تثبيت، تفعيل، تعطيل) | `claude plugin install my-plugin` |
| `claude plugin init <name>` | إنشاء هيكل إضافة جديدة في `~/.claude/skills/<name>/` (عامة للمستخدم) — تُحمّل تلقائياً في الجلسة التالية كـ `<name>@skills-dir`، دون حاجة إلى سوق (v2.1.157+) | `claude plugin init my-plugin` |
| `claude plugin tag [path]` | إنشاء وسم git لإصدار `{name}--v{version}` للإضافة في `[path]`، مع التحقق من تطابق `plugin.json` وأي إدخال سوق محيط (v2.1.118+) | `claude plugin tag ./my-plugin` |
| `claude install [version]` | تثبيت إصدار ثنائي أصلي محدد. يقبل `stable` أو `latest` أو سلسلة إصدار صريحة | `claude install 2.1.131` |
| `claude purge [path]` | حذف جميع حالات Claude Code المحلية لمشروع (النصوص، المهام، سجلات التصحيح، سجل تعديلات الملفات، سجل المطالبات، وإدخال `~/.claude.json`). احذف `[path]` لمنتقي تفاعلي. الخيارات: `--dry-run` للمعاينة، `-y/--yes` لتخطي التأكيد، `-i/--interactive` لتأكيد كل عنصر، `--all` لكل مشروع (v2.1.126+) — أُعيدت تسميته من `claude project purge` في v2.1.288؛ لا يزال الاسم القديم يعمل ويطبع إشعاراً | `claude purge ~/work/repo --dry-run` |
| `claude plugin prune` | إزالة تبعيات الإضافات المثبتة تلقائياً اليتيمة (بعد إزالة الإضافة الأب). يفعل `plugin uninstall --prune` التسلسل نفسه بعد إلغاء تثبيت هدف (v2.1.121+) | `claude plugin prune` |
| `claude ultrareview [target]` | تشغيل `/ultrareview` بشكل غير تفاعلي. يطبع النتائج إلى stdout، ويخرج بـ 0 عند النجاح / 1 عند الفشل / 130 عند المقاطعة بـ Ctrl-C. استخدم `--json` للحمولة الخام، و`--timeout <minutes>` لتجاوز الافتراضي البالغ 45 دقيقة (منذ v2.1.260)، و`--post` / `--no-post` للتحكم فيما إذا كانت النتائج تُنشر على PR. في مجلد لم تثق به يسأل في الطرفية وإلا يخرج بـ 1؛ في السكربتات وCI، ألحق `--trust-workspace` بعد الهدف (v2.1.309+). **يتطلب Claude Code v2.1.227 أو أحدث** | `claude ultrareview 1234 --json --no-post` |
| `claude self-hosted-runner [setup\|doctor\|orchestrator]` | بدء مشغّل يستضيف جلسات Claude Code السحابية على جهازك أو حاويتك. `setup` هو جولة إرشادية للمشغّل، و`doctor` يشخّص مشغّلاً منشوراً، و`orchestrator` يطلق مشغّلات عند الطلب (`--shutdown-drain-sec` الخاص به، v2.1.299، يتيح لخطافات الاستطلاع والإطلاق الجارية الانتهاء عند SIGTERM). **خطط Team وEnterprise؛ يتطلب Claude Code v2.1.224 أو أحدث.** على Windows، يتطلب بدء التشغيل `--base-dir` صريحاً (v2.1.229). منذ v2.1.307 تتوقف خطافات السحب (checkout) بعد 30 دقيقة افتراضياً، مما يفشل إعداد الجلسة؛ ارفع `--checkout-hook-timeout-min` أو اضبطه على `0`. منذ v2.1.311، يبقي `--hold-idle-file <path>` و`--max-hold-min <n>` (الافتراضي `1440`، و`0` يوقفه) الجلسة الخاملة بينما يبلغ مضيفك عن عمليات تركتها تعمل | `claude self-hosted-runner setup` |
| `claude auth login` | تسجيل الدخول (يدعم `--email` و`--sso`). منذ v2.1.126، يقبل رمز OAuth الملصوق في الطرفية كبديل عندما يتعذر على رد نداء المتصفح الوصول إلى localhost (WSL2، SSH، الحاويات) | `claude auth login --email user@example.com` |
| `claude auth logout` | تسجيل الخروج من الحساب الحالي | `claude auth logout` |
| `claude auth status` | التحقق من حالة المصادقة (خروج 0 إذا كان مسجلاً، 1 إذا لم يكن)؛ منذ v2.1.318 تتضمن مخرجاته `loginExpiresAt`، وهو تاريخ انتهاء تسجيل دخول claude.ai المخزن | `claude auth status` |

## الخيارات الأساسية (Core Flags)

| الخيار | الوصف | مثال |
|--------|-------|------|
| `-p, --print` | طباعة الاستجابة دون وضع تفاعلي | `claude -p "query"` |
| `-c, --continue` | تحميل أحدث محادثة | `claude --continue` |
| `-r, --resume` | استئناف جلسة محددة بالمعرّف أو الاسم | `claude --resume auth-refactor` |
| `-v, --version` | إخراج رقم الإصدار | `claude -v` |
| `--system-prompt-snapshot off` | تصيير موجه النظام من جديد في كل طلب بدلاً من إعادة استخدام الموجه المسجل مع المحادثة. مفيد أثناء التكرار على نص الموجه (v2.1.257+) | `claude --system-prompt-snapshot off` |
| `-w, --worktree` | البدء في شجرة عمل git معزولة. يقبل رابط طلب دمج GitLab بالإضافة إلى رابط GitHub PR منذ v2.1.233 | `claude -w` |
| `-n, --name` | اسم عرض الجلسة | `claude -n "auth-refactor"` |
| `--from-pr <url-or-number>` | استئناف الجلسات المرتبطة بطلب سحب/دمج. يقبل روابط GitHub (السحابي وEnterprise) وGitLab MR وBitbucket PR منذ v2.1.119؛ سابقاً GitHub.com فقط | `claude --from-pr 42` أو `claude --from-pr https://gitlab.example.com/org/repo/-/merge_requests/17` |
| `--cloud [description\|session_id\|url]` | إنشاء جلسة سحابية على claude.ai بالوصف المحدد، أو الارتباط بجلسة موجودة بمعرّف الجلسة أو رابط claude.ai/code | `claude --cloud "implement API"` |
| `--remote "task"` | **اسم بديل متوقف لـ `--cloud`**، بما في ذلك صيغة الجلسة الموجودة. استخدم `--cloud` بدلاً منه | `claude --remote "implement API"` |
| `--remote-control, --rc` | جلسة تفاعلية مع Remote Control | `claude --rc` |
| `--teleport [session]` | استئناف جلسة ويب محلياً. تفتح الصيغة المجردة منتقياً لجلسات الويب الخاصة بك؛ مرر معرّف جلسة لاستئناف تلك الجلسة مباشرة. يتطلب اشتراك claude.ai | `claude --teleport` |
| `--teammate-mode` | وضع عرض فريق الوكلاء | `claude --teammate-mode tmux` |
| `--bare` | الوضع الأدنى (تخطي الخطافات والمهارات والإضافات وMCP والذاكرة التلقائية وCLAUDE.md) | `claude --bare` |
| `--safe-mode` | البدء مع تعطيل جميع التخصيصات (CLAUDE.md، الإضافات، المهارات، الخطافات، MCP) لعزل مشكلات التكوين؛ أيضاً `CLAUDE_CODE_SAFE_MODE=1` (v2.1.169) | `claude --safe-mode` |
| `--restricted` | قفل الجلسة للاستخدام غير الموثوق أو المشترك: يزيل أدوات تشغيل الأوامر والكود المدمجة وWebFetch، ويتجاهل إعدادات المستخدم/المشروع/المحلية، ويحصر أدوات الملفات في مجلدات العمل، ويرفض `bypassPermissions` والجلسات السحابية. أيضاً `CLAUDE_CODE_RESTRICTED=1` (v2.1.248+) | `claude --restricted -p "summarize this repo"` |
| `--permission-mode auto` | البدء في وضع الأذونات التلقائي (يحل محل خيار `--enable-auto-mode` المُزال، غير موجود منذ v2.1.111) | `claude --permission-mode auto` |
| `--channels` | الاشتراك في إضافات قنوات MCP. يجب أن تكون الإدخالات موسومة بـ `plugin:<name>@<marketplace>`؛ وتُرفض الأسماء المجردة | `claude --channels plugin:discord@my-marketplace` |
| `--chrome` / `--no-chrome` | تفعيل/تعطيل التكامل مع متصفح Chrome | `claude --chrome` |
| `--effort` | تعيين مستوى جهد التفكير | `claude --effort high` |
| `--desktop` | فتح الجلسة في تطبيق Claude لسطح المكتب على المجلد الحالي؛ أضف `--continue` أو `--resume <id>` لاختيار الجلسة (v2.1.285) | `claude --desktop --continue` |
| `--init` / `--init-only` | يشغّل `--init` خطافات التهيئة (Setup) قبل الجلسة، في وضع الطباعة فقط؛ ويشغّل `--init-only` خطافات Setup و`SessionStart` ثم يخرج | `claude -p --init "query"` |
| `--maintenance` | تشغيل خطافات الصيانة (Setup) قبل الجلسة (وضع الطباعة فقط) | `claude -p --maintenance "query"` |
| `--disable-slash-commands` | تعطيل جميع المهارات وأوامر slash | `claude --disable-slash-commands` |
| `--no-session-persistence` | تعطيل حفظ الجلسات (وضع الطباعة) | `claude -p --no-session-persistence "query"` |
| `--exclude-dynamic-system-prompt-sections` | استبعاد الأقسام الديناميكية من موجه النظام لتحسين معدلات إصابة ذاكرة التخزين المؤقت للمطالبات | `claude -p --exclude-dynamic-system-prompt-sections "query"` |

### الوضع المقيد (`--restricted`، v2.1.248+)

خيار `--restricted` (أو `CLAUDE_CODE_RESTRICTED=1`) مخصص لتشغيل `claude` نيابةً عن شخص لا تتحكم في مدخلاته — مثل بيئة تقييم على جهاز مشترك، أو مهمة CI يطلقها مساهم خارجي، أو صندوق عرض تجريبي. وهو يطبق جميع ما يلي:

- **يزيل الأدوات التي تشغّل الأوامر أو الكود** — Bash وPowerShell وREPL — بالإضافة إلى WebFetch، ما لم تسمها `--tools` صراحةً.
- **يتجاهل ملفات إعدادات المستخدم والمشروع والإعدادات المحلية.** تظل الإعدادات المُدارة وملف `--settings` الصريح سارية، بحيث يحتفظ المسؤول بالتحكم بينما لا يمكن لملف `.claude/settings.json` مُلتزم به في المستودع توسيع وضع الحماية.
- **يحصر أدوات الملفات في مجلدات العمل**، بحيث لا تستطيع القراءات والكتابات الهروب من المسارات التي بدأت فيها.
- **يرفض `bypassPermissions`**، بأي طريقة طُلب بها.
- **يرفض إنشاء جلسات سحابية**، بحيث لا يتمكن تشغيل مقيد من دفع العمل خارج الجهاز.

```bash
# Evaluation harness: no shell, no network fetches, no settings inheritance
claude --restricted -p "summarize the architecture of this repo"

# Same lockdown, but deliberately re-enable one tool
claude --restricted --tools WebFetch -p "check the linked RFC"
```

> **ملاحظة**: `--restricted` قفل أكثر خشونة من `--permission-mode`. فهو يزيل الأدوات تماماً بدلاً من طلب الإذن لها، لذا لا يمكن توسيع جلسة مقيدة من داخل الجلسة.

### الوضع التفاعلي مقابل وضع الطباعة

```mermaid
graph LR
    A["claude"] -->|Default| B["Interactive REPL"]
    A -->|"-p flag"| C["Print Mode"]
    B -->|Features| D["Multi-turn conversation<br>Tab completion<br>History<br>Slash commands"]
    C -->|Features| E["Single query<br>Scriptable<br>Pipeable<br>JSON output"]
```

**الوضع التفاعلي** (الافتراضي):
```bash
# Start interactive session
claude

# Start with initial prompt
claude "explain the authentication flow"
```

**وضع الطباعة** (غير تفاعلي):
```bash
# Single query, then exit
claude -p "what does this function do?"

# Process file content
cat error.log | claude -p "explain this error"

# Chain with other tools
claude -p "list todos" | grep "URGENT"
```

## النموذج والتكوين

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--model` | تعيين النموذج (`sonnet`، `opus`، `haiku`، أو الاسم الكامل) | `claude --model opus` |
| `--fallback-model` | تراجع تلقائي للنموذج عندما يكون الأساسي مثقلاً بالحمل/غير متاح؛ عيّن ما يصل إلى ثلاثة عبر إعداد `fallbackModel`. ينطبق على الجلسات التفاعلية أيضاً منذ v2.1.166 (سابقاً وضع الطباعة فقط) | `claude -p --fallback-model sonnet "query"` |
| `--agent` | تحديد الوكيل للجلسة | `claude --agent my-custom-agent` |
| `--agents` | تعريف وكلاء فرعيين مخصصين عبر JSON | راجع [إعداد الوكلاء](#إعداد-الوكلاء-agents-configuration) |
| `--effort` | تعيين مستوى الجهد (`low`، `medium`، `high`، `xhigh`، `max`) | `claude --effort xhigh` |

### أمثلة اختيار النموذج

```bash
# Use Opus 5.5 for complex tasks
claude --model opus "design a caching strategy"

# Use Haiku for quick tasks (Haiku 5.5 on the Anthropic API since v2.1.293; Haiku 4.5 on Bedrock, Vertex, and Foundry)
claude --model haiku -p "format this JSON"

# Full model name
claude --model claude-sonnet-4-6 "review this code"

# With fallback for reliability
claude -p --model opus --fallback-model sonnet "analyze architecture"

# Use opusplan (Opus plans, Sonnet executes)
claude --model opusplan "design and implement the caching layer"
```

> **اكتشاف نماذج البوابة (v2.1.129+، اختياري)**: عندما يشير `ANTHROPIC_BASE_URL` إلى بوابة متوافقة مع Anthropic، اضبط `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1` لملء `/model` من نقطة نهاية `/v1/models` الخاصة بالبوابة. بدون متغير البيئة، يتراجع `/model` إلى القائمة الثابتة المدمجة. الخيار اختياري (تغيّر في v2.1.129) لأن استدعاء الاكتشاف قد يعرض نماذج قد لا يحق للمستخدم استخدامها؛ كان v2.1.126 يجعله ضمنياً وقد أُعيد هذا السلوك.

> **سياق 1M خلف عنوان أساسي مخصص (v2.1.285)**: تستخدم الجلسات التي يشير فيها `ANTHROPIC_BASE_URL` إلى نقطة نهاية مخصصة الآن نافذة سياق 1M للنماذج التي تمتلكها (Opus 4.7+، Sonnet 5+، Fable). إذا توقفت بوابتك عند 200K، فنفّذ `/autocompact 200k`.

> **سياق 1M افتراضياً على المزودات الخارجية (v2.1.287)**: يستخدم Opus 4.7+ وFable الآن نافذة سياق 1M افتراضياً على Amazon Bedrock وGoogle Vertex AI وMicrosoft Foundry وبوابة تطبيقات Claude، دون لاحقة `[1m]`. اضبط `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` لإبقائها عند 200K.

> **النموذج الافتراضي للمؤسسة (v2.1.196)**: عندما يضبط مسؤول المؤسسة نموذجاً افتراضياً، يوسمه `/model` بـ "Org default" (أو "Role default").

## تخصيص موجه النظام

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--system-prompt` | استبدال موجه النظام الافتراضي بالكامل | `claude --system-prompt "You are a Python expert"` |
| `--system-prompt-file` | تحميل الموجه من ملف، مستبدلاً الموجه الافتراضي | `claude -p --system-prompt-file ./prompt.txt "query"` |
| `--append-system-prompt` | الإلحاق بالموجه الافتراضي | `claude --append-system-prompt "Always use TypeScript"` |
| `--append-subagent-system-prompt` | إلحاق نص بموجه النظام الخاص بكل وكيل فرعي (غير تفاعلي) | `claude -p --append-subagent-system-prompt "Cite sources" "query"` |
| `--append-subagent-system-prompt-file` | (v2.1.261) تحميل ذلك النص الملحق من ملف بدلاً من ذلك، للمطالبات الأطول من أن تُمرر في سطر الأوامر. غير تفاعلي فقط، و**لا يمكن دمجه** مع `--append-subagent-system-prompt` | `claude -p --append-subagent-system-prompt-file ./subagent-rules.txt "query"` |

### أمثلة موجه النظام

```bash
# Complete custom persona
claude --system-prompt "You are a senior security engineer. Focus on vulnerabilities."

# Append specific instructions
claude --append-system-prompt "Always include unit tests with code examples"

# Load complex prompt from file
claude -p --system-prompt-file ./prompts/code-reviewer.txt "review main.py"
```

### مقارنة خيارات موجه النظام

| الخيار | السلوك | التفاعلي | الطباعة |
|--------|--------|----------|---------|
| `--system-prompt` | يستبدل موجه النظام الافتراضي بالكامل | ✅ | ✅ |
| `--system-prompt-file` | يستبدل بموجه من ملف | ✅ | ✅ |
| `--append-system-prompt` | يلحق بموجه النظام الافتراضي | ✅ | ✅ |

**تعمل جميع خيارات موجه النظام في كلٍّ من الوضع التفاعلي ووضع الطباعة (وصيغ الملفات منذ v2.1.69). يستبدل `--system-prompt` و`--system-prompt-file` الموجه الافتراضي؛ وتضيف خيارات الإلحاق إليه.**

## إدارة الأدوات والأذونات

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--tools` | تقييد الأدوات المدمجة المتاحة | `claude -p --tools "Bash,Edit,Read" "query"` |
| `--allowedTools` | الأدوات التي تُنفذ دون مطالبة | `"Bash(git log:*)" "Read"` |
| `--disallowedTools` | الأدوات المُزالة من السياق | `"Bash(rm:*)" "Edit"` |
| `--dangerously-skip-permissions` | تخطي جميع مطالبات الأذونات | `claude --dangerously-skip-permissions` |
| `--permission-mode` | البدء في وضع الأذونات المحدد | `claude --permission-mode auto` |
| `--permission-prompt-tool` | أداة MCP التي تجيب على مطالبات الأذونات في وضع الطباعة؛ مرر اسمها الكامل `mcp__<server>__<tool>`، من خادم يحمّله التشغيل | `claude -p --mcp-config ./mcp.json --permission-prompt-tool mcp__permissions__approve "query"` |
| `--permission-prompts` | (v2.1.259) من يجيب على مطالبات الأذونات في وضع الطباعة. الافتراضي `host` يرسلها إلى مضيف Agent SDK أو أداة `--permission-prompt-tool`؛ مرر `none` عندما لا يستطيع أحد الإجابة ويرفضها Claude Code بدلاً من ذلك | `claude -p --permission-prompts none "query"` |

> **تحديث v2.1.111**: أُزيل `--enable-auto-mode`؛ وأصبح الوضع التلقائي الآن في دورة `Shift+Tab` افتراضياً — استخدم `--permission-mode auto` للبدء فيه مباشرة.

> **حاشية Glob / Grep (v2.1.113+)**: في إصدارات macOS/Linux الأصلية، يُقدّم `Glob` و`Grep` كثنائيي `bfs` و`ugrep` مضمنين يُستدعيان عبر أداة Bash بدلاً من كونهما أداتين منفصلتين من الدرجة الأولى. لا تزال تثبيتات Windows وnpm المجمعة (JS) تعرضهما كأداتين مستقلتين. وبالنسبة لقوائم `allowedTools` / `disallowedTools` للوكلاء الفرعيين، فإن استبدال الخلفية شفاف — يمكنك الاستمرار في الإشارة إلى `Glob` / `Grep` في تكوينك على كل منصة.

> **الموافقة التلقائية لـ PowerShell (v2.1.119)**: يمكن الموافقة تلقائياً على أوامر أداة PowerShell في وضع الأذونات بالطريقة نفسها تماماً التي تُعامل بها أوامر Bash. استخدم صيغة المطابقة نفسها التي تستخدمها بالفعل لقواعد `Bash(...)` لتحديد نطاق أذونات PowerShell — على سبيل المثال، `PowerShell(Get-ChildItem:*)`.

> **احترام `--permission-mode` عند الاستئناف (v2.1.132+)**: يحترم `claude -p --continue --permission-mode plan` (و`--resume`) الخيار الآن. كانت الإصدارات الأقدم تسقط `--permission-mode` بصمت عند استئناف جلسة، لذا فإن جلسة وضع التخطيط المستأنفة دون إعادة تمرير الخيار كانت تتراجع بصمت — وقد تم إصلاح ذلك.

> **تشديد الأذونات (v2.1.214)**: تتطلب أوامر Docker/Podman التي تستخدم خيارات إعادة توجيه الخادم الخفي (مثل `--url`، `--connection`، `--identity`) الآن مطالبة إذن بدلاً من التشغيل تلقائياً. كما تتطلب أوامر `file` التي تستخدم `-m`/`--magic-file` أو `-f`/`--files-from` إذناً الآن. وتطلب أوامر Bash التي تتجاوز 10,000 حرف دائماً الإذن، بغض النظر عن قواعد السماح.

> **تشديد الأذونات (v2.1.319–v2.1.321)**: تسأل أداة Bash الآن قبل تشغيل `which` بخيارات خارج مجموعة البحث/العرض؛ ولم تعد أوامر القراءة فقط المغلفة بـ `timeout DURATION` بسيط (مثل `timeout 30 rg foo`) تطلب الإذن؛ وتُرفض قاعدة سؤال Bash أو PowerShell الدقيقة للجلسة، ولا يُسأل عنها، عندما تغطي قاعدة رفض أوسع الأمر (v2.1.319). ويحصل `cp` و`mv` المكتوبان بمسار، مثل `/bin/cp`، على فحوصات المسار نفسها كـ `cp` و`mv`، وتنطبق قواعد الرفض ومطالبات الملفات المحمية الآن على الملف الذي يكتب فيه `cp` أو `mv` داخل مجلد (v2.1.321).

> **تشديد الأذونات (v2.1.323)**: يحذر Claude Code عند بدء التشغيل بشأن قاعدة سماح Bash تحتوي على `*` في قيمة متغير، مثل `Bash(PORT=* npm run dev)`. ويصلح قواعد السماح ذات البدل الملتصق، مثل `Bash(ls*)`، التي تخطت مطالبة الإذن في بعض الحالات؛ والقاعدة التي تسمي متغيراً، مثل `Bash(NODE_ENV*)`، تسأل الآن. ولم تعد قواعد رفض وسؤال Bash تفوّت بعض الأوامر المشغلة عبر `sudo` و`env` والأغلفة المماثلة، وأُصلحت حالة حيث كان بإمكان أداتي Write وEdit الكتابة إلى مسار تغطيه قاعدة رفض `Read`. ومع تعيين `plansDirectory`، تُرفض كتابة ملف خطة لا يمكن إثبات بقائها داخل المشروع. ولم تعد مطالبات Bash تعرض "don't ask again" للأوامر التي تكتب في مسارات حساسة مثل `.git` أو `.claude`، حيث لم توقف القاعدة المحفوظة المطالبة التالية، و"don't ask again" على قاعدة سماح تبدو وكأنها تحمل سراً، أو التي ستُحفظ في `settings.local.json` يتتبعه git، تستمر للجلسة فقط ولا تُحفظ.

> **تشديد الأذونات (v2.1.325)**: تسأل أوامر git للقراءة فقط الآن أولاً في مستودع ليس مستودع المشروع أو مستودعاً وثقت به؛ لتشغيلها هناك دون مطالبات، سمِّ ذلك المستودع باستخدام `--add-dir`، وليس إعداد `additionalDirectories`. وتستمر قواعد الرفض والسؤال النسبية مثل `Read(./.env)` في تغطية المشروع بعد `cd`، وتنطبق الآن أيضاً في المجلدات المضافة. وبعض أوامر Bash المركبة التي كانت تعمل دون سؤال تسأل الآن، ولم يعد بإمكان قاعدة سماح Bash تشغيل برنامج مختلف عما تسميه، وبعض قواعد الرفض والسؤال التي لم تكن تنطبق على أوامر Bash معينة أصبحت تنطبق الآن. ومع تعيين `plansDirectory`، يُحفظ تعديل خطة موافق عليه لا يستطيع المجلد استيعابه في مجلد الخطط الافتراضي، ويوضح تحذير المكان والسبب. تأتي هذه من سجل التغييرات؛ ولا تدرج وثائق الأذونات تغييرات git والمجلدات المضافة بعد.

### أمثلة الأذونات

```bash
# Read-only mode for code review
claude --permission-mode plan "review this codebase"

# Restrict to safe tools only
claude --tools "Read,Grep,Glob" -p "find all TODO comments"

# Allow specific git commands without prompts
claude --allowedTools "Bash(git status:*)" "Bash(git log:*)"

# Block dangerous operations
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"
```

> **مطابقة المعاملات `Tool(param:value)` (v2.1.178)**: تتبع قواعد الأذونات التنسيق `Tool` (كل استخدام) أو `Tool(specifier)`. اعتباراً من v2.1.178، يمكن للمحدد مطابقة **معاملات** إدخال الأداة، وليس فقط أنماط الأوامر أو المسارات — باستخدام صيغة `Tool(param:value)` مع دعم البدل. يعمم هذا المطابقة التي تستخدمها بالفعل لبادئات أوامر `Bash(...)` (مثل `Bash(npm run test *)`) وأنماط مسارات `Read(...)` (مثل `Read(./.env.*)`) بحيث يمكن تحديد نطاق الأدوات الأخرى بواسطة وسائطها. راجع [مرجع الأذونات](https://code.claude.com/docs/en/settings) لسلاسل الأمثلة الحالية لكل أداة قبل كتابة قاعدة، لأن أسماء المعاملات الدقيقة تختلف باختلاف الأداة.

## المخرجات والتنسيق

| الخيار | الوصف | الخيارات | مثال |
|--------|-------|----------|------|
| `--output-format` | تحديد تنسيق المخرجات (وضع الطباعة) | `text`, `json`, `stream-json` | `claude -p --output-format json "query"` |
| `--input-format` | تحديد تنسيق المدخلات (وضع الطباعة) | `text`, `stream-json` | `claude -p --input-format stream-json` |
| `--verbose` | تفعيل التسجيل التفصيلي | | `claude --verbose` |
| `--include-partial-messages` | تضمين أحداث البث | يتطلب `stream-json` | `claude -p --output-format stream-json --include-partial-messages "query"` |
| `--forward-subagent-text` | تمرير المخرجات النصية للوكيل الفرعي إلى التدفق. اعتباراً من v2.1.219، يُمرر الوكلاء الفرعيون المطلقون على العمق 2 أو أعمق أيضاً، مفهرسين بمعرّف `tool_use` للوكيل المطلق `Agent` (هكذا تراقب التداخل المفعّل افتراضياً عبر `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`) | يتطلب `stream-json` | `claude -p --output-format stream-json --forward-subagent-text "query"` |
| `--json-schema` | الحصول على JSON متحقق منه يطابق المخطط | | `claude -p --json-schema '{"type":"object"}' "query"` |
| `--max-budget-usd` | الحد الأقصى للإنفاق لوضع الطباعة. منذ v2.1.217، يوقف بلوغ الحد أيضاً الوكلاء الفرعيين العاملين في الخلفية ويرفض الإطلاقات الجديدة (سابقاً كانت الوكلاء الخلفية تستمر في العمل بعد الحد) | | `claude -p --max-budget-usd 5.00 "query"` |

### أمثلة تنسيق المخرجات

```bash
# Plain text (default)
claude -p "explain this code"

# JSON for programmatic use
claude -p --output-format json "list all functions in main.py"

# Streaming JSON for real-time processing
claude -p --output-format stream-json "generate a long report"

# Structured output with schema validation
claude -p --json-schema '{"type":"object","properties":{"bugs":{"type":"array"}}}' \
  "find bugs in this code and return as JSON"
```

## مساحة العمل والمجلدات

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--add-dir` | إضافة مجلدات عمل إضافية | `claude --add-dir ../apps ../lib` |
| `--setting-sources` | مصادر الإعدادات مفصولة بفواصل | `claude --setting-sources user,project` |

> **استمرارية `/config` (v2.1.119)**: التغييرات التي تُجرى تفاعلياً عبر أمر `/config` تُكتب الآن في `~/.claude/settings.json` وتشارك في سلسلة الأولوية العادية (policy ← local ← project ← user). قبل v2.1.119، كانت بعض تغييرات `/config` للجلسة فقط. راجع [الذاكرة والإعدادات](../02-memory/README.md) لترتيب الأولوية الكامل.
| `--settings` | تحميل الإعدادات من ملف أو JSON. يجب ألا يتجاوز حجم الملف 2 MiB (v2.1.214) | `claude --settings ./settings.json` |
| `--plugin-dir` | تحميل الإضافات من مجلد (قابل للتكرار). منذ v2.1.265 يقبل أيضاً **مجلد إضافات** — يُحمّل كل مجلد فرعي يحتوي على بيان (manifest)، وتُلتقط المجلدات الفرعية المضافة أو المحذوفة أثناء تشغيل الجلسة | `claude --plugin-dir ./my-plugin` |

### مثال تعدد المجلدات

```bash
# Work across multiple project directories
claude --add-dir ../frontend ../backend ../shared "find all API endpoints"

# Load custom settings
claude --settings '{"model":"opus","verbose":true}' "complex task"
```

## تكوين MCP

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--mcp-config` | تحميل خوادم MCP من JSON | `claude --mcp-config ./mcp.json` |
| `--strict-mcp-config` | استخدام تكوين MCP المحدد فقط | `claude --strict-mcp-config --mcp-config ./mcp.json` |
| `--channels` | الاشتراك في إضافات قنوات MCP. يجب وسم الإدخالات بـ `plugin:<name>@<marketplace>`؛ وتُرفض الأسماء المجردة | `claude --channels plugin:discord@my-marketplace` |

### أمثلة MCP

```bash
# Load GitHub MCP server
claude --mcp-config ./github-mcp.json "list open PRs"

# Strict mode - only specified servers
claude --strict-mcp-config --mcp-config ./production-mcp.json "deploy to staging"
```

## إدارة الجلسات

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--session-id` | استخدام معرّف جلسة محدد (UUID) | `claude --session-id "550e8400-..."` |
| `--fork-session` | إنشاء جلسة جديدة عند الاستئناف | `claude --resume abc123 --fork-session` |

### أمثلة الجلسات

```bash
# Continue last conversation
claude -c

# Resume named session
claude -r "feature-auth" "continue implementing login"

# Fork session for experimentation
claude --resume feature-auth --fork-session "try alternative approach"

# Use specific session ID
claude --session-id "550e8400-e29b-41d4-a716-446655440000" "continue"
```

> **v2.1.299**: أمر الاستئناف المطبوع عند الخروج يسمي الجلسة بمعرّفها. ومنذ v2.1.317 يكرر أيضاً الخيارات التي أطلقت بها (مثل `--chrome --debug`) قبل `--resume`.

### تفريع الجلسة (Session Fork)

أنشئ فرعاً من جلسة موجودة للتجربة:

```bash
# Fork a session to try a different approach
claude --resume abc123 --fork-session "try alternative implementation"

# Fork with a custom message
claude -r "feature-auth" --fork-session "test with different architecture"
```

**حالات الاستخدام:**
- تجربة تنفيذات بديلة دون فقدان الجلسة الأصلية
- التجربة بأساليب مختلفة بالتوازي
- إنشاء فروع من عمل ناجح لعمل تنويعات
- اختبار تغييرات جذرية دون التأثير على الجلسة الرئيسية

تبقى الجلسة الأصلية دون تغيير، ويصبح التفرع جلسة مستقلة جديدة.

### تنظيف حالة المشروع (v2.1.126+)

يحذف `claude purge` جميع حالات Claude Code المحلية لمشروع — النصوص وقوائم المهام وسجلات التصحيح وسجل تعديلات الملفات وأسطر سجل المطالبات وإدخال `~/.claude.json` الخاص بالمشروع. كان اسمه `claude project purge` قبل v2.1.288؛ ولا يزال ذلك الاسم يعمل ويطبع إشعاراً. استخدم `--dry-run` أولاً لمعاينة الحذف؛ ويمر `--all` على كل مشروع على الجهاز.

```bash
# Preview what would be deleted (safe)
claude purge ~/work/repo --dry-run

# Delete state for a specific project, no prompts
claude purge ~/work/repo --yes

# Walk every project interactively
claude purge --all --interactive
```

## الميزات المتقدمة

| الخيار | الوصف | مثال |
|--------|-------|------|
| `--chrome` | تفعيل التكامل مع متصفح Chrome | `claude --chrome` |
| `--no-chrome` | تعطيل التكامل مع متصفح Chrome | `claude --no-chrome` |
| `--ide` | الاتصال التلقائي بـ IDE إذا كان متاحاً | `claude --ide` |
| `--max-turns` | تحديد الدورات الوكيلة (غير تفاعلي) | `claude -p --max-turns 3 "query"` |
| `--debug` | تفعيل وضع التصحيح مع التصفية (ينطبق المرشح فقط في صيغة `=`) | `claude --debug=api,mcp` |
| `--enable-lsp-logging` | تفعيل تسجيل LSP التفصيلي | `claude --enable-lsp-logging` |
| `--betas` | ترويسات بيتا لطلبات API | `claude --betas interleaved-thinking` |
| `--plugin-dir` | تحميل الإضافات من مجلد (قابل للتكرار). منذ v2.1.265 يقبل أيضاً **مجلد إضافات** — يُحمّل كل مجلد فرعي يحتوي على بيان، وتُلتقط المجلدات الفرعية المضافة أو المحذوفة أثناء تشغيل الجلسة | `claude --plugin-dir ./my-plugin` |
| `--effort` | تعيين مستوى جهد التفكير | `claude --effort high` |
| `--bare` | الوضع الأدنى (تخطي الخطافات والمهارات والإضافات وMCP والذاكرة التلقائية وCLAUDE.md) | `claude --bare` |
| `--channels` | الاشتراك في إضافات قنوات MCP (موسومة بـ `plugin:<name>@<marketplace>`) | `claude --channels plugin:discord@my-marketplace` |
| `--tmux` | إنشاء جلسة tmux لشجرة العمل (يتطلب `--worktree`) | `claude --worktree feature-x --tmux` |
| `--fork-session` | إنشاء معرّف جلسة جديد عند الاستئناف | `claude --resume abc --fork-session` |
| `--max-budget-usd` | الحد الأقصى للإنفاق (وضع الطباعة)؛ يوقف أيضاً الوكلاء الفرعيين في الخلفية عند بلوغه (v2.1.217) | `claude -p --max-budget-usd 5.00 "query"` |
| `--json-schema` | مخرجات JSON متحقق منها | `claude -p --json-schema '{"type":"object"}' "q"` |
| `--ax-screen-reader` | وضع عرض نصي بسيط لقارئات الشاشة (v2.1.208) | `claude --ax-screen-reader` |

### ملاحظات المنصة والسمة (v2.1.111)

- **أداة PowerShell على Windows**: تُطرح أداة PowerShell مخصصة على Windows ويمكن التحكم فيها عبر متغير بيئة.
- **سمة Auto (match terminal)**: تزامن السمة الجديدة "Auto (match terminal)" مظهر Claude Code الفاتح/الداكن مع طرفيتك.
- **مطالبات أذونات أهدأ**: لم تعد أوامر Bash للقراءة فقط ذات أنماط البدل، مثل `ls *.ts`، والأوامر التي تبدأ بـ `cd <project-dir> &&` تطلق مطالبة إذن.

### أمثلة متقدمة

```bash
# Limit autonomous actions
claude -p --max-turns 5 "refactor this module"

# Debug API calls
claude --debug=api "test query"

# Enable IDE integration
claude --ide "help me with this file"
```

## إعداد الوكلاء (Agents Configuration)

يقبل خيار `--agents` كائن JSON يعرّف وكلاء فرعيين مخصصين لجلسة ما.

اعتباراً من **v2.1.243**، لم يعد `--agents` يتجاهل بصمت ملف JSON غير صالح أو تعريف وكيل غير صالح — بل يخرج بخطأ واضح، تماماً مثل سلوك `--mcp-config` بالفعل.

### تنسيق JSON للوكلاء

```json
{
  "agent-name": {
    "description": "Required: when to invoke this agent",
    "prompt": "Required: system prompt for the agent",
    "tools": ["Optional", "array", "of", "tools"],
    "model": "optional: sonnet|opus|haiku"
  }
}
```

**الحقول المطلوبة:**
- `description` - وصف بلغة طبيعية لمتى يُستخدم هذا الوكيل
- `prompt` - موجه النظام الذي يحدد دور الوكيل وسلوكه

**الحقول الاختيارية:**
- `tools` - مصفوفة من الأدوات المتاحة (يرث الجميع إذا حُذفت)
  - التنسيق: `["Read", "Grep", "Glob", "Bash"]`
- `model` - النموذج المستخدم: `sonnet` أو `opus` أو `haiku`

### مثال كامل للوكلاء

```json
{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  },
  "debugger": {
    "description": "Debugging specialist for errors and test failures.",
    "prompt": "You are an expert debugger. Analyze errors, identify root causes, and provide fixes.",
    "tools": ["Read", "Edit", "Bash", "Grep"],
    "model": "opus"
  },
  "documenter": {
    "description": "Documentation specialist for generating guides.",
    "prompt": "You are a technical writer. Create clear, comprehensive documentation.",
    "tools": ["Read", "Write"],
    "model": "haiku"
  }
}
```

### أمثلة أوامر الوكلاء

```bash
# Define custom agents inline
claude --agents '{
  "security-auditor": {
    "description": "Security specialist for vulnerability analysis",
    "prompt": "You are a security expert. Find vulnerabilities and suggest fixes.",
    "tools": ["Read", "Grep", "Glob"],
    "model": "opus"
  }
}' "audit this codebase for security issues"

# Load agents from file
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"

# Combine with other flags
claude -p --agents "$(cat agents.json)" --model sonnet "analyze performance"
```

### أولوية الوكلاء

عند وجود تعريفات متعددة للوكلاء، تُحمّل بترتيب الأولوية التالي:
1. **المعرّفة عبر CLI** (خيار `--agents`) - خاصة بالجلسة
2. **على مستوى المشروع** (`.claude/agents/`) - المشروع الحالي
3. **على مستوى المستخدم** (`~/.claude/agents/`) - جميع المشاريع

تتجاوز الوكلاء المعرّفة عبر CLI كلاً من وكلاء المشروع والمستخدم للجلسة. وتتجاوز وكلاء مستوى المشروع وكلاء مستوى المستخدم عند تصادم أسمائها. راجع [الدرس 04 — الوكلاء الفرعيون](../04-subagents/README.md#file-locations) لجدول الأولوية الكامل بما في ذلك وكلاء مستوى الإضافة.

### عرض الوكيل (`claude agents`، v2.1.139+)

> **معاينة بحثية** — الميزة مستقرة بما يكفي للاستخدام اليومي ولكنها قد تتغير.

يفتح `claude agents` **عرض الوكيل (Agent View)** — قائمة واحدة لكل جلسة Claude Code على الجهاز مع حالتها الحالية (`running`، `blocked on you`، `done`). وهو البديل عن التنقل بين علامات تبويب الطرفية المتعددة عند تشغيل وكلاء في الخلفية أو مهام مجدولة أو جلسات مطلقة بـ `--bg`.

```bash
# Open the Agent View
claude agents
```

عندما ترسل جلسة من العرض (أو عبر `claude --bg <prompt>`)، يمكنك تمرير خيارات التكوين نفسها التي تمررها إلى `claude` نفسه. الخيارات المقدمة لمسار إرسال Agent View:

| الخيار | منذ | الوصف |
|--------|-----|-------|
| `--cwd <path>` | v2.1.141 | تحديد نطاق قائمة الجلسات (أو الجلسة الجديدة) لمجلد عمل معين |
| `--add-dir <path>` | v2.1.142 | إضافة مجلدات إلى مساحة عمل الجلسة المرسلة |
| `--settings <path>` | v2.1.142 | استخدام ملف `settings.json` معين للجلسة المرسلة |
| `--mcp-config <path>` | v2.1.142 | استخدام تكوين MCP معين للجلسة المرسلة |
| `--plugin-dir <path>` | v2.1.142 | استخدام مجلد إضافات معين للجلسة المرسلة |
| `--permission-mode <mode>` | v2.1.142 | تعيين وضع الأذونات (`plan`، `acceptEdits`، `auto`، إلخ) للجلسة المرسلة |
| `--model <model>` | v2.1.142 | تثبيت نموذج للجلسة المرسلة |
| `--effort <level>` | v2.1.142 | تعيين مستوى جهد البدء للجلسة المرسلة (`low`/`medium`/`high`/`xhigh`/`max`) — يتفوق عليه المستوى المختار في الجلسة أو `CLAUDE_CODE_EFFORT_LEVEL` |
| `--dangerously-skip-permissions` | v2.1.142 | تشغيل الجلسة المرسلة دون مطالبات أذونات (استخدمه فقط في بيئات الحماية) |
| `--agent <name>` | — | الوكيل الفرعي المستخدم عندما لا تسمي مطالبة الإرسال واحداً (بـ `@name` أو كأول كلمة)؛ الافتراضي هو إعداد `agent`، وإلا الوكيل المدمج `claude` |
| `--json` | v2.1.145 | طباعة قائمة الوكلاء بصيغة JSON قابلة للقراءة آلياً للسكربتات (أشرطة الحالة، منتقي الجلسات، تكاملات tmux-resurrect) |

قبل v2.1.321، كان يتم تجاهل `--permission-mode` و`--dangerously-skip-permissions` و`--model` و`--effort` و`--agent` عند كتابتها قبل `agents` مع خيار مثل `--verbose`.

تنتقل الجلسات التي تنهي عملها ولكنها تترك صدفة خلفية مفتوحة من "Working" إلى "Completed" (إصلاح v2.1.141). وداخل جلسة وكيل مرفقة، يتنقل `Shift+Tab` بين أوضاع الأذونات بما في ذلك الوضع التلقائي (v2.1.143).

**طلبات دمج GitLab (v2.1.233)** — يتعرف Agent View على روابط GitLab MR جنباً إلى جنب مع روابط GitHub PR، ويعرض طلبات الدمج كـ `!N` (تبقى طلبات سحب GitHub كـ `#N`). كما علّم الإصدار نفسه `--worktree` قبول رابط GitLab MR.

**تثبيت جلسة** — اضغط `Ctrl+T` على جلسة في `claude agents` لتثبيتها (v2.1.147). تبقى الجلسات الخلفية المثبتة حية عند الخمول، ويُعاد تشغيلها في مكانها لتطبيق تحديثات Claude Code، ولا يُتخلص منها تحت ضغط الذاكرة إلا بعد الجلسات غير المثبتة. (هذا الاختصار `Ctrl+T` محصور في Agent View؛ أما في الجلسة الرئيسية فيبدّل عرض قائمة المهام.)

**الإعدادات الافتراضية للجلسات الجديدة (v2.1.299)** — في عرض الوكلاء، يضبط `/effort` و`/fast` ما تبدأ به الجلسات الجديدة؛ ويفتح `/model` أو `/effort` أو `/fast` المجرد منتقياً.

---

## حالات استخدام عالية القيمة

### 1. التكامل مع CI/CD

استخدم Claude Code في خطوط أنابيب CI/CD لمراجعة الكود والاختبار والتوثيق آلياً.

**مثال GitHub Actions:**

```yaml
name: AI Code Review

on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Install Claude Code
        run: npm install -g @anthropic-ai/claude-code

      - name: Run Code Review
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          claude -p --output-format json \
            --max-turns 5 \
            "Review the changes in this PR for:
            - Security vulnerabilities
            - Performance issues
            - Code quality
            Output as JSON with 'issues' array" > review.json

      - name: Post Review Comment
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const review = JSON.parse(fs.readFileSync('review.json', 'utf8'));
            // Process and post review comments
```

**خط أنابيب Jenkins:**

```groovy
pipeline {
    agent any
    stages {
        stage('AI Review') {
            steps {
                sh '''
                    claude -p --output-format json \
                      --max-turns 3 \
                      "Analyze test coverage and suggest missing tests" \
                      > coverage-analysis.json
                '''
            }
        }
    }
}
```

**`ultrareview` غير التفاعلي (يتطلب v2.1.227+؛ يتطلب `--trust-workspace` الإصدار v2.1.309+):**

```yaml
# .github/workflows/ultrareview.yml
# Check out a branch you trust, e.g. actions/checkout with `ref: ${{ github.base_ref }}`;
# ultrareview clones the pull request itself in the cloud.
- name: Claude ultrareview
  run: claude ultrareview ${{ github.event.pull_request.number }} --trust-workspace --json --no-post > review.json
```

يخرج `claude ultrareview` برمز 0 عند اكتمال المراجعة، مع نتائج أو بدونها، وبرمز 1 عند فشله في الإطلاق أو حدوث خطأ أو انتهاء المهلة أو عدم الوثوق بالمجلد، وبرمز 130 عند الضغط على Ctrl-C أثناء إطلاق المراجعة أو انتظار النتائج أو نشر تعليق `--post`، لذا قيّد طلب السحب بناءً على النتائج في `review.json`، وليس على رمز الخروج. في بيئة CI لا يمكن للتشغيل سؤالك عما إذا كنت تثق في النسخة المسحوبة، لذا منذ v2.1.309 يخرج برمز 1 مع `Error: Workspace not trusted` ما لم تمرر `--trust-workspace` بعد رقم PR أو الفرع الأساسي (لا يأخذ قيمة) أو تضبط `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1` في بيئة المهمة. استخدم أياً منهما فقط على نسخة مسحوبة تثق بها. استخدم `--timeout <minutes>` لتجاوز الافتراضي البالغ 45 دقيقة (منذ v2.1.260). ينشر `--post` النتائج المكتملة على طلب السحب؛ بينما يبقيها `--no-post` في stdout فقط، وهو ما تريده عندما تنسّق خطوة CI لاحقة التقرير بنفسها.

### 2. التمرير عبر السكربتات (Script Piping)

عالج الملفات والسجلات والبيانات عبر Claude للتحليل.

**تحليل السجلات:**

```bash
# Analyze error logs
tail -1000 /var/log/app/error.log | claude -p "summarize these errors and suggest fixes"

# Find patterns in access logs
cat access.log | claude -p "identify suspicious access patterns"

# Analyze git history
git log --oneline -50 | claude -p "summarize recent development activity"
```

**معالجة الكود:**

```bash
# Review a specific file
cat src/auth.ts | claude -p "review this authentication code for security issues"

# Generate documentation
cat src/api/*.ts | claude -p "generate API documentation in markdown"

# Find TODOs and prioritize
grep -r "TODO" src/ | claude -p "prioritize these TODOs by importance"
```

### 3. سير العمل متعدد الجلسات

أدر المشاريع المعقدة بسلاسل محادثات متعددة.

```bash
# Start a feature branch session
claude -r "feature-auth" "let's implement user authentication"

# Later, continue the session
claude -r "feature-auth" "add password reset functionality"

# Fork to try an alternative approach
claude --resume feature-auth --fork-session "try OAuth instead"

# Switch between different feature sessions
claude -r "feature-payments" "continue with Stripe integration"
```

### 4. تكوين الوكلاء المخصصين

عرّف وكلاء متخصصين لسير عمل فريقك.

```bash
# Save agents config to file
cat > ~/.claude/agents.json << 'EOF'
{
  "reviewer": {
    "description": "Code reviewer for PR reviews",
    "prompt": "Review code for quality, security, and maintainability.",
    "model": "opus"
  },
  "documenter": {
    "description": "Documentation specialist",
    "prompt": "Generate clear, comprehensive documentation.",
    "model": "sonnet"
  },
  "refactorer": {
    "description": "Code refactoring expert",
    "prompt": "Suggest and implement clean code refactoring.",
    "tools": ["Read", "Edit", "Glob"]
  }
}
EOF

# Use agents in session
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"
```

### 5. المعالجة الدفعية (Batch Processing)

عالج استعلامات متعددة بإعدادات متسقة.

```bash
# Process multiple files
for file in src/*.ts; do
  echo "Processing $file..."
  claude -p --model haiku "summarize this file: $(cat $file)" >> summaries.md
done

# Batch code review
find src -name "*.py" -exec sh -c '
  echo "## $1" >> review.md
  cat "$1" | claude -p "brief code review" >> review.md
' _ {} \;

# Generate tests for all modules
for module in $(ls src/modules/); do
  claude -p "generate unit tests for src/modules/$module" > "tests/$module.test.ts"
done
```

### 6. التطوير الواعي بالأمان

استخدم ضوابط الأذونات للتشغيل الآمن.

```bash
# Read-only security audit
claude --permission-mode plan \
  --tools "Read,Grep,Glob" \
  "audit this codebase for security vulnerabilities"

# Block dangerous commands
claude --disallowedTools "Bash(rm:*)" "Bash(curl:*)" "Bash(wget:*)" \
  "help me clean up this project"

# Restricted automation
claude -p --max-turns 2 \
  --allowedTools "Read" "Glob" \
  "find all hardcoded credentials"
```

### 7. التكامل مع JSON API

استخدم Claude كواجهة برمجة تطبيقات قابلة للبرمجة لأدواتك مع تحليل `jq`.

```bash
# Get structured analysis
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array"},"complexity":{"type":"string"}}}' \
  "analyze main.py and return function list with complexity rating"

# Integrate with jq for processing (schema output lands in .structured_output)
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"endpoints":{"type":"array"}}}' \
  "list all API endpoints" | jq '.structured_output.endpoints[]'

# Use in scripts
RESULT=$(claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"secure":{"type":"boolean"},"issues":{"type":"array"}},"required":["secure","issues"]}' \
  "is this code secure?" < code.py)
if echo "$RESULT" | jq -e '.structured_output.secure == false' > /dev/null; then
  echo "Security issues found!"
  echo "$RESULT" | jq '.structured_output.issues[]'
fi
```

### أمثلة تحليل jq

حلل وعالج مخرجات JSON من Claude باستخدام `jq`. يوضع نص الاستجابة في `.result`؛ ومع `--json-schema`، يوضع الكائن المتحقق منه في `.structured_output` (يمثل `$SCHEMA` أدناه مخططاً يعرّف الحقول التي يقرأها كل مرشح):

```bash
# Extract the response text
claude -p --output-format json "analyze this code" | jq -r '.result'

# Filter array elements
claude -p --output-format json --json-schema "$SCHEMA" "list issues" | jq -r '.structured_output.issues[] | select(.severity=="high")'

# Extract multiple fields
claude -p --output-format json --json-schema "$SCHEMA" "describe the project" | jq -r '.structured_output | {name, version, description}'

# Convert to CSV
claude -p --output-format json --json-schema "$SCHEMA" "list functions" | jq -r '.structured_output.functions[] | [.name, .lineCount] | @csv'

# Conditional processing
claude -p --output-format json --json-schema "$SCHEMA" "check security" | jq 'if (.structured_output.vulnerabilities | length) > 0 then "UNSAFE" else "SAFE" end'

# Extract nested values
claude -p --output-format json --json-schema "$SCHEMA" "analyze performance" | jq '.structured_output.metrics.cpu.usage'

# Process entire array
claude -p --output-format json --json-schema "$SCHEMA" "find todos" | jq '.structured_output.todos | length'

# Transform output
claude -p --output-format json --json-schema "$SCHEMA" "list improvements" | jq '.structured_output.improvements | map({title: .title, priority: .priority})'
```

مع تسجيل دخول claude.ai مخزن، تحمل نتائج JSON أيضاً `credential_expires_at`، وتطبع المخرجات النصية تحذيراً من سطر واحد في stderr بدءاً من 10 أيام قبل انتهاء تسجيل الدخول ذلك (v2.1.318).

---

## النماذج

يدعم Claude Code نماذج متعددة بقدرات مختلفة:

| النموذج | المعرّف | نافذة السياق | ملاحظات |
|---------|---------|--------------|---------|
| Opus 5.5 | `claude-opus-5-5` | 1M رمز | النموذج الافتراضي ونموذج Opus الافتراضي منذ v2.1.280 على Pro وMax وUltra وTeam وEnterprise وAnthropic API وClaude Platform on AWS وAmazon Bedrock وGoogle Cloud's Agent Platform (كانت Pro وTeam Standard تضبطان افتراضياً على Sonnet 5 سابقاً)؛ ولا يزال Microsoft Foundry يحوّل `opus` إلى Opus 4.6 و`default` إلى Sonnet 4.5. مستويات جهد تكيفية `low → max`، الجهد الافتراضي `medium`؛ لا يمكن إيقاف التفكير. يتطلب v2.1.280+ |
| Sonnet 5.5 | `claude-sonnet-5-5` | 1M رمز | نموذج Sonnet الافتراضي على Anthropic API منذ v2.1.284 (الاسم المستعار `sonnet` يحوّل إليه هناك)؛ مستويات جهد تكيفية `low → max`، الجهد الافتراضي `medium`؛ لا يمكن إيقاف التفكير؛ غير متاح في الوضع السريع. يتطلب v2.1.284+ |
| Haiku 5.5 | `claude-haiku-5-5` | 1M رمز | نموذج Haiku الافتراضي على Anthropic API منذ v2.1.293 (الاسم المستعار `haiku` يحوّل إليه هناك؛ ولا يزال Bedrock وVertex وFoundry وClaude Platform on AWS يحوّلون `haiku` إلى Haiku 4.5)؛ مستويات جهد تكيفية `low → max`، الجهد الافتراضي `medium`؛ لا يمكن إيقاف التفكير. يتطلب v2.1.293+ |
| Sonnet 5 | `claude-sonnet-5` | 1M رمز | الافتراضي في مقاعد Pro / Team Standard من v2.1.197 حتى v2.1.280، عندما انتقلت تلك الخطط إلى Opus 5.5؛ نافذة سياق أصلية بحجم 1M رمز |
| Opus 5 | `claude-opus-5` | 1M رمز | نموذج Opus الافتراضي من v2.1.219 حتى v2.1.280 (الآن Opus 5.5)؛ لا يزال قابلاً للاختيار؛ مستويات جهد تكيفية `low → max`، الجهد الافتراضي `high` |
| Opus 4.8 | `claude-opus-4-8` | 1M رمز | نموذج Opus الرائد السابق، لا يزال قابلاً للاختيار؛ مستويات جهد تكيفية `low → max`؛ الجهد الافتراضي `high` (v2.1.154) |
| Sonnet 4.6 | `claude-sonnet-4-6` | 1M رمز | توازن بين السرعة والقدرة؛ رُفع الجهد الافتراضي لمشتركي Pro/Max من `medium` إلى `high` في v2.1.117 |
| Haiku 4.5 | `claude-haiku-4-5` | 200K رمز | Haiku السابق، لا يزال الاسم المستعار `haiku` على Bedrock وVertex وFoundry وClaude Platform on AWS؛ دون مستويات جهد |
| Fable 5.2 | `claude-fable-5-2` | 1M رمز | نموذج Fable الحالي منذ v2.1.321؛ يحوّل الاسم المستعار `fable` إليه باستثناء جلسات بوابة تطبيقات Claude (Fable 5 هناك)؛ الجهد الافتراضي `medium`؛ يدعم الوضع السريع. يتطلب v2.1.321+ |
| Fable 5.1 | `claude-fable-5-1` | — | نموذج Fable السابق (أشار الاسم المستعار `fable` إليه من v2.1.257 حتى v2.1.321)؛ اختره باستخدام `/model claude-fable-5-1`. يتطلب v2.1.257+ |
| Fable 5 | `claude-fable-5` | — | نموذج من فئة Mythos، جُعل آمناً للاستخدام العام (v2.1.170) |

> **ملاحظة**: يتقاعد Sonnet 4.5 في 30 نوفمبر 2026 على Claude API وClaude Platform on AWS وClaude Models on Google Cloud (المُدارة من Anthropic) وMicrosoft Foundry؛ ويحدد Amazon Bedrock وGoogle Cloud's Agent Platform تواريخهما الخاصة. على Foundry، حيث لا يزال `default` و`sonnet` يحوّلان إلى Sonnet 4.5، عيّن نموذجاً أحدث صراحةً.

### اختيار النموذج

```bash
# Use short names
claude --model opus "complex architectural review"
claude --model sonnet "implement this feature"
claude --model haiku -p "format this JSON"

# Use opusplan alias (Opus plans, Sonnet executes)
claude --model opusplan "design and implement the API"

# Toggle fast mode during session
/fast
```

> **Fable 5.2 والاسم المستعار `fable` (v2.1.321)**: يصل Fable 5.2 (`claude-fable-5-2`) في **v2.1.321**، ويحوّل `fable` إليه الآن، باستثناء جلسات بوابة تطبيقات Claude، حيث لا يزال `fable` يحوّل إلى **Fable 5** (نفّذ `/model claude-fable-5-2` هناك إذا كانت بوابتك تقدمه). يمتلك Fable 5.2 نافذة سياق 1M وتكلفته \$8/\$40 لكل Mtok، مع \$0.20/Mtok لقراءات ذاكرة التخزين المؤقت. يحوّل الاسم المستعار `best` الآن إلى النموذج نفسه الذي يحوّل إليه `opus`؛ قبل v2.1.321 كان يستخدم النموذج الذي يحوّل إليه `fable`، حيث يتوفر Fable. يظل Fable 5.1 (`claude-fable-5-1`، v2.1.257+) وFable 5 قابلين للاختيار بمعرّف النموذج. في خطط Pro وMax وUltra، ينتقل نموذج `claude-fable-5-1` المحفوظ في إعدادات المستخدم إلى `fable` في المرة الأولى التي تشغّل فيها v2.1.321 أو أحدث؛ وفي خطط Team وEnterprise ينتظر الانتقال إعدادات مؤسستك. تحتفظ حسابات Console والمزودات الخارجية وإعدادات المشروع والمحلية والمُدارة بـ `claude-fable-5-1`؛ نفّذ `/model claude-fable-5-1` للعودة. إذا لم يكن أحدث نموذج Fable متاحاً لمؤسستك، يعيد `fable` المحاولة مرة واحدة على نموذج Fable السابق (v2.1.301).

> **يعمل الوضع السريع على Fable 5.2 وOpus 5.5 وOpus 5 وOpus 4.8 (v2.1.321)**: اعتباراً من v2.1.219، ينطبق `/fast` على **Opus 5 وOpus 4.8** — أُزيل Opus 4.7 من الوضع السريع. يُفوّتر الوضع السريع لـ Opus 5 بسعر \$10/\$50 لكل Mtok. انتقل الوضع السريع أولاً إلى Opus 4.8 في v2.1.154 (حوالي 2× السعر القياسي مقابل ~2.5× سرعة الإخراج)، بعد أن تحول من Opus 4.6 إلى Opus 4.7 في v2.1.142. أُوقف متغير البيئة `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` في **v2.1.154 وأُزيل في 2026-06-01**؛ لم يعد الوضع السريع متاحاً على Opus 4.6 — اختر Opus 5 أو Opus 4.8 بدلاً منه. **منذ v2.1.280، يُضبط الوضع السريع افتراضياً على Opus 5.5** (\$8/\$40 لكل Mtok)؛ ويظل Opus 5 وOpus 4.8 مدعومين بسعر \$10/\$50 كمعاينة بحثية (الوضع السريع على Opus 5.5 متاح بشكل عام). **منذ v2.1.321، يعمل الوضع السريع أيضاً على Fable 5.2** بسعر \$16/\$80 لكل Mtok؛ على Fable 5.2 يبقى مفعّلاً عبر الجلسات فقط إذا شغلته باستخدام `/fast` أثناء استخدام Fable 5.2، ولا يكون لإعداد `"fastMode": true` وحده أي تأثير هناك. **تم إيقاف الوضع السريع على Opus 4.8 اعتباراً من 30 أكتوبر 2026 وسيُزال في 30 نوفمبر 2026** (v2.1.316)؛ بعد ذلك، تُرجع طلبات الوضع السريع على Opus 4.8 خطأً بدلاً من التراجع إلى السرعة القياسية، لذا انتقل إلى Opus 5.5 للحفاظ على التسريع. يحتفظ الوضع السريع والسرعة القياسية بذاكرتي تخزين مؤقت منفصلتين للمطالبات: يعيد التبديل الأول إلى الوضع السريع قراءة المحادثة دون تخزين مؤقت بأسعار الوضع السريع، وكل تبديل لاحق، بما في ذلك التراجع التلقائي بعد حد المعدل، يعيد قراءة ما لم تخزنه تلك السرعة مؤقتاً، لذا شغّله في بداية الجلسة.

> **الوضع السريع على Google Cloud's Agent Platform (Vertex AI، v2.1.322)**: يعمل الوضع السريع هناك لـ Fable 5.2 فقط، في مناطق `global` أو `us` أو `eu` (مثل `export VERTEX_REGION_CLAUDE_FABLE_5_2=global`). يحوّل `/fast` الجلسة إلى Fable 5.2 دون حفظ الوضع السريع كافتراضي لديك، ولا يكون لـ `"fastMode": true` في الإعدادات أي تأثير؛ في تشغيل `-p` مرر `--model claude-fable-5-2 --settings '{"fastMode": true}'`. إذا رفضت Agent Platform الوضع السريع، يتراجع Claude Code إلى السرعة القياسية.

### مستويات الجهد (Opus 5 / Sonnet 5 / Opus 4.8 / Opus 4.7)

تدعم نماذج Fable وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7 الاستدلال التكيفي مع مستويات جهد، مرتبة من الأخف إلى الأثقل: `low` (○)، `medium` (◐)، `high` (●)، `xhigh`، و`max`. ويدعم Opus 5.5 وSonnet 5.5 وHaiku 5.5 المستويات الخمسة جميعها أيضاً. **الافتراضي** هو `medium` في Fable 5.2 وOpus 5.5 (النموذج الافتراضي منذ v2.1.280) وSonnet 5.5 وHaiku 5.5، و`high` في Fable 5.1 وFable 5 وOpus 5 وSonnet 5 وOpus 4.8 (منذ v2.1.154) وOpus 4.6 وSonnet 4.6، و`xhigh` في Opus 4.7. يتوفر `xhigh` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8 وOpus 4.7؛ ويعمل `max` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8/4.7/4.6 وSonnet 4.6 (للجلسة فقط). لا يحتوي Haiku 4.5 على مستويات جهد. في Opus 4.6 / Sonnet 4.6، رُفع الجهد الافتراضي لمشتركي Pro/Max من `medium` إلى `high` في v2.1.117.

```bash
# Set effort level via CLI flag
claude --effort high "complex review"

# Set effort level via slash command
/effort high

# Set effort level via environment variable
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable models, Opus 5.5, Sonnet 5.5, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is high on Opus 5
```

تفعّل الكلمة المفتاحية "ultrathink" في المطالبات الاستدلال العميق؛ ومنذ v2.1.311، عند كتابتها في الطرفية التفاعلية تشغّل تلك الدورة أيضاً بمستوى `xhigh` على Opus 5.5 وSonnet 5.5 وHaiku 5.5 وFable 5.2 (v2.1.321+) وFable 5.1 عبر واجهة Anthropic API (بألوان قوس قزح عندما يكون ذلك ممكناً؛ وفي VS Code منذ v2.1.316)، ويعطّلها `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316). يحتوي شريط تمرير `/effort` أيضاً على تبديل **Ultracode** (Tab، أو `/effort ultracode [on|off]`)، وهو **ليس** مستوى جهد للنموذج — بل يجعل Claude ينسّق سير عمل ديناميكي بأي مستوى جهد تعمل به الجلسة. منذ v2.1.284 لم يعد يفرض `xhigh` ويبقى مفعّلاً عند تغيير المستوى؛ بينما لا يزال `--effort ultracode` و`effortLevel: "ultracode"` في Agent SDK يضبطان `xhigh`.

---

## متغيرات البيئة الرئيسية

| المتغير | الوصف |
|---------|-------|
| `ANTHROPIC_API_KEY` | مفتاح API للمصادقة |
| `ANTHROPIC_MODEL` | تجاوز النموذج الافتراضي |
| `ANTHROPIC_DEFAULT_MODEL` | (v2.1.236) يحدد النموذج الذي تبدأ عليه الجلسات الجديدة. على عكس `ANTHROPIC_MODEL`، الذي يثبت النموذج، لا يزال اختيار `/model` يتجاوز هذه القيمة **ويستمر عبر عمليات إعادة التشغيل** — وهذا التباين هو الغرض من المتغير. |
| `ANTHROPIC_CUSTOM_MODEL_OPTION` | خيار نموذج مخصص لـ API |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | تجاوز معرّف نموذج Opus الافتراضي |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | تجاوز معرّف نموذج Sonnet الافتراضي |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | تجاوز معرّف نموذج Haiku الافتراضي |
| `MAX_THINKING_TOKENS` | تعيين ميزانية رموز التفكير الموسّع |
| `CLAUDE_CODE_EFFORT_LEVEL` | تعيين مستوى الجهد (`low`/`medium`/`high`/`xhigh`/`max`) — الافتراضي هو `medium` في Fable 5.2 وOpus 5.5 وSonnet 5.5 وHaiku 5.5، و`high` في Fable 5.1 وFable 5 وOpus 5 وSonnet 5 وOpus 4.8 (`xhigh` في Opus 4.7)؛ يتطلب `xhigh` نموذج Fable أو Opus 5.5 أو Sonnet 5.5 أو Haiku 5.5 أو Opus 5 أو Sonnet 5 أو Opus 4.8/4.7؛ ويعمل `max` في نماذج Fable وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8/4.7/4.6 وSonnet 4.6؛ اضبط `auto` أو `unset` لعدم إرسال مستوى جهد بحيث ينطبق افتراضي API. يتفوق على `--effort` و`/effort` |
| `CLAUDE_CODE_SIMPLE` | الوضع الأدنى، يضبطه خيار `--bare` |
| `CLAUDE_CODE_SAFE_MODE` | اضبطه على `1` للبدء مع تعطيل جميع التخصيصات (CLAUDE.md، الإضافات، المهارات، الخطافات، MCP) — صيغة متغير البيئة لـ `--safe-mode`، لعزل مشكلات التكوين (v2.1.169) |
| `CLAUDE_CODE_DISABLE_BUNDLED_SKILLS` | اضبطه على `1` لإخفاء المهارات وسير العمل والأوامر المضمنة عن النموذج (v2.1.169) |
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY` | اضبطه على `1` لتعطيل الذاكرة التلقائية (لا تُنشأ أو تُحمّل ملفات الذاكرة التلقائية) |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | تعطيل تنفيذ المهام الخلفية |
| `CLAUDE_CODE_DISABLE_CRON` | تعطيل المهام المجدولة المحصورة بالجلسة (`/loop`، أدوات cron)؛ لا تتأثر المهام المجدولة السحابية |
| `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` | اضبطه على `1` لإيقاف جلب أعلام الميزات دون إيقاف القياس عن بُعد؛ يستخدم كل علم حينها قيمته الافتراضية المدمجة. مع تعيينه، يصبح Remote Control والميزات الأخرى التي تحتاج جلب أعلام الميزات غير متاحة. لا يزال الاسم الأقدم `DISABLE_GROWTHBOOK` يعمل (v2.1.319) |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` | تعطيل التعليمات المتعلقة بـ git |
| `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | تعطيل تحديثات عنوان الطرفية |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | تعطيل نافذة سياق 1M رمز |
| `CLAUDE_CODE_DISABLE_MOUSE_CLICKS` | تعطيل النقر/السحب/التمرير بالماوس في وضع ملء الشاشة؛ لا يزال التمرير بعجلة الماوس يعمل (v2.1.195+) |
| `CLAUDE_CODE_DISABLE_NESTED_SESSION_ID` | اضبطه على `1` في مشغّل مستضاف ذاتياً حتى يستخدم تشغيل `claude -p` داخل جلسة معرّف تلك الجلسة ونصها، كما كان قبل v2.1.317 |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK` | تعطيل التراجع إلى الوضع غير المتدفق |
| `CLAUDE_CODE_ENABLE_TASKS` | أدوات المهام هي الافتراضية؛ اضبطه على `0` للعودة إلى أداة `TodoWrite` القديمة |
| `CLAUDE_CODE_TASK_LIST_ID` | مجلد مهام مسمى مشترك عبر الجلسات |
| `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` | تبديل اقتراحات المطالبات (`true`/`false`) |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | تفعيل فرق الوكلاء التجريبية |
| `CLAUDE_CODE_NEW_INIT` | استخدام تدفق التهيئة الجديد |
| `CLAUDE_CODE_SUBAGENT_MODEL` | النموذج لتنفيذ الوكلاء الفرعيين |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` | مجلد ملفات بذور الإضافات |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` | متغيرات البيئة المراد مسحها من العمليات الفرعية |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` | تجاوز نسبة الضغط التلقائي |
| `CLAUDE_CODE_AUTO_COMPACT_WINDOW` | نافذة الضغط التلقائي، من `100000` إلى `1000000` رمز. تقبل لاحقات `k`/`M` مثل `200k` منذ v2.1.304 (كانت الإصدارات الأقدم تقرأ `200k` كـ 200 وتقيدها بـ 100K) وتحذر من القيم خارج النطاق |
| `CLAUDE_STREAM_IDLE_TIMEOUT_MS` | مهلة خمول التدفق بالمللي ثانية |
| `API_TIMEOUT_MS` | الوقت المتاح لكل محاولة طلب API لتلقي ترويسات الاستجابة (الافتراضي 600000). يزيل `0` الحد منذ v2.1.305؛ ولا تزال المحاولة غير المتدفقة تتوقف بعد 300 ثانية محلياً |
| `CLAUDE_CODE_WARN_DISK_FREE_GIB` / `CLAUDE_CODE_WARN_MEMORY_FREE_GIB` | عتبات بالجيجابايت الصحيح (GiB) التي يُحذر Claude دونها بشأن مساحة القرص الحرة على نظام ملفات مجلد العمل / الذاكرة المتاحة (الذاكرة: Linux وWSL)؛ بيئة الإطلاق فقط (v2.1.304) |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | ميزانية الأحرف لأدوات أوامر slash |
| `ENABLE_TOOL_SEARCH` | تفعيل قدرة البحث عن الأدوات |
| `MAX_MCP_OUTPUT_TOKENS` | الحد الأقصى لرموز مخرجات أداة MCP |
| `CLAUDE_CODE_PERFORCE_MODE` | اضبطه على `1` لتفعيل حماية الكتابة الواعية بـ Perforce: تفشل Edit وWrite وNotebookEdit مع تلميح `p4 edit <file>` عندما يفتقر الملف الهدف إلى بت الكتابة للمالك، الذي يمسحه Perforce في الملفات المتزامنة حتى يفتحها `p4 edit` (أُضيف في v2.1.98). منذ v2.1.323، يسمي إشعار لمرة واحدة عند بدء التشغيل هذا المتغير عند العثور على إعدادات Perforce وكون الوضع معطلاً |
| `DISABLE_UPDATES` | يحظر جميع مسارات التحديث بما في ذلك `claude update` اليدوي. أكثر صرامة من `DISABLE_AUTOUPDATER`، الذي يحظر المحدّث التلقائي في الخلفية فقط (v2.1.118+) |
| `CLAUDE_CODE_HIDE_CWD` | عند ضبطه على `1`، يخفي مجلد العمل الحالي في شعار بدء التشغيل (لاستخدام الخصوصية / مشاركة الشاشة) (v2.1.119+) |
| `CLAUDE_CODE_FORK_SUBAGENT` | اضبطه على `0` لإيقاف الوكلاء الفرعيين المتفرعين. منذ v2.1.302 أصبحوا مفعّلين افتراضياً في الطرفية و`claude -p` وAgent SDK وتطبيق سطح المكتب وVS Code؛ قبل v2.1.302، اضبط `1` لتشغيلهم في `claude -p` وAgent SDK. |
| `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN` | اضبطه على `1` لإلغاء الاشتراك في عارض الشاشة البديلة بملء الشاشة؛ وتبقى الجلسة في سجل التمرير العادي للطرفية. مفيد عند تمرير النصوص إلى السجلات أو الاقتران مع `script(1)` (v2.1.132+). |
| `CLAUDE_CODE_SESSION_ID` | يُضبط في كل عملية فرعية لأداة Bash يطلقها Claude Code؛ ويساوي `session_id` في JSON الخاص بمدخلات الخطاف. استخدمه لربط سجلات bash بقياس الخطافات عن بُعد (v2.1.132+). |
| `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` | اضبطه على `1` لإعادة تفعيل استبيان جودة الجلسة من Anthropic للمؤسسات التي تلتقط بيانات OpenTelemetry. معطّل افتراضياً في عمليات نشر OTEL (v2.1.136+). |
| `OTEL_LOG_TOOL_DETAILS` | اضبطه على `1` لإلغاء تنقيح أسماء الأوامر المخصصة وأوامر MCP في أحداث OpenTelemetry (v2.1.117+). يظل التنقيح هو الافتراضي. كما يضيف `classifier_category` إلى أحداث `tool_decision` (v2.1.301). |
| `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` | يضبط حد الاقتطاع (الافتراضي 60 KB) المطبق على سمات محتوى OpenTelemetry (v2.1.214) |
| `FORCE_HYPERLINK` | اضبطه على `0` لإلغاء الاشتراك في الارتباطات التشعبية القابلة للنقر لشارة PR في التذييل، والتي تُعرض الآن حتى عندما يتعذر اكتشاف دعم الطرفية تلقائياً (v2.1.217) |
| `ANTHROPIC_BEDROCK_SERVICE_TIER` | يحدد طبقة خدمة Bedrock: `default` أو `flex` أو `priority` (v2.1.122+) |
| `AI_AGENT` | يُضبط تلقائياً على العمليات الفرعية حتى تتمكن واجهات CLI الخارجية (مثل `gh`) من نسب حركة المرور إلى Claude Code (v2.1.120+) |
| `CLAUDE_CODE_FORCE_SYNC_OUTPUT` | اضبطه على `1` لفرض الإخراج المتزامن للطرفيات التي يفشل فيها الاكتشاف التلقائي (مثل Emacs `eat`) (v2.1.129+) |
| `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE` | اضبطه على `1` لتفعيل الترقيات الخلفية لتثبيتات Homebrew/WinGet (التي لا تتحدث تلقائياً عادةً) (v2.1.129+) |
| `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY` | اضبطه على `1` للاشتراك في اكتشاف `/v1/models` للبوابة عند تعيين `ANTHROPIC_BASE_URL`. بدونه، يعرض `/model` القائمة الثابتة المدمجة (v2.1.129+) |
| `CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS` | اضبطه على `1` لإيقاف إرسال حقل `output_config.format` للمخرجات المهيكلة وقيمة `anthropic-beta` المقترنة به، لبوابة LLM يرفضها خادمها العلوي. يترك القدرات التجريبية الأخرى التي يوقفها `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` قيد التشغيل (v2.1.288) |
| `CLAUDE_CODE_ENABLE_AUTO_MODE` | اشتراك قديم للوضع التلقائي على Bedrock وVertex وFoundry (v2.1.158–v2.1.206). اعتباراً من v2.1.207، يتوفر الوضع التلقائي افتراضياً على تلك المزودات لـ Sonnet 5 وOpus 4.7/4.8 وFable 5 (أُضيف Opus 5 في v2.1.219) — هذا المتغير مقبول للتوافق ولكن لا تأثير له |
| `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | سقف لاستدعاءات أداة WebSearch لكل جلسة، لإيقاف حلقات البحث الجامحة. الافتراضي 200 (v2.1.212). منذ v2.1.290 يُعاد تعبئة الميزانية بمرور الوقت في الجلسات التفاعلية — راجع `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` |
| `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` | معدل إعادة تعبئة ميزانية WebSearch للجلسة، بالاستدعاءات في الساعة. الافتراضي `100` في الجلسة التفاعلية؛ و`0` (دون إعادة تعبئة) في الجلسة غير التفاعلية (`-p`). أرقام مجردة فقط (v2.1.290) |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | سقف للوكلاء الفرعيين العاملين بالتوازي. الافتراضي 20 (v2.1.217) |
| `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | يتحكم في عمق إطلاق الوكلاء الفرعيين المتداخلين. منذ v2.1.219 الافتراضي هو **3 طبقات** (كان 1)؛ اضبطه على `1` لتعطيل التداخل بالكامل |
| `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` | العتبة، بالمللي ثانية، قبل انتقال استدعاء أداة MCP طويل الأمد تلقائياً إلى الخلفية. الافتراضي 120000 (دقيقتان) (v2.1.212) |
| `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` | اضبطه على `1` حتى ينتظر Claude نتيجة مهمة MCP في جلسة تفاعلية؛ ولا يزال النقل التلقائي للخلفية ينطبق بعد دقيقتين (v2.1.304) |
| `CLAUDE_AX_SCREEN_READER` | اضبطه على `1` لتفعيل وضع عرض قارئ الشاشة النصي البسيط، أو `0` لإجباره على الإيقاف. الأثر نفسه كـ `--ax-screen-reader` أو `"axScreenReader": true` في إعدادات المستخدم أو الإعدادات المُدارة (v2.1.208). منذ v2.1.305 يُتجاهل المفتاح، وهذا المتغير في كتلة `env` بالإعدادات، في إعدادات المشروع والإعدادات المحلية |
| `CLAUDE_CLIENT_PRESENCE_FILE` | أشر إلى ملف علامة لكتم إشعارات الهاتف الفورية أثناء وجودك أمام الجهاز (v2.1.181+). ملاحظة: الاسم هو `CLAUDE_CLIENT_PRESENCE_FILE`، وليس `CLAUDE_CODE_CLIENT_PRESENCE_FILE`. |
| `CLAUDE_CODE_MAX_RETRIES` | الحد الأقصى لعدد محاولات إعادة إرسال API. محدد بسقف 15 اعتباراً من v2.1.186. |
| `CLAUDE_CODE_RETRY_WATCHDOG` | تحكم في إعادة المحاولة موصى به للجلسات غير المراقبة، كبديل لرفع `CLAUDE_CODE_MAX_RETRIES` (v2.1.186+). |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_WAIT_MS` | أقصى وقت بالمللي ثانية يقضيه كل طلب API في انتظار أخطاء `429` و`529` عند تعيين `CLAUDE_CODE_RETRY_WATCHDOG`؛ بمجرد استنفاده، ينهي الخطأ التالي الطلب. رقم صحيح موجب بأرقام مجردة (مثل `1800000` لـ 30 دقيقة)؛ عدم التعيين يعني بلا حد (v2.1.295) |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS` | أطول إعادة تعيين لحد الاستخدام ينتظرها وضع إعادة المحاولة غير المراقب (`CLAUDE_CODE_RETRY_WATCHDOG`)؛ الطلب عند حد يُعاد تعيينه لاحقاً ينتهي بدلاً من الانتظار (v2.1.301) |
| `CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS` | الحد الأدنى للفاصل الزمني بين فحوصات ما إذا رُفع حد استخدام claude.ai مبكراً بينما ينتظر `CLAUDE_CODE_RETRY_WATCHDOG` إعادة تعيينه؛ أرقام مجردة من `60000` إلى `10800000`. عدم التعيين يعني عدم الفحص (v2.1.305) |
| `CLAUDE_CODE_OVERLOADED_RETRY_BASE_DELAY_MS` | التأخير الأولي بالمللي ثانية، بدلاً من الافتراضي 500، للتراجع الأسي بين عمليات إعادة المحاولة التلقائية لطلب مرفوض بخطأ حمل زائد `529`. مللي ثانية صحيحة من 500 إلى 32000 بأرقام مجردة؛ لا تأثير عند `CLAUDE_CODE_RETRY_WATCHDOG=1` أو في الوضع السريع (v2.1.292) |
| `CLAUDE_ENABLE_STREAM_WATCHDOG` | مراقب خمول البث (يلغي/يعيد المحاولة بعد 5 دقائق دون أحداث بث) مفعّل افتراضياً لجميع المزودات؛ اضبطه على `0` للتعطيل (v2.1.196). |
| `CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT` | تجاوز مهلة الإلغاء عند الخمول البالغة 5 دقائق لاستدعاءات أدوات MCP البعيدة التي تتوقف دون استجابة (v2.1.187+). |
| `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` | **مُزال (بلا تأثير اعتباراً من v2.1.160).** كان يثبت الوضع السريع (`/fast`) سابقاً على Opus 4.6. ينطبق `/fast` على **Fable 5.2 (v2.1.321+) وOpus 5.5 (افتراضي منذ v2.1.280) وOpus 5 وOpus 4.8** فقط (الوضع السريع لـ Opus 4.8 متوقف وسيُزال في 30 نوفمبر 2026، v2.1.316) — ولم يعد Opus 4.6 وOpus 4.7 هدفين للوضع السريع. |
| `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` | يحدد مدة انتظار أول دورة غير تفاعلية لخوادم MCP التي لا تزال تتصل. اضبط `0` لعدم الانتظار (v2.1.274)، باستثناء أنه منذ v2.1.284 لا تزال الدورة الأولى تنتظر حتى ثانيتين للخوادم المسماة بواسطة `--allowedTools` أو خطاف `mcp_tool` |
| `MCP_PROTOCOL_NEGOTIATION` | في وقت تشغيل عميل MCP v2 فقط، ما إذا كان Claude Code يفحص الخوادم لمراجعة بروتوكول MCP 2026-07-28: يفحص `auto` خوادم HTTP وموصلات claude.ai وstdio؛ ولا يفحص `legacy` أياً منها. أي قيمة أخرى تُتجاهل مع تحذير في سجل التصحيح (v2.1.221). ومع عدم تعيينه، قد يتخطى Claude Code سؤال خادم stdio لمدة 7 أيام، مثلاً بعد خروج الخادم عند سؤاله (v2.1.318)؛ اضبط `auto` لسؤال خادم مرقّى في وقت أقرب. |
| `CLAUDE_CODE_DISABLE_WEB_FETCH` | يوقف أداة WebFetch (v2.1.285) |
| `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` | يحدد سقفاً لعدد مرات إعادة إرسال طلب التراجع غير المتدفق الذي انتهت مهلته (v2.1.285) |
| `CLAUDE_CODE_WEBFETCH_DEADLINE_MS` | يتجاوز المهلة النهائية البالغة 300 ثانية لـ WebFetch، المقدمة في v2.1.268. اضبط `0` لتعطيل المهلة النهائية (v2.1.268) |
| `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` | يرفع حد الوكلاء المتزامنين لكل تشغيل لأداة Workflow. يقبل 1–256 (v2.1.269) |
| `CLAUDE_CODE_AUTO_MODE_SERVER` | اضبطه على `0` لاستخدام طلبات مصنّف الوضع التلقائي الخاصة بـ Claude Code بدلاً من المراجعة من جانب الخادم — على Bedrock وVertex وFoundry والبوابات منذ v2.1.278، وعلى اتصال Anthropic API المباشر منذ v2.1.281 (هناك يُحتسب المصنّف المحلي ضمن الاستخدام، و`1` يشترك فيه) |
| `CLAUDE_CODE_AUTO_MODE_MODEL` | معرّف النموذج الكامل، مثل `claude-sonnet-4-6`، لمصنّف الوضع التلقائي من جانب العميل، الذي يستخدم Sonnet 5 بخلاف ذلك؛ لا يغير نموذج الوضع التلقائي من جانب الخادم. يُتجاهل لـ Opus 5 وSonnet 5.5 وOpus 5.5 أو نموذج تستبعده سياسة مؤسستك (v2.1.302). منذ v2.1.323 يعمل أيضاً في الإعدادات المُدارة لجلسات Claude Desktop على المزودات الخارجية، ويسري بمجرد أن يتضمن Claude Desktop ذلك الإصدار |
| `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT` | اضبطه على `1` في بيئة الإطلاق لتغيير مطالبة `rm` للمسار الحرج: في وضع `--dangerously-skip-permissions` (bypassPermissions) لا يكون لمطالبة الطرفية حد زمني وتطلب لوحة دردشة VS Code منك؛ وفي الوضع التلقائي يقرر المصنّف بدلاً من ذلك، في الطرفية ولوحة VS Code وتشغيلات `-p` وجلسات Agent SDK. بدونه، ترفض مطالبة الطرفية الأمر بعد دقيقتين مع تلميح لإعادة الكتابة حتى تستمر الجلسات غير المراقبة (v2.1.281) |
| `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT` | اضبطه على `1` في بيئة الإطلاق (يُتجاهل في كتلة `env` بالإعدادات) لإيقاف المطالبة لعملية `rm` متكررة لمسار قرص محمّل مثل `/Volumes/USB` أو `/mnt/c` في WSL (v2.1.304) |
| `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK` | اضبطه على `1` في بيئة الإطلاق حتى لا يخرج `claude ultrareview` بالخطأ `Error: Workspace not trusted` في مجلد لا يمكنه السؤال عنه، كما في CI؛ استخدمه فقط حيث يبدأ كل تشغيل في مجلد تثق به (v2.1.309) |
| `CLAUDE_CODE_DISABLE_FILE_MENTIONS` | اضبطه على `1` لإيقاف توسيع إشارات `@` للملفات والمجلدات؛ يحصل Claude على المسارات المذكورة مع ملاحظة لقراءتها بأدوات الملفات الخاصة به. يُتجاهل في إعدادات المشروع والإعدادات المحلية (v2.1.299) |
| `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` | حجم السياق، بالرموز، الذي ينطبق عنده الضغط عند الخمول (الافتراضي `200000`؛ القيم دون `100000` تُرفع إلى `100000`). أوقف الضغط عند الخمول بـ `"idleCompaction": false`، أو أوقفه من صف `Idle compaction` في `/config` (v2.1.302). أُضيف في v2.1.299؛ يتطلب v2.1.290+ |
| `CLAUDE_CODE_GZIP_REQUEST_BODIES` | اضبطه على `0` لإيقاف ضغط gzip لأجسام طلبات API والقياس عن بُعد ونشر العناصر الكبيرة المرسلة إلى `api.anthropic.com`. يُتخطى الضغط تلقائياً خلف وكيل أو مع شهادة عميل أو مع `NODE_EXTRA_CA_CERTS`؛ استخدم `0` إذا كان وكيل فحص TLS لا يستطيع Claude Code اكتشافه يسيء التعامل مع الطلبات المضغوطة. منذ v2.1.300 ينطبق الضغط حتى عند تعطيل القياس عن بُعد (v2.1.300) |
| `CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS` | اضبطه على `0` لمنع Claude من تطبيق تغييرات صغيرة على ملف عنصر كجزء من نشره؛ يعدّل Claude الملف حينها بأدوات الملفات وينشر كخطوة منفصلة (v2.1.300) |
| `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` | اضبطه على `1` في بيئة الإطلاق (يُتجاهل في كتلة `env` بالإعدادات) للسماح بتشغيل أوامر `rm`/`rmdir` للمسار الحرج دون مطالبة في وضع `bypassPermissions`؛ لا تأثير له في وضع التخطيط أو لوحة VS Code أو Desktop أو أثناء سريان خطاف `PermissionRequest` أو قاعدة سؤال أو رفض على Bash/Edit/Read (v2.1.311) |
| `CLAUDE_CODE_MODEL_CATALOG` | اضبطه على `off` لمنع Claude Code على Bedrock وMantle وVertex وFoundry من تحميل إعدادات النماذج من ملف موقّع على `downloads.claude.ai` (v2.1.311) |
| `CLAUDE_CODE_DISABLE_ULTRATHINK` | اضبطه على `1` لإيقاف الكلمة المفتاحية `ultrathink` (v2.1.316) |
| `CLAUDE_CODE_SUBAGENT_EFFORT` | مستوى الجهد الذي يعمل به الوكلاء الفرعيون عندما لا يسمي شيء آخر واحداً، بدلاً من وراثة مستوى الجلسة (v2.1.316). منذ v2.1.317، يستخدم الوكيل الفرعي على نموذج مختلف عن المحادثة الرئيسية مستوى الجهد المحفوظ لذلك النموذج أو افتراضيه، بدلاً من مستوى جهد الجلسة |
| `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` | اضبطه على `1` لإيقاف ملخصات تقدم الوكلاء الفرعيين والطلبات التي تكتبها. متاح منذ v2.1.318 وأُعلن عنه في سجل تغييرات v2.1.323؛ لا تدرجه صفحة وثائق متغيرات البيئة بعد |
| `CLAUDE_CODE_RESUME_HINT_COMMAND` | يمكن لبرنامج يبدأ Claude Code تعيينه حتى يسمي تلميح الخروج أمر الاستئناف الخاص بذلك البرنامج (v2.1.323؛ مصدره سجل التغييرات، لا تدرجه صفحة وثائق متغيرات البيئة بعد) |
| `CLAUDE_CODE_ENABLE_TODO_TOOLS` | اضبطه على `1` لاستعادة أدوات تتبع المهام (`TaskCreate`/`Get`/`Update`/`List`، `TodoWrite`)، المتاحة افتراضياً فقط على نماذج Claude 3.x، وOpus 4 حتى 4.7، وSonnet 4 حتى 4.6، وHaiku 4.5 (v2.1.268) |
| `CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS` | مدة تخزين WebFetch لعنوان URL مجلوب مؤقتاً. الافتراضي 15 دقيقة (v2.1.233) |
| `CLAUDE_CODE_TOOL_MEMORY_LIMIT` | Linux فقط: الاشتراك في cgroup للذاكرة يُطبق على أوامر Bash (v2.1.233) |
| `ANTHROPIC_BEDROCK_REGION_PREFIX` | تفضيل ملف تعريف استدلال عبر المناطق محدد في Bedrock (v2.1.224) |
| `CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT` | اضبطه على `1` لاستعادة سلوك الضغط التلقائي لما قبل v2.1.223 على معرّفات النماذج غير المعروفة (v2.1.223) |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | تجاوز حجم نافذة السياق، بالرموز، الذي يفترضه Claude Code للنموذج النشط، مثل `400000` لبوابة أو معرّف نموذج مخصص. لمعرّف لا يتعرف عليه وليس له `[1m]`، تنطبق القيمة وحدها؛ ويشمل ذلك المعرّفات التي تبدأ بـ `claude-`، مثل `claude-sonnet-latest` للبوابة، منذ v2.1.324 وفقاً لوثائق تكوين النماذج (يدرجه سجل التغييرات في v2.1.325). ولمعرّف غير معروف مع `[1m]`، تحتاج القيمة دون 1M أيضاً إلى `CLAUDE_CODE_DISABLE_1M_CONTEXT=1`؛ ولمعرّف يتعرف عليه، تنطبق القيمة فقط مع `DISABLE_COMPACT`، الذي يوقف كل ضغط |
| `CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS` | اضبطه على `0` لتعطيل تدرج البادئة في توزيع سير العمل الديناميكي (v2.1.229) |
| `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS` | يتجاوز إعداد `dialogExpiry` (v2.1.224) |
| `CLAUDE_CODE_PROJECT_DIR_NAME` | يتجاوز اسم مجلد النصوص لكل مشروع الذي يشتقه Claude Code من مسار المشروع (v2.1.234) |

> **هذه الصفوف الثمانية مصدرها سجل التغييرات.** لا تحتوي صفحة مرجع CLI على قسم مخصص
> لمتغيرات البيئة، لذا تم توثيقها من إدخالات سجل التغييرات v2.1.221–v2.1.234
> بدلاً من صفحة مرجع.

> **توسيع `CLAUDE_CODE_DISABLE_1M_CONTEXT` في v2.1.223**: يقيّد الآن **كل** نموذج Claude يمتلك نافذة أصلية بحجم 1M رمز بـ 200K عبر الضغط التلقائي، وليس فقط قائمة ثابتة من معرّفات النماذج.

> **`ENABLE_TOOL_SEARCH` على Agent Platform (Vertex AI) والبوابات**: قبل v2.1.221، كان البحث عن الأدوات معطلاً على Google Cloud's Agent Platform ما لم تضبط `ENABLE_TOOL_SEARCH=true`؛ وأصبح الآن مفعّلاً هناك لـ Claude Opus 4.5 وSonnet 4.5 وHaiku 4.5 والنماذج الأحدث (تحمّل النماذج الأقدم جميع أدوات MCP مقدماً، ولا يغير `true` ذلك). البحث عن الأدوات مفعّل افتراضياً، بما في ذلك خلف بوابة `ANTHROPIC_BASE_URL` مخصصة منذ v2.1.304 (منذ v2.1.305 تُعاد محاولة البوابة التي ترفضه بـ 400 أو 422 بدونه)؛ اضبط `ENABLE_TOOL_SEARCH=false` لتحميل كل أداة مقدماً.

> **متغيرات OpenTelemetry في إعدادات المشروع (v2.1.282)**: تتجاهل إعدادات المشروع والإعدادات المحلية متغيرات OpenTelemetry التي تشغّل التصدير، أو تضبط نقطة نهايته، أو تلتقط المحتوى، مثل `CLAUDE_CODE_ENABLE_TELEMETRY` و`OTEL_LOG_*`.

---

## مفاتيح Settings.json

تعيش هذه المفاتيح في ملف `settings.json` (`~/.claude/settings.json` لنطاق المستخدم، و`.claude/settings.json` لنطاق المشروع) بدلاً من تمريرها كخيارات أو متغيرات بيئة. يغطي الجدول أدناه بضعة مفاتيح UI/UX المضافة حديثاً؛ ولمفتاح `enforceAvailableModels` المُدار، راجع [الميزات المتقدمة ← الإعدادات المُدارة](../09-advanced-features/README.md#الإعدادات-المُدارة-للمؤسسات).

| المفتاح | الوصف |
|---------|-------|
| `respondToBashCommands` | (v2.1.186) الرد التلقائي على مخرجات أوامر bash ذات `!`. الافتراضي `true`. اضبط `false` لسلوك السياق فقط (ما قبل v2.1.186). راجع [الميزات المتقدمة ← وضع Bash](../09-advanced-features/README.md#وضع-bash). |
| `wheelScrollAccelerationEnabled` | (v2.1.174) اضبطه على `false` لتعطيل تسارع التمرير بعجلة الماوس في عارض ملء الشاشة. مفيد عندما تتجاوز التمريرات السريعة الهدف. |
| `footerLinksRegexes` | (v2.1.176) مصفوفة من التعبيرات النمطية التي تعرض الروابط المطابقة كشارات في صف التذييل. قابل للتكوين في إعدادات المستخدم أو الإعدادات المُدارة. |
| `language` | يحدد لغة استجابة Claude المفضلة ولغة الإملاء الصوتي (مثل `"french"`، `"japanese"`). اعتباراً من **v2.1.176** يثبت أيضاً اللغة المستخدمة لعناوين الجلسات المولّدة تلقائياً. |
| `sandbox.filesystem.disabled` | (v2.1.216) يتخطى وضع حماية نظام الملفات مع إبقاء التحكم في خروج الشبكة مفروضاً. لسير العمل حيث يكسر وضع حماية الملفات الأدوات ولكن يجب أن تظل سياسة الشبكة مفروضة. |
| `emojiCompletionEnabled` | (v2.1.217) يمكّن الإكمال التلقائي للاختصارات التعبيرية في إدخال المطالبة (مثل كتابة `:heart:` تدرج ❤️). اضبط `false` للتعطيل. |
| `workflowSizeGuideline` | (v2.1.219) يضبط إرشاد حجم سير العمل الديناميكي الاستشاري من أي ملف إعدادات. الإرشاد هو توجيه يسعى إليه Claude، وليس سقفاً صلباً — الافتراضي هو medium (استهدف أقل من 10 وكلاء)، أو small عند تسجيل الدخول على خطة Pro (v2.1.271+)، ويمكن اختيار أحجام أخرى أو غير مقيد. أثناء تعيين هذا المفتاح، يُخفى صف "Dynamic workflow size" في `/config`. يختلف عن `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`، الذي يمثل حد تزامن مفروضاً. |
| `spellcheck` | (v2.1.235) يضع خطاً تحت الكلمات التي بها أخطاء إملائية في إدخال المطالبة باستخدام أي من `aspell` أو `hunspell` أو `ispell` الموجود على `PATH`، وتُجرّب بهذا الترتيب. قيمته كائن — `{"enabled": true, "language": "en_GB"}` — ومعطل افتراضياً. **يُقرأ من إعدادات المستخدم وخيار `--settings` والإعدادات المُدارة فقط**: تُتجاهل كتلة `spellcheck` في `.claude/settings.json` أو `.claude/settings.local.json` للمشروع. راجع أيضاً [الميزات المتقدمة ← إعدادات إضافية لكل مستخدم](../09-advanced-features/README.md#إعدادات-إضافية-لكل-مستخدم). |
| `modelPicker` | (v2.1.243) اختيار النماذج التي يسردها منتقي `/model`، بترتيبك الخاص وبتسمياتك الخاصة. أحد الإعدادات القليلة التي **تستبدل بدلاً من أن تدمج** عبر طبقات الإعدادات. |
| `promptCacheTtl` | (v2.1.243) اختيار عمر ذاكرة التخزين المؤقت للمطالبات للمحادثة الرئيسية. |
| `subagentPromptCacheTtl` | (v2.1.243) الاختيار نفسه للوكلاء الفرعيين والطلبات الأخرى خارج المحادثة الرئيسية. |
| `modelPricing` | (v2.1.243) **إعداد مُدار.** يزود بالأسعار المتعاقد عليها لمؤسستك بحيث يبلغ `/cost` وشريط الحالة والقياس عن بُعد عن تلك الأسعار بدلاً من السعر المعلن. |
| `availableModelsMatch` | (v2.1.283) **إعداد مُدار.** مع `"exact"`، لا يسمح إدخال `availableModels` إلا بإصدار النموذج الذي يسميه، لذا تبقى الإصدارات الجديدة محظورة حتى تُدرج. |
| `deniedModels` | (v2.1.283) **إعداد مُدار.** يحظر نماذج محددة، حتى عندما تسمح بها `availableModels`. |
| `keybindingFlavor` | **متوقف منذ v2.1.261 وليس له تأثير.** تتبع مفاتيح تحرير الكلمات في المطالبة دائماً أعراف readline، كما يفعل Bash: يحذف `Ctrl+W` للخلف حتى المسافة البيضاء، ويتوقف `Alt+F` و`Alt+D` عند نهاية الكلمة، وتفصل علامات الترقيم بين الكلمات. لا يزال Claude Code يقبل المفتاح، لذا يظل ملف الإعدادات الذي يضبطه صالحاً. (في v2.1.238–v2.1.260 كان يختار بين `"classic"` و`"readline"`.) |
| `bashOutputMaxChars` | (v2.1.261) عدد الأحرف من مخرجات أمر Bash أو PowerShell **الناجح** التي يتلقاها Claude مضمنةً، حتى 128K. بعد الحد يحفظ Claude Code المخرجات في ملف ويحصل Claude على معاينة قصيرة بالإضافة إلى المسار. ضبطه يجعل Claude Code يتجاهل `BASH_MAX_OUTPUT_LENGTH`. |
| `taskOutputMaxChars` | (v2.1.261) **استُبدل في v2.1.278 وليس له تأثير.** كان يحدد عدد الأحرف من مخرجات **المهمة الخلفية** التي يتلقاها Claude مضمنةً عند قراءتها بأداة `TaskOutput`. أزال v2.1.278 أداة `TaskOutput` — يقرأ Claude الآن ملف مخرجات المهمة الخلفية باستخدام `Read` — لذا فإن هذا المفتاح و`TASK_MAX_OUTPUT_LENGTH` كلاهما غير فعالين. لا يزال Claude Code يقبل المفتاح، لذا يظل ملف الإعدادات الذي يضبطه صالحاً. |
| `maxEffortLevel` | (v2.1.267) يحدد سقفاً لمستوى الجهد الذي يمكن لـ Claude Code استخدامه، على كل مزود بما في ذلك Bedrock وVertex وFoundry. اضبطه على المستوى الأعلى أو لكل نموذج تحت `modelSettings`. لا يزال بإمكان المستخدمين اختيار مستوى أقل. |
| `bashEditDiffEnabled` | (v2.1.269) تتضمن نتائج أداة Bash فرقاً للملفات التي غيرها الأمر. |
| `syncClaudeAiSkills` / `syncClaudeAiPlugins` | (v2.1.275) اضبط أياً منهما على `false` لإلغاء الاشتراك في مزامنة المهارات أو الإضافات التي فعّلتها على حسابك في claude.ai إلى جلسات الطرفية. |
| `attribution` | (v2.1.281) اضبط `"attribution": false` لإخفاء جميع إسنادات الالتزامات وطلبات السحب. تتخطى إصدارات CLI الأقدم ملف الإعدادات الذي يحمله، لذا احتفظ بصيغة الكائن في الملفات المشتركة عبر الإصدارات. |
| `maxProseWidth` | (v2.1.282) يحدد سقفاً لعرض نثر Claude في الطرفيات العريضة؛ وتحتفظ الجداول وكتل الكود بالعرض الكامل. |
| `idleCompaction` | (v2.1.290) يضغط محادثة طويلة ابتعدت عنها قبيل انتهاء صلاحية ذاكرة التخزين المؤقت للمطالبات، بحيث ترسل رسالتك التالية ملخصاً بدلاً من المحادثة بأكملها. مفعّل افتراضياً في جلسات الطرفية التفاعلية على TTL لمدة ساعة بمجرد وصول السياق إلى 200K رمز (`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`) ومضي حوالي ساعة. منذ v2.1.314 يعمل أيضاً في لوحة دردشة VS Code وعلامة تبويب Code بتطبيق سطح المكتب (الجلسات المحلية أو SSH)، للمشتركين مع إيقاف القياس عن بُعد، وعلى Bedrock وVertex وFoundry وبوابات LLM بمجرد تشغيل ذاكرة التخزين المؤقت للمطالبات لمدة ساعة. اضبط `false` لإيقافه، أو أوقفه من صف `Idle compaction` في `/config` (v2.1.302)؛ كما يوقفه `DISABLE_AUTO_COMPACT`. |
| `permissions.denyInsteadOfPrompting` | (v2.1.319) يرفض `true` استدعاء أداة كان سينتظر مطالبة إذن، وتستمر الدورة؛ بينما لا تزال الاستدعاءات التي توافق عليها قاعدة سماح أو وضع الأذونات أو الوضع التلقائي تعمل. إعدادات المستخدم أو الإعدادات المُدارة أو `--settings` — لا يمكن للمستودع تعيينه |

```json
{
  "wheelScrollAccelerationEnabled": false,
  "language": "french",
  "footerLinksRegexes": ["https://jira\\.example\\.com/.*"]
}
```

---

## مرجع سريع

### أكثر الأوامر شيوعاً

```bash
# Interactive session
claude

# Quick question
claude -p "how do I..."

# Continue conversation
claude -c

# Process a file
cat file.py | claude -p "review this"

# JSON output for scripts
claude -p --output-format json "query"
```

### تركيبات الخيارات

| حالة الاستخدام | الأمر |
|----------------|-------|
| مراجعة كود سريعة | `cat file \| claude -p "review"` |
| استكشاف آمن | `claude --permission-mode plan` |
| استقلالية مع الأمان | `claude --permission-mode auto` |
| تكامل CI/CD | `claude -p --max-turns 3 --output-format json` |
| استئناف العمل | `claude -r "session-name"` |
| نموذج مخصص | `claude --model opus "complex task"` |
| الوضع الأدنى | `claude --bare "quick query"` |
| تشغيل محدد الميزانية | `claude -p --max-budget-usd 2.00 "analyze code"` |

---

## استكشاف الأخطاء وإصلاحها

### الأمر غير موجود

**المشكلة:** `claude: command not found`

**الحلول:**
- ثبّت Claude Code: `curl -fsSL https://claude.ai/install.sh | bash` (أصلي، موصى به) أو `npm install -g @anthropic-ai/claude-code`
- تحقق من أن PATH يتضمن `~/.local/bin` (التثبيت الأصلي) أو مجلد bin العام لـ npm
- نفّذ `claude doctor`

### مشكلات مفتاح API

**المشكلة:** فشلت المصادقة

**الحلول:**
- عيّن مفتاح API: `export ANTHROPIC_API_KEY=your-key`
- تحقق من صلاحية المفتاح وتوفر رصيد كافٍ
- تحقق من أذونات المفتاح للنموذج المطلوب

### الجلسة غير موجودة

**المشكلة:** لا يمكن استئناف الجلسة

**الحلول:**
- اعرض الجلسات المتاحة للعثور على الاسم/المعرّف الصحيح
- قد تنتهي صلاحية الجلسات بعد فترة من عدم النشاط
- استخدم `-c` لمتابعة أحدث جلسة

### مشكلات تنسيق المخرجات

**المشكلة:** مخرجات JSON مشوهة

**الحلول:**
- استخدم `--json-schema` لفرض البنية
- أضف تعليمات JSON صريحة في المطالبة
- استخدم `--output-format json` (وليس مجرد طلب JSON في المطالبة)

### رفض الإذن

**المشكلة:** حُظر تنفيذ الأداة

**الحلول:**
- تحقق من إعداد `--permission-mode`
- منذ v2.1.302، يبدأ تشغيل `claude -p` أو Agent SDK دون تعيين وضع أذونات في وضع Manual (قيمة التكوين `default`) ويرفض استدعاءات الأدوات التي تحتاج إلى موافقة؛ مرر `--permission-mode` (مثل `auto` أو `acceptEdits`) أو `--allowedTools`.
- راجع خياري `--allowedTools` و`--disallowedTools`
- استخدم `--dangerously-skip-permissions` للأتمتة (بحذر)

---

## موارد إضافية

- **[مرجع CLI الرسمي](https://code.claude.com/docs/en/cli-reference)** - مرجع الأوامر الكامل
- **[توثيق الوضع غير التفاعلي](https://code.claude.com/docs/en/headless)** - التنفيذ المؤتمت
- **[أوامر Slash](../01-slash-commands/)** - اختصارات مخصصة داخل Claude
- **[دليل الذاكرة](../02-memory/)** - السياق الدائم عبر CLAUDE.md
- **[بروتوكول MCP](../05-mcp/)** - تكاملات الأدوات الخارجية
- **[الميزات المتقدمة](../09-advanced-features/)** - وضع التخطيط، التفكير الموسّع
- **[دليل الوكلاء الفرعيين](../04-subagents/)** - تنفيذ المهام المفوضة

---

*جزء من سلسلة أدلة [Claude How To](../)*

---

**آخر تحديث**: 14 نوفمبر 2026
**إصدار Claude Code**: 2.1.325
**المصادر**:
- https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-messages
- https://code.claude.com/docs/en/permission-modes#time-limits-and-denials-in-auto-and-bypasspermissions-modes
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install
- https://code.claude.com/docs/en/model-config#send-no-effort-level
- https://code.claude.com/docs/en/changelog#2-1-311
- https://code.claude.com/docs/en/changelog#2-1-314
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/workflows#set-a-size-guideline
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/changelog#2-1-174
- https://code.claude.com/docs/en/changelog#2-1-176
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/settings
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/troubleshooting
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://www.anthropic.com/news/claude-opus-4-8
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.139
- https://github.com/anthropics/claude-code/releases/tag/v2.1.142
- https://github.com/anthropics/claude-code/releases/tag/v2.1.154
- https://code.claude.com/docs/en/plugins
- https://code.claude.com/docs/en/overview
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/cli-reference.md
- https://code.claude.com/docs/en/settings.md
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/fast-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://github.com/anthropics/claude-code/releases/tag/v2.1.282
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/settings-reference#ultracode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/permission-modes
- https://github.com/anthropics/claude-code/releases/tag/v2.1.287
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.290
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
- https://code.claude.com/docs/en/cli-reference#cli-commands
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/troubleshoot-install#command-not-found-claude-after-installation
- https://code.claude.com/docs/en/self-hosted-environments-reference
- https://code.claude.com/docs/en/settings-reference#idlecompaction
- https://code.claude.com/docs/en/prompt-caching#compacting-the-conversation
- https://code.claude.com/docs/en/agent-view
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://github.com/anthropics/claude-code
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/errors#workspace-not-trusted-when-running-claude-ultrareview
- https://code.claude.com/docs/en/ultrareview#trust-the-folder-before-the-review-runs
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/ultrareview#run-ultrareview-non-interactively
- https://code.claude.com/docs/en/settings-reference#axscreenreader
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/mcp#configure-tool-search
- https://code.claude.com/docs/en/mcp#tool-search-through-a-gateway
- https://code.claude.com/docs/en/permission-modes#default-classifier-model
- https://code.claude.com/docs/en/permission-modes#which-mode-a-non-interactive-run-starts-in
- https://code.claude.com/docs/en/prompt-caching#turning-on-fast-mode
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/model-config#work-with-fable
- https://code.claude.com/docs/en/model-config#version-history
- https://code.claude.com/docs/en/model-config#effort-level-of-subagents-and-teammates
- https://code.claude.com/docs/en/fast-mode#use-fast-mode-on-agent-platform
- https://code.claude.com/docs/en/changelog#2-1-322
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/permissions#read-only-commands
- https://code.claude.com/docs/en/agent-view#dispatch-defaults
- https://code.claude.com/docs/en/mcp#mcp-client-runtimes
- https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
- https://code.claude.com/docs/en/settings-reference#permissions-denyinsteadofprompting
- https://code.claude.com/docs/en/changelog#2-1-317
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/permissions#wildcard-patterns
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/model-config#which-ids-claude_code_max_context_tokens-applies-to
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
