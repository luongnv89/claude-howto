<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# أوامر الشرطة المائلة (Slash Commands)

## نظرة عامة

أوامر الشرطة المائلة (Slash commands) هي اختصارات تتحكم في سلوك Claude أثناء الجلسة التفاعلية. وتأتي بعدة أنواع:

- **الأوامر المدمجة (Built-in commands)**: يوفرها Claude Code (`/help`, `/clear`, `/model`)
- **المهارات (Skills)**: أوامر يحددها المستخدم وتُنشأ كملفات `SKILL.md` (`/optimize`, `/pr`)
- **أوامر الإضافات (Plugin commands)**: أوامر من الإضافات المثبتة (`/frontend-design:frontend-design`)
- **موجهات MCP (MCP prompts)**: أوامر من خوادم MCP (`/mcp__github__list_prs`)

> **ملاحظة**: تم دمج أوامر الشرطة المائلة المخصصة في المهارات (Skills). لا تزال الملفات في `.claude/commands/` تعمل، لكن المهارات (`.claude/skills/`) هي النهج الموصى به الآن. كلاهما ينشئ اختصارات `/command-name`. راجع [دليل المهارات](../03-skills/) للحصول على المرجع الكامل.

## مرجع الأوامر المدمجة

الأوامر المدمجة هي اختصارات للإجراءات الشائعة. يتوفر **أكثر من 60 أمراً مدمجاً** و**حوالي 20 مهارة مجمعة** (بعضها مقيد بميزات معينة). اكتب `/` في Claude Code لرؤية القائمة الكاملة، أو اكتب `/` متبوعة بأي أحرف للتصفية.

> **ملاحظة**: منذ الإصدار v2.1.236، يؤدي الضغط على Enter على أمر شرطة مائلة مكتوب بشكل خاطئ — أو على أمر غير متاح في الجلسة الحالية — إلى إظهار خطأ بدلاً من تشغيل أقرب تطابق تقريبي بصمت. لا تزال البادئات غير الغامضة والأسماء المستعارة المعرّفة تعمل كما في السابق.

