<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../../resources/logos/claude-howto-logo.svg">
</picture>

# إضافة أتمتة DevOps

أتمتة DevOps كاملة للنشر والمراقبة والاستجابة للحوادث.

## الميزات

✅ عمليات نشر مؤتمتة
✅ إجراءات التراجع (Rollback)
✅ مراقبة صحة النظام
✅ سير عمل الاستجابة للحوادث
✅ تكامل Kubernetes

## التثبيت

```bash
claude --plugin-dir ./07-plugins/devops-automation
```

تحقق من الإضافة قبل تحميلها:

```bash
claude plugin validate ./07-plugins/devops-automation
```

## ما تتضمنه الإضافة

### أوامر السلاش

تُسبَق أوامر الإضافة بنطاق اسم الإضافة `name` من `plugin.json`:

- `/devops-automation:deploy` - النشر إلى بيئة الإنتاج أو التجربة (staging)
- `/devops-automation:rollback` - التراجع إلى الإصدار السابق
- `/devops-automation:status` - التحقق من صحة النظام
- `/devops-automation:incident` - التعامل مع حوادث الإنتاج

### الوكلاء الفرعيون
- `deployment-specialist` - عمليات النشر
- `incident-commander` - تنسيق الحوادث
- `alert-analyzer` - تحليل صحة النظام

### النصوص البرمجية (Scripts)
- `deploy.sh` - أتمتة النشر
- `rollback.sh` - أتمتة التراجع
- `health-check.sh` - أدوات فحص الصحة

### الخطافات (Hooks)

يسجّل `hooks/hooks.json` كلا النصين البرمجيين على استدعاءات أداة Bash. ويعملان فقط على أوامر النشر (`deploy.sh`، `rollback.sh`، `kubectl apply`، `kubectl set image`، `kubectl rollout restart|undo`، `helm install|upgrade|rollback`) ويخرجان بالرمز 0 لكل أمر آخر:

- `pre-deploy.js` (`PreToolUse`): يحظر الأمر (رمز الخروج 2) عندما يكون `kubectl` مفقوداً أو يتعذر عليه الوصول إلى المجموعة (Cluster)، ويرى Claude السبب
- `post-deploy.js` (`PostToolUse`): يتحقق من النشر ويخبر Claude إذا فشل. عند تعيين `DEPLOY_DEPLOYMENT`، يشغّل `kubectl rollout status` (حتى 120 ثانية)، الذي ينتظر الحجيرات (pods) الجديدة. بخلاف ذلك، عند تعيين `DEPLOY_APP_LABEL`، يعود إلى `kubectl wait` لانتظار جاهزية الحجيرات التي تحمل ذلك الوسم؛ كما تمر الحجيرات القديمة التي لا تزال جاهزة بهذا الفحص. وفي حال عدم تعيين أي منهما، يتخطى الفحص. وتذكر ملاحظته لـ Claude أي فحص تم تشغيله

يقرأ كلا الخطافين حالة المجموعة فقط (`kubectl version`، `cluster-info`، `rollout status`، `wait`).

كيفية التعرف على الأمر: تسقط النصوص البرمجية أجسام heredoc والسلاسل المقتبسة، وتقسم الأمر عند الأسطر الجديدة و`&&` و`||` و`;` و`|` و`&`، وتنظر إلى الكلمة الأولى من كل جزء (بعد `VAR=value`، والمغلفات مثل `sudo` أو `env`، والكلمات المفتاحية للصدفة مثل `do` أو `then` أو `!`). تُحتسب الرايات العامة قبل الفعل، لذا يُعد `kubectl -n prod apply` و`helm -n prod upgrade` عمليات نشر، بينما لا يُعد `echo "kubectl apply"` و`cat scripts/deploy.sh` و`git commit -m "helm upgrade notes"` كذلك. هذه طريقة استدلالية (heuristic)، وليست محلل صدفة (shell parser): فهي تغفل عمليات النشر المخفية في علامات الاقتباس (`bash -c "kubectl apply …"`)، أو خلف مغلفات أخرى (`ssh`، `xargs`، `make deploy`) أو رايات المغلفات (`sudo -E`، `env -i`)، أو المشغّلة بـ `source` أو `.`، أو المبدوءة من مسار نص برمجي مقتبس (`"./scripts/deploy.sh"`)، أو الموضوعة بعد علامة اقتباس غير مغلقة أو سلسلة `<<<`، أو داخل نصوص برمجية أخرى. كما قد تُطلق على قيم رايات غير معتادة مثل `kubectl -n apply get pods`. لا تعتمد عليها كحد أمان.

إذا ضغطت `Ctrl+Enter` أثناء تشغيل أمر نشر وأنهى ذلك الدورة، فسيظل خطاف ما بعد النشر يعمل عند انتهاء الأمر، لكن Claude Code يقتله بعد 10 ثوانٍ، مهما كانت قيمة `timeout` الخاصة به، لذا قد لا يكتمل الفحص.

## الاستخدام

### النشر إلى بيئة التجربة (Staging)
```text
/devops-automation:deploy staging
```

### النشر إلى بيئة الإنتاج (Production)
```text
/devops-automation:deploy production
```

### التراجع
```text
/devops-automation:rollback production
```

### التحقق من الحالة
```text
/devops-automation:status
```

### التعامل مع الحوادث
```text
/devops-automation:incident
```

## المتطلبات

- Claude Code 2.1+
- Node.js (لتشغيل نصوص الخطافات البرمجية)
- Kubernetes CLI (kubectl)
- إعداد الوصول إلى المجموعة (Cluster)

## الإعداد

تستخدم الخطافات والنصوص البرمجية إعدادات `kubectl` المعتادة لديك (`~/.kube/config`، أو `KUBECONFIG` إذا قمت بتعيينه).

اختياري، لفحص ما بعد النشر (عيّن `DEPLOY_DEPLOYMENT`، أو `DEPLOY_APP_LABEL` للعودة إلى جاهزية الحجيرات):
```bash
export DEPLOY_DEPLOYMENT="myapp"
export DEPLOY_APP_LABEL="app=myapp"
export DEPLOY_NAMESPACE="staging"
```

## مثال على سير العمل

```text
User: /devops-automation:deploy production

Claude:
1. Delegates to deployment-specialist subagent
2. Runs deploy.sh script; the pre-deploy hook first checks kubectl and the cluster connection
3. post-deploy hook waits for pods to be ready
4. Provides deployment summary

Result:
✅ Deployment complete
📦 Version: v2.1.0
🚀 Pods: 3/3 ready
⏱️  Time: 2m 34s
```

---

**آخر تحديث**: 18 أكتوبر 2026
**إصدار Claude Code**: 2.1.302
**المصادر**:
- https://code.claude.com/docs/en/plugins
- https://github.com/anthropics/claude-code/releases/tag/v2.1.131
- https://github.com/anthropics/claude-code/releases/tag/v2.1.138
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/plugins/cli-reference
- https://code.claude.com/docs/en/plugins/install
**النماذج المتوافقة**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
