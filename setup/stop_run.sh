#!/bin/bash
# Stop one run: close its Chrome, stop the capture, export captures/<run_id>.json.
# Usage: setup/stop_run.sh RUN_ID
set -euo pipefail

RUN_ID="$1"
PROJECT="/Users/Shared/swarmaudit_project"
RUNS="$HOME/swarmaudit_profiles/runs"

pkill -f -- "--user-data-dir=$RUNS/$RUN_ID" 2>/dev/null || true
sleep 3
if [ -f "$RUNS/$RUN_ID.mitmdump.pid" ]; then
  kill -INT "$(cat "$RUNS/$RUN_ID.mitmdump.pid")" 2>/dev/null || true
  sleep 2
fi

mitmdump -q -n -r "$PROJECT/captures/$RUN_ID.flows" \
  --set hardump="$PROJECT/captures/$RUN_ID.json" 2>/dev/null
echo "stopped $RUN_ID at $(date '+%H:%M:%S')"
