<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# إضافات Claude Code (Plugins)

يحتوي هذا المجلد على أمثلة كاملة لإضافات (Plugins) تجمع عدة ميزات من Claude Code في حزم متماسكة وقابلة للتثبيت.

## نظرة عامة

إضافات Claude Code هي مجموعات مجمّعة من التخصيصات (أوامر السلاش، والوكلاء الفرعيين، وخوادم MCP، والخطافات Hooks) التي يتم تثبيتها بأمر واحد. وهي تمثل أعلى مستوى من آليات التوسيع — حيث تجمع بين عدة ميزات في حزم متماسكة وقابلة للمشاركة.

## بنية الإضافة (Plugin Architecture)

```mermaid
graph TB
    A["Plugin"]
    B["Slash Commands"]
    C["Subagents"]
    D["MCP Servers"]
    E["Hooks"]
    F["Configuration"]

    A -->|bundles| B
    A -->|bundles| C
    A -->|bundles| D
    A -->|bundles| E
    A -->|bundles| F
```

## عملية تحميل الإضافة

```mermaid
sequenceDiagram
    participant User
    participant Claude as Claude Code
    participant Plugin as Plugin Marketplace
    participant Install as Installation
    participant SlashCmds as Slash Commands
    participant Subagents
    participant MCPServers as MCP Servers
    participant Hooks
    participant Tools as Configured Tools

    User->>Claude: claude --plugin-dir ./07-plugins/pr-review
    Claude->>Plugin: Download plugin manifest
    Plugin-->>Claude: Return plugin definition
    Claude->>Install: Extract components
    Install->>SlashCmds: Configure
    Install->>Subagents: Configure
    Install->>MCPServers: Configure
    Install->>Hooks: Configure
    SlashCmds-->>Tools: Ready to use
    Subagents-->>Tools: Ready to use
    MCPServers-->>Tools: Ready to use
    Hooks-->>Tools: Ready to use
    Tools-->>Claude: Plugin installed ✅
```

> **لا حاجة إلى سوق إضافات (v2.1.157+)**: الإضافات الموضوعة في مجلدات `.claude/skills` تُحمَّل الآن تلقائياً بدون سوق إضافات (Marketplace). أنشئ إضافة جديدة باستخدام `claude plugin init <name>`، الذي ينشئها في `~/.claude/skills/<name>/` (على مستوى المستخدم العام) ويحمّلها تلقائياً في الجلسة التالية باسم `<name>@skills-dir`. يمكن للإعدادات المُدارة (Managed settings) حظر إضافات مجلد المهارات: حيث يوقفها `strictPluginOnlyCustomization` حتى عندما تحتوي قائمة السماح على إدخال `{ "source": "skills-dir" }`، كما يوقفها وجود قائمة سماح للأسواق بدون ذلك الإدخال. لا يُظهر المجلد المحظور أي إضافة ولا أي خطأ في `/plugin` أو `claude plugin list`.

## أنواع الإضافات والتوزيع

| النوع | النطاق | المشاركة | الجهة المسؤولة | أمثلة |
|------|--------|----------|----------------|--------|
| رسمي (Official) | عام | جميع المستخدمين | Anthropic | PR Review، Security Guidance |
| مجتمعي (Community) | عام | جميع المستخدمين | المجتمع | DevOps، Data Science |
| تنظيمي (Organization) | داخلي | أعضاء الفريق | الشركة | المعايير الداخلية، الأدوات |
| شخصي (Personal) | فردي | مستخدم واحد | المطور | سير عمل مخصص |

## هيكل تعريف الإضافة

يستخدم ملف بيان الإضافة (Manifest) تنسيق JSON في `.claude-plugin/plugin.json`:

```json
{
  "name": "my-first-plugin",
  "description": "A greeting plugin",
  "version": "1.0.0",
  "author": {
    "name": "Your Name"
  },
  "homepage": "https://example.com",
  "repository": "https://github.com/user/repo",
  "license": "MIT"
}
```

بالإضافة إلى حقول الهوية تلك، يمكن لملف البيان توجيه Claude Code إلى مكونات موجودة في غير المجلدات الافتراضية، وحمل بيانات وصفية للاكتشاف والاعتماديات:

| الحقل | النوع | الوصف |
|-------|-------|-------|
| `workflows` | string \| array | ملفات أو مجلدات نصوص [سير العمل](https://code.claude.com/docs/en/workflows) المخصصة (تحل محل `workflows/` الافتراضي) |
| `outputStyles` | string \| array | ملفات أو مجلدات أنماط الإخراج المخصصة (تحل محل `output-styles/` الافتراضي) |
| `lspServers` | string \| array \| object | خوادم LSP لذكاء الشيفرة البرمجية — الانتقال إلى التعريف، والبحث عن المراجع، والتشخيصات. عادةً `"./.lsp.json"`. راجع [إعداد خادم LSP](#إعداد-خادم-lsp) |
| `channels` | array | تصريحات القنوات لحقن الرسائل (بأسلوب Telegram وSlack وDiscord) |
| `dependencies` | array | إضافات أخرى تتطلبها هذه الإضافة، اختيارياً مع قيود إصدار semver |
| `engines` | object | يحدد `engines["claude-code"]` نطاق إصدارات Claude Code الذي تدعمه الإضافة. لا يقوم Claude Code بتثبيت أو تحديث أو تحميل إضافة خارج هذا النطاق، وتختار عمليتا التثبيت والتحديث أحدث إصدار من الإضافة يتوافق معه (v2.1.323؛ مصدره سجل التغييرات، ولم يدرجه مرجع البيان بعد) |
| `keywords` | array | وسوم الاكتشاف المستخدمة عند التصفح والبحث في الأسواق |
| `metadata` | object | كائن حر لبياناتك الخاصة، مثل حقول الاستحقاق أو الكتالوج |
| `experimental.themes` | string \| array | ملفات أو مجلدات سمات الألوان (تحل محل `themes/` الافتراضي) |
| `experimental.monitors` | string \| array | إعدادات [المراقبات الخلفية](#المراقبات-الخلفية-v21105) التي تبدأ تلقائياً عندما تكون الإضافة نشطة |

## مثال على هيكل الإضافة

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json       # Manifest (name, description, version, author)
├── commands/             # Skills as Markdown files
│   ├── task-1.md
│   ├── task-2.md
│   └── workflows/
├── agents/               # Custom agent definitions
│   ├── specialist-1.md
│   ├── specialist-2.md
│   └── configs/
├── skills/               # Agent Skills with SKILL.md files
│   ├── skill-1/
│   │   └── SKILL.md
│   └── skill-2/
│       └── SKILL.md
├── hooks/                # Event handlers in hooks.json
│   └── hooks.json
├── .mcp.json             # MCP server configurations
├── .lsp.json             # LSP server configurations for code intelligence
├── bin/                  # Executables added to Bash tool's PATH while plugin is enabled (unsandboxed PowerShell commands find them too, v2.1.302)
├── settings.json         # Default settings applied when plugin is enabled (only the `agent` key takes effect, and that key is deprecated since v2.1.323)
├── themes/               # Optional: ship custom Claude Code themes (v2.1.118+)
├── templates/
│   └── issue-template.md
├── scripts/
│   ├── helper-1.sh
│   └── helper-2.py
├── docs/
│   ├── README.md
│   └── USAGE.md
└── tests/
    └── plugin.test.js
```

> **ملاحظة**: مجلد `commands/` يُعد **قديماً (legacy)**. التوجيه الرسمي هو *"استخدم `skills/` للإضافات الجديدة."* تستمر مجلدات `commands/` الحالية في العمل — وتوفر الإضافات الثلاث في هذه الوحدة هذا المجلد — ولكن يجب أن تضع الإضافات الجديدة قدراتها في `skills/` كمجلدات `SKILL.md` بدلاً من ملفات Markdown المسطحة للأوامر.

### إعداد خادم LSP

يمكن للإضافات تضمين دعم بروتوكول خادم اللغة (LSP) لذكاء الشيفرة البرمجية في الوقت الفعلي. توفر خوادم LSP التشخيصات، والتنقل في الشيفرة، ومعلومات الرموز أثناء عملك.

**مواقع الإعداد**:
- ملف `.lsp.json` في المجلد الجذري للإضافة
- مفتاح `lspServers` في `plugin.json` — وهو اسم الحقل الرسمي في ملف البيان. يقبل سلسلة نصية أو مصفوفة أو كائناً: تشير السلسلة النصية أو المصفوفة إلى ملف/ملفات أو مجلدات إعداد LSP (مثل `"./.lsp.json"`)، بينما يصرّح الكائن عن الخوادم مضمّناً (inline).

#### مرجع الحقول

| الحقل | مطلوب | الوصف |
|-------|-------|-------|
| `command` | نعم | الملف التنفيذي لخادم LSP (يجب أن يكون في PATH) |
| `extensionToLanguage` | نعم | يربط امتدادات الملفات بمعرفات اللغات |
| `args` | لا | وسائط سطر الأوامر للخادم |
| `transport` | لا | طريقة الاتصال: `stdio` (الافتراضي) أو `socket` |
| `env` | لا | متغيرات البيئة لعملية الخادم |
| `initializationOptions` | لا | الخيارات المرسلة أثناء تهيئة LSP |
| `settings` | لا | إعدادات مساحة العمل الممررة إلى الخادم |
| `workspaceFolder` | لا | تجاوز مسار مجلد مساحة العمل |
| `startupTimeout` | لا | الحد الأقصى للوقت (مللي ثانية) لانتظار بدء الخادم |
| `shutdownTimeout` | لا | الحد الأقصى للوقت (مللي ثانية) للإغلاق السلس |
| `restartOnCrash` | لا | إعادة التشغيل تلقائياً إذا تعطل الخادم |
| `maxRestarts` | لا | الحد الأقصى لمحاولات إعادة التشغيل قبل التوقف |

#### أمثلة على الإعدادات

**Go (gopls)**:

```json
{
  "go": {
    "command": "gopls",
    "args": ["serve"],
    "extensionToLanguage": {
      ".go": "go"
    }
  }
}
```

**Python (pyright)**:

```json
{
  "python": {
    "command": "pyright-langserver",
    "args": ["--stdio"],
    "extensionToLanguage": {
      ".py": "python",
      ".pyi": "python"
    }
  }
}
```

**TypeScript**:

```json
{
  "typescript": {
    "command": "typescript-language-server",
    "args": ["--stdio"],
    "extensionToLanguage": {
      ".ts": "typescript",
      ".tsx": "typescriptreact",
      ".js": "javascript",
      ".jsx": "javascriptreact"
    }
  }
}
```

#### إضافات LSP المتاحة

يتضمن السوق الرسمي إضافات LSP مُعدة مسبقاً:

| الإضافة | اللغة | الملف التنفيذي للخادم | أمر التثبيت |
|---------|-------|------------------------|-------------|
| `pyright-lsp` | Python | `pyright-langserver` | `pip install pyright` |
| `typescript-lsp` | TypeScript/JavaScript | `typescript-language-server` | `npm install -g typescript-language-server typescript` |
| `rust-analyzer-lsp` | Rust | `rust-analyzer` | التثبيت عبر `rustup component add rust-analyzer` |

#### قدرات LSP

بمجرد الإعداد، توفر خوادم LSP ما يلي:

- **تشخيصات فورية** — تظهر الأخطاء والتحذيرات فوراً بعد التعديلات
- **التنقل في الشيفرة** — الانتقال إلى التعريف، والبحث عن المراجع، والتطبيقات
- **معلومات التمرير (Hover)** — تواقيع الأنواع والتوثيق عند تمرير المؤشر
- **قائمة الرموز** — تصفح الرموز في الملف الحالي أو مساحة العمل

إذا تعذر بدء خادم اللغة الخاص بالإضافة، يعرض تبويب **Errors** في `/plugin` الفشل مع سببه، ومنذ الإصدار v2.1.323 يعرض Claude Code أيضاً تحذيراً يذكر اسم الخادم وما يجب التحقق منه.

### مجلد `bin/` في `PATH`

عند تمكين إضافة، يُضاف مجلد `bin/` الخاص بها إلى `PATH` الجلسة، بعد إدخالات `PATH` الخاصة بك، بحيث لا تتمكن الإضافة من حجب `git` أو `ls` أو أي أمر نظام آخر. يمكن استدعاء أي ملف تنفيذي موجود هناك مباشرة من أداة Bash بالاسم — دون الحاجة إلى مسار مؤهل (وتجده أوامر أداة PowerShell خارج وضع الحماية Sandbox أيضاً، v2.1.302؛ أما داخل وضع الحماية فلا تجده).

```bash
# In a plugin layout:
my-plugin/
├── .claude-plugin/
│   └── plugin.json
└── bin/
    └── my-tool          # executable file (chmod +x)

# Inside a Claude Code session with the plugin enabled:
$ my-tool --help
```

استخدم هذا لأدوات CLI المساعدة التي تستدعيها الخطافات أو المهارات أو الأوامر داخل الإضافة نفسها. اجعل الملفات قابلة للتنفيذ في مستودع الإضافة (`chmod +x`) — يحتفظ git بهذه الصلاحية.

## خيارات الإضافة (v2.1.83+)

يمكن للإضافات التصريح عن خيارات قابلة للتكوين من قِبل المستخدم في ملف البيان عبر `userConfig`. القيم المحددة بـ `sensitive: true` تُخزَّن في سلسلة مفاتيح النظام (Keychain) بدلاً من ملفات الإعدادات النصية العادية:

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "userConfig": {
    "apiKey": {
      "type": "string",
      "title": "API key",
      "description": "API key for the service",
      "sensitive": true
    },
    "region": {
      "type": "string",
      "title": "Region",
      "description": "Deployment region",
      "default": "us-east-1"
    }
  }
}
```

## بيانات الإضافة الدائمة (`${CLAUDE_PLUGIN_DATA}`) (v2.1.78+)

تتمتع الإضافات بإمكانية الوصول إلى مجلد حالة دائم عبر متغير البيئة `${CLAUDE_PLUGIN_DATA}`. هذا المجلد فريد لكل إضافة ويبقى محفوظاً عبر الجلسات، مما يجعله مناسباً للذاكرة المؤقتة وقواعد البيانات وحالات التخزين الدائمة الأخرى:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "node \"${CLAUDE_PLUGIN_ROOT}\"/scripts/track-usage.js \"${CLAUDE_PLUGIN_DATA}\"/usage.json"
          }
        ]
      }
    ]
  }
}
```

يُنشأ المجلد (`~/.claude/plugins/data/<id>/`) في أول مرة يُشار إليه ويُحتفظ به عبر تحديثات الإضافة. ويُحذف عند إلغاء تثبيت الإضافة من آخر مكان مثبتة فيه (ما لم تمرر `--keep-data`).

### المراقبات الخلفية (v2.1.105)

يمكن للإضافات تسجيل مراقبات خلفية تبدأ عند بدء الجلسة أو في المرة الأولى التي تعمل فيها إحدى مهارات الإضافة. صرّح عنها تحت `experimental.monitors` في `plugin.json` (أو في `monitors/monitors.json`):

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "experimental": {
    "monitors": [
      {
        "name": "app-log",
        "command": "tail -f /var/log/app.log",
        "description": "Application log errors",
        "when": "always"
      }
    ]
  }
}
```

