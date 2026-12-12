<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# MCP (بروتوكول سياق النموذج - Model Context Protocol)

يحتوي هذا المجلد على توثيق شامل وأمثلة لإعدادات خوادم MCP واستخدامها مع Claude Code.

## نظرة عامة

يُعدّ MCP (بروتوكول سياق النموذج) طريقة قياسية تتيح لـ Claude الوصول إلى الأدوات الخارجية وواجهات برمجة التطبيقات (APIs) ومصادر البيانات الفورية. وعلى عكس الذاكرة (Memory)، يوفّر MCP وصولاً مباشراً وحياً إلى البيانات المتغيرة.

الخصائص الرئيسية:
- وصول فوري (Real-time) إلى الخدمات الخارجية
- مزامنة حية للبيانات
- بنية قابلة للتوسيع
- مصادقة آمنة
- تفاعلات قائمة على الأدوات (Tool-based)

## بنية MCP

```mermaid
graph TB
    A["Claude"]
    B["MCP Server"]
    C["External Service"]

    A -->|Request: list_issues| B
    B -->|Query| C
    C -->|Data| B
    B -->|Response| A

    A -->|Request: create_issue| B
    B -->|Action| C
    C -->|Result| B
    B -->|Response| A

    style A fill:#e1f5fe,stroke:#333,color:#333
    style B fill:#f3e5f5,stroke:#333,color:#333
    style C fill:#e8f5e9,stroke:#333,color:#333
```

## منظومة MCP

```mermaid
graph TB
    A["Claude"] -->|MCP| B["Filesystem<br/>MCP Server"]
    A -->|MCP| C["GitHub<br/>MCP Server"]
    A -->|MCP| D["Database<br/>MCP Server"]
    A -->|MCP| E["Slack<br/>MCP Server"]
    A -->|MCP| F["Google Docs<br/>MCP Server"]

    B -->|File I/O| G["Local Files"]
    C -->|API| H["GitHub Repos"]
    D -->|Query| I["PostgreSQL/MySQL"]
    E -->|Messages| J["Slack Workspace"]
    F -->|Docs| K["Google Drive"]

    style A fill:#e1f5fe,stroke:#333,color:#333
    style B fill:#f3e5f5,stroke:#333,color:#333
    style C fill:#f3e5f5,stroke:#333,color:#333
    style D fill:#f3e5f5,stroke:#333,color:#333
    style E fill:#f3e5f5,stroke:#333,color:#333
    style F fill:#f3e5f5,stroke:#333,color:#333
    style G fill:#e8f5e9,stroke:#333,color:#333
    style H fill:#e8f5e9,stroke:#333,color:#333
    style I fill:#e8f5e9,stroke:#333,color:#333
    style J fill:#e8f5e9,stroke:#333,color:#333
    style K fill:#e8f5e9,stroke:#333,color:#333
```

## طرق تثبيت MCP

يدعم Claude Code بروتوكولات نقل متعددة لاتصالات خوادم MCP:

### نقل HTTP (موصى به)

```bash
# Basic HTTP connection
claude mcp add --transport http notion https://mcp.notion.com/mcp

# HTTP with authentication header
claude mcp add --transport http secure-api https://api.example.com/mcp \
  --header "Authorization: Bearer your-token"
```

### نقل Stdio (محلي)

لخوادم MCP التي تعمل محلياً:

```bash
# Local Node.js server
claude mcp add --transport stdio myserver -- npx @myorg/mcp-server

# With environment variables
claude mcp add --transport stdio myserver --env KEY=value -- npx server
```

#### `CLAUDE_PROJECT_DIR` لخوادم stdio (الإصدار v2.1.139+)

يُشغَّل كل خادم MCP من نوع stdio مع تعيين `CLAUDE_PROJECT_DIR=<absolute path to repo root>` مسبقاً في بيئته — وهو نفس الأسلوب المستخدم في الـ hooks. يمكن لملفات `.mcp.json` الخاصة بالمشروع والإضافات (Plugins) الإشارة إلى `${CLAUDE_PROJECT_DIR}` في قيم `command` و`args` و`env`، ويتم الاستبدال قبل `execve()`:

```json
{
  "mcpServers": {
    "repo-tools": {
      "type": "stdio",
      "command": "node",
      "args": ["${CLAUDE_PROJECT_DIR:-.}/.claude/mcp/repo-tools.js"],
      "env": {
        "REPO_ROOT": "${CLAUDE_PROJECT_DIR:-.}"
      }
    }
  }
}
```

> **ملاحظة**: في إعدادات المشروع والمحلية وإعدادات المستخدم، اكتب `${CLAUDE_PROJECT_DIR:-.}` مع قيمة افتراضية: فالمتغير يُعيَّن في بيئة الخادم، وليس في بيئة Claude Code نفسه. فقط إعدادات MCP الخاصة بالإضافات تستبدل `${CLAUDE_PROJECT_DIR}` مباشرة.

استخدم هذا الخيار عندما يحتاج خادم stdio إلى قراءة ملفات نسبةً إلى جذر المشروع بغض النظر عن المكان الذي تم تشغيل Claude Code منه.

كما تتلقى خوادم stdio MCP المتغير `CLAUDE_CODE_SESSION_ID` (مطابقاً للقيمة الممررة إلى الـ hooks وBash)، بما في ذلك عند استئناف الجلسة باستخدام `--resume` (الإصدار v2.1.163+).

### نقل SSE (مهمل)

تم إهمال نقل Server-Sent Events لصالح `http` لكنه لا يزال مدعوماً:

```bash
claude mcp add --transport sse legacy-server https://example.com/sse
```

### نقل WebSocket (`ws`)

تحافظ خوادم WebSocket على اتصال ثنائي الاتجاه مستمر، مما يناسب خوادم MCP البعيدة التي تدفع الأحداث إلى Claude دون طلب مسبق. استخدم HTTP بدلاً منه عندما يكتفي خادمك بالرد على الطلبات، لأن HTTP يدعم OAuth وراية `claude mcp add --transport`، بينما لا يدعم WebSocket أياً منهما.

نظراً لأن `--transport` لا يقبل `ws`، قم بتهيئته في `.mcp.json` أو عبر `claude mcp add-json`:

```json
{
  "type": "ws",
  "url": "wss://mcp.example.com/socket",
  "headers": {
    "Authorization": "Bearer YOUR_TOKEN"
  }
}
```

يقبل الإدخال `type: "ws"` نفس الحقول `url` و`headers` و`headersHelper` و`timeout` و`alwaysLoad` مثل `http`. وتكون المصادقة **عبر الترويسات فقط** — لا يوجد تدفق OAuth لخوادم WebSocket.

> **ملاحظة**: منذ الإصدار v2.1.285، يعرض الأمر `claude mcp list` خوادم WebSocket (`ws`) مع عنوان URL وحالتها الصحية (كانت الإصدارات الأقدم تستثنيها). يمكنك أيضاً فحصها باستخدام `claude mcp get <name>` أو لوحة `/mcp`.

كما في HTTP وSSE، تستخدم اتصالات WebSocket نافذة خمول مدتها 5 دقائق؛ بينما لا يملك stdio وWebSocket مؤقتاً لكل طلب. وجود إدخال `url` بدون `type` يُعد خطأً يذكر `"http"` و`"sse"` و`"ws"` كقيم صالحة.

### مجلدات عمل الجلسة (roots/list)

يمكن لخوادم MCP اكتشاف مجلدات عمل الجلسة: حيث يتم إرجاع مجلد التشغيل بالإضافة إلى جميع إدخالات `--add-dir`/`additionalDirectories` عبر طلب MCP `roots/list`، ويتم إرسال إشعار `notifications/roots/list_changed` كلما تغيرت المجموعة (v2.1.203). كما أصبحت مهلة الخمول تنطبق الآن على خوادم stdio (30 دقيقة)، مع عمل `timeout` الخاص بكل خادم كحد أدنى للخمول (v2.1.203).

### ملاحظة خاصة بنظام Windows

على نظام Windows الأصلي (وليس WSL)، استخدم `cmd /c` لأوامر npx:

```bash
claude mcp add --transport stdio my-server -- cmd /c npx -y @some/package
```

### مصادقة OAuth 2.0

يدعم Claude Code بروتوكول OAuth 2.0 لخوادم MCP التي تتطلبه. وعند الاتصال بخادم يفعّل OAuth، يتولى Claude Code تدفق المصادقة بالكامل:

```bash
# Connect to an OAuth-enabled MCP server (interactive flow)
claude mcp add --transport http my-service https://my-service.example.com/mcp

# Pre-configure OAuth credentials for non-interactive setup
claude mcp add --transport http my-service https://my-service.example.com/mcp \
  --client-id "your-client-id" \
  --client-secret "your-client-secret" \
  --callback-port 8080
```

