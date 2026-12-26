<!-- i18n-source: 01-slash-commands/README.md -->
<!-- i18n-source-sha: 63a1416 -->
<!-- i18n-date: 2026-04-09 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Слеш-команди

## Огляд

Слеш-команди — це ярлики, що керують поведінкою Claude під час інтерактивної сесії. Вони бувають кількох типів:

- **Вбудовані команди**: Надаються Claude Code (`/help`, `/clear`, `/model`)
- **Навички (Skills)**: Користувацькі команди, створені як файли `SKILL.md` (`/optimize`, `/pr`)
- **Команди плагінів**: Команди з встановлених плагінів (`/frontend-design:frontend-design`)
- **MCP-промпти**: Команди з MCP-серверів (`/mcp__github__list_prs`)

> **Примітка**: Кастомні слеш-команди об'єднані з навичками. Файли в `.claude/commands/` все ще працюють, але навички (`.claude/skills/`) — рекомендований підхід. Обидва створюють ярлики `/command-name`. Див. [Посібник з навичок](../03-skills/) для повного довідника.

## Довідник вбудованих команд

Вбудовані команди — це ярлики для типових дій. Доступно **60+ вбудованих команд** та **близько 20 вбудованих навичок**. Введіть `/` у Claude Code для повного списку, або `/` з літерами для фільтрації.