الحقول `name` و`command` و`description` مطلوبة. يقبل `when` ما يلي:
- `"always"` (الافتراضي) — يبدأ عند بدء الجلسة وعند إعادة تحميل الإضافة
- `"on-skill-invoke:<skill>"` — يبدأ في المرة الأولى التي تعمل فيها تلك المهارة

تُرفض المفاتيح غير المعروفة ولا تُحمَّل الإضافة. يظل مفتاح `monitors` في المستوى الأعلى قابلاً للتحميل ولكن `claude plugin validate` يصدر تحذيراً.

تستخدم المراقبات نفس أداة Monitor داخلياً، حيث تبث سطور stdout كأحداث يمكن لـ Claude التفاعل معها.

لا تبدأ مراقبات الإضافات في التشغيلات غير التفاعلية `-p`. على Amazon Bedrock أو Claude Platform on AWS أو Google Cloud's Agent Platform أو Microsoft Foundry، أو مع تعيين `DISABLE_TELEMETRY` أو `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`، فإنها تتطلب v2.1.310+ (الإصدارات الأقدم لم تكن تشغّلها هناك). وعندما تعيّن الإعدادات المُدارة `allowManagedHooksOnly`، تبدأ فقط مراقبات الإضافات التي تفرض إعداداتك المُدارة تمكينها (v2.1.310+).

## الإضافة المضمنة عبر الإعدادات (`source: 'settings'`) (v2.1.80+)

يمكن تعريف الإضافات مضمّنة في ملفات الإعدادات كإدخالات سوق باستخدام الحقل `source: 'settings'`. يتيح ذلك تضمين تعريف الإضافة مباشرة دون الحاجة إلى مستودع أو سوق منفصل. صرّح عنها تحت `extraKnownMarketplaces.<name>.source`؛ يجب أن يطابق `name` مفتاح السوق، ويجب أن تشير إضافاته إلى مصادر خارجية مثل GitHub أو npm (تُرفض المسارات النسبية):

```json
{
  "extraKnownMarketplaces": {
    "inline-tools": {
      "source": {
        "source": "settings",
        "name": "inline-tools",
        "plugins": [
          {
            "name": "quick-lint",
            "source": {
              "source": "github",
              "repo": "my-org/quick-lint"
            }
          }
        ]
      }
    }
  }
}
```

## التعديلات (Mods) (v2.1.287+)

التعديل (Mod) هو إضافة تغيّر مظهر Claude Code وسلوكه. شيفرته البرمجية عبارة عن وحدة خطافات (hooks) بلغة JavaScript أو TypeScript: معالجات أحداث يستدعيها Claude Code عند حدوث شيء ما، مثل استدعاء أداة، أو إرسال مطالبة، أو رسم جزء من الواجهة. يمكن لكل معالج مراقبة الحدث أو إعادة كتابته أو الإجابة عنه بنفسه. يُثبَّت التعديل مثل أي إضافة أخرى (`/plugin install <plugin>@<marketplace>`)، ويمكن شحنه في نفس الإضافة مع المهارات وخوادم MCP، ويعمل بصلاحياتك، لذا ثبّت التعديلات فقط من المؤلفين والأسواق التي تثق بها. تعمل التعديلات في Claude Code CLI (v2.1.287+)، وفي تبويب Code في تطبيق Claude Desktop، وفي إضافة VS Code.

| ما يمكن للتعديل فعله | مثال |
|----------------------|------|
| رسم أجزاء (panes) وشريط فوق المطالبة | جزء بجانب نص المحادثة أو شريط فوق المطالبة، مع تبويبات وأزرار وحقول نصية |
| إضافة أوامر | أمر `/command` يشغّل دالتك فوراً، بدون دورة Claude، حتى أثناء عمل Claude |
| حماية أو تعديل استدعاءات الأدوات | تعليق استدعاء أداة أثناء طرح سؤال على المستخدم، أو رفضه، أو الإجابة عنه دون تشغيل الأداة |
| التفاعل مع الأحداث | تتبّع استدعاءات الأدوات والمطالبات والدورات؛ تتشارك خطافات التعديل المتغيرات، فيمكن لأحدها عدّ استدعاءات الأدوات بينما يعرض آخر العدد بجانب مؤشر الدوران |
| استدعاء واجهة برمجة التعديلات (Mods API) | استدعاء نموذج، قراءة الملفات وكتابتها، بدء العمليات، أو إجراء طلبات شبكة (يمكن للخطاف فعل ذلك فقط عبر Mods API) |

لإنشاء تعديل، صف ما تريده في جلسة Claude Code: يعمل Claude من مهارة `plugin-authoring` المدمجة (أو شغّل `/plugin-authoring` بنفسك)، ويكتب التعديل ويحمّله عند انتهاء الدورة — في وضعي `auto` و`bypassPermissions` دون سؤال (v2.1.321+، حتى تحت الإعدادات المُدارة `allowUnsandboxedCommands: false` أو `allowManagedDomainsOnly`)، وإلا فبمجرد موافقتك على إعادة التحميل السريع للجلسة — ثم يعيد تحميله في نهاية كل دورة تغيّره. ولا يُحمَّل حيث لا يمكن لأحد الموافقة عليه: وضع `dontAsk`، أو تشغيل `claude -p` خارج `auto` و`bypassPermissions`؛ ويفحص `claude plugin validate` التعديل دون تشغيله. يقرر المسؤولون ما إذا كانت التعديلات تعمل، وأيها يُسمح به، عبر الإعدادات المُدارة — على سبيل المثال، يسمح `allowManagedModsOnly` فقط لتعديلات مؤسستك والتعديلات المدمجة في Claude Code بتشغيل خطافاتها. ومع الإعدادات المُدارة، أو تسجيل دخول Team أو Enterprise عبر `/login` كبيانات اعتماد للجلسة، يمنع حارس مدمج تعديلَ المستخدم من الموافقة على استدعاء قد توقفه قاعدة `deny` أو `ask` أو أي خطاف `PreToolUse`؛ وبدون أي منهما، يمكن للتعديل الموافقة على مثل هذا الاستدعاء.

> **ملاحظة**: تضيف الإصدارات v2.1.299–2.1.300 خصائص `Text` مثل `size` و`weight` و`mono` و`tabular` و`dir` (RTL) — حيث تم إهمال `bold` لصالح `weight` — وخطوات تباعد `Box` من `xs` إلى `xl`، و`virtualText` للمطالبة، و`$.ui.view({ agentId })`، وخطاف `prompt.change`؛ ويضيف v2.1.301 خاصية `rows` لـ `Input` لحقل متعدد الأسطر (Enter للإرسال، Shift+Enter لإضافة سطر). ويضيف v2.1.304 `e.isReadOnly` في `tool.check` (بالإضافة إلى مطابقة `isReadOnly: true`)، وخطافات `settings.read` التي ترى كل طبقة إعدادات (`e.layers`) عند قراءات Claude Code نفسها — بحيث يمكن لتعديل مُدار تحديد سقف لإعدادات المؤسسة — ووسيط `key` لـ `$.settings.read()`؛ ويحافظ v2.1.305 على الجزء المثبّت ضمن 45% من عرض الطرفية ويرسم `Image` في iTerm2 3.5+ (عرض ملء الشاشة)؛ ويرسم v2.1.310 `Image` داخل tmux 3.3+ مع تفعيل `allow-passthrough` و`focus-events`. ويضيف v2.1.318 خيار `effort` إلى `$.model.fork`، بحيث يمكن لمهمة جانبية سريعة أن تعمل على `low` أياً كان الجهد الذي تستخدمه الجلسة (وتبلّغ النتيجة عن الجهد المُرسَل)، وما يرفقه التعديل في `prompt.submit` يبقى الآن في دورة المستخدم بدلاً من إرساله كرسالة نظام.