| الميزة | الوصف |
|--------|-------|
| **OAuth التفاعلي** | استخدم `/mcp` لتشغيل تدفق OAuth عبر المتصفح |
| **عملاء OAuth مسبقو التهيئة** | عملاء OAuth مدمجون لخدمات شائعة مثل Notion وStripe وغيرها (v2.1.30+) |
| **بيانات اعتماد مسبقة التهيئة** | رايات `--client-id` و`--client-secret` و`--callback-port` للإعداد الآلي |
| **تخزين الرموز (Tokens)** | تُخزَّن الرموز بأمان في سلسلة مفاتيح النظام (Keychain) |
| **المصادقة التصاعدية (Step-up auth)** | يدعم المصادقة التصاعدية للعمليات ذات الصلاحيات العالية |
| **تخزين بيانات الاكتشاف مؤقتاً** | تُخزَّن بيانات اكتشاف OAuth مؤقتاً لتسريع إعادة الاتصال |
| **تجاوز البيانات الوصفية** | `oauth.authServerMetadataUrl` في `.mcp.json` لتجاوز اكتشاف بيانات OAuth الافتراضي |

#### تجاوز اكتشاف بيانات OAuth الوصفية

إذا أرجع خادم MCP الخاص بك أخطاءً على نقطة نهاية بيانات OAuth القياسية (`/.well-known/oauth-authorization-server`) ولكنه يوفّر نقطة نهاية OIDC عاملة، يمكنك توجيه Claude Code لجلب بيانات OAuth من عنوان URL محدد. عيّن `authServerMetadataUrl` داخل كائن `oauth` في إعدادات الخادم:

```json
{
  "mcpServers": {
    "my-server": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "oauth": {
        "authServerMetadataUrl": "https://auth.example.com/.well-known/openid-configuration"
      }
    }
  }
}
```

يجب أن يستخدم عنوان URL البروتوكول `https://`. يتطلب هذا الخيار Claude Code الإصدار v2.1.64 أو أحدث.

#### إشعار المصادقة عند بدء التشغيل وتحديث الترويسات الديناميكية (v2.1.193)