| الأمر | الغرض |
|-------|-------|
| `/add-dir <path>` | إضافة مجلد عمل |
| `/advisor [model\|off]` | تهيئة المستشار (advisor). يُفتح كحوار تفاعلي؛ وفي تطبيق سطح المكتب، وRemote Control، والجلسات غير التفاعلية (`-p` / Agent SDK) يأخذ صيغة نصية بدلاً من ذلك — `/advisor` مجرداً، أو `/advisor <model>`، أو `/advisor off` (v2.1.260+) |
| `/agents` | لم يعد أمراً عاملاً: أُزيل المعالج التفاعلي في v2.1.198، ومنذ v2.1.281 لم يعد `/agents` يظهر في قائمة `/` أو `/help` — كتابته توضح فقط أين ذهب المعالج. اطلب من Claude إنشاء الوكلاء الفرعيين أو إدارتهم، أو عدّل ملفات `.claude/agents/` مباشرة |
| `/artifacts` | عرض المخرجات (artifacts) التي تملكها أو التي تمت مشاركتها معك، ثم إرفاق واحد بالجلسة، أو فتحه في متصفحك، أو نسخ رابطه (v2.1.208+). الحذف باستخدام `d` يطلب التأكيد: `1` أو Enter يحتفظ به، و`2` يحذفه، وEsc يلغي العملية (v2.1.305) |
| `/auto-mode-setup` | صياغة إدخالات `autoMode.environment` من مشروعك وجلساتك الأخيرة، ومراجعة المسودة، وحفظها في إعدادات المستخدم الخاصة بك. لخطط Pro/Max/Ultra/Team: v2.1.228+ (v2.1.233+ على Windows الأصلي)؛ لـ Enterprise أو مفتاح Console API: v2.1.283+. متاح أيضاً على Bedrock وVertex وFoundry وبوابة تطبيقات Claude والجلسات التي تكون فيها القياسات (telemetry) متوقفة منذ v2.1.304 |
| `/branch [name]` | التبديل إلى نسخة من المحادثة عند هذه النقطة، مع الحفاظ على الأصل (يمكنك العودة إليها عبر `/resume`) |
| `/fork [prompt]` | نسخ المحادثة الحالية إلى **جلسة خلفية** جديدة ومواصلة العمل هنا؛ تصبح الجلستان مستقلتين من تلك النقطة وتحصل النسخة على صف خاص بها في `claude agents` (v2.1.212+). باستثناء الحالات التي تعدّل فيها النسخة في مكانها، يوجّهها Claude Code لإنشاء worktree خاص بها قبل إجراء تغييرات على الكود (تتطلب تعليمة العزل v2.1.221+) |
| `/subtask <task>` | إطلاق **وكيل فرعي متفرع (forked subagent)** يرث المحادثة الكاملة ويعمل على المهمة بينما تواصل أنت عملك؛ تعود نتيجته إلى هذه المحادثة عند انتهائه (v2.1.212+) |
| `/btw [question]` | طرح سؤال جانبي عابر بينما يعمل Claude على المهمة الرئيسية؛ لا يلوث سياق المحادثة الرئيسية. كتابة `/btw` مجرداً تعيد فتح آخر سؤال جانبي لك (v2.1.212+) |
| `/cd <path>` | نقل الجلسة إلى مجلد عمل جديد دون كسر ذاكرة التخزين المؤقت للموجه (prompt cache) (أُضيف في v2.1.169) |
| `/chrome` | تهيئة تكامل متصفح Chrome |
| `/clear` | مسح المحادثة (الأسماء المستعارة: `/reset`, `/new`) |
| `/color [color\|default]` | تعيين لون شريط الموجه. كتابة `/color` مجرداً (بدون معاملات) تختار لون جلسة عشوائياً (v2.1.128+)؛ مرّر اسم لون أو رمز hex لتعيينه صراحةً. |
| `/compact [instructions]` | ضغط المحادثة مع تعليمات تركيز اختيارية. فشل الضغط يعرض الآن خطأ في واجهة المستخدم بدلاً من عدم فعل أي شيء بصمت (v2.1.216) |
| `/config` | فتح الإعدادات (الاسم المستعار: `/settings`) |
| `/context` | تصور استهلاك السياق كشبكة ملونة. يعرض تحذيراً صريحاً عندما يتجاوز الاستخدام حد نافذة السياق (v2.1.216). منذ v2.1.319 يقرأ Claude الجدول فقط، وليس الشبكة، وفي الطرفية يبقى ذلك الجدول مختصراً: تحتفظ كل قائمة من قوائمه بأكبر 10 صفوف، وتشترك أدوات MCP التي تُحمّل عند الطلب في صف واحد لكل خادم حتى يتم استدعاؤها. |
| `/copy [N]` | نسخ رد المساعد إلى الحافظة؛ `w` يكتب إلى ملف |
| `/cost` | اسم مستعار مختصر لـ `/usage` — يفتح تبويب التكلفة (v2.1.118+) |
| `/desktop` | المتابعة في تطبيق سطح المكتب (الاسم المستعار: `/app`) |
| `/diff` | عارض فروقات تفاعلي للتغييرات غير المودعة (uncommitted). في العرض بملء الشاشة يفتح بدلاً من ذلك لوحة فروقات بجانب المحادثة تبقى مفتوحة أثناء مواصلتك العمل — تسرد الملفات المتغيرة مع أعداد الأسطر المضافة/المحذوفة وتتحدث في كل مرة يعدّل فيها Claude ملفاً أو يشغّل أمر shell؛ شغّل `/diff` مرة أخرى أو انقر على `✕` لإغلاقها (v2.1.260+). العارض الكلاسيكي يفتح العارض مكان الموجه |
| `/doctor` | تشخيص صحة التثبيت — يمكن فتحه أثناء استجابة Claude؛ مهارة مجمعة: يفحص Claude إعدادك ويقترح إصلاحات يطبقها بعد تأكيدك (يشغّل `claude doctor` تشخيصات للقراءة فقط)؛ على خطط Pro وMax وUltra وTeam وEnterprise يقترح الفحص أيضاً التغييرات التي يوصي بها `/usage` (v2.1.305؛ يُتخطى أثناء اتصال Remote Control)؛ يفحص `/doctor prompt-audit` (وكذلك `/checkup prompt-audit`) ملفات CLAUDE.md والمهارات والوكلاء والأوامر بحثاً عن أنماط توجيه مكتوبة لنماذج أقدم (v2.1.283) |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | تعيين مستوى الجهد عبر منزلق تفاعلي بأسهم لوحة المفاتيح. المستويات: `low` ← `medium` ← `high` ← `xhigh` (جديد في v2.1.111) ← `max`. الافتراضي هو `medium` على Opus 5.5 (النموذج الافتراضي منذ v2.1.280) وSonnet 5.5 وHaiku 5.5 وFable 5.2، و`high` على Fable 5.1 وFable 5 وOpus 5 وSonnet 5 وOpus 4.8، و`xhigh` على Opus 4.7؛ يتطلب `xhigh` أياً من Fable 5.2 أو Fable 5.1 أو Fable 5 أو Opus 5.5 أو Sonnet 5.5 أو Haiku 5.5 أو Opus 5 أو Sonnet 5 أو Opus 4.8 أو Opus 4.7؛ ويعمل `max` على Fable 5.2 وFable 5.1 وFable 5 وOpus 5.5 وSonnet 5.5 وHaiku 5.5 وOpus 5 وSonnet 5 وOpus 4.8/4.7/4.6 وSonnet 4.6. المستوى المحفوظ قبل أن يصبح `/effort` خاصاً بكل نموذج لا ينطبق على النماذج الصادرة حديثاً مثل Opus 5.5 (v2.1.280). يحتوي المنزلق أيضاً على مفتاح تبديل **Ultracode** (Tab، أو `/effort ultracode [on\|off]`) — وهو ليس مستوى جهد للنموذج: بل يجعل Claude ينسّق سير عمل ديناميكي بأي مستوى جهد تعمل به الجلسة. منذ v2.1.284 لم يعد يفرض `xhigh` ويبقى مفعّلاً عند تغيير المستوى؛ يستمر `/effort ultracode` طوال الجلسة، ويجعله إعداد `ultracode` دائماً. عند تشغيله أثناء عمل Claude، يبدأ المستوى الجديد مع رسالتك التالية؛ وللتبديل ضمن الدور الحالي، ضع رسالة في قائمة الانتظار (مثل `keep going`) أثناء تشغيل Claude لاستدعاءات الأدوات |
| `/exit` | الخروج من REPL (الاسم المستعار: `/quit`) |
| `/export [filename]` | تصدير المحادثة الحالية إلى ملف أو الحافظة |
| `/usage-credits` | تهيئة الاستخدام الإضافي لحدود المعدل (أُعيدت تسميته من `/extra-usage` في v2.1.144؛ لا يزال `/extra-usage` يعمل كاسم مستعار) |
| `/fast [on\|off]` | تبديل الوضع السريع. ينطبق على Fable 5.2 (v2.1.321+)، وOpus 5.5 (افتراضي الوضع السريع منذ v2.1.280)، وOpus 5، وOpus 4.8. الوضع السريع على Opus 4.8 مهمل اعتباراً من 30 أكتوبر 2026 وستتم إزالته في 30 نوفمبر 2026؛ بعد ذلك، ستُرجع الطلبات السريعة على Opus 4.8 خطأً بدلاً من التراجع إلى السرعة القياسية، لذا انتقل إلى Opus 5.5 للحفاظ على التسريع (v2.1.316) |
| `/feedback` | إرسال ملاحظات. منذ v2.1.141، يمكنه إرفاق الجلسات الأخيرة (آخر 24 ساعة أو 7 أيام) حتى تتضمن التقارير الممتدة لأكثر من جلسة السياق الكامل. اعتباراً من v2.1.178، يتطلب `/bug` وصفاً قبل إمكانية إرساله. |
| `/focus` | تبديل عرض التركيز (أُضيف في v2.1.110؛ يحل محل `Ctrl+O` لتبديل التركيز) |
| `/goal <statement>` | تسجيل شرط إكمال على مستوى الجلسة؛ يواصل Claude العمل حتى يتحقق الهدف. `/goal clear` يزيله. يظهر الهدف النشط في سطر الحالة، مع لوحة تراكب حية تعرض الوقت المنقضي، وعدد الأدوار، واستهلاك الرموز (أُضيف في v2.1.139). |
| `/help` | عرض المساعدة |
| `/hooks` | عرض إعدادات الخطافات (hooks) |
| `/ide` | إدارة تكاملات بيئات التطوير (IDE). منذ v2.1.318، لم يعد تشغيل `claude` في الطرفية المدمجة لـ IDE يثبّت أو يحدّث امتداد IDE: ثبّته من عرض الامتدادات في المحرر (أو شغّل `/ide` من طرفية خارجية)؛ وحتى يتم تثبيته، يبلغ `/ide` بـ "No available IDEs detected". |
| `/init` | تهيئة `CLAUDE.md`. اضبط `CLAUDE_CODE_NEW_INIT=1` للتدفق التفاعلي |
| `/insights` | توليد تقرير تحليل الجلسة |
| `/install-github-app` | إعداد تطبيق GitHub Actions |
| `/install-slack-app` | تثبيت تطبيق Slack |
| `/keybindings` | فتح إعدادات اختصارات لوحة المفاتيح |
| `/fewer-permission-prompts` | تحليل استدعاءات أدوات Bash/MCP الأخيرة وإضافة قائمة سماح ذات أولوية إلى `.claude/settings.json` لتقليل مطالبات الأذونات (أُضيف في v2.1.111) |
| `/login` | تبديل حسابات Anthropic |
| `/logout` | تسجيل الخروج من حساب Anthropic الخاص بك |
| `/mcp` | إدارة خوادم MCP و OAuth |
| `/memory` | تعديل `CLAUDE.md`، وتبديل الذاكرة التلقائية |
| `/mobile` | رمز QR لتطبيق الجوال (الأسماء المستعارة: `/ios`, `/android`) |
| `/model [model]` | اختيار النموذج مع الأسهم يمين/يسار لمستوى الجهد. منذ v2.1.153، **يُحفظ الاختيار كافتراضي** للجلسات الجديدة (مطابقاً لـ IDE)؛ اضغط `s` بعد الاختيار لتطبيقه على الجلسة الحالية فقط. (تمت إعادة تسمية اختصار `modelPicker:setAsDefault` إلى `modelPicker:thisSessionOnly`؛ وإجراء `d` القديم أصبح الآن `s`.) من v2.1.219 أظهر المنتقي صف Opus المدمج كـ "Opus (1M context)"؛ وتزيل v2.1.283 تلك التسمية من صفيْ Opus وDefault حيث يمتلك Opus بالفعل نافذة 1M (النافذة لم تتغير). منذ v2.1.319 تُجمّع النماذج الأقدم تحت صف **More models**؛ ومنذ v2.1.321 أصبح صفاً غير مرقّم أسفل كل الصفوف الأخرى، بحيث لا يؤدي فتحه إلى إعادة ترقيم البقية. |
| `/output-style [name]` | عرض أنماط المخرجات والتبديل بينها (أُعيدت إضافته في v2.1.269 بعد إزالته في v2.1.91). بدون معاملات يعرض الأنماط ويميز النمط الحالي. يعمل في الجلسات غير التفاعلية وجلسات Remote Control؛ يُحفظ الاختيار في `.claude/settings.local.json` |
| `/passes` | مشاركة أسبوع مجاني من Claude Code |
| `/permissions` | عرض/تحديث الأذونات (الاسم المستعار: `/allowed-tools`) |
| `/plan [description]` | الدخول في وضع التخطيط (plan mode) |
| `/plugin` | إدارة الإضافات |
| `/proactive` | اسم مستعار لـ `/loop` (أُضيف في v2.1.105) |
| `/powerup` | اكتشاف الميزات عبر دروس تفاعلية مع عروض متحركة |
| `/privacy-settings` | إعدادات الخصوصية (Pro/Max/Ultra فقط) |
| `/release-notes` | عرض سجل التغييرات |
| `/recap` | عرض ملخص/استرجاع للجلسة عند العودة إليها (أُضيف في v2.1.108) |
| `/reload-plugins` | إعادة تحميل الإضافات النشطة. منذ v2.1.221 تتفعّل معظم التثبيتات فوراً، لذا لا يلزم هذا إلا عندما يقول ملخص التثبيت `Run /reload-plugins to activate.` متاح في الجلسات غير التفاعلية اعتباراً من v2.1.260، لذا يظهر أيضاً في قوائم أوامر Claude Code Desktop وSDK |
| `/reload-skills` | إعادة فحص مجلدات المهارات دون إعادة تشغيل الجلسة (أُضيف في v2.1.152). منذ v2.1.304 يرسل إلى Claude المهارات الجديدة أو المتغيرة فقط؛ ويعيد الضغط الآن إرسال قائمة المهارات من تلقاء نفسه، لذا لا تحتاج إلى `/reload-skills` بعد الضغط |
| `/remote-control` | التحكم عن بُعد من claude.ai (الاسم المستعار: `/rc`) |
| `/remote-env` | تهيئة البيئة البعيدة الافتراضية |
| `/rename [name]` | إعادة تسمية الجلسة |
| `/restart` | إعادة تشغيل Claude Code واستئناف هذه الجلسة لتطبيق تحديث مثبت؛ شغّله عندما يعرضه التذييل بعد تثبيت التحديث. يتطلب خطة Pro أو Max أو Ultra وتثبيتاً أصلياً على macOS أو Linux (وليس WSL)؛ v2.1.288+ (الاسم المستعار: `/update`) |
| `/resume [session]` | استئناف المحادثة (الاسم المستعار: `/continue`) |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | اسم مستعار لـ `/code-review` (v2.1.223): يراجع الفروقات الحالية، أو رقم PR أو فرعاً أو مساراً تمرره — مثل `/review 1234`. يأخذ نفس مستويات الجهد والرايات (flags). عند عدم تحديد مستوى، يعيد استخدام آخر مستوى من `low`–`max` كتبته |
| `/rewind` | إرجاع المحادثة و/أو الكود للخلف (الأسماء المستعارة: `/checkpoint`, `/undo`) |
| `/sandbox` | تبديل وضع الحماية (sandbox mode) |
| `/schedule [description]` | إنشاء المهام المجدولة السحابية أو تحديثها أو عرضها أو تشغيلها (كانت تُعرف سابقاً باسم routines). الاسم المستعار: `/routines` |
| `/scroll-speed` | فتح حوار تفاعلي لضبط سرعة تمرير عجلة الفأرة في وضع ملء الشاشة: اضغط ←/→ للضبط، و`r` لإعادة التعيين، وEnter للحفظ. يُحفظ في `~/.claude/settings.json` (أُضيف في v2.1.139). |
| `/security-review` | تحليل الفرع بحثاً عن ثغرات أمنية |
| `/skill-doctor` | إظهار المهارات المحملة التي لم تُستخدم وما تكلفه كل منها في السياق، حتى تقرر أيها تعطل. يُفتح التقرير في تبويب **Stats** بمدير `/plugin`؛ وفي الوضع غير التفاعلي `-p` يُطبع كنص. عبر Remote Control يرد بـ `Skill usage reports are not available on this connection.` — شغّله في الطرفية على الجهاز المستضيف للجلسة (يتطلب v2.1.252+) |
| `/skills` | عرض المهارات المتاحة |
| `/stats` | اسم مستعار مختصر لـ `/usage` — يفتح تبويب الإحصائيات (الاستخدام اليومي، الجلسات، السلاسل المتتالية) (v2.1.118+) |
| `/stickers` | التحقق من توفر ملصقات Claude Code |
| `/status` | عرض الإصدار، والنموذج، والحساب، وصف `Session kind` الذي يقرأ `background job · attached`، أو `background job · unattended`، أو `interactive` (أُضيف الصف في v2.1.221). يمكن فتحه أثناء استجابة Claude |
| `/statusline` | تهيئة سطر الحالة |
| `/tasks` | عرض/إدارة المهام الخلفية. منذ v2.1.319 يسرد صف **Earlier in this session** الوكلاء الفرعيين المنتهين، بحيث يمكنك إعادة فتح أحدهم ومراسلته حتى بعد خروجه من القائمة أو إعادة التشغيل. |
| `/team-onboarding` | توليد دليل تأهيل لزميل الفريق من آخر 30 يوماً من جلسات Claude Code وأوامرك واستخدام MCP؛ على خطط Team وEnterprise يرجع أيضاً رابط مشاركة (جديد في v2.1.101) |
| `/teleport` | استئناف جلسة Claude Code على الويب في هذه الطرفية؛ يفتح منتقياً لجلسات الويب الخاصة بك (الاسم المستعار: `/tp`). يتطلب اشتراك claude.ai |
| `/terminal-setup` | تهيئة اختصارات لوحة المفاتيح للطرفية |
| `/theme` | فتح منتقي السمات / إدارة السمات المخصصة (v2.1.118). عرّف سمات مخصصة عبر JSON في `~/.claude/themes/<name>.json` |
| `/tui [default\|fullscreen]` | تعيين عارض واجهة الطرفية (`fullscreen` يمنح عرضاً خالياً من الوميض) وإعادة الإطلاق فيه؛ يطبع `/tui` المجرد العارض الحالي (أُضيف في v2.1.110) |
| `/ultrareview` | مراجعة شاملة للكود قائمة على الوكلاء المتعددين في السحابة (أُضيف في v2.1.111). الاستدعاء المفضل الآن هو `/code-review ultra`؛ ويبقى `/ultrareview` كاسم مستعار. يتضمن 3 مرات تشغيل مجانية على Pro وMax وUltra، ثم يتطلب رصيد استخدام |
| `/upgrade` | فتح صفحة الترقية لمستوى خطة أعلى |
| `/usage` | لوحة معلومات الاستخدام الرسمية (v2.1.118) — تجمع حدود استخدام الخطة، وحدود المعدل، والتكلفة، وإحصائيات الجلسة اليومية. `/cost` و`/stats` هما اسمان مستعاران مختصران يفتحان تبويبات محددة. يحذر بشأن الجهد الأقصى، وسير العمل، والسياق الدائم، ونتائج الأدوات الكبيرة (v2.1.299)؛ منذ v2.1.305 يكون كل تحذير عبارة عن إصلاح من سطر واحد والضغط على `f` يطبق ما يستطيع Claude Code تنفيذه منها |
| `/voice` | تبديل الإملاء الصوتي بالضغط للتحدث (push-to-talk) |
| `/workflows` | عرض عمليات تشغيل سير العمل الديناميكي الجارية والمكتملة (أُضيف في v2.1.154). راجع [سير العمل الديناميكي](../09-advanced-features/README.md) |