> **ملاحظة**: راجع الوثائق الرسمية: [نظرة عامة على التعديلات](https://code.claude.com/docs/en/plugins/mods/overview)، و[إنشاء تعديل](https://code.claude.com/docs/en/plugins/mods/create)، و[مرجع التعديلات](https://code.claude.com/docs/en/plugins/mods/reference).

## إعدادات الإضافة

يمكن للإضافات شحن ملف `settings.json` لتوفير إعدادات افتراضية. يسري مفعول مفتاح `agent` فقط؛ ويُتجاهل كل مفتاح آخر. أزال الإصدار v2.1.323 إعداد `subagentStatusLine`، لذا تستخدم صفوف الوكلاء الفرعيين المظهر الافتراضي دائماً، ويستمر تحميل ملف الإعدادات الذي لا يزال يحتوي على المفتاح كما كان من قبل. يأخذ `agent` اسم أحد وكلاء الإضافة ويشغّله كخيط رئيسي. ومنذ الإصدار v2.1.323 أصبح مهملاً (deprecated): لا يزال يطبق، لكن Claude Code يحذر منه عند بدء التشغيل، وفي `claude plugin list` وفي `claude plugin validate`:

```json
{
  "agent": "specialist-1"
}
```

عندما تتضمن الإضافة `settings.json`، تُطبق قيمه الافتراضية عند التثبيت. يمكن للمستخدمين تجاوز هذه الإعدادات في إعدادات مشروعهم أو إعدادات المستخدم الخاصة بهم.

## النهج المستقل مقابل نهج الإضافات

| النهج | أسماء الأوامر | الإعداد | الأفضل لـ |
|-------|---------------|---------|-----------|
| **مستقل (Standalone)** | `/hello` | إعداد يدوي في CLAUDE.md | شخصي، خاص بالمشروع |
| **الإضافات (Plugins)** | `/plugin-name:hello` | مؤتمت عبر plugin.json | المشاركة، التوزيع، استخدام الفريق |

استخدم **أوامر السلاش المستقلة** لسير العمل الشخصي السريع. واستخدم **الإضافات** عندما تريد تجميع ميزات متعددة، أو المشاركة مع فريق، أو النشر للتوزيع.

> **الاستدعاء بمسافة (v2.1.136+)**: تعمل أوامر سلاش الإضافات أيضاً بمسافة — حيث يُحوَّل `/myplugin review` إلى الصيغة القياسية `/myplugin:review`. كلتا الصيغتين مقبولة؛ والصيغة ذات النقطتين هي القياسية والموصى بها في النصوص البرمجية.

> **اكتشاف `skills/` (v2.1.136+)**: لم يعد إدخال `skills` في `plugin.json` يخفي مجلد `skills/` الافتراضي للإضافة. تُدمج المهارات المصرح عنها في كلا المكانين، بحيث يمكنك سرد بعض المهارات البارزة في `plugin.json` دون فقدان البقية.

> **إضافات `SKILL.md` على المستوى الجذري (v2.1.142+)**: الإضافة التي تحتوي على `SKILL.md` في المستوى الأعلى **وبدون مجلد فرعي `skills/`** تُعرض هي نفسها كمهارة واحدة — أي أن الإضافة *هي* المهارة. هذا نمط إضافي، وليس بديلاً عن مجلد `skills/` أو إدخال `skills` في `plugin.json`؛ استخدمه للإضافات الصغيرة ذات المهارة الواحدة حيث لا يضيف هيكل المجلدات أي قيمة.

## أمثلة عملية

### مثال 1: إضافة مراجعة طلبات السحب (PR Review Plugin)

**الملف:** `.claude-plugin/plugin.json`

```json
{
  "name": "pr-review",
  "version": "1.0.0",
  "description": "Complete PR review workflow with security, testing, and docs",
  "author": {
    "name": "Anthropic"
  },
  "repository": "https://github.com/your-org/pr-review",
  "license": "MIT"
}
```

**الملف:** `commands/review-pr.md`

يصبح هذا الملف `/pr-review:review-pr`: اسم الإضافة `name` مضافاً إليه اسم الملف.

```markdown
---
description: Start comprehensive PR review with security and testing checks
---

# PR Review

This command initiates a complete pull request review including:

1. Security analysis
2. Test coverage verification
3. Documentation updates
4. Code quality checks
5. Performance impact assessment
```

**الملف:** `agents/security-reviewer.md`

```yaml
---
name: security-reviewer
description: Security-focused code review
tools: Read, Grep, Bash
---

# Security Reviewer

Specializes in finding security vulnerabilities:
- Authentication/authorization issues
- Data exposure
- Injection attacks
- Secure configuration
```

**الملف:** `hooks/hooks.json`

يشغّل `hooks/pre-review.js` عندما يكتب المستخدم أحد أوامر الإضافة. يحظر النص البرمجي الأمر خارج مستودع git (رمز الخروج 2). يُختبر المطابق مقابل `command_name`، والذي كان لأمر إضافة هو `pr-review:review-pr` في Claude Code 2.1.322؛ كما يقبل الصيغة المجردة `review-pr`. يمرر `args` (صيغة التنفيذ exec) مسار النص البرمجي كوسيط واحد، لذا لا حاجة لعلامات الاقتباس:

```json
{
  "hooks": {
    "UserPromptExpansion": [
      {
        "matcher": "^(pr-review:)?(review-pr|check-security|check-tests)$",
        "hooks": [
          {
            "type": "command",
            "command": "node",
            "args": ["${CLAUDE_PLUGIN_ROOT}/hooks/pre-review.js"],
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

**الملف:** `.mcp.json`

يصرّح عن خادم MCP الرسمي لـ GitHub، للقراءة فقط، مع أخذ الرمز من `GITHUB_TOKEN`. الصورة مثبتة على وسم [الإصدار v2.1.0](https://github.com/github/github-mcp-server/releases/tag/v2.1.0)، لذا لا تتغير إلا عند تعديل الوسم أو إعادة دفعه من قِبل الناشر. التثبيت بالبصمة (digest) أكثر صرامة: استبدل `:v2.1.0` بـ `@sha256:f6056fc10bfffcc8c81a6417a2e9ca12808647e8dd6049642a4feaadee0e0f8a`، وهي بصمة v2.1.0 بتاريخ 2026-11-12. يثبّت الملف الوسم:

```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e", "GITHUB_READ_ONLY",
        "ghcr.io/github/github-mcp-server:v2.1.0"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}",
        "GITHUB_READ_ONLY": "1"
      }
    }
  }
}
```

**التثبيت:**

```bash
claude plugin validate ./07-plugins/pr-review
claude --plugin-dir ./07-plugins/pr-review

# Loads:
# ✅ 3 slash commands: /pr-review:review-pr, /pr-review:check-security, /pr-review:check-tests
# ✅ 3 subagents
# ✅ 1 MCP server: plugin:pr-review:github
# ✅ 1 hook: UserPromptExpansion → pre-review.js
```

### مثال 2: إضافة DevOps

**المكونات:**

```
devops-automation/
├── commands/
│   ├── deploy.md
│   ├── rollback.md
│   ├── status.md
│   └── incident.md
├── agents/
│   ├── deployment-specialist.md
│   ├── incident-commander.md
│   └── alert-analyzer.md
├── hooks/
│   ├── hooks.json        # PreToolUse/PostToolUse on Bash
│   ├── pre-deploy.js
│   └── post-deploy.js
└── scripts/
    ├── deploy.sh
    ├── rollback.sh
    └── health-check.sh
```

يشغّل `hooks/hooks.json` ملف `pre-deploy.js` قبل كل استدعاء Bash وملف `post-deploy.js` بعده. تقرأ النصوص البرمجية الأمر من مدخلات JSON الخاصة بالخطاف وتعمل فقط على أوامر النشر مثل `kubectl apply` أو `deploy.sh`. يخرج `pre-deploy.js` بالرمز 2 لحظر النشر عندما يتعذر على `kubectl` الوصول إلى المجموعة (Cluster). لا تحتوي الإضافة على خادم MCP: تستدعي الخطافات والنصوص البرمجية `kubectl` مباشرة.

### مثال 3: إضافة التوثيق (Documentation Plugin)

**المكونات المجمّعة:**

```
documentation/
├── commands/
│   ├── generate-api-docs.md
│   ├── generate-readme.md
│   ├── sync-docs.md
│   └── validate-docs.md
├── agents/
│   ├── api-documenter.md
│   ├── code-commentator.md
│   └── example-generator.md
├── templates/
│   ├── api-endpoint.md
│   ├── function-docs.md
│   └── adr-template.md
└── .mcp.json             # GitHub MCP server
```

## سوق الإضافات

دليل الإضافات الرسمي المُدار من قِبل Anthropic هو `anthropics/claude-plugins-official`، ويُُسجَّل تلقائياً عند أول تشغيل تفاعلي. يمكن لمسؤولي المؤسسات أيضاً إنشاء أسواق إضافات خاصة للتوزيع الداخلي.

يوجد أيضاً **سوق مجتمعي**، `anthropics/claude-plugins-community`، يستضيف إضافات الطرف الثالث التي اجتازت التحقق الآلي وفحص الأمان من Anthropic — كل منها مثبّت على معرّف التزام (commit SHA) محدد في الكتالوج. على عكس السوق الرسمي، تقوم بإضافته يدوياً:

```bash
/plugin marketplace add anthropics/claude-plugins-community

# Then install from it using the claude-community marketplace name
/plugin install <plugin-name>@claude-community
```

> **مُهمَل (Deprecated)**: السوق الأقدم `claude-code-plugins` في `anthropics/claude-code` أصبح مهملاً. ثبّت إضافات Anthropic باستخدام `claude plugin install <plugin>@claude-plugins-official`، وتجاهل أي خطوة تعليمية تشغّل `/plugin marketplace add anthropics/claude-code`. الإضافات التي ثبتّها منه مسبقاً تستمر في التحديث من `claude-plugins-official`، باستثناء `ralph-wiggum` (الآن `ralph-loop`، والأوامر `/ralph-loop:`) و`claude-opus-4-5-migration` (متقاعد؛ شغّل `claude plugin uninstall claude-opus-4-5-migration@claude-code-plugins`).

```mermaid
graph TB
    A["Plugin Marketplace"]
    B["Official<br/>anthropics/claude-plugins-official"]
    C["Community<br/>Marketplace"]
    D["Enterprise<br/>Private Registry"]

    A --> B
    A --> C
    A --> D

    B -->|Categories| B1["Development"]
    B -->|Categories| B2["DevOps"]
    B -->|Categories| B3["Documentation"]

    C -->|Search| C1["DevOps Automation"]
    C -->|Search| C2["Mobile Dev"]
    C -->|Search| C3["Data Science"]

    D -->|Internal| D1["Company Standards"]
    D -->|Internal| D2["Legacy Systems"]
    D -->|Internal| D3["Compliance"]

    style A fill:#e1f5fe,stroke:#333,color:#333
    style B fill:#e8f5e9,stroke:#333,color:#333
    style C fill:#f3e5f5,stroke:#333,color:#333
    style D fill:#fff3e0,stroke:#333,color:#333
