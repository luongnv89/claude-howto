<!-- i18n-source: 07-plugins/README.md -->
<!-- i18n-source-sha: 63a1416 -->
<!-- i18n-date: 2026-04-09 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Плагіни Claude Code

Ця папка містить повні приклади плагінів, які обʼєднують кілька функцій Claude Code у цілісні пакети, що встановлюються однією командою.

## Огляд

Плагіни Claude Code — це обʼєднані колекції кастомізацій (слеш-команди, субагенти, MCP-сервери та хуки), які встановлюються однією командою. Вони є механізмом розширення найвищого рівня — поєднуючи кілька функцій у цілісні пакети, якими можна ділитися.

## Архітектура плагінів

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

## Процес завантаження плагіна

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

## Типи та дистрибуція плагінів

| Тип | Область | Спільний | Авторитет | Приклади |
|-----|---------|----------|-----------|----------|
| Офіційний | Глобальний | Усі користувачі | Anthropic | PR Review, Security Guidance |
| Спільнота | Публічний | Усі користувачі | Спільнота | DevOps, Data Science |
| Організація | Внутрішній | Члени команди | Компанія | Внутрішні стандарти, інструменти |
| Персональний | Індивідуальний | Один користувач | Розробник | Кастомні робочі процеси |

## Структура визначення плагіна

Маніфест плагіна використовує формат JSON у файлі `.claude-plugin/plugin.json`:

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

## Приклад структури плагіна

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json       # Маніфест (назва, опис, версія, автор)
├── commands/             # Навички як Markdown-файли
│   ├── task-1.md
│   ├── task-2.md
│   └── workflows/
├── agents/               # Визначення кастомних агентів
│   ├── specialist-1.md
│   ├── specialist-2.md
│   └── configs/
├── skills/               # Навички агентів з файлами SKILL.md
│   ├── skill-1/
│   │   └── SKILL.md
│   └── skill-2/
│       └── SKILL.md
├── hooks/                # Обробники подій у hooks.json
│   └── hooks.json
├── .mcp.json             # Конфігурації MCP-серверів
├── .lsp.json             # Конфігурації LSP-серверів для інтелектуальної роботи з кодом
├── bin/                  # Виконувані файли, додані до PATH інструменту Bash поки плагін увімкнено
├── settings.json         # Стандартні налаштування при увімкненні плагіна (діє лише ключ `agent`, і цей ключ застарілий з v2.1.323)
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

### Конфігурація LSP-сервера

Плагіни можуть включати підтримку Language Server Protocol (LSP — протокол мовного сервера) для інтелектуальної роботи з кодом у реальному часі. LSP-сервери надають діагностику, навігацію по коду та інформацію про символи під час роботи.

**Розташування конфігурації**:
- Файл `.lsp.json` у кореневому каталозі плагіна
- Інлайн-ключ `lsp` у `plugin.json`

#### Довідник полів

| Поле | Обовʼязкове | Опис |
|------|-------------|------|
| `command` | Так | Бінарний файл LSP-сервера (має бути в PATH) |
| `extensionToLanguage` | Так | Відповідність розширень файлів ідентифікаторам мов |
| `args` | Ні | Аргументи командного рядка для сервера |
| `transport` | Ні | Метод комунікації: `stdio` (за замовчуванням) або `socket` |
| `env` | Ні | Змінні оточення для процесу сервера |
| `initializationOptions` | Ні | Опції, що надсилаються під час ініціалізації LSP |
| `settings` | Ні | Конфігурація робочого простору, що передається серверу |
| `workspaceFolder` | Ні | Перевизначення шляху до папки робочого простору |
| `startupTimeout` | Ні | Максимальний час (мс) очікування запуску сервера |
| `shutdownTimeout` | Ні | Максимальний час (мс) для коректного завершення |
| `restartOnCrash` | Ні | Автоматичний перезапуск при збої сервера |
| `maxRestarts` | Ні | Максимальна кількість спроб перезапуску |

#### Приклади конфігурацій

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

#### Доступні LSP-плагіни

Офіційний маркетплейс включає попередньо налаштовані LSP-плагіни:

| Плагін | Мова | Бінарний файл сервера | Команда встановлення |
|--------|------|----------------------|---------------------|
| `pyright-lsp` | Python | `pyright-langserver` | `pip install pyright` |
| `typescript-lsp` | TypeScript/JavaScript | `typescript-language-server` | `npm install -g typescript-language-server typescript` |
| `rust-analyzer-lsp` | Rust | `rust-analyzer` | Встановлення через `rustup component add rust-analyzer` |

