<!-- i18n-source: 10-cli/README.md -->
<!-- i18n-source-sha: e43872e -->
<!-- i18n-date: 2026-04-27 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# CLI リファレンス

## 概観

Claude Code CLI（Command Line Interface）は Claude Code を操作する主要な手段である。クエリの実行、セッション管理、モデル設定、開発ワークフローへの組み込みを行う強力なオプション群を備えている。

## アーキテクチャ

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

## ランタイムとパッケージング

**v2.1.113** 以降、Claude Code CLI は npm のオプション依存を介して **プラットフォーム別のネイティブバイナリ**（macOS、Linux、Windows）を起動する。バイナリはインストール時に OS とアーキテクチャに合わせて選択される — 旧来のバンドル JavaScript ランタイムは macOS / Linux ではもはやデフォルトではない。

**推奨インストール方法**はネイティブインストーラーである（`curl -fsSL https://claude.ai/install.sh | bash`、Windows では `irm https://claude.ai/install.ps1 | iex`）。公式 README では npm によるインストールは非推奨とされている。ネイティブインストーラー、Homebrew（`brew install --cask claude-code`）、または WinGet（`winget install Anthropic.ClaudeCode`）を推奨する。参考までに、`npm install -g @anthropic-ai/claude-code`（Node.js 22 以上）はプラットフォーム別のオプション依存関係を通じて同じネイティブバイナリをインストールする。npm 12 では Claude Code の postinstall ステップがデフォルトでスキップされるため、このインストールは `Error: claude native binary not installed.` で終わる。ネイティブインストーラーに切り替えるか、[Fix an npm 12 install](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install) の手順に従うこと。

**ダウンロードホスト**（v2.1.116+）: ネイティブバイナリ成果物は `https://downloads.claude.ai/claude-code-releases` から配信される。

> **企業ネットワーク／プロキシ環境**: ネットワークが明示的な許可リストを必要とする場合、プロキシのエグレスルールに `downloads.claude.ai`（および `https://downloads.claude.ai/claude-code-releases`）を追加すること。以前 `storage.googleapis.com` または npm レジストリのみを許可していた環境は更新が必要で、未対応のままだと `claude update` や初回インストールが失敗する。