- **إشعار المصادقة عند بدء التشغيل (v2.1.193+)**: عند بدء التشغيل، يعرض Claude Code إشعاراً يسرد أي خوادم MCP لا تزال بحاجة إلى مصادقة، حتى لا يظل الخادم الذي يحتاج إلى تسجيل دخول متوقفاً بصمت.
- **التحديث التلقائي لـ `headersHelper` (v2.1.193+)**: إذا قدّمت مصادقة مخصصة عبر `headersHelper`، يُعاد استدعاء المساعد تلقائياً عندما يرجع الخادم HTTP 401 أو 403. تتحدّث بيانات الاعتماد فوراً دون الحاجة لإعادة اتصال يدوية. راجع [استخدام الترويسات الديناميكية للمصادقة المخصصة](https://code.claude.com/docs/en/mcp).
- **OAuth خلف وكيل مصادقة (v2.1.299+)**: مرّر ترويسة الوكيل الخاصة باستخدام `--header` أو `headers` أو `headersHelper`، وأبقِ `Authorization` خارج تلك الترويسات، وسجّل الدخول باستخدام `claude mcp login <name>`. تُستخدم ترويسة `Authorization` المهيّأة كبيان اعتماد دون الرجوع إلى OAuth.

> **تحذير** (v2.1.238): يتطلب `headersHelper` في ملف `.mcp.json` الخاص بالمشروع، وخوادم MCP المضمنة في ملفات وكلاء المشروع أو `--add-dir`، أن يكون قد تم قبول حوار الثقة (trust dialog) لذلك المجلد — بما في ذلك تحت `claude -p`. كما تعمل هذه المساعدات **بدون متغيرات بيئة بيانات الاعتماد الموروثة**؛ بينما تعمل المساعدات على مستوى المستخدم أو الإدارة أو claude.ai من مجلد إعدادات Claude بدلاً من ذلك. سيتوقف إعداد المشروع الذي اعتمد على بيانات اعتماد موروثة أو على التشغيل غير الموثوق عن العمل حتى تقبل حوار الثقة وتوفّر بيانات الاعتماد بطريقة أخرى.

### موصلات Claude.ai MCP

تتوفر خوادم MCP المهيّأة في حسابك على Claude.ai تلقائياً في Claude Code. وهذا يعني أن أي اتصالات MCP تقوم بإعدادها عبر واجهة الويب الخاصة بـ Claude.ai ستكون متاحة دون إعداد إضافي.

كما تتوفر موصلات Claude.ai MCP في وضع `--print` (v2.1.83+)، مما يتيح الاستخدام غير التفاعلي والبرمجي.

> **ملاحظة بدء التشغيل (v2.1.117+):** الاتصال المتزامن هو الوضع الافتراضي عند تهيئة كل من خوادم MCP المحلية وخوادم claude.ai (كان متسلسلاً سابقاً)، مما يقلل زمن بدء التشغيل عند استخدام عدة خوادم.

لتعطيل خوادم Claude.ai MCP في Claude Code، عيّن متغير البيئة `ENABLE_CLAUDEAI_MCP_SERVERS` إلى `false`:

```bash
ENABLE_CLAUDEAI_MCP_SERVERS=false claude
```

> **ملاحظة:** هذه الميزة متاحة فقط للمستخدمين المسجلين بحسابات Claude.ai.

## عملية إعداد MCP

```mermaid
sequenceDiagram
    participant User
    participant Claude as Claude Code
    participant Config as Config File
    participant Service as External Service

    User->>Claude: Type /mcp
    Claude->>Claude: List available MCP servers
    Claude->>User: Show options
    User->>Claude: Select GitHub MCP
    Claude->>Config: Update configuration
    Config->>Claude: Activate connection
    Claude->>Service: Test connection
    Service-->>Claude: Authentication successful
    Claude->>User: ✅ MCP connected!
```

### أمر `/mcp`

اكتب `/mcp` داخل جلسة لعرض الخوادم المتصلة، وتشغيل تدفقات OAuth، وفحص حالة الاتصال.

- منذ **v2.1.121**، يعيد MCP محاولة الاتصال الأولي حتى 3 مرات عند حدوث أخطاء عابرة.
- منذ **v2.1.128**، يعرض `/mcp` **عدد الأدوات** لكل خادم متصل ويميّز بصرياً الخوادم التي تبلغ عن **0 أدوات** لتبرز الخوادم سيئة التهيئة بنظرة واحدة.

## البحث عن أدوات MCP (Tool Search)

ميزة البحث عن الأدوات مفعّلة افتراضياً: يتم تأجيل تحميل أدوات MCP واكتشافها عند الطلب، حتى لا تملأ تعريفاتها سياق النموذج. ومنذ الإصدار v2.1.304، تبقى مفعّلة أيضاً خلف بوابة `ANTHROPIC_BASE_URL` مخصصة، والتي يجب أن تمرّر حقول الأداة `defer_loading` وكتل `tool_reference`؛ وبدءاً من v2.1.305 يعيد Claude Code محاولة الطلب الذي ترفضه البوابة برمز 400 أو 422 بدون البحث عن الأدوات. عيّن `ENABLE_TOOL_SEARCH=false` لتحميل كل أداة مسبقاً وتخطي تلك الطلبات المرفوضة. قبل v2.1.304، كان البحث عن الأدوات معطلاً خلف البوابة ما لم يكن `ENABLE_TOOL_SEARCH` مضبوطاً على `true` أو `auto` أو `auto:N`.

| الإعداد | القيمة | الوصف |
|---------|--------|-------|
| `ENABLE_TOOL_SEARCH` | (غير معيّن — افتراضي) | تأجيل جميع أدوات MCP وتحميلها عند الطلب |
| `ENABLE_TOOL_SEARCH` | `auto` | وضع العتبة: تُحمَّل الأدوات مسبقاً حتى تصل تعريفاتها إلى 10% من نافذة السياق، ثم يُؤجَّل الباقي |
| `ENABLE_TOOL_SEARCH` | `auto:<N>` | وضع العتبة بنسبة مئوية مخصصة (0-100) — مثلاً `auto:5` لنسبة 5% |
| `ENABLE_TOOL_SEARCH` | `true` | تأجيل جميع أدوات MCP |
| `ENABLE_TOOL_SEARCH` | `false` | معطّل؛ إرسال جميع أوصاف الأدوات بالكامل |

> **ملاحظة:** يتطلب البحث عن الأدوات نموذجاً يدعم كتل `tool_reference`: Claude Opus 4 وClaude Sonnet 4 وClaude Haiku 4.5 والنماذج الأحدث (Opus 4.5 وSonnet 4.5 وHaiku 4.5 والأحدث على Google Cloud's Agent Platform).

### تجاوز البحث عن الأدوات لكل خادم (v2.1.121+)

إذا كانت أدوات خادم MCP معين مطلوبة في كل دورة (turn)، ضع علامة `"alwaysLoad": true` في إعداداته لتخطي تأجيل البحث عن الأدوات وإبقاء أدواته متاحة دائماً:

```json
{
  "mcpServers": {
    "always-on-tool": {
      "command": "node",
      "args": ["./tools/always.js"],
      "alwaysLoad": true
    }
  }
}
```

استخدم هذا بحذر — فكل أداة محمّلة دائماً تستهلك سياقاً كان يمكن استخدامه في البحث عن الأدوات لإظهار أداة أكثر صلة.

لإبقاء جميع أدوات الخادم خلف البحث عن الأدوات، عيّن `"alwaysLoad": false` في إدخال ذلك الخادم (v2.1.287+). يشمل ذلك الأدوات التي وضع مؤلف الخادم علامة لتحميلها مسبقاً؛ وإذا تركت `alwaysLoad` غير محدد، فستُحمَّل تلك الأدوات المعلمة مسبقاً. يضع مؤلفو الخوادم علامة على أداة فردية بتعيين `"anthropic/alwaysLoad"` في كائن `_meta` الخاص بتلك الأداة، ويمكن لإعداد `alwaysLoad` على مستوى الخادم في تهيئتك تجاوزه.

لمؤلفي الخوادم: ميّزوا الأدوات الآمنة للاستدعاء مرتين بالتعليق التوضيحي `idempotentHint` أو `readOnlyHint` في إدخال `tools/list` الخاص بها. فمنذ الإصدار v2.1.307، يكرر Claude Code الاستدعاء الذي كان معلقاً عند إغلاق اتصال HTTP أو موصل claude.ai فقط لتلك الأدوات؛ بينما تفشل الاستدعاءات الأخرى برسالة `connection closed before the tool call was answered`.

## تحديثات الأدوات الديناميكية

يدعم Claude Code إشعارات MCP `list_changed`. عندما يضيف خادم MCP أدواته المتاحة أو يزيلها أو يعدّلها ديناميكياً، يتلقى Claude Code التحديث ويضبط قائمة أدواته تلقائياً — دون الحاجة لإعادة الاتصال أو إعادة التشغيل.

## تطبيقات MCP (MCP Apps)

تُعد MCP Apps أول امتداد رسمي لبروتوكول MCP، حيث تمكّن استدعاءات أدوات MCP من إرجاع مكونات واجهة مستخدم تفاعلية تُعرض مباشرة في واجهة المحادثة. فبدلاً من الردود النصية العادية، يمكن لخوادم MCP تقديم لوحات تحكم غنية، ونماذج إدخال، ومخططات بيانات، وسير عمل متعدد الخطوات — تُعرض جميعها مضمنةً دون مغادرة المحادثة.

## استيضاح MCP (MCP Elicitation)

يمكن لخوادم MCP طلب مدخلات مهيكلة من المستخدم عبر مربعات حوار تفاعلية (v2.1.49+). يتيح ذلك لخادم MCP طلب معلومات إضافية في منتصف سير العمل — مثلاً طلب تأكيد، أو الاختيار من قائمة خيارات، أو ملء حقول مطلوبة — مما يضيف تفاعلية أكبر لتفاعلات خادم MCP.

إذا رفض خادم مبني على Java MCP SDK 0.17.0 أو أقدم الاتصال برسالة "rejected Claude Code's elicitation capability"، فقم بترقيته إلى Java MCP SDK 0.17.1+ أو أضف `"bareElicitationCapability": true` إلى إدخاله (stdio و`sse` و`http` و`ws`؛ v2.1.281+)، مما يقصره على الاستيضاح بنمط النماذج (form-mode).

## حد وصف الأداة والتعليمات

يقتطع Claude Code وصف كل أداة MCP وتعليمات كل خادم لمنع الخوادم المطوّلة من تضخيم السياق. الحدود الافتراضية هي **4,096 حرفاً** لتعليمات الخادم ولأوصاف الأدوات التي تُحمَّل مسبقاً (v2.1.296؛ وكانت 2,048 من v2.1.84 حتى ذلك الحين)، و**16,384 حرفاً** للأوصاف التي يحمّلها Claude عبر البحث عن الأدوات (v2.1.295). منذ v2.1.280، يتجاوز المتغير `CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH` هذه الحدود: الرقم الذي تعيّنه يستبدل **كلا** الحدين (`8192` يرفع الحد الأقصر ويخفض الحد الأطول). ومنذ v2.1.299، تصل الأوصاف والتعليمات من خوادم MCP من الطرف الأول لـ Anthropic على `api.anthropic.com` إلى Claude بالكامل. ضع التفاصيل الحرجة قرب بداية الوصف.

## موجّهات MCP كأوامر Slash

يمكن لخوادم MCP كشف موجّهات (prompts) تظهر كأوامر slash في Claude Code. يمكن الوصول إلى الموجّهات باستخدام اصطلاح التسمية التالي:

```
/mcp__<server>__<prompt>
```

على سبيل المثال، إذا كشف خادم باسم `github` عن موجّه يسمى `review`، يمكنك استدعاؤه كـ `/mcp__github__review`.

## إزالة تكرار الخوادم

عند تعريف نفس خادم MCP في نطاقات متعددة (local، project، user)، تكون الأولوية للإعداد المحلي (local). يتيح لك ذلك تجاوز إعدادات MCP على مستوى المشروع أو المستخدم بتخصيصات محلية دون تعارضات.

## إصلاحات دورة الحياة الأخيرة (v2.1.136)

تم إصلاح خطأين طويلي الأمد في دورة حياة MCP في الإصدار v2.1.136 — ويستحقان الترقية إذا كنت تشغّل إعدادات متعددة الخوادم:

- **بقاء خوادم MCP عبر `/clear`**: الخوادم المهيّأة عبر `.mcp.json` أو الإضافات أو موصلات claude.ai لم تعد تختفي بعد `/clear` في VS Code أو JetBrains أو Agent SDK. كانت الإصدارات السابقة تسقطها بصمت وتطلب إعادة تشغيل.
- **إصلاح التحديث المتزامن لرموز OAuth**: لم تعد الإعدادات متعددة الخوادم لـ OAuth تفقد رموز التحديث عندما تتسابق عدة خوادم للتحديث في وقت واحد. يقضي هذا على نمط "إعادة المصادقة كل صباح" الذي كان يؤثر على الإعدادات ذات خوادم MCP المتعددة المحمية بـ OAuth.

## موارد MCP عبر إشارات @

يمكنك الإشارة إلى موارد MCP مباشرة في موجّهاتك باستخدام صيغة الإشارة `@`:

```
@server-name:protocol://resource/path
```

على سبيل المثال، للإشارة إلى مورد قاعدة بيانات محدد:

```
@database:postgres://mydb/users
```

يتيح ذلك لـ Claude جلب محتوى مورد MCP وتضمينه مباشرة كجزء من سياق المحادثة.

## نطاقات MCP (Scopes)

يمكن تخزين إعدادات MCP في نطاقات مختلفة بمستويات متفاوتة من المشاركة:

| النطاق | الراية | الموقع | الوصف | المشاركة مع | يتطلب موافقة |
|--------|--------|--------|-------|-------------|--------------|
| **محلي (Local)** (افتراضي) | `--scope local` | `~/.claude.json` (تحت مسار المشروع) | خاص بالمستخدم الحالي والمشروع الحالي فقط (كان يسمى `project` في الإصدارات الأقدم) | أنت فقط | لا |
| **مشروع (Project)** | `--scope project` | `.mcp.json` | محفوظ في مستودع git | أعضاء الفريق | نعم (أول استخدام) |
| **مستخدم (User)** | `--scope user` | `~/.claude.json` | متاح عبر جميع المشاريع (كان يسمى `global` في الإصدارات الأقدم) | أنت فقط | لا |

اختر نطاقاً عند إضافة خادم باستخدام `--scope` (الصيغة المختصرة `-s`). وإذا حذفتها يستخدم Claude Code النطاق `local`:

```bash
# Project scope — writes to .mcp.json so the team shares it
claude mcp add --scope project --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"

# User scope — available in every project
claude mcp add --scope user --transport stdio memory -- npx @modelcontextprotocol/server-memory
```

### استخدام نطاق المشروع

خزّن إعدادات MCP الخاصة بالمشروع في `.mcp.json`:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    }
  }
}
```

سيرى أعضاء الفريق رسالة موافقة عند أول استخدام لـ MCP المشروع. وفي مساحة عمل غير موثوقة، لا يتم تشغيل الخوادم التي وافق عليها المستودع ذاتياً عبر ملف `.claude/settings.json` الملتزم تلقائياً بواسطة `claude mcp list`/`get` — بل تظهر بحالة `⏸ Pending approval` حتى تقبل حوار الثقة، ويتم تجاهل `enableAllProjectMcpServers` في المجلد غير الموثوق (v2.1.196).

## إدارة إعدادات MCP

### إضافة خوادم MCP

```bash
# Add HTTP-based server
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"

# Add local stdio server
claude mcp add --transport stdio database -- npx @company/db-server

# List all MCP servers
claude mcp list

# Get details on specific server
claude mcp get github

# Remove an MCP server
claude mcp remove github

# Reset project-specific approval choices
claude mcp reset-project-choices

# Authenticate an MCP server from the CLI (v2.1.186+)
claude mcp login github

# Sign out of an MCP server (v2.1.186+)
claude mcp logout github

# Import from Claude Desktop
claude mcp add-from-claude-desktop

