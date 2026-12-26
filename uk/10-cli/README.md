<!-- i18n-source: 10-cli/README.md -->
<!-- i18n-source-sha: 63a1416 -->
<!-- i18n-date: 2026-04-09 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Довідник CLI

## Огляд

Claude Code CLI (інтерфейс командного рядка — основний інструмент для роботи з терміналом) — це головний спосіб взаємодії з Claude Code. Він надає потужні опції для виконання запитів, управління сесіями, конфігурації моделей та інтеграції Claude у ваші робочі процеси розробки.

## Архітектура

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

## CLI-команди

| Команда | Опис | Приклад |
|---------|------|---------|
| `claude` | Запуск інтерактивного REPL (циклу читання-виконання-виводу) | `claude` |
| `claude "query"` | Запуск REPL з початковим промптом | `claude "explain this project"` |
| `claude -p "query"` | Print-режим — запит і вихід | `claude -p "explain this function"` |
| `cat file \| claude -p "query"` | Обробка вмісту через pipe (конвеєр) | `cat logs.txt \| claude -p "explain"` |
| `claude -c` | Продовжити останню розмову | `claude -c` |
| `claude -c -p "query"` | Продовжити в print-режимі | `claude -c -p "check for type errors"` |
| `claude -r "<session>" "query"` | Відновити сесію за ID або назвою | `claude -r "auth-refactor" "finish this PR"` |
| `claude update` | Оновити до останньої версії | `claude update` |
| `claude mcp` | Налаштування MCP-серверів | Див. [документацію MCP](../05-mcp/) |
| `claude mcp serve` | Запуск Claude Code як MCP-сервера | `claude mcp serve` |
| `claude agents` | Список усіх налаштованих субагентів | `claude agents` |
| `claude auto-mode defaults` | Вивести стандартні правила auto mode як JSON | `claude auto-mode defaults` |
| `claude remote-control` | Запуск сервера Remote Control (серверний режим, без локальної інтерактивної сесії; обслуговує кілька сесій, `--capacity` за замовчуванням 32) | `claude remote-control --name "My Project"` |
| `claude --remote-control [name]` | Запуск інтерактивної сесії з увімкненим Remote Control (аліас `--rc`) | `claude --rc` |
| `claude plugin` | Управління плагінами (встановлення, увімкнення, вимкнення) | `claude plugin install my-plugin` |
| `claude auth login` | Вхід (підтримує `--email`, `--sso`). Якщо Owner увімкнув вхід із Claude Code для організації, якою керують в Enterprise Admin Console, запустіть цю команду й виберіть організацію в браузері; тоді Claude Code застосовує налаштування організації та використовує її хмарного провайдера або шлюз, а термінал показує `Signed in to the organization` (v2.1.330) | `claude auth login --email user@example.com` |
| `claude auth logout` | Вихід з поточного облікового запису | `claude auth logout` |
| `claude auth status` | Перевірка статусу авторизації (код виходу 0 = увійшов, 1 = ні) | `claude auth status` |

## Основні прапорці

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `-p, --print` | Вивести відповідь без інтерактивного режиму | `claude -p "query"` |
| `-c, --continue` | Завантажити останню розмову | `claude --continue` |
| `-r, --resume` | Відновити конкретну сесію за ID або назвою | `claude --resume auth-refactor` |
| `-v, --version` | Показати номер версії | `claude -v` |
| `-w, --worktree` | Запуск в ізольованому git worktree (робочому дереві) | `claude -w` |
| `-n, --name` | Відображувана назва сесії | `claude -n "auth-refactor"` |
| `--from-pr <number>` | Відновити сесії, привʼязані до GitHub PR | `claude --from-pr 42` |
| `--cloud [description\|session_id\|url]` | Створити хмарну сесію на claude.ai із заданим описом або приєднатися до наявної за session ID чи URL claude.ai/code | `claude --cloud "implement API"` |
| `--remote "task"` | **Застарілий аліас для `--cloud`**, включно з формою приєднання до наявної сесії. Використовуйте `--cloud` | `claude --remote "implement API"` |
| `--remote-control, --rc` | Інтерактивна сесія з Remote Control | `claude --rc` |
| `--teleport` | Відновити веб-сесію локально | `claude --teleport` |
| `--teammate-mode` | Режим відображення Agent Teams | `claude --teammate-mode tmux` |
| `--bare` | Мінімальний режим (без хуків, навичок, плагінів, MCP, auto memory, CLAUDE.md) | `claude --bare` |
| `--permission-mode auto` | Почати в режимі дозволів auto (замінює прапорець `--enable-auto-mode`, видалений у v2.1.111) | `claude --permission-mode auto` |
| `--channels` | Підписка на MCP channel plugins. Кожен запис має бути позначений як `plugin:<name>@<marketplace>`; голі імена відхиляються | `claude --channels plugin:discord@my-marketplace` |
| `--chrome` / `--no-chrome` | Увімкнути/вимкнути інтеграцію з браузером Chrome | `claude --chrome` |
| `--effort` | Встановити рівень зусиль мислення | `claude --effort high` |
| `--init` / `--init-only` | `--init` запускає хуки ініціалізації (Setup) перед сесією, лише в режимі print; `--init-only` запускає хуки Setup і `SessionStart`, а потім завершує роботу | `claude -p --init "query"` |
| `--maintenance` | Запуск хуків обслуговування (Setup) перед сесією (лише в режимі print) | `claude -p --maintenance "query"` |
| `--disable-slash-commands` | Вимкнути всі навички та слеш-команди | `claude --disable-slash-commands` |
| `--no-session-persistence` | Вимкнути збереження сесії (print mode) | `claude -p --no-session-persistence "query"` |

### Інтерактивний vs Print-режим

```mermaid
graph LR
    A["claude"] -->|Default| B["Interactive REPL"]
    A -->|"-p flag"| C["Print Mode"]
    B -->|Features| D["Multi-turn conversation<br>Tab completion<br>History<br>Slash commands"]
    C -->|Features| E["Single query<br>Scriptable<br>Pipeable<br>JSON output"]
```