| Команда | Призначення |
|---------|------------|
| `/access` | Відкрити список лише для читання з програмами верифікації, до яких належить ваш обліковий запис claude.ai, наприклад Cyber Verification Program. Потрібна підписка Claude |
| `/add-dir <path>` | Додати робочий каталог |
| `/agents` | Більше не робоча команда: інтерактивний майстер видалено у v2.1.198, а з v2.1.281 `/agents` не з'являється ні в меню `/`, ні в `/help` — введення команди лише пояснює, куди перемістився майстер. Попросіть Claude створити субагентів або керувати ними, або редагуйте файли в `.claude/agents/` напряму |
| `/branch [name]` | Перейти в копію розмови на цей момент, зберігши оригінал (повернутися до нього можна через `/resume`) |
| `/fork [prompt]` | Скопіювати поточну розмову в нову **фонову сесію** й продовжити працювати тут; відтоді ці дві сесії незалежні, а копія отримує власний рядок у `claude agents` (v2.1.212+). За винятком випадків, коли копія редагує файли на місці, Claude Code вказує їй створити власний worktree перед змінами коду (вказівка щодо ізоляції потребує v2.1.221+) |
| `/subtask <task>` | Запустити **форкнутого субагента**, який успадковує всю розмову й працює над завданням, поки ви продовжуєте; після завершення його результат повертається в цю розмову (v2.1.212+) |
| `/btw <question>` | Побічне запитання без додавання в історію |
| `/chrome` | Налаштування інтеграції з Chrome |
| `/clear` | Очистити розмову (аліаси: `/reset`, `/new`) |
| `/color [color\|default]` | Встановити колір рядка промпту |
| `/compact [instructions]` | Компактизувати розмову з необов'язковими інструкціями фокусу |
| `/config` | Відкрити налаштування (аліас: `/settings`) |
| `/context` | Візуалізація використання контексту кольоровою сіткою |
| `/copy [N]` | Скопіювати відповідь у буфер; `w` записує у файл |
| `/cost` | Показати статистику використання токенів |
| `/desktop` | Продовжити в десктопному застосунку (аліас: `/app`). З підпискою Claude команда зберігає вашу сесію, відкриває її в застосунку й виходить із CLI. З обліковим записом Claude Console або API key вона питає, що відкрити в застосунку, наприклад копію вашої сесії чи нову сесію; для цього потрібна v2.1.347 або новіша (або v2.1.339 чи новіша з увімкненим отриманням feature flags), і через LLM-шлюз це недоступно. Команда недоступна на сторонньому провайдері та в сесії Claude apps gateway ([документація Desktop](https://code.claude.com/docs/en/desktop#coming-from-the-cli)) |
| `/diff` | Інтерактивний перегляд незакомічених змін |
| `/doctor` | Діагностика стану встановлення |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | Встановити рівень зусиль на інтерактивному повзунку зі стрілками. Рівні: `low` → `medium` → `high` → `xhigh` (новий у v2.1.111) → `max`. За замовчуванням — `medium` на Opus 5.5 і новіших (Opus 5.6 — модель за замовчуванням у більшості планів і провайдерів з v2.1.354), Sonnet 5.5 і новіших, Haiku 5.5 та Fable 5.2, `high` на Fable 5.1, Fable 5, Opus 5, Sonnet 5 та Opus 4.8 і `xhigh` на Opus 4.7; `xhigh` потребує Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 або новішої, Sonnet 5.5 або новішої, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8 чи Opus 4.7; `max` працює на Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 та Sonnet 4.6. Рівень, збережений до того, як `/effort` став окремим для кожної моделі, не застосовується до щойно випущених моделей, як-от Opus 5.5 (v2.1.280), а рівень, який ви зберегли для Opus 5.5 або Sonnet 5.5, не переноситься на Opus 5.6 чи Sonnet 5.6 (v2.1.354, changelog). Щоб змінити рівень на один крок лише для поточної сесії, натисніть `Shift+Up` або `Shift+Down`, або ж `Ctrl+X`, а потім `=` чи `-` ([вимоги](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)). Повзунок також має перемикач **Ultracode** (Tab або `/effort ultracode [on\|off]`) — це не рівень зусиль моделі: з ним Claude оркеструє динамічні воркфлови на тому рівні зусиль, на якому працює сесія. З v2.1.284 він більше не примушує `xhigh` і залишається ввімкненим, коли ви змінюєте рівень; `/effort ultracode` діє до кінця сесії, а налаштування `ultracode` робить його постійним. Якщо виконати команду, поки Claude працює, новий рівень почне діяти з вашого наступного повідомлення; щоб перемкнути його в межах поточного ходу, поставте в чергу повідомлення (наприклад, `keep going`), поки Claude виконує виклики інструментів |
| `/exit` | Вийти з REPL (аліас: `/quit`) |
| `/export [filename]` | Експортувати розмову у файл або буфер |
| `/extra-usage` | Налаштування додаткового використання для лімітів |
| `/fast [on\|off]` | Перемкнути швидкий режим |
| `/feedback` | Надіслати відгук |
| `/help` | Показати довідку |
| `/hooks` | Переглянути конфігурації хуків |
| `/ide` | Управління IDE-інтеграціями |
| `/init` | Ініціалізувати `CLAUDE.md`. `CLAUDE_CODE_NEW_INIT=1` для інтерактивного потоку |
| `/insights` | Згенерувати звіт аналізу сесії |
| `/install-github-app` | Налаштувати GitHub Actions |
| `/install-slack-app` | Встановити Slack-застосунок |
| `/keybindings` | Відкрити налаштування клавіш |
| `/login` | Змінити обліковий запис Anthropic |
| `/logout` | Вийти з облікового запису Anthropic |
| `/mcp` | Управління MCP-серверами та OAuth |
| `/memory` | Редагувати `CLAUDE.md`, перемкнути автопам'ять |
| `/mobile` | QR-код для мобільного (аліаси: `/ios`, `/android`) |
| `/model [model]` | Вибір моделі зі стрілками вліво/вправо для рівня зусиль. З v2.1.336 він не показує виведені з експлуатації моделі, окрім тієї, що використовується, а з v2.1.339 показує Haiku 5.5 у Bedrock, Vertex і Foundry (обидві зміни — за changelog; аліас `haiku` там і далі вказує на Haiku 4.5, згідно з документацією з конфігурації моделей). З v2.1.345 у Bedrock і Vertex він також показує версії, старіші за ту, яку ви закріплюєте налаштуванням на кшталт `ANTHROPIC_DEFAULT_OPUS_MODEL` (щоб задати власний список, використовуйте `modelPicker`), а в Bedrock, Vertex і Foundry більше не лишає вас на моделі, якою ваш обліковий запис не може користуватися, і не приховує інших версій моделі, яку ви використовуєте (changelog) |
| `/output-style [name]` | Перегляд списку та перемикання стилів виводу (повернена у v2.1.269 після видалення у v2.1.91). Без аргументу виводить список стилів і позначає поточний. Працює в headless- та Remote Control-сесіях; вибір зберігається у `.claude/settings.local.json` |
| `/passes` | Поділитися безкоштовним тижнем Claude Code |
| `/permissions` | Переглянути/оновити дозволи (аліас: `/allowed-tools`) |
| `/plan [description]` | Увійти в режим планування |
| `/plugin` | Управління плагінами |
| `/powerup` | Інтерактивні уроки з анімованими демо |
| `/privacy-settings` | Налаштування приватності (Pro/Max/Ultra) |
| `/changelog` | Переглядати нотатки до релізу кожної версії та шукати в них (v2.1.345+). Аліас: `/release-notes`, стара назва команди |
| `/reload-plugins` | Перезавантажити активні плагіни. Починаючи з v2.1.221 більшість установок активуються одразу, тож команда потрібна лише коли підсумок установки каже `Run /reload-plugins to activate.` Для плагіна, встановленого з вашої оболонки, [документація зі встановлення плагінів](https://code.claude.com/docs/en/plugins/install#install-from-your-shell) радить почати нову сесію або виконати `/reload-plugins` у вже відкритій сесії; changelog v2.1.339 каже, що відкриті сесії тепер самі завантажують щойно встановлені плагіни. |
| `/remote-control` | Віддалене керування з claude.ai (аліас: `/rc`). [Документація Remote Control](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) каже, що передана назва, як у `/remote-control My Project`, задає заголовок сесії; changelog v2.1.347 каже, що `/remote-control <message>` вмикає Remote Control і надсилає повідомлення Claude, `/rename` дає сесії назву, а `/remote-control off` вимикає його |
| `/remote-env` | Налаштування стандартного віддаленого середовища |
| `/rename [name]` | Перейменувати сесію |
| `/resume [session]` | Відновити розмову (аліас: `/continue`) |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | Псевдонім `/code-review` (v2.1.223): переглядає поточний diff або номер PR, гілку чи шлях, які ви передали — наприклад `/review 1234`. Приймає ті самі рівні зусиль і прапорці. Якщо рівень не вказано, використовує останній рівень `low`–`max`, який ви вводили |
| `/rewind` | Відкат розмови та/або коду (аліас: `/checkpoint`) |
| `/sandbox` | Перемкнути режим пісочниці |
| `/schedule [description]` | Створити/управляти хмарними запланованими завданнями |
| `/security-review` | Аналіз гілки на вразливості безпеки |
| `/skills` | Список доступних навичок |
| `/stats` | Візуалізація щоденного використання, сесій, серій |
| `/stickers` | Перевірити, чи доступні стікери Claude Code |
| `/status` | Показати версію, модель, обліковий запис |
| `/statusline` | Налаштування рядка стану |
| `/tasks` | Список/управління фоновими завданнями. З v2.1.329 також показує заплановані завдання цієї сесії, пробудження `/loop`, мету (goal) і форки цієї розмови, а `x` зупиняє один елемент, попередньо запитавши підтвердження (changelog; довідник команд їх ще не наводить) |
| `/terminal-setup` | Налаштування клавіш терміналу |
| `/theme` | Змінити колірну тему |
| `/upgrade` | Відкрити сторінку оновлення тарифу |
| `/usage` | Показати ліміти плану та статус обмежень |
| `/voice` | Перемкнути голосовий ввід push-to-talk |

### Вбудовані навички

Ці навички поставляються з Claude Code і викликаються як слеш-команди:

| Навичка | Призначення |
|---------|------------|
| `/batch <instruction>` | Оркестрація масштабних паралельних змін через worktrees |
| `/claude-api` | Завантажити довідник Claude API для мови проекту |
| `/debug [description]` | Увімкнути налагоджувальне логування |
| `/loop [interval] [prompt]` | Запускати промпт повторно за інтервалом |
| `/eval-builder [question]` | Протестувати `/code-review` на минулих помилках вашого репозиторію й налаштувати `REVIEW.md` за результатами або протестувати власний класифікатор (custom classifier) Claude Approvals. У публічній беті. Потребує входу з підпискою Claude, Claude Code v2.1.346 або новішого та отримання feature flags, згідно з [документацією eval-builder](https://code.claude.com/docs/en/eval-builder); changelog v2.1.347 називає `/eval-builder` доданою в цьому релізі (бета на платних планах Claude) |
| `/simplify [focus]` | Перевірити змінені файли на якість коду |

### Застарілі команди

| Команда | Статус |
|---------|--------|
| `/pr-comments` | Видалена в v2.1.91 — запитайте Claude напряму |
| `/vim` | Видалена в v2.1.92 — використовуйте /config → Editor mode |
| `/design consent`, `/design revoke`, `/design-login` | Видалені в v2.1.349 — окремий Claude Design закрито, і `/design-sync` вони більше не потрібні |
| `/advisor` | Застаріла. Вимикається 5 січня 2027 (UTC) для підписок Claude та облікових записів Console. Вимикається 20 січня 2027 (UTC) для організацій Enterprise з оплатою через AWS Marketplace, а також для Claude Platform on AWS і Claude Models on Google Cloud (Anthropic managed) на v2.1.353+. [Документація advisor](https://code.claude.com/docs/en/advisor) радить натомість вибрати одну сильну модель через `/model`. Щоб і далі користуватися advisor після вимкнення, задайте `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` (v2.1.353+) і перезапустіть Claude Code |

### Останні зміни

- `/fork` і `/subtask` помінялися ролями у **v2.1.212**. Тепер `/fork` копіює розмову в нову незалежну фонову сесію; поведінка форкнутого субагента, яку він мав раніше, перейшла до нової команди `/subtask`. Історія: `/fork` був аліасом `/branch` з v2.1.77 до v2.1.161; з v2.1.161 до v2.1.211 він запускав форкнутого субагента (те, що тепер робить `/subtask`). Коли agent view вимкнено, `/subtask` недоступна, а `/fork` зберігає поведінку форкнутого субагента
- `/output-style` застаріла (v2.1.73) і була видалена (v2.1.91), а потім **повернена у v2.1.269** — у v2.1.278 це знову робоча команда, що працює в headless- та Remote Control-сесіях. Стилі виводу так само лишаються доступними через `/config` → Output style або налаштування `outputStyle`; вбудовані: Default, Proactive, Explanatory, Learning, Concise (додано у v2.1.237)
- `/review` став повним псевдонімом `/code-review` — ті самі цілі, рівні зусиль і прапорці (v2.1.223). Історія: спершу він перейшов на рушій `/code-review medium` у v2.1.186, залишаючись доступним лише для PR
- Додано команду `/effort` з рівнем `max` (спершу `max` працював лише на Opus 4.6)
- Додано команду `/voice` для голосового вводу push-to-talk
- Додано команду `/schedule` для запланованих завдань
- Додано команду `/color` для кастомізації рядка промпту
- `/pr-comments` видалена в v2.1.91
- `/vim` видалена в v2.1.92
- `/ultraplan` вилучено у v2.1.222 — використовуйте режим планування
- Додано `/powerup` для інтерактивних уроків
- Додано `/sandbox` для режиму пісочниці
- Вибір `/model` тепер показує зрозумілі назви (наприклад, "Sonnet 4.6") замість ID моделей
- `/resume` підтримує аліас `/continue`
- MCP-промпти доступні як команди `/mcp__<server>__<prompt>` (див. [MCP-промпти як команди](#mcp-промпти-як-команди))
- `/schedule`, запити дозволів і хмарна пропозиція `/loop` тепер пишуть "cloud scheduled task" замість "routine" чи "cloud schedule"; `/routines` і далі працює (v2.1.332)
- `/model` отримує поле пошуку, коли в списку понад 25 моделей, з пошуком за назвами та ID моделей; натисніть ↓, щоб користуватися `s` і цифровими клавішами (v2.1.334)
- `/desktop` і `claude --desktop` працюють на комп'ютерах з Windows Arm64 (v2.1.334) і на десктопах Linux (v2.1.335)
- Tab доповнює аргументи `/model`, `/effort`, `/mcp`, `/advisor`, `/tui` і `/color`; у них, а також у меню `/plugin` і `/config`, Enter виконує введене, якщо ви не перейшли стрілками до рядка (v2.1.335)
- `/mcp enable` і `/mcp disable` без назви сервера відкривають екран MCP у терміналі; введіть `all`, щоб змінити всі сервери (v2.1.335)
- `/plugin install` у термінальній сесії приймає git-адресу — GitHub `owner/repo`, URL `https://` для клонування без імені користувача або адресу `git@` — і встановлює без кроку підтвердження, тож спершу прочитайте вихідний код плагіна (v2.1.337); якщо ввести `/plugin install <plugin>@<marketplace>` або вибрати плагін зі списку підказок команди, він встановлюється в області користувача (user scope) без кроку підтвердження (v2.1.339)
- `/release-notes` тепер називається `/changelog`: команда показує, що нового з часу вашого останнього оновлення, і підтримує пошук; стара назва і далі працює (v2.1.345)

## Кастомні команди (тепер навички)

Кастомні слеш-команди **об'єднані з навичками**. Обидва підходи створюють команди, які викликаються через `/command-name`:

| Підхід | Розташування | Статус |
|--------|-------------|--------|
| **Навички (Рекомендовано)** | `.claude/skills/<n>/SKILL.md` | Поточний стандарт |
| **Legacy-команди** | `.claude/commands/<n>.md` | Все ще працює |

Якщо навичка і команда мають однакове ім'я, **навичка має пріоритет**. Наприклад, коли існують і `.claude/commands/review.md`, і `.claude/skills/review/SKILL.md`, використовується версія навички.

### Шлях міграції

Існуючі файли `.claude/commands/` продовжують працювати без змін. Для міграції на навички:

**До (Команда):**

```
.claude/commands/optimize.md
```

**Після (Навичка):**

```
.claude/skills/optimize/SKILL.md
```

### Чому навички?

Навички пропонують додаткові можливості порівняно з legacy-командами:

- **Структура каталогів**: Пакування скриптів, шаблонів та довідкових файлів
- **Автовиклик**: Claude може запускати навички автоматично за потреби
- **Контроль виклику**: Вибір — користувач, Claude, або обидва можуть викликати
- **Виконання в субагенті**: Запуск навичок в ізольованих контекстах з `context: fork`
- **Прогресивне розкриття**: Завантаження додаткових файлів лише за потреби

### Створення кастомної команди як навички

Створіть каталог з файлом `SKILL.md`:

```bash
mkdir -p .claude/skills/my-command
```

**Файл:** `.claude/skills/my-command/SKILL.md`

```yaml
---
name: my-command
description: Що робить ця команда і коли її використовувати
---

# My Command

Інструкції для Claude при виклику цієї команди.

1. Перший крок
2. Другий крок
3. Третій крок
```

### Довідник фронтматеру

| Поле | Призначення | За замовчуванням |
|------|------------|-----------------|
| `name` | Ім'я команди (стає `/name`) | Ім'я каталогу |
| `description` | Короткий опис (допомагає Claude знати коли використовувати) | Перший непорожній рядок |
| `argument-hint` | Очікувані аргументи для автодоповнення | Немає |
| `allowed-tools` | Інструменти без запиту дозволу | Успадковується |
| `model` | Конкретна модель для використання | Успадковується |
| `disable-model-invocation` | Якщо `true`, тільки користувач може викликати | `false` |
| `user-invocable` | Якщо `false`, сховати з меню `/` | `true` |
| `context` | `fork` для запуску в ізольованому субагенті | Немає |
| `agent` | Тип агента при `context: fork` | `general-purpose` |
| `hooks` | Хуки, що реєструються під час запуску навички (будь-яка подія хука; вони діють до кінця сесії) | Немає |

### Аргументи

Команди можуть отримувати аргументи:

**Усі аргументи з `$ARGUMENTS`:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue by number
---

Fix issue #$ARGUMENTS following our coding standards
```

Використання: `/fix-issue 123` → `$ARGUMENTS` стає "123"

**Окремі аргументи з `$0`, `$1` тощо:**

```yaml
---
name: review-pr
description: Review a PR with priority
---

Review PR #$0 with priority $1
```

Використання: `/review-pr 456 high` → `$0`="456", `$1`="high"

Починаючи з v2.1.347, `$N` — це одна цифра, тож для одинадцятого й наступних аргументів використовуйте `$ARGUMENTS[10]` і далі. `$N`, записаний одразу після однієї чи двох великих літер, як-от `ID$1`, лишається як є, тож там використовуйте `$ARGUMENTS[1]` (changelog). Див. [Підстановки рядків](../03-skills/README.md#підстановки-рядків).

### Динамічний контекст з shell-командами

Виконуйте bash-команди перед промптом з допомогою `` !`command` ``:

> **Примітка (v2.1.299)**: Хуки `UserPromptSubmit` виконуються до розгортання команди, тож хук, який блокує промпт, також не дає цим `!`-командам виконатися.

```yaml
---
name: commit
description: Create a git commit with context
allowed-tools: Bash(git *)
---

## Context

- Current git status: !`git status`
- Current git diff: !`git diff HEAD`
- Current branch: !`git branch --show-current`
- Recent commits: !`git log --oneline -5`

## Your task

Based on the above changes, create a single git commit.
```

### Посилання на файли

Включайте вміст файлів з `@`:

```markdown
Review the implementation in @src/utils/helpers.js
Compare @src/old-version.js with @src/new-version.js
```

З v2.1.354 `@` пропускає деякі симлінки, що ведуть за межі проєкту. Щоб долучити такий симлінк, додайте правило дозволу `Read` для файлу, на який він веде (changelog).

## Команди плагінів

Плагіни можуть надавати кастомні команди:

```
/plugin-name:command-name
```

Або просто `/command-name`, якщо немає конфліктів імен.

**Приклади:**

```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## MCP-промпти як команди

MCP-сервери можуть надавати промпти як слеш-команди:

```
/mcp__<server-name>__<prompt-name> [arguments]
```

**Приклади:**

```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### Синтаксис дозволів MCP

Контроль доступу до MCP-серверів у дозволах:

- `mcp__github` — Доступ до всього GitHub MCP-сервера
- `mcp__github__*` — Wildcard-доступ до всіх інструментів
- `mcp__github__get_issue` — Доступ до конкретного інструменту

> **v2.1.299+:** Правило діє лише на сервер, який воно називає — `mcp__github` більше не збігається із сервером на ім'я `github__x` чи `github_`. Для сервера, нормалізоване ім'я якого містить `__`, пишіть `mcp__<повне нормалізоване ім'я>__*` (те саме стосується списків `tools:` субагентів).

## Архітектура команд

```mermaid
graph TD
    A["User Input: /command-name"] --> B{"Command Type?"}
    B -->|Built-in| C["Execute Built-in"]
    B -->|Skill| D["Load SKILL.md"]
    B -->|Plugin| E["Load Plugin Command"]
    B -->|MCP| F["Execute MCP Prompt"]

    D --> G["Parse Frontmatter"]
    G --> H["Substitute Variables"]
    H --> I["Execute Shell Commands"]
    I --> J["Send to Claude"]
    J --> K["Return Results"]
```

## Життєвий цикл команди

```mermaid
sequenceDiagram
    participant User
    participant Claude as Claude Code
    participant FS as File System
    participant CLI as Shell/Bash

    User->>Claude: Types /optimize
    Claude->>FS: Searches .claude/skills/ and .claude/commands/
    FS-->>Claude: Returns optimize/SKILL.md
    Claude->>Claude: Parses frontmatter
    Claude->>CLI: Executes !`command` substitutions
    CLI-->>Claude: Command outputs
    Claude->>Claude: Substitutes $ARGUMENTS
    Claude->>User: Processes prompt
    Claude->>User: Returns results
```

## Доступні команди в цьому каталозі

Ці приклади команд можна встановити як навички або legacy-команди.

### 1. `/optimize` — Оптимізація коду

Аналізує код на проблеми продуктивності, витоки пам'яті та можливості оптимізації.

**Використання:**

```
/optimize
[Вставте ваш код]
```

### 2. `/pr` — Підготовка Pull Request

Проводить через чекліст підготовки PR, включаючи лінтинг, тестування та форматування комітів.

**Використання:**

```
/pr
```

**Скріншот:**
![/pr](../../01-slash-commands/pr-slash-command.png)

### 3. `/generate-api-docs` — Генератор API-документації

Генерує комплексну API-документацію з вихідного коду.

**Використання:**

```
/generate-api-docs
```

### 4. `/commit` — Git-коміт з контекстом

Створює git-коміт з динамічним контекстом вашого репозиторію.

**Використання:**

```
/commit [необов'язкове повідомлення]
```

### 5. `/push-all` — Stage, Commit та Push

Stage всіх змін, створення коміту та push на remote з перевірками безпеки.

**Використання:**

```
/push-all
```

**Перевірки безпеки:**

- Секрети: `.env*`, `*.key`, `*.pem`, `credentials.json`
- API-ключі: Виявлення реальних ключів vs. заповнювачів
- Великі файли: `>10MB` без Git LFS
- Артефакти збірки: `node_modules/`, `dist/`, `__pycache__/`

### 6. `/doc-refactor` — Реструктуризація документації

Реструктуризує документацію проекту для ясності та доступності.

**Використання:**

```
/doc-refactor
```

### 7. `/setup-ci-cd` — Налаштування CI/CD-пайплайну

Впроваджує pre-commit хуки та GitHub Actions для контролю якості.

**Використання:**

```
/setup-ci-cd
```

### 8. `/unit-test-expand` — Розширення покриття тестами

Збільшує покриття тестами, націлюючись на непротестовані гілки та крайові випадки.

**Використання:**

```
/unit-test-expand
```

## Встановлення

### Як навички (Рекомендовано)

Скопіюйте у каталог навичок:

```bash
# Створити каталог навичок
mkdir -p .claude/skills

# Для кожного файлу команди створити каталог навички
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### Як legacy-команди

Скопіюйте у каталог команд:

```bash
# На рівні проекту (команда)
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/

# Персональне використання
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/
```

## Створення власних команд

### Шаблон навички (Рекомендовано)

Створіть `.claude/skills/my-command/SKILL.md`:

```yaml
---
name: my-command
description: What this command does. Use when [trigger conditions].
argument-hint: [optional-args]
allowed-tools: Bash(npm *), Read, Grep
---

# Command Title

## Context

- Current branch: !`git branch --show-current`
- Related files: @package.json

## Instructions

1. First step
2. Second step with argument: $ARGUMENTS
3. Third step

## Output Format

- How to format the response
- What to include
```

### Команда лише для користувача (без автовиклику)

Для команд з побічними ефектами, які Claude не повинен запускати автоматично:

```yaml
---
name: deploy
description: Deploy to production
disable-model-invocation: true
allowed-tools: Bash(npm *), Bash(git *)
---

Deploy the application to production:

1. Run tests
2. Build application
3. Push to deployment target
4. Verify deployment
```

## Найкращі практики

| Робіть | Не робіть |
|--------|-----------|
| Використовуйте чіткі, орієнтовані на дію назви | Не створюйте команди для одноразових завдань |
| Додавайте `description` з умовами тригеру | Не вбудовуйте складну логіку в команди |
| Тримайте команди зосередженими на одному завданні | Не хардкодьте чутливу інформацію |
| Використовуйте `disable-model-invocation` для побічних ефектів | Не пропускайте поле description |
| Використовуйте `!` для динамічного контексту | Не вважайте, що Claude знає поточний стан |
| Організуйте пов'язані файли в каталогах навичок | Не кладіть все в один файл |

## Усунення неполадок

### Команда не знайдена

**Рішення:**

- Перевірте, що файл у `.claude/skills/<n>/SKILL.md` або `.claude/commands/<n>.md`
- Перевірте поле `name` у фронтматері
- Перезапустіть сесію Claude Code
- Запустіть `/help` для перегляду доступних команд

### Команда працює не як очікувалось

**Рішення:**

- Додайте більш конкретні інструкції
- Включіть приклади у файл навички
- Перевірте `allowed-tools` при використанні bash-команд
- Спочатку тестуйте з простими вхідними даними

### Конфлікт навички та команди

Якщо обидві існують з однаковим ім'ям, **навичка має пріоритет**. Видаліть одну або перейменуйте.

## Пов'язані посібники

- **[Навички](../03-skills/)** — Повний довідник навичок (автоматично викликані можливості)
- **[Пам'ять](../02-memory/)** — Постійний контекст з CLAUDE.md
- **[Субагенти](../04-subagents/)** — Делеговані AI-агенти
- **[Плагіни](../07-plugins/)** — Пакетні набори команд
- **[Хуки](../06-hooks/)** — Автоматизація на основі подій

## Додаткові ресурси

- [Офіційна документація інтерактивного режиму](https://code.claude.com/docs/en/interactive-mode) — Довідник вбудованих команд
- [Офіційна документація навичок](https://code.claude.com/docs/en/skills) — Повний довідник навичок
- [Довідник CLI](https://code.claude.com/docs/en/cli-reference) — Опції командного рядка

---

**Останнє оновлення**: 1 листопада 2026
**Версія Claude Code**: 2.1.316
**Джерела**:
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/output-styles
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/permissions#mcp
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/eval-builder
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
**Сумісні моделі**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

*Частина серії посібників [Claude How To](../)*
