<!-- i18n-source: 09-advanced-features/README.md -->
<!-- i18n-source-sha: a7a0ea2 -->
<!-- i18n-date: 2026-04-27 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# 高度な機能

Claude Code の高度な機能を網羅的に解説するガイド。プランニングモード、拡張思考、オートモード、バックグラウンドタスク、権限モード、プリントモード（非対話モード）、セッション管理、対話機能、チャンネル、音声入力、リモートコントロール、Web セッション、デスクトップアプリ、タスクリスト、プロンプト候補、Git ワークツリー、サンドボックス、マネージド設定、設定ファイルなどを扱う。

## 目次

1. [概要](#概要)
2. [プランニングモード](#プランニングモード)
3. [拡張思考](#拡張思考)
4. [オートモード](#オートモード)
5. [バックグラウンドタスク](#バックグラウンドタスク)
6. [Monitor ツール（イベント駆動ストリーム）](#monitor-ツールイベント駆動ストリーム)
7. [スケジュールタスク](#スケジュールタスク)
8. [権限モード](#権限モード)
9. [ヘッドレスモード](#ヘッドレスモード)
10. [セッション管理](#セッション管理)
11. [対話機能](#対話機能)
12. [TUI モード（フルスクリーン）](#tui-モードフルスクリーン)
13. [音声入力](#音声入力)
14. [チャンネル](#チャンネル)
15. [Chrome 連携](#chrome-連携)
16. [リモートコントロール](#リモートコントロール)
17. [Web セッション](#web-セッション)
18. [デスクトップアプリ](#デスクトップアプリ)
19. [タスクリスト](#タスクリスト)
20. [プロンプト候補](#プロンプト候補)
21. [Git ワークツリー](#git-ワークツリー)
22. [サンドボックス](#サンドボックス)
23. [マネージド設定（エンタープライズ）](#マネージド設定エンタープライズ)
24. [設定とコンフィグ](#設定とコンフィグ)
25. [エージェントチーム](#エージェントチーム)
26. [ベストプラクティス](#ベストプラクティス)
27. [追加リソース](#追加リソース)

---

## 概要

Claude Code の高度な機能は、プランニング、推論、自動化、制御の各仕組みでコア機能を拡張する。これらの機能により、複雑な開発タスク、コードレビュー、自動化、複数セッション管理に対応した高度なワークフローを実現できる。

**主な高度な機能：**
- **プランニングモード**：コーディング前に詳細な実装計画を作成する
- **拡張思考**：複雑な問題に対する深い推論を行う
- **オートモード**：バックグラウンドの安全分類器が各アクションを実行前にレビューする
- **バックグラウンドタスク**：会話をブロックせずに長時間処理を実行する
- **コードモード**（実験的機能、デフォルトはオフ）：Claude が 1 ステップで複数のツール呼び出しを行う JavaScript を書く。シェルまたはユーザー設定で `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` を設定すると有効になる（プロジェクト設定では有効にできない）。v2.1.323+、対話型のターミナルセッション、Claude サブスクリプション、Console アカウント、または v2.1.331 以降なら Amazon Bedrock、Google Cloud の Agent Platform、Microsoft Foundry などのクラウドプロバイダ（ゲートウェイと Claude for Government は不可）、および Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.2、またはそれ以降のモデルのいずれかが必要。OpenTelemetry のトレースをオンにしている場合は v2.1.333+ が必要で、また Anthropic への直接接続での `apiKeyHelper` など、一部の設定があると起動できない — [Code Mode](https://code.claude.com/docs/en/code-mode) を参照。[Code Mode のドキュメント](https://code.claude.com/docs/en/code-mode#code-mode-limitations)では Remote Control は利用不可とされ、セッションをバックグラウンドセッションに切り替えることはできず、`/fork` でバックグラウンドのコピーを開始することもできないとしている。一方 changelog v2.1.339 では、Code Mode に Remote Control、`/background`、`/fork` を追加したとしている
- **権限モード**：Claude が実行可能な操作を制御する（`default`、`acceptEdits`、`plan`、`auto`、`dontAsk`、`bypassPermissions`）
- **プリントモード**：自動化や CI/CD のために Claude Code を非対話で実行する（`claude -p`）
- **セッション管理**：複数の作業セッションを管理する
- **対話機能**：キーボードショートカット、複数行入力、コマンド履歴
- **音声入力**：プッシュ・トゥ・トークによる音声入力（20 言語の STT 対応）
- **チャンネル**：MCP サーバが実行中セッションにメッセージをプッシュする（Research Preview）
- **リモートコントロール**：Claude.ai または Claude アプリから Claude Code を操作する
- **Web セッション**：claude.ai/code 上でブラウザから Claude Code を実行する
- **デスクトップアプリ**：視覚的な diff レビューと複数セッション対応のスタンドアロンアプリ
- **タスクリスト**：コンテキストコンパクション後も維持される永続的なタスク追跡
- **プロンプト候補**：コンテキストに応じたスマートなコマンド候補表示
- **Git ワークツリー**：並列作業のための隔離されたワークツリーブランチ
- **サンドボックス**：OS レベルのファイルシステムとネットワーク隔離
- **マネージド設定**：plist、レジストリ、マネージドファイルによるエンタープライズ展開
- **設定**：JSON 設定ファイルで挙動をカスタマイズする

---

## プランニングモード

プランニングモードでは、複雑なタスクを実装する前に Claude が思考を巡らせ、レビューと承認が可能な詳細な計画を作成できる。

### プランニングモードとは

プランニングモードは 2 段階のアプローチである：
1. **計画フェーズ**：Claude がタスクを分析し、詳細な実装計画を作成する
2. **実装フェーズ**：承認後、Claude が計画を実行する

### プランニングモードを使うべきとき

✅ プランニングモードが向くケース：
- 複雑な複数ファイルにまたがるリファクタリング
- 新機能の実装
- アーキテクチャ変更
- データベースマイグレーション
- 大規模な API 再設計

❌ プランニングモードが向かないケース：
- 単純なバグ修正
- フォーマット変更
- 単一ファイルの編集
- 簡単な質問

### プランニングモードの起動

**スラッシュコマンド：**
```bash
/plan Implement user authentication system
```

**CLI フラグ：**
```bash
claude --permission-mode plan
```

**デフォルトとして設定：**
```json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

**キーボードショートカット：**
- `Shift + Tab` — 権限モードを切り替える（プランモードを含む）
- `Alt + M` — 権限モードを切り替える（Windows のみ。ランタイムが VT 入力モードを有効にしない場合）

### プランニングモードのメリット

- **構造化された実装アプローチ**：実装ステップを詳細に分解する
- **レビューと承認**：実行前に計画を承認または調整できる
- **リスクの特定**：実装前に潜在的な問題を洗い出す
- **明確なフェーズ分け**：実装フェーズとマイルストーンを整理する

### 例：機能実装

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

### 計画の修正

```
User: Modify the plan - skip the queue for now, we'll add it later

Claude: Updated plan:
[Shows modified plan with queue removed]

User: Looks good, proceed

Claude: [Implements modified plan]
```

### プランニングモードの設定

プランニングモードは CLI フラグまたはスラッシュコマンドで起動する：

```bash
# CLI でプランモードを起動
claude --permission-mode plan

# または REPL 内で /plan スラッシュコマンドを使う
/plan Implement user authentication system
```

**プラン用のモデルエイリアス：** `opusplan` をモデルエイリアスとして使うと、プランニングに Opus、実行に Sonnet を使い分けられる：

```bash
claude --model opusplan "design and implement the new API"
```

**外部エディタで計画を編集：** `Ctrl+G` を押すと、現在の計画を外部エディタで開いて詳細に修正できる。

> **v2.1.111 アップデート：** 計画ファイルが純粋にランダムな単語ではなく、生成元プロンプトに基づいた名前（例：`fix-auth-race-snug-otter.md`）で保存されるようになり、閲覧と再利用が容易になった。

---

## 拡張思考

拡張思考により、Claude は複雑な問題について、解を提示する前により多くの時間をかけて推論できる。

### 拡張思考とは

拡張思考は意図的なステップバイステップの推論プロセスで、Claude は次を行う：
- 複雑な問題の分解
- 複数のアプローチの検討
- トレードオフの評価
- エッジケースの推論

### 拡張思考の起動

**キーボードショートカット：**
- `Option + T`（macOS）／ `Alt + T`（Windows/Linux）— 拡張思考を切り替える。Opus 5.5 以降（v2.1.354 以降、ほとんどのプランとプロバイダーで Opus 5.6 がデフォルトモデル）、Sonnet 5.5 以降、Haiku 5.5、Fable モデルでは思考をオフにできない。これらのモデルでは、この切り替え、`alwaysThinkingEnabled`、`MAX_THINKING_TOKENS=0` は効果がない

**自動起動：**
- 全モデル（Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Fable モデル、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7、Sonnet 4.6、Haiku 4.5）でデフォルト有効
- Opus 5 / Opus 4.8：適応的推論で努力度レベルを指定可能：`low`（○）、`medium`（◐）、`high`（●）、`xhigh`、`max`。デフォルトは、Fable 5.2、Opus 5.5 以降（v2.1.354 以降、ほとんどのプランとプロバイダーで Opus 5.6 がデフォルトモデル。Enterprise プランは当面 Opus 5.5 のまま）、Sonnet 5.5 以降、Haiku 5.5 では `medium`、Fable 5.1、Fable 5、Opus 5（v2.1.219）、Sonnet 5、Opus 4.8（v2.1.154）、Opus 4.6、Sonnet 4.6 では `high`、Opus 4.7 では `xhigh` である。`xhigh` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7 で使える（Opus 4.6 / Sonnet 4.6 では `high` にフォールバックする）。`max` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6、Sonnet 4.6 で使える（セッション限り）。Haiku 4.5 に努力度レベルはない。Opus 5、Opus 4.8、Opus 4.7 はネイティブで 1M トークンのコンテキストウィンドウを持つ（1M コンテキストの不具合は v2.1.117 で修正された。それ以前は `/context` が Opus 4.7 を 200K ウィンドウとして誤計算し、早期の自動コンパクションを引き起こしていた）。
- Pro/Max サブスクライバの Opus 4.6 / Sonnet 4.6：v2.1.117 でデフォルト努力度が `medium` から `high` に引き上げられた。
- その他のモデル：固定バジェット（最大 31,999 トークン）

**設定方法：**
- 切り替え：`Alt+T` / `Option+T`、または `/config` から
- 推論内容を表示：`Ctrl+O`（verbose モード）
- 努力度を設定：`/effort` コマンドまたは `--effort` フラグ

**カスタムバジェット：**
```bash
export MAX_THINKING_TOKENS=1024
```

**努力度レベル**（Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 4.6 でサポート。Haiku 4.5 は非対応）：
```bash
export CLAUDE_CODE_EFFORT_LEVEL=high   # low (○), medium (◐), high (●), xhigh (Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7), max。デフォルトは Opus 5.5 以降で medium、Opus 5 と Opus 4.8 で high
```

**CLI フラグ：**
```bash
claude --effort high "complex architectural review"
```

**スラッシュコマンド：**
```
/effort high
```

> **注：** プロンプトに「ultrathink」というキーワードを含めると深い推論モードが起動する。ターミナル（v2.1.311 以降）、または VS Code かデスクトップアプリの Code タブのローカルセッション（どちらも v2.1.316 以降）で入力すると、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Fable 5.1 以降ではそのターンを `xhigh` の努力度で実行する（可能な場合はキーワードが虹色で表示される。Claude の作業中に入力すると、そのターンの残りの努力度を引き上げる）。Amazon Bedrock、Google Cloud の Agent Platform、Claude apps gateway でターンの努力度を引き上げるには v2.1.347 以降が必要である。その他のモデルでは、代わりに努力度レベルを設定すること（[モデル設定のドキュメント](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)）。`CLAUDE_CODE_DISABLE_ULTRATHINK=1`（v2.1.316）でこのキーワードを無効化できる。努力度レベル `low`、`medium`、`high`、`max` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 4.6 でサポートされる（Haiku 4.5 は非対応）。`xhigh` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7 で使える。デフォルトの努力度は Fable 5.2、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5 では `medium`、Fable 5.1、Fable 5、Opus 5、Sonnet 5、Opus 4.8（および Opus 4.6 / Sonnet 4.6）では `high`、Opus 4.7 では `xhigh` である。Claude Code は選んだレベルをモデルごとに保存するため、各モデルはそれぞれのレベルを保つ。Opus 5.5 または Sonnet 5.5 用に保存したレベルや自動コンパクションのウィンドウは、Opus 5.6 や Sonnet 5.6 には引き継がれない（v2.1.354、changelog）。

### 拡張思考のメリット

- **深い推論**：複雑な問題に対してより多くの時間をかけて思考する
- **より良いアーキテクチャ判断**：包括的な評価に基づいて情報に基づく選択ができる
- **エッジケースの考慮**：起こりうる問題やシナリオを丁寧に検討する
- **徹底的な分析**：複雑な問題解決への構造化されたアプローチ

### 例：アーキテクチャ判断

```
User: /think Should we use microservices or a monolith for our e-commerce platform?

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

### 拡張思考の設定

拡張思考は環境変数、キーボードショートカット、CLI フラグで制御する：

```bash
# 思考トークンのバジェットを設定
export MAX_THINKING_TOKENS=16000

# 努力度レベルを設定 (Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 4.6): low (○), medium (◐), high (●), xhigh (Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7), max。デフォルトは Opus 5.5 以降で medium、Opus 5 と Opus 4.8 で high
export CLAUDE_CODE_EFFORT_LEVEL=high
```

セッション中に切り替える場合は `Alt+T` / `Option+T`、努力度の設定は `/effort`、その他の設定は `/config` を使う。

---

## オートモード

オートモードは、バックグラウンドの安全分類器が各アクションを実行前にレビューする権限モードである。Claude が自律的に作業しつつ、危険な操作はブロックできる。すべてのプランで利用可能だが、対象モデルおよびプロバイダの条件を満たす必要がある。

### 必要要件

オートモードは、アカウントが以下の要件をすべて満たす場合にのみ利用できる：

- **プラン：** すべてのプラン
- **組織：** Team と Enterprise では、オートモードはデフォルトで利用可能。管理者は managed settings で `permissions.disableAutoMode` を `"disable"` に設定すると、組織全体でオフにできる
- **モデル：** すべてのプロバイダで Claude Opus 4.6 以降、Sonnet 4.6 以降、Haiku 5.5、または Fable モデル。Amazon Bedrock、Google Cloud の Agent Platform（Vertex AI）、Microsoft Foundry、サインイン済みの Claude apps gateway セッションでは、Opus 4.6 と Sonnet 4.6 には v2.1.328 以降、Haiku 5.5 には v2.1.293 以降が必要（[パーミッションモードのドキュメント](https://code.claude.com/docs/en/permission-modes#enable-auto-mode-on-bedrock-agent-platform-or-foundry)）。Sonnet 4.5、Opus 4.5、Haiku 4.5、claude-3 系の旧モデルはどのプロバイダでも非対応。`ANTHROPIC_BASE_URL` のゲートウェイ経由では、ゲートウェイ上の名前に "haiku" を含むモデルは `claude-haiku-5-5` を除き、Haiku 4.5 と同様に拒否される（v2.1.323）
- **プロバイダ：** Anthropic API、Claude Platform on AWS、Claude Models on Google Cloud (Anthropic managed)、Amazon Bedrock、Google Cloud の Agent Platform（Vertex AI）、Microsoft Foundry、サインイン済みの Claude apps gateway セッションでデフォルトで利用可能。v2.1.158 から v2.1.206 までは、Anthropic API と Claude Platform on AWS 以外では `CLAUDE_CODE_ENABLE_AUTO_MODE=1` を設定するまでオートモードはオフだったが、v2.1.207 でこの要件は削除された。この変数は互換性のために引き続き受け付けられるが、v2.1.207 以降は効果がない
- **分類器：** 追加のトークンコストが発生する。ただし Enterprise プランと Claude API アカウントでは、v2.1.278 以降サーバー側でチェックが実行され、課金されない

> **組み込みチェックの終了（v2.1.339、changelog）：** Anthropic に直接またはゲートウェイ経由で接続し、それに代わるサーバー側のチェックを受けないセッションでは、Claude Code はオートモードの組み込み安全チェックが終了することを警告するようになった。Anthropic に直接またはゲートウェイ経由で接続するセッションでは、終了後にツール入力を編集するフックで何が変わるかも警告する。ドキュメントでは、このフォールバックの終了日が明記された。2027 年 2 月 16 日 18:00 UTC 以降、Claude Code は自身の分類器リクエストを送らなくなり、オートモードには[サーバー側の分類器レビュー](https://code.claude.com/docs/en/permission-modes#server-side-classifier-review)と Claude Code v2.1.345 以降が必要になる。Claude 以外のモデルや、チェックを中継しないゲートウェイなど、サーバーのチェックを受けないセッションでは、以後オートモードがチェックするはずの操作を自分で承認するか、Claude Code がそれを拒否する。備えとして v2.1.345 以降に更新し、セッションがサーバーのレビューを受けていることを確認すること（[When Claude Code's own classifier requests end](https://code.claude.com/docs/en/auto-mode-classifier-billing#when-the-fallback-ends)）。

### オートモードの有効化

```bash
# Interactive sessions start in auto mode when no permission mode is configured (v2.1.284+)
# To pick it explicitly, for example when your settings default to another mode:
claude --permission-mode auto

# Or cycle to it with Shift+Tab in the REPL
```

> **v2.1.111 アップデート：** オートモードに `--enable-auto-mode` フラグは不要になった。Max サブスクライバは Opus 4.7 で直接アクセスできる。

または、デフォルトの権限モードとして設定する：

```bash
claude --permission-mode auto
```

設定ファイルで指定する：
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### 分類器の動作

バックグラウンド分類器は次の決定順で各アクションを評価する：

1. **許可／拒否ルール** — 明示的な権限ルールが最初にチェックされる
2. **読み取り専用／編集の自動承認** — ファイル読み取りと編集は自動的に通過する
3. **分類器** — バックグラウンド分類器がアクションをレビューする
4. **フォールバック** — 連続 3 回または合計 20 回のブロック後、プロンプト確認に切り替わる

> **オートモードでは広い allow ルールが外される：** オートモードに入ると、Claude Code は任意のコード実行を許す allow ルールを外す。たとえば包括的な `Bash(*)`、`Bash(python*)` のようなワイルドカード付きインタープリタ、ワイルドカードで始まるシェルルール、`Bash($HOME/bin/*)` のような一部のワイルドカード付きパス、パッケージマネージャの run コマンド、`Agent` と `Monitor` の allow ルールである。`Bash(npm test)` のような限定的なルールは引き続き有効で、外されたルールはオートモードを抜けると元に戻る。changelog はこのリストを広げている。v2.1.326 ではプログラム名を含まないものなど一部のワイルドカード付きシェルルールも無視され、v2.1.327 では `Bash(pnpm dlx *)` のように任意のパッケージを実行するルールと、すでに無視していたルールのパス形式やバージョン形式（`/usr/bin/npm run:*`）も無視される。それらのコマンドは代わりに安全チェックが判断する。

### デフォルトでブロックされる操作

オートモードはデフォルトで以下をブロックする：

| ブロック対象 | 例 |
|----------------|---------|
| パイプ経由のシェルインストール | `curl \| bash` |
| 機密データの外部送信 | API キーや認証情報のネットワーク送信 |
| 本番デプロイ | 本番を対象とするデプロイコマンド |
| 一括削除 | 大規模ディレクトリでの `rm -rf` |
| IAM の変更 | 権限とロールの変更 |
| main への強制プッシュ | `git push --force origin main` |

### デフォルトで許可される操作

| 許可対象 | 例 |
|----------------|---------|
| ローカルファイル操作 | プロジェクトファイルの読み書きと編集 |
| 宣言された依存関係のインストール | マニフェスト経由の `npm install`、`pip install` |
| 読み取り専用 HTTP | ドキュメント取得のための `curl` |
| 現在のブランチへのプッシュ | `git push origin feature-branch` |

### オートモードの設定

**デフォルトルールを JSON で出力：**
```bash
claude auto-mode defaults
```

**信頼インフラの設定：** エンタープライズ展開向けに `autoMode.environment` マネージド設定を使う。これにより、管理者は信頼できる CI/CD 環境、デプロイ先、インフラパターンを定義できる。

#### `"$defaults"` で既定値を拡張する（v2.1.118）

v2.1.118 以降、`autoMode.allow`、`autoMode.soft_deny`、`autoMode.environment` は `"$defaults"` トークンを受け付ける。これにより、組み込みリストを置き換えるのではなく、ルールを **追加** できる。v2.1.118 より前では、ユーザー定義の配列が無告知で組み込み設定を上書きしていた。

**変更前（組み込みを置き換える — v2.1.118 より前の挙動）：**

```json
{
  "autoMode": {
    "allow": ["Bash(gh pr list:*)"]
  }
}
```

**変更後（組み込みを拡張する — v2.1.118 以降）：**

```json
{
  "autoMode": {
    "allow": ["$defaults", "Bash(gh pr list:*)"],
    "soft_deny": ["$defaults", "Bash(kubectl delete:*)"],
    "environment": ["$defaults", "trusted-ci.internal"]
  }
}
```

組織やプロジェクト固有の追加を重ねつつ、出荷時のベースラインルールを維持したいときは `"$defaults"` を使う。

### フォールバックの動作

分類器の判断が不確実な場合、オートモードはユーザーへのプロンプト確認にフォールバックする：
- **連続 3 回** の分類器ブロック後
- セッション内で **合計 20 回** の分類器ブロック後

これにより、分類器が確信を持って承認できない場合でも、ユーザーは常に制御を保持できる。

### オートモード相当の権限を投入する

バックグラウンド分類器なしでよりシンプルなアプローチを取りたい場合は、`~/.claude/settings.json` に保守的なベースラインの安全な権限ルールを投入できる。スクリプトはまず読み取り専用とローカル検査のルールから始まり、編集、テスト、ローカル Git 書き込み、パッケージインストール、GitHub 書き込み操作などはオプトインで有効化する。

**ファイル：** `09-advanced-features/setup-auto-mode-permissions.py`

```bash
# Preview what would be added (no changes written)
python3 09-advanced-features/setup-auto-mode-permissions.py --dry-run

# Apply the conservative baseline
python3 09-advanced-features/setup-auto-mode-permissions.py

# Add more capability only when you need it
python3 09-advanced-features/setup-auto-mode-permissions.py --include-edits --include-tests
python3 09-advanced-features/setup-auto-mode-permissions.py --include-git-write --include-packages
```

このスクリプトは以下のカテゴリにわたるルールを追加する：

| カテゴリ | 例 |
|----------|---------|
| コア読み取り専用ツール | `Read(*)`、`Grep(*)`、`Agent(*)`、`WebSearch(*)`、`WebFetch(*)` |
| ローカル検査 | `Bash(git status:*)`、`Bash(git log:*)`、`Bash(git diff:*)`、`Bash(cat:*)` |
| オプションの編集 | `Edit(*)` |
| オプションのテスト／ビルド | `Bash(pytest:*)`、`Bash(python3 -m pytest:*)`、`Bash(cargo test:*)` |
| オプションの Git 書き込み | `Bash(git add:*)`、`Bash(git commit:*)`、`Bash(git checkout:*)`、`Bash(git switch:*)`、`Bash(git stash:*)`、`Bash(git tag:*)` |
| パッケージマネージャ | `Bash(npm ci:*)`、`Bash(npm install:*)`、`Bash(pip install:*)`、`Bash(pip3 install:*)` |
| ビルドとテスト | `Bash(make:*)`、`Bash(pytest:*)`、`Bash(go test:*)` |
| よく使うシェル | `Bash(ls:*)`、`Bash(cat:*)`、`Bash(wc:*)` |
| GitHub CLI | `Bash(gh pr view:*)`、`Bash(gh pr create:*)`、`Bash(gh issue list:*)` |

危険な操作（`rm -rf`、`sudo`、強制プッシュ、`DROP TABLE`、`terraform destroy` など）は意図的に除外されている。スクリプトは冪等であり、2 回実行してもルールは重複しない。

---

## バックグラウンドタスク

バックグラウンドタスクにより、長時間処理を会話をブロックせずに実行できる。

### バックグラウンドタスクとは

バックグラウンドタスクは作業を継続しつつ非同期で実行される：
- 長時間のテストスイート
- ビルドプロセス
- データベースマイグレーション
- デプロイスクリプト
- 解析ツール

**基本的な使い方：**
```bash
User: Run tests in background

Claude: Started task bg-1234

/tasks    # View and manage background work (shells and subagents); stop a task from here
Ctrl+B    # Move a running Bash command or agent to the background
```

### バックグラウンドタスクの起動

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

### バックグラウンドタスクの管理

`/tasks`（エイリアス `/bashes`）を実行すると、実行中のシェルとサブエージェントを一覧表示し、1 つを開いて出力を確認したり、停止したりできる。`/task` のサブコマンドは存在しない。

```text
User: /tasks

[Opens the background-work view: running shells and subagents,
 including subagents that have finished. Select one to see its
 output, or stop it from here.]
```

### 例：並列開発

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

### 設定

`settings.json` にバックグラウンドタスク用のブロックは存在しない。この機能は環境変数で制御する：

```bash
# バックグラウンドタスクを完全に無効化する
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
```

同時実行数もバックグラウンドタスクの設定ではない。同時に実行されるエージェント数は `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`（v2.1.349 以降のデフォルトは `64`、メモリが 4 GB 以下なら `32`。それ以前は `20` まで低くなることがあった）で決まる。

---

## Monitor ツール（イベント駆動ストリーム）

> **v2.1.98 で新登場：** Monitor ツールは Claude がバックグラウンドコマンドの stdout を監視し、マッチするイベントが現れた瞬間に反応できるようにする。長時間プロセスの待機にポーリングループや `sleep` を使う必要がなくなる。

Monitor は stdout に書き込む任意のシェルコマンドにアタッチする。コマンドからの stdout 行ごとに通知が発生し、セッションがウェイクする。Claude がコマンドを指定し、ハーネスが出力をストリーミングしてイベント発生時に配信する。基盤プロセスの起動については関連する [バックグラウンドタスク](#バックグラウンドタスク) のセクションを参照。

### なぜ重要か

`/loop` や `sleep` でポーリングすると、何も変わっていなくてもサイクルごとに API ラウンドトリップを 1 回消費してしまう。Monitor はイベントが発生するまで沈黙を守り、コマンドが静かな間は **トークン消費ゼロ** で待機する。イベントが発生した瞬間に Claude は反応する — 次のポーリングティックを待つ遅延がない。数分以上動作する処理にはポーリングループより安価かつ高速である。

### よくある 2 つのパターン

**ストリームフィルタ** は長時間動作するソースからの連続出力を監視する。コマンドは永続的に動作し、マッチする行ごとにイベントとなる。

```bash
tail -f /var/log/app.log | grep --line-buffered "ERROR"
```

**ポーリング・アンド・エミットフィルタ** はソースを定期的にチェックし、変化があったときだけ出力する。ネイティブストリームを持たない API、データベースなどで使う。

```bash
last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
while true; do
  gh api "repos/owner/repo/issues/123/comments?since=$last" || true
  last=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  sleep 30
done
```

### 具体例

「dev サーバを起動してエラーを監視して」と頼むと、Claude はサーバをバックグラウンドタスクとして起動し、Monitor フィルタ（`tail -F server.log | grep --line-buffered -E "ERROR|FATAL"`）をアタッチする。セッションは静かになる。ログにエラー行が現れた瞬間、Claude は目覚めてエラーを読み、反応できる — サーバ再起動、バグ修正、ユーザーへの通知のいずれも、ユーザーが状況確認に来なくても可能になる。

> **警告：** `grep` にパイプするときは **必ず** `grep --line-buffered` を使う。これがないと grep は stdout を 4KB チャンクでバッファリングし、低トラフィックのストリームでは数分の遅延が生じることがある。これは Monitor が実運用で壊れる最大の原因である。フィルタが本来鳴るはずなのに沈黙している場合、まず `--line-buffered` フラグを確認すること。

---

## スケジュールタスク

スケジュールタスクを使うと、定期スケジュールで自動的にプロンプトを実行したり、1 回だけのリマインダーとして実行したりできる。タスクはセッションスコープ — Claude Code が動作している間だけ実行される。`--resume` または `--continue` で再開すると、Claude Code は期限切れでないタスクを復元する。ただし、予定時刻を過ぎた 1 回限りのタスクと自己ペースの `/loop` は除く（再開するには `/loop` をもう一度実行する）。v2.1.72 以降で利用可能。

### `/loop` コマンド

```bash
# Explicit interval
/loop 5m check if the deployment finished

# Natural language
/loop check build status every 30 minutes
```

正確なスケジューリングのため、標準 5 フィールドの cron 式もサポートされる。

### 1 回限りのリマインダー

特定の時刻に 1 回だけ実行するリマインダーを設定できる：

```
remind me at 3pm to push the release branch
in 45 minutes, run the integration tests
```

### スケジュールタスクの管理

| ツール | 説明 |
|------|-------------|
| `CronCreate` | 新規スケジュールタスクを作成する |
| `CronList` | アクティブなスケジュールタスクを一覧表示する |
| `CronDelete` | スケジュールタスクを削除する |

**制限と挙動：**
- セッションあたり最大 **50 個のスケジュールタスク**
- セッションスコープ — 期限切れでなければ `--resume`／`--continue` で復元される
- 定期タスクは作成から **30 日後** に自動失効する（v2.1.330 より前は 7 日。それらのバージョンで `CronCreate` により作成された定期タスクは 7 日の制限のまま）。最後に 1 回実行してから自身を削除する
- 自己ペースの `/loop`（間隔なし）は、Claude が次の回を予約しないままイテレーションが終わったときにも停止することがある。`CLAUDE_CODE_LOOP_KEEPALIVE=1` を設定すると、対話型の自己ペースのループで 2 回目以降のイテレーションが何も予約されずに終わったとき、約 20 分後に追加のイテレーションを 1 回実行する
- タスクは Claude Code の動作中のみ実行される — 取りこぼしの追加実行はない

> **`allowed-tools` やフックを宣言したスキルは先に確認する（v2.1.325）：** changelog によると、スケジュールタスクと `/loop` は、`allowed-tools` またはフックを宣言したスキルを実行する前に確認するようになった。無人で実行するには `permissions.allow` に `Skill(name)` を追加する。また、Desktop・IDE・SDK ホストの「Always allow」は、保存するとそのコマンドが再び許可される場合にのみルール単体を提示するようになったため、それに頼っていたスケジュールタスクがユーザーの応答待ちになることがある。スケジュールタスクのドキュメントにはどちらの変更もまだ記載されていない。

### 挙動の詳細

| 項目 | 詳細 |
|--------|--------|
| **定期実行のジッタ** | 次回実行までの間隔の半分まで遅れて開始する（最大 30 分）。`*/5 * * * *` のタスク（`/loop 5m` が作成するもの）は遅延せず、15 秒早く開始する |
| **1 回限りのジッタ** | `:00` または `:30` に予定した場合、最大 90 秒早く実行される |
| **取りこぼし** | キャッチアップなし — Claude Code が動いていなければスキップされる |
| **永続化** | `--resume`／`--continue` で復元される。ただし期限切れのタスク、予定時刻を過ぎた 1 回限りのタスク、自己ペースの `/loop` は除く。取りこぼした実行の追加実行はない。ターンの合間に終了するときに **Exit and stop tasks** を選ぶと、このセッションのタスクは終了し、再開しても戻らない（v2.1.329） |

### クラウドスケジュールタスク

`/schedule` を使うと、Anthropic のインフラ上で動作するクラウドスケジュールタスクを作成できる：

```
/schedule daily at 9am run the test suite and report failures
```

クラウドスケジュールタスクは再起動をまたいで永続化され、Claude Code をローカルで動かす必要はない。

### スケジュールタスクの無効化

```bash
export CLAUDE_CODE_DISABLE_CRON=1
```

### 例：デプロイの監視

```
/loop 5m check the deployment status of the staging environment.
        If the deploy succeeded, notify me and stop looping.
        If it failed, show the error logs.
```

> **ヒント：** スケジュールタスクはセッションスコープである。再起動後も生き残る永続的な自動化には、CI/CD パイプライン、GitHub Actions、デスクトップアプリのスケジュールタスクを使う。

---

## 権限モード

権限モードは、明示的な承認なしに Claude が実行できる操作を制御する。

### 利用可能な権限モード

| モード | 挙動 |
|---|---|
| `default` | ファイル読み取りのみ。それ以外の操作は確認を求める |
| `acceptEdits` | ファイル読み取りと編集を許可。[パーミッションモードのドキュメント](https://code.claude.com/docs/en/permission-modes#auto-approve-file-edits-with-acceptedits-mode)によれば、一般的なファイルシステムコマンド（`mkdir`、`touch`、`rm`、`rmdir`、`mv`、`cp`、`sed`）も自動承認し、その他のコマンドは確認を求める。一方 changelog v2.1.340 では、`mv` は毎回確認を求め、このモードでのヘッドレス実行、バックグラウンド実行、スケジュール実行には `Bash(mv *)` などの許可ルールが必要としている |
| `plan` | ファイル読み取りのみ（リサーチモード、編集なし） |
| `auto` | バックグラウンドの安全分類器のチェック付きで全操作を許可 |
| `bypassPermissions` | 全操作、権限チェックなし（危険） |
| `dontAsk` | 事前承認済みツールのみ実行、その他はすべて拒否 |

CLI では `Shift+Tab` でモードを切り替える。デフォルトは `--permission-mode` フラグまたは `permissions.defaultMode` 設定で指定する。パーミッションモードが未設定の場合、v2.1.284 以降は対話型のターミナルセッションと VS Code セッションがすべてのプランとプロバイダーで auto モードで開始する（v2.1.283 では Bedrock、Google Cloud の Agent Platform、Foundry などのサードパーティプロバイダー上、またはテレメトリをオフにした場合に限られていた）。`permissions.defaultMode` は引き続きこれより優先される。Amazon Bedrock では、v2.1.354 で Sonnet 5.6 に移行したターミナルセッションと VS Code セッションもこれに含まれる。これを止めるには、`disableAutoMode` を `"disable"` に設定する（changelog）。`--permission-mode` フラグ、設定ファイル、またはこのデフォルトが `auto` を選択していても、そのセッションで auto モードを利用できない場合、セッションは先に確認を求める `default`（Manual）モードで開始する。v2.1.323 では、`--permission-mode auto` や設定の `defaultMode: auto` がそのようなセッションをより多くを許可しうるモードで開始していた問題が修正された。v2.1.302 以降、パーミッションモードを設定していない `claude -p` または Agent SDK の実行は Manual モード（設定値は `default`）で開始し、承認が必要なツール呼び出しを拒否する。`--permission-mode`（たとえば `auto` や `acceptEdits`）または `--allowedTools` を渡す。

### 起動方法

**キーボードショートカット：**
```bash
Shift + Tab  # Cycle default → acceptEdits → plan, then bypassPermissions/auto when available (dontAsk never appears in the cycle)
```

**スラッシュコマンド：**
```bash
/plan                  # Enter plan mode
```

**CLI フラグ：**
```bash
claude --permission-mode plan
claude --permission-mode auto
```

**設定：**
```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

### 権限モードの例

#### Default モード
Claude は重要な操作の前に確認を求める：

```
User: Fix the bug in auth.ts

Claude: I need to modify src/auth.ts to fix the bug.
The change will update the password validation logic.

Approve this change? (yes/no/show)
```

#### Plan モード
実行前に実装計画をレビューする：

```
User: /plan Implement user authentication system

Claude: I'll create a plan for implementing authentication.

## Implementation Plan
[Detailed plan with phases and steps]

Ready to proceed? (yes/no/modify)
```

#### Accept Edits モード
ファイル変更を自動承認する：

```
User: acceptEdits
User: Fix the bug in auth.ts

Claude: [Makes changes without asking]
```

### ユースケース

**コードレビュー：**
```
User: claude --permission-mode plan
User: Review this PR and suggest improvements

Claude: [Reads code, provides feedback, but cannot modify]
```

**ペアプログラミング：**
```
User: claude --permission-mode default
User: Let's implement the feature together

Claude: [Asks for approval before each change]
```

**自動化タスク：**
```
User: claude --permission-mode acceptEdits
User: Fix all linting issues in the codebase

Claude: [Auto-accepts file edits without asking]
```

---

## ヘッドレスモード

プリントモード（`claude -p`）により Claude Code を対話入力なしで実行できる。自動化や CI/CD に最適である。これは非対話モードであり、旧来の `--headless` フラグを置き換える。

### プリントモードとは

プリントモードでは次が可能になる：
- スクリプトの自動実行
- CI/CD 統合
- バッチ処理
- スケジュールタスク

### プリントモードでの実行（非対話）

```bash
# Run specific task
claude -p "Run all tests" --permission-mode auto

# Process piped content
cat error.log | claude -p "Analyze these errors"

# CI/CD integration (GitHub Actions)
- name: AI Code Review
  run: claude -p "Review PR"
```

### プリントモードのその他の使用例

```bash
# Run a specific task with output capture
claude -p "Run all tests and generate coverage report" --permission-mode auto

# With structured output
claude -p --output-format json "Analyze code quality"

# With input from stdin
echo "Analyze code quality" | claude -p "explain this"
```

### 例：CI/CD 統合

**GitHub Actions：**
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

### プリントモードの設定

プリントモード（`claude -p`）は自動化向けにいくつかのフラグをサポートする：

```bash
# Limit autonomous turns
claude -p --max-turns 5 "refactor this module"

# Structured JSON output
claude -p --output-format json "analyze this codebase"

# With schema validation
claude -p --json-schema '{"type":"object","properties":{"issues":{"type":"array"}}}' \
  "find bugs in this code"

# Disable session persistence
claude -p --no-session-persistence "one-off analysis"
```

---

## セッション管理

複数の Claude Code セッションを効果的に管理する。

### セッション管理コマンド

| コマンド | 説明 |
|---------|-------------|
| `/resume` | ID または名前で会話を再開する |
| `/rename` | 現在のセッションに名前を付ける |
| `/fork [prompt]` | 会話を新しい独立したバックグラウンドセッションにコピーし、こちらではそのまま作業を続ける（v2.1.212+） |
| `/subtask <task>` | 会話全体を引き継ぐフォークされたサブエージェントを起動し、結果をこちらに報告させる（v2.1.212+） |
| `/branch [name]` | この時点の会話のコピーに切り替える。元の会話は保持される |
| `claude -c` | 直近の会話を継続する |
| `claude -r "session"` | 名前または ID でセッションを再開する |

### セッションの再開

**直近の会話を継続：**
```bash
claude -c
```

**名前付きセッションの再開：**
```bash
claude -r "auth-refactor" "finish this PR"
```

**現在のセッションを名前付きにする**（REPL 内）：
```
/rename auth-refactor
```

> **v2.1.354 アップデート：** デスクトップアプリや別のターミナルで開いたままの会話をターミナルで再開すると、Claude Code は通知を表示する。両者は互いの作業を参照できないためである（changelog）。

### セッションのフォークとブランチ

会話のコピーを作るコマンドは 3 つあり、違いは*コピーがどこで動くか*である：

`/subtask <task>` は、会話全体を引き継ぐフォークされたサブエージェントを起動し、自分が作業を続けている間にタスクを進めさせる。`claude agents` に独自の行を持ち、完了すると結果が自分の会話に返る：

```
/subtask Investigate why the auth tests are flaky
```

`/fork [prompt]` は、代わりに会話を新しい**バックグラウンドセッション**にコピーする。コピーはそれまでのすべての内容を持って始まり、独立して動く。この会話には何も返らない：

```
/fork Try the OAuth approach end to end
```

任せるのではなく自分でコピーに切り替えるには、`/branch [name]` を使う。元の会話は保持され、`/resume` で戻れる：

```
/branch try-oauth-instead
```

> **注：** `/fork` と `/subtask` は **v2.1.212** で役割が入れ替わった。その直前の `/fork` は、フォークされたサブエージェントを起動していた（現在は `/subtask` が担う動作）。エージェントビューをオフにすると `/subtask` は利用できず、`/fork` はフォークされたサブエージェントの動作を維持する。

CLI からは、セッションを新しいコピーとして再開できる：
```bash
claude --resume auth-refactor --fork-session "try OAuth instead"
```

### セッションの永続化

セッションは自動保存され、いつでも再開できる：

```bash
# Continue last conversation
claude -c

# Resume specific session by name or ID
claude -r "auth-refactor"

# Resume and fork for experimentation
claude --resume auth-refactor --fork-session "alternative approach"
```

### セッションリキャップ（v2.1.108）

しばらく離れた後にセッションへ戻ると、Claude は何が達成されたかを簡潔に振り返れる。すべてのプランとプロバイダーでデフォルトで有効であり、`/config` の **Session recap** でオフにできる。

**リキャップ動作の制御：**

```bash
/recap                                 # manually trigger a recap
/config                                # toggle auto-recap on/off
```

または環境変数で：
```bash
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=0 claude   # disable recap
CLAUDE_CODE_ENABLE_AWAY_SUMMARY=1 claude   # force enable recap
```

---

## 対話機能

### キーボードショートカット

Claude Code は効率向上のためキーボードショートカットをサポートする。公式ドキュメントの完全リファレンス：

| ショートカット | 説明 |
|----------|-------------|
| `Ctrl+C` | 入力／生成のキャンセル |
| `Ctrl+D` | Claude Code を終了 |
| `Ctrl+G` | 計画を外部エディタで編集 |
| `Ctrl+L` | 画面の再描画（repaint のみ — 2 回押しでの `/clear` は v2.1.238 で廃止） |
| `Ctrl+O` | 詳細出力の切り替え（推論を表示） |
| `Ctrl+R` | 履歴の逆方向検索 |
| `Ctrl+T` | タスクリストビューの切り替え |
| `Ctrl+B` | 実行中タスクをバックグラウンド化 |
| `Esc+Esc` | コード／会話の巻き戻し |
| `Shift+Tab` / `Alt+M` | 権限モードの切り替え |
| `Option+P` / `Alt+P` | モデルの切り替え |
| `Option+T` / `Alt+T` | 拡張思考の切り替え |

**行編集（標準 readline ショートカット）：**

| ショートカット | 動作 |
|----------|--------|
| `Ctrl + A` | 行頭へ移動 |
| `Ctrl + E` | 行末へ移動 |
| `Ctrl + K` | 行末まで切り取り |
| `Ctrl + U` | 行頭まで切り取り |
| `Ctrl + W` | 後方の単語を削除 |
| `Ctrl + Y` | ペースト（ヤンク） |
| `Tab` | 自動補完 |
| `↑ / ↓` | コマンド履歴 |

### キーバインドのカスタマイズ

`/keybindings` を実行するとカスタムキーボードショートカットを作成できる。コマンドは `~/.claude/keybindings.json` を編集用に開く（v2.1.18 以降）。

**設定形式：**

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

バインドを `null` に設定するとデフォルトのショートカットを解除できる。

### 利用可能なコンテキスト

キーバインドは特定の UI コンテキストにスコープされる：

| コンテキスト | 主な動作 |
|---------|-------------|
| **Chat** | `submit`、`cancel`、`cycleMode`、`modelPicker`、`thinkingToggle`、`undo`、`externalEditor`、`stash`、`imagePaste` |
| **Confirmation** | `yes`、`no`、`previous`、`next`、`nextField`、`cycleMode`、`toggleExplanation` |
| **Global** | `interrupt`、`exit`、`toggleTodos`、`toggleTranscript` |
| **Autocomplete** | `accept`、`dismiss`、`next`、`previous` |
| **HistorySearch** | `search`、`previous`、`next` |
| **Settings** | コンテキスト固有の設定ナビゲーション |
| **Tabs** | タブの切り替えと管理 |
| **Help** | ヘルプパネルのナビゲーション |

`Transcript`、`Task`、`ThemePicker`、`Attachments`、`Footer`、`MessageSelector`、`DiffDialog`、`ModelPicker`、`Select` を含め、合計 18 のコンテキストがある。

### コードのサポート

キーバインドはコード（複数キーの組み合わせ）をサポートする：

```
"ctrl+k ctrl+s"   → Two-key sequence: press ctrl+k, then ctrl+s
"ctrl+shift+p"    → Simultaneous modifier keys
```

**キー記法：**
- **修飾キー：** `ctrl`（または `control`）、`alt`（または `opt`、`option`、`meta`）、`shift`、`cmd`（または `command`、`super`、`win`）。`cmd` は `meta` の別名ではなく独立した修飾キーで、Super キーを報告するターミナルでのみ検出される
- **大文字は Shift を含意：** `K` は `shift+k` と等価
- **特殊キー：** `escape`、`enter`、`return`、`tab`、`space`、`backspace`、`delete`、矢印キー

### 予約キーと競合キー

| キー | 状態 | 備考 |
|-----|--------|-------|
| `Ctrl+C` | 予約 | リバインド不可（割り込み） |
| `Ctrl+D` | 予約 | リバインド不可（終了） |
| `Ctrl+B` | ターミナル競合 | tmux のプレフィックスキー |
| `Ctrl+A` | ターミナル競合 | GNU Screen のプレフィックスキー |
| `Ctrl+Z` | ターミナル競合 | プロセスサスペンド |

> **ヒント：** ショートカットが効かない場合、ターミナルエミュレータやマルチプレクサとの競合を確認すること。

### タブ補完

Claude Code はインテリジェントなタブ補完を提供する：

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

### コマンド履歴

過去のコマンドにアクセスする：

```
User: <↑>  # Previous command
User: <↓>  # Next command
User: Ctrl+R  # Search history

(reverse-i-search)`test': run all tests
```

### 複数行入力

複雑なクエリでは、`\` + Enter、Option+Enter（macOS）、Shift+Enter、または Ctrl+J で改行する。`\end` のような終端記号はなく、Enter で送信する：

```bash
User: Long complex prompt \
spanning multiple lines
```

**例：**

```
User: Implement a user authentication system \
with the following requirements: \
- JWT tokens \
- Email verification \
- Password reset \
- 2FA support

Claude: [Processes the multi-line request]
```

### インライン編集

送信前にコマンドを編集できる：

```
User: Deploy to prodcution<Backspace><Backspace>uction

[Edit in-place before sending]
```

### Vim モード

テキスト編集に Vi/Vim キーバインドを有効化する：

**起動：**
- `/config` で有効化（「Editor / Vim mode」を切り替え）するか、`~/.claude/settings.json` に `editorMode: "vim"` を設定する。スタンドアロンの `/vim` スラッシュコマンドは削除された（[issue #43370](https://github.com/anthropics/claude-code/issues/43370) を参照）。Vim モードは設定駆動になった。
- モード切り替え：NORMAL は `Esc`、INSERT は `i/a/o`、VISUAL は `v`、VISUAL-LINE は `V`（v2.1.118 以降）

**ナビゲーションキー：**
- `h` / `l` — 左／右へ移動
- `j` / `k` — 下／上へ移動
- `w` / `b` / `e` — 単語単位で移動
- `0` / `$` — 行頭／行末へ移動
- `gg` / `G` — テキストの先頭／末尾へジャンプ

**テキストオブジェクト：**
- `iw` / `aw` — inner / around 単語
- `i"` / `a"` — inner / around 引用文字列
- `i(` / `a(` — inner / around 括弧

**ビジュアルモード（v2.1.118 以降）：**

| キー | モード | 挙動 |
|-----|------|----------|
| `v` | Visual | 文字単位の選択。視覚的フィードバック付き。モーションキーで拡張する |
| `V` | Visual-line | 行単位の選択。常に行全体を選択する |
| `y` | Yank | 現在のビジュアル選択をコピー |
| `d` / `x` | Delete | 現在のビジュアル選択を削除 |
| `c` | Change | 選択を削除して INSERT モードへ |
| `Esc` | Exit | NORMAL モードへ戻る |

ビジュアル選択は入力フィールド内でハイライトされ、操作確定前にヤンク／削除／変更の対象を正確に確認できる。

### Bash モード

`!` プレフィックスでシェルコマンドを直接実行する：

```bash
! npm test
! git status
! cat src/index.js
```

コンテキストを切り替えずに素早くコマンドを実行したいときに使う。

---

## TUI モード（フルスクリーン）

> **v2.1.110 で新登場**

TUI（Text User Interface）モードは Claude Code をちらつきのない出力でフルスクリーン表示する。tmux や iTerm2 の分割ペインなどのターミナルマルチプレクサに最適である。

### TUI モードの有効化

`/tui` コマンドでレンダラーを切り替えるか、起動前に `CLAUDE_CODE_NO_FLICKER=1` を設定する：

```bash
/tui fullscreen               # switch to fullscreen from within a session
/tui classic                  # switch back to the classic renderer (v2.1.327+; /tui default also works)
CLAUDE_CODE_NO_FLICKER=1 claude  # start directly in fullscreen
```

### 設定

| 設定 | 説明 | デフォルト |
|---------|-------------|---------|
| `autoScrollEnabled` | 最新メッセージへ自動スクロール | `true` |
| `wheelScrollAccelerationEnabled` | マウスホイールを速く回したときにスクロールを加速する。`false` ではホイール 1 ノッチごとに一定の速度になる（v2.1.174+）。[設定リファレンス](https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled)ではデフォルトを `true` としている。一方 changelog v2.1.352 では、Terminal.app、Ghostty、Rex では加速がデフォルトでオフになり、`true` で再びオンにできるとしている | `true`（注を参照） |

`/config` または `settings.json` から自動スクロールを無効化する：

```json
{
  "autoScrollEnabled": false
}
```

### フォーカスビュー

`/focus` コマンドはフォーカスビューを切り替える — 最も関連性の高い出力だけを表示する集中モードである。`Ctrl+O` は通常表示と詳細トランスクリプト表示の切り替えのみを行うようになった（フォーカスビューは `/focus`）。

---

## 音声入力

音声入力は Claude Code でプッシュ・トゥ・トークの音声入力を提供し、タイピングではなくプロンプトを話して入力できるようにする。

### 音声入力の起動

```
/voice
```

### 機能

| 機能 | 説明 |
|---------|-------------|
| **プッシュ・トゥ・トーク** | キーを押している間録音し、離すと送信する |
| **20 言語対応** | 音声テキスト変換が 20 言語をサポート |
| **カスタムキーバインド** | `/keybindings` でプッシュ・トゥ・トークキーを設定 |
| **アカウント要件** | STT 処理に Claude.ai アカウントが必要 |

### 設定

キーバインド設定ファイル（`/keybindings`）でプッシュ・トゥ・トークのキーバインドをカスタマイズする。音声入力は Claude.ai アカウントを使って音声テキスト変換を行う。

---

## チャンネル

チャンネルは Research Preview の機能で、MCP サーバ経由で外部サービスのイベントを実行中の Claude Code セッションにプッシュする。Telegram、Discord、iMessage、任意の Webhook をソースとして利用でき、ポーリングなしで Claude がリアルタイム通知に反応できる。

### チャンネルの購読

```bash
# Subscribe to a channel plugin at startup
claude --channels plugin:telegram@claude-plugins-official

# Subscribe to multiple sources (space-separated)
claude --channels plugin:discord@claude-plugins-official plugin:telegram@claude-plugins-official
```

### サポート対象の連携

| 連携 | 説明 |
|-------------|-------------|
| **Discord** | セッション内で Discord メッセージを受信して応答する |
| **Telegram** | セッション内で Telegram メッセージを受信して応答する |
| **iMessage** | セッション内で iMessage 通知を受信する |
| **Webhooks** | 任意の Webhook ソースからイベントを受信する |

### 設定

起動時に `--channels` フラグでチャンネルを設定する。エンタープライズ展開では、許可するチャンネルプラグインを制御するマネージド設定を使う：

```json
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "discord" },
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

`allowedChannelPlugins` マネージド設定は、組織全体で許可されるチャンネルプラグインを制御する。Anthropic が管理する許可リストを置き換え、`channelsEnabled: true` が必要である。

### 仕組み

1. MCP サーバが外部サービスに接続するチャンネルプラグインとして動作する
2. 受信メッセージとイベントがアクティブな Claude Code セッションへプッシュされる
3. Claude はセッションのコンテキスト内でメッセージを読んで応答できる
4. チャンネルプラグインは Anthropic が管理する許可リスト、または管理者が設定した場合は組織の `allowedChannelPlugins` リストに含まれている必要がある
5. ポーリング不要 — イベントはリアルタイムでプッシュされる

---

## Chrome 連携

Chrome 連携は、Claude Code を Chrome または Microsoft Edge ブラウザに接続し、ライブな Web 自動化とデバッグを行う機能である。これは v2.0.73 以降で利用可能なベータ機能である（Claude in Chrome 拡張機能 v1.0.36 以降が必要）。

### Chrome 連携の有効化

**起動時：**

```bash
claude --chrome      # Enable Chrome connection
claude --no-chrome   # Disable Chrome connection
```

**セッション内：**

```
/chrome
```

「Enabled by default」を選択すると、今後すべてのセッションで Chrome 連携が有効になる。Claude Code はブラウザのログイン状態を共有するため、認証済み Web アプリと対話できる。

### 機能

| 機能 | 説明 |
|------------|-------------|
| **ライブデバッグ** | コンソールログの読み取り、DOM 要素の検査、JavaScript のリアルタイムデバッグ |
| **デザイン検証** | レンダリングされたページとデザインモックアップを比較 |
| **フォーム検証** | フォーム送信、入力検証、エラーハンドリングをテスト |
| **Web アプリのテスト** | 認証済みアプリ（Gmail、Google Docs、Notion など）と対話 |
| **データ抽出** | Web ページのコンテンツをスクレイプして処理 |
| **セッション録画** | ブラウザ操作を GIF ファイルとして録画 |

### サイト単位の権限

Chrome 拡張機能はサイトごとのアクセスを管理する。拡張機能のポップアップから、特定サイトへのアクセスをいつでも許可・取り消しできる。Claude Code は明示的に許可されたサイトとのみ対話する。

### 仕組み

Claude Code は表示されたウィンドウ内でブラウザを操作する — 操作の様子をリアルタイムで観察できる。ブラウザがログインページや CAPTCHA に遭遇すると、Claude は一時停止して手動対応を待つ。

### 既知の制限

- **ブラウザ対応：** Chrome と Edge。Claude Code は Brave、Arc、Vivaldi、Opera など他の Chromium ベースのブラウザにも接続できる
- **WSL：** Windows Subsystem for Linux では利用不可
- **サードパーティプロバイダ：** Bedrock、Vertex、Foundry の API プロバイダでは非対応
- **サービスワーカーのアイドル：** 長時間セッション中に Chrome 拡張機能のサービスワーカーがアイドル状態になることがある

> **ヒント：** Chrome 連携はベータ機能である。今後のリリースでブラウザサポートが拡大する可能性がある。

---

## リモートコントロール

リモートコントロールにより、ローカルで動作中の Claude Code セッションをスマートフォン、タブレット、任意のブラウザから継続できる。ローカルセッションはマシン上で動き続ける — クラウドへ移動するものは何もない。Pro、Max、Ultra、Team、Enterprise プランで利用可能（v2.1.51 以降）。

### リモートコントロールの開始

**CLI から：**

```bash
# Start with default session name
claude remote-control

# Start with a custom name
claude remote-control --name "Auth Refactor"
```

**セッション内から：**

```
/remote-control
/rename Auth Refactor
```

> **セッション名か、最初のメッセージか？** [Remote Control のドキュメント](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session)では、`/remote-control` に引数を渡すと `/remote-control My Project` のようにセッションタイトルが設定され、切断するには `/remote-control` をもう一度実行するとしている。一方 changelog v2.1.347 では、`/remote-control <message>` は Remote Control をオンにしてそのメッセージを Claude に送り、セッション名は `/rename` で付け、`/remote-control off` で Remote Control をオフにするとしている。

**利用可能なフラグ：**

| フラグ | 説明 |
|------|-------------|
| `--name "title"` | 識別しやすいセッションタイトル |
| `--verbose` | 詳細な接続ログを表示 |

> **注意（v2.1.300）：** `claude remote-control` は `--sandbox` と `--no-sandbox` を受け付けなくなった（もともと効果はなく、どちらかを渡すとエラーで終了する）。Remote Control セッションをサンドボックス化するには、設定ファイルで `sandbox.enabled` を設定する。

> **終了ステータスと共有リンク（v2.1.325）：** changelog によると、`claude remote-control` は自ら停止したときにステータス 4 で終了し（単一セッションの実行は引き続き 0 で終了）、登録できないときは 69 で終了するようになったため、サービスマネージャーが再起動できる。Remote Control のドキュメントにはこれらのコードはまだ記載されていない。接続中のセッションに共有リンクがある場合、または Claude Code がその有無を確認できない場合、`/resume` と `/teleport` は別の会話を開くときに Remote Control を切断する。そうしないと、リンクを持つ人にその会話が見えてしまうためだ。新しい会話を接続するには `/remote-control` を実行する。Remote Control のドキュメントは共有リンクのチェックを v2.1.324 としているが、changelog は v2.1.325 に記載している。

> **自動接続は先に確認する（v2.1.339）：** 自分に適用される自動接続のデフォルトがオンの場合、Claude Code はターミナルセッションで Remote Control をオンにする前に確認する。管理者が MDM ポリシーまたは `managed-settings.json` ファイルで `remoteControlAtStartup` を `true` に設定すると、オフを選んだ開発者でも引き続きオンになる。サーバー管理設定だけで設定した場合は、オフを選んだ開発者では自動接続はオフのままで、まだ選んでいない開発者には確認する（Remote Control のドキュメント）。

### セッションへの接続

別デバイスから接続する 3 つの方法：

1. **セッション URL** — セッション開始時にターミナルに出力される。任意のブラウザで開ける
2. **QR コード** — 開始後 `spacebar` を押すとスキャン可能な QR コードが表示される
3. **名前で検索** — claude.ai/code または Claude モバイルアプリ（iOS/Android）でセッションを参照

claude.ai/code では（v2.1.345）、新しいクラウドセッションと Remote Control セッションのほとんどで、実行中のサブエージェントのパネルに専用のメッセージボックスが付く。Remote Control では Claude Code v2.1.339 以降が必要（changelog）。高速モードを利用できるセッションでは、モデルメニューに **Fast mode** スイッチがあり、これにはセッションが v2.1.340 以降で動作している必要がある。サーバーモードやデスクトップアプリでは `/fast on` の代わりにこのスイッチを使うこと。切り替えはすぐに適用されるため、先にコストを確認する（[Remote Control limitations](https://code.claude.com/docs/en/remote-control#limitations)）。

### セキュリティ

- マシン上で **インバウンドポートを開かない**
- **アウトバウンド HTTPS のみ**（TLS 経由）
- **スコープ付き認証情報** — 短命で狭くスコープされた複数のトークン
- **セッション分離** — 各リモートセッションは独立

### リモートコントロール vs Claude Code on the web

| 観点 | リモートコントロール | Claude Code on Web |
|--------|---------------|-------------------|
| **実行場所** | マシン上で動作 | Anthropic クラウド上で動作 |
| **ローカルツール** | ローカル MCP サーバ、ファイル、CLI へのフルアクセス | ローカル依存なし |
| **ユースケース** | 別デバイスからローカル作業を継続 | 任意のブラウザで新規開始 |

### 制限

- 対話型 Claude Code プロセスごとにリモートセッションは 1 つ — サーバーモード（`claude remote-control`）は複数を同時に扱える（`--capacity`、デフォルト 32）
- ホストマシンのターミナルを開いたままにする必要がある
- ネットワーク到達不能時、サーバーモードは約 10 分で終了する。対話型セッションは再試行を続け、ネットワーク復旧時に再接続する

### ユースケース

- デスクから離れた場所からモバイルデバイスやタブレットで Claude Code を操作する
- ローカルツール実行を保ちつつ、より豊かな claude.ai UI を使う
- 完全なローカル開発環境とともに外出先で素早くコードレビュー

### プッシュ通知（v2.1.110）

リモートコントロールがアクティブで、`/config` で「Push when Claude decides」が有効になっている場合、Claude はモバイルプッシュ通知を送信できる — 例えば長時間タスクの完了時や入力が必要なときなど。

有効化方法：
1. リモートコントロールを起動：`/remote-control` または `claude --rc`
2. `/config` を開いて **Push when Claude decides** を有効化

プッシュ通知には Claude サブスクリプションと Claude モバイルアプリが必要である。

---

## Web セッション

Web セッションでは、claude.ai/code 上のブラウザで直接 Claude Code を実行したり、CLI から Web セッションを作成したりできる。

### Web セッションの作成

```bash
# Create a new web session from the CLI
claude --cloud "implement the new API endpoints"   # --remote is a deprecated alias
```

これにより claude.ai 上で Claude Code セッションが開始され、任意のブラウザからアクセスできる。

### Web セッションをローカルで再開

Web で開始したセッションをローカルで継続したい場合：

```bash
# Resume a web session in the local terminal
claude --teleport
```

または対話 REPL 内で：
```
/teleport
```

### ユースケース

- 1 台のマシンで作業を始め、別のマシンで継続する
- セッション URL をチームメンバーと共有する
- 視覚的な diff レビューには Web UI を使い、実行はターミナルに切り替える

---

## デスクトップアプリ

Claude Code デスクトップアプリは、視覚的な diff レビュー、並列セッション、統合コネクタを備えたスタンドアロンアプリケーションである。macOS と Windows で利用可能で、Linux 版はベータ（Pro、Max、Ultra、Team、Enterprise プラン）。

### インストール

[claude.ai](https://claude.ai) からプラットフォームに合わせてダウンロードする：
- **macOS：** ユニバーサルビルド（Apple Silicon と Intel）
- **Windows：** x64 と ARM64 のインストーラを利用可能
- **Linux（ベータ）：** apt でインストールする。[Claude Desktop on Linux](https://code.claude.com/docs/en/desktop-linux) を参照

セットアップ手順は [Desktop Quickstart](https://code.claude.com/docs/en/desktop-quickstart) を参照。

### CLI からの引き渡し

現在の CLI セッションをデスクトップアプリに転送する：

```
/desktop
```

`/desktop` と、シェルからの `claude --desktop` は、macOS、Windows、および WSL 外の Linux で動作する。Claude サブスクリプションでは、`/desktop` はセッションを保存してアプリで開き、CLI を終了する。Claude Console アカウントまたは API キーでは、アプリで何を開くか（セッションのコピーや新しいセッションなど）を尋ねる。この場合、どちらのコマンドにも v2.1.347 以降（フィーチャーフラグの取得が有効な場合は v2.1.339 以降）が必要で、LLM ゲートウェイ経由では利用できない。Arm64 の Windows では v2.1.334+、Linux では v2.1.335+ とグラフィカルデスクトップが必要で、Linux では Docker 内、SSH 経由、バックグラウンドセッションでは利用できない。どちらも、Amazon Bedrock、Google Cloud の Agent Platform、Microsoft Foundry などのサードパーティプロバイダーや、Claude apps gateway セッションでは動作しない（[デスクトップのドキュメント](https://code.claude.com/docs/en/desktop#coming-from-the-cli)）。

### コア機能

| 機能 | 説明 |
|---------|-------------|
| **Diff ビュー** | ファイルごとの視覚的レビューとインラインコメント。Claude はコメントを読んで修正する |
| **アプリプレビュー** | dev サーバを自動起動し、組み込みブラウザでライブ検証 |
| **PR 監視** | GitHub CLI 連携。CI 失敗の自動修正、チェック完了時の自動マージ |
| **並列セッション** | サイドバーで複数セッションを管理。プロンプトボックス下の **Worktree** ボタンをオンにすると、セッションごとに専用の Git ワークツリーを使える（デフォルトはオフ） |
| **スケジュールタスク** | 定期タスク（時次、日次、平日、週次）。アプリが開いている間に実行 |
| **リッチレンダリング** | コード、Markdown、図表のレンダリングとシンタックスハイライト |

### アプリプレビューの設定

`.claude/launch.json` で dev サーバの動作を設定する：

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

### コネクタ

外部サービスを接続してより豊かなコンテキストを得る：

| コネクタ | 機能 |
|-----------|------------|
| **GitHub** | PR 監視、Issue トラッキング、コードレビュー |
| **Slack** | 通知、チャンネルコンテキスト |
| **Linear** | Issue トラッキング、スプリント管理 |
| **Notion** | ドキュメント、ナレッジベースアクセス |
| **Asana** | タスク管理、プロジェクト追跡 |
| **Calendar** | スケジュール認識、ミーティングコンテキスト |

> **注：** コネクタはリモート（クラウド）セッションでは利用不可。

### リモートと SSH セッション

- **リモートセッション：** Anthropic のクラウドインフラで動作。アプリを閉じても継続する。claude.ai/code または Claude モバイルアプリからアクセス可能
- **SSH セッション：** SSH 経由でリモートマシンに接続し、リモートのファイルシステムとツールへのフルアクセスを得る。Claude Code をリモートマシンにインストールする必要がある

### デスクトップでの権限モード

デスクトップアプリは CLI と同じ権限モードをサポートする：

| モード | 挙動 |
|------|----------|
| **Manual**（デフォルト） | すべての編集とコマンドをレビューして承認 |
| **Accept edits** | ファイル編集は自動承認、コマンドは手動承認 |
| **Plan** | 変更前にアプローチをレビュー |
| **Auto** | 通常の確認なしで実行。バックグラウンド分類器が事前にアクションをチェックする |
| **Bypass permissions** | 自動実行（サンドボックス限定、管理者制御） |

### エンタープライズ機能

- **管理コンソール：** 組織のコードタブアクセスと権限設定を制御
- **MDM 展開：** macOS は MDM、Windows は MSIX で展開
- **SSO 統合：** 組織メンバーにシングルサインオンを必須にする
- **マネージド設定：** チーム設定とモデルの可用性を一元管理

---

## タスクリスト

タスクリスト機能はコンテキストコンパクション（コンテキストウィンドウに収めるため会話履歴がトリミングされること）を生き延びる永続的なタスク追跡を提供する。

### タスクリストの切り替え

セッション中に `Ctrl+T` を押すとタスクリストビューを切り替えられる。

### 永続的なタスク

タスクはコンテキストコンパクションをまたいで永続化されるため、長時間の作業項目が会話コンテキストのトリミング時に失われない。複雑で多段階の実装に特に有用である。

### 名前付きタスクディレクトリ

`CLAUDE_CODE_TASK_LIST_ID` 環境変数を使うと、複数セッションで共有される名前付きタスクディレクトリを作成できる：

```bash
export CLAUDE_CODE_TASK_LIST_ID=my-project-sprint-3
```

これにより複数セッションが同じタスクリストを共有でき、チームワークフローや複数セッションプロジェクトに有用である。

---

## プロンプト候補

プロンプト候補は、Git 履歴と現在の会話コンテキストに基づき、グレーアウトされた例示コマンドを表示する。

### 仕組み

- 候補は入力プロンプトの下にグレーアウトされたテキストとして表示される
- `Tab` または `Right arrow` を押すと候補がプロンプト入力欄に入り、`Enter` で送信する
- 入力を始めると候補は消える
- 候補はコンテキストを認識し、Git 履歴と会話状態から導出される
- **VS Code（v2.1.325）：** Claude の応答後、拡張機能のパネルは空のプロンプトボックスに、次のプロンプトの候補をグレーの斜体テキストで表示することがある。`Tab` を押すと編集可能なテキストになるので、それから送信する。受け入れる前に `Enter` を押しても候補は送信されない。各候補は短いバックグラウンドリクエストを使い、プランの使用量上限または API コストに計上される

### プロンプト候補の無効化

```bash
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
```

または、設定ファイルで `promptSuggestionEnabled` を `false` にするか、`/config` で **Prompt suggestions** をオフにする。VS Code では `~/.claude/settings.json` で設定する。新しい会話では候補が表示されなくなり、開いている会話では **Developer: Reload Window** を実行した後に表示されなくなる。`CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` はこの設定より優先されるため、`true` にしている場合は、設定した場所で `false` に変更する。

---

## Git ワークツリー

Git ワークツリーにより、隔離されたワークツリーで Claude Code を起動できる。スタッシュやブランチ切り替えなしに、異なるブランチでの並列作業が可能になる。

### ワークツリーで起動

```bash
# Start Claude Code in an isolated worktree
claude --worktree
# or
claude -w
```

### ワークツリーの保存場所

ワークツリーは以下に作成される：
```
<repo>/.claude/worktrees/<name>
```

### モノレポ向けスパースチェックアウト

`worktree.sparsePaths` 設定でモノレポにスパースチェックアウトを行い、ディスク使用量とクローン時間を削減できる：

```json
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-package", "shared/"]
  }
}
```

`.claude` を含めておくと、各ワークツリーにもリポジトリの `.claude/settings.json` と `.claude/rules/` が入る。

### ワークツリーのツールとフック

| 項目 | 説明 |
|------|-------------|
| `ExitWorktree` | 現在のワークツリーを終了してクリーンアップするツール |
| `WorktreeCreate` | ワークツリー作成時に発火するフックイベント。フックには実際のパスを出力させること。Claude Code はリポジトリルート配下のシンボリックリンクを経由するパスを拒否し、v2.1.325 以降は `EnterWorktree` も同様に拒否する |
| `WorktreeRemove` | ワークツリー削除時に発火するフックイベント |

> **分離されたワークツリーは一部の git コマンドを拒否する（v2.1.325）：** changelog によると、分離されたワークツリーのセッションやエージェントでは `git bisect run`、`git maintenance register|start`、`scalar` のセットアップコマンドが拒否され、引き続き使える操作が案内されるようになった。ワークツリーのドキュメントにはまだ記載されていない。

### 自動クリーンアップ

ワークツリーで変更が行われていない場合、セッション終了時に自動でクリーンアップされる。

### ユースケース

- メインブランチを触らずに機能ブランチで作業する
- 作業ディレクトリに影響を与えずにテストを隔離実行する
- 使い捨て環境で実験的な変更を試す
- モノレポで特定パッケージをスパースチェックアウトして起動を高速化する

---

## サンドボックス

サンドボックスは、Claude Code が実行する Bash コマンドに OS レベルのファイルシステムとネットワーク隔離を提供する。これは権限ルールを補完し、追加のセキュリティレイヤーを提供する。

### サンドボックスの有効化

**スラッシュコマンド**（**Mode** タブで自動許可（auto-allow）または通常の権限（regular permissions）を選択し、このプロジェクトの `.claude/settings.local.json` に選択を保存）**：**
```text
/sandbox
```

**設定ファイル**（全プロジェクト）**：** `~/.claude/settings.json` に `"sandbox": { "enabled": true }` を設定する。

**セッション単位**（設定ファイルに書き込まない）**：**
```bash
claude --settings '{"sandbox": {"enabled": true}}'
```

> `claude --sandbox` / `--no-sandbox` フラグは存在しない。v2.1.300 以降、これらを `claude remote-control` に渡すとエラーで終了する。

> **サンドボックスを有効にしてもプロンプトは省略されなくなった（設定リファレンスでは v2.1.324 以降、changelog では v2.1.325 に記載）：** `sandbox.autoAllowBashIfSandboxed` のデフォルトが `false` になったため、サンドボックス内の Bash コマンドは通常の権限フローを通り、allow ルールと権限モードによって判断される。`/sandbox` の **Mode** タブではこれを通常の権限（regular permissions）モードと呼び、上記の設定ファイルとセッション単位の例はこのモードで始まる。権限プロンプトなしでサンドボックス内のコマンドを実行するには（自動許可モード）、`sandbox` ブロックに `"autoAllowBashIfSandboxed": true` も設定する。例：`claude --settings '{"sandbox": {"enabled": true, "autoAllowBashIfSandboxed": true}}'`。マネージド設定では、優先順位が最も高いマネージドソースの `sandbox` ブロックに追加する。
>
> 自動許可にも制限がある。サンドボックスで実行できないコマンドは通常の権限フローを通る。`deny` ルールと `Bash(git push *)` のような内容を限定した `ask` ルールは引き続き適用される。ただし、単独の `Bash` ask ルールはサンドボックス内のコマンドに対してはスキップされる（プランモードと、v2.1.345 以降はオートモードを除く）。v2.1.345 以降、`Read` または `Edit` の拒否ルールに該当するパスを指定する一部のコマンドは、そのパスが `allowRead` リストにあっても、確認を求められたりブロックされたりすることがある。クリティカルパスを対象とする `rm` や `rmdir` は通常の権限フローを通る。Monitor ツールのコマンドは自動承認されない。そして `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` は自動許可をオフにする。また、`FOO=bar npm test`、`make CC=clang`、`eval "ls"` のような一部のサンドボックス内コマンドも通常の権限フローを通り、allow ルールと権限モードによって判断される。プランモードでは、自動許可によって承認範囲は広がらない。完全な一覧は [Commands auto-allow can still ask about](https://code.claude.com/docs/en/sandbox-reference#commands-auto-allow-can-still-ask-about) を参照。
>
> **自動許可とオートモード（v2.1.345）：** 自動許可はサンドボックスのモードで、オートモードは権限モードである。v2.1.345 以降、自動許可はオートモードではコマンドを承認しない。分類器はサンドボックス内の Bash コマンドも他のコマンドと同様にチェックし、単独の `Bash` ask ルールはすべての Bash コマンドに適用される。オートモードですべてのコマンドについて確認を求められる場合は、そのルールを削除するか、`Bash(git push *)` のような特定のコマンドに絞り込む。それより前のバージョンでは、自動許可が承認したコマンドは分類器を経由しないことがあった（[How permissions interact with sandboxing](https://code.claude.com/docs/en/permissions#how-permissions-interact-with-sandboxing)）。

### 設定項目

| 設定 | 説明 |
|---------|-------------|
| `sandbox.enabled` | サンドボックスを有効化／無効化 |
| `sandbox.failIfUnavailable` | サンドボックスを起動できない場合、サンドボックスなしで実行する代わりに起動を拒否する。ただし Anthropic がホストする環境では、セッションはそれでも起動できる（設定リファレンス）。Claude Code on the web、クラウドスケジュールタスク、Cowork のクラウドセッションは、この設定があっても起動する（v2.1.325）。ホストされたコンテナにはコマンドサンドボックスがないため。このキーがない場合、サンドボックスの起動に失敗すると、Claude Code は Claude が実行しようとしたコマンドを拒否し、`Sandboxing is disabled for the rest of this session` と表示してサンドボックスをオフにし、そのセッションでの Claude の以降のコマンドをサンドボックスなしで実行する（[サンドボックスのトラブルシューティング](https://code.claude.com/docs/en/sandbox-troubleshooting#sandbox-is-enabled-but-failed-to-initialize)）。サンドボックスを再試行するには Claude Code を再起動する |
| `sandbox.autoAllowBashIfSandboxed` | 権限プロンプトなしでサンドボックス内の Bash コマンドを実行する（自動許可モード）。設定リファレンスでは v2.1.324 以降デフォルト `false`（changelog では v2.1.325 に記載）のため、サンドボックス内のコマンドは allow ルールと権限モードを通る。`true` でも確認が出るケースは上記の注記を参照。v2.1.345 以降、オートモードではコマンドを承認しない |
| `sandbox.filesystem.allowWrite` | 書き込みを許可するパス |
| `sandbox.filesystem.allowRead` | 読み取りを許可するパス |
| `sandbox.filesystem.denyRead` | 読み取りを拒否するパス |
| `sandbox.filesystem.ask` | （v2.1.354）サンドボックス内のコマンドが使う前に承認するパス。ブロックされたコマンドのエラーがそのパスを示すと、Claude の応答が終わった後に権限プロンプトが表示される。エントリはパス、またはオブジェクトで指定する。オブジェクトには `path` と、任意で `access: "write"`（書き込みだけをブロックする）、`reason`（プロンプトに表示するテキスト）、`yesLasts: "session"`（承認を以降のセッション用に保存する選択肢をなくす）を含める。`reason` はプロジェクト設定とローカル設定では無視され、`claude -p` はプロンプトを出さずにそのパスをブロックする（[設定リファレンス](https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask)） |
| `sandbox.network.allowedDomains` | Bash 起動プロセスからアクセスを許可するドメイン（`*.` ワイルドカード対応） |
| `sandbox.network.deniedDomains` | `allowedDomains` のワイルドカードで許可されてもブロックするドメイン（v2.1.113 以降） |
| `sandbox.enableWeakerNetworkIsolation` | macOS で弱いネットワーク隔離を有効化 |
| `sandbox.allowManagedExcludedCommandsOnly` | （v2.1.345、マネージド設定）有効にすると、サンドボックスからコマンドを除外できるのは管理者だけになる（changelog による情報で、設定リファレンスにはまだ載っていない） |
| `sandbox.allowNewRepositories` | （v2.1.346+、macOS。ユーザー設定またはマネージド設定）サンドボックス内のコマンドが、作業ディレクトリ内の 2 階層までの新しいフォルダ（`lib` や `vendor/lib` など）に Git リポジトリをクローンまたは作成できるようにする。`.build/lib` のようにドットで始まるパスは引き続きブロックされる。有効にするとサンドボックスが弱まる。デフォルトは `false` で、その場合、作業ディレクトリ内の新しいフォルダへのサンドボックス内での `git clone` は `Operation not permitted` で失敗することがある |

> **サンドボックスを起動できない場合（Linux と WSL、v2.1.341）：** Claude Code はその理由を示すようになった（changelog）。`/status` と入力すると、理由を添えた **Sandbox not running** 行が表示される（v2.1.327+）。サンドボックスに必要なプログラムがない場合、`/sandbox` は **Dependencies** タブだけを表示する。このタブは不足しているプログラムを示し、Ubuntu の AppArmor による bubblewrap の制限も報告できる。それらをインストールするか制限を解除してから、Claude Code を再起動する。

> **v2.1.345 と v2.1.346 でのサンドボックスの変更（changelog）：** macOS と Linux では、サンドボックスは Claude Code 自身のプログラムを読み取り専用に保つ。そのため、プロジェクトで Claude Code または Agent SDK をインストールしている場合は、`npm ci` の実行やそのパッケージの更新をサンドボックスの外で行う（v2.1.346）。また、サンドボックスは `PATH` 上の `@anthropic-ai/sandbox-runtime` も探す。Java ツールがネットワークにアクセスできなくなった場合は、`--prefix ~/.npm-global` を付けてこれを再インストールする（v2.1.345）。

`deniedDomains` が広いワイルドカードを上書きする例（v2.1.113 以降）：

```json
{
  "sandbox": {
    "network": {
      "allowedDomains": ["*.example.com"],
      "deniedDomains": ["evil.example.com"]
    }
  }
}
```

ワイルドカードによって `example.com` 上のすべてが通過するが、`deniedDomains` で個別指定したホストはブロックされる。

### デフォルトで隠される認証情報（v2.1.341）

macOS、Linux、WSL2 では、サンドボックスはサンドボックス内のコマンドから一般的な認証情報の場所をデフォルトで隠すようになった：`~/.ssh`（`known_hosts`、`allowed_signers`、最大 100 個の `*.pub` ファイルを除く）、`~/.aws`、`~/.config/gcloud`、`~/.azure`、`~/.okta`、`~/.vault-token`、Terraform の `~/.terraform.d/credentials.tfrc.json` と `~/.terraformrc`、`~/.gnupg`、そして Claude Code 自身のサインイントークンファイル。npm、GitHub CLI、HTTPS 経由の Git、Docker、Kubernetes の認証情報は読み取り可能なままで、環境変数は対象外。

- このリストはサンドボックス内のコマンドにだけ適用される。Claude の Read ツールとサンドボックス外での再試行は引き続きこれらの場所を読める。Read ツールをブロックするには `Read(~/.aws/**)` のような拒否ルールを追加する。
- `sandbox.filesystem.disabled` でファイルシステムの隔離を無効にした場合、または Linux と WSL2 で `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` を設定した場合、このリストは適用されない。Claude Code をその場所の中で起動した場合や、`filesystem.allowWrite` や `--add-dir` などでその場所への書き込みアクセスを許可した場合も、その場所は読み取り可能になる。Linux と WSL2 では、コマンドの開始後に作成または置き換えられた場所は、そのコマンドから読み取れる。
- Linux では、v2.1.346 以降、サンドボックス内のコマンドが隠された `~/.ssh`、`~/.aws`、`~/.okta` に対して行う書き込みのほとんどはエラーで失敗する。以前は、それらの書き込みは通知なしに失われていた（changelog）。
- サンドボックス内のコマンドに 1 つの場所の読み取りを再び許可するには、その正確なパスをユーザー設定の `sandbox.filesystem.allowRead` に追加する。リスト全体を無効にするには `sandbox.credentials.preset` を `"none"` に設定する（デフォルトは `"standard"`、ユーザー設定または管理設定のみ）。
- Claude Desktop の **Code** タブの一部のセッションでは、`"standard"` でもこれらの場所が読み取り可能なままになる。たとえば v2.1.345 以降、Claude Desktop の `allowedWorkspaceFolders` だけがサンドボックスを有効にしている場合、そこでのサンドボックス内のコマンドは、保存された SSH やクラウドのログイン情報を再び読み取れる（changelog）。どの Desktop セッションでこれらの場所が隠されるかは変わる可能性があるため、`~/.claude/settings.json` で、隠す必要がある場所ごとに `sandbox.credentials.files` に `deny` エントリを追加し、読み取り可能にする必要がある場所はそれぞれ `sandbox.filesystem.allowRead` に追加する（[Hidden credentials in Claude Desktop](https://code.claude.com/docs/en/sandbox-reference#hidden-credentials-in-claude-desktop)）。

### 設定例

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

### 仕組み

- Bash コマンドはファイルシステムアクセスを制限したサンドボックス環境で動作する
- ネットワークアクセスを隔離して意図しない外部接続を防げる
- 多層防御のため権限ルールと併用できる
- サンドボックス内からの `.claude` の設定、スキル、エージェント、コマンド、フックへの書き込みは、起動フォルダと同様に追加ディレクトリでも拒否される（v2.1.325。changelog で追加された内容で、サンドボックスのドキュメントの保護パス一覧にはまだ追加ディレクトリが明記されていない）
- macOS では Seatbelt がサンドボックスプロキシへの接続以外のすべてのネットワーク接続をブロックする。`sandbox.enableWeakerNetworkIsolation` はその隔離を**弱める**設定で、MITM の `httpProxyPort` プロキシ配下の Go 製 CLI などに限って使う

### ユースケース

- 信頼できないコードや生成コードを安全に実行する
- プロジェクト外ファイルへの誤った変更を防ぐ
- 自動化タスク中のネットワークアクセスを制限する

---

## マネージド設定（エンタープライズ）

マネージド設定により、エンタープライズ管理者がプラットフォームネイティブの管理ツールを使って組織全体で Claude Code 設定を展開できる。

### 展開方法

| プラットフォーム | 方法 | 対応バージョン |
|----------|--------|-------|
| macOS | マネージド plist ファイル（MDM） | v2.1.51 以降 |
| Windows | Windows レジストリ | v2.1.51 以降 |
| クロスプラットフォーム | マネージド設定ファイル | v2.1.51 以降 |
| クロスプラットフォーム | マネージドドロップイン（`managed-settings.d/` ディレクトリ） | v2.1.83 以降 |

### マネージドドロップイン

v2.1.83 以降、管理者は複数のマネージド設定ファイルを `managed-settings.d/` ディレクトリに配置できる。ファイルはアルファベット順にマージされ、チーム横断のモジュラー設定が可能になる。このディレクトリはシステムディレクトリ内の `managed-settings.json` の隣に置く（macOS は `/Library/Application Support/ClaudeCode/`、Linux は `/etc/claude-code/`、Windows は `C:\Program Files\ClaudeCode\`）：

```
/etc/claude-code/managed-settings.d/
  00-org-defaults.json
  10-team-policies.json
  20-project-overrides.json
```

### 利用可能なマネージド設定

| 設定 | 説明 |
|---------|-------------|
| `permissions.disableBypassPermissionsMode` | `"disable"` に設定すると、ユーザーによる bypass permissions の有効化を防ぐ |
| `availableModels` | ユーザーが選択可能なモデルを制限する |
| `allowedChannelPlugins` | 許可するチャンネルプラグインを制御する |
| `autoMode.environment` | オートモードの信頼インフラを設定する |
| `wslInheritsWindowsSettings` | Windows/WSL 限定（v2.1.118 以降）：`true` の場合、WSL 内で動作する Claude Code が Windows ホストのマネージド設定を継承し、Registry/MDM で展開された企業ポリシーが Windows シェルと WSL シェルで均一に適用される |
| `permissions.webFetchAllowRulesSkipAsk` | （v2.1.345）他のすべてのサイトについて確認を求めるルールがあっても、許可したサイトは Claude が確認なしで取得する（changelog による情報で、設定リファレンスにはまだ載っていない） |
| カスタムポリシー | 組織固有の権限とツールポリシー |

> **マネージド `sandbox` ブロック内の無効な値（v2.1.283 以降の破壊的変更、v2.1.345 で告知）：** Claude Code はこれらの値を無視しなくなったため、コマンドが制限されたり、起動が止まったりすることがある。`claude doctor` はそうした値のほとんどを一覧表示する（changelog）。チェックはフィールドごとに個別に行われる。引用符で囲んだ `"true"` や `"false"` はその Boolean として扱われ、`/status` が引用符を外すよう求める。それ以外の無効な値のうち、サンドボックスまたはその制限のいずれかをオンにする Boolean（`enabled` など）の値は `true` として扱われ、制限を緩める Boolean（`allowUnsandboxedCommands` など）の値は `false` として扱われる。無効な `failIfUnavailable` は破棄される。`credentials` 以外のリスト（`excludedCommands` など）では、無効なエントリは破棄され、リストの残りは維持される。`network.deniedDomains` またはそのいずれかのエントリが無効な間は、マネージドの `network.allowedDomains` は何も許可しない。`filesystem.denyRead`、`filesystem.denyWrite`、またはそのいずれかのエントリが無効な間は、拒否リストを修正するまで `filesystem.allowRead` と `filesystem.allowWrite` の両方が保留される（[Invalid values inside `sandbox`](https://code.claude.com/docs/en/managed-settings#invalid-values-inside-sandbox)）。

### 例：macOS Plist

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

> **プロファイル内でのキーの配置：** `com.anthropic.claudecode` ドメインでは、`managed-settings.json` と同じトップレベルのキーを使う（[ドキュメント](https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy)）。v2.1.341 以降、Claude Code は `Settings` キーの下にネストされた設定も読み取るが、v2.1.345 以降は、v2.1.341 より前と同様に、そこにある `cleanupPeriodDays` と `desktopSessionCleanupPeriodDays` を再び無視する。この 2 つは `Settings` の外に設定する（changelog）。

---

## 設定とコンフィグ

### 設定ファイルの場所

1. **ユーザー設定：** `~/.claude/settings.json`
2. **プロジェクト設定：** `.claude/settings.json`（チェックインする）
3. **ローカルプロジェクト設定：** `.claude/settings.local.json`（チェックインしない）
4. **マネージド設定：** システムディレクトリ内の `managed-settings.json`（[マネージド設定](#マネージド設定エンタープライズ)を参照）

### 完全な設定例

**コア高度機能の設定**（`.claude/settings.json`）：

```json
{
  "permissions": {
    "defaultMode": "default"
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

フックスクリプトはツール入力を stdin の JSON として受け取る（例：`tool_input.file_path`）。`${file_path}` の置換は存在しない。MCP サーバは設定キーではないため、プロジェクトルートの `.mcp.json` に定義する：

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

**拡張設定例：**

```json
{
  "permissions": {
    "defaultMode": "default",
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

この構成の GitHub MCP サーバは、上記のとおり `.mcp.json` に置く。

### 環境変数

設定を環境変数で上書きする：

```bash
# Model selection
export ANTHROPIC_MODEL=claude-opus-4-7
export ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4-7
export ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-6
export ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-4-5

# API configuration
export ANTHROPIC_API_KEY=sk-ant-...

# Thinking configuration
export MAX_THINKING_TOKENS=16000
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7), max。デフォルトは Opus 5.5 以降で medium、Opus 5 と Opus 4.8 で high (対応モデル: Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 4.6)

# Feature toggles
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1    # Disable auto memory (no auto memory files are created or loaded)
export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true
export CLAUDE_CODE_DISABLE_CRON=1
export CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=true
export CLAUDE_CODE_DISABLE_TERMINAL_TITLE=true
export CLAUDE_CODE_DISABLE_1M_CONTEXT=true
export CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK=true
export CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false
export CLAUDE_CODE_ENABLE_TASKS=0          # Task tools are the default; 0 reverts to the legacy TodoWrite tool
export CLAUDE_CODE_SIMPLE=true              # Set by --bare flag

# MCP configuration
export MAX_MCP_OUTPUT_TOKENS=50000
export ENABLE_TOOL_SEARCH=true

# Prompt caching
export ENABLE_PROMPT_CACHING_1H=1      # Request 1-hour cache TTL for all requests (default: 1h for the main conversation on a subscription, 5 min on API key / cloud providers)

# Task management
export CLAUDE_CODE_TASK_LIST_ID=my-project-tasks

# Agent teams (experimental)
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1

# Subagent and plugin configuration
export CLAUDE_CODE_SUBAGENT_MODEL=sonnet
export CLAUDE_CODE_PLUGIN_SEED_DIR=./my-plugins
export CLAUDE_CODE_NEW_INIT=1

# Subprocess and streaming
# Claude Code が起動するサブプロセス（Bash コマンド、フック、stdio MCP サーバーなど）の環境から認証情報を取り除く
# （変数名または値で判別）。GitHub トークンとプロキシ設定はそのまま残る
export CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1
export CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80
export CLAUDE_STREAM_IDLE_TIMEOUT_MS=600000                 # 10 分。300000 未満の値は 300000 に引き上げられる
export ANTHROPIC_CUSTOM_MODEL_OPTION=my-custom-model
export SLASH_COMMAND_TOOL_CHAR_BUDGET=50000
```

> **v2.1.108：** `ENABLE_PROMPT_CACHING_1H=1` — メイン会話とその他のリクエストに 1 時間のプロンプトキャッシュ TTL を要求する。未設定の場合、メイン会話はプラン使用量内の Claude サブスクリプションでは 1 時間、API キー・使用量クレジット・クラウドプロバイダーでは 5 分となる。`FORCE_PROMPT_CACHING_5M=1` は 5 分を強制する。安定した長時間セッションでキャッシュミスを削減する。

### 設定管理コマンド

```
User: /config
[Opens interactive configuration menu]
```

`/config` コマンドは以下のような設定をトグルする対話メニューを提供する：
- 拡張思考のオン／オフ
- 詳細出力
- 権限モード
- モデル選択

### プロジェクト単位の設定

プロジェクトに `.claude/settings.json` を作成する：

```json
{
  "hooks": {
    "PreToolUse": [{ "matcher": "Bash", "hooks": [{ "type": "command", "command": "npm test && npm run lint" }] }]
  },
  "permissions": {
    "defaultMode": "default"
  }
}
```

プロジェクトの MCP サーバはプロジェクトルートの `.mcp.json` に置く：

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

`PROJECT_DB_URL` には読み取り専用のデータベースユーザーを使う。読み取り専用のセットアップは [MCP → データベースの例](../05-mcp/README.md) を参照のこと。

---

## エージェントチーム

エージェントチームは複数の Claude Code インスタンスがタスクで協業できる実験的機能である。デフォルトでは無効化されている。

### エージェントチームの有効化

環境変数または設定で有効化する：

```bash
# Environment variable
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

または設定 JSON に追加する：

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### エージェントチームの仕組み

- **チームリード** が全体タスクを調整し、サブタスクをチームメイトに委譲する
- **チームメイト** はそれぞれ独自のコンテキストウィンドウを持ち、独立して作業する
- **共有タスクリスト** によりチームメンバー間の自己調整が可能になる
- サブエージェント定義（`.claude/agents/` または `--agents` フラグ）でチームメイトの役割と専門性を定義する

### 表示モード

エージェントチームは `--teammate-mode` フラグで設定する 2 つの表示モードをサポートする：

| モード | 説明 |
|------|-------------|
| `in-process`（デフォルト） | チームメイトが同じターミナルプロセス内で動作する |
| `tmux` | 各チームメイトが専用の分割ペインを持つ（tmux または iTerm2 が必要） |
| `auto` | 最適な表示モードを自動選択する |

```bash
# Use tmux split panes for teammate display
claude --teammate-mode tmux

# Explicitly use in-process mode
claude --teammate-mode in-process
```

### ユースケース

- 異なるチームメイトが異なるモジュールを担当する大規模リファクタリング
- 並列のコードレビューと実装
- コードベース横断的な複数ファイル変更の調整

> **注：** エージェントチームは実験的機能であり、今後のリリースで変更される可能性がある。完全なリファレンスは [code.claude.com/docs/en/agent-teams](https://code.claude.com/docs/en/agent-teams) を参照。

---

## ベストプラクティス

### プランニングモード
- ✅ 複雑な複数ステップタスクに使う
- ✅ 承認前に計画をレビューする
- ✅ 必要に応じて計画を修正する
- ❌ 単純なタスクには使わない

### 拡張思考
- ✅ アーキテクチャ判断に使う
- ✅ 複雑な問題解決に使う
- ✅ 思考プロセスをレビューする
- ❌ 単純なクエリには使わない

### バックグラウンドタスク
- ✅ 長時間実行操作に使う
- ✅ タスクの進捗を監視する
- ✅ タスクの失敗を適切に処理する
- ❌ 同時タスクを多すぎるほど起動しない

### 権限
- ✅ コードレビューには `plan`（読み取り専用）を使う
- ✅ 対話的開発には `default` を使う
- ✅ 自動化ワークフローには `acceptEdits` を使う
- ✅ セーフティガードレール付きの自律作業には `auto` を使う
- ✅ どうしても必要でない限り `bypassPermissions` を使わない

### セッション
- ✅ 異なるタスクには別々のセッションを使う
- ✅ 重要なセッション状態を保存する
- ✅ 古いセッションをクリーンアップする
- ❌ 1 つのセッションに無関係な作業を混在させない

---

## 追加リソース

Claude Code および関連機能の詳細：

- [Official Interactive Mode Documentation](https://code.claude.com/docs/en/interactive-mode)
- [Official Headless Mode Documentation](https://code.claude.com/docs/en/headless)
- [CLI Reference](https://code.claude.com/docs/en/cli-reference)
- [Checkpoints Guide](../08-checkpoints/) — セッション管理と巻き戻し
- [Slash Commands](../01-slash-commands/) — コマンドリファレンス
- [Memory Guide](../02-memory/) — 永続コンテキスト
- [Skills Guide](../03-skills/) — 自律機能
- [Subagents Guide](../04-subagents/) — タスク委譲実行
- [MCP Guide](../05-mcp/) — 外部データアクセス
- [Hooks Guide](../06-hooks/) — イベント駆動自動化
- [Plugins Guide](../07-plugins/) — バンドル拡張
- [Official Scheduled Tasks Documentation](https://code.claude.com/docs/en/scheduled-tasks)
- [Official Chrome Integration Documentation](https://code.claude.com/docs/en/chrome)
- [Official Remote Control Documentation](https://code.claude.com/docs/en/remote-control)
- [Official Keybindings Documentation](https://code.claude.com/docs/en/keybindings)
- [Official Desktop App Documentation](https://code.claude.com/docs/en/desktop)
- [Official Agent Teams Documentation](https://code.claude.com/docs/en/agent-teams)

---

**最終更新：** 2026 年 12 月 26 日
**Claude Code バージョン：** 2.1.358
**情報源：**
- https://code.claude.com/docs/en/desktop#run-a-session-in-its-own-worktree
- https://code.claude.com/docs/en/settings-reference#worktree-sparsepaths
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/auto-mode-classifier-billing
- https://code.claude.com/docs/en/permission-modes
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/settings
- https://www.anthropic.com/news/claude-opus-4-7
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.118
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
- https://code.claude.com/docs/en/prompt-caching
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/managed-settings
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/fullscreen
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
- https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled https://code.claude.com/docs/en/changelog#2-1-352
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/settings-reference#sandbox-filesystem-ask

**互換モデル：** Claude Fable 5.2、Claude Fable 5.1、Claude Fable 5、Claude Opus 5.6、Claude Opus 5.5、Claude Opus 5、Claude Sonnet 5.6、Claude Sonnet 5.5、Claude Sonnet 5、Claude Sonnet 4.6、Claude Opus 4.8、Claude Haiku 5.5、Claude Haiku 4.5