#### Можливості LSP

Після налаштування LSP-сервери надають:

- **Миттєва діагностика** — помилки та попередження зʼявляються одразу після редагування
- **Навігація по коду** — перехід до визначення, пошук посилань, реалізацій
- **Інформація при наведенні** — сигнатури типів та документація при наведенні курсора
- **Список символів** — перегляд символів у поточному файлі або робочому просторі

Якщо мовний сервер плагіна не може запуститися, вкладка **Errors** у `/plugin` показує збій і його причину, а з v2.1.323 Claude Code також показує попередження, яке називає сервер і те, що варто перевірити.

## Опції плагіна (v2.1.83+)

Плагіни можуть оголошувати користувацькі опції в маніфесті через `userConfig`. Значення з позначкою `sensitive: true` зберігаються у системному сховищі ключів (keychain), а не в текстових файлах налаштувань:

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

## Постійні дані плагіна (`${CLAUDE_PLUGIN_DATA}`) (v2.1.78+)

Плагіни мають доступ до каталогу постійного стану через змінну оточення `${CLAUDE_PLUGIN_DATA}`. Цей каталог є унікальним для кожного плагіна та зберігається між сесіями, що робить його придатним для кешів, баз даних та іншого постійного стану:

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

Каталог (`~/.claude/plugins/data/<id>/`) створюється під час першого звернення до нього та зберігається між оновленнями плагіна. Він видаляється, коли ви видаляєте плагін з останнього місця, де його встановлено (якщо не передати `--keep-data`).

## Інлайн-плагін через налаштування (`source: 'settings'`) (v2.1.80+)

Плагіни можна визначати інлайн у файлах налаштувань як записи маркетплейсу з полем `source: 'settings'`. Це дозволяє вбудовувати визначення плагіна безпосередньо, без окремого репозиторію або маркетплейсу. Оголосіть його в `extraKnownMarketplaces.<name>.source`; `name` має збігатися з ключем маркетплейсу, а його плагіни мають посилатися на зовнішні джерела, як-от GitHub або npm (відносні шляхи відхиляються):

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

## Налаштування плагіна

Плагіни можуть постачатися з файлом `settings.json` для стандартної конфігурації. Діє лише ключ `agent`; усі інші ключі відкидаються. v2.1.323 прибрала налаштування `subagentStatusLine`, тож рядки субагентів завжди мають стандартний вигляд, а файл налаштувань, у якому цей ключ ще є, завантажується як раніше. `agent` приймає імʼя одного з агентів плагіна і запускає його як основний потік. З v2.1.323 цей ключ застарілий: він і далі діє, але Claude Code попереджає про нього під час запуску, у `claude plugin list` і в `claude plugin validate`:

```json
{
  "agent": "specialist-1"
}
```

Коли плагін включає `settings.json`, його стандартні значення застосовуються при встановленні. Користувачі можуть перевизначити ці налаштування у своїй конфігурації проєкту або користувача.

## Автономний vs плагін-підхід

| Підхід | Назви команд | Конфігурація | Найкраще для |
|--------|-------------|--------------|--------------|
| **Автономний** | `/hello` | Ручне налаштування в CLAUDE.md | Персональне, специфічне для проєкту |
| **Плагіни** | `/plugin-name:hello` | Автоматичне через plugin.json | Поширення, дистрибуція, командна робота |

Використовуйте **автономні слеш-команди** для швидких персональних робочих процесів. Використовуйте **плагіни**, коли хочете обʼєднати кілька функцій, поділитися з командою або опублікувати для дистрибуції.

## Практичні приклади

### Приклад 1: Плагін PR Review

**Файл:** `.claude-plugin/plugin.json`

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

**Файл:** `commands/review-pr.md`

Цей файл стає командою `/pr-review:review-pr`: `name` плагіна плюс імʼя файлу.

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

**Файл:** `agents/security-reviewer.md`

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

**Файл:** `hooks/hooks.json`