# Add a server from a JSON blob (useful for scripted setup)
claude mcp add-json events-server '{"type":"stdio","command":"npx","args":["@modelcontextprotocol/server-events"]}'
```

> **ملاحظة**: في إعدادات JSON — `.mcp.json` أو `~/.claude.json` أو `claude mcp add-json` — يقبل حقل `type` القيمة `streamable-http` كاسم مستعار لـ `http`. تستخدم مواصفة MCP الاسم `streamable-http` لهذا النقل، لذا تعمل الإعدادات المنسوخة من توثيق الخادم نفسه دون تعديل.

منذ الإصدار v2.1.238، يعرض `claude mcp list` و`claude mcp get` الخوادم المعطّلة كـ `⊘ Disabled` دون الاتصال بها لفحص الحالة الصحية. ويظهر الخادم الذي ترفضه إحدى سياسات مؤسستك كـ `✘ Blocked by enterprise managed policy` في كلا الأمرين؛ بينما يُخفى الخادم المُصفّى بواسطة قائمة سماح أو رفض أو قيود MCP مدارة أخرى بدلاً من إدراجه.

يُعدّ `claude mcp login <name>` و`claude mcp logout <name>` المكافئ غير التفاعلي لتدفق OAuth في قائمة `/mcp` — للمصادقة أو تسجيل الخروج دون فتحها. أضف `--no-browser` إلى `login` لإكمال OAuth عبر SSH أو في جلسة بدون واجهة (headless) حيث يعيد توجيه التدفق عبر stdin. يحذف `claude mcp remove` رموز OAuth المخزنة ولكنه لا يلغيها؛ لإلغائها حيث يدعم خادم التفويض ذلك، شغّل `claude mcp logout <name>` قبل `claude mcp remove <name>`.

## جدول خوادم MCP المتاحة

| خادم MCP | الغرض | الأدوات الشائعة | المصادقة | فوري (Real-time) |
|----------|-------|----------------|----------|------------------|
| **Filesystem** | عمليات الملفات | read, write, delete | أذونات نظام التشغيل | ✅ نعم |
| **GitHub** | إدارة المستودعات | list_prs, create_issue, push | OAuth | ✅ نعم |
| **Slack** | تواصل الفريق | send_message, list_channels | Token | ✅ نعم |
| **Database** | استعلامات SQL | query, insert, update | بيانات اعتماد | ✅ نعم |
| **Google Docs** | الوصول للمستندات | read, write, share | OAuth | ✅ نعم |
| **Asana** | إدارة المشاريع | create_task, update_status | API Key | ✅ نعم |
| **Stripe** | بيانات المدفوعات | list_charges, create_invoice | API Key | ✅ نعم |
| **Memory** | ذاكرة دائمة | store, retrieve, delete | محلي | ❌ لا |

## أمثلة عملية

### المثال 1: تهيئة GitHub MCP

**الملف:** `.mcp.json` (جذر المشروع)

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    }
  }
}
```

**أدوات GitHub MCP المتاحة:**

#### إدارة طلبات السحب (Pull Requests)
- `list_prs` - عرض جميع طلبات السحب في المستودع
- `get_pr` - جلب تفاصيل طلب السحب بما في ذلك الفروقات (diff)
- `create_pr` - إنشاء طلب سحب جديد
- `update_pr` - تحديث وصف/عنوان طلب السحب
- `merge_pr` - دمج طلب السحب في الفرع الرئيسي
- `review_pr` - إضافة تعليقات المراجعة

**مثال على طلب:**
```
/mcp__github__get_pr 456

# Returns:
Title: Add dark mode support
Author: @alice
Description: Implements dark theme using CSS variables
Status: OPEN
Reviewers: @bob, @charlie
```

#### إدارة المشكلات (Issues)
- `list_issues` - عرض جميع المشكلات
- `get_issue` - جلب تفاصيل المشكلة
- `create_issue` - إنشاء مشكلة جديدة
- `close_issue` - إغلاق مشكلة
- `add_comment` - إضافة تعليق على مشكلة

#### معلومات المستودع
- `get_repo_info` - تفاصيل المستودع
- `list_files` - بنية شجرة الملفات
- `get_file_content` - قراءة محتوى الملف
- `search_code` - البحث عبر قاعدة الكود

#### عمليات الالتزام (Commits)
- `list_commits` - سجل الالتزامات
- `get_commit` - تفاصيل التزام محدد
- `create_commit` - إنشاء التزام جديد

**الإعداد**:
```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="your_github_token"
# Or use the CLI to add directly:
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

### توسيع متغيرات البيئة في الإعدادات

تدعم إعدادات MCP توسيع متغيرات البيئة مع قيم افتراضية احتياطية. تعمل صيغة `${VAR}` و`${VAR:-default}` في الحقول التالية: `command` و`args` و`env` و`url` و`headers`.

```json
{
  "mcpServers": {
    "api-server": {
      "type": "http",
      "url": "${API_BASE_URL:-https://api.example.com}/mcp",
      "headers": {
        "Authorization": "Bearer ${API_KEY}",
        "X-Custom-Header": "${CUSTOM_HEADER:-default-value}"
      }
    },
    "local-server": {
      "command": "${MCP_BIN_PATH:-npx}",
      "args": ["${MCP_PACKAGE:-@company/mcp-server}"],
      "env": {
        "DB_URL": "${DATABASE_URL:-postgresql://localhost/dev}"
      }
    }
  }
}
```

يتم توسيع المتغيرات في وقت التشغيل:
- `${VAR}` - يستخدم متغير البيئة؛ وإذا لم يكن معيّناً (وليس له قيمة افتراضية)، يظل الخادم يُحمَّل بالنص الحرفي `${VAR}`، ويحذر `claude mcp list` و`/mcp` من المتغير المفقود
- `${VAR:-default}` - يستخدم متغير البيئة، ويعود إلى القيمة الافتراضية إذا لم يكن معيّناً. المتغير المعيّن إلى سلسلة فارغة يُحسب كمعيّن ويُوسَّع إلى قيمة فارغة (مثلاً يصبح `url` هو `/mcp`)؛ ألغِ تعيينه للحصول على القيمة الافتراضية

### المثال 2: إعداد Database MCP

**الإعداد:**

```json
{
  "mcpServers": {
    "database": {
      "command": "npx",
      "args": ["-y", "@bytebase/dbhub", "--dsn", "${DATABASE_URL}"]
    }
  }
}
```

**مثال الاستخدام:**

```markdown
User: Fetch all users with more than 10 orders

Claude: I'll query your database to find that information.

# Using MCP database tool:
SELECT u.*, COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id
HAVING COUNT(o.id) > 10
ORDER BY order_count DESC;

# Results:
- Alice: 15 orders
- Bob: 12 orders
- Charlie: 11 orders
```

**الإعداد**:
```bash
export DATABASE_URL="postgresql://user:pass@localhost/mydb"
claude mcp add --transport stdio database -- npx -y @bytebase/dbhub \
  --dsn "$DATABASE_URL"
```

> **تحذير**: يمنح هذا الإعداد Claude صلاحية الكتابة. أداة `execute_sql` في DBHub تشغّل أي SQL تتلقاه، بما في ذلك `UPDATE` و`DELETE` و`DROP`، ما لم تفعّل وضع القراءة فقط. استخدم قاعدة بيانات محلية أو تجريبية، ولا تستخدم الإنتاج أبداً.

**إعداد القراءة فقط (موصى به):**

أنشئ مستخدم قاعدة بيانات يمكنه تشغيل `SELECT` فقط (مثال PostgreSQL):

```sql
CREATE ROLE claude_readonly LOGIN PASSWORD 'change-me';
GRANT CONNECT ON DATABASE mydb TO claude_readonly;
GRANT USAGE ON SCHEMA public TO claude_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO claude_readonly;
```

فعّل وضع القراءة فقط في ملف `dbhub.toml`. لم تعد الراية القديمة `--readonly` تعمل. يملأ DBHub قيمة `${DATABASE_URL}` من بيئتك، لذا لا تُوضع أي بيانات اعتماد في الملف:

```toml
[[sources]]
id = "default"
dsn = "${DATABASE_URL}"

[[tools]]
name = "execute_sql"
source = "default"
readonly = true
```

ثم وجّه DBHub إلى الملف بدلاً من تمرير `--dsn`. أزل خادم `database` بصلاحية الكتابة الذي أضفته أعلاه أولاً، لأن Claude Code لن يضيف خادماً ثانياً بنفس الاسم:

```bash
# Replace the write-access server added above
claude mcp remove database
export DATABASE_URL="postgresql://claude_readonly:change-me@localhost/mydb"
claude mcp add --transport stdio database -- npx -y @bytebase/dbhub \
  --config "$PWD/dbhub.toml"
```

يقوم وضع القراءة فقط بتصفية نص SQL وقد شهد ثغرات تجاوز في الماضي (تم إصلاحها في DBHub 0.22.6)، لذا فإن المستخدم المقتصر على `SELECT` هو ما يحمي بياناتك فعلياً. راجع [وضع القراءة فقط في DBHub](https://dbhub.ai/tools/execute-sql#read-only-mode).

### المثال 3: سير عمل متعدد MCP

**السيناريو: توليد التقرير اليومي**

```markdown
# Daily Report Workflow using Multiple MCPs

