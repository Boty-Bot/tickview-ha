#!/bin/bash
set -euo pipefail
umask 077
mkdir -p "$TICKVIEW_DATA_DIR"
cd /opt/tickview
printf 'TickView upstream revision: '
cat /opt/tickview-revision
printf 'Persistent data: %s\n' "$TICKVIEW_DATA_DIR"
python main.py --port 8095 &
app_pid=$!
nginx -g 'daemon off;' &
proxy_pid=$!
cleanup() {
    kill -TERM "$app_pid" "$proxy_pid" 2>/dev/null || true
    wait "$app_pid" "$proxy_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 0' TERM INT
wait -n "$app_pid" "$proxy_pid"