Запускає `hooks/pre-review.js`, коли користувач вводить одну з команд плагіна. Скрипт блокує команду поза git-репозиторієм (код виходу 2). Matcher перевіряється на `command_name`, яке для команди плагіна в Claude Code 2.1.322 мало вигляд `pr-review:review-pr`; він також приймає просту форму `review-pr`. `args` (exec-форма) передає шлях до скрипта одним аргументом, тож лапки не потрібні:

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

**Файл:** `.mcp.json`

Оголошує офіційний MCP-сервер GitHub у режимі лише для читання, з токеном із `GITHUB_TOKEN`. Образ закріплено на тезі [релізу v2.1.0](https://github.com/github/github-mcp-server/releases/tag/v2.1.0), тож він змінюється лише тоді, коли ви змінюєте тег або видавець повторно публікує його. Закріплення за digest суворіше: замініть `:v2.1.0` на `@sha256:f6056fc10bfffcc8c81a6417a2e9ca12808647e8dd6049642a4feaadee0e0f8a` — digest v2.1.0 станом на 2026-11-12. Файл закріплює тег:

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

**Встановлення:**

```bash
claude plugin validate ./07-plugins/pr-review
claude --plugin-dir ./07-plugins/pr-review

# Loads:
# ✅ 3 slash commands: /pr-review:review-pr, /pr-review:check-security, /pr-review:check-tests
# ✅ 3 subagents
# ✅ 1 MCP server: plugin:pr-review:github
# ✅ 1 hook: UserPromptExpansion → pre-review.js
```

### Приклад 2: Плагін DevOps

**Компоненти:**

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

`hooks/hooks.json` запускає `pre-deploy.js` перед кожним викликом Bash і `post-deploy.js` після нього. Скрипти читають команду з JSON-входу хука й діють лише на команди розгортання, як-от `kubectl apply` чи `deploy.sh`. `pre-deploy.js` завершується з кодом 2, щоб заблокувати розгортання, коли `kubectl` не може дістатися кластера. Плагін не має MCP-сервера: хуки та скрипти викликають `kubectl` напряму.

### Приклад 3: Плагін документації

**Обʼєднані компоненти:**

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

## Маркетплейс плагінів

Офіційний каталог плагінів, керований Anthropic — `anthropics/claude-plugins-official`. Адміністратори підприємств також можуть створювати приватні маркетплейси для внутрішньої дистрибуції.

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

### Конфігурація маркетплейсу

Підприємства та просунуті користувачі можуть контролювати поведінку маркетплейсу через налаштування:

| Налаштування | Опис |
|-------------|------|
| `extraKnownMarketplaces` | Додати додаткові джерела маркетплейсу крім стандартних |
| `strictKnownMarketplaces` | Контролювати, які маркетплейси дозволено додавати користувачам |
| `enabledPlugins` (значення `false`) | Блокування конкретного плагіна: `"enabledPlugins": { "<plugin>@<marketplace>": false }` у керованих налаштуваннях блокує встановлення в усіх областях і приховує плагін у маркетплейсі |

> **Дружніші аліаси (v2.1.232)**: `additionalMarketplaces` приймається як аліас для `extraKnownMarketplaces`, а `allowedMarketplaces` — для `strictKnownMarketplaces`. Офіційна довідка з налаштувань наводить обидва в розділі [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases). Старіші версії ігнорують аліаси, тож канонічні ключі безпечно використовувати й далі.

> **Шаблони власника (v2.1.223+)**: запис `"owner/*"` дозволяє або блокує всі репозиторії маркетплейсів під одним власником GitHub. **Приймається лише у `strictKnownMarketplaces` та `blockedMarketplaces`.** Скрізь інде, де зʼявляється джерело `github` — включно з `extraKnownMarketplaces` і `/plugin marketplace add` — значення `repo` має вказувати на один репозиторій.

### Додаткові функції маркетплейсу

- **Стандартний таймаут git**: Збільшено з 30с до 120с для великих репозиторіїв плагінів
- **Кастомні npm-реєстри**: Плагіни можуть вказувати URL кастомних npm-реєстрів для розвʼязання залежностей
- **Фіксація версій**: Закріплення плагінів за конкретними версіями для відтворюваних середовищ

### Схема визначення маркетплейсу

Маркетплейси плагінів визначаються у `.claude-plugin/marketplace.json`:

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

| Поле | Обовʼязкове | Опис |
|------|-------------|------|
| `name` | Так | Назва маркетплейсу в kebab-case |
| `owner` | Так | Організація або користувач, що підтримує маркетплейс: обʼєкт з обовʼязковим `name` (`email`, `url` необовʼязкові) |
| `plugins` | Так | Масив записів плагінів |
| `plugins[].name` | Так | Назва плагіна (kebab-case) |
| `plugins[].source` | Так | Джерело плагіна (рядок шляху або обʼєкт джерела) |
| `plugins[].description` | Ні | Короткий опис плагіна |
| `plugins[].version` | Ні | Рядок семантичної версії |
| `plugins[].author` | Ні | Автор плагіна: обʼєкт з обовʼязковим `name` (`email`, `url` необовʼязкові) |

### Типи джерел плагінів

Плагіни можуть завантажуватися з кількох місць:

| Джерело | Синтаксис | Приклад |
|---------|-----------|---------|
| **Відносний шлях** | Рядок шляху | `"./plugins/my-plugin"` |
| **GitHub** | `{ "source": "github", "repo": "owner/repo" }` | `{ "source": "github", "repo": "acme/lint-plugin", "ref": "v1.0" }` |
| **Git URL** | `{ "source": "url", "url": "..." }` | `{ "source": "url", "url": "https://git.internal/plugin.git" }` |
| **Підкаталог Git** | `{ "source": "git-subdir", "url": "...", "path": "..." }` | `{ "source": "git-subdir", "url": "https://github.com/org/monorepo.git", "path": "packages/plugin" }` |
| **npm** | `{ "source": "npm", "package": "..." }` | `{ "source": "npm", "package": "@acme/claude-plugin", "version": "^2.0" }` |

Джерела GitHub та git підтримують необовʼязкові поля `ref` (гілка/тег) та `sha` (хеш коміту) для фіксації версій. Джерело **npm** з v2.1.354 потребує npm 7 або новішої версії; обгортка навколо `npm` має передавати далі `NODE_OPTIONS` і залишатися в тому самому каталозі (changelog).

Джерело **маркетплейсу** (`github` або `git`, у `extraKnownMarketplaces` або як `owner/repo@ref` під час додавання маркетплейсу) також приймає `ref`: гілку, тег або повний SHA коміту малими літерами на гілці чи тезі. Фіксація за SHA потребує v2.1.324 або новішої версії згідно з довідкою з маркетплейсів (changelog наводить її у v2.1.325) і відхиляється для зарезервованої назви маркетплейсу, як-от `claude-plugins-official`. Клієнти до цієї версії не можуть клонувати таку фіксацію, тож маркетплейс, зафіксований у такий спосіб, перестає там завантажуватися.

### Методи дистрибуції

**GitHub (рекомендовано)**:
```bash
# Користувачі додають ваш маркетплейс
/plugin marketplace add owner/repo-name
```

**Інші git-сервіси** (потрібен повний URL):
```bash
/plugin marketplace add https://gitlab.com/org/marketplace-repo.git
```

**Приватні репозиторії**: Підтримуються через git credential helpers або токени оточення. Користувачі повинні мати доступ на читання до репозиторію.

**Подання до каталогу Anthropic**: Подавайте плагіни до каталогу Anthropic для ширшої дистрибуції через портал розробника [claude.ai/directory/manage](https://claude.ai/directory/manage). Офіційний маркетплейс Anthropic `claude-plugins-official` не приймає подання через цей портал.

### Суворий режим (strict mode)

Контроль взаємодії визначень маркетплейсу з локальними файлами `plugin.json`:

| Налаштування | Поведінка |
|-------------|----------|
| `strict: true` (за замовчуванням) | Локальний `plugin.json` є авторитетним; запис маркетплейсу доповнює його |
| `strict: false` | Запис маркетплейсу є повним визначенням плагіна |

**Обмеження організації** через `strictKnownMarketplaces`:

| Значення | Ефект |
|----------|-------|
| Не встановлено | Без обмежень — користувачі можуть додавати будь-який маркетплейс |
| Порожній масив `[]` | Блокування — маркетплейси заборонені |
| Масив обʼєктів джерел | Білий список — дозволено лише маркетплейси, що відповідають записам |

```json
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "my-org/*" },
    { "source": "github", "repo": "trusted-vendor/*" }
  ]
}
```

> **Увага**: У суворому режимі з `strictKnownMarketplaces` користувачі можуть встановлювати плагіни лише з маркетплейсів білого списку. Це корисно для корпоративних середовищ, що вимагають контрольованої дистрибуції плагінів.

## Встановлення та життєвий цикл плагіна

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

## Порівняння функцій плагінів

| Функція | Слеш-команда | Навичка | Субагент | Плагін |
|---------|-------------|---------|----------|--------|
| **Встановлення** | Ручне копіювання | Ручне копіювання | Ручна конфігурація | Одна команда |
| **Час налаштування** | 5 хвилин | 10 хвилин | 15 хвилин | 2 хвилини |
| **Обʼєднання** | Один файл | Один файл | Один файл | Кілька |
| **Версіонування** | Ручне | Ручне | Ручне | Автоматичне |
| **Поширення в команді** | Копіювання файлу | Копіювання файлу | Копіювання файлу | ID встановлення |
| **Оновлення** | Ручне | Ручне | Ручне | Автоматично доступне |
| **Залежності** | Немає | Немає | Немає | Можуть включати |
| **Маркетплейс** | Ні | Ні | Ні | Так |
| **Дистрибуція** | Репозиторій | Репозиторій | Репозиторій | Маркетплейс |

## CLI-команди плагінів

Усі операції з плагінами доступні як CLI-команди:

```bash
claude plugin install <n>@<marketplace>   # Встановити з маркетплейсу
claude plugin uninstall <n>               # Видалити плагін
claude plugin list                           # Список встановлених плагінів
claude plugin enable <n>                  # Увімкнути вимкнений плагін
claude plugin disable <n>                 # Вимкнути плагін
claude plugin validate <path>                # Валідація структури плагіна за шляхом <path>
```

### Встановлення безпосередньо з git-адреси (v2.1.337+)

У термінальній сесії `/plugin install` також приймає адресу репозиторію: GitHub `owner/repo`, URL `https://` для клонування без імені користувача або адресу `git@`. Claude Code встановлює без кроку підтвердження, тож спершу клонуйте репозиторій і прочитайте вихідний код плагіна.

```text
/plugin install your-org/deploy-helper
```

Коли репозиторій містить один плагін, Claude Code встановлює його в області користувача (user scope) і запускає `/reload-plugins`. Якщо плагінів кілька, ви побачите їхні назви; встановіть один із них командою `/plugin install <plugin>@<marketplace>`.

З v2.1.339 введення `/plugin install <plugin>@<marketplace>` або вибір плагіна зі списку підказок команди також встановлює його в області користувача без кроку підтвердження.

## Методи встановлення

### З маркетплейсу
```bash
/plugin install plugin-name
# або з CLI:
claude plugin install plugin-name@marketplace-name
```

### Увімкнення / Вимкнення (з автовизначенням області)
```bash
/plugin enable plugin-name
/plugin disable plugin-name
```

### Локальний плагін (для розробки)
```bash
# CLI-прапорець для локального тестування (повторюваний для кількох плагінів)
claude --plugin-dir ./path/to/plugin
claude --plugin-dir ./plugin-a --plugin-dir ./plugin-b
```

### З Git-репозиторію
```bash
/plugin marketplace add username/repo                    # Додайте GitHub-репозиторій як маркетплейс
/plugin install plugin-name@marketplace-name             # Потім встановіть із нього плагін
/plugin install plugin-name --marketplace username/repo  # Або обидва кроки за один раз (v2.1.275+)
```

## Коли створювати плагін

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

### Випадки використання плагінів

| Випадок | Рекомендація | Чому |
|---------|-------------|------|
| **Онбординг команди** | ✅ Плагін | Миттєве налаштування, усі конфігурації |
| **Налаштування фреймворку** | ✅ Плагін | Обʼєднує команди, специфічні для фреймворку |
| **Корпоративні стандарти** | ✅ Плагін | Централізована дистрибуція, контроль версій |
| **Швидка автоматизація** | ❌ Команда | Надмірна складність |
| **Одна предметна область** | ❌ Навичка | Занадто важко, використовуйте навичку |
| **Спеціалізований аналіз** | ❌ Субагент | Створіть вручну або використовуйте навичку |
| **Доступ до живих даних** | ❌ MCP | Автономний, не обʼєднуйте |

## Тестування плагіна

Перед публікацією протестуйте плагін локально за допомогою CLI-прапорця `--plugin-dir` (повторюваний для кількох плагінів):

```bash
claude --plugin-dir ./my-plugin
claude --plugin-dir ./my-plugin --plugin-dir ./another-plugin
```

Це запускає Claude Code з завантаженим плагіном, дозволяючи:
- Перевірити доступність усіх слеш-команд
- Протестувати коректну роботу субагентів та агентів
- Підтвердити правильне підключення MCP-серверів
- Валідувати виконання хуків
- Перевірити конфігурації LSP-серверів
- Виявити помилки конфігурації

## Гаряче перезавантаження (Hot-Reload)

Плагіни підтримують гаряче перезавантаження під час розробки. При зміні файлів плагіна Claude Code може автоматично виявляти зміни. Також можна примусово перезавантажити командою:

```bash
/reload-plugins
```

Це повторно зчитує всі маніфести плагінів, команди, агентів, навички, хуки та конфігурації MCP/LSP без перезапуску сесії.

## Керовані налаштування для плагінів

Адміністратори можуть контролювати поведінку плагінів в організації через керовані налаштування (managed settings):

| Налаштування | Опис |
|-------------|------|
| `enabledPlugins` | Білий список плагінів, увімкнених за замовчуванням |
| `enabledPlugins` (значення `false`) | Блокування конкретного плагіна: `"enabledPlugins": { "<plugin>@<marketplace>": false }` у керованих налаштуваннях блокує встановлення в усіх областях і приховує плагін у маркетплейсі |
| `extraKnownMarketplaces` | Додаткові джерела маркетплейсу крім стандартних |
| `strictKnownMarketplaces` | Обмеження маркетплейсів, які дозволено додавати користувачам |
| `allowedChannelPlugins` | Білий список плагінів [каналів](https://code.claude.com/docs/en/channels), яким дозволено надсилати повідомлення в сесії (кожен запис містить `marketplace` і `plugin`) |

> **Дружніші аліаси (v2.1.232)**: `additionalMarketplaces` приймається як аліас для `extraKnownMarketplaces`, а `allowedMarketplaces` — для `strictKnownMarketplaces`. Офіційна довідка з налаштувань наводить обидва в розділі [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases). Старіші версії ігнорують аліаси, тож канонічні ключі безпечно використовувати й далі.

> **Шаблони власника (v2.1.223+)**: запис `"owner/*"` дозволяє або блокує всі репозиторії маркетплейсів під одним власником GitHub. **Приймається лише у `strictKnownMarketplaces` та `blockedMarketplaces`.** Скрізь інде, де зʼявляється джерело `github` — включно з `extraKnownMarketplaces` і `/plugin marketplace add` — значення `repo` має вказувати на один репозиторій.

> **Плагіни організації та `pluginDigests`**: плагіни віддаленого маркетплейсу, які керовані налаштування оголошують, вмикають і перелічують у `prependPlugins` або `appendPlugins`, тепер вважаються плагінами організації. Документація з адміністрування модів датує це v2.1.324; changelog наводить це у v2.1.325. З v2.1.325 `pluginDigests` застарів і ігнорується; це додає changelog, а документація цього ще не наводить.

Ці налаштування можна застосувати на рівні організації через файли керованої конфігурації, і вони мають пріоритет над налаштуваннями рівня користувача.

## Безпека плагінів

Субагенти плагінів **ігнорують** наступні ключі frontmatter (агент усе одно завантажується; ці ключі не діють):

- `hooks` — субагенти не можуть реєструвати обробники подій
- `mcpServers` — субагенти не можуть налаштовувати MCP-сервери
- `permissionMode` — субагенти не можуть перевизначати модель дозволів
- `initialPrompt` — агенти плагінів не можуть автоматично надсилати перший промпт

Файл агента не може сам додати хуки чи MCP-сервери; постачайте їх як хуки та MCP-сервери рівня плагіна.

## Публікація плагіна

**Кроки для публікації:**

1. Створити структуру плагіна з усіма компонентами
2. Написати маніфест `.claude-plugin/plugin.json`
3. Створити `README.md` з документацією
4. Протестувати локально за допомогою `claude --plugin-dir ./my-plugin`
5. Подати до маркетплейсу плагінів
6. Пройти перевірку та затвердження
7. Публікація в маркетплейсі
8. Користувачі можуть встановити однією командою

**Приклад подання:**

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

## Плагін vs ручна конфігурація

**Ручне налаштування (2+ години):**
- Встановити слеш-команди одну за одною
- Створити субагентів окремо
- Налаштувати MCP окремо
- Встановити хуки вручну
- Задокументувати все
- Поширити в команді (сподіватися, що налаштують правильно)

**З плагіном (2 хвилини):**
```bash
claude --plugin-dir ./07-plugins/pr-review
# ✅ Все встановлено та налаштовано
# ✅ Готово до використання одразу
# ✅ Команда може відтворити точну конфігурацію
```

## Найкращі практики

### Рекомендовано ✅
- Використовуйте зрозумілі, описові назви плагінів
- Включайте вичерпний README
- Версіонуйте плагін правильно (semver — семантичне версіонування)
- Тестуйте всі компоненти разом
- Документуйте вимоги чітко
- Надавайте приклади використання
- Включайте обробку помилок
- Тегуйте належним чином для виявлення
- Підтримуйте зворотну сумісність
- Тримайте плагіни зосередженими та цілісними
- Включайте вичерпні тести
- Документуйте всі залежності

### Не рекомендовано ❌
- Не обʼєднуйте неповʼязані функції
- Не зашивайте облікові дані в код
- Не пропускайте тестування
- Не забувайте про документацію
- Не створюйте надлишкових плагінів
- Не ігноруйте версіонування
- Не ускладнюйте залежності компонентів
- Не забувайте обробляти помилки коректно

## Інструкції зі встановлення

### Встановлення з маркетплейсу

1. **Перегляд доступних плагінів** (вкладка **Discover** показує плагіни з ваших маркетплейсів; `/plugin list` показує лише встановлені плагіни):
   ```bash
   /plugin
   ```

2. **Деталі плагіна:** виберіть плагін на вкладці **Discover**, щоб відкрити його деталі. (`claude plugin details plugin-name` працює лише для завантаженого плагіна: встановленого або переданого через `--plugin-dir`.)

3. **Встановлення плагіна:**
   ```bash
   /plugin install plugin-name
   ```

**Чи набуде чинності одразу?** Починаючи з **v2.1.221** — зазвичай так. Прочитайте останній рядок підсумку встановлення:

| Підсумок встановлення каже | Що це означає |
|---|---|
| `Plugin is now active.` | Claude Code активував плагін під час встановлення. Більше нічого робити не треба. |
| `Run /reload-plugins to activate.` | Плагін встановлено, але він ще не активний — або активація знецінила б prompt cache, або спроба активації не вдалася. |

До v2.1.221 жодне встановлення не набувало чинності в поточній сесії, доки ви не запускали `/reload-plugins` або не перезапускали Claude Code.

Для плагіна, встановленого з вашої оболонки, [документація зі встановлення плагінів](https://code.claude.com/docs/en/plugins/install#install-from-your-shell) радить почати нову сесію або виконати `/reload-plugins` у вже відкритій сесії; changelog v2.1.339 каже, що відкриті сесії тепер самі завантажують щойно встановлені плагіни, не питаючи й не чекаючи на `/reload-plugins`.

### Встановлення з локального шляху

```bash
# /plugin install потребує name@marketplace; шлях дає помилку "marketplace not found"
claude --plugin-dir ./path/to/plugin-directory
```

### Встановлення з GitHub

```bash
/plugin marketplace add username/repo                    # Додайте GitHub-репозиторій як маркетплейс
/plugin install plugin-name@marketplace-name             # Потім встановіть із нього плагін
/plugin install plugin-name --marketplace username/repo  # Або обидва кроки за один раз (v2.1.275+)
```

### Список встановлених плагінів

```bash
/plugin list             # усі встановлені плагіни
/plugin list --enabled   # лише увімкнені плагіни
/plugin list --disabled  # лише вимкнені плагіни
```

### Оновлення плагіна

Використовуйте форму CLI — саме її задокументовано в розділі [`plugin update`](https://code.claude.com/docs/en/plugins/cli-reference#plugin-update) і саме її пропонує сам Claude Code, коли з'являється оновлення:

```bash
claude plugin update plugin-name
```

### Вимкнення/Увімкнення плагіна

```bash
# Тимчасове вимкнення
/plugin disable plugin-name

# Повторне увімкнення
/plugin enable plugin-name
```

### Видалення плагіна

```bash
/plugin uninstall plugin-name
```

## Повʼязані концепції

Наступні функції Claude Code працюють разом з плагінами:

- **[Слеш-команди](../01-slash-commands/)** — окремі команди, обʼєднані в плагіни
- **[Памʼять](../02-memory/)** — постійний контекст для плагінів
- **[Навички](../03-skills/)** — предметна експертиза, яку можна обгорнути в плагіни
- **[Субагенти](../04-subagents/)** — спеціалізовані агенти як компоненти плагінів
- **[MCP-сервери](../05-mcp/)** — інтеграції Model Context Protocol, обʼєднані в плагіни
- **[Хуки](../06-hooks/)** — обробники подій, що запускають робочі процеси плагінів

## Повний приклад робочого процесу

### Повний робочий процес плагіна PR Review

```
1. Користувач: /pr-review:review-pr

2. Плагін виконує:
   ├── pre-review.js хук (UserPromptExpansion) валідує git-репо
   ├── GitHub MCP отримує дані PR
   ├── security-reviewer субагент аналізує безпеку
   ├── test-checker субагент перевіряє покриття
   └── performance-analyzer субагент перевіряє продуктивність

3. Результати синтезуються та представляються:
   ✅ Безпека: Критичних проблем не виявлено
   ⚠️  Тестування: Покриття 65% (рекомендовано 80%+)
   ✅ Продуктивність: Значного впливу немає
   📝 Надано 12 рекомендацій
```

## Усунення несправностей

### Плагін не встановлюється
- Перевірте сумісність версії Claude Code: `claude --version`
- Перевірте синтаксис `plugin.json` валідатором JSON
- Перевірте підключення до інтернету (для віддалених плагінів)
- Перевірте дозволи: `ls -la plugin/`

### Компоненти не завантажуються
- Переконайтеся, що шляхи в `plugin.json` відповідають фактичній структурі каталогів
- Перевірте дозволи файлів: `chmod +x scripts/`
- Перегляньте синтаксис файлів компонентів
- Перевірте інвентар компонентів: `claude plugin details plugin-name`

### Збій підключення MCP
- Переконайтеся, що змінні оточення встановлені правильно
- Перевірте встановлення та працездатність MCP-сервера
- Перевірте стан MCP-серверів за допомогою `/mcp`
- Перегляньте конфігурацію MCP у файлі `.mcp.json` плагіна

### Команди недоступні після встановлення
- Переконайтеся, що плагін встановлено успішно: `/plugin list`
- Перевірте, чи плагін увімкнено: `/plugin list --enabled`
- Перевірте, чи плагін уже активний — див. підсумок встановлення в розділі [Інструкції зі встановлення](#інструкції-зі-встановлення): `Plugin is now active.` — нічого робити не треба, `Run /reload-plugins to activate.` — запустіть цю команду (перезапуск не потрібен)
- Перевірте конфлікти назв з існуючими командами

### Проблеми з виконанням хуків
- Переконайтеся, що файли хуків мають правильні дозволи
- Перевірте синтаксис хуків та назви подій
- Перегляньте журнали хуків для деталей помилок
- Протестуйте хуки вручну, якщо можливо

## Додаткові ресурси

- [Офіційна документація плагінів](https://code.claude.com/docs/en/plugins)
- [Каталог плагінів](https://code.claude.com/docs/en/discover-plugins)
- [Маркетплейси плагінів](https://code.claude.com/docs/en/plugin-marketplaces)
- [Довідник плагінів](https://code.claude.com/docs/en/plugins-reference)
- [Довідник MCP-серверів](https://modelcontextprotocol.io/)
- [Посібник конфігурації субагентів](../04-subagents/README.md)
- [Довідник системи хуків](../06-hooks/README.md)

---
**Останнє оновлення**: 18 жовтня 2026
**Версія Claude Code**: 2.1.302
**Джерела**:
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/plugins/install
- https://code.claude.com/docs/en/plugins/cli-reference
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://code.claude.com/docs/en/plugins/marketplace-reference
- https://code.claude.com/docs/en/plugins/components
- https://code.claude.com/docs/en/plugins/publish
- https://code.claude.com/docs/en/plugins/overview
- https://code.claude.com/docs/en/plugins/mods/admin#install-your-organizations-mods
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/plugins/cli-reference#plugin-update
- https://code.claude.com/docs/en/changelog#2-1-354
**Сумісні моделі**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
