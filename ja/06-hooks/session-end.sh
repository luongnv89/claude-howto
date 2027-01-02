#!/usr/bin/env bash
# SessionEnd フック：取り組んだモジュールを記録し、~/.claude-howto-progress.json に
# セッション記録を追記して、学習進捗を永続的に追跡する。
#
# Claude Code セッション終了時に 1 回だけ発火する（応答ごとではない）。
# フックは制御端末なしで実行され /dev/tty は使えないため、モジュールとメモは
# 環境変数 CLAUDE_HOWTO_MODULES / CLAUDE_HOWTO_NOTES から受け取る。
#
# 導入：.claude/settings.json の "SessionEnd" イベントに登録する（下記参照）。

PROGRESS_FILE="$HOME/.claude-howto-progress.json"

# ガード：このリポジトリ内でのみ動かす
if [[ "$CLAUDE_PROJECT_DIR" != *"claude-howto"* ]] && [[ "$PWD" != *"claude-howto"* ]]; then
  exit 0
fi

DATE=$(date +"%Y-%m-%d")
TIME=$(date +"%H:%M")

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo " Claude Code — 学習セッション終了"
echo " $DATE $TIME"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
# 取り組んだモジュール。例：CLAUDE_HOWTO_MODULES=06,07 claude で起動する
# 01=Slash  02=Memory  03=Skills  04=Subagents  05=MCP
# 06=Hooks  07=Plugins 08=Checkpoints 09=Advanced 10=CLI
INPUT="${CLAUDE_HOWTO_MODULES:-}"

if [ -z "$INPUT" ] || [ "$INPUT" = "skip" ]; then
  echo " スキップ — セッションは記録しません。"
  echo ""
  exit 0
fi

# 任意のメモ。例：CLAUDE_HOWTO_NOTES="pre-commit の例を試した"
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
echo " $PROGRESS_FILE に保存しました"
[ -n "$NOTES" ] && echo " メモ: $NOTES"
echo ""

exit 0
