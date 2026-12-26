<!-- i18n-source: 07-plugins/README.md -->
<!-- i18n-source-sha: c5f1c75 -->
<!-- i18n-date: 2026-04-27 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Claude Code プラグイン

このフォルダには、複数の Claude Code 機能をひとつのインストール可能なパッケージにまとめた、完成度の高いプラグインの例が収録されている。

## 概要

Claude Code プラグインは、カスタマイズ（スラッシュコマンド、サブエージェント、MCP サーバー、フック）を束ねて 1 コマンドでインストールできるバンドル形式である。複数の機能をまとめて配布できる、最も上位の拡張機構と言える。

## プラグインのアーキテクチャ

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

## プラグインの読み込みプロセス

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

## プラグインの種類と配布

| 種別 | スコープ | 共有範囲 | 管理主体 | 例 |
|------|---------|---------|---------|----|
| Official | グローバル | 全ユーザー | Anthropic | PR Review、Security Guidance |
| Community | 公開 | 全ユーザー | コミュニティ | DevOps、Data Science |
| Organization | 社内 | チームメンバー | 企業 | 社内標準・ツール |
| Personal | 個人 | 単一ユーザー | 開発者 | 個別ワークフロー |

## プラグイン定義の構造

プラグインのマニフェストは `.claude-plugin/plugin.json` の JSON 形式で記述する：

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

## プラグイン構造の例

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json       # マニフェスト（name、description、version、author）
├── commands/             # Markdown 形式のスキル
│   ├── task-1.md
│   ├── task-2.md
│   └── workflows/
├── agents/               # カスタムエージェント定義
│   ├── specialist-1.md
│   ├── specialist-2.md
│   └── configs/
├── skills/               # SKILL.md ファイルを伴うエージェントスキル
│   ├── skill-1/
│   │   └── SKILL.md
│   └── skill-2/
│       └── SKILL.md
├── hooks/                # hooks.json のイベントハンドラ
│   └── hooks.json
├── .mcp.json             # MCP サーバーの設定
├── .lsp.json             # コードインテリジェンス用の LSP サーバー設定
├── bin/                  # プラグイン有効化中に Bash ツールの PATH に追加される実行ファイル
├── settings.json         # プラグイン有効化時に適用されるデフォルト設定（有効なのは `agent` キーのみで、そのキーも v2.1.323 から非推奨）
├── themes/               # 任意：Claude Code のカスタムテーマを同梱（v2.1.118 以降）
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

### LSP サーバーの設定

プラグインはリアルタイムなコードインテリジェンス向けに Language Server Protocol（LSP）サポートを含められる。LSP サーバーは作業中の診断、コードナビゲーション、シンボル情報を提供する。

**設定の場所**：
- プラグインのルートディレクトリにある `.lsp.json`
- `plugin.json` 内のインライン `lsp` キー

#### フィールドリファレンス

| フィールド | 必須 | 説明 |
|----------|----|-----|
| `command` | はい | LSP サーバーのバイナリ（PATH 上にある必要あり） |
| `extensionToLanguage` | はい | ファイル拡張子を言語 ID にマップ |
| `args` | いいえ | サーバーへのコマンドライン引数 |
| `transport` | いいえ | 通信方式：`stdio`（デフォルト）または `socket` |
| `env` | いいえ | サーバープロセス用の環境変数 |
| `initializationOptions` | いいえ | LSP 初期化時に送るオプション |
| `settings` | いいえ | サーバーへ渡すワークスペース設定 |
| `workspaceFolder` | いいえ | ワークスペースフォルダのパスを上書き |
| `startupTimeout` | いいえ | サーバー起動を待つ最大時間（ミリ秒） |
| `shutdownTimeout` | いいえ | 正常終了を待つ最大時間（ミリ秒） |
| `restartOnCrash` | いいえ | クラッシュ時に自動再起動するか |
| `maxRestarts` | いいえ | 諦めるまでの再起動回数の上限 |

#### 設定例

**Go（gopls）**：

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

**Python（pyright）**：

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

**TypeScript**：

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

#### 利用可能な LSP プラグイン

公式マーケットプレイスには事前設定された LSP プラグインが含まれる：

| プラグイン | 言語 | サーバーバイナリ | インストールコマンド |
|----------|------|---------------|-----------------|
| `pyright-lsp` | Python | `pyright-langserver` | `pip install pyright` |
| `typescript-lsp` | TypeScript / JavaScript | `typescript-language-server` | `npm install -g typescript-language-server typescript` |
| `rust-analyzer-lsp` | Rust | `rust-analyzer` | `rustup component add rust-analyzer` でインストール |

#### LSP の機能

設定が完了すると、LSP サーバーは以下を提供する：

- **即時診断** — 編集直後にエラーや警告が表示される
- **コードナビゲーション** — 定義へジャンプ、参照や実装を検索
- **ホバー情報** — ホバー時に型シグネチャやドキュメントを表示
- **シンボル一覧** — 現在のファイルやワークスペースのシンボルを閲覧