## Setup
1. GitHub MCP - fetch PR metrics
2. Database MCP - query sales data
3. Slack MCP - post report
4. Filesystem MCP - save report

## Workflow

### Step 1: Fetch GitHub Data
/mcp__github__list_prs completed:true last:7days

Output:
- Total PRs: 42
- Average merge time: 2.3 hours
- Review turnaround: 1.1 hours

### Step 2: Query Database
SELECT COUNT(*) as sales, SUM(amount) as revenue
FROM orders
WHERE created_at > NOW() - INTERVAL '1 day'

Output:
- Sales: 247
- Revenue: $12,450

### Step 3: Generate Report
Combine data into HTML report

### Step 4: Save to Filesystem
Write report.html to /reports/

### Step 5: Post to Slack
Send summary to #daily-reports channel

Final Output:
✅ Report generated and posted
📊 47 PRs merged this week
💰 $12,450 in daily sales
```

**الإعداد**:
```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="your_github_token"
export DATABASE_URL="postgresql://user:pass@localhost/mydb"
export SLACK_BOT_TOKEN="your_slack_bot_token"
export SLACK_TEAM_ID="your_slack_team_id"
# Add each MCP server via the CLI or configure them in .mcp.json
```

### المثال 4: عمليات Filesystem MCP

**الإعداد:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-filesystem", "/home/user/projects"]
    }
  }
}
```

**العمليات المتاحة:**

| العملية | الأمر | الغرض |
|---------|-------|-------|
| سرد الملفات | `ls ~/projects` | عرض محتويات المجلد |
| قراءة ملف | `cat src/main.ts` | قراءة محتوى الملف |
| كتابة ملف | `create docs/api.md` | إنشاء ملف جديد |
| تعديل ملف | `edit src/app.ts` | تعديل ملف |
| بحث | `grep "async function"` | البحث داخل الملفات |
| حذف | `rm old-file.js` | حذف ملف |

**الإعداد**:
```bash
# Use the CLI to add directly:
claude mcp add --transport stdio filesystem -- npx @modelcontextprotocol/server-filesystem /home/user/projects
```

## MCP مقابل الذاكرة: مصفوفة القرار

```mermaid
graph TD
    A["Need external data?"]
    A -->|No| B["Use Memory"]
    A -->|Yes| C["Does it change frequently?"]
    C -->|No/Rarely| B
    C -->|Yes/Often| D["Use MCP"]

    B -->|Stores| E["Preferences<br/>Context<br/>History"]
    D -->|Accesses| F["Live APIs<br/>Databases<br/>Services"]

    style A fill:#fff3e0,stroke:#333,color:#333
    style B fill:#e1f5fe,stroke:#333,color:#333
    style C fill:#fff3e0,stroke:#333,color:#333
    style D fill:#f3e5f5,stroke:#333,color:#333
    style E fill:#e8f5e9,stroke:#333,color:#333
    style F fill:#e8f5e9,stroke:#333,color:#333
```

## نمط الطلب/الاستجابة

```mermaid
sequenceDiagram
    participant App as Claude
    participant MCP as MCP Server
    participant DB as Database

    App->>MCP: Request: "SELECT * FROM users WHERE id=1"
    MCP->>DB: Execute query
    DB-->>MCP: Result set
    MCP-->>App: Return parsed data
    App->>App: Process result
    App->>App: Continue task

    Note over MCP,DB: Real-time access<br/>No caching
```

## متغيرات البيئة

خزّن بيانات الاعتماد الحساسة في متغيرات البيئة:

```bash
# ~/.bashrc or ~/.zshrc
export GITHUB_PERSONAL_ACCESS_TOKEN="ghp_xxxxxxxxxxxxx"
export DATABASE_URL="postgresql://user:pass@localhost/mydb"
export SLACK_BOT_TOKEN="your-slack-bot-token"
export SLACK_TEAM_ID="T0000000000"
```

ثم أشر إليها في إعدادات MCP:

```json
{
  "env": {
    "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_PERSONAL_ACCESS_TOKEN}"
  }
}
```

## Claude كخادم MCP (`claude mcp serve`)

يمكن لـ Claude Code نفسه أن يعمل كخادم MCP لتطبيقات أخرى. يتيح ذلك للأدوات الخارجية والمحررات وأنظمة الأتمتة الاستفادة من قدرات Claude عبر بروتوكول MCP القياسي.

```bash
# Start Claude Code as an MCP server on stdio
claude mcp serve
```

يمكن للتطبيقات الأخرى بعد ذلك الاتصال بهذا الخادم كما تتصل بأي خادم MCP قائم على stdio. على سبيل المثال، لإضافة Claude Code كخادم MCP في نسخة أخرى من Claude Code:

```bash
claude mcp add --transport stdio claude-agent -- claude mcp serve
```

يُعدّ هذا مفيداً لبناء سير عمل متعدد الوكلاء حيث تنسّق نسخة من Claude نسخة أخرى.

## إعدادات MCP المدارة (للمؤسسات)

في بيئات المؤسسات، يفرض مسؤولو تقنية المعلومات سياسة خوادم MCP عبر آليتين منفصلتين: ملف `managed-mcp.json` الذي ينشر مجموعة ثابتة من الخوادم بتحكم حصري، ومفاتيح الإعدادات `allowedMcpServers` / `deniedMcpServers` التي تصفي الخوادم المهيّأة المسموح بتحميلها.

**الموقع:**
- macOS: `/Library/Application Support/ClaudeCode/managed-mcp.json`
- Linux وWSL: `/etc/claude-code/managed-mcp.json`
- Windows: `C:\Program Files\ClaudeCode\managed-mcp.json`

يستخدم `managed-mcp.json` نفس تنسيق `.mcp.json` الخاص بالمشروع — خريطة `mcpServers` في المستوى الأعلى. وهو ينشر الخوادم ولا يصفيها:

```json
{
  "mcpServers": {
    "example-remote": {
      "type": "http",
      "url": "https://mcp.example.com/mcp"
    },
    "company-internal": {
      "type": "stdio",
      "command": "/usr/local/bin/company-mcp-server",
      "args": ["--config", "/etc/company/mcp-config.json"]
    }
  }
}
```

يمكن لأي مستخدم على الجهاز قراءة هذا الملف، لذا لا تضع بيانات اعتماد في كتلة `env` أبداً. استخدم توسيع `${VAR}` أو OAuth أو `headersHelper` بدلاً من ذلك.

> **ملاحظة (v2.1.305):** لا تحتاج الخوادم في `managed-mcp.json` إلى إدخال في `allowedMcpServers`. تفحص قائمة السماح الخادم المدار فقط عندما يستخدم توسيع `${VAR}` خارج `env`؛ قبل v2.1.305 كانت تفحص أيضاً الخوادم التي تستخدم `${VAR}` في `env` فقط. إذا كنت تعتمد على `allowedMcpServers` لإبقاء مثل هذا الخادم معطلاً، فسيتم تحميله الآن عند الترقية دون مطالبة؛ أضف إدخال `deniedMcpServers` له بدلاً من ذلك.

**التصفية: قوائم السماح وقوائم الرفض**

تُعد `allowedMcpServers` و`deniedMcpServers` و`allowAllClaudeAiMcps` **مفاتيح إعدادات، وليست حقولاً داخل `managed-mcp.json`**. ضعها في مصدر إعدادات مدار — إعدادات مدارة من الخادم، أو `managed-settings.json`، أو ملف تعريف MDM، أو السجل (registry) — لتكون قابلة للفرض:

- `allowedMcpServers` -- قائمة السماح بالخوادم المسموح بها. عيّن `allowManagedMcpServersOnly: true` إلى جانبها، في نفس المصدر المدار، وإلا ستندمج قوائم السماح من كل نطاق ويمكن للمستخدم توسيع قائمتك.
- `deniedMcpServers` -- قائمة الرفض بالخوادم المحظورة. تندمج من كل نطاق على أي حال.
- `allowAllClaudeAiMcps` -- يحمّل موصلات claude.ai السحابية جنباً إلى جنب مع `managed-mcp.json` منشور (v2.1.149+). يُقرأ فقط من مستويات السياسة التي يتحكم فيها المسؤول.

كل إدخال هو كائن بمفتاح **واحد**:

| المفتاح | يطابق |
|---------|-------|
| `serverUrl` | عنوان URL لخادم بعيد، مطابقاً تماماً أو مع أحرف البدل `*` |
| `serverCommand` | الأمر الدقيق والوسائط التي تشغّل خادم stdio، كمصفوفة — كل وسيط بالترتيب |
| `serverName` | التسمية المعينة من المستخدم. **مطابقة تامة فقط؛ لا يتم توسيع أحرف البدل** |

**مثال على التهيئة:**

```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://mcp.example.com/*" },
    { "serverCommand": ["/usr/local/bin/company-mcp-server", "--config", "/etc/company/mcp-config.json"] }
  ],
  "deniedMcpServers": [
    { "serverName": "untrusted-server" },
    { "serverUrl": "http://*" }
  ],
  "allowManagedMcpServersOnly": true
}
```

