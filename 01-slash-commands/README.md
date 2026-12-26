<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../resources/logos/claude-howto-logo.svg">
</picture>

# Slash Commands

## Overview

Slash commands are shortcuts that control Claude's behavior during an interactive session. They come in several types:

- **Built-in commands**: Provided by Claude Code (`/help`, `/clear`, `/model`)
- **Skills**: User-defined commands created as `SKILL.md` files (`/optimize`, `/pr`)
- **Plugin commands**: Commands from installed plugins (`/frontend-design:frontend-design`)
- **MCP prompts**: Commands from MCP servers (`/mcp__github__list_prs`)

> **Note**: Custom slash commands have been merged into skills. Files in `.claude/commands/` still work, but skills (`.claude/skills/`) are now the recommended approach. Both create `/command-name` shortcuts. See the [Skills Guide](../03-skills/) for the full reference.

## Built-in Commands Reference

Built-in commands are shortcuts for common actions. There are **60+ built-in commands** and **about 20 bundled skills** (some feature-gated) available. Type `/` in Claude Code to see the full list, or type `/` followed by any letters to filter.

> **Note**: Since v2.1.236, pressing Enter on a mistyped slash command — or on a command that is not available in the current session — reports an error instead of silently running the closest fuzzy match. Unambiguous prefixes and defined aliases still run as before.

