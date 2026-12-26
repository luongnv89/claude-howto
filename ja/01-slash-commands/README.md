<!-- i18n-source: 01-slash-commands/README.md -->
<!-- i18n-source-sha: d17d515 -->
<!-- i18n-date: 2026-04-27 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# スラッシュコマンド

## 概要

スラッシュコマンドは、対話セッション中に Claude の動作を制御するためのショートカットである。次のようないくつかの種類がある:

- **組み込みコマンド**: Claude Code が提供する（`/help`、`/clear`、`/model`）
- **スキル**: ユーザーが `SKILL.md` ファイルとして定義するコマンド（`/optimize`、`/pr`）
- **プラグインコマンド**: インストール済みプラグインから提供されるコマンド（`/frontend-design:frontend-design`）
- **MCP プロンプト**: MCP サーバーから提供されるコマンド（`/mcp__github__list_prs`）

> **注意**: カスタムスラッシュコマンドはスキルに統合された。`.claude/commands/` のファイルは引き続き動くが、現在は `.claude/skills/` のスキル方式が推奨である。どちらも `/command-name` のショートカットを作る。完全なリファレンスは [スキルガイド](../03-skills/) を参照。

## 組み込みコマンドリファレンス

組み込みコマンドはよく使うアクションのショートカットである。**60 種類以上の組み込みコマンド**と **約 20 の同梱スキル**が利用できる。Claude Code 上で `/` をタイプすると一覧が出る。`/` の後に文字を続けるとフィルタできる。