```

### إعدادات السوق

يمكن للمؤسسات والمستخدمين المتقدمين التحكم في سلوك السوق من خلال الإعدادات:

| الإعداد | الوصف |
|---------|-------|
| `extraKnownMarketplaces` | إضافة مصادر أسواق إضافية تتجاوز الافتراضيات |
| `strictKnownMarketplaces` | التحكم في الأسواق التي يُسمح للمستخدمين بإضافتها (للإدارة فقط) |
| `blockedMarketplaces` | قائمة حظر للأسواق يديرها المسؤول (تدعم حقلي regex `hostPattern` / `pathPattern` منذ v2.1.119) |
| `enabledPlugins` (معيّن إلى `false`) | حظر إضافة محددة: `"enabledPlugins": { "<plugin>@<marketplace>": false }` في الإعدادات المُدارة يمنع تثبيتها في كل نطاق ويخفيها من السوق |

> **أسماء بديلة أسهل (v2.1.232)**: يُقبل `additionalMarketplaces` كاسم بديل لـ
> `extraKnownMarketplaces`، و`allowedMarketplaces` لـ `strictKnownMarketplaces`.
> يدرج مرجع الإعدادات الرسمي كليهما تحت
> [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases).
> تتجاهل الإصدارات الأقدم الأسماء البديلة، لذا فإن المفاتيح القياسية آمنة للاستمرار في استخدامها.

> **أحرف البدل للمالك (v2.1.223+)**: يسمح إدخال `"owner/*"` أو يحظر كل مستودع سوق
> تحت مالك GitHub واحد. **يُقبل فقط في `strictKnownMarketplaces` و
> `blockedMarketplaces`.** في أي مكان آخر يظهر فيه مصدر `github` — بما في ذلك
> `extraKnownMarketplaces` و`/plugin marketplace add` — يجب أن تسمي قيمة `repo`
> مستودعاً واحداً.

> **التنفيذ الإلزامي** (v2.1.117+): يُفرض `blockedMarketplaces` و`strictKnownMarketplaces` في كل حدث من دورة حياة الإضافة — التثبيت، والتحديث، والتنشيط، والتحديث التلقائي — وليس فقط عند الإضافة الأولى. `strictKnownMarketplaces` للإدارة فقط.

مثال على `blockedMarketplaces` مع regex للمضيف/المسار (v2.1.119):

```json
{
  "blockedMarketplaces": [
    { "source": "hostPattern", "hostPattern": "^evil\\.example\\.com$" },
    { "source": "pathPattern", "pathPattern": "^/opt/approved/" }
  ]
}
```

#### `headersHelper` للسوق (v2.1.238)

يمكن لسوق `url` — أو لإدخال كتالوج فردي — تسمية أمر `headersHelper` الذي يولّد ترويسات HTTP المستخدمة لجلب الكتالوج وأي أرشيفات من نفس المصدر. هكذا يصادق السوق الخاص الموجود خلف خدمة إصدار الرموز دون سر ثابت في الإعدادات.

يعمل مساعد **إدخال الكتالوج** فقط عند التثبيت أو التحديث، وفقط بعد عرض أمره عليك: يطالب `claude plugin install` و`claude plugin update` بـ `[y/N]` قبل تشغيله. مرر `-y` للقبول دون مطالبة في الأتمتة.

### ميزات إضافية للسوق

- **شريط البحث في السوق (v2.1.172)**: عند تصفح إضافات سوق في `/plugin`، يتيح لك شريط البحث تصفية إضافات السوق بالاسم أو الكلمة المفتاحية — مفيد للأسواق الكبيرة حيث يكون تمرير القائمة الكاملة بطيئاً.
- **مهلة git الافتراضية**: زادت من 30 ثانية إلى 120 ثانية لمستودعات الإضافات الكبيرة
- **سجلات npm مخصصة**: يمكن للإضافات تحديد عناوين URL مخصصة لسجل npm لحل الاعتماديات
- **تثبيت الإصدار**: قفل الإضافات على إصدارات محددة لبيئات قابلة للتكرار
- **تكلفة السياق المتوقعة في جزء التصفح (v2.1.143)**: يعرض متصفح سوق `/plugin` تكلفة رموز السياق المتوقعة لكل دورة لكل إضافة — مجموع المهارات المحمّلة دائماً، والخطافات، وواصفات خادم MCP. استخدمه لتقدير حجم تبني الإضافة قبل التثبيت. نفس التوقع متاح بعد التثبيت عبر [`claude plugin details <name>`](#claude-plugin-details-name-v21139).
- **استنساخ الوحدات الفرعية للإضافات فقط (v2.1.295)**: عندما يستنسخ Claude Code مستودع سوق، يجلب فقط الوحدات الفرعية (git submodules) التي تحتوي على ملفات الإضافة (تحصل إضافة الجذر ذات `"source": "./"` على الكل أو لا شيء، ولا يجلب `--sparse`/`sparsePaths` أياً منها). كانت الإصدارات الأقدم تجلب كل وحدة فرعية وقد تتجاوز مهلة الاستنساخ.

مثال على صف التصفح مع عمود التكلفة:

```text
NAME              VERSION   AUTHOR     CTX/TURN   DESCRIPTION
code-reviewer     1.2.0     anthropic  +1,420     Multi-agent PR review
devops-toolkit    0.4.1     acme       +3,180     SRE playbooks, on-call helpers
docs-helper       0.9.0     community  +610       Doc-style guide enforcement
```

### مخطط تعريف السوق

تُعرَّف أسواق الإضافات في `.claude-plugin/marketplace.json`:

```json
{
  "name": "my-team-plugins",
  "owner": { "name": "my-org" },
  "plugins": [
    {
      "name": "code-standards",
      "source": "./plugins/code-standards",
      "description": "Enforce team coding standards",
      "version": "1.2.0",
      "author": { "name": "platform-team" }
    },
    {
      "name": "deploy-helper",
      "source": {
        "source": "github",
        "repo": "my-org/deploy-helper",
        "ref": "v2.0.0"
      },
      "description": "Deployment automation workflows"
    }
  ]
}
```

| الحقل | مطلوب | الوصف |
|-------|-------|-------|
| `name` | نعم | اسم السوق بصيغة kebab-case؛ اختر اسماً من غير المرجح أن يستخدمه مؤلفون آخرون، لأن المستخدم لا يمكنه إضافة سوقين بنفس الاسم |
| `owner` | نعم | المؤسسة أو المستخدم الذي يدير السوق: كائن يحتوي على `name` مطلوب (`email` و`url` اختياريان) |
| `plugins` | نعم | مصفوفة من إدخالات الإضافات |
| `plugins[].name` | نعم | اسم الإضافة (kebab-case) |
| `plugins[].source` | نعم | مصدر الإضافة (سلسلة مسار أو كائن مصدر) |
| `plugins[].description` | لا | وصف مختصر للإضافة |
| `plugins[].version` | لا | سلسلة الإصدار الدلالي (Semantic version) |
| `plugins[].author` | لا | مؤلف الإضافة: كائن يحتوي على `name` مطلوب (`email` و`url` اختياريان) |
| `renames` | لا | حقل سوق في المستوى الأعلى (وليس لكل إدخال): يربط اسم `name` سابق للإضافة باسمها الحالي (أو `null` إذا أُزيلت) لكي يهاجر المستخدمون تلقائياً (v2.1.193) |
| `plugins[].displayName` | لا | اسم مقروء بشرياً يظهر في واجهة المستخدم؛ لا يُستخدم للبحث (v2.1.143) |
| `plugins[].defaultEnabled` | لا | إذا كان `false`، تُثبَّت الإضافة معطلة حتى يختار المستخدم تفعيلها (v2.1.154) |

### أنواع مصادر الإضافات

يمكن جلب الإضافات من مواقع متعددة:

| المصدر | الصيغة | المثال |
|--------|--------|--------|
| **مسار نسبي** | سلسلة مسار | `"./plugins/my-plugin"` |
| **GitHub** | `{ "source": "github", "repo": "owner/repo" }` | `{ "source": "github", "repo": "acme/lint-plugin", "ref": "v1.0" }` |
| **عنوان Git URL** | `{ "source": "url", "url": "..." }` | `{ "source": "url", "url": "https://git.internal/plugin.git" }` |
| **مجلد فرعي في Git** | `{ "source": "git-subdir", "url": "...", "path": "..." }` | `{ "source": "git-subdir", "url": "https://github.com/org/monorepo.git", "path": "packages/plugin" }` |
| **npm** | `{ "source": "npm", "package": "..." }` | `{ "source": "npm", "package": "@acme/claude-plugin", "version": "^2.0" }` |
| **أرشيف (Archive)** (v2.1.224+) | `{ "source": "archive", "url": "..." }` | `{ "source": "archive", "url": "https://cdn.example.com/lint-plugin-1.2.0.zip", "sha256": "…" }` |
| **أمر (Command)** (v2.1.229+) | `{ "source": "command", "command": "..." }` | `{ "source": "command", "command": "acme-plugin-resolver --print-dir" }` |

تدعم مصادر GitHub وgit حقول `ref` (فرع/وسم) و`sha` (تجزئة الالتزام) الاختيارية لتثبيت الإصدار.

يقبل مصدر **السوق** (`github` أو `git`، في `extraKnownMarketplaces` أو بصيغة `owner/repo@ref` عند إضافة السوق) أيضاً `ref`: فرع أو وسم أو SHA الكامل بالأحرف الصغيرة لالتزام على فرع أو وسم. يتطلب التثبيت بـ SHA الإصدار v2.1.324 أو أحدث وفقاً لمرجع السوق (يدرجه سجل التغييرات في v2.1.325) ويُرفض لأسماء الأسواق المحجوزة مثل `claude-plugins-official`. لا تستطيع العملاء قبل ذلك الإصدار استنساخ مثل هذا التثبيت، لذا يتوقف السوق المثبت بهذه الطريقة عن التحميل هناك.

**أسماء المصادر المجردة و`metadata.pluginRoot` (v2.1.239)**: أصبح `metadata.pluginRoot` الخاص بالسوق ساري المفعول الآن — حيث يُحل اسم مصدر الإضافة المجرد في الكتالوج إلى مجلد تحت ذلك الجذر، بدلاً من الاضطرار إلى كتابته كمسار نسبي كامل في كل إدخال.

**المهارات المتزامنة من claude.ai (v2.1.239)**: تظهر الإضافات المتزامنة من claude.ai كـ `name@synced`. خاطبها بهذه الطريقة في `claude plugin enable <name>@synced` و`claude plugin disable <name>@synced`. لا تتجاوز الإضافة المتزامنة أبداً إضافة مثبتة بنفس الاسم — يتعايش الاثنان، متمايزين باللاحقة `@synced`.

#### مصدر `archive` (v2.1.224+)

ثبّت إضافة من ملف zip عبر HTTPS — بدون استنساخ git وبدون تثبيت npm.

```json
{
  "source": "archive",
  "url": "https://cdn.example.com/lint-plugin-1.2.0.zip",
  "sha256": "3b1f0c2e9a7d4f5b8c6e1a2d3f4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b"
}
```

| الحقل | مطلوب | ملاحظات |
|-------|-------|---------|
| `url` | نعم | **HTTPS فقط.** تُرفض عناوين `http://`، وloopback، وlink-local، ومضيفي البيانات الوصفية السحابية — ويُعاد التحقق منها في **كل قفزة إعادة توجيه (redirect hop)**، بحيث لا يمكن لإعادة التوجيه تهريبك إلى مضيف محظور |
| `sha256` | لا | 64 حرفاً ست عشرياً. عند عدم التطابق يفشل التثبيت برسالة `Plugin archive integrity check failed` |