**Інтерактивний режим** (за замовчуванням):
```bash
# Запуск інтерактивної сесії
claude

# Запуск з початковим промптом
claude "explain the authentication flow"
```

**Print-режим** (неінтерактивний):
```bash
# Один запит, потім вихід
claude -p "what does this function do?"

# Обробка вмісту файлу
cat error.log | claude -p "explain this error"

# Ланцюжок з іншими інструментами
claude -p "list todos" | grep "URGENT"
```

## Модель та конфігурація

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--model` | Встановити модель (sonnet, opus, haiku або повна назва) | `claude --model opus` |
| `--fallback-model` | Автоматичний фолбек (запасна модель) при перевантаженні | `claude -p --fallback-model sonnet "query"` |
| `--agent` | Вказати агента для сесії | `claude --agent my-custom-agent` |
| `--agents` | Визначити кастомних субагентів через JSON | Див. [Конфігурація агентів](#конфігурація-агентів) |
| `--effort` | Встановити рівень зусиль (low, medium, high, xhigh, max) | `claude --effort high` |

### Приклади вибору моделі

```bash
# Opus для складних завдань (Opus 5.6 у більшості планів і провайдерів з v2.1.354)
claude --model opus "design a caching strategy"

# Haiku для швидких завдань (Haiku 5.5 в Anthropic API з v2.1.293; Haiku 4.5 у Bedrock, Vertex, Foundry, Claude Platform on AWS і Claude Models on Google Cloud)
claude --model haiku -p "format this JSON"

# Повна назва моделі
claude --model claude-sonnet-4-6 "review this code"

# З фолбеком для надійності
claude -p --model opus --fallback-model sonnet "analyze architecture"

# opusplan (Opus планує, Sonnet виконує)
claude --model opusplan "design and implement the caching layer"
```

## Кастомізація системного промпта

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--system-prompt` | Замінити весь стандартний промпт | `claude --system-prompt "You are a Python expert"` |
| `--system-prompt-file` | Завантажити промпт з файлу, замінивши промпт за замовчуванням | `claude -p --system-prompt-file ./prompt.txt "query"` |
| `--append-system-prompt` | Додати до стандартного промпта | `claude --append-system-prompt "Always use TypeScript"` |

### Приклади системного промпта

```bash
# Повністю кастомна персона
claude --system-prompt "You are a senior security engineer. Focus on vulnerabilities."

# Додавання конкретних інструкцій
claude --append-system-prompt "Always include unit tests with code examples"

# Завантаження складного промпта з файлу
claude -p --system-prompt-file ./prompts/code-reviewer.txt "review main.py"
```

### Порівняння прапорців системного промпта

| Прапорець | Поведінка | Інтерактивний | Print |
|-----------|----------|---------------|-------|
| `--system-prompt` | Замінює весь стандартний системний промпт | ✅ | ✅ |
| `--system-prompt-file` | Замінює промптом з файлу | ✅ | ✅ |
| `--append-system-prompt` | Додає до стандартного системного промпта | ✅ | ✅ |

**Усі прапорці системного промпту працюють як в інтерактивному, так і в print-режимі (файлові форми — з v2.1.69). `--system-prompt` і `--system-prompt-file` замінюють промпт за замовчуванням; прапорці append додають до нього.**

## Управління інструментами та дозволами

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--tools` | Обмежити доступні вбудовані інструменти | `claude -p "query" --tools "Bash,Edit,Read"` |
| `--allowedTools` | Інструменти, що виконуються без запиту дозволу | `"Bash(git log:*)"` |
| `--disallowedTools` | Інструменти, видалені з контексту | `"Bash(rm:*)" "Edit"` |
| `--dangerously-skip-permissions` | Пропустити всі запити дозволів | `claude --dangerously-skip-permissions` |
| `--permission-mode` | Починати у вказаному режимі дозволів | `claude --permission-mode auto` |
| `--permission-prompt-tool` | MCP-інструмент для обробки дозволів | `claude -p --mcp-config ./mcp.json --permission-prompt-tool mcp__permissions__approve "query"` |

> **Одне значення на список**: передавайте кілька назв інструментів у `--allowedTools` або `--tools` одним значенням через кому, як показує [документація headless-режиму](https://code.claude.com/docs/en/headless#auto-approve-tools) з `--allowedTools "Read,Edit,Bash"` (changelog 2.1.333: деякі списки, передані кількома значеннями, зупиняють запуск; передавайте список одним значенням. Власний приклад `--allowedTools` у [довіднику CLI](https://code.claude.com/docs/en/cli-reference#cli-flags) досі передає кілька значень.) Ставте промпт перед цими прапорцями, як це робить документація headless-режиму: промпт, набраний після опції-списку, міг загубитися (виправлено у 2.1.326).

### Приклади дозволів

```bash
# Режим тільки для читання — код-рев'ю
claude --permission-mode plan "review this codebase"

# Обмеження до безпечних інструментів
claude -p "find all TODO comments" --tools "Read,Grep,Glob"

# Дозволити конкретну git-команду без запитів (щоб дозволити кілька обмежених правил, перелічіть їх у permissions.allow у налаштуваннях)
claude --allowedTools "Bash(git log:*)"

# Заблокувати небезпечні операції
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"
```

## Вивід та формат

| Прапорець | Опис | Опції | Приклад |
|-----------|------|-------|---------|
| `--output-format` | Формат виводу (print mode) | `text`, `json`, `stream-json` | `claude -p --output-format json "query"` |
| `--input-format` | Формат вводу (print mode) | `text`, `stream-json` | `claude -p --input-format stream-json` |
| `--verbose` | Увімкнути детальне логування | | `claude --verbose` |
| `--include-partial-messages` | Включити потокові (streaming) події | Потребує `stream-json` | `claude -p --output-format stream-json --include-partial-messages "query"` |
| `--json-schema` | Отримати валідований JSON за схемою | | `claude -p --json-schema '{"type":"object"}' "query"` |
| `--max-budget-usd` | Максимальні витрати для print mode. Починаючи з v2.1.217, після досягнення ліміту також зупиняються фонові subagent-и, що виконуються, і забороняється запуск нових (раніше фонові агенти продовжували працювати після перевищення ліміту) | | `claude -p --max-budget-usd 5.00 "query"` |

### Приклади формату виводу

```bash
# Звичайний текст (за замовчуванням)
claude -p "explain this code"

