#!/bin/bash
# Start one run: capture to captures/<run_id>.flows and open an isolated browser.
# Usage: setup/start_run.sh RUN_ID [TEMPLATE_PROFILE_DIR]
#        BROWSER=brave setup/start_run.sh RUN_ID [TEMPLATE_PROFILE_DIR]
#        START_URL=http://127.0.0.1:8001/article.html setup/start_run.sh ...
# Without a template the profile starts empty (BASE_A). With a template, a fresh
# copy of it is used, so every trial starts from the same state.
set -euo pipefail

RUN_ID="$1"
TEMPLATE="${2:-}"
PROJECT="/Users/Shared/swarmaudit_project"
PROFILES="$HOME/swarmaudit_profiles"
PROFILE="$PROFILES/runs/$RUN_ID"
SPKI="$(openssl x509 -in "$HOME/.mitmproxy/mitmproxy-ca-cert.pem" -pubkey -noout \
  | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | openssl enc -base64)"

case "${BROWSER:-chrome}" in
  chrome) APP="/Applications/Google Chrome.app" ;;
  brave)  APP="$HOME/Applications/Brave Browser.app" ;;
  *) echo "BROWSER must be chrome or brave" >&2; exit 1 ;;
esac

if [ -e "$PROJECT/captures/$RUN_ID.flows" ]; then
  echo "captures/$RUN_ID.flows already exists" >&2
  exit 1
fi

mkdir -p "$PROFILES/runs" "$PROJECT/captures"
rm -rf "$PROFILE"
if [ -n "$TEMPLATE" ]; then
  cp -R "$TEMPLATE" "$PROFILE"
  rm -f "$PROFILE"/Singleton*
else
  mkdir -p "$PROFILE"
fi

open_browser() {
  open -na "$APP" --args \
    --user-data-dir="$PROFILE" \
    --proxy-server="http://127.0.0.1:8080" \
    --proxy-bypass-list="<-loopback>" \
    --ignore-certificate-errors-spki-list="$SPKI" \
    --no-first-run --no-default-browser-check ${START_URL:+"$START_URL"}
  echo "started $RUN_ID ($(basename "$APP" .app)) at $(date '+%H:%M:%S')"
}

# FOREGROUND=1 keeps mitmdump attached to this shell until stop_run.sh stops it,
# for environments that kill background children when the command returns.
if [ "${FOREGROUND:-0}" = "1" ]; then
  echo $$ > "$PROFILES/runs/$RUN_ID.mitmdump.pid"
  (sleep 3; open_browser) &
  exec mitmdump -q --listen-host 127.0.0.1 --listen-port 8080 \
    -w "$PROJECT/captures/$RUN_ID.flows" > "$PROFILES/runs/$RUN_ID.mitmdump.log" 2>&1
fi

nohup mitmdump -q --listen-host 127.0.0.1 --listen-port 8080 \
  -w "$PROJECT/captures/$RUN_ID.flows" > "$PROFILES/runs/$RUN_ID.mitmdump.log" 2>&1 &
echo $! > "$PROFILES/runs/$RUN_ID.mitmdump.pid"
sleep 2
open_browser
sleep 3