يتيح إعداد مدار ثالث، وهو `managedMcpServers` (v2.1.259+)، للمؤسسة توفير خوادم HTTP/SSE MCP لكل مستخدم. تستخدم الإدخالات نفس بنية `.mcp.json`؛ ويتم تخطي الإدخالات التي تحدد أمراً للتشغيل.

> **ملاحظة:** عندما يطابق خادم كلاً من `allowedMcpServers` و`deniedMcpServers`، تكون الأولوية لقاعدة الرفض.

## خوادم MCP المقدَّمة من الإضافات (Plugins)

يمكن للإضافات تضمين خوادم MCP الخاصة بها، مما يجعلها متاحة تلقائياً عند تثبيت الإضافة. يمكن تعريف خوادم MCP المقدَّمة من الإضافات بطريقتين:

1. **ملف `.mcp.json` مستقل** -- ضع ملف `.mcp.json` في المجلد الجذري للإضافة
2. **مضمّناً في `plugin.json`** -- عرّف خوادم MCP مباشرة داخل بيان الإضافة (manifest)

استخدم المتغير `${CLAUDE_PLUGIN_ROOT}` للإشارة إلى المسارات نسبةً إلى مجلد تثبيت الإضافة:

```json
{
  "mcpServers": {
    "plugin-tools": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/dist/mcp-server.js"],
      "env": {
        "CONFIG_PATH": "${CLAUDE_PLUGIN_ROOT}/config.json"
      }
    }
  }
}
```

## MCP على نطاق الوكيل الفرعي (Subagent)

يمكن تعريف خوادم MCP مضمنة داخل البيانات الوصفية للوكيل (frontmatter) باستخدام المفتاح `mcpServers:`، لحصرها في وكيل فرعي محدد بدلاً من المشروع بأكمله. يفيد هذا عندما يحتاج وكيل إلى الوصول لخادم MCP معين لا تحتاجه الوكلاء الأخرى في سير العمل.

```yaml
---
name: my-tool-agent
description: Uses my-tool for specialized operations
mcpServers:
  my-tool:
    type: http
    url: https://my-tool.example.com/mcp
---

You are an agent with access to my-tool for specialized operations.
```

تتوفر خوادم MCP على نطاق الوكيل الفرعي فقط داخل سياق تنفيذ ذلك الوكيل ولا تتم مشاركتها مع الوكيل الأب أو الوكلاء الشقيقة.

## حدود مخرجات MCP

يفرض Claude Code حدوداً على مخرجات أدوات MCP لمنع فيض السياق:

| الحد | العتبة | السلوك |
|------|--------|--------|
| **تحذير** | 10,000 رمز (token) | يُعرض تحذير بأن المخرجات كبيرة |
| **الحد الأقصى الافتراضي** | 25,000 رمز | تُحفظ المخرجات الأكبر في ملف، ويُوضع مسار الملف في المحادثة بدلاً منها |
| **الحفظ على القرص** | 50,000 حرف | تُحفظ نتائج الأدوات التي تتجاوز 50 ألف حرف على القرص |

يمكن تهيئة الحد الأقصى للمخرجات عبر متغير البيئة `MAX_MCP_OUTPUT_TOKENS`:

```bash
# Increase the max output to 50,000 tokens
export MAX_MCP_OUTPUT_TOKENS=50000
```

## النقل التلقائي للخلفية لاستدعاءات الأدوات طويلة الأمد (v2.1.212)

تنتقل استدعاءات أدوات MCP التي تستغرق أكثر من دقيقتين إلى الخلفية تلقائياً الآن، بحيث تبقى الجلسة قابلة للاستخدام بدلاً من التوقف بانتظار أداة بطيئة. العتبة قابلة للتهيئة، ويمكن ضبط السلوك أو تعطيله، عبر `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS`:

```bash
# Change the auto-background threshold to 5 minutes (300,000ms)
export CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS=300000
```

عيّنه إلى `0` لإيقاف النقل التلقائي للخلفية؛ كما يوقفه `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` جنباً إلى جنب مع الأوامر في الخلفية والوكلاء الفرعيين في الخلفية. لتحديد الحد الأقصى لمدة تشغيل الاستدعاء، أضف `timeout` لكل خادم بالمللي ثانية (حد زمني صارم) أو عيّن `MCP_TOOL_TIMEOUT` عبر جميع الخوادم (الافتراضي حوالي 28 ساعة).

### مهام MCP (نسخة تجريبية عامة، v2.1.304+)

يمكن للخادم الذي يدعم امتداد مهام MCP تشغيل مهمة طويلة بنفسه: يعود استدعاء أداة Claude بمجرد قبول الخادم للمهمة، ويعرض التذييل عداداً مثل `1 MCP task`، ويحصل Claude على النتيجة عند انتهاء المهمة. أوقف إحداها في `/tasks` بالضغط على `x`. تستمر المهمة على خادم بعيد في العمل بعد خروجك؛ استأنف نفس الجلسة لمتابعتها مجدداً. تتطلب المهام مراجعة البروتوكول 2026-07-28، وجلب رايات الميزات (لذا لا تعمل على Bedrock أو Vertex أو Foundry أو عند إيقاف القياس عن بُعد)، وجلسة CLI طرفية أو Agent SDK أو GitHub Actions. ولا تحصل عليها التشغيلات غير التفاعلية إلا من Agent SDK أو `claude -p --input-format stream-json`، وكلاهما يحتاج `CLAUDE_AUTO_BACKGROUND_TASKS=1` (الأمر العادي `claude -p "<prompt>"` لا يحصل عليها). ولا تحصل عليها إضافات VS Code وتطبيق سطح المكتب، كما أن الاستدعاءات من الوكلاء الفرعيين لا تصبح مهاماً أبداً. لجعل Claude ينتظر نتيجة المهمة، عيّن `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND=1` (أو `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS=0` للانتظار في كل استدعاء MCP).

## حل تضخم السياق عبر تنفيذ الكود

مع توسع اعتماد MCP، يخلق الاتصال بعشرات الخوادم التي تضم مئات أو آلاف الأدوات تحدياً كبيراً: **تضخم السياق (context bloat)**. قد يكون هذا أكبر مشكلة في MCP على نطاق واسع، وقد اقترح فريق الهندسة في Anthropic حلاً أنيقاً — استخدام تنفيذ الكود بدلاً من استدعاءات الأدوات المباشرة.

