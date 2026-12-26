<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Розширені функції

Повний посібник з розширених можливостей Claude Code, включаючи режим планування, розширене мислення, автоматичний режим, фонові завдання, режими дозволів, режим друку (неінтерактивний), управління сесіями, інтерактивні функції, канали, голосовий ввід, дистанційне керування, веб-сесії, десктопний додаток, список завдань, підказки промптів, git worktrees, пісочницю, керовані налаштування та конфігурацію.

## Зміст

1. [Огляд](#огляд)
2. [Режим планування](#режим-планування)
3. [Розширене мислення](#розширене-мислення)
4. [Auto Mode](#auto-mode)
5. [Фонові завдання](#фонові-завдання)
6. [Заплановані завдання](#заплановані-завдання)
7. [Режими дозволів](#режими-дозволів)
8. [Headless Mode](#headless-mode)
9. [Управління сесіями](#управління-сесіями)
10. [Інтерактивні функції](#інтерактивні-функції)
11. [Голосовий ввід](#голосовий-ввід)
12. [Канали](#канали)
13. [Інтеграція Chrome](#інтеграція-chrome)
14. [Remote Control](#remote-control)
15. [Веб-сесії](#веб-сесії)
16. [Десктопний додаток](#десктопний-додаток)
17. [Список завдань](#список-завдань)
18. [Підказки промптів](#підказки-промптів)
19. [Git Worktrees](#git-worktrees)
20. [Пісочниця](#пісочниця)
21. [Керовані налаштування (Enterprise)](#керовані-налаштування-enterprise)
22. [Конфігурація та налаштування](#конфігурація-та-налаштування)
23. [Agent Teams](#agent-teams)
24. [Найкращі практики](#найкращі-практики)
25. [Додаткові ресурси](#додаткові-ресурси)

---

## Огляд

Розширені функції Claude Code доповнюють базові можливості плануванням, міркуванням, автоматизацією та механізмами контролю. Ці функції забезпечують складні робочі процеси для комплексних завдань розробки, ревʼю коду, автоматизації та управління кількома сесіями.

**Ключові розширені функції:**
- **Режим планування**: Створення детальних планів реалізації перед кодуванням
- **Розширене мислення**: Глибоке міркування для складних проблем
- **Auto Mode**: Фоновий класифікатор безпеки перевіряє кожну дію перед виконанням
- **Фонові завдання**: Виконання тривалих операцій без блокування розмови
- **Code Mode** (експериментальний, за замовчуванням вимкнений): Claude пише JavaScript, який робить кілька викликів інструментів за один крок. Увімкніть його через `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` у вашій оболонці або користувацьких налаштуваннях (налаштування проєкту цього не можуть); потрібні v2.1.323+, інтерактивна сесія в терміналі, підписка Claude, акаунт Console або, з v2.1.331, хмарний провайдер, як-от Amazon Bedrock, Agent Platform від Google Cloud чи Microsoft Foundry (не шлюз і не Claude for Government), а також Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 чи новіша модель. З увімкненим трасуванням OpenTelemetry потрібна v2.1.333+, а деякі налаштування не дають йому запуститися, як-от `apiKeyHelper` за прямого зʼєднання з Anthropic — див. [Code Mode](https://code.claude.com/docs/en/code-mode). [Документація Code Mode](https://code.claude.com/docs/en/code-mode#code-mode-limitations) зазначає Remote Control як недоступний і каже, що сесію не можна перетворити на фонову, а `/fork` не може запустити фонову копію; changelog v2.1.339 каже, що до Code Mode додано Remote Control, `/background` і `/fork`
- **Режими дозволів**: Контроль дій Claude (`default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`)
- **Режим друку**: Неінтерактивний запуск Claude Code для автоматизації та CI/CD (`claude -p`)
- **Управління сесіями**: Управління кількома робочими сесіями
- **Інтерактивні функції**: Клавіатурні скорочення, багаторядковий ввід та історія команд
- **Голосовий ввід**: Push-to-talk голосовий ввід з підтримкою STT для 20 мов
- **Канали**: MCP-сервери надсилають повідомлення в активні сесії (Research Preview)
- **Remote Control**: Управління Claude Code з Claude.ai або додатку Claude
- **Веб-сесії**: Запуск Claude Code у браузері на claude.ai/code
- **Десктопний додаток**: Автономний додаток для візуального перегляду diff та кількох сесій
- **Список завдань**: Постійне відстеження завдань між стисненнями контексту
- **Підказки промптів**: Розумні підказки команд на основі контексту
- **Git Worktrees**: Ізольовані робочі дерева для паралельної роботи
- **Пісочниця**: Ізоляція файлової системи та мережі на рівні ОС
- **Керовані налаштування**: Корпоративне розгортання через plist, Registry або керовані файли
- **Конфігурація**: Налаштування поведінки за допомогою JSON-файлів конфігурації

---

## Режим планування

Режим планування дозволяє Claude продумати складні завдання перед їх реалізацією, створюючи детальний план, який ви можете переглянути та затвердити.

### Що таке режим планування?

Режим планування — це двофазний підхід:
1. **Фаза планування**: Claude аналізує завдання та створює детальний план реалізації
2. **Фаза реалізації**: Після затвердження Claude виконує план

### Коли використовувати режим планування

✅ Використовуйте для:
- Складного рефакторингу кількох файлів
- Реалізації нових функцій
- Архітектурних змін
- Міграцій баз даних
- Масштабних змін API

❌ Не використовуйте для:
- Простого виправлення помилок
- Змін форматування
- Редагування одного файлу
- Швидких запитів

### Активація режиму планування

**Слеш-команда**:
```bash
/plan Implement user authentication system
```

**Прапорець CLI**:
```bash
claude --permission-mode plan
```

**Встановити за замовчуванням**:
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

**Клавіатурне скорочення**:
- `Shift + Tab` — Перемикання режимів дозволів (включно з plan)
- `Alt + M` — Перемикання режимів дозволів (лише Windows, коли середовище виконання не вмикає режим VT-вводу)

### Переваги режиму планування

- **Структурований підхід до реалізації**: Детальна розбивка кроків реалізації
- **Перегляд та затвердження**: Затвердіть або скоригуйте план перед виконанням
- **Виявлення ризиків**: Визначення потенційних проблем до реалізації
- **Чіткі фази**: Організовані фази та етапи реалізації

### Приклад: Реалізація функції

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

### Модифікація планів

```
User: Modify the plan - skip the queue for now, we'll add it later

Claude: Updated plan:
[Shows modified plan with queue removed]

User: Looks good, proceed

Claude: [Implements modified plan]
```

### Конфігурація режиму планування

Режим планування активується через прапорець CLI або слеш-команду:

```bash
# Активація режиму планування через CLI
claude --permission-mode plan

# Або використовуйте слеш-команду /plan всередині REPL
/plan Implement user authentication system
```

**Псевдонім моделі для планування**: Використовуйте `opusplan` як псевдонім моделі, щоб використовувати Opus для планування та Sonnet для виконання:

```bash
claude --model opusplan "design and implement the new API"
```

**Редагування плану зовні**: Натисніть `Ctrl+G`, щоб відкрити поточний план у зовнішньому редакторі для детальних змін.

---

## Розширене мислення

Розширене мислення дозволяє Claude витрачати більше часу на обмірковування складних проблем перед наданням рішення.

### Що таке розширене мислення?

Розширене мислення — це цілеспрямований покроковий процес міркування, де Claude:
- Розбиває складні проблеми на частини
- Розглядає кілька підходів
- Оцінює компроміси
- Продумує граничні випадки

### Активація розширеного мислення

**Клавіатурне скорочення**:
- `Option + T` (macOS) / `Alt + T` (Windows/Linux) — Перемикання розширеного мислення. На Opus 5.5 і новіших (Opus 5.6 — модель за замовчуванням у більшості планів і провайдерів з v2.1.354), Sonnet 5.5 і новіших, Haiku 5.5 та моделях Fable мислення не можна вимкнути — перемикач, `alwaysThinkingEnabled` і `MAX_THINKING_TOKENS=0` там не діють.

**Автоматична активація**:
- Увімкнено за замовчуванням для всіх моделей (Opus 5.5 і новіші, Sonnet 5.5 і новіші, Haiku 5.5, моделі Fable, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Sonnet 4.6, Haiku 4.5)
- Opus 5 / Opus 4.8: Адаптивне міркування з рівнями зусиль: `low` (○), `medium` (◐), `high` (●), `xhigh`, `max`. За замовчуванням — `medium` на Fable 5.2, Opus 5.5 і новіших (Opus 5.6 — модель за замовчуванням у більшості планів і провайдерів з v2.1.354; плани Enterprise поки що лишаються на Opus 5.5), Sonnet 5.5 і новіших та Haiku 5.5, `high` на Fable 5.1, Fable 5, Opus 5 (v2.1.219), Sonnet 5, Opus 4.8 (v2.1.154), Opus 4.6 та Sonnet 4.6 і `xhigh` на Opus 4.7. `xhigh` доступний на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8 та Opus 4.7 (на Opus 4.6 / Sonnet 4.6 натомість застосовується `high`). `max` працює на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 та Sonnet 4.6 (лише для сесії). Haiku 4.5 не має рівнів зусиль.
- Інші моделі: Фіксований бюджет до 31 999 токенів

**Методи конфігурації**:
- Перемикання: `Alt+T` / `Option+T`, або через `/config`
- Перегляд міркувань: `Ctrl+O` (детальний режим)
- Встановлення зусиль: команда `/effort` або прапорець `--effort`

**Власний бюджет**:
```bash
export MAX_THINKING_TOKENS=1024
```

**Рівень зусиль** (підтримується на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6 та Sonnet 4.6 — не на Haiku 4.5):
```bash
export CLAUDE_CODE_EFFORT_LEVEL=high   # low (○), medium (◐), high (●), xhigh (моделі Fable, Opus 5.5 і новіші, Sonnet 5.5 і новіші, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7) або max — за замовчуванням medium на Opus 5.5 і новіших, high на Opus 5 та Opus 4.8
```

**Прапорець CLI**:
```bash
claude --effort high "complex architectural review"
```

**Слеш-команда**:
```
/effort high
```

> **Примітка:** Ключове слово "ultrathink" у промптах активує режим глибокого міркування. Введене в терміналі (v2.1.311+), у VS Code або в локальній сесії на вкладці Code десктопного додатку (в обох — v2.1.316+), воно також запускає цей хід із рівнем зусиль `xhigh` на Opus 5.5 або новішій, Sonnet 5.5 або новішій, Haiku 5.5 та Fable 5.1 або новішій (слово підсвічується веселкою, коли це можливо; введене під час роботи Claude, воно підвищує рівень для решти цього ходу). В Amazon Bedrock, Agent Platform від Google Cloud і Claude apps gateway підвищення рівня ходу потребує v2.1.347 або новішої; на інших моделях натомість задайте рівень зусиль ([документація з налаштування моделі](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)). `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316) вимикає це ключове слово. Рівні зусиль `low`, `medium`, `high` та `max` підтримуються на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6 та Sonnet 4.6 (Haiku 4.5 не має жодного). `xhigh` доступний на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8 та Opus 4.7. Рівень зусиль за замовчуванням — `medium` на Fable 5.2, Opus 5.5 і новіших, Sonnet 5.5 і новіших та Haiku 5.5, `high` на Fable 5.1, Fable 5, Opus 5, Sonnet 5, Opus 4.8 (а також Opus 4.6 / Sonnet 4.6) і `xhigh` на Opus 4.7. Claude Code зберігає вибраний вами рівень окремо для кожної моделі, тож кожна модель має власний; рівень або вікно автостиснення (auto-compact), які ви зберегли для Opus 5.5 чи Sonnet 5.5, не переносяться на Opus 5.6 чи Sonnet 5.6 (v2.1.354, changelog).

### Переваги розширеного мислення

- **Глибоке міркування**: Більше часу на обдумування складних проблем
- **Кращі архітектурні рішення**: Обґрунтовані рішення з комплексною оцінкою
- **Розгляд граничних випадків**: Продумування потенційних проблем і сценаріїв
- **Ретельний аналіз**: Структурований підхід до вирішення складних проблем

### Приклад: Архітектурне рішення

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

### Конфігурація розширеного мислення

Розширене мислення контролюється через змінні оточення, клавіатурні скорочення та прапорці CLI:

```bash
# Встановлення бюджету токенів мислення
export MAX_THINKING_TOKENS=16000

# Встановлення рівня зусиль: low (○), medium (◐), high (●), xhigh (моделі Fable, Opus 5.5 і новіші, Sonnet 5.5 і новіші, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7) або max — за замовчуванням medium на Opus 5.5 і новіших, high на Opus 5 та Opus 4.8
export CLAUDE_CODE_EFFORT_LEVEL=high
```

Перемикання під час сесії за допомогою `Alt+T` / `Option+T`, встановлення зусиль через `/effort` або конфігурація через `/config`.

---

## Auto Mode

Auto Mode — це режим дозволів, який використовує фоновий класифікатор безпеки для перевірки кожної дії перед виконанням. Він дозволяє Claude працювати автономно, блокуючи небезпечні операції. Доступний на всіх планах, але вимагає відповідної моделі та провайдера.

### Вимоги

Auto mode доступний лише тоді, коли ваш акаунт відповідає всім цим вимогам:

- **План**: усі плани
- **Організація**: у Team та Enterprise auto mode доступний за замовчуванням. Адміністратори можуть вимкнути його для організації, встановивши `permissions.disableAutoMode` у `"disable"` у managed settings
- **Модель**: Claude Opus 4.6 або новіша, Sonnet 4.6 або новіша, Haiku 5.5 чи модель Fable, у кожного провайдера. В Amazon Bedrock, Agent Platform від Google Cloud (Vertex AI), Microsoft Foundry та сесіях Claude apps gateway із виконаним входом Opus 4.6 і Sonnet 4.6 потребують v2.1.328 або новішої, а Haiku 5.5 — v2.1.293 або новішої ([документація режимів дозволів](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)). Старіші моделі — Sonnet 4.5, Opus 4.5, Haiku 4.5 і моделі claude-3 — не підтримуються в жодного провайдера. За шлюзом в `ANTHROPIC_BASE_URL` auto mode відхиляє модель, чия назва в шлюзі містить "haiku", окрім `claude-haiku-5-5`, так само як відхиляє Haiku 4.5 (v2.1.323)
- **Провайдер**: доступний за замовчуванням в Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Amazon Bedrock, Agent Platform від Google Cloud (Vertex AI), Microsoft Foundry та сесіях Claude apps gateway із виконаним входом. З v2.1.158 по v2.1.206 auto mode був вимкнений у всіх цих провайдерів, окрім Anthropic API та Claude Platform on AWS, доки ви не встановлювали `CLAUDE_CODE_ENABLE_AUTO_MODE=1`; v2.1.207 прибрала цю вимогу. Змінна й далі приймається для сумісності, але з v2.1.207 не має жодного ефекту
- **Класифікатор**: Додаткова вартість токенів, окрім планів Enterprise та акаунтів Claude API, де v2.1.278+ виконує перевірку на боці сервера без оплати

> **Завершення вбудованої перевірки (v2.1.339, changelog)**: у сесіях, які підключаються до Anthropic напряму або через шлюз і не отримують серверної перевірки, що її замінює, Claude Code тепер попереджає, що вбудована перевірка безпеки auto mode завершується; у сесіях, які підключаються до Anthropic напряму або через шлюз, вона також попереджає, що зміниться для хуків, які редагують вхідні дані інструментів, коли вона завершиться. Документація тепер називає дату завершення цього резервного варіанта: з 16 лютого 2027 року, 18:00 UTC, Claude Code більше не надсилає власних запитів класифікатора, а auto mode потребує [серверної перевірки класифікатором](https://code.claude.com/docs/en/permission-modes#server-side-classifier-review) і Claude Code v2.1.345 або новішої. У сесіях без серверних перевірок, наприклад із моделлю не від Claude або за шлюзом, що не передає потрібне для перевірок, ви тоді самі схвалюєте дії, які перевіряв би auto mode, інакше Claude Code їх відхиляє. Щоб підготуватися, оновіться до v2.1.345 або новішої і перевірте, що ваші сесії отримують серверну перевірку ([When Claude Code's own classifier requests end](https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends)).

### Увімкнення Auto Mode

```bash
# Інтерактивні сесії запускаються в auto mode, якщо режим дозволів не налаштовано (v2.1.284+)
# Щоб вибрати його явно, наприклад коли ваші налаштування задають інший режим за замовчуванням:
claude --permission-mode auto

# Або перемикайтеся на нього через Shift+Tab у REPL
```

Або встановіть як режим дозволів за замовчуванням:

```bash
claude --permission-mode auto
```

Встановлення через конфігурацію:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### Як працює класифікатор

Фоновий класифікатор оцінює кожну дію в такому порядку:

1. **Правила дозволу/заборони** — Спочатку перевіряються явні правила дозволів
2. **Читання/редагування автоматично затверджуються** — Читання та редагування файлів проходять автоматично
3. **Класифікатор** — Фоновий класифікатор перевіряє дію
4. **Запасний варіант** — Повертається до запиту після 3 послідовних або 20 загальних блокувань

> **Широкі правила allow відкладаються в auto mode**: при вході в auto mode Claude Code відкидає правила allow, що дозволяють виконувати довільний код, як-от загальне `Bash(*)`, інтерпретатори із символом підстановки на кшталт `Bash(python*)`, правила оболонки, що починаються із символу підстановки, деякі шляхи із символом підстановки на кшталт `Bash($HOME/bin/*)`, команди запуску менеджерів пакетів, а також правила allow для `Agent` і `Monitor`. Вузькі правила на кшталт `Bash(npm test)` залишаються чинними, а відкинуті правила повертаються, коли ви виходите з auto mode. Changelog розширює цей список: v2.1.326 також ігнорує деякі правила оболонки із символом підстановки, наприклад ті, що не називають жодної програми, а v2.1.327 — правила, які запускають будь-який пакет, як-от `Bash(pnpm dlx *)`, а також форми зі шляхом чи версією для правил, які вже ігнорувалися (`/usr/bin/npm run:*`). Натомість ці команди вирішує перевірка безпеки.

### Заблоковані дії за замовчуванням

Auto mode блокує наступне за замовчуванням:

| Заблокована дія | Приклад |
|----------------|---------|
| Встановлення через pipe-to-shell | `curl \| bash` |
| Надсилання конфіденційних даних назовні | API-ключі, облікові дані через мережу |
| Деплой на продакшн | Команди деплою на продакшн |
| Масове видалення | `rm -rf` на великих директоріях |
| Зміни IAM | Зміни дозволів та ролей |
| Force push у main | `git push --force origin main` |

### Дозволені дії за замовчуванням

| Дозволена дія | Приклад |
|----------------|---------|
| Локальні операції з файлами | Читання, запис, редагування файлів проєкту |
| Встановлення оголошених залежностей | `npm install`, `pip install` з маніфесту |
| HTTP тільки для читання | `curl` для отримання документації |
| Push у поточну гілку | `git push origin feature-branch` |

### Конфігурація Auto Mode

**Вивести правила за замовчуванням у JSON**:
```bash
claude auto-mode defaults
```

**Налаштування довіреної інфраструктури** через керовану настройку `autoMode.environment` для корпоративних розгортань. Це дозволяє адміністраторам визначати довірені середовища CI/CD, цілі деплою та шаблони інфраструктури.

### Запасна поведінка

Коли класифікатор невпевнений, auto mode повертається до запиту користувача:
- Після **3 послідовних** блокувань класифікатором
- Після **20 загальних** блокувань класифікатором за сесію

Це гарантує, що користувач завжди зберігає контроль, коли класифікатор не може впевнено затвердити дію.

### Посів дозволів Auto-Mode

Якщо ви хочете простіший підхід без фонового класифікатора, ви можете наповнити ваш `~/.claude/settings.json` консервативним базовим набором безпечних правил дозволів. Скрипт починає з правил тільки для читання та локального інспектування, потім дозволяє вам додавати редагування, тести, локальний запис у git, встановлення пакетів та дії запису GitHub лише за потреби.

**Файл:** `09-advanced-features/setup-auto-mode-permissions.py`

```bash
# Попередній перегляд змін (без запису)
python3 09-advanced-features/setup-auto-mode-permissions.py --dry-run

# Застосувати консервативний базовий набір
python3 09-advanced-features/setup-auto-mode-permissions.py

# Додавати більше можливостей лише за потреби
python3 09-advanced-features/setup-auto-mode-permissions.py --include-edits --include-tests
python3 09-advanced-features/setup-auto-mode-permissions.py --include-git-write --include-packages
```

Скрипт додає правила в таких категоріях:

| Категорія | Приклади |
|----------|---------|
| Базові інструменти тільки для читання | `Read(*)`, `Grep(*)`, `Agent(*)`, `WebSearch(*)`, `WebFetch(*)` |
| Локальне інспектування | `Bash(git status:*)`, `Bash(git log:*)`, `Bash(git diff:*)`, `Bash(cat:*)` |
| Опціональне редагування | `Edit(*)` |
| Опціональні тести/збірка | `Bash(pytest:*)`, `Bash(python3 -m pytest:*)`, `Bash(cargo test:*)` |
| Опціональний запис у git | `Bash(git add:*)`, `Bash(git commit:*)`, `Bash(git checkout:*)`, `Bash(git switch:*)`, `Bash(git stash:*)`, `Bash(git tag:*)` |
| Менеджери пакетів | `Bash(npm ci:*)`, `Bash(npm install:*)`, `Bash(pip install:*)`, `Bash(pip3 install:*)` |
| Збірка та тести | `Bash(make:*)`, `Bash(pytest:*)`, `Bash(go test:*)` |
| Звичайні shell-команди | `Bash(ls:*)`, `Bash(cat:*)`, `Bash(wc:*)` |
| GitHub CLI | `Bash(gh pr view:*)`, `Bash(gh pr create:*)`, `Bash(gh issue list:*)` |

Небезпечні операції (`rm -rf`, `sudo`, force push, `DROP TABLE`, `terraform destroy` тощо) навмисно виключені. Скрипт ідемпотентний — повторний запуск не дублює правила.

---

## Фонові завдання

Фонові завдання дозволяють виконувати тривалі операції без блокування вашої розмови.

### Що таке фонові завдання?

Фонові завдання виконуються асинхронно, поки ви продовжуєте працювати:
- Тривалі набори тестів
- Процеси збірки
- Міграції баз даних
- Скрипти деплою
- Інструменти аналізу

**Базове використання:**
```bash
User: Run tests in background

Claude: Started task bg-1234

/tasks    # Переглянути й керувати фоновою роботою (оболонки та субагенти); звідси можна зупинити завдання
Ctrl+B    # Перевести запущену Bash-команду або агента у фон
```

### Запуск фонових завдань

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

### Управління фоновими завданнями

Запустіть `/tasks` (псевдонім `/bashes`), щоб переглянути запущені оболонки й субагенти, відкрити один із них і побачити його вивід або зупинити його. Підкоманд `/task` не існує.

```text
User: /tasks

[Opens the background-work view: running shells and subagents,
 including subagents that have finished. Select one to see its
 output, or stop it from here.]
```

### Приклад: Паралельна розробка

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

### Конфігурація

Немає блоку `settings.json` для фонових завдань. Функція керується змінною середовища:

```bash
# Повністю вимкнути фонові завдання
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
```

Паралельність теж не є налаштуванням фонових завдань — кількість одночасно запущених агентів визначає `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (за замовчуванням `64`, або `32`, якщо пам'яті 4 ГБ чи менше, з v2.1.349; до того значення могло бути лише `20`).

---

## Заплановані завдання

Заплановані завдання дозволяють автоматично запускати промпти за розкладом або як одноразові нагадування. Завдання привʼязані до сесії — вони спрацьовують лише поки Claude Code запущений. Коли ви відновлюєте сесію через `--resume` або `--continue`, Claude Code відновлює завдання, термін яких не минув, окрім одноразових завдань, час яких уже минув, і самокерованого `/loop` (запустіть `/loop` знову, щоб перезапустити його). Доступно з v2.1.72+.

### Команда `/loop`

```bash
# Явний інтервал
/loop 5m check if the deployment finished

# Природна мова
/loop check build status every 30 minutes
```

Також підтримуються стандартні 5-польні cron-вирази для точного планування.

### Одноразові нагадування

Встановлення нагадувань, які спрацьовують один раз у визначений час:

```
remind me at 3pm to push the release branch
in 45 minutes, run the integration tests
```

### Управління запланованими завданнями

| Інструмент | Опис |
|------|-------------|
| `CronCreate` | Створити нове заплановане завдання |
| `CronList` | Показати всі активні заплановані завдання |
| `CronDelete` | Видалити заплановане завдання |

**Обмеження та поведінка**:
- До **50 запланованих завдань** на сесію
- Привʼязані до сесії — відновлюються через `--resume`/`--continue`, якщо термін не минув
- Повторювані завдання автоматично закінчуються через **30 днів** після створення (7 днів до v2.1.330; повторювані завдання, створені через `CronCreate` у тих версіях, зберігають це обмеження). Вони спрацьовують востаннє, а потім видаляють себе
- Самокерований `/loop` (без інтервалу) також може зупинитися, коли ітерація завершується, а Claude не запланував наступну; встановіть `CLAUDE_CODE_LOOP_KEEPALIVE=1`, щоб запустити одну додаткову ітерацію приблизно через 20 хвилин, коли друга чи пізніша ітерація інтерактивного самокерованого циклу завершується, а нічого не заплановано
- Завдання спрацьовують лише під час роботи Claude Code — пропущені запуски не компенсуються

> **Навички, що оголошують `allowed-tools` або хуки, спершу питають (v2.1.325)**: changelog додає, що заплановані завдання та `/loop` тепер питають дозволу перед запуском навички, яка оголошує `allowed-tools` або хуки; додайте `Skill(name)` до `permissions.allow`, щоб запускати її без нагляду. "Always allow" у хостах Desktop, IDE та SDK тепер пропонує окреме правило лише тоді, коли його збереження знову дозволило б цю команду, тож заплановане завдання, яке покладалося на таке правило, тепер може чекати на вас. Документація запланованих завдань ще не описує жодної з цих змін.

### Деталі поведінки

| Аспект | Деталь |
|--------|--------|
| **Джитер повторюваних** | Запуск із запізненням до половини проміжку до наступного запуску, щонайбільше 30 хвилин; завдання `*/5 * * * *` (його створює `/loop 5m`) не затримується і стартує на 15 секунд раніше |
| **Джитер одноразових** | До 90 секунд раніше, якщо заплановано на `:00` або `:30` |
| **Пропущені запуски** | Без компенсації — пропускаються, якщо Claude Code не працював |
| **Збереження** | Відновлюються через `--resume`/`--continue`, окрім завдань із вичерпаним терміном, прострочених одноразових завдань і самокерованого `/loop`; пропущені запуски не надолужуються; якщо під час виходу між ходами вибрати **Exit and stop tasks**, завдання цієї сесії завершуються й не повертаються після відновлення (v2.1.329) |

### Хмарні заплановані завдання

Використовуйте `/schedule` для створення хмарних запланованих завдань, які працюють на інфраструктурі Anthropic:

```
/schedule daily at 9am run the test suite and report failures
```

Хмарні заплановані завдання зберігаються між перезапусками і не потребують локально запущеного Claude Code.

### Вимкнення запланованих завдань

```bash
export CLAUDE_CODE_DISABLE_CRON=1
```

### Приклад: Моніторинг деплою

```
/loop 5m check the deployment status of the staging environment.
        If the deploy succeeded, notify me and stop looping.
        If it failed, show the error logs.
```

> **Порада**: Заплановані завдання привʼязані до сесії. Для постійної автоматизації, яка переживає перезапуски, використовуйте CI/CD пайплайни, GitHub Actions або заплановані завдання десктопного додатку.

---

## Режими дозволів

Режими дозволів контролюють, які дії Claude може виконувати без явного схвалення.

### Доступні режими дозволів

| Режим | Поведінка |
|---|---|
| `default` | Тільки читання файлів; запитує дозвіл на всі інші дії |
| `acceptEdits` | Читання та редагування файлів. [Документація режимів дозволів](https://code.claude.com/docs/en/permission-modes#auto-approve-file-edits-with-acceptedits-mode) каже, що він також автоматично схвалює поширені команди файлової системи (`mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, `sed`) і запитує дозвіл на інші команди; changelog v2.1.340 каже, що він питає перед кожним `mv`, а headless-, фонові й заплановані запуски в цьому режимі потребують правила дозволу, як-от `Bash(mv *)` |
| `plan` | Тільки читання файлів (режим дослідження, без редагувань) |
| `auto` | Усі дії з перевірками фонового класифікатора безпеки |
| `bypassPermissions` | Усі дії, без перевірки дозволів (небезпечно) |
| `dontAsk` | Виконуються лише попередньо затверджені інструменти; всі інші відхиляються |

Перемикайте режими через `Shift+Tab` у CLI. Встановіть режим за замовчуванням через прапорець `--permission-mode` або налаштування `permissions.defaultMode`. Якщо режим дозволів не налаштовано, інтерактивні сесії в терміналі та VS Code починаючи з v2.1.284 запускаються в режимі auto на будь-якому плані та в будь-якого провайдера (у v2.1.283 так було лише у сторонніх провайдерів, як-от Bedrock, Agent Platform від Google Cloud і Foundry, або з вимкненою телеметрією); `permissions.defaultMode` і далі має пріоритет. В Amazon Bedrock це стосується й сесій у терміналі та VS Code, які v2.1.354 перевела на Sonnet 5.6; щоб цього не було, задайте `disableAutoMode` значення `"disable"` (changelog). Коли прапорець `--permission-mode`, файл налаштувань або це значення за замовчуванням вибирає `auto`, але режим auto недоступний для сесії, сесія запускається в режимі `default` (Manual), який спершу питає; у v2.1.323 виправлено те, що `--permission-mode auto` і налаштування `defaultMode: auto` запускали таку сесію в режимі, який міг дозволяти більше. Починаючи з v2.1.302, запуск `claude -p` або Agent SDK, у якому не задано режим дозволів, стартує в режимі Manual (значення конфігурації `default`) і відхиляє виклики інструментів, які потребують схвалення; передайте `--permission-mode` (наприклад, `auto` або `acceptEdits`) або `--allowedTools`.

### Методи активації

**Клавіатурне скорочення**:
```bash
Shift + Tab  # Цикл default → acceptEdits → plan, далі bypassPermissions/auto, коли доступні (dontAsk ніколи не зʼявляється в циклі)
```

**Слеш-команда**:
```bash
/plan                  # Увійти в режим планування
```

**Прапорець CLI**:
```bash
claude --permission-mode plan
claude --permission-mode auto
```

**Налаштування**:
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### Приклади режимів дозволів

#### Режим Default
Claude запитує підтвердження на значущі дії:

```
User: Fix the bug in auth.ts

Claude: I need to modify src/auth.ts to fix the bug.
The change will update the password validation logic.

Approve this change? (yes/no/show)
```

#### Режим Plan
Перегляд плану реалізації перед виконанням:

```
User: /plan Implement user authentication system

Claude: I'll create a plan for implementing authentication.

## Implementation Plan
[Detailed plan with phases and steps]

Ready to proceed? (yes/no/modify)
```

#### Режим Accept Edits
Автоматичне прийняття змін у файлах:

```
User: acceptEdits
User: Fix the bug in auth.ts

Claude: [Makes changes without asking]
```

### Випадки використання

**Ревʼю коду**:
```
User: claude --permission-mode plan
User: Review this PR and suggest improvements

Claude: [Reads code, provides feedback, but cannot modify]
```

**Парне програмування**:
```
User: claude --permission-mode default
User: Let's implement the feature together

Claude: [Asks for approval before each change]
```

**Автоматизовані завдання**:
```
User: claude --permission-mode acceptEdits
User: Fix all linting issues in the codebase

Claude: [Auto-accepts file edits without asking]
```

---

## Headless Mode

Режим друку (`claude -p`) дозволяє запускати Claude Code без інтерактивного вводу, ідеально для автоматизації та CI/CD. Це неінтерактивний режим, що замінює старий прапорець `--headless`.

### Що таке режим друку?

Режим друку забезпечує:
- Автоматизоване виконання скриптів
- Інтеграцію з CI/CD
- Пакетну обробку
- Виконання запланованих завдань

### Запуск у режимі друку (неінтерактивний)

```bash
# Запуск конкретного завдання
claude -p "Run all tests" --permission-mode auto

# Обробка переданого вмісту
cat error.log | claude -p "Analyze these errors"

# Інтеграція CI/CD (GitHub Actions)
- name: AI Code Review
  run: claude -p "Review PR"
```

### Додаткові приклади використання режиму друку

```bash
# Запуск завдання з захопленням виводу
claude -p "Run all tests and generate coverage report" --permission-mode auto

# Зі структурованим виводом
claude -p --output-format json "Analyze code quality"

# З вводом через stdin
echo "Analyze code quality" | claude -p "explain this"
```

### Приклад: Інтеграція CI/CD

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

### Конфігурація режиму друку

Режим друку (`claude -p`) підтримує кілька прапорців для автоматизації:

```bash
# Обмеження автономних ходів
claude -p --max-turns 5 "refactor this module"

# Структурований вивід JSON
claude -p --output-format json "analyze this codebase"

# З валідацією схеми
claude -p --json-schema '{"type":"object","properties":{"issues":{"type":"array"}}}' \
  "find bugs in this code"

# Вимкнення збереження сесії
claude -p --no-session-persistence "one-off analysis"
```

---

## Управління сесіями

Ефективне управління кількома сесіями Claude Code.

### Команди управління сесіями

| Команда | Опис |
|---------|-------------|
| `/resume` | Відновити розмову за ID або назвою |
| `/rename` | Назвати поточну сесію |
| `/fork [prompt]` | Скопіювати розмову в нову незалежну фонову сесію й продовжити працювати тут (v2.1.212+) |
| `/subtask <task>` | Запустити форкнутого субагента, який успадковує всю розмову й повертає результат сюди (v2.1.212+) |
| `/branch [name]` | Перейти в копію розмови на цей момент, зберігши оригінал |
| `claude -c` | Продовжити останню розмову |
| `claude -r "session"` | Відновити сесію за назвою або ID |

### Відновлення сесій

**Продовжити останню розмову**:
```bash
claude -c
```

**Відновити іменовану сесію**:
```bash
claude -r "auth-refactor" "finish this PR"
```

**Перейменувати поточну сесію** (всередині REPL):
```
/rename auth-refactor
```

> **Оновлення v2.1.354**: коли ви відновлюєте в терміналі розмову, яка ще відкрита в десктопному додатку або в іншому терміналі, Claude Code показує сповіщення, бо ці дві сесії не бачать роботи одна одної (changelog).

### Форки та розгалуження сесій

Копії розмови створюють три команди, і відрізняються вони тим, *де працює копія*:

`/subtask <task>` запускає форкнутого субагента, який успадковує всю розмову й працює над завданням, поки ви продовжуєте роботу, — із власним рядком у `claude agents` і результатом, що повертається у вашу розмову після завершення:

```
/subtask Investigate why the auth tests are flaky
```

`/fork [prompt]` натомість копіює розмову в нову **фонову сесію**. Копія починає з усім, що було досі, і працює незалежно — у цю розмову нічого не повертається:

```
/fork Try the OAuth approach end to end
```

Щоб самому перейти в копію, а не делегувати, використовуйте `/branch [name]`: команда зберігає оригінал і дає змогу повернутися до нього через `/resume`:

```
/branch try-oauth-instead
```

> **Примітка**: `/fork` і `/subtask` помінялися ролями у **v2.1.212**. Безпосередньо перед цим `/fork` запускав форкнутого субагента — цю поведінку тепер має `/subtask`. Коли agent view вимкнено, `/subtask` недоступна, а `/fork` зберігає поведінку форкнутого субагента.

Або відновіть сесію як нову копію з CLI:
```bash
claude --resume auth-refactor --fork-session "try OAuth instead"
```

### Збереження сесій

Сесії автоматично зберігаються і можуть бути відновлені:

```bash
# Продовжити останню розмову
claude -c

# Відновити конкретну сесію за назвою або ID
claude -r "auth-refactor"

# Відновити та розгалужити для експериментів
claude --resume auth-refactor --fork-session "alternative approach"
```

---

## Інтерактивні функції

### Клавіатурні скорочення

Claude Code підтримує клавіатурні скорочення для ефективності. Ось повний довідник з офіційної документації:

| Скорочення | Опис |
|----------|-------------|
| `Ctrl+C` | Скасувати поточний ввід/генерацію |
| `Ctrl+D` | Вийти з Claude Code |
| `Ctrl+G` | Редагувати план у зовнішньому редакторі |
| `Ctrl+L` | Перемалювати екран (лише перемальовування — подвійне натискання для `/clear` вилучено у v2.1.238) |
| `Ctrl+O` | Перемкнути детальний вивід (перегляд міркувань) |
| `Ctrl+R` | Зворотний пошук в історії |
| `Ctrl+T` | Перемкнути перегляд списку завдань |
| `Ctrl+B` | Перевести завдання у фоновий режим |
| `Esc+Esc` | Відкотити код/розмову |
| `Shift+Tab` / `Alt+M` | Перемикання режимів дозволів |
| `Option+P` / `Alt+P` | Перемкнути модель |
| `Option+T` / `Alt+T` | Перемкнути розширене мислення |

**Редагування рядка (стандартні скорочення readline):**

| Скорочення | Дія |
|----------|--------|
| `Ctrl + A` | Перейти на початок рядка |
| `Ctrl + E` | Перейти на кінець рядка |
| `Ctrl + K` | Вирізати до кінця рядка |
| `Ctrl + U` | Вирізати до початку рядка |
| `Ctrl + W` | Видалити слово назад |
| `Ctrl + Y` | Вставити (yank) |
| `Tab` | Автодоповнення |
| `↑ / ↓` | Історія команд |

### Кастомізація клавіатурних скорочень

Створюйте власні клавіатурні скорочення, запустивши `/keybindings`, що відкриває `~/.claude/keybindings.json` для редагування (v2.1.18+).

**Формат конфігурації**:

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

Встановіть привʼязку в `null`, щоб відвʼязати скорочення за замовчуванням.

### Доступні контексти

Клавіатурні скорочення привʼязані до конкретних контекстів UI:

| Контекст | Ключові дії |
|---------|-------------|
| **Chat** | `submit`, `cancel`, `cycleMode`, `modelPicker`, `thinkingToggle`, `undo`, `externalEditor`, `stash`, `imagePaste` |
| **Confirmation** | `yes`, `no`, `previous`, `next`, `nextField`, `cycleMode`, `toggleExplanation` |
| **Global** | `interrupt`, `exit`, `toggleTodos`, `toggleTranscript` |
| **Autocomplete** | `accept`, `dismiss`, `next`, `previous` |
| **HistorySearch** | `search`, `previous`, `next` |
| **Settings** | Навігація налаштуваннями |
| **Tabs** | Перемикання та управління вкладками |
| **Help** | Навігація панеллю допомоги |

Загалом 18 контекстів, включаючи `Transcript`, `Task`, `ThemePicker`, `Attachments`, `Footer`, `MessageSelector`, `DiffDialog`, `ModelPicker` та `Select`.

### Підтримка акордів

Клавіатурні скорочення підтримують послідовності акордів (комбінації з кількох клавіш):

```
"ctrl+k ctrl+s"   → Двоклавішна послідовність: натисніть ctrl+k, потім ctrl+s
"ctrl+shift+p"    → Одночасне натискання модифікаторів
```

**Синтаксис клавіш**:
- **Модифікатори**: `ctrl` (або `control`), `alt` (або `opt`, `option`, `meta`), `shift` і `cmd` (або `command`, `super`, `win`) — `cmd` є окремим модифікатором, а не псевдонімом `meta`, і розпізнається лише в терміналах, які передають клавішу Super
- **Великі літери включають Shift**: `K` еквівалентно `shift+k`
- **Спеціальні клавіші**: `escape`, `enter`, `return`, `tab`, `space`, `backspace`, `delete`, клавіші стрілок

### Зарезервовані та конфліктні клавіші

| Клавіша | Статус | Примітки |
|-----|--------|-------|
| `Ctrl+C` | Зарезервовано | Неможливо перепривʼязати (переривання) |
| `Ctrl+D` | Зарезервовано | Неможливо перепривʼязати (вихід) |
| `Ctrl+B` | Конфлікт терміналу | Префіксна клавіша tmux |
| `Ctrl+A` | Конфлікт терміналу | Префіксна клавіша GNU Screen |
| `Ctrl+Z` | Конфлікт терміналу | Призупинення процесу |

> **Порада**: Якщо скорочення не працює, перевірте конфлікти з вашим емулятором терміналу або мультиплексором.

### Tab-доповнення

Claude Code забезпечує інтелектуальне tab-доповнення:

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

### Історія команд

Доступ до попередніх команд:

```
User: <↑>  # Попередня команда
User: <↓>  # Наступна команда
User: Ctrl+R  # Пошук в історії

(reverse-i-search)`test': run all tests
```

### Багаторядковий ввід

Для складних запитів переходьте на новий рядок через `\` + Enter, Option+Enter (macOS), Shift+Enter або Ctrl+J. Термінатора `\end` немає — натисніть Enter, щоб надіслати:

```bash
User: Long complex prompt \
spanning multiple lines
```

**Приклад:**

```
User: Implement a user authentication system \
with the following requirements: \
- JWT tokens \
- Email verification \
- Password reset \
- 2FA support

Claude: [Processes the multi-line request]
```

### Inline-редагування

Редагування команд перед відправкою:

```
User: Deploy to prodcution<Backspace><Backspace>uction

[Edit in-place before sending]
```

### Режим Vim

Увімкнення Vi/Vim-клавіатурних привʼязок для редагування тексту:

**Активація**:
- Використовуйте команду `/vim` або `/config` для увімкнення
- Перемикання режимів: `Esc` для NORMAL, `i/a/o` для INSERT

**Клавіші навігації**:
- `h` / `l` — Рух вліво/вправо
- `j` / `k` — Рух вниз/вгору
- `w` / `b` / `e` — Рух по словах
- `0` / `$` — Перейти на початок/кінець рядка
- `gg` / `G` — Перейти на початок/кінець тексту

**Текстові обʼєкти**:
- `iw` / `aw` — Внутрішнє/зовнішнє слово
- `i"` / `a"` — Внутрішній/зовнішній рядок у лапках
- `i(` / `a(` — Внутрішнє/зовнішнє у дужках

### Режим Bash

Виконання shell-команд безпосередньо з префіксом `!`:

```bash
! npm test
! git status
! cat src/index.js
```

Використовуйте це для швидкого виконання команд без перемикання контексту.

---

## Голосовий ввід

Голосовий ввід забезпечує push-to-talk голосове введення для Claude Code, дозволяючи промовляти ваші промпти замість друкування.

### Активація голосового вводу

```
/voice
```

### Можливості

| Можливість | Опис |
|---------|-------------|
| **Push-to-talk** | Утримуйте клавішу для запису, відпустіть для відправки |
| **20 мов** | Розпізнавання мовлення підтримує 20 мов |
| **Власна клавіша** | Налаштуйте клавішу push-to-talk через `/keybindings` |
| **Вимога облікового запису** | Потрібен обліковий запис Claude.ai для обробки STT |

### Конфігурація

Налаштуйте клавішу push-to-talk у файлі привʼязок (`/keybindings`). Голосовий ввід використовує ваш обліковий запис Claude.ai для обробки мовлення в текст.

---

## Канали

Канали — це функція Research Preview, яка надсилає події від зовнішніх сервісів у запущену сесію Claude Code через MCP-сервери. Джерела включають Telegram, Discord, iMessage та довільні вебхуки, дозволяючи Claude реагувати на повідомлення в реальному часі без опитування.

### Підписка на канали

```bash
# Підписка на плагін каналу при запуску
claude --channels plugin:telegram@claude-plugins-official

# Підписка на кілька джерел (через пробіл)
claude --channels plugin:discord@claude-plugins-official plugin:telegram@claude-plugins-official
```

### Підтримувані інтеграції

| Інтеграція | Опис |
|-------------|-------------|
| **Discord** | Отримання та відповіді на повідомлення Discord у вашій сесії |
| **Telegram** | Отримання та відповіді на повідомлення Telegram у вашій сесії |
| **iMessage** | Отримання сповіщень iMessage у вашій сесії |
| **Webhooks** | Отримання подій від довільних джерел вебхуків |

### Конфігурація

Налаштуйте канали прапорцем `--channels` при запуску. Для корпоративних розгортань використовуйте керовану настройку для контролю дозволених плагінів каналів:

```json
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "discord" },
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

Керована настройка `allowedChannelPlugins` контролює, які плагіни каналів дозволені в організації. Вона замінює підтримуваний Anthropic список дозволених і потребує `channelsEnabled: true`.

### Як це працює

1. MCP-сервери діють як плагіни каналів, що підключаються до зовнішніх сервісів
2. Вхідні повідомлення та події надсилаються в активну сесію Claude Code
3. Claude може читати та відповідати на повідомлення в контексті сесії
4. Плагіни каналів мають бути в списку дозволених, який підтримує Anthropic, або в списку `allowedChannelPlugins` вашої організації, якщо адміністратор його задав
5. Опитування не потрібне — події надсилаються в реальному часі

---

## Інтеграція Chrome

Інтеграція Chrome підключає Claude Code до вашого браузера Chrome або Microsoft Edge для автоматизації та відлагодження веб-сторінок у реальному часі. Це бета-функція, доступна з v2.0.73+ (потрібне розширення Claude in Chrome v1.0.36+).

### Увімкнення інтеграції Chrome

**При запуску**:

```bash
claude --chrome      # Увімкнути зʼєднання з Chrome
claude --no-chrome   # Вимкнути зʼєднання з Chrome
```

**Всередині сесії**:

```
/chrome
```

Оберіть "Enabled by default" для активації інтеграції Chrome для всіх майбутніх сесій. Claude Code використовує стан входу вашого браузера, тому може взаємодіяти з автентифікованими веб-додатками.

### Можливості

| Можливість | Опис |
|------------|-------------|
| **Відлагодження в реальному часі** | Читання логів консолі, інспектування DOM-елементів, відлагодження JavaScript в реальному часі |
| **Перевірка дизайну** | Порівняння відрендерених сторінок з макетами дизайну |
| **Валідація форм** | Тестування відправки форм, валідації вводу та обробки помилок |
| **Тестування веб-додатків** | Взаємодія з автентифікованими додатками (Gmail, Google Docs, Notion тощо) |
| **Витягування даних** | Збір та обробка контенту з веб-сторінок |
| **Запис сесії** | Запис взаємодій з браузером у GIF-файли |

### Дозволи на рівні сайтів

Розширення Chrome управляє доступом до окремих сайтів. Надавайте або відкликайте доступ для конкретних сайтів у будь-який час через спливаюче вікно розширення. Claude Code взаємодіє лише з сайтами, які ви явно дозволили.

### Як це працює

Claude Code керує браузером у видимому вікні — ви можете спостерігати за діями в реальному часі. Коли браузер натрапляє на сторінку входу або CAPTCHA, Claude зупиняється і чекає, поки ви вручну обробите це, перш ніж продовжити.

### Відомі обмеження

- **Підтримка браузерів**: Chrome та Edge; Claude Code також підключається в інших браузерах на базі Chromium, як-от Brave, Arc, Vivaldi та Opera
- **WSL**: Недоступно у Windows Subsystem for Linux
- **Сторонні провайдери**: Не підтримується з провайдерами API Bedrock, Vertex або Foundry
- **Idle service worker**: Service worker розширення Chrome може переходити у неактивний стан під час тривалих сесій

> **Порада**: Інтеграція Chrome є бета-функцією. Підтримка браузерів може розширитись у майбутніх релізах.

---

## Remote Control

Remote Control дозволяє продовжити локально запущену сесію Claude Code з телефону, планшета або будь-якого браузера. Ваша локальна сесія продовжує працювати на вашому компʼютері — нічого не переміщується у хмару. Доступно на планах Pro, Max, Ultra, Team та Enterprise (v2.1.51+).

### Запуск Remote Control

**З CLI**:

```bash
# Запуск із назвою сесії за замовчуванням
claude remote-control

# Запуск із власною назвою
claude remote-control --name "Auth Refactor"
```

**Зсередини сесії**:

```
/remote-control
/rename Auth Refactor
```

> **Назва сесії чи перше повідомлення?** [Документація Remote Control](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) каже, що аргумент `/remote-control` задає назву сесії, як у `/remote-control My Project`, а щоб відключитися, треба знову виконати `/remote-control`; changelog v2.1.347 каже, що `/remote-control <message>` вмикає Remote Control і надсилає повідомлення Claude, що назву сесії задають через `/rename`, а `/remote-control off` вимикає Remote Control.

**Доступні прапорці**:

| Прапорець | Опис |
|------|-------------|
| `--name "title"` | Власна назва сесії для зручної ідентифікації |
| `--verbose` | Показувати детальні логи зʼєднання |

> **Примітка (v2.1.300)**: `claude remote-control` більше не приймає `--sandbox` чи `--no-sandbox` (вони ніколи не мали ефекту; передача будь-якого з них тепер завершується помилкою). Щоб запускати сесії Remote Control у пісочниці, встановіть `sandbox.enabled` у файлі налаштувань.

> **Код виходу та посилання для спільного доступу (v2.1.325)**: changelog додає, що `claude remote-control` тепер завершується з кодом 4, коли зупиняється сам (запуски з однією сесією й надалі завершуються з 0), і з кодом 69, коли не може зареєструватися, тож менеджер служб може запустити його знову; документація Remote Control ще не описує ці коди. Якщо підключена сесія має посилання для спільного доступу або Claude Code не може це перевірити, `/resume` і `/teleport` відключають Remote Control, коли будь-яка з них відкриває іншу розмову, яку інакше бачили б люди з посиланням; виконайте `/remote-control`, щоб підключити нову розмову. Документація Remote Control датує перевірку посилання для спільного доступу v2.1.324; changelog наводить її у v2.1.325.

> **Автопідключення спершу питає (v2.1.339)**: коли для вас увімкнено типове значення автопідключення, Claude Code у термінальній сесії питає, перш ніж увімкнути Remote Control. Адміністратор, який задає `remoteControlAtStartup` як `true` у політиці MDM або у файлі `managed-settings.json`, усе одно вмикає його, навіть для розробників, які вибрали «вимкнено». Якщо задати його лише в серверних керованих налаштуваннях, автопідключення лишається вимкненим для тих, хто вибрав «вимкнено», а тих, хто ще не вибирав, Claude Code питає (документація Remote Control).

### Підключення до сесії

Три способи підключення з іншого пристрою:

1. **URL сесії** — Виводиться в термінал при запуску сесії; відкрийте у будь-якому браузері
2. **QR-код** — Натисніть `пробіл` після запуску для відображення QR-коду для сканування
3. **Пошук за назвою** — Перегляньте ваші сесії на claude.ai/code або у мобільному додатку Claude (iOS/Android)

На claude.ai/code (v2.1.345): у більшості нових хмарних сесій і сесій Remote Control панель запущеного субагента має власне поле для повідомлень; для Remote Control потрібен Claude Code v2.1.339 або новіший (changelog). У сесіях, де доступний швидкий режим, меню моделі має перемикач **Fast mode**; для нього сесія має працювати на v2.1.340 або новішій версії. У серверному режимі або в десктопному додатку використовуйте цей перемикач замість `/fast on` і спершу перевірте вартість, бо він діє одразу ([обмеження Remote Control](https://code.claude.com/docs/en/remote-control#limitations)).

### Безпека

- **Жодних вхідних портів** не відкривається на вашому компʼютері
- **Тільки вихідний HTTPS** через TLS
- **Обмежені облікові дані** — кілька короткоживучих токенів з вузькою областю дії
- **Ізоляція сесій** — кожна віддалена сесія незалежна

### Remote Control проти Claude Code у вебі

| Аспект | Remote Control | Claude Code у вебі |
|--------|---------------|-------------------|
| **Виконання** | Працює на вашому компʼютері | Працює у хмарі Anthropic |
| **Локальні інструменти** | Повний доступ до локальних MCP-серверів, файлів та CLI | Без локальних залежностей |
| **Випадок використання** | Продовження локальної роботи з іншого пристрою | Початок роботи з нуля в будь-якому браузері |

### Обмеження

- Одна віддалена сесія на інтерактивний процес Claude Code — серверний режим (`claude remote-control`) обслуговує кілька одночасно (`--capacity`, за замовчуванням 32)
- Термінал має залишатись відкритим на хост-машині
- Якщо мережа недоступна, серверний режим завершується приблизно через 10 хвилин; інтерактивна сесія продовжує повторні спроби й перепідключається, коли мережа повертається

### Випадки використання

- Управління Claude Code з мобільного пристрою або планшета, перебуваючи далеко від робочого місця
- Використання багатшого UI claude.ai зі збереженням локального виконання інструментів
- Швидке ревʼю коду на ходу з повним локальним середовищем розробки

---

## Веб-сесії

Веб-сесії дозволяють запускати Claude Code безпосередньо у браузері на claude.ai/code або створювати веб-сесії з CLI.

### Створення веб-сесії

```bash
# Створення нової веб-сесії з CLI
claude --cloud "implement the new API endpoints"   # --remote — застарілий псевдонім
```

Це запускає сесію Claude Code на claude.ai, до якої можна отримати доступ з будь-якого браузера.

### Відновлення веб-сесій локально

Якщо ви почали сесію у вебі і хочете продовжити локально:

```bash
# Відновити веб-сесію в локальному терміналі
claude --teleport
```

Або зсередини інтерактивного REPL:
```
/teleport
```

### Випадки використання

- Почати роботу на одному компʼютері і продовжити на іншому
- Поділитися URL сесії з членами команди
- Використовувати веб-UI для візуального перегляду diff, потім перемкнутися на термінал для виконання

---

## Десктопний додаток

Десктопний додаток Claude Code надає автономний додаток з візуальним переглядом diff, паралельними сесіями та інтегрованими конекторами. Доступний для macOS та Windows, а також у бета-версії для Linux (плани Pro, Max, Ultra, Team та Enterprise).

### Встановлення

Завантажте з [claude.ai](https://claude.ai) для вашої платформи:
- **macOS**: Універсальна збірка (Apple Silicon та Intel)
- **Windows**: Інсталятори для x64 та ARM64
- **Linux** (бета): встановлення через apt; див. [Claude Desktop on Linux](https://code.claude.com/docs/en/desktop-linux)

Дивіться [Desktop Quickstart](https://code.claude.com/docs/en/desktop-quickstart) для інструкцій з налаштування.

### Передача з CLI

Передайте поточну CLI-сесію в десктопний додаток:

```
/desktop
```

`/desktop`, а також `claude --desktop` з вашої оболонки, працюють на macOS, Windows та Linux поза WSL. З підпискою Claude `/desktop` зберігає вашу сесію, відкриває її в додатку й виходить із CLI. З обліковим записом Claude Console або API-ключем ця команда питає, що відкрити в додатку, наприклад копію вашої сесії чи нову сесію; тоді обидві команди потребують v2.1.347 або новішої (або v2.1.339 чи новішої з увімкненим отриманням feature flags) і недоступні через LLM-шлюз. Windows на Arm64 потребує v2.1.334+, а Linux — v2.1.335+ і графічного робочого столу; на Linux вони недоступні в Docker, через SSH або у фоновій сесії. Жодна з цих команд не працює на сторонньому провайдері, як-от Amazon Bedrock, Agent Platform від Google Cloud чи Microsoft Foundry, а також у сесії Claude apps gateway ([документація desktop](https://code.claude.com/docs/en/desktop#coming-from-the-cli)).

### Основні функції

| Функція | Опис |
|---------|-------------|
| **Перегляд diff** | Візуальний перегляд файл за файлом з inline-коментарями; Claude читає коментарі та вносить виправлення |
| **Попередній перегляд додатку** | Автозапуск dev-серверів з вбудованим браузером для живої перевірки |
| **Моніторинг PR** | Інтеграція GitHub CLI з автовиправленням помилок CI та автозлиттям при проходженні перевірок |
| **Паралельні сесії** | Кілька сесій у бічній панелі; увімкніть кнопку **Worktree** під полем вводу, щоб дати сесії власний Git worktree (типово вимкнено) |
| **Заплановані завдання** | Повторювані завдання (щогодини, щодня, у робочі дні, щотижня), що працюють при відкритому додатку |
| **Багатий рендеринг** | Рендеринг коду, markdown та діаграм з підсвіткою синтаксису |

### Конфігурація попереднього перегляду додатку

Налаштуйте поведінку dev-сервера в `.claude/launch.json`:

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

### Конектори

Підключення зовнішніх сервісів для багатшого контексту:

| Конектор | Можливість |
|-----------|------------|
| **GitHub** | Моніторинг PR, трекінг issues, ревʼю коду |
| **Slack** | Сповіщення, контекст каналів |
| **Linear** | Трекінг issues, управління спринтами |
| **Notion** | Документація, доступ до бази знань |
| **Asana** | Управління завданнями, трекінг проєктів |
| **Calendar** | Обізнаність про розклад, контекст зустрічей |

> **Примітка**: Конектори недоступні для віддалених (хмарних) сесій.

### Віддалені та SSH-сесії

- **Віддалені сесії**: Працюють на хмарній інфраструктурі Anthropic; продовжуються навіть після закриття додатку. Доступні з claude.ai/code або мобільного додатку Claude
- **SSH-сесії**: Підключення до віддалених машин через SSH з повним доступом до віддаленої файлової системи та інструментів. Claude Code повинен бути встановлений на віддаленій машині

### Режими дозволів у десктопному додатку

Десктопний додаток підтримує ті самі режими дозволів, що й CLI:

| Режим | Поведінка |
|------|----------|
| **Manual** (за замовчуванням) | Перегляд та затвердження кожного редагування та команди |
| **Accept edits** | Редагування файлів автозатверджуються; команди потребують ручного затвердження |
| **Plan** | Перегляд підходу перед будь-якими змінами |
| **Auto** | Робота без рутинних запитів; фоновий класифікатор спершу перевіряє дії |
| **Bypass permissions** | Автоматичне виконання (лише у пісочниці, контролюється адміністратором) |

### Корпоративні функції

- **Консоль адміністратора**: Контроль доступу до вкладки Code та налаштувань дозволів для організації
- **Розгортання через MDM**: Розгортання через MDM на macOS або MSIX на Windows
- **Інтеграція SSO**: Вимога єдиного входу для членів організації
- **Керовані налаштування**: Централізоване управління конфігурацією команди та доступністю моделей

---

## Список завдань

Функція списку завдань забезпечує постійне відстеження завдань, яке переживає стиснення контексту (коли історія розмови обрізається для вміщення в контекстне вікно).

### Перемикання списку завдань

Натисніть `Ctrl+T` для перемикання перегляду списку завдань під час сесії.

### Постійні завдання

Завдання зберігаються між стисненнями контексту, гарантуючи, що тривалі робочі елементи не втрачаються при обрізці контексту розмови. Це особливо корисно для складних, багатоетапних реалізацій.

### Іменовані директорії завдань

Використовуйте змінну оточення `CLAUDE_CODE_TASK_LIST_ID` для створення іменованих директорій завдань, спільних між сесіями:

```bash
export CLAUDE_CODE_TASK_LIST_ID=my-project-sprint-3
```

Це дозволяє кільком сесіям використовувати один список завдань, що корисно для командних робочих процесів або проєктів з кількома сесіями.

---

## Підказки промптів

Підказки промптів відображають напівпрозорі приклади команд на основі вашої git-історії та поточного контексту розмови.

### Як це працює

- Підказки зʼявляються як напівпрозорий текст під вашим вводом
- Натисніть `Tab` або `Right arrow`, щоб вставити підказку в поле вводу промпту, потім `Enter` для відправки
- Почніть друкувати, щоб відхилити її
- Підказки враховують контекст, використовуючи git-історію та стан розмови
- **VS Code (v2.1.325)**: після відповіді Claude панель розширення може показати запропонований наступний промпт сірим курсивом у порожньому полі промпту. Натисніть `Tab`, щоб перетворити його на текст, який можна редагувати, а потім надішліть; натискання `Enter` до прийняття підказки не надсилає її. Кожна підказка використовує короткий фоновий запит, що зараховується до лімітів використання вашого плану або до витрат на API

### Вимкнення підказок промптів

```bash
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
```

Або встановіть `promptSuggestionEnabled` у `false` у файлі налаштувань чи вимкніть **Prompt suggestions** у `/config`. У VS Code задайте це в `~/.claude/settings.json`: нові розмови перестають показувати підказки, а відкриті — після виконання **Developer: Reload Window**. `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` має пріоритет над цим налаштуванням, тож якщо ви встановили його в `true`, змініть на `false` там, де ви його задали.

---

## Git Worktrees

Git Worktrees дозволяють запускати Claude Code в ізольованому робочому дереві, забезпечуючи паралельну роботу на різних гілках без stash або перемикання.

### Запуск у Worktree

```bash
# Запуск Claude Code в ізольованому робочому дереві
claude --worktree
# або
claude -w
```

### Розташування Worktree

Робочі дерева створюються за адресою:
```
<repo>/.claude/worktrees/<n>
```

### Sparse Checkout для монорепозиторіїв

Використовуйте налаштування `worktree.sparsePaths` для виконання sparse-checkout у монорепозиторіях, зменшуючи використання диску та час клонування:

```json
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-package", "shared/"]
  }
}
```

Додайте `.claude`, щоб кожен worktree також отримував `.claude/settings.json` і `.claude/rules/` репозиторію.

### Інструменти та хуки Worktree

| Елемент | Опис |
|------|-------------|
| `ExitWorktree` | Інструмент для виходу та очищення поточного робочого дерева |
| `WorktreeCreate` | Подія хуку при створенні робочого дерева. Нехай хук виводить реальний шлях: Claude Code відхиляє шлях, що проходить через символьне посилання нижче кореня репозиторію, і з v2.1.325 `EnterWorktree` теж |
| `WorktreeRemove` | Подія хуку при видаленні робочого дерева |

> **Ізольовані робочі дерева відхиляють деякі команди git (v2.1.325)**: changelog додає, що ізольованій сесії або агенту в робочому дереві тепер відмовляють у `git bisect run`, `git maintenance register|start` та командах налаштування `scalar`, і повідомляють, що й далі працює. Документація з робочих дерев цього ще не описує.

### Автоочищення

Якщо в робочому дереві не було зроблено змін, воно автоматично очищується при завершенні сесії.

### Випадки використання

- Робота над feature-гілкою зі збереженням незміненої основної гілки
- Запуск тестів в ізоляції без впливу на робочу директорію
- Спроба експериментальних змін у одноразовому середовищі
- Sparse-checkout конкретних пакетів у монорепозиторіях для швидшого запуску

---

## Пісочниця

Пісочниця забезпечує ізоляцію файлової системи та мережі на рівні ОС для Bash-команд, що виконуються Claude Code. Це доповнює правила дозволів і забезпечує додатковий рівень безпеки.

### Увімкнення пісочниці

**Слеш-команда** (оберіть автоматичний дозвіл (auto-allow) або звичайні дозволи (regular permissions) на її вкладці **Mode**; зберігає ваш вибір у `.claude/settings.local.json` для цього проєкту):
```text
/sandbox
```

**Файл налаштувань** (усі проєкти): встановіть `"sandbox": { "enabled": true }` у `~/.claude/settings.json`.

**Для однієї сесії**, без запису у файл налаштувань:
```bash
claude --settings '{"sandbox": {"enabled": true}}'
```

> Прапорців `claude --sandbox` / `--no-sandbox` не існує. Починаючи з v2.1.300, передача їх у `claude remote-control` завершується помилкою.

> **Увімкнення пісочниці більше не пропускає запити дозволу (з v2.1.324 згідно з settings reference; changelog наводить це у v2.1.325)**: `sandbox.autoAllowBashIfSandboxed` тепер за замовчуванням `false`, тож Bash-команди в пісочниці проходять звичайний процес дозволів, і вирішують ваші правила allow та режим дозволів. Вкладка **Mode** у `/sandbox` називає це режимом звичайних дозволів (regular permissions); приклади з файлом налаштувань і для окремої сесії вище стартують у ньому. Щоб запускати команди в пісочниці без запиту дозволу (режим auto-allow), також встановіть `"autoAllowBashIfSandboxed": true` у блоці `sandbox`, наприклад `claude --settings '{"sandbox": {"enabled": true, "autoAllowBashIfSandboxed": true}}'`. У керованих налаштуваннях додайте його до блоку `sandbox` вашого керованого джерела з найвищим рангом.
>
> Auto-allow усе ж має обмеження: команди, які не можуть виконатися в пісочниці, проходять звичайний процес дозволів; правила `deny` та правила `ask` з обмеженням за вмістом, як-от `Bash(git push *)`, і далі діють, хоча просте правило ask `Bash` для команд у пісочниці пропускається, окрім режиму планування та, з v2.1.345, auto mode; з v2.1.345 деякі команди, що вказують шлях, на який поширюється правило deny для `Read` або `Edit`, і далі можуть запитувати дозвіл або блокуватися, навіть коли цей шлях є у списку `allowRead`; `rm` або `rmdir`, спрямовані на критичний шлях (critical path), проходять звичайний процес дозволів; команди інструмента Monitor не схвалюються автоматично; а `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` вимикає auto-allow. Деякі команди в пісочниці, як-от `FOO=bar npm test`, `make CC=clang` або `eval "ls"`, теж проходять звичайний процес дозволів, де вирішують ваші правила allow та режим дозволів. У режимі планування auto-allow не розширює схвалення. Повний перелік — у розділі [Команди, про які auto-allow усе ще може запитувати](https://code.claude.com/docs/en/sandbox-reference#commands-auto-allow-can-still-ask-about).
>
> **Auto-allow і auto mode (v2.1.345)**: auto-allow — це режим пісочниці, а auto mode — режим дозволів. З v2.1.345 auto-allow не схвалює команди в auto mode: класифікатор перевіряє Bash-команди в пісочниці, як і будь-які інші, а просте правило ask `Bash` застосовується до кожної Bash-команди. Якщо в auto mode кожна команда запитує дозвіл, видаліть це правило або звузьте його до конкретних команд, як-от `Bash(git push *)`. У попередніх версіях команди, які схвалював auto-allow, могли оминати класифікатор ([Як дозволи взаємодіють із пісочницею](https://code.claude.com/docs/en/permissions#how-permissions-interact-with-sandboxing)).

### Налаштування конфігурації

| Налаштування | Опис |
|---------|-------------|
| `sandbox.enabled` | Увімкнути або вимкнути пісочницю |
| `sandbox.failIfUnavailable` | Не запускатися, якщо пісочниця не може запуститися, замість роботи без пісочниці — окрім середовища, розміщеного Anthropic, де сесія все одно може запуститися (settings reference). Claude Code у вебі, хмарні заплановані завдання та хмарні сесії Cowork запускаються попри це (v2.1.325): розміщений контейнер не має пісочниці для команд. Без цього ключа, коли пісочниця не запускається, Claude Code відхиляє команду, яку Claude намагався виконати, вимикає пісочницю з повідомленням `Sandboxing is disabled for the rest of this session` і виконує подальші команди Claude у цій сесії без пісочниці ([sandbox troubleshooting](https://code.claude.com/docs/en/sandbox-troubleshooting#sandbox-is-enabled-but-failed-to-initialize)); щоб повторити спробу з пісочницею, перезапустіть Claude Code |
| `sandbox.autoAllowBashIfSandboxed` | Запускати Bash-команди в пісочниці без запиту дозволу (режим auto-allow). За замовчуванням `false` з v2.1.324 згідно з settings reference (changelog наводить це у v2.1.325), тож команди в пісочниці проходять через ваші правила allow та режим дозволів; що й далі запитує дозвіл при `true`, див. у примітці вище. З v2.1.345 це налаштування не схвалює команди в auto mode |
| `sandbox.filesystem.allowWrite` | Шляхи з дозволом на запис |
| `sandbox.filesystem.allowRead` | Шляхи з дозволом на читання |
| `sandbox.filesystem.denyRead` | Шляхи з забороною читання |
| `sandbox.filesystem.ask` | (v2.1.354) Шляхи, які ви схвалюєте, перш ніж ними скористаються команди в пісочниці: коли помилка заблокованої команди називає такий шлях, ви бачите запит дозволу після того, як Claude завершить відповідь. Запис — це шлях або обʼєкт із `path` і необовʼязковим `access: "write"` (блокує лише запис), `reason` (текст для запиту) або `yesLasts: "session"` (прибирає можливість зберегти ваше схвалення для наступних сесій). `reason` ігнорується в проєктних і локальних налаштуваннях, а `claude -p` блокує шлях без запиту ([settings reference](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)) |
| `sandbox.enableWeakerNetworkIsolation` | Увімкнути слабшу ізоляцію мережі на macOS |
| `sandbox.allowManagedExcludedCommandsOnly` | (v2.1.345, керовані налаштування) З ним виключати команди з пісочниці можуть лише адміністратори (за changelog; settings reference його ще не наводить) |
| `sandbox.allowNewRepositories` | (v2.1.346+, macOS; користувацькі або керовані налаштування) Дозволити командам у пісочниці клонувати або створювати Git-репозиторій у новій теці до двох рівнів углиб вашої робочої директорії, як-от `lib` або `vendor/lib`; шлях, що починається з крапки, як-от `.build/lib`, і далі заблоковано. Увімкнення послаблює пісочницю. За замовчуванням `false`; тоді `git clone` у пісочниці в нову теку вашої робочої директорії може завершитися помилкою `Operation not permitted` |

> **Коли пісочниця не може запуститися (Linux і WSL, v2.1.341)**: Claude Code тепер пояснює чому (changelog). Введіть `/status`, щоб побачити рядок **Sandbox not running** із причиною (v2.1.327+). Коли бракує програми, потрібної пісочниці, `/sandbox` показує лише свою вкладку **Dependencies**, яка позначає відсутні програми й також може повідомити про обмеження AppArmor в Ubuntu для bubblewrap; встановіть їх або усуньте обмеження, а потім перезапустіть Claude Code.

> **Зміни пісочниці у v2.1.345 і v2.1.346 (changelog)**: на macOS і Linux пісочниця залишає власну програму Claude Code доступною лише для читання, тож якщо ваш проєкт встановлює Claude Code або Agent SDK, виконуйте `npm ci` чи оновлюйте цей пакет поза пісочницею (v2.1.346). Пісочниця також шукає `@anthropic-ai/sandbox-runtime` у вашому `PATH`; якщо Java-інструменти втрачають доступ до мережі, перевстановіть його з `--prefix ~/.npm-global` (v2.1.345).

### Облікові дані, приховані за замовчуванням (v2.1.341)

На macOS, Linux і WSL2 пісочниця тепер за замовчуванням приховує від команд у пісочниці типові місця зберігання облікових даних: `~/.ssh` (крім `known_hosts`, `allowed_signers` і до 100 файлів `*.pub`), `~/.aws`, `~/.config/gcloud`, `~/.azure`, `~/.okta`, `~/.vault-token`, `~/.terraform.d/credentials.tfrc.json` і `~/.terraformrc` від Terraform, `~/.gnupg` та файли токенів входу самого Claude Code. Облікові дані npm, GitHub CLI, Git через HTTPS, Docker і Kubernetes лишаються доступними для читання, а змінні середовища не охоплено.

- Список стосується лише команд у пісочниці. Інструмент Read і повторні запуски поза пісочницею все ще можуть читати ці місця; щоб заблокувати інструмент Read, додайте правило заборони, наприклад `Read(~/.aws/**)`.
- Список не діє, якщо ви вимикаєте ізоляцію файлової системи через `sandbox.filesystem.disabled` або, на Linux і WSL2, якщо задаєте `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`. Місце також доступне для читання, якщо ви запускаєте Claude Code всередині нього або надаєте до нього доступ на запис, наприклад через `filesystem.allowWrite` чи `--add-dir`. На Linux і WSL2 команда може прочитати місце, яке створено або замінено після запуску цієї команди.
- На Linux з v2.1.346 більшість записів, які команда в пісочниці робить у прихований `~/.ssh`, `~/.aws` або `~/.okta`, завершуються помилкою; раніше вони непомітно губилися (changelog).
- Щоб знову дозволити командам у пісочниці читати одне місце, додайте його точний шлях до `sandbox.filesystem.allowRead` у ваших користувацьких налаштуваннях. Щоб вимкнути весь список, задайте `sandbox.credentials.preset` як `"none"` (типове значення `"standard"`; лише користувацькі або керовані налаштування).
- Деякі сесії на вкладці **Code** у Claude Desktop залишають ці місця доступними для читання навіть зі значенням `"standard"`. Наприклад, з v2.1.345, коли пісочницю вмикає лише `allowedWorkspaceFolders` у Claude Desktop, команди в пісочниці там знову можуть читати збережені дані входу SSH і хмарних сервісів (changelog). Які сесії Desktop приховують ці місця, може змінюватися, тож у `~/.claude/settings.json` додайте запис `deny` до `sandbox.credentials.files` для кожного місця, яке потрібно приховати, а кожне місце, яке має бути доступним для читання, додайте до `sandbox.filesystem.allowRead` ([Приховані облікові дані в Claude Desktop](https://code.claude.com/docs/en/sandbox-reference#hidden-credentials-in-claude-desktop)).

### Приклад конфігурації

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

### Як це працює

- Bash-команди виконуються у пісочниці з обмеженим доступом до файлової системи
- Мережевий доступ може бути ізольований для запобігання небажаним зовнішнім зʼєднанням
- Працює разом з правилами дозволів для глибокого захисту
- Записи з пісочниці в налаштування, навички, агенти, команди та хуки `.claude` відхиляються і в доданих директоріях, як і в теці запуску (v2.1.325; changelog додає це, а список захищених шляхів у документації пісочниці ще не згадує додані директорії)
- На macOS Seatbelt блокує всі мережеві зʼєднання, крім зʼєднання з проксі пісочниці; `sandbox.enableWeakerNetworkIsolation` **послаблює** цю ізоляцію і потрібен лише для інструментів на кшталт Go CLI за MITM-проксі `httpProxyPort`

### Випадки використання

- Безпечний запуск ненадійного або згенерованого коду
- Запобігання випадковим змінам файлів за межами проєкту
- Обмеження мережевого доступу під час автоматизованих завдань

---

## Керовані налаштування (Enterprise)

Керовані налаштування дозволяють корпоративним адміністраторам розгортати конфігурацію Claude Code по всій організації за допомогою платформних засобів управління.

### Методи розгортання

| Платформа | Метод | Починаючи з |
|----------|--------|-------|
| macOS | Керовані plist-файли (MDM) | v2.1.51+ |
| Windows | Реєстр Windows | v2.1.51+ |
| Кросплатформний | Керовані файли конфігурації | v2.1.51+ |
| Кросплатформний | Керовані drop-ins (директорія `managed-settings.d/`) | v2.1.83+ |

### Керовані Drop-ins

Починаючи з v2.1.83, адміністратори можуть розгортати кілька файлів керованих налаштувань у директорію `managed-settings.d/`. Файли обʼєднуються в алфавітному порядку, дозволяючи модульну конфігурацію між командами. Директорія розташована поруч із `managed-settings.json` у системній директорії (`/Library/Application Support/ClaudeCode/` на macOS, `/etc/claude-code/` на Linux, `C:\Program Files\ClaudeCode\` на Windows):

```
/etc/claude-code/managed-settings.d/
  00-org-defaults.json
  10-team-policies.json
  20-project-overrides.json
```

### Доступні керовані налаштування

| Налаштування | Опис |
|---------|-------------|
| `permissions.disableBypassPermissionsMode` | Встановіть `"disable"`, щоб заборонити користувачам вмикати обхід дозволів |
| `availableModels` | Обмежити моделі, доступні для вибору |
| `allowedChannelPlugins` | Контролювати дозволені плагіни каналів |
| `autoMode.environment` | Налаштувати довірену інфраструктуру для auto mode |
| `permissions.webFetchAllowRulesSkipAsk` | (v2.1.345) Claude завантажує сайти, які ви дозволили, не питаючи, навіть якщо правило змушує його питати про всі інші (за changelog; settings reference його ще не наводить) |
| Власні політики | Організаційні політики дозволів та інструментів |

> **Недійсні значення в керованому блоці `sandbox` (несумісна зміна з v2.1.283, оголошена у v2.1.345)**: Claude Code більше не ігнорує їх, тож вони можуть обмежувати команди або зупиняти запуск; `claude doctor` показує більшість таких значень (changelog). Кожне поле перевіряється окремо: `"true"` або `"false"` у лапках вважається відповідним булевим значенням, а `/status` просить прибрати лапки; будь-яке інше недійсне булеве значення, яке вмикає пісочницю чи одне з її обмежень, як-от `enabled`, вважається `true`, а таке, що їх послаблює, як-от `allowUnsandboxedCommands`, вважається `false`; недійсне `failIfUnavailable` відкидається; у списку поза `credentials`, як-от `excludedCommands`, недійсний запис відкидається, а решта списку зберігається. Поки `network.deniedDomains` або будь-який запис у ньому недійсний, керований `network.allowedDomains` нічого не дозволяє, а поки `filesystem.denyRead`, `filesystem.denyWrite` або будь-який запис у будь-якому з них недійсний, і `filesystem.allowRead`, і `filesystem.allowWrite` не застосовуються, доки ви не виправите список заборон ([Недійсні значення всередині `sandbox`](https://code.claude.com/docs/en/managed-settings#invalid-values-inside-sandbox)).

### Приклад: macOS Plist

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

> **Де розміщувати ключі в профілі**: використовуйте ті самі ключі верхнього рівня, що й у `managed-settings.json`, у домені `com.anthropic.claudecode` ([документація](https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy)). З v2.1.341 Claude Code також читає налаштування, вкладені в ключ `Settings`, але з v2.1.345 знову ігнорує там `cleanupPeriodDays` і `desktopSessionCleanupPeriodDays`, як до v2.1.341; задавайте ці два ключі поза `Settings` (changelog).

---

## Конфігурація та налаштування

### Розташування файлів конфігурації

1. **Налаштування користувача**: `~/.claude/settings.json`
2. **Налаштування проєкту**: `.claude/settings.json` (у репозиторії)
3. **Локальні налаштування проєкту**: `.claude/settings.local.json` (не в репозиторії)
4. **Керовані налаштування**: `managed-settings.json` у системній директорії (див. розділ про керовані налаштування вище)

### Повний приклад конфігурації

**Конфігурація основних розширених функцій** (`.claude/settings.json`):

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

Скрипти хуків отримують вхідні дані інструмента як JSON через stdin (наприклад, `tool_input.file_path`); підстановки `${file_path}` немає. MCP-сервери не є ключем налаштувань — визначайте їх у `.mcp.json` у корені проєкту:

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

**Розширений приклад конфігурації:**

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

GitHub MCP-сервер для цього налаштування розміщується в `.mcp.json`, як показано вище.

### Змінні оточення

Перевизначення конфігурації через змінні оточення:

```bash
# Вибір моделі
export ANTHROPIC_MODEL=claude-opus-4-6
export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4-6
export ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-6
export ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-4-5

# Конфігурація API
export ANTHROPIC_API_KEY=sk-ant-...

# Конфігурація мислення
export MAX_THINKING_TOKENS=16000
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (моделі Fable, Opus 5.5 і новіші, Sonnet 5.5 і новіші, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7) або max — за замовчуванням medium на Opus 5.5 і новіших, high на Opus 5 та Opus 4.8 (підтримується на моделях Fable, Opus 5.5 і новіших, Sonnet 5.5 і новіших, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6)

# Перемикачі функцій
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1    # Вимкнути auto memory (файли auto memory не створюються і не завантажуються)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
export CLAUDE_CODE_DISABLE_CRON=1
export CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=true
export CLAUDE_CODE_DISABLE_TERMINAL_TITLE=true
export CLAUDE_CODE_DISABLE_1M_CONTEXT=true
export CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=true
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
export CLAUDE_CODE_ENABLE_TASKS=0          # Інструменти Task використовуються за замовчуванням; 0 повертає застарілий інструмент TodoWrite
export CLAUDE_CODE_SIMPLE=true              # Встановлюється прапорцем --bare

# Конфігурація MCP
export MAX_MCP_OUTPUT_TOKENS=50000
export ENABLE_TOOL_SEARCH=true

# Управління завданнями
export CLAUDE_CODE_TASK_LIST_ID=my-project-tasks

# Agent teams (експериментально)
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1

# Конфігурація субагентів та плагінів
export CLAUDE_CODE_SUBAGENT_MODEL=sonnet
export CLAUDE_CODE_PLUGIN_SEED_DIR=./my-plugins
export CLAUDE_CODE_NEW_INIT=1

# Підпроцеси та стрімінг
# Прибрати облікові дані (розпізнаються за назвою змінної або значенням) з оточення підпроцесів, які запускає
# Claude Code, як-от команди Bash, хуки та stdio MCP-сервери; токени GitHub і налаштування проксі залишаються
export CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1
export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80
export CLAUDE_STREAM_IDLE_TIMEOUT_MS=600000                 # 10 хвилин; значення, менші за 300000, підвищуються до 300000
export ANTHROPIC_CUSTOM_MODEL_OPTION=my-custom-model
export SLASH_COMMAND_TOOL_CHAR_BUDGET=50000
```

### Команди управління конфігурацією

```
User: /config
[Opens interactive configuration menu]
```

Команда `/config` надає інтерактивне меню для перемикання налаштувань, таких як:
- Розширене мислення увімк./вимк.
- Детальний вивід
- Режим дозволів
- Вибір моделі

### Конфігурація на рівні проєкту

Створіть `.claude/settings.json` у вашому проєкті:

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

MCP-сервери проєкту розмістіть у `.mcp.json` у корені проєкту:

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

Для `PROJECT_DB_URL` використовуйте користувача бази даних лише для читання; налаштування лише для читання див. у [MCP → приклад із базою даних](../05-mcp/README.md).

---

## Agent Teams

Agent Teams — це експериментальна функція, яка дозволяє кільком екземплярам Claude Code співпрацювати над завданням. Вимкнена за замовчуванням.

### Увімкнення Agent Teams

Увімкнення через змінну оточення або налаштування:

```bash
# Змінна оточення
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

Або додайте до вашого JSON-файлу налаштувань:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### Як працюють Agent Teams

- **Лідер команди** координує загальне завдання та делегує підзавдання товаришам по команді
- **Товариші по команді** працюють незалежно, кожен зі своїм контекстним вікном
- **Спільний список завдань** забезпечує самокоординацію між членами команди
- Використовуйте визначення субагентів (`.claude/agents/` або прапорець `--agents`) для визначення ролей та спеціалізацій товаришів

### Режими відображення

Agent Teams підтримують два режими відображення, що налаштовуються прапорцем `--teammate-mode`:

| Режим | Опис |
|------|-------------|
| `in-process` (за замовчуванням) | Товариші працюють у тому ж процесі терміналу |
| `tmux` | Кожен товариш отримує окрему розділену панель (потрібен tmux або iTerm2) |
| `auto` | Автоматичний вибір найкращого режиму відображення |

```bash
# Використання tmux для відображення товаришів
claude --teammate-mode tmux

# Явне використання in-process режиму
claude --teammate-mode in-process
```

### Випадки використання

- Великі завдання рефакторингу, де різні товариші обробляють різні модулі
- Паралельне ревʼю коду та реалізація
- Координовані зміни кількох файлів по всій кодовій базі

> **Примітка**: Agent Teams є експериментальною функцією і може змінитися у майбутніх релізах. Дивіться [code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams) для повного довідника.

---

## Найкращі практики

### Режим планування
- ✅ Використовуйте для складних багатоетапних завдань
- ✅ Переглядайте плани перед затвердженням
- ✅ Модифікуйте плани за потреби
- ❌ Не використовуйте для простих завдань

### Розширене мислення
- ✅ Використовуйте для архітектурних рішень
- ✅ Використовуйте для вирішення складних проблем
- ✅ Переглядайте процес мислення
- ❌ Не використовуйте для простих запитів

### Фонові завдання
- ✅ Використовуйте для тривалих операцій
- ✅ Моніторте прогрес завдань
- ✅ Коректно обробляйте помилки завдань
- ❌ Не запускайте занадто багато паралельних завдань

### Дозволи
- ✅ Використовуйте `plan` для ревʼю коду (тільки читання)
- ✅ Використовуйте `default` для інтерактивної розробки
- ✅ Використовуйте `acceptEdits` для автоматизованих робочих процесів
- ✅ Використовуйте `auto` для автономної роботи із запобіжниками безпеки
- ❌ Не використовуйте `bypassPermissions` без крайньої необхідності

### Сесії
- ✅ Використовуйте окремі сесії для різних завдань
- ✅ Зберігайте важливі стани сесій
- ✅ Очищайте старі сесії
- ❌ Не змішуйте неповʼязану роботу в одній сесії

---

## Додаткові ресурси

Для отримання додаткової інформації про Claude Code та повʼязані функції:

- [Офіційна документація інтерактивного режиму](https://code.claude.com/docs/en/interactive-mode)
- [Офіційна документація Headless Mode](https://code.claude.com/docs/en/headless)
- [Довідник CLI](https://code.claude.com/docs/en/cli-reference)
- [Посібник з контрольних точок](../08-checkpoints/) — Управління сесіями та відкат
- [Слеш-команди](../01-slash-commands/) — Довідник команд
- [Посібник з памʼяті](../02-memory/) — Постійний контекст
- [Посібник з навичок](../03-skills/) — Автономні можливості
- [Посібник з субагентів](../04-subagents/) — Делеговане виконання завдань
- [Посібник з MCP](../05-mcp/) — Доступ до зовнішніх даних
- [Посібник з хуків](../06-hooks/) — Автоматизація на основі подій
- [Посібник з плагінів](../07-plugins/) — Пакетні розширення
- [Офіційна документація запланованих завдань](https://code.claude.com/docs/en/scheduled-tasks)
- [Офіційна документація інтеграції Chrome](https://code.claude.com/docs/en/chrome)
- [Офіційна документація Remote Control](https://code.claude.com/docs/en/remote-control)
- [Офіційна документація клавіатурних скорочень](https://code.claude.com/docs/en/keybindings)
- [Офіційна документація десктопного додатку](https://code.claude.com/docs/en/desktop)
- [Офіційна документація Agent Teams](https://code.claude.com/docs/en/agent-teams)

---
**Останнє оновлення**: 26 грудня 2026
**Версія Claude Code**: 2.1.358
**Джерела**:
- https://code.claude.com/docs/en/desktop#run-a-session-in-its-own-worktree
- https://code.claude.com/docs/en/settings-reference#worktree-sparsepaths
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/auto-mode-classifier-billing
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/keybindings#modifiers
- https://code.claude.com/docs/en/permission-modes
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/sandboxing
- https://code.claude.com/docs/en/settings-reference#sandbox-enabled
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/managed-settings
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/chrome
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/changelog#2-1-302
- https://code.claude.com/docs/en/permission-modes#which-mode-a-non-interactive-run-starts-in
- https://code.claude.com/docs/en/mcp#example-query-your-postgresql-database
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/scheduled-tasks#recurring-task-expiry
- https://code.claude.com/docs/en/scheduled-tasks#jitter
- https://code.claude.com/docs/en/scheduled-tasks#limitations
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/settings-reference#sandbox-autoallowbashifsandboxed
- https://code.claude.com/docs/en/sandbox-setup#sandbox-modes
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/interactive-mode#prompt-suggestions
- https://code.claude.com/docs/en/vs-code-settings#use-or-turn-off-suggested-prompts
- https://code.claude.com/docs/en/settings-reference#promptsuggestionenabled
- https://code.claude.com/docs/en/remote-control#what-connected-devices-see
- https://code.claude.com/docs/en/settings-reference#sandbox-failifunavailable
- https://code.claude.com/docs/en/code-mode
- https://code.claude.com/docs/en/changelog#2-1-327
- https://code.claude.com/docs/en/scheduled-tasks#stop-a-loop
- https://code.claude.com/docs/en/changelog#2-1-329
- https://code.claude.com/docs/en/code-mode#requirements
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/desktop-linux
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/permission-modes#server-side-classifier-review
- https://code.claude.com/docs/en/sandbox-setup
- https://code.claude.com/docs/en/sandbox-troubleshooting#commands-run-unsandboxed
- https://code.claude.com/docs/en/remote-control#enable-remote-control-for-all-sessions
- https://code.claude.com/docs/en/sandbox-reference#credentials-hidden-by-default
- https://code.claude.com/docs/en/sandbox-reference#hidden-credentials-in-claude-desktop
- https://code.claude.com/docs/en/sandbox-reference#commands-auto-allow-can-still-ask-about
- https://code.claude.com/docs/en/permissions#how-permissions-interact-with-sandboxing
- https://code.claude.com/docs/en/settings-reference#sandbox-allownewrepositories
- https://code.claude.com/docs/en/managed-settings#invalid-values-inside-sandbox
- https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy
- https://code.claude.com/docs/en/remote-control#limitations
- https://code.claude.com/docs/en/fast-mode#use-fast-mode-in-cloud-sessions
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry
- https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends https://code.claude.com/docs/en/permission-modes#server-side-classifier-review https://claude.com/changelog/auto-mode-changes-february-16
- https://code.claude.com/docs/en/sandbox-troubleshooting#sandbox-is-enabled-but-failed-to-initialize https://code.claude.com/docs/en/settings-reference#sandbox-failifunavailable
- https://code.claude.com/docs/en/env-vars#variables https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/desktop#coming-from-the-cli https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask
**Сумісні моделі**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.6, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