# JSON для програмного використання
claude -p --output-format json "list all functions in main.py"

# Потоковий JSON для обробки в реальному часі
claude -p --output-format stream-json "generate a long report"

# Структурований вивід із валідацією за схемою
claude -p --json-schema '{"type":"object","properties":{"bugs":{"type":"array"}}}' \
  "find bugs in this code and return as JSON"
```

## Робочий простір та каталог

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--add-dir` | Додати додаткові робочі каталоги. Починаючи з v2.1.326, у локальних сесіях термінала цей прапорець (і `/add-dir`) показує запит на довіру для каталогу, якому ви ще не довіряєте, а `claude --bg` відмовляється працювати з таким каталогом (за changelog) | `claude --add-dir ../apps ../lib` |
| `--setting-sources` | Джерела налаштувань через кому | `claude --setting-sources user,project` |
| `--settings` | Завантажити налаштування з файлу або JSON | `claude --settings ./settings.json` |
| `--plugin-dir` | Завантажити плагіни з каталогу (повторюваний) | `claude --plugin-dir ./my-plugin` |

### Приклад роботи з кількома каталогами

```bash
# Робота в кількох каталогах проєкту одночасно
claude "find all API endpoints" --add-dir ../frontend ../backend ../shared

# Завантаження кастомних налаштувань
claude --settings '{"model":"opus","verbose":true}' "complex task"
```

## Конфігурація MCP

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--mcp-config` | Завантажити MCP-сервери з JSON | `claude --mcp-config ./mcp.json` |
| `--strict-mcp-config` | Використовувати тільки вказану MCP-конфігурацію | `claude --strict-mcp-config --mcp-config ./mcp.json` |
| `--channels` | Підписка на MCP channel plugins. Кожен запис має бути позначений як `plugin:<name>@<marketplace>`; голі імена відхиляються | `claude --channels plugin:discord@my-marketplace` |

### Приклади MCP

```bash
# Завантаження GitHub MCP-сервера
claude --mcp-config ./github-mcp.json "list open PRs"

# Суворий режим — тільки вказані сервери
claude --strict-mcp-config --mcp-config ./production-mcp.json "deploy to staging"
```

## Управління сесіями

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--session-id` | Використовувати конкретний ID сесії (UUID) | `claude --session-id "550e8400-..."` |
| `--fork-session` | Створити нову сесію при відновленні | `claude --resume abc123 --fork-session` |
| `--allow-account-switch` | Якщо `claude -p` з `--resume` або `--continue` зупиняється з повідомленням `This session was started with`, продовжити сесію з вашим поточним входом (v2.1.341+). Така зупинка для сесії іншого облікового запису чи API-ключа поступово впроваджується; з v2.1.348 `claude -p` також зупиняється, перш ніж чат, розпочатий на плані Claude, продовжиться на ключі Console API, і `--fork-session` — інший спосіб продовжити; `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` також дає змогу продовжити запуск, а з v2.1.339 вимикає інтерактивний діалог "This session belongs to another account" (changelog) | `claude -p --continue --allow-account-switch "query"` |

### Приклади сесій

```bash
# Продовжити останню розмову
claude -c

# Відновити іменовану сесію
claude -r "feature-auth" "continue implementing login"

# Форк сесії для експериментів
claude --resume feature-auth --fork-session "try alternative approach"

# Використання конкретного ID сесії
claude --session-id "550e8400-e29b-41d4-a716-446655440000" "continue"
```

### Форк сесії

Створення відгалуження від існуючої сесії для експериментів:

```bash
# Форк сесії для альтернативного підходу
claude --resume abc123 --fork-session "try alternative implementation"

# Форк з кастомним повідомленням
claude -r "feature-auth" --fork-session "test with different architecture"
```

**Випадки використання:**
- Спроба альтернативних реалізацій без втрати оригінальної сесії
- Паралельне експериментування з різними підходами
- Створення відгалужень від успішної роботи для варіацій
- Тестування зламуючих змін (breaking changes) без впливу на основну сесію

Оригінальна сесія залишається без змін, а форк стає новою незалежною сесією.

## Розширені функції

| Прапорець | Опис | Приклад |
|-----------|------|---------|
| `--chrome` | Увімкнути інтеграцію з браузером Chrome | `claude --chrome` |
| `--no-chrome` | Вимкнути інтеграцію з Chrome | `claude --no-chrome` |
| `--ide` | Автопідключення до IDE, якщо доступна | `claude --ide` |
| `--max-turns` | Обмежити кількість агентних кроків (неінтерактивний режим) | `claude -p --max-turns 3 "query"` |
| `--debug` | Увімкнути режим налагодження з фільтрацією (фільтр діє лише у формі з `=`) | `claude --debug=api,mcp` |
| `--enable-lsp-logging` | Увімкнути детальне логування LSP | `claude --enable-lsp-logging` |
| `--betas` | Beta-заголовки для API-запитів | `claude --betas interleaved-thinking` |
| `--plugin-dir` | Завантажити плагіни з каталогу (повторюваний) | `claude --plugin-dir ./my-plugin` |
| `--permission-mode auto` | Почати в режимі дозволів auto | `claude --permission-mode auto` |
| `--effort` | Встановити рівень зусиль мислення | `claude --effort high` |
| `--bare` | Мінімальний режим (без хуків, навичок, плагінів, MCP, auto memory, CLAUDE.md) | `claude --bare` |
| `--channels` | Підписка на MCP channel plugins (позначені як `plugin:<name>@<marketplace>`) | `claude --channels plugin:discord@my-marketplace` |
| `--tmux` | Створити tmux-сесію для worktree (потребує `--worktree`) | `claude --worktree feature-x --tmux` |
| `--fork-session` | Створити новий ID сесії при відновленні | `claude --resume abc --fork-session` |
| `--max-budget-usd` | Максимальні витрати (print mode); також зупиняє фонові subagent-и при досягненні ліміту (v2.1.217) | `claude -p --max-budget-usd 5.00 "query"` |
| `--json-schema` | Валідований JSON-вивід | `claude -p --json-schema '{"type":"object"}' "q"` |