| コマンド | 用途 |
|---------|------|
| `/access` | claude.ai アカウントが参加している検証プログラム（Cyber Verification Program など）の読み取り専用リストを開く。Claude サブスクリプションが必要 |
| `/add-dir <path>` | 作業ディレクトリを追加 |
| `/agents` | 現在は動作するコマンドではない。対話型ウィザードは v2.1.198 で削除され、v2.1.281 以降 `/agents` は `/` メニューにも `/help` にも表示されない — 入力してもウィザードの移動先が説明されるだけ。サブエージェントの作成や管理は Claude に依頼するか、`.claude/agents/` のファイルを直接編集する |
| `/branch [name]` | この時点の会話のコピーに切り替える。元の会話は保持される（`/resume` で戻れる） |
| `/fork [prompt]` | 現在の会話を新しい**バックグラウンドセッション**にコピーし、こちらではそのまま作業を続ける。以降の 2 つは互いに独立し、コピーは `claude agents` に独自の行を持つ（v2.1.212+）。コピーがその場で編集する場合を除き、Claude Code はコードを変更する前に専用のワークツリーを作成するようコピーに指示する（この分離の指示には v2.1.221+ が必要） |
| `/subtask <task>` | 会話全体を引き継ぐ**フォークされたサブエージェント**を起動し、自分は作業を続けながらタスクを任せる。完了すると結果がこの会話に返る（v2.1.212+） |
| `/btw <question>` | Claude がメインタスクを進めている間に、メイン会話のコンテキストを汚さず一時的なサイド質問をする |
| `/chrome` | Chrome ブラウザ統合を設定 |
| `/clear` | 会話をクリア（エイリアス: `/reset`、`/new`） |
| `/color [color\|default]` | プロンプトバーの色を設定 |
| `/compact [instructions]` | 任意のフォーカス指示を付けて会話を圧縮 |
| `/config` | 設定を開く（エイリアス: `/settings`） |
| `/context` | コンテキスト使用量をカラーグリッドで可視化 |
| `/copy [N]` | アシスタントの応答をクリップボードにコピー。`w` でファイル書き出し |
| `/cost` | `/usage` のタイピング用エイリアス — コストタブを開く（v2.1.118+） |
| `/desktop` | Desktop アプリで継続（エイリアス: `/app`）。Claude サブスクリプションでは、セッションを保存してアプリで開き、CLI を終了する。Claude Console アカウントまたは API キーでは、アプリで何を開くか（セッションのコピーや新しいセッションなど）を尋ねる。これには v2.1.347 以降（フィーチャーフラグの取得が有効な場合は v2.1.339 以降）が必要で、LLM ゲートウェイ経由では利用できない。サードパーティプロバイダーと Claude apps gateway セッションでは利用できない（[Desktop のドキュメント](https://code.claude.com/docs/en/desktop#coming-from-the-cli)） |
| `/diff` | 未コミット変更のインタラクティブ差分ビューア |
| `/doctor` | インストール状態を診断 — Claude が応答中でも開ける。バンドルスキルであり、Claude がセットアップを点検して修正を提案し、確認後に適用する（読み取り専用の診断は `claude doctor`） |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | 矢印キーのスライダーで思考量を設定。レベル: `low` → `medium` → `high` → `xhigh`（v2.1.111 で追加）→ `max`。デフォルトは、Opus 5.5 以降（v2.1.354 以降、ほとんどのプランとプロバイダーで Opus 5.6 がデフォルトモデル）、Sonnet 5.5 以降、Haiku 5.5、Fable 5.2 では `medium`、Fable 5.1、Fable 5、Opus 5、Sonnet 5、Opus 4.8 では `high`、Opus 4.7 では `xhigh`。`xhigh` には Fable 5.2、Fable 5.1、Fable 5、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8、Opus 4.7 のいずれかが必要。`max` は Fable 5.2、Fable 5.1、Fable 5、Opus 5.5 以降、Sonnet 5.5 以降、Haiku 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6、Sonnet 4.6 で使える。`/effort` がモデルごとの設定になる前に保存したレベルは、Opus 5.5 のような新しくリリースされたモデルには適用されない（v2.1.280）。Opus 5.5 または Sonnet 5.5 用に保存したレベルも、Opus 5.6 や Sonnet 5.6 には引き継がれない（v2.1.354、changelog）。現在のセッションに限ってレベルを 1 段階動かすには、`Shift+Up` または `Shift+Down` を押すか、`Ctrl+X` に続けて `=` または `-` を押す（[要件](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)）。スライダーには **Ultracode** の切り替え（Tab、または `/effort ultracode [on\|off]`）もある。これはモデルの effort レベルではなく、セッションの effort レベルがどれであっても、そのレベルのまま Claude に動的ワークフロー（dynamic workflows）をオーケストレートさせるものである。v2.1.284 以降は `xhigh` を強制せず、レベルを変更してもオンのまま維持される。`/effort ultracode` はそのセッションの間だけ有効で、`ultracode` 設定を使うと永続化できる。Claude の作業中に実行した場合、新しいレベルは次のメッセージから適用される。現在のターンの中で切り替えるには、Claude がツール呼び出しを実行している間にメッセージ（`keep going` など）をキューに入れる |
| `/exit` | REPL を終了（エイリアス: `/quit`） |
| `/export [filename]` | 現在の会話をファイルまたはクリップボードにエクスポート |
| `/extra-usage` | レート制限の追加使用量を設定 |
| `/fast [on\|off]` | 高速モードを切り替え |
| `/feedback` | フィードバックを送信 |
| `/focus` | フォーカスビューを切り替え（v2.1.110 で追加。フォーカス切替は `Ctrl+O` から本コマンドへ移行） |
| `/help` | ヘルプを表示 |
| `/hooks` | フック設定を表示 |
| `/ide` | IDE 統合を管理 |
| `/init` | `CLAUDE.md` を初期化。インタラクティブフローには `CLAUDE_CODE_NEW_INIT=1` を設定 |
| `/insights` | セッション分析レポートを生成 |
| `/install-github-app` | GitHub Actions アプリをセットアップ |
| `/install-slack-app` | Slack アプリをインストール |
| `/keybindings` | キーバインド設定を開く |
| `/fewer-permission-prompts` | 直近の Bash／MCP ツール呼び出しを分析し、優先度の高い許可リストを `.claude/settings.json` に追加して権限プロンプトを減らす（v2.1.111 で追加） |
| `/login` | Anthropic アカウントを切り替え |
| `/logout` | Anthropic アカウントからサインアウト |
| `/mcp` | MCP サーバーと OAuth を管理 |
| `/memory` | `CLAUDE.md` を編集、自動メモリを切り替え |
| `/mobile` | モバイルアプリの QR コード（エイリアス: `/ios`、`/android`） |
| `/model [model]` | モデル選択。左右キーで思考量を変更。v2.1.336 以降は使用中のものを除いて提供終了したモデルを表示せず、v2.1.339 以降は Bedrock、Vertex、Foundry で Haiku 5.5 を表示する（いずれも changelog による情報。モデル設定のドキュメントによれば、これらでは `haiku` エイリアスは引き続き Haiku 4.5 に解決される）。v2.1.345 以降は、Bedrock と Vertex では `ANTHROPIC_DEFAULT_OPUS_MODEL` などの設定で固定したバージョンより古いバージョンも表示し（独自のリストを設定するには `modelPicker` を使う）、Bedrock、Vertex、Foundry では、アカウントで利用できないモデルを選んだままにしたり、使用中のモデルの他のバージョンを隠したりしなくなった（changelog） |
| `/output-style [name]` | 出力スタイルの一覧表示と切り替え（v2.1.91 で削除された後、v2.1.269 で再追加）。引数なしで実行するとスタイルを一覧表示し、現在のものを示す。headless と Remote Control のセッションでも動作し、選択内容は `.claude/settings.local.json` に保存される |
| `/passes` | Claude Code 無料 1 週間を共有 |
| `/permissions` | 権限を表示／更新（エイリアス: `/allowed-tools`） |
| `/plan [description]` | プランモードに入る |
| `/plugin` | プラグインを管理 |
| `/proactive` | `/loop` のエイリアス（v2.1.105 で追加） |
| `/powerup` | アニメーション付きデモのインタラクティブレッスンで機能を発見 |
| `/privacy-settings` | プライバシー設定（Pro／Max／Ultra のみ） |
| `/changelog` | バージョンごとのリリースノートを閲覧・検索する（v2.1.345+）。エイリアス: `/release-notes`（このコマンドの旧名） |
| `/recap` | セッションへ戻ってきた際にセッションのおさらい／要約を表示（v2.1.108 で追加） |
| `/reload-plugins` | アクティブなプラグインをリロード。v2.1.221 以降、ほとんどのインストールは即座に有効化されるため、インストール要約に `Run /reload-plugins to activate.` と表示された場合にのみ必要。シェルからインストールしたプラグインについて、[プラグインのインストールのドキュメント](https://code.claude.com/docs/en/plugins/install#install-from-your-shell)では新しいセッションを開始するか、すでに開いているセッションで `/reload-plugins` を実行するよう案内している。一方 changelog v2.1.339 では、開いているセッションが新たにインストールされたプラグインを自動で読み込むようになったとしている |
| `/remote-control` | claude.ai からのリモート制御（エイリアス: `/rc`）。[Remote Control のドキュメント](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session)は、`/remote-control My Project` のように渡した名前がセッションのタイトルになるとしている。changelog v2.1.347 は、`/remote-control <message>` が Remote Control をオンにしてそのメッセージを Claude に送り、セッション名は `/rename` で付け、`/remote-control off` でオフにするとしている |
| `/remote-env` | デフォルトのリモート環境を設定 |
| `/rename [name]` | セッションをリネーム |
| `/resume [session]` | 会話を再開（エイリアス: `/continue`） |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | `/code-review` のエイリアス（v2.1.223）。現在の diff、または渡した PR 番号・ブランチ・パスをレビューする（例: `/review 1234`）。同じ effort レベルとフラグを受け付ける。レベルを省略すると、直前に入力した `low`〜`max` のレベルを再利用する |
| `/rewind` | 会話やコードを巻き戻す（エイリアス: `/checkpoint`、`/undo`） |
| `/sandbox` | サンドボックスモードを切り替え |
| `/schedule [description]` | クラウドのスケジュールタスクを作成／管理 |
| `/security-review` | ブランチをセキュリティ脆弱性の観点で分析 |
| `/skills` | 利用可能なスキルを一覧表示 |
| `/stats` | `/usage` のタイピング用エイリアス — 統計タブ（日次使用量、セッション、ストリーク）を開く（v2.1.118+） |
| `/stickers` | Claude Code のステッカーが入手可能か確認 |
| `/status` | バージョン、モデル、アカウントを表示 |
| `/statusline` | ステータスラインを設定 |
| `/tasks` | バックグラウンドタスクを一覧／管理。v2.1.329 以降は、このセッションのスケジュールタスク、`/loop` のウェイクアップ、ゴール、この会話のフォークも一覧表示し、`x` で確認のうえ 1 つを停止できる（changelog に記載された内容で、コマンドリファレンスにはまだ載っていない） |
| `/team-onboarding` | 過去 30 日間の Claude Code のセッション、コマンド、MCP 利用状況からチームメイト向けランプアップガイドを生成する。Team / Enterprise プランでは共有リンクも返す（v2.1.101 で新規） |
| `/terminal-setup` | ターミナルのキーバインドを設定 |
| `/theme` | テーマピッカーを開く／カスタムテーマを管理（v2.1.118）。カスタムテーマは `~/.claude/themes/<name>.json` に JSON で定義 |
| `/tui [classic\|fullscreen]` | ターミナル UI のレンダラーを設定して再起動する（`fullscreen` でちらつきのない描画）。`classic`（v2.1.327+）または `default` でクラシックレンダラーを選択する。引数なしの `/tui` は現在のレンダラーを表示（v2.1.110 で追加） |
| `/ultrareview` | マルチエージェント分析による包括的なクラウドベースのコードレビュー（v2.1.111 で追加）。現在の推奨呼び出しは `/code-review ultra` で、`/ultrareview` はそのエイリアスとして残っている。Pro、Max、Ultra では 3 回まで無料、以降は使用クレジットが必要 |
| `/upgrade` | 上位プランへのアップグレードページを開く |
| `/usage` | 正式な使用状況ダッシュボード（v2.1.118）— プラン使用量制限、レート制限、コスト、日次セッション統計を統合。`/cost` と `/stats` は特定のタブを開くタイピング用エイリアス |
| `/voice` | プッシュトゥトーク音声入力を切り替え |

### 同梱スキル

これらのスキルは Claude Code に同梱され、スラッシュコマンドのように呼び出せる:

| スキル | 用途 |
|-------|------|
| `/batch <instruction>` | ワークツリーを使った大規模並列変更をオーケストレートする |
| `/claude-api` | プロジェクトの言語に応じた Claude API リファレンスを読み込む |
| `/debug [description]` | デバッグログを有効化 |
| `/loop [interval] [prompt]` | プロンプトを定期的に繰り返し実行 |
| `/eval-builder [question]` | リポジトリの過去のバグで `/code-review` をテストし、その結果から `REVIEW.md` を調整する。または Claude Approvals のカスタム分類器をテストする。パブリックベータ。[eval-builder のドキュメント](https://code.claude.com/docs/en/eval-builder)によると、Claude サブスクリプションでのサインイン、Claude Code v2.1.346 以降、フィーチャーフラグの取得が必要。changelog v2.1.347 は `/eval-builder` をそのリリースで追加されたもの（有料 Claude プランでベータ）として記載している |
| `/simplify [focus]` | 変更されたファイルをコード品質の観点でレビュー |

### 非推奨コマンド

| コマンド | ステータス |
|---------|----------|
| `/pr-comments` | v2.1.91 で削除 — Claude に直接 PR コメントを見るよう依頼する |
| `/vim` | v2.1.92 で削除 — /config → エディタモードを使う |
| `/design consent`、`/design revoke`、`/design-login` | v2.1.349 で削除 — スタンドアロンの Claude Design が終了し、`/design-sync` にもこれらは不要になった |
| `/advisor` | 非推奨。Claude サブスクリプションと Console アカウントでは 2027 年 1 月 5 日（UTC）に無効になる。AWS Marketplace 経由で請求される Enterprise 組織、および v2.1.353 以降の Claude Platform on AWS と Claude Models on Google Cloud（Anthropic managed）では 2027 年 1 月 20 日（UTC）に無効になる。[advisor のドキュメント](https://code.claude.com/docs/en/advisor)は、代わりに `/model` で強力なモデルを 1 つ選ぶことを推奨している。無効化後も advisor を使い続けるには、`CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1`（v2.1.353 以降）を設定して Claude Code を再起動する |

### 直近の変更点

- `/fork` と `/subtask` は **v2.1.212** で役割が入れ替わった。`/fork` は現在、会話を新しい独立したバックグラウンドセッションにコピーする。以前のフォークされたサブエージェントの動作は、新しい `/subtask` コマンドに移った。履歴: `/fork` は v2.1.77 から v2.1.161 まで `/branch` のエイリアスで、v2.1.161 から v2.1.211 まではフォークされたサブエージェントを起動していた（現在 `/subtask` が行う動作）。エージェントビューをオフにすると `/subtask` は利用できず、`/fork` はフォークされたサブエージェントの動作を維持する
- `/output-style` は削除（v2.1.91）された後、**v2.1.269 で再追加**され、v2.1.278 では再び利用可能なコマンドである。headless と Remote Control のセッションでも動作する。出力スタイル自体は `/config` または `outputStyle` 設定でも引き続き利用できる
- `/review` が `/code-review` の完全なエイリアスになった — ターゲット、effort レベル、フラグはすべて同じ（v2.1.223）。履歴: v2.1.186 でまず `/code-review medium` エンジンに移行したが、当時は PR 専用だった
- `/effort` コマンドを追加。`max` レベルは Opus 4.6 以降で使える（当初は Opus 4.6 限定）
- プッシュトゥトーク音声入力の `/voice` コマンドを追加
- スケジュールタスクの作成／管理用の `/schedule` コマンドを追加
- プロンプトバーをカスタマイズする `/color` コマンドを追加
- /pr-comments を v2.1.91 で削除 — Claude に直接 PR コメントを見るよう依頼する
- /vim を v2.1.92 で削除 — /config → エディタモードを使う
- `/ultraplan` は v2.1.222 で削除された — 代わりにプランモードを使う
- インタラクティブな機能レッスン用に /powerup を追加
- サンドボックスモード切替用に /sandbox を追加
- `/model` ピッカーが、生のモデル ID ではなく可読ラベル（例: "Sonnet 4.6"）を表示するようになった
- `/resume` が `/continue` エイリアスに対応
- MCP プロンプトが `/mcp__<server>__<prompt>` コマンドとして利用可能（[MCP プロンプトをコマンドとして使う](#mcp-プロンプトをコマンドとして使う) を参照）
- チームメイト向けランプアップガイドを自動生成する `/team-onboarding` を追加（v2.1.101）
- ちらつきのないフルスクリーン TUI 描画用に `/tui` コマンドを追加（v2.1.110）
- フォーカスビュー切替用に `/focus` コマンドを追加。`Ctrl+O` は詳細トランスクリプトの切替のみに（v2.1.110）
- セッションコンテキストのおさらいを手動で発火する `/recap` コマンドを追加（v2.1.108）
- `/undo` を `/rewind` のエイリアスとして追加（v2.1.108）。現在も `/checkpoint` と並ぶ `/rewind` のエイリアスである
- `/proactive` を `/loop` のエイリアスとして追加（v2.1.105）
- `/effort` がインタラクティブな矢印キースライダーを獲得し、`high` と `max` の間に新しい `xhigh` レベルを追加。Opus 4.7 プランではデフォルト思考量が `xhigh` に引き上げられた（v2.1.111）。デフォルトは Opus 4.8 では `high`（v2.1.154）、Opus 5 でも `high`（v2.1.219）、Opus 5.5 以降では `medium` である
- 包括的なクラウドベースのマルチエージェントコードレビュー用に `/ultrareview` を追加（v2.1.111）。v2.1.223 で `/code-review ultra` が推奨の呼び出しとなり、`/ultrareview` はエイリアスとして残った
- Bash／MCP ツール呼び出しを分析し、`.claude/settings.json` の許可リストで権限プロンプトを減らす `/fewer-permission-prompts` を追加（v2.1.111）
- Opus 4.7 を利用する Max サブスクライバについて、Auto モードに `--enable-auto-mode` フラグが不要になった（v2.1.112）
- `/schedule`、権限プロンプト、`/loop` のクラウド提案の表記が "routine" や "cloud schedule" ではなく "cloud scheduled task" になった。`/routines` は引き続き使える（v2.1.332）
- リストのモデルが 25 個を超えると、`/model` に名前とモデル ID で絞り込める検索ボックスが付く。`s` と数字キーを使うには ↓ を押す（v2.1.334）
- `/desktop` と `claude --desktop` が Windows Arm64 のコンピューター（v2.1.334）と Linux デスクトップ（v2.1.335）で動作するようになった
- Tab で `/model`、`/effort`、`/mcp`、`/advisor`、`/tui`、`/color` の引数を補完できる。これらと `/plugin`、`/config` のメニューでは、矢印キーで行に移動しない限り、Enter は入力した内容を実行する（v2.1.335）
- サーバー名を指定しない `/mcp enable` と `/mcp disable` は、ターミナルで MCP 画面を開く。`all` と入力するとすべてのサーバーを変更できる（v2.1.335）
- ターミナルセッションでは `/plugin install` が git アドレス（GitHub の `owner/repo`、ユーザー名を含まない `https://` のクローン URL、または `git@` アドレス）を受け付け、確認ステップなしでインストールするため、先にプラグインのソースを読むこと（v2.1.337）。`/plugin install <plugin>@<marketplace>` と入力するか、コマンドの候補リストからプラグインを選ぶと、確認ステップなしでユーザースコープにインストールされる（v2.1.339）
- `/release-notes` は `/changelog` になった。前回のアップデート以降の新機能を表示し、検索もできる。旧名も引き続き使える（v2.1.345）

### `/team-onboarding` — チームメイト向けランプアップガイド

> **v2.1.101 で新規追加**

`/team-onboarding` を使うと、プロジェクトのローカルな Claude Code 利用状況からチームメイト向けランプアップガイドを生成できる。Claude は過去 30 日間のセッション、コマンド、MCP サーバーの利用状況を分析し、新しい開発者がすぐに生産的になれるオンボーディングガイドを作成する。Team / Enterprise プランの claude.ai 契約者には、Claude Code で直接開ける共有リンクも返す。

組み込みコマンドであり、インストール作業は不要である。

**使い方:**

```bash
claude /team-onboarding
```

生成されるガイドは次の情報をもとに作られる:

- 最近のセッションで繰り返し現れるワークフロー
- よく実行するコマンド
- 利用している [MCP サーバー](../05-mcp/README.md)

**提供開始:** Claude Code v2.1.101（2026 年 4 月 11 日）に同梱。

## カスタムコマンド（現在はスキル）

カスタムスラッシュコマンドは **スキルに統合された**。どちらの方式でも `/command-name` で呼び出せるコマンドを作成できる:

| 方式 | 配置場所 | ステータス |
|------|---------|----------|
| **スキル（推奨）** | `.claude/skills/<name>/SKILL.md` | 現行標準 |
| **レガシーコマンド** | `.claude/commands/<name>.md` | 引き続き動作 |

スキルとコマンドが同じ名前で存在する場合、**スキルが優先される**。例えば `.claude/commands/review.md` と `.claude/skills/review/SKILL.md` の両方が存在すれば、スキル版が使われる。

### 移行パス

既存の `.claude/commands/` のファイルは、変更なしで動作し続ける。スキルへ移行するには:

**変更前（コマンド）:**
```
.claude/commands/optimize.md
```

**変更後（スキル）:**
```
.claude/skills/optimize/SKILL.md
```

### なぜスキルなのか

スキルはレガシーコマンドにはない次の機能を提供する:

- **ディレクトリ構造**: スクリプト、テンプレート、参照ファイルをまとめられる
- **自動起動**: 関連性があるとき Claude が自動でスキルを発動できる
- **起動制御**: ユーザー、Claude、両者のうち誰が起動できるかを選べる
- **サブエージェント実行**: `context: fork` で隔離されたコンテキストでスキルを実行できる
- **段階的開示**: 必要なときだけ追加ファイルをロードする

### スキルとしてカスタムコマンドを作成する

`SKILL.md` を含むディレクトリを作る:

```bash
mkdir -p .claude/skills/my-command
```

**ファイル:** `.claude/skills/my-command/SKILL.md`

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

### フロントマターリファレンス

| フィールド | 用途 | デフォルト |
|----------|------|----------|
| `name` | コマンド名（`/name` になる） | ディレクトリ名 |
| `description` | 簡単な説明（Claude がいつ使うか判断する材料） | 最初の空でない行 |
| `argument-hint` | 自動補完用の想定引数 | なし |
| `allowed-tools` | 権限なしで使えるツール | 継承 |
| `model` | 使用する特定のモデル | 継承 |
| `disable-model-invocation` | `true` ならユーザーのみ起動可（Claude は不可） | `false` |
| `user-invocable` | `false` なら `/` メニューから隠す | `true` |
| `context` | `fork` に設定すると隔離サブエージェントで実行 | なし |
| `agent` | `context: fork` 利用時のエージェント種別 | `general-purpose` |
| `hooks` | スキル実行時に登録されるフック（任意のフックイベント。登録後はセッションの残りの間ずっと有効） | なし |

### 引数

コマンドは引数を受け取れる:

**`$ARGUMENTS` で全引数を受ける:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue by number
---

Fix issue #$ARGUMENTS following our coding standards
```

使い方: `/fix-issue 123` → `$ARGUMENTS` は "123" になる

**個別引数を `$0`、`$1` などで受ける:**

```yaml
---
name: review-pr
description: Review a PR with priority
---

Review PR #$0 with priority $1
```

使い方: `/review-pr 456 high` → `$0`="456"、`$1`="high"

v2.1.347 以降、`$N` は 1 桁の数字だけなので、11 番目以降の引数には `$ARGUMENTS[10]` を使います。1〜2 文字の大文字の直後に書いた `$N`（`ID$1` など）は書いたまま残るので、そこでは `$ARGUMENTS[1]` を使います（changelog）。[文字列置換](../03-skills/README.md#文字列置換)を参照してください。

### シェルコマンドによる動的コンテキスト

プロンプトの前に `` !`command` `` で bash コマンドを実行する:

> **注記（v2.1.299）**: `UserPromptSubmit` フックはコマンドが展開される前に実行されるため、プロンプトをブロックするフックはこれらの `!` コマンドの実行も止める。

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

### ファイル参照

`@` でファイル内容を埋め込む:

```markdown
Review the implementation in @src/utils/helpers.js
Compare @src/old-version.js with @src/new-version.js
```

v2.1.354 以降、`@` はプロジェクトの外を指すシンボリックリンクの一部を除外する。そのようなリンクを添付するには、リンク先のファイルに対する `Read` の allow ルールを追加する（changelog）。

## プラグインコマンド

プラグインはカスタムコマンドを提供できる:

```
/plugin-name:command-name
```

または、名前衝突がない場合はシンプルに `/command-name`。

**例:**
```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## MCP プロンプトをコマンドとして使う

MCP サーバーはプロンプトをスラッシュコマンドとして公開できる:

```
/mcp__<server-name>__<prompt-name> [arguments]
```

**例:**
```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### MCP 権限の構文

権限設定で MCP サーバーへのアクセスを制御する:

- `mcp__github` — GitHub MCP サーバー全体にアクセス
- `mcp__github__*` — すべてのツールにワイルドカードアクセス
- `mcp__github__get_issue` — 特定のツールにアクセス

> **v2.1.299+:** ルールは名前を指定したサーバーにのみ適用される — `mcp__github` は `github__x` や `github_` という名前のサーバーにはもう一致しない。正規化後の名前に `__` を含むサーバーには `mcp__<正規化後の名前全体>__*` と書く（サブエージェントの `tools:` リストも同様）。

## コマンドアーキテクチャ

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

## コマンドのライフサイクル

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

## このフォルダで提供するコマンド

これらのサンプルコマンドは、スキルとしても、レガシーコマンドとしてもインストールできる。

### 1. `/optimize` — コード最適化

パフォーマンス上の問題、メモリリーク、最適化の余地を分析する。

**使い方:**
```
/optimize
[Paste your code]
```

### 2. `/pr` — プルリクエスト準備

リント、テスト、コミットメッセージのフォーマットなど、PR 準備チェックリストを案内する。

**使い方:**
```
/pr
```

**スクリーンショット:**
![/pr](pr-slash-command.png)

### 3. `/generate-api-docs` — API ドキュメント生成

ソースコードから網羅的な API ドキュメントを生成する。

**使い方:**
```
/generate-api-docs
```

### 4. `/commit` — コンテキスト付き git コミット

リポジトリの動的コンテキストを含めて git コミットを作成する。

**使い方:**
```
/commit [optional message]
```

### 5. `/push-all` — ステージ・コミット・push

全変更をステージングし、コミットを作成し、安全性チェックを行ってリモートへ push する。

**使い方:**
```
/push-all
```

**安全性チェック:**
- シークレット: `.env*`、`*.key`、`*.pem`、`credentials.json`
- API キー: 実キーかプレースホルダかを判別
- 大きなファイル: Git LFS なしの `>10MB`
- ビルド成果物: `node_modules/`、`dist/`、`__pycache__/`

### 6. `/doc-refactor` — ドキュメント再構成

プロジェクトドキュメントを明瞭性とアクセシビリティの観点で再構成する。

**使い方:**
```
/doc-refactor
```

### 7. `/setup-ci-cd` — CI/CD パイプライン設定

品質保証のために pre-commit フックと GitHub Actions を導入する。

**使い方:**
```
/setup-ci-cd
```

### 8. `/unit-test-expand` — テストカバレッジ拡充

未テストの分岐とエッジケースを狙ってテストカバレッジを高める。

**使い方:**
```
/unit-test-expand
```

## インストール

### スキルとして（推奨）

スキルディレクトリにコピーする:

```bash
# skills ディレクトリを作成
mkdir -p .claude/skills

# 各コマンドファイルごとにスキルディレクトリを作成
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### レガシーコマンドとして

commands ディレクトリにコピーする:

```bash
# プロジェクト全体（チーム向け）
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/

# 個人利用
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/
```

## 自前のコマンドを作る

### スキルテンプレート（推奨）

`.claude/skills/my-command/SKILL.md` を作成する:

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

### ユーザーのみが起動可能なコマンド（自動起動なし）

副作用があり、Claude に自動で発火させたくないコマンド向け:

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

## ベストプラクティス

| やる | やらない |
|------|---------|
| 動詞中心の明確な名前を使う | 一回限りのタスクをコマンドにする |
| 起動条件付きの `description` を含める | コマンド内に複雑なロジックを組む |
| 単一タスクに絞ったコマンドにする | 機微情報をハードコードする |
| 副作用がある場合は `disable-model-invocation` を使う | description フィールドを省く |
| 動的コンテキストには `!` プレフィックスを使う | Claude が現在の状態を知っている前提にする |
| 関連ファイルはスキルディレクトリで整理する | すべてを 1 ファイルに詰め込む |

## トラブルシューティング

### コマンドが見つからない

**対処:**
- ファイルが `.claude/skills/<name>/SKILL.md` または `.claude/commands/<name>.md` に置かれているか確認
- フロントマターの `name` フィールドが期待するコマンド名と一致するか確認
- Claude Code セッションを再起動
- `/help` で利用可能なコマンドを確認

### コマンドが期待通りに動かない

**対処:**
- 指示をより具体的にする
- スキルファイルに例を含める
- bash コマンドを使う場合は `allowed-tools` を確認
- まずは単純な入力でテストする

### スキルとコマンドが衝突する

同じ名前で両方が存在する場合、**スキルが優先される**。どちらかを削除またはリネームする。

## 関連ガイド

- **[スキル](../03-skills/)** — スキルの完全リファレンス（自動起動される機能）
- **[メモリ](../02-memory/)** — CLAUDE.md による永続コンテキスト
- **[サブエージェント](../04-subagents/)** — 委任型 AI エージェント
- **[プラグイン](../07-plugins/)** — まとめられたコマンド集
- **[フック](../06-hooks/)** — イベント駆動の自動化

## 追加のリソース

- [公式インタラクティブモードドキュメント](https://code.claude.com/docs/en/interactive-mode) — 組み込みコマンドリファレンス
- [公式スキルドキュメント](https://code.claude.com/docs/en/skills) — スキルの完全リファレンス
- [CLI リファレンス](https://code.claude.com/docs/en/cli-reference) — コマンドラインオプション

---

**最終更新**: 2026 年 11 月 1 日
**Claude Code バージョン**: 2.1.316
**Sources**:
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/output-styles
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/changelog
- https://github.com/anthropics/claude-code/releases/tag/v2.1.118
- https://github.com/anthropics/claude-code/releases/tag/v2.1.116
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/permissions#mcp
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/fullscreen
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/eval-builder
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
**Compatible Models**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

*[Claude How To](../) ガイドシリーズの一部*