旧来の JavaScript バンドルは Windows 用および固定利用の環境向けに引き続き提供される。これらのインストールでは Glob と Grep が引き続きファーストクラスツールとして同梱される（[ツール](#ツールと権限の管理) 節の Glob/Grep 注記を参照）。

## CLI コマンド

| コマンド | 説明 | 例 |
|---------|------|-----|
| `claude` | 対話型 REPL を起動 | `claude` |
| `claude "query"` | 初期プロンプト付きで REPL を起動 | `claude "explain this project"` |
| `claude -p "query"` | プリントモード - クエリ実行後に終了 | `claude -p "explain this function"` |
| `cat file \| claude -p "query"` | パイプ入力を処理 | `cat logs.txt \| claude -p "explain"` |
| `claude -c` | 直近の会話を継続 | `claude -c` |
| `claude -c -p "query"` | プリントモードで継続 | `claude -c -p "check for type errors"` |
| `claude -r "<session>" "query"` | ID または名前でセッション再開 | `claude -r "auth-refactor" "finish this PR"` |
| `claude update` | 最新版に更新 | `claude update` |
| `/doctor`（スラッシュコマンド） | インストール、設定、プラグインの健全性を診断する。v2.1.116 以降は **Claude が応答中でも開ける** ようになり、ステータスアイコンをインライン表示し、`f` キーで検出された問題を自動修正する | REPL 内で `/doctor` を実行 |
| `claude mcp` | MCP サーバーを設定 | [MCP のドキュメント](../05-mcp/) を参照 |
| `claude mcp serve` | Claude Code を MCP サーバーとして起動 | `claude mcp serve` |
| `claude agents` | 設定済みのサブエージェントを一覧表示 | `claude agents` |
| `claude auto-mode defaults` | 自動モードのデフォルトルールを JSON で出力 | `claude auto-mode defaults` |
| `claude remote-control` | リモートコントロールサーバーを起動（サーバーモード、ローカルの対話セッションなし。複数セッションを扱う、`--capacity` デフォルト 32） | `claude remote-control --name "My Project"` |
| `claude --remote-control [name]` | リモートコントロールを有効にした対話セッションを起動（エイリアス `--rc`） | `claude --rc` |
| `claude plugin` | プラグインを管理（インストール・有効化・無効化） | `claude plugin install my-plugin` |
| `claude plugin tag [path]` | `[path]` のプラグインに対し `{name}--v{version}` のリリース git タグを作成。`plugin.json` と（存在すれば）マーケットプレイスのエントリが一致しているか検証する（v2.1.118+） | `claude plugin tag ./my-plugin` |
| `claude install [version]` | 指定したネイティブバイナリのバージョンをインストール。`stable`、`latest`、明示的なバージョン文字列を受け付ける | `claude install 2.1.119` |
| `claude auth login` | ログイン（`--email`、`--sso` をサポート）。Enterprise Admin Console で管理されている組織に対して Owner が Claude Code からのサインインを有効にしている場合は、このコマンドを実行してブラウザで組織を選択する。Claude Code はその組織の設定を適用して組織のクラウドプロバイダーまたはゲートウェイを使用し、ターミナルには `Signed in to the organization` と表示される（v2.1.330） | `claude auth login --email user@example.com` |
| `claude auth logout` | 現在のアカウントからログアウト | `claude auth logout` |
| `claude auth status` | 認証状態を確認（ログイン中なら exit 0、未ログインなら 1） | `claude auth status` |

## 主要フラグ

| フラグ | 説明 | 例 |
|------|------|-----|
| `-p, --print` | 対話モードを使わず応答を出力 | `claude -p "query"` |
| `-c, --continue` | 直近の会話を読み込む | `claude --continue` |
| `-r, --resume` | ID または名前で特定セッションを再開 | `claude --resume auth-refactor` |
| `-v, --version` | バージョン番号を出力 | `claude -v` |
| `-w, --worktree` | 隔離された git ワークツリーで起動 | `claude -w` |
| `-n, --name` | セッションの表示名 | `claude -n "auth-refactor"` |
| `--from-pr <url-or-number>` | プル／マージリクエストに紐づくセッションを再開する。v2.1.119 以降は GitHub（クラウド + Enterprise）、GitLab MR、Bitbucket PR の URL を受け付ける（以前は GitHub.com のみ） | `claude --from-pr 42` または `claude --from-pr https://gitlab.example.com/org/repo/-/merge_requests/17` |
| `--cloud [description\|session_id\|url]` | 指定した説明で claude.ai 上にクラウドセッションを作成、またはセッション ID か claude.ai/code の URL で既存セッションに接続 | `claude --cloud "implement API"` |
| `--remote "task"` | **`--cloud` の非推奨エイリアス**（既存セッションに接続する形式も含む）。`--cloud` を使うこと | `claude --remote "implement API"` |
| `--remote-control, --rc` | リモートコントロール付きの対話セッション | `claude --rc` |
| `--teleport` | web セッションをローカルで再開 | `claude --teleport` |
| `--teammate-mode` | エージェントチームの表示モード | `claude --teammate-mode tmux` |
| `--bare` | 最小モード（フック、スキル、プラグイン、MCP、自動メモリ、CLAUDE.md をスキップ） | `claude --bare` |
| `--permission-mode auto` | auto 権限モードで開始（v2.1.111 で削除された `--enable-auto-mode` フラグの代替） | `claude --permission-mode auto` |
| `--channels` | MCP チャンネルプラグインを購読。各エントリは `plugin:<name>@<marketplace>` の形式でタグ付けする必要があり、名前のみの指定は拒否される | `claude --channels plugin:discord@my-marketplace` |
| `--chrome` / `--no-chrome` | Chrome ブラウザ統合を有効化／無効化 | `claude --chrome` |
| `--effort` | 思考労力レベルを設定 | `claude --effort high` |
| `--init` / `--init-only` | `--init` はセッション前に初期化（Setup）フックを実行する（print モードのみ）。`--init-only` は Setup と `SessionStart` フックを実行して終了する | `claude -p --init "query"` |
| `--maintenance` | セッション前にメンテナンス（Setup）フックを実行する（print モードのみ） | `claude -p --maintenance "query"` |
| `--disable-slash-commands` | すべてのスキルとスラッシュコマンドを無効化 | `claude --disable-slash-commands` |
| `--no-session-persistence` | セッション保存を無効化（プリントモード） | `claude -p --no-session-persistence "query"` |
| `--exclude-dynamic-system-prompt-sections` | プロンプトキャッシュヒット率向上のため、システムプロンプトから動的セクションを除外 | `claude -p --exclude-dynamic-system-prompt-sections "query"` |

### 対話モードとプリントモード

```mermaid
graph LR
    A["claude"] -->|Default| B["Interactive REPL"]
    A -->|"-p flag"| C["Print Mode"]
    B -->|Features| D["Multi-turn conversation<br>Tab completion<br>History<br>Slash commands"]
    C -->|Features| E["Single query<br>Scriptable<br>Pipeable<br>JSON output"]
```

**対話モード**（デフォルト）:
```bash
# 対話セッションを開始
claude

# 初期プロンプト付きで開始
claude "explain the authentication flow"
```

**プリントモード**（非対話）:
```bash
# 単一クエリ実行後に終了
claude -p "what does this function do?"

# ファイル内容を処理
cat error.log | claude -p "explain this error"

# 他のツールとチェーン
claude -p "list todos" | grep "URGENT"
```

## モデルと設定

| フラグ | 説明 | 例 |
|------|------|-----|
| `--model` | モデルを設定（sonnet、opus、haiku、または完全名） | `claude --model opus` |
| `--fallback-model` | 過負荷時の自動フォールバックモデル | `claude -p --fallback-model sonnet "query"` |
| `--agent` | セッションに使うエージェントを指定 | `claude --agent my-custom-agent` |
| `--agents` | JSON でカスタムサブエージェントを定義 | [Agents の設定](#agents-の設定) を参照 |
| `--effort` | 労力レベルを設定（low、medium、high、xhigh、max） | `claude --effort xhigh` |

### モデル選択の例

```bash
# 複雑なタスクには Opus（v2.1.354 以降、ほとんどのプランとプロバイダーで Opus 5.6）
claude --model opus "design a caching strategy"

# 速いタスクには Haiku（Anthropic API では v2.1.293 以降 Haiku 5.5、Bedrock・Vertex・Foundry・Claude Platform on AWS・Claude Models on Google Cloud では Haiku 4.5）
claude --model haiku -p "format this JSON"

# モデル名のフルネーム指定
claude --model claude-sonnet-4-6 "review this code"

# 信頼性のためフォールバック付き
claude -p --model opus --fallback-model sonnet "analyze architecture"

# opusplan（Opus が計画、Sonnet が実装）
claude --model opusplan "design and implement the caching layer"
```

## システムプロンプトのカスタマイズ

| フラグ | 説明 | 例 |
|------|------|-----|
| `--system-prompt` | デフォルトプロンプト全体を置き換える | `claude --system-prompt "You are a Python expert"` |
| `--system-prompt-file` | ファイルからプロンプトを読み込み、デフォルトのプロンプトを置き換える | `claude -p --system-prompt-file ./prompt.txt "query"` |
| `--append-system-prompt` | デフォルトプロンプトに追記 | `claude --append-system-prompt "Always use TypeScript"` |

### システムプロンプトの例

```bash
# 完全カスタムなペルソナ
claude --system-prompt "You are a senior security engineer. Focus on vulnerabilities."

# 特定の指示を追加
claude --append-system-prompt "Always include unit tests with code examples"

# 複雑なプロンプトをファイルから読み込み
claude -p --system-prompt-file ./prompts/code-reviewer.txt "review main.py"
```

### システムプロンプトフラグの比較

| フラグ | 挙動 | 対話 | プリント |
|------|-----|------|---------|
| `--system-prompt` | デフォルトのシステムプロンプト全体を置き換える | ✅ | ✅ |
| `--system-prompt-file` | ファイルのプロンプトに置き換える | ✅ | ✅ |
| `--append-system-prompt` | デフォルトに追記する | ✅ | ✅ |

**すべてのシステムプロンプトフラグは対話モードとプリントモードの両方で動作する（ファイル形式は v2.1.69 以降）。`--system-prompt` と `--system-prompt-file` はデフォルトのプロンプトを置き換え、append 系のフラグはそれに追加する。**

## ツールと権限の管理

| フラグ | 説明 | 例 |
|------|------|-----|
| `--tools` | 利用可能な組み込みツールを制限 | `claude -p "query" --tools "Bash,Edit,Read"` |
| `--allowedTools` | 確認なしで実行できるツール | `"Bash(git log:*)"` |
| `--disallowedTools` | コンテキストから除外するツール | `"Bash(rm:*)" "Edit"` |
| `--dangerously-skip-permissions` | 全ての権限プロンプトをスキップ | `claude --dangerously-skip-permissions` |
| `--permission-mode` | 指定した権限モードで開始 | `claude --permission-mode auto` |
| `--permission-prompt-tool` | 権限処理用の MCP ツール | `claude -p --mcp-config ./mcp.json --permission-prompt-tool mcp__permissions__approve "query"` |

> **リストは 1 つの値で渡す**: `--allowedTools` や `--tools` に複数のツール名を渡すときは、[ヘッドレスのドキュメント](https://code.claude.com/docs/en/headless#auto-approve-tools)が `--allowedTools "Read,Edit,Bash"` で示しているように、カンマ区切りの 1 つの値として渡す（changelog 2.1.333: 複数の値として渡した一部のリストは起動を止めるため、リストは 1 つの値にまとめる。[CLI リファレンス](https://code.claude.com/docs/en/cli-reference#cli-flags)自身の `--allowedTools` の例ではまだ複数の値を渡している。）プロンプトはヘッドレスのドキュメントと同じく、これらのフラグより前に置く。リストオプションの後に入力したプロンプトは失われることがあった（2.1.326 で修正）。

> **Glob / Grep 注記（v2.1.113+）**: ネイティブな macOS／Linux ビルドでは、`Glob` と `Grep` は独立したファーストクラスツールではなく、Bash ツール経由で呼び出される組み込みの `bfs` および `ugrep` バイナリとして提供される。Windows 版および npm バンドル（JS）版では引き続きスタンドアロンツールとして公開される。サブエージェントの `allowedTools` ／ `disallowedTools` リストでは、バックエンド側の置換は透過的なため、どのプラットフォームでも設定では引き続き `Glob` ／ `Grep` を参照すればよい。

> **PowerShell の自動承認（v2.1.119）**: PowerShell ツールのコマンドは、Bash コマンドとまったく同じ方式で権限モードによる自動承認が可能になった。`Bash(...)` ルールで使うのと同じマッチャ構文で PowerShell の権限を絞り込める — 例: `PowerShell(Get-ChildItem:*)`。

### 権限の例

```bash
# コードレビュー用の読み取り専用モード
claude --permission-mode plan "review this codebase"

# 安全なツールのみに制限
claude -p "find all TODO comments" --tools "Read,Grep,Glob"

# 特定の git コマンドを確認なしで許可（スコープ付きのルールを複数許可するには、設定の permissions.allow に列挙する）
claude --allowedTools "Bash(git log:*)"

# 危険な操作をブロック
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"
```

## 出力とフォーマット

| フラグ | 説明 | オプション | 例 |
|------|------|-----------|-----|
| `--output-format` | 出力フォーマット指定（プリントモード） | `text`、`json`、`stream-json` | `claude -p --output-format json "query"` |
| `--input-format` | 入力フォーマット指定（プリントモード） | `text`、`stream-json` | `claude -p --input-format stream-json` |
| `--verbose` | 詳細ログを有効化 | | `claude --verbose` |
| `--include-partial-messages` | ストリーミングイベントを含める | `stream-json` が必要 | `claude -p --output-format stream-json --include-partial-messages "query"` |
| `--json-schema` | スキーマに沿って検証された JSON を取得 | | `claude -p --json-schema '{"type":"object"}' "query"` |
| `--max-budget-usd` | プリントモードでの最大支出額。v2.1.217以降、上限に達するとバックグラウンドで実行中のサブエージェントも停止し、新規のサブエージェント起動も拒否される(以前はバックグラウンドエージェントは上限を超えても実行され続けていた) | | `claude -p --max-budget-usd 5.00 "query"` |

### 出力フォーマットの例

```bash
# プレーンテキスト（デフォルト）
claude -p "explain this code"

# プログラムから扱うための JSON
claude -p --output-format json "list all functions in main.py"

# リアルタイム処理向けのストリーミング JSON
claude -p --output-format stream-json "generate a long report"

# スキーマ検証付きの構造化出力
claude -p --json-schema '{"type":"object","properties":{"bugs":{"type":"array"}}}' \
  "find bugs in this code and return as JSON"
```

## ワークスペースとディレクトリ

| フラグ | 説明 | 例 |
|------|------|-----|
| `--add-dir` | 追加の作業ディレクトリを指定。v2.1.326 以降、ローカルのターミナルセッションでは、このフラグ（および `/add-dir`）はまだ信頼していないフォルダに対して信頼プロンプトを表示し、`claude --bg` はそのようなフォルダを拒否する（changelog） | `claude --add-dir ../apps ../lib` |
| `--setting-sources` | カンマ区切りの設定ソース | `claude --setting-sources user,project` |

> **`/config` の永続化（v2.1.119）**: `/config` コマンドで対話的に行った変更は `~/.claude/settings.json` に書き込まれ、通常の優先順位チェーン（policy → local → project → user）に組み込まれるようになった。v2.1.119 以前は一部の `/config` 変更がセッション限定だった。完全な優先順位については [メモリと設定](../02-memory/README.md) を参照。
| `--settings` | ファイルまたは JSON から設定を読み込む | `claude --settings ./settings.json` |
| `--plugin-dir` | ディレクトリからプラグインを読み込む（複数指定可） | `claude --plugin-dir ./my-plugin` |

### 複数ディレクトリの例

```bash
# 複数のプロジェクトディレクトリを横断作業
claude "find all API endpoints" --add-dir ../frontend ../backend ../shared

# カスタム設定の読み込み
claude --settings '{"model":"opus","verbose":true}' "complex task"
```

## MCP の設定

| フラグ | 説明 | 例 |
|------|------|-----|
| `--mcp-config` | JSON から MCP サーバーを読み込む | `claude --mcp-config ./mcp.json` |
| `--strict-mcp-config` | 指定した MCP 設定のみを使う | `claude --strict-mcp-config --mcp-config ./mcp.json` |
| `--channels` | MCP チャンネルプラグインを購読。各エントリは `plugin:<name>@<marketplace>` の形式でタグ付けする必要があり、名前のみの指定は拒否される | `claude --channels plugin:discord@my-marketplace` |

### MCP の例

```bash
# GitHub MCP サーバーの読み込み
claude --mcp-config ./github-mcp.json "list open PRs"

# 厳密モード - 指定したサーバーのみ
claude --strict-mcp-config --mcp-config ./production-mcp.json "deploy to staging"
```

## セッション管理

| フラグ | 説明 | 例 |
|------|------|-----|
| `--session-id` | 特定セッション ID（UUID）を使用 | `claude --session-id "550e8400-..."` |
| `--fork-session` | 再開時に新しいセッションを作成 | `claude --resume abc123 --fork-session` |
| `--allow-account-switch` | `--resume` または `--continue` を付けた `claude -p` が `This session was started with` メッセージで停止した場合に、現在のサインインでセッションを続行する（v2.1.341+）。別のアカウントや API キーのセッションに対するこの停止は段階的にロールアウト中である。v2.1.348 以降、`claude -p` は Claude プランで始めたチャットが Console API キーで続行される前にも停止し、`--fork-session` でも続行できる。`CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` でも実行を続行でき、v2.1.339 以降は対話型の "This session belongs to another account" ダイアログもオフになる（changelog） | `claude -p --continue --allow-account-switch "query"` |

### セッションの例

```bash
# 直前の会話を継続
claude -c

# 名前付きセッションを再開
claude -r "feature-auth" "continue implementing login"

# 試行錯誤のためセッションをフォーク
claude --resume feature-auth --fork-session "try alternative approach"

# 特定のセッション ID を使用
claude --session-id "550e8400-e29b-41d4-a716-446655440000" "continue"
```

### セッションのフォーク

既存セッションから分岐したブランチを作成し試行錯誤する：

```bash
# 別アプローチを試すためにセッションをフォーク
claude --resume abc123 --fork-session "try alternative implementation"

# カスタムメッセージ付きでフォーク
claude -r "feature-auth" --fork-session "test with different architecture"
```

**ユースケース:**
- 元のセッションを失わずに別実装を試す
- 並行して複数のアプローチを試行錯誤する
- 成功した作業からバリエーションのブランチを作る
- メインセッションに影響を与えずに破壊的な変更を試す

元のセッションは変更されず、フォークは新しい独立セッションになる。

## 高度な機能

| フラグ | 説明 | 例 |
|------|------|-----|
| `--chrome` | Chrome ブラウザ統合を有効化 | `claude --chrome` |
| `--no-chrome` | Chrome ブラウザ統合を無効化 | `claude --no-chrome` |
| `--ide` | 利用可能なら IDE と自動接続 | `claude --ide` |
| `--max-turns` | エージェントターンを制限（非対話） | `claude -p --max-turns 3 "query"` |
| `--debug` | フィルタ付きデバッグモードを有効化（フィルタは `=` 形式でのみ適用） | `claude --debug=api,mcp` |
| `--enable-lsp-logging` | 詳細な LSP ログを有効化 | `claude --enable-lsp-logging` |
| `--betas` | API リクエストのベータヘッダ | `claude --betas interleaved-thinking` |
| `--plugin-dir` | ディレクトリからプラグインを読み込む（複数指定可） | `claude --plugin-dir ./my-plugin` |
| `--effort` | 思考労力レベルを設定 | `claude --effort high` |
| `--bare` | 最小モード（フック、スキル、プラグイン、MCP、自動メモリ、CLAUDE.md をスキップ） | `claude --bare` |
| `--channels` | MCP チャンネルプラグインを購読（`plugin:<name>@<marketplace>` 形式でタグ付け） | `claude --channels plugin:discord@my-marketplace` |
| `--tmux` | ワークツリー用に tmux セッションを作成（`--worktree` が必要） | `claude --worktree feature-x --tmux` |
| `--fork-session` | 再開時に新しいセッション ID を作成 | `claude --resume abc --fork-session` |
| `--max-budget-usd` | 最大支出額（プリントモード）。上限に達するとバックグラウンドのサブエージェントも停止する (v2.1.217) | `claude -p --max-budget-usd 5.00 "query"` |
| `--json-schema` | 検証付き JSON 出力 | `claude -p --json-schema '{"type":"object"}' "q"` |

### プラットフォームとテーマの注記（v2.1.111）

- **Windows 版の PowerShell ツール**: Windows 向けに専用の PowerShell ツールがロールアウトされ、環境変数で制御できる。
- **「Auto（ターミナルに合わせる）」テーマ**: 新しい "Auto (match terminal)" テーマで Claude Code のライト／ダーク表示をターミナルと同期できる。
- **静かな権限プロンプト**: glob パターンを含む読み取り専用の Bash コマンド（`ls *.ts` など）と、`cd <project-dir> &&` で始まるコマンドは権限プロンプトを発生させなくなった。

### 高度な例

```bash
# 自律アクション数を制限
claude -p --max-turns 5 "refactor this module"

# API 呼び出しをデバッグ
claude --debug=api "test query"

# IDE 統合を有効化
claude --ide "help me with this file"
```

## Agents の設定

`--agents` フラグはセッションに対するカスタムサブエージェントを定義する JSON オブジェクトを受け取る。

### Agents の JSON フォーマット

```json
{
  "agent-name": {
    "description": "Required: when to invoke this agent",
    "prompt": "Required: system prompt for the agent",
    "tools": ["Optional", "array", "of", "tools"],
    "model": "optional: sonnet|opus|haiku"
  }
}
```

**必須フィールド:**
- `description` - エージェントを使う場面の自然言語による説明
- `prompt` - エージェントの役割と挙動を定義するシステムプロンプト

**任意フィールド:**
- `tools` - 利用可能なツールの配列（省略時は全ツールを継承）
  - 形式: `["Read", "Grep", "Glob", "Bash"]`
- `model` - 使用するモデル: `sonnet`、`opus`、`haiku`

### 完全な Agents の例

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

### Agents コマンドの例

```bash
# カスタムエージェントをインラインで定義
claude --agents '{
  "security-auditor": {
    "description": "Security specialist for vulnerability analysis",
    "prompt": "You are a security expert. Find vulnerabilities and suggest fixes.",
    "tools": ["Read", "Grep", "Glob"],
    "model": "opus"
  }
}' "audit this codebase for security issues"

# ファイルからエージェントを読み込み
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"

# 他のフラグと組み合わせ
claude -p --agents "$(cat agents.json)" --model sonnet "analyze performance"
```

### エージェントの優先順位

複数のエージェント定義が存在する場合、以下の優先順位で読み込まれる：
1. **CLI 定義**（`--agents` フラグ） - セッション固有
2. **プロジェクトレベル**（`.claude/agents/`） - 現在のプロジェクト
3. **ユーザーレベル**（`~/.claude/agents/`） - 全プロジェクト

CLI 定義のエージェントは、当該セッションにおいてプロジェクトおよびユーザーのエージェントを上書きする。プロジェクトレベルのエージェントは、名前が衝突した場合にユーザーレベルのエージェントを上書きする。プラグインレベルのエージェントを含む完全な優先順位表は [Lesson 04 — サブエージェント](../04-subagents/README.md#file-locations) を参照。

---

## 価値の高いユースケース

### 1. CI/CD への組み込み

Claude Code を CI/CD パイプラインに組み込み、コードレビュー、テスト、ドキュメント生成を自動化する。

**GitHub Actions の例:**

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
            // Process and post review comments
```

**Jenkins パイプライン:**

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

### 2. スクリプトのパイプ処理

ファイル、ログ、データを Claude に流し込んで分析する。

**ログ解析:**

```bash
# エラーログの分析
tail -1000 /var/log/app/error.log | claude -p "summarize these errors and suggest fixes"

# アクセスログ内のパターン抽出
cat access.log | claude -p "identify suspicious access patterns"

# git 履歴の要約
git log --oneline -50 | claude -p "summarize recent development activity"
```

**コード処理:**

```bash
# 特定ファイルのレビュー
cat src/auth.ts | claude -p "review this authentication code for security issues"

# ドキュメントの生成
cat src/api/*.ts | claude -p "generate API documentation in markdown"

# TODO の抽出と優先順位付け
grep -r "TODO" src/ | claude -p "prioritize these TODOs by importance"
```

### 3. マルチセッションのワークフロー

複数の会話スレッドで複雑なプロジェクトを管理する。

```bash
# フィーチャーブランチ用セッションを開始
claude -r "feature-auth" "let's implement user authentication"

# 後で同じセッションを継続
claude -r "feature-auth" "add password reset functionality"

# 別アプローチを試すためフォーク
claude --resume feature-auth --fork-session "try OAuth instead"

# 別の機能のセッションへ切り替え
claude -r "feature-payments" "continue with Stripe integration"
```

### 4. カスタムエージェントの設定

チームのワークフロー向けに専門エージェントを定義する。

```bash
# エージェント設定をファイルに保存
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

# セッションでエージェントを使用
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"
```

### 5. バッチ処理

一貫した設定で複数クエリを処理する。

```bash
# 複数ファイルの処理
for file in src/*.ts; do
  echo "Processing $file..."
  claude -p --model haiku "summarize this file: $(cat $file)" >> summaries.md
done

# バッチコードレビュー
find src -name "*.py" -exec sh -c '
  echo "## $1" >> review.md
  cat "$1" | claude -p "brief code review" >> review.md
' _ {} \;

# 全モジュールのテスト生成
for module in $(ls src/modules/); do
  claude -p "generate unit tests for src/modules/$module" > "tests/$module.test.ts"
done
```

### 6. セキュリティを意識した開発

権限制御で安全に運用する。

```bash
# 読み取り専用のセキュリティ監査
claude --permission-mode plan \
  "audit this codebase for security vulnerabilities" \
  --tools "Read,Grep,Glob"

# 危険なコマンドをブロック
claude "help me clean up this project" \
  --disallowedTools "Bash(rm:*)" "Bash(curl:*)" "Bash(wget:*)"

# 制限付き自動化
claude -p "find all hardcoded credentials" \
  --max-turns 2 \
  --allowedTools "Read,Glob"
```

### 7. JSON API としての利用

`jq` のパースと組み合わせて、Claude をプログラム可能な API として活用する。

```bash
# 構造化された分析を取得
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array"},"complexity":{"type":"string"}}}' \
  "analyze main.py and return function list with complexity rating"

# jq で処理に組み込む（スキーマ出力は .structured_output に入る）
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"endpoints":{"type":"array"}}}' \
  "list all API endpoints" | jq '.structured_output.endpoints[]'

# スクリプト内で利用
RESULT=$(claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"secure":{"type":"boolean"},"issues":{"type":"array"}},"required":["secure","issues"]}' \
  "is this code secure?" < code.py)
if echo "$RESULT" | jq -e '.structured_output.secure == false' > /dev/null; then
  echo "Security issues found!"
  echo "$RESULT" | jq '.structured_output.issues[]'
fi
```

### jq でのパース例

`jq` で Claude の JSON 出力をパース・処理する。応答テキストは `.result` に入り、`--json-schema` を指定した場合は検証済みオブジェクトが `.structured_output` に入る（以下の `$SCHEMA` は各フィルタが読むフィールドを定義したスキーマを表す）：

```bash
# 応答テキストの抽出
claude -p --output-format json "analyze this code" | jq -r '.result'

# 配列要素のフィルタ
claude -p --output-format json --json-schema "$SCHEMA" "list issues" | jq -r '.structured_output.issues[] | select(.severity=="high")'

# 複数フィールドの抽出
claude -p --output-format json --json-schema "$SCHEMA" "describe the project" | jq -r '.structured_output | {name, version, description}'

# CSV への変換
claude -p --output-format json --json-schema "$SCHEMA" "list functions" | jq -r '.structured_output.functions[] | [.name, .lineCount] | @csv'

# 条件付き処理
claude -p --output-format json --json-schema "$SCHEMA" "check security" | jq 'if (.structured_output.vulnerabilities | length) > 0 then "UNSAFE" else "SAFE" end'

# ネストされた値の取得
claude -p --output-format json --json-schema "$SCHEMA" "analyze performance" | jq '.structured_output.metrics.cpu.usage'

# 配列全体の処理
claude -p --output-format json --json-schema "$SCHEMA" "find todos" | jq '.structured_output.todos | length'

# 出力の変換
claude -p --output-format json --json-schema "$SCHEMA" "list improvements" | jq '.structured_output.improvements | map({title: .title, priority: .priority})'
```

---

## モデル

Claude Code は能力の異なる複数のモデルをサポートする：

| モデル | ID | コンテキストウィンドウ | 備考 |
|-------|-----|----------------------|------|
| Opus 5.6 | `claude-opus-5-6` | 1M トークン | v2.1.354 以降、ほとんどのプランとプロバイダーでデフォルトの Opus モデルであり、デフォルトモデルでもある。対象は Pro、Max、Ultra、Team、Anthropic API、Claude Platform on AWS、Claude Models on Google Cloud、Google Cloud の Agent Platform、Amazon Bedrock（Mantle を使う場合と、[リージョンで古いバージョンのままになる場合](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region)を除く）。Enterprise プランは当面 Opus 5.5 のままで、Opus 5.6 を選択するには組織による許可が必要。適応的な労力レベル `low → max`、デフォルト労力 `medium`。思考はオフにできない。v2.1.354+ が必要 |
| Sonnet 5.6 | `claude-sonnet-5-6` | 1M トークン | v2.1.354 以降、ほとんどのプランとプロバイダーでデフォルトの Sonnet モデル（そこでは `sonnet` エイリアスがこのモデルに解決される。Enterprise プランでは管理者が許可した後）。Microsoft Foundry と、保存済みのログインがない `claude setup-token` トークンではデフォルトモデルでもある。Amazon Bedrock ではリージョンによって Sonnet 4.5 のままになることがある。適応的な労力レベル `low → max`、デフォルト労力 `medium`。思考はオフにできない。ファストモードでは利用できない。v2.1.354+ が必要 |
| Opus 5.5 | `claude-opus-5-5` | 1M トークン | v2.1.280 から v2.1.354 の直前まで、デフォルトモデルかつデフォルトの Opus モデルだった（現在はほとんどのプランとプロバイダーで Opus 5.6）。Enterprise プランでは当面デフォルトのままで、Claude apps gateway セッションも、管理者が 5.6 モデルをリストに載せるまで Opus 5.5 のままになる（changelog）。ファストモードがオンの場合、Anthropic API の新しいセッションはこのモデルで開始する。適応的な労力レベル `low → max`、デフォルト労力 `medium`。思考はオフにできない。v2.1.280+ が必要 |
| Sonnet 5.5 | `claude-sonnet-5-5` | 1M トークン | Anthropic API では v2.1.284 から、Google Cloud の Agent Platform と Microsoft Foundry では v2.1.332 から、いずれも v2.1.354 の直前までデフォルトの Sonnet モデルだった（現在はほとんどのプランとプロバイダーで Sonnet 5.6）。引き続き選択できる。適応的な労力レベル `low → max`、デフォルト労力 `medium`。思考はオフにできない。ファストモードでは利用できない。v2.1.284+ が必要 |
| Haiku 5.5 | `claude-haiku-5-5` | 1M トークン | v2.1.293 以降、Anthropic API でのデフォルトの Haiku モデル（そこでは `haiku` エイリアスがこのモデルに解決される。Bedrock、Vertex、Foundry、Claude Platform on AWS、Claude Models on Google Cloud では `haiku` は引き続き Haiku 4.5 に解決されるが、v2.1.339 以降の `/model` は Bedrock、Vertex、Foundry で Haiku 5.5 も表示する（changelog））。適応的な労力レベル `low → max`、デフォルト労力 `medium`。思考はオフにできない。v2.1.293+ が必要 |
| Sonnet 5 | `claude-sonnet-5` | 1M トークン | v2.1.197 から、v2.1.280 で Opus 5.5 に移行するまで、Pro ／ Team Standard シートのデフォルトだった。ネイティブの 1M トークンコンテキストウィンドウを持つ |
| Opus 5 | `claude-opus-5` | 1M トークン | v2.1.219 から v2.1.280 の直前まで、デフォルトの Opus モデルだった（その後は Opus 5.5）。引き続き選択できる。適応的な労力レベル `low → max`、デフォルト労力 `high` |
| Opus 4.8 | `claude-opus-4-8` | 1M トークン | 以前のフラッグシップ Opus。引き続き選択できる。適応的な労力レベル `low → max`、デフォルト労力 `high`（v2.1.154） |
| Sonnet 4.6 | `claude-sonnet-4-6` | 200K トークン（`[1m]` 付きは 1M） | 速度と能力のバランスが良い。Pro／Max 加入者のデフォルト労力は v2.1.117 で `medium` から `high` に引き上げられた。Pro、Max、Ultra プランでは 2026 年 12 月 17 日に `/model` のリストから外れたため、これらのプランでは `claude --model claude-sonnet-4-6` で起動する |
| Haiku 4.5 | `claude-haiku-4-5` | 200K トークン | 以前の Haiku。Bedrock、Vertex、Foundry、Claude Platform on AWS、Claude Models on Google Cloud では、引き続き `haiku` エイリアスが指すモデルである。労力レベルはない |
| Fable 5.2 | `claude-fable-5-2` | 1M トークン | v2.1.321 以降の現行の Fable モデル。`fable` エイリアスはこのモデルに解決される（Claude apps gateway セッションでは Fable 5）。デフォルト労力 `medium`。ファストモードに対応する。v2.1.321+ が必要 |
| Fable 5.1 | `claude-fable-5-1` | — | 以前の Fable モデル（v2.1.257 から v2.1.321 の直前まで `fable` エイリアスが指していた）。`/model claude-fable-5-1` で選択する。v2.1.257+ が必要 |
| Fable 5 | `claude-fable-5` | — | Mythos クラスのモデルで、一般利用向けに安全化されている（v2.1.170） |

> **注記**: Sonnet 4.5 は、Claude API、Claude Platform on AWS、Claude Models on Google Cloud（Anthropic managed）、Microsoft Foundry では 2026 年 11 月 30 日に提供を終了した。Amazon Bedrock と Google Cloud の Agent Platform では、それぞれが独自に終了日を定める。v2.1.332 より前は、Google Cloud の Agent Platform と Microsoft Foundry の `sonnet`、および Foundry の `default` が Sonnet 4.5 に解決されていた。Amazon Bedrock Invoke API の `sonnet` も、v2.1.354 より前は Sonnet 4.5 に解決されていた。そのため、古いバージョンを使う場合、これらの環境ではより新しいモデルを明示的に設定する。

### Opus 5.6 と Sonnet 5.6 への移行（v2.1.354）

v2.1.354 以降、ほとんどのプランとプロバイダーで、`opus` は Opus 5.6（Mtok あたり $4/$20）、`sonnet` は Sonnet 5.6（Mtok あたり $2/$10）を指す（[モデル設定のドキュメント](https://code.claude.com/docs/en/model-config#model-aliases)）。どちらも v2.1.354 以降で使うこと。v2.1.354 の changelog は、これらのモデルに伴う変更点を挙げている：

- **労力と自動コンパクション**: どちらのモデルでも、労力は `medium` から始まる。Opus 5.5 または Sonnet 5.5 用に保存したレベルや自動コンパクションのウィンドウは引き継がれないため、`/effort` または `/autocompact` で設定し直す。
- **保存済みの選択**: アカウントに保存した Opus 5.5 と Sonnet 5.5 の選択は 5.6 に移行する（Enterprise では管理者が許可した後）。設定に書かれたモデル ID はそのまま残る。元に戻すには `/model claude-opus-5-5` を実行する。
- **Enterprise プラン**: 最初はどちらのモデルもオフで、管理者がオンにできる。オンにすると、`opus`、`sonnet`、保存済みの 5.5 の選択はこれらのモデルを使う。デフォルトは当面 Opus 5.5 のままである。
- **データ保持**: デフォルトの Opus は、データ保持を必要とするようになった（組織がこのモデルでのゼロデータ保持の対象として確認されている場合を除く）。Opus 5.5 を使い続けるには、`ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5` を設定する。
- **Claude apps gateway**: 管理者が `models` に 5.6 モデルを載せるまで、セッションは 5.5 モデルのままになる。
- **クラウドプロバイダー**: Microsoft Foundry のデフォルトモデルは Sonnet 5.6 なので、`claude-sonnet-5-6` をデプロイするか、`ANTHROPIC_DEFAULT_SONNET_MODEL` にデプロイ済みのモデルを設定する。Google Cloud の Agent Platform とほとんどの Amazon Bedrock リージョンでは、5.6 のクォータがないとリクエストが失敗するか、応答しなくなる。その場合は `ANTHROPIC_DEFAULT_OPUS_MODEL` と `ANTHROPIC_DEFAULT_SONNET_MODEL` を設定する。EU、日本、オーストラリアに 5.6 のプロファイルがない間、Bedrock はこれらの地域で古い Opus と Sonnet を使い続ける。`ANTHROPIC_BEDROCK_REGION_PREFIX=global` を設定すると、すべてのモデルがグローバルプロファイルに移る。
- **todo リスト**: `sonnet` と `opusplan` は、ほとんどの Bedrock リージョン（以前は 4.5）と Claude Platform on AWS（以前は 4.6）で Sonnet 5.6 を使うようになり、todo リストがオフになる。`CLAUDE_CODE_ENABLE_TODO_TOOLS=1` を設定すると維持できる。
- **Bedrock での自動モード**: Sonnet 5.6 に移行したターミナルと VS Code のセッションは、モードが設定されていなければ自動モードで開始する。これを止めるには、`disableAutoMode` を `"disable"` に設定する。
- **破壊的変更: `CLAUDE_CODE_EXTRA_BODY`**: モデルへのリクエストに JSON をマージするこの変数で思考を `disabled` または `between_tools` に設定していると、Sonnet 5.6 はエラーを返す。その設定を外すか、`between_tools` を受け付ける Sonnet 5.5 に固定する。
- **モデルの許可リスト**: 許可リストが以前のデフォルトモデルを許可し、新しいデフォルトモデルを許可していない場合、`enforceAvailableModels` は以前のデフォルトモデルを維持する。

### モデルの選択

```bash
# 短縮名で指定
claude --model opus "complex architectural review"
claude --model sonnet "implement this feature"
claude --model haiku -p "format this JSON"

# opusplan エイリアス（Opus が計画、Sonnet が実装）
claude --model opusplan "design and implement the API"

# セッション中にファストモードを切り替え
/fast
```

### 労力レベル（Opus 5 ／ Sonnet 5 ／ Opus 4.8 ／ Opus 4.7）

Fable モデル、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7 は、労力レベルを伴う適応的推論をサポートする。レベルは軽い順に `low`（○）、`medium`（◐）、`high`（●）、`xhigh`、`max` である。Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5 も 5 つのレベルすべてをサポートする。**デフォルト**は、Fable 5.2、Opus 5.5 以降（v2.1.354 以降、ほとんどのプランとプロバイダーで Opus 5.6 がデフォルトモデル）、Sonnet 5.5 以降、Haiku 5.5 では `medium`、Fable 5.1、Fable 5、Opus 5、Sonnet 5、Opus 4.8（v2.1.154 以降）、Opus 4.6、Sonnet 4.6 では `high`、Opus 4.7 では `xhigh` である。`xhigh` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7 で使える。`max` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6、Sonnet 4.6 で使える（セッション限り）。Haiku 4.5 に労力レベルはない。Opus 4.6 ／ Sonnet 4.6 では、Pro／Max 加入者のデフォルト労力が v2.1.117 で `medium` から `high` に引き上げられた。

```bash
# CLI フラグで労力レベルを設定
claude --effort high "complex review"

# スラッシュコマンドで労力レベルを設定
/effort high

# 環境変数で労力レベルを設定
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7), max。デフォルトは Opus 5.5 以降で medium、Opus 5 で high
```

プロンプト入力欄でレベルを 1 段階上げ下げするには、`Shift+Up` または `Shift+Down` を押すか、`Ctrl+X` に続けて `=` または `-` を押す（2 つ目のキーを押す前に Ctrl を離す。Apple Terminal では後者を使う）。変更は現在のセッションにだけ有効である。Claude サブスクリプションまたは API キーの場合、セッションには[フィーチャーフラグの取得](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching)が必要である。クラウドプロバイダーでは、v2.1.354 以降に加えて、Fable 5.1 以降か、バージョン 5.5 以降の Opus、Sonnet、Haiku が必要である。Claude apps gateway セッションではこれらのショートカットを使えない（[労力のショートカット](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)）。

プロンプト内のキーワード「ultrathink」は深い推論を有効化する。ターミナル（v2.1.311 以降）、または VS Code かデスクトップアプリの Code タブのローカルセッション（どちらも v2.1.316 以降）で入力すると、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Fable 5.1 以降ではそのターンを `xhigh` で実行する（可能な場合は虹色で表示される）。Amazon Bedrock、Google Cloud の Agent Platform、Claude apps gateway でターンの労力を引き上げるには v2.1.347 以降が必要である（[モデル設定のドキュメント](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)）。`CLAUDE_CODE_DISABLE_ULTRATHINK=1`（v2.1.316）でこのキーワードを無効化できる。`/effort` スライダーには **Ultracode** の切り替え（Tab、または `/effort ultracode [on|off]`）もある。これはモデルの労力レベルでは**ない**。セッションの労力レベルがどれであっても、そのレベルのまま Claude に動的ワークフロー（dynamic workflows）をオーケストレートさせる。v2.1.284 以降は `xhigh` を強制せず、レベルを変更してもオンのまま維持される。ただし、`--effort ultracode` と Agent SDK の `effortLevel: "ultracode"` は引き続き `xhigh` を設定する。

---

## 主要な環境変数

| 変数 | 説明 |
|------|------|
| `ANTHROPIC_API_KEY` | 認証用の API キー |
| `ANTHROPIC_MODEL` | デフォルトモデルを上書き |
| `ANTHROPIC_CUSTOM_MODEL_OPTION` | API 用のカスタムモデルオプション |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | デフォルトの Opus モデル ID を上書き |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | デフォルトの Sonnet モデル ID を上書き |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | デフォルトの Haiku モデル ID を上書き |
| `MAX_THINKING_TOKENS` | 拡張思考のトークン予算を設定 |
| `CLAUDE_CODE_EFFORT_LEVEL` | 労力レベルを設定（`low`／`medium`／`high`／`xhigh`／`max`） — デフォルトは Fable 5.2、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5 では `medium`、Fable 5.1、Fable 5、Opus 5、Sonnet 5、Opus 4.8 では `high`（Opus 4.7 では `xhigh`）。`xhigh` には Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7 が必要。`max` は Fable モデル、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6、Sonnet 4.6 で使える |
| `CLAUDE_CODE_SIMPLE` | 最小モード（`--bare` フラグで設定される） |
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY` | `1` を設定すると自動メモリを無効化する（自動メモリファイルを作成も読み込みもしない） |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | バックグラウンドタスク実行を無効化 |
| `CLAUDE_CODE_DISABLE_CRON` | セッションスコープのスケジュールタスク（`/loop`、cron ツール）を無効化。クラウドスケジュールタスクには影響しない |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` | git 関連の指示を無効化 |
| `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | ターミナルタイトル更新を無効化 |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | 1M トークンコンテキストウィンドウを無効化 |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK` | 非ストリーミングフォールバックを無効化 |
| `CLAUDE_CODE_ENABLE_TASKS` | Task ツールがデフォルト。`0` を設定すると従来の `TodoWrite` ツールに戻る |
| `CLAUDE_CODE_TASK_LIST_ID` | セッション間で共有する名前付きタスクディレクトリ |
| `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` | プロンプトサジェストを切り替え（`true`／`false`） |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | 実験的なエージェントチームを有効化 |
| `CLAUDE_CODE_NEW_INIT` | 新しい初期化フローを使用 |
| `CLAUDE_CODE_SUBAGENT_MODEL` | サブエージェント実行用モデル |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` | プラグインシードファイル用ディレクトリ |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` | `1` に設定すると、Claude Code が起動するサブプロセス（Bash コマンド、フック、stdio MCP サーバーなど）の環境から認証情報を取り除く。認証情報は変数名または値で判別し、GitHub トークンとプロキシ設定はそのまま残す |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` | 自動コンパクションのパーセンテージを上書き |
| `CLAUDE_STREAM_IDLE_TIMEOUT_MS` | ストリームのアイドルタイムアウト（ミリ秒）。設定した値は、少なくとも `300000`（5 分）に引き上げられる。v2.1.347 以降、カスタムのベース URL、ゲートウェイ、Bedrock、Vertex、Foundry では、最初の応答を待つ時間は 5 分で終わる（以前は 5〜6 分）。より長く待つにはこの変数の値を大きくする。v2.1.354 以降、ベータをオフにした Bedrock リクエストと、ストリームが失敗した後の Bedrock リクエストは、`CLAUDE_CODE_RETRY_WATCHDOG` が設定されていない限り、最大 15 分待ち、再試行の回数を減らす。この変数を `300000` に設定すると元に戻る（changelog） |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | スラッシュコマンドツールの文字数予算 |
| `ENABLE_TOOL_SEARCH` | ツール検索機能を有効化 |
| `MAX_MCP_OUTPUT_TOKENS` | MCP ツール出力の最大トークン数 |
| `CLAUDE_CODE_PERFORCE_MODE` | `1` を設定すると Perforce 対応の書き込み保護を有効化 — 対象ファイルに owner-write ビットがない場合、Edit、Write、NotebookEdit は `p4 edit <file>` のヒント付きで失敗する。Perforce は同期したファイルのこのビットを `p4 edit` で開くまでクリアしている（v2.1.98 追加）。v2.1.323 以降、Perforce の設定が見つかったのにこのモードがオフの場合、起動時に一度だけこの変数を案内する通知が表示される |
| `DISABLE_UPDATES` | 手動の `claude update` を含むすべての更新経路をブロックする。バックグラウンドの自動更新のみブロックする `DISABLE_AUTOUPDATER` より厳密（v2.1.118+） |
| `CLAUDE_CODE_HIDE_CWD` | `1` に設定すると、起動時ロゴでカレント作業ディレクトリを隠す（プライバシー／画面共有用途）（v2.1.119+） |
| `CLAUDE_CODE_FORK_SUBAGENT` | `0` を設定するとフォークサブエージェントを無効化する。v2.1.302 以降、ターミナル、`claude -p`、Agent SDK、デスクトップアプリ、VS Code でデフォルト有効。v2.1.302 より前は、`claude -p` と Agent SDK で有効にするには `1` を設定する。 |
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | `-p` 実行の最終ターン後に、サブエージェントやワークフローなどのバックグラウンド処理を待つアイドル待機時間の上限（ミリ秒）。デフォルトは `600000`（10 分）、`0` で無期限に待つ（v2.1.182+）。v2.1.328 以降、`CLAUDE_CODE_FORK_SUBAGENT=0` のときは、バックグラウンドのサブエージェントとそれが待つサブエージェントが 1 回の 10 分の待機にまとめて数えられる。より長い連鎖ではこの値を引き上げる（changelog） |
| `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` | `1` を設定すると、`-p` で再開（resume）または継続（continue）するときに、フックが保留（defer）したツール呼び出しをスキップする。Claude がその呼び出しを再度行うことはできる。設定の `env` ブロックでは無視される（v2.1.328+） |
| `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT` | 完全なシステムプロンプトか、ツール説明を省略した短いプロンプトかを選ぶ。未設定の場合、Haiku 4.5、Sonnet 5、Opus 4.7 と、それらのファミリーのそれ以前のモデルは完全なプロンプトを使い、より新しいモデルは短いプロンプトを使う。`1` はどのモデルでも短いプロンプトを、`0` はどのモデルでも完全なプロンプトを使う。どちらのプロンプトでも、ツール一式、フック、MCP サーバー、CLAUDE.md の検出は維持される。v2.1.330 以降、"sonnet" または "haiku" を含む認識されないモデル名も、他の認識されない名前と同様に短いプロンプトを使う（changelog） |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | ほとんどのリクエストの最大出力トークン数。モデルの上限を超える値はその上限まで引き下げられる。Claude Code が解決できないモデル ID では、デフォルトは 32000、上限は 128000。changelog によるリトライの経緯は次のとおり。v2.1.326 で `max_tokens` がモデルの上限を超えたときの自動リトライが追加され、v2.1.329 で削除され（出力トークン数の少ないモデルを使うゲートウェイの背後では、この変数をその上限に設定する）、v2.1.330 で復活した |
| `CLAUDE_CODE_FULL_SIGN_IN_LINK` | `1` を設定すると、短いリンクの代わりに claude.ai の完全なサインインリンクを表示する。短いリンクでエラーが表示される場合や、スクリプトがリンクから値を読み取る場合に使う。シェルまたはユーザー設定で設定する（v2.1.330+） |
| `OTEL_RESOURCE_INCLUDE_HOST` | `1` を設定すると、マシンの名前と ID を OpenTelemetry のリソース属性 `host.name` と `host.id` として追加する（デフォルトはオフ）。シェル、ユーザー設定、またはマネージド設定で設定する。プロジェクト設定とローカル設定では無視される（v2.1.326+） |
| `CLAUDE_CODE_DISABLE_SHELL_HEAD_START` | `1` を設定すると、セッションの最初の Bash コマンドが承認される前にシェルの起動ファイルが実行されるのを止める。v2.1.327 以降、高速化のため、コマンドがその後拒否された場合でも起動ファイルが先に実行されることがある。Windows では PowerShell の早期起動もオフにする。この早期起動は v2.1.346 で Bedrock、Vertex、Foundry と、テレメトリをオフにしたセッションにも拡大された（changelog）。v2.1.327 以降が必要（env-vars） |
| `OTEL_LOG_TOOL_DETAILS` | `1` を設定すると OpenTelemetry イベント中のカスタムおよび MCP コマンド名のリダクションを解除する（v2.1.117+）。デフォルトはリダクション有効。ただし v2.1.348 以降、Claude にサインインしている場合は、コスト、トークン、API リクエストのデータにサードパーティプラグインとそのスキルの名前が含まれる。これらの名前を含めないようにするには `0` を設定する。v2.1.346 以降は、モデルに提示されたツールの名前も OpenTelemetry のトレーススパンに含める（changelog）。 |
| `OTEL_LOG_SYSTEM_PROMPTS` | （v2.1.346）ターミナルと SDK のセッションで、カスタムシステムプロンプトと追記したシステムプロンプトを OpenTelemetry のトレーススパンに含める。デフォルトはオフ（changelog による情報で、環境変数のドキュメントにはまだ載っていない） |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` | `1` を設定すると、プロキシが圧縮レスポンスを途中で終わらせる場合に、非圧縮のモデルレスポンスを要求する。セルフホストランナーや Remote Control では非推奨。プロジェクト設定とローカル設定では無視される（v2.1.331） |

> **Agent Platform（Vertex AI）とゲートウェイでの `ENABLE_TOOL_SEARCH`**: v2.1.221 より前は、`ENABLE_TOOL_SEARCH=true` を設定しない限り Google Cloud の Agent Platform ではツール検索がオフだった。現在は同プラットフォームで Claude Opus 4.5、Sonnet 4.5、Haiku 4.5 以降のモデルに対して有効である（それ以前のモデルはすべての MCP ツールを事前に読み込み、`true` を設定しても変わらない）。ツール検索はデフォルトで有効で、v2.1.304 以降はカスタムの `ANTHROPIC_BASE_URL` ゲートウェイ経由でも有効になる（v2.1.305 以降、ツール検索を 400 または 422 で拒否するゲートウェイに対してはツール検索なしで再試行される）。すべてのツールを事前に読み込むには `ENABLE_TOOL_SEARCH=false` を設定する。

---

## クイックリファレンス

### 最もよく使うコマンド

```bash
# 対話セッション
claude

# サッと質問
claude -p "how do I..."

# 会話を継続
claude -c

# ファイルを処理
cat file.py | claude -p "review this"

# スクリプト用の JSON 出力
claude -p --output-format json "query"
```

### フラグの組み合わせ

| ユースケース | コマンド |
|-------------|----------|
| 簡易コードレビュー | `cat file \| claude -p "review"` |
| 構造化出力 | `claude -p --output-format json "query"` |
| 安全な探索 | `claude --permission-mode plan` |
| 安全装置付き自律実行 | `claude --permission-mode auto` |
| CI/CD 連携 | `claude -p --max-turns 3 --output-format json` |
| 作業の再開 | `claude -r "session-name"` |
| カスタムモデル | `claude --model opus "complex task"` |
| 最小モード | `claude --bare "quick query"` |
| 予算上限付き実行 | `claude -p --max-budget-usd 2.00 "analyze code"` |

---

## トラブルシューティング

### コマンドが見つからない

**問題:** `claude: command not found`

**対処法:**
- Claude Code をインストール: `curl -fsSL https://claude.ai/install.sh | bash`（ネイティブ、推奨）または `npm install -g @anthropic-ai/claude-code`
- PATH に `~/.local/bin`（ネイティブインストール）または npm のグローバル bin ディレクトリが含まれていることを確認
- `claude doctor` を実行

### API キーの問題

**問題:** 認証に失敗する

**対処法:**
- API キーを設定: `export ANTHROPIC_API_KEY=your-key`
- キーが有効でクレジットが十分か確認
- 要求モデルに対するキー権限を確認

### セッションが見つからない

**問題:** セッションを再開できない

**対処法:**
- 利用可能なセッションを一覧表示し、正しい名前／ID を確認
- セッションは一定期間使用しないと失効する場合がある
- `-c` で直近のセッションを継続する

### 出力フォーマットの問題

**問題:** JSON 出力が壊れている

**対処法:**
- `--json-schema` で構造を強制する
- プロンプト内に明示的な JSON 指示を含める
- プロンプトで JSON を要求するだけでなく `--output-format json` を使用する

### 権限拒否

**問題:** ツール実行がブロックされる

**対処法:**
- `--permission-mode` 設定を確認
- `--allowedTools` と `--disallowedTools` フラグを見直す
- 自動化用途では（注意のうえ）`--dangerously-skip-permissions` を使用

---

## 追加リソース

- **[公式 CLI リファレンス](https://code.claude.com/docs/en/cli-reference)** - 完全なコマンドリファレンス
- **[ヘッドレスモードのドキュメント](https://code.claude.com/docs/en/headless)** - 自動実行
- **[スラッシュコマンド](../01-slash-commands/)** - Claude 内のカスタムショートカット
- **[メモリガイド](../02-memory/)** - CLAUDE.md による永続コンテキスト
- **[MCP プロトコル](../05-mcp/)** - 外部ツール連携
- **[高度な機能](../09-advanced-features/)** - プランニングモード、拡張思考
- **[サブエージェントガイド](../04-subagents/)** - 委譲によるタスク実行

---

*[Claude How To](../) ガイドシリーズの一部*

---

**最終更新**: 2026 年 11 月 13 日
**Claude Code バージョン**: 2.1.323
**出典**:
- https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-messages
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/changelog
- https://www.anthropic.com/news/claude-opus-4-7
- https://github.com/anthropics/claude-code/releases/tag/v2.1.113
- https://github.com/anthropics/claude-code/releases/tag/v2.1.116
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.118
- https://github.com/anthropics/claude-code/releases/tag/v2.1.119
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/troubleshoot-install#command-not-found-claude-after-installation
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/changelog#2-1-302
- https://github.com/anthropics/claude-code
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/mcp#configure-tool-search
- https://code.claude.com/docs/en/mcp#tool-search-through-a-gateway
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/monitoring-usage#cost-counter
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
- https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
- https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region
- https://platform.claude.com/docs/en/about-claude/model-deprecations
**対応モデル**: Claude Fable 5.2、Claude Fable 5.1、Claude Fable 5、Claude Opus 5.5、Claude Opus 5、Claude Sonnet 5.5、Claude Sonnet 5、Claude Sonnet 4.6、Claude Opus 4.8、Claude Haiku 5.5、Claude Haiku 4.5