### Приклади розширених функцій

```bash
# Обмежити автономні дії
claude -p --max-turns 5 "refactor this module"

# Налагодження API-викликів
claude --debug=api "test query"

# Увімкнути інтеграцію з IDE
claude --ide "help me with this file"
```

## Конфігурація агентів

Прапорець `--agents` приймає JSON-обʼєкт, що визначає кастомних субагентів для сесії.

### Формат JSON для агентів

```json
{
  "agent-name": {
    "description": "Обовʼязково: коли викликати цього агента",
    "prompt": "Обовʼязково: системний промпт для агента",
    "tools": ["Необовʼязково", "масив", "інструментів"],
    "model": "необовʼязково: sonnet|opus|haiku"
  }
}
```

**Обовʼязкові поля:**
- `description` — опис природною мовою, коли використовувати цього агента
- `prompt` — системний промпт, що визначає роль та поведінку агента

**Необовʼязкові поля:**
- `tools` — масив доступних інструментів (якщо не вказано, успадковує всі)
  - Формат: `["Read", "Grep", "Glob", "Bash"]`
- `model` — модель: `sonnet`, `opus` або `haiku`

### Повний приклад агентів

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

### Приклади команд з агентами

```bash
# Визначення кастомних агентів інлайн
claude --agents '{
  "security-auditor": {
    "description": "Security specialist for vulnerability analysis",
    "prompt": "You are a security expert. Find vulnerabilities and suggest fixes.",
    "tools": ["Read", "Grep", "Glob"],
    "model": "opus"
  }
}' "audit this codebase for security issues"

# Завантаження агентів з файлу
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"

# Комбінація з іншими прапорцями
claude -p --agents "$(cat agents.json)" --model sonnet "analyze performance"
```

### Пріоритет агентів

При наявності кількох визначень агентів вони завантажуються в такому порядку пріоритету:
1. **CLI-визначені** (прапорець `--agents`) — для конкретної сесії
2. **Рівень проєкту** (`.claude/agents/`) — для поточного проєкту
3. **Рівень користувача** (`~/.claude/agents/`) — для всіх проєктів

