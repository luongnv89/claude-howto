<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../resources/logos/claude-howto-logo.svg">
</picture>

# CLI Reference

## Overview

The Claude Code CLI (Command Line Interface) is the primary way to interact with Claude Code. It provides powerful options for running queries, managing sessions, configuring models, and integrating Claude into your development workflows.

## Architecture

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

## Runtime & Packaging

Since **v2.1.113**, the Claude Code CLI launches a **native per-platform binary** (macOS, Linux, Windows) via optional npm dependencies. The binary is matched to your OS and architecture at install time — the older bundled-JavaScript runtime is no longer the default on macOS or Linux.

The **recommended install** is the native installer (`curl -fsSL https://claude.ai/install.sh | bash`; on Windows `irm https://claude.ai/install.ps1 | iex`). npm installation is deprecated in the official README; prefer the native installer, Homebrew (`brew install --cask claude-code`) or WinGet (`winget install Anthropic.ClaudeCode`). For reference, `npm install -g @anthropic-ai/claude-code` (Node.js 22+) installs the same native binary through a per-platform optional dependency. On npm 12, which skips Claude Code's postinstall step by default, that install ends with `Error: claude native binary not installed.` — switch to the native installer or follow [Fix an npm 12 install](https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install).

**Download host** (v2.1.116+): native-binary artifacts are served from `https://downloads.claude.ai/claude-code-releases`.

> **Corporate / proxy users**: If your network requires an explicit allowlist, add `downloads.claude.ai` (and `https://downloads.claude.ai/claude-code-releases`) to your proxy egress rules. Environments that previously allowlisted only `storage.googleapis.com` or the npm registry will need to be updated or `claude update` and the initial install will fail. On Bedrock, Mantle, Vertex, and Foundry, Claude Code also loads model settings from a signed file on `downloads.claude.ai` (v2.1.311); set `CLAUDE_CODE_MODEL_CATALOG=off` to turn that off.

> **Proxy and TLS changes (v2.1.347–v2.1.353)**: TLS now refuses trusted root and intermediate certificates that aren't marked as a certificate authority, or that are limited to another use; reissue them and remove old copies (v2.1.347, breaking). Pro, Max and Ultra sessions with custom certificate or TLS settings now send some model requests to paths under `/v1/messages/`, and all paid subscriptions behind a proxy or custom CA will do so from January 5, 2027 or later, so proxy rules should match the `/v1/messages` prefix (v2.1.352). With `ANTHROPIC_AUTH_TOKEN` and a custom `ANTHROPIC_BASE_URL`, `x-api-key` is now set only by `ANTHROPIC_API_KEY`, `apiKeyHelper` or a custom header; set one if your proxy answers 401 (v2.1.353). These come from the changelog.