> **لماذا يهم `/cd`:** كان تغيير المجلدات يفقد دفء ذاكرة التخزين المؤقت (مما يجعل الدور التالي أبطأ وأكثر تكلفة)؛ يحافظ `/cd` على ذاكرة التخزين المؤقت للموجه عبر التبديل.

### المهارات المجمعة (Bundled Skills)

تأتي هذه المهارات مدمجة مع Claude Code وتُستدعى مثل أوامر الشرطة المائلة:

| المهارة | الغرض |
|---------|-------|
| `/batch <instruction>` | تنسيق تغييرات متوازية واسعة النطاق باستخدام worktrees |
| `/claude-api` | تحميل مرجع Claude API للغة المشروع. تشمل الأوامر الفرعية `api-version` (نقل الكود إلى إصدار API أحدث، v2.1.307+)، و`managed-agents-secure` (تدقيق إعدادات Managed Agent، v2.1.304+)، و`latency-optimize` (اكتشاف المواضع التي يسبب فيها كود Claude API انتظار المستخدمين وتجربة إعدادات أسرع مقابل التقييم الخاص بك، v2.1.319+) |
| `/dataviz` | إرشادات تصميم الرسوم البيانية ولوحات المعلومات مع مدقق لوحة ألوان قابل للتشغيل (v2.1.198) |
| `/debug [description]` | تفعيل تسجيل التصحيح (debug logging) |
| `/design [description]` | إنشاء **لوحة تصميم (design canvas)** — تصميم مرئي متعدد الألواح (نماذج واجهات مستخدم، تدفقات شاشات، صفحات هبوط، ملصقات) يُنشر كمخرج (artifact) ويُصقل بصرياً بدلاً من الكود. استخدمه بدلاً من كتابة HTML يدوياً عندما يكون التخطيط هو ما تريد التكرار عليه. يتطلب v2.1.265+، وجلسة تتوفر فيها المخرجات، وحساباً مع قالب Design؛ غير متاح على Bedrock أو Vertex أو Foundry أو Claude Platform on AWS. يُغلق Claude Design المستقل (claude.ai/design) بحلول 14 ديسمبر 2026. يمنح `/design consent` و`/design revoke` وصول Claude إلى Claude Design أو يسحبانه؛ عندما يطلب منك Claude تشغيل `/design consent`، اكتبه في الموجه بنفسك. |
| `/loop [interval] [prompt]` | تشغيل الموجه بشكل متكرر على فترات زمنية |
| `/code-review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [--max-findings n\|all\|default] [pr#\|branch\|path]` | مراجعة الفروقات الحالية — أو رقم PR أو فرع أو مسار تمرره — بحثاً عن أخطاء الصحة البرمجية. مرّر `--fix` لتطبيق النتائج، أو `--comment` لنشرها كتعليقات مضمنة على GitHub PR، أو `ultra` لتشغيل مراجعة سحابية عميقة؛ مع `ultra` على هدف PR في `github.com`، يحدد `--post` مسبقاً نشر النتائج على PR. عند عدم تحديد مستوى جهد، تعيد المراجعة استخدام آخر مستوى كتبته (v2.1.223). استوعب في الأصل `/simplify` في v2.1.147، لكن `/simplify` عاد كأمر مستقل في v2.1.154. مرّر `--max-findings <n>\|all` للإبلاغ عن نتائج أكثر أو أقل من الحد المعتاد؛ يُعاد استخدام الاختيار حتى تمرر `--max-findings default` (v2.1.288) |
| `/simplify` | تشغيل مراجعة للتنظيف فقط (إعادة الاستخدام / التبسيط / الكفاءة / التجريد) وتطبيق الإصلاحات؛ **لا** يبحث عن الأخطاء — استخدم `/code-review` لذلك. كان لفترة وجيزة اسماً مستعاراً لـ `/code-review --fix` (v2.1.152)، وأصبح للتنظيف فقط في v2.1.154 |

