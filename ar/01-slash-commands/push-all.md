---
description: تجهيز جميع التغييرات، وإنشاء commit، والرفع إلى المستودع البعيد (استخدم بحذر)
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*), Bash(git push:*), Bash(git diff:*), Bash(git log:*), Bash(git pull:*)
---

# إنشاء Commit ورفع كل شيء

⚠️ **تنبيه**: يقوم بتجهيز (stage) جميع التغييرات، وعمل commit، والرفع إلى المستودع البعيد (remote). استخدمه فقط عندما تكون متأكداً من أن جميع التغييرات تنتمي لبعضها البعض.

## سير العمل

### 1. تحليل التغييرات
شغّل بالتوازي:
- `git status` - عرض الملفات المعدلة/المضافة/المحذوفة/غير المتتبعة
- `git diff --stat` - عرض إحصائيات التغيير
- `git log -1 --oneline` - عرض آخر commit لمعرفة أسلوب الرسائل

### 2. فحوصات الأمان

**❌ توقف وحذّر إذا تم اكتشاف:**
- أسرار (Secrets): `.env*`, `*.key`, `*.pem`, `credentials.json`, `secrets.yaml`, `id_rsa`, `*.p12`, `*.pfx`, `*.cer`
- مفاتيح API: أي متغيرات `*_API_KEY`, `*_SECRET`, `*_TOKEN` بقيم حقيقية (وليست قيماً مؤقتة مثل `your-api-key`, `xxx`, `placeholder`)
- ملفات كبيرة: `>10MB` بدون Git LFS
- مخلفات البناء: `node_modules/`, `dist/`, `build/`, `__pycache__/`, `*.pyc`, `.venv/`
- ملفات مؤقتة: `.DS_Store`, `thumbs.db`, `*.swp`, `*.tmp`

**التحقق من مفاتيح API:**
افحص الملفات المعدلة بحثاً عن أنماط مثل:
```bash
OPENAI_API_KEY=sk-proj-xxxxx  # ❌ تم اكتشاف مفتاح حقيقي!
AWS_SECRET_KEY=AKIA...         # ❌ تم اكتشاف مفتاح حقيقي!
STRIPE_API_KEY=sk_live_...    # ❌ تم اكتشاف مفتاح حقيقي!

# ✅ قيم مؤقتة مقبولة:
API_KEY=your-api-key-here
SECRET_KEY=placeholder
TOKEN=xxx
API_KEY=<your-key>
SECRET=${YOUR_SECRET}
```

**✅ تحقق من:**
- تهيئة `.gitignore` بشكل صحيح
- عدم وجود تعارضات دمج (merge conflicts)
- الفرع الصحيح (حذّر إذا كان main/master)
- أن مفاتيح API هي قيم مؤقتة (placeholders) فقط

### 3. طلب التأكيد

اعرض الملخص:
```
📊 ملخص التغييرات:
- X ملفات معدلة، Y مضافة، Z محذوفة
- الإجمالي: +AAA إضافة، -BBB حذف

🔒 الأمان: ✅ لا توجد أسرار | ✅ لا توجد ملفات كبيرة | ⚠️ [تحذيرات]
🌿 الفرع: [name] → origin/[name]

سأقوم بـ: git add . → commit → push

اكتب 'yes' للمتابعة أو 'no' للإلغاء.
```

**انتظر كلمة "yes" الصريحة قبل المتابعة.**

### 4. التنفيذ (بعد التأكيد)

شغّل بالتسلسل:
```bash
git add .
git status  # التحقق من التجهيز (staging)
```

### 5. توليد رسالة Commit

حلّل التغييرات وأنشئ رسالة conventional commit:

**التنسيق:**
```
[type]: ملخص مختصر (بحد أقصى 72 حرفاً)

- التغيير الرئيسي 1
- التغيير الرئيسي 2
- التغيير الرئيسي 3
```

**الأنواع:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `perf`, `build`, `ci`

**مثال:**
```
docs: Update concept README files with comprehensive documentation

- Add architecture diagrams and tables
- Include practical examples
- Expand best practices sections
```

### 6. الـ Commit والـ Push

```bash
git commit -m "$(cat <<'EOF'
[Generated commit message]
EOF
)"
git push  # إذا فشل: git pull --rebase && git push
git log -1 --oneline --decorate  # تحقق
```

### 7. تأكيد النجاح

```
✅ تم الرفع إلى المستودع البعيد بنجاح!

Commit: [hash] [message]
Branch: [branch] → origin/[branch]
Files changed: X (+insertions, -deletions)
```

## معالجة الأخطاء

- **فشل git add**: تحقق من الصلاحيات، والملفات المقفلة، وتأكد من تهيئة المستودع
- **فشل git commit**: أصلح خطافات ما قبل الـ commit (pre-commit hooks)، وتحقق من إعدادات git (user.name/email)
- **فشل git push**:
  - غير متقدم سريعاً (Non-fast-forward): `git pull --rebase && git push`
  - لا يوجد فرع بعيد: `git push -u origin [branch]`
  - فرع محمي: استخدم سير عمل PR بدلاً من ذلك

## متى يُستخدم

✅ **جيد لـ:**
- تحديثات التوثيق متعددة الملفات
- ميزة مع اختباراتها وتوثيقها
- إصلاحات الأخطاء عبر عدة ملفات
- تنسيق/إعادة هيكلة على مستوى المشروع
- تغييرات الإعدادات

❌ **تجنب عند:**
- عدم التأكد مما يتم عمل commit له
- احتواء التغييرات على أسرار/بيانات حساسة
- الفروع المحمية بدون مراجعة
- وجود تعارضات دمج
- الرغبة في سجل commits مفصّل ودقيق
- فشل خطافات pre-commit

## البدائل

إذا أراد المستخدم تحكماً أكبر، اقترح:
1. **التجهيز الانتقائي (Selective staging)**: مراجعة/تجهيز ملفات محددة
2. **التجهيز التفاعلي (Interactive staging)**: `git add -p` لاختيار الأجزاء (patches)
3. **سير عمل PR**: إنشاء فرع ← رفع ← PR (استخدم أمر `/pr`)

**⚠️ تذكر**: راجع التغييرات دائماً قبل الرفع. عند الشك، استخدم أوامر git الفردية لمزيد من التحكم.

---
**آخر تحديث**: 4 أغسطس 2026
**إصدار Claude Code**: 2.1.220
**المصادر**:
- https://code.claude.com/docs/en/commands
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