プラグインの言語サーバーが起動できない場合、`/plugin` の **Errors** タブに失敗とその理由が表示される。さらに v2.1.323 以降、Claude Code はそのサーバー名と確認すべき点を示す警告も表示する。

## プラグインのオプション（v2.1.83 以降）

プラグインはマニフェストの `userConfig` を介してユーザーが設定可能なオプションを宣言できる。`sensitive: true` のフィールドは平文の設定ファイルではなくシステムキーチェーンに保存される：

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

## 永続的なプラグインデータ（`${CLAUDE_PLUGIN_DATA}`）（v2.1.78 以降）

プラグインは `${CLAUDE_PLUGIN_DATA}` 環境変数経由で永続的な状態保存ディレクトリにアクセスできる。このディレクトリはプラグインごとに固有で、セッションをまたいで残るため、キャッシュ・データベース・その他の永続状態の保存先に適している：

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

このディレクトリ（`~/.claude/plugins/data/<id>/`）は最初に参照されたときに作成され、プラグインの更新をまたいで保持される。プラグインがインストールされている最後の場所からアンインストールすると削除される（`--keep-data` を渡した場合を除く）。

### バックグラウンドモニター（v2.1.105）

プラグインは、セッション開始時、またはプラグインのいずれかのスキルが初めて実行されたときに起動するバックグラウンドモニターを登録できる。`plugin.json` の `experimental.monitors`（または `monitors/monitors.json`）で宣言する：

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

`name`・`command`・`description` は必須。`when` が受け付ける値：
- `"always"`（デフォルト）— セッション開始時とプラグインのリロード時に起動
- `"on-skill-invoke:<skill>"` — そのスキルが初めて実行されたときに起動

未知のキーはエラーとなり、プラグインは読み込まれない。トップレベルの `monitors` キーも引き続き読み込まれるが、`claude plugin validate` が警告を出す。

モニターは内部的に Monitor ツールを利用しており、stdout の各行を Claude が反応できるイベントとしてストリーミングする。

## 設定によるインラインプラグイン（`source: 'settings'`）（v2.1.80 以降）

プラグインは、`source: 'settings'` フィールドを使って設定ファイル中にマーケットプレイスエントリとしてインラインで定義できる。これにより、別個のリポジトリやマーケットプレイスを用意せずにプラグイン定義を直接埋め込める。`extraKnownMarketplaces.<name>.source` の下に宣言し、`name` はマーケットプレイスのキーと一致させる。含めるプラグインは GitHub や npm などの外部ソースを参照する必要がある（相対パスは拒否される）：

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

## プラグインの設定

プラグインはデフォルト設定を提供するために `settings.json` を同梱できる。有効なのは `agent` キーのみで、それ以外のキーは破棄される。v2.1.323 で `subagentStatusLine` 設定は削除されたため、サブエージェントの行は常にデフォルトの表示になり、このキーがまだ残っている設定ファイルも従来どおり読み込まれる。`agent` にはプラグイン内のエージェント名を指定し、そのエージェントをメインスレッドとして実行する。v2.1.323 以降このキーは非推奨で、引き続き適用されるが、Claude Code は起動時、`claude plugin list`、`claude plugin validate` で警告を出す：

```json
{
  "agent": "specialist-1"
}
```

`settings.json` を含むプラグインをインストールすると、そのデフォルト値が適用される。ユーザーは自身のプロジェクト設定やユーザー設定で上書きできる。

## スタンドアロン vs プラグイン方式

| 方式 | コマンド名 | 設定 | 向いているケース |
|------|----------|----|-------------|
| **スタンドアロン** | `/hello` | CLAUDE.md で手動セットアップ | 個人用、プロジェクト固有 |
| **プラグイン** | `/plugin-name:hello` | plugin.json で自動化 | 共有・配布・チーム利用 |

個人で素早く使うワークフローには **スタンドアロンのスラッシュコマンド** を、複数機能をまとめてチームで共有したり配布したい場合は **プラグイン** を使う。

## 実用例

### 例 1：PR Review プラグイン

**ファイル：** `.claude-plugin/plugin.json`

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

**ファイル：** `commands/review-pr.md`

このファイルは `/pr-review:review-pr` になる：プラグインの `name` とファイル名の組み合わせである。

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

**ファイル：** `agents/security-reviewer.md`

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

**ファイル：** `hooks/hooks.json`

ユーザーがプラグインのコマンドのいずれかを入力したときに `hooks/pre-review.js` を実行する。このスクリプトは git リポジトリの外ではコマンドをブロックする（終了コード 2）。matcher は `command_name` と照合される。プラグインコマンドの場合、Claude Code 2.1.322 ではこれが `pr-review:review-pr` だった。プレフィックスなしの `review-pr` 形式も受け付ける。`args`（exec 形式）はスクリプトのパスを 1 つの引数として渡すため、クォートは不要である：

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

