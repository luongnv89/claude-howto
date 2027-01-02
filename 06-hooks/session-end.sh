#!/usr/bin/env bash
# SessionEnd hook: records the modules worked on, then appends a session record
# to ~/.claude-howto-progress.json for persistent learning progress tracking.
#
# Fires once when the Claude Code session terminates — not after every response.
# Hooks run without a controlling terminal (/dev/tty is unavailable), so modules and
# notes come from the CLAUDE_HOWTO_MODULES / CLAUDE_HOWTO_NOTES environment variables.
#
# Install: add to .claude/settings.json under the "SessionEnd" event (see below).

PROGRESS_FILE="$HOME/.claude-howto-progress.json"

# Guard: only run inside this repo
if [[ "$CLAUDE_PROJECT_DIR" != *"claude-howto"* ]] && [[ "$PWD" != *"claude-howto"* ]]; then
  exit 0
fi

DATE=$(date +"%Y-%m-%d")
TIME=$(date +"%H:%M")

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo " Claude Code — Learning Session End"
echo " $DATE $TIME"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
# Modules worked on, e.g. launch with: CLAUDE_HOWTO_MODULES=06,07 claude
# 01=Slash  02=Memory  03=Skills  04=Subagents  05=MCP
# 06=Hooks  07=Plugins 08=Checkpoints 09=Advanced 10=CLI
INPUT="${CLAUDE_HOWTO_MODULES:-}"

if [ -z "$INPUT" ] || [ "$INPUT" = "skip" ]; then
  echo " Skipped — no session logged."
  echo ""
  exit 0
fi

# Optional notes, e.g. CLAUDE_HOWTO_NOTES="tried the pre-commit example"
NOTES="${CLAUDE_HOWTO_NOTES:-}"

python3 - "$PROGRESS_FILE" "$DATE" "$TIME" "$INPUT" "$NOTES" <<'PYEOF'
import json
import os
import sys

path, date, time_str, modules_raw, notes = sys.argv[1:6]
MODULE_NAMES = {
    "01": "01-slash-commands",
    "02": "02-memory",
    "03": "03-skills",
    "04": "04-subagents",
    "05": "05-mcp",
    "06": "06-hooks",
    "07": "07-plugins",
    "08": "08-checkpoints",
    "09": "09-advanced-features",
    "10": "10-cli",
}
# json.dumps handles quotes, backslashes and arbitrary user input safely,
# unlike interpolating the raw env var into a JSON array literal.
modules = [
    MODULE_NAMES.get(part.strip(), part.strip())
    for part in modules_raw.split(",")
    if part.strip()
]

# A truncated or corrupted progress file must not crash the SessionEnd hook.
try:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("sessions"), list):
        data = {"sessions": []}
except (OSError, ValueError):
    data = {"sessions": []}

data.setdefault("sessions", []).append(
    {
        "date": date,
        "time": time_str,
        "modules": modules,
        "notes": notes,
    }
)

tmp = path + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
os.replace(tmp, path)
PYEOF

echo ""
echo " Saved to $PROGRESS_FILE"
[ -n "$NOTES" ] && echo " Notes: $NOTES"
echo ""

exit 0