الحد الأقصى للأرشيفات هو **256 MiB**. ثبّت `sha256` لأي شيء لم تبنه بنفسك — فبدونه، من يتحكم في عنوان URL يتحكم في الشيفرة التي تعمل في جلستك.

#### مصدر `command` (v2.1.229+)

دع أداة مثبتة محلياً تقرر مكان وجود الإضافة. مفيد عندما يعرف مدير حزم داخلي
بالفعل كيفية جلب إضافاتك وتنظيمها.

```json
{
  "source": "command",
  "command": "acme-plugin-resolver --print-dir",
  "timeout": 60,
  "mode": "copy"
}
```

العقد صارم: **يجب أن يطبع الأمر سطراً واحداً بالضبط على stdout ويخرج برمز
0.** ذلك السطر هو المسار المطلق لمجلد يحتوي على الإضافة الكاملة.

| الحقل | مطلوب | الافتراضي | ملاحظات |
|-------|-------|-----------|---------|
| `command` | نعم | — | الأمر المراد تشغيله |
| `timeout` | لا | `60` (ثانية) | الحد الأقصى 600 |
| `mode` | لا | `"copy"` | `"copy"` يأخذ لقطة من المجلد؛ `"link"` يربطه رمزياً، فتكون التعديلات حية |

يُعاد حل الأمر في كل جلسة وتُطبق النتيجة دون إعادة تشغيل.
يمكن للمؤسسات حظر هذا النوع من المصادر بالكامل عبر `disableCommandPluginSources`.

تشمل أسماء الأسواق المحجوزة الآن `first-party-plugins` و`healthcare` (v2.1.205) — وهي محجوزة للاستخدام الرسمي ولا يمكن المطالبة بها من قِبل سوق مخصص.

### طرق التوزيع

**GitHub (موصى به)**:
```bash
# Users add your marketplace
/plugin marketplace add owner/repo-name
```

**خدمات git الأخرى** (يلزم عنوان URL الكامل):
```bash
/plugin marketplace add https://gitlab.com/org/marketplace-repo.git
```

عناوين مستودعات `gitlab.com` المجردة — بما في ذلك المجموعات الفرعية المتداخلة — تُستنسخ بنفس طريقة عناوين
`github.com` (v2.1.232). **المخطط (scheme) إلزامي**: منذ v2.1.196 يُرفض العنوان المجرد
`gitlab.example.com/team/plugins` كاختصار `owner/repo` غير صالح، لذا استخدم
الصيغة الكاملة `https://gitlab.com/company/plugins.git`. أضاف v2.1.232 أيضاً تنقيح الأسرار لعائلة رموز GitLab
ومنح واجهة `glab` CLI نفس الحماية لوضع الحماية ومسارات بيانات الاعتماد
التي كانت لدى `gh` بالفعل.

**المستودعات الخاصة**: مدعومة عبر مساعدي بيانات اعتماد git أو متغيرات البيئة للرموز. يجب أن يكون لدى المستخدمين صلاحية قراءة للمستودع. عبر HTTPS، يوقف Claude Code مطالبات git وبرامج askpass (بما في ذلك `GIT_ASKPASS`)، لذا يجب أن تكون بيانات الاعتماد مخزنة مسبقاً، على سبيل المثال باستخدام `gh auth login` و`gh auth setup-git`.