CLI-визначені агенти перевизначають агентів рівня проєкту та користувача на час сесії. Агенти рівня проєкту перевизначають агентів рівня користувача, якщо їхні імена збігаються. Повну таблицю пріоритетів, включно з агентами рівня плагінів, див. в [Уроці 04 — Субагенти](../04-subagents/README.md#розташування-файлів).

---

## Високоцінні сценарії використання

### 1. Інтеграція CI/CD

Використання Claude Code у CI/CD-пайплайнах (конвеєрах безперервної інтеграції/доставки) для автоматизованого код-рев'ю, тестування та документації.

**Приклад GitHub Actions:**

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
            // Обробка та публікація коментарів рев'ю
```

**Пайплайн Jenkins:**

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

### 2. Pipe-обробка скриптів

Обробка файлів, журналів та даних через Claude для аналізу.

**Аналіз журналів:**

```bash
# Аналіз журналів помилок
tail -1000 /var/log/app/error.log | claude -p "summarize these errors and suggest fixes"

# Пошук патернів у журналах доступу
cat access.log | claude -p "identify suspicious access patterns"

# Аналіз git-історії
git log --oneline -50 | claude -p "summarize recent development activity"
```

**Обробка коду:**

```bash
# Рев'ю конкретного файлу
cat src/auth.ts | claude -p "review this authentication code for security issues"

# Генерація документації
cat src/api/*.ts | claude -p "generate API documentation in markdown"

# Пошук TODO та пріоритезація
grep -r "TODO" src/ | claude -p "prioritize these TODOs by importance"
```

### 3. Мультисесійні робочі процеси

Управління складними проєктами з кількома потоками розмов.

```bash
# Запуск сесії для гілки функції
claude -r "feature-auth" "let's implement user authentication"

# Пізніше — продовження сесії
claude -r "feature-auth" "add password reset functionality"

# Форк для альтернативного підходу
claude --resume feature-auth --fork-session "try OAuth instead"

# Переключення між різними сесіями функцій
claude -r "feature-payments" "continue with Stripe integration"
```

### 4. Кастомна конфігурація агентів

Визначення спеціалізованих агентів для робочих процесів вашої команди.

```bash
# Збереження конфігурації агентів у файл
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

# Використання агентів у сесії
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"
```

### 5. Пакетна обробка

Обробка кількох запитів з однаковими налаштуваннями.

```bash
# Обробка кількох файлів
for file in src/*.ts; do
  echo "Processing $file..."
  claude -p --model haiku "summarize this file: $(cat $file)" >> summaries.md
done

# Пакетне код-рев'ю
find src -name "*.py" -exec sh -c '
  echo "## $1" >> review.md
  cat "$1" | claude -p "brief code review" >> review.md
' _ {} \;

# Генерація тестів для всіх модулів
for module in $(ls src/modules/); do
  claude -p "generate unit tests for src/modules/$module" > "tests/$module.test.ts"
done
```

### 6. Безпечна розробка

Використання контролю дозволів для безпечної роботи.

```bash
# Аудит безпеки тільки для читання
claude --permission-mode plan \
  "audit this codebase for security vulnerabilities" \
  --tools "Read,Grep,Glob"

# Блокування небезпечних команд
claude "help me clean up this project" \
  --disallowedTools "Bash(rm:*)" "Bash(curl:*)" "Bash(wget:*)"

# Обмежена автоматизація
claude -p "find all hardcoded credentials" \
  --max-turns 2 \
  --allowedTools "Read,Glob"
```

### 7. JSON API інтеграція

Використання Claude як програмного API для ваших інструментів з парсингом через `jq`.

```bash
# Структурований аналіз
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array"},"complexity":{"type":"string"}}}' \
  "analyze main.py and return function list with complexity rating"

# Інтеграція з jq для обробки (вивід за схемою потрапляє в .structured_output)
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"endpoints":{"type":"array"}}}' \
  "list all API endpoints" | jq '.structured_output.endpoints[]'

# Використання в скриптах
RESULT=$(claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"secure":{"type":"boolean"},"issues":{"type":"array"}},"required":["secure","issues"]}' \
  "is this code secure?" < code.py)
if echo "$RESULT" | jq -e '.structured_output.secure == false' > /dev/null; then
  echo "Security issues found!"
  echo "$RESULT" | jq '.structured_output.issues[]'
fi
```

### Приклади парсингу jq

Парсинг та обробка JSON-виводу Claude за допомогою `jq`. Текст відповіді міститься в `.result`; з `--json-schema` перевірений обʼєкт міститься в `.structured_output` (`$SCHEMA` нижче позначає схему, що визначає поля, які читає кожен фільтр):

```bash
# Витяг тексту відповіді
claude -p --output-format json "analyze this code" | jq -r '.result'

# Фільтрація елементів масиву
claude -p --output-format json --json-schema "$SCHEMA" "list issues" | jq -r '.structured_output.issues[] | select(.severity=="high")'

# Витяг кількох полів
claude -p --output-format json --json-schema "$SCHEMA" "describe the project" | jq -r '.structured_output | {name, version, description}'

# Конвертація в CSV
claude -p --output-format json --json-schema "$SCHEMA" "list functions" | jq -r '.structured_output.functions[] | [.name, .lineCount] | @csv'

# Умовна обробка
claude -p --output-format json --json-schema "$SCHEMA" "check security" | jq 'if (.structured_output.vulnerabilities | length) > 0 then "UNSAFE" else "SAFE" end'

# Витяг вкладених значень
claude -p --output-format json --json-schema "$SCHEMA" "analyze performance" | jq '.structured_output.metrics.cpu.usage'

# Обробка всього масиву
claude -p --output-format json --json-schema "$SCHEMA" "find todos" | jq '.structured_output.todos | length'

# Трансформація виводу
claude -p --output-format json --json-schema "$SCHEMA" "list improvements" | jq '.structured_output.improvements | map({title: .title, priority: .priority})'
```

---

## Моделі

Claude Code підтримує кілька моделей з різними можливостями:

| Модель | ID | Контекстне вікно | Примітки |
|--------|-----|-----------------|----------|
| Opus 5.6 | `claude-opus-5-6` | 1M токенів | Модель Opus за замовчуванням, а також модель за замовчуванням у більшості планів і провайдерів, з v2.1.354: Pro, Max, Ultra, Team, Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud, Agent Platform від Google Cloud і Amazon Bedrock, крім Mantle або випадків, коли [у вашому регіоні лишається старіша версія](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region). Плани Enterprise поки що лишаються на Opus 5.5, і ваша організація має дозволити Opus 5.6, перш ніж ви зможете її вибрати. Адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `medium`; мислення не можна вимкнути. Потребує v2.1.354+ |
| Sonnet 5.6 | `claude-sonnet-5-6` | 1M токенів | Модель Sonnet за замовчуванням у більшості планів і провайдерів з v2.1.354 (аліас `sonnet` там вказує на неї; у планах Enterprise — після дозволу адміністратора), а також модель за замовчуванням у Microsoft Foundry і для токена `claude setup-token` без збереженого входу. В Amazon Bedrock у вашому регіоні може лишатися Sonnet 4.5. Адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `medium`; мислення не можна вимкнути; недоступна у швидкому режимі. Потребує v2.1.354+ |
| Opus 5.5 | `claude-opus-5-5` | 1M токенів | Модель за замовчуванням і модель Opus за замовчуванням з v2.1.280 до v2.1.354 (тепер це Opus 5.6 у більшості планів і провайдерів); поки що лишається моделлю за замовчуванням у планах Enterprise, а сесії Claude apps gateway лишаються на ній, доки адміністратор не додасть моделі 5.6 до списку (changelog). З увімкненим швидким режимом нові сесії в Anthropic API починаються на ній. Адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `medium`; мислення не можна вимкнути. Потребує v2.1.280+ |
| Sonnet 5.5 | `claude-sonnet-5-5` | 1M токенів | Модель Sonnet за замовчуванням в Anthropic API з v2.1.284, а в Agent Platform від Google Cloud і Microsoft Foundry — з v2.1.332, до v2.1.354 (тепер це Sonnet 5.6 у більшості планів і провайдерів); її й далі можна вибрати; адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `medium`; мислення не можна вимкнути; недоступна у швидкому режимі. Потребує v2.1.284+ |
| Haiku 5.5 | `claude-haiku-5-5` | 1M токенів | Модель Haiku за замовчуванням в Anthropic API з v2.1.293 (аліас `haiku` там вказує на неї; у Bedrock, Vertex, Foundry, Claude Platform on AWS і Claude Models on Google Cloud `haiku` і далі вказує на Haiku 4.5, хоча з v2.1.339 `/model` показує Haiku 5.5 у Bedrock, Vertex і Foundry (changelog)); адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `medium`; мислення не можна вимкнути. Потребує v2.1.293+ |
| Sonnet 5 | `claude-sonnet-5` | 1M токенів | Модель за замовчуванням для місць Pro / Team Standard з v2.1.197 до v2.1.280, коли ці плани перейшли на Opus 5.5; нативне контекстне вікно 1M токенів |
| Opus 5 | `claude-opus-5` | 1M токенів | Модель Opus за замовчуванням з v2.1.219 до v2.1.280 (потім — Opus 5.5); її й далі можна вибрати; адаптивні рівні зусиль `low → max`, рівень зусиль за замовчуванням `high` |
| Opus 4.8 | `claude-opus-4-8` | 1M токенів | Попередня флагманська Opus, її й далі можна вибрати; адаптивні рівні зусиль `low → max`; рівень зусиль за замовчуванням `high` (v2.1.154) |
| Sonnet 4.6 | `claude-sonnet-4-6` | 200K токенів (1M з `[1m]`) | Баланс швидкості та можливостей; рівень зусиль за замовчуванням для підписників Pro/Max підвищено з `medium` до `high` у v2.1.117; 17 грудня 2026 вона зникла зі списку `/model` у планах Pro, Max та Ultra, тож запускайте її там через `claude --model claude-sonnet-4-6` |
| Haiku 4.5 | `claude-haiku-4-5` | 200K токенів | Попередня Haiku, на яку аліас `haiku` і далі вказує в Bedrock, Vertex, Foundry, Claude Platform on AWS і Claude Models on Google Cloud; без рівнів зусиль |
| Fable 5.2 | `claude-fable-5-2` | 1M токенів | Поточна модель Fable з v2.1.321; аліас `fable` вказує на неї, крім сесій Claude apps gateway (там — Fable 5); рівень зусиль за замовчуванням `medium`; підтримує швидкий режим. Потребує v2.1.321+ |
| Fable 5.1 | `claude-fable-5-1` | — | Попередня модель Fable (аліас `fable` вказував на неї з v2.1.257 до v2.1.321); вибирайте її через `/model claude-fable-5-1`. Потребує v2.1.257+ |
| Fable 5 | `claude-fable-5` | — | Модель класу Mythos, зроблена безпечною для загального використання (v2.1.170) |

> **Примітка**: Sonnet 4.5 виведено з експлуатації 30 листопада 2026 у Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) і Microsoft Foundry; Amazon Bedrock і Agent Platform від Google Cloud встановлюють власні дати. До v2.1.332 `sonnet` в Agent Platform від Google Cloud і Microsoft Foundry, а також `default` у Foundry вказували на Sonnet 4.5, як і `sonnet` в Amazon Bedrock Invoke API до v2.1.354, тож на старішій версії явно задавайте там новішу модель.

### Перехід на Opus 5.6 і Sonnet 5.6 (v2.1.354)

З v2.1.354 `opus` означає Opus 5.6 ($4/$20 за Mtok), а `sonnet` — Sonnet 5.6 ($2/$10 за Mtok) у більшості планів і провайдерів ([документація з налаштування моделі](https://code.claude.com/docs/en/model-config#model-aliases)). З обома моделями використовуйте v2.1.354 або новішу версію. Changelog v2.1.354 перелічує, що з ними змінюється:

- **Рівень зусиль і автокомпакція**: на обох моделях рівень зусиль починається з `medium`. Рівень або вікно автокомпакції, які ви зберегли для Opus 5.5 чи Sonnet 5.5, не переносяться, тож задайте їх знову через `/effort` або `/autocompact`.
- **Збережений вибір**: вибір Opus 5.5 і Sonnet 5.5, збережений у вашому обліковому записі, переходить на 5.6 (в Enterprise — після дозволу адміністратора). ID моделей у налаштуваннях лишаються. Щоб повернутися, виконайте `/model claude-opus-5-5`.
- **Плани Enterprise**: спершу обидві моделі вимкнені, а ввімкнути їх може адміністратор. Тоді `opus`, `sonnet` і збережений вибір 5.5 використовують їх; моделлю за замовчуванням поки що лишається Opus 5.5.
- **Зберігання даних**: модель Opus за замовчуванням тепер потребує зберігання даних (data retention), якщо для вашої організації не підтверджено нульове зберігання даних (zero data retention) з нею. Щоб лишитися на Opus 5.5, задайте `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5`.
- **Claude apps gateway**: сесії лишаються на моделях 5.5, доки адміністратор не додасть моделі 5.6 до `models`.
- **Хмарні провайдери**: модель за замовчуванням у Microsoft Foundry — Sonnet 5.6, тож розгорніть `claude-sonnet-5-6` або вкажіть у `ANTHROPIC_DEFAULT_SONNET_MODEL` модель, яку ви розгорнули. В Agent Platform від Google Cloud і більшості регіонів Amazon Bedrock запити завершуються помилкою або зависають, якщо у вас немає квоти на 5.6; задайте `ANTHROPIC_DEFAULT_OPUS_MODEL` і `ANTHROPIC_DEFAULT_SONNET_MODEL`. Bedrock лишається на старіших Opus і Sonnet в ЄС, Японії та Австралії, поки там немає профілю 5.6; `ANTHROPIC_BEDROCK_REGION_PREFIX=global` переводить усі моделі на глобальні профілі.
- **Список завдань (to-do)**: `sonnet` і `opusplan` тепер використовують Sonnet 5.6 у більшості регіонів Bedrock (раніше 4.5) і в Claude Platform on AWS (раніше 4.6), а це вимикає список завдань. `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` залишає його.
- **Auto mode у Bedrock**: сесії в терміналі та VS Code, які перейшли на Sonnet 5.6, запускаються в auto mode, якщо режим не задано. Щоб цього не було, задайте `disableAutoMode` значення `"disable"`.
- **Несумісна зміна: `CLAUDE_CODE_EXTRA_BODY`**: Sonnet 5.6 повертає помилку, якщо ця змінна, яка додає JSON до запитів до моделі, задає для мислення `disabled` або `between_tools`. Приберіть це налаштування або закріпіть Sonnet 5.5, яка приймає `between_tools`.
- **Списки дозволених моделей**: `enforceAvailableModels` залишає попередню модель за замовчуванням, коли ваш список дозволяє її, але не дозволяє нову.

### Вибір моделі

```bash
# Використання коротких назв
claude --model opus "complex architectural review"
claude --model sonnet "implement this feature"
claude --model haiku -p "format this JSON"

# Використання alias opusplan (Opus планує, Sonnet виконує)
claude --model opusplan "design and implement the API"

# Перемикання на швидкий режим під час сесії
/fast
```

### Рівні зусиль (Opus 5 / Sonnet 5 / Opus 4.8 / Opus 4.7)

Моделі Fable, Opus 5, Sonnet 5, Opus 4.8 та Opus 4.7 підтримують адаптивне міркування з рівнями зусиль, від найлегшого до найважчого: `low` (○), `medium` (◐), `high` (●), `xhigh` і `max`. Opus 5.5 і новіші, Sonnet 5.5 і новіші та Haiku 5.5 теж підтримують усі п'ять рівнів. **За замовчуванням** — `medium` на Fable 5.2, Opus 5.5 і новіших (Opus 5.6 — модель за замовчуванням у більшості планів і провайдерів з v2.1.354), Sonnet 5.5 і новіших та Haiku 5.5, `high` на Fable 5.1, Fable 5, Opus 5, Sonnet 5, Opus 4.8 (з v2.1.154), Opus 4.6 та Sonnet 4.6 і `xhigh` на Opus 4.7. `xhigh` доступний на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8 та Opus 4.7; `max` працює на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 та Sonnet 4.6 (лише для сесії). Haiku 4.5 не має рівнів зусиль. На Opus 4.6 / Sonnet 4.6 рівень зусиль за замовчуванням для підписників Pro/Max підвищено з `medium` до `high` у v2.1.117.

```bash
# Через прапорець CLI
claude --effort high "complex review"

# Через слеш-команду
/effort high

# Через змінну оточення
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (моделі Fable, Opus 5.5 і новіші, Sonnet 5.5 і новіші, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7) або max — за замовчуванням medium на Opus 5.5 і новіших, high на Opus 5
```

Щоб підвищити або знизити рівень на один крок із поля вводу промпту, натисніть `Shift+Up` або `Shift+Down`, або ж `Ctrl+X`, а потім `=` чи `-` (відпустіть Ctrl, перш ніж натиснути другу клавішу; в Apple Terminal користуйтеся саме цим варіантом). Зміна діє лише для поточної сесії. З підпискою Claude або API-ключем сесії потрібне [отримання feature flags](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching). У хмарних провайдерів ці скорочення потребують v2.1.354 або новішої та моделі Fable 5.1 чи новішої або ж Opus, Sonnet чи Haiku версії 5.5 чи новішої. У сесіях Claude apps gateway їх немає ([скорочення для рівня зусиль](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)).

Ключове слово "ultrathink" у промптах активує глибоке міркування; введене в терміналі (v2.1.311+), у VS Code або в локальній сесії на вкладці Code десктопного застосунку (в обох — v2.1.316+), воно також запускає цей хід із рівнем `xhigh` на Opus 5.5 або новішій, Sonnet 5.5 або новішій, Haiku 5.5 та Fable 5.1 або новішій (слово підсвічується веселкою, коли це можливо). В Amazon Bedrock, Agent Platform від Google Cloud і Claude apps gateway підвищення рівня ходу потребує v2.1.347 або новішої ([документація з налаштування моделі](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)). `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316) вимикає це ключове слово. Повзунок `/effort` також має перемикач **Ultracode** (Tab або `/effort ultracode [on|off]`), який **не** є рівнем зусиль моделі — з ним Claude оркеструє динамічні воркфлови на тому рівні зусиль, на якому працює сесія. З v2.1.284 він більше не примушує `xhigh` і залишається ввімкненим, коли ви змінюєте рівень; `--effort ultracode` і `effortLevel: "ultracode"` в Agent SDK і далі встановлюють `xhigh`.

---

## Ключові змінні оточення

| Змінна | Опис |
|--------|------|
| `ANTHROPIC_API_KEY` | API-ключ для автентифікації |
| `ANTHROPIC_MODEL` | Перевизначення стандартної моделі |
| `ANTHROPIC_CUSTOM_MODEL_OPTION` | Кастомна опція моделі для API |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | Перевизначення стандартного ID моделі Opus |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | Перевизначення стандартного ID моделі Sonnet |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | Перевизначення стандартного ID моделі Haiku |
| `MAX_THINKING_TOKENS` | Бюджет токенів розширеного мислення |
| `CLAUDE_CODE_EFFORT_LEVEL` | Рівень зусиль (`low`/`medium`/`high`/`xhigh`/`max`) — за замовчуванням `medium` на Fable 5.2, Opus 5.5 і новіших, Sonnet 5.5 і новіших та Haiku 5.5, `high` на Fable 5.1, Fable 5, Opus 5, Sonnet 5 та Opus 4.8 (`xhigh` на Opus 4.7); `xhigh` потребує моделі Fable, Opus 5.5 або новішої, Sonnet 5.5 або новішої, Haiku 5.5, Opus 5, Sonnet 5 або Opus 4.8/4.7; `max` працює на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 та Sonnet 4.6 |
| `CLAUDE_CODE_SIMPLE` | Мінімальний режим, встановлюється прапорцем `--bare` |
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY` | Встановіть `1`, щоб вимкнути auto memory (файли auto memory не створюються і не завантажуються) |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | Вимкнути виконання фонових завдань |
| `CLAUDE_CODE_DISABLE_CRON` | Вимкнути заплановані завдання в межах сесії (`/loop`, інструменти cron); хмарних запланованих завдань це не стосується |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` | Вимкнути git-інструкції |
| `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | Вимкнути оновлення заголовка терміналу |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | Вимкнути контекстне вікно 1M токенів |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK` | Вимкнути фолбек без стрімінгу |
| `CLAUDE_CODE_ENABLE_TASKS` | Інструменти Task використовуються за замовчуванням; встановіть `0`, щоб повернути застарілий інструмент `TodoWrite` |
| `CLAUDE_CODE_TASK_LIST_ID` | Іменований каталог завдань, спільний між сесіями |
| `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` | Увімкнути/вимкнути пропозиції промптів (`true`/`false`) |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | Увімкнути експериментальні Agent Teams |
| `CLAUDE_CODE_NEW_INIT` | Використовувати новий потік ініціалізації |
| `CLAUDE_CODE_SUBAGENT_MODEL` | Модель для виконання субагентів |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` | Каталог для seed-файлів плагінів |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` | Задайте `1`, щоб прибрати облікові дані з оточення підпроцесів, які запускає Claude Code, як-от команди Bash, хуки та stdio MCP-сервери. Розпізнає облікові дані за назвою змінної або її значенням; токени GitHub і налаштування проксі залишає на місці |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` | Перевизначити відсоток автокомпакції |
| `CLAUDE_STREAM_IDLE_TIMEOUT_MS` | Таймаут простою потоку в мілісекундах; задане вами значення підвищується щонайменше до `300000` (5 хвилин). З v2.1.347 очікування першої відповіді на власних базових URL, шлюзах, у Bedrock, Vertex і Foundry закінчується через 5 хвилин (раніше — від 5 до 6); щоб чекати довше, збільште цю змінну. З v2.1.354 запити до Bedrock із вимкненими бета-функціями (betas) або після невдалого потоку чекають до 15 хвилин і роблять менше повторних спроб, якщо не задано `CLAUDE_CODE_RETRY_WATCHDOG`; якщо задати цій змінній `300000`, це скасовується (changelog) |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | Бюджет символів для інструментів слеш-команд |
| `ENABLE_TOOL_SEARCH` | Увімкнути пошук інструментів |
| `MAX_MCP_OUTPUT_TOKENS` | Максимум токенів для виводу MCP-інструмента |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` | Встановіть `1`, щоб запитувати нестиснені відповіді моделі, якщо ваш проксі залишає стиснені незавершеними. Не рекомендовано для self-hosted runner або Remote Control; ігнорується в налаштуваннях проєкту та локальних налаштуваннях (v2.1.331) |
| `OTEL_LOG_SYSTEM_PROMPTS` | (v2.1.346) Записує кастомні та додані (append) системні промпти в span-и трасування OpenTelemetry у сесіях термінала та SDK; за замовчуванням вимкнено (за changelog; документація змінних оточення його ще не наводить) |

---

## Швидкий довідник

### Найпоширеніші команди

```bash
# Інтерактивна сесія
claude

# Швидке питання
claude -p "how do I..."

# Продовжити розмову
claude -c

# Обробити файл
cat file.py | claude -p "review this"

# JSON-вивід для скриптів
claude -p --output-format json "query"
```

### Комбінації прапорців

| Сценарій | Команда |
|----------|---------|
| Швидке код-рев'ю | `cat file \| claude -p "review"` |
| Структурований вивід | `claude -p --output-format json "query"` |
| Безпечне дослідження | `claude --permission-mode plan` |
| Автономність з безпекою | `claude --permission-mode auto` |
| CI/CD інтеграція | `claude -p --max-turns 3 --output-format json` |
| Відновлення роботи | `claude -r "session-name"` |
| Кастомна модель | `claude --model opus "complex task"` |
| Мінімальний режим | `claude --bare "quick query"` |
| Ліміт бюджету | `claude -p --max-budget-usd 2.00 "analyze code"` |

---

## Усунення несправностей

### Команда не знайдена

**Проблема:** `claude: command not found`

**Рішення:**
- Встановіть Claude Code: `curl -fsSL https://claude.ai/install.sh | bash` (нативний, рекомендовано) або `npm install -g @anthropic-ai/claude-code`
- Перевірте, що PATH включає `~/.local/bin` (нативне встановлення) або глобальний bin-каталог npm
- Запустіть `claude doctor`

### Проблеми з API-ключем

**Проблема:** Помилка автентифікації

**Рішення:**
- Встановіть API-ключ: `export ANTHROPIC_API_KEY=your-key`
- Перевірте валідність ключа та наявність достатнього балансу
- Перевірте дозволи ключа для запитуваної моделі

### Сесія не знайдена

**Проблема:** Неможливо відновити сесію

**Рішення:**
- Перегляньте доступні сесії, щоб знайти правильну назву/ID
- Сесії можуть закінчуватися після періоду неактивності
- Використовуйте `-c` для продовження останньої сесії

### Проблеми з форматом виводу

**Проблема:** JSON-вивід пошкоджений

**Рішення:**
- Використовуйте `--json-schema` для примусового дотримання структури
- Додайте явні інструкції щодо JSON у промпті
- Використовуйте `--output-format json` (а не просто просіть JSON у промпті)

### Відмова в дозволі

**Проблема:** Виконання інструменту заблоковане

**Рішення:**
- Перевірте налаштування `--permission-mode`
- Перегляньте прапорці `--allowedTools` та `--disallowedTools`
- Використовуйте `--dangerously-skip-permissions` для автоматизації (з обережністю)

---

## Додаткові ресурси

- **[Офіційний довідник CLI](https://code.claude.com/docs/en/cli-reference)** — повний довідник команд
- **[Документація Headless Mode](https://code.claude.com/docs/en/headless)** — автоматизоване виконання
- **[Слеш-команди](../01-slash-commands/)** — кастомні ярлики в Claude
- **[Посібник з памʼяті](../02-memory/)** — постійний контекст через CLAUDE.md
- **[Протокол MCP](../05-mcp/)** — інтеграція зовнішніх інструментів
- **[Розширені функції](../09-advanced-features/)** — режим планування, розширене мислення
- **[Посібник субагентів](../04-subagents/)** — делеговане виконання завдань

---

*Частина серії посібників [Claude How To](../)*

---
**Останнє оновлення**: 12 листопада 2026
**Версія Claude Code**: 2.1.322
**Джерела**:
- https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-messages
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/env-vars
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/troubleshoot-install#command-not-found-claude-after-installation
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
- https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
- https://code.claude.com/docs/en/changelog#2-1-347
- https://platform.claude.com/docs/en/about-claude/model-deprecations
**Сумісні моделі**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