> **المصدر**: [Code Execution with MCP: Building More Efficient Agents](https://www.anthropic.com/engineering/code-execution-with-mcp) — مدونة Anthropic الهندسية

### المشكلة: مصدران لهدر الرموز (Tokens)

**1. تعريفات الأدوات تثقل نافذة السياق**

تحمّل معظم عملاء MCP جميع تعريفات الأدوات مسبقاً. وعند الاتصال بآلاف الأدوات، يجب على النموذج معالجة مئات الآلاف من الرموز قبل أن يقرأ طلب المستخدم حتى.

**2. النتائج الوسيطة تستهلك رموزاً إضافية**

تمر كل نتيجة أداة وسيطة عبر سياق النموذج. تخيّل نقل نص اجتماع من Google Drive إلى Salesforce — يتدفق النص الكامل عبر السياق **مرتين**: مرة عند قراءته، ومرة أخرى عند كتابته في الوجهة. قد يعني نص اجتماع مدته ساعتان أكثر من 50,000 رمز إضافي.

```mermaid
graph LR
    A["Model"] -->|"Tool Call: getDocument"| B["MCP Server"]
    B -->|"Full transcript (50K tokens)"| A
    A -->|"Tool Call: updateRecord<br/>(re-sends full transcript)"| B
    B -->|"Confirmation"| A

    style A fill:#ffcdd2,stroke:#333,color:#333
    style B fill:#f3e5f5,stroke:#333,color:#333
```

### الحل: أدوات MCP كواجهات برمجة تطبيقات برمجية (Code APIs)

بدلاً من تمرير تعريفات الأدوات والنتائج عبر نافذة السياق، **يكتب الوكيل كوداً** يستدعي أدوات MCP كواجهات برمجة تطبيقات. يعمل الكود في بيئة تنفيذ معزولة (sandboxed)، وتعود النتيجة النهائية فقط إلى النموذج.

```mermaid
graph LR
    A["Model"] -->|"Writes code"| B["Code Execution<br/>Environment"]
    B -->|"Calls tools directly"| C["MCP Servers"]
    C -->|"Data stays in<br/>execution env"| B
    B -->|"Only final result<br/>(minimal tokens)"| A

    style A fill:#c8e6c9,stroke:#333,color:#333
    style B fill:#e1f5fe,stroke:#333,color:#333
    style C fill:#f3e5f5,stroke:#333,color:#333
```

#### كيف يعمل

تُقدَّم أدوات MCP كشجرة ملفات من الدوال ذات الأنواع المحددة (typed functions):

```
servers/
├── google-drive/
│   ├── getDocument.ts
│   └── index.ts
├── salesforce/
│   ├── updateRecord.ts
│   └── index.ts
└── ...
```

يحتوي كل ملف أداة على غلاف ذي أنواع محددة:

```typescript
// ./servers/google-drive/getDocument.ts
import { callMCPTool } from "../../../client.js";

interface GetDocumentInput {
  documentId: string;
}

interface GetDocumentResponse {
  content: string;
}

export async function getDocument(
  input: GetDocumentInput
): Promise<GetDocumentResponse> {
  return callMCPTool<GetDocumentResponse>(
    'google_drive__get_document', input
  );
}
```

ثم يكتب الوكيل كوداً لتنسيق الأدوات:

```typescript
import * as gdrive from './servers/google-drive';
import * as salesforce from './servers/salesforce';

// Data flows directly between tools — never through the model
const transcript = (
  await gdrive.getDocument({ documentId: 'abc123' })
).content;

await salesforce.updateRecord({
  objectType: 'SalesMeeting',
  recordId: '00Q5f000001abcXYZ',
  data: { Notes: transcript }
});
```

**النتيجة: ينخفض استهلاك الرموز من ~150,000 إلى ~2,000 — بنسبة تقليص 98.7%.**

### الفوائد الرئيسية

| الفائدة | الوصف |
|---------|-------|
| **الكشف التدريجي (Progressive Disclosure)** | يتصفح الوكيل نظام الملفات لتحميل تعريفات الأدوات التي يحتاجها فقط، بدلاً من جميع الأدوات مسبقاً |
| **نتائج موفرة للسياق** | تتم تصفية البيانات وتحويلها في بيئة التنفيذ قبل إرجاعها إلى النموذج |
| **تدفق تحكم قوي** | تعمل الحلقات والشروط ومعالجة الأخطاء في الكود دون الذهاب والإياب عبر النموذج |
| **الحفاظ على الخصوصية** | تبقى البيانات الوسيطة (البيانات الشخصية، السجلات الحساسة) في بيئة التنفيذ ولا تدخل سياق النموذج أبداً |
| **استمرارية الحالة** | يمكن للوكلاء حفظ النتائج الوسيطة في ملفات وبناء دوال مهارات قابلة لإعادة الاستخدام |

#### مثال: تصفية مجموعات البيانات الكبيرة

```typescript
// Without code execution — all 10,000 rows flow through context
// TOOL CALL: gdrive.getSheet(sheetId: 'abc123')
//   -> returns 10,000 rows in context

// With code execution — filter in the execution environment
const allRows = await gdrive.getSheet({ sheetId: 'abc123' });
const pendingOrders = allRows.filter(
  row => row["Status"] === 'pending'
);
console.log(`Found ${pendingOrders.length} pending orders`);
console.log(pendingOrders.slice(0, 5)); // Only 5 rows reach the model
```

#### مثال: حلقة تكرار دون ذهاب وإياب

```typescript
// Poll for a deployment notification — runs entirely in code
let found = false;
while (!found) {
  const messages = await slack.getChannelHistory({
    channel: 'C123456'
  });
  found = messages.some(
    m => m.text.includes('deployment complete')
  );
  if (!found) await new Promise(r => setTimeout(r, 5000));
}
console.log('Deployment notification received');
```

### المفاضلات التي يجب مراعاتها

يضيف تنفيذ الكود تعقيده الخاص. يتطلب تشغيل الكود المولّد من الوكيل:

- **بيئة تنفيذ معزولة وآمنة** مع حدود موارد مناسبة
- **مراقبة وتسجيل** الكود المنفَّذ
- **عبء بنية تحتية إضافي** مقارنة باستدعاءات الأدوات المباشرة

ينبغي موازنة الفوائد — تقليل تكلفة الرموز، وانخفاض زمن الاستجابة، وتحسين تركيب الأدوات — مقابل تكاليف التنفيذ هذه. للوكلاء الذين لديهم بضعة خوادم MCP فقط، قد تكون استدعاءات الأدوات المباشرة أبسط. أما للوكلاء على نطاق واسع (عشرات الخوادم، مئات الأدوات)، فيُعد تنفيذ الكود تحسيناً جوهرياً.

### MCPorter: بيئة تشغيل لتركيب أدوات MCP

[MCPorter](https://github.com/steipete/mcporter) هي بيئة تشغيل TypeScript ومجموعة أدوات CLI تجعل استدعاء خوادم MCP عملياً دون كود مكرر — وتساعد في تقليل تضخم السياق عبر الكشف الانتقائي للأدوات والأغلفة ذات الأنواع المحددة.

**ما تحله:** بدلاً من تحميل جميع تعريفات الأدوات من جميع خوادم MCP مسبقاً، تتيح لك MCPorter اكتشاف أدوات محددة وفحصها واستدعاءها عند الطلب — مما يبقي سياقك خفيفاً.

**الميزات الرئيسية:**

| الميزة | الوصف |
|--------|-------|
| **اكتشاف بدون تهيئة** | تكتشف خوادم MCP تلقائياً من Cursor أو Claude أو Codex أو الإعدادات المحلية |
| **عملاء أدوات بأنواع محددة** | يولّد `mcporter emit-ts` واجهات `.d.ts` وأغلفة جاهزة للتشغيل |
| **واجهة برمجة قابلة للتركيب** | تكشف `createServerProxy()` الأدوات كطرق camelCase مع مساعدات `.text()` و`.json()` و`.markdown()` |
| **توليد CLI** | يحوّل `mcporter generate-cli` أي خادم MCP إلى أداة CLI مستقلة مع تصفية `--include-tools` / `--exclude-tools` |
| **إخفاء المعاملات** | تبقى المعاملات الاختيارية مخفية افتراضياً، مما يقلل إطالة المخطط |

**التثبيت:**

```bash
npx mcporter list          # No install required — discover servers instantly
pnpm add mcporter          # Add to a project
brew install steipete/tap/mcporter  # macOS via Homebrew
```

**مثال — تركيب الأدوات في TypeScript:**

```typescript
import { createRuntime, createServerProxy } from "mcporter";

const runtime = await createRuntime();
const gdrive = createServerProxy(runtime, "google-drive");
const salesforce = createServerProxy(runtime, "salesforce");

// Data flows between tools without passing through the model context
const doc = await gdrive.getDocument({ documentId: "abc123" });
await salesforce.updateRecord({
  objectType: "SalesMeeting",
  recordId: "00Q5f000001abcXYZ",
  data: { Notes: doc.text() }
});
```

**مثال — استدعاء أداة عبر CLI:**

```bash
# Call a specific tool directly
npx mcporter call linear.create_comment issueId:ENG-123 body:'Looks good!'

# List available servers and tools
npx mcporter list
```

تكمّل MCPorter نهج تنفيذ الكود الموصوف أعلاه من خلال توفير البنية التحتية للتشغيل لاستدعاء أدوات MCP كواجهات برمجة تطبيقات ذات أنواع محددة — مما يسهل إبقاء البيانات الوسيطة خارج سياق النموذج.

## أفضل الممارسات

### الاعتبارات الأمنية

#### افعل ✅
- استخدم متغيرات البيئة لجميع بيانات الاعتماد
- دوّر الرموز ومفاتيح API بانتظام (يُوصى شهرياً)
- استخدم رموز القراءة فقط متى أمكن
- قيّد نطاق وصول خادم MCP إلى الحد الأدنى المطلوب
- راقب استخدام خادم MCP وسجلات الوصول
- استخدم OAuth للخدمات الخارجية عند توفره
- طبّق تحديد المعدل (rate limiting) على طلبات MCP
- اختبر اتصالات MCP قبل الاستخدام الإنتاجي
- وثّق جميع اتصالات MCP النشطة
- حافظ على تحديث حزم خوادم MCP

#### لا تفعل ❌
- لا تكتب بيانات الاعتماد مباشرة في ملفات الإعدادات
- لا تلتزم بالرموز أو الأسرار في git
- لا تشارك الرموز في محادثات الفريق أو رسائل البريد الإلكتروني
- لا تستخدم الرموز الشخصية لمشاريع الفريق
- لا تمنح أذونات غير ضرورية
- لا تتجاهل أخطاء المصادقة
- لا تكشف نقاط نهاية MCP للعموم
- لا تشغّل خوادم MCP بصلاحيات root/admin
- لا تخزّن البيانات الحساسة مؤقتاً في السجلات
- لا تعطّل آليات المصادقة

### أفضل ممارسات الإعداد

1. **التحكم بالإصدارات**: احتفظ بملف `.mcp.json` في git ولكن استخدم متغيرات البيئة للأسرار
2. **أقل الامتيازات**: امنح الحد الأدنى من الأذونات اللازمة لكل خادم MCP
3. **العزل**: شغّل خوادم MCP المختلفة في عمليات منفصلة متى أمكن
4. **المراقبة**: سجّل جميع طلبات MCP وأخطاءه لسجلات التدقيق
5. **الاختبار**: اختبر جميع إعدادات MCP قبل النشر في الإنتاج

### نصائح الأداء

- خزّن البيانات المتكرر الوصول إليها مؤقتاً على مستوى التطبيق
- استخدم استعلامات MCP محددة لتقليل نقل البيانات
- راقب أوقات الاستجابة لعمليات MCP
- فكّر في تحديد المعدل لواجهات API الخارجية
- استخدم التجميع (batching) عند تنفيذ عمليات متعددة

## تعليمات التثبيت

### المتطلبات الأساسية
- تثبيت Node.js وnpm
- تثبيت Claude Code CLI
- رموز API/بيانات اعتماد للخدمات الخارجية

### الإعداد خطوة بخطوة

1. **أضف أول خادم MCP** باستخدام CLI (مثال: GitHub):
```bash
claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer YOUR_GITHUB_PAT"
```

   أو أنشئ ملف `.mcp.json` في جذر مشروعك:
```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    }
  }
}
```

2. **عيّن متغيرات البيئة:**
```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="your_github_personal_access_token"
```

3. **اختبر الاتصال:**
```bash
claude /mcp
```

4. **استخدم أدوات MCP:**
```bash
/mcp__github__list_prs
/mcp__github__create_issue "Title" "Description"
```

### التثبيت لخدمات محددة

**GitHub MCP:**
```bash
npm install -g @modelcontextprotocol/server-github
```

**Database MCP:**
```bash
npm install -g @bytebase/dbhub
```

**Filesystem MCP:**
```bash
npm install -g @modelcontextprotocol/server-filesystem
```

**Slack MCP (حزمة مهملة):**
```bash
npm install -g @modelcontextprotocol/server-slack
```

## استكشاف الأخطاء وإصلاحها

### ابدأ بمخرجات الخطأ (v2.1.219+)

إذا لم يتصل الخادم، شغّل `claude mcp list` (أو `/mcp` داخل الجلسة) قبل تغيير أي شيء. يطبع Claude Code الآن **رمز حالة HTTP ونص خطأ الخادم** بجانب الخادم الفاشل، لذا ستحصل على `401 Unauthorized` أو `404 Not Found` بدلاً من رسالة عامة مثل "failed to connect":

```bash
# Shows connection status plus HTTP status and error text for failures
claude mcp list
```

اقرأ الحالة أولاً — فهي تخبرك بالإصلاح المناسب:

- `401` / `403` ← بيانات اعتماد خاطئة أو منتهية الصلاحية؛ أعد المصادقة باستخدام `claude mcp login <name>`
- `404` ← عنوان URL خاطئ (غالباً ما يكون السبب نقص لاحقة المسار `/mcp` أو `/sse`)
- `5xx` / timeout ← الخادم البعيد متوقف؛ راجع [مهلة الاتصال](#مهلة-الاتصال)

### المسافات البيضاء المخفية في قيم الإعدادات (v2.1.219+)

يحذر Claude Code عندما تحتوي قيمة إعداد MCP على **مسافات بيضاء في البداية أو النهاية**. هذا سبب شائع ويصعب ملاحظته لفشل المصادقة: غالباً ما يحمل الرمز المنسوخ من متصفح أو رسالة محادثة مسافة أو سطراً جديداً في نهايته، ويُرسل كما هو في ترويسة `Authorization` ويفشل كبيان اعتماد غير صالح.

إذا رأيت هذا التحذير، أعد فحص القيمة في `.mcp.json` (أو متغير البيئة الذي تتوسع منه) وقم بقص المسافات:

```bash
# Reveals hidden leading/trailing whitespace between the delimiters
printf '[%s]\n' "$GITHUB_PERSONAL_ACCESS_TOKEN"
```

### الخوادم المتخطاة في التشغيلات بدون واجهة (v2.1.219+)

يتم **تخطي** الخوادم الممررة عبر `--mcp-config` التي تفشل في التحقق من صحة الإعدادات بدلاً من إجهاض التشغيل، لذا قد يبدو السكربت بدون واجهة (headless) وكأنه يعمل بينما يفتقد نصف أدواته. يبلغ Claude Code الآن عن الخوادم التي تم إسقاطها:

- **تشغيلات Headless / `-p`**: يحمل حدث `init` في stream-json حقل `mcp_server_errors` يسرد كل إدخال متخطى. افحصه قبل الوثوق بمخرجات التشغيل.
- **تشغيلات الطرفية التفاعلية**: تُطبع نفس المشكلة كتحذير بدء تشغيل عند بدء الجلسة.

```bash
# Inspect skipped --mcp-config entries in a headless run
claude -p "list my tools" --mcp-config ./servers.json \
  --output-format stream-json --verbose \
  | jq -r 'select(.type == "system" and .subtype == "init") | .mcp_server_errors'
```

### لم يتم العثور على خادم MCP
```bash
# Verify MCP server is installed
npm list -g @modelcontextprotocol/server-github

# Install if missing
npm install -g @modelcontextprotocol/server-github
```

### فشل المصادقة
```bash
# Verify environment variable is set
echo $GITHUB_PERSONAL_ACCESS_TOKEN

# Re-export if needed
export GITHUB_PERSONAL_ACCESS_TOKEN="your_token"

# Verify token has correct permissions
# Check GitHub token scopes at: https://github.com/settings/tokens
```

### مهلة الاتصال
- تحقق من اتصال الشبكة: `ping api.github.com`
- تحقق من إمكانية الوصول إلى نقطة نهاية API
- تحقق من حدود المعدل على API
- ارفع قيمة `timeout` للخادم (بالمللي ثانية) في إدخال تهيئته، أو `MCP_TOOL_TIMEOUT` لجميع الخوادم
- تحقق من مشاكل جدار الحماية أو الوكيل (proxy)

### تعطل خادم MCP
- افحص سجلات خادم MCP: `~/.claude/logs/`
- تحقق من تعيين جميع متغيرات البيئة
- تأكد من أذونات الملفات المناسبة
- حاول إعادة تثبيت حزمة خادم MCP
- تحقق من عدم وجود عمليات متعارضة على نفس المنفذ

## مفاهيم ذات صلة

### الذاكرة مقابل MCP
- **الذاكرة (Memory)**: تخزّن بيانات دائمة غير متغيرة (التفضيلات، السياق، السجل)
- **MCP**: يصل إلى بيانات حية متغيرة (واجهات API، قواعد البيانات، الخدمات الفورية)

### متى تستخدم كلاً منهما
- **استخدم الذاكرة** لـ: تفضيلات المستخدم، سجل المحادثات، السياق المتعلَّم
- **استخدم MCP** لـ: مشكلات GitHub الحالية، استعلامات قواعد البيانات الحية، البيانات الفورية

### التكامل مع ميزات Claude الأخرى
- اجمع بين MCP والذاكرة للحصول على سياق غني
- استخدم أدوات MCP في الموجّهات لاستدلال أفضل
- استفد من خوادم MCP متعددة لسير العمل المعقد

## موارد إضافية

- [التوثيق الرسمي لـ MCP](https://code.claude.com/docs/en/mcp)
- [مواصفة بروتوكول MCP](https://modelcontextprotocol.io/specification)
- [مستودع MCP على GitHub](https://github.com/modelcontextprotocol/servers)
- [خوادم MCP المتاحة](https://github.com/modelcontextprotocol/servers)
- [MCPorter](https://github.com/steipete/mcporter) — بيئة تشغيل TypeScript وCLI لاستدعاء خوادم MCP دون كود مكرر
- [تنفيذ الكود مع MCP](https://www.anthropic.com/engineering/code-execution-with-mcp) — مدونة Anthropic الهندسية حول حل تضخم السياق
- [مرجع CLI لـ Claude Code](https://code.claude.com/docs/en/cli-reference)
- [توثيق Claude API](https://docs.anthropic.com)

---

**آخر تحديث**: 1 نوفمبر 2026
**إصدار Claude Code**: 2.1.316
**المصادر**:
- https://code.claude.com/docs/en/mcp
- https://code.claude.com/docs/en/managed-mcp
- https://code.claude.com/docs/en/changelog
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.139
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/mcp#configure-tool-search
- https://code.claude.com/docs/en/env-vars
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://github.com/anthropics/claude-code/releases/tag/v2.1.296
- https://code.claude.com/docs/en/mcp#tool-search-for-mcp-server-authors
- https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/changelog#2-1-305
- https://code.claude.com/docs/en/mcp#tool-search-through-an-llm-gateway
- https://code.claude.com/docs/en/managed-mcp#how-allowlists-and-denylists-apply-to-the-managed-set
- https://code.claude.com/docs/en/mcp#mcp-tasks-that-run-on-the-server
- https://code.claude.com/docs/en/mcp#what-a-call-needs-to-become-an-mcp-task
- https://code.claude.com/docs/en/mcp#make-claude-wait-for-the-result-of-an-mcp-task
- https://code.claude.com/docs/en/mcp#automatic-backgrounding-of-long-tool-calls
- https://code.claude.com/docs/en/mcp#time-limits-on-mcp-tool-calls
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/mcp#mark-tools-that-are-safe-to-call-twice
- https://code.claude.com/docs/en/mcp#variables-set-to-an-empty-string
- https://code.claude.com/docs/en/mcp#managing-your-servers
- https://code.claude.com/docs/en/mcp#server-status
- https://code.claude.com/docs/en/errors#mcp-server-rejected-the-elicitation-capability
- https://code.claude.com/docs/en/mcp#elicitation-modes-claude-code-declares
- https://code.claude.com/docs/en/mcp#use-oauth-with-a-server-behind-an-authenticating-proxy
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