### الأوامر المهملة (Deprecated Commands)

| الأمر | الحالة |
|-------|--------|
| `/pr-comments` | أُزيل في v2.1.91 — اطلب من Claude مباشرة عرض تعليقات PR |
| `/vim` | أُزيل في v2.1.92 — استخدم `/config` ← Editor mode |

### التغييرات الأخيرة

- تبادل `/fork` و`/subtask` الأدوار في **v2.1.212**. ينسخ `/fork` الآن المحادثة إلى جلسة خلفية مستقلة جديدة؛ وانتقل سلوك الوكيل الفرعي المتفرع الذي كان يقوم به إلى الأمر الجديد `/subtask`. التاريخ: كان `/fork` اسماً مستعاراً لـ `/branch` من v2.1.77 إلى v2.1.161؛ ومن v2.1.161 إلى v2.1.211 كان يبدأ وكيلاً فرعياً متفرعاً (ما يفعله `/subtask` الآن). عندما يكون عرض الوكيل متوقفاً، يكون `/subtask` غير متاح ويحتفظ `/fork` بسلوك الوكيل الفرعي المتفرع
- يفتح `/resume` (بدون معاملات) منتقياً للجلسات السابقة — بما في ذلك تلك التي أُزيلت من القائمة المرئية — ويستأنف الجلسة المختارة كجلسة خلفية (v2.1.212)
- يفتح `/resume` و`claude --resume` على جلسة تعمل في الخلفية تلك الجلسة بدلاً من الرفض، ويرسل `claude --resume <id> "prompt"` الموجه كدورها التالي (v2.1.285)
- تم إهمال `/output-style` (v2.1.73) وإزالته (v2.1.91)، ثم **أُعيدت إضافته في v2.1.269** — وهو أمر حي مجدداً في v2.1.278، ويعمل في الجلسات غير التفاعلية وجلسات Remote Control. تظل أنماط المخرجات متاحة أيضاً عبر `/config` ← Output style أو إعداد `outputStyle`؛ والأنماط المدمجة هي Default وProactive وExplanatory وLearning وConcise (أُضيف في v2.1.237)
- أصبح `/review` اسماً مستعاراً كاملاً لـ `/code-review` — نفس الأهداف ومستويات الجهد والرايات (v2.1.223). التاريخ: انتقل أولاً إلى محرك `/code-review medium` في v2.1.186 مع بقائه لـ PR فقط
- أُضيف أمر `/effort`؛ يتوفر مستوى `max` على Opus 4.6+ (كان في الأصل لـ Opus 4.6 فقط)
- أُضيف أمر `/voice` للإملاء الصوتي بالضغط للتحدث
- أُضيف أمر `/schedule` لإنشاء المهام المجدولة وإدارتها
- أُضيف أمر `/color` لتخصيص شريط الموجه
- أُزيل `/pr-comments` في v2.1.91 — اطلب من Claude مباشرة عرض تعليقات PR
- أُزيل `/vim` في v2.1.92 — استخدم `/config` ← Editor mode بدلاً من ذلك
- أُزيل `/ultraplan` في v2.1.222 — استخدم وضع التخطيط (plan mode) بدلاً من ذلك
- أُضيف `/powerup` لدروس الميزات التفاعلية
- أُضيف `/sandbox` لتبديل وضع الحماية (sandbox mode)
- يعرض منتقي `/model` الآن تسميات مقروءة للبشر (مثل "Sonnet 4.6") بدلاً من معرفات النماذج الخام
- يدعم `/resume` الاسم المستعار `/continue`
- تتوفر موجهات MCP كأوامر `/mcp__<server>__<prompt>` (راجع [موجهات MCP كأوامر](#موجهات-mcp-كأوامر))
- أُضيف `/team-onboarding` للتوليد التلقائي لأدلة تأهيل زملاء الفريق (v2.1.101)
- أُضيف أمر `/tui` لعرض TUI بملء الشاشة دون وميض (v2.1.110)
- أُضيف أمر `/focus` لتبديل عرض التركيز؛ يبدّل `Ctrl+O` الآن النص المفصّل فقط (v2.1.110)
- أُضيف أمر `/recap` لتشغيل ملخص سياق الجلسة يدوياً (v2.1.108)
- أُضيف `/undo` كاسم مستعار لـ `/rewind` (v2.1.108)؛ ويظل اسماً مستعاراً لـ `/rewind`، إلى جانب `/checkpoint`
- أُضيف `/proactive` كاسم مستعار لـ `/loop` (v2.1.105)
- حصل `/effort` على منزلق تفاعلي بأسهم لوحة المفاتيح ومستوى `xhigh` جديد بين `high` و`max`؛ رُفع الجهد الافتراضي إلى `xhigh` لخطط Opus 4.7 (v2.1.111). على Opus 4.8 الافتراضي هو `high` (v2.1.154)؛ كما أن Opus 5 افتراضيه `high` (v2.1.219)
- أُضيف `/ultrareview` لمراجعة الكود الشاملة القائمة على الوكلاء المتعددين في السحابة (v2.1.111)
- أُضيف `/fewer-permission-prompts` لتحليل استدعاءات أدوات Bash/MCP وتقليل مطالبات الأذونات عبر قائمة سماح في `.claude/settings.json` (v2.1.111)
- لم يعد الوضع التلقائي يتطلب راية `--enable-auto-mode` لمشتركي Max على Opus 4.7 (v2.1.112)
- أُضيف `/goal` — شرط إكمال على مستوى الجلسة يعمل Claude نحوه عبر الأدوار؛ يعرض التراكب الحي الوقت المنقضي، وعدد الأدوار، واستهلاك الرموز (v2.1.139)
- أُضيف `/scroll-speed` — لضبط سرعة تمرير عجلة الفأرة في لوحة المعاينة الحية بـ TUI؛ يُحفظ لكل جهاز (v2.1.139)
- أُضيف `/reload-skills` — لإعادة فحص مجلدات المهارات دون إعادة تشغيل الجلسة (v2.1.152)
- يحفظ `/model` الآن النموذج المحدد كافتراضي للجلسات الجديدة؛ اضغط `s` للجلسة الحالية فقط (اختصار `modelPicker:setAsDefault` ← `modelPicker:thisSessionOnly`) (v2.1.153)
- أُضيف `/workflows` — لعرض عمليات تشغيل سير العمل الديناميكي الجارية والمكتملة (v2.1.154)
- عاد `/simplify` كأمر مراجعة مستقل للتنظيف فقط (إعادة الاستخدام / التبسيط / الكفاءة / التجريد)، منفصلاً عن بحث `/code-review` عن الأخطاء (v2.1.154)
- حصل `/status` على صف `Session kind` يميز بين المهام الخلفية المتصلة وغير المراقبة والجلسات التفاعلية (v2.1.221)
- تتفعّل تثبيتات الإضافات الآن فوراً عندما يكون ذلك آمناً؛ لا يلزم `/reload-plugins` إلا عندما يطلبه ملخص التثبيت (v2.1.221)
- أُزيل `/ultraplan` — استخدم وضع التخطيط (v2.1.222)
- يتذكر `/code-review` و`/review` آخر مستوى جهد كتبته عند إغفال تحديد مستوى (v2.1.223)
- أصبح `/code-review ultra` نقطة الدخول المفضلة للمراجعة السحابية متعددة الوكلاء؛ ويبقى `/ultrareview` كاسم مستعار (v2.1.223)
- يعمل `/code-review` عند مستويات الجهد `high` و`xhigh` و`max` الآن في وكيل خلفي مثل المستويات الأخرى (v2.1.232)
- أُزيلت نصيحة بدء التشغيل التي تقترح إنشاء وكلاء فرعيين مخصصين، والتلميح المطابق في جولة `/powerup` (v2.1.232)
- يمكن الآن فتح `/permissions` أثناء عمل Claude — وتنطبق تغييرات القواعد على بقية الدور الحالي (v2.1.234)
- يمكن الآن استخدام `/add-dir <path>` أثناء عمل Claude؛ وتُفتح حوارات `/add-dir` و`/autocompact` و`/theme` و`/help` و`/config` و`/advisor` في منتصف الدور **في واجهة TUI بملء الشاشة**، بدلاً من الانتظار حتى ينتهي Claude من الاستجابة (كان `/bug` يُفتح فوراً بالفعل منذ v2.1.232) (v2.1.234)

### `/goal` — شرط إكمال على مستوى الجلسة

> **جديد في v2.1.139**

استخدم `/goal` لتسجيل شرط إكمال للجلسة الحالية. يعمل Claude نحوه عبر الأدوار، وتعرض لوحة تراكب الوقت المنقضي، وعدد الأدوار، والرموز المستخدمة. أزله باستخدام `/goal clear`. يعمل في الوضع التفاعلي، و`claude -p`، وRemote Control.

```
User: /goal Migrate the payments service from REST to gRPC and get the integration tests passing.
Claude: Goal registered. I'll work toward this until you clear it.
[Goal panel: ⏱ 0s · turns 0 · tokens 0]

User: start by listing the REST endpoints
Claude: [does the work, panel updates]
```

**التفقد عند تعثر المهام الخلفية (v2.1.234):** أثناء نشاط الهدف، إذا لم تحرز مهمة خلفية أي تقدم لأكثر من 30 دقيقة، يتفقد Claude الوضع بتحديث حالة بدلاً من الاستمرار بصمت. اضبط العتبة (بالدقائق) عبر متغير البيئة `CLAUDE_CODE_GOAL_CHECKIN_MINUTES`، أو اضبطه على `0` لتعطيل التفقد تماماً.

### `/team-onboarding` — دليل تأهيل زملاء الفريق

> **جديد في v2.1.101**

استخدم `/team-onboarding` لتوليد دليل تأهيل لزملاء الفريق من استخدامك المحلي لـ Claude Code في مشروعك. يحلل Claude جلساتك وأوامرك واستخدام خوادم MCP خلال آخر 30 يوماً، ثم ينتج دليل تأهيل يساعد المطورين الجدد على أن يصبحوا منتجين بسرعة. ولمشتركي claude.ai في خطط Team وEnterprise، يرجع أيضاً رابط مشاركة يمكن لزملاء الفريق فتحه مباشرة في Claude Code.

إنه أمر مدمج — لا يتطلب أي تثبيت.

**الاستخدام:**

```bash
claude /team-onboarding
```

يعتمد الدليل المولّد على:

- سير العمل المتكرر عبر جلساتك الأخيرة
- الأوامر التي تشغلها في أغلب الأحيان
- [خوادم MCP](../05-mcp/README.md) التي تستخدمها

**التوفر:** صدر في Claude Code v2.1.101 (11 أبريل 2026).

## الأوامر المخصصة (أصبحت الآن مهارات)

تم **دمج أوامر الشرطة المائلة المخصصة في المهارات (Skills)**. ينشئ كلا النهجين أوامر يمكنك استدعاؤها عبر `/command-name`:

| النهج | الموقع | الحالة |
|-------|--------|--------|
| **المهارات (موصى به)** | `.claude/skills/<name>/SKILL.md` | المعيار الحالي |
| **الأوامر التقليدية** | `.claude/commands/<name>.md` | لا تزال تعمل |

إذا اشتركت مهارة وأمر في نفس الاسم، فإن **المهارة تأخذ الأولوية**. على سبيل المثال، عند وجود كل من `.claude/commands/review.md` و`.claude/skills/review/SKILL.md`، تُستخدم نسخة المهارة.

### مسار الترحيل

تستمر ملفات `.claude/commands/` الحالية في العمل دون تغييرات. للترحيل إلى المهارات:

**قبل (أمر):**
```
.claude/commands/optimize.md
```

**بعد (مهارة):**
```
.claude/skills/optimize/SKILL.md
```

### لماذا المهارات؟

تقدم المهارات ميزات إضافية مقارنة بالأوامر التقليدية:

- **بنية المجلدات**: تجميع السكربتات والقوالب والملفات المرجعية
- **الاستدعاء التلقائي**: يمكن لـ Claude تشغيل المهارات تلقائياً عندما تكون ذات صلة
- **التحكم في الاستدعاء**: اختيار ما إذا كان المستخدمون أو Claude أو كلاهما يمكنهم الاستدعاء
- **التنفيذ عبر وكيل فرعي**: تشغيل المهارات في سياقات معزولة باستخدام `context: fork`
- **الكشف التدريجي (Progressive disclosure)**: تحميل الملفات الإضافية عند الحاجة فقط

### إنشاء أمر مخصص كمهارة

أنشئ مجلداً يحتوي على ملف `SKILL.md`:

```bash
mkdir -p .claude/skills/my-command
```

**الملف:** `.claude/skills/my-command/SKILL.md`

```yaml
---
name: my-command
description: What this command does and when to use it
---

# My Command

Instructions for Claude to follow when this command is invoked.

1. First step
2. Second step
3. Third step
```

### مرجع Frontmatter

| الحقل | الغرض | الافتراضي |
|-------|-------|-----------|
| `name` | اسم الأمر (يصبح `/name`) | اسم المجلد |
| `description` | وصف موجز (يساعد Claude على معرفة متى يستخدمه) | أول سطر غير فارغ |
| `argument-hint` | المعاملات المتوقعة للإكمال التلقائي | لا يوجد |
| `allowed-tools` | الأدوات التي يمكن للأمر استخدامها دون إذن | يرث من الإعدادات |
| `model` | نموذج محدد للاستخدام | يرث من الإعدادات |
| `disable-model-invocation` | إذا كان `true`، يمكن للمستخدم فقط استدعاؤه (وليس Claude) | `false` |
| `user-invocable` | إذا كان `false`، يُخفى من قائمة `/` | `true` |
| `context` | اضبطه على `fork` للتشغيل في وكيل فرعي معزول | لا يوجد |
| `agent` | نوع الوكيل عند استخدام `context: fork` | `general-purpose` |
| `hooks` | الخطافات المسجلة عند تشغيل المهارة (أي حدث خطاف؛ تبقى نشطة لبقية الجلسة) | لا يوجد |

### المعاملات (Arguments)

يمكن للأوامر استقبال معاملات:

**جميع المعاملات باستخدام `$ARGUMENTS`:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue by number
---

Fix issue #$ARGUMENTS following our coding standards
```

الاستخدام: `/fix-issue 123` ← يصبح `$ARGUMENTS` هو "123"

**المعاملات الفردية باستخدام `$0` و`$1` إلخ:**

```yaml
---
name: review-pr
description: Review a PR with priority
---

Review PR #$0 with priority $1
```

الاستخدام: `/review-pr 456 high` ← `$0`="456", `$1`="high"

يتحول `${CLAUDE_PROJECT_DIR}` إلى المسار المطلق لجذر المشروع (v2.1.196).

### السياق الديناميكي باستخدام أوامر Shell

نفّذ أوامر bash قبل الموجه باستخدام `` !`command` ``:

> **ملاحظة (v2.1.299)**: تعمل خطافات `UserPromptSubmit` قبل توسعة الأمر، لذا فإن الخطاف الذي يحظر الموجه يوقف أيضاً تشغيل أوامر `!` هذه.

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

### مراجع الملفات

ضمّن محتوى الملفات باستخدام `@`:

```markdown
Review the implementation in @src/utils/helpers.js
Compare @src/old-version.js with @src/new-version.js
```

## أوامر الإضافات (Plugin Commands)

يمكن للإضافات توفير أوامر مخصصة:

```
/plugin-name:command-name
```

أو ببساطة `/command-name` عندما لا تكون هناك تعارضات في التسمية.

**أمثلة:**
```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## موجهات MCP كأوامر

يمكن لخوادم MCP عرض الموجهات كأوامر شرطة مائلة:

```
/mcp__<server-name>__<prompt-name> [arguments]
```

**أمثلة:**
```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### صيغة أذونات MCP

تحكم في الوصول إلى خادم MCP في الأذونات:

- `mcp__github` - الوصول إلى خادم GitHub MCP بالكامل
- `mcp__github__*` - وصول شامل (wildcard) لجميع الأدوات
- `mcp__github__get_issue` - الوصول إلى أداة محددة

> **v2.1.299+:** تصل القاعدة فقط إلى الخادم الذي تسميه — لم يعد `mcp__github` يطابق خادماً باسم `github__x` أو `github_`. وبالنسبة لخادم يحتوي اسمه المطبّع على `__`، اكتب `mcp__<whole normalized name>__*` (ينطبق الشيء نفسه على قوائم `tools:` للوكلاء الفرعيين).

## معمارية الأوامر

```mermaid
graph TD
    A["إدخال المستخدم: /command-name"] --> B{"نوع الأمر؟"}
    B -->|مدمج| C["تنفيذ الأمر المدمج"]
    B -->|مهارة| D["تحميل SKILL.md"]
    B -->|إضافة| E["تحميل أمر الإضافة"]
    B -->|MCP| F["تنفيذ موجه MCP"]

    D --> G["تحليل Frontmatter"]
    G --> H["استبدال المتغيرات"]
    H --> I["تنفيذ أوامر Shell"]
    I --> J["الإرسال إلى Claude"]
    J --> K["إرجاع النتائج"]
```

## دورة حياة الأمر

```mermaid
sequenceDiagram
    participant User as المستخدم
    participant Claude as Claude Code
    participant FS as نظام الملفات
    participant CLI as Shell/Bash

    User->>Claude: يكتب /optimize
    Claude->>FS: يبحث في .claude/skills/ و .claude/commands/
    FS-->>Claude: يُرجع optimize/SKILL.md
    Claude->>Claude: يحلل frontmatter
    Claude->>CLI: ينفذ استبدالات !`command`
    CLI-->>Claude: مخرجات الأوامر
    Claude->>Claude: يستبدل $ARGUMENTS
    Claude->>User: يعالج الموجه
    Claude->>User: يُرجع النتائج
```

## الأوامر المتاحة في هذا المجلد

يمكن تثبيت أمثلة الأوامر هذه كمهارات أو كأوامر تقليدية.

### 1. `/optimize` - تحسين الكود

يحلل الكود بحثاً عن مشاكل الأداء، وتسريبات الذاكرة، وفرص التحسين.

**الاستخدام:**
```
/optimize
[Paste your code]
```

### 2. `/pr` - إعداد طلب السحب (Pull Request)

يرشدك خلال قائمة التحقق لإعداد PR بما في ذلك الفحص (linting)، والاختبار، وتنسيق الـ commit.

**الاستخدام:**
```
/pr
```

**لقطة شاشة:**
![/pr](../../01-slash-commands/pr-slash-command.png)

### 3. `/generate-api-docs` - مولّد توثيق API

يولّد توثيقاً شاملاً لواجهة برمجة التطبيقات من الكود المصدري.

**الاستخدام:**
```
/generate-api-docs
```

### 4. `/commit` - Git Commit مع السياق

ينشئ git commit مع سياق ديناميكي من مستودعك.

**الاستخدام:**
```
/commit [optional message]
```

### 5. `/push-all` - التجهيز والـ Commit والرفع

يجهز جميع التغييرات، وينشئ commit، ويرفع إلى المستودع البعيد مع فحوصات الأمان.

**الاستخدام:**
```
/push-all
```

**فحوصات الأمان:**
- الأسرار: `.env*`, `*.key`, `*.pem`, `credentials.json`
- مفاتيح API: يكتشف المفاتيح الحقيقية مقابل القيم المؤقتة
- الملفات الكبيرة: `>10MB` بدون Git LFS
- مخلفات البناء: `node_modules/`, `dist/`, `__pycache__/`

### 6. `/doc-refactor` - إعادة هيكلة التوثيق

يعيد هيكلة توثيق المشروع للوضوح وسهولة الوصول.

**الاستخدام:**
```
/doc-refactor
```

### 7. `/setup-ci-cd` - إعداد خط أنابيب CI/CD

يطبق خطافات pre-commit وGitHub Actions لضمان الجودة.

**الاستخدام:**
```
/setup-ci-cd
```

### 8. `/unit-test-expand` - توسيع تغطية الاختبارات

يزيد تغطية الاختبارات من خلال استهداف الفروع غير المختبرة والحالات الحدية.

**الاستخدام:**
```
/unit-test-expand
```

## التثبيت

### كمهارات (موصى به)

انسخ إلى مجلد المهارات الخاص بك:

```bash
# إنشاء مجلد المهارات
mkdir -p .claude/skills

# لكل ملف أمر، أنشئ مجلد مهارة
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### كأوامر تقليدية

انسخ إلى مجلد الأوامر الخاص بك:

```bash
# على مستوى المشروع (للفريق)
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/ && rm .claude/commands/README.md

# للاستخدام الشخصي
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/ && rm ~/.claude/commands/README.md
```

## إنشاء أوامرك الخاصة

### قالب المهارة (موصى به)

أنشئ `.claude/skills/my-command/SKILL.md`:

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

### أمر للمستخدم فقط (بدون استدعاء تلقائي)

للأوامر ذات الآثار الجانبية التي لا ينبغي لـ Claude تشغيلها تلقائياً:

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

## أفضل الممارسات

| افعل | لا تفعل |
|------|---------|
| استخدم أسماءً واضحة وموجهة نحو الإجراء | لا تنشئ أوامر لمهام لمرة واحدة |
| ضمّن `description` مع شروط التشغيل | لا تبنِ منطقاً معقداً داخل الأوامر |
| اجعل الأوامر مركزة على مهمة واحدة | لا تكتب معلومات حساسة بشكل صلب |
| استخدم `disable-model-invocation` للآثار الجانبية | لا تتخطَّ حقل الوصف |
| استخدم البادئة `!` للسياق الديناميكي | لا تفترض أن Claude يعرف الحالة الحالية |
| نظّم الملفات ذات الصلة في مجلدات المهارات | لا تضع كل شيء في ملف واحد |

## استكشاف الأخطاء وإصلاحها

### الأمر غير موجود (Command Not Found)

**الحلول:**
- تحقق من وجود الملف في `.claude/skills/<name>/SKILL.md` أو `.claude/commands/<name>.md`
- تأكد من تطابق حقل `name` في frontmatter مع اسم الأمر المتوقع
- أعد تشغيل جلسة Claude Code
- شغّل `/help` لرؤية الأوامر المتاحة

### الأمر لا يُنفذ كما هو متوقع

**الحلول:**
- أضف تعليمات أكثر تحديداً
- ضمّن أمثلة في ملف المهارة
- تحقق من `allowed-tools` إذا كنت تستخدم أوامر bash
- اختبر بمدخلات بسيطة أولاً

### تعارض المهارة مع الأمر

إذا وُجد كلاهما بنفس الاسم، فإن **المهارة تأخذ الأولوية**. أزل أحدهما أو أعد تسميته.

## الأدلة ذات الصلة

- **[المهارات](../03-skills/)** - المرجع الكامل للمهارات (القدرات المستدعاة تلقائياً)
- **[الذاكرة](../02-memory/)** - السياق الدائم باستخدام CLAUDE.md
- **[الوكلاء الفرعيون](../04-subagents/)** - وكلاء الذكاء الاصطناعي المفوَّضون
- **[الإضافات](../07-plugins/)** - مجموعات الأوامر المجمعة
- **[الخطافات](../06-hooks/)** - الأتمتة القائمة على الأحداث

## موارد إضافية

- [التوثيق الرسمي للوضع التفاعلي](https://code.claude.com/docs/en/interactive-mode) - مرجع الأوامر المدمجة
- [التوثيق الرسمي للمهارات](https://code.claude.com/docs/en/skills) - المرجع الكامل للمهارات
- [مرجع واجهة سطر الأوامر (CLI)](https://code.claude.com/docs/en/cli-reference) - خيارات سطر الأوامر

---

**آخر تحديث**: 14 نوفمبر 2026
**إصدار Claude Code**: 2.1.325
**المصادر**:
- https://code.claude.com/docs/en/output-styles
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/slash-commands
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/interactive-mode#review-changes-with-diff
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/whats-new/2026-w34
- https://code.claude.com/docs/en/model-config
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://github.com/anthropics/claude-code/releases/tag/v2.1.139
- https://github.com/anthropics/claude-code/releases/tag/v2.1.144
- https://github.com/anthropics/claude-code/releases/tag/v2.1.152
- https://github.com/anthropics/claude-code/releases/tag/v2.1.153
- https://github.com/anthropics/claude-code/releases/tag/v2.1.154
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://code.claude.com/docs/en/fast-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/workflows#let-claude-decide-with-ultracode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/permissions#mcp
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/fullscreen
- https://support.claude.com/en/articles/17440474-migrate-from-standalone-claude-design-to-claude
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/context-window#what-survives-compaction
- https://code.claude.com/docs/en/changelog#2-1-305
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/skills#work-on-claude-api-projects
- https://code.claude.com/docs/en/costs#apply-recommendations-with-the-fix-shortcut
- https://code.claude.com/docs/en/skills#check-your-setup-with-/doctor
- https://code.claude.com/docs/en/routines#where-the-name-routines-still-appears
- https://code.claude.com/docs/en/artifacts#find-an-artifact-again
- https://code.claude.com/docs/en/auto-mode-config#generate-environment-entries-with-auto-mode-setup
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/model-config#when-a-new-effort-level-starts
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/vs-code#run-cli-in-vs-code
- https://code.claude.com/docs/en/changelog#2-1-318
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

*جزء من سلسلة أدلة [Claude How To](../)*