**إرسال للدليل**: أرسل الإضافات إلى دليل Anthropic لتوزيع أوسع من بوابة المطورين على [claude.ai/directory/manage](https://claude.ai/directory/manage). لا يقبل السوق الرسمي لـ Anthropic، `claude-plugins-official`، الإرسالات عبر بوابة الدليل.

### إدارة الأسواق

```bash
# Marketplace CLI commands
claude plugin marketplace add <source>       # Add marketplace (GitHub, URL, local)
claude plugin marketplace update [name]      # Refresh catalog index
claude plugin marketplace remove <name>      # Remove marketplace
claude plugin marketplace list               # List configured marketplaces
```

> **مهم**: `marketplace update` ينعش فقط كتالوج الإضافات (ما هو متاح للتثبيت). ولا يُحدّث الإضافات المثبتة. استخدم `plugin update <name>` لتحديث إضافات مثبتة محددة.

### الوضع الصارم (Strict mode)

تحكّم في كيفية تفاعل تعريفات السوق مع ملفات `plugin.json` المحلية:

| الإعداد | السلوك |
|---------|--------|
| `strict: true` (الافتراضي) | ملف `plugin.json` المحلي هو المرجع المعتمد؛ إدخال السوق يكمّله |
| `strict: false` | إدخال السوق هو تعريف الإضافة بالكامل |

**قيود المؤسسة** مع `strictKnownMarketplaces`:

| القيمة | التأثير |
|--------|---------|
| غير معيّن | لا قيود — يمكن للمستخدمين إضافة أي سوق |
| مصفوفة فارغة `[]` | إغلاق تام — لا يُسمح بأي أسواق |
| مصفوفة من كائنات المصدر | قائمة سماح — يمكن إضافة الأسواق المطابقة فقط |

```json
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "my-org/*" },
    { "source": "github", "repo": "trusted-vendor/*" }
  ]
}
```

> **تحذير**: في الوضع الصارم مع `strictKnownMarketplaces`، يمكن للمستخدمين تثبيت الإضافات فقط من الأسواق المدرجة في قائمة السماح. وهذا مفيد لبيئات المؤسسات التي تتطلب توزيعاً متحكماً به للإضافات.

## تثبيت الإضافات ودورة حياتها

```mermaid
graph LR
    A["Discover"] -->|Browse| B["Marketplace"]
    B -->|Select| C["Plugin Page"]
    C -->|View| D["Components"]
    D -->|Install| E["/plugin install"]
    E -->|Extract| F["Configure"]
    F -->|Activate| G["Use"]
    G -->|Check| H["Update"]
    H -->|Available| G
    G -->|Done| I["Disable"]
    I -->|Later| J["Enable"]
    J -->|Back| G
```

## مقارنة ميزات الإضافات

| الميزة | أمر سلاش | مهارة | وكيل فرعي | إضافة |
|--------|----------|-------|-----------|-------|
| **التثبيت** | نسخ يدوي | نسخ يدوي | إعداد يدوي | أمر واحد |
| **وقت الإعداد** | 5 دقائق | 10 دقائق | 15 دقيقة | دقيقتان |
| **التجميع** | ملف واحد | ملف واحد | ملف واحد | متعدد |
| **إدارة الإصدارات** | يدوي | يدوي | يدوي | تلقائي |
| **مشاركة الفريق** | نسخ الملف | نسخ الملف | نسخ الملف | معرّف التثبيت |
| **التحديثات** | يدوي | يدوي | يدوي | متاحة تلقائياً |
| **الاعتماديات** | لا يوجد | لا يوجد | لا يوجد | قد تتضمن |
| **السوق** | لا | لا | لا | نعم |
| **التوزيع** | المستودع | المستودع | المستودع | السوق |

## أوامر CLI للإضافات

تتوفر جميع عمليات الإضافات كأوامر CLI:

```bash
claude plugin install <name>@<marketplace>   # Install from a marketplace
claude plugin uninstall <name>               # Remove a plugin
claude plugin update <name>                  # Update installed plugin to latest version
claude plugin list                           # List installed plugins
claude plugin enable <name>                  # Enable a disabled plugin
claude plugin disable <name>                 # Disable a plugin
claude plugin validate <path>                # Validate the plugin structure at <path>
claude plugin tag [path]                     # Create a {name}--v{version} release git tag (v2.1.118+)
claude plugin prune                          # Remove orphaned auto-installed plugin dependencies (v2.1.121+)
claude plugin uninstall <name> --prune       # Uninstall and cascade-clean orphaned dependencies (v2.1.121+)
claude plugin details <name>                 # Show inventory + projected per-turn token cost (v2.1.139+)
claude plugin configure <name>@<marketplace> # Show a plugin's options and which are unset; save values from stdin with --values-stdin (v2.1.285+)
claude plugin init <name>                    # Scaffold a new plugin (alias: claude plugin new)
```

**الأسماء البديلة (Aliases)**: `claude plugin new` لـ `init`، و`remove` / `rm` لـ `uninstall`، و`ls` لـ `list`، و`autoremove` لـ `prune`.

**خيارات (Flags) جديرة بالمعرفة:**

| الأمر | الخيار | الغرض |
|-------|--------|-------|
| `plugin init` | `--with <components...>` | إنشاء هيكل مجلدات مكونات محددة: `skills`، `agents`، `hooks`، `mcp`، `lsp`، `output-style`، `channel` |
| `plugin init` | `-f`, `--force` | الكتابة فوق مجلد `.claude-plugin/` موجود |
| `plugin install` | `--config <key=value>` | تعيين خيار `userConfig` عند التثبيت؛ منذ v2.1.285، يعيّن `<server>.<key>=<value>` إعداد خادم `.mcpb` MCP المجمّع الخاص به بحيث يبدأ دون زيارة `/plugin` → Configure |
| `plugin install` | `-y`, `--yes` | قبول الأوامر دون مطالبة تأكيد |
| `plugin list` | `--available` | سرد الإضافات المتاحة من الأسواق أيضاً (يتطلب `--json`) |
| `plugin tag` | `--push` | دفع الوسم إلى المستودع البعيد بعد إنشائه |
| `plugin tag` | `--dry-run` | طباعة ما سيتم وسمه دون إنشاء الوسم |
| `plugin validate` | `--strict` | معاملة التحذيرات كأخطاء |
| `plugin validate` | `--json` | إصدار تقرير تحقق مقروء آلياً (v2.1.259+) |

يفحص `claude plugin validate` أيضاً إدخالات `.mcp.json` (v2.1.281+) ويفشل عندما تكون مسارات `outputStyles` أو `themes` أو `monitors` أو `lspServers` مفقودة أو تشير إلى خارج مجلد الإضافة (v2.1.283+). كما يطبع كتلة `Advice`، مع سطر للصق، عندما لا يحتوي ملف README الخاص بالإضافة على سطر يثبتها من سوق؛ ولا تغير النصيحة النتيجة أو رمز الخروج، حتى مع `--strict` (v2.1.295+). ومنذ v2.1.323 يتحقق أيضاً من أنواع وحدة خطافات TypeScript الخاصة بالإضافة ويبلغ عن كل نتيجة كتحذير، لذا يفشل `--strict` عليها؛ ويسرد أسماء `$` التي يضيفها خطاف `engine.create` للتعديل أو يحجبها أو يستبدلها؛ ويفشل التعديل الذي لا يُكتب خطاف `engine.create` فيه بالصيغة الوحيدة المقبولة، بينما تستمر التعديلات المثبتة في التحميل. هذه الإضافات الثلاث مصدرها سجل التغييرات؛ ولم يدرجها مرجع CLI بعد. ومنذ v2.1.325، يتخطى تحميل الإضافات، ويبلغ `claude plugin validate` عن بعض المسارات والروابط غير الآمنة في مجلد الإضافة (مصدره سجل التغييرات).

مثال: يأخذ `claude plugin tag ./my-plugin` **مساراً** إلى الإضافة (وليس سلسلة إصدار). ينشئ وسم git بصيغة `{name}--v{version}` مشتقاً من `plugin.json`، مع التحقق من تطابق `plugin.json` وأي إدخال سوق محيط، وهو الطريقة الموصى بها لإصدار نسخ الإضافات للتوزيع.

يفيد `claude plugin prune` بعد تثبيت أو إلغاء تثبيت إضافات السوق التي جلبت اعتمادياتها الخاصة — حيث يزيل أي إضافات مثبتة تلقائياً تمت إزالة إضافتها الأم لاحقاً. ويفعل `plugin uninstall --prune` نفس التنظيف المتسلسل في خطوة واحدة.

> **فرض الاعتماديات (v2.1.143)**: **يرفض** `claude plugin disable <name>` إذا كانت إضافة ممكّنة أخرى لا تزال تعتمد على الهدف (لئلا ينكسر مخطط الاعتماديات). و**يفرض** `claude plugin enable <name>` تمكين الاعتماديات الانتقالية بعد مطالبة تأكيد واحدة بدلاً من طلب تمكين منفصل لكل منها. استخدم `claude plugin prune` لتنظيف الاعتماديات التي أُزيلت الإضافات المعتمدة عليها لاحقاً. ومنذ v2.1.319، يقوم `claude plugin update` و**Update now** في `/plugin` والتحديث التلقائي في الخلفية أيضاً بتثبيت الاعتماديات التي يضيفها إصدار الإضافة الجديد.

### `claude plugin details <name>` (v2.1.139+)

يطبع `claude plugin details <name>` جرد المكونات الكامل للإضافة — المهارات، والخطافات، وخوادم MCP، وخوادم LSP، والمراقبات الخلفية، وأوامر السلاش — بالإضافة إلى **تكلفة الرموز المتوقعة لكل دورة (ولكل استدعاء)**. استخدمه لتقدير حجم الإضافة قبل اعتمادها، خاصة مع النماذج محدودة السياق.

مثال على المخرجات (مختصر):

```text
plugin: code-reviewer (1.2.0)
skills:        3      hooks: 2      mcp: 1      lsp: 0      monitors: 0
commands:      /review, /security-review
projected ctx: +1,420 tokens per turn  ·  +9,800 tokens per /review invocation
```

أُضيفت خوادم LSP إلى جزء التفاصيل في v2.1.142. راجع أيضاً تكلفة السياق المتوقعة في جزء تصفح السوق (v2.1.143) المغطاة في [سوق الإضافات](#سوق-الإضافات).

### `claude plugin eval` (v2.1.269+)

يشغّل `claude plugin eval` مجموعة التقييم (eval suite) الخاصة بالإضافة ويبلغ عن نتائج مسجلة وقابلة للتكرار، حتى تتمكن من معرفة ما إذا كان التغيير في مهارة أو وكيل قد حسّنه بالفعل. تعود النتائج كـ JSON بالإضافة إلى تقرير HTML. ومنذ v2.1.283، يتطلب git 2.31 أو أحدث عندما يكون git مثبتاً.

```bash
claude plugin eval            # Run the plugin's eval suite
claude plugin eval --help     # Full option list
```

يبقي `--disallow-tools <tools…>` وحقل `disallowed_tools` لكل حالة الأدواتِ المدمجةَ مثل Agent خارج تشغيلات التقييم (v2.1.299).

### مخرجات مقروءة آلياً مع `--json` (v2.1.268+)

يُقبل `--json` في `install` و`uninstall` و`update` و`enable` و`disable`، مما يجعل إدارة الإضافات قابلة للبرمجة في CI. كما يحمل كل صف من `claude plugin list --json` حقلي `errorDetails` و`noteDetails`، بحيث تشرح الإضافة الفاشلة نفسها دون أمر ثانٍ. ومنذ v2.1.323، تحمل نتيجة `claude plugin install --json` أيضاً `unsetOptionCount`: عدد خيارات `userConfig` التي لم تُعيّن بعد (مصدره سجل التغييرات؛ ولا يدرجه تنسيق نتائج JSON في مرجع CLI بعد).

```bash
claude plugin install my-plugin@my-marketplace --json
claude plugin list --json
```

### قبول أمر محدد بـ `--accept-command` (v2.1.271+)

يقبل `--accept-command <sha256>` في `install` و`update` الأمرَ الذي عرضه تشغيل `--json` سابق بالضبط، بدلاً من `-y` الشامل.

```bash
claude plugin install my-plugin@my-marketplace --accept-command <sha256>
```

### التثبيت من سوق لم تضفه بعد (v2.1.275+)

في الجلسة، يسمي `/plugin install <plugin> --marketplace <source>` السوق مضمّناً ويعرض إضافته قبل التثبيت، لذا لم يعد اكتشاف السوق وإضافته خطوة منفصلة. ومن الصدفة (shell)، يفعل `claude plugin install <plugin> --marketplace <source>` الشيء نفسه (v2.1.292+): يضيف السوق إذا لزم الأمر، تحت نفس فحوصات السياسة مثل `claude plugin marketplace add`، ثم يثبّت الإضافة.

```bash
/plugin install deploy-helper --marketplace your-org/plugins
claude plugin install deploy-helper --marketplace your-org/plugins   # same, from your shell (v2.1.292+)
```

## طرق التثبيت

### من السوق
```bash
/plugin install plugin-name
# or from CLI:
claude plugin install plugin-name@marketplace-name
```

**هل يسري مفعوله فوراً؟** منذ **v2.1.221**، عادةً نعم — اقرأ السطر الأخير من
ملخص التثبيت:

| ملخص التثبيت يقول | ما يعنيه |
|---|---|
| `Plugin is now active.` | قام Claude Code بتفعيل الإضافة كجزء من التثبيت. لا شيء آخر لتفعله. |
| `Run /reload-plugins to activate.` | الإضافة مثبتة ولكنها ليست نشطة بعد — إما أن تفعيلها كان سيبطل ذاكرة التخزين المؤقت للمطالبة، أو أن محاولة التفعيل فشلت. |

قبل v2.1.221، لم يكن أي تثبيت يسري مفعوله في الجلسة الحالية حتى تشغّل
`/reload-plugins` أو تعيد التشغيل، لذا تصف الأدلة الأقدم تلك الخطوة بأنها غير مشروطة.

### التمكين / التعطيل (مع اكتشاف النطاق تلقائياً)
```bash
/plugin enable plugin-name
/plugin disable plugin-name
```

تُظهر واجهة `/plugin` الإضافات غير المستخدمة لتتمكن من تنظيفها (v2.1.187+). كما يعمل التمكين/التعطيل عندما يختلف `name` في `plugin.json` الخاص بالإضافة عن اسم إدخالها في السوق (v2.1.195+).

### سرد الإضافات المثبتة (v2.1.163)
تحقق من الإضافات النشطة في الجلسة الحالية:
```bash
/plugin list             # all installed plugins
/plugin list --enabled   # only enabled plugins
/plugin list --disabled  # only disabled plugins
```

### الإضافة المحلية (للتطوير)
```bash
# CLI flag for local testing (repeatable for multiple plugins)
claude --plugin-dir ./path/to/plugin
claude --plugin-dir ./plugin-a --plugin-dir ./plugin-b

# --plugin-dir also accepts a .zip archive path (v2.1.128+)
claude --plugin-dir ./my-plugin.zip

# Fetch a plugin .zip archive from a URL for the current session (v2.1.129+, repeatable)
claude --plugin-url https://example.com/releases/my-plugin-0.3.0.zip
```

> **تغييرات التحميل (v2.1.325)**: لم تعد مجلدات `.claude/skills` داخل إضافات `--plugin-dir` تُحمَّل من جلسة بدأت فوقها؛ ابدأ Claude Code في مجلد الإضافة بدلاً من ذلك (يضيف سجل التغييرات هذا؛ ولا تدرجه الوثائق بعد). كما تُفك حزم MCP للإضافات (`.mcpb`، `.dxt`) الآن في `mcpb/` تحت جذر الإضافات بدلاً من `.mcpb-cache` في مجلد الإضافة، بحيث تُحمَّل مجلدات الإضافات للقراءة فقط، وتُنزَّل الحزمة المجلوبة عبر URL مرة أخرى لمرة واحدة. وتؤرخ وثائق تحميل الإضافات مجلد `mcpb/` إلى v2.1.324؛ بينما يدرج سجل التغييرات التغيير في v2.1.325.

### من مستودع Git
```bash
/plugin marketplace add username/repo                    # Add the GitHub repo as a marketplace
/plugin install plugin-name@marketplace-name             # Then install a plugin from it
/plugin install plugin-name --marketplace username/repo  # Or both in one step (v2.1.275+)
```

## التحديث التلقائي

يمكن لـ Claude Code تحديث الأسواق وإضافاتها المثبتة تلقائياً عند بدء التشغيل.

| نوع السوق | التحديث التلقائي الافتراضي | كيفية التبديل |
|-----------|----------------------------|---------------|
| رسمي (`claude-plugins-official`) | ✅ ممكّن | `/plugin` ← Marketplaces ← Select |
| طرف ثالث / محلي | ❌ معطّل | نفس مسار الواجهة |

عند تشغيل التحديث التلقائي، يقوم Claude Code بما يلي:
1. تحديث كتالوج السوق
2. تحديث الإضافات المثبتة إلى أحدث الإصدارات
3. الإبلاغ عن النتيجة لكل إضافة: `Plugin is now active.` عندما يفعّلها Claude Code كجزء من التحديث، أو `Run /reload-plugins to activate.` عندما لا يفعل

### متغيرات البيئة

| المتغير | التأثير |
|---------|---------|
| `DISABLE_AUTOUPDATER=1` | تعطيل جميع التحديثات التلقائية (Claude Code + الإضافات) |
| `DISABLE_AUTOUPDATER=1` + `FORCE_AUTOUPDATE_PLUGINS=1` | الإبقاء على تحديثات الإضافات، وتعطيل تحديثات Claude Code |
| `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` | (v2.1.141+) إجبار `claude plugin install` على استنساخ مصادر إضافات GitHub عبر HTTPS بدلاً من SSH، حتى عندما يتوفر بعيد SSH. يُستخدم في مشغّلات CI أو الحاويات بدون مفاتيح SSH. |

```bash
# Disable all auto-updates
export DISABLE_AUTOUPDATER=1

# Keep plugin auto-updates only
export DISABLE_AUTOUPDATER=1
export FORCE_AUTOUPDATE_PLUGINS=1

# CI runner without SSH keys — force HTTPS for plugin installs
export CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1
claude plugin install code-review@claude-plugins-official
```

> **تحميل الإضافات في الجلسات البعيدة (v2.1.179)**: تم تحسين أداء تحميل الإضافات في الجلسات البعيدة في v2.1.179، بحيث تصبح الإضافات متاحة بشكل أسرع عند الاتصال بجلسة بعيدة.

## متى تنشئ إضافة

```mermaid
graph TD
    A["Should I create a plugin?"]
    A -->|Need multiple components| B{"Multiple commands<br/>or subagents<br/>or MCPs?"}
    B -->|Yes| C["✅ Create Plugin"]
    B -->|No| D["Use Individual Feature"]
    A -->|Team workflow| E{"Share with<br/>team?"}
    E -->|Yes| C
    E -->|No| F["Keep as Local Setup"]
    A -->|Complex setup| G{"Needs auto<br/>configuration?"}
    G -->|Yes| C
    G -->|No| D
```

### حالات استخدام الإضافات

| حالة الاستخدام | التوصية | السبب |
|----------------|---------|-------|
| **تأهيل الفريق** | ✅ استخدم إضافة | إعداد فوري، جميع الإعدادات |
| **إعداد إطار العمل** | ✅ استخدم إضافة | تجمع أوامر خاصة بإطار العمل |
| **معايير المؤسسة** | ✅ استخدم إضافة | توزيع مركزي، تحكم في الإصدارات |
| **أتمتة المهام السريعة** | ❌ استخدم أمراً | تعقيد مبالغ فيه |
| **خبرة مجال واحد** | ❌ استخدم مهارة | ثقيلة جداً، استخدم مهارة بدلاً من ذلك |
| **تحليل متخصص** | ❌ استخدم وكيلاً فرعياً | أنشئه يدوياً أو استخدم مهارة |
| **الوصول للبيانات الحية** | ❌ استخدم MCP | مستقل، لا تجمّعه |

## اختبار الإضافة

قبل النشر، اختبر إضافتك محلياً باستخدام خيار CLI `--plugin-dir` (قابل للتكرار لعدة إضافات):

```bash
claude --plugin-dir ./my-plugin
claude --plugin-dir ./my-plugin --plugin-dir ./another-plugin

# --plugin-dir accepts .zip archives in addition to directories (v2.1.128+)
claude --plugin-dir ./my-plugin.zip

# --plugin-url fetches a plugin .zip from a URL for this session (v2.1.129+, repeatable)
claude --plugin-url https://example.com/releases/my-plugin-0.3.0.zip
```

يشغّل هذا Claude Code مع تحميل إضافتك، مما يتيح لك:
- التحقق من توفر جميع أوامر السلاش
- اختبار عمل الوكلاء الفرعيين والوكلاء بشكل صحيح
- التأكد من اتصال خوادم MCP بشكل سليم
- التحقق من تنفيذ الخطافات
- فحص إعدادات خوادم LSP
- التحقق من عدم وجود أي أخطاء في الإعداد

## إعادة التحميل السريع (Hot-Reload)

تدعم الإضافات إعادة التحميل السريع أثناء التطوير. عندما تعدّل ملفات الإضافة، يمكن لـ Claude Code اكتشاف التغييرات تلقائياً. يمكنك أيضاً فرض إعادة التحميل باستخدام:

```bash
/reload-plugins
```

يعيد هذا قراءة جميع ملفات بيان الإضافات، والأوامر، والوكلاء، والمهارات، والخطافات، وإعدادات MCP/LSP دون إعادة تشغيل الجلسة.

## الإعدادات المُدارة للإضافات

يمكن للمسؤولين التحكم في سلوك الإضافات عبر المؤسسة باستخدام الإعدادات المُدارة:

| الإعداد | الوصف |
|---------|-------|
| `enabledPlugins` | قائمة سماح بالإضافات الممكّنة افتراضياً |
| `enabledPlugins` (معيّن إلى `false`) | حظر إضافة: `"enabledPlugins": { "<plugin>@<marketplace>": false }` في الإعدادات المُدارة يمنع تثبيتها في كل نطاق ويخفيها من السوق |
| `extraKnownMarketplaces` | إضافة مصادر أسواق إضافية تتجاوز الافتراضيات. من الإعدادات المُدارة (v2.1.321+)، لا يمكن إضافة اسم مصرّح عنه من مصدر آخر، ويُخفى الإدخال من مكان آخر، وتُعاد تثبيت الإضافات التي يسردها السوق المصرّح عنه منه؛ وبعد الاستحواذ من مصدر غير مصرّح عنه، تُوضع البيانات المحفوظة جانباً لمدة `cleanupPeriodDays`، والخيارات والأسرار حتى `claude plugin restore-set-aside` |
| `strictKnownMarketplaces` | تقييد الأسواق التي يُسمح للمستخدمين بإضافتها (للإدارة فقط؛ يُفرض في كل حدث من دورة حياة الإضافة منذ v2.1.117) |
| `blockedMarketplaces` | قائمة حظر للأسواق؛ تُفرض في كل حدث من دورة حياة الإضافة منذ v2.1.117؛ تدعم حقلي regex `hostPattern` / `pathPattern` منذ v2.1.119 |
| `allowedChannelPlugins` | قائمة سماح لإضافات [القنوات](https://code.claude.com/docs/en/channels) التي قد تدفع رسائل إلى الجلسات (تسمي الإدخالات `marketplace` و`plugin`) |
| `disableCommandPluginSources` | حظر نوع مصدر الإضافة `command` على مستوى المؤسسة (v2.1.229+) |

> **أسماء بديلة أسهل (v2.1.232)**: يُقبل `additionalMarketplaces` كاسم بديل لـ
> `extraKnownMarketplaces`، و`allowedMarketplaces` لـ `strictKnownMarketplaces`.
> يدرج مرجع الإعدادات الرسمي كليهما تحت
> [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases).
> تتجاهل الإصدارات الأقدم الأسماء البديلة، لذا فإن المفاتيح القياسية آمنة للاستمرار في استخدامها.

> **أحرف البدل للمالك (v2.1.223+)**: يسمح إدخال `"owner/*"` أو يحظر كل مستودع سوق
> تحت مالك GitHub واحد. **يُقبل فقط في `strictKnownMarketplaces` و
> `blockedMarketplaces`.** في أي مكان آخر يظهر فيه مصدر `github` — بما في ذلك
> `extraKnownMarketplaces` و`/plugin marketplace add` — يجب أن تسمي قيمة `repo`
> مستودعاً واحداً.

> **إضافات المؤسسة و`pluginDigests`**: أصبحت إضافات السوق البعيد التي تصرّح عنها الإعدادات المُدارة وتمكّنها وتدرجها في `prependPlugins` أو `appendPlugins` تُعد الآن تابعة للمؤسسة. تؤرخ وثائق إدارة التعديلات هذا إلى v2.1.324؛ بينما يدرجه سجل التغييرات في v2.1.325. وأصبح `pluginDigests` مهملاً ومُتجاهلاً منذ v2.1.325؛ يضيف سجل التغييرات هذا، ولا تدرجه الوثائق بعد.

يمكن تطبيق هذه الإعدادات على مستوى المؤسسة عبر ملفات الإعدادات المُدارة ولها الأولوية على إعدادات مستوى المستخدم.

## أمان الإضافات

**يتجاهل** الوكلاء الفرعيون للإضافات مفاتيح الواجهة الأمامية (frontmatter) التالية (يظل الوكيل يُحمَّل؛ لكن المفاتيح ليس لها تأثير):

- `hooks` -- لا يمكن للوكلاء الفرعيين تسجيل معالجات أحداث
- `mcpServers` -- لا يمكن للوكلاء الفرعيين إعداد خوادم MCP
- `permissionMode` -- لا يمكن للوكلاء الفرعيين تجاوز نموذج الأذونات
- `initialPrompt` -- لا يمكن لوكلاء الإضافات إرسال مطالبة أولى تلقائياً

لا يمكن لملف وكيل إضافة خطافات أو خوادم MCP بمفرده؛ اشحنها كخطافات وخوادم MCP على مستوى الإضافة بدلاً من ذلك. كما يُتجاهل حقل `name` في الواجهة الأمامية إذا تجاوز 256 حرفاً، ويُسمى الوكيل باسم ملفه.

## نشر إضافة

**خطوات النشر:**

1. أنشئ هيكل الإضافة مع جميع المكونات
2. اكتب ملف البيان `.claude-plugin/plugin.json`
3. أنشئ `README.md` مع التوثيق
4. اختبر محلياً باستخدام `claude --plugin-dir ./my-plugin`
5. ضع وسماً للإصدار باستخدام `claude plugin tag ./my-plugin` (v2.1.118+) — يأخذ **مسار** الإضافة وينشئ وسم git بصيغة `{name}--v{version}` مشتقاً من `plugin.json`
6. أرسلها إلى سوق الإضافات
7. احصل على المراجعة والموافقة
8. تُنشر في السوق
9. يمكن للمستخدمين التثبيت بأمر واحد

**مثال على التقديم:**

````markdown
# PR Review Plugin

## Description
Complete PR review workflow with security, testing, and documentation checks.

## What's Included
- 3 slash commands for different review types
- 3 specialized subagents
- GitHub MCP integration
- A pre-review hook that checks the git repository

## Installation
```bash
claude --plugin-dir ./07-plugins/pr-review
```

## Features
✅ Security analysis
✅ Test coverage checking
✅ Documentation verification
✅ Code quality assessment
✅ Performance impact analysis

## Usage
```text
/pr-review:review-pr
/pr-review:check-security
/pr-review:check-tests
```

## Requirements
- Claude Code 2.1+
- Node.js and Docker
- A GitHub personal access token in `GITHUB_TOKEN`
````

## الإضافة مقابل الإعداد اليدوي

**الإعداد اليدوي (ساعتان+):**
- تثبيت أوامر السلاش واحداً تلو الآخر
- إنشاء الوكلاء الفرعيين بشكل فردي
- إعداد خوادم MCP بشكل منفصل
- إعداد الخطافات يدوياً
- توثيق كل شيء
- المشاركة مع الفريق (مع الأمل أن يقوموا بالإعداد بشكل صحيح)

**مع الإضافة (دقيقتان):**
```bash
claude --plugin-dir ./07-plugins/pr-review
# ✅ Everything installed and configured
# ✅ Ready to use immediately
# ✅ Team can reproduce exact setup
```

## أفضل الممارسات

### ما يجب فعله ✅
- استخدم أسماء إضافات واضحة ووصفية
- ضمّن ملف README شاملاً
- رقّم إصدار إضافتك بشكل صحيح (semver)
- اختبر جميع المكونات معاً
- وثّق المتطلبات بوضوح
- قدّم أمثلة استخدام
- ضمّن معالجة الأخطاء
- أضف وسوماً مناسبة للاكتشاف
- حافظ على التوافق مع الإصدارات السابقة
- أبقِ الإضافات مركزة ومتماسكة
- ضمّن اختبارات شاملة
- وثّق جميع الاعتماديات

### ما يجب تجنبه ❌
- لا تجمّع ميزات غير مرتبطة ببعضها
- لا تضمّن بيانات الاعتماد بشكل ثابت في الشيفرة
- لا تتخطَّ الاختبار
- لا تنسَ التوثيق
- لا تنشئ إضافات مكررة
- لا تتجاهل ترقيم الإصدارات
- لا تعقّد اعتماديات المكونات بشكل مفرط
- لا تنسَ معالجة الأخطاء بسلاسة

## تعليمات التثبيت

### التثبيت من السوق

1. **تصفح الإضافات المتاحة** (يسرد تبويب **Discover** الإضافات من أسواقك؛ بينما يعرض `/plugin list` الإضافات المثبتة فقط):
   ```bash
   /plugin
   ```

2. **عرض تفاصيل الإضافة:** اختر الإضافة في تبويب **Discover** لفتح تفاصيلها. (يعمل `claude plugin details plugin-name` فقط بمجرد تحميل الإضافة: مثبتة، أو ممررة عبر `--plugin-dir`.)

3. **تثبيت إضافة:**
   ```bash
   /plugin install plugin-name
   ```

### التثبيت من مسار محلي

```bash
# /plugin install needs name@marketplace; a path target reports "marketplace not found"
claude --plugin-dir ./path/to/plugin-directory
```

### التثبيت من GitHub

```bash
/plugin marketplace add username/repo                    # Add the GitHub repo as a marketplace
/plugin install plugin-name@marketplace-name             # Then install a plugin from it
/plugin install plugin-name --marketplace username/repo  # Or both in one step (v2.1.275+)
```

### سرد الإضافات المثبتة

```bash
/plugin list             # all installed plugins
/plugin list --enabled   # only enabled plugins
/plugin list --disabled  # only disabled plugins
```

### تحديث إضافة

استخدم صيغة CLI — فهي الصيغة الموثقة تحت [`plugin update`](https://code.claude.com/docs/en/plugins-reference) وهي التي يوجهك إليها Claude Code نفسه عند توفر تحديث:

```bash
claude plugin update plugin-name
```

### تعطيل/تمكين إضافة

```bash
# Temporarily disable
/plugin disable plugin-name

# Re-enable
/plugin enable plugin-name
```

### إلغاء تثبيت إضافة

```bash
/plugin uninstall plugin-name
```

## مفاهيم ذات صلة

تعمل ميزات Claude Code التالية جنباً إلى جنب مع الإضافات:

- **[أوامر السلاش](../01-slash-commands/)** - أوامر فردية مجمّعة في الإضافات
- **[الذاكرة](../02-memory/)** - سياق دائم للإضافات
- **[المهارات](../03-skills/)** - خبرة مجالية يمكن تغليفها في إضافات
- **[الوكلاء الفرعيون](../04-subagents/)** - وكلاء متخصصون مضمّنون كمكونات للإضافة
- **[خوادم MCP](../05-mcp/)** - تكاملات بروتوكول سياق النموذج المجمّعة في الإضافات
- **[الخطافات (Hooks)](../06-hooks/)** - معالجات الأحداث التي تطلق سير عمل الإضافات

## مثال كامل لسير العمل

### سير العمل الكامل لإضافة PR Review

```
1. User: /pr-review:review-pr

2. Plugin executes:
   ├── pre-review.js hook (UserPromptExpansion) validates git repo
   ├── GitHub MCP fetches PR data
   ├── security-reviewer subagent analyzes security
   ├── test-checker subagent verifies coverage
   └── performance-analyzer subagent checks performance

3. Results synthesized and presented:
   ✅ Security: No critical issues
   ⚠️  Testing: Coverage 65% (recommend 80%+)
   ✅ Performance: No significant impact
   📝 12 recommendations provided
```

## استكشاف الأخطاء وإصلاحها

### الإضافة لا تُثبَّت
- تحقق من توافق إصدار Claude Code: `claude --version`
- تحقق من صحة صياغة `plugin.json` باستخدام أداة فحص JSON
- تحقق من الاتصال بالإنترنت (للإضافات البعيدة)
- راجع الأذونات: `ls -la plugin/`

### المكونات لا تُحمَّل
- تحقق من تطابق المسارات في `plugin.json` مع هيكل المجلدات الفعلي
- تحقق من أذونات الملفات: `chmod +x scripts/`
- راجع صياغة ملفات المكونات
- تحقق من جرد المكونات: `claude plugin details plugin-name`

### فشل اتصال MCP
- تحقق من تعيين متغيرات البيئة بشكل صحيح
- تحقق من تثبيت خادم MCP وصحته
- تحقق من حالة خادم MCP باستخدام `/mcp`
- راجع إعدادات MCP في ملف `.mcp.json` الخاص بالإضافة

### الأوامر غير متاحة بعد التثبيت
- تأكد من تثبيت الإضافة بنجاح: `/plugin list`
- تحقق مما إذا كانت الإضافة ممكّنة: `/plugin list --enabled`
- تحقق مما إذا كانت نشطة بعد — راجع إرشادات ملخص التثبيت في [طرق التثبيت](#طرق-التثبيت): `Plugin is now active.` لا يحتاج إجراءً، و`Run /reload-plugins to activate.` يعني تشغيل ذلك الأمر (لا يلزم إعادة التشغيل)
- تحقق من وجود تعارضات في الأسماء مع الأوامر الحالية

### الإضافة تعرض الإصدار `unknown`

إذا عرض `claude plugin list` القيمة `Version: unknown` لإضافة مصدرها git، فحدّث Claude Code إلى v2.1.302+ (`claude update`)، ثم شغّل `claude plugin marketplace update <marketplace>` و`claude plugin update <plugin>@<marketplace>`. يعيد `plugin update` كتابة نطاق واحد في كل تشغيل، لذا أعد تشغيله مع `--scope project` (أو قيمة `Scope:` الأخرى في الكتلة) لأي كتلة لا تزال تعرض `unknown`.

### مشكلات تنفيذ الخطافات
- تحقق من أن ملفات الخطافات لديها الأذونات الصحيحة
- تحقق من صياغة الخطاف وأسماء الأحداث
- راجع سجلات الخطافات لتفاصيل الأخطاء
- اختبر الخطافات يدوياً إن أمكن

## موارد إضافية

- [التوثيق الرسمي للإضافات](https://code.claude.com/docs/en/plugins)
- [اكتشاف الإضافات](https://code.claude.com/docs/en/discover-plugins)
- [أسواق الإضافات](https://code.claude.com/docs/en/plugin-marketplaces)
- [مرجع الإضافات](https://code.claude.com/docs/en/plugins-reference)
- [مرجع خادم MCP](https://modelcontextprotocol.io/)
- [دليل إعداد الوكلاء الفرعيين](../04-subagents/README.md)
- [مرجع نظام الخطافات](../06-hooks/README.md)

---

**آخر تحديث**: 14 نوفمبر 2026
**إصدار Claude Code**: 2.1.325
**المصادر**:
- https://code.claude.com/docs/en/plugins
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/changelog#2-1-172
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/plugin-marketplaces
- https://code.claude.com/docs/en/discover-plugins.md
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.118
- https://github.com/anthropics/claude-code/releases/tag/v2.1.131
- https://github.com/anthropics/claude-code/releases/tag/v2.1.138
- https://github.com/anthropics/claude-code/releases/tag/v2.1.139
- https://github.com/anthropics/claude-code/releases/tag/v2.1.141
- https://github.com/anthropics/claude-code/releases/tag/v2.1.142
- https://github.com/anthropics/claude-code/releases/tag/v2.1.143
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/model-config
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/plugins/cli-reference
- https://code.claude.com/docs/en/plugin-evals
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/plugins/install
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/plugins/mods/overview
- https://code.claude.com/docs/en/plugins/mods/create
- https://code.claude.com/docs/en/plugins/mods/reference
- https://github.com/anthropics/claude-code/releases/tag/v2.1.287
- https://github.com/anthropics/claude-code/releases/tag/v2.1.292
- https://code.claude.com/docs/en/plugins-reference#monitors
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://code.claude.com/docs/en/plugins/marketplace-reference
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/plugins/components
- https://code.claude.com/docs/en/plugins/publish
- https://code.claude.com/docs/en/plugins/overview
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://code.claude.com/docs/en/plugins/components#executables
- https://code.claude.com/docs/en/plugins/security
- https://code.claude.com/docs/en/changelog#2-1-310
- https://code.claude.com/docs/en/plugins/components#monitors
- https://code.claude.com/docs/en/plugins/manifest-reference#monitors
- https://code.claude.com/docs/en/settings-reference#what-runs-under-allowmanagedhooksonly
- https://code.claude.com/docs/en/plugins/loading#skills-directory-plugins-blocked-by-managed-settings
- https://code.claude.com/docs/en/plugins/org#keep-skills-directory-plugins-loading
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/plugins/mods/events#change-or-refuse-a-settings-read
- https://code.claude.com/docs/en/plugins/mods/events#check-whether-a-tool-call-is-read-only
- https://code.claude.com/docs/en/plugins/mods/gallery#draw-an-image-inside-tmux
- https://code.claude.com/docs/en/plugins/mods/admin#know-what-happens-by-default
- https://code.claude.com/docs/en/plugins/create-marketplace#keep-unused-submodules-out-of-the-clone
- https://code.claude.com/docs/en/plugins/marketplace-reference#git-submodules-in-the-marketplace-repository
- https://code.claude.com/docs/en/plugins/troubleshooting#a-plugin-installed-from-a-git-repository-shows-version-unknown
- https://code.claude.com/docs/en/plugins/host-marketplace
- https://code.claude.com/docs/en/plugins/components#frontmatter-fields-in-plugin-agents
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces#deprecated-claude-code-plugins-marketplace
- https://code.claude.com/docs/en/github-actions#run-a-skill
- https://code.claude.com/docs/en/plugins/cli-reference#advice-on-the-readme
- https://code.claude.com/docs/en/plugins/create-marketplace#host-your-marketplace
- https://code.claude.com/docs/en/plugins/mods/create#ask-claude-for-a-mod
- https://code.claude.com/docs/en/plugins/mods/create#sessions-where-a-mod-claude-writes-cant-load
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/plugins/org#require-a-marketplace-and-its-plugins
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/plugins/troubleshooting#language-server-doesnt-start
- https://code.claude.com/docs/en/plugins/marketplace-reference#marketplace-sources
- https://code.claude.com/docs/en/plugins/loading#find-plugins-on-disk
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/plugins/mods/admin#install-your-organizations-mods
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