The older JavaScript bundle is still produced for Windows and for environments that pin to it; those installs continue to ship Glob and Grep as first-class tools (see the Glob/Grep footnote under [Tools](#tool--permission-management)).

## CLI Commands

| Command | Description | Example |
|---------|-------------|---------|
| `claude` | Start interactive REPL | `claude` |
| `claude "query"` | Start REPL with initial prompt | `claude "explain this project"` |
| `claude -p "query"` | Print mode - query then exit | `claude -p "explain this function"` |
| `cat file \| claude -p "query"` | Process piped content | `cat logs.txt \| claude -p "explain"` |
| `claude -c` | Continue most recent conversation | `claude -c` |
| `claude -c -p "query"` | Continue in print mode | `claude -c -p "check for type errors"` |
| `claude -r "<session>" "query"` | Resume session by ID or name | `claude -r "auth-refactor" "finish this PR"` |
| `claude update` | Update to latest version | `claude update` |
| `/restart` (slash command, alias `/update`) | Restart Claude Code and resume this session to apply an installed update. Pro, Max, and Ultra plans; native install on macOS or Linux, not WSL (v2.1.288+) | `/restart` |
| `/doctor` (slash command) | Diagnose installation, config, and plugin health. Since v2.1.116 it can be opened **while Claude is responding**, shows status icons inline, and accepts the `f` keypress to auto-fix detected issues. v2.1.178 refreshed the layout to a flat tree with clearer status icons and highlighted commands | run `/doctor` inside the REPL |
| `claude mcp` | Configure MCP servers (incl. `login`/`logout` for auth, v2.1.186+) | See [MCP documentation](../05-mcp/) |
| `claude mcp serve` | Run Claude Code as an MCP server | `claude mcp serve` |
| `claude agents` | Open the **Agent View** (Research Preview, v2.1.139+) — multi-session manager listing every Claude Code session with its status. See [Agent View](#agent-view-claude-agents-v21139) below. | `claude agents` |
| `claude auto-mode defaults` | Print auto mode default rules as JSON | `claude auto-mode defaults` |
| `claude auto-mode reset` | Restore default auto-mode configuration, with a confirmation prompt (`--yes` to skip) (v2.1.212) | `claude auto-mode reset --yes` |
| `claude remote-control` | Start a Remote Control server (server mode, no local interactive session; serves several sessions, `--capacity` default 32) | `claude remote-control --name "My Project"` |
| `claude --remote-control [name]` | Start an interactive session with Remote Control enabled (alias `--rc`) | `claude --rc` |
| `claude plugin` | Manage plugins (install, enable, disable) | `claude plugin install my-plugin` |
| `claude plugin init <name>` | Scaffold a new plugin at `~/.claude/skills/<name>/` (user-global) — auto-loads in the next session as `<name>@skills-dir`, no marketplace required (v2.1.157+) | `claude plugin init my-plugin` |
| `claude plugin tag [path]` | Create a `{name}--v{version}` release git tag for the plugin at `[path]`, validating that `plugin.json` and any enclosing marketplace entry agree (v2.1.118+) | `claude plugin tag ./my-plugin` |
| `claude install [version]` | Install a specific native-binary version. Accepts `stable`, `latest`, or an explicit version string | `claude install 2.1.131` |
| `claude purge [path]` | Delete all local Claude Code state for a project (transcripts, tasks, debug logs, file-edit history, prompt history, and `~/.claude.json` entry). Omit `[path]` for an interactive picker. Flags: `--dry-run` to preview, `-y/--yes` to skip confirmation, `-i/--interactive` to confirm each item, `--all` for every project (v2.1.126+) — renamed from `claude project purge` in v2.1.288; the old name still works and prints a notice | `claude purge ~/work/repo --dry-run` |
| `claude plugin prune` | Remove orphaned auto-installed plugin dependencies (parent plugin gone). `plugin uninstall --prune` does the same cascade after uninstalling a target (v2.1.121+) | `claude plugin prune` |
| `claude ultrareview [target]` | Run `/ultrareview` non-interactively. Prints findings to stdout, exits 0 on success / 1 on failure / 130 if interrupted with Ctrl-C. Use `--json` for raw payload, `--timeout <minutes>` to override the 45-minute default (since v2.1.260), and `--post` / `--no-post` to control whether findings are posted back to the PR. In a folder you haven't trusted it asks on a terminal and otherwise exits 1; in scripts and CI, append `--trust-workspace` after the target (v2.1.309+). **Requires Claude Code v2.1.227 or later** | `claude ultrareview 1234 --json --no-post` |
| `claude self-hosted-runner [setup\|doctor\|orchestrator]` | Start a runner that hosts Claude Code cloud sessions on your own machine or container. `setup` is a guided operator walkthrough, `doctor` diagnoses a deployed runner, `orchestrator` spawns on-demand runners (its `--shutdown-drain-sec`, v2.1.299, lets the in-flight poll and spawn hooks finish on SIGTERM). **Team and Enterprise plans; requires Claude Code v2.1.224 or later.** On Windows, startup requires an explicit `--base-dir` (v2.1.229). Since v2.1.307 checkout hooks are stopped after 30 minutes by default, which fails the session's setup; raise `--checkout-hook-timeout-min` or set it to `0`. Since v2.1.311, `--hold-idle-file <path>` and `--max-hold-min <n>` (default `1440`, `0` turns it off) keep an idle session while your host reports processes it left running | `claude self-hosted-runner setup` |
| `claude auth login` | Log in (supports `--email`, `--sso`). Since v2.1.126, accepts the OAuth code pasted into the terminal as a fallback when the browser callback can't reach localhost (WSL2, SSH, containers). If an Owner turned on sign-in from Claude Code for an organization managed in the Enterprise Admin Console, run it and select the organization in the browser; Claude Code then applies the organization's settings and uses its cloud provider or gateway, and the terminal shows `Signed in to the organization` (v2.1.330) | `claude auth login --email user@example.com` |
| `claude auth logout` | Log out of current account | `claude auth logout` |
| `claude auth status` | Check auth status (exit 0 if logged in, 1 if not); since v2.1.318 its output includes `loginExpiresAt`, the date a stored claude.ai sign-in ends | `claude auth status` |

## Core Flags

| Flag | Description | Example |
|------|-------------|---------|
| `-p, --print` | Print response without interactive mode | `claude -p "query"` |
| `-c, --continue` | Load most recent conversation | `claude --continue` |
| `-r, --resume` | Resume specific session by ID or name | `claude --resume auth-refactor` |
| `-v, --version` | Output version number | `claude -v` |
| `--system-prompt-snapshot off` | Render the system prompt fresh on every request instead of reusing the prompt recorded with the conversation. Useful while iterating on prompt text (v2.1.257+) | `claude --system-prompt-snapshot off` |
| `-w, --worktree` | Start in isolated git worktree. Accepts a GitLab merge-request URL as well as a GitHub PR URL since v2.1.233 | `claude -w` |
| `-n, --name` | Session display name | `claude -n "auth-refactor"` |
| `--from-pr <url-or-number>` | Resume sessions linked to a pull/merge request. Accepts GitHub (cloud + Enterprise), GitLab MR, and Bitbucket PR URLs since v2.1.119; previously GitHub.com only | `claude --from-pr 42` or `claude --from-pr https://gitlab.example.com/org/repo/-/merge_requests/17` |
| `--cloud [description\|session_id\|url]` | Create a cloud session on claude.ai with the given description, or attach to an existing one by session ID or claude.ai/code URL | `claude --cloud "implement API"` |
| `--remote "task"` | **Deprecated alias for `--cloud`**, including the existing-session form. Use `--cloud` instead | `claude --remote "implement API"` |
| `--remote-control, --rc` | Interactive session with Remote Control | `claude --rc` |
| `--teleport [session]` | Resume a web session locally. Bare form opens a picker of your web sessions; pass a session ID to resume that session directly. Requires a claude.ai subscription | `claude --teleport` |
| `--teammate-mode` | Agent team display mode | `claude --teammate-mode tmux` |
| `--bare` | Minimal mode (skip hooks, skills, plugins, MCP, auto memory, CLAUDE.md) | `claude --bare` |
| `--safe-mode` | Start with all customizations disabled (CLAUDE.md, plugins, skills, hooks, MCP) to isolate config problems; also `CLAUDE_CODE_SAFE_MODE=1` (v2.1.169) | `claude --safe-mode` |
| `--restricted` | Lock the session down for untrusted or shared use: removes the built-in command- and code-running tools and WebFetch, ignores user/project/local settings, confines file tools to the working directories, and refuses `bypassPermissions` and cloud sessions. Also `CLAUDE_CODE_RESTRICTED=1` (v2.1.248+) | `claude --restricted -p "summarize this repo"` |
| `--permission-mode auto` | Start in auto permission mode (replaces the removed `--enable-auto-mode` flag, gone since v2.1.111) | `claude --permission-mode auto` |
| `--channels` | Subscribe to MCP channel plugins. Entries must be tagged `plugin:<name>@<marketplace>`; bare names are rejected | `claude --channels plugin:discord@my-marketplace` |
| `--chrome` / `--no-chrome` | Enable/disable Chrome browser integration | `claude --chrome` |
| `--effort` | Set thinking effort level | `claude --effort high` |
| `--desktop` | Open the Claude desktop app on the current directory and exit (v2.1.285). With a Claude subscription, add `--continue` or `--resume <id>` to open that session there. With a Claude Console account or an API key, it needs v2.1.347 or later (or v2.1.339 or later with feature-flag fetching on) and isn't available through an LLM gateway. It isn't available on a third-party provider or a Claude apps gateway ([desktop docs](https://code.claude.com/docs/en/desktop#coming-from-the-cli)) | `claude --desktop --continue` |
| `--init` / `--init-only` | `--init` runs initialization (Setup) hooks before the session, print mode only; `--init-only` runs Setup and `SessionStart` hooks, then exits | `claude -p --init "query"` |
| `--maintenance` | Run maintenance (Setup) hooks before the session (print mode only) | `claude -p --maintenance "query"` |
| `--disable-slash-commands` | Disable all skills and slash commands | `claude --disable-slash-commands` |
| `--no-session-persistence` | Disable session saving (print mode) | `claude -p --no-session-persistence "query"` |
| `--exclude-dynamic-system-prompt-sections` | Exclude dynamic sections from the system prompt for better prompt cache hit rates | `claude -p --exclude-dynamic-system-prompt-sections "query"` |

### Restricted Mode (`--restricted`, v2.1.248+)

`--restricted` (or `CLAUDE_CODE_RESTRICTED=1`) is for running `claude` on behalf of someone whose input you do not control — an evaluation harness on a shared machine, a CI job triggered by an outside contributor, a demo box. It applies all of the following:

- **Removes the tools that run commands or code** — Bash, PowerShell, and the REPL — plus WebFetch, unless `--tools` explicitly names them.
- **Ignores user, project, and local settings files.** Managed settings and an explicit `--settings` file still apply, so an administrator keeps control while a checked-in `.claude/settings.json` cannot widen the sandbox.
- **Confines the file tools to the working directories**, so reads and writes cannot escape the paths you started in.
- **Refuses `bypassPermissions`**, whichever way it is requested.
- **Refuses to create cloud sessions**, so a restricted run cannot push work off the machine.

```bash
# Evaluation harness: no shell, no network fetches, no settings inheritance
claude --restricted -p "summarize the architecture of this repo"

# Same lockdown, but deliberately re-enable one tool
claude --restricted -p "check the linked RFC" --tools WebFetch
```

> **Note**: `--restricted` is a coarser lock than `--permission-mode`. It removes tools outright rather than prompting for them, so a restricted session cannot be widened from inside the session.

### Interactive vs Print Mode

```mermaid
graph LR
    A["claude"] -->|Default| B["Interactive REPL"]
    A -->|"-p flag"| C["Print Mode"]
    B -->|Features| D["Multi-turn conversation<br>Tab completion<br>History<br>Slash commands"]
    C -->|Features| E["Single query<br>Scriptable<br>Pipeable<br>JSON output"]
```

**Interactive Mode** (default):
```bash
# Start interactive session
claude

# Start with initial prompt
claude "explain the authentication flow"
```

**Print Mode** (non-interactive):
```bash
# Single query, then exit
claude -p "what does this function do?"

# Process file content
cat error.log | claude -p "explain this error"

# Chain with other tools
claude -p "list todos" | grep "URGENT"
```

## Model & Configuration

| Flag | Description | Example |
|------|-------------|---------|
| `--model` | Set model (sonnet, opus, haiku, or full name) | `claude --model opus` |
| `--fallback-model` | Automatic model fallback when the primary is overloaded/unavailable; configure up to three via the `fallbackModel` setting. Applies to interactive sessions too since v2.1.166 (previously print mode only) | `claude -p --fallback-model sonnet "query"` |
| `--agent` | Specify agent for session | `claude --agent my-custom-agent` |
| `--agents` | Define custom subagents via JSON | See [Agents Configuration](#agents-configuration) |
| `--effort` | Set effort level (low, medium, high, xhigh, max) | `claude --effort xhigh` |

### Model Selection Examples

```bash
# Use Opus for complex tasks (Opus 5.6 on most plans and providers since v2.1.354)
claude --model opus "design a caching strategy"

# Use Haiku for quick tasks (Haiku 5.5 on the Anthropic API since v2.1.293; Haiku 4.5 on Bedrock, Vertex, Foundry, Claude Platform on AWS, and Claude Models on Google Cloud)
claude --model haiku -p "format this JSON"

# Full model name
claude --model claude-sonnet-4-6 "review this code"

# With fallback for reliability
claude -p --model opus --fallback-model sonnet "analyze architecture"

# Use opusplan (Opus plans, Sonnet executes)
claude --model opusplan "design and implement the caching layer"
```

> **Gateway model discovery (v2.1.129+, opt-in)**: When `ANTHROPIC_BASE_URL` points at an Anthropic-compatible gateway, set `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1` to populate `/model` from the gateway's `/v1/models` endpoint. Without the env var, `/model` falls back to the built-in static list. The flag is opt-in (changed in v2.1.129) because the discovery call can surface models a user may not be entitled to use; v2.1.126 made it implicit and that behavior was reverted.

> **1M context behind a custom base URL (v2.1.285)**: Sessions whose `ANTHROPIC_BASE_URL` points at a custom endpoint now use the 1M context window of models that have one (Opus 4.7+, Sonnet 5+, Fable). If your gateway stops at 200K, run `/autocompact 200k`.

> **1M context by default on third-party providers (v2.1.287)**: Opus 4.7+ and Fable now use the 1M context window by default on Amazon Bedrock, Google Vertex AI, Microsoft Foundry, and the Claude apps gateway, with no `[1m]` suffix. Set `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` to keep them at 200K.

> **Auto-compact near 400K on 1M models (v2.1.334, rolling out)**: `auto`, the auto-compact window Anthropic tunes per model, is now near 400K on most current models with a native 1M window, in `-p` and SDK runs too. The change is rolling out; it is on now with third-party providers or with telemetry off (changelog; the model configuration docs now state it without these qualifiers: "On current models with a native 1M context window, `auto` is 400K"). A session on it compacts near 400K tokens instead of near the 1M limit. To use the full 1M on the current model, run `/autocompact 1M`; `/autocompact auto` goes back to the tuned window. v2.1.334 also adds an **Auto-compact window** row to `/config` to see and change the size `/autocompact` sets.

> **The one-time 400K prompt**: if you see a prompt titled **Autocompact now defaults to 400k tokens**, choose which of your native 1M models use `auto` at 400K. **Apply (all models)** moves them to `auto` and drops the sizes you saved for them; **Apply** for the current model only moves that model, and the others keep their saved size or get 1M saved if they were on `auto`; **Keep** keeps your saved sizes and saves 1M for models in your `/model` picker that were on `auto`. Closing the prompt changes no setting; run `/autocompact 1M` or `/autocompact auto` later to change your answer (model configuration docs). If you're signed in with a claude.ai subscription, your **Apply** or **Keep** answer can carry over to your cloud sessions. v2.1.336 stopped the prompt coming back at each launch when `~/.claude.json` is read-only or reset between runs, and needing an answer in every terminal when several start together (changelog).

> **Auto-compact size for cloud sessions (v2.1.345)**: if you're signed in with a claude.ai subscription, `/autocompact` with a size in a terminal, VS Code, Desktop app or claude.ai/code session also saves the size to your account for the current model. Most cloud sessions you start, such as from claude.ai/code, then use it unless something overrides it, such as the repository's `.claude/settings.json` or the cloud environment's `CLAUDE_CODE_AUTO_COMPACT_WINDOW`; project threads, cloud scheduled tasks and self-hosted sessions don't use it. In a terminal or VS Code, this needs v2.1.340 or later with feature-flag fetching on. Run the command outside a project thread, with `CLAUDE_CODE_AUTO_COMPACT_WINDOW` unset; `/autocompact auto` clears the current model's saved size ([Save an auto-compact window for cloud sessions](https://code.claude.com/docs/en/model-config#save-a-window-for-cloud-sessions)).

> **Org default model (v2.1.196)**: When an org admin sets a default model, `/model` labels it as "Org default" (or "Role default").

## System Prompt Customization

| Flag | Description | Example |
|------|-------------|---------|
| `--system-prompt` | Replace entire default prompt | `claude --system-prompt "You are a Python expert"` |
| `--system-prompt-file` | Load prompt from file, replacing the default prompt | `claude -p --system-prompt-file ./prompt.txt "query"` |
| `--append-system-prompt` | Append to default prompt | `claude --append-system-prompt "Always use TypeScript"` |
| `--append-subagent-system-prompt` | Append text to every subagent's system prompt (non-interactive) | `claude -p --append-subagent-system-prompt "Cite sources" "query"` |
| `--append-subagent-system-prompt-file` | (v2.1.261) Load that appended text from a file instead, for prompts too long to pass on the command line. Non-interactive only, and **cannot be combined** with `--append-subagent-system-prompt` | `claude -p --append-subagent-system-prompt-file ./subagent-rules.txt "query"` |

### System Prompt Examples

```bash
# Complete custom persona
claude --system-prompt "You are a senior security engineer. Focus on vulnerabilities."

# Append specific instructions
claude --append-system-prompt "Always include unit tests with code examples"

# Load complex prompt from file
claude -p --system-prompt-file ./prompts/code-reviewer.txt "review main.py"
```

### System Prompt Flags Comparison

| Flag | Behavior | Interactive | Print |
|------|----------|-------------|-------|
| `--system-prompt` | Replaces entire default system prompt | ✅ | ✅ |
| `--system-prompt-file` | Replaces with prompt from file | ✅ | ✅ |
| `--append-system-prompt` | Appends to default system prompt | ✅ | ✅ |

**All system prompt flags work in both interactive and print mode (the file forms since v2.1.69). `--system-prompt` and `--system-prompt-file` replace the default prompt; the append flags add to it.**

## Tool & Permission Management

| Flag | Description | Example |
|------|-------------|---------|
| `--tools` | Restrict available built-in tools | `claude -p "query" --tools "Bash,Edit,Read"` |
| `--allowedTools` | Tools that execute without prompting | `"Bash(git log:*)"` |
| `--disallowedTools` | Tools removed from context | `"Bash(rm:*)" "Edit"` |
| `--dangerously-skip-permissions` | Skip all permission prompts | `claude --dangerously-skip-permissions` |
| `--permission-mode` | Begin in specified permission mode | `claude --permission-mode auto` |
| `--permission-prompt-tool` | MCP tool that answers permission prompts in print mode; pass its full `mcp__<server>__<tool>` name, from a server the run loads | `claude -p --mcp-config ./mcp.json --permission-prompt-tool mcp__permissions__approve "query"` |
| `--permission-prompts` | (v2.1.259) Who answers permission prompts in print mode. Default `host` sends them to the Agent SDK host or the `--permission-prompt-tool` tool; pass `none` when nobody can answer and Claude Code denies them instead | `claude -p --permission-prompts none "query"` |

> **One value per list**: pass several tool names to `--allowedTools` or `--tools` as one comma-separated value, as the [headless docs](https://code.claude.com/docs/en/headless#auto-approve-tools) show with `--allowedTools "Read,Edit,Bash"` (changelog 2.1.333: some lists given as several values stop the launch; put the list in one value. The [CLI reference](https://code.claude.com/docs/en/cli-reference#cli-flags)'s own `--allowedTools` example still passes several values.) Put the prompt before these flags, as the headless docs do; changelog 2.1.326 fixed a prompt typed after a list option "being dropped without a message".

> **v2.1.111 update**: `--enable-auto-mode` was removed; auto mode is now in the `Shift+Tab` cycle by default — use `--permission-mode auto` to start in it directly.

> **Glob / Grep footnote (v2.1.113+)**: On native macOS/Linux builds, `Glob` and `Grep` are provided as the embedded `bfs` and `ugrep` binaries invoked through the Bash tool rather than as separate first-class tools. Windows and npm-bundled (JS) installs still expose them as standalone tools. For subagent `allowedTools` / `disallowedTools` lists the backend substitution is transparent — you can keep referring to `Glob` / `Grep` in your configuration on every platform.

> **PowerShell auto-approve (v2.1.119)**: PowerShell tool commands can be auto-approved in permission mode exactly the same way Bash commands are. Use the same matcher syntax you already use for `Bash(...)` rules to scope PowerShell permissions — for example, `PowerShell(Get-ChildItem:*)`.

> **`--permission-mode` honored on resume (v2.1.132+)**: `claude -p --continue --permission-mode plan` (and `--resume`) now respects the flag. Earlier versions silently dropped `--permission-mode` when resuming a session, so a plan-mode session resumed without re-passing the flag would silently downgrade — that's fixed.

> **Permission hardening (v2.1.214)**: Docker/Podman commands using daemon-redirect flags (e.g. `--url`, `--connection`, `--identity`) now require a permission prompt instead of running automatically. `file` commands using `-m`/`--magic-file` or `-f`/`--files-from` also now require permission. Bash commands over 10,000 characters always prompt for permission, regardless of allow rules.

> **Permission hardening (v2.1.319–v2.1.321)**: the Bash tool now asks before running `which` with flags outside a lookup/display set; read-only commands wrapped in a plain `timeout DURATION` (such as `timeout 30 rg foo`) no longer prompt; a session's exact Bash or PowerShell ask rule is refused, not asked about, when a broader deny rule covers the command (v2.1.319). `cp` and `mv` spelled by a path, such as `/bin/cp`, get the same path checks as `cp` and `mv`, and deny rules and protected-file prompts now apply to the file that a `cp` or `mv` into a directory writes (v2.1.321).

> **Permission hardening (v2.1.323)**: Claude Code warns at start-up about a Bash allow rule with a `*` in a variable's value, such as `Bash(PORT=* npm run dev)`. It fixes allow rules with an attached wildcard, such as `Bash(ls*)`, that skipped the permission prompt in some cases; a rule that names a variable, such as `Bash(NODE_ENV*)`, now asks. Bash deny and ask rules no longer miss some commands run through `sudo`, `env` and similar wrappers, and a case where the Write and Edit tools could write to a path a `Read` deny rule covers is fixed. With `plansDirectory` set, a plan-file write that can't be shown to stay inside the project is refused. Bash prompts no longer offer "don't ask again" for commands that write to sensitive paths such as `.git` or `.claude`, where the saved rule didn't stop the next prompt, and "don't ask again" on an allow rule that looks like it holds a secret, or that would be saved to a `settings.local.json` that git tracks, lasts for the session only and isn't saved.

> **Permission hardening (v2.1.325)**: read-only git commands now ask first in a repository that isn't the project's or one you trusted; to run them there without prompts, name that repository with `--add-dir`, not the `additionalDirectories` setting. Relative deny and ask rules such as `Read(./.env)` keep covering the project after a `cd`, and now also apply in added directories. Some compound Bash commands that could run without asking now ask, a Bash allow rule can no longer run a different program than the one it names, and some deny and ask rules that didn't apply to certain Bash commands now do. With `plansDirectory` set, an approved plan edit that the folder can't take is saved in the default plans folder, and a warning says where and why. These come from the changelog; the permissions docs don't list the git and added-directory changes yet.

> **Permission hardening (v2.1.326–v2.1.330)**: some `cp` and `mv` commands now ask first, and some tool calls in `bypassPermissions` mode ask for approval, or are denied where no one can be asked (v2.1.326). What counts as inside a working directory changed, so some paths now ask, and path checks refuse some symbolic links (v2.1.327). More `rm` commands aimed at the root, home, a top-level folder or the working folder ask for approval, and are refused where nobody can answer (v2.1.330); the permission modes docs call these targets critical paths. These come from the changelog.

> **Permission hardening (v2.1.347–v2.1.348)**: the [permissions docs](https://code.claude.com/docs/en/permissions#process-wrappers) say an allow rule such as `Bash(grep *)` matches `xargs grep pattern` when `xargs` has no flags; changelog v2.1.347 says (breaking) that Bash allow rules such as `Bash(rm *)` and `Bash(sed *)` no longer cover those commands when `xargs` runs them: they now ask, or are refused in `claude -p`. Since v2.1.348, when a rule allows a program but not through `xargs`, `claude -p` and `dontAsk` mode run the program directly instead of giving up. Also since v2.1.347, in Agent SDK apps and Claude Code GitHub Actions, read-only Bash commands with shell syntax, such as `$` or brackets, need the app's permission or a `Bash` allow rule (changelog).

### Permission Examples

```bash
# Read-only mode for code review
claude --permission-mode plan "review this codebase"

# Restrict to safe tools only
claude -p "find all TODO comments" --tools "Read,Grep,Glob"

# Allow a specific git command without prompts (to allow several scoped rules, list them in permissions.allow in settings)
claude --allowedTools "Bash(git log:*)"

# Block dangerous operations
claude --disallowedTools "Bash(rm -rf:*)" "Bash(git push --force:*)"
```

> **Parameter matching `Tool(param:value)` (v2.1.178)**: Permission rules follow the format `Tool` (every use) or `Tool(specifier)`. As of v2.1.178, a specifier can match a tool's input **parameters**, not just command or path patterns — using the `Tool(param:value)` form with wildcard support. This generalizes the matching you already use for `Bash(...)` command prefixes (e.g. `Bash(npm run test *)`) and `Read(...)` path globs (e.g. `Read(./.env.*)`) so other tools can be scoped by their arguments. Check the [permissions reference](https://code.claude.com/docs/en/settings) for the current per-tool example strings before writing a rule, since the exact parameter names differ by tool.

## Output & Format

| Flag | Description | Options | Example |
|------|-------------|---------|---------|
| `--output-format` | Specify output format (print mode) | `text`, `json`, `stream-json` | `claude -p --output-format json "query"` |
| `--input-format` | Specify input format (print mode) | `text`, `stream-json` | `claude -p --input-format stream-json` |
| `--verbose` | Enable verbose logging | | `claude --verbose` |
| `--include-partial-messages` | Include streaming events | Requires `stream-json` | `claude -p --output-format stream-json --include-partial-messages "query"` |
| `--forward-subagent-text` | Forward subagent text output into the stream. As of v2.1.219, subagents spawned at depth 2 or deeper are forwarded too, keyed by their spawning `Agent` `tool_use` id (this is how you observe the nesting enabled by default via `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`) | Requires `stream-json` | `claude -p --output-format stream-json --forward-subagent-text "query"` |
| `--json-schema` | Get validated JSON matching schema | | `claude -p --json-schema '{"type":"object"}' "query"` |
| `--max-budget-usd` | Maximum spend for print mode. Since v2.1.217, hitting the cap also halts running background subagents and denies new spawns (previously background agents kept running past the cap) | | `claude -p --max-budget-usd 5.00 "query"` |

### Output Format Examples

```bash
# Plain text (default)
claude -p "explain this code"

# JSON for programmatic use
claude -p --output-format json "list all functions in main.py"

# Streaming JSON for real-time processing
claude -p --output-format stream-json "generate a long report"

# Structured output with schema validation
claude -p --json-schema '{"type":"object","properties":{"bugs":{"type":"array"}}}' \
  "find bugs in this code and return as JSON"
```

## Workspace & Directory

| Flag | Description | Example |
|------|-------------|---------|
| `--add-dir` | Add additional working directories. Since v2.1.326, in local terminal sessions it (and `/add-dir`) shows the trust prompt for a folder you haven't trusted yet, and `claude --bg` refuses such a folder (changelog) | `claude --add-dir ../apps ../lib` |
| `--setting-sources` | Comma-separated setting sources | `claude --setting-sources user,project` |

> **`/config` persistence (v2.1.119)**: Changes made interactively via the `/config` command are now written to `~/.claude/settings.json` and participate in the normal precedence chain (policy → local → project → user). Before v2.1.119, some `/config` changes were session-only. See [Memory & Settings](../02-memory/README.md) for the full precedence order.
| `--settings` | Load settings from file or JSON. File must be no larger than 2 MiB (v2.1.214) | `claude --settings ./settings.json` |
| `--plugin-dir` | Load plugins from directory (repeatable). Since v2.1.265 it also accepts a **folder of plugins** — every child folder with a manifest loads, and children added or removed while the session runs are picked up | `claude --plugin-dir ./my-plugin` |

### Multi-Directory Example

```bash
# Work across multiple project directories
claude "find all API endpoints" --add-dir ../frontend ../backend ../shared

# Load custom settings
claude --settings '{"model":"opus","verbose":true}' "complex task"
```

## MCP Configuration

| Flag | Description | Example |
|------|-------------|---------|
| `--mcp-config` | Load MCP servers from JSON | `claude --mcp-config ./mcp.json` |
| `--strict-mcp-config` | Only use specified MCP config | `claude --strict-mcp-config --mcp-config ./mcp.json` |
| `--channels` | Subscribe to MCP channel plugins. Entries must be tagged `plugin:<name>@<marketplace>`; bare names are rejected | `claude --channels plugin:discord@my-marketplace` |

### MCP Examples

```bash
# Load GitHub MCP server
claude --mcp-config ./github-mcp.json "list open PRs"

# Strict mode - only specified servers
claude --strict-mcp-config --mcp-config ./production-mcp.json "deploy to staging"
```

## Session Management

| Flag | Description | Example |
|------|-------------|---------|
| `--session-id` | Use specific session ID (UUID) | `claude --session-id "550e8400-..."` |
| `--fork-session` | Create new session when resuming | `claude --resume abc123 --fork-session` |
| `--allow-account-switch` | If `claude -p` with `--resume` or `--continue` stops with a `This session was started with` message, continue the session on your current sign-in (v2.1.341+). That stop, for another account's or API key's session, is rolling out; since v2.1.348, `claude -p` also stops before a chat started on a Claude plan continues on a Console API key, and `--fork-session` is the other way to go on; `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` also lets the run continue, and since v2.1.339 turns off the interactive "This session belongs to another account" dialog (changelog) | `claude -p --continue --allow-account-switch "query"` |

### Session Examples

```bash
# Continue last conversation
claude -c

# Resume named session
claude -r "feature-auth" "continue implementing login"

# Fork session for experimentation
claude --resume feature-auth --fork-session "try alternative approach"

# Use specific session ID
claude --session-id "550e8400-e29b-41d4-a716-446655440000" "continue"
```

> **v2.1.299**: The resume command printed at exit names the session by its ID. Since v2.1.317 it also repeats the flags you launched with (for example `--chrome --debug`) ahead of `--resume`.

### Session Fork

Create a branch from an existing session for experimentation:

```bash
# Fork a session to try a different approach
claude --resume abc123 --fork-session "try alternative implementation"

# Fork with a custom message
claude -r "feature-auth" --fork-session "test with different architecture"
```

**Use Cases:**
- Try alternative implementations without losing the original session
- Experiment with different approaches in parallel
- Create branches from successful work for variations
- Test breaking changes without affecting the main session

The original session remains unchanged, and the fork becomes a new independent session.

### Project State Cleanup (v2.1.126+)

`claude purge` deletes all local Claude Code state for a project — transcripts, task lists, debug logs, file-edit history, prompt history lines, and the project's `~/.claude.json` entry. It was called `claude project purge` before v2.1.288; that name still works and prints a notice. Use `--dry-run` first to preview the deletion; `--all` walks every project on the machine.

```bash
# Preview what would be deleted (safe)
claude purge ~/work/repo --dry-run

# Delete state for a specific project, no prompts
claude purge ~/work/repo --yes

# Walk every project interactively
claude purge --all --interactive
```

## Advanced Features

| Flag | Description | Example |
|------|-------------|---------|
| `--chrome` | Enable Chrome browser integration | `claude --chrome` |
| `--no-chrome` | Disable Chrome browser integration | `claude --no-chrome` |
| `--ide` | Auto-connect to IDE if available | `claude --ide` |
| `--max-turns` | Limit agentic turns (non-interactive) | `claude -p --max-turns 3 "query"` |
| `--debug` | Enable debug mode with filtering (the filter applies only in the `=` form) | `claude --debug=api,mcp` |
| `--enable-lsp-logging` | Enable verbose LSP logging | `claude --enable-lsp-logging` |
| `--betas` | Beta headers for API requests | `claude --betas interleaved-thinking` |
| `--plugin-dir` | Load plugins from directory (repeatable). Since v2.1.265 it also accepts a **folder of plugins** — every child folder with a manifest loads, and children added or removed while the session runs are picked up | `claude --plugin-dir ./my-plugin` |
| `--effort` | Set thinking effort level | `claude --effort high` |
| `--bare` | Minimal mode (skip hooks, skills, plugins, MCP, auto memory, CLAUDE.md) | `claude --bare` |
| `--channels` | Subscribe to MCP channel plugins (tagged `plugin:<name>@<marketplace>`) | `claude --channels plugin:discord@my-marketplace` |
| `--tmux` | Create tmux session for worktree (requires `--worktree`) | `claude --worktree feature-x --tmux` |
| `--fork-session` | Create new session ID when resuming | `claude --resume abc --fork-session` |
| `--max-budget-usd` | Maximum spend (print mode); also halts background subagents when hit (v2.1.217) | `claude -p --max-budget-usd 5.00 "query"` |
| `--json-schema` | Validated JSON output | `claude -p --json-schema '{"type":"object"}' "q"` |
| `--ax-screen-reader` | Plain-text rendering mode for screen readers (v2.1.208) | `claude --ax-screen-reader` |

### Platform & Theme Notes (v2.1.111)

- **PowerShell tool on Windows**: A dedicated PowerShell tool is rolling out on Windows and is controllable via environment variable.
- **Auto (match terminal) theme**: The new "Auto (match terminal)" theme syncs Claude Code's light/dark appearance with your terminal.
- **Quieter permission prompts**: Read-only Bash commands with glob patterns, such as `ls *.ts`, and commands starting with `cd <project-dir> &&` no longer trigger a permission prompt.

### Advanced Examples

```bash
# Limit autonomous actions
claude -p --max-turns 5 "refactor this module"

# Debug API calls
claude --debug=api "test query"

# Enable IDE integration
claude --ide "help me with this file"
```

## Agents Configuration

The `--agents` flag accepts a JSON object defining custom subagents for a session.

As of **v2.1.243**, `--agents` no longer silently ignores invalid JSON or an invalid agent definition — it exits with a clear error, matching how `--mcp-config` already behaved.

### Agents JSON Format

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

**Required Fields:**
- `description` - Natural language description of when to use this agent
- `prompt` - System prompt that defines the agent's role and behavior

**Optional Fields:**
- `tools` - Array of available tools (inherits all if omitted)
  - Format: `["Read", "Grep", "Glob", "Bash"]`
- `model` - Model to use: `sonnet`, `opus`, or `haiku`

### Complete Agents Example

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

### Agents Command Examples

```bash
# Define custom agents inline
claude --agents '{
  "security-auditor": {
    "description": "Security specialist for vulnerability analysis",
    "prompt": "You are a security expert. Find vulnerabilities and suggest fixes.",
    "tools": ["Read", "Grep", "Glob"],
    "model": "opus"
  }
}' "audit this codebase for security issues"

# Load agents from file
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"

# Combine with other flags
claude -p --agents "$(cat agents.json)" --model sonnet "analyze performance"
```

### Agent Priority

When multiple agent definitions exist, they are loaded in this priority order:
1. **CLI-defined** (`--agents` flag) - Session-specific
2. **Project-level** (`.claude/agents/`) - Current project
3. **User-level** (`~/.claude/agents/`) - All projects

CLI-defined agents override both project and user agents for the session. Project-level agents override user-level agents when their names collide. See [Lesson 04 — Subagents](../04-subagents/README.md#file-locations) for the full priority table including plugin-level agents.

### Agent View (`claude agents`, v2.1.139+)

> **Research Preview** — feature is stable enough for daily use but may change.

`claude agents` opens the **Agent View** — a single list of every Claude Code session on the machine with its current status (`running`, `blocked on you`, `done`). It is the replacement for juggling multiple terminal tabs when you run background agents, scheduled tasks, or `--bg`-launched sessions.

```bash
# Open the Agent View
claude agents
```

When you dispatch a session from the view (or via `claude --bg <prompt>`), you can pass the same configuration flags you would pass to `claude` itself. Flags introduced for the Agent View dispatch path:

| Flag | Since | Description |
|------|-------|-------------|
| `--cwd <path>` | v2.1.141 | Scope the session list (or new session) to a specific working directory |
| `--add-dir <path>` | v2.1.142 | Add directories to the dispatched session's workspace |
| `--settings <path>` | v2.1.142 | Use a specific `settings.json` for the dispatched session |
| `--mcp-config <path>` | v2.1.142 | Use a specific MCP config for the dispatched session |
| `--plugin-dir <path>` | v2.1.142 | Use a specific plugin directory for the dispatched session |
| `--permission-mode <mode>` | v2.1.142 | Set permission mode (`plan`, `acceptEdits`, `auto`, etc.) for the dispatched session |
| `--model <model>` | v2.1.142 | Pin a model for the dispatched session |
| `--effort <level>` | v2.1.142 | Set the dispatched session's starting effort level (`low`/`medium`/`high`/`xhigh`/`max`) — a level picked in the session or `CLAUDE_CODE_EFFORT_LEVEL` outranks it |
| `--dangerously-skip-permissions` | v2.1.142 | Run the dispatched session without permission prompts (use only in sandboxes) |
| `--agent <name>` | — | Subagent used when a dispatch prompt doesn't name one (with `@name` or as the first word); defaults to the `agent` setting, otherwise the built-in `claude` agent |
| `--json` | v2.1.145 | Print the agent list as machine-readable JSON for scripting (status bars, session pickers, tmux-resurrect integrations) |

Before v2.1.321, `--permission-mode`, `--dangerously-skip-permissions`, `--model`, `--effort` and `--agent` were ignored when typed before `agents` together with a flag such as `--verbose`.

Sessions that finish their work but leave a background shell open move from "Working" to "Completed" (v2.1.141 fix). Within an attached agent session, `Shift+Tab` cycles through permission modes including auto mode (v2.1.143).

**GitLab merge requests (v2.1.233)** — the Agent View recognizes GitLab MR URLs alongside GitHub PR URLs, and displays merge requests as `!N` (GitHub pull requests stay `#N`). The same release taught `--worktree` to accept a GitLab MR URL.

**Pin a session** — press `Ctrl+T` on a session in `claude agents` to pin it (v2.1.147). Pinned background sessions stay alive when idle, are restarted in place to apply Claude Code updates, and are shed under memory pressure only after non-pinned sessions. (This `Ctrl+T` is scoped to the Agent View; in the main session it toggles the task list view.)

**Defaults for new sessions (v2.1.299)** — in agent view, `/effort` and `/fast` set what new sessions start with; a bare `/model`, `/effort` or `/fast` opens a picker.

---

## High-Value Use Cases

### 1. CI/CD Integration

Use Claude Code in your CI/CD pipelines for automated code review, testing, and documentation.

**GitHub Actions Example:**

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

**Jenkins Pipeline:**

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

**Headless `ultrareview` (requires v2.1.227+; `--trust-workspace` requires v2.1.309+):**

```yaml
# .github/workflows/ultrareview.yml
# Check out a branch you trust, e.g. actions/checkout with `ref: ${{ github.base_ref }}`;
# ultrareview clones the pull request itself in the cloud.
- name: Claude ultrareview
  run: claude ultrareview ${{ github.event.pull_request.number }} --trust-workspace --json --no-post > review.json
```

`claude ultrareview` exits 0 when the review completes, with or without findings, 1 when it fails to launch, errors, times out, or the folder isn't trusted, and 130 when you press Ctrl-C while it's launching the review, waiting for findings, or posting the `--post` comment, so gate a PR on the findings in `review.json`, not on the exit code. In CI the run can't ask whether you trust the checkout, so since v2.1.309 it exits 1 with `Error: Workspace not trusted` unless you pass `--trust-workspace` after the PR number or base branch (it takes no value) or set `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK=1` in the job's environment. Use either only on a checkout you trust. Use `--timeout <minutes>` to override the 45-minute default (since v2.1.260). `--post` posts the finished findings to the pull request; `--no-post` keeps them in stdout only, which is what you want when a later CI step formats the report itself.

### 2. Script Piping

Process files, logs, and data through Claude for analysis.

**Log Analysis:**

```bash
# Analyze error logs
tail -1000 /var/log/app/error.log | claude -p "summarize these errors and suggest fixes"

# Find patterns in access logs
cat access.log | claude -p "identify suspicious access patterns"

# Analyze git history
git log --oneline -50 | claude -p "summarize recent development activity"
```

**Code Processing:**

```bash
# Review a specific file
cat src/auth.ts | claude -p "review this authentication code for security issues"

# Generate documentation
cat src/api/*.ts | claude -p "generate API documentation in markdown"

# Find TODOs and prioritize
grep -r "TODO" src/ | claude -p "prioritize these TODOs by importance"
```

### 3. Multi-Session Workflows

Manage complex projects with multiple conversation threads.

```bash
# Start a feature branch session
claude -r "feature-auth" "let's implement user authentication"

# Later, continue the session
claude -r "feature-auth" "add password reset functionality"

# Fork to try an alternative approach
claude --resume feature-auth --fork-session "try OAuth instead"

# Switch between different feature sessions
claude -r "feature-payments" "continue with Stripe integration"
```

### 4. Custom Agent Configuration

Define specialized agents for your team's workflows.

```bash
# Save agents config to file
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

# Use agents in session
claude --agents "$(cat ~/.claude/agents.json)" "review the auth module"
```

### 5. Batch Processing

Process multiple queries with consistent settings.

```bash
# Process multiple files
for file in src/*.ts; do
  echo "Processing $file..."
  claude -p --model haiku "summarize this file: $(cat $file)" >> summaries.md
done

# Batch code review
find src -name "*.py" -exec sh -c '
  echo "## $1" >> review.md
  cat "$1" | claude -p "brief code review" >> review.md
' _ {} \;

# Generate tests for all modules
for module in $(ls src/modules/); do
  claude -p "generate unit tests for src/modules/$module" > "tests/$module.test.ts"
done
```

### 6. Security-Conscious Development

Use permission controls for safe operation.

```bash
# Read-only security audit
claude --permission-mode plan \
  "audit this codebase for security vulnerabilities" \
  --tools "Read,Grep,Glob"

# Block dangerous commands
claude "help me clean up this project" \
  --disallowedTools "Bash(rm:*)" "Bash(curl:*)" "Bash(wget:*)"

# Restricted automation
claude -p "find all hardcoded credentials" \
  --max-turns 2 \
  --allowedTools "Read,Glob"
```

### 7. JSON API Integration

Use Claude as a programmable API for your tools with `jq` parsing.

```bash
# Get structured analysis
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array"},"complexity":{"type":"string"}}}' \
  "analyze main.py and return function list with complexity rating"

# Integrate with jq for processing (schema output lands in .structured_output)
claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"endpoints":{"type":"array"}}}' \
  "list all API endpoints" | jq '.structured_output.endpoints[]'

# Use in scripts
RESULT=$(claude -p --output-format json \
  --json-schema '{"type":"object","properties":{"secure":{"type":"boolean"},"issues":{"type":"array"}},"required":["secure","issues"]}' \
  "is this code secure?" < code.py)
if echo "$RESULT" | jq -e '.structured_output.secure == false' > /dev/null; then
  echo "Security issues found!"
  echo "$RESULT" | jq '.structured_output.issues[]'
fi
```

### jq Parsing Examples

Parse and process Claude's JSON output using `jq`. The response text is in `.result`; with `--json-schema`, the validated object is in `.structured_output` (`$SCHEMA` below stands for a schema that defines the fields each filter reads):

```bash
# Extract the response text
claude -p --output-format json "analyze this code" | jq -r '.result'

# Filter array elements
claude -p --output-format json --json-schema "$SCHEMA" "list issues" | jq -r '.structured_output.issues[] | select(.severity=="high")'

# Extract multiple fields
claude -p --output-format json --json-schema "$SCHEMA" "describe the project" | jq -r '.structured_output | {name, version, description}'

# Convert to CSV
claude -p --output-format json --json-schema "$SCHEMA" "list functions" | jq -r '.structured_output.functions[] | [.name, .lineCount] | @csv'

# Conditional processing
claude -p --output-format json --json-schema "$SCHEMA" "check security" | jq 'if (.structured_output.vulnerabilities | length) > 0 then "UNSAFE" else "SAFE" end'

# Extract nested values
claude -p --output-format json --json-schema "$SCHEMA" "analyze performance" | jq '.structured_output.metrics.cpu.usage'

# Process entire array
claude -p --output-format json --json-schema "$SCHEMA" "find todos" | jq '.structured_output.todos | length'

# Transform output
claude -p --output-format json --json-schema "$SCHEMA" "list improvements" | jq '.structured_output.improvements | map({title: .title, priority: .priority})'
```

With a stored claude.ai sign-in, JSON results also carry `credential_expires_at`, and text output prints a one-line stderr warning starting 10 days before that sign-in ends (v2.1.318).

When background work, such as a background subagent or command, starts another turn, `.result` holds only the last turn's text. Since v2.1.353, an `earlier_results` array lists Claude's answers from earlier turns, oldest first, and appears only when Claude answered in an earlier turn: `claude -p --output-format json "query" | jq -r '.earlier_results[]?, .result'` ([headless docs](https://code.claude.com/docs/en/headless#read-answers-when-background-work-starts-another-turn)).

---

## Models

Claude Code supports multiple models with different capabilities:

| Model | ID | Context Window | Notes |
|-------|-----|----------------|-------|
| Opus 5.6 | `claude-opus-5-6` | 1M tokens | Default Opus model, and the default model on most plans and providers, since v2.1.354: Pro, Max, Ultra, Team, the Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud, Google Cloud's Agent Platform, and Amazon Bedrock, except on Mantle or where [your region keeps an older version](https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region). Enterprise plans stay on Opus 5.5 for now, and your organization must allow Opus 5.6 before you can select it. Adaptive effort levels `low → max`, default effort `medium`; thinking can't be turned off. Requires v2.1.354+ |
| Sonnet 5.6 | `claude-sonnet-5-6` | 1M tokens | Default Sonnet model on most plans and providers since v2.1.354 (the `sonnet` alias resolves to it there; on Enterprise plans, once an admin allows it), and the default model on Microsoft Foundry and for a `claude setup-token` token with no saved login. On Amazon Bedrock your region can keep Sonnet 4.5. Adaptive effort levels `low → max`, default effort `medium`; thinking can't be turned off; not available in fast mode. Requires v2.1.354+ |
| Opus 5.5 | `claude-opus-5-5` | 1M tokens | Default model and default Opus model from v2.1.280 until v2.1.354 (now Opus 5.6 on most plans and providers); still the default on Enterprise plans for now, and Claude apps gateway sessions stay on it until an admin lists the 5.6 models (changelog). With fast mode on, new sessions on the Anthropic API start on it. Adaptive effort levels `low → max`, default effort `medium`; thinking can't be turned off. Requires v2.1.280+ |
| Sonnet 5.5 | `claude-sonnet-5-5` | 1M tokens | Default Sonnet model on the Anthropic API from v2.1.284, and on Google Cloud's Agent Platform and Microsoft Foundry from v2.1.332, until v2.1.354 (now Sonnet 5.6 on most plans and providers); still selectable; adaptive effort levels `low → max`, default effort `medium`; thinking can't be turned off; not available in fast mode. Requires v2.1.284+ |
| Haiku 5.5 | `claude-haiku-5-5` | 1M tokens | Default Haiku model on the Anthropic API since v2.1.293 (the `haiku` alias resolves to it there; Bedrock, Vertex, Foundry, Claude Platform on AWS, and Claude Models on Google Cloud still resolve `haiku` to Haiku 4.5, though since v2.1.339 `/model` lists Haiku 5.5 on Bedrock, Vertex and Foundry (changelog)); adaptive effort levels `low → max`, default effort `medium`; thinking can't be turned off. Requires v2.1.293+ |
| Sonnet 5 | `claude-sonnet-5` | 1M tokens | Default on Pro / Team Standard seats from v2.1.197 until v2.1.280, when those plans moved to Opus 5.5; native 1M-token context window |
| Opus 5 | `claude-opus-5` | 1M tokens | Default Opus model from v2.1.219 until v2.1.280 (then Opus 5.5); still selectable; adaptive effort levels `low → max`, default effort `high` |
| Opus 4.8 | `claude-opus-4-8` | 1M tokens | Previous flagship Opus, still selectable; adaptive effort levels `low → max`; default effort `high` (v2.1.154) |
| Sonnet 4.6 | `claude-sonnet-4-6` | 200K tokens (1M with `[1m]`) | Balanced speed and capability; default effort for Pro/Max subscribers raised from `medium` to `high` in v2.1.117; it left the `/model` list on Pro, Max and Ultra plans on December 17, 2026, so start it there with `claude --model claude-sonnet-4-6` |
| Haiku 4.5 | `claude-haiku-4-5` | 200K tokens | Previous Haiku, still the `haiku` alias on Bedrock, Vertex, Foundry, Claude Platform on AWS, and Claude Models on Google Cloud; no effort levels |
| Fable 5.2 | `claude-fable-5-2` | 1M tokens | Current Fable model since v2.1.321; the `fable` alias resolves to it except in Claude apps gateway sessions (Fable 5 there); default effort `medium`; supports fast mode. Requires v2.1.321+ |
| Fable 5.1 | `claude-fable-5-1` | — | Previous Fable model (the `fable` alias pointed to it from v2.1.257 until v2.1.321); select it with `/model claude-fable-5-1`. Requires v2.1.257+ |
| Fable 5 | `claude-fable-5` | — | Mythos-class model, made safe for general use (v2.1.170) |

> **Note**: Sonnet 4.5 retired on November 30, 2026 on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) and Microsoft Foundry; Amazon Bedrock and Google Cloud's Agent Platform set their own dates. Before v2.1.332, `sonnet` on Google Cloud's Agent Platform and Microsoft Foundry, and `default` on Foundry, resolved to Sonnet 4.5, and so did `sonnet` on the Amazon Bedrock Invoke API before v2.1.354, so on an older version set a newer model explicitly there.

### Moving to Opus 5.6 and Sonnet 5.6 (v2.1.354)

Since v2.1.354, `opus` means Opus 5.6 ($4/$20 per Mtok) and `sonnet` means Sonnet 5.6 ($2/$10 per Mtok) on most plans and providers ([model configuration docs](https://code.claude.com/docs/en/model-config#model-aliases)). Use v2.1.354 or later with both. The v2.1.354 changelog lists what changes with them:

- **Effort and auto-compact**: effort starts at `medium` on both. A level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over, so set it again with `/effort` or `/autocompact`.
- **Saved picks**: Opus 5.5 and Sonnet 5.5 picks saved to your account move to 5.6 (on Enterprise, once an admin allows it). Model IDs in settings stay. To go back, run `/model claude-opus-5-5`.
- **Enterprise plans**: both models are off at first, and an admin can turn them on. `opus`, `sonnet` and saved 5.5 picks then use them; the default stays on Opus 5.5 for now.
- **Data retention**: the default Opus now requires data retention, unless your organization is confirmed for zero data retention with it. To stay on Opus 5.5, set `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5`.
- **Claude apps gateway**: sessions stay on the 5.5 models until an admin lists the 5.6 models under `models`.
- **Cloud providers**: the default model on Microsoft Foundry is Sonnet 5.6, so deploy `claude-sonnet-5-6` or set `ANTHROPIC_DEFAULT_SONNET_MODEL` to a model you have deployed. On Google Cloud's Agent Platform and most Amazon Bedrock regions, requests fail or hang if you have no quota for 5.6; set `ANTHROPIC_DEFAULT_OPUS_MODEL` and `ANTHROPIC_DEFAULT_SONNET_MODEL`. Bedrock stays on an older Opus and Sonnet in the EU, Japan and Australia while they have no 5.6 profile; `ANTHROPIC_BEDROCK_REGION_PREFIX=global` moves all models to global profiles.
- **To-do list**: `sonnet` and `opusplan` now use Sonnet 5.6 in most Bedrock regions (was 4.5) and on Claude Platform on AWS (was 4.6), which turns the to-do list off. `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` keeps it.
- **Auto mode on Bedrock**: terminal and VS Code sessions that moved to Sonnet 5.6 start in auto mode if no mode is set. To stop that, set `disableAutoMode` to `"disable"`.
- **Breaking: `CLAUDE_CODE_EXTRA_BODY`**: Sonnet 5.6 gives an error if this variable, which merges JSON into model requests, sets thinking to `disabled` or `between_tools`. Drop that setting, or pin Sonnet 5.5, which accepts `between_tools`.
- **Model allowlists**: `enforceAvailableModels` keeps the previous default model when your list allows it but not the new one.

### Model Selection

```bash
# Use short names
claude --model opus "complex architectural review"
claude --model sonnet "implement this feature"
claude --model haiku -p "format this JSON"

# Use opusplan alias (Opus plans, Sonnet executes)
claude --model opusplan "design and implement the API"

# Toggle fast mode during session
/fast
```

> **Fable 5.2 and the `fable` alias (v2.1.321)**: Fable 5.2 (`claude-fable-5-2`) ships in **v2.1.321**, and `fable` now resolves to it, except in Claude apps gateway sessions, where `fable` still resolves to **Fable 5** (run `/model claude-fable-5-2` there if your gateway serves it). Fable 5.2 has a 1M context window and costs $8/$40 per Mtok, with $0.20/Mtok cache reads. The `best` alias now resolves to the same model as `opus`; before v2.1.321 it used the model `fable` resolved to, where Fable is available. Fable 5.1 (`claude-fable-5-1`, v2.1.257+) and Fable 5 stay selectable by model ID. On Pro, Max, and Ultra plans, a `claude-fable-5-1` model saved in your user settings moves to `fable` the first time you run v2.1.321 or later; on Team and Enterprise plans the move waits for your organization's settings. Console accounts, third-party providers, and project, local, or managed settings keep `claude-fable-5-1`; run `/model claude-fable-5-1` to switch back. If the newest Fable model isn't available to your organization, `fable` retries once on the previous Fable model (v2.1.301).

> **Fast Mode runs on Fable 5.2, Opus 5.5, and Opus 5 on the Anthropic API**: it costs $16/$80 per Mtok on Fable 5.2 (since v2.1.321), $8/$40 on Opus 5.5 (since v2.1.280), and $10/$50 on Opus 5, where it's a research preview. **It isn't generally available for Opus 5.6 there** ([fast mode docs](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)): with fast mode on, new terminal, VS Code and Agent SDK sessions start on Opus 5.5 until you select Opus 5.6, which runs at standard speed even though `/fast` shows **ON**; run `/model claude-opus-5-5` to return to fast mode. On Fable 5.2 it stays on across sessions only if you turned it on with `/fast` while using Fable 5.2, and a `"fastMode": true` setting alone has no effect there. **Fast mode on Opus 4.8 was removed on November 30, 2026**: if Opus 4.8 is still your model with fast mode on, the API rejects your requests, so switch to Opus 5.5, or run `/fast off` to stay on Opus 4.8 at standard speed. Opus 4.7 and Opus 4.6 have no fast mode either: Opus 4.7 lost it in v2.1.219, and the `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` env var was removed on 2026-06-01. Fast mode and standard speed keep separate prompt caches: the first switch to fast mode re-reads the conversation uncached at fast-mode rates, and each later toggle, including the automatic fallback after a rate limit, re-reads what that speed hasn't cached, so turn it on at the start of a session.

> **Fast mode on Google Cloud**: on Google Cloud's Agent Platform (Vertex AI), fast mode works for Opus 5.6 (v2.1.354+) and Fable 5.2 (v2.1.322+), in the `global`, `us`, or `eu` region (for example `export VERTEX_REGION_CLAUDE_5_6_OPUS=global`). In the terminal, select one of the two in `/model`, then run `/fast` in each session; from a model without fast mode there, `/fast` switches you to Opus 5.6 where it can run fast (changelog). `"fastMode": true` in a settings file has no effect; in a `-p` run pass `--model claude-opus-5-6 --settings '{"fastMode": true}'`, which runs Opus 5.6 fast at double the price, with no notice (changelog v2.1.354). If Agent Platform refuses fast mode, Claude Code falls back to standard speed. On Claude Models on Google Cloud (Anthropic managed), fast mode works for Opus 5.5 and later and for Fable 5.2 (v2.1.352+; Opus 5.6 needs v2.1.354+), at $8/$40 per Mtok on Opus 5.6 ([fast mode docs](https://code.claude.com/docs/en/fast-mode#use-fast-mode-on-agent-platform)).

### Effort Levels (Opus 5 / Sonnet 5 / Opus 4.8 / Opus 4.7)

The Fable models, Opus 5, Sonnet 5, Opus 4.8, and Opus 4.7 support adaptive reasoning with effort levels, ordered from lightest to heaviest: `low` (○), `medium` (◐), `high` (●), `xhigh`, and `max`. Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5 support all five levels too. The **default** is `medium` on Fable 5.2, Opus 5.5 and later (Opus 5.6 is the default model on most plans and providers since v2.1.354), Sonnet 5.5 and later, and Haiku 5.5, `high` on Fable 5.1, Fable 5, Opus 5, Sonnet 5, Opus 4.8 (since v2.1.154), Opus 4.6, and Sonnet 4.6, and `xhigh` on Opus 4.7. `xhigh` is available on the Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, and Opus 4.7; `max` works on the Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 and Sonnet 4.6 (session-only). Haiku 4.5 has no effort levels. On Opus 4.6 / Sonnet 4.6, the default effort for Pro/Max subscribers was raised from `medium` to `high` in v2.1.117.

```bash
# Set effort level via CLI flag
claude --effort high "complex review"

# Set effort level via slash command
/effort high

# Set effort level via environment variable
export CLAUDE_CODE_EFFORT_LEVEL=high   # low, medium, high, xhigh (Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7), or max — default is medium on Opus 5.5 and later, high on Opus 5
```

To move one level up or down from the prompt input, press `Shift+Up` or `Shift+Down`, or `Ctrl+X` and then `=` or `-` (let go of Ctrl before the second key; use these in Apple Terminal). The change lasts for the current session only. With a Claude subscription or an API key, the session needs [feature-flag fetching](https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching). On cloud providers, the shortcuts need v2.1.354 or later and Fable 5.1 or later, or version 5.5 or later of Opus, Sonnet or Haiku. Claude apps gateway sessions don't have them ([effort shortcuts](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)).

The "ultrathink" keyword in prompts activates deep reasoning; typed in the terminal (v2.1.311+), VS Code or a local session in the desktop app's Code tab (both v2.1.316+), it also runs that turn at `xhigh` on Opus 5.5 or later, Sonnet 5.5 or later, Haiku 5.5, and Fable 5.1 or later (rainbow-colored when it can). On Amazon Bedrock, Google Cloud's Agent Platform and a Claude apps gateway, raising the turn needs v2.1.347 or later ([model configuration docs](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)). `CLAUDE_CODE_DISABLE_ULTRATHINK=1` (v2.1.316) turns the keyword off. The `/effort` slider also has an **Ultracode** toggle (Tab, or `/effort ultracode [on|off]`), which is **not** a model effort level — it has Claude orchestrate dynamic workflows at whichever effort level the session runs at. Since v2.1.284 it no longer forces `xhigh` and stays on when you change the level; `--effort ultracode` and the Agent SDK's `effortLevel: "ultracode"` still set `xhigh`.

---

## Key Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | API key for authentication |
| `ANTHROPIC_MODEL` | Override default model |
| `ANTHROPIC_DEFAULT_MODEL` | (v2.1.236) Sets the model new sessions start on. Unlike `ANTHROPIC_MODEL`, which pins the model, a `/model` pick still overrides this value **and persists across restarts** — that contrast is the point of the variable. |
| `ANTHROPIC_CUSTOM_MODEL_OPTION` | Custom model option for API |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | Override default Opus model ID |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | Override default Sonnet model ID |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | Override default Haiku model ID |
| `MAX_THINKING_TOKENS` | Set extended thinking token budget |
| `CLAUDE_CODE_EFFORT_LEVEL` | Set effort level (`low`/`medium`/`high`/`xhigh`/`max`) — default is `medium` on Fable 5.2, Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5, `high` on Fable 5.1, Fable 5, Opus 5, Sonnet 5, and Opus 4.8 (`xhigh` on Opus 4.7); `xhigh` needs a Fable model, Opus 5.5 or later, Sonnet 5.5 or later, Haiku 5.5, Opus 5, Sonnet 5, or Opus 4.8/4.7; `max` works on Fable models, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 and Sonnet 4.6; set `auto` or `unset` to send no effort level so the API's default applies. It outranks `--effort` and `/effort` |
| `CLAUDE_CODE_SIMPLE` | Minimal mode, set by `--bare` flag |
| `CLAUDE_CODE_SAFE_MODE` | Set to `1` to start with all customizations disabled (CLAUDE.md, plugins, skills, hooks, MCP) — env-var form of `--safe-mode`, for isolating config problems (v2.1.169) |
| `CLAUDE_CODE_DISABLE_BUNDLED_SKILLS` | Set to `1` to hide the bundled skills, workflows, and commands from the model (v2.1.169) |
| `CLAUDE_CODE_DISABLE_AUTO_MEMORY` | Set to `1` to disable auto memory (no auto memory files are created or loaded) |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | Disable background task execution |
| `CLAUDE_CODE_DISABLE_CRON` | Disable session-scoped scheduled tasks (`/loop`, cron tools); cloud scheduled tasks are unaffected |
| `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` | Set to `1` to stop feature-flag fetching without turning off telemetry; every flag then uses its built-in default. With it set, Remote Control and the other features that need feature-flag fetching are unavailable. The older name `DISABLE_GROWTHBOOK` still works (v2.1.319) |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS` | Disable git-related instructions |
| `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | Disable terminal title updates |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | Disable 1M token context window |
| `CLAUDE_CODE_DISABLE_MOUSE_CLICKS` | Disable mouse click/drag/hover in fullscreen mode; wheel scroll still works (v2.1.195+) |
| `CLAUDE_CODE_DISABLE_NESTED_SESSION_ID` | Set to `1` on a self-hosted runner so a `claude -p` run inside a session uses that session's ID and transcript, as before v2.1.317 |
| `CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK` | Disable non-streaming fallback |
| `CLAUDE_CODE_ENABLE_TASKS` | Task tools are the default; set to `0` to revert to the legacy `TodoWrite` tool |
| `CLAUDE_CODE_TASK_LIST_ID` | Named task directory shared across sessions |
| `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` | Toggle prompt suggestions (`true`/`false`) |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | Enable experimental agent teams |
| `CLAUDE_CODE_NEW_INIT` | Use new initialization flow |
| `CLAUDE_CODE_SUBAGENT_MODEL` | Model for subagent execution |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` | Directory for plugin seed files |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` | Set to `1` to strip credentials from the environments of the subprocesses Claude Code starts, such as Bash commands, hooks, and stdio MCP servers. Recognizes a credential by its variable name or its value; leaves GitHub tokens and proxy settings in place |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` | Override auto-compaction percentage |
| `CLAUDE_CODE_AUTO_COMPACT_WINDOW` | Auto-compact window, from `100000` to `1000000` tokens. Accepts `k`/`M` suffixes such as `200k` since v2.1.304 (earlier versions read `200k` as 200 and clamped to 100K) and warns on out-of-range values |
| `CLAUDE_STREAM_IDLE_TIMEOUT_MS` | Stream idle timeout in milliseconds; a value you set is raised to at least `300000` (5 minutes). Since v2.1.347, the wait for a first response on custom base URLs, gateways, Bedrock, Vertex and Foundry ends at 5 minutes (was 5 to 6); raise this variable to wait longer. Since v2.1.354, Bedrock requests with betas off or after a failed stream wait up to 15 minutes and retry less, unless `CLAUDE_CODE_RETRY_WATCHDOG` is set; setting this variable to `300000` undoes that (changelog) |
| `API_TIMEOUT_MS` | Time each API request attempt has to receive its response headers (default 600000). `0` removes the limit since v2.1.305; a non-streaming attempt still stops after 300 s locally |
| `CLAUDE_CODE_WARN_DISK_FREE_GIB` / `CLAUDE_CODE_WARN_MEMORY_FREE_GIB` | Whole GiB thresholds below which Claude is warned about free disk space on the working directory's filesystem / available memory (memory: Linux and WSL); launch environment only (v2.1.304) |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | Character budget for slash command tools |
| `ENABLE_TOOL_SEARCH` | Enable tool search capability |
| `MAX_MCP_OUTPUT_TOKENS` | Maximum tokens for MCP tool output |
| `CLAUDE_CODE_PERFORCE_MODE` | Set to `1` to enable Perforce-aware write protection: Edit, Write, and NotebookEdit fail with a `p4 edit <file>` hint when the target file lacks the owner-write bit, which Perforce clears on synced files until `p4 edit` opens them (added v2.1.98). Since v2.1.323, a one-time start-up notice names this variable when Perforce settings are found and the mode is off |
| `DISABLE_UPDATES` | Blocks all update paths including manual `claude update`. Stricter than `DISABLE_AUTOUPDATER`, which only blocks the background autoupdater (v2.1.118+) |
| `CLAUDE_CODE_HIDE_CWD` | When set to `1`, hides the current working directory in the startup logo (privacy / screen-share use) (v2.1.119+) |
| `CLAUDE_CODE_FORK_SUBAGENT` | Set to `0` to turn fork subagents off. Since v2.1.302 they are on by default in the terminal, `claude -p`, the Agent SDK, the desktop app and VS Code; before v2.1.302, set `1` to turn them on in `claude -p` and the Agent SDK. |
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | Ceiling in milliseconds on idle waiting for background work, such as subagents and workflows, after the final turn of a `-p` run. Default `600000` (10 minutes); `0` waits indefinitely (v2.1.182+). Since v2.1.328, with `CLAUDE_CODE_FORK_SUBAGENT=0`, a background subagent and those it waits for count against one 10-minute wait; raise this for longer chains (changelog) |
| `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` | Set to `1` to skip a tool call that a hook deferred when you resume or continue with `-p`; Claude can still repeat the call. Ignored in a settings `env` block (v2.1.328+) |
| `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP` | Set to `1` so `claude -p` restores a damaged `~/.claude.json` from its newest good backup and keeps running instead of exiting; changes made since that backup are lost. Ignored in a settings `env` block (v2.1.348) |
| `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT` | Choose the full system prompt or a shorter one with abbreviated tool descriptions. Unset: Haiku 4.5, Sonnet 5, Opus 4.7 and earlier models in those families use the full prompt, and newer models use the shorter one. `1` uses the shorter prompt on any model; `0` uses the full prompt on any model. Either prompt keeps the full tool set, hooks, MCP servers, and CLAUDE.md discovery. Since v2.1.330, unrecognized model names containing "sonnet" or "haiku" use the shorter prompt, like other unrecognized names (changelog) |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | Maximum output tokens for most requests; a value above a model's cap is lowered to the cap. For a model ID Claude Code can't resolve, the default is 32000 and the cap is 128000. The changelog's retry history: v2.1.326 added an automatic retry when `max_tokens` exceeds a model's limit, v2.1.329 removed it (behind a gateway whose model takes fewer output tokens, set this variable to that limit), and v2.1.330 restored it |
| `CLAUDE_CODE_FULL_SIGN_IN_LINK` | Set to `1` to print the full claude.ai sign-in link instead of the short one, when the short link shows an error or a script reads values from it. Set it in your shell or user settings (v2.1.330+) |
| `OTEL_RESOURCE_INCLUDE_HOST` | Set to `1` to add the machine's name and ID to OpenTelemetry resource attributes as `host.name` and `host.id` (off by default). Set it in your shell, user settings, or managed settings; project and local settings ignore it (v2.1.326+) |
| `CLAUDE_CODE_DISABLE_SHELL_HEAD_START` | Set to `1` to stop shell start-up files from running before a session's first Bash command is approved. Since v2.1.327 they may run early, even if the command is then refused, to speed it up. On Windows, it also turns off PowerShell's early start, which v2.1.346 extended to Bedrock, Vertex and Foundry and to sessions with telemetry off (changelog). Requires v2.1.327 or later (env-vars) |
| `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN` | Set to `1` to opt out of the fullscreen alternate-screen renderer; the session stays in normal terminal scrollback. Useful when piping transcripts to logs or pairing with `script(1)` (v2.1.132+). |
| `CLAUDE_CODE_IMAGE_THUMBNAILS` | Set to `0` to hide image thumbnails in the fullscreen transcript in Ghostty and kitty, or `1` to show them; click a thumbnail to enlarge it. The [env var docs](https://code.claude.com/docs/en/env-vars#variables) say it needs v2.1.346 or later; changelog v2.1.353 announces the thumbnails, except on third-party providers. Changelog v2.1.354 adds them in iTerm2 3.7.9 and later, except in tmux and on third-party providers |
| `CLAUDE_CODE_HORIZONTAL_SCROLL` | Set to `0` to wrap wide tables and code blocks in fullscreen instead of scrolling them sideways with the mouse, which is the default since v2.1.354 except on third-party providers (changelog-sourced; the env-vars docs don't list it yet) |
| `CLAUDE_CODE_DIM_BEHIND_DIALOGS` | Set to `0` to keep the transcript at full brightness behind dialogs such as `/model` in fullscreen. The [env var docs](https://code.claude.com/docs/en/env-vars#variables) say it needs v2.1.346 or later; changelog v2.1.353 announces the dimming, except on third-party providers |
| `CLAUDE_CODE_SHOW_HIDDEN_CHARACTERS` | Set to `1` to show invisible characters as `U+` codes, which copied text includes, or `0` to leave them invisible. The [env var docs](https://code.claude.com/docs/en/env-vars#variables) say it needs v2.1.326 or later; changelog v2.1.353 makes showing them the default, except on third-party providers |
| `CLAUDE_CODE_SESSION_ID` | Set in every Bash tool subprocess launched by Claude Code; equals the `session_id` in hook input JSON. Use to correlate bash logs with hook telemetry (v2.1.132+). |
| `CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL` | Set to `1` to re-enable Anthropic's session-quality survey for organizations capturing OpenTelemetry data. Off by default in OTEL deployments (v2.1.136+). |
| `OTEL_LOG_TOOL_DETAILS` | Set to `1` to unredact custom and MCP command names in OpenTelemetry events (v2.1.117+). Redaction remains the default, except that since v2.1.348, when you're signed in to Claude, cost, token and API request data name third-party plugins and their skills; set it to `0` to keep those names out. Also adds `classifier_category` to `tool_decision` events (v2.1.301). Since v2.1.346, it also puts the names of the tools offered to the model on OpenTelemetry trace spans (changelog). |
| `OTEL_LOG_SYSTEM_PROMPTS` | (v2.1.346) Puts custom and appended system prompts on OpenTelemetry trace spans in terminal and SDK sessions; off by default (changelog-sourced; the env var docs don't list it yet) |
| `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` | Configures the truncation limit (default 60 KB) applied to OpenTelemetry content attributes (v2.1.214) |
| `FORCE_HYPERLINK` | Set to `0` to opt out of clickable PR-badge hyperlinks in the footer, which now render even when terminal support can't be auto-detected (v2.1.217) |
| `ANTHROPIC_BEDROCK_SERVICE_TIER` | Selects the Bedrock service tier: `default`, `flex`, or `priority` (v2.1.122+) |
| `AI_AGENT` | Set automatically on subprocesses so external CLIs (e.g., `gh`) can attribute traffic to Claude Code (v2.1.120+) |
| `CLAUDE_CODE_FORCE_SYNC_OUTPUT` | Set to `1` to force synchronous output for terminals where auto-detection misses (e.g., Emacs `eat`) (v2.1.129+) |
| `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE` | Set to `1` to enable background upgrades for Homebrew/WinGet installs (which normally do not auto-update) (v2.1.129+) |
| `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY` | Set to `1` to opt in to gateway `/v1/models` discovery when `ANTHROPIC_BASE_URL` is set. Without it, `/model` shows the built-in static list (v2.1.129+) |
| `CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS` | Set to `1` to stop sending the structured-output `output_config.format` field and its paired `anthropic-beta` value, for an LLM gateway whose upstream rejects them. Leaves on the other pre-release capabilities that `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` turns off (v2.1.288) |
| `CLAUDE_CODE_ENABLE_AUTO_MODE` | Legacy opt-in for auto mode on Bedrock, Vertex, and Foundry (v2.1.158–v2.1.206). As of v2.1.207, auto mode is available by default on those providers for Sonnet 5, Opus 4.7/4.8, and Fable 5 (Opus 5 added in v2.1.219) — this variable is accepted for compatibility but has no effect |
| `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | Cap on WebSearch tool calls per session, to stop runaway search loops. Default 200 (v2.1.212). Since v2.1.290 the budget refills over time in interactive sessions — see `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` |
| `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` | Rate at which a session's WebSearch budget refills, in calls per hour. Default `100` in an interactive session; `0` (no refill) in a non-interactive (`-p`) session. Plain digits only (v2.1.290) |
| `CLAUDE_CODE_WEB_SEARCH_MODEL` | Model that runs WebSearch searches and summarizes the results in local sessions: an alias such as `sonnet`, a full model ID, or `inherit` for the model that asked for the search. A model that `availableModels` blocks is ignored (v2.1.349) |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | Cap on subagents running concurrently. Since v2.1.349 the default is 64, or 32 on a machine with 4 GB of memory or less (before, it could be as low as 20). Plain digits only (v2.1.217) |
| `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY` | Maximum number of tool calls from one of Claude's replies that run at the same time; unset means no cap (v2.1.348) |
| `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | Controls how deep nested subagent spawns can go. Since v2.1.219 the default is **3 layers** (was 1); set to `1` to disable nesting entirely |
| `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` | Threshold, in milliseconds, before a long-running MCP tool call auto-backgrounds. Default 120000 (2 minutes) (v2.1.212) |
| `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND` | Set to `1` so Claude waits for an MCP task's result in an interactive session; automatic backgrounding still applies after two minutes (v2.1.304) |
| `CLAUDE_AX_SCREEN_READER` | Set to `1` to enable plain-text screen reader rendering mode, or `0` to force it off. Same effect as `--ax-screen-reader` or `"axScreenReader": true` in user or managed settings (v2.1.208). Since v2.1.305 the key, and this variable in a settings `env` block, are ignored in project and local settings |
| `CLAUDE_CLIENT_PRESENCE_FILE` | Point at a marker file to suppress mobile push notifications while you're at the machine (v2.1.181+). Note: the name is `CLAUDE_CLIENT_PRESENCE_FILE`, not `CLAUDE_CODE_CLIENT_PRESENCE_FILE`. |
| `CLAUDE_CODE_MAX_RETRIES` | Maximum number of API retry attempts. Capped at 15 as of v2.1.186. |
| `CLAUDE_CODE_RETRY_WATCHDOG` | Retry control recommended for unattended sessions, as an alternative to raising `CLAUDE_CODE_MAX_RETRIES` (v2.1.186+). |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_WAIT_MS` | Maximum time in milliseconds that each API request spends waiting out `429` and `529` errors when `CLAUDE_CODE_RETRY_WATCHDOG` is set; once it's spent, the next such error ends the request. Positive whole number in plain digits (e.g. `1800000` for 30 minutes); unset means no limit (v2.1.295) |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS` | Longest usage-limit reset that unattended retry mode (`CLAUDE_CODE_RETRY_WATCHDOG`) waits for; a request at a limit that resets later ends instead of waiting (v2.1.301) |
| `CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS` | Minimum interval between checks of whether a claude.ai usage limit was lifted early while `CLAUDE_CODE_RETRY_WATCHDOG` waits for its reset; plain digits from `60000` to `10800000`. Unset means no checks (v2.1.305) |
| `CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS` | Lets unattended retry mode (`CLAUDE_CODE_RETRY_WATCHDOG`) end a subagent's wait at some usage limits instead of sleeping until they reset (v2.1.336; changelog-sourced, the env-vars docs don't list it yet) |
| `CLAUDE_CODE_OVERLOADED_RETRY_BASE_DELAY_MS` | Starting delay in milliseconds, in place of the default 500, of the exponential backoff between automatic retries of a request rejected with a `529` overloaded error. Whole milliseconds from 500 to 32000 in plain digits; no effect when `CLAUDE_CODE_RETRY_WATCHDOG=1` or in fast mode (v2.1.292) |
| `CLAUDE_ENABLE_STREAM_WATCHDOG` | Streaming idle watchdog (aborts/retries after 5 min with no stream events) is on by default for all providers; set to `0` to disable (v2.1.196). |
| `CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT` | Override the 5-minute idle abort for remote MCP tool calls that hang with no response (v2.1.187+). |
| `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` | **Removed (no-op as of v2.1.160).** Previously pinned Fast Mode (`/fast`) to Opus 4.6. On the Anthropic API, `/fast` applies to **Fable 5.2 (v2.1.321+), Opus 5.5 (since v2.1.280), and Opus 5** only: Opus 4.8 lost fast mode on November 30, 2026, and fast mode isn't generally available for Opus 5.6 there (it runs fast on Google Cloud, v2.1.354+) — Opus 4.6 and Opus 4.7 are no longer fast-mode targets. |
| `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` | Bounds how long the first non-interactive turn waits for MCP servers that are still connecting. Set `0` to not wait (v2.1.274), except that since v2.1.284 the first turn still waits up to 2 s for servers named by `--allowedTools` or an `mcp_tool` hook |
| `MCP_PROTOCOL_NEGOTIATION` | On the v2 MCP client runtime only, whether Claude Code probes servers for MCP protocol revision 2026-07-28: `auto` probes HTTP, claude.ai connector, and stdio servers; `legacy` probes none. Any other value is ignored with a warning in the debug log (v2.1.221). With it unset, Claude Code can skip asking a stdio server for 7 days, for example after the server exits when asked (v2.1.318); set `auto` to have an upgraded server asked sooner. |
| `CLAUDE_CODE_DISABLE_WEB_FETCH` | Turns off the WebFetch tool (v2.1.285) |
| `CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES` | Caps how many times a timed-out non-streaming fallback request is re-sent (v2.1.285) |
| `CLAUDE_CODE_WEBFETCH_DEADLINE_MS` | Overrides WebFetch's 300-second deadline, introduced in v2.1.268. Set `0` to disable the deadline (v2.1.268) |
| `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` | Raises the Workflow tool's per-run concurrent agent limit. Accepts 1–256 (v2.1.269) |
| `CLAUDE_CODE_AUTO_MODE_SERVER` | Set to `0` to use Claude Code's own auto-mode classifier requests instead of server-side review — on Bedrock, Vertex, Foundry, and gateways since v2.1.278, and on a direct Anthropic API connection since v2.1.281 (there the local classifier then counts toward usage, and `1` opts in) |
| `CLAUDE_CODE_AUTO_MODE_MODEL` | Full model ID, such as `claude-sonnet-4-6`, for the client-side auto mode classifier, which otherwise uses Sonnet 5; does not change server-side auto mode's model. Ignored for Opus 5 or later, Sonnet 5.5 or later, or a model your organization's policy excludes (v2.1.302). Since v2.1.323 it also works in managed settings for Claude Desktop sessions on third-party providers, taking effect once Claude Desktop includes that version |
| `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` | Since v2.1.337, a `claude -p` or Agent SDK run that finishes after auto mode couldn't check an action ends with `is_error: true` and exit code 1 (changelog). Set to `1` to keep a `success` result's `is_error` false; with text or JSON output, `claude -p` can still exit with code 1 if auto mode's safety check doesn't run for the session. Read from the launch environment only (v2.1.337+) |
| `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT` | Set to `1` in the launching environment to change the critical-path `rm` prompt: in `--dangerously-skip-permissions` (bypassPermissions) mode the terminal prompt has no time limit and the VS Code chat panel asks you; in auto mode the classifier decides instead, in the terminal, the VS Code panel, `-p` runs and Agent SDK sessions. Without it, the terminal prompt denies the command after 2 minutes with a rewrite hint so unattended sessions keep going (v2.1.281) |
| `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT` | Set to `1` in the launching environment (ignored in a settings `env` block) to turn off the prompt for a recursive `rm` of a mounted drive path such as `/Volumes/USB` or WSL's `/mnt/c` (v2.1.304) |
| `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK` | Set to `1` in the launching environment so `claude ultrareview` doesn't exit with `Error: Workspace not trusted` in a folder it can't ask about, such as in CI; use only where every run starts in a folder you trust (v2.1.309) |
| `CLAUDE_CODE_DISABLE_FILE_MENTIONS` | Set to `1` to stop expanding `@` mentions of files and directories; Claude gets the mentioned paths with a note to read them with its file tools. Ignored in project and local settings (v2.1.299) |
| `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` | Context size, in tokens, at which idle compaction applies (default `200000`; values below `100000` are raised to `100000`). Turn idle compaction off with `"idleCompaction": false`, or turn it off from the `Idle compaction` row in `/config` (v2.1.302). Added in v2.1.299; requires v2.1.290+ |
| `CLAUDE_CODE_GZIP_REQUEST_BODIES` | Set to `0` to turn off gzip compression of large API, telemetry, and artifact-publish request bodies sent to `api.anthropic.com`. Compression is skipped automatically behind a proxy, with a client certificate, or with `NODE_EXTRA_CA_CERTS`; use `0` if a TLS-inspecting proxy Claude Code can't detect mishandles compressed requests. Since v2.1.300 compression applies even when telemetry is disabled (v2.1.300) |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` | Set to `1` to request uncompressed model responses if your proxy leaves compressed ones unfinished. Not recommended for self-hosted runners or Remote Control; ignored in project and local settings (v2.1.331) |
| `CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS` | Set to `0` to stop Claude from applying small changes to an artifact's file as part of publishing it; Claude then edits the file with its file tools and publishes as a separate step (v2.1.300) |
| `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` | Set to `1` in the launching environment (ignored in a settings `env` block) to let critical-path `rm`/`rmdir` commands run with no prompt in `bypassPermissions` mode; no effect in plan mode, the VS Code panel, Desktop, or while a `PermissionRequest` hook or a Bash/Edit/Read ask or deny rule applies (v2.1.311) |
| `CLAUDE_CODE_MODEL_CATALOG` | Set to `off` to stop Claude Code on Bedrock, Mantle, Vertex, and Foundry from loading model settings from a signed file on `downloads.claude.ai` (v2.1.311) |
| `CLAUDE_CODE_DISABLE_ULTRATHINK` | Set to `1` to turn the `ultrathink` keyword off (v2.1.316) |
| `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` | Set to `1` in your shell, user settings or managed settings to keep using the deprecated advisor tool after it turns off on January 5, 2027 UTC (January 20, 2027 UTC for Enterprise organizations billed through AWS Marketplace, and for Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed)), then restart Claude Code; ignored in project and local settings (v2.1.353+) |
| `CLAUDE_CODE_SUBAGENT_EFFORT` | Effort level subagents run at when nothing else names one, instead of inheriting the session's (v2.1.316). Since v2.1.317, a subagent on a different model from the main conversation uses that model's saved effort level or its default, instead of the session's effort level |
| `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` | Set to `1` to stop the requests that write subagents' progress summaries; subagents keep working without them (v2.1.318+) |
| `CLAUDE_CODE_RESUME_HINT_COMMAND` | In a wrapper script that starts Claude Code, set it to the name you type to run the wrapper, such as `mytool`, so a local session prints `mytool --resume <session-id>` at exit. A settings file's `env` block can't set it (v2.1.323+) |
| `CLAUDE_CODE_ENABLE_TODO_TOOLS` | Set to `1` to restore the todo/task-tracking tools (`TaskCreate`/`Get`/`Update`/`List`, `TodoWrite`), which are available by default only on Claude 3.x models, Opus 4 through 4.7, Sonnet 4 through 4.6, and Haiku 4.5 (v2.1.268). Since v2.1.354, `sonnet` and `opusplan` use Sonnet 5.6 in most Amazon Bedrock regions and on Claude Platform on AWS, which turns the to-do list off there unless you set this (changelog) |
| `CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS` | How long WebFetch caches a fetched URL. Default 15 minutes (v2.1.233) |
| `CLAUDE_CODE_TOOL_MEMORY_LIMIT` | Linux only: opt in to a memory cgroup applied to Bash commands (v2.1.233) |
| `ANTHROPIC_BEDROCK_REGION_PREFIX` | Prefer a specific Bedrock cross-region inference profile (v2.1.224). `global` moves all models to global profiles, such as when your region keeps an older Opus and Sonnet because it has no 5.6 profile (v2.1.354, changelog) |
| `CLAUDE_CODE_DISABLE_UNKNOWN_MODEL_WINDOW_ENFORCEMENT` | Set to `1` to restore pre-v2.1.223 auto-compact behavior on unrecognized model IDs (v2.1.223) |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | Override the context window size, in tokens, that Claude Code assumes for the active model, such as `400000` for a gateway or custom model ID. Since v2.1.323, Claude Code assumes a 1M window for a model ID it doesn't recognize (200K before), and the startup warning names the window it assumed. For an ID it doesn't recognize and that has no `[1m]`, the value applies on its own; that includes IDs starting with `claude-`, such as a gateway's `claude-sonnet-latest`, since v2.1.324 per the model configuration docs (the changelog lists it in v2.1.325). For an unrecognized ID with `[1m]`, a value under 1M also needs `CLAUDE_CODE_DISABLE_1M_CONTEXT=1`; for an ID it recognizes, the value applies only with `DISABLE_COMPACT`, which turns off all compaction |
| `CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS` | Set to `0` to disable prefix staggering on dynamic-workflow fan-out (v2.1.229) |
| `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS` | Overrides the `dialogExpiry` setting (v2.1.224) |
| `CLAUDE_CODE_PROJECT_DIR_NAME` | Overrides the per-project transcript directory name Claude Code derives from the project path (v2.1.234) |

> **These eight rows are changelog-sourced.** The CLI reference page has no dedicated
> environment-variable section, so they are documented from the v2.1.221–v2.1.234
> changelog entries rather than a reference page.

> **`CLAUDE_CODE_DISABLE_1M_CONTEXT` widened in v2.1.223**: it now holds **every** Claude model with a native 1M-token window to 200K via auto-compaction, not just a fixed list of model IDs.

> **`ENABLE_TOOL_SEARCH` on Agent Platform (Vertex AI) and gateways**: Before v2.1.221, tool search was off on Google Cloud's Agent Platform unless you set `ENABLE_TOOL_SEARCH=true`; it is now on there for Claude Opus 4.5, Sonnet 4.5, Haiku 4.5 and later models (earlier models load all MCP tools upfront, and `true` doesn't change that). Tool search is on by default, including behind a custom `ANTHROPIC_BASE_URL` gateway since v2.1.304 (since v2.1.305 a gateway that rejects it with a 400 or 422 is retried without it); set `ENABLE_TOOL_SEARCH=false` to load every tool upfront.

> **OpenTelemetry variables in project settings (v2.1.282)**: project and local settings ignore OpenTelemetry variables that turn on export, set its endpoint, or capture content, such as `CLAUDE_CODE_ENABLE_TELEMETRY` and `OTEL_LOG_*`.

---

## Settings.json Keys

These keys live in a `settings.json` file (`~/.claude/settings.json` for user scope, `.claude/settings.json` for project scope) rather than being passed as flags or env vars. The table below covers a few recently added UI/UX keys; for the managed `enforceAvailableModels` key, see [Advanced Features → Managed Settings](../09-advanced-features/README.md#available-managed-settings).

| Key | Description |
|-----|-------------|
| `respondToBashCommands` | (v2.1.186) Auto-respond to the output of `!` bash commands. Default `true`. Set `false` for context-only (pre-v2.1.186) behavior. See [Advanced Features → Bash Mode](../09-advanced-features/README.md#bash-mode). |
| `wheelScrollAccelerationEnabled` | (v2.1.174) Set to `false` to disable mouse-wheel scroll acceleration in the fullscreen renderer. Useful when fast wheel flicks overshoot. The [settings reference](https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled) gives the default as `true`; changelog v2.1.352 says acceleration is now off by default in Terminal.app, Ghostty and Rex, so set it to `true` to turn it back on there. |
| `footerLinksRegexes` | (v2.1.176) Array of regexes that render matched links as badges in the footer row. Configurable in user or managed settings. |
| `language` | Sets Claude's preferred response language and voice-dictation language (e.g. `"french"`, `"japanese"`). As of **v2.1.176** it also pins the language used for auto-generated session titles. |
| `sandbox.filesystem.disabled` | (v2.1.216) Skips filesystem sandboxing while keeping network egress control enforced. For workflows where file sandboxing breaks tooling but network policy must stay enforced. |
| `emojiCompletionEnabled` | (v2.1.217) Enables emoji shortcode autocomplete in the prompt input (e.g. typing `:heart:` inserts ❤️). Set `false` to disable. |
| `workflowSizeGuideline` | (v2.1.219) Sets the advisory Dynamic workflow size guideline from any settings file. The guideline is guidance Claude aims for, not a hard cap — the default is medium (aim for fewer than 10 agents), or small when signed in on a Pro plan (v2.1.271+), and other sizes or unrestricted can be selected. While this key is set, the "Dynamic workflow size" row is hidden in `/config`. Distinct from `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, which is an enforced concurrency limit. |
| `spellcheck` | (v2.1.235) Underlines misspelled words in the prompt input using whichever of `aspell`, `hunspell`, or `ispell` is on your `PATH`, tried in that order. Object-valued — `{"enabled": true, "language": "en_GB"}` — and off by default. **Read from user settings, the `--settings` flag, and managed settings only**: a `spellcheck` block in a project `.claude/settings.json` or `.claude/settings.local.json` is ignored. See also [Advanced Features → Additional Per-User Settings](../09-advanced-features/README.md#additional-per-user-settings). |
| `modelPicker` | (v2.1.243) Choose which models the `/model` picker lists, in your own order and with your own labels. One of the few settings that **replaces rather than merges** across settings layers. |
| `promptCacheTtl` | (v2.1.243) Choose the prompt cache lifetime for the main conversation. |
| `subagentPromptCacheTtl` | (v2.1.243) The same choice for subagents and other requests outside the main conversation. |
| `modelPricing` | (v2.1.243) **Managed setting.** Supplies your organization's contracted rates so `/cost`, the status line, and telemetry report those instead of list price. |
| `availableModelsMatch` | (v2.1.283) **Managed setting.** With `"exact"`, an `availableModels` entry allows only the model version it names, so new releases stay blocked until listed. |
| `deniedModels` | (v2.1.283) **Managed setting.** Blocks specific models, even when `availableModels` allows them. |
| `keybindingFlavor` | **Deprecated since v2.1.261 and has no effect.** The prompt's word-editing keys always follow readline conventions, as Bash does: `Ctrl+W` deletes back to whitespace, `Alt+F` and `Alt+D` stop at word end, and punctuation separates words. Claude Code still accepts the key, so a settings file that sets it stays valid. (In v2.1.238–v2.1.260 it chose between `"classic"` and `"readline"`.) |
| `bashOutputMaxChars` | (v2.1.261) How many characters of a **successful** Bash or PowerShell command's output Claude receives inline, up to 128K. Past the limit Claude Code saves the output to a file and Claude gets a short preview plus the path. Setting it makes Claude Code ignore `BASH_MAX_OUTPUT_LENGTH`. |
| `taskOutputMaxChars` | (v2.1.261) **Superseded in v2.1.278 and has no effect.** It used to cap how many characters of a **background task's** output Claude received inline when reading it with the `TaskOutput` tool. v2.1.278 removed the `TaskOutput` tool — Claude now reads a background task's output file with `Read` — so this key and `TASK_MAX_OUTPUT_LENGTH` are both inert. Claude Code still accepts the key, so a settings file that sets it stays valid. |
| `maxEffortLevel` | (v2.1.267) Caps the effort level Claude Code may use, on every provider including Bedrock, Vertex, and Foundry. Set it top-level or per-model under `modelSettings`. Users can still pick a lower level. |
| `lockedEffortLevel` | (v2.1.340) **Managed setting.** Locks the effort level for your organization (changelog-sourced; the settings reference doesn't list it yet). |
| `bashEditDiffEnabled` | (v2.1.269) Bash tool results include a diff of the files the command changed. |
| `syncClaudeAiSkills` / `syncClaudeAiPlugins` | (v2.1.275) Set either to `false` to opt out of syncing the skills or plugins you have enabled on your claude.ai account into terminal sessions. |
| `attribution` | (v2.1.281) Set `"attribution": false` to hide all commit and PR attribution. Older CLI versions skip a settings file that holds it, so keep the object form in files shared across versions. |
| `maxProseWidth` | (v2.1.282) Caps the width of Claude's prose in wide terminals; tables and code blocks keep the full width. |
| `idleCompaction` | (v2.1.290) Compacts a long conversation you've stepped away from shortly before its prompt cache expires, so your next message sends a summary instead of the whole conversation. On by default in interactive terminal sessions on the one-hour cache TTL once context reaches 200K tokens (`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`) and about an hour has passed. Since v2.1.314 it also runs in the VS Code chat panel and the Desktop app's Code tab (local or SSH sessions), for subscribers with telemetry off, and on Bedrock, Vertex, Foundry, and LLM gateways once the one-hour prompt cache is on. Set `false` to turn it off, or turn it off from the `Idle compaction` row in `/config` (v2.1.302); `DISABLE_AUTO_COMPACT` also turns it off. |
| `permissions.denyInsteadOfPrompting` | (v2.1.319) `true` denies a tool call that would otherwise wait on a permission prompt, and the turn continues; calls an allow rule, your permission mode or auto mode approves still run. User or managed settings, or `--settings` — a repository can't set it |
| `customHeadersHelper` | (v2.1.341) A command that prints a JSON object of string values, such as `{"X-Workspace-Token": "abc123"}`, for a gateway that needs a short-lived token in an extra header. Claude Code adds the headers to model requests, including ones that don't go to your gateway, but not to MCP, WebFetch, plugin marketplace, or telemetry requests, and requests that carry them don't follow redirects. User or managed settings; ignored in sessions that get their provider from Claude Desktop's configuration or the Enterprise Admin Console. The command reruns when the headers are older than five minutes (or `CLAUDE_CODE_CUSTOM_HEADERS_HELPER_TTL_MS`), when a JWT in them is about to expire, or after a `401`/`403` |

```json
{
  "wheelScrollAccelerationEnabled": false,
  "language": "french",
  "footerLinksRegexes": ["https://jira\\.example\\.com/.*"]
}
```

---

## Quick Reference

### Most Common Commands

```bash
# Interactive session
claude

# Quick question
claude -p "how do I..."

# Continue conversation
claude -c

# Process a file
cat file.py | claude -p "review this"

# JSON output for scripts
claude -p --output-format json "query"
```

### Flag Combinations

| Use Case | Command |
|----------|---------|
| Quick code review | `cat file \| claude -p "review"` |
| Structured output | `claude -p --output-format json "query"` |
| Safe exploration | `claude --permission-mode plan` |
| Autonomous with safety | `claude --permission-mode auto` |
| CI/CD integration | `claude -p --max-turns 3 --output-format json` |
| Resume work | `claude -r "session-name"` |
| Custom model | `claude --model opus "complex task"` |
| Minimal mode | `claude --bare "quick query"` |
| Budget-capped run | `claude -p --max-budget-usd 2.00 "analyze code"` |

---

## Troubleshooting

### Command Not Found

**Problem:** `claude: command not found`

**Solutions:**
- Install Claude Code: `curl -fsSL https://claude.ai/install.sh | bash` (native, recommended) or `npm install -g @anthropic-ai/claude-code`
- Check PATH includes `~/.local/bin` (native install) or npm's global bin directory
- Run `claude doctor`

### API Key Issues

**Problem:** Authentication failed

**Solutions:**
- Set API key: `export ANTHROPIC_API_KEY=your-key`
- Check key is valid and has sufficient credits
- Verify key permissions for the model requested

### Session Not Found

**Problem:** Cannot resume session

**Solutions:**
- List available sessions to find correct name/ID
- Sessions may expire after period of inactivity
- Use `-c` to continue most recent session

### Output Format Issues

**Problem:** JSON output is malformed

**Solutions:**
- Use `--json-schema` to enforce structure
- Add explicit JSON instructions in prompt
- Use `--output-format json` (not just asking for JSON in prompt)

### Permission Denied

**Problem:** Tool execution blocked

**Solutions:**
- Check `--permission-mode` setting
- Since v2.1.302, a `claude -p` or Agent SDK run with no permission mode set starts in Manual mode (config value `default`) and denies tool calls that need approval; pass `--permission-mode` (for example `auto` or `acceptEdits`) or `--allowedTools`.
- Review `--allowedTools` and `--disallowedTools` flags
- Use `--dangerously-skip-permissions` for automation (with caution)

---

## Additional Resources

- **[Official CLI Reference](https://code.claude.com/docs/en/cli-reference)** - Complete command reference
- **[Headless Mode Documentation](https://code.claude.com/docs/en/headless)** - Automated execution
- **[Slash Commands](../01-slash-commands/)** - Custom shortcuts within Claude
- **[Memory Guide](../02-memory/)** - Persistent context via CLAUDE.md
- **[MCP Protocol](../05-mcp/)** - External tool integrations
- **[Advanced Features](../09-advanced-features/)** - Planning mode, extended thinking
- **[Subagents Guide](../04-subagents/)** - Delegated task execution

---

*Part of the [Claude How To](../) guide series*

---

**Last Updated**: December 26, 2026
**Claude Code Version**: 2.1.358
**Sources**:
- https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-messages
- https://code.claude.com/docs/en/permission-modes#time-limits-and-denials-in-auto-and-bypasspermissions-modes
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning
- https://code.claude.com/docs/en/model-config#adjust-effort-level
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/troubleshoot-install#fix-an-npm-12-install
- https://code.claude.com/docs/en/model-config#send-no-effort-level
- https://code.claude.com/docs/en/changelog#2-1-311
- https://code.claude.com/docs/en/changelog#2-1-314
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://code.claude.com/docs/en/workflows#set-a-size-guideline
- https://code.claude.com/docs/en/tools-reference#task-tool-availability
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/changelog#2-1-174
- https://code.claude.com/docs/en/changelog#2-1-176
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/settings
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs/en/troubleshooting
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://www.anthropic.com/news/claude-opus-4-8
- https://github.com/anthropics/claude-code/releases/tag/v2.1.117
- https://github.com/anthropics/claude-code/releases/tag/v2.1.139
- https://github.com/anthropics/claude-code/releases/tag/v2.1.142
- https://github.com/anthropics/claude-code/releases/tag/v2.1.154
- https://code.claude.com/docs/en/plugins
- https://code.claude.com/docs/en/overview
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/cli-reference.md
- https://code.claude.com/docs/en/settings.md
- https://code.claude.com/docs/en/settings-reference
- https://code.claude.com/docs/en/fast-mode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://github.com/anthropics/claude-code/releases/tag/v2.1.282
- https://github.com/anthropics/claude-code/releases/tag/v2.1.283
- https://code.claude.com/docs/en/settings-reference#ultracode
- https://github.com/anthropics/claude-code/releases/tag/v2.1.284
- https://github.com/anthropics/claude-code/releases/tag/v2.1.285
- https://code.claude.com/docs/en/permission-modes
- https://github.com/anthropics/claude-code/releases/tag/v2.1.287
- https://github.com/anthropics/claude-code/releases/tag/v2.1.288
- https://github.com/anthropics/claude-code/releases/tag/v2.1.290
- https://github.com/anthropics/claude-code/releases/tag/v2.1.293
- https://code.claude.com/docs/en/cli-reference#cli-commands
- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/troubleshoot-install#command-not-found-claude-after-installation
- https://code.claude.com/docs/en/self-hosted-environments-reference
- https://code.claude.com/docs/en/settings-reference#idlecompaction
- https://code.claude.com/docs/en/prompt-caching#compacting-the-conversation
- https://code.claude.com/docs/en/agent-view
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/changelog#2-1-300
- https://code.claude.com/docs/en/changelog#2-1-301
- https://code.claude.com/docs/en/changelog#2-1-302
- https://github.com/anthropics/claude-code
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://code.claude.com/docs/en/changelog#2-1-309
- https://code.claude.com/docs/en/errors#workspace-not-trusted-when-running-claude-ultrareview
- https://code.claude.com/docs/en/ultrareview#trust-the-folder-before-the-review-runs
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/ultrareview#run-ultrareview-non-interactively
- https://code.claude.com/docs/en/settings-reference#axscreenreader
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/changelog#2-1-304
- https://code.claude.com/docs/en/mcp#configure-tool-search
- https://code.claude.com/docs/en/mcp#tool-search-through-a-gateway
- https://code.claude.com/docs/en/permission-modes#default-classifier-model
- https://code.claude.com/docs/en/permission-modes#which-mode-a-non-interactive-run-starts-in
- https://code.claude.com/docs/en/prompt-caching#turning-on-fast-mode
- https://code.claude.com/docs/en/changelog#2-1-307
- https://code.claude.com/docs/en/scheduled-tasks
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/model-config#work-with-fable
- https://code.claude.com/docs/en/model-config#version-history
- https://code.claude.com/docs/en/model-config#effort-level-of-subagents-and-teammates
- https://code.claude.com/docs/en/fast-mode#use-fast-mode-on-agent-platform
- https://code.claude.com/docs/en/changelog#2-1-322
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/permissions#read-only-commands
- https://code.claude.com/docs/en/agent-view#dispatch-defaults
- https://code.claude.com/docs/en/mcp#mcp-client-runtimes
- https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
- https://code.claude.com/docs/en/settings-reference#permissions-denyinsteadofprompting
- https://code.claude.com/docs/en/changelog#2-1-317
- https://code.claude.com/docs/en/changelog#2-1-323
- https://code.claude.com/docs/en/permissions#wildcard-patterns
- https://code.claude.com/docs/en/changelog#2-1-325
- https://code.claude.com/docs/en/model-config#which-ids-claude_code_max_context_tokens-applies-to
- https://code.claude.com/docs/en/changelog#2-1-326
- https://code.claude.com/docs/en/changelog#2-1-327
- https://code.claude.com/docs/en/changelog#2-1-330
- https://code.claude.com/docs/en/model-config#correct-the-window-for-a-gateway-or-custom-model-id
- https://code.claude.com/docs/en/permission-modes#critical-paths
- https://code.claude.com/docs/en/authentication
- https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model
- https://code.claude.com/docs/en/model-config#answer-the-one-time-400k-prompt
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/cli-reference#cli-flags
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/settings-reference#customheadershelper
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-340
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/model-config#save-a-window-for-cloud-sessions
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit
- https://code.claude.com/docs/en/monitoring-usage#cost-counter
- https://code.claude.com/docs/en/settings-reference#wheelscrollaccelerationenabled
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/permissions#process-wrappers
- https://code.claude.com/docs/en/headless#read-answers-when-background-work-starts-another-turn
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/changelog#2-1-352
- https://code.claude.com/docs/en/changelog#2-1-353
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
- https://code.claude.com/docs/en/amazon-bedrock#when-a-default-model-would-run-outside-your-region
**Compatible Models**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.6, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5