| Command | Purpose |
|---------|---------|
| `/access` | Open a read-only list of the verification programs your claude.ai account is in, such as the Cyber Verification Program. Requires a Claude subscription |
| `/add-dir <path>` | Add working directory |
| `/advisor [model\|off]` | **Deprecated**: turns off starting January 2027 (see [Deprecated Commands](#deprecated-commands)). Configure the advisor. Opens as an interactive dialog; in the desktop app, Remote Control, and headless (`-p` / Agent SDK) sessions it takes a text form instead — bare `/advisor`, `/advisor <model>`, or `/advisor off` (v2.1.260+) |
| `/agents` | No longer a working command: the interactive wizard was removed in v2.1.198, and since v2.1.281 `/agents` no longer appears in the `/` menu or `/help` — typing it only explains where the wizard went. Ask Claude to create or manage subagents, or edit `.claude/agents/` files directly |
| `/artifacts` | List artifacts you own or that are shared with you, then attach one to the session, open it in your browser, or copy its link (v2.1.208+). Deleting one with `d` asks to confirm: 1 or Enter keeps it, 2 deletes it, Esc cancels (v2.1.305) |
| `/auto-mode-setup` | Draft `autoMode.environment` entries from your project and recent sessions, review the draft, and save it to your user settings. Pro/Max/Ultra/Team: v2.1.228+ (v2.1.233+ on native Windows); Enterprise or Console API key: v2.1.283+. Also available on Bedrock, Vertex, Foundry, the Claude apps gateway and telemetry-off sessions since v2.1.304 |
| `/branch [name]` | Switch into a copy of the conversation at this point, preserving the original (return to it with `/resume`) |
| `/fork [prompt]` | Copy the current conversation into a new **background session** and keep working here; the two are independent from that point on and the copy gets its own row in `claude agents` (v2.1.212+). Except when the copy edits in place, Claude Code instructs it to create a worktree of its own before making code changes (isolation instruction requires v2.1.221+) |
| `/subtask <task>` | Spawn a **forked subagent** that inherits the full conversation and works on the task while you keep going; its result returns to this conversation when it finishes (v2.1.212+) |
| `/btw [question]` | Ask an ephemeral side question while Claude is working on the main task; doesn't pollute the main conversation context. Bare `/btw` reopens your last side question (v2.1.212+) |
| `/cd <path>` | Move the session to a new working directory without breaking the prompt cache (added v2.1.169) |
| `/chrome` | Configure Chrome browser integration |
| `/clear` | Clear conversation (aliases: `/reset`, `/new`) |
| `/color [color\|default]` | Set prompt bar color. Bare `/color` (no args) picks a random session color (v2.1.128+); pass a color name or hex to set explicitly. |
| `/compact [instructions]` | Compact conversation with optional focus instructions. A failed compact now displays as an error in the UI instead of silently doing nothing (v2.1.216) |
| `/config` | Open Settings (alias: `/settings`) |
| `/context` | Visualize context usage as colored grid. Shows an explicit warning when usage is over the context window limit (v2.1.216). Since v2.1.319 Claude reads only the table, not the grid, and at the terminal that table stays short: each of its lists keeps its 10 largest rows, and MCP tools that load on demand share one row per server until they're called. |
| `/copy [N]` | Copy assistant response to clipboard; `w` writes to file |
| `/cost` | Typing-shortcut alias for `/usage` — opens the cost tab (v2.1.118+) |
| `/desktop` | Continue in Desktop app (alias: `/app`). With a Claude subscription, it saves your session, opens it in the app, and exits. With a Claude Console account or an API key, it asks what to open in the app, such as a copy of your session or a new session; that needs v2.1.347 or later (or v2.1.339 or later with feature-flag fetching on) and isn't available through an LLM gateway. It isn't available on a third-party provider or in a Claude apps gateway session ([Desktop docs](https://code.claude.com/docs/en/desktop#coming-from-the-cli)) |
| `/diff` | Interactive diff viewer for uncommitted changes. In fullscreen rendering it instead opens a diff panel beside the conversation that stays open while you keep working — it lists changed files with added/removed line counts and refreshes every time Claude edits a file or runs a shell command; run `/diff` again or click `✕` to close it (v2.1.260+). The classic renderer opens the viewer in place of the prompt. Since v2.1.352 it shows a tab for each of the session's repositories, such as one added with `/add-dir`, and works in a session started in a folder that holds several repositories (changelog) |
| `/doctor` | Diagnose installation health — openable while Claude is responding; a bundled skill: Claude checks your setup and proposes fixes it applies after you confirm (`claude doctor` runs read-only diagnostics); on Pro, Max, Ultra, Team, and Enterprise plans the checkup also proposes the changes `/usage` recommends (v2.1.305; skipped while Remote Control is connected); `/doctor prompt-audit` (also `/checkup prompt-audit`) audits CLAUDE.md files, skills, agents, and commands for prompting patterns written for older models (v2.1.283); since v2.1.354 it also checks saved memories and finds writing-style rules, such as "sacrifice grammar", that make Claude's writing worse (changelog) |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | Set effort level via interactive arrow-key slider. Levels: `low` → `medium` → `high` → `xhigh` (new in v2.1.111) → `max`. Default is `medium` on Opus 5.5 and later (Opus 5.6 is the default model on most plans and providers since v2.1.354), Sonnet 5.5 and later, Haiku 5.5, and Fable 5.2, `high` on Fable 5.1, Fable 5, Opus 5, Sonnet 5, and Opus 4.8, and `xhigh` on Opus 4.7; `xhigh` needs Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 or later, Sonnet 5.5 or later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, or Opus 4.7; `max` works on Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 and Sonnet 4.6. A level saved before `/effort` became per-model doesn't apply to newly released models such as Opus 5.5 (v2.1.280), and a level you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over to Opus 5.6 or Sonnet 5.6 (v2.1.354, changelog). To move one level for the current session only, press `Shift+Up` or `Shift+Down`, or `Ctrl+X` and then `=` or `-` ([requirements](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)). The slider also has an **Ultracode** toggle (Tab, or `/effort ultracode [on\|off]`) — not a model effort level: it has Claude orchestrate dynamic workflows at whichever effort level the session runs at. Since v2.1.284 it no longer forces `xhigh` and stays on when you change the level; `/effort ultracode` lasts for the session, and the `ultracode` setting makes it persist. Run while Claude is working, the new level starts with your next message; to switch within the current turn, queue a message (such as `keep going`) while Claude is running tool calls |
| `/exit` | Exit the REPL (alias: `/quit`) |
| `/export [filename]` | Export the current conversation to a file or clipboard |
| `/usage-credits` | Configure extra usage for rate limits (renamed from `/extra-usage` in v2.1.144; `/extra-usage` still works as an alias) |
| `/fast [on\|off]` | Toggle fast mode. On the Anthropic API it applies to Fable 5.2 (v2.1.321+), Opus 5.5 (the fast-mode default since v2.1.280), and Opus 5. It isn't generally available for Opus 5.6 there: with fast mode on, new terminal, VS Code and Agent SDK sessions start on Opus 5.5 ([fast mode docs](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)). Opus 5.6 runs fast on Google Cloud's Agent Platform and Claude Models on Google Cloud (v2.1.354). Fast mode on Opus 4.8 was removed on November 30, 2026: fast requests on Opus 4.8 now return an error, so switch to Opus 5.5 to keep the speedup, or run `/fast off` to stay on Opus 4.8 at standard speed |
| `/feedback` | Submit feedback. Since v2.1.141, can attach recent sessions (last 24h or 7d) so reports spanning more than one session include context. As of v2.1.178, `/bug` requires a description before it can be submitted. |
| `/focus` | Toggle focus view (added v2.1.110; replaces `Ctrl+O` for focus toggle) |
| `/goal <statement>` | Register a session-level completion condition; Claude keeps working until the goal is met. `/goal clear` removes it. Active goal appears in the status line, with a live overlay panel showing elapsed time, turn count, and token usage (added v2.1.139). |
| `/help` | Show help |
| `/hooks` | View hook configurations |
| `/ide` | Manage IDE integrations. Since v2.1.318, starting `claude` in an IDE's integrated terminal no longer installs or updates the IDE extension: install it from the editor's extensions view (or run `/ide` from an outside terminal); until it's installed, `/ide` reports "No available IDEs detected". |
| `/init` | Initialize `CLAUDE.md`. Set `CLAUDE_CODE_NEW_INIT=1` for interactive flow |
| `/insights` | Generate session analysis report |
| `/install-github-app` | Set up GitHub Actions app |
| `/install-slack-app` | Install Slack app |
| `/keybindings` | Open keybindings configuration |
| `/fewer-permission-prompts` | Analyze recent Bash/MCP tool calls and add a prioritized allowlist to `.claude/settings.json` to reduce permission prompts (added v2.1.111) |
| `/login` | Switch Anthropic accounts |
| `/logout` | Sign out from your Anthropic account |
| `/mcp` | Manage MCP servers and OAuth |
| `/memory` | Edit `CLAUDE.md`, toggle auto-memory |
| `/mobile` | QR code for mobile app (aliases: `/ios`, `/android`) |
| `/model [model]` | Select model with left/right arrows for effort. Since v2.1.153, the choice is **saved as the default** for new sessions (matching the IDE); press `s` after selecting to apply it to the current session only. (The keybinding `modelPicker:setAsDefault` was renamed to `modelPicker:thisSessionOnly`; the old `d` action is now `s`.) From v2.1.219 the picker showed the merged Opus row as "Opus (1M context)"; v2.1.283 drops that label from the Opus and Default rows where Opus already has a 1M window (the window is unchanged). Since v2.1.319 older models are grouped under a **More models** row; since v2.1.321 it is an unnumbered row below every other, so opening it doesn't renumber the rest. Since v2.1.336 it leaves out retired models, except the one in use, and since v2.1.339 it lists Haiku 5.5 on Bedrock, Vertex and Foundry (both changelog-sourced; the `haiku` alias there still resolves to Haiku 4.5, per the model configuration docs). Since v2.1.345, on Bedrock and Vertex it also lists versions older than one you pin with a setting such as `ANTHROPIC_DEFAULT_OPUS_MODEL` (use `modelPicker` to set your own list), and on Bedrock, Vertex and Foundry it no longer leaves you on a model your account can't use or hides other versions of the model you're on (changelog). |
| `/output-style [name]` | List and switch output styles (re-added in v2.1.269 after being removed in v2.1.91). With no argument it lists the styles and marks the current one. Works in headless and Remote Control sessions; the selection is saved to `.claude/settings.local.json` |
| `/passes` | Share free week of Claude Code |
| `/permissions` | View/update permissions (alias: `/allowed-tools`) |
| `/plan [description]` | Enter plan mode |
| `/plugin` | Manage plugins |
| `/proactive` | Alias for `/loop` (added v2.1.105) |
| `/powerup` | Discover features through interactive lessons with animated demos |
| `/privacy-settings` | Privacy settings (Pro/Max/Ultra only) |
| `/changelog` | Browse and search the release notes for each version (v2.1.345+). Alias: `/release-notes`, the command's old name |
| `/recap` | Show session recap / summary when returning to a session (added v2.1.108) |
| `/reload-plugins` | Reload active plugins. Since v2.1.221 most installs activate immediately, so this is only needed when the install summary says `Run /reload-plugins to activate.` For a plugin installed from your shell, the [plugin install docs](https://code.claude.com/docs/en/plugins/install#install-from-your-shell) say to start a new session or run `/reload-plugins` in a session that's already open; changelog v2.1.339 says open sessions now load newly installed plugins on their own. Available in headless sessions as of v2.1.260, so it also appears in the Claude Code Desktop and SDK command lists |
| `/reload-skills` | Re-scan skill directories without restarting the session (added v2.1.152). Since v2.1.304 it sends Claude only new or changed skills; compaction now re-sends the skill list by itself, so you don't need `/reload-skills` after compacting |
| `/remote-control` | Remote control from claude.ai (alias: `/rc`). The [Remote Control docs](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) say a name you pass, as in `/remote-control My Project`, sets the session title; changelog v2.1.347 says `/remote-control <message>` turns Remote Control on and sends the message to Claude, `/rename` names the session, and `/remote-control off` turns it off |
| `/remote-env` | Configure default remote environment |
| `/rename [name]` | Rename session |
| `/restart` | Restart Claude Code and resume this session to apply an installed update; run it when the footer offers it after an update installs. Requires a Pro, Max, or Ultra plan and a native install on macOS or Linux (not WSL); v2.1.288+ (alias: `/update`) |
| `/resume [session]` | Resume conversation (alias: `/continue`) |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | Alias of `/code-review` (v2.1.223): reviews the current diff, or a PR number, branch, or path you pass — e.g. `/review 1234`. Takes the same effort levels and flags. With no level given, it reuses the last `low`–`max` level you typed |
| `/rewind` | Rewind conversation and/or code (aliases: `/checkpoint`, `/undo`) |
| `/sandbox` | Toggle sandbox mode |
| `/schedule [description]` | Create, update, list, or run cloud scheduled tasks (formerly routines). Alias: `/routines` |
| `/scroll-speed` | Open an interactive dialog to tune mouse-wheel scroll speed in fullscreen mode: press ←/→ to adjust, `r` to reset, Enter to save. Saved to `~/.claude/settings.json` (added v2.1.139). |
| `/security-review` | Analyze branch for security vulnerabilities |
| `/skill-doctor` | Show which loaded skills go unused and what each one costs in context, so you can decide which to turn off. The report opens in the `/plugin` manager's **Stats** tab; in non-interactive `-p` mode it prints as text. Over Remote Control it replies `Skill usage reports are not available on this connection.` — run it in the terminal on the machine hosting the session (requires v2.1.252+) |
| `/skills` | List available skills |
| `/stats` | Typing-shortcut alias for `/usage` — opens the stats tab (daily usage, sessions, streaks) (v2.1.118+) |
| `/stickers` | Check Claude Code sticker availability |
| `/status` | Show version, model, account, and a `Session kind` row reading `background job · attached`, `background job · unattended`, or `interactive` (row added v2.1.221). Openable while Claude is responding |
| `/statusline` | Configure status line |
| `/tasks` | List/manage background tasks. Since v2.1.319 an **Earlier in this session** row lists finished subagents, so you can reopen one and message it even after it leaves the list or you restart. Since v2.1.329 it also lists this session's scheduled tasks, `/loop` wakeups, the goal and this conversation's forks, and `x` stops one after asking (changelog; the commands reference doesn't list these yet). |
| `/team-onboarding` | Generate a teammate ramp-up guide from your last 30 days of Claude Code sessions, commands, and MCP usage; on Team and Enterprise plans it also returns a share link (new in v2.1.101) |
| `/teleport` | Resume a Claude Code on the web session in this terminal; opens a picker of your web sessions (alias: `/tp`). Requires a claude.ai subscription |
| `/terminal-setup` | Configure terminal keybindings |
| `/theme` | Open theme picker / manage custom themes (v2.1.118). Define custom themes via JSON in `~/.claude/themes/<name>.json` |
| `/tui [classic\|fullscreen]` | Set the terminal UI renderer (`fullscreen` gives flicker-free rendering) and relaunch into it; `classic` (v2.1.327+) or `default` selects the classic renderer; a bare `/tui` prints the current renderer (added v2.1.110) |
| `/ultrareview` | Comprehensive cloud-based multi-agent code review (added v2.1.111). The preferred invocation is now `/code-review ultra`; `/ultrareview` remains as an alias. Includes 3 free runs on Pro, Max, and Ultra, then requires usage credits |
| `/upgrade` | Open upgrade page for higher plan tier |
| `/usage` | Canonical usage dashboard (v2.1.118) — combines plan usage limits, rate limits, cost, and daily session stats. `/cost` and `/stats` are typing-shortcut aliases that open specific tabs. Warns about max effort, workflows, always-on context and large tool results (v2.1.299); since v2.1.305 each warning is a one-line fix and pressing `f` applies the ones Claude Code can make |
| `/voice` | Toggle push-to-talk voice dictation |
| `/workflows` | View running and completed dynamic workflow runs (added v2.1.154). See [Dynamic Workflows](../09-advanced-features/README.md#dynamic-workflows) |

> **Why `/cd` matters:** changing directories used to lose cache warmth (making the next turn slower and costlier); `/cd` preserves the prompt cache across the switch.

### Bundled Skills

These skills ship with Claude Code and are invoked like slash commands:

| Skill | Purpose |
|-------|---------|
| `/batch <instruction>` | Orchestrate large-scale parallel changes using worktrees |
| `/claude-api` | Load Claude API reference for project language. Subcommands include `api-version` (move code to a newer API version, v2.1.307+), `managed-agents-secure` (audit a Managed Agent's settings, v2.1.304+), and `latency-optimize` (find where your Claude API code makes people wait and try faster settings against your eval, v2.1.319+) |
| `/dataviz` | Chart and dashboard design guidance with a runnable color-palette validator (v2.1.198) |
| `/debug [description]` | Enable debug logging |
| `/design [description]` | Create a **design canvas** — a multi-artboard visual design (UI mockups, screen flows, landing pages, posters) published as an artifact and refined visually rather than in code. Use it instead of hand-writing HTML when the layout is what you want to iterate on. Requires v2.1.265+, a session where artifacts are available, and an account with the Design template; not available on Bedrock, Vertex, Foundry, or Claude Platform on AWS. Standalone Claude Design (claude.ai/design) has closed, so `/design consent`, `/design revoke` and `/design-login` were removed in v2.1.349, and `/design-sync` now publishes your repo's design system only to a Design System artifact (v2.1.349). |
| `/loop [interval] [prompt]` | Run prompt repeatedly on interval |
| `/code-review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [--max-findings n\|all\|default] [pr#\|branch\|path]` | Review the current diff — or a PR number, branch, or path you pass — for correctness bugs. With no target, it reviews your branch's commits ahead of your `origin` remote's default branch, plus your uncommitted changes to tracked files. A branch stacked with Graphite or git-town is compared against its parent branch (v2.1.347+). On Claude Opus 5 at `medium` or `high` effort, the review compares against your branch's upstream instead, so pass a target such as `main...my-feature` to review the whole branch ([local code review docs](https://code.claude.com/docs/en/code-review-local#choose-what-to-review)). Pass `--fix` to apply findings, `--comment` to post them as inline GitHub PR comments, or `ultra` to run a deep cloud review; with `ultra` on a `github.com` PR target, `--post` preselects posting the findings to the PR. With no effort level given, the review reuses the last level you typed (v2.1.223). Originally absorbed `/simplify` in v2.1.147, but `/simplify` returned as a distinct command in v2.1.154. Pass `--max-findings <n>\|all` to report more or fewer findings than the usual limit; the choice is reused until you pass `--max-findings default` (v2.1.288). On most models it reports only bugs and CLAUDE.md violations and ends each summary with a suggested fix; run `/simplify` for reuse, simplification and efficiency cleanups (v2.1.328, changelog). The [local code review docs](https://code.claude.com/docs/en/code-review-local#how-findings-are-reported) mark each finding Important, Pre-existing or Nit; changelog v2.1.347 says findings about security or your `REVIEW.md` are now labeled and "Important" is gone, because any finding with no label is important. Below `max` effort on Fable models and Opus 5.5 or later, it hides nits and pre-existing bugs, unless they're about security or `REVIEW.md`. Pass `--include-nits` or `--include-pre-existing` (v2.1.339+) to show them. The [local code review docs](https://code.claude.com/docs/en/code-review-local#show-nits-and-pre-existing-bugs) say this default applies in the terminal, with `claude -p` and the Agent SDK from v2.1.347, and in VS Code, the desktop app and cloud sessions from v2.1.348; changelog v2.1.348 names the terminal and cloud, and changelog v2.1.352 names `claude -p` and VS Code. `/code-review --stack` (v2.1.352) reviews a branch and the branches it is stacked on in one run, with findings grouped by branch; with `--comment`, each finding goes to its own branch's pull request (changelog-sourced; the local code review docs don't list it yet). Local reviews follow the root `REVIEW.md` from your `origin` remote's default branch, as of your last fetch (v2.1.333+), and, with a commit range or no target, the default branch's `REVIEW.md` files in most subdirectories with committed changes (v2.1.334+). v2.1.337 fixed reviews skipping some `REVIEW.md` rules: past 150,000 bytes, in folders with brackets or parentheses in their name, and sometimes in every folder of a large repository; v2.1.341 fixed `/code-review` not following a repository's `REVIEW.md` in cloud sessions (changelog). v2.1.345 fixed it asking for permission at every read when the branch or commit isn't checked out, and v2.1.346 fixed a review of a branch in a shallow clone reporting changes that the branch never made (changelog). |
| `/eval-builder [question]` | Test `/code-review` on your repository's past bugs and tune `REVIEW.md` from the results, or test a Claude Approvals custom classifier. In public beta. Requires a Claude subscription sign-in, Claude Code v2.1.346 or later, and feature-flag fetching, per the [eval-builder docs](https://code.claude.com/docs/en/eval-builder); changelog v2.1.347 lists `/eval-builder` as added in that release (beta on paid Claude plans) |
| `/simplify` | Run a cleanup-only review (reuse / simplification / efficiency / altitude) and apply the fixes; does **not** hunt for bugs — use `/code-review` for that. Briefly an alias of `/code-review --fix` (v2.1.152), it became cleanup-only in v2.1.154 |

### Deprecated Commands

| Command | Status |
|---------|--------|
| `/pr-comments` | Removed in v2.1.91 — ask Claude directly to view PR comments |
| `/vim` | Removed in v2.1.92 — use /config → Editor mode |
| `/design consent`, `/design revoke`, `/design-login` | Removed in v2.1.349 — standalone Claude Design has closed, and `/design-sync` no longer needs them |
| `/advisor` | Deprecated. It turns off on January 5, 2027 UTC for Claude subscriptions and Console accounts. It turns off on January 20, 2027 UTC for Enterprise organizations billed through AWS Marketplace, and for Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) on v2.1.353+. The [advisor docs](https://code.claude.com/docs/en/advisor) recommend picking one strong model with `/model` instead. To keep the advisor after it turns off, set `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` (v2.1.353+) and restart Claude Code |

### Recent Changes

- `/fork` and `/subtask` swapped roles in **v2.1.212**. `/fork` now copies the conversation into a new independent background session; the forked-subagent behavior it used to have moved to the new `/subtask` command. History: `/fork` was an alias for `/branch` from v2.1.77 to v2.1.161; from v2.1.161 to v2.1.211 it started a forked subagent (what `/subtask` does now). When agent view is turned off, `/subtask` is unavailable and `/fork` keeps the forked-subagent behavior
- `/resume` (no arguments) opens a picker of past sessions — including ones removed from the visible list — and resumes the chosen one as a background session (v2.1.212)
- `/resume` and `claude --resume` on a session that is running in the background open that session instead of refusing, and `claude --resume <id> "prompt"` sends the prompt as its next turn (v2.1.285)
- `/output-style` was deprecated (v2.1.73) and removed (v2.1.91), then **re-added in v2.1.269** — it is a live command again in v2.1.278, and works in headless and Remote Control sessions. Output styles also remain available via `/config` → Output style or the `outputStyle` setting; the built-ins are Default, Proactive, Explanatory, Learning, and Concise (added in v2.1.237)
- `/review` became a full alias of `/code-review` — same targets, effort levels, and flags (v2.1.223). History: it first moved onto the `/code-review medium` engine in v2.1.186 while remaining PR-only
- `/effort` command added; `max` level available on Opus 4.6+ (originally Opus 4.6-only)
- `/voice` command added for push-to-talk voice dictation
- `/schedule` command added for creating/managing scheduled tasks
- `/color` command added for prompt bar customization
- /pr-comments removed in v2.1.91 — ask Claude directly to view PR comments
- /vim removed in v2.1.92 — use /config → Editor mode instead
- `/ultraplan` was removed in v2.1.222 — use plan mode instead
- /powerup added for interactive feature lessons
- /sandbox added for toggling sandbox mode
- `/model` picker now shows human-readable labels (e.g., "Sonnet 4.6") instead of raw model IDs
- `/resume` supports `/continue` alias
- MCP prompts are available as `/mcp__<server>__<prompt>` commands (see [MCP Prompts as Commands](#mcp-prompts-as-commands))
- `/team-onboarding` added for auto-generating teammate ramp-up guides (v2.1.101)
- `/tui` command added for flicker-free fullscreen TUI rendering (v2.1.110)
- `/focus` command added for focus view toggle; `Ctrl+O` now only toggles verbose transcript (v2.1.110)
- `/recap` command added to manually trigger session context recap (v2.1.108)
- `/undo` added as alias for `/rewind` (v2.1.108); it remains an alias of `/rewind`, alongside `/checkpoint`
- `/proactive` added as alias for `/loop` (v2.1.105)
- `/effort` gained interactive arrow-key slider and new `xhigh` level between `high` and `max`; default effort raised to `xhigh` for Opus 4.7 plans (v2.1.111). On Opus 4.8 the default is `high` (v2.1.154); Opus 5 also defaults to `high` (v2.1.219); Opus 5.5 and later default to `medium`
- `/ultrareview` added for comprehensive cloud-based multi-agent code review (v2.1.111)
- `/fewer-permission-prompts` added to analyze Bash/MCP tool calls and reduce permission prompts via an allowlist in `.claude/settings.json` (v2.1.111)
- Auto mode no longer requires the `--enable-auto-mode` flag for Max subscribers on Opus 4.7 (v2.1.112)
- `/goal` added — session-level completion condition that Claude works toward across turns; live overlay shows elapsed time, turn count, and token usage (v2.1.139)
- `/scroll-speed` added — tune mouse-wheel scroll speed of the TUI live-preview pane; persists per-machine (v2.1.139)
- `/reload-skills` added — re-scan skill directories without restarting the session (v2.1.152)
- `/model` now saves the selected model as the default for new sessions; press `s` for session-only (keybinding `modelPicker:setAsDefault` → `modelPicker:thisSessionOnly`) (v2.1.153)
- `/workflows` added — view running and completed dynamic workflow runs (v2.1.154)
- `/simplify` returned as a distinct cleanup-only review command (reuse / simplification / efficiency / altitude), separate from `/code-review`'s bug hunt (v2.1.154)
- `/status` gained a `Session kind` row distinguishing attached and unattended background jobs from interactive sessions (v2.1.221)
- Plugin installs now activate immediately when it is safe to do so; `/reload-plugins` is only needed when the install summary asks for it (v2.1.221)
- `/ultraplan` removed — use plan mode (v2.1.222)
- `/code-review` and `/review` remember the last effort level you typed when you omit one (v2.1.223)
- `/code-review ultra` became the preferred entry point for cloud multi-agent review; `/ultrareview` stays as an alias (v2.1.223)
- `/code-review` at `high`, `xhigh`, and `max` effort now runs in a background agent like the other levels (v2.1.232)
- The startup tip suggesting you create custom subagents, and the matching nudge in the `/powerup` tour, were removed (v2.1.232)
- `/permissions` can now be opened while Claude is working — rule changes apply to the rest of the current turn (v2.1.234)
- `/add-dir <path>` can now be used while Claude is working; the `/add-dir`, `/autocompact`, `/theme`, `/help`, `/config`, and `/advisor` dialogs open mid-turn **in the fullscreen TUI**, instead of queuing until Claude finishes responding (`/bug` already opened immediately, since v2.1.232) (v2.1.234)
- `/schedule`, permission prompts and `/loop`'s cloud offer say "cloud scheduled task" instead of "routine" or "cloud schedule"; `/routines` still works (v2.1.332)
- `/model` gains a search box when the list has more than 25 models, matching names and model IDs; press ↓ for `s` and the number keys (v2.1.334)
- `/desktop` and `claude --desktop` work on Windows Arm64 computers (v2.1.334) and on Linux desktops (v2.1.335)
- Tab completes the arguments of `/model`, `/effort`, `/mcp`, `/advisor`, `/tui` and `/color`; in these and the `/plugin` and `/config` menus, Enter runs what you typed unless you arrow to a row (v2.1.335)
- `/mcp enable` and `/mcp disable` with no server name open the MCP screen in the terminal; type `all` to change every server (v2.1.335)
- `/plugin install` takes a git address in a terminal session — a GitHub `owner/repo`, an `https://` clone URL without a username, or a `git@` address — and installs without a confirmation step, so read the plugin's source first (v2.1.337); typing `/plugin install <plugin>@<marketplace>`, or picking the plugin from the command's suggestion list, installs at user scope without a confirmation step (v2.1.339)
- `/release-notes` is now `/changelog`, which shows what's new since your last update and can be searched; the old name still works (v2.1.345)

### `/goal` — Session-Level Completion Condition

> **New in v2.1.139**

Use `/goal` to register a completion condition for the current session. Claude works toward it across turns, and an overlay panel shows elapsed time, turn count, and tokens used. Clear it with `/goal clear`. Works in interactive mode, `claude -p`, and Remote Control. To bound a run, add a limit to the condition, such as `or stop after 20 turns` ([goal docs](https://code.claude.com/docs/en/goal#write-an-effective-condition)); since v2.1.354, Claude Code says when only that limit ended the goal, so the work may be unfinished ([goal docs](https://code.claude.com/docs/en/goal#when-a-goal-ends-at-a-limit-in-its-condition); version from the changelog).

```
User: /goal Migrate the payments service from REST to gRPC and get the integration tests passing.
Claude: Goal registered. I'll work toward this until you clear it.
[Goal panel: ⏱ 0s · turns 0 · tokens 0]

User: start by listing the REST endpoints
Claude: [does the work, panel updates]
```

**Check-in on stalled background tasks (v2.1.234):** while a goal is active, if a background task makes no progress for 30+ minutes, Claude checks in with a status update instead of silently continuing. Tune the threshold (in minutes) with the `CLAUDE_CODE_GOAL_CHECKIN_MINUTES` environment variable, or set it to `0` to disable check-ins entirely.

### `/team-onboarding` — Teammate Ramp-Up Guide

> **New in v2.1.101**

Use `/team-onboarding` to generate a teammate ramp-up guide from your project's local Claude Code usage. Claude analyzes your sessions, commands, and MCP server usage from the past 30 days, then produces an onboarding guide that helps new developers become productive quickly. For claude.ai subscribers on Team and Enterprise plans, it also returns a share link teammates can open directly in Claude Code.

It's a built-in command — nothing to install.

**Usage:**

```bash
claude /team-onboarding
```

The generated guide draws on:

- Workflows that recur across your recent sessions
- The commands you run most often
- The [MCP servers](../05-mcp/README.md) you use

**Availability:** Shipped in Claude Code v2.1.101 (April 11, 2026).

## Custom Commands (Now Skills)

Custom slash commands have been **merged into skills**. Both approaches create commands you can invoke with `/command-name`:

| Approach | Location | Status |
|----------|----------|--------|
| **Skills (Recommended)** | `.claude/skills/<name>/SKILL.md` | Current standard |
| **Legacy Commands** | `.claude/commands/<name>.md` | Still works |

If a skill and a command share the same name, the **skill takes precedence**. For example, when both `.claude/commands/review.md` and `.claude/skills/review/SKILL.md` exist, the skill version is used.

### Migration Path

Your existing `.claude/commands/` files continue to work without changes. To migrate to skills:

**Before (Command):**
```
.claude/commands/optimize.md
```

**After (Skill):**
```
.claude/skills/optimize/SKILL.md
```

### Why Skills?

Skills offer additional features over legacy commands:

- **Directory structure**: Bundle scripts, templates, and reference files
- **Auto-invocation**: Claude can trigger skills automatically when relevant
- **Invocation control**: Choose whether users, Claude, or both can invoke
- **Subagent execution**: Run skills in isolated contexts with `context: fork`
- **Progressive disclosure**: Load additional files only when needed

### Creating a Custom Command as a Skill

Create a directory with a `SKILL.md` file:

```bash
mkdir -p .claude/skills/my-command
```

**File:** `.claude/skills/my-command/SKILL.md`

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

### Frontmatter Reference

| Field | Purpose | Default |
|-------|---------|---------|
| `name` | Command name (becomes `/name`) | Directory name |
| `description` | Brief description (helps Claude know when to use it) | First non-empty line |
| `argument-hint` | Expected arguments for auto-completion | None |
| `allowed-tools` | Tools the command can use without permission | Inherits |
| `model` | Specific model to use | Inherits |
| `disable-model-invocation` | If `true`, only user can invoke (not Claude) | `false` |
| `user-invocable` | If `false`, hide from `/` menu | `true` |
| `context` | Set to `fork` to run in isolated subagent | None |
| `agent` | Agent type when using `context: fork` | `general-purpose` |
| `hooks` | Hooks registered when the skill runs (any hook event; they stay active for the rest of the session) | None |

### Arguments

Commands can receive arguments:

**All arguments with `$ARGUMENTS`:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue by number
---

Fix issue #$ARGUMENTS following our coding standards
```

Usage: `/fix-issue 123` → `$ARGUMENTS` becomes "123"

**Individual arguments with `$0`, `$1`, etc.:**

```yaml
---
name: review-pr
description: Review a PR with priority
---

Review PR #$0 with priority $1
```

Usage: `/review-pr 456 high` → `$0`="456", `$1`="high"

Since v2.1.347, `$N` is a single digit, so use `$ARGUMENTS[10]` for the eleventh argument and later. A `$N` written right after one or two capital letters, such as `ID$1`, stays as written, so use `$ARGUMENTS[1]` there (changelog). See [String Substitutions](../03-skills/README.md#string-substitutions).

`${CLAUDE_PROJECT_DIR}` resolves to the absolute path of the project root (v2.1.196).

### Dynamic Context with Shell Commands

Execute bash commands before the prompt using `` !`command` ``:

> **Note (v2.1.299)**: `UserPromptSubmit` hooks run before the command expands, so a hook that blocks the prompt also stops these `!` commands from running.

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

### File References

Include file contents using `@`:

```markdown
Review the implementation in @src/utils/helpers.js
Compare @src/old-version.js with @src/new-version.js
```

Since v2.1.354, `@` leaves out some symlinks that lead outside the project. To attach one, add a `Read` allow rule for the file that it leads to (changelog).

## Plugin Commands

Plugins can provide custom commands:

```
/plugin-name:command-name
```

Or simply `/command-name` when there are no naming conflicts.

**Examples:**
```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## MCP Prompts as Commands

MCP servers can expose prompts as slash commands:

```
/mcp__<server-name>__<prompt-name> [arguments]
```

**Examples:**
```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### MCP Permission Syntax

Control MCP server access in permissions:

- `mcp__github` - Access entire GitHub MCP server
- `mcp__github__*` - Wildcard access to all tools
- `mcp__github__get_issue` - Specific tool access

> **v2.1.299+:** A rule reaches only the server it names — `mcp__github` no longer matches a server named `github__x` or `github_`. For a server whose normalized name contains `__`, write `mcp__<whole normalized name>__*` (the same applies to subagent `tools:` lists).

## Command Architecture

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

## Command Lifecycle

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

## Available Commands in This Folder

These example commands can be installed as skills or legacy commands.

### 1. `/optimize` - Code Optimization

Analyzes code for performance issues, memory leaks, and optimization opportunities.

**Usage:**
```
/optimize
[Paste your code]
```

### 2. `/pr` - Pull Request Preparation

Guides through PR preparation checklist including linting, testing, and commit formatting.

**Usage:**
```
/pr
```

**Screenshot:**
![/pr](pr-slash-command.png)

### 3. `/generate-api-docs` - API Documentation Generator

Generates comprehensive API documentation from source code.

**Usage:**
```
/generate-api-docs
```

### 4. `/commit` - Git Commit with Context

Creates a git commit with dynamic context from your repository.

**Usage:**
```
/commit [optional message]
```

### 5. `/push-all` - Stage, Commit, and Push

Stages all changes, creates a commit, and pushes to remote with safety checks.

**Usage:**
```
/push-all
```

**Safety Checks:**
- Secrets: `.env*`, `*.key`, `*.pem`, `credentials.json`
- API Keys: Detects real keys vs. placeholders
- Large files: `>10MB` without Git LFS
- Build artifacts: `node_modules/`, `dist/`, `__pycache__/`

### 6. `/doc-refactor` - Documentation Restructuring

Restructures project documentation for clarity and accessibility.

**Usage:**
```
/doc-refactor
```

### 7. `/setup-ci-cd` - CI/CD Pipeline Setup

Implements pre-commit hooks and GitHub Actions for quality assurance.

**Usage:**
```
/setup-ci-cd
```

### 8. `/unit-test-expand` - Test Coverage Expansion

Increases test coverage by targeting untested branches and edge cases.

**Usage:**
```
/unit-test-expand
```

## Installation

### As Skills (Recommended)

Copy to your skills directory:

```bash
# Create skills directory
mkdir -p .claude/skills

# For each command file, create a skill directory
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### As Legacy Commands

Copy to your commands directory:

```bash
# Project-wide (team)
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/ && rm .claude/commands/README.md

# Personal use
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/ && rm ~/.claude/commands/README.md
```

## Creating Your Own Commands

### Skill Template (Recommended)

Create `.claude/skills/my-command/SKILL.md`:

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

### User-Only Command (No Auto-Invocation)

For commands with side effects that Claude shouldn't trigger automatically:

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

## Best Practices

| Do | Don't |
|------|---------|
| Use clear, action-oriented names | Create commands for one-time tasks |
| Include `description` with trigger conditions | Build complex logic in commands |
| Keep commands focused on single task | Hardcode sensitive information |
| Use `disable-model-invocation` for side effects | Skip the description field |
| Use `!` prefix for dynamic context | Assume Claude knows current state |
| Organize related files in skill directories | Put everything in one file |

## Troubleshooting

### Command Not Found

**Solutions:**
- Check file is in `.claude/skills/<name>/SKILL.md` or `.claude/commands/<name>.md`
- Verify the `name` field in frontmatter matches expected command name
- Restart Claude Code session
- Run `/help` to see available commands

### Command Not Executing as Expected

**Solutions:**
- Add more specific instructions
- Include examples in the skill file
- Check `allowed-tools` if using bash commands
- Test with simple inputs first

### Skill vs Command Conflict

If both exist with the same name, the **skill takes precedence**. Remove one or rename it.

## Related Guides

- **[Skills](../03-skills/)** - Full reference for skills (auto-invoked capabilities)
- **[Memory](../02-memory/)** - Persistent context with CLAUDE.md
- **[Subagents](../04-subagents/)** - Delegated AI agents
- **[Plugins](../07-plugins/)** - Bundled command collections
- **[Hooks](../06-hooks/)** - Event-driven automation

## Additional Resources

- [Official Interactive Mode Documentation](https://code.claude.com/docs/en/interactive-mode) - Built-in commands reference
- [Official Skills Documentation](https://code.claude.com/docs/en/skills) - Complete skills reference
- [CLI Reference](https://code.claude.com/docs/en/cli-reference) - Command-line options

---

**Last Updated**: December 26, 2026
**Claude Code Version**: 2.1.358
**Sources**:
- https://code.claude.com/docs/en/output-styles
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/slash-commands
- https://code.claude.com/docs/en/interactive-mode
- https://code.claude.com/docs/en/interactive-mode#review-changes-with-%2Fdiff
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
- https://code.claude.com/docs/en/auto-mode-config#generate-environment-entries
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-316
- https://code.claude.com/docs/en/model-config#when-a-new-effort-level-starts
- https://code.claude.com/docs/en/changelog#2-1-321
- https://code.claude.com/docs/en/changelog#2-1-319
- https://code.claude.com/docs/en/vs-code-settings#run-cli-in-vs-code
- https://code.claude.com/docs/en/changelog#2-1-318
- https://code.claude.com/docs/en/changelog#2-1-329
- https://code.claude.com/docs/en/code-review-local
- https://code.claude.com/docs/en/changelog#2-1-328
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/changelog#2-1-341
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/eval-builder
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/changelog#2-1-346
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/code-review-local#choose-what-to-review
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/code-review-local#how-findings-are-reported
- https://code.claude.com/docs/en/code-review-local#show-nits-and-pre-existing-bugs
- https://code.claude.com/docs/en/changelog#2-1-348
- https://code.claude.com/docs/en/changelog#2-1-352
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
- https://code.claude.com/docs/en/goal#write-an-effective-condition
**Compatible Models**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.6, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.6, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

*Part of the [Claude How To](../) guide series*
