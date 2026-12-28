#!/usr/bin/env bash
# Check one saved job locally. Only --connect opens Claude Code.
# Use the trusted example directory. The client and server run as your user.
set -euo pipefail

usage() {
  echo "Usage: bash job-status.sh /absolute/path/to/agent-forecast [--connect]" >&2
  exit 2
}

[[ $# == 1 || $# == 2 ]] || usage
[[ $1 == /* ]] || usage
if [[ $# == 2 && $2 != --connect ]]; then
  usage
fi

client="$1/check-status.ts"
JOB_SERVER="$1/forecast-worker/status.ts"
if [[ ! -f $client || ! -f $JOB_SERVER ]]; then
  echo "Check the original example directory and its status files." >&2
  exit 1
fi

# The client checks the tool list, calls check_job with {} and closes the server.
# Print only a known status. The client exits nonzero on conflict or unknown.
JOB_NODE=$(node -p 'process.execPath')
if ! reply=$("$JOB_NODE" "$client" 2>/dev/null); then
  echo "Status unconfirmed. Check the original approval and input. Do not save again." >&2
  exit 1
fi
case $reply in
  '{"status":"pending"}') echo pending ;;
  '{"status":"succeeded"}') echo succeeded ;;
  *) echo "Unexpected status. Stop and check the original request." >&2; exit 1 ;;
esac

if [[ ${2:-} == --connect ]]; then
  here=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
  # Supply the two paths to the stdio template for this session only.
  export JOB_NODE JOB_SERVER
  exec claude --tools "" --strict-mcp-config --mcp-config "$here/job-status-mcp.json"
fi