**ファイル：** `.mcp.json`

GitHub 公式の MCP サーバーを読み取り専用で宣言し、トークンは `GITHUB_TOKEN` から取得する。イメージは [v2.1.0 リリース](https://github.com/github/github-mcp-server/releases/tag/v2.1.0) のタグに固定されているため、変わるのはタグを書き換えたときか、公開元がタグを再 push したときだけである。digest で固定するとより厳密になる：`:v2.1.0` を `@sha256:f6056fc10bfffcc8c81a6417a2e9ca12808647e8dd6049642a4feaadee0e0f8a`（2026-11-12 時点の v2.1.0 の digest）に置き換える。このファイルはタグで固定している：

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

**インストール：**

```bash
claude plugin validate ./07-plugins/pr-review
claude --plugin-dir ./07-plugins/pr-review

# Loads:
# ✅ 3 slash commands: /pr-review:review-pr, /pr-review:check-security, /pr-review:check-tests
# ✅ 3 subagents
# ✅ 1 MCP server: plugin:pr-review:github
# ✅ 1 hook: UserPromptExpansion → pre-review.js
```

### 例 2：DevOps プラグイン

**構成要素：**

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

`hooks/hooks.json` は各 Bash 呼び出しの前に `pre-deploy.js` を、後に `post-deploy.js` を実行する。スクリプトはフックの JSON 入力からコマンドを読み取り、`kubectl apply` や `deploy.sh` などのデプロイ系コマンドにのみ反応する。`kubectl` がクラスタに到達できない場合、`pre-deploy.js` は終了コード 2 で終了してデプロイをブロックする。このプラグインには MCP サーバーがない。フックとスクリプトは `kubectl` を直接呼び出す。

### 例 3：Documentation プラグイン

**同梱コンポーネント：**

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

## プラグインマーケットプレイス

Anthropic が運営する公式プラグインディレクトリは `anthropics/claude-plugins-official` である。エンタープライズ管理者は社内配布用にプライベートのプラグインマーケットプレイスを作ることもできる。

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

### マーケットプレイスの設定

エンタープライズや上級ユーザーは、設定を通じてマーケットプレイスの挙動を制御できる：

| 設定 | 説明 |
|-----|-----|
| `extraKnownMarketplaces` | デフォルト以外のマーケットプレイスソースを追加 |
| `strictKnownMarketplaces` | ユーザーが追加できるマーケットプレイスを制限（管理者専用） |
| `blockedMarketplaces` | 管理者が管理するマーケットプレイスのブロックリスト（v2.1.119 以降は `hostPattern` / `pathPattern` の正規表現フィールドをサポート） |
| `enabledPlugins`（`false` に設定） | 特定のプラグインをブロック：managed settings で `"enabledPlugins": { "<plugin>@<marketplace>": false }` とすると、すべてのスコープでインストールがブロックされ、マーケットプレイスにも表示されない |

> **より分かりやすいエイリアス（v2.1.232）**：`additionalMarketplaces` は `extraKnownMarketplaces` の、`allowedMarketplaces` は `strictKnownMarketplaces` のエイリアスとして受け付けられる。公式の settings リファレンスの [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases) に両方とも記載されている。古いバージョンはエイリアスを無視するため、正式なキーをそのまま使い続けて問題ない。

> **オーナーのワイルドカード（v2.1.223 以降）**：`"owner/*"` エントリは、ある GitHub オーナー配下のすべてのマーケットプレイスリポジトリを許可またはブロックする。**`strictKnownMarketplaces` と `blockedMarketplaces` でのみ受け付けられる。** `extraKnownMarketplaces` や `/plugin marketplace add` を含め、`github` ソースが登場する他の箇所では、`repo` の値は単一のリポジトリを指定しなければならない。

> **適用範囲**（v2.1.117 以降）：`blockedMarketplaces` と `strictKnownMarketplaces` は最初の追加時だけでなく、インストール・更新・リフレッシュ・自動更新といったあらゆるプラグインのライフサイクルイベントで適用される。`strictKnownMarketplaces` は管理者専用。

`blockedMarketplaces` でホスト / パス正規表現を使う例（v2.1.119）：

```json
{
  "blockedMarketplaces": [
    { "source": "hostPattern", "hostPattern": "^evil\\.example\\.com$" },
    { "source": "pathPattern", "pathPattern": "^/marketplaces/.*" }
  ]
}
```

### マーケットプレイスの追加機能

- **デフォルトの git タイムアウト**：大規模なプラグインリポジトリ向けに 30 秒から 120 秒へ拡大
- **カスタム npm レジストリ**：依存関係解決にカスタム npm レジストリ URL を指定可能
- **バージョンピン留め**：再現可能な環境のためにプラグインを特定バージョンに固定

### マーケットプレイス定義のスキーマ

プラグインマーケットプレイスは `.claude-plugin/marketplace.json` で定義する：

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

| フィールド | 必須 | 説明 |
|----------|----|-----|
| `name` | はい | kebab-case のマーケットプレイス名 |
| `owner` | はい | マーケットプレイスを保守する組織またはユーザー：必須の `name` を持つオブジェクト（`email`、`url` は任意） |
| `plugins` | はい | プラグインエントリの配列 |
| `plugins[].name` | はい | プラグイン名（kebab-case） |
| `plugins[].source` | はい | プラグインソース（パス文字列または source オブジェクト） |
| `plugins[].description` | いいえ | プラグインの簡単な説明 |
| `plugins[].version` | いいえ | セマンティックバージョン文字列 |
| `plugins[].author` | いいえ | プラグイン作者：必須の `name` を持つオブジェクト（`email`、`url` は任意） |

### プラグインソースの種類

プラグインは複数のソースから取得できる：

| ソース | 構文 | 例 |
|-------|----|----|
| **相対パス** | パス文字列 | `"./plugins/my-plugin"` |
| **GitHub** | `{ "source": "github", "repo": "owner/repo" }` | `{ "source": "github", "repo": "acme/lint-plugin", "ref": "v1.0" }` |
| **Git URL** | `{ "source": "url", "url": "..." }` | `{ "source": "url", "url": "https://git.internal/plugin.git" }` |
| **Git サブディレクトリ** | `{ "source": "git-subdir", "url": "...", "path": "..." }` | `{ "source": "git-subdir", "url": "https://github.com/org/monorepo.git", "path": "packages/plugin" }` |
| **npm** | `{ "source": "npm", "package": "..." }` | `{ "source": "npm", "package": "@acme/claude-plugin", "version": "^2.0" }` |

GitHub および git ソースは、バージョンピン留め用に任意の `ref`（ブランチ / タグ）と `sha`（コミットハッシュ）フィールドをサポートする。v2.1.354 以降、**npm** ソースには npm 7 以降が必要である。`npm` のラッパーは `NODE_OPTIONS` を引き渡し、同じフォルダで動作し続ける必要がある（changelog）。

**マーケットプレイス**のソース（`github` または `git`。`extraKnownMarketplaces` 内、またはマーケットプレイス追加時の `owner/repo@ref` として指定）も `ref` を受け付ける：ブランチ、タグ、またはブランチかタグ上にあるコミットの完全な小文字の SHA。SHA によるピン留めは、マーケットプレイスリファレンスによれば v2.1.324 以降が必要で（changelog では v2.1.325 に記載）、`claude-plugins-official` のような予約済みマーケットプレイス名では拒否される。それより前のバージョンのクライアントはこのピン留めをクローンできないため、この方法でピン留めしたマーケットプレイスはそこでは読み込まれなくなる。

### 配布方法

**GitHub（推奨）**：
```bash
# Users add your marketplace
/plugin marketplace add owner/repo-name
```

**その他の git サービス**（完全な URL が必要）：
```bash
/plugin marketplace add https://gitlab.com/org/marketplace-repo.git
```

**プライベートリポジトリ**：git の credential helper や環境変数のトークン経由でサポートされる。ユーザーは対象リポジトリへの読み取り権限を持っている必要がある。

**Anthropic のディレクトリへの提出**：開発者ポータル [claude.ai/directory/manage](https://claude.ai/directory/manage) から Anthropic のディレクトリにプラグインを提出して広く配布できる。Anthropic の公式マーケットプレイス `claude-plugins-official` はディレクトリポータル経由の提出を受け付けていない。

### マーケットプレイスの管理

```bash
# Marketplace CLI commands
claude plugin marketplace add <source>       # Add marketplace (GitHub, URL, local)
claude plugin marketplace update [name]      # Refresh catalog index
claude plugin marketplace remove <name>      # Remove marketplace
claude plugin marketplace list               # List configured marketplaces
```

> **重要**：`marketplace update` はプラグインカタログ（インストール可能な一覧）を更新するだけで、インストール済みプラグインは更新しない。インストール済みプラグインを更新するには `plugin update <name>` を使う。

### Strict モード

マーケットプレイス定義とローカルの `plugin.json` の関係を制御する：

| 設定 | 動作 |
|-----|-----|
| `strict: true`（デフォルト） | ローカルの `plugin.json` が正で、マーケットプレイスのエントリは補足扱い |
| `strict: false` | マーケットプレイスのエントリがプラグイン定義の全てとなる |

`strictKnownMarketplaces` による **組織の制限**：

| 値 | 効果 |
|----|----|
| 未設定 | 制限なし — ユーザーは任意のマーケットプレイスを追加可能 |
| 空配列 `[]` | ロックダウン — マーケットプレイスを追加不可 |
| ソースオブジェクトの配列 | 許可リスト — 一致するマーケットプレイスのみ追加可能 |

```json
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "my-org/*" },
    { "source": "github", "repo": "trusted-vendor/*" }
  ]
}
```

> **警告**：`strictKnownMarketplaces` を使った strict モードでは、ユーザーは許可リストにあるマーケットプレイスからしかプラグインをインストールできない。プラグイン配布を制御したいエンタープライズ環境で有用。

## プラグインのインストールとライフサイクル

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

## プラグインの機能比較

| 機能 | スラッシュコマンド | スキル | サブエージェント | プラグイン |
|------|--------------|------|-------------|---------|
| **インストール** | 手動コピー | 手動コピー | 手動設定 | 1 コマンド |
| **セットアップ時間** | 5 分 | 10 分 | 15 分 | 2 分 |
| **バンドル** | 単一ファイル | 単一ファイル | 単一ファイル | 複数 |
| **バージョン管理** | 手動 | 手動 | 手動 | 自動 |
| **チーム共有** | ファイルコピー | ファイルコピー | ファイルコピー | インストール ID |
| **更新** | 手動 | 手動 | 手動 | 自動取得 |
| **依存関係** | なし | なし | なし | 含めることが可能 |
| **マーケットプレイス** | なし | なし | なし | あり |
| **配布** | リポジトリ | リポジトリ | リポジトリ | マーケットプレイス |

## プラグイン CLI コマンド

すべてのプラグイン操作は CLI コマンドとして利用できる：

```bash
claude plugin install <name>@<marketplace>   # Install from a marketplace
claude plugin uninstall <name>               # Remove a plugin
claude plugin update <name>                  # Update installed plugin to latest version
claude plugin list                           # List installed plugins
claude plugin enable <name>                  # Enable a disabled plugin
claude plugin disable <name>                 # Disable a plugin
claude plugin validate <path>                # Validate the plugin structure at <path>
claude plugin tag [path]                     # Create a {name}--v{version} release git tag (v2.1.118+)
```

例：`claude plugin tag ./my-plugin` は引数にバージョン文字列ではなく**パス**を取る。`plugin.json` から導出した `{name}--v{version}` の git タグを作成し、その際 `plugin.json` と（存在すれば）マーケットプレイスのエントリが一致しているか検証する。配布用にプラグインをリリースする際の推奨手順である。

### git アドレスから直接インストールする（v2.1.337 以降）

ターミナルセッションでは、`/plugin install` はリポジトリのアドレスも受け付ける：GitHub の `owner/repo`、ユーザー名を含まない `https://` のクローン URL、または `git@` アドレス。Claude Code は確認ステップなしでインストールするため、先にリポジトリをクローンしてプラグインのソースを読むこと。

```text
/plugin install your-org/deploy-helper
```

リポジトリにプラグインが 1 つだけの場合、Claude Code はそれをユーザースコープにインストールし、`/reload-plugins` を実行する。複数のプラグインがある場合はその名前が表示されるので、`/plugin install <plugin>@<marketplace>` で 1 つをインストールする。

v2.1.339 以降、`/plugin install <plugin>@<marketplace>` と入力するか、コマンドの候補リストからプラグインを選んだ場合も、確認ステップなしでユーザースコープにインストールされる。

## インストール方法

### マーケットプレイスから
```bash
/plugin install plugin-name
# or from CLI:
claude plugin install plugin-name@marketplace-name
```

**すぐに反映されるか？** **v2.1.221** 以降はたいてい反映される。インストール要約の最終行を確認する：

| インストール要約の表示 | 意味 |
|---|---|
| `Plugin is now active.` | Claude Code がインストールの一環としてプラグインを有効化した。追加の操作は不要。 |
| `Run /reload-plugins to activate.` | インストールは済んだがまだ有効ではない。有効化するとプロンプトキャッシュが無効になるため、または有効化の試行が失敗したため。 |

v2.1.221 より前は、`/reload-plugins` を実行するか再起動するまで、どのインストールも現在のセッションには反映されなかった。

シェルからインストールしたプラグインについて、[プラグインのインストールのドキュメント](https://code.claude.com/docs/en/plugins/install#install-from-your-shell)では新しいセッションを開始するか、すでに開いているセッションで `/reload-plugins` を実行するよう案内している。一方 changelog v2.1.339 では、開いているセッションが `/reload-plugins` を求めたり待ったりせず、新たにインストールされたプラグインを自動で読み込むようになったとしている。

### 有効化 / 無効化（スコープは自動検出）
```bash
/plugin enable plugin-name
/plugin disable plugin-name
```

### ローカルプラグイン（開発用）
```bash
# CLI flag for local testing (repeatable for multiple plugins)
claude --plugin-dir ./path/to/plugin
claude --plugin-dir ./plugin-a --plugin-dir ./plugin-b
```

### Git リポジトリから
```bash
/plugin marketplace add username/repo                    # GitHub リポジトリをマーケットプレイスとして追加
/plugin install plugin-name@marketplace-name             # 次にそこからプラグインをインストール
/plugin install plugin-name --marketplace username/repo  # または 1 ステップで両方を実行（v2.1.275+）
```

## 自動更新

Claude Code は起動時にマーケットプレイスとそこにインストール済みのプラグインを自動更新できる。

| マーケットプレイス種別 | 自動更新のデフォルト | 切り替え方法 |
|----------------|---------------|----------|
| Official（`claude-plugins-official`） | ✅ 有効 | `/plugin` → Marketplaces → 選択 |
| サードパーティ / ローカル | ❌ 無効 | 同じ UI パス |

自動更新が走ると、Claude Code は次の処理を行う：
1. マーケットプレイスのカタログを更新
2. インストール済みプラグインを最新バージョンへ更新
3. プラグインごとに結果を報告する：更新の一環として有効化された場合は `Plugin is now active.`、そうでない場合は `Run /reload-plugins to activate.`

### 環境変数

| 変数 | 効果 |
|-----|----|
| `DISABLE_AUTOUPDATER=1` | すべての自動更新（Claude Code + プラグイン）を無効化 |
| `DISABLE_AUTOUPDATER=1` + `FORCE_AUTOUPDATE_PLUGINS=1` | プラグインの自動更新は維持し、Claude Code 自体の更新を無効化 |

```bash
# Disable all auto-updates
export DISABLE_AUTOUPDATER=1

# Keep plugin auto-updates only
export DISABLE_AUTOUPDATER=1
export FORCE_AUTOUPDATE_PLUGINS=1
```

## プラグインを作るべきとき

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

### プラグインのユースケース

| ユースケース | 推奨 | 理由 |
|----------|----|----|
| **チームのオンボーディング** | ✅ プラグインを使う | 即時セットアップで設定がすべて整う |
| **フレームワークのセットアップ** | ✅ プラグインを使う | フレームワーク固有のコマンドをまとめられる |
| **エンタープライズ標準** | ✅ プラグインを使う | 一元配布とバージョン管理 |
| **小さなタスクの自動化** | ❌ コマンドを使う | プラグインは過剰 |
| **単一ドメインの専門知識** | ❌ スキルを使う | プラグインは重すぎる、スキルで十分 |
| **特殊な解析** | ❌ サブエージェントを使う | 手動作成またはスキルで対応 |
| **ライブデータへのアクセス** | ❌ MCP を使う | 単独で使い、バンドルしない |

## プラグインのテスト

公開前に、`--plugin-dir` CLI フラグ（複数指定可能）を使ってプラグインをローカルでテストする：

```bash
claude --plugin-dir ./my-plugin
claude --plugin-dir ./my-plugin --plugin-dir ./another-plugin
```

これによりプラグインを読み込んだ状態で Claude Code が起動し、次を確認できる：
- すべてのスラッシュコマンドが利用可能であること
- サブエージェントとエージェントが正しく機能すること
- MCP サーバーが正常に接続されること
- フックが実行されること
- LSP サーバーの設定
- 設定エラーがないこと

## ホットリロード

プラグインは開発中のホットリロードをサポートする。プラグインのファイルを修正すると Claude Code が変更を自動検出する。次のコマンドでも強制的にリロードできる：

```bash
/reload-plugins
```

これにより、セッションを再起動せずに、すべてのプラグインのマニフェスト・コマンド・エージェント・スキル・フック・MCP / LSP 設定が再読み込みされる。

## プラグイン向けの管理対象設定

管理者は管理対象設定を使って組織全体のプラグイン挙動を制御できる：

| 設定 | 説明 |
|-----|-----|
| `enabledPlugins` | デフォルトで有効化するプラグインの許可リスト |
| `enabledPlugins`（`false` に設定） | 特定のプラグインをブロック：managed settings で `"enabledPlugins": { "<plugin>@<marketplace>": false }` とすると、すべてのスコープでインストールがブロックされ、マーケットプレイスにも表示されない |
| `extraKnownMarketplaces` | デフォルト以外のマーケットプレイスソースを追加 |
| `strictKnownMarketplaces` | ユーザーが追加できるマーケットプレイスを制限（管理者専用、v2.1.117 以降はあらゆるプラグインのライフサイクルイベントで適用） |
| `blockedMarketplaces` | マーケットプレイスのブロックリスト（v2.1.117 以降はあらゆるライフサイクルイベントで適用、v2.1.119 以降は `hostPattern` / `pathPattern` の正規表現フィールドをサポート） |
| `allowedChannelPlugins` | セッションにメッセージをプッシュできる [channel](https://code.claude.com/docs/en/channels) プラグインの許可リスト（各エントリは `marketplace` と `plugin` を指定） |

> **より分かりやすいエイリアス（v2.1.232）**：`additionalMarketplaces` は `extraKnownMarketplaces` の、`allowedMarketplaces` は `strictKnownMarketplaces` のエイリアスとして受け付けられる。公式の settings リファレンスの [Marketplace key aliases](https://code.claude.com/docs/en/settings-reference#marketplace-key-aliases) に両方とも記載されている。古いバージョンはエイリアスを無視するため、正式なキーをそのまま使い続けて問題ない。

> **オーナーのワイルドカード（v2.1.223 以降）**：`"owner/*"` エントリは、ある GitHub オーナー配下のすべてのマーケットプレイスリポジトリを許可またはブロックする。**`strictKnownMarketplaces` と `blockedMarketplaces` でのみ受け付けられる。** `extraKnownMarketplaces` や `/plugin marketplace add` を含め、`github` ソースが登場する他の箇所では、`repo` の値は単一のリポジトリを指定しなければならない。

> **組織のプラグインと `pluginDigests`**：管理対象設定が宣言・有効化し、`prependPlugins` または `appendPlugins` に列挙したリモートマーケットプレイスのプラグインは、組織のプラグインとして扱われるようになった。mods の管理者向けドキュメントはこれを v2.1.324 以降としているが、changelog は v2.1.325 に記載している。`pluginDigests` は v2.1.325 以降非推奨となり無視される。これは changelog が追加したもので、ドキュメントにはまだ記載がない。

これらの設定は管理対象設定ファイルで組織レベルに適用でき、ユーザーレベルの設定より優先される。

## プラグインのセキュリティ

プラグインのサブエージェントは以下のフロントマターキーを **無視する**（エージェント自体は読み込まれるが、これらのキーは効果を持たない）：

- `hooks` — サブエージェントはイベントハンドラを登録できない
- `mcpServers` — サブエージェントは MCP サーバーを設定できない
- `permissionMode` — サブエージェントは権限モデルを上書きできない
- `initialPrompt` — プラグインエージェントは最初のプロンプトを自動送信できない

エージェントファイル単体ではフックや MCP サーバーを追加できないため、それらはプラグインレベルのフックおよび MCP サーバーとして同梱する。

## プラグインの公開

**公開手順：**

1. すべてのコンポーネントを含むプラグイン構造を作成
2. `.claude-plugin/plugin.json` マニフェストを記述
3. ドキュメント用の `README.md` を作成
4. `claude --plugin-dir ./my-plugin` でローカルテスト
5. `claude plugin tag ./my-plugin`（v2.1.118 以降）でリリースタグを作成 — プラグインの**パス**を渡すと、`plugin.json` から導出した `{name}--v{version}` の git タグを作成
6. プラグインマーケットプレイスへ提出
7. レビューと承認を受ける
8. マーケットプレイスで公開
9. ユーザーが 1 コマンドでインストール可能になる

**提出例：**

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

## プラグイン vs 手動設定

**手動セットアップ（2 時間以上）：**
- スラッシュコマンドを 1 つずつインストール
- サブエージェントを個別に作成
- MCP を別々に設定
- フックを手動で設定
- すべてをドキュメント化
- チームに共有（正しく設定してくれることを祈る）

**プラグインを使う場合（2 分）：**
```bash
claude --plugin-dir ./07-plugins/pr-review
# ✅ Everything installed and configured
# ✅ Ready to use immediately
# ✅ Team can reproduce exact setup
```

## ベストプラクティス

### Do（推奨）✅
- 明快で説明的なプラグイン名を使う
- 包括的な README を含める
- セマンティックバージョニングで適切にバージョン管理する
- すべてのコンポーネントを通しでテストする
- 必要要件を明確にドキュメント化する
- 使用例を提供する
- エラーハンドリングを含める
- 検索性を高めるタグを付ける
- 後方互換性を維持する
- プラグインを焦点を絞った一貫性ある内容に保つ
- 包括的なテストを含める
- すべての依存関係をドキュメント化する

### Don't（避ける）❌
- 関連のない機能を混ぜない
- 認証情報をハードコードしない
- テストを省略しない
- ドキュメントを忘れない
- 重複したプラグインを作らない
- バージョン管理を軽視しない
- コンポーネント間の依存を複雑にしすぎない
- エラーを優雅に処理することを忘れない

## インストール手順

### マーケットプレイスからインストール

1. **利用可能なプラグインを閲覧**（**Discover** タブにマーケットプレイスのプラグインが一覧表示される。`/plugin list` はインストール済みのプラグインのみ表示）：
   ```bash
   /plugin
   ```

2. **プラグインの詳細を表示：** **Discover** タブでプラグインを選択すると詳細が開く。（`claude plugin details plugin-name` はプラグインが読み込まれている場合のみ動作する：インストール済み、または `--plugin-dir` で指定）

3. **プラグインをインストール：**
   ```bash
   /plugin install plugin-name
   ```

### ローカルパスからインストール

```bash
# /plugin install には name@marketplace が必要。パスを渡すと "marketplace not found" になる
claude --plugin-dir ./path/to/plugin-directory
```

### GitHub からインストール

```bash
/plugin marketplace add username/repo                    # GitHub リポジトリをマーケットプレイスとして追加
/plugin install plugin-name@marketplace-name             # 次にそこからプラグインをインストール
/plugin install plugin-name --marketplace username/repo  # または 1 ステップで両方を実行（v2.1.275+）
```

### インストール済みプラグインの一覧

```bash
/plugin list             # インストール済みの全プラグイン
/plugin list --enabled   # 有効なプラグインのみ
/plugin list --disabled  # 無効なプラグインのみ
```

### プラグインの更新

更新には CLI 形式を使う。これは [`plugin update`](https://code.claude.com/docs/en/plugins/cli-reference#plugin-update) として文書化されている形式であり、更新がある場合に Claude Code 自身が案内する形式でもある：

```bash
claude plugin update plugin-name
```

### プラグインの無効化 / 有効化

```bash
# Temporarily disable
/plugin disable plugin-name

# Re-enable
/plugin enable plugin-name
```

### プラグインのアンインストール

```bash
/plugin uninstall plugin-name
```

## 関連概念

以下の Claude Code 機能はプラグインと組み合わせて動作する：

- **[スラッシュコマンド](../01-slash-commands/)** — プラグインに含まれる個々のコマンド
- **[メモリ](../02-memory/)** — プラグイン用の永続コンテキスト
- **[スキル](../03-skills/)** — プラグインに包めるドメイン専門知識
- **[サブエージェント](../04-subagents/)** — プラグインのコンポーネントとして含まれる専門エージェント
- **[MCP サーバー](../05-mcp/)** — プラグインに同梱される Model Context Protocol 連携
- **[フック](../06-hooks/)** — プラグインのワークフローを起動するイベントハンドラ

## 完全なワークフロー例

### PR Review プラグインの全ワークフロー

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

## トラブルシューティング

### プラグインがインストールできない
- Claude Code のバージョン互換性を確認：`claude --version`
- JSON バリデーターで `plugin.json` の構文を検証
- インターネット接続を確認（リモートプラグインの場合）
- 権限を確認：`ls -la plugin/`

### コンポーネントが読み込まれない
- `plugin.json` のパスが実際のディレクトリ構造と一致するか確認
- ファイル権限を確認：`chmod +x scripts/`
- コンポーネントファイルの構文を確認
- コンポーネントの一覧を確認：`claude plugin details plugin-name`

### MCP 接続が失敗する
- 環境変数が正しく設定されているか確認
- MCP サーバーのインストール状況と健全性を確認
- `/mcp` で MCP サーバーの状態を確認
- プラグインの `.mcp.json` 内の MCP 設定を確認

### インストール後にコマンドが利用できない
- プラグインが正しくインストールされているか確認：`/plugin list`
- プラグインが有効か確認：`/plugin list --enabled`
- すでに有効化されているか確認 — [インストール方法](#インストール方法)のインストール要約の説明を参照：`Plugin is now active.` なら追加の操作は不要、`Run /reload-plugins to activate.` ならそのコマンドを実行する（再起動は不要）
- 既存のコマンドと名前が衝突していないか確認

### フック実行の問題
- フックファイルの権限が正しいか確認
- フックの構文とイベント名を確認
- フックのログでエラー詳細を確認
- 可能ならフックを手動でテスト

## 追加リソース

- [公式プラグインドキュメント](https://code.claude.com/docs/en/plugins)
- [プラグインを探す](https://code.claude.com/docs/en/discover-plugins)
- [プラグインマーケットプレイス](https://code.claude.com/docs/en/plugin-marketplaces)
- [プラグインリファレンス](https://code.claude.com/docs/en/plugins-reference)
- [MCP サーバーリファレンス](https://modelcontextprotocol.io/)
- [サブエージェント設定ガイド](../04-subagents/README.md)
- [フックシステムリファレンス](../06-hooks/README.md)

---

**最終更新**: 2026 年 10 月 18 日
**Claude Code バージョン**: 2.1.302
**出典**:
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/plugins
- https://code.claude.com/docs/en/plugin-marketplaces
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.118
- https://github.com/anthropics/claude-code/releases/tag/v2.1.119
- https://code.claude.com/docs/en/plugins/install
- https://code.claude.com/docs/en/plugins/cli-reference
- https://code.claude.com/docs/en/plugins-reference#monitors
- https://code.claude.com/docs/en/plugins/manifest-reference
- https://code.claude.com/docs/en/plugins/marketplace-reference
- https://code.claude.com/docs/en/plugins/components
- https://code.claude.com/docs/en/plugins/publish
- https://code.claude.com/docs/en/plugins/overview
- https://code.claude.com/docs/en/plugins/mods/admin#install-your-organizations-mods
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/plugins/cli-reference#plugin-update
- https://code.claude.com/docs/en/changelog#2-1-354
**対応モデル**: Claude Fable 5.2、Claude Fable 5.1、Claude Fable 5、Claude Opus 5.5、Claude Opus 5、Claude Sonnet 5.5、Claude Sonnet 5、Claude Sonnet 4.6、Claude Opus 4.8、Claude Haiku 5.5、Claude Haiku 4.5
